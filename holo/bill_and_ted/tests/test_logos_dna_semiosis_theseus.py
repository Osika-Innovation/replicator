"""Tests for PRIME #431: Mathematical DNA, SEMIOSIS-0 & THESEUS-0."""

from __future__ import annotations

import json
from pathlib import Path

from holo.bill_and_ted.logos_dna_engine import (
    EXPECTED_POT_SCIENCE_SHA256,
    LogosDnaGermline,
    LogosGene,
    SubstrateIntertwiner,
    exact_rational_nullspace,
    run_composed_dna_0,
    run_depth_law_0,
    run_hankel_atlas_0,
    run_inferential_partial_crossing_0,
    run_invariant_dna_0,
    run_logos_dna_suite,
    run_meta_type_dna_0,
    run_molecule_dna_0,
    run_port_hamiltonian_dna_0,
    run_regeneration_calculus_observer_0,
    run_schur_farkas_brain_0,
    run_semiosis_0,
    run_zero_param_delta_dna_0,
)
from holo.bill_and_ted.logos_dna_lab import (
    COMPOSED_RECEIPT_PATH,
    DEPTH_RECEIPT_PATH,
    HANKEL_RECEIPT_PATH,
    INFERENTIAL_RECEIPT_PATH,
    INVARIANT_RECEIPT_PATH,
    LEAN_PATH,
    META_TYPE_RECEIPT_PATH,
    MOLECULE_RECEIPT_PATH,
    PORT_RECEIPT_PATH,
    RECEIPT_PATH,
    REGENERATION_RECEIPT_PATH,
    SCHUR_BRAIN_RECEIPT_PATH,
    ZERO_PARAM_RECEIPT_PATH,
    _check_lean_module,
)


def test_lean_dna_module_zero_sorry_zero_classical() -> None:
    assert LEAN_PATH.exists()
    audit = _check_lean_module()
    assert audit["verified"] is True
    assert audit["returncode"] == 0
    assert audit["theorem_count_checked"] == 67
    assert audit["zero_sorry"] is True
    assert audit["zero_classical_choice"] is True
    assert audit["zero_stderr_warnings"] is True


def test_weismann_mirage_firewall_and_apoptosis_unit() -> None:
    germ = LogosDnaGermline()
    mirage = LogosGene(
        gene_id="G_TEST_MIRAGE",
        definition="false_invariant",
        domain_assumptions=("A1",),
        cert_valid=False,
        cert_method="FAILED_CHECK",
        cert_sha256="deadbeef",
        theorem_proved=False,
        net_karma=999.0,
    )
    assert germ.admit(mirage, coherence_high=True) is False
    assert len(germ.rejected_mirages) == 1

    junk = LogosGene(
        gene_id="G_TEST_JUNK",
        definition="slow_tautology",
        domain_assumptions=("A1",),
        cert_valid=True,
        cert_method="TRIVIAL",
        cert_sha256="cafebabe",
        theorem_proved=True,
        net_karma=-5.0,
    )
    assert germ.admit(junk, coherence_high=True) is False
    assert len(germ.pruned_apoptosis) == 1

    good = LogosGene(
        gene_id="G_TEST_VALID",
        definition="x == x",
        domain_assumptions=("WORLD_SYM",),
        cert_valid=True,
        cert_method="EXACT",
        cert_sha256="0123456789abcdef",
        expressions={
            "CPU_EXACT": SubstrateIntertwiner("CPU_EXACT", "x", "x", 0.0, 1e-9, 1.0, True)
        },
        theorem_proved=True,
        net_karma=50.0,
    )
    assert germ.admit(good) is True
    assert good.can_express("CPU_EXACT") is True
    affected = germ.invalidate_world_assumption("WORLD_SYM", "lid shifted")
    assert affected == ["G_TEST_VALID"]
    assert good.theorem_proved is True
    assert good.can_express("CPU_EXACT") is False


def test_semiosis_0_real_pot_probe_and_causal_transfer() -> None:
    sem = run_semiosis_0()
    assert sem["pot_receipt_science_sha256"] == EXPECTED_POT_SCIENCE_SHA256
    assert sem["live_usb_touched"] is False

    heart = sem["pot_unsupervised_heart"]
    assert heart["live_shots_charged"] == 97
    assert heart["probe_c1_accuracy"] == 1.0
    assert heart["probe_c2_accuracy"] == 1.0
    assert heart["probe_b_passive_lid_gauge_err"] > 0.20

    fw = sem["mind_firewall_and_epigenetics"]
    assert fw["admitted_parity_gene"] is True
    assert fw["admitted_frustration_gene"] is True
    assert fw["mirage_lid_gauge_blocked"] is True
    assert fw["mirage_count_admitted"] == 0
    assert fw["ideal_z2_theorem_still_proved"] is True
    assert fw["ideal_z2_can_express_after_pot_lid_asymmetry"] is False
    assert fw["spurious_3sat_pruned_by_apoptosis"] is True

    tx = sem["unseen_causal_transfer_n8_to_n20"]
    assert tx["arm_c_semiosis0_correct"] == tx["n_instances"] == 32
    assert tx["arm_c_semiosis0_false_positives"] == 0
    assert tx["arm_b_sham_false_positives"] > 0
    assert tx["amortized_speedup_vs_fixed"] > 2.0
    assert tx["net_karma_saved_ops"] > 0
    assert tx["ood_crit_3sat_domain_applicable"] is False
    assert tx["automatization_barrier_closed"] is False


def test_theseus_0_and_persisted_receipt_parity() -> None:
    assert RECEIPT_PATH.exists()
    saved = json.loads(RECEIPT_PATH.read_text(encoding="utf-8"))
    live = run_logos_dna_suite()
    assert live["science_sha256"] == saved["science_sha256"]
    assert saved["dual_run_bit_identical"] is True

    ths = live["theseus_0"]
    gates = ths["ins48_anti_sabotage_gates"]
    assert gates["all_5_gates_passed"] is True
    assert gates["gate1_overfit16_acc"] == 1.0
    assert gates["gate2_grad_ratio"] < 50.0
    assert gates["gate3_pr_z1"] > 3.0 and gates["gate3_pr_z2"] > 3.0
    assert gates["gate4_beats_nulls_pass"] is True

    prog = ths["progressive_plank_replacement"]
    assert prog["stage_0_neural_3of3"]["id_acc"] == 1.0
    assert prog["stage_0_neural_3of3"]["ood_acc"] < 0.5
    assert prog["stage_1_plank1_symbolic_stitch"]["theseus_aligned_bridge_id_acc"] == 1.0
    assert prog["stage_2_planks12_symbolic_stitch"]["theseus_aligned_bridge_id_acc"] == 1.0
    assert prog["stage_3a_full_symbolic_cpu_organ"]["active_neural_params"] == 0
    assert prog["stage_3a_full_symbolic_cpu_organ"]["ood_acc"] == 1.0
    assert prog["stage_3b_live_pot_physical_intertwiner"]["exact_agreement_with_cpu_organ"] is True

    plast = ths["plasticity_frontier_negative_control"]
    assert plast["frozen_3of3_symbolic_novel_ood_acc"] < 0.6
    assert plast["hybrid_certified_core_plus_plastic_frontier_novel_ood_acc"] >= 0.95
    assert plast["zero_catastrophic_forgetting_verified"] is True
    assert plast["proves_frontier_plasticity_necessary"] is True


def test_invariant_dna_0_blind_oxigen_identifiability_and_fsa() -> None:
    assert INVARIANT_RECEIPT_PATH.exists()
    saved = json.loads(INVARIANT_RECEIPT_PATH.read_text(encoding="utf-8"))
    live = run_invariant_dna_0()
    assert live["science_sha256"] == saved["science_sha256"]
    assert saved["dual_run_bit_identical"] is True

    exp_a = live["experiment_a_blind_oxigen_conservation"]
    assert exp_a["mixed_corpus_without_domain_split_nullspace_dim"] == 0
    split = exp_a["blind_epigenetic_domain_split"]
    assert split["domain_purity"] == 1.0
    assert split["D1_true_ionic_captured"] == 16
    assert split["D1_metallic_false_positives"] == 0
    assert split["D2_metallic_correctly_abstained"] == 10

    law = exp_a["discovered_conservation_law"]
    assert law["identifiable_unique_ray"] is True
    assert law["matches_true_oxidation_states_exact"] is True
    assert law["unseen_heldout_crystals_zero_residual"] == 8

    ctrl = exp_a["identifiability_vs_empirical_coincidence_controls"]
    assert ctrl["underdetermined_rejected_by_mind"] is True
    assert ctrl["underdetermined_unseen_heldout_hits"] == 0
    assert ctrl["disconnected_components_dim_before_bridge"] == 2
    assert ctrl["disconnected_dim_after_single_Na2O_bridge"] == 1
    assert ctrl["overdetermined_random_16rows_nullspace_dim"] == 0

    fsa = exp_a["auto_compiled_oxigen_doob_fsa"]
    assert fsa["max_cut_conservation_drift"] < 1e-14
    assert fsa["doob_fsa_neutral_rate"] == 1.0
    assert fsa["unconstrained_neutral_rate"] < 0.25


def test_invariant_dna_0_symmetry_pot_pleroma_and_recursive_chain() -> None:
    live = run_invariant_dna_0()
    exp_b = live["experiment_b_blind_symmetry_dna_0"]
    b1 = exp_b["world_b1_scrambled_z6_vs_hardcoded_fft"]
    assert b1["discovered_commutator_defect"] < 0.05
    assert b1["schur_intertwiner_cert_err"] < 1e-12
    assert b1["arm_symmetry_dna_theseus_ood_acc"] == 1.0
    assert b1["dna_strictly_beats_hardcoded_fft_on_scrambled_ring"] is True

    b2 = exp_b["world_b2_hidden_eisenstein_cubic"]
    assert b2["pleroma_3way_unit_sum_abs"] < 1e-14
    assert b2["eisenstein_dna_intertwiner_ood_acc"] == 1.0
    assert b2["eisenstein_strictly_beats_raw_linear"] is True

    b3 = exp_b["world_b3_real_pot_broken_symmetry_audit"]
    assert b3["live_usb_touched"] is False
    assert b3["unanchored_certified_at_5pct"] is False
    assert b3["capacitive_anchored_mag_certified_at_5pct"] is True
    assert b3["capacitive_anchored_complex_certified_at_5pct"] is False

    b4 = exp_b["world_b4_asymmetry_abstention_and_pleroma_litmus"]
    assert b4["asymmetry_abstained_zero_fake_genes"] is True
    assert b4["pleroma_opposite_contradictions_plus1_minus1"]["signed_global_sum"] == 0.0
    assert b4["pleroma_opposite_contradictions_plus1_minus1"]["parseval_orthogonal_power"] == 2.0
    assert b4["pleroma_opposite_contradictions_plus1_minus1"]["genuine_pleroma_consistent"] is False
    assert b4["pleroma_genuine_consistent_zero_nonzero_field"]["genuine_pleroma_consistent"] is True
    assert b4["pleroma_dead_zero_activity_rejected"]["genuine_pleroma_consistent"] is False

    exp_c = live["experiment_c_recursive_invariant_chain"]
    assert exp_c["cycle_1_fiber_quotient"]["quotient_dim"] == 4
    assert exp_c["cycle_1_fiber_quotient"]["intertwiner_defect"] < 1e-12
    assert exp_c["cycle_2_quotient_symmetry_invariant"]["compressed_dim"] == 2
    assert exp_c["cycle_2_quotient_symmetry_invariant"]["composed_R2_o_R1_defect"] < 1e-12
    assert exp_c["cycle_2_quotient_symmetry_invariant"]["total_compression_ratio"] == 8.0
    assert exp_c["p_vs_np_expander_negative_control"]["no_nontrivial_invariant_found"] is True


def test_exact_rational_nullspace_unit() -> None:
    ker = exact_rational_nullspace([[2, 1], [4, 2]])
    assert ker == [[1, -2]]


def test_depth_law_0_crystallize_before_evict_and_baselines() -> None:
    assert DEPTH_RECEIPT_PATH.exists()
    saved = json.loads(DEPTH_RECEIPT_PATH.read_text(encoding="utf-8"))
    live = run_depth_law_0()
    assert live["science_sha256"] == saved["science_sha256"]
    assert saved["dual_run_bit_identical"] is True

    e1 = live["experiment_1_depth_law_0_crystallize_before_evict"]
    assert e1["prime_modulus_N"] == 1019
    regs = e1["six_operator_regimes"]

    # Golden + Non-Golden hyperbolic SL(2, Z_1019) with large periods >> L_train=6
    for k, min_per in (("1_golden_arnold_cat", 500), ("2_nongolden_dyadic_sl2z", 1000)):
        r = regs[k]
        assert r["exact_recurrence_period"] >= min_per
        assert r["blind_law_certified_tier_a"] is True
        assert r["evicted_tier_b_snapshots"] is True
        assert r["unseen_L64_forward_exact"] == 5
        assert r["unseen_L1M_forward_exact"] == 5
        assert r["unseen_L64_backward_exact"] == 5
        assert r["fast_forward_L1M_matmuls"] <= 40

    # Rank-1 irreversible: fast-forwardable=True, reversible=False
    r4 = regs["4_rank1_irreversible_quotient"]
    assert r4["four_property_taxonomy"]["O_log_L_fast_forwardable"] is True
    assert r4["four_property_taxonomy"]["reversible"] is False
    assert r4["unseen_L1M_forward_exact"] == 5
    assert r4["unseen_L64_backward_exact"] == 0

    # Nonlinear reversible Feistel: reversible=True, fast-forwardable=False
    r5 = regs["5_nonlinear_reversible_feistel"]
    assert r5["four_property_taxonomy"]["reversible"] is True
    assert r5["four_property_taxonomy"]["O_log_L_fast_forwardable"] is False
    assert r5["unseen_L64_backward_exact"] == 5
    assert r5["fallback_to_tier_b_moda"] is True

    # Noisy unstructured control abstains to Tier B
    assert regs["6_noisy_unstructured_control"]["fallback_to_tier_b_moda"] is True

    # Baselines: Float64 DMD explodes on unwrapped Cat Map despite ~1e-13 train error
    led = e1["baseline_comparison_and_cost_ledger"]
    dmd = led["float64_ordinary_system_id_dmd"]
    assert dmd["proves_finite_numerical_agreement_neq_exact_cert"] is True
    assert 10 <= dmd["unwrapped_float64_integer_explosion_depth"] <= 45
    assert led["prime_crystallize_before_evict_tier_a"]["compute_speedup_vs_revnet_at_L1M"] > 10000.0


def test_holographic_valiant_green_basis_discovery() -> None:
    live = run_depth_law_0()
    e2 = live["experiment_2_valiant_holographic_green_dna"]

    c1 = e2["case1_nonplanar_k33_and_cube_even_parity"]
    assert c1["green_interior_edge_cancellation_err"] < 1e-14
    assert c1["joint_vertex_and_edge_defect"] < 1e-14
    assert c1["k33_abs_err"] < 1e-12
    assert c1["cube_abs_err"] < 1e-12
    assert c1["contraction_collapse_ratio_cube"] == 2048.0

    c2 = e2["case2_hidden_37deg_rotated_basis_discovery"]
    assert c2["standard_hadamard_defect_fails"] > 0.5
    assert c2["joint_vertex_and_edge_defect"] < 1e-14
    assert c2["k33_abs_err"] < 1e-12

    c3 = e2["case3_sharp_p_hard_or3_negative_control"]
    assert c3["vertex_only_nonorthogonal_illusion_defect"] < 1e-14
    assert abs(c3["scale_invariant_edge_entanglement_ratio"] - (2.0 ** -0.5)) < 1e-5
    assert c3["no_local_holographic_collapse_abstained"] is True


def test_port_hamiltonian_redheffer_six_substrates_and_progress() -> None:
    assert PORT_RECEIPT_PATH.exists()
    saved = json.loads(PORT_RECEIPT_PATH.read_text(encoding="utf-8"))
    live = run_port_hamiltonian_dna_0()
    assert live["science_sha256"] == saved["science_sha256"]
    assert saved["dual_run_bit_identical"] is True
    assert saved["lean_audit"]["theorem_count_checked"] == 28

    e1 = live["experiment_1_stokes_dirac_redheffer_replicator"]
    assert e1["lossless_cascade_unitarity_err"] < 1e-13
    assert e1["redheffer_associativity_err"] < 1e-13
    assert e1["redheffer_vs_direct_stokes_dirac_lossless_err"] < 1e-13
    assert e1["redheffer_vs_direct_stokes_dirac_damped_err"] < 1e-13
    assert e1["interior_port_complementarity_err"] < 1e-13
    assert e1["interior_power_cancellation_err"] < 1e-13
    assert e1["cayley_dimsum_wave_power_parseval_err"] < 1e-13
    assert e1["redheffer_vs_goi_neumann_series_err"] < 1e-12
    assert e1["damped_strictly_passive"] is True
    assert e1["damped_moth_absorber_sigma_max"] < 1.0

    e2 = live["experiment_2_six_substrate_dimsum_and_logL_redheffer"]
    mat = e2["six_substrate_dimsum_compatibility_matrix"]
    assert mat["1_BOOLEAN_SUPPORT"]["oxigen_n12_feasible"] is True
    assert mat["2_PROBABILISTIC_LOG"]["oxigen_n12_exact_count"] == 1_203_246
    assert mat["4_ELECTRICAL_LC_DRV8870"]["theseus_port_err_vs_harmonic"] < 1e-14
    assert mat["5_MECHANICAL_PZT8_WAFER"]["theseus_port_err_vs_harmonic"] < 1e-14
    assert mat["6_OPTICAL_650NM_SMI_CAVITY"]["theseus_port_err_vs_harmonic"] < 1e-14
    bar = e2["explicit_eml24_dimsum_barriers_enforced"]
    assert bar["g24_3_signed_cancellation_breaks_boolean_blocked"] is True
    assert bar["g24_4_tropical_viterbi_blocked_on_passive_linear_physical"] is True

    ff = e2["redheffer_logL_fast_forward_crystallize_before_evict"]
    assert ff["in_propagating_passband"] is True
    assert ff["L64_vs_chebyshev_eig_err"] < 1e-11
    assert ff["L1M_vs_chebyshev_eig_err"] < 1e-8
    assert ff["L1M_unitarity_err"] < 1e-8
    assert ff["L1M_speedup_vs_sequential"] > 10000.0
    assert ff["aperiodic_disordered_honestly_abstained_to_tier_b"] is True

    e3 = live["experiment_3_dependency_breaking_progress_measure"]
    assert e3["regime_1_ip6_parity_cut"]["certified_mn_rank"] == 2
    assert e3["regime_1_ip6_parity_cut"]["delta_phi_bits"] == 5.0
    assert e3["regime_1_ip6_parity_cut"]["admitted"] is True
    assert e3["regime_2_oxigen_n12_charge_cut"]["certified_mn_rank"] == 25
    assert e3["regime_2_oxigen_n12_charge_cut"]["delta_phi_bits"] > 7.3
    assert e3["regime_3_hierarchical_3level_xor_tree"]["strictly_monotone_lyapunov_descent"] is True
    assert e3["regime_4_steiner_pair_er_anti_progress_control"]["delta_phi_bits"] == -1.0
    assert e3["regime_4_steiner_pair_er_anti_progress_control"]["rejected_by_progress_gate"] is True
    assert e3["regime_5_split_equality_w6_expander_wall"]["exact_mn_rank"] == 64
    assert e3["regime_5_split_equality_w6_expander_wall"]["honestly_abstained_no_false_progress"] is True


def test_hankel_atlas_0_cpu_benchmark_and_439_audit() -> None:
    assert HANKEL_RECEIPT_PATH.exists()
    saved = json.loads(HANKEL_RECEIPT_PATH.read_text(encoding="utf-8"))
    live = run_hankel_atlas_0()
    assert live["science_sha256"] == saved["science_sha256"]
    assert saved["dual_run_bit_identical"] is True
    assert saved["lean_audit"]["theorem_count_checked"] == 31

    d1 = live["domain_1_structured_symbolic"]
    t1a = d1["task_1a_hidden_4state_parity_wfa_unseen_L14_to_20"]
    assert t1a["prime_hankel_atlas_cbe"]["zero_train_contradictions"] is True
    assert t1a["prime_hankel_atlas_cbe"]["unseen_L10plus_parity_reasoning_acc"] == 1.0
    assert t1a["prime_hankel_atlas_cbe"]["bits_per_tok"] < t1a["backoff_ngram"]["bits_per_tok"]
    assert t1a["prime_hankel_atlas_cbe"]["bits_per_tok"] < t1a["small_cpu_backprop_lm"]["bits_per_tok"]

    t1b = d1["task_1b_oxigen_unseen_length_N8_to_N12_reasoning"]
    assert t1b["unseen_N12_exact_reasoning_acc"] == 1.0

    t1c = d1["task_1c_nonrational_dyck1_honest_ceiling"]
    assert t1c["finite_rank_wfa_hits_context_free_ceiling"] is True

    d2 = live["domain_2_real_lean4_proofs"]
    assert d2["train_tokens"] > 1000 and d2["test_tokens"] > 500
    assert d2["prime_hankel_atlas_cbe"]["bits_per_tok"] < d2["balle2014_spectral_wfa"]["bits_per_tok"]
    assert d2["prime_hankel_atlas_cbe"]["bits_per_tok"] < d2["prefix_suffix_retrieval"]["bits_per_tok"]

    d3 = live["domain_3_real_natural_language"]
    assert d3["train_tokens"] > 1000 and d3["test_tokens"] > 300
    assert d3["prime_hankel_atlas_cbe"]["bits_per_tok"] < d3["balle2014_spectral_wfa"]["bits_per_tok"]

    a4 = live["part_4_audit_of_439_progress_and_certifiable_bounds"]
    assert a4["defect_1_zeno_gap_in_439_audited"]["zeno_100steps_all_delta_positive"] is True
    assert a4["defect_1_zeno_gap_in_439_audited"]["zeno_failed_to_terminate"] is True
    rows = a4["defect_2_exact_mn_intractability_fixed_by_sandwich"]["width_scaling_table"]
    assert len(rows) == 4
    assert all(r["sandwich_exact_lb_eq_mn_eq_ub"] for r in rows)
    assert rows[-1]["certification_work_reduction_x"] > 1000.0
    assert a4["defect_2_exact_mn_intractability_fixed_by_sandwich"]["expander_w8_sampled_hankel_lb_refutes_low_rank"] == 16


def test_molecule_dna_0_e8_discovery_chirality_and_ec() -> None:
    assert MOLECULE_RECEIPT_PATH.exists()
    saved = json.loads(MOLECULE_RECEIPT_PATH.read_text(encoding="utf-8"))
    live = run_molecule_dna_0()
    assert live["science_sha256"] == saved["science_sha256"]
    assert saved["dual_run_bit_identical"] is True
    assert saved["lean_audit"]["theorem_count_checked"] == 36
    assert saved["lean_audit"]["zero_sorry"] is True
    assert saved["lean_audit"]["zero_classical_choice"] is True

    # Part 1: Prior E8 archaeology grounded on disk
    p1 = live["part_1_prior_e8_archaeology"]
    assert len(p1["recovered_experiments"]) == 6
    assert p1["on_disk_receipt_sha256_prefixes"]["hub_394_e8_sealkv_a5"] != "ABSENT"

    # Part 2: E8 positive control & Theta series E_4(q) exact on shells 1..4
    p2 = live["part_2_e8_positive_control_and_theta_series"]
    assert p2["simple_root_count"] == 8
    assert p2["generated_root_count"] == 240
    assert p2["coxeter_number_h"] == 30
    assert p2["coxeter_exponents_exact_match"] is True
    assert p2["all_four_shells_exact_match"] is True
    assert p2["braid_s_i_s_j_s_i_max_err"] < 1e-12
    assert p2["commuting_s_i_s_j_max_err"] < 1e-12

    # Part 3: Blind rotated/shuffled generator discovery + honest abstentions
    p3 = live["part_3_blind_generator_discovery"]
    assert p3["POS_1_E8_ROTATED_SHUFFLED_240"]["certified"] is True
    assert p3["POS_1_E8_ROTATED_SHUFFLED_240"]["discovered_dynkin"]["dynkin_family"] == "E_8"
    assert p3["POS_1_E8_ROTATED_SHUFFLED_240"]["discovered_coxeter_number_h"] == 30
    assert p3["POS_1_E8_ROTATED_SHUFFLED_240"]["hausdorff_reconstruction_err"] < 1e-12
    assert p3["POS_2_D8_ROTATED_SHUFFLED_112"]["discovered_dynkin"]["dynkin_family"] == "D_8"
    assert p3["POS_3_D4_ROTATED_SHUFFLED_24"]["discovered_dynkin"]["dynkin_family"] == "D_4"
    assert p3["POS_4_A2_ROTATED_SHUFFLED_6"]["discovered_dynkin"]["dynkin_family"] == "A_2"
    assert p3["NEG_1_RANDOM_ANTIPODAL_SPHERE_240"]["certified"] is False
    assert p3["NEG_2_NOISY_E8_SIGMA_015_RAW"]["certified"] is False
    assert p3["POS_5_NOISY_E8_AFTER_CONWAY_SLOANE_EC"]["certified"] is True
    assert p3["POS_5_NOISY_E8_AFTER_CONWAY_SLOANE_EC"]["discovered_dynkin"]["dynkin_family"] == "E_8"

    # Part 4: Shape-DNA vs Chirality & 4-Complex-Mode Harmonia C^4 = R^8 bridge
    p4 = live["part_4_shape_dna_chirality_and_harmonia_bridge"]
    assert p4["dynkin_tree_shape_dna_reuter_2006"]["shape_dna_separates_dynkin_trees"] is True
    assert len(p4["dynkin_tree_shape_dna_reuter_2006"]["e8_240root_kissing_graph_spectrum"]) == 5
    ch = p4["chirality_blindness_audit"]
    assert ch["shape_dna_blind_to_3d_enantiomers"] is True
    assert ch["signed_orientation_separates_enantiomers"] is True
    assert ch["peierls_loop_unsigned_spec_diff_plus_vs_minus_flux"] < 1e-12
    assert ch["peierls_signed_holonomy_pos_flux"] == -ch["peierls_signed_holonomy_neg_flux"]
    assert ch["e8_lattice_is_achiral_self_mirror"] is True
    hb = p4["four_complex_mode_harmonia_c4_r8_bridge"]
    assert hb["ambient_real_dim_of_C4"] == 8
    assert hb["single_mode_conjugation_det_mirror"] == -1
    assert hb["full_4mode_conjugation_det_proper"] == 1
    assert hb["harmonia_392_plus2_vs_minus2_intensity_diff"] < 1e-12
    assert hb["harmonia_392_signed_winding_area_plus2"] == -hb["harmonia_392_signed_winding_area_minus2"]

    # Part 5: Construction-A [8,4,4] EC + Honest Equal-Covolume & Equal-Memory Tradeoffs
    p5 = live["part_5_error_correction_and_equal_resource_audit"]
    ca = p5["construction_a_hamming_8_4_4_verification"]
    assert ca["single_bit_correction_100pct"] is True
    assert ca["double_bit_detection_100pct"] is True
    assert ca["construction_a_minimal_root_count"] == 240
    assert ca["construction_a_self_decode_maxabs_err"] < 1e-12
    assert ca["conway_sloane_e8_self_decode_maxabs_err"] < 1e-12
    # Isotropic L2: E8 strictly beats Z8, A2^4, and D8 at every sigma!
    for row in p5["regime_a_isotropic_L2_gaussian_sweep"]:
        assert row["E8_Gosset_FER"] < row["D8_Checkerboard_FER"] < row["A2_4_Hex4_FER"] < row["Z8_Cubic_FER"]
    # Negative Control: Z^8 beats E8, D8, and A2^4 cleanly on L_inf box [-0.48, 0.48]^8!
    assert p5["regime_b_z8_beats_e8_on_Linf_box"] is True
    assert p5["regime_b_negative_control_Linf_box_048_FER"]["Z8_Cubic"] == 0.0


def test_meta_type_dna_0_6type_reasoning_and_progress_audit() -> None:
    assert META_TYPE_RECEIPT_PATH.exists()
    saved = json.loads(META_TYPE_RECEIPT_PATH.read_text(encoding="utf-8"))
    live = run_meta_type_dna_0()
    assert live["science_sha256"] == saved["science_sha256"]
    assert saved["dual_run_bit_identical"] is True
    assert saved["lean_audit"]["theorem_count_checked"] == 42
    assert saved["lean_audit"]["zero_sorry"] is True
    assert saved["lean_audit"]["zero_classical_choice"] is True

    # Part 1: Blind discovery of all 6 mathematical types + large unseen generalization + Tier B abstention
    p1 = live["part_1_blind_6type_discovery_and_large_unseen_generalization"]
    assert p1["OBJ_1_HIDDEN_PARITY_WFA"]["discovered_type"] == "LINEAR_WFA_MPS"
    assert p1["OBJ_1_HIDDEN_PARITY_WFA"]["rabusseau_2022_wfa_mps_2rnn_max_err"] < 1e-12
    assert p1["OBJ_1_HIDDEN_PARITY_WFA"]["unseen_large_acc"] == 1.0
    assert p1["OBJ_2_DYCK1_SOLVES_440_FAILURE"]["discovered_type"] == "ADDITIVE_COUNTER"
    assert p1["OBJ_2_DYCK1_SOLVES_440_FAILURE"]["flat_hankel_rank_growth_d1_to_6"] == [2, 3, 4, 5, 6, 7]
    assert p1["OBJ_2_DYCK1_SOLVES_440_FAILURE"]["labai_makowsky_nested_hankel_rank"] == 1
    assert p1["OBJ_2_DYCK1_SOLVES_440_FAILURE"]["unseen_large_acc"] == 1.0
    assert p1["OBJ_3_DYCK2_NESTED_WVPA"]["discovered_type"] == "RECURSIVE_WVPA_CFG"
    assert p1["OBJ_3_DYCK2_NESTED_WVPA"]["abelian_2counter_fooled_on_cross_nesting"] is True
    assert p1["OBJ_3_DYCK2_NESTED_WVPA"]["labai_makowsky_nested_hankel_rank"] == 1
    assert p1["OBJ_3_DYCK2_NESTED_WVPA"]["unseen_large_acc"] == 1.0
    assert p1["OBJ_4_OXIGEN_CHARGE_CONSERVATION"]["discovered_type"] == "ADDITIVE_COUNTER"
    assert p1["OBJ_4_OXIGEN_CHARGE_CONSERVATION"]["unseen_large_acc"] == 1.0
    assert p1["OBJ_5_ROTATED_E8_GROUP_MOLECULE"]["discovered_type"] == "GROUP_MOLECULE"
    assert p1["OBJ_5_ROTATED_E8_GROUP_MOLECULE"]["unseen_large_acc"] == 1.0
    assert p1["OBJ_6_ROTATED_PARITY_TENSOR_NET"]["discovered_type"] == "TENSOR_NETWORK"
    assert p1["OBJ_6_ROTATED_PARITY_TENSOR_NET"]["unseen_large_acc"] == 1.0
    assert p1["OBJ_7_NONLINEAR_FEISTEL_PROGRAM"]["discovered_type"] == "SYMBOLIC_PROGRAM"
    assert p1["OBJ_7_NONLINEAR_FEISTEL_PROGRAM"]["linear_model_rejected"] is True
    assert p1["OBJ_7_NONLINEAR_FEISTEL_PROGRAM"]["unseen_large_acc"] == 1.0
    assert p1["NEG_UNSTRUCTURED_PRNG_LANGUAGE"]["discovered_type"] == "TIER_B_ABSTAIN"
    assert p1["NEG_UNSTRUCTURED_PRNG_LANGUAGE"]["certified"] is False

    # Part 2: Shared 0%-UNK BPE-byte tokenizer + real held-out reasoning tasks
    p2 = live["part_2_low_unk_shared_bpe_and_real_reasoning_benchmarks"]
    assert p2["shared_bpe_byte_tokenizer"]["heldout_lean_unk_fraction"] == 0.0
    assert p2["shared_bpe_byte_tokenizer"]["heldout_prose_unk_fraction"] == 0.0
    assert p2["domain_a_real_lean4_0pct_unk_lm"]["prime_hankel_scalar"]["bits_per_tok"] < p2["domain_a_real_lean4_0pct_unk_lm"]["small_cpu_backprop_mlp"]["bits_per_tok"]
    assert p2["domain_b_real_prose_0pct_unk_lm"]["prime_hankel_scalar"]["bits_per_tok"] < p2["domain_b_real_prose_0pct_unk_lm"]["small_cpu_backprop_mlp"]["bits_per_tok"]
    r1 = p2["reasoning_task_1_real_heldout_lean4_nesting"]
    assert r1["prime_meta_type_wvpa_acc"] == 1.0
    assert r1["abelian_4counter_acc"] < 1.0
    assert r1["statistical_bigram_lm_acc"] < r1["prime_meta_type_wvpa_acc"]
    r2 = p2["reasoning_task_2_prose_quantitative_invariants"]
    assert r2["prime_symbolic_verifier_acc"] == 1.0
    assert r2["statistical_lm_pairwise_preference_acc"] < 0.7

    # Part 3: Multiplicative contraction vs additive exponential descent & discovery cost
    p3 = live["part_3_progress_audit_multiplicative_and_discovery_cost"]
    rows = p3["n_scaling_table"]
    assert rows[-1]["n_vars"] == 20
    assert rows[-1]["additive_440_worst_steps"] == 1_048_575
    assert rows[-1]["multiplicative_halving_steps_k_le_n"] == 20
    assert rows[-1]["step_horizon_reduction_x"] > 50_000.0
    assert len(p3["three_complexity_regimes"]) == 3


def test_composed_dna_0_hybrid_languages_and_safe_elimination() -> None:
    assert COMPOSED_RECEIPT_PATH.exists()
    saved = json.loads(COMPOSED_RECEIPT_PATH.read_text(encoding="utf-8"))
    live = run_composed_dna_0()
    assert live["science_sha256"] == saved["science_sha256"]
    assert saved["dual_run_bit_identical"] is True
    assert saved["lean_audit"]["theorem_count_checked"] == 47
    assert saved["lean_audit"]["zero_sorry"] is True
    assert saved["lean_audit"]["zero_classical_choice"] is True
    assert saved["epistemic_contract"]["p_vs_np_claim"] == "NONE"

    # Part 1: Blind composition of 3 unseen hybrid mathematical languages + PRNG abstain
    p1 = live["part_1_blind_composition_of_unseen_hybrid_languages"]
    assert p1["all_3_hybrids_defeat_all_single_types_and_generalize_100pct"] is True
    assert p1["hybrid_1_dyck2_coupled_parity"]["composed_gene_unseen_large_acc"] == 1.0
    assert p1["hybrid_2_oxigen_modular_feistel"]["composed_gene_unseen_large_acc"] == 1.0
    assert p1["hybrid_3_rotated_e8_spinor_coset_channel"]["composed_gene_unseen_acc"] == 1.0
    assert p1["hybrid_3_rotated_e8_spinor_coset_channel"]["blind_hidden_axis_recovery_err_vs_secret_Q"] < 1e-12
    assert p1["negative_control_prng_hybrid"]["verdict"] == "TIER_B_ABSTAIN"
    assert p1["negative_control_prng_hybrid"]["spurious_composed_genes"] == 0

    # Part 2: Recursive safe variable elimination on mixed-algebra CSPs + honest negative controls
    p2 = live["part_2_recursive_safe_variable_elimination_mixed_algebra"]
    assert p2["all_mixed_algebra_instances_verified_and_controls_honest"] is True
    tbl = {r["instance"]: r for r in p2["mixed_algebra_scaling_table"]}
    assert tbl["MIXED_CSP_n20_SAT"]["multiplicative_state_contraction_x"] == 262144.0
    assert tbl["MIXED_CSP_n20_SAT"]["end_to_end_work_reduction_vs_bruteforce_x"] > 10_000.0
    assert tbl["MIXED_CSP_n20_SAT"]["external_verified"] is True
    miter = tbl["MIXED_DUAL_CHAIN_MITER_n20_UNSAT"]
    assert miter["prime_status"] == "UNSAT"
    assert miter["multiplicative_state_contraction_x"] == 262144.0
    assert miter["costs_ops"]["total_end_to_end_ops"] < miter["dpll_baseline"]["constraint_checks"]
    assert miter["gene_types_discovered"]["KEY_JOIN_FUNCTIONAL"] > 0
    assert miter["gene_types_discovered"]["OPH_PROTECTED_COLLAR_REPAIR"] > 0

    neg1 = p2["negative_control_1_unsafe_fantrap_blocked"]
    assert neg1["naive_unguarded_1toN_elim_status"] == "FALSE_UNSAT_SOUNDNESS_BUG"
    assert neg1["prime_certified_collar_guard_status"] == "SAT"
    assert neg1["prime_unsafe_fantrap_candidates_blocked"] >= 1
    assert neg1["prime_external_verified"] is True

    neg2 = p2["negative_control_2_irreducible_critical_3sat_expander"]
    assert neg2["prime_safe_eliminations_found"] == 0
    assert neg2["prime_contraction_x"] == 1.0
    assert neg2["prime_honest_abstain_to_exact_fallback"] is True
    assert neg2["prime_status_matches_dpll"] is True

    # Part 3: Verified sister-session receipt integrity on disk (EML #442 + POT #405 + Project Logos #438/#441)
    p3 = live["part_3_sister_session_receipt_integrity_audit"]
    assert p3["all_6_sister_receipts_verified_on_disk"] is True


def test_zero_param_delta_dna_0_0p_orbital_and_observables() -> None:
    assert ZERO_PARAM_RECEIPT_PATH.exists()
    saved = json.loads(ZERO_PARAM_RECEIPT_PATH.read_text(encoding="utf-8"))
    live = run_zero_param_delta_dna_0()
    assert live["science_sha256"] == saved["science_sha256"]
    assert saved["dual_run_bit_identical"] is True
    assert saved["lean_audit"]["theorem_count_checked"] == 52
    assert saved["lean_audit"]["zero_sorry"] is True
    assert saved["lean_audit"]["zero_classical_choice"] is True
    assert saved["epistemic_contract"]["p_vs_np_claim"] == "NONE"

    # Part 1: Boger-Doudna 0p Zero-Parameter Structural Alignment & Gene Retrieval
    p1 = live["part_1_zero_param_0p_structural_alignment_and_gene_retrieval"]
    assert p1["all_part1_checks_passed"] is True
    assert p1["prime_0p_analytical_alignment"]["trained_parameters"] == 0
    assert p1["prime_0p_analytical_alignment"]["id_60_queries"]["safe_gene_retrieval_acc"] == 1.0
    assert p1["prime_0p_analytical_alignment"]["ood_gauged_60_queries"]["safe_gene_retrieval_acc"] == 1.0
    assert p1["prime_0p_analytical_alignment"]["ood_gauged_60_queries"]["conformal_prefilter_recall"] == 1.0
    assert p1["prime_0p_analytical_alignment"]["ood_gauged_60_queries"]["false_gene_admissions"] == 0
    assert p1["prime_0p_analytical_alignment"]["noisy_corrupted_stress_false_admissions"] == 0
    assert p1["trained_neural_mlp_embedding"]["ood_gauged_60_verifier_gated_top1"]["safe_gene_retrieval_acc"] < 0.6
    assert p1["trained_neural_mlp_embedding"]["ood_gauged_60_ungated"]["false_gene_admissions"] >= 1
    assert p1["large_library_scale_crossover_L120_k4"]["prime_0p_hits"] == 24
    assert p1["large_library_scale_crossover_L120_k4"]["prime_0p_speedup_vs_brute_x"] > 20.0

    # Part 2: Orbital Transferable Delta-Learning -> Crystallize to 0p' LOGOS DNA
    p2 = live["part_2_orbital_delta_learning_to_0p_prime_dna_crystallization"]
    assert p2["all_part2_checks_passed"] is True
    ra = p2["regime_a_physical_anharmonic_chain"]
    assert ra["discovered_exact_rationals"] == ["0", "0", "1/8", "0", "-1/4", "0"]
    assert ra["crystallized_0p_prime_dna_params"] == 0
    assert ra["size_transfer_table"][-1]["crystallized_0p_prime_dna_rmse"] == 0.0
    assert ra["size_transfer_table"][-1]["orbital_0p_plus_learned_delta_rmse"] < 1e-3
    assert p2["regime_b_algebraic_gf2_plus_nonlinear_collar"]["size_transfer_table"][-1]["crystallized_0p_prime_dna_acc"] == 1.0
    assert p2["regime_c_negative_control_chaotic_residual"]["crystallized_0p_prime"] is False

    # Part 3: Adaptive Collision-Driven Observable Invention (Lean Thms 50 & 51)
    p3 = live["part_3_adaptive_collision_driven_observable_invention"]
    assert p3["all_part3_checks_passed"] is True
    assert p3["trained_parameters_added"] == 0
    assert p3["monotone_collision_trajectory_lean_thm51"] == [3, 2, 1, 0]
    assert p3["control_4_compatible_isomorphic_k14"]["spurious_observables_invented"] == 0
    assert p3["control_5_nonseparable_noise"]["verdict"] == "TIER_B_ABSTAIN_NO_ANALYTICAL_SEPARATOR"

    # Part 4: Verified newly completed sister receipts (EML #447, Project Logos #445, POT Section 6)
    p4 = live["part_4_sister_session_receipt_integrity_audit"]
    assert p4["all_3_new_sister_receipts_verified_on_disk"] is True


def test_inferential_partial_crossing_0_memory_geometry_and_signed_boundary() -> None:
    assert INFERENTIAL_RECEIPT_PATH.exists()
    saved = json.loads(INFERENTIAL_RECEIPT_PATH.read_text(encoding="utf-8"))
    live = run_inferential_partial_crossing_0()
    assert live["science_sha256"] == saved["science_sha256"]
    assert saved["dual_run_bit_identical"] is True
    assert saved["lean_audit"]["theorem_count_checked"] == 57
    assert saved["lean_audit"]["zero_sorry"] is True
    assert saved["lean_audit"]["zero_classical_choice"] is True
    assert saved["epistemic_contract"]["p_vs_np_claim"] == "NONE"
    assert saved["epistemic_contract"]["coherence_equals_truth"] is False

    # Part 1: Soulblocks Partial-Answers Geometry, Thm 2 Cubic Rigidity, Thm 3 Mult-Closure, Thm 6 Orthogonality
    p1 = live["part_1_soulblocks_partial_answers_and_min_observable"]
    assert p1["all_part1_checks_passed"] is True
    assert p1["parity3_counterexample_soulblocks_thm2"]["pairwise_spin_gram_frobenius_diff"] == 0.0
    assert p1["parity3_counterexample_soulblocks_thm2"]["orthogonal_reflection_maps_even_to_odd"] is True
    assert p1["minimum_additional_observable_discovery"]["even_vs_odd_3parity"]["min_separating_degree"] == 3
    assert p1["minimum_additional_observable_discovery"]["even_vs_odd_4parity_mobius4_generalization"]["min_separating_degree"] == 4
    assert p1["minimum_additional_observable_discovery"]["compatible_permuted_control"]["separable"] is False
    ch = p1["cover_channel_multiplication_closure_soulblocks_thm3"]
    assert all(c["soulblocks_thm3_rank_eq_r_iff_mult_closed"] for c in ch)
    assert ch[1]["intersection_closed_listed_supports"] is False
    assert ch[1]["multiplication_closed_before"] is True
    assert ch[2]["min_additional_observables_delta_k"] == 1
    assert ch[3]["min_additional_observables_delta_k"] == 2
    assert p1["whitened_nested_restriction_geometry_soulblocks_thm6"]["max_orthogonality_error"] < 1e-13

    # Part 2: Inferons & Inferomorphisms (2605.05368) + BIRD Adaptive IB + Exact Logical Closure
    p2 = live["part_2_inferons_bird_ib_and_living_rule_memory"]
    assert p2["all_part2_checks_passed"] is True
    assert p2["inferon_channel_and_inferomorphism_prop27"]["prop27_f_defects"] == 0
    assert p2["inferon_channel_and_inferomorphism_prop27"]["prop27_composite_gf_defects"] == 0
    assert p2["inferon_channel_and_inferomorphism_prop27"]["broken_map_rejected"] is True
    rows = p2["bird_adaptive_ib_plus_logical_closure_scaling"]
    assert all(r["bird_closure_rule_memory_acc"] == 1.0 for r in rows)
    assert all(r["unconstrained_lossy_ib_acc"] < 1.0 for r in rows)
    assert rows[-1]["rule_vs_state_compression_ratio"] > 30.0
    assert p2["honest_negative_control_incompressible_truth_table"]["spurious_rules_invented"] == 0

    # Part 3: Signed Tensor Crossing -> Certified Boolean Conversion & Nonmonotone Compression
    p3 = live["part_3_signed_tensor_crossing_and_nonmonotone_compression"]
    assert p3["all_part3_checks_passed"] is True
    assert p3["regime_1_premature_clamping_barrier"]["post_cancellation_exact_accuracy"] == 1.0
    assert p3["regime_1_premature_clamping_barrier"]["premature_clamp_unsat_false_sat_rate"] == 1.0
    assert p3["regime_2_post_cancellation_and_dual_channel_pn_bridge"]["exact_delta_overlap_eq_2min_pn_matches"] == 50
    assert p3["regime_2_post_cancellation_and_dual_channel_pn_bridge"]["depth_16_clamped_pn_wire_bits"] == 1
    assert p3["regime_4_honest_irreducible_signed_crossing_wall"]["signed_crossing_bypasses_sharp_p_or_np"] is False

    # Part 4: Verified newly completed sister receipts (#453/#455/#456/#457/#458/#459 + POT Sec 8-11)
    p4 = live["part_4_sister_session_receipt_integrity_audit"]
    assert p4["all_13_new_sister_receipts_verified_on_disk"] is True
    assert p4["receipts_verified_count"] == 13


def test_regeneration_calculus_observer_0_crbc_mixed_hopf_and_diffo() -> None:
    assert REGENERATION_RECEIPT_PATH.exists()
    saved = json.loads(REGENERATION_RECEIPT_PATH.read_text(encoding="utf-8"))
    live = run_regeneration_calculus_observer_0()
    assert live["science_sha256"] == saved["science_sha256"]
    assert saved["dual_run_bit_identical"] is True
    assert saved["lean_audit"]["theorem_count_checked"] == 62
    assert saved["lean_audit"]["zero_sorry"] is True
    assert saved["lean_audit"]["zero_classical_choice"] is True
    assert saved["epistemic_contract"]["p_vs_np_claim"] == "NONE"
    assert saved["epistemic_contract"]["coherence_equals_truth"] is False
    assert saved["epistemic_contract"]["pleccative_meme_framing_quarantined"] is True
    assert saved["epistemic_contract"]["rodin_369_basis_independent_advantage_claimed"] is False

    # Part 1: CRBC safety matrix, Pleccative Z[omega] vs Rodin Z/9Z, PhiQ Z[phi], Signed Crossing Packet
    p1 = live["part_1_crbc_pleccative_rodin_phiq_and_packet"]
    assert p1["all_part1_checks_passed"] is True
    m1 = p1["crbc_regeneration_safety_matrix"]
    assert m1["user_counterexample_1_plus_1_minus_1"]["additive_closure_broken"] is True
    assert m1["ternary_sat3_multiplicative_hom_exact"] == 500
    assert m1["nonneg_clamp01_monoid_hom_exact"] == 500
    assert m1["mod9_ring_hom_exact"] == 500
    assert m1["bounded_crt_M1155_exact_recovery"] == 500
    assert p1["pleccative_eisenstein_vs_toroidal_369_rodin"]["ring_non_isomorphism_proved"] is True
    assert p1["phiq_golden_ring_and_signed_crossing_packet"]["signed_crossing_16of16_exact"] == 16
    assert p1["phiq_golden_ring_and_signed_crossing_packet"]["cauchy_packet_L4_W0_identity"] is True

    # Part 2: Unseen mixed-algebra compositional discovery (ZERO parity-only scaling)
    p2 = live["part_2_unseen_mixed_algebra_compositional_discovery"]
    assert p2["all_part2_checks_passed"] is True
    assert p2["mix1_horn_eisenstein_signed_crossing"]["prime_unified_primitive_acc"] == 1.0
    assert p2["mix1_horn_eisenstein_signed_crossing"]["premature_ternary_sat3_acc"] == 0.5
    assert p2["mix2_rodin369_keyjoin_pn_tension"]["prime_unified_primitive_acc"] == 1.0
    assert p2["mix3_phiq_golden_oph_collar_inferon"]["prime_phiq_exact_acc"] == 1.0
    assert p2["mix4_negative_control_irreducible_mixed_3sat_mod7"]["spurious_algebraic_shortcuts"] == 0

    # Part 3: POT Sec 12 calibrated event-driven Hopf/RF + BIRD + hidden tension + inferential observer
    p3 = live["part_3_event_driven_hopf_rf_adaptive_observer"]
    assert p3["all_part3_checks_passed"] is True
    assert p3["policy_4_prime_adaptive_hopf_bird_inferential"]["f1"] == 1.0
    assert p3["policy_4_prime_adaptive_hopf_bird_inferential"]["fp"] == 0
    assert p3["policy_4_prime_adaptive_hopf_bird_inferential"]["raw_adc_wire_compression_x"] >= 1000.0
    assert p3["policy_2_fixed_passive_linear"]["fn"] >= 10
    assert p3["policy_3_always_on_hopf_ungated"]["fp"] >= 10

    # Part 4: Live executable Diffo Lean 4 <-> Python differential correspondence audit
    p4 = live["part_4_diffo_executable_lean_python_audit"]
    assert p4["all_part4_checks_passed"] is True
    assert p4["lean_returncode"] == 0
    assert p4["discrepancies_found"] == 0
    assert p4["differential_test_vectors_matched"] == p4["differential_test_vectors_total"]
    assert p4["adversarial_mutants_killed"] == 4

    # Part 5: Verified sister receipts (POT Sec 12, EML #461, Boss #462, #274)
    p5 = live["part_5_sister_session_receipt_integrity_audit"]
    assert p5["all_4_sister_and_historical_receipts_verified_on_disk"] is True
    assert p5["receipts_verified_count"] == 4


def test_schur_farkas_brain_0_sec8_and_company_brain() -> None:
    assert SCHUR_BRAIN_RECEIPT_PATH.exists()
    saved = json.loads(SCHUR_BRAIN_RECEIPT_PATH.read_text(encoding="utf-8"))
    live = run_schur_farkas_brain_0()
    assert live["science_sha256"] == saved["science_sha256"]
    assert saved["dual_run_bit_identical"] is True
    assert saved["lean_audit"]["theorem_count_checked"] == 67
    assert saved["lean_audit"]["zero_sorry"] is True
    assert saved["lean_audit"]["zero_classical_choice"] is True
    assert saved["epistemic_contract"]["p_vs_np_claim"] == "NONE"
    assert saved["epistemic_contract"]["magic_pi_n_numerology_claimed"] is False

    # Part 1: Non-adiabatic 2x2 Schur contour, d=4 Maj_3-edge, Putnam D1 coboundary
    p1 = live["part_1_schur_contour_maj3_and_putnam_d1"]
    assert p1["all_part1_checks_passed"] is True
    assert p1["d4_maj3_edge_16of16_exact"] == 16
    assert p1["v_squared_deg2_16of16_exact"] == 16
    assert p1["max_conditioning_advantage_vs_normal_eq_x"] > 5.0

    # Part 2: Farkas + CS amplitude defect D_CS & matched irrational vs rational period-6 controls
    p2 = live["part_2_farkas_cs_defect_and_auxetic_controls"]
    assert p2["all_part2_checks_passed"] is True
    assert p2["cs_integer_identity_256of256"] == 256
    assert p2["farkas_unsat_false_positives"] == 0
    assert p2["magic_pi_n_numerology_claimed"] is False

    # Part 3: Live executable Diffo (Section 13 Lean v4.31.0 <-> Python)
    p3 = live["part_3_sec13_diffo_executable_lean_python_audit"]
    assert p3["all_part3_checks_passed"] is True
    assert p3["lean_returncode"] == 0
    assert p3["discrepancies_found"] == 0
    assert p3["differential_test_vectors_matched"] == p3["differential_test_vectors_total"]
    assert p3["adversarial_mutants_killed"] == 4

    # Part 4: Zero-drift spherical settling Company Brain benchmark
    p4 = live["part_4_zero_drift_company_brain_benchmark"]
    assert p4["all_part4_checks_passed"] is True
    assert p4["zero_drift_exact"] is True
    assert p4["svd_shatters_frozen_key"] is True

    # Part 5: Verified v2.0.17 sister receipts (POT Sec 14, EML #467/#468, Logos #454)
    p5 = live["part_5_sister_session_receipt_integrity_audit"]
    assert p5["all_4_v2_0_17_sister_receipts_verified_on_disk"] is True
    assert p5["receipts_verified_count"] == 4
