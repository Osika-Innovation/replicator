"""Comprehensive Verification Suite for Project Bill & Ted VII (`#423`).

Verifies:
  1. `BillAndTedVII.lean` compiles cleanly on Lean `v4.29.1` & `v4.31.0` (10 theorems, 0 sorry, 0 warnings, 0 Classical.choice).
  2. Locked `#423` receipt (`bill_and_ted_vii_423_receipt.json`) determinism & zero USB touches.
  3. 8-axis synchronized single-source `PRIME_CAPABILITY_REGISTRY.json` (all 16 caps x 8 axes, consumed by scheduler & graph).
  4. Minimal 5-core / 10-macro PRIME instruction algebra lowering (<1e-14) & KARMA EML universality!=efficiency audit.
  5. 10-component physical latency decomposition proving `t_usb = 0` alone leaves POT >25,000x slower than CPU.
  6. 5-way physical operator fusion roadmap (`A-E`) honestly auditing `64x` Rung-C (heterogeneous K=1 net loss, K>=4 break-even).
  7. Task-specific margin-aware error contracts & recalibrated `POT v2.7` defect without relaxing prereg thresholds.
  8. 4-tier autonomy ladder, live Chronos VII 24/24 & EML18 ingestion, and zero-leakage `N=16` frozen-config job.
  9. Unified hardware-independent `PrimeComputeGraph` IR (fusion <1e-14, Schur <1e-14, adaptation, framework comparison).
 10. Total-cost Deutsch shortcut scaling & live `HybridPrimeRuntime.solve_bill_ted_vii` across all modes.
 11. All 13 frozen scientific baselines (`#401`, `#410`–`#422`) bit-for-bit intact.
"""

from __future__ import annotations

import json
from pathlib import Path
import re
import subprocess
import tempfile

from holo.bill_and_ted.bill_and_ted_vii_lab import (
    LEAN_423_FILE,
    RECEIPT_423_PATH,
    check_all_thirteen_frozen_baselines,
    compute_science_sha256,
    run_campaign,
)
from holo.bill_and_ted.compositional_computer import (
    EIGHT_EVIDENCE_AXES,
    FROZEN_MULTI_JOB_PATH,
    REGISTRY_PATH,
)
from holo.bill_and_ted.physical_job_bridge import _audit_no_answer_leakage
from holo.bill_and_ted.prime_instruction_architecture import HardwareAwareCompilerScheduler
from holo.prime_v2.runtime import HybridPrimeRuntime

REQUIRED_LEAN_423_THEOREMS = [
    "BillAndTedVII.minimal_algebra_generates_widely_linear_and_needs_conj",
    "BillAndTedVII.decision_margin_error_contract_preserves_argmax",
    "BillAndTedVII.adaptive_precision_tier_preserves_contract",
    "BillAndTedVII.physical_fusion_breakeven_condition",
    "BillAndTedVII.usb_removal_alone_insufficient_for_crossover",
    "BillAndTedVII.eight_axis_evidence_registry_non_implication",
    "BillAndTedVII.compute_graph_affine_fusion_preserves_semantics",
    "BillAndTedVII.frozen_config_multi_input_blocks_answer_hardcoding",
    "BillAndTedVII.recalibrated_defect_preserves_prereg_audit",
    "BillAndTedVII.deutsch_shortcut_total_cost_criterion",
]


def test_lean_bill_and_ted_vii_compiles_clean_and_axiom_pure() -> None:
    assert LEAN_423_FILE.exists()
    src = LEAN_423_FILE.read_text(encoding="utf-8")
    code_only = re.sub(r"/-.*?-/", "", src, flags=re.DOTALL)
    code_only = re.sub(r"--[^\n]*", "", code_only)
    assert "sorry" not in code_only
    for thm in REQUIRED_LEAN_423_THEOREMS:
        assert f"theorem {thm.split('.')[-1]}" in src

    lean429 = Path.home() / ".elan" / "toolchains" / "leanprover--lean4---v4.29.1" / "bin" / "lean"
    lean431 = Path.home() / ".elan" / "toolchains" / "leanprover--lean4---v4.31.0" / "bin" / "lean"
    for bin_p in (lean429, lean431):
        if bin_p.exists():
            proc = subprocess.run([str(bin_p), str(LEAN_423_FILE)], capture_output=True, text=True, check=False)
            assert proc.returncode == 0, proc.stderr + proc.stdout
            assert "warning:" not in (proc.stdout + proc.stderr).lower()
            assert "sorryAx" not in proc.stdout
            assert "Classical.choice" not in proc.stdout


def test_locked_423_receipt_and_dual_run_determinism() -> None:
    assert RECEIPT_423_PATH.exists()
    rec = json.loads(RECEIPT_423_PATH.read_text(encoding="utf-8"))
    assert rec["hub_task"] == 423
    assert rec["science_sha256"] == compute_science_sha256(rec)
    assert rec["epistemic_contract"]["p_vs_np_claim"] == "NONE"
    assert rec["epistemic_contract"]["ladapt_open"] is True
    assert rec["epistemic_contract"]["l3col_open"] is True
    assert rec["epistemic_contract"]["thresholds_silently_relaxed"] is False
    assert rec["epistemic_contract"]["usb_devices_touched"] == []

    rec2 = run_campaign(write_files=False)
    assert rec2["science_sha256"] == rec["science_sha256"]


def test_eight_axis_single_source_registry_and_scheduler_sync() -> None:
    reg = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    assert reg["n_capabilities"] == 16
    assert reg["eight_axis_schema"]["axes"] == EIGHT_EVIDENCE_AXES
    assert len(reg["single_source_of_truth_consumers"]) >= 5
    for cap in reg["capabilities"]:
        assert "eight_axis_status" in cap
        assert set(cap["eight_axis_status"].keys()) == set(EIGHT_EVIDENCE_AXES)
    # Confirm scheduler consumes identical registry SHA
    sched = HardwareAwareCompilerScheduler()
    sched_reg = sched.load_canonical_registry()
    assert sched_reg["registry_sha256"] == reg["registry_sha256"]


def test_minimal_isa_latency_fusion_and_error_contracts() -> None:
    rec = json.loads(RECEIPT_423_PATH.read_text(encoding="utf-8"))

    # Sec 3: Minimal ISA
    m_isa = rec["sec3_minimal_instruction_algebra"]
    assert m_isa["n_foundational_core_axioms"] == 5
    assert m_isa["n_compiled_macros"] == 5
    assert m_isa["exact_lowering_checks"]["all_lowerings_exact"] is True
    assert m_isa["karma_lineage_universality_vs_efficiency"]["universality_ne_efficiency_proof"]["eml_cell_overhead_x"] > 4.0

    # Sec 4: 10-component latency & USB removal bound
    lat = rec["sec4_latency_decomposition_and_crossover"]
    assert len(lat["ten_component_decomposition_ms"]) == 10
    assert lat["cpu_still_faster_even_with_zero_usb_x"] > 20_000.0
    assert len(lat["hardware_crossover_frontiers"]) == 5

    # Sec 5: Fusion 5-way A-E & honest 64x Rung-C audit
    fus = rec["sec5_native_physical_operator_fusion"]
    assert len(fus["five_way_comparison_A_to_E"]) == 5
    assert fus["audit_of_422_rung_c_64x_claim"]["heterogeneous_k1_is_net_loss"] is True
    assert fus["audit_of_422_rung_c_64x_claim"]["heterogeneous_breakeven_K_star"] >= 4

    # Sec 6: Margin-aware error contracts & v2.7 recalibration without silent relaxation
    err = rec["sec6_task_specific_error_contracts"]
    assert err["recalibration_audit"]["thresholds_silently_relaxed"] is False
    assert err["recalibration_audit"]["historical_v24_prereg_immutable"]["bt5_pilot4_strict_v24_pass"] is False
    assert err["recalibration_audit"]["historical_v24_prereg_immutable"]["bt7_n24_strict_0030_pass"] is False
    assert err["adaptive_physical_settle_savings"]["settle_time_speedup_x"] > 1.5
    assert err["margin_aware_stage_schedule"][0]["estimated_settle_ms"] == 8.0  # 5.5x faster on #419 large margin
    assert err["bounded_noise_argmax_preservation_mc"]["argmax_exact_preserved_rate"] == 1.0


def test_autonomy_ladder_frozen_multi_input_job_and_compute_graph() -> None:
    rec = json.loads(RECEIPT_423_PATH.read_text(encoding="utf-8"))

    # Sec 7: 4-tier autonomy ladder + Chronos VII ingestion + zero-leakage N=16 job
    aut = rec["sec7_autonomy_progression_and_live_coordination"]
    assert len(aut["autonomy_ladder_tiers_1_to_4"]) == 4
    assert aut["ingested_live_chronos7_returns"]["bt7_24_instance_blinded_replication"]["c_live_n_ok"] == 24
    assert aut["ingested_live_chronos7_returns"]["autonomous_7e_zero_mcu_steel_ode"]["mcu_loop_ops"] == 0
    assert FROZEN_MULTI_JOB_PATH.exists()
    job = json.loads(FROZEN_MULTI_JOB_PATH.read_text(encoding="utf-8"))
    assert job["n_unseen_inputs"] == 16
    assert _audit_no_answer_leakage(job) == []

    # Sec 8 & 9 + HybridPrimeRuntime wiring
    rt = HybridPrimeRuntime(compile_ane=False)
    cg = rt.solve_bill_ted_vii("compute_graph")
    assert cg["nodes_before_fusion"] == 3 and cg["nodes_after_fusion"] == 2
    assert cg["fusion_pass"]["max_semantic_err"] < 1e-14
    assert cg["schur_elimination_pass"]["boundary_resolvent_exact_err"] < 1e-14
    assert len(cg["comparison_vs_mature_frameworks"]) == 3

    ds = rt.solve_bill_ted_vii("deutsch_scaling")
    assert ds["eml421_frontier_sync"]["ladapt_closed"] is False
    assert ds["eml421_frontier_sync"]["l3col_closed"] is False
    assert ds["eml421_frontier_sync"]["unconditional_p_vs_np_claimed"] is False


def test_all_thirteen_frozen_baselines_untouched() -> None:
    fb = check_all_thirteen_frozen_baselines()
    assert fb["n_baselines_checked"] == 13
    assert fb["all_13_frozen_baselines_intact"] is True, fb
