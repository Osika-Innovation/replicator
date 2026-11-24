#!/usr/bin/env python3
"""Tests of holo/procedural_worlds.py (hub tasks #74, #92), the NumPy side of holo/inner_eye.py (#75) and the #92 additions
to holo/inner_eye_surgeon.py (Cadence pin and checks, early-reject gate, U0PS codec).

    python3 holo/tests/test_inner_eye.py        (or pytest)

Nothing here needs MLX or the operator files; the one MLX test is skipped where MLX is not installed.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from holo import holo_equation as he  # noqa: E402
from holo import inner_eye as ie  # noqa: E402
from holo import procedural_worlds as pw  # noqa: E402


def test_programs_are_deterministic_and_round_trip():
    for fam in pw.FAMILIES:
        p = pw.generate(fam, 7)
        assert p == pw.generate(fam, 7) and p != pw.generate(fam, 8)
        ast = pw.disassemble(p)
        assert ast["family"] == fam and pw.assemble(fam, ast["palette"], ast["body"]) == p
        assert len(p) <= 300
        g = pw.voxelize(p)
        assert g.shape == (12, 12, 12) and np.array_equal(g, pw.voxelize(p)) and g.max() <= len(ast["palette"])


def test_family_split_is_strict():
    assert not set(pw.SEEN_FAMILIES) & set(pw.HELD_OUT_FAMILIES) and set(pw.FAMILIES) == set(pw.SEEN_FAMILIES) | set(pw.HELD_OUT_FAMILIES)
    motif = {"FLEXURE", "PHASE_SHIM", "DOVETAIL", "ICOSA"}
    for fam in pw.SEEN_FAMILIES:
        for seed in range(40):
            assert not motif & {ins[0] for ins in pw.disassemble(pw.generate(fam, seed))["body"]}, fam
    for fam in pw.HELD_OUT_FAMILIES:
        assert motif & {ins[0] for ins in pw.disassemble(pw.generate(fam, 0))["body"]}, fam


def test_interpreter_rejects_bad_programs_without_crashing():
    good = pw.generate("box_csg", 1)
    assert pw.is_valid(good)
    for bad in (b"", b"PW", good[:-1], good + b"\x00", b"XX" + good[2:], good[:2] + b"\x09" + good[3:],
                pw.MAGIC + bytes([pw.VERSION, 0, 1, 13, 0x10, 0xFF]),            # UNION on an empty stack
                pw.MAGIC + bytes([pw.VERSION, 0, 1, 13, 0x01, 0, 0, 0, 20, 0x01, 0, 0, 0, 20, 0xFF]),   # two solids left
                pw.MAGIC + bytes([pw.VERSION, 0, 1, 0, 0x01, 0, 0, 0, 20, 0xFF]),  # palette byte 0 is no material
                pw.MAGIC + bytes([pw.VERSION, 0, 1, 13, 0x30, 5, 0x01, 0, 0, 0, 20, 0xFF])):  # MAT outside the palette
        assert not pw.is_valid(bad), bad
    rng = np.random.default_rng(0)
    for _ in range(300):
        m = bytearray(good); m[int(rng.integers(len(m)))] = int(rng.integers(256))
        if pw.is_valid(bytes(m)):
            pw.voxelize(bytes(m))                                               # whatever compiles also voxelises


def test_csg_and_symmetry_semantics():
    sph = [("SPHERE", 0, 0, 0, 30)]
    full = pw.voxelize(pw.assemble("box_csg", [13], sph)) > 0
    assert abs(full.sum() - 4 / 3 * np.pi * 27) < 12                            # 3 mm sphere, 1 mm voxels
    holed = pw.voxelize(pw.assemble("box_csg", [13], sph + [("CYL", 0, 0, 0, 12, 60, 2), ("DIFF",)])) > 0
    assert holed.sum() < full.sum() and not holed[6, 6, :].any() and not (holed & ~full).any()
    both = pw.voxelize(pw.assemble("box_csg", [13, 29], [("SPHERE", -20, 0, 0, 20), ("MAT", 1), ("SPHERE", 20, 0, 0, 20), ("UNION",)]))
    assert set(np.unique(both)) == {0, 1, 2} and both[4, 6, 6] == 1 and both[8, 6, 6] == 2
    mir = pw.voxelize(pw.assemble("mirror_csg", [13], [("SPHERE", 25, 15, 10, 14), ("MIRROR", 7)])) > 0
    core = mir[1:, 1:, 1:]
    assert np.array_equal(core, core[::-1]) and np.array_equal(core, core[:, ::-1]) and np.array_equal(core, core[:, :, ::-1])
    pol = pw.voxelize(pw.assemble("peg_array", [13], [("SPHERE", 35, 0, 0, 12), ("POLAR", 4)])) > 0
    assert np.array_equal(pol[1:, 1:, 1:], np.rot90(pol[1:, 1:, 1:], axes=(0, 1))) and pol.sum() > 0
    assert pw.ICOSA_ROT.shape == (60, 3, 3) and np.allclose(np.linalg.det(pw.ICOSA_ROT), 1.0)
    ico = pw.voxelize(pw.generate("icosahedral_sym", 0), 24, 0.5e-3) > 0
    assert ico.sum() > 0 and np.array_equal(ico[1:, 1:, 1:], ico[1:, 1:, 1:][::-1, ::-1])       # the 2-fold axis along z


def test_motifs_have_their_function_shape():
    gear = pw.voxelize(pw.assemble("spur_gear", [26], [("SPUR_GEAR", 8, 40, 14, 15, 12)]), 48, 0.25e-3) > 0
    ring = gear[:, :, 24]
    th = np.linspace(0, 2 * np.pi, 720, endpoint=False)
    r = 4.4e-3 / 0.25e-3
    on = ring[(24 + r * np.cos(th)).round().astype(int), (24 + r * np.sin(th)).round().astype(int)]
    assert int((np.diff(np.r_[on, on[0]].astype(int)) == 1).sum()) == 8      # 8 teeth cross the addendum circle
    assert not ring[24, 24]                                                   # bore
    dov = pw.voxelize(pw.assemble("dovetail_interlock", [13, 201], [("DOVETAIL", 40, 25, 10, 20, 0)]), 48, 0.25e-3)
    assert set(np.unique(dov)) == {0, 1, 2}
    tail = dov[:, :, 24] == 1
    widths = [int(tail[:, 24 + j].sum()) for j in (2, 9)]                    # near the root and near the tip of the tail
    assert widths[1] > widths[0] > 0                                         # wider at the tip: it cannot pull out
    shim = pw.voxelize(pw.assemble("acoustic_phase_shim", [14], [("PHASE_SHIM", 55, 20, 6, 12, 4)]), 48, 0.25e-3) > 0
    heights = shim[24:, 24, :].sum(1)
    assert len(set(heights[heights > 0].tolist())) == 2                      # two levels: base and half-wave step
    flex = pw.voxelize(pw.assemble("compliant_flexure", [22], [("FLEXURE", 40, 10, 12, 20, 3)]), 48, 0.25e-3) > 0
    mid = flex[24, :, 24]
    assert int((np.diff(mid.astype(int)) == 1).sum()) == 3                   # three separate beams at mid span


def test_goal_vector_and_emit():
    g = (pw.voxelize(pw.generate("torus_ring", 3)) > 0).astype(np.float64)
    v = pw.goal_vector(g)
    assert v.shape == (11,) and abs(v[0] - g.mean()) < 1e-12 and np.all(v[4:8] <= 1.0 + 1e-9)
    assert np.allclose(pw.goal_vector(np.stack([g, g])), np.stack([v, v]))
    cube = np.zeros((12, 12, 12)); cube[4:9, 4:9, 4:9] = 1                    # centred on the origin voxel 6
    c = pw.goal_vector(cube)
    assert np.allclose(c[4:8], 1.0) and abs(c[8] - 1 / 3) < 1e-6 and abs(c[1] - 5 / 12) < 1e-12
    em = pw.emit(pw.generate("dovetail_interlock", 2))
    assert em["holo_eq"]["format"] == "holo-eq/0.3-mm" and len(em["holo_eq"]["sites"]) == em["properties"]["voxels"]
    assert len(em["holo_eq"]["species_palette"]) == 2 and em["properties"]["mass_mg"] > 0
    assert he.parse_hleq_blob(em["hleq"], 64)["status"] == "HLEQ_OK" and abs(em["site_bias"].max() - 0.8) < 1e-12


# ---------------------------------------------------------------- inner eye, NumPy side
def _toy_chamber(seed: int = 0, rows: int = 60):
    rng = np.random.default_rng(seed)
    Sr = rng.normal(size=(rows, ie.V)) * np.linspace(1.0, 0.05, rows)[:, None]
    return Sr, np.full(rows, 0.05)


def test_boundary_adapter_is_43kb_and_estimates_mode_coordinates():
    Sr, sigma = _toy_chamber(rows=672)
    ad = ie.boundary_adapter(Sr, sigma)
    assert ad["q"].shape == (64, 672) and ad["q"].dtype == np.int8 and ad["bytes"] == 43264
    assert np.allclose(ad["V"].T @ ad["V"], np.eye(64), atol=1e-8)
    occ = (pw.voxelize(pw.generate("spur_gear", 0)) > 0).astype(np.float64).reshape(1, -1)
    z = (occ @ Sr.T) @ ad["A_float"].T
    assert np.allclose(z, (occ @ ad["V"]) * ad["shrink"], atol=1e-8)          # noise-free: shrunk coordinates on the modes
    assert np.linalg.norm(ad["A"] - ad["A_float"]) / np.linalg.norm(ad["A_float"]) < 0.03
    assert np.all(ad["visibility"] >= 0) and ad["visibility"].max() <= 1.0 + 1e-9
    dead = sigma.copy(); dead[:10] = 0.0                                      # rows without signal or noise are ignored
    assert not ie.boundary_adapter(Sr, dead)["A"][:, :10].any()


def test_listen_baselines_recover_what_the_chamber_sees():
    Sr, sigma = _toy_chamber(rows=400)
    base = ie.ListenBaselines(Sr, sigma)
    occ = np.stack([(pw.voxelize(pw.generate(f, 1)) > 0).ravel() for f in ("box_csg", "torus_ring")]).astype(np.float64)
    x = ie.measure(occ, Sr, sigma, np.random.default_rng(1))
    seen = occ @ base.Vt.T @ base.Vt                                          # the part of the object inside the row space
    assert ie.cosine(base.ridge(x), seen).min() > 0.95
    assert ie.cosine(base.svd_rank(x, 100), occ).min() > ie.cosine(base.svd_rank(x, 5), occ).min()
    pg = base.projected_gradient(x, 80)
    assert pg.min() >= 0 and pg.max() <= 1 and ie.cosine(pg, occ).min() > ie.cosine(np.clip(base.ridge(x), 0, 1), occ).min() - 0.05


def test_metrics_and_render_baselines():
    a = np.zeros((2, ie.V)); a[0, :10] = 1; a[1, :4] = 1
    b = np.zeros((2, ie.V)); b[0, 5:15] = 1; b[1, :4] = 1
    assert np.allclose(ie.iou(a, b), [5 / 15, 1.0])
    lone = np.zeros((1, 12, 12, 12)); lone[0, 3, 3, 3] = 1; lone[0, 8, 8, 8] = 1
    cube = np.zeros((1, 12, 12, 12)); cube[0, 4:8, 4:8, 4:8] = 1
    assert ie.isolated_fraction(lone)[0] == 1.0 and ie.isolated_fraction(cube)[0] == 0.0
    d = pw.dataset(("box_csg", "torus_ring", "sphere_cluster"), 40)
    occ = (d["grids"] > 0).astype(np.float64).reshape(len(d["grids"]), -1)
    goals = pw.goal_vector(occ.reshape(-1, 12, 12, 12))
    rb = ie.RenderBaselines(occ, goals)
    assert np.array_equal(rb.nearest(goals[:5]), occ[:5]) and np.allclose(ie.goal_error(occ[:5], goals[:5]), 0.0)
    assert rb.ridge(goals[:3]).shape == (3, ie.V) and rb.svd_rank(goals[:3], 8).shape == (3, ie.V)
    m = ie.block_mask(4, np.random.default_rng(0))
    assert m.shape == (4, 12, 12, 12) and np.all((1 - m.reshape(4, -1).mean(1)) >= 0.3)
    aug = ie.augment(cube.astype(np.float32).repeat(3, 0), np.random.default_rng(0))
    assert aug.shape == (3, 12, 12, 12) and np.all(aug.sum(axis=(1, 2, 3)) <= cube.sum())


def test_model_settles_and_respects_clamps_mlx():
    try:
        import mlx.core as mx
    except ImportError:
        print("     (MLX not installed: skipped)")
        return
    model = ie.build_model(channels=8)
    Sr, sigma = _toy_chamber(rows=200)
    ch = [{"Sr": Sr, "sigma": sigma, "adapter": ie.boundary_adapter(Sr, sigma)}]
    occ = np.stack([(pw.voxelize(pw.generate("box_csg", s)) > 0) for s in range(3)]).astype(np.float32)
    rng = np.random.default_rng(0)
    for task in ("listen", "denoise", "render"):
        b = ie.make_batch(occ, rng, ch, task)
        v, logit = ie.run_model(model, b, ch, steps=4)
        v = np.array(v)
        assert v.shape == (3, 12, 12, 12) and np.all(np.isfinite(v)) and v.min() >= 0 and v.max() <= 1
        if task == "denoise":
            assert np.allclose(v[b["mask"] > 0.5], b["clamp"][b["mask"] > 0.5])      # shown voxels stay as shown
    g = pw.goal_vector(mx.array(occ), mx)
    assert np.allclose(np.array(g), pw.goal_vector(occ.astype(np.float64)), atol=1e-5)


def test_retrieval_hints_and_pair_augmentation():
    """IE-2: neighbours by goal exclude the object itself (and, on request, its family); pairs are turned together."""
    d = pw.dataset(("box_csg", "torus_ring", "sphere_cluster"), 30)
    occ = (d["grids"] > 0).astype(np.float32)
    goals = pw.goal_vector(occ.astype(np.float64))
    nb = ie.goal_neighbours(goals, d["family"])
    fam = np.array(d["family"])
    assert np.all(nb["any"] != np.arange(len(occ))) and np.all(fam[nb["other_family"]] != fam)
    sd = goals.std(0) + 1e-6
    dist = lambda i, j: float((((goals[i] - goals[j]) / sd) ** 2).sum())
    assert all(dist(i, nb["any"][i]) <= dist(i, nb["other_family"][i]) + 1e-12 for i in range(len(occ)))
    a, b = ie.augment_pair(occ[:6], occ[:6], np.random.default_rng(3))
    assert np.array_equal(a, b)                                             # the same turn and flips for both members of a pair


def test_refine_inputs_and_old_weights_mlx():
    try:
        import mlx.core as mx
        from mlx.utils import tree_flatten
    except ImportError:
        print("     (MLX not installed: skipped)")
        return
    import tempfile
    model = ie.build_model(channels=8)
    w = {k: np.array(v) for k, v in tree_flatten(model.parameters())}
    assert w["inp.weight"].shape[-1] == 11
    old = dict(w); old["inp.weight"] = np.delete(w["inp.weight"], 6, axis=-1)   # a file from before the hint channel
    path = Path(tempfile.mkdtemp()) / "old.npz"
    np.savez(path, **old)
    m2 = ie.build_model(channels=8)
    ie.load_weights(m2, path)
    w2 = {k: np.array(v) for k, v in tree_flatten(m2.parameters())}
    assert not w2["inp.weight"][..., 6].any() and np.array_equal(np.delete(w2["inp.weight"], 6, axis=-1), old["inp.weight"])
    Sr, sigma = _toy_chamber(rows=200)
    ch = [{"Sr": Sr, "sigma": sigma, "adapter": ie.boundary_adapter(Sr, sigma)}]
    occ = np.stack([(pw.voxelize(pw.generate("box_csg", s)) > 0) for s in range(2)]).astype(np.float32)
    b0 = ie.make_batch(occ, np.random.default_rng(0), ch, "render")
    b1 = ie.make_batch(occ, np.random.default_rng(0), ch, "render", hint=occ[::-1])
    assert not b0["hint"].any() and np.array_equal(b1["hint"], occ[::-1])
    v0, v1 = np.array(ie.run_model(m2, b0, ch, steps=3)[0]), np.array(ie.run_model(m2, b1, ch, steps=3)[0])
    assert not np.allclose(v0, v1)                                          # the hint reaches the settle even with a zero hint weight (it seeds v)
    goals = pw.goal_vector(occ.astype(np.float64))
    start = occ[::-1].reshape(2, -1)
    soft, _ = ie.gradient_refine(start, goals, steps=25)
    assert ie.goal_error((soft > 0.5) * 1.0, goals).mean() <= ie.goal_error(start, goals).mean() + 1e-9


# ---------------------------------------------------------------- task #92: functional verifiers, Prime naming, Cadence pin
def _toy_field(seed: int = 0) -> dict:
    """A synthetic 12-port field on the voxel grid plus the two foci: the focal verifier without the operator file."""
    rng = np.random.default_rng(seed)
    pts = pw.grid_points(12)
    src = rng.normal(size=(12, 3)) * 0.05 + np.array([0, 0, 0.12]) * rng.choice([-1, 1], size=(12, 1))
    k = 2 * np.pi * 160000.0 / 343.0
    d = pts[None] - src[:, None]
    r = np.linalg.norm(d, axis=2)
    H = np.exp(1j * k * r) / r
    G = np.stack([((1j * k - 1 / r) * H) * d[:, :, a] / r for a in range(3)])
    return {"points": pts, "H": H, "gradH": G, "frequency": 160000.0, "sound_speed": 343.0}


def test_functional_verifier_gradients_match_central_differences():
    op = pw.focal_operator(field=_toy_field())
    assert op["a"].shape == (2, 1728) and not op["a"][0, np.argmin(np.linalg.norm(pw.grid_points(12) - np.array(pw.FOCI_M[0]), axis=1))]
    v = pw.soft_voxelize(pw.disassemble(pw.generate("compliant_flexure", 3)))[None]
    F, J = pw.voxel_function(v, op, grad=True)
    assert F.shape == (1, 4) and J.shape == (1, 4, 1728) and np.all(np.isfinite(F))
    for k in range(4):
        for i in np.argsort(-np.abs(J[0, k]))[[0, 7, 30]]:
            e = np.zeros(1728); e[i] = 1e-4
            fd = (pw.voxel_function((v.ravel() + e).reshape(v.shape), op)[0, k] - pw.voxel_function((v.ravel() - e).reshape(v.shape), op)[0, k]) / 2e-4
            assert abs(fd - J[0, k, i]) <= 1e-4 * max(abs(fd), 1e-6), (k, i, fd, J[0, k, i])
    empty = pw.voxel_function(np.zeros((1, 12, 12, 12)), op)
    assert np.allclose(empty[0, :2], 0.0) and np.all(empty[0, 2:] == pw.STIFFNESS_FLOOR)      # nothing in the chamber: no gain, no load path


def test_voxel_stiffness_is_a_beam():
    beam = np.zeros((1, 12, 12, 12)); beam[0, 1:11, 4:8, 4:8] = 1                # 10 x 4 x 4 mm, clamped at one end
    L, b = 10e-3, 4e-3
    timo = 1.0 / (L ** 3 / (3 * b ** 4 / 12) + L / (5.0 / 6.0 / 2.6 * b * b))
    k = 10 ** pw.stiffness_log10(beam)[0, 0]
    assert 0.9 < k / timo < 1.25, k / timo                                    # trilinear hexahedra read a little stiff
    thin = np.zeros((1, 12, 12, 12)); thin[0, 1:11, 5:7, 4:8] = 1
    assert 4.0 < k / 10 ** pw.stiffness_log10(thin)[0, 0] < 12.0                # half the depth: bending stiffness falls by about 8
    gap = beam.copy(); gap[0, 5] = 0                                          # cut through: no load path
    assert pw.stiffness_log10(gap)[0, 0] == pw.STIFFNESS_FLOOR
    assert np.allclose(pw.stiffness_log10(beam)[0, 1], pw.stiffness_log10(beam.transpose(0, 2, 1, 3))[0, 0])


def test_clearance_and_float_arguments():
    for c in (0, 10, 20, 30):                                                # the DOVETAIL clearance argument is in 0.01 mm
        got = pw.clearance_mm(pw.assemble("dovetail_interlock", [13, 201], [("DOVETAIL", 40, 25, 10, 20, c)]))
        assert abs(got - c / 100.0) < 0.03, (c, got)
    tight = pw.clearance_mm(pw.assemble("spur_gear", [26], [("SPUR_GEAR", 8, 40, 14, 15, 12)]))
    loose = pw.clearance_mm(pw.assemble("spur_gear", [26], [("SPUR_GEAR", 8, 40, 4, 15, 12)]))
    assert np.isfinite(tight) and loose > tight                               # shallower teeth leave more room in the mesh
    assert np.isnan(pw.clearance_mm(pw.generate("torus_ring", 1)))
    for fam in pw.FAMILIES:                                                   # float arguments equal to the bytes give the same voxels
        ast = pw.disassemble(pw.generate(fam, 5))
        slots = pw._slots(ast)
        f_ast = pw._with_args(ast, slots, [float(ast["body"][i][1 + j]) for i, j, _, _ in slots])
        d0, _ = pw.compile_ast(ast)(pw.grid_points(12)); d1, _ = pw.compile_ast(f_ast)(pw.grid_points(12))
        assert (np.sign(d0) != np.sign(d1)).mean() < 0.002, fam
    fv = pw.function_vector(pw.generate("dovetail_interlock", 2), pw.focal_operator(field=_toy_field()))
    assert fv.shape == (5,) and np.isfinite(fv).all()


def test_retrieve_refine_returns_a_valid_program_no_worse_than_the_retrieval():
    op = pw.focal_operator(field=_toy_field())
    lib = [pw.generate(f, s) for f in ("box_csg", "spur_gear", "peg_array") for s in range(6)]
    F = pw.function_goals(lib, op)
    scale = pw.function_scale(F)
    target = pw.function_vector(pw.generate("compliant_flexure", 1), op)
    i = int(pw.retrieve(F, target[None], scale)[0])
    assert pw.function_error(F[i], target, scale)[0] == pw.function_error(F, target[None], scale).min()
    ref = pw.refine_program(lib[i], target, scale, steps=3, op=op, search_sweeps=1)
    assert pw.is_valid(ref["program"]) and pw.disassemble(ref["program"])["family"] == pw.disassemble(lib[i])["family"]
    assert ref["error"] <= ref["gradient_error"] + 1e-12 <= ref["start_error"] + 2e-12
    assert np.allclose(pw.function_vector(ref["program"], op), ref["function"], equal_nan=True)   # the reported function is that of the returned bytes
    t2 = np.r_[target[:4], 0.1]                                               # a goal with a clearance, met by a program without one: 3 scales off on that function
    assert pw.function_error(np.r_[target[:4], np.nan], t2, scale)[0] > pw.function_error(t2, t2, scale)[0] == 0.0


def test_cadence_pin_refuses_anything_but_mit_0_11_0():
    pin = ie.cadence_pin(strict=False)
    assert pin["version"] == "0.11.0" and pin["license"] == "MIT" and "GPL" in pin["forbidden"]
    if not pin["installed"]:
        print("     (cadence-net not installed in this interpreter: pin constants checked only)")
        return
    assert pin["ok"] and ie.cadence_pin(strict=True)["installed_version"] == "0.11.0"
    old = dict(ie.CADENCE_PIN)
    try:
        ie.CADENCE_PIN["version"] = "0.101.0"                                 # what an upgrade would look like to the guard
        assert not ie.cadence_pin(strict=False)["ok"]
        try:
            ie.cadence_pin(strict=True)
            raise AssertionError("the pin must raise")
        except RuntimeError:
            pass
    finally:
        ie.CADENCE_PIN.update(old)


def test_surgeon_additions_gate_codec_and_cadence_controls():
    from holo import inner_eye_surgeon as sg
    prog = bytes.fromhex(sg.U0PS_1_HEX)
    dec = sg.decode_shim(prog)
    assert len(prog) == 26 and sg.encode_shim(dec["relief_units"]) == prog and dec["relief_units"] == [0, 3, 3, 18, 20, 20, 0, 6, 8, 2]
    try:
        sg.decode_shim(prog[:-1] + b"\x00")
        raise AssertionError("a corrupted U0PS program must not decode")
    except ValueError:
        pass
    base = {"listen_iou_mean": 0.60, "listen_iou_min": 0.55, "masked_hidden_iou": 0.40, "iou_32_steps": 0.59, "packet_cosine": 0.88, "echo_residual": 0.30, "collar_lift_min": 3.0, "collar_pass_share": 1.0}
    assert sg.gate(base, dict(base, listen_iou_mean=0.61))["commit"]
    r = sg.gate(base, dict(base, listen_iou_mean=0.65, collar_lift_min=0.5))                 # a better reader whose reading no longer lifts
    assert not r["commit"] and any("collar_lift_min" in x for x in r["reasons"])
    early = dict(base, listen_iou_mean=0.58, masked_hidden_iou=None, iou_32_steps=None, collar_lift_min=None, collar_pass_share=None, early_reject=True)
    assert not sg.gate(base, early)["commit"]
    assert sg.gate({k: v for k, v in base.items() if not k.startswith("collar")}, dict(base, listen_iou_mean=0.61))["commit"]   # no collars on one side: skipped
    if not ie.cadence_pin(strict=False)["installed"]:
        print("     (cadence-net not installed in this interpreter: shuffled-wiring and certificate checks skipped)")
        return
    rng = np.random.default_rng(0)
    C = 4
    f = lambda *s_: rng.normal(size=s_).astype(np.float32) * 0.05
    c = sg.candidate({"rec1.weight": f(C, 3, 3, 3, C), "rec2.weight": f(C, 3, 3, 3, C), "glob.weight": f(C, C)}, 0.5, 8)
    sh = sg.edit_shuffled_wiring(c, 1)
    for layer in ("rec1.weight", "rec2.weight"):
        a, b = c["weights"][layer], sh["weights"][layer]
        assert not np.allclose(a, b) and np.allclose(a.sum(axis=(0, 1, 2, 3)), b.sum(axis=(0, 1, 2, 3)), atol=1e-5)   # every input channel keeps its synapses
    chk = sg.cadence_checks(c)
    m1 = np.abs(c["weights"]["rec1.weight"]).reshape(C, -1).sum(1).max()
    assert abs(chk["row_mass"]["rec1"] - m1) < 1e-6 and chk["certificate"]["certified"] == (chk["composite_row_mass"] < 1.0)
    assert not chk["ep_structure"]["compatible"]
    sym = sg.candidate(dict(c["weights"]), 0.5, 8)
    sym["weights"]["rec2.weight"] = np.ascontiguousarray(c["weights"]["rec1.weight"][:, ::-1, ::-1, ::-1, :].transpose(4, 1, 2, 3, 0))   # rec2 = transpose of rec1
    assert sg.cadence_checks(sym)["ep_structure"]["free_asymmetry"] < 1e-9


# ---------------------------------------------------------------- task #100: volumetric single-shot targets
def _toy_vol_op(ports: int = 4, tones: int = 2, seed: int = 1) -> dict:
    """Plane-wave-ish synthetic operator on the 32 mm cube: the volumetric verifiers without building the chamber."""
    rng = np.random.default_rng(seed)
    pts = pw.grid_points(pw.VOL_N, pw.VOL_PITCH)
    freqs = [160000.0, 96000.0][:tones]
    H, G = [], []
    for f in freqs:
        k = 2 * np.pi * f / pw.VOL_MEDIUM["sound_speed"]
        dirs = rng.normal(size=(ports, 3)); dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
        ph = np.exp(1j * k * pts @ dirs.T).T * 1e3                               # (ports, V), Pa per unit drive
        H.append(ph); G.append(np.stack([1j * k * dirs[:, a, None] * ph for a in range(3)]))
    return {"H": np.array(H), "gradH": np.stack(G, axis=1), "frequencies": freqs, "points": pts, "medium": pw.VOL_MEDIUM, "ports": ports, "face": "toy"}


def test_volumetric_programs_new_opcodes_and_families():
    for fam in pw.VOL_FAMILIES:
        p = pw.generate_volumetric(fam, 3)
        assert p == pw.generate_volumetric(fam, 3) and pw.is_valid(p) and len(p) <= 64
        g = pw.voxelize_volumetric(p)
        masks = pw.species_masks(g, pw.disassemble(p)["palette"])
        assert g.shape == (32, 32, 32) and 500 < (g > 0).sum() < 6000 and not g[[0, -1]].any()      # inside the cube, clear of its faces
        assert len(masks) == (2 if fam == "dual_index_lenslet" else 1) and set(masks) <= set(pw.VOL_SPECIES)
    assert not set(pw.VOL_FAMILIES_SEEN) & set(pw.VOL_FAMILIES_HELD_OUT)
    for sc in (16, 24):                                                      # SCALE sc / 8 on a 3 mm sphere: a (3 sc / 8) mm sphere
        big = pw.voxelize(pw.assemble("box_csg", [13], [("SPHERE", 0, 0, 0, 30), ("SCALE", sc)]), 32, 1e-3) > 0
        assert abs(big.sum() / (4 / 3 * np.pi * (3 * sc / 8) ** 3) - 1.0) < 0.03
    one = pw.voxelize(pw.assemble("box_csg", [13], [("SPHERE", 0, 0, 0, 12)]), 32, 1e-3) > 0
    rep = pw.voxelize(pw.assemble("box_csg", [13], [("SPHERE", 0, 0, 0, 12), ("REPEAT", 60, 1)]), 32, 1e-3) > 0
    assert rep.sum() == 27 * one.sum()                                       # 3 x 3 x 3 copies at 6 mm
    f1, f2, _ = pw.vol_contrast(206)
    assert f1 < 0 and pw.vol_contrast(202)[0] > 0                            # PDMS is the negative-contrast species


def test_volumetric_mould_gradient_and_iou():
    op = _toy_vol_op()
    p = pw.generate_volumetric("dual_index_lenslet", 0)
    masks = pw.species_masks(pw.voxelize_volumetric(p), pw.disassemble(p)["palette"])
    rng = np.random.default_rng(0)
    u = rng.normal(size=(2, 4)) + 1j * rng.normal(size=(2, 4))
    b = np.array([0.1, -0.3])
    L, gu, gb = pw._mould_loss(op, u, b, masks)
    for t, q in ((0, 0), (1, 3)):
        for c in (1.0, 1j):
            e = np.zeros_like(u); e[t, q] = 1e-6 * c
            fd = (pw._mould_loss(op, u + e, b, masks)[0] - pw._mould_loss(op, u - e, b, masks)[0]) / 2e-6
            an = 2 * (gu[t, q].real if c == 1.0 else gu[t, q].imag)
            assert abs(fd - an) <= 1e-5 * max(abs(fd), 1e-3), (t, q, c, fd, an)
    e = np.array([1e-6, 0.0])
    assert abs((pw._mould_loss(op, u, b + e, masks)[0] - pw._mould_loss(op, u, b - e, masks)[0]) / 2e-6 - gb[0]) < 1e-5
    U = pw.gorkov_field(op, u, 202)
    T = masks[202]
    lowest = np.zeros_like(T); lowest[np.argsort(U)[:T.sum()]] = True
    assert abs(pw.field_iou(op, u, {202: lowest})[202] - 1.0) < 1e-12          # a target that IS the lowest voxels scores 1
    try:
        import scipy  # noqa: F401
    except ImportError:
        print("     (SciPy not installed: drive optimisation skipped)")
        return
    r0, r1 = pw.optimise_drive(op, {202: T}, iters=0, seed=3), pw.optimise_drive(op, {202: T}, iters=25, seed=3)
    assert r1["loss"] <= r0["loss"] and np.abs(r1["u"]).max() == 1.0


def test_spill_and_drift_verifier_commit_an_ideal_mould_not_a_flat_field():
    cnt = np.zeros(8 ** 3); cnt[0] = 40.0
    U = np.arange(8 ** 3, dtype=float)
    out, passes = pw.spill_excess(cnt, U, 8.0)
    assert abs(out.sum() - 40.0) < 1e-9 and out.max() <= 8.0 + 1e-9 and passes > 0          # conserved, capped, spread downhill first
    try:
        import scipy  # noqa: F401
    except ImportError:
        print("     (SciPy not installed: drift verifier skipped)")
        return
    op = _toy_vol_op()
    p = pw.generate_volumetric("ring", 0)
    masks = pw.species_masks(pw.voxelize_volumetric(p), pw.disassemble(p)["palette"])
    ideal = pw.drift_and_cure(op, np.ones((2, 4), complex), masks, U_override={202: pw.ideal_mould(op, masks, 202)})
    flat = pw.drift_and_cure(op, np.ones((2, 4), complex), masks, U_override={202: np.zeros(32 ** 3)})
    assert ideal["per_species"][202]["capture_in_target"] > 3 * flat["per_species"][202]["capture_in_target"]
    assert pw.vol_commit(ideal)["commit"] and not pw.vol_commit(flat)["commit"]
    assert not pw.vol_commit(ideal, ref=dict(ideal, printed_iou=ideal["printed_iou"] + 0.01))["commit"]   # no regression against the exemplar


if __name__ == "__main__":
    import time

    fails = 0
    for name, fn in sorted((k, v) for k, v in globals().items() if k.startswith("test_") and callable(v)):
        t0 = time.perf_counter()
        try:
            fn()
            print("PASS %-72s %.2f s" % (name, time.perf_counter() - t0))
        except Exception as exc:                                         # noqa: BLE001
            fails += 1
            print("FAIL %-72s %s: %s" % (name, type(exc).__name__, str(exc)[:300]))
    sys.exit(1 if fails else 0)
