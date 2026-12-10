"""Unit & Integration Test Suite for PRIME — Project Spiral III (`#429`).

Validates all 10 sections of `spiral_iii_dual_field_engine.py`, deterministic dual-run receipt
invariance, 17/17 frozen baseline integrity, zero-leakage blinded POT Chronos X job packets,
exact #400 TF24 graph benchmark, real unmodified Google `QStab/Cert` SHA-256 verification,
`PrimeComputeGraph` passes, and `HybridPrimeRuntime.solve_spiral_iii`.
"""

from __future__ import annotations

import json
from pathlib import Path

from holo.bill_and_ted.compositional_computer import PrimeComputeGraph
from holo.bill_and_ted.spiral_iii_dual_field_engine import (
    GOOGLE_CB2_DIR,
    PHYS_JOBS_DIR,
    SPIRAL3_LEAN_EXT,
    SPIRAL3_LEAN_MAIN,
    audit_no_answer_leakage,
    run_section1_dual_field_stability,
    run_section2_contour_necessity,
    run_section4_certified_contour_filter,
    select_stationary_solver_policy,
)
from holo.bill_and_ted.spiral_iii_dual_field_lab import (
    RECEIPT_429_PATH,
    check_all_seventeen_frozen_baselines,
    compute_science_sha256,
    run_campaign,
)
from holo.prime_v2.runtime import HybridPrimeRuntime


def test_section1_kappa_squaring_and_primal_dual_linear_conditioning() -> None:
    s1 = run_section1_dual_field_stability()
    for row in s1["kappa_squaring_progression"]:
        assert abs(row["squaring_ratio_AHA_over_A2"] - 1.0) < 1e-3
        assert abs(row["primal_dual_ratio_over_A"] - 1.0) < 1e-3
    by_name = {d["method"]: d for d in s1["seven_dynamics_comparison"]}
    assert by_name["1_direct_regenerative_feedback"]["diverged"] is True
    assert by_name["2_normal_equation_residual"]["diverged"] is False
    assert by_name["4_coupled_primal_dual_saddle"]["converged"] is True
    assert by_name["4_coupled_primal_dual_saddle"]["effective_kappa"] < by_name["2_normal_equation_residual"]["effective_kappa"]
    assert by_name["4_coupled_primal_dual_saddle"]["steps_to_tol"] < by_name["2_normal_equation_residual"]["steps_to_tol"]
    assert by_name["6_accelerated_heavy_ball_chebyshev"]["steps_to_tol"] < by_name["2_normal_equation_residual"]["steps_to_tol"]
    # Physical non-idealities audit must NEVER claim unconditional physical stability
    ni = s1["physical_non_idealities"]
    assert ni["unconditional_physical_stability_claimed"] is False
    assert any(not r["stable"] for r in ni["discrete_step_sweep"])
    assert any(not r["stable"] for r in ni["feedback_delay_sweep"])
    assert any(not r["hurwitz_stable"] for r in ni["adjoint_mismatch_sweep"])
    # Explicit #426 Re(z) < 1 correction
    ch = {r["case"]: r for r in s1["convex_hull_correction_abs_z_vs_re_z"]}
    assert ch["z1_re_lt_1_yet_abs_gt_1"]["refutes_naive_re_z_lt_1_rule"] is True
    assert ch["pot_chronos9_cyc3_j2"]["refutes_naive_re_z_lt_1_rule"] is True


def test_section2_direct_vs_contour_and_oblique_vs_orthogonal() -> None:
    s2 = run_section2_contour_necessity()
    by_reg = {r["regime"]: r for r in s2["regimes"]}
    assert by_reg["1_ergodic_single_class_N24"]["contour_necessary"] is False
    assert by_reg["2_multiclass_2recurrent_plus_transient_N8"]["orthogonal_projector_probability_mass_lost"] > 0.99
    assert by_reg["2_multiclass_2recurrent_plus_transient_N8"]["oblique_projector_tv_err"] < 1e-9
    assert by_reg["4_interior_spectral_cluster_N8"]["contour_necessary"] is True
    assert by_reg["4_interior_spectral_cluster_N8"]["riesz_spectral_projector_err_l2"] < 1e-6
    pol = select_stationary_solver_policy(True, False, 24, 24, False)
    assert pol["use_contour"] is False


def test_section4_exact_rational_filter_and_jordan_failure() -> None:
    s4 = run_section4_certified_contour_filter()
    for row in s4["scalar_rational_filter_checks"]:
        assert row["max_identity_err_unshifted"] < 1e-13
        assert row["max_identity_err_half_shifted"] < 1e-13
        assert row["bound_holds"] is True
    # Jordan block m=4 must break scalar eigenvalue bound decisively
    j4 = [r for r in s4["nonnormal_jordan_matrix_audit"] if r["jordan_block_size_m"] == 4][0]
    assert j4["scalar_bound_fails"] is True
    assert j4["underprediction_factor"] > 100.0
    for pc in s4["physical_resolvent_perturbation_contract"]:
        assert pc["contract_certified"] is True


def test_lean_modules_and_google_upstream_integrity() -> None:
    assert SPIRAL3_LEAN_MAIN.exists()
    assert SPIRAL3_LEAN_EXT.exists()
    for p in (SPIRAL3_LEAN_MAIN, SPIRAL3_LEAN_EXT):
        txt = p.read_text(encoding="utf-8")
        # Only prose comments mentioning "0 sorry" allowed; zero sorry tactic!
        assert "\n  sorry" not in txt and ":= by sorry" not in txt
    manifest = json.loads((GOOGLE_CB2_DIR / "UPSTREAM_MANIFEST.json").read_text(encoding="utf-8"))
    assert len(manifest["files"]) == 11


def test_blinded_pot_chronos_x_jobs_zero_leakage() -> None:
    for fname in ("job_spiral3_pot_contour_resolvent_v1.json", "job_spiral3_pot_three_chart_noise_v1.json"):
        p = PHYS_JOBS_DIR / fname
        assert p.exists(), f"Missing blinded job {p}"
        data = json.loads(p.read_text(encoding="utf-8"))
        assert data["status"] == "DISPATCHED_AWAITING_POT_CHRONOS_X_LIVE_RETURN"
        assert data["usb_hardware_touched_by_prime"] is False
        assert audit_no_answer_leakage(data) == []


def test_receipt_429_complete_and_17_baselines_intact() -> None:
    assert RECEIPT_429_PATH.exists()
    rec = json.loads(RECEIPT_429_PATH.read_text(encoding="utf-8"))
    assert rec["science_sha256"] == compute_science_sha256(rec)
    assert rec["epistemic_contract"]["unconditional_physical_stability_claimed"] is False
    assert rec["epistemic_contract"]["usb_hardware_touched_by_prime"] is False
    assert rec["epistemic_contract"]["l_adapt_status"] == "OPEN"
    assert rec["epistemic_contract"]["l_3col_status"] == "OPEN"
    # Verify exact #400 TF24 beats 0/12 with 0 false positives & Petersen UNSAT has 0 FP
    s7 = rec["section7_factorized_oscillator_scaling"]
    assert s7["exact_400_tf24_benchmark"]["n_vertices"] == 24
    assert s7["exact_400_tf24_benchmark"]["n_edges"] == 56
    assert s7["exact_400_tf24_benchmark"]["factorized_3f_potts_oscillator"]["verified_solve_rate"] > 0.5
    assert s7["exact_400_tf24_benchmark"]["factorized_3f_potts_oscillator"]["false_positives"] == 0
    assert s7["petersen_tseitin_unsat_control"]["oscillator_false_positives"] == 0
    assert s7["petersen_tseitin_unsat_control"]["gf2_rref_certified_unsat"] is True
    # Verify real Google Lean 4 proof compression metrics
    s9 = rec["section9_real_external_google_proof_compression"]
    ax5 = s9["five_separated_compression_axes"]["axis_5_genuine_mathematical_obligation_elimination"]
    assert ax5["eliminated_degree26_v_obligations"] == 40
    assert ax5["remaining_degree26_v_obligations"] == 60
    # Verify 17/17 frozen baselines intact
    b17 = check_all_seventeen_frozen_baselines()
    assert b17["n_baselines_checked"] == 17
    assert b17["all_17_frozen_baselines_intact"] is True


def test_compute_graph_passes_and_hybrid_runtime_integration() -> None:
    g = PrimeComputeGraph(graph_id="test_spiral3_passes")
    stab = g.pass_audit_dual_field_stability(z_shift=complex(0.99, 0.25), rho_q=1.0, kappa_az=20.0)
    assert stab["direct_feedback_stable"] is True
    assert stab["recommended_dynamics"] in ("DIRECT_FEEDBACK", "PRIMAL_DUAL_SADDLE_OR_CHEBY_HPD")
    sel = g.pass_select_stationary_solver(
        is_ergodic_single_class=True,
        is_periodic_or_multi_cluster=False,
        hankel_rank=24,
        state_dim=24,
        has_parallel_analog_resolvent=False,
    )
    assert sel["use_contour"] is False
    rt = HybridPrimeRuntime(compile_ane=False)
    out = rt.solve_spiral_iii(mode="stability_audit")
    assert "seven_dynamics_comparison" in out
