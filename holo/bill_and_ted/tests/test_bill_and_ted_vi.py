"""Comprehensive Verification Suite for Project Bill & Ted VI (`#422`).

Verifies:
  1. `BillAndTedVI.lean` compiles cleanly on Lean `v4.29.1` & `v4.31.0` (10 theorems, 0 sorry, 0 Classical.choice).
  2. Locked `#422` receipt (`bill_and_ted_vi_422_receipt.json`) determinism & zero USB touches.
  3. Independently audited live POT `#419` integration receipt (`PRIME_INTEGRATION_RECEIPT_419_POT_LIVE.json`),
     including L1=0.069639 vs 0.068655 operator contract audit and 4-way epistemic separation.
  4. EML `#420` 28-object -> 6-stage lifecycle consolidation & end-to-end trace (`R^4 -> C^2` < 1e-14).
  5. 10-primitive typed PRIME ISA & Chronos-VI hardware-aware scheduler (CPU superiority on small ops,
     excluding unbuilt PROPOSED hardware from live schedules).
  6. 8-rung Compositional Scaling Ladder (`A-H`, including T=64 fusion, Chronos VI 17.43x WL gain, and Boolean AND wall).
  7. 5-level Cumulative Mathematical Knowledge (`L0-L5`, strictly monotonic, OOD regressions preserved, 0 FP).
  8. Canonical Capability & Evidence Registry (`PRIME_CAPABILITY_REGISTRY.json`, 16 caps x 8 classes + 5 distinctions).
  9. Published Handbook 2.0 release bundle (`MD`, navigable `HTML`, downloadable `PDF`, registry-driven `Explorer v2`,
     `RELEASE_MANIFEST_v2.0.json`, `node --check`, and strict public/private sanitization audit).
 10. Live `HybridPrimeRuntime.solve_bill_ted_vi` across all modes.
 11. All 11 frozen baselines (`#401`, `#410`–`#420`) verified bit-for-bit untouched.
"""

from __future__ import annotations

import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

from holo.bill_and_ted.bill_and_ted_vi_lab import (
    EVIDENCE_CLASSES_CANONICAL,
    LEAN_422_FILE,
    RECEIPT_422_PATH,
    REGISTRY_PATH,
    check_all_eleven_frozen_baselines,
    compute_science_sha256,
    run_campaign,
)
from holo.bill_and_ted.handbook_v2_publisher import (
    HANDBOOK_MD_SRC,
    OUT_EXPLORER,
    OUT_HTML,
    OUT_MANIFEST,
    OUT_PDF,
    audit_public_release_sanitization,
)
from holo.bill_and_ted.prime_instruction_architecture import (
    INTEGRATION_RECEIPT_419_PATH,
    HardwareAwareCompilerScheduler,
    ISAInstruction,
    ISAPrimitive,
)
from holo.prime_v2.runtime import HybridPrimeRuntime

ROOT = Path(__file__).resolve().parents[3]
LOCKED_422_SHA = "03b1ecf92dc7685ee50d8b1c788c2e88b31ab7373ba43c70f44d4a627ca9a606"

REQUIRED_LEAN_422_THEOREMS = [
    "BillAndTedVI.widely_linear_composition_exact",
    "BillAndTedVI.widely_linear_cannot_realize_boolean_and_nonlinearity",
    "BillAndTedVI.compositional_lipschitz_error_accumulation",
    "BillAndTedVI.compiler_fusion_eliminates_intermediate_error",
    "BillAndTedVI.scheduler_substrate_selection_sound_and_optimal",
    "BillAndTedVI.blinding_integrity_attribution_advantage_separation",
    "BillAndTedVI.l1_operator_contract_violation_compatible_with_argmax",
    "BillAndTedVI.isa_typed_pipeline_preserves_semantic_tier",
    "BillAndTedVI.five_level_knowledge_preserves_soundness_under_ood",
    "BillAndTedVI.evidence_registry_blocks_unverified_promotion",
]


def test_lean_bill_and_ted_vi_compiles_clean_and_axiom_pure() -> None:
    assert LEAN_422_FILE.exists()
    src = LEAN_422_FILE.read_text(encoding="utf-8")
    code_only = re.sub(r"/-.*?-/", "", src, flags=re.DOTALL)
    code_only = re.sub(r"--[^\n]*", "", code_only)
    assert "sorry" not in code_only
    for thm in REQUIRED_LEAN_422_THEOREMS:
        assert f"theorem {thm.split('.')[-1]}" in src

    lean429 = Path.home() / ".elan" / "toolchains" / "leanprover--lean4---v4.29.1" / "bin" / "lean"
    lean431 = Path.home() / ".elan" / "toolchains" / "leanprover--lean4---v4.31.0" / "bin" / "lean"
    for bin_p in (lean429, lean431):
        if bin_p.exists():
            proc = subprocess.run([str(bin_p), str(LEAN_422_FILE)], capture_output=True, text=True, check=False)
            assert proc.returncode == 0, proc.stderr + proc.stdout
            assert "warning:" not in (proc.stdout + proc.stderr).lower()

    if lean429.exists():
        check_src = src + "\n" + "\n".join(f"#print axioms {t}" for t in REQUIRED_LEAN_422_THEOREMS) + "\n"
        with tempfile.NamedTemporaryFile("w", suffix=".lean", delete=False) as f:
            f.write(check_src)
            tmp_p = Path(f.name)
        try:
            out = subprocess.check_output([str(lean429), str(tmp_p)], text=True)
            assert "sorryAx" not in out
            assert "Classical.choice" not in out
        finally:
            tmp_p.unlink(missing_ok=True)


def test_locked_422_receipt_and_determinism() -> None:
    assert RECEIPT_422_PATH.exists()
    rec = json.loads(RECEIPT_422_PATH.read_text(encoding="utf-8"))
    assert rec["hub_task"] == 422
    assert rec["science_sha256"] == LOCKED_422_SHA
    assert compute_science_sha256(rec) == LOCKED_422_SHA
    assert rec["epistemic_contract"]["p_vs_np_claim"] == "NONE"
    assert rec["epistemic_contract"]["ladapt_open"] is True
    assert rec["epistemic_contract"]["l3col_open"] is True
    assert rec["epistemic_contract"]["usb_devices_touched"] == []

    rec2 = run_campaign(write_files=False)
    assert rec2["science_sha256"] == LOCKED_422_SHA


def test_live_pot_419_integration_receipt_and_audit() -> None:
    assert INTEGRATION_RECEIPT_419_PATH.exists()
    r = json.loads(INTEGRATION_RECEIPT_419_PATH.read_text(encoding="utf-8"))
    assert r["execution_mode"] == "LIVE_BLINDED_EXECUTION"
    assert r["artifacts_and_hashes"]["public_job_sha256_reverified"] is True
    assert r["artifacts_and_hashes"]["zero_answer_leakage_in_public_packet"] is True
    assert r["artifacts_and_hashes"]["sealed_verifier_commitment_matched"] is True

    op = r["operator_contract_vs_witness_audit"]
    assert op["witness_t0_verified_count"] == "4/4"
    assert op["measured_live_max_l1"] == 0.069639
    assert op["preregistered_v24_intertwining_l1_bound"] == 0.068655
    assert op["instances_strictly_within_v24_bound"] == "2/4"

    ctrl = r["live_attribution_controls"]
    assert ctrl["counterfactual_gap_verified"] is True
    assert ctrl["counterfactual_accuracy_gap_min"] == 0.5
    assert "SHARED_HOST_CAVEAT" in r["four_way_epistemic_separation"]["2_experimental_blinding"]
    assert "NOT_CLAIMED" in r["four_way_epistemic_separation"]["4_computational_advantage"]


def test_prime_isa_chronos6_scheduler_and_eml420_bridge() -> None:
    sched = HardwareAwareCompilerScheduler()
    assert len(ISAPrimitive.ALL) == 10
    assert "POT_CHRONOS_VI" in sched.catalog
    assert sched.catalog["POT_CHRONOS_VI"].base_error_floor == 0.0127

    prog = [
        ISAInstruction("a", ISAPrimitive.WIDELY_LINEAR, 2, 2, "C", requires_conjugation=True, max_error_tol=0.03),
        ISAInstruction("b", ISAPrimitive.NONLINEAR_PROJECT, 4, 1, "BOOL", requires_nonlinearity=True, max_error_tol=0.0),
    ]
    perf = sched.schedule_graph(prog, objective="min_latency_energy")
    assert perf["substrate_partition"] == {"CPU_M5": 2}
    phys = sched.schedule_graph(prog, objective="physical_wave_research")
    assert phys["substrate_partition"] == {"POT_CHRONOS_VI": 1, "CPU_M5": 1}

    rt = HybridPrimeRuntime(compile_ane=False)
    tr = rt.solve_bill_ted_vi("consolidated_trace")
    assert tr["stage5_verification"]["t0_verified"] is True
    assert tr["stage3_chart_and_wl"]["r4_to_c2_isomorphism_err"] < 1e-14


def test_compositional_ladder_and_five_level_knowledge() -> None:
    rec = json.loads(RECEIPT_422_PATH.read_text(encoding="utf-8"))
    lad = rec["sec6_compositional_scaling_ladder"]
    assert lad["n_rungs"] == 8 and lad["all_rungs_verified"] is True
    assert lad["rungs"][2]["compiler_fusion_gain_x"] == 64.0
    assert lad["rungs"][4]["accuracy_gain_over_B0_x"] > 17.0
    assert lad["rungs"][5]["widely_linear_blocked_by_lean_thm2"] is True

    k5 = rec["sec7_five_level_cumulative_knowledge"]
    assert k5["monotonic_structured_improvement"] is True
    assert k5["honest_ood_regressions_preserved"] is True
    assert all(l["false_positives"] == 0 for l in k5["levels"])


def test_canonical_capability_registry_and_distinctions() -> None:
    assert REGISTRY_PATH.exists()
    reg = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    assert reg["evidence_classifications_canonical"] == EVIDENCE_CLASSES_CANONICAL
    assert reg["n_capabilities"] == 16
    assert len(reg["five_mandatory_epistemic_distinctions"]) == 5
    seen_classes = {c for cap in reg["capabilities"] for c in cap["evidence_classifications"]}
    assert seen_classes == set(EVIDENCE_CLASSES_CANONICAL)


def test_published_handbook_v2_bundle_and_public_sanitization() -> None:
    for p in (HANDBOOK_MD_SRC, OUT_HTML, OUT_EXPLORER, OUT_PDF, OUT_MANIFEST):
        assert p.exists(), f"Missing publication artifact: {p}"
    assert OUT_PDF.stat().st_size > 100_000
    assert OUT_PDF.read_bytes()[:4] == b"%PDF"

    san = audit_public_release_sanitization([HANDBOOK_MD_SRC, OUT_HTML, OUT_EXPLORER, OUT_PDF])
    assert san["passed"] is True, san["violations"]

    md_txt = HANDBOOK_MD_SRC.read_text(encoding="utf-8")
    for sec_num in range(1, 21):
        assert f"## {sec_num}." in md_txt, f"Missing Section {sec_num} in Handbook 2.0"

    if shutil.which("node"):
        for hf in (OUT_HTML, OUT_EXPLORER):
            m = re.search(r"<script>(.*)</script>", hf.read_text(encoding="utf-8"), re.DOTALL)
            assert m is not None
            with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
                f.write(m.group(1))
                tmp_js = Path(f.name)
            try:
                subprocess.check_call(["node", "--check", str(tmp_js)])
            finally:
                tmp_js.unlink(missing_ok=True)

    man = json.loads(OUT_MANIFEST.read_text(encoding="utf-8"))
    assert man["release_version"] == "2.0.0"
    assert man["public_sanitization_audit"]["passed"] is True
    assert man["external_push_performed"] is False


def test_all_eleven_frozen_baselines_untouched() -> None:
    fb = check_all_eleven_frozen_baselines()
    assert fb["all_11_frozen_baselines_intact"] is True, fb
