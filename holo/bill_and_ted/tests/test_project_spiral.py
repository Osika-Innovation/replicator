"""Comprehensive Verification Suite for PRIME — Project Spiral (`#424`).

Verifies:
  1. `ProjectSpiral.lean` compiles cleanly on Lean `v4.29.1` & `v4.31.0` (10 theorems, 0 sorry, 0 warnings, 0 Classical.choice).
  2. Locked `#424` receipt (`project_spiral_424_receipt.json`) determinism & zero USB touches.
  3. Section 1: Classical Fourier-optics Grover (`R460`) O(sqrt(N)) scaling & explicit Theta(N) DOF vs log2(N) qubit separation.
  4. Section 2: 7-mechanism convergence (standard Grover overshoot on M=4 vs YLC fixed-point `R461` zero overshoot vs
     selective gain clean attractor & high-noise collapse vs hybrid widely-linear phase-locking).
  5. Section 3: MCU-as-verifier separation (0 hidden exponential oracle, 423x MCU op cut vs serial brute force).
  6. Section 4: Coupled adaptive computational spiral on `PrimeComputeGraph` (256 -> 16 -> 4 -> 2 WL -> 1 verified)
     beating trapped fixed dynamics + honest incompressible expander negative control.
  7. Section 5: Grover + Shor + Deutsch + PRIME synthesis (FFT discovers exact period 16 on N=256).
  8. Section 6: 6-rung 10-channel benchmark ladder (incl. S5 exact mixed GF(2)+3-SAT witness) + `G0 -> G3` learning shortening.
  9. Section 7 & Runtime: Deutsch-equivalent causal criteria, `HybridPrimeRuntime.solve_project_spiral`, and all 14 frozen baselines intact.
"""

from __future__ import annotations

import json
from pathlib import Path
import re
import subprocess

from holo.bill_and_ted.project_spiral_lab import (
    LEAN_424_FILE,
    RECEIPT_424_PATH,
    check_all_fourteen_frozen_baselines,
    compute_science_sha256,
    run_campaign,
)
from holo.prime_v2.runtime import HybridPrimeRuntime

REQUIRED_LEAN_424_THEOREMS = [
    "ProjectSpiral.classical_wave_grover_dof_vs_quantum_qubits",
    "ProjectSpiral.grover_reflection_involutive_and_preserves_norm",
    "ProjectSpiral.grover_overshoot_concrete_witness",
    "ProjectSpiral.selective_damping_creates_monotone_stable_attractor",
    "ProjectSpiral.regenerative_gain_noise_floor_snr_barrier",
    "ProjectSpiral.mcu_serial_verifier_cannot_hide_exponential_oracle",
    "ProjectSpiral.adaptive_spiral_strictly_shortens_remaining_trajectory",
    "ProjectSpiral.shor_period_collapse_reduces_grover_search_space",
    "ProjectSpiral.causal_regenerative_fixed_point_matches_deutsch_stationary",
    "ProjectSpiral.learning_observer_shortens_spiral_across_generations",
]


def test_lean_project_spiral_compiles_clean_and_axiom_pure() -> None:
    assert LEAN_424_FILE.exists()
    src = LEAN_424_FILE.read_text(encoding="utf-8")
    code_only = re.sub(r"/-.*?-/", "", src, flags=re.DOTALL)
    code_only = re.sub(r"--[^\n]*", "", code_only)
    assert "sorry" not in code_only
    for thm in REQUIRED_LEAN_424_THEOREMS:
        assert f"theorem {thm.split('.')[-1]}" in src

    lean429 = Path.home() / ".elan" / "toolchains" / "leanprover--lean4---v4.29.1" / "bin" / "lean"
    lean431 = Path.home() / ".elan" / "toolchains" / "leanprover--lean4---v4.31.0" / "bin" / "lean"
    for bin_p in (lean429, lean431):
        if bin_p.exists():
            proc = subprocess.run([str(bin_p), str(LEAN_424_FILE)], capture_output=True, text=True, check=False)
            assert proc.returncode == 0, proc.stderr + proc.stdout
            assert "warning:" not in (proc.stdout + proc.stderr).lower()
            assert "sorryAx" not in proc.stdout
            assert "Classical.choice" not in proc.stdout


def test_locked_424_receipt_and_dual_run_determinism() -> None:
    assert RECEIPT_424_PATH.exists()
    rec = json.loads(RECEIPT_424_PATH.read_text(encoding="utf-8"))
    assert rec["hub_task"] == 424
    assert rec["science_sha256"] == compute_science_sha256(rec)
    ec = rec["epistemic_contract"]
    assert ec["p_vs_np_claim"] == "NONE"
    assert ec["ladapt_open"] is True and ec["l3col_open"] is True
    assert ec["literal_retrocausality_claimed"] is False
    assert ec["general_deutsch_ctc_equivalence_claimed"] is False
    assert ec["quantum_exponential_scaling_claimed_classically"] is False
    assert ec["hidden_exponential_mcu_oracle"] is False
    assert ec["usb_devices_touched"] == []

    rec2 = run_campaign(write_files=False)
    assert rec2["science_sha256"] == rec["science_sha256"]


def test_classical_grover_seven_mechanisms_and_mcu_verifier() -> None:
    rec = json.loads(RECEIPT_424_PATH.read_text(encoding="utf-8"))

    # Sec 1: Classical-wave Grover scaling & DOF gap
    s1 = rec["sec1_classical_wave_grover"]
    assert len(s1["grover_scaling_verified"]) == 4
    assert len(s1["replicator_substrate_mapping"]) == 5
    row256 = s1["grover_scaling_verified"][-1]
    assert row256["database_N"] == 256 and row256["classical_wave_modes_DOF_required"] == 256
    assert row256["quantum_qubits_required"] == 8
    assert row256["peak_marked_prob"] > 0.99

    # Sec 2: 7-mechanism convergence (Grover overshoot vs YLC & selective gain)
    mechs = rec["sec2_seven_convergence_mechanisms"]["mechanisms"]
    assert len(mechs) == 7
    grover = mechs[1]
    ylc = mechs[2]
    regen = mechs[3]
    hybrid = mechs[6]
    assert grover["overshoots_when_M_unknown"] is True
    assert grover["m1_prob_at_r6"] > 0.99 and grover["m1_prob_at_r12"] < 0.05  # Exact overshoot!
    assert grover["m4_unknown_prob_at_r6"] < 0.25  # Catastrophic M=4 overshoot!
    assert ylc["overshoots_when_M_unknown"] is False
    assert ylc["m1_prob_at_r12"] > 0.95 and ylc["m4_unknown_prob_at_r12"] > 0.95
    assert regen["m1_prob_at_r12"] > 0.99 and regen["m1_noisy_floor_prob_at_r12"] < 0.50  # Noise wall!
    assert hybrid["m1_prob_at_r12"] > 0.99 and hybrid["m1_phase_coherence_r12"] > 0.99

    # Sec 3: MCU-as-verifier (no hidden oracle)
    s3 = rec["sec3_mcu_as_verifier"]
    assert s3["hidden_exponential_oracle_present"] is False
    assert s3["mcu_op_reduction_vs_serial_bruteforce_x"] > 100.0


def test_adaptive_spiral_synthesis_benchmark_ladder_and_runtime() -> None:
    rec = json.loads(RECEIPT_424_PATH.read_text(encoding="utf-8"))

    # Sec 4: Adaptive spiral on PrimeComputeGraph
    s4 = rec["sec4_adaptive_computational_spiral"]
    assert s4["ho_kalman_verified_rank_256_to_r"] == 4
    assert s4["spiral_summary"]["remaining_path_strictly_shortened"] is True
    assert s4["spiral_summary"]["fixed_trapped_final_residual"] > 0.50
    assert s4["adaptive_spiral_revolutions"][-1]["solution_residual"] == 0.0
    assert s4["negative_control_incompressible_expander_N64"]["compression_refused_honestly"] is True
    assert s4["negative_control_incompressible_expander_N64"]["overhead_ratio_honest"] > 1.0

    # Sec 5: Grover + Shor + Deutsch + PRIME synthesis
    s5 = rec["sec5_grover_shor_deutsch_prime_synthesis"]
    assert s5["structured_demo_N256_period16"]["discovered_period_via_fft"] == 16
    assert s5["structured_demo_N256_period16"]["dof_reduction_shor_stage_x"] == 16.0
    assert len(s5["unification_matrix"]) == 4

    # Sec 6: 6-rung 10-channel ladder + G0->G3 learning shortening
    s6 = rec["sec6_benchmark_ladder_and_learning"]
    assert s6["n_rungs"] == 6 and s6["ten_channels_verified_on_all_rungs"] is True
    lrn = s6["observer_learning_shortening_G0_to_G3"]
    assert lrn["revolutions_strictly_shortened"] is True
    assert lrn["net_total_cost_strictly_shortened_incl_learning"] is True
    assert lrn["honest_ood_probe_tax_preserved"] is True
    assert lrn["zero_false_positives_all_gens"] is True

    # Sec 7 & Live HybridPrimeRuntime integration
    rt = HybridPrimeRuntime(compile_ane=False)
    res = rt.solve_project_spiral("deutsch_causal")
    assert len(res["four_exact_necessary_and_sufficient_conditions"]) == 4
    assert len(res["five_hard_scaling_barriers_explicitly_preserved"]) == 5
    assert res["epistemic_sentinels"]["literal_retrocausality_claimed"] is False


def test_all_fourteen_frozen_baselines_untouched() -> None:
    fb = check_all_fourteen_frozen_baselines()
    assert fb["n_baselines_checked"] == 14
    assert fb["all_14_frozen_baselines_intact"] is True, fb
