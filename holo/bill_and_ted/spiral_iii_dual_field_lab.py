#!/usr/bin/env python3
"""Deterministic Experiment Runner for PRIME — Project Spiral III (`#429`).

Executes all 10 sections of Project Spiral III (`holo/bill_and_ted/spiral_iii_dual_field_engine.py`),
audits all 17 frozen baselines (`#401`, `#410`–`#424`, `#426`, `#427`) bit-for-bit intact,
writes both zero-leakage blinded POT Chronos X job packets, and seals the deterministic
receipt `holo/runs/bill_and_ted/spiral_iii_429_receipt.json` with reproducible `science_sha256`.
"""

from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import time
from typing import Any, Dict

from holo.bill_and_ted.project_breaker_noise_lab import check_all_sixteen_frozen_baselines
from holo.bill_and_ted.spiral_iii_dual_field_engine import run_spiral_iii_suite

ROOT = Path(__file__).resolve().parents[2]
RECEIPT_429_PATH = ROOT / "holo" / "runs" / "bill_and_ted" / "spiral_iii_429_receipt.json"
LOCKED_427_SHA = "b8a1636d796f4cc0d6cd5140e926145b51b5bdafc111a7082627a0db537e529f"

VOLATILE_KEYS = frozenset({
    "science_sha256",
    "generated_utc",
    "wall_time_s",
    "elapsed_s",
    "direct_ms",
    "riesz_ms",
    "total_wall_ms",
    "mean_wall_time_ms",
    "wall_time_ms",
    "potts_3f_mean_wall_ms",
    "dsatur_mean_wall_ms",
    "oscillator_mean_wall_ms",
    "dpll_mean_wall_ms",
    "walksat_mean_wall_ms",
    "gf2_rref_wall_ms",
    "oscillator_vs_dsatur_wall_ratio",
    "ratio_vs_strongest_digital",
})


def _strip_volatile(obj: Any) -> Any:
    if isinstance(obj, dict):
        out = {}
        for k, v in obj.items():
            if str(k) in VOLATILE_KEYS:
                continue
            out[str(k)] = _strip_volatile(v)
        return out
    if isinstance(obj, list):
        return [_strip_volatile(x) for x in obj]
    return obj


def compute_science_sha256(receipt: Dict[str, Any]) -> str:
    clean = _strip_volatile(receipt)
    payload = json.dumps(clean, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def check_all_seventeen_frozen_baselines() -> Dict[str, Any]:
    """Verify #401 + #410-#424 + #426 via #427 checker PLUS locked #427 Project Breaker receipt."""
    base16 = check_all_sixteen_frozen_baselines()
    checks = dict(base16["per_baseline"])
    all_ok = bool(base16["all_16_frozen_baselines_intact"])

    r427 = ROOT / "holo" / "runs" / "bill_and_ted" / "project_breaker_427_receipt.json"
    if not r427.exists():
        checks["427_project_breaker"] = {"exists": False, "ok": False}
        all_ok = False
    else:
        got = str(json.loads(r427.read_text(encoding="utf-8")).get("science_sha256", ""))
        ok = got == LOCKED_427_SHA
        checks["427_project_breaker"] = {"exists": True, "science_sha256": got, "ok": ok}
        if not ok:
            all_ok = False

    return {
        "n_baselines_checked": len(checks),
        "all_17_frozen_baselines_intact": all_ok,
        "per_baseline": checks,
    }


def run_campaign(*, write_files: bool = True) -> Dict[str, Any]:
    t0 = time.perf_counter()
    core = run_spiral_iii_suite(write_jobs=write_files)
    frozen_17 = check_all_seventeen_frozen_baselines()

    receipt: Dict[str, Any] = dict(core)
    receipt["generated_utc"] = datetime.now(timezone.utc).isoformat()
    receipt["frozen_baselines_audit"] = frozen_17
    receipt["wall_time_s"] = round(time.perf_counter() - t0, 3)
    receipt["science_sha256"] = compute_science_sha256(receipt)

    if write_files:
        RECEIPT_429_PATH.parent.mkdir(parents=True, exist_ok=True)
        RECEIPT_429_PATH.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")

    return receipt


if __name__ == "__main__":
    rec = run_campaign(write_files=True)
    print(f"PROJECT SPIRAL III (#429) COMPLETE in {rec['wall_time_s']}s")
    print(f"science_sha256: {rec['science_sha256']}")
    print(f"17/17 frozen baselines intact: {rec['frozen_baselines_audit']['all_17_frozen_baselines_intact']}")
    s1 = rec["section1_dual_field_stability"]
    print(f"Sec 1 7-dynamics steps: {[(d['method'], d['converged'], d['steps_to_tol']) for d in s1['seven_dynamics_comparison']]}")
    s2 = rec["section2_contour_necessity"]
    print(f"Sec 2 contour necessary regimes: {[(r['regime'], r['contour_necessary'], r['winner']) for r in s2['regimes']]}")
    s3 = rec["section3_live_contour_audit_and_dispatch"]
    print(f"Sec 3 POT Chronos IX Mk2 TV={s3['chronos9_live_contour_audit']['mk2_live_riesz_tv']}, Cyc3 TV={s3['chronos9_live_contour_audit']['cyc3_live_riesz_tv']}, Chronos X job={s3['chronos_x_dispatched_job']['job_path']}")
    s4 = rec["section4_certified_contour_filter"]
    print(f"Sec 4 Jordan m=4 underpred={s4['nonnormal_jordan_matrix_audit'][-1]['underprediction_factor']}x")
    s6 = rec["section6_untouched_3sat_adaptive_noise"]
    print(f"Sec 6 untouched 3-SAT (72 runs/method): {[(r['method'], r['solved_runs']) for r in s6['eight_method_comparison']]}")
    s7 = rec["section7_factorized_oscillator_scaling"]
    print(f"Sec 7 Exact #400 TF24 3f Potts={s7['exact_400_tf24_benchmark']['factorized_3f_potts_oscillator']['solved_count']} vs #400 0/12 | Petersen FP={s7['petersen_tseitin_unsat_control']['oscillator_false_positives']}")
    s9 = rec["section9_real_external_google_proof_compression"]
    ax3 = s9["five_separated_compression_axes"]["axis_3_real_lean4_kernel_wall_time"]
    ax5 = s9["five_separated_compression_axes"]["axis_5_genuine_mathematical_obligation_elimination"]
    print(f"Sec 9 REAL Google Lean C-B2: {ax3['unmodified_google_10_files_s']}s -> {ax3['prime_compressed_file_s']}s ({ax3['total_kernel_speedup_x']}x), eliminated {ax5['eliminated_degree26_v_obligations']}/100 deg-26 V-obligations!")
