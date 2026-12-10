"""Comprehensive pytest suite for Project Spiral II & Project Breaker (#426)."""

from __future__ import annotations

import json
from pathlib import Path

from holo.bill_and_ted.spiral_ii_contour_engine import (
    run_sec1_arithmetic_large_sieve,
    run_sec2_vaughan_factorization_compiler,
    run_sec3_harmonic_constraint_projection,
    run_sec4_major_minor_arcs,
    run_sec5_contour_deutsch_feast,
    run_sec6_adaptive_contour_spiral,
    run_sec7_hidden_complexity_torture,
    run_sec8_physical_pot_bats_contour,
    run_sec9_breaker_and_complexity_barriers,
    run_sec10_compute_graph_integration,
)
from holo.bill_and_ted.spiral_ii_contour_lab import (
    RECEIPT_426_PATH,
    check_all_fifteen_frozen_baselines,
    compute_science_sha256,
    run_campaign,
)
from holo.prime_v2.runtime import HybridPrimeRuntime


def test_sec1_large_sieve_mv_bound_and_lower_frame_warning():
    res = run_sec1_arithmetic_large_sieve()
    assert res["selberg_extremal_majorant"]["majorizes_indicator_everywhere"] is True
    for g in res["gauss_sum_orthogonality_checks"]:
        assert g["abs_err"] < 1e-12
    for row in res["geometries"]:
        assert row["hilbert_duality_err"] < 1e-12
        if row["mv_bound_satisfied_clean"] is not None:
            assert row["mv_bound_satisfied_clean"] is True
    # Clustered trap satisfies MV upper bound yet destroys lower frame bound!
    clustered = res["geometries"][-1]
    assert clustered["condition_number_kappa"] > 100.0
    assert clustered["effective_readout_rank"] < clustered["n_signal_modes_M"]
    assert res["hardware_channel_readiness"]["both_4mode_hardware_frames_well_conditioned"] is True


def test_sec2_vaughan_identity_and_operator_schmidt_compiler():
    res = run_sec2_vaughan_factorization_compiler()
    assert res["vaughan_identity_exact_verification"]["exact_identity_verified"] is True
    assert res["vaughan_identity_exact_verification"]["max_pointwise_reconstruction_err"] < 1e-11
    struct = res["operator_schmidt_compiler_benchmark"]["structured_bilinear_operator"]
    assert struct["exact_schmidt_rank"] == 2
    assert struct["net_speedup_incl_discovery_x"] > 1.5
    adv = res["operator_schmidt_compiler_benchmark"]["adversarial_random_operator_negative_control"]
    assert adv["factorization_refused_honestly"] is True
    assert adv["honest_probe_overhead_ratio"] > 1.0


def test_sec3_all_six_harmonic_constraint_classes_exact():
    res = run_sec3_harmonic_constraint_projection()
    assert res["all_6_classes_exact_match"] is True
    assert len(res["classes"]) == 6
    for c in res["classes"]:
        assert c["count_exact_match"] is True
        assert c["witness_verified"] is True


def test_sec4_major_minor_vinogradov_and_adversarial_spike_caught():
    res = run_sec4_major_minor_arcs()
    vino = res["vinogradov_three_primes_N101"]
    assert vino["exact_circle_match"] is True
    assert vino["exact_r3_101"] > 100
    assert vino["major_arc_explains_fraction"] > 0.70
    adv = res["adversarial_decisive_minor_arc_counterexample"]
    assert adv["naive_truncation_flipped_answer"] is True
    assert adv["error_contract_refused_unsafe_truncation"] is True


def test_sec5_riesz_feast_contour_equivalence_and_compression():
    res = run_sec5_contour_deutsch_feast()
    assert res["ergodic_chain_equivalence"]["exact_equivalence_verified"] is True
    assert res["period6_oscillating_trap_exclusion"]["riesz_eliminates_periodic_oscillation"] is True
    assert res["period6_oscillating_trap_exclusion"]["raw_power_T100_err_never_converges"] > 0.5
    comp = res["compressed_answer_relevant_contour_256_to_r"]
    assert comp["discovered_ho_kalman_rank_r"] <= 4
    assert comp["intertwining_abs_err"] < 1e-8
    assert res["selberg_delange_hankel_contour_check"]["abs_err"] < 1e-6


def test_sec6_adaptive_contour_spiral_shortens_and_cuts_trap():
    res = run_sec6_adaptive_contour_spiral()
    revs = res["revolutions"]
    assert len(revs) == 4
    assert revs[0]["trap_leak_mass"] > 0.35
    assert revs[-1]["trap_leak_mass"] < 1e-6
    assert abs(res["final_witness_mass"] - 1.0) < 1e-6
    assert res["speedup_vs_ambient_contour_x"] > 100.0


def test_sec7_hidden_complexity_pseudospectrum_and_gap_exposed():
    res = run_sec7_hidden_complexity_torture()
    assert res["adversarial_pathologies_tested"] == 7
    # Non-normal pseudospectrum explodes resolvent norm even with gap=0.5!
    nn = res["cases"][2]
    assert nn["resolvent_norm_on_contour"] > 1e5
    assert nn["contour_err_under_1e6_noise"] > 1e-2
    # Multiple lambda=1 classes prove trap leakage without Orbit-to-Cut
    assert res["cases"][4]["contour_rank_captured"] == 3


def test_sec8_pot_bats_physical_shift_stability_and_conjugate_halving():
    res = run_sec8_physical_pot_bats_contour()
    assert res["measured_anchors_consumed"]["usb_hardware_touched"] is False
    assert res["conjugate_symmetric_measurement_halving"]["measurement_reduction_x"] == 2.0
    assert res["coherent_physical_summation_accuracy"]["argmax_witness_preserved_both"] is True
    # Must honestly expose naive inner-arc feedback instability and stabilize via conjugate-adjoint!
    assert any(not row["naive_single_loop_stable"] for row in res["shift_stability_audit"])
    assert all(row["conjugate_adjoint_unconditionally_stable"] for row in res["shift_stability_audit"])


def test_sec9_breaker_assault_and_complexity_barriers():
    res = run_sec9_breaker_and_complexity_barriers()
    # Critical 3-SAT solved with Theta(n) oscillators (not 2^n unary!)
    sat12 = res["breaker_critical_3sat_theta_n_scaling"][0]
    assert sat12["n_vars_physical_dof"] == 12
    assert sat12["solve_rate_verified_t0"] >= 0.5
    # Potts 3f beats #400's 0/12 TF24 linear-wave failure
    col = res["breaker_potts_3f_critical_3col_and_mycielski"]
    assert col["tf24_solve_rate"] > 0.5
    assert col["mycielski_M3_grotzsch_11v_chi4"]["triangles_count"] == 0
    assert col["mycielski_M3_grotzsch_11v_chi4"]["exact_3col_unsat_verified"] is True
    assert col["mycielski_M3_grotzsch_11v_chi4"]["zero_false_positives"] is True
    assert col["mycielski_M4_23v_chi5"]["zero_false_positives"] is True
    # Petersen-Tseitin UNSAT machine-certified
    pet = res["petersen_tseitin_3xor_unsat_certificate"]
    assert pet["machine_verified_unsat_proof"] is True
    # 2-QBF exact
    qbf = res["harmonic_2qbf_demo"]
    assert qbf["true_2qbf_verified"] is True
    assert qbf["false_2qbf_refuted"] is True
    assert len(res["five_barriers_challenged_audit"]) == 5


def test_sec10_compute_graph_and_hybrid_runtime_wiring():
    res = run_sec10_compute_graph_integration()
    assert res["no_competing_runtime_created"] is True
    assert res["pass_vaughan_bilinear_factorize"]["operator_schmidt_rank"] == 1
    assert res["pass_compile_riesz_contour_feast"]["conjugate_halving_applied"] is True
    assert res["pass_compile_riesz_contour_feast"]["physical_shifts_required"] == 4
    assert res["pass_certify_major_minor_truncation"]["truncation_certified_sound"] is True

    rt = HybridPrimeRuntime(compile_ane=False)
    cg = rt.solve_spiral_ii(mode="compute_graph")
    assert cg["no_competing_runtime_created"] is True


def test_receipt_426_deterministic_and_15_frozen_baselines_intact():
    assert check_all_fifteen_frozen_baselines()["all_15_frozen_baselines_intact"] is True
    assert RECEIPT_426_PATH.exists()
    locked = json.loads(RECEIPT_426_PATH.read_text(encoding="utf-8"))
    fresh = run_campaign(write_files=False)
    assert compute_science_sha256(fresh) == locked["science_sha256"]
    assert locked["epistemic_sentinels"]["zero_usb_hardware_touches"] is True
    assert locked["epistemic_sentinels"]["all_five_424_barriers_systematically_challenged"] is True
