"""Strict -W error tests for PRIME Company Brain Hub Teammate (Phase 1, #471)."""

from __future__ import annotations

from pathlib import Path

from holo.prime_backbone.brain_teammate import (
    PrimeBrainTeammate,
    ZeroDriftSphericalManifold,
    cauchy_schwarz_amplitude_defect,
    lean_has_real_sorry,
)


def test_lean_sorry_detector_ignores_comments_and_catches_real_sorry() -> None:
    clean_doc = """
    /-! Module header: 0 sorry, zero Classical.choice, proved cleanly. -/
    -- Also zero sorry in line comments
    theorem ok : 1 + 1 = 2 := rfl
    """
    assert lean_has_real_sorry(clean_doc) is False

    bad_proof = """
    /-! 0 sorry claimed in header -/
    theorem broken : 1 + 1 = 3 := by
      sorry
    """
    assert lean_has_real_sorry(bad_proof) is True


def test_zero_drift_spherical_settling_and_d_cs_invariant() -> None:
    m = ZeroDriftSphericalManifold(dim=64)
    m.fit_anchors([
        ("a1", "eisenstein ring omega closure"),
        ("a2", "rodin mod 9 unit wheel"),
        ("a3", "hopf bifurcation bird novelty observer"),
        ("a4", "schur self energy elimination contour"),
    ])
    g0 = m.anchor_gram(limit=4)
    assert float(abs(g0[0, 0] - 1.0)) < 1e-12
    assert cauchy_schwarz_amplitude_defect([1.0, 1.0, 1.0, 1.0]) == 0.0
    assert cauchy_schwarz_amplitude_defect([1.0, 4.0, 1.0, 1.0]) > 0.3

    vec, ms = m.settle_new_node("b1", "bridge schur hopf bird", neighbor_ids=["a3", "a4"])
    assert abs(float((vec @ vec) - 1.0)) < 1e-12
    assert ms < 50.0
    g1 = m.anchor_gram(limit=4)
    assert float(abs(g1 - g0).max()) == 0.0


def test_live_prime_brain_sync_ask_audit_and_settling(tmp_path: Path) -> None:
    db_file = tmp_path / "prime_brain_test.db"
    brain = PrimeBrainTeammate(db_path=db_file, dim=128)
    stats = brain.sync()

    assert stats["total_nodes"] >= 2000
    assert stats["counts"]["tasks"] >= 450
    assert stats["counts"]["lean_theorems"] >= 1500
    assert stats["counts"]["lean_sorry_files"] <= 5  # Comment-aware audit catches only real sorry!
    assert stats["counts"]["receipts"] >= 20

    # Hybrid BM25 + Spherical Manifold recall must find our #464 Eisenstein/Rodin/sat3 proofs at the top!
    hits = brain.ask("Rodin 3-6-9 Eisenstein omega ternary sat3", top_k=6)
    hit_ids = [h["node_id"] for h in hits]
    assert any("eisenstein" in hid.lower() or "ternary" in hid.lower() or hid == "task:464" for hid in hit_ids), hit_ids
    assert all(h["epistemic_status"] != "" for h in hits)

    # Zero-drift settling benchmark
    bench = brain.benchmark_zero_drift_settling(n_new=12)
    assert bench["zero_drift_exact"] is True
    assert bench["sub_millisecond_achieved"] is True
    assert bench["d_cs_after"] < 1e-12
    assert bench["svd_shatters_frozen_key"] is True

    # BIRD novelty gate: direct @prime-brain always wakes; exact duplicate of an anchor stays quiet
    mention_gate = brain.bird_novelty_gate("@prime-brain what did we prove in #464?")
    assert mention_gate["should_speak"] is True and mention_gate["direct_mention"] is True
    sample_node = brain.nodes["task:464"]
    routine_gate = brain.bird_novelty_gate(
        f"{sample_node.title} {sample_node.title} {sample_node.summary} {sample_node.lane} {sample_node.kind}",
        novelty_threshold=0.42,
    )
    assert routine_gate["should_speak"] is False

    # Backlog pre-audit runs cleanly and preserves INS-48 external sign-off note
    backlog = brain.audit_review_backlog(limit=5)
    assert backlog["audited_recent_count"] >= 1
    assert "INS-48" in backlog["note"]
