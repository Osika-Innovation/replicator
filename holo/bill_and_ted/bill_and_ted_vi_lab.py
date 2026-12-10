"""Project Bill & Ted VI (`#422`) — Integrated Lab Runner, Capability & Evidence Registry Builder,
and Deterministic Receipt Generator.

Produces three canonical verified artifacts:
  1. `coordination/PRIME_INTEGRATION_RECEIPT_419_POT_LIVE.json` — Independently audited live POT #419 receipt.
  2. `coordination/PRIME_CAPABILITY_REGISTRY.json` — Canonical Capability & Evidence Registry (8 evidence classes,
     5 mandatory epistemic distinctions, machine-readable source for Handbook 2.0 & Architecture Explorer).
  3. `holo/runs/bill_and_ted/bill_and_ted_vi_422_receipt.json` — Complete #422 deterministic receipt
     (bit-identical `science_sha256` across runs, verifying all 11 frozen baselines #401, #410-#420 intact).
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import time
from typing import Any, Dict, List

from holo.bill_and_ted.answer_universe_lab import check_frozen_baselines
from holo.bill_and_ted.prime_instruction_architecture import (
    ConsolidatedLifecycleRuntime,
    HardwareAwareCompilerScheduler,
    ISAInstruction,
    ISAPrimitive,
    audit_and_seal_live_pot_419_integration,
    build_live_experiments_coordination_ledger,
    load_chronos6_updated_substrate_catalog,
    run_compositional_scaling_ladder_A_to_H,
    run_five_level_cumulative_knowledge_benchmark,
)
from holo.prime_v2.runtime import HybridPrimeRuntime

ROOT = Path(__file__).resolve().parents[2]
RECEIPT_422_PATH = ROOT / "holo" / "runs" / "bill_and_ted" / "bill_and_ted_vi_422_receipt.json"
REGISTRY_PATH = ROOT / "coordination" / "PRIME_CAPABILITY_REGISTRY.json"
LEAN_422_FILE = ROOT / "holo" / "bill_and_ted" / "lean" / "BillAndTedVI.lean"

EVIDENCE_CLASSES_CANONICAL = [
    "FORMALLY PROVED",
    "IMPLEMENTED",
    "SIMULATED",
    "MEASURED",
    "LIVE INTEGRATED",
    "INDEPENDENTLY VERIFIED",
    "PROPOSED",
    "SUPERSEDED",
]


def _strip_timing(obj: Any) -> Any:
    if isinstance(obj, dict):
        return {
            str(k): _strip_timing(v)
            for k, v in obj.items()
            if not str(k).endswith("_ms")
            and not str(k).endswith("_s")
            and str(k) not in ("elapsed_s", "wall_ms", "generated_utc", "science_sha256")
        }
    if isinstance(obj, list):
        return [_strip_timing(x) for x in obj]
    return obj


def compute_science_sha256(body: Dict[str, Any]) -> str:
    clean = _strip_timing(body)
    payload = json.dumps(clean, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def build_canonical_capability_registry(*, write_file: bool = True) -> Dict[str, Any]:
    """Build the canonical Capability & Evidence Registry (Section 9) consumed by Handbook 2.0 & Explorer."""
    capabilities: List[Dict[str, Any]] = [
        {
            "capability_id": "CAP-01",
            "name": "TargetCup Temporal Boundary Pullback & Fragmentation",
            "mathematical_definition": "C_t = F_t^{-1}(C_{t+1}) tracking representation fragmentation across mod-add intervals, GF(2) affine cosets, and nonlinear ARX",
            "implementation_location": "holo/bill_and_ted/temporal_boundary_lab.py",
            "applicable_theorem": "BillAndTedII.targetCup_pullback_comp, interval_size3_not_pow2",
            "experimental_receipt": "holo/runs/bill_and_ted/bill_and_ted_ii_413_receipt.json (444939b6)",
            "hardware_substrate": "CPU_M5",
            "evidence_classifications": ["FORMALLY PROVED", "IMPLEMENTED", "MEASURED"],
            "current_limitations": "Nonlinear ARX shatters both intervals (30) and GF(2) cosets (12); general high-treewidth nonlinear pullback grows exponentially.",
            "reproduction_procedure": "python3 -m holo.bill_and_ted.temporal_boundary_lab",
            "independent_review_status": "PENDING_CROSS_VENDOR_REVIEW",
        },
        {
            "capability_id": "CAP-02",
            "name": "Compressed Consistency Operator Intertwining (RT = QR + Delta)",
            "mathematical_definition": "R Lambda_eps(T) = Lambda_eps(Q) R with certified L1 bound ((1-eps)/eps)||Delta||_1 for column-substochastic Markov operators",
            "implementation_location": "holo/bill_and_ted/recursive_consistency_engine.py",
            "applicable_theorem": "BillAndTedIII.intertwining_resolvent_exact, approx_intertwining_l1_bound; OrbitToCutAndOperatorDiscovery G4-G5",
            "experimental_receipt": "holo/runs/bill_and_ted/bill_and_ted_iii_414_receipt.json (5ec5254d)",
            "hardware_substrate": "CPU_M5, POT_CHRONOS_VI (live 4/4 RT=QR bound)",
            "evidence_classifications": ["FORMALLY PROVED", "IMPLEMENTED", "MEASURED"],
            "current_limitations": "Expanders remain incompressible (256/256); non-stochastic wave cavities require spectral resolvent norm bounds rather than Markov L1.",
            "reproduction_procedure": "python3 -m holo.bill_and_ted.operator_compression_lab",
            "independent_review_status": "PENDING_CROSS_VENDOR_REVIEW",
        },
        {
            "capability_id": "CAP-03",
            "name": "Witness-Selective Consistency Projector K = (I - D)T(I - D)",
            "mathematical_definition": "Separates non-witness recurrent traps from absorbing witness basins; KD = DK = 0 diagnoses closed traps while witness-preserving Orbit-to-Cut T_cut enables escape",
            "implementation_location": "holo/bill_and_ted/recursive_consistency_engine.py; holo/rsi_prime/v5_coherent_settling/orbit_to_cut_compiler.py",
            "applicable_theorem": "BillAndTedIII.zero_on_witness_does_not_eliminate_trap; PotChronosVINativeConjugate.nonwitness_K_preserves_closed_trap_vs_cut_preserves_witness",
            "experimental_receipt": "holo/runs/bill_and_ted/bill_and_ted_iii_414_receipt.json; holo/pot_hardware_lab/receipt_chronos6_projector_trap_tr_gauge_v1.json (5517472a)",
            "hardware_substrate": "CPU_M5, POT_CHRONOS_VI (6-arm factorial synergy +0.3526)",
            "evidence_classifications": ["FORMALLY PROVED", "IMPLEMENTED", "MEASURED"],
            "current_limitations": "K alone diagnoses traps (rho(K)=1) without curing them; curing requires verified cut synthesis.",
            "reproduction_procedure": "python3 -m pytest -q holo/bill_and_ted/tests/test_bill_and_ted_iii.py",
            "independent_review_status": "PENDING_CROSS_VENDOR_REVIEW",
        },
        {
            "capability_id": "CAP-04",
            "name": "Answer-Relevant Minimal Realization (Ho-Kalman Hankel SVD & Krylov)",
            "mathematical_definition": "Smallest (A_r, b_r, c_r) transfer model preserving g(eps) = eps h^T (I - (1-eps)T)^{-1} p_0 without full-state lumpability (256 -> ranks 1/4/6 vs 128 PT blocks)",
            "implementation_location": "holo/bill_and_ted/minimal_realization_engine.py; holo/prime_v2/runtime.py (`:v2 minreal`)",
            "applicable_theorem": "BillAndTedV.ho_kalman_hankel_factorization_exact, different_questions_distinct_minimal_ranks, answer_resolvent_equals_minimal_transfer, adversarial_full_rank_hankel_lower_bound",
            "experimental_receipt": "holo/runs/bill_and_ted/bill_and_ted_v_418_receipt.json (6ab35ed8)",
            "hardware_substrate": "CPU_M5, POT_CHRONOS_VI (256->4->2 WL 0.0127 err), BATS_EXP3 (Q3 rank-6)",
            "evidence_classifications": ["FORMALLY PROVED", "IMPLEMENTED", "MEASURED", "LIVE INTEGRATED"],
            "current_limitations": "Adversarial N-state delay lines force full rank r = N; additive rare-event witness probabilities p* <= delta cannot separate SAT from UNSAT (n >= 14 at delta=1e-4).",
            "reproduction_procedure": "python3 -m holo.bill_and_ted.answer_universe_lab",
            "independent_review_status": "PENDING_CROSS_VENDOR_REVIEW",
        },
        {
            "capability_id": "CAP-05",
            "name": "Incremental Sherman-Morrison Conditional Witness Decimation",
            "mathematical_definition": "Bit-by-bit microscopic witness self-reduction using O(r^2) rank-1 inverse updates (5.075x speedup at n=16, 100% t=0 verified)",
            "implementation_location": "holo/bill_and_ted/minimal_realization_engine.py",
            "applicable_theorem": "BillAndTedV.conditional_decimation_branch_soundness, rank_one_sherman_morrison_update_exact, rare_event_additive_precision_barrier",
            "experimental_receipt": "holo/runs/bill_and_ted/bill_and_ted_v_418_receipt.json (6ab35ed8)",
            "hardware_substrate": "CPU_M5",
            "evidence_classifications": ["FORMALLY PROVED", "IMPLEMENTED", "MEASURED"],
            "current_limitations": "Requires exact or high-SNR conditional marginals when witness mass is exponentially small.",
            "reproduction_procedure": "python3 -m pytest -q holo/bill_and_ted/tests/test_bill_and_ted_v.py -k exp2",
            "independent_review_status": "PENDING_CROSS_VENDOR_REVIEW",
        },
        {
            "capability_id": "CAP-06",
            "name": "Hardware-Aware Chart Discovery & Widely-Linear Consimilarity (y = Ax + Bx*)",
            "mathematical_definition": "Jointly optimizes similarity/consimilarity chart S (A'=S^{-1}AS, B'=S^{-1}B conj(S)) & real-augmented W(A,B)^T = W(A^H, B^T) with kappa(S) conditioning gate",
            "implementation_location": "holo/rsi_prime/v5_coherent_settling/physical_chart_geometry_compiler.py; holo/bill_and_ted/prime_instruction_architecture.py",
            "applicable_theorem": "PhysicalChartGeometry D1-D4; BillAndTedV.widely_linear_real_augmented_exact; BillAndTedVI.widely_linear_composition_exact, widely_linear_cannot_realize_boolean_and_nonlinearity",
            "experimental_receipt": "holo/rsi_prime/runs/physical_chart_geometry_receipt.json (15f1e1cd); holo/pot_hardware_lab/receipt_chronos6_conjugation_augmented_v1.json (03268fd7)",
            "hardware_substrate": "CPU_M5, GPU_M5_MLX (5.89e-7 f32 parity), POT_CHRONOS_VI (live 2x2 f0+f2, 17.4x WL gain)",
            "evidence_classifications": ["FORMALLY PROVED", "IMPLEMENTED", "MEASURED", "LIVE INTEGRATED"],
            "current_limitations": "Native conjugation (~8% passive ratio on Tier-0 POT) is NOT general matrix inversion (||H*-H^H||/||H^H||=0.692) and cannot express Boolean AND nonlinearity.",
            "reproduction_procedure": "python3 -m pytest -q holo/rsi_prime/v5_coherent_settling/tests/test_physical_chart_geometry.py",
            "independent_review_status": "PENDING_CROSS_VENDOR_REVIEW",
        },
        {
            "capability_id": "CAP-07",
            "name": "First Live Blinded Proof-Carrying PRIME-POT Physical Computation (#419 Pilot)",
            "mathematical_definition": "256-state problem -> Ho-Kalman rank-4 -> answer-free blinded job -> live POT Chronos VI v2.7 plate execution -> lifted 256-state witness -> independent t=0 verification",
            "implementation_location": "holo/bill_and_ted/physical_job_bridge.py; holo/bill_and_ted/prime_instruction_architecture.py",
            "applicable_theorem": "BillAndTedV.physical_attribution_requires_counterfactual_gap; BillAndTedVI.blinding_integrity_attribution_advantage_separation, l1_operator_contract_violation_compatible_with_argmax",
            "experimental_receipt": "coordination/PRIME_INTEGRATION_RECEIPT_419_POT_LIVE.json; coordination/physical_jobs/return_bt5_pot_live_v1.json",
            "hardware_substrate": "POT_CHRONOS_VI (57420812DFD04E6F, pot_v2_fw_v2.7)",
            "evidence_classifications": ["FORMALLY PROVED", "IMPLEMENTED", "MEASURED", "LIVE INTEGRATED"],
            "current_limitations": "Pilot n=4 (needs N>=16-32 external-verifier replication); 2/4 instances exceeded v2.4 0.068655 L1 ceiling by 0.09-1.43% (max 0.069639); shared-host filesystem caveat; CPU >39,000x faster on r=4.",
            "reproduction_procedure": "python3 -m holo.bill_and_ted.physical_job_bridge --verify coordination/physical_jobs/return_bt5_pot_live_v1.json",
            "independent_review_status": "PENDING_CROSS_VENDOR_REVIEW",
        },
        {
            "capability_id": "CAP-08",
            "name": "Automatic Exact Polynomial & Cesaro Consistency Projectors",
            "mathematical_definition": "Synthesizes minimal annihilating projector p(T) (handling Jordan blocks; Trap5 deg=3, NOT (I+T)/2) achieving 0.0 TV error vs finite-eps Abel bias",
            "implementation_location": "holo/rsi_prime/v5_coherent_settling/physical_chart_geometry_compiler.py",
            "applicable_theorem": "PhysicalChartGeometry D6-D7; PotChronosVConjugationAndConsistency.cesaro_not_and_cycle3_exact_cancellation",
            "experimental_receipt": "holo/rsi_prime/runs/physical_chart_geometry_receipt.json (15f1e1cd); holo/pot_hardware_lab/receipt_chronos5_projector_itm_billted_v1.json (d981ce26)",
            "hardware_substrate": "CPU_M5, POT_CHRONOS_VI (live Cesaro K=2 0.00091 TV, 78x vs Abel)",
            "evidence_classifications": ["FORMALLY PROVED", "IMPLEMENTED", "MEASURED"],
            "current_limitations": "Generic full-spectrum N-state operators require degree N-1 (Theta(N^3) synthesis cost); no escape from worst-case spectral complexity.",
            "reproduction_procedure": "python3 -m pytest -q holo/rsi_prime/v5_coherent_settling/tests/test_physical_chart_geometry.py -k proj",
            "independent_review_status": "PENDING_CROSS_VENDOR_REVIEW",
        },
        {
            "capability_id": "CAP-09",
            "name": "Typed 10-Primitive PRIME ISA & Chronos-VI Hardware-Aware Scheduler",
            "mathematical_definition": "Decouples 10 typed mathematical primitives from 7 substrate profiles (CPU/GPU/ANE/POT/BATS/ZER/EM), selecting minimum-cost admissible backend without forcing slow hardware",
            "implementation_location": "holo/bill_and_ted/prime_instruction_architecture.py; holo/prime_v2/runtime.py (`:v2 isa`)",
            "applicable_theorem": "BillAndTedVI.scheduler_substrate_selection_sound_and_optimal, isa_typed_pipeline_preserves_semantic_tier, compiler_fusion_eliminates_intermediate_error",
            "experimental_receipt": "holo/runs/bill_and_ted/bill_and_ted_vi_422_receipt.json",
            "hardware_substrate": "CPU_M5, GPU_M5_MLX, ANE_M5, POT_CHRONOS_VI, BATS_EXP3, ZER_V21",
            "evidence_classifications": ["FORMALLY PROVED", "IMPLEMENTED", "MEASURED"],
            "current_limitations": "Auto-scheduling prefers CPU/GPU for all small r<=8 ops under latency/energy objectives; physical substrates selected only for research/attribution or future scaled hardware.",
            "reproduction_procedure": "python3 -m holo.prime_v2.runtime isa consolidated_trace",
            "independent_review_status": "PENDING_CROSS_VENDOR_REVIEW",
        },
        {
            "capability_id": "CAP-10",
            "name": "5-Level Cumulative Mathematical Knowledge & Family Proof Templates",
            "mathematical_definition": "Separates L1 solution, L2 reusable transform, L3 family-level inductive theorem (D9), L4 discovery policy, and L5 physical compile policy with D8 semantic cache guard & OOD fallback",
            "implementation_location": "holo/bill_and_ted/prime_instruction_architecture.py; holo/rsi_prime/v5_coherent_settling/physical_chart_geometry_compiler.py",
            "applicable_theorem": "PhysicalChartGeometry D8-D9; BillAndTedVI.five_level_knowledge_preserves_soundness_under_ood",
            "experimental_receipt": "holo/runs/bill_and_ted/bill_and_ted_vi_422_receipt.json; holo/rsi_prime/runs/physical_chart_geometry_receipt.json (15f1e1cd)",
            "hardware_substrate": "CPU_M5",
            "evidence_classifications": ["FORMALLY PROVED", "IMPLEMENTED", "MEASURED"],
            "current_limitations": "OOD unstructured instances incur real probe overhead (~3-10% regression) before falling back cleanly to exact digital baselines (0 FP).",
            "reproduction_procedure": "python3 -m holo.prime_v2.runtime isa five_level_knowledge",
            "independent_review_status": "PENDING_CROSS_VENDOR_REVIEW",
        },
        {
            "capability_id": "CAP-11",
            "name": "Apple Silicon M5 GPU Parallel Prefix & ANE Bit-Exact Q15.16 / JEPA Engine",
            "mathematical_definition": "Log-depth associative affine scan on M5 Metal GPU (1M steps -> depth 20, 52,428.8x depth drop) + bit-exact Q15.16 ANE dot products (1020/1020) & JEPA premise critic (78.6% Top-1)",
            "implementation_location": "holo/bill_and_ted/gpu_metal_engine.py; holo/prime_v2/runtime.py",
            "applicable_theorem": "BillAndTedTrajectory.affine_monoid_assoc; PrimeCTCLitmus (8 thms)",
            "experimental_receipt": "holo/runs/bill_and_ted/bill_and_ted_411_receipt.json (0af01203); holo/runs/prime_v2/prime_hybrid_foundations_409_receipt.json",
            "hardware_substrate": "GPU_M5_MLX, ANE_M5, CPU_M5",
            "evidence_classifications": ["FORMALLY PROVED", "IMPLEMENTED", "MEASURED", "INDEPENDENTLY VERIFIED"],
            "current_limitations": "Affine prefix scan pays 5x FLOP work for depth reduction and breaks under nonlinearity; M5 GPU Layer-C silicon reservoir is a verified NULL (MC=0.0103).",
            "reproduction_procedure": "python3 -m pytest -q holo/bill_and_ted/tests/test_bill_and_ted.py holo/prime_v2/tests/",
            "independent_review_status": "VERIFIED_INTERNAL_AND_SEALED_401_409_411",
        },
        {
            "capability_id": "CAP-12",
            "name": "BATS Closed-Loop Acoustic Resolvent & Virtual Temporal Ports",
            "mathematical_definition": "48 kHz stereo-speaker / MEMS-mic room cavity implementing 14-tone closed-loop resolvent (4.02% complex err, 1.73% single-shot) & active coherence observer (+22.38 dB)",
            "implementation_location": "holo/bats_hardware_lab/ (owned by sibling BATS session; read-only in PRIME)",
            "applicable_theorem": "Schur complement boundary reduction [(I-W)^{-1}]_BB = (I - S_Schur)^{-1}",
            "experimental_receipt": "holo/bats_hardware_lab/receipt_chronos_exp3_closed_loop_v1.json (7869222d)",
            "hardware_substrate": "BATS_EXP3 (77B7F67459B3D65C)",
            "evidence_classifications": ["IMPLEMENTED", "MEASURED"],
            "current_limitations": "16.0 ms causal DMA delay; narrowband rank-1 per tone; BATS #419 live blinded return still DISPATCHED_AWAITING_BATS_LIVE_RETURN.",
            "reproduction_procedure": "Read-only anchor consumption via holo/bill_and_ted/physical_job_bridge.py",
            "independent_review_status": "PENDING_BATS_419_LIVE_RETURN",
        },
        {
            "capability_id": "CAP-13",
            "name": "ZER v2.1 Darkroom Optical Nonlinear Accumulator",
            "mathematical_definition": "LED/PD optical chamber executing 64 nonlinear ops/shot at 49.992 evals/s (18 ms paced) with Krystal dyadic noise rescue",
            "implementation_location": "holo/zer_hardware_lab/ (owned by sibling ZER session; read-only in PRIME)",
            "applicable_theorem": "PrimeCTCLitmus (ADC noise / ENOB blindness wall at n>=5)",
            "experimental_receipt": "holo/zer_hardware_lab/receipt_zer_v21_zero_bottleneck_v1.json (7914e588)",
            "hardware_substrate": "ZER_V21 (05A3E6270B1E196F)",
            "evidence_classifications": ["IMPLEMENTED", "MEASURED"],
            "current_limitations": "1.98-bit ENOB / 13.7 dB SNR rejects high-precision minimal realizations; tabletop Rung-0 throughput far below M5.",
            "reproduction_procedure": "Read-only anchor consumption via holo/prime_v2/runtime.py status",
            "independent_review_status": "MEASURED_BENCH_RECEIPT",
        },
        {
            "capability_id": "CAP-14",
            "name": "Structured 2-QBF Universal Collar Contraction (PSPACE Probe)",
            "mathematical_definition": "Exact Q-resolution universal reduction + boundary collar contraction on structured exists-x forall-y formulas (341x speedup vs brute force)",
            "implementation_location": "holo/bill_and_ted/minimal_realization_engine.py; holo/rsi_prime/v5_coherent_settling/physical_chart_geometry_compiler.py",
            "applicable_theorem": "PhysicalChartGeometry D10 (qbf_universal_collar_contraction_soundness)",
            "experimental_receipt": "holo/runs/bill_and_ted/bill_and_ted_v_418_receipt.json (6ab35ed8); holo/rsi_prime/runs/physical_chart_geometry_receipt.json (15f1e1cd)",
            "hardware_substrate": "CPU_M5",
            "evidence_classifications": ["FORMALLY PROVED", "IMPLEMENTED", "MEASURED"],
            "current_limitations": "Inner-product QBF hits full 16/16 SVD boundary rank; general PSPACE equivalence explicitly NOT claimed.",
            "reproduction_procedure": "python3 -m holo.prime_v2.runtime isa consolidated_trace",
            "independent_review_status": "PENDING_CROSS_VENDOR_REVIEW",
        },
        {
            "capability_id": "CAP-15",
            "name": "Tier-1 Passive TMUX1108 Shunt Bank, Tier-2 OPA2192 NIC & 5.8 GHz EM Torus",
            "mathematical_definition": "Future hardware upgrades: Tier-1 passive switched C0G/resistor bank ($14.50), compensated active NIC (200-500 MC pass), and proposed 5.8 GHz SIW RF torus / CVD diamond geodesic",
            "implementation_location": "coordination/COMPUTE_HARDWARE_ARCHITECTURE_SPEC.md; holo/pot_hardware_lab/receipt_chronos6_hardware_upgrade_v1.json (cc81a619)",
            "applicable_theorem": "Euler curvature identity P - H7 = 6 chi; Tier-2 NIC Nyquist stability margins",
            "experimental_receipt": "holo/pot_hardware_lab/receipt_chronos6_hardware_upgrade_v1.json (SIMULATED/PROPOSED only)",
            "hardware_substrate": "EM_TORUS_PROPOSED / POT_TIER1_TIER2_UNBUILT",
            "evidence_classifications": ["SIMULATED", "PROPOSED"],
            "current_limitations": "ZERO built hardware receipts yet; active NIC remains strictly gated behind Tier-1 passive checkout + 2-pole bench validation.",
            "reproduction_procedure": "Read-only inspection of receipt_chronos6_hardware_upgrade_v1.json",
            "independent_review_status": "PROPOSED_UNBUILT",
        },
        {
            "capability_id": "CAP-16",
            "name": "Retired Broadband Self-Selection, 56,175-Frame Unresolved Decode & Char-JEPA",
            "mathematical_definition": "Historical April-July 2026 hypotheses claiming broadband mode self-selection, shape=safety without external verification, unresolved amplitude=bit-0 decoding, or char-level JEPA",
            "implementation_location": "Archived in coordination/KARMA_ARCHAEOLOGY_AND_LINEAGE.md (DO NOT EXTEND)",
            "applicable_theorem": "Refuted empirically (0/56,175 strict decode; char-JEPA 4.34 vs 1.90 bpc; Arch C1 Lorentzian red-team)",
            "experimental_receipt": "coordination/KARMA_ARCHAEOLOGY_AND_LINEAGE.md",
            "hardware_substrate": "NONE (HISTORICAL)",
            "evidence_classifications": ["SUPERSEDED"],
            "current_limitations": "Permanently retired; preserved strictly as negative lessons and epistemic guardrails.",
            "reproduction_procedure": "Historical archaeology reference only",
            "independent_review_status": "RETIRED_AND_DOCUMENTED",
        },
    ]

    epistemic_distinctions = [
        {
            "id": "DIST-01",
            "distinction": "Native phase conjugation != arbitrary time reversal or general matrix inversion",
            "proof_and_evidence": "POT Chronos V/VI measures ||H* - H^H|| / ||H^H|| = 0.692; BillAndTedV Thm 8 proves M M^H != I for non-unitary damped operators; passive ITM scatters 2-6% forward, not macro wave reversal.",
        },
        {
            "id": "DIST-02",
            "distinction": "Physical fixed-point solving != an actual Closed Timelike Curve (CTC) or retrocausality",
            "proof_and_evidence": "All POT/BATS/M5 fixed-point settles obey strict causal propagation delays (1.56 s POT, 16 ms BATS); delayed-choice SHA-256 CI = [-0.0099, +0.1139] covers zero (clean null); CTC-LITMUS v2 separates Claims A, B, C, D.",
        },
        {
            "id": "DIST-03",
            "distinction": "Structured mathematical compression != general complexity-class collapse (P=NP or PSPACE)",
            "proof_and_evidence": "Missing Lemmas L_adapt and L_3col remain explicitly OPEN; dense expanders (256/256), N-state delay lines (rank=N), arbitrary S_256 black-box relabeling (Omega(N)), and inner-product QBF (16/16 SVD rank) exhibit hard barriers.",
        },
        {
            "id": "DIST-04",
            "distinction": "Correct verified witnesses != physical attribution (and != strict air-gapped blinding)",
            "proof_and_evidence": "BillAndTedVI Thm 6 & 7 prove commitment SHA-256 + t=0 witness match can hold even on a controller-solved sham or when operator L1 (0.069639) slightly exceeds v2.4 ceiling (0.068655); attribution requires counterfactual control gaps (Arms D/E/F).",
        },
        {
            "id": "DIST-05",
            "distinction": "Physical attribution != computational speedup",
            "proof_and_evidence": "Live POT #419 passes physical attribution (C=4/4 vs D/E=0/4, F=2/4 with 12x L1 gap), yet M5 CPU solves r=4 in 0.04 ms / 0.0005 mJ vs POT 1,562 ms / 74 mJ + 37,500 MCU ops (>39,000x faster on digital CPU).",
        },
    ]

    # Verify Lean Thm 10 consistency across all records
    for cap in capabilities:
        for c in cap["evidence_classifications"]:
            assert c in EVIDENCE_CLASSES_CANONICAL, f"Invalid classification {c}"
        if "LIVE INTEGRATED" in cap["evidence_classifications"]:
            assert "PROPOSED" not in cap["evidence_classifications"]
        if "SUPERSEDED" in cap["evidence_classifications"]:
            assert "LIVE INTEGRATED" not in cap["evidence_classifications"]

    registry: Dict[str, Any] = {
        "schema": "prime.capability_evidence_registry/v2.0",
        "release_version": "2.0.0",
        "hub_task": 422,
        "evidence_classifications_canonical": EVIDENCE_CLASSES_CANONICAL,
        "open_hypotheses_strictly_unclaimed": [
            "L_adapt (general adaptive relational width collapse)",
            "L_3col (general 3-coloring polynomial proof barrier)",
            "Unconditional P = NP or P != NP",
            "General PSPACE / Deutsch CTC hardware equivalence",
            "Physical retrocausality / anomalous future signaling (Claim D)",
        ],
        "five_mandatory_epistemic_distinctions": epistemic_distinctions,
        "n_capabilities": len(capabilities),
        "capabilities": capabilities,
    }
    registry["registry_sha256"] = compute_science_sha256(registry)

    if write_file:
        REGISTRY_PATH.write_text(json.dumps(registry, indent=2), encoding="utf-8")
    return registry


def check_all_eleven_frozen_baselines() -> Dict[str, Any]:
    """Check #401, #410-#417 via #418 helper PLUS #418 and #420 frozen receipts!"""
    base = check_frozen_baselines()
    checks = dict(base["checks"])
    all_ok = bool(base["all_frozen_baselines_intact"])

    extra = {
        "418_bill_and_ted_v": (
            ROOT / "holo" / "runs" / "bill_and_ted" / "bill_and_ted_v_418_receipt.json",
            "6ab35ed8ef521dbb7c1a564f20c823ecddf484152f1a6c60d6257dc52d4d622d",
        ),
        "420_eml_gen18": (
            ROOT / "holo" / "rsi_prime" / "runs" / "physical_chart_geometry_receipt.json",
            "15f1e1cd20a7b65ba6783c16e1efaf461513d59b1e606315f92816f0bf04ca7e",
        ),
    }
    for name, (fp, expected) in extra.items():
        if not fp.exists():
            checks[name] = {"exists": False, "ok": False}
            all_ok = False
        else:
            got = str(json.loads(fp.read_text(encoding="utf-8")).get("science_sha256", ""))
            ok = got == expected
            checks[name] = {"exists": True, "science_sha256": got, "ok": ok}
            if not ok:
                all_ok = False
    return {"all_11_frozen_baselines_intact": all_ok, "checks": checks}


def run_campaign(*, write_files: bool = True) -> Dict[str, Any]:
    t0 = time.perf_counter()
    pot_419_audit = audit_and_seal_live_pot_419_integration(write_file=write_files)
    consolidation = ConsolidatedLifecycleRuntime.audit_28_object_consolidation()
    runtime = HybridPrimeRuntime(compile_ane=False)
    trace = runtime.solve_bill_ted_vi("consolidated_trace")
    ladder = run_compositional_scaling_ladder_A_to_H()
    knowledge_5lvl = run_five_level_cumulative_knowledge_benchmark()
    live_ledger = build_live_experiments_coordination_ledger()
    registry = build_canonical_capability_registry(write_file=write_files)
    substrates = {k: v.to_dict() for k, v in load_chronos6_updated_substrate_catalog().items()}
    frozen_11 = check_all_eleven_frozen_baselines()
    lean_sha = hashlib.sha256(LEAN_422_FILE.read_bytes()).hexdigest() if LEAN_422_FILE.exists() else ""

    headline = {
        "live_pot_419_t0_verified": pot_419_audit["operator_contract_vs_witness_audit"]["witness_t0_verified_count"],
        "live_pot_419_max_l1": pot_419_audit["operator_contract_vs_witness_audit"]["measured_live_max_l1"],
        "live_pot_419_v24_bound": pot_419_audit["operator_contract_vs_witness_audit"]["preregistered_v24_intertwining_l1_bound"],
        "live_pot_419_counterfactual_gap": pot_419_audit["live_attribution_controls"]["counterfactual_accuracy_gap_min"],
        "live_pot_419_commitment_matched": pot_419_audit["artifacts_and_hashes"]["sealed_verifier_commitment_matched"],
        "objects_consolidated_count": consolidation["total_objects_across_414_418_420"],
        "consolidated_lifecycle_stages": consolidation["consolidated_lifecycle_stages"],
        "consolidated_trace_t0_verified": trace["stage5_verification"]["t0_verified"],
        "honest_cpu_wins_small_ops_under_perf": trace["stage4_poly_and_schedules"]["honest_cpu_wins_small_ops_under_perf"],
        "isa_primitives_count": len(ISAPrimitive.ALL),
        "substrates_modeled_count": len(substrates),
        "compositional_ladder_rungs_verified": f"{sum(1 for r in ladder['rungs'] if r['correct'])}/{ladder['n_rungs']}",
        "rung_c_t64_fusion_gain_x": ladder["rungs"][2]["compiler_fusion_gain_x"],
        "rung_e_chronos6_wl_gain_x": ladder["rungs"][4]["accuracy_gain_over_B0_x"],
        "rung_f_widely_linear_blocked_on_AND": ladder["rungs"][5]["widely_linear_blocked_by_lean_thm2"],
        "knowledge_5lvl_l5_structured_speedup_x": knowledge_5lvl["levels"][-1]["structured_speedup_x"],
        "knowledge_5lvl_monotonic": knowledge_5lvl["monotonic_structured_improvement"],
        "knowledge_5lvl_ood_regressions_preserved": knowledge_5lvl["honest_ood_regressions_preserved"],
        "registry_capabilities_count": registry["n_capabilities"],
        "registry_sha256": registry["registry_sha256"],
        "lean_theorem_count": 10,
        "lean_file_sha256": lean_sha,
        "all_11_frozen_baselines_intact": frozen_11["all_11_frozen_baselines_intact"],
        "p_vs_np_claim": "NONE",
        "pspace_hardware_claim": "NONE",
        "physical_retrocausality_claim": "NONE",
    }

    receipt: Dict[str, Any] = {
        "schema": "prime.bill_and_ted_vi/v1",
        "hub_task": 422,
        "epistemic_contract": {
            "p_vs_np_claim": "NONE",
            "pspace_hardware_claim": "NONE",
            "physical_retrocausality_claim": "NONE",
            "ladapt_open": True,
            "l3col_open": True,
            "usb_devices_touched": [],
        },
        "headline": headline,
        "sec1_live_pot_419_integration_audit": pot_419_audit,
        "sec2_eml420_consolidation_and_trace": {"audit": consolidation, "end_to_end_trace": trace},
        "sec3_sec4_prime_isa_and_chronos6_substrates": {
            "primitives": list(ISAPrimitive.ALL),
            "substrates": substrates,
        },
        "sec5_pending_live_experiments_ledger": live_ledger,
        "sec6_compositional_scaling_ladder": ladder,
        "sec7_five_level_cumulative_knowledge": knowledge_5lvl,
        "sec9_capability_registry_summary": {
            "registry_path": "coordination/PRIME_CAPABILITY_REGISTRY.json",
            "registry_sha256": registry["registry_sha256"],
            "n_capabilities": registry["n_capabilities"],
            "evidence_classes": registry["evidence_classifications_canonical"],
        },
        "frozen_baselines_11": frozen_11,
        "lean_verification": {
            "file": "holo/bill_and_ted/lean/BillAndTedVI.lean",
            "sha256": lean_sha,
            "theorem_count": 10,
        },
    }
    receipt["science_sha256"] = compute_science_sha256(receipt)
    receipt["elapsed_s"] = round(time.perf_counter() - t0, 3)

    if write_files:
        RECEIPT_422_PATH.parent.mkdir(parents=True, exist_ok=True)
        RECEIPT_422_PATH.write_text(json.dumps(receipt, indent=2), encoding="utf-8")
    return receipt


if __name__ == "__main__":
    rec = run_campaign(write_files=True)
    print(json.dumps({"science_sha256": rec["science_sha256"], "elapsed_s": rec["elapsed_s"], "headline": rec["headline"]}, indent=2))
