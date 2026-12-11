"""PRIME #431 Lab Runner: Dual-Run Bit-Identical Receipt Generator for SEMIOSIS-0 + THESEUS-0."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path
from typing import Any, Dict

from holo.bill_and_ted.logos_dna_engine import (
    REPO_ROOT,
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
    run_zero_param_delta_dna_0,
)

RECEIPT_PATH = (
    REPO_ROOT / "holo" / "runs" / "bill_and_ted" / "logos_dna_semiosis_theseus_0_receipt.json"
)
INVARIANT_RECEIPT_PATH = (
    REPO_ROOT / "holo" / "runs" / "bill_and_ted" / "invariant_dna_0_434_receipt.json"
)
DEPTH_RECEIPT_PATH = (
    REPO_ROOT / "holo" / "runs" / "bill_and_ted" / "depth_law_0_436_receipt.json"
)
PORT_RECEIPT_PATH = (
    REPO_ROOT / "holo" / "runs" / "bill_and_ted" / "port_hamiltonian_dna_0_439_receipt.json"
)
HANKEL_RECEIPT_PATH = (
    REPO_ROOT / "holo" / "runs" / "bill_and_ted" / "hankel_atlas_0_440_receipt.json"
)
MOLECULE_RECEIPT_PATH = (
    REPO_ROOT / "holo" / "runs" / "bill_and_ted" / "molecule_dna_0_443_receipt.json"
)
META_TYPE_RECEIPT_PATH = (
    REPO_ROOT / "holo" / "runs" / "bill_and_ted" / "meta_type_dna_0_444_receipt.json"
)
COMPOSED_RECEIPT_PATH = (
    REPO_ROOT / "holo" / "runs" / "bill_and_ted" / "composed_dna_0_446_receipt.json"
)
ZERO_PARAM_RECEIPT_PATH = (
    REPO_ROOT / "holo" / "runs" / "bill_and_ted" / "zero_param_delta_dna_0_450_receipt.json"
)
INFERENTIAL_RECEIPT_PATH = (
    REPO_ROOT / "holo" / "runs" / "bill_and_ted" / "inferential_partial_crossing_0_460_receipt.json"
)
REGENERATION_RECEIPT_PATH = (
    REPO_ROOT / "holo" / "runs" / "bill_and_ted" / "regeneration_calculus_observer_0_464_receipt.json"
)
SCHUR_BRAIN_RECEIPT_PATH = (
    REPO_ROOT / "holo" / "runs" / "bill_and_ted" / "schur_farkas_brain_0_471_receipt.json"
)
LEAN_PATH = REPO_ROOT / "holo" / "bill_and_ted" / "lean" / "LogosDnaSemiosisTheseus.lean"


def _check_lean_module() -> Dict[str, Any]:
    lean_bin = Path.home() / ".elan/toolchains/leanprover--lean4---v4.31.0/bin/lean"
    if not lean_bin.exists():
        return {"verified": False, "reason": "lean_v4.31.0_not_found"}
    proc = subprocess.run(
        [str(lean_bin), str(LEAN_PATH)],
        capture_output=True,
        text=True,
        check=False,
    )
    axioms = [ln.strip() for ln in proc.stdout.splitlines() if "axioms" in ln]
    has_classical = any("Classical.choice" in ln for ln in axioms)
    has_sorry = any("sorryAx" in ln for ln in axioms)
    return {
        "lean_file": str(LEAN_PATH.relative_to(REPO_ROOT)),
        "returncode": proc.returncode,
        "theorem_count_checked": len(axioms),
        "zero_sorry": not has_sorry,
        "zero_classical_choice": not has_classical,
        "zero_stderr_warnings": (proc.stderr.strip() == ""),
        "verified": (proc.returncode == 0 and not has_sorry and not has_classical),
    }


def run_and_save_invariant_dna_0() -> Dict[str, Any]:
    r1 = run_invariant_dna_0()
    r2 = run_invariant_dna_0()
    if r1["science_sha256"] != r2["science_sha256"]:
        raise RuntimeError(
            f"Non-deterministic INVARIANT-DNA-0 sha256: {r1['science_sha256']} != {r2['science_sha256']}"
        )
    r1["dual_run_bit_identical"] = True
    r1["lean_audit"] = _check_lean_module()
    INVARIANT_RECEIPT_PATH.parent.mkdir(parents=True, exist_ok=True)
    INVARIANT_RECEIPT_PATH.write_text(
        json.dumps(r1, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return r1


def run_and_save_depth_law_0() -> Dict[str, Any]:
    r1 = run_depth_law_0()
    r2 = run_depth_law_0()
    if r1["science_sha256"] != r2["science_sha256"]:
        raise RuntimeError(
            f"Non-deterministic DEPTH-LAW-0 sha256: {r1['science_sha256']} != {r2['science_sha256']}"
        )
    r1["dual_run_bit_identical"] = True
    r1["lean_audit"] = _check_lean_module()
    DEPTH_RECEIPT_PATH.parent.mkdir(parents=True, exist_ok=True)
    DEPTH_RECEIPT_PATH.write_text(
        json.dumps(r1, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return r1


def run_and_save_port_hamiltonian_dna_0() -> Dict[str, Any]:
    r1 = run_port_hamiltonian_dna_0()
    r2 = run_port_hamiltonian_dna_0()
    if r1["science_sha256"] != r2["science_sha256"]:
        raise RuntimeError(
            f"Non-deterministic PORT-HAMILTONIAN-DNA-0 sha256: {r1['science_sha256']} != {r2['science_sha256']}"
        )
    r1["dual_run_bit_identical"] = True
    r1["lean_audit"] = _check_lean_module()
    PORT_RECEIPT_PATH.parent.mkdir(parents=True, exist_ok=True)
    PORT_RECEIPT_PATH.write_text(
        json.dumps(r1, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return r1


def run_and_save_hankel_atlas_0() -> Dict[str, Any]:
    r1 = run_hankel_atlas_0()
    r2 = run_hankel_atlas_0()
    if r1["science_sha256"] != r2["science_sha256"]:
        raise RuntimeError(
            f"Non-deterministic HANKEL-ATLAS-0 sha256: {r1['science_sha256']} != {r2['science_sha256']}"
        )
    r1["dual_run_bit_identical"] = True
    r1["lean_audit"] = _check_lean_module()
    HANKEL_RECEIPT_PATH.parent.mkdir(parents=True, exist_ok=True)
    HANKEL_RECEIPT_PATH.write_text(
        json.dumps(r1, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return r1


def run_and_save_molecule_dna_0() -> Dict[str, Any]:
    r1 = run_molecule_dna_0()
    r2 = run_molecule_dna_0()
    if r1["science_sha256"] != r2["science_sha256"]:
        raise RuntimeError(
            f"Non-deterministic MOLECULE-DNA-0 sha256: {r1['science_sha256']} != {r2['science_sha256']}"
        )
    r1["dual_run_bit_identical"] = True
    r1["lean_audit"] = _check_lean_module()
    MOLECULE_RECEIPT_PATH.parent.mkdir(parents=True, exist_ok=True)
    MOLECULE_RECEIPT_PATH.write_text(
        json.dumps(r1, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return r1


def run_and_save_meta_type_dna_0() -> Dict[str, Any]:
    r1 = run_meta_type_dna_0()
    r2 = run_meta_type_dna_0()
    if r1["science_sha256"] != r2["science_sha256"]:
        raise RuntimeError(
            f"Non-deterministic META-TYPE-DNA-0 sha256: {r1['science_sha256']} != {r2['science_sha256']}"
        )
    r1["dual_run_bit_identical"] = True
    r1["lean_audit"] = _check_lean_module()
    META_TYPE_RECEIPT_PATH.parent.mkdir(parents=True, exist_ok=True)
    META_TYPE_RECEIPT_PATH.write_text(
        json.dumps(r1, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return r1


def run_and_save_composed_dna_0() -> Dict[str, Any]:
    r1 = run_composed_dna_0()
    r2 = run_composed_dna_0()
    if r1["science_sha256"] != r2["science_sha256"]:
        raise RuntimeError(
            f"Non-deterministic COMPOSED-DNA-0 sha256: {r1['science_sha256']} != {r2['science_sha256']}"
        )
    r1["dual_run_bit_identical"] = True
    r1["lean_audit"] = _check_lean_module()
    COMPOSED_RECEIPT_PATH.parent.mkdir(parents=True, exist_ok=True)
    COMPOSED_RECEIPT_PATH.write_text(
        json.dumps(r1, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return r1


def run_and_save_zero_param_delta_dna_0() -> Dict[str, Any]:
    r1 = run_zero_param_delta_dna_0()
    r2 = run_zero_param_delta_dna_0()
    if r1["science_sha256"] != r2["science_sha256"]:
        raise RuntimeError(
            f"Non-deterministic ZERO-PARAM-DELTA-DNA-0 sha256: {r1['science_sha256']} != {r2['science_sha256']}"
        )
    r1["dual_run_bit_identical"] = True
    r1["lean_audit"] = _check_lean_module()
    ZERO_PARAM_RECEIPT_PATH.parent.mkdir(parents=True, exist_ok=True)
    ZERO_PARAM_RECEIPT_PATH.write_text(
        json.dumps(r1, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return r1


def run_and_save_inferential_partial_crossing_0() -> Dict[str, Any]:
    r1 = run_inferential_partial_crossing_0()
    r2 = run_inferential_partial_crossing_0()
    if r1["science_sha256"] != r2["science_sha256"]:
        raise RuntimeError(
            f"Non-deterministic INFERENTIAL-PARTIAL-CROSSING-0 sha256: {r1['science_sha256']} != {r2['science_sha256']}"
        )
    r1["dual_run_bit_identical"] = True
    r1["lean_audit"] = _check_lean_module()
    INFERENTIAL_RECEIPT_PATH.parent.mkdir(parents=True, exist_ok=True)
    INFERENTIAL_RECEIPT_PATH.write_text(
        json.dumps(r1, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return r1


def run_and_save_regeneration_calculus_observer_0() -> Dict[str, Any]:
    r1 = run_regeneration_calculus_observer_0()
    r2 = run_regeneration_calculus_observer_0()
    if r1["science_sha256"] != r2["science_sha256"]:
        raise RuntimeError(
            f"Non-deterministic CRBC-HOPF-DIFFO-0 sha256: {r1['science_sha256']} != {r2['science_sha256']}"
        )
    r1["dual_run_bit_identical"] = True
    r1["lean_audit"] = _check_lean_module()
    REGENERATION_RECEIPT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REGENERATION_RECEIPT_PATH.write_text(
        json.dumps(r1, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return r1


def run_and_save_schur_farkas_brain_0() -> Dict[str, Any]:
    r1 = run_schur_farkas_brain_0()
    r2 = run_schur_farkas_brain_0()
    if r1["science_sha256"] != r2["science_sha256"]:
        raise RuntimeError(
            f"Non-deterministic SCHUR-FARKAS-BRAIN-0 sha256: {r1['science_sha256']} != {r2['science_sha256']}"
        )
    r1["dual_run_bit_identical"] = True
    r1["lean_audit"] = _check_lean_module()
    SCHUR_BRAIN_RECEIPT_PATH.parent.mkdir(parents=True, exist_ok=True)
    SCHUR_BRAIN_RECEIPT_PATH.write_text(
        json.dumps(r1, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return r1


def main() -> int:
    import sys

    if "--schur-brain" in sys.argv:
        out = run_and_save_schur_farkas_brain_0()
        print(json.dumps(out, indent=2, sort_keys=True))
        return 0
    if "--regeneration" in sys.argv:
        out = run_and_save_regeneration_calculus_observer_0()
        print(json.dumps(out, indent=2, sort_keys=True))
        return 0
    if "--inferential" in sys.argv:
        out = run_and_save_inferential_partial_crossing_0()
        print(json.dumps(out, indent=2, sort_keys=True))
        return 0
    if "--zeroparam" in sys.argv:
        out = run_and_save_zero_param_delta_dna_0()
        print(json.dumps(out, indent=2, sort_keys=True))
        return 0
    if "--composed" in sys.argv:
        out = run_and_save_composed_dna_0()
        print(json.dumps(out, indent=2, sort_keys=True))
        return 0
    if "--meta" in sys.argv:
        out = run_and_save_meta_type_dna_0()
        print(json.dumps(out, indent=2, sort_keys=True))
        return 0
    if "--molecule" in sys.argv:
        out = run_and_save_molecule_dna_0()
        print(json.dumps(out, indent=2, sort_keys=True))
        return 0
    if "--hankel" in sys.argv:
        out = run_and_save_hankel_atlas_0()
        print(json.dumps(out, indent=2, sort_keys=True))
        return 0
    if "--port" in sys.argv:
        out = run_and_save_port_hamiltonian_dna_0()
        print(json.dumps(out, indent=2, sort_keys=True))
        return 0
    if "--depth" in sys.argv:
        out = run_and_save_depth_law_0()
        print(json.dumps(out, indent=2, sort_keys=True))
        return 0
    if "--invariant" in sys.argv:
        out = run_and_save_invariant_dna_0()
        print(json.dumps(out, indent=2, sort_keys=True))
        return 0
    run1 = run_logos_dna_suite()
    run2 = run_logos_dna_suite()
    bit_identical = run1["science_sha256"] == run2["science_sha256"]
    if not bit_identical:
        raise RuntimeError(
            f"Non-deterministic science_sha256: {run1['science_sha256']} != {run2['science_sha256']}"
        )
    run1["dual_run_bit_identical"] = True
    run1["lean_audit"] = _check_lean_module()
    RECEIPT_PATH.parent.mkdir(parents=True, exist_ok=True)
    RECEIPT_PATH.write_text(json.dumps(run1, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(run1, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
