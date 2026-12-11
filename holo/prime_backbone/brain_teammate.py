#!/usr/bin/env python3
"""PRIME Company Brain Hub Teammate — Phase 1 (`#471`, CPU-only, Zero Bloat).

Unifies the entire live Replicator + KARMA company corpus into ONE typed,
assumption-tracked SQLite proof-and-knowledge graph (`prime_brain.db`) paired
with a zero-NN, zero-drift frozen-anchor spherical manifold (`G_ii = 1`,
`< 1 ms` incremental settling, `0.0` drift on frozen anchors vs. global SVD
gauge shatter) and our `#464` BIRD + Inferon novelty gate.

Capabilities (100% deterministic CPU-only, zero GPU contention, zero USB touches):
  1. `sync`: Ingests `coordination/hub.db` (tasks, chat, events),
     `research/register.json`, `coordination/insights.json`,
     `coordination/system_constants.json`, sealed `*_receipt.json` files across
     all lanes, and every Lean 4 `theorem`/`lemma` declaration across Replicator
     and `../karma-is-all-you-need` (strictly skipping private intake paths).
  2. `ask "<query>"`: Hybrid exact-BM25 + zero-drift spherical manifold recall
     returning clickable repo paths, Lean theorems, receipt SHA-256s, and
     epistemic status tags (`LEAN_PROVED`, `RECEIPT_VERIFIED`, `FALSIFIED_NULL`).
  3. `audit`: Deterministic cross-lane blind-spot detector + first-pass pre-audit
     of `hub.db` tasks awaiting cross-vendor review (explicitly labeled
     `AUTOMATED_PRE_AUDIT` to preserve `INS-48` external sign-off).
  4. `benchmark-settling`: Measures sub-millisecond incremental spherical Lohe
     settling (`0.0` anchor Gram drift, `D_CS = 0`) vs. full-SVD recomputation.
  5. `watch-once [--post-hub]`: Reads recent hub messages, answers `@prime-brain`
     mentions, and gates proactive alerts via BIRD novelty (zero spam).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sqlite3
import subprocess
import sys
import time
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import numpy as np

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
KARMA_ROOT = REPO_ROOT.parent / "karma-is-all-you-need"
DEFAULT_BRAIN_DB = REPO_ROOT / "holo" / "runs" / "prime_brain.db"

PRIVATE_SUBSTRINGS = (
    "research/intake",
    "DISCLOSURE_CONTEXT",
    "private_terms",
    ".git/",
    "node_modules/",
    ".venv/",
    "__pycache__",
)

TOKEN_RE = re.compile(r"[a-zA-Z0-9#][a-zA-Z0-9_\-#]{1,42}")
CAMEL_SPLIT_RE = re.compile(r"[A-Z]?[a-z]+|[A-Z]+(?=[A-Z]|$)|\d+")
LEAN_DECL_RE = re.compile(r"^\s*(?:private\s+|protected\s+)?(theorem|lemma)\s+([A-Za-z0-9_']+)", re.M)
TASK_REF_RE = re.compile(r"#(\d{2,4})\b")
INSIGHT_REF_RE = re.compile(r"\bINS-(\d{2,3})\b")
RETIRED_DRIFT_RE = re.compile(r"\b(Ø224|224\s*[×x]\s*3\s*mm|r\s*=\s*109\s*mm)\b", re.I)

STOPWORDS = frozenset({
    "the", "and", "for", "that", "this", "with", "from", "are", "was", "were",
    "have", "has", "not", "but", "can", "into", "over", "only", "when", "then",
    "than", "each", "all", "its", "one", "two", "use", "using", "used", "will",
    "should", "must", "may", "also", "via", "per", "our", "your", "their", "they",
    "been", "being", "onto", "across", "about", "where", "which", "while", "what",
    "did", "does", "how", "why", "both", "between", "through", "after", "before",
    "under", "above", "below", "theorem", "lemma", "private", "protected", "by",
})


def _is_private(path_str: str) -> bool:
    norm = path_str.replace("\\", "/")
    return any(bad in norm for bad in PRIVATE_SUBSTRINGS)


def strip_lean_comments_and_strings(src: str) -> str:
    """Strip nested Lean `/- ... -/` block comments, `--` line comments, and string literals."""
    out: List[str] = []
    i = 0
    n = len(src)
    depth = 0
    in_str = False
    while i < n:
        ch = src[i]
        nxt = src[i + 1] if i + 1 < n else ""
        if in_str:
            if ch == "\\" and i + 1 < n:
                i += 2
                continue
            if ch == '"':
                in_str = False
            i += 1
            continue
        if depth > 0:
            if ch == "/" and nxt == "-":
                depth += 1
                i += 2
                continue
            if ch == "-" and nxt == "/":
                depth -= 1
                i += 2
                continue
            if ch == "\n":
                out.append("\n")
            i += 1
            continue
        if ch == "/" and nxt == "-":
            depth = 1
            i += 2
            continue
        if ch == "-" and nxt == "-":
            while i < n and src[i] != "\n":
                i += 1
            continue
        if ch == '"':
            in_str = True
            out.append(" ")
            i += 1
            continue
        out.append(ch)
        i += 1
    return "".join(out)


def lean_has_real_sorry(src: str) -> bool:
    """True iff actual Lean proof code (outside comments/strings) contains `sorry` or `admit`."""
    code = strip_lean_comments_and_strings(src)
    return bool(re.search(r"\b(sorry|admit)\b", code))


def _tokenize(text: str) -> List[str]:
    """Tokenize prose + split snake_case & camelCase identifiers for exact recall."""
    out: List[str] = []
    for m in TOKEN_RE.finditer(text):
        raw = m.group(0).strip("._-")
        low = raw.lower()
        if len(low) >= 2 and low not in STOPWORDS:
            out.append(low)
        # Split snake_case / hyphenated / camelCase sub-tokens
        if "_" in raw or "-" in raw or any(c.isupper() for c in raw[1:]):
            for seg in re.split(r"[_\-]+", raw):
                for part in CAMEL_SPLIT_RE.findall(seg):
                    pl = part.lower()
                    if len(pl) >= 2 and pl not in STOPWORDS and pl != low:
                        out.append(pl)
    return out


def _feature_bucket(token: str, dim: int) -> Tuple[int, float]:
    """Deterministic cross-process feature hash via blake2b (never Python hash())."""
    digest = hashlib.blake2b(token.encode("utf-8"), digest_size=8).digest()
    val = int.from_bytes(digest[:4], "little")
    sign = 1.0 if (digest[4] & 1) == 0 else -1.0
    return val % dim, sign


def _embed_text_sphere(text: str, dim: int = 128) -> np.ndarray:
    """Deterministic unit-sphere S^(d-1) embedding (G_ii = 1, D_CS = 0)."""
    vec = np.zeros(dim, dtype=np.float64)
    tokens = _tokenize(text)
    if not tokens:
        vec[0] = 1.0
        return vec
    counts = Counter(tokens)
    for tok, cnt in counts.items():
        idx, sign = _feature_bucket(tok, dim)
        w = (1.0 + math.log(float(cnt))) * (1.35 if ("_" in tok or tok.startswith("#") or tok.startswith("ins-")) else 1.0)
        vec[idx] += sign * w
    norm = float(np.linalg.norm(vec))
    if norm < 1e-12:
        vec[0] = 1.0
        return vec
    return vec / norm


def cauchy_schwarz_amplitude_defect(amplitudes: Sequence[float]) -> float:
    """Exact nonnegative Cauchy-Schwarz defect D_CS(r) = ||r||_2^2 / (||r||_1^2 / N) - 1."""
    arr = np.asarray(amplitudes, dtype=np.float64)
    if arr.size == 0:
        return 0.0
    l1 = float(np.sum(np.abs(arr)))
    if l1 < 1e-15:
        return 0.0
    l2_sq = float(np.sum(arr * arr))
    return max(0.0, (l2_sq / ((l1 * l1) / float(arr.size))) - 1.0)


@dataclass
class BrainNode:
    node_id: str
    kind: str  # TASK | LEAN_THEOREM | RECEIPT | INSIGHT | RESEARCH_ENTRY | CONSTANT
    title: str
    summary: str
    epistemic_status: str  # LEAN_PROVED | RECEIPT_VERIFIED | FALSIFIED_NULL | DOCUMENTED | PEER_REVIEW_PENDING | OPEN
    lane: str
    source_path: str
    sha256: str = ""
    meta_json: str = "{}"


@dataclass
class BrainEdge:
    src_id: str
    dst_id: str
    rel: str  # BACKED_BY_RECEIPT | PROVED_BY_LEAN | REFERENCES_TASK | REFERENCES_INSIGHT
    weight: float = 1.0
    evidence: str = ""


class ZeroDriftSphericalManifold:
    """Zero-NN, zero-drift incremental spherical oscillator index (`G_ii = 1`).

    Anchor vectors are frozen once admitted (protected collar `P_B`). New nodes
    settle onto `S^(d-1)` against their graph/lexical neighborhood via damped
    spherical Lohe updates in `< 1 ms` with **exact `0.0` drift** on every
    frozen anchor inner product `G_ij` (unlike full-SVD recomputation, which
    rotates/flips global eigenvectors and shatters frozen rotation keys).
    """

    def __init__(self, dim: int = 128) -> None:
        self.dim = int(dim)
        self.node_ids: List[str] = []
        self.id_to_idx: Dict[str, int] = {}
        self.vectors: np.ndarray = np.zeros((0, self.dim), dtype=np.float64)

    def fit_anchors(self, items: Sequence[Tuple[str, str]]) -> None:
        self.node_ids = [nid for nid, _ in items]
        self.id_to_idx = {nid: i for i, nid in enumerate(self.node_ids)}
        if not items:
            self.vectors = np.zeros((0, self.dim), dtype=np.float64)
            return
        self.vectors = np.vstack([_embed_text_sphere(txt, self.dim) for _, txt in items])

    def anchor_gram(self, limit: int = 48) -> np.ndarray:
        n = min(limit, self.vectors.shape[0])
        if n == 0:
            return np.zeros((0, 0), dtype=np.float64)
        sub = self.vectors[:n]
        return np.einsum("ik,jk->ij", sub, sub, optimize=True)

    def settle_new_node(
        self,
        node_id: str,
        text: str,
        neighbor_ids: Sequence[str] = (),
        steps: int = 6,
        coupling: float = 0.28,
    ) -> Tuple[np.ndarray, float]:
        """Settle a single new node onto S^(d-1) with ZERO mutation of frozen anchors."""
        t0 = time.perf_counter()
        x = _embed_text_sphere(text, self.dim).copy()
        nbr_vecs = [self.vectors[self.id_to_idx[nid]] for nid in neighbor_ids if nid in self.id_to_idx]
        if nbr_vecs:
            nbr_mean = np.mean(np.vstack(nbr_vecs), axis=0)
            nm = float(np.linalg.norm(nbr_mean))
            if nm > 1e-12:
                nbr_mean = nbr_mean / nm
                for _ in range(steps):
                    proj = nbr_mean - float(np.dot(x, nbr_mean)) * x
                    x = x + coupling * proj
                    x = x / max(1e-12, float(np.linalg.norm(x)))
        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        if node_id in self.id_to_idx:
            self.vectors[self.id_to_idx[node_id]] = x
        else:
            self.id_to_idx[node_id] = len(self.node_ids)
            self.node_ids.append(node_id)
            if self.vectors.shape[0] == 0:
                self.vectors = x.reshape(1, -1)
            else:
                self.vectors = np.vstack([self.vectors, x.reshape(1, -1)])
        return x, elapsed_ms

    def query(self, text: str, top_k: int = 8) -> List[Tuple[str, float]]:
        if self.vectors.shape[0] == 0:
            return []
        q = _embed_text_sphere(text, self.dim)
        scores = np.einsum("ij,j->i", self.vectors, q, optimize=True)
        k = min(top_k, scores.shape[0])
        top_idx = np.argpartition(-scores, k - 1)[:k]
        top_idx = top_idx[np.argsort(-scores[top_idx])]
        return [(self.node_ids[int(i)], float(scores[int(i)])) for i in top_idx]


class PrimeBrainTeammate:
    """Company Brain hub teammate backed by SQLite + Zero-Drift Spherical Manifold + BM25."""

    def __init__(
        self,
        repo_root: Path = REPO_ROOT,
        karma_root: Path = KARMA_ROOT,
        db_path: Path = DEFAULT_BRAIN_DB,
        dim: int = 128,
    ) -> None:
        self.repo_root = Path(repo_root)
        self.karma_root = Path(karma_root)
        self.db_path = Path(db_path)
        self.dim = int(dim)
        self.manifold = ZeroDriftSphericalManifold(dim=self.dim)
        self.nodes: Dict[str, BrainNode] = {}
        self.edges: List[BrainEdge] = []
        self._doc_tf: Dict[str, Counter] = {}
        self._df: Counter = Counter()
        self._avgdl: float = 1.0
        self._init_db()

    def _init_db(self) -> None:
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        with sqlite3.connect(self.db_path) as con:
            con.execute("""
                CREATE TABLE IF NOT EXISTS nodes (
                    node_id TEXT PRIMARY KEY,
                    kind TEXT NOT NULL,
                    title TEXT NOT NULL,
                    summary TEXT NOT NULL,
                    epistemic_status TEXT NOT NULL,
                    lane TEXT NOT NULL,
                    source_path TEXT NOT NULL,
                    sha256 TEXT NOT NULL,
                    meta_json TEXT NOT NULL
                )
            """)
            con.execute("""
                CREATE TABLE IF NOT EXISTS edges (
                    src_id TEXT NOT NULL,
                    dst_id TEXT NOT NULL,
                    rel TEXT NOT NULL,
                    weight REAL NOT NULL,
                    evidence TEXT NOT NULL,
                    PRIMARY KEY (src_id, dst_id, rel)
                )
            """)
            con.execute("""
                CREATE TABLE IF NOT EXISTS sync_meta (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL
                )
            """)

    def _add_node(self, node: BrainNode) -> None:
        self.nodes[node.node_id] = node

    def _add_edge(self, edge: BrainEdge) -> None:
        if edge.src_id != edge.dst_id:
            self.edges.append(edge)

    def _rebuild_indices(self) -> None:
        ordered = sorted(self.nodes.values(), key=lambda x: x.node_id)
        self._doc_tf.clear()
        self._df.clear()
        total_len = 0
        sphere_items: List[Tuple[str, str]] = []
        for n in ordered:
            blob = f"{n.title} {n.title} {n.summary} {n.lane} {n.kind}"
            sphere_items.append((n.node_id, blob))
            toks = _tokenize(blob)
            tf = Counter(toks)
            self._doc_tf[n.node_id] = tf
            total_len += len(toks)
            for t in tf:
                self._df[t] += 1
        self._avgdl = float(total_len) / max(1, len(ordered))
        self.manifold.fit_anchors(sphere_items)

    def sync(self) -> Dict[str, Any]:
        """Ingest live company corpus into SQLite + fit zero-drift spherical manifold."""
        t0 = time.perf_counter()
        self.nodes.clear()
        self.edges.clear()

        counts = {
            "tasks": 0,
            "chat_messages_scanned": 0,
            "task_events_scanned": 0,
            "insights": 0,
            "research_entries": 0,
            "constants": 0,
            "receipts": 0,
            "lean_files": 0,
            "lean_theorems": 0,
            "lean_sorry_files": 0,
        }

        # 1. Ingest hub.db
        hub_db = self.repo_root / "coordination" / "hub.db"
        if hub_db.exists():
            with sqlite3.connect(hub_db) as hcon:
                hcon.row_factory = sqlite3.Row
                for row in hcon.execute("SELECT * FROM tasks ORDER BY id"):
                    counts["tasks"] += 1
                    tid = int(row["id"])
                    nid = f"task:{tid}"
                    status = str(row["status"] or "")
                    rev = str(row["review_status"] or "")
                    ep = "PEER_REVIEW_PENDING" if (row["peer_review_required"] and rev != "pass") else (
                        "RECEIPT_VERIFIED" if status == "done" else "OPEN"
                    )
                    title = str(row["title"] or "")
                    details = str(row["details"] or "")
                    receipt = str(row["receipt"] or "")
                    if "clean_null" in details.lower() or "falsified" in title.lower():
                        ep = "FALSIFIED_NULL"
                    meta = {
                        "task_id": tid,
                        "status": status,
                        "owner": row["owner"] or "",
                        "priority": row["priority"] or "",
                        "peer_review_required": bool(row["peer_review_required"]),
                        "review_status": rev,
                        "receipt": receipt,
                        "files_csv": row["files_csv"] or "",
                    }
                    self._add_node(BrainNode(
                        node_id=nid,
                        kind="TASK",
                        title=f"#{tid} {title}",
                        summary=(details[:600] + (" | receipt: " + receipt[:240] if receipt else "")).strip(),
                        epistemic_status=ep,
                        lane=str(row["lane"] or "general"),
                        source_path="coordination/hub.db",
                        meta_json=json.dumps(meta, sort_keys=True),
                    ))
                    for ref in set(TASK_REF_RE.findall(title + " " + details)):
                        if int(ref) != tid:
                            self._add_edge(BrainEdge(nid, f"task:{int(ref)}", "REFERENCES_TASK", 1.0, "hub.tasks"))
                    for ins_num in set(INSIGHT_REF_RE.findall(title + " " + details + " " + str(row["insight_id"] or ""))):
                        self._add_edge(BrainEdge(nid, f"insight:INS-{ins_num}", "REFERENCES_INSIGHT", 1.0, "hub.tasks"))

                counts["chat_messages_scanned"] = int(hcon.execute("SELECT COUNT(*) FROM chat_messages").fetchone()[0])
                counts["task_events_scanned"] = int(hcon.execute("SELECT COUNT(*) FROM task_events").fetchone()[0])

        # 2. Ingest coordination/insights.json
        ins_path = self.repo_root / "coordination" / "insights.json"
        if ins_path.exists():
            ins_data = json.loads(ins_path.read_text(encoding="utf-8"))
            items = ins_data.get("insights", []) if isinstance(ins_data, dict) else ins_data
            for item in items:
                iid = str(item.get("id") or "")
                if not iid:
                    continue
                counts["insights"] += 1
                nid = f"insight:{iid}"
                self._add_node(BrainNode(
                    node_id=nid,
                    kind="INSIGHT",
                    title=f"{iid}: {item.get('title', '')}",
                    summary=str(item.get("summary") or item.get("statement") or "")[:600],
                    epistemic_status=str(item.get("status") or "DOCUMENTED").upper(),
                    lane="insights",
                    source_path="coordination/insights.json",
                    meta_json=json.dumps({"id": iid, "lanes": item.get("lanes", [])}, sort_keys=True),
                ))

        # 3. Ingest research/register.json
        reg_path = self.repo_root / "research" / "register.json"
        if reg_path.exists():
            reg_data = json.loads(reg_path.read_text(encoding="utf-8"))
            for entry in reg_data.get("entries", []):
                rid = str(entry.get("id") or "")
                if not rid:
                    continue
                counts["research_entries"] += 1
                nid = f"research:{rid}"
                summary = " ".join(
                    str(entry.get(k) or "") for k in ("summary", "notes", "relevance", "decision", "url")
                ).strip()[:600]
                self._add_node(BrainNode(
                    node_id=nid,
                    kind="RESEARCH_ENTRY",
                    title=f"{rid}: {entry.get('title', '')}",
                    summary=summary,
                    epistemic_status=str(entry.get("epistemic_tag") or entry.get("status") or "DOCUMENTED").upper(),
                    lane="research",
                    source_path="research/register.json",
                    meta_json=json.dumps({"id": rid, "url": entry.get("url", "")}, sort_keys=True),
                ))

        # 4. Ingest coordination/system_constants.json
        const_path = self.repo_root / "coordination" / "system_constants.json"
        if const_path.exists():
            cdata = json.loads(const_path.read_text(encoding="utf-8"))
            for sec_key, sec_val in cdata.items():
                if isinstance(sec_val, dict):
                    counts["constants"] += 1
                    nid = f"const:{sec_key}"
                    self._add_node(BrainNode(
                        node_id=nid,
                        kind="CONSTANT",
                        title=f"system_constants.{sec_key}",
                        summary=json.dumps(sec_val, sort_keys=True)[:500],
                        epistemic_status="DOCUMENTED",
                        lane="canon",
                        source_path="coordination/system_constants.json",
                    ))

        # 5. Ingest sealed *_receipt.json files across active lanes
        receipt_roots = [
            ("pnp", self.repo_root / "holo" / "runs" / "bill_and_ted"),
            ("pnp", self.repo_root / "holo" / "rsi_prime" / "runs"),
            ("pnp", self.repo_root / "holo" / "project_logos" / "runs"),
            ("hardware", self.repo_root / "holo" / "pot_hardware_lab"),
        ]
        for lane, rdir in receipt_roots:
            if not rdir.exists():
                continue
            for rp in sorted(rdir.glob("*receipt*.json")):
                rel = str(rp.relative_to(self.repo_root))
                if _is_private(rel):
                    continue
                try:
                    raw = rp.read_bytes()
                    doc = json.loads(raw)
                except Exception:
                    continue
                counts["receipts"] += 1
                file_sha = hashlib.sha256(raw).hexdigest()
                sci_sha = str(doc.get("science_sha256") or file_sha)
                nid = f"receipt:{rp.name}"
                ep = "FALSIFIED_NULL" if doc.get("clean_null") is True else "RECEIPT_VERIFIED"
                summary_bits = [
                    f"schema={doc.get('schema', '')}",
                    f"science_sha256={sci_sha[:16]}",
                    f"task={doc.get('hub_task', doc.get('task_id', ''))}",
                ]
                self._add_node(BrainNode(
                    node_id=nid,
                    kind="RECEIPT",
                    title=rp.name,
                    summary=" | ".join(summary_bits),
                    epistemic_status=ep,
                    lane=lane,
                    source_path=rel,
                    sha256=sci_sha,
                    meta_json=json.dumps({"file_sha256": file_sha, "science_sha256": sci_sha}, sort_keys=True),
                ))
                for tm in set(TASK_REF_RE.findall(str(doc.get("task_id", "")) + " #" + str(doc.get("hub_task", "")))):
                    self._add_edge(BrainEdge(f"task:{int(tm)}", nid, "BACKED_BY_RECEIPT", 1.0, rel))
                m_file = re.search(r"_(\d{3})_receipt", rp.name)
                if m_file:
                    self._add_edge(BrainEdge(f"task:{int(m_file.group(1))}", nid, "BACKED_BY_RECEIPT", 1.0, rel))

        # 6. Ingest ALL Lean 4 theorems across Replicator + KARMA (comment-aware zero-sorry audit)
        lean_dirs: List[Tuple[str, Path, Path]] = [
            ("prime", self.repo_root / "holo" / "bill_and_ted" / "lean", self.repo_root),
            ("logos", self.repo_root / "holo" / "project_logos" / "lean", self.repo_root),
            ("logos_key", self.repo_root / "holo" / "prime_logos_key", self.repo_root),
        ]
        if (self.karma_root / "papers" / "lean").exists():
            lean_dirs.append(("karma_eml", self.karma_root / "papers" / "lean", self.karma_root.parent))

        seen_lean_files = set()
        for lane, ldir, base in lean_dirs:
            if not ldir.exists():
                continue
            for lp in sorted(ldir.rglob("*.lean")):
                rpath = str(lp.resolve())
                if rpath in seen_lean_files or _is_private(rpath) or ".lake/" in rpath or "/.build/" in rpath:
                    continue
                seen_lean_files.add(rpath)
                try:
                    txt = lp.read_text(encoding="utf-8", errors="ignore")
                except Exception:
                    continue
                counts["lean_files"] += 1
                has_sorry = lean_has_real_sorry(txt)
                if has_sorry:
                    counts["lean_sorry_files"] += 1
                rel_disp = str(lp.relative_to(base))
                for m in LEAN_DECL_RE.finditer(txt):
                    kind_kw, name = m.group(1), m.group(2)
                    line_no = txt.count("\n", 0, m.start()) + 1
                    counts["lean_theorems"] += 1
                    nid = f"lean:{lp.stem}.{name}"
                    snippet = re.sub(r"\s+", " ", txt[m.start(): m.start() + 260]).strip()
                    self._add_node(BrainNode(
                        node_id=nid,
                        kind="LEAN_THEOREM",
                        title=f"{lp.stem}.{name}",
                        summary=f"{kind_kw} @ {rel_disp}#L{line_no}: {snippet[:220]}",
                        epistemic_status="OPEN" if has_sorry else "LEAN_PROVED",
                        lane=lane,
                        source_path=f"{rel_disp}#L{line_no}",
                        meta_json=json.dumps({"file": rel_disp, "line": line_no, "has_sorry": has_sorry}, sort_keys=True),
                    ))

        # 7. Persist to SQLite atomically
        with sqlite3.connect(self.db_path) as con:
            con.execute("DELETE FROM nodes")
            con.execute("DELETE FROM edges")
            con.executemany(
                "INSERT OR REPLACE INTO nodes VALUES (?,?,?,?,?,?,?,?,?)",
                [
                    (
                        n.node_id, n.kind, n.title, n.summary,
                        n.epistemic_status, n.lane, n.source_path, n.sha256, n.meta_json,
                    )
                    for n in self.nodes.values()
                ],
            )
            con.executemany(
                "INSERT OR IGNORE INTO edges VALUES (?,?,?,?,?)",
                [(e.src_id, e.dst_id, e.rel, e.weight, e.evidence) for e in self.edges],
            )
            con.execute(
                "INSERT OR REPLACE INTO sync_meta VALUES ('counts', ?)",
                (json.dumps(counts, sort_keys=True),),
            )

        # 8. Fit deterministic BM25 + zero-drift spherical manifold
        self._rebuild_indices()

        return {
            "elapsed_s": round(time.perf_counter() - t0, 3),
            "total_nodes": len(self.nodes),
            "total_edges": len(self.edges),
            "manifold_dim": self.dim,
            "counts": counts,
        }

    def load_from_db(self) -> int:
        self.nodes.clear()
        self.edges.clear()
        with sqlite3.connect(self.db_path) as con:
            for row in con.execute("SELECT * FROM nodes"):
                n = BrainNode(*row)
                self.nodes[n.node_id] = n
            for row in con.execute("SELECT * FROM edges"):
                self.edges.append(BrainEdge(*row))
        self._rebuild_indices()
        return len(self.nodes)

    def _bm25_scores(self, q_toks: Sequence[str]) -> Dict[str, float]:
        n_docs = max(1, len(self._doc_tf))
        k1 = 1.5
        b = 0.75
        out: Dict[str, float] = {}
        uniq_q = list(dict.fromkeys(q_toks))
        for nid, tf in self._doc_tf.items():
            dl = sum(tf.values())
            score = 0.0
            for t in uniq_q:
                f = tf.get(t, 0)
                if f <= 0:
                    continue
                df = self._df.get(t, 0)
                idf = math.log(1.0 + (n_docs - df + 0.5) / (df + 0.5))
                score += idf * (f * (k1 + 1.0)) / (f + k1 * (1.0 - b + b * dl / self._avgdl))
            if score > 0.0:
                out[nid] = score
        return out

    def ask(self, query: str, top_k: int = 8) -> List[Dict[str, Any]]:
        """Hybrid exact-ID + BM25 + zero-drift spherical manifold query."""
        if not self.nodes and self.db_path.exists():
            self.load_from_db()

        q_toks = _tokenize(query)
        bm25 = self._bm25_scores(q_toks)
        bm25_max = max(bm25.values()) if bm25 else 1.0

        scored: Dict[str, float] = {}
        for nid, bsc in bm25.items():
            scored[nid] = 1.35 * (bsc / bm25_max)

        # Exact task / insight ID boost
        for tnum in TASK_REF_RE.findall(query):
            nid = f"task:{int(tnum)}"
            if nid in self.nodes:
                scored[nid] = scored.get(nid, 0.0) + 2.5
        for inum in INSIGHT_REF_RE.findall(query):
            nid = f"insight:INS-{inum}"
            if nid in self.nodes:
                scored[nid] = scored.get(nid, 0.0) + 2.5

        # Add zero-drift spherical manifold semantic geometry score
        for nid, sim in self.manifold.query(query, top_k=max(top_k * 4, 32)):
            scored[nid] = scored.get(nid, 0.0) + 0.65 * max(0.0, sim)

        ranked = sorted(scored.items(), key=lambda kv: (-kv[1], kv[0]))[:top_k]
        results = []
        for nid, sc in ranked:
            n = self.nodes[nid]
            results.append({
                "node_id": n.node_id,
                "kind": n.kind,
                "score": round(sc, 4),
                "epistemic_status": n.epistemic_status,
                "lane": n.lane,
                "title": n.title,
                "source_path": n.source_path,
                "sha256": n.sha256[:16] if n.sha256 else "",
                "summary": n.summary[:220],
            })
        return results

    def detect_cross_lane_blind_spots(self) -> List[Dict[str, Any]]:
        """Scan cross-lane synthesis docs for missing verified PRIME/POT/EML/Logos anchors."""
        alerts: List[Dict[str, Any]] = []
        checks = [
            (
                "do_we_think_p_equals_np.html",
                self.karma_root / "papers" / "do_we_think_p_equals_np.html",
                [
                    ("PRIME #464 CRBC & Live Diffo", ["CRBC", "#464", "sat3", "LogosDnaSemiosisTheseus"]),
                    ("POT Live Hardware Shots (4,535 cum.)", ["POT", "2,942", "4,535", "51835da1"]),
                    ("PRIME #460 Inferons & #464 Hopf+BIRD Observer", ["inferon", "Hopf", "BIRD", "#460"]),
                    ("PRIME #440/#444 Dyck-1 Meta-Type Transition", ["Dyck", "Hankel", "#444"]),
                ],
            ),
            (
                "coordination/PRIME_ENGINEERING_HANDBOOK.md",
                self.repo_root / "coordination" / "PRIME_ENGINEERING_HANDBOOK.md",
                [
                    ("POT Sec 14 Dual-Use Rung-0 (4,535 shots)", ["3245fbb1", "4,535", "Section 14"]),
                    ("EML Gen XXXV #467 Mesoscopic/Lazy REMOVE", ["ad2e51be", "MesoscopicPresenceLazyRemove"]),
                    ("EML Gen XXXVI #468 Conflict-Core Complex SP", ["63bd7351", "ConflictCoreLoopBindingComplexSP"]),
                    ("do_we_think_p_equals_np Sec 8.1-8.4 Schur/Maj3/CS", ["Maj_3", "Cauchy-Schwarz", "Schur self-energy"]),
                ],
            ),
        ]
        for label, fpath, anchor_specs in checks:
            if not fpath.exists():
                continue
            low = fpath.read_text(encoding="utf-8", errors="ignore").lower()
            for anchor_name, needles in anchor_specs:
                if not any(nd.lower() in low for nd in needles):
                    alerts.append({
                        "document": label,
                        "missing_anchor": anchor_name,
                        "checked_needles": needles,
                        "severity": "HIGH_CROSS_LANE_BLIND_SPOT",
                    })
        return alerts

    def audit_review_backlog(self, limit: int = 12) -> Dict[str, Any]:
        """Deterministic first-pass pre-audit of hub.db tasks awaiting cross-vendor review."""
        hub_db = self.repo_root / "coordination" / "hub.db"
        if not hub_db.exists():
            return {"total_pending_review": 0, "audited": []}
        audited: List[Dict[str, Any]] = []
        with sqlite3.connect(hub_db) as hcon:
            hcon.row_factory = sqlite3.Row
            rows = hcon.execute("""
                SELECT id, lane, title, owner, receipt
                FROM tasks
                WHERE status='done' AND peer_review_required=1 AND (review_status IS NULL OR review_status='' OR review_status='pending')
                ORDER BY id DESC
            """).fetchall()
            total_pending = len(rows)
            for r in rows[:limit]:
                receipt_str = str(r["receipt"] or "")
                parts = [p.strip() for p in receipt_str.split(",") if p.strip() and not p.strip().startswith(("PR#", "PagesRun#"))]
                existing = 0
                missing = []
                lean_sorry_hits = 0
                retired_drift_hits = 0
                for part in parts:
                    cand = (self.repo_root / part).resolve()
                    if cand.exists():
                        existing += 1
                        if cand.suffix == ".lean":
                            if lean_has_real_sorry(cand.read_text(encoding="utf-8", errors="ignore")):
                                lean_sorry_hits += 1
                        elif cand.suffix in (".md", ".json"):
                            mtxt = cand.read_text(encoding="utf-8", errors="ignore")[:20000]
                            if RETIRED_DRIFT_RE.search(mtxt) and "do not use" not in mtxt.lower() and "retired" not in mtxt.lower():
                                retired_drift_hits += 1
                    else:
                        missing.append(part)
                audited.append({
                    "task_id": int(r["id"]),
                    "lane": r["lane"],
                    "owner": r["owner"],
                    "title": str(r["title"])[:90],
                    "receipt_paths_checked": len(parts),
                    "receipt_paths_exist": existing,
                    "missing_paths": missing[:3],
                    "lean_sorry_hits": lean_sorry_hits,
                    "retired_drift_hits": retired_drift_hits,
                    "pre_audit_status": (
                        "AUTOMATED_PRE_AUDIT_PASS_AWAITING_CROSS_VENDOR_INS48"
                        if (len(parts) > 0 and not missing and lean_sorry_hits == 0 and retired_drift_hits == 0)
                        else "NEEDS_ATTENTION"
                    ),
                })
        return {
            "total_pending_review": total_pending,
            "audited_recent_count": len(audited),
            "note": "Automated pre-audit only; INS-48 external cross-vendor review sign-off remains mandatory.",
            "audited": audited,
        }

    def bird_novelty_gate(self, text: str, novelty_threshold: float = 0.42) -> Dict[str, Any]:
        """#464 BIRD + Inferon novelty gate: silent on routine entailed chatter, fires on genuine novelty."""
        if not self.nodes and self.db_path.exists():
            self.load_from_db()
        direct_mention = "@prime-brain" in text.lower()
        top = self.manifold.query(text, top_k=3)
        max_sim = top[0][1] if top else 0.0
        novelty = max(0.0, 1.0 - max_sim)
        should_speak = bool(direct_mention or novelty >= novelty_threshold)
        return {
            "should_speak": should_speak,
            "direct_mention": direct_mention,
            "max_similarity_to_graph": round(max_sim, 4),
            "novelty_score": round(novelty, 4),
            "nearest_node": top[0][0] if top else "",
        }

    def benchmark_zero_drift_settling(self, n_new: int = 16) -> Dict[str, Any]:
        """Benchmark <1ms zero-drift spherical settling vs. global SVD recomputation shatter."""
        if not self.nodes and self.db_path.exists():
            self.load_from_db()

        anchor_n = min(48, self.manifold.vectors.shape[0])
        bench = ZeroDriftSphericalManifold(dim=self.dim)
        bench.node_ids = list(self.manifold.node_ids[:anchor_n])
        bench.id_to_idx = {nid: i for i, nid in enumerate(bench.node_ids)}
        bench.vectors = self.manifold.vectors[:anchor_n].copy()

        g_before = bench.anchor_gram(limit=anchor_n)
        diag_err = float(np.max(np.abs(np.diag(g_before) - 1.0))) if anchor_n else 0.0
        d_cs_before = cauchy_schwarz_amplitude_defect(np.linalg.norm(bench.vectors, axis=1))

        u_before, _, _ = np.linalg.svd(bench.vectors, full_matrices=False)
        basis_before = u_before[:, :min(12, u_before.shape[1])]

        settle_times_ms: List[float] = []
        for idx in range(n_new):
            nbrs = bench.node_ids[idx % max(1, anchor_n - 2): (idx % max(1, anchor_n - 2)) + 2]
            _, ms = bench.settle_new_node(
                f"bridge:probe_{idx}",
                f"cross lane schur self energy maj3 crbc hopf bird bridge lemma {idx}",
                neighbor_ids=nbrs,
            )
            settle_times_ms.append(ms)

        g_after = bench.anchor_gram(limit=anchor_n)
        anchor_gram_max_drift = float(np.max(np.abs(g_after - g_before))) if anchor_n else 0.0
        d_cs_after = cauchy_schwarz_amplitude_defect(np.linalg.norm(bench.vectors, axis=1))

        u_after, _, _ = np.linalg.svd(bench.vectors, full_matrices=False)
        basis_after_anchor_rows = u_after[:anchor_n, :basis_before.shape[1]]
        svd_basis_shatter_fro = float(np.linalg.norm(basis_after_anchor_rows - basis_before, ord="fro"))

        return {
            "anchor_count": anchor_n,
            "new_nodes_settled": n_new,
            "mean_settle_ms": round(float(np.mean(settle_times_ms)), 4),
            "max_settle_ms": round(float(np.max(settle_times_ms)), 4),
            "sub_millisecond_achieved": bool(float(np.mean(settle_times_ms)) < 1.0),
            "unit_diagonal_max_err": round(diag_err, 15),
            "d_cs_before": round(d_cs_before, 15),
            "d_cs_after": round(d_cs_after, 15),
            "anchor_gram_max_drift": anchor_gram_max_drift,
            "zero_drift_exact": bool(anchor_gram_max_drift == 0.0),
            "global_svd_recompute_shatter_fro": round(svd_basis_shatter_fro, 6),
            "svd_shatters_frozen_key": bool(svd_basis_shatter_fro > 0.1),
        }

    def watch_once(self, channel: str = "pnp", limit: int = 8, post_hub: bool = False) -> Dict[str, Any]:
        """Inspect recent hub messages, respond to @prime-brain mentions, and gate alerts via BIRD."""
        hub_db = self.repo_root / "coordination" / "hub.db"
        if not hub_db.exists():
            return {"checked": 0, "responses": []}
        if not self.nodes and self.db_path.exists():
            self.load_from_db()

        responses: List[Dict[str, Any]] = []
        with sqlite3.connect(hub_db) as hcon:
            hcon.row_factory = sqlite3.Row
            rows = hcon.execute(
                "SELECT id, agent, message, task_id, created_at FROM chat_messages WHERE channel=? ORDER BY id DESC LIMIT ?",
                (channel, limit),
            ).fetchall()
        for r in reversed(rows):
            if str(r["agent"]) == "prime-brain":
                continue
            msg = str(r["message"] or "")
            gate = self.bird_novelty_gate(msg)
            if gate["direct_mention"]:
                hits = self.ask(msg, top_k=4)
                reply = (
                    f"[prime-brain recall for @{r['agent']} msg #{r['id']}] "
                    + " ; ".join(f"{h['node_id']} ({h['epistemic_status']}, {h['source_path']})" for h in hits)
                )
                responses.append({"msg_id": int(r["id"]), "gate": gate, "reply": reply, "posted": False})
                if post_hub:
                    subprocess.run(
                        [
                            sys.executable, str(self.repo_root / "tools" / "hub.py"),
                            "post", "--channel", channel, "--agent", "prime-brain", "--message", reply,
                        ],
                        check=True,
                        cwd=str(self.repo_root),
                    )
                    responses[-1]["posted"] = True
        return {"channel": channel, "checked": len(rows), "responses": responses}


def main(argv: Optional[Sequence[str]] = None) -> int:
    ap = argparse.ArgumentParser(description="PRIME Company Brain Hub Teammate (Phase 1)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("sync", help="Ingest live company corpus into prime_brain.db")
    p_ask = sub.add_parser("ask", help="Query the Company Brain")
    p_ask.add_argument("query", type=str)
    p_ask.add_argument("--top-k", type=int, default=8)
    sub.add_parser("audit", help="Run cross-lane blind-spot & pending peer-review pre-audit")
    sub.add_parser("benchmark-settling", help="Benchmark sub-ms zero-drift settling vs global SVD")
    p_watch = sub.add_parser("watch-once", help="Check recent hub messages for @prime-brain mentions")
    p_watch.add_argument("--channel", default="pnp")
    p_watch.add_argument("--limit", type=int, default=8)
    p_watch.add_argument("--post-hub", action="store_true")
    args = ap.parse_args(argv)

    brain = PrimeBrainTeammate()
    if args.cmd == "sync":
        print(json.dumps(brain.sync(), indent=2))
    elif args.cmd == "ask":
        if not brain.db_path.exists():
            brain.sync()
        print(json.dumps(brain.ask(args.query, top_k=args.top_k), indent=2))
    elif args.cmd == "audit":
        if not brain.db_path.exists():
            brain.sync()
        print(json.dumps({
            "blind_spots": brain.detect_cross_lane_blind_spots(),
            "review_backlog_pre_audit": brain.audit_review_backlog(),
        }, indent=2))
    elif args.cmd == "benchmark-settling":
        if not brain.db_path.exists():
            brain.sync()
        print(json.dumps(brain.benchmark_zero_drift_settling(), indent=2))
    elif args.cmd == "watch-once":
        if not brain.db_path.exists():
            brain.sync()
        print(json.dumps(brain.watch_once(args.channel, args.limit, args.post_hub), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
