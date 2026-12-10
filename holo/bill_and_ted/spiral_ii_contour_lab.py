"""Deterministic Experiment Runner for PRIME — Project Spiral II & Project Breaker (`#426`).

Executes and seals ALL 10 sections of Project Spiral II (Arithmetic Circle, Large Sieves,
Vaughan Factorization, Hardy-Littlewood Harmonic Constraint Projection, Major/Minor Arcs,
Riesz/FEAST Complex-Contour Deutsch Consistency, Adaptive Contour Spiral, Pseudospectral
Torture Suite, POT/BATS Complex-Shift Stability & Conjugate-Symmetric Halving, L_adapt/L_3col)
AND all 5 Barrier-Assumption Attacks of Project Breaker atop `PrimeComputeGraph` & `HybridPrimeRuntime`.
Also verifies ALL 15 frozen baselines (`#401`, `#410`–`#424`) bit-for-bit intact.
"""

from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import time
from typing import Any, Dict

from holo.bill_and_ted.project_spiral_lab import check_all_fourteen_frozen_baselines
from holo.bill_and_ted.spiral_ii_contour_engine import run_complete_spiral_ii_and_breaker

ROOT = Path(__file__).resolve().parents[2]
RECEIPT_426_PATH = ROOT / "holo" / "runs" / "bill_and_ted" / "spiral_ii_426_receipt.json"
LOCKED_424_SHA = "80068582ca16fe642057561d2cdd70ab380e09b83a58790393a61f74745f64b5"


def _strip_volatile(obj: Any) -> Any:
    if isinstance(obj, dict):
        out = {}
        for k, v in obj.items():
            if k in ("science_sha256", "generated_utc", "wall_time_s", "elapsed_s"):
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


def check_all_fifteen_frozen_baselines() -> Dict[str, Any]:
    """Verify #401 + #410-#423 via canonical #424 checker PLUS locked #424 receipt."""
    base14 = check_all_fourteen_frozen_baselines()
    checks = dict(base14["per_baseline"])
    all_ok = bool(base14["all_14_frozen_baselines_intact"])

    r424 = ROOT / "holo" / "runs" / "bill_and_ted" / "project_spiral_424_receipt.json"
    if not r424.exists():
        checks["424_project_spiral"] = {"exists": False, "ok": False}
        all_ok = False
    else:
        got = str(json.loads(r424.read_text(encoding="utf-8")).get("science_sha256", ""))
        ok = got == LOCKED_424_SHA
        checks["424_project_spiral"] = {"exists": True, "science_sha256": got, "ok": ok}
        if not ok:
            all_ok = False

    return {
        "n_baselines_checked": len(checks),
        "all_15_frozen_baselines_intact": all_ok,
        "per_baseline": checks,
    }


def run_campaign(*, write_files: bool = True) -> Dict[str, Any]:
    t0 = time.perf_counter()
    core = run_complete_spiral_ii_and_breaker()
    frozen_15 = check_all_fifteen_frozen_baselines()

    receipt: Dict[str, Any] = dict(core)
    receipt["generated_utc"] = datetime.now(timezone.utc).isoformat()
    receipt["frozen_baselines_audit"] = frozen_15
    receipt["wall_time_s"] = round(time.perf_counter() - t0, 3)
    receipt["science_sha256"] = compute_science_sha256(receipt)

    if write_files:
        RECEIPT_426_PATH.parent.mkdir(parents=True, exist_ok=True)
        RECEIPT_426_PATH.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")

    return receipt


if __name__ == "__main__":
    rec = run_campaign(write_files=True)
    print(f"PROJECT SPIRAL II & BREAKER (#426) COMPLETE in {rec['wall_time_s']}s")
    print(f"science_sha256: {rec['science_sha256']}")
    print(f"15/15 frozen baselines intact: {rec['frozen_baselines_audit']['all_15_frozen_baselines_intact']}")
    print(f"Sec 1 Large Sieve POT/BATS well-conditioned: {rec['sec1_arithmetic_large_sieve']['hardware_channel_readiness']}")
    print(f"Sec 2 Vaughan exact err: {rec['sec2_vaughan_factorization_compiler']['vaughan_identity_exact_verification']['max_pointwise_reconstruction_err']}")
    print(f"Sec 3 All 6 circle classes exact: {rec['sec3_harmonic_constraint_projection']['all_6_classes_exact_match']}")
    print(f"Sec 4 Vinogradov r3(101) exact: {rec['sec4_major_minor_arcs']['vinogradov_three_primes_N101']['exact_r3_101']} | adv minor caught: {rec['sec4_major_minor_arcs']['adversarial_decisive_minor_arc_counterexample']['error_contract_refused_unsafe_truncation']}")
    print(f"Sec 5 Riesz contour 256->r err: {rec['sec5_contour_deutsch_feast']['compressed_answer_relevant_contour_256_to_r']['intertwining_abs_err']}")
    print(f"Sec 6 Adaptive contour final witness: {rec['sec6_adaptive_contour_spiral']['final_witness_mass']} (speedup {rec['sec6_adaptive_contour_spiral']['speedup_vs_ambient_contour_x']}x)")
    print(f"Sec 8 POT/BATS argmax preserved: {rec['sec8_physical_pot_bats_contour']['coherent_physical_summation_accuracy']['argmax_witness_preserved_both']}")
    sr = rec["sec9_breaker_and_complexity_barriers"]["breaker_stochastic_resonance_sweep_n16"]
    print(f"Sec 9 Breaker SR: noiseless={sr['noiseless_solve_rate']} vs sigma={sr['optimal_noise_sigma']} -> {sr['optimal_noise_solve_rate']} (beats={sr['stochastic_resonance_beats_noiseless']})")
    print(f"Sec 9 Breaker Potts 3f TF24 3-COL: {rec['sec9_breaker_and_complexity_barriers']['breaker_potts_3f_critical_3col_and_mycielski']['tf24_critical_3col_solved']}")
    print(f"Sec 9 Petersen-Tseitin UNSAT certified: {rec['sec9_breaker_and_complexity_barriers']['petersen_tseitin_3xor_unsat_certificate']['machine_verified_unsat_proof']}")
