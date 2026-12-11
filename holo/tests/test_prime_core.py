#!/usr/bin/env python3
"""< 60 s dry-run architecture gate for Prime-Core v1 (holo/prime_core.py, hub task #105, INS-44 W8-2).

    /Users/alexanderosika/Documents/karma-is-all-you-need/prime/.venv/bin/python holo/tests/test_prime_core.py   (or pytest)

Needs MLX and cadence-net 0.11.0 (MIT); skipped where MLX is absent. No training: one dry run (shared by the tests)
checks parameter count, forward/backward speed at 1 and 8 settle ticks, peak Metal memory < 6 GB, < 1 ms surrogate
batch, cd.certificate, BNC_TUBE_GATE, 5/7 sprouting and safetensors save/reload. Untrained outputs carry no physics.
"""
from __future__ import annotations

import functools
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import importlib.util

HAVE_MLX = all(importlib.util.find_spec(m) is not None for m in ("mlx", "cadence"))   # the prime .venv has both

try:
    import pytest
    needs_mlx = pytest.mark.skipif(not HAVE_MLX, reason="MLX + cadence-net not installed (use the prime .venv python)")
except ImportError:                                           # plain run without pytest
    def needs_mlx(f):
        return f

T0 = time.perf_counter()


@functools.lru_cache(maxsize=1)
def receipt() -> dict:
    from holo import prime_core as pc
    return pc.dry_run(use_text=True, ckpt_dir=Path(tempfile.mkdtemp(prefix="prime_core_test_")), log=lambda s: print("  " + s, flush=True))


@needs_mlx
def test_cadence_pin_is_mit_0_11_0():
    from holo import inner_eye as ie
    pin = ie.cadence_pin(strict=True)
    assert pin["installed"] and pin["installed_version"] == "0.11.0" and pin["ok"] and "GPL" not in pin["installed_license"].upper()


@needs_mlx
def test_parameter_count_15M_30M():
    r = receipt()
    assert 15e6 <= r["params"]["total"] <= 30e6, r["params"]
    assert set(r["params"]["by_block"]) >= {"core", "c3d", "text", "holo", "physics"}


@needs_mlx
def test_certificate_contractive_not_row_mass_8126():
    c = receipt()["certificate"]
    assert c["certified"] and c["L_rho"] < 1.0 and c["rate"] < 1.0
    assert c["row_mass"] <= c["row_mass_bound"] + 1e-9 <= c["row_mass_budget"] + 1e-9 < 1.0 < c["issue_92_row_mass"]
    assert c["spectral_radius_K"] < 1.0 and c["ssm_max_modulus"] < 1.0
    assert c["ep_compatible"] and c["ep"]["free_asymmetry"] == 0.0


@needs_mlx
def test_bnc_tube_gate_on_init():
    g = receipt()["bnc_tube_gate"]
    assert g["pass"] and g["determinism"]["pass"] and g["separation"]["pass"]
    assert g["determinism"]["repeat_bitwise"] and g["determinism"]["zero_vs_random_start_sup"] < 1e-4
    assert g["separation"]["min_over_spread"] >= 100 and g["separation"]["participation_rank"] >= 2


@needs_mlx
def test_forward_backward_speed_and_memory():
    r = receipt()
    for k in ("ticks_1", "ticks_8"):
        s = r["speed"][k]
        assert np.isfinite(s["loss_first"]) and 0 < s["train_step_ms"] < 5000 and 0 < s["forward_ms"] < 2000, s
    assert r["peak_metal_gb"] < 6.0
    assert r["certificate_after_steps"]["row_mass"] <= r["config"]["share_intra"] + 2 * r["config"]["share_tied"] + r["config"]["share_stencil"] + 1e-6


@needs_mlx
def test_surrogate_under_1ms_per_batch():
    s = receipt()["surrogate"]
    assert s["batch_256"]["ms"] < 1.0, s
    assert s["batch_256"]["candidates_per_s"] > 10_000


@needs_mlx
def test_sleep_sprout_is_function_preserving():
    sl = receipt()["sleep"]
    assert sl["decision_fatigue_after_sleep"] == "sprout" and sl["decision_mastery"] == "mastered"
    assert sl["max_output_change"] == 0.0 and sorted(r for r in sl["ranks"] if r) == [5, 7]
    assert sl["row_mass_after"] <= 0.5 + 1e-6


@needs_mlx
def test_safetensors_round_trip():
    c = receipt()["checkpoint"]
    assert c["reload_max_abs_diff"] == 0.0 and c["bytes"] > 0 and c["sprout_ranks_reloaded"] == receipt()["sleep"]["ranks"]
    assert c["params_reloaded"] == receipt()["sleep"]["params_after"]


@needs_mlx
def test_all_checks_and_wall_time():
    r = receipt()
    assert r["pass"], {k: v for k, v in r["checks"].items() if not v}
    assert r["wall_s"] < 60.0


@needs_mlx
def test_heads_contracts_and_persistent_state():
    import mlx.core as mx
    from holo import prime_core as pc
    cfg = pc.PrimeCoreConfig(d=64, layers=2, ssm=16, surrogate_width=64, surrogate_modes=16)
    mx.random.seed(3)
    m = pc.PrimeCore(cfg)
    b = pc.model_inputs(pc.make_batch(2, cfg, seed=3))
    out = m(b, ticks=4)
    R = cfg.sdf_res
    assert out["sdf_mm"].shape == (2, R, R, R) and out["mat_logits"].shape == (2, R, R, R, pc.N_MAT)
    assert out["ast_logits"].shape == (2, pc.AST_LEN, pc.AST_VOCAB)
    mag = np.sqrt((np.array(out["holo"]["ports"]) ** 2).sum(-1))
    assert out["holo"]["ports"].shape == (2, cfg.ports, 2) and mag.max() <= 1.0 + 1e-6
    assert out["holo"]["panels"].shape == (2, cfg.panels, cfg.panel_res, cfg.panel_res)
    ph = out["physics"]
    assert ph["p_abs"].shape == (2, cfg.surrogate_res, cfg.surrogate_res, cfg.surrogate_res) and float(ph["glass_stress_mpa"].min()) >= 0
    sdf, mat = m.c3d.query_points(out["feat32"], mx.random.uniform(-1, 1, (2, 50, 3)))
    assert sdf.shape == (2, 50) and mat.shape == (2, 50, pc.N_MAT)
    out2 = m(b, state=out["state"], ticks=4)                  # warm start + across-stroke SSM drive
    assert float(mx.abs(out2["state"]["m_re"]).max()) > 0 and out2["abstain"].shape == (2,)
    assert len(pc.world_sample("icosahedral_sym", 1)["ast"]) == pc.AST_LEN


if __name__ == "__main__":
    if not HAVE_MLX:
        print("MLX + cadence-net not installed: use /Users/alexanderosika/Documents/karma-is-all-you-need/prime/.venv/bin/python")
        sys.exit(0)
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_") and callable(f)]
    failed = 0
    for n, f in tests:
        try:
            f()
            print("PASS", n)
        except Exception as e:                                # noqa: BLE001
            failed += 1
            print("FAIL", n, repr(e)[:400])
    print("%d/%d passed in %.1f s" % (len(tests) - failed, len(tests), time.perf_counter() - T0))
    sys.exit(1 if failed else 0)
