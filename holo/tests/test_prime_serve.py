"""Tests for holo/prime_serve.py (hub #231). No MLX, no GPU: the medium and the 3D model are fakes."""
from __future__ import annotations

import json
import os
import threading
import http.client
from pathlib import Path

import pytest

from holo import prime_serve as ps

TOKEN = "test-token-0123456789"


# ---------------------------------------------------------------- pure helpers
def test_check_request_host_origin_token():
    h = {"host": "127.0.0.1:8770"}
    assert ps.check_request("GET", "/v1/models", h, 8770, TOKEN) == (0, "")
    assert ps.check_request("GET", "/v1/models", {"host": "localhost:8770"}, 8770, TOKEN)[0] == 0
    assert ps.check_request("GET", "/v1/models", {"host": "evil.example:8770"}, 8770, TOKEN)[0] == 403      # DNS rebinding
    assert ps.check_request("GET", "/v1/models", {**h, "origin": "https://evil.example"}, 8770, TOKEN)[0] == 403
    assert ps.check_request("GET", "/v1/models", {**h, "origin": "tauri://localhost"}, 8770, TOKEN)[0] == 0
    assert ps.check_request("POST", "/mcp", h, 8770, TOKEN)[0] == 401
    assert ps.check_request("POST", "/mcp", {**h, "authorization": "Bearer wrong"}, 8770, TOKEN)[0] == 401
    assert ps.check_request("POST", "/mcp", {**h, "authorization": f"Bearer {TOKEN}"}, 8770, TOKEN)[0] == 0


def test_streamer_holds_back_partial_tool_tag_and_parses_calls():
    s = ps.ToolCallStreamer()
    out = "".join(s.feed(p) for p in ["Let me ", "check.<tool", "_call>\n{\"name\": \"prime_state\", ", "\"arguments\": {}}\n</tool_call>"])
    assert out == "Let me check."
    tail, calls = s.finish()
    assert tail == "" and calls == [{"name": "prime_state", "arguments": {}}]


def test_streamer_plain_text_passes_through_including_lone_angle_bracket():
    s = ps.ToolCallStreamer()
    out = "".join(s.feed(p) for p in ["a < b and ", "<to", "day> is fine"])
    tail, calls = s.finish()
    assert out + tail == "a < b and <today> is fine" and calls == []


def test_parse_tool_calls_keeps_invalid_block_as_text():
    text, calls = ps.parse_tool_calls("x <tool_call>{not json}</tool_call> y")
    assert calls == [] and "<tool_call>{not json}</tool_call>" in text
    text, calls = ps.parse_tool_calls('<tool_call>{"name": "a", "arguments": {"q": 1}}</tool_call><tool_call>{"name": "b"}</tool_call>')
    assert [c["name"] for c in calls] == ["a", "b"] and calls[1]["arguments"] == {} and text == ""


def test_unclosed_final_tool_call_is_accepted_only_when_its_json_is_whole():
    # seen live on 2026-12-04: the medium ended right after the JSON, without </tool_call>
    text, calls = ps.parse_tool_calls('<tool_call>\n{"name": "prime_record_search", "arguments": {"query": "stress"}}')
    assert text == "" and calls == [{"name": "prime_record_search", "arguments": {"query": "stress"}}]
    text, calls = ps.parse_tool_calls('<tool_call>\n{"name": "prime_record_se')
    assert calls == [] and text.startswith("<tool_call>")
    s = ps.ToolCallStreamer()
    assert s.feed('<tool_call>\n{"name": "a", "arguments": {}}') == ""
    assert s.finish() == ("", [{"name": "a", "arguments": {}}])


def test_prepare_messages_preamble_first_and_arguments_decoded():
    msgs = [{"role": "system", "content": "Kin system prompt"}, {"role": "user", "content": [{"type": "text", "text": "hi"}]},
            {"role": "assistant", "content": None, "tool_calls": [{"id": "c1", "type": "function",
                                                                   "function": {"name": "t", "arguments": "{\"a\": 2}"}}]},
            {"role": "tool", "tool_call_id": "c1", "content": "ok"}]
    out = ps.prepare_messages(msgs, "PREAMBLE")
    assert out[0]["content"].startswith("PREAMBLE\n\nKin system prompt")
    assert out[1]["content"] == "hi" and out[2]["content"] == ""
    assert out[2]["tool_calls"][0]["function"]["arguments"] == {"a": 2}
    assert ps.prepare_messages([{"role": "user", "content": "q"}], "P")[0] == {"role": "system", "content": "P"}


def test_preamble_names_the_medium_and_uses_lessons():
    p = ps.prime_preamble({"key": {"verified_lessons": ["one", "two"]}})
    assert ps.MEDIUM_REPO in p and "- two" in p


def test_record_search_ranks_and_limits():
    ev = [{"seq": 1, "event_type": "doc_verified", "payload": {"topic": "glass stress"}},
          {"seq": 2, "event_type": "user_correction", "payload": {"note": "stress stress"}},
          {"seq": 3, "event_type": "other", "payload": {}}]
    r = ps.record_search(ev, "stress", limit=5)
    assert [x["seq"] for x in r] == [2, 1]


# ---------------------------------------------------------------- GPU lock
def test_gpu_lock_refuses_when_another_live_process_holds_it(tmp_path: Path):
    lock = tmp_path / "gpu.lock"
    lock.write_text(json.dumps({"agent": "someone-else", "pid": os.getppid(), "task_id": 1, "acquired_at": "x"}))
    with pytest.raises(ps.GpuBusy):
        with ps.GpuLock(lock_path=lock):
            pass
    assert json.loads(lock.read_text())["agent"] == "someone-else"          # never forced


def test_gpu_lock_acquires_and_releases(tmp_path: Path):
    lock = tmp_path / "gpu.lock"
    with ps.GpuLock(lock_path=lock):
        assert json.loads(lock.read_text())["agent"] == ps.GPU_AGENT
    assert not lock.exists()


# ---------------------------------------------------------------- server with fakes
class FakeMedium:
    loaded = True

    def __init__(self, pieces):
        self.pieces = pieces
        self.seen = None

    def stream(self, messages, tools, max_tokens, temperature):
        self.seen = (messages, tools)
        for i, p in enumerate(self.pieces, 1):
            yield p, i


class FakeInnerEye:
    def families(self):
        return {"seen": ["box_csg"], "held_out": ["dovetail_interlock"]}

    def listen(self, family, seed, chamber=None):
        if family != "box_csg":
            raise ValueError("unknown family")
        return {"family": family, "seed": seed, "iou_per_step": [0.1, 0.5], "frames_uint8_b64": ["AA=="]}


class NullLock:
    def __enter__(self):
        return self

    def __exit__(self, *a):
        return None


class BusyLock:
    def __enter__(self):
        raise ps.GpuBusy("held by trainer")

    def __exit__(self, *a):
        return None


def make_app(tmp_path: Path, pieces, lock=NullLock):
    rec = tmp_path / "score.jsonl"
    rec.write_text(json.dumps({"seq": 1, "hash": "h1", "event_type": "doc_verified", "payload": {"topic": "stress"}}) + "\n")
    chord = tmp_path / "prime.chord"
    chord.write_text(json.dumps({"schema": "prime-chord/v1", "score_tip_hash": "h1", "key": {"verified_lessons": ["be brief"]}}))
    return ps.PrimeApp(medium=FakeMedium(pieces), inner_eye=FakeInnerEye(), gpu_lock=lock, record_path=rec, chord_path=chord)


@pytest.fixture
def serve():
    servers = []

    def start(app):
        srv = ps.make_server(app, "127.0.0.1", 0, token=TOKEN)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        servers.append(srv)
        return srv.server_port

    yield start
    for s in servers:
        s.shutdown()
        s.server_close()


def req(port, method, path, body=None, headers=None):
    c = http.client.HTTPConnection("127.0.0.1", port, timeout=10)
    h = {"Content-Type": "application/json", **(headers or {})}
    c.request(method, path, body=None if body is None else json.dumps(body), headers=h)
    r = c.getresponse()
    data = r.read().decode()
    return r.status, dict(r.getheaders()), data


def test_models_lists_one_tool_capable_id(tmp_path, serve):
    port = serve(make_app(tmp_path, []))
    st, _, data = req(port, "GET", "/v1/models")
    ids = [m["id"] for m in json.loads(data)["data"]]
    assert st == 200 and ids == [ps.MODEL_ID] and ids[0].startswith("qwen3")     # Kin flags qwen3* as tool-capable


def test_streamed_chat_with_tool_call_matches_kin_parser(tmp_path, serve):
    pieces = ["Checking", " now.", "<tool_call>\n{\"name\": \"local_hub_status\", \"arguments\": {\"x\": 1}}\n</tool_call>"]
    app = make_app(tmp_path, pieces)
    port = serve(app)
    body = {"model": ps.MODEL_ID, "stream": True, "messages": [{"role": "user", "content": "hi"}],
            "tools": [{"type": "function", "function": {"name": "local_hub_status", "parameters": {"type": "object"}}}]}
    st, hdr, data = req(port, "POST", "/v1/chat/completions", body, {"Origin": "tauri://localhost"})
    assert st == 200 and hdr["Content-Type"] == "text/event-stream" and hdr.get("Access-Control-Allow-Origin") == "tauri://localhost"
    # parse exactly like Kin's engine.ts: data: lines, content deltas, indexed tool_call deltas
    content, acc, finish = "", {}, None
    for line in data.split("\n"):
        line = line.strip()
        if not line.startswith("data:") or line[5:].strip() == "[DONE]":
            continue
        ch = json.loads(line[5:])
        d = ch["choices"][0]["delta"]
        content += d.get("content") or ""
        for c in d.get("tool_calls") or []:
            e = acc.setdefault(c["index"], {"name": "", "args": ""})
            e["name"] = c["function"]["name"] or e["name"]
            e["args"] += c["function"]["arguments"]
        finish = ch["choices"][0]["finish_reason"] or finish
    assert content == "Checking now." and finish == "tool_calls"
    assert acc[0]["name"] == "local_hub_status" and json.loads(acc[0]["args"]) == {"x": 1}
    assert data.rstrip().endswith("data: [DONE]")
    sys_msg = app.medium.seen[0][0]["content"]
    assert ps.MEDIUM_REPO in sys_msg and "be brief" in sys_msg
    assert app.turns[-1]["tool_calls_requested"] == ["local_hub_status"]


def test_non_streamed_chat(tmp_path, serve):
    port = serve(make_app(tmp_path, ["Hello", " there"]))
    st, _, data = req(port, "POST", "/v1/chat/completions", {"messages": [{"role": "user", "content": "hi"}]})
    r = json.loads(data)
    assert st == 200 and r["choices"][0]["message"]["content"] == "Hello there" and r["choices"][0]["finish_reason"] == "stop"
    assert r["system_fingerprint"] == ps.MEDIUM_REPO


def test_chat_refused_when_gpu_busy_and_bad_requests(tmp_path, serve):
    port = serve(make_app(tmp_path, ["x"], lock=BusyLock))
    st, _, data = req(port, "POST", "/v1/chat/completions", {"messages": [{"role": "user", "content": "hi"}]})
    assert st == 503 and "nothing ran" in data
    port2 = serve(make_app(tmp_path, ["x"]))
    assert req(port2, "POST", "/v1/chat/completions", {"messages": []})[0] == 400


def test_foreign_origin_gets_no_answer_and_no_cors(tmp_path, serve):
    port = serve(make_app(tmp_path, ["x"]))
    st, hdr, _ = req(port, "POST", "/v1/chat/completions", {"messages": [{"role": "user", "content": "hi"}]},
                     {"Origin": "https://evil.example"})
    assert st == 403 and "Access-Control-Allow-Origin" not in hdr
    st, hdr, _ = req(port, "OPTIONS", "/v1/chat/completions", headers={"Origin": "https://kin-beta.lovable.app"})
    assert st == 204 and hdr["Access-Control-Allow-Private-Network"] == "true"


def test_mcp_needs_token_and_runs_tools(tmp_path, serve):
    app = make_app(tmp_path, [])
    port = serve(app)
    call = {"jsonrpc": "2.0", "id": 1, "method": "tools/list"}
    assert req(port, "POST", "/mcp", call)[0] == 401
    auth = {"Authorization": f"Bearer {TOKEN}"}
    names = [t["name"] for t in json.loads(req(port, "POST", "/mcp", call, auth)[2])["result"]["tools"]]
    assert names == ["prime_inner_eye", "prime_record_search", "prime_state"]
    r = json.loads(req(port, "POST", "/mcp", {"jsonrpc": "2.0", "id": 2, "method": "tools/call",
                                              "params": {"name": "prime_inner_eye", "arguments": {"family": "box_csg", "seed": 3}}}, auth)[2])
    out = json.loads(r["result"]["content"][0]["text"])
    assert r["result"]["isError"] is False and out["iou_per_step"] == [0.1, 0.5] and "frames_uint8_b64" not in out
    r = json.loads(req(port, "POST", "/mcp", {"jsonrpc": "2.0", "id": 3, "method": "tools/call",
                                              "params": {"name": "prime_inner_eye", "arguments": {"family": "nope"}}}, auth)[2])
    assert r["result"]["isError"] is True
    r = json.loads(req(port, "POST", "/mcp", {"jsonrpc": "2.0", "id": 4, "method": "tools/call",
                                              "params": {"name": "prime_record_search", "arguments": {"query": "stress"}}}, auth)[2])
    assert json.loads(r["result"]["content"][0]["text"])["matches"][0]["seq"] == 1
    assert "error" in json.loads(req(port, "POST", "/mcp", {"jsonrpc": "2.0", "id": 5, "method": "tools/call",
                                                            "params": {"name": "rm_rf"}}, auth)[2])


def test_state_feed_reads_record_and_never_writes_it(tmp_path, serve):
    app = make_app(tmp_path, [])
    before = app.record_path.read_bytes()
    port = serve(app)
    app.call_tool("prime_inner_eye", {"family": "box_csg", "seed": 1})
    st, _, data = req(port, "GET", "/prime/state")
    s = json.loads(data)
    assert st == 200 and s["record"]["events"] == 1 and s["chord_matches_record"] is True
    assert s["record"]["written_by_this_server"] is False and s["inner_eye_last_run"]["frames_uint8_b64"] == ["AA=="]
    assert "Heart" in s["not_shown"]
    assert "frames_uint8_b64" not in json.loads(req(port, "GET", "/prime/state?frames=0")[2])["inner_eye_last_run"]
    assert app.record_path.read_bytes() == before


def test_inner_eye_tool_schema_lists_the_valid_families():
    app = ps.PrimeApp(medium=FakeMedium([]), inner_eye=FakeInnerEye(), gpu_lock=NullLock)
    eye = next(t for t in app.tools() if t["name"] == "prime_inner_eye")
    assert eye["inputSchema"]["properties"]["family"]["enum"] == ["box_csg", "dovetail_interlock"]
