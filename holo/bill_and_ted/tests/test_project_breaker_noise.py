"""Comprehensive pytest suite for Project Breaker Noise Geometry (#427)."""

from __future__ import annotations

import json

from holo.bill_and_ted.project_breaker_noise_engine import (
    run_sec1_ctds_vs_prime_oscillators,
    run_sec2_boolean_fourier_q_stability,
    run_sec3_noise_stable_chart_discovery,
    run_sec4_noise_controlled_continuation,
    run_sec5_unified_harmonic_contour_algebra,
    run_sec6_inverse_noise_and_precision_audit,
    run_sec7_google_lean_proof_compression_benchmark,
    run_sec8_dimension_independent_reductions,
    run_sec9_decisive_3chart_physical_noise_benchmark,
    run_sec10_breaker_compute_graph_integration,
)
from holo.bill_and_ted.project_breaker_noise_lab import (
    RECEIPT_427_PATH,
    check_all_sixteen_frozen_baselines,
    compute_science_sha256,
    run_campaign,
)
from holo.prime_v2.runtime import HybridPrimeRuntime


def test_sec1_ctds_energy_vs_prime_bounded_oscillators():
    res = run_sec1_ctds_vs_prime_oscillators()
    rows = res["critical_3sat_comparison_n12_16_20"]
    assert len(rows) == 3
    for r in rows:
        assert r["dpll_cdcl_digital"]["solve_rate"] == 1.0
        assert r["prime_bounded_3wave_sr"]["solve_rate"] >= 0.5


def test_sec2_q_stability_interval_sharp_q9_q10_and_rare_sat_scope():
    res = run_sec2_boolean_fourier_q_stability()
    vt = res["verified_theorems"]
    assert vt["all_balanced_obey_q_half_lower_bound"] is True
    assert vt["all_balanced_obey_courtade_kumar_q1"] is True
    assert vt["all_balanced_obey_q9_upper_bound"] is True
    assert vt["maj3_violates_dictator_at_q10_sharp_ceiling"] is True
    assert vt["rare_witness_sat_violates_balanced_bound_proving_scope_limit"] is True


def test_sec3_prenoise_chart_beats_postnoise_and_exposes_degree_tradeoff():
    res = run_sec3_noise_stable_chart_discovery()
    regimes = res["four_regimes_A_to_D"]
    acc_A = regimes[0]["empirical_accuracy"]
    acc_B = regimes[1]["empirical_accuracy"]
    acc_D = regimes[3]["empirical_accuracy"]
    assert regimes[0]["physical_benefit"] is False
    assert regimes[1]["physical_benefit"] is True
    assert acc_B > acc_A + 0.20
    assert acc_D > acc_B + 0.05
    # Tradeoff honestly exposed: auxiliary single-bit constraint jumps deg 1 -> 6
    assert res["honest_constraint_degree_tradeoff"]["aux_constraint_x0_degree_before_vs_after"] == [1, 6]


def test_sec4_continuation_beats_deterministic_and_exposes_3xor_trap():
    res = run_sec4_noise_controlled_continuation()
    rows = res["seven_method_benchmark_critical_3sat_n16"]
    assert len(rows) == 7
    det = rows[0]["solve_rate_n16"]
    comb = rows[-1]["solve_rate_n16"]
    assert comb > det
    trap = res["adversarial_smoothing_trap_pure_3xor"]
    assert trap["deg1_fourier_energy"] == 0.0
    assert trap["deg2_fourier_energy"] == 0.0
    assert trap["deg3_fourier_energy"] > 0.2
    assert trap["signal_attenuation_at_rho_0.25_x"] == 64.0


def test_sec5_fourier_circle_contour_commutation_and_counterexamples():
    res = run_sec5_unified_harmonic_contour_algebra()
    ca = res["commutation_audit"]
    assert ca["commutes_on_cayley_operators"] is True
    assert ca["does_not_commute_across_mismatched_groups"] is True
    assert ca["does_not_commute_on_asymmetric_witness_projector"] is True


def test_sec6_inverse_noise_and_parametric_gain_snr_invariance():
    res = run_sec6_inverse_noise_and_precision_audit()
    assert res["parametric_gain_snr_invariance_check"]["parametric_gain_creates_zero_new_information"] is True
    assert res["chart_error_reduction_vs_direct_x"] > 5.0
    assert len(res["seven_strategy_comparison"]) == 7


def test_sec7_google_lean_proof_compression_levels_A_to_D():
    res = run_sec7_google_lean_proof_compression_benchmark()
    tel = res["google_corpus_telemetry"]
    assert tel["total_lean_files"] == 656221
    assert tel["total_uncompressed_gib"] == 169.7
    lvls = res["executable_29_slab_benchmark"]["four_strictly_separated_compression_levels"]
    assert len(lvls) == 4
    # A & B do NOT speed up kernel verification (1.0x), while C & D genuinely shrink kernel AST!
    assert lvls[0]["kernel_verification_speedup_x"] == 1.0
    assert lvls[1]["kernel_verification_speedup_x"] == 1.0
    assert lvls[2]["kernel_verification_speedup_x"] > 5.0
    assert lvls[3]["kernel_verification_speedup_x"] > 100.0


def test_sec8_dimension_independent_positive_and_expander_negative():
    res = run_sec8_dimension_independent_reductions()
    assert all(r["dimension_independent"] for r in res["positive_symmetric_low_degree_reduction"])
    assert all(not r["dimension_independent"] for r in res["adversarial_expander_high_rank_control"])
    ranks = [r["spectral_rank_for_95pct_energy"] for r in res["adversarial_expander_high_rank_control"]]
    assert ranks[-1] > ranks[0]


def test_sec9_decisive_3chart_and_blind_unsupplied_chart_discovery():
    res = run_sec9_decisive_3chart_physical_noise_benchmark()
    assert res["chart_C_beats_A_and_B"] is True
    assert res["error_reduction_C_vs_A_x"] > 2.5
    assert res["phase2_blind_unsupplied_chart_discovery_12_frozen_instances"]["blind_discovery_strictly_improves_robustness"] is True


def test_sec10_compute_graph_and_runtime_wiring():
    res = run_sec10_breaker_compute_graph_integration()
    assert res["no_competing_runtime_created"] is True
    assert res["pass_certify_noise_stable_chart"]["chart_certified_beneficial"] is True
    rt = HybridPrimeRuntime(compile_ane=False)
    cg = rt.solve_project_breaker(mode="compute_graph")
    assert cg["no_competing_runtime_created"] is True


def test_receipt_427_deterministic_and_16_frozen_baselines_intact():
    assert check_all_sixteen_frozen_baselines()["all_16_frozen_baselines_intact"] is True
    assert RECEIPT_427_PATH.exists()
    locked = json.loads(RECEIPT_427_PATH.read_text(encoding="utf-8"))
    fresh = run_campaign(write_files=False)
    assert compute_science_sha256(fresh) == locked["science_sha256"]
    assert locked["epistemic_sentinels"]["zero_usb_hardware_touches"] is True
    assert locked["epistemic_sentinels"]["balanced_q_stability_misapplied_to_rare_sat"] is False
