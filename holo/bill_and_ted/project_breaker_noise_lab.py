"""Deterministic Experiment Runner for PRIME — Project Breaker Noise Geometry (`#427`).

Seals ALL 10 sections of Project Breaker (Ercsey-Ravasz CTDS energy audit, Javanmard-Mirrokni-Woodruff
q-stability on [1/2, 9], pre-noise vs post-noise chart discovery, Bonami-Beckner continuation,
unified Fourier/Circle/Contour commutation audit, inverse-noise & parametric-gain SNR audit,
Google 169.7 GiB Lean proof-compression benchmark A-D, dimension-independent reductions,
decisive 3-chart physical noise benchmark, and PrimeComputeGraph integration).
Also verifies ALL 16 frozen baselines (`#401`, `#410`–`#424`, `#426`) bit-for-bit intact!
"""

from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import time
from typing import Any, Dict

from holo.bill_and_ted.project_breaker_noise_engine import run_complete_project_breaker
from holo.bill_and_ted.spiral_ii_contour_lab import check_all_fifteen_frozen_baselines

ROOT = Path(__file__).resolve().parents[2]
RECEIPT_427_PATH = ROOT / "holo" / "runs" / "bill_and_ted" / "project_breaker_427_receipt.json"
LOCKED_426_SHA = "b902570e9f5f4a0886eaa18b8440c947b27a905c95b2b076bf94ae63726ae86b"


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


def check_all_sixteen_frozen_baselines() -> Dict[str, Any]:
    """Verify #401 + #410-#424 via canonical #426 checker PLUS locked #426 Spiral II receipt."""
    base15 = check_all_fifteen_frozen_baselines()
    checks = dict(base15["per_baseline"])
    all_ok = bool(base15["all_15_frozen_baselines_intact"])

    r426 = ROOT / "holo" / "runs" / "bill_and_ted" / "spiral_ii_426_receipt.json"
    if not r426.exists():
        checks["426_spiral_ii"] = {"exists": False, "ok": False}
        all_ok = False
    else:
        got = str(json.loads(r426.read_text(encoding="utf-8")).get("science_sha256", ""))
        ok = got == LOCKED_426_SHA
        checks["426_spiral_ii"] = {"exists": True, "science_sha256": got, "ok": ok}
        if not ok:
            all_ok = False

    return {
        "n_baselines_checked": len(checks),
        "all_16_frozen_baselines_intact": all_ok,
        "per_baseline": checks,
    }


def run_campaign(*, write_files: bool = True) -> Dict[str, Any]:
    t0 = time.perf_counter()
    core = run_complete_project_breaker()
    frozen_16 = check_all_sixteen_frozen_baselines()

    receipt: Dict[str, Any] = dict(core)
    receipt["generated_utc"] = datetime.now(timezone.utc).isoformat()
    receipt["frozen_baselines_audit"] = frozen_16
    receipt["wall_time_s"] = round(time.perf_counter() - t0, 3)
    receipt["science_sha256"] = compute_science_sha256(receipt)

    if write_files:
        RECEIPT_427_PATH.parent.mkdir(parents=True, exist_ok=True)
        RECEIPT_427_PATH.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")

    return receipt


if __name__ == "__main__":
    rec = run_campaign(write_files=True)
    print(f"PROJECT BREAKER NOISE GEOMETRY (#427) COMPLETE in {rec['wall_time_s']}s")
    print(f"science_sha256: {rec['science_sha256']}")
    print(f"16/16 frozen baselines intact: {rec['frozen_baselines_audit']['all_16_frozen_baselines_intact']}")
    print(f"Sec 1 CTDS vs PRIME (n=20): {rec['sec1_ctds_vs_prime_oscillators']['critical_3sat_comparison_n12_16_20'][-1]}")
    print(f"Sec 2 q-Stability theorems verified: {rec['sec2_boolean_fourier_q_stability']['verified_theorems']}")
    print(f"Sec 3 Chart regimes A/B/D acc: {[r['empirical_accuracy'] for r in rec['sec3_noise_stable_chart_discovery']['four_regimes_A_to_D']]}")
    print(f"Sec 4 Continuation 7-method solve rates: {[(r['method'], r['solve_rate_n16']) for r in rec['sec4_noise_controlled_continuation']['seven_method_benchmark_critical_3sat_n16']]}")
    print(f"Sec 5 Commutation audit: {rec['sec5_unified_harmonic_contour_algebra']['commutation_audit']}")
    print(f"Sec 6 Parametric SNR delta: {rec['sec6_inverse_noise_and_precision_audit']['parametric_gain_snr_invariance_check']}")
    print(f"Sec 7 Proof compression A-D kernel speedups: {[(x['level'][0], x['size_compression_x'], x['kernel_verification_speedup_x']) for x in rec['sec7_google_lean_proof_compression_benchmark']['executable_29_slab_benchmark']['four_strictly_separated_compression_levels']]}")
    print(f"Sec 9 3-Chart benchmark: C beats A&B={rec['sec9_decisive_3chart_physical_noise_benchmark']['chart_C_beats_A_and_B']} ({rec['sec9_decisive_3chart_physical_noise_benchmark']['error_reduction_C_vs_A_x']}x) | Blind 12: {rec['sec9_decisive_3chart_physical_noise_benchmark']['phase2_blind_unsupplied_chart_discovery_12_frozen_instances']}")
