#!/usr/bin/env python3
"""Prime's local endpoint for Kin (hub task #231; Kin roadmap stage 6, "Prime with tools").

    <mlx python> -m holo.prime_serve serve [--port 8770] [--preload]
    <mlx python> -m holo.prime_serve token          # print the token for the /mcp tools endpoint

Three things on 127.0.0.1:8770, nothing else:

    GET  /v1/models                OpenAI-compatible model list (one model)
    POST /v1/chat/completions      OpenAI-compatible chat, streamed (SSE) or not, tools in and tool_calls out
    GET  /prime/state              Prime's "inner eye": only values computed by a model or read from a store
    POST /mcp                      JSON-RPC 2.0 tools/list and tools/call for Prime's own tools (token required)
    GET  /health

What answers. The language part is a borrowed medium, Qwen3-4B-Instruct-2507 at 4 bits with its base weights and no
adapter. The model id says so ("qwen3-4b-instruct-2507:prime"), and every response names the medium, so Kin's label
can tell the truth. Prime adds a short preamble built from its chord (identity, verified lessons). The client runs the
tool loop: Prime returns the tool calls the medium asked for and executes none of them here.

Prime's own tools (over /mcp, for Kin's local tool table):
    prime_inner_eye       one LISTEN run of Prime's 3D fixed-point model (holo/inner_eye.py, saved weights): a
                          simulated chamber measures a procedural object and the model settles a 12^3 grid; returns
                          the IoU after every settle step. SIMULATED chamber, display run, not the receipt's scoring.
    prime_record_search   keyword search over Prime's record (holo/runs/prime_shell_state/prime_score.jsonl)
    prime_state           the same JSON as GET /prime/state

Rules this file keeps:
    - Prime's record and chord are read, never written (the record is single-writer and the console owns it).
    - Every GPU use (loading or running the medium, the 3D model) holds the hub GPU lock for that request only;
      if another job holds it the request gets 503 and nothing runs.
    - Loopback only. Requests whose Host is not 127.0.0.1/localhost on this port get 403 (DNS rebinding). A request
      with an Origin header is answered only for Kin's origins; others get 403 and no CORS headers, so a web page
      can neither call Prime nor read an answer. /mcp also needs the bearer token (32 random bytes, file mode 0600).
    - Single-threaded server: every MLX call stays on one Metal stream (same reason as holo/prime_web.py).
"""
from __future__ import annotations

import argparse
import base64
import hmac
import importlib.util
import json
import os
import re
import secrets
import sys
import time
import uuid
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from typing import Any, Callable, Iterator

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

HOST = "127.0.0.1"
PORT = 8770
MEDIUM_REPO = "mlx-community/Qwen3-4B-Instruct-2507-4bit"
MODEL_ID = "qwen3-4b-instruct-2507:prime"
ALLOWED_ORIGINS = ("https://kin-beta.lovable.app", "tauri://localhost", "http://localhost:8080")
STATE_DIR = Path(os.environ.get("PRIME_SERVE_HOME", str(Path.home() / ".prime-serve")))
RECORD_PATH = ROOT / "holo" / "runs" / "prime_shell_state" / "prime_score.jsonl"
CHORD_PATH = ROOT / "holo" / "runs" / "prime_shell_state" / "prime.chord"
GPU_AGENT = "prime-serve"
GPU_TASK = 231
MAX_BODY = 1 << 20
MAX_TOKENS_CAP = 4096
TOOL_OPEN, TOOL_CLOSE = "<tool_call>", "</tool_call>"


# ----------------------------------------------------------------------------------------------------------
# token and request checks
# ----------------------------------------------------------------------------------------------------------
def load_or_create_token(state_dir: Path = STATE_DIR) -> str:
    state_dir.mkdir(parents=True, exist_ok=True)
    os.chmod(state_dir, 0o700)
    path = state_dir / "token"
    if path.exists():
        return path.read_text(encoding="utf-8").strip()
    tok = base64.urlsafe_b64encode(secrets.token_bytes(32)).decode("ascii").rstrip("=")
    fd = os.open(str(path), os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(tok + "\n")
    return tok


def check_request(method: str, path: str, headers: dict[str, str], port: int, token: str) -> tuple[int, str]:
    """Return (0, "") when the request may proceed, else (status, reason). Header names lower-case."""
    host = headers.get("host", "")
    if host not in (f"127.0.0.1:{port}", f"localhost:{port}"):
        return 403, "host not allowed"
    origin = headers.get("origin")
    if origin is not None and origin not in ALLOWED_ORIGINS:
        return 403, "origin not allowed"
    if path == "/mcp" and method == "POST":
        auth = headers.get("authorization", "")
        given = auth[7:].strip() if auth.lower().startswith("bearer ") else ""
        if not given or not hmac.compare_digest(given.encode(), token.encode()):
            return 401, "missing or wrong token"
    return 0, ""


# ----------------------------------------------------------------------------------------------------------
# messages, preamble and tool-call parsing (pure; tested without MLX)
# ----------------------------------------------------------------------------------------------------------
def load_chord(path: Path = CHORD_PATH) -> dict[str, Any] | None:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def prime_preamble(chord: dict[str, Any] | None) -> str:
    lines = [
        "You are Prime, the local model of this company, running on this Mac inside Kin.",
        f"Be honest that you speak through a borrowed language model ({MEDIUM_REPO}, base weights).",
        "Use the tools you are given when they help, and say plainly when you do not know.",
    ]
    lessons = ((chord or {}).get("key") or {}).get("verified_lessons") or []
    if lessons:
        lines.append("Lessons your operator has given you:")
        lines += [f"- {str(x)[:160]}" for x in lessons[-5:]]
    return "\n".join(lines)


def prepare_messages(messages: list[dict[str, Any]], preamble: str) -> list[dict[str, Any]]:
    """OpenAI messages -> what the medium's chat template expects. The preamble goes first in the system message."""
    out: list[dict[str, Any]] = []
    for m in messages:
        role = m.get("role")
        content = m.get("content")
        if isinstance(content, list):                      # OpenAI content parts: keep the text parts
            content = "".join(p.get("text", "") for p in content if isinstance(p, dict))
        msg: dict[str, Any] = {"role": role, "content": content if isinstance(content, str) else ""}
        if role == "assistant" and m.get("tool_calls"):
            calls = []
            for c in m["tool_calls"]:
                fn = c.get("function", {})
                args = fn.get("arguments", {})
                if isinstance(args, str):
                    try:
                        args = json.loads(args) if args.strip() else {}
                    except json.JSONDecodeError:
                        args = {"__raw": args}
                calls.append({"type": "function", "function": {"name": fn.get("name", ""), "arguments": args}})
            msg["tool_calls"] = calls
        out.append(msg)
    if out and out[0]["role"] == "system":
        out[0] = {**out[0], "content": preamble + "\n\n" + out[0]["content"]}
    else:
        out.insert(0, {"role": "system", "content": preamble})
    return out


def parse_tool_calls(text: str) -> tuple[str, list[dict[str, Any]]]:
    """Split medium output into (plain text, tool calls). A block that is not valid JSON stays in the text."""
    calls: list[dict[str, Any]] = []
    pieces: list[str] = []
    pos = 0
    for m in re.finditer(re.escape(TOOL_OPEN) + r"(.*?)" + re.escape(TOOL_CLOSE), text, flags=re.S):
        pieces.append(text[pos:m.start()])
        pos = m.end()
        try:
            obj = json.loads(m.group(1).strip())
            name = obj.get("name")
            args = obj.get("arguments", {})
            if not isinstance(name, str) or not name:
                raise ValueError("no name")
            calls.append({"name": name, "arguments": args if isinstance(args, dict) else {"value": args}})
        except (json.JSONDecodeError, ValueError, AttributeError):
            pieces.append(m.group(0))
    rest = text[pos:]
    open_at = rest.find(TOOL_OPEN)                              # a last call whose closing tag never came (the medium
    if open_at >= 0:                                            # often ends right after the JSON): accept it if the JSON is whole
        try:
            obj = json.loads(rest[open_at + len(TOOL_OPEN):].strip())
            name = obj.get("name")
            if isinstance(name, str) and name:
                args = obj.get("arguments", {})
                calls.append({"name": name, "arguments": args if isinstance(args, dict) else {"value": args}})
                rest = rest[:open_at]
        except (json.JSONDecodeError, AttributeError):
            pass
    pieces.append(rest)
    return "".join(pieces).strip() if calls else "".join(pieces), calls


class ToolCallStreamer:
    """Streams plain text as it arrives but holds back anything that may be the start of a tool call."""

    def __init__(self) -> None:
        self.full = ""
        self.emitted = 0
        self.in_call = False

    def feed(self, piece: str) -> str:
        self.full += piece
        if self.in_call:
            return ""
        idx = self.full.find(TOOL_OPEN, self.emitted)
        if idx >= 0:
            out = self.full[self.emitted:idx]
            self.emitted = idx
            self.in_call = True
            return out
        keep = 0                                               # longest suffix that is a prefix of TOOL_OPEN
        for k in range(min(len(TOOL_OPEN) - 1, len(self.full) - self.emitted), 0, -1):
            if self.full.endswith(TOOL_OPEN[:k]):
                keep = k
                break
        end = len(self.full) - keep
        out = self.full[self.emitted:end]
        self.emitted = end
        return out

    def finish(self) -> tuple[str, list[dict[str, Any]]]:
        rest = self.full[self.emitted:]
        if not self.in_call:
            return rest, []
        text, calls = parse_tool_calls(rest)
        return text, calls


def openai_tool_calls(calls: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [{"index": i, "id": f"call_{uuid.uuid4().hex[:12]}", "type": "function",
             "function": {"name": c["name"], "arguments": json.dumps(c["arguments"])}} for i, c in enumerate(calls)]


def sse(obj: dict[str, Any] | str) -> bytes:
    return ("data: " + (obj if isinstance(obj, str) else json.dumps(obj)) + "\n\n").encode("utf-8")


# ----------------------------------------------------------------------------------------------------------
# record (read only)
# ----------------------------------------------------------------------------------------------------------
def read_record(path: Path = RECORD_PATH) -> list[dict[str, Any]]:
    out = []
    try:
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                out.append(json.loads(line))
    except (OSError, json.JSONDecodeError):
        pass
    return out


def summarise_event(ev: dict[str, Any], width: int = 240) -> dict[str, Any]:
    return {"seq": ev.get("seq"), "ts": ev.get("ts"), "event_type": ev.get("event_type"), "source": ev.get("source"),
            "epistemic_tag": ev.get("epistemic_tag"), "surprise": ev.get("surprise"),
            "payload": json.dumps(ev.get("payload"), sort_keys=True)[:width]}


def record_search(events: list[dict[str, Any]], query: str, limit: int = 8) -> list[dict[str, Any]]:
    words = [w for w in re.findall(r"[a-z0-9_]+", query.lower()) if len(w) > 1]
    scored = []
    for ev in events:
        hay = json.dumps(ev, sort_keys=True).lower()
        s = sum(hay.count(w) for w in words)
        if s > 0:
            scored.append((s, ev.get("seq") or 0, ev))
    scored.sort(key=lambda t: (-t[0], -t[1]))
    return [summarise_event(ev) for _, _, ev in scored[:max(1, min(int(limit), 50))]]


# ----------------------------------------------------------------------------------------------------------
# GPU lock (the hub's lock file; per request)
# ----------------------------------------------------------------------------------------------------------
class GpuBusy(RuntimeError):
    pass


def _hub():
    spec = importlib.util.spec_from_file_location("replicator_hub", ROOT / "tools" / "hub.py")
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


class GpuLock:
    """Hold the hub GPU lock for one request. Refuses (GpuBusy) when anyone else holds it; never forces."""

    def __init__(self, lock_path: Path | None = None) -> None:
        self.lock_path = lock_path
        self._hub_mod = None

    def _mod(self):
        if self._hub_mod is None:
            self._hub_mod = _hub()
        return self._hub_mod

    def __enter__(self) -> "GpuLock":
        hub = self._mod()
        try:
            hub.acquire_gpu_lock(agent=GPU_AGENT, task_id=GPU_TASK, pid=os.getpid(), lock_path=self.lock_path)
        except SystemExit as e:                                  # hub reports a conflict this way
            raise GpuBusy(str(e)) from None
        return self

    def __exit__(self, *exc: Any) -> None:
        self._mod().release_gpu_lock(agent=GPU_AGENT, lock_path=self.lock_path)


# ----------------------------------------------------------------------------------------------------------
# the medium (MLX, loaded on first use)
# ----------------------------------------------------------------------------------------------------------
class Medium:
    def __init__(self, repo: str = MEDIUM_REPO) -> None:
        self.repo = repo
        self.model = None
        self.tokenizer = None

    @property
    def loaded(self) -> bool:
        return self.model is not None

    def load(self) -> None:
        if self.model is None:
            from mlx_lm import load  # type: ignore
            self.model, self.tokenizer = load(self.repo)

    def stream(self, messages: list[dict[str, Any]], tools: list[dict[str, Any]] | None, max_tokens: int,
               temperature: float) -> Iterator[tuple[str, int]]:
        """Yield (text piece, tokens so far)."""
        from mlx_lm import stream_generate  # type: ignore
        from mlx_lm.sample_utils import make_sampler  # type: ignore
        self.load()
        kwargs: dict[str, Any] = {"add_generation_prompt": True, "tokenize": False}
        if tools:
            kwargs["tools"] = tools
        prompt = self.tokenizer.apply_chat_template(messages, **kwargs)
        n = 0
        for r in stream_generate(self.model, self.tokenizer, prompt, max_tokens=max_tokens,
                                 sampler=make_sampler(temp=max(0.0, float(temperature)))):
            n = getattr(r, "generation_tokens", n + 1)
            if r.text:
                yield r.text, n


# ----------------------------------------------------------------------------------------------------------
# Prime's 3D model (holo/inner_eye.py), LISTEN only
# ----------------------------------------------------------------------------------------------------------
class InnerEye:
    STEPS = 8

    def __init__(self) -> None:
        self.model = None
        self.chambers: dict[str, dict] | None = None
        self.ie = None

    def _setup(self) -> None:
        if self.model is not None:
            return
        from holo import inner_eye as ie
        self.ie = ie
        ref_path = STATE_DIR / "inner_eye_occ_ref.npy"
        if ref_path.exists():
            occ_ref = np.load(ref_path)
        else:                                                    # the receipt's noise reference: seen families, 1500 each, every 10th
            occ_ref = ie.family_sets(1500, 1)["train"][::10]
            STATE_DIR.mkdir(parents=True, exist_ok=True)
            np.save(ref_path, occ_ref)
        self.chambers = ie.load_chambers(occ_ref)
        self.model = ie.build_model()
        ie.load_weights(self.model)

    def families(self) -> dict[str, list[str]]:
        from holo import procedural_worlds as pw
        return {"seen": list(pw.SEEN_FAMILIES), "held_out": list(pw.HELD_OUT_FAMILIES)}

    def listen(self, family: str, seed: int, chamber: str | None = None) -> dict[str, Any]:
        from holo import procedural_worlds as pw
        fams = self.families()
        if family not in fams["seen"] + fams["held_out"]:
            raise ValueError(f"unknown family {family!r}; choose from {fams}")
        self._setup()
        ie = self.ie
        names = list(self.chambers)
        if chamber is None:
            chamber = next((c for c in names if c not in ie.TRAIN_CHAMBERS), names[0])
        if chamber not in names:
            raise ValueError(f"unknown chamber {chamber!r}; choose from {names}")
        ci = names.index(chamber)
        c = self.chambers[chamber]
        truth = (pw.dataset((family,), 1, seed0=int(seed))["grids"][0] > 0).astype(np.float32)
        x = ie.measure(truth.reshape(1, ie.V), c["Sr"], c["sigma"], np.random.default_rng(int(seed) + 7))
        b = {"truth": truth[None], "clamp": np.zeros((1, ie.N, ie.N, ie.N), np.float32), "mask": np.zeros((1, ie.N, ie.N, ie.N), np.float32),
             "z": (x @ c["adapter"]["A"].T).astype(np.float32), "which": np.array([ci]), "sensor": np.ones(1, np.float32),
             "goal": np.zeros((1, ie.N_GOAL), np.float32), "goal_on": np.zeros((1, 1), np.float32)}
        ch_list = [self.chambers[n] for n in names]
        frames, ious = [], []
        for k in range(1, self.STEPS + 1):                      # the settle starts from h = 0, so k steps reproduce frame k exactly
            v = np.array(ie.run_model(self.model, b, ch_list, steps=k)[0]).reshape(-1)
            frames.append(v)
            ious.append(float(ie.iou((v > 0.5)[None] * 1.0, truth.reshape(1, -1))[0]))
        moves = [float(np.sqrt(((frames[k] - frames[k - 1]) ** 2).sum())) for k in range(1, len(frames))]
        return {
            "register": "SIMULATED chamber; display run (threshold 0.5), not the receipt's scoring",
            "family": family, "family_set": "held_out" if family in fams["held_out"] else "seen",
            "seed": int(seed), "chamber": chamber, "chamber_seen_in_training": chamber in ie.TRAIN_CHAMBERS,
            "grid": [ie.N, ie.N, ie.N], "voxels_true": int(truth.sum()),
            "iou_per_step": [round(x, 4) for x in ious], "change_per_step": [round(x, 4) for x in moves],
            "frames_uint8_b64": [base64.b64encode(np.clip(np.round(f * 255), 0, 255).astype(np.uint8).tobytes()).decode("ascii") for f in frames],
            "truth_uint8_b64": base64.b64encode((truth.reshape(-1) * 255).astype(np.uint8).tobytes()).decode("ascii"),
            "frame_layout": "C order over (x, y, z), index = x*144 + y*12 + z; value 0-255 = occupancy probability",
        }


# ----------------------------------------------------------------------------------------------------------
# the app
# ----------------------------------------------------------------------------------------------------------
class PrimeApp:
    def __init__(self, medium: Any = None, inner_eye: Any = None, gpu_lock: Callable[[], Any] | None = None,
                 record_path: Path = RECORD_PATH, chord_path: Path = CHORD_PATH) -> None:
        self.medium = medium if medium is not None else Medium()
        self.inner_eye = inner_eye if inner_eye is not None else InnerEye()
        self.gpu_lock = gpu_lock or (lambda: GpuLock())
        self.record_path = record_path
        self.chord_path = chord_path
        self.turns: list[dict[str, Any]] = []
        self.last_inner_eye: dict[str, Any] | None = None

    # ---- state ("inner eye" feed)
    def state(self, include_frames: bool = True) -> dict[str, Any]:
        events = read_record(self.record_path)
        chord = load_chord(self.chord_path)
        ie_last = self.last_inner_eye
        if ie_last is not None and not include_frames:
            ie_last = {k: v for k, v in ie_last.items() if not k.endswith("_b64")}
        return {
            "schema": "prime-state/v1",
            "time": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "medium": {"repo": MEDIUM_REPO, "model_id": MODEL_ID, "loaded": bool(getattr(self.medium, "loaded", False)),
                       "weights": "base, no adapter"},
            "record": {"path": str(self.record_path.relative_to(ROOT)) if self.record_path.is_relative_to(ROOT) else str(self.record_path),
                       "events": len(events), "tip_hash": events[-1].get("hash") if events else None,
                       "last_events": [summarise_event(e, 160) for e in events[-5:]], "written_by_this_server": False},
            "chord": None if chord is None else {k: chord.get(k) for k in ("schema", "birth_coordinate", "medium_hash", "score_count",
                                                                          "score_tip_hash", "autonomy_grade", "key", "chord")},
            "chord_matches_record": bool(chord and events and chord.get("score_tip_hash") == events[-1].get("hash")),
            "recent_turns": self.turns[-10:],
            "inner_eye_last_run": ie_last,
            "not_shown": "the console's Heart oscillator (holo/prime_shell.py heart_step) is hand-written, not read from a model",
        }

    # ---- tools for /mcp
    def tools(self) -> list[dict[str, Any]]:
        family: dict[str, Any] = {"type": "string"}
        fams = getattr(self.inner_eye, "families", None)
        if fams is not None:                                     # list the valid names so the medium does not have to guess
            f = fams()
            family["enum"] = f["seen"] + f["held_out"]
            family["description"] = "held out from training: " + ", ".join(f["held_out"])
        return [
            {"name": "prime_inner_eye", "description": "Run Prime's 3D fixed-point model once (LISTEN): a simulated chamber measures a "
             "procedural object and the model settles a 12x12x12 occupancy grid. Returns IoU after each settle step; frames go to /prime/state.",
             "inputSchema": {"type": "object", "properties": {"family": family, "seed": {"type": "integer"},
                                                              "chamber": {"type": "string"}}, "required": ["family"]}},
            {"name": "prime_record_search", "description": "Keyword search over Prime's record (read only).",
             "inputSchema": {"type": "object", "properties": {"query": {"type": "string"}, "limit": {"type": "integer"}}, "required": ["query"]}},
            {"name": "prime_state", "description": "Prime's current state: medium, record tip, chord, recent turns, last 3D run (without frames).",
             "inputSchema": {"type": "object", "properties": {}}},
        ]

    def call_tool(self, name: str, args: dict[str, Any]) -> dict[str, Any]:
        if name == "prime_record_search":
            return {"matches": record_search(read_record(self.record_path), str(args.get("query", "")), int(args.get("limit", 8)))}
        if name == "prime_state":
            return self.state(include_frames=False)
        if name == "prime_inner_eye":
            with self.gpu_lock():
                res = self.inner_eye.listen(str(args.get("family", "")), int(args.get("seed", 0)), args.get("chamber"))
            self.last_inner_eye = res
            return {k: v for k, v in res.items() if not k.endswith("_b64")}
        raise KeyError(name)

    def mcp(self, req: dict[str, Any]) -> dict[str, Any] | None:
        rid, method = req.get("id"), req.get("method")
        if method == "notifications/initialized":
            return None
        try:
            if method == "initialize":
                result: Any = {"protocolVersion": "2025-03-26", "serverInfo": {"name": "prime-serve", "version": "1"},
                               "capabilities": {"tools": {}}}
            elif method == "tools/list":
                result = {"tools": self.tools()}
            elif method == "tools/call":
                p = req.get("params") or {}
                try:
                    out = self.call_tool(str(p.get("name")), p.get("arguments") or {})
                    result = {"content": [{"type": "text", "text": json.dumps(out)}], "isError": False}
                except KeyError:
                    return {"jsonrpc": "2.0", "id": rid, "error": {"code": -32602, "message": f"unknown tool {p.get('name')!r}"}}
                except GpuBusy as e:
                    result = {"content": [{"type": "text", "text": f"GPU busy, nothing ran: {e}"}], "isError": True}
                except (ValueError, TypeError) as e:
                    result = {"content": [{"type": "text", "text": f"bad arguments: {e}"}], "isError": True}
            else:
                return {"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": f"unknown method {method!r}"}}
        except Exception as e:  # noqa: BLE001 - report, never crash the server
            return {"jsonrpc": "2.0", "id": rid, "error": {"code": -32603, "message": f"{type(e).__name__}: {e}"}}
        return {"jsonrpc": "2.0", "id": rid, "result": result}

    # ---- chat
    def chat_events(self, body: dict[str, Any]) -> Iterator[dict[str, Any]]:
        """Yield OpenAI chunk dicts (without the SSE framing). Caller holds the GPU lock."""
        messages = body.get("messages")
        if not isinstance(messages, list) or not messages:
            raise ValueError("messages must be a non-empty list")
        tools = body.get("tools") or None
        if tools is not None and not isinstance(tools, list):
            raise ValueError("tools must be a list")
        max_tokens = max(1, min(int(body.get("max_tokens") or 1024), MAX_TOKENS_CAP))
        temperature = float(body.get("temperature", 0.3) if body.get("temperature") is not None else 0.3)
        msgs = prepare_messages(messages, prime_preamble(load_chord(self.chord_path)))
        cid, created = "chatcmpl-" + uuid.uuid4().hex[:16], int(time.time())
        base = {"id": cid, "object": "chat.completion.chunk", "created": created, "model": MODEL_ID, "system_fingerprint": MEDIUM_REPO}
        streamer, n_tok, t0 = ToolCallStreamer(), 0, time.time()
        yield {**base, "choices": [{"index": 0, "delta": {"role": "assistant", "content": ""}, "finish_reason": None}]}
        for piece, n_tok in self.medium.stream(msgs, tools, max_tokens, temperature):
            out = streamer.feed(piece)
            if out:
                yield {**base, "choices": [{"index": 0, "delta": {"content": out}, "finish_reason": None}]}
        tail, calls = streamer.finish()
        if tail:
            yield {**base, "choices": [{"index": 0, "delta": {"content": tail}, "finish_reason": None}]}
        if calls:
            yield {**base, "choices": [{"index": 0, "delta": {"tool_calls": openai_tool_calls(calls)}, "finish_reason": None}]}
        finish = "tool_calls" if calls else ("length" if n_tok >= max_tokens else "stop")
        yield {**base, "choices": [{"index": 0, "delta": {}, "finish_reason": finish}],
               "usage": {"completion_tokens": n_tok, "prompt_tokens": None, "total_tokens": None}}
        self.turns.append({"time": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "messages_in": len(messages),
                           "tools_offered": len(tools or []), "tool_calls_requested": [c["name"] for c in calls],
                           "completion_tokens": n_tok, "seconds": round(time.time() - t0, 2), "finish_reason": finish})
        self.turns = self.turns[-50:]


def collapse(chunks: list[dict[str, Any]]) -> dict[str, Any]:
    """Non-streamed response assembled from the chunks."""
    content, calls, finish, usage = "", [], "stop", None
    for ch in chunks:
        d = ch["choices"][0]["delta"]
        content += d.get("content") or ""
        for c in d.get("tool_calls") or []:
            calls.append({"id": c["id"], "type": "function", "function": c["function"]})
        finish = ch["choices"][0]["finish_reason"] or finish
        usage = ch.get("usage") or usage
    first = chunks[0]
    msg: dict[str, Any] = {"role": "assistant", "content": content or (None if calls else "")}
    if calls:
        msg["tool_calls"] = calls
    return {"id": first["id"], "object": "chat.completion", "created": first["created"], "model": MODEL_ID,
            "system_fingerprint": MEDIUM_REPO, "choices": [{"index": 0, "message": msg, "finish_reason": finish}], "usage": usage}


# ----------------------------------------------------------------------------------------------------------
# HTTP
# ----------------------------------------------------------------------------------------------------------
def make_server(app: PrimeApp, host: str = HOST, port: int = PORT, token: str | None = None) -> HTTPServer:
    tok = token if token is not None else load_or_create_token()

    class Handler(BaseHTTPRequestHandler):
        server_version = "prime-serve/1"

        def log_message(self, fmt: str, *a: Any) -> None:       # one short line per request, no bodies
            sys.stderr.write("%s %s\n" % (time.strftime("%H:%M:%S"), fmt % a))

        def _hdrs(self) -> dict[str, str]:
            return {k.lower(): v for k, v in self.headers.items()}

        def _cors(self) -> None:
            o = self.headers.get("Origin")
            if o in ALLOWED_ORIGINS:
                self.send_header("Access-Control-Allow-Origin", o)
                self.send_header("Vary", "Origin")

        def _json(self, status: int, obj: Any) -> None:
            data = json.dumps(obj).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self._cors()
            self.end_headers()
            self.wfile.write(data)

        def _err(self, status: int, msg: str) -> None:
            self._json(status, {"error": {"message": msg, "type": "prime_serve_error"}})

        def _gate(self, method: str) -> bool:
            status, reason = check_request(method, self.path.split("?")[0], self._hdrs(), self.server.server_port, tok)
            if status:
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                data = json.dumps({"error": {"message": reason}}).encode()
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()                               # no CORS headers on refusals
                self.wfile.write(data)
                return False
            return True

        def do_OPTIONS(self) -> None:
            o = self.headers.get("Origin")
            if not self._gate("OPTIONS"):
                return
            if o not in ALLOWED_ORIGINS:
                self.send_response(403)
                self.end_headers()
                return
            self.send_response(204)
            self.send_header("Access-Control-Allow-Origin", o)
            self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
            self.send_header("Access-Control-Allow-Headers", "authorization, content-type")
            self.send_header("Access-Control-Allow-Private-Network", "true")
            self.send_header("Access-Control-Max-Age", "600")
            self.send_header("Vary", "Origin")
            self.end_headers()

        def do_GET(self) -> None:
            if not self._gate("GET"):
                return
            path = self.path.split("?")[0]
            if path == "/health":
                self._json(200, {"ok": True, "medium_loaded": bool(getattr(app.medium, "loaded", False))})
            elif path == "/v1/models":
                self._json(200, {"object": "list", "data": [{"id": MODEL_ID, "object": "model", "owned_by": "prime",
                                                             "medium": MEDIUM_REPO}]})
            elif path == "/prime/state":
                self._json(200, app.state(include_frames="frames=0" not in self.path))
            else:
                self._err(404, "not found")

        def _body(self) -> dict[str, Any] | None:
            n = int(self.headers.get("Content-Length") or 0)
            if n > MAX_BODY:
                self._err(413, "body too large")
                return None
            try:
                obj = json.loads(self.rfile.read(n) or b"{}")
                if not isinstance(obj, dict):
                    raise ValueError
                return obj
            except (json.JSONDecodeError, ValueError):
                self._err(400, "body must be a JSON object")
                return None

        def do_POST(self) -> None:
            if not self._gate("POST"):
                return
            path = self.path.split("?")[0]
            body = self._body()
            if body is None:
                return
            if path == "/mcp":
                resp = app.mcp(body)
                if resp is None:
                    self.send_response(202)
                    self.send_header("Content-Length", "0")
                    self.end_headers()
                else:
                    self._json(200, resp)
            elif path == "/v1/chat/completions":
                self._chat(body)
            else:
                self._err(404, "not found")

        def _chat(self, body: dict[str, Any]) -> None:
            stream = bool(body.get("stream"))
            try:
                lock = app.gpu_lock()
                lock.__enter__()
            except GpuBusy as e:
                self._err(503, f"GPU busy, nothing ran: {e}")
                return
            try:
                gen = app.chat_events(body)
                first = next(gen)                                # validates the request before any header is sent
                if not stream:
                    self._json(200, collapse([first] + list(gen)))
                    return
                self.send_response(200)
                self.send_header("Content-Type", "text/event-stream")
                self.send_header("Cache-Control", "no-cache")
                self.send_header("Connection", "close")
                self._cors()
                self.end_headers()
                self.wfile.write(sse(first))
                self.wfile.flush()
                for ch in gen:
                    self.wfile.write(sse(ch))
                    self.wfile.flush()
                self.wfile.write(sse("[DONE]"))
                self.wfile.flush()
            except (ValueError, TypeError) as e:
                self._err(400, str(e))
            except (BrokenPipeError, ConnectionResetError):
                pass
            finally:
                lock.__exit__(None, None, None)

    return HTTPServer((host, port), Handler)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="prime_serve", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("serve")
    s.add_argument("--port", type=int, default=PORT)
    s.add_argument("--preload", action="store_true", help="load the medium at start (holds the GPU lock while loading)")
    sub.add_parser("token")
    a = ap.parse_args(argv)
    if a.cmd == "token":
        print(load_or_create_token())
        return 0
    app = PrimeApp()
    if a.preload:
        with app.gpu_lock():
            app.medium.load()
    srv = make_server(app, HOST, a.port)
    print(f"prime-serve on http://{HOST}:{a.port}  model {MODEL_ID}  (medium {MEDIUM_REPO})", flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
