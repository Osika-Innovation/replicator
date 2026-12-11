#!/usr/bin/env python3
"""Tests of holo/prime_corpus.py (hub task #106): shard integrity, strict splits, zero private leakage, loader contract.

    PY=/Users/alexanderosika/Documents/karma-is-all-you-need/prime/.venv/bin/python
    $PY holo/tests/test_prime_corpus.py          (or pytest)

Builds the `quick` scale (40 samples, offline hashed embedder) once into a temporary directory; < 30 s on the M5.
"""
from __future__ import annotations

import json
import shutil
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
from holo import holo_equation as he  # noqa: E402
from holo import prime_corpus as pc  # noqa: E402
from holo import procedural_worlds as pw  # noqa: E402

_STATE: dict = {}


def corpus() -> tuple[Path, dict]:
    if "dir" not in _STATE:
        d = Path(tempfile.mkdtemp(prefix="prime_corpus_test_"))
        t0 = time.time()
        man = pc.build(d, scale="quick", embedder="hash", log=lambda *a: None)
        _STATE.update(dir=d, man=man, seconds=time.time() - t0)
    return _STATE["dir"], _STATE["man"]


def _jsonl(path: Path) -> list[dict]:
    return [json.loads(ln) for ln in open(path)]


def test_build_is_fast_and_verifies():
    d, man = corpus()
    assert _STATE["seconds"] < 30.0, _STATE["seconds"]
    assert pc.verify(d)["version"] == pc.VERSION
    assert sum(s["n"] for s in man["splits"].values()) == 40 and man["chunks"] > 100


def test_integrity_detects_tampering():
    d, _ = corpus()
    bad = Path(tempfile.mkdtemp(prefix="prime_corpus_bad_"))
    try:
        for p in d.iterdir():
            shutil.copy(p, bad / p.name)
        raw = bytearray((bad / "train.npz").read_bytes())
        raw[len(raw) // 2] ^= 0xFF
        (bad / "train.npz").write_bytes(bytes(raw))
        try:
            pc.verify(bad)
            raise AssertionError("tampered shard passed verify")
        except ValueError as e:
            assert "train.npz" in str(e)
        (bad / "train.npz").write_bytes((d / "train.npz").read_bytes())
        (bad / "val.jsonl").unlink()
        try:
            pc.verify(bad)
            raise AssertionError("missing sidecar passed verify")
        except ValueError:
            pass
    finally:
        shutil.rmtree(bad)


def test_splits_are_strict():
    d, man = corpus()
    seen, held = set(pw.SEEN_FAMILIES), set(pw.HELD_OUT_FAMILIES)
    hashes, seeds = [], {}
    for name in pc.SPLITS:
        rows, arr = _jsonl(d / ("%s.jsonl" % name)), pc.load_split(name, d)
        fams = {r["family"] for r in rows}
        assert fams <= (held if name == "test_unseen_family" else seen), (name, fams)
        assert len(fams) == len(held if name == "test_unseen_family" else seen)          # every family represented
        assert np.all(arr["delta_T_K"] == (0.3 if name == "test_plus03k" else 0.0)), name
        assert [pw.FAMILIES[i] for i in arr["family_id"]] == [r["family"] for r in rows]
        hashes += [r["program_sha256"] for r in rows]
        seeds[name] = {(r["family"], r["seed"]) for r in rows}
    assert len(hashes) == len(set(hashes)), "a program appears in two splits"
    names = list(seeds)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            assert not seeds[a] & seeds[b], (a, b)


def test_samples_are_self_consistent():
    d, man = corpus()
    for name in pc.SPLITS:
        rows, arr = _jsonl(d / ("%s.jsonl" % name)), pc.load_split(name, d)
        for i, r in enumerate(rows):
            n = int(arr["ast_len"][i])
            prog = bytes(arr["ast"][i, :n])
            assert n <= pc.AST_MAX and prog.hex() == r["program_hex"] and not arr["ast"][i, n:].any()
            ast = pw.disassemble(prog)
            assert ast["family"] == r["family"] and prog == pw.generate(r["family"], r["seed"])
            sdf, z = arr["sdf_q"][i], arr["z"][i]
            assert sdf.shape == z.shape == (pc.N,) * 3
            assert np.array_equal(sdf < 0, z > 0) and (z > 0).sum() > 0              # sign of the SDF is the occupancy
            assert set(np.unique(z[z > 0]).tolist()) <= set(ast["palette"])
            assert bytes(arr["text_bytes"][i, :arr["text_len"][i]]).decode() == r["text"]
            hl = he.parse_hleq_blob(bytes(arr["hleq"][i, :arr["hleq_len"][i]]))         # CRC-checked
            assert hl is not None
            assert np.all(np.isfinite(arr["physics"][i]))
            assert 0.0 < arr["physics"][i, pc.PHYSICS_NAMES.index("lattice_iou_12")] <= 1.0
        assert len(rows[0]["grounding"]) == 3
    for name, s in man["splits"].items():
        assert s["mlx_parity_max_abs_db"] < 1e-4, (name, s["mlx_parity_max_abs_db"])
        assert s["texts_truncated"] == 0
    assert man["splits"]["test_plus03k"]["drift_mean_abs_db"] > 1e-3


def test_plus03k_labels_are_the_drifted_physics():
    d, _ = corpus()
    arr = pc.load_split("test_plus03k", d)
    occ = np.stack([(pw.voxelize(bytes(arr["ast"][i, :arr["ast_len"][i]])) > 0) for i in range(len(arr["ast"]))]).astype(float)
    hot, cold = pw.focal_gain_db(occ, pc.focal_operator_at(0.3)), pw.focal_gain_db(occ, pc.focal_operator_at(0.0))
    got = arr["physics"][:, :2]
    assert np.abs(got - hot).max() < 1e-4 and np.abs(got - cold).max() > 1e-3


def test_only_public_sources_and_no_private_leakage():
    d, man = corpus()
    want = {"handbook/" + p.name for p in pc.HANDBOOK_DIR.glob("*.md")} | set(pc.PUBLIC_FILES)
    assert {s["id"] for s in man["sources"]} == want
    for bad in (REPO / "research/intake/anything.md", REPO / ("DISCLOSURE" + "_CONTEXT.md"),REPO / "holo/README.md",
                REPO / "coordination/archive/x.md", pc.HANDBOOK_DIR / "notes.txt", pc.HANDBOOK_DIR.parent / "x.md"):
        try:
            pc._guard(bad)
            raise AssertionError("guard let %s through" % bad.name)
        except pc.PrivacyError:
            pass
    texts = [p for p in d.iterdir() if p.suffix in (".jsonl", ".json")]
    for p in texts:
        body = p.read_text()
        assert not pc.FORBIDDEN_MARKERS.search(body), p.name
        assert "intake_sources" not in body and "/Users/" not in body, p.name
    sys.path.insert(0, str(REPO / "tools"))
    import cto_git                                                                 # the repo's own privacy firewall

    assert cto_git.scan_privacy_violations([str(p) for p in texts]) == []


def test_loader_contract_and_backend_parity():
    d, man = corpus()
    dim = man["embedding_dim"]
    for name, s in man["splits"].items():
        nb = list(pc.iterate_batches(name, 3, d))
        assert sum(len(b["ast"]) for b in nb) == s["n"]
        for b in nb:
            assert pc.check_batch(b, emb_dim=dim) == [], pc.check_batch(b, emb_dim=dim)
        try:
            import mlx.core as mx  # noqa: F401
        except ImportError:
            continue
        mb = list(pc.iterate_batches(name, 3, d, backend="mlx"))
        for a, b in zip(nb, mb):
            assert pc.check_batch(b, emb_dim=dim) == []
            for k in pc.BATCH_SPEC:
                assert np.array_equal(a[k], np.array(b[k])), (name, k)
    sh = np.concatenate([b["family_id"] * 100000 + np.arange(len(b["family_id"])) * 0 for b in pc.iterate_batches("train", 5, d, shuffle=True, seed=1)])
    assert len(sh) == man["splits"]["train"]["n"]
    b0 = next(pc.iterate_batches("train", 4, d))
    assert np.allclose(b0["sdf"], pc.load_split("train", d)["sdf_q"][:4] * pc.SDF_STEP_MM)
    assert man["batch_spec"] == {k: [list(s), t] for k, (s, t) in pc.BATCH_SPEC.items()}
    # #105 parity: holo/prime_core.py consumes this contract; once it exists and declares its own spec, they must agree.
    try:
        from holo import prime_core
    except ImportError:
        return
    spec = getattr(prime_core, "BATCH_SPEC", None)
    if spec is not None:
        for k, (shape, dtype) in spec.items():
            assert k in pc.BATCH_SPEC and tuple(pc.BATCH_SPEC[k][0]) == tuple(shape) and pc.BATCH_SPEC[k][1] == dtype, k


def test_chunker_and_embedder():
    ch = pc.chunk_text("# A\nx\n## B\ny\n## C\nz\n# D\nw")
    assert [t for t, _ in ch] == ["A", "A > B", "A > C", "D"]
    ch = pc.chunk_text("## R1\na\n## R2\nb")
    assert [t for t, _ in ch] == ["R1", "R2"]
    e = pc.HashEmbedder()
    v = e.embed(["borosilicate cylinder r = 120 mm", "borosilicate cylinder r = 120 mm", "PZT-8 drive"])
    assert np.allclose(np.linalg.norm(v, axis=1), 1.0, atol=1e-6) and np.array_equal(v[0], v[1]) and v[0] @ v[2] < 0.9
    d, _ = corpus()
    c = [json.loads(ln) for ln in open(d / "chunks.jsonl")][17]
    assert pc.query(c["title"] + "\n" + c["text"], 1, d)[0]["id"] == c["id"]


if __name__ == "__main__":
    t0 = time.time()
    fails = 0
    for name, fn in sorted((k, v) for k, v in globals().items() if k.startswith("test_") and callable(v)):
        try:
            fn()
            print("PASS", name)
        except Exception as exc:                                                   # noqa: BLE001
            fails += 1
            print("FAIL", name, repr(exc))
    if "dir" in _STATE:
        shutil.rmtree(_STATE["dir"], ignore_errors=True)
    print("%d failed, %.1f s" % (fails, time.time() - t0))
    sys.exit(1 if fails else 0)
