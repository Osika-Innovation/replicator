#!/usr/bin/env python3
"""Tests for the PRIME-FLYWHEEL trainer (holo/train_prime_core.py, hub #107, INS-44 W8-4).

    /Users/alexanderosika/Documents/karma-is-all-you-need/prime/.venv/bin/python -m pytest holo/tests/test_train_prime_core.py
    (or run the file directly)

Needs MLX + cadence-net 0.11.0 (the prime .venv); skipped elsewhere. Uses the tiny model and the hashed text channel, in a
temporary checkpoint directory (never holo/checkpoints/prime_core). ~30 s.
"""
from __future__ import annotations

import functools
import importlib.util
import json
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

HAVE_MLX = all(importlib.util.find_spec(m) is not None for m in ("mlx", "cadence"))

try:
    import pytest
    needs_mlx = pytest.mark.skipif(not HAVE_MLX, reason="MLX + cadence-net not installed (use the prime .venv python)")
except ImportError:
    def needs_mlx(f):
        return f


@functools.lru_cache(maxsize=1)
def T():
    from holo import train_prime_core as t
    return t


@functools.lru_cache(maxsize=1)
def verifier():
    return T().ExactVerifier()


@functools.lru_cache(maxsize=1)
def tiny_run():
    """Two tiny cycles, then a resumed run of one more cycle, in one temp dir."""
    t = T()
    d = Path(tempfile.mkdtemp(prefix="prime_flywheel_test_"))
    rc = t.RunConfig(minutes=3, sleep_ms=0, batch=4, ticks=2, eval_ticks=2, cycle_steps=3, imagine_objects=4, fresh_per_cycle=2,
                     candidates=12, topk=2, use_text_lm=False, tiny=True, max_cycles=2, min_delta=0.0)
    r1 = t.Trainer(rc, d, log=lambda s: None).run()
    rc2 = t.RunConfig(**{**rc.__dict__, "max_cycles": 3})
    tr2 = t.Trainer(rc2, d, log=lambda s: None)
    r2 = tr2.run()
    return d, r1, r2, tr2


@needs_mlx
def test_gorkov_parity_float64():
    """MLX complex64 verifier potentials vs the float64 NumPy Gor'kov of mlx_physics on the same operator tables."""
    from holo import mlx_physics as mp
    V = verifier()
    rng = np.random.default_rng(0)
    u = T().canonical(np.exp(2j * np.pi * rng.random((2, 5, T().P_PHYS))))
    pabs, U = V.potentials(u)
    ref = np.stack([mp.gorkov_np(V.G64, u[b].T, V.ca, V.cb).T for b in range(2)])
    rel = np.abs(np.array(U) - ref).max() / np.abs(ref).max()
    pref = np.abs(np.einsum("vp,bdp->bdv", V.G64[0], u))
    assert rel < 1e-4, rel
    assert np.abs(np.array(pabs) - pref).max() / pref.max() < 1e-4


@needs_mlx
def test_equal_volume_iou_and_stress():
    """A potential that is lowest exactly on the target fills it (IoU 1); stress follows glass_table's formula."""
    import mlx.core as mx
    V = verifier()
    occ = np.zeros((1, 4096), bool)
    occ[0, np.arange(300)] = True
    U = np.where(occ[0], -1.0, 1.0).astype(np.float32)
    n_t = occ.sum()
    thr = np.sort(U)[n_t - 1]
    fill = U <= thr
    assert (fill & occ[0]).sum() / (fill | occ[0]).sum() == 1.0
    u = T().canonical(np.exp(2j * np.pi * np.random.default_rng(1).random((1, 3, T().P_PHYS))))
    lab = V.verify(u, occ, np.array([115.0]), mx.ones((1, 4096), dtype=mx.bool_))
    assert lab["combined_iou"].shape == (1, 3) and np.all((lab["combined_iou"] >= 0) & (lab["combined_iou"] <= 1))
    from holo import mlx_physics as mp
    K = 10 ** lab["log10_margin"] * 115.0 * mp.G / mp.AMP_RAIL ** 2
    np.testing.assert_allclose(lab["glass_mpa"], np.minimum(V.sigma_per_volt * np.sqrt(115.0 * mp.G / K), T().STRESS_CLIP_MPA), rtol=2e-3)


@needs_mlx
def test_listen_drift_small_but_real():
    L = T().ListenModel()
    occ = np.zeros((1, 1728)); occ[0, 600:700] = 1
    a, b = L.readings(occ, 0.0), L.readings(occ, 0.3)
    assert a.shape == (1, 24) and np.all(np.isfinite(a))
    d = np.abs(a - b).max() / np.abs(a).max()
    assert 0 < d < 0.05, d


def test_commit_rule():
    t = T()
    base = {"surrogate_rel_l2": 0.8, "text_to_3d_sdf_iou": 0.2, "volumetric_field_iou": 0.1, "listen_iou_plus03k": 0.1}
    J = t.composite(base)
    assert t.should_commit(base, None, -1, 0.02)[0]
    assert not t.should_commit(dict(base, text_to_3d_sdf_iou=0.19), base, J, 0.02, min_delta=-1.0)[0]   # negative delta clamped
    assert not t.should_commit(base, base, J, 0.02)[0]                                 # equal: not strict
    up = dict(base, text_to_3d_sdf_iou=0.3)
    assert t.should_commit(up, base, J, 0.02)[0]
    trade = dict(base, text_to_3d_sdf_iou=0.5, listen_iou_plus03k=0.05)               # big gain, one metric regresses
    assert not t.should_commit(trade, base, J, 0.02)[0]
    worse_l2 = dict(base, surrogate_rel_l2=2.0, text_to_3d_sdf_iou=0.9)
    assert not t.should_commit(worse_l2, base, J, 0.02)[0]


def test_scoreboard_chain_detects_tampering():
    t = T()
    p = Path(tempfile.mkdtemp()) / "sb.jsonl"
    for i, (J, c) in enumerate([(0.1, True), (0.09, False), (0.2, True)]):
        t.scoreboard_append(p, {"step": i, "composite": J, "committed": c})
    assert t.scoreboard_verify(p) == {"rows": 3, "chain_ok": True, "bad_rows": [], "committed_monotonic": True}
    lines = p.read_text().splitlines()
    r = json.loads(lines[1]); r["composite"] = 0.5
    lines[1] = json.dumps(r, sort_keys=True)
    p.write_text("\n".join(lines) + "\n")
    assert not t.scoreboard_verify(p)["chain_ok"]
    p.write_text("\n".join(lines[:1] + lines[2:]) + "\n")                              # deleted row
    assert not t.scoreboard_verify(p)["chain_ok"]


@needs_mlx
def test_flywheel_end_to_end_and_resume():
    d, r1, r2, tr2 = tiny_run()
    files = {p.name for p in d.iterdir()}
    assert {"latest.safetensors", "scoreboard.jsonl", "state.json", "replay.npz"} <= files
    assert any(f.startswith("best_step_") for f in files)
    v = T().verify_dir(d)
    assert v["ok"], v
    rows = [json.loads(l) for l in (d / "scoreboard.jsonl").read_text().splitlines()]
    assert rows[0]["kind"] == "baseline" and len(rows) == 1 + 2 + 1
    assert set(rows[0]["metrics"]) == set(T().METRICS)
    fy = rows[1]["feynman"]
    assert fy["verified"] > 0 and fy["screened"] >= fy["verified"] and fy["decision"] in ("learn", "consolidate", "sleep", "sprout", "mastered")
    assert r2["resumed"] and tr2.state["step"] > r1["state"]["step"]
    assert len(tr2.replay["obj"]) > 0 and len(tr2.pool) > 128                         # replay + fresh designs survive resume
    assert not (set(tr2.pool.sha) & tr2.heldout_sha)                                  # nothing held-out enters the pool
    for r in rows:
        assert r["invariants"]["row_mass"] <= r["invariants"]["row_mass_budget"] + 1e-6
        if r["committed"]:
            assert r["invariants"]["certified"]
    assert r2["peak_metal_gb"] < 6.0


@needs_mlx
def test_v02_val_gate_ema_and_physics36():
    """#112: the gate reads val_seen only, test is reported beside it, EMA weights are what is saved, #109 head is a sidecar."""
    d, r1, r2, tr2 = tiny_run()
    rows = [json.loads(l) for l in (d / "scoreboard.jsonl").read_text().splitlines()]
    for r in rows:
        assert r["gate"] == "val_seen" and r["composite"] == T().composite(r["metrics"]) and "test_metrics" in r
        assert r["test_composite"] == T().composite(r["test_metrics"])
    assert not (set(tr2.val.sha) & (set(tr2.unseen.sha) | set(tr2.plus03k.sha))) and not (set(tr2.val.sha) & set(tr2.pool.sha))
    assert np.allclose(tr2.val03k.dT, 0.3) and not np.allclose(tr2.val03k.listen[:, :24], tr2.val.listen[:, :24])
    assert (d / "latest_physics36.npz").exists() and any(p.name.startswith("physics36_step_") for p in d.iterdir())
    from holo import prime_core as pc
    m, _ = pc.load_checkpoint(d / "latest.safetensors")                             # strict load: no sidecar keys in the core file
    assert not hasattr(m, "physics36")
    fy = rows[-1]["feynman"]
    assert set(fy["surprise_heads"]) == {"surrogate", "text_sdf", "volumetric", "listen"}
    assert abs(fy["surprise"] - np.mean(list(fy["surprise_heads"].values()))) < 1e-9
    assert fy["refined"]["drives"] > 0


def test_cosine_lr_and_per_gate_monotonic():
    t = T()
    assert abs(t.cosine_lr(0.0, 0.1) - 1.0) < 1e-12 and abs(t.cosine_lr(1.0, 0.1) - 0.1) < 1e-12 and abs(t.cosine_lr(2.0, 0.1) - 0.1) < 1e-12
    xs = [t.cosine_lr(f, 0.1) for f in np.linspace(0, 1, 50)]
    assert all(a >= b for a, b in zip(xs, xs[1:]))
    p = Path(tempfile.mkdtemp()) / "sb.jsonl"
    for J, g in ((0.28, None), (0.15, "val_seen"), (0.16, "val_seen")):                # v0.1 test-gated line, then a val re-baseline
        row = {"composite": J, "committed": True}
        if g:
            row["gate"] = g
        t.scoreboard_append(p, row)
    assert t.scoreboard_verify(p)["committed_monotonic"]
    t.scoreboard_append(p, {"composite": 0.155, "committed": True, "gate": "val_seen"})
    assert not t.scoreboard_verify(p)["committed_monotonic"]


@needs_mlx
def test_refined_drives_respect_the_stress_cap():
    t = T()
    ver = verifier()
    rng = np.random.default_rng(3)
    occ = np.zeros((2, 16 ** 3), bool)
    g = np.indices((16, 16, 16)).reshape(3, -1).T
    occ[0] = (np.abs(g - 7.5) < 3).all(1)                                           # a 6^3 cube
    occ[1] = ((g[:, 0] - 7.5) ** 2 + (g[:, 1] - 7.5) ** 2 < 16) & (np.abs(g[:, 2] - 7.5) < 2)   # a disc
    drho = np.array([110.0, 120.0])
    u0 = np.stack([t.canonical(ver.eigen_drive(o)) for o in occ])                   # eigen-drives: stress far over the cap
    cured = ver.cure_region(occ)
    before = ver.verify(u0[:, None], occ, drho, cured)
    rnd = t.canonical(np.exp(2j * np.pi * rng.random((2, 18))))
    for start in (u0, rnd):
        b = ver.verify(start[:, None], occ, drho, cured)
        ref = t.refine_drives(ver, occ, drho, start, steps=60, cap=9.5, cured=np.array(cured))
        a = ver.verify(ref[:, None], occ, drho, cured)
        assert np.all(a["glass_mpa"][:, 0] <= 9.5 * 1.1) or np.all(a["glass_mpa"][:, 0] < b["glass_mpa"][:, 0])     # pulled to the cap
    a_r = ver.verify(t.refine_drives(ver, occ, drho, rnd, steps=60, cap=9.5, cured=np.array(cured))[:, None], occ, drho, cured)
    b_r = ver.verify(rnd[:, None], occ, drho, cured)
    assert a_r["combined_iou"][:, 0].mean() > b_r["combined_iou"][:, 0].mean()                  # and the fill improves from a random phasing


if __name__ == "__main__":
    fails = 0
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            try:
                fn(); print("PASS", name)
            except Exception as e:                                                   # noqa: BLE001
                fails += 1; print("FAIL", name, repr(e)[:300])
    sys.exit(1 if fails else 0)
