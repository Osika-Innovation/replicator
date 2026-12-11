#!/usr/bin/env python3
"""PW-1: procedural 3D world and machine grammar (hub task #74, INS-38, INNER_EYE_WORLD_MODEL_SPEC.md section 2).

    python3 -m holo.procedural_worlds receipt        # writes holo/runs/procedural_worlds_receipt.json
    python3 -m holo.procedural_worlds functional     # task #92: functional verifiers + Retrieve -> Differentiable Refine receipt
    python3 -m holo.procedural_worlds volumetric     # task #100: volumetric single-shot targets, section of holo/runs/prime_v2_volumetric.json

An object is a short bytecode program for a stack machine of signed-distance solids. The program is the object:
the same bytes always give the same voxels, at any grid. Nothing is stored but the program.

    header   "PW" version family n_palette palette[n]            (5 + n bytes)
    body     opcodes with one-byte arguments, END
    lengths  int8, unit 0.1 mm (so +-12.7 mm); angles uint8, unit 360/256 degrees; counts uint8

Opcodes
    solids      SPHERE BOX CYL TORUS CONE PRISM HELIX            (push)
    booleans    UNION DIFF INTERSECT                              (pop 2, push 1)
    unary       OFFSET (grow / shrink / round), TRANSLATE, ROTZ, MIRROR (axis mask), POLAR (N about z), ICOSA (60 rotations),
                SCALE (x a / 8), REPEAT (period 0.1 mm, +-n cells on every axis)            (task #100)
    motifs      SPUR_GEAR, FLEXURE (parallel-beam compliant stage), PHASE_SHIM (stepped Fresnel acoustic lens),
                DOVETAIL (male and female halves, two materials)
    material    MAT i: palette entry used by the solids that follow

Palette bytes: 1..118 is the element Z of holo/periodic_table.py; 200 + i is COMPOSITE_KEYS[i].

Every program compiles two ways (emit): a voxel ground truth (material index per voxel) with a property vector,
and a holo-eq/0.3-mm equation (holo/multimaterial_scan.build_multimaterial_holo_eq, one site per occupied voxel)
plus an HLEQ v1 packet whose single stroke is the object's occupancy of the 64 trap sites of holo/goal_cadence.py.

Families are split once and for all: SEEN_FAMILIES may be trained on, HELD_OUT_FAMILIES may only be tested on.

Registers: DERIVED (geometry, properties are computed, not measured). The holo-eq/0.3-mm sites are one small sphere
per voxel: a sampling of the solid, not a scattering model of it. Program sizes are reported as measured; the
spec's 50-300 B is a budget, not something the programs are padded to.
"""
from __future__ import annotations

import datetime
import hashlib
import json
import math
import struct
import sys
import time
import warnings
from pathlib import Path
from typing import Any, Callable

import numpy as np

REPO = Path(__file__).resolve().parents[1]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

warnings.filterwarnings("ignore", message=".*encountered in matmul", category=RuntimeWarning)   # Accelerate raises spurious FP flags

RUNS = REPO / "holo/runs"
RECEIPT = RUNS / "procedural_worlds_receipt.json"
MAGIC, VERSION = b"PW", 1
UNIT_M = 1.0e-4                                        # one length count = 0.1 mm
COMPOSITE_KEYS = ("eps_foam_30", "pcl_1145", "polystyrene", "silica", "alumina", "C_diamond", "pdms")   # pdms (206): volumetric feedstock only, see VOL_SPECIES
LAMBDA_160K_M = 343.0 / 160000.0

OPS = {"SPHERE": (0x01, 4), "BOX": (0x02, 6), "CYL": (0x03, 6), "TORUS": (0x04, 6), "CONE": (0x05, 5), "PRISM": (0x06, 6), "HELIX": (0x07, 4),
       "UNION": (0x10, 0), "DIFF": (0x11, 0), "INTERSECT": (0x12, 0), "OFFSET": (0x13, 1), "TRANSLATE": (0x14, 3), "ROTZ": (0x15, 1),
       "MIRROR": (0x16, 1), "POLAR": (0x17, 1), "ICOSA": (0x18, 0), "SCALE": (0x19, 1), "REPEAT": (0x1A, 2),
       "SPUR_GEAR": (0x20, 5), "FLEXURE": (0x21, 5), "PHASE_SHIM": (0x22, 5), "DOVETAIL": (0x23, 5),
       "MAT": (0x30, 1), "END": (0xFF, 0)}
OP_BY_CODE = {c: (n, k) for n, (c, k) in OPS.items()}
SIGNED = {"SPHERE": (0, 1, 2), "BOX": (0, 1, 2), "CYL": (0, 1, 2), "TORUS": (0, 1, 2), "CONE": (0, 1, 2), "PRISM": (0, 1, 2), "OFFSET": (0,),
          "TRANSLATE": (0, 1, 2)}                     # which arguments are int8 (the rest are uint8)

SEEN_FAMILIES = ("sphere_cluster", "box_csg", "torus_ring", "peg_array", "spur_gear", "mirror_csg", "cone_prism", "helix_thread")
HELD_OUT_FAMILIES = ("compliant_flexure", "acoustic_phase_shim", "dovetail_interlock", "icosahedral_sym")
FAMILIES = SEEN_FAMILIES + HELD_OUT_FAMILIES


class ProgramError(ValueError):
    pass


# ----------------------------------------------------------------------------------------------------------
# assembler / disassembler
# ----------------------------------------------------------------------------------------------------------
def assemble(family: str, palette: list[int], body: list[tuple]) -> bytes:
    """body: [("SPHERE", cx, cy, cz, r), ("UNION",), ...] with integer arguments already in byte units."""
    out = bytearray(MAGIC + bytes([VERSION, FAMILIES.index(family), len(palette)]) + bytes(palette))
    for ins in body:
        name, args = ins[0], ins[1:]
        code, k = OPS[name]
        if len(args) != k:
            raise ProgramError("%s takes %d arguments" % (name, k))
        out.append(code)
        for i, a in enumerate(args):
            a = int(a)
            if i in SIGNED.get(name, ()):
                if not -128 <= a <= 127:
                    raise ProgramError("%s argument %d out of int8" % (name, i))
                out += struct.pack("b", a)
            else:
                if not 0 <= a <= 255:
                    raise ProgramError("%s argument %d out of uint8" % (name, i))
                out.append(a)
    out.append(OPS["END"][0])
    return bytes(out)


def disassemble(prog: bytes) -> dict[str, Any]:
    if len(prog) < 6 or prog[:2] != MAGIC or prog[2] != VERSION:
        raise ProgramError("not a PW v1 program")
    fam, n_pal = prog[3], prog[4]
    if fam >= len(FAMILIES) or n_pal == 0 or len(prog) < 5 + n_pal + 1:
        raise ProgramError("bad header")
    palette = list(prog[5:5 + n_pal])
    for p in palette:
        if not (1 <= p <= 118 or 200 <= p < 200 + len(COMPOSITE_KEYS)):
            raise ProgramError("palette byte %d is not a material" % p)
    body, i = [], 5 + n_pal
    while True:
        if i >= len(prog):
            raise ProgramError("no END")
        if prog[i] not in OP_BY_CODE:
            raise ProgramError("unknown opcode 0x%02x" % prog[i])
        name, k = OP_BY_CODE[prog[i]]
        if i + 1 + k > len(prog):
            raise ProgramError("truncated %s" % name)
        raw = prog[i + 1:i + 1 + k]
        args = tuple(struct.unpack("b", bytes([b]))[0] if j in SIGNED.get(name, ()) else b for j, b in enumerate(raw))
        i += 1 + k
        if name == "END":
            break
        body.append((name,) + args)
    if i != len(prog):
        raise ProgramError("bytes after END")
    return {"family": FAMILIES[fam], "palette": palette, "body": body}


def palette_spec(byte: int) -> Any:
    """Palette byte -> material spec understood by holo/periodic_table.resolve_material."""
    return int(byte) if byte <= 118 else COMPOSITE_KEYS[byte - 200]


# ----------------------------------------------------------------------------------------------------------
# the stack machine: every entry is a function points (N, 3) in metres -> (signed distance, material index)
# ----------------------------------------------------------------------------------------------------------
Field = Callable[[np.ndarray], tuple[np.ndarray, np.ndarray]]


def _icosa_rotations() -> np.ndarray:
    """The 60 proper rotations of the icosahedron, generated from a 5-fold and a 2-fold axis."""
    phi = (1 + math.sqrt(5)) / 2

    def rot(axis: np.ndarray, ang: float) -> np.ndarray:
        a = axis / np.linalg.norm(axis)
        Kx = np.array([[0, -a[2], a[1]], [a[2], 0, -a[0]], [-a[1], a[0], 0]])
        return np.eye(3) + math.sin(ang) * Kx + (1 - math.cos(ang)) * Kx @ Kx
    gens = [rot(np.array([0.0, 1.0, phi]), 2 * math.pi / 5), rot(np.array([1.0, 0.0, 0.0]), math.pi), rot(np.array([1.0, 1.0, 1.0]), 2 * math.pi / 3)]
    group = [np.eye(3)]
    grew = True
    while grew:
        grew = False
        for g in list(group):
            for h in gens:
                c = g @ h
                if not any(np.allclose(c, e, atol=1e-9) for e in group):
                    group.append(c); grew = True
    assert len(group) == 60
    return np.stack(group)


ICOSA_ROT = _icosa_rotations()


def _solid(name: str, a: tuple, mat: int) -> Field:
    u = UNIT_M
    c = np.array(a[:3], dtype=np.float64) * u if name != "HELIX" else np.zeros(3)

    def f(p: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        q = p - c
        if name == "SPHERE":
            d = np.linalg.norm(q, axis=1) - a[3] * u
        elif name == "BOX":
            w = np.abs(q) - np.array(a[3:6]) * u
            d = np.linalg.norm(np.maximum(w, 0), axis=1) + np.minimum(w.max(1), 0)
        elif name in ("CYL", "PRISM"):
            ax = int(a[5]) % 3 if name == "CYL" else 2
            o = [i for i in range(3) if i != ax]
            if name == "CYL":
                rad = np.hypot(q[:, o[0]], q[:, o[1]]) - a[3] * u
            else:                                           # regular n-gon prism about z, circumradius a[3]
                n = max(3, int(a[5]))
                th = np.arctan2(q[:, 1], q[:, 0])
                sec = np.mod(th + math.pi / n, 2 * math.pi / n) - math.pi / n
                rad = np.hypot(q[:, 0], q[:, 1]) * np.cos(sec) - a[3] * u * math.cos(math.pi / n)
            h = np.abs(q[:, ax]) - a[4] * u
            d = np.minimum(np.maximum(rad, h), 0) + np.hypot(np.maximum(rad, 0), np.maximum(h, 0))
        elif name == "TORUS":
            ax = int(a[5]) % 3
            o = [i for i in range(3) if i != ax]
            d = np.hypot(np.hypot(q[:, o[0]], q[:, o[1]]) - a[3] * u, q[:, ax]) - a[4] * u
        elif name == "CONE":                                # apex up, base radius a[3] at z = -h/2, height a[4]
            h = max(a[4], 1) * u
            z = q[:, 2] + h / 2
            rad = np.hypot(q[:, 0], q[:, 1]) - a[3] * u * np.clip(1 - z / h, 0, 1)
            d = np.maximum(rad * (h / math.hypot(h, a[3] * u)), np.maximum(-z, z - h))
        else:                                               # HELIX: tube of radius a[1] on a helix of radius a[0], pitch a[2], a[3] quarter turns
            R, r, pitch, turns = a[0] * u, a[1] * u, max(a[2], 1) * u, a[3] / 4.0
            t = np.linspace(-0.5, 0.5, max(16, int(48 * turns)))[None, :] * turns
            hx, hy, hz = R * np.cos(2 * math.pi * t), R * np.sin(2 * math.pi * t), pitch * t
            d = np.sqrt((p[:, :1] - hx) ** 2 + (p[:, 1:2] - hy) ** 2 + (p[:, 2:3] - hz) ** 2).min(1) - r
        return d, np.full(len(p), mat, dtype=np.int16)
    return f


def _union(f: Field, g: Field) -> Field:
    def h(p):
        a, ma = f(p); b, mb = g(p)
        return np.minimum(a, b), np.where(a <= b, ma, mb)
    return h


def _motif(name: str, a: tuple, mat: int, n_pal: int) -> Field:
    u = UNIT_M
    if name == "SPUR_GEAR":                                 # teeth, pitch radius, tooth depth, half thickness, bore radius
        n, rp, dep, hh, bore = max(3, int(a[0])), a[1] * u, a[2] * u, a[3] * u, a[4] * u

        def f(p):
            r, th = np.hypot(p[:, 0], p[:, 1]), np.arctan2(p[:, 1], p[:, 0])
            prof = rp + 0.5 * dep * np.tanh(2.5 * np.cos(n * th))          # smooth trapezoid teeth around the pitch circle
            d = np.maximum(np.maximum(r - prof, bore - r), np.abs(p[:, 2]) - hh)
            return d, np.full(len(p), mat, dtype=np.int16)
        return f
    if name == "FLEXURE":                                   # half length, beam thickness, pad half width, half height, beams
        L, t, pad, hh, nb = a[0] * u, max(a[1], 1) * u, a[2] * u, a[3] * u, max(1, min(int(a[4]), 6))
        whole = all(isinstance(v, (int, np.integer)) for v in a)              # byte programs keep their integer boxes; refine passes floats
        box = lambda c, h: _solid("BOX", tuple(int(round(v / u)) if whole else v / u for v in (*c, *h)), mat)
        parts = [box((-L, 0, 0), (pad, 2.2 * pad, hh)), box((L, 0, 0), (pad, 2.2 * pad, hh))]     # anchor and stage
        ys = np.linspace(-1.6 * pad, 1.6 * pad, nb) if nb > 1 else np.zeros(1)

        def beams(p):
            d = np.full(len(p), np.inf)
            for y in ys:                                                    # thin parallel leaf springs
                w = np.abs(p - np.array([0.0, y, 0.0])) - np.array([L, t / 2, hh])
                d = np.minimum(d, np.linalg.norm(np.maximum(w, 0), axis=1) + np.minimum(w.max(1), 0))
            return d, np.full(len(p), mat, dtype=np.int16)
        f = beams
        for q in parts:
            f = _union(f, q)
        return f
    if name == "PHASE_SHIM":                                # outer radius, focal length, base half thickness, step height, zones
        R, foc, hb, step, nz = a[0] * u, max(a[1], 1) * u, max(a[2], 1) * u, a[3] * u, max(1, min(int(a[4]), 8))
        lam = LAMBDA_160K_M
        edges = [math.sqrt(k * lam * foc + (k * lam / 2) ** 2) for k in range(1, 2 * nz + 2)]       # Fresnel zone radii at 160 kHz

        def f(p):
            r = np.hypot(p[:, 0], p[:, 1])
            zone = np.searchsorted(np.array(edges), r)
            top = hb + np.where(zone % 2 == 1, step, 0.0)                    # odd zones raised by the half-wave step
            d = np.maximum(r - R, np.maximum(-(p[:, 2] + hb), p[:, 2] - top))
            return d, np.full(len(p), mat, dtype=np.int16)
        return f
    # DOVETAIL: half width, tail depth, flare (0.1 mm per side), half thickness, clearance (0.01 mm)
    male_f, female_f, _ = _dovetail_parts(a)
    mat_b = (mat + 1) % n_pal

    def f(p):
        male, female = male_f(p), female_f(p)
        return np.minimum(male, female), np.where(male <= female, mat, mat_b).astype(np.int16)
    return f


def _dovetail_parts(a: tuple) -> tuple[Callable, Callable, Callable]:
    """Distance functions of the two halves of a DOVETAIL in its own frame (the tail points along +y), and of the tail alone."""
    u = UNIT_M
    W, dep, flare, hh, gap = a[0] * u, max(a[1], 1) * u, a[2] * u, a[3] * u, a[4] * 1e-5

    def parts(p):
        x, y, z = p[:, 0], p[:, 1], p[:, 2]
        half_w = 0.35 * W + flare * np.clip(y / dep, 0, 1)                   # tail widens away from the root: it cannot pull out in y
        tail = np.maximum(np.maximum(np.abs(x) - half_w, -y), y - dep)
        slab = lambda y0, y1: np.maximum(np.maximum(np.abs(x) - W, y0 - y), y - y1)
        thick = np.abs(z) - hh
        return np.maximum(np.minimum(slab(-dep, 0.0), tail), thick), np.maximum(np.maximum(slab(0.0, dep), -(tail - gap)), thick), np.maximum(tail, thick)
    return (lambda p: parts(p)[0]), (lambda p: parts(p)[1]), (lambda p: parts(p)[2])


def compile_program(prog: bytes) -> tuple[Field, dict[str, Any]]:
    """Bytes -> one field function. Raises ProgramError for anything that is not a complete, well-typed program."""
    ast = disassemble(prog)
    return compile_ast(ast), ast


def compile_ast(ast: dict[str, Any]) -> Field:
    """A disassembled program -> its field function. Continuous arguments may be floats (the refine of section
    'functional verifiers' moves them before rounding back to bytes)."""
    stack: list[Field] = []
    mat, n_pal = 0, len(ast["palette"])
    for ins in ast["body"]:
        name, a = ins[0], ins[1:]
        if name == "MAT":
            if a[0] >= n_pal:
                raise ProgramError("MAT %d outside the palette" % a[0])
            mat = a[0]
        elif name in ("SPHERE", "BOX", "CYL", "TORUS", "CONE", "PRISM", "HELIX"):
            stack.append(_solid(name, a, mat))
        elif name in ("SPUR_GEAR", "FLEXURE", "PHASE_SHIM", "DOVETAIL"):
            stack.append(_motif(name, a, mat, n_pal))
        elif name in ("UNION", "DIFF", "INTERSECT"):
            if len(stack) < 2:
                raise ProgramError("%s needs two solids" % name)
            g, f = stack.pop(), stack.pop()
            if name == "UNION":
                stack.append(_union(f, g))
            elif name == "DIFF":
                stack.append(lambda p, f=f, g=g: (np.maximum(f(p)[0], -g(p)[0]), f(p)[1]))
            else:
                stack.append(lambda p, f=f, g=g: (np.maximum(f(p)[0], g(p)[0]), f(p)[1]))
        else:
            if not stack:
                raise ProgramError("%s needs a solid" % name)
            f = stack.pop()
            if name == "OFFSET":
                stack.append(lambda p, f=f, o=a[0] * UNIT_M: (f(p)[0] - o, f(p)[1]))
            elif name == "TRANSLATE":
                stack.append(lambda p, f=f, t=np.array(a) * UNIT_M: f(p - t))
            elif name == "ROTZ":
                th = 2 * math.pi * a[0] / 256.0
                Rm = np.array([[math.cos(th), math.sin(th), 0], [-math.sin(th), math.cos(th), 0], [0, 0, 1]])
                stack.append(lambda p, f=f, Rm=Rm: f(p @ Rm.T))
            elif name == "MIRROR":
                m = np.array([bool(int(a[0]) & 1), bool(int(a[0]) & 2), bool(int(a[0]) & 4)])
                stack.append(lambda p, f=f, m=m: f(np.where(m[None, :], np.abs(p), p)))
            elif name == "POLAR":
                n = max(1, int(a[0]))

                def polar(p, f=f, n=n):
                    th = np.arctan2(p[:, 1], p[:, 0])
                    sec = np.mod(th + math.pi / n, 2 * math.pi / n) - math.pi / n
                    r = np.hypot(p[:, 0], p[:, 1])
                    return f(np.stack([r * np.cos(sec), r * np.sin(sec), p[:, 2]], axis=1))
                stack.append(polar)
            elif name == "SCALE":
                sc = max(int(a[0]), 1) / 8.0
                stack.append(lambda p, f=f, sc=sc: (f(p / sc)[0] * sc, f(p / sc)[1]))
            elif name == "REPEAT":
                per, cnt = max(float(a[0]), 1.0) * UNIT_M, min(int(a[1]), 4)
                stack.append(lambda p, f=f, per=per, cnt=cnt: f(p - per * np.clip(np.round(p / per), -cnt, cnt)))
            else:                                           # ICOSA

                def icosa(p, f=f):
                    best_d, best_m = None, None
                    for Rm in ICOSA_ROT:
                        d, m = f(p @ Rm.T)
                        if best_d is None:
                            best_d, best_m = d, m
                        else:
                            better = d < best_d
                            best_d, best_m = np.where(better, d, best_d), np.where(better, m, best_m)
                    return best_d, best_m
                stack.append(icosa)
    if len(stack) != 1:
        raise ProgramError("program leaves %d solids on the stack" % len(stack))
    return stack[0]


def is_valid(prog: bytes) -> bool:
    try:
        compile_program(prog)
        return True
    except ProgramError:
        return False


# ----------------------------------------------------------------------------------------------------------
# voxels and properties
# ----------------------------------------------------------------------------------------------------------
def grid_points(n: int = 12, pitch: float = 1.0e-3, origin: Any = None) -> np.ndarray:
    """(n^3, 3) voxel centres, index (ix * n + iy) * n + iz. Default origin puts them on -6 .. +5 mm, the points of
    the cached r = 120 mm operators (holo/runs/he3_closed_chamber_r120_p12*_ops.npz)."""
    o = np.full(3, -(n // 2) * pitch) if origin is None else np.asarray(origin, dtype=np.float64)
    c = np.arange(n) * pitch
    X, Y, Z = np.meshgrid(c + o[0], c + o[1], c + o[2], indexing="ij")
    return np.stack([X.ravel(), Y.ravel(), Z.ravel()], axis=1)


def voxelize(prog: bytes, n: int = 12, pitch: float = 1.0e-3, origin: Any = None) -> np.ndarray:
    """Material grid (n, n, n) uint8: 0 empty, i + 1 = palette entry i. A voxel is filled when its centre is inside."""
    f, _ = compile_program(prog)
    d, m = f(grid_points(n, pitch, origin))
    return np.where(d < 0, m + 1, 0).astype(np.uint8).reshape(n, n, n)


GOAL_NAMES = ("volume_fraction", "extent_x", "extent_y", "extent_z", "mirror_x", "mirror_y", "mirror_z", "c4_z", "spread_x", "spread_y", "bore")


def goal_vector(v: Any, xp: Any = np) -> Any:
    """The 11 shape properties used as a RENDER goal, from occupancy v (..., n, n, n) in [0, 1]. Written against a
    NumPy-like module so the same code runs under MLX with gradients (holo/inner_eye.py).

    volume fraction; extent per axis (share of slices that contain material); mirror overlap per axis and 4-fold
    overlap about z (sum of min over sum of max with the flipped / rotated copy, about the origin); second-moment share of x and of y;
    bore (material in the ring at 2-3 voxels from the axis minus material on the axis)."""
    n = v.shape[-1]
    eps = 1e-6
    tot = v.sum(axis=(-1, -2, -3))
    u = v[..., 1:, 1:, 1:]                                                    # the n - 1 voxels per axis that are symmetric about the origin
    idx = xp.array(np.arange(n - 2, -1, -1))
    flips = [xp.take(u, idx, axis=-3), xp.take(u, idx, axis=-2), xp.take(u, idx, axis=-1)]
    iou = lambda w: xp.minimum(u, w).sum(axis=(-1, -2, -3)) / (xp.maximum(u, w).sum(axis=(-1, -2, -3)) + eps)
    rot = xp.take(xp.swapaxes(u, -3, -2), idx, axis=-3)                       # 90 degrees about z
    c_np = (np.arange(n) - n / 2.0) / (n / 2.0)                               # voxel n/2 sits on the origin
    c2 = xp.array((c_np * c_np).astype(np.float32))
    mx_, my_, mz_ = v.sum(axis=(-1, -2)), v.sum(axis=(-1, -3)), v.sum(axis=(-2, -3))
    sx, sy, sz = (mx_ * c2).sum(-1), (my_ * c2).sum(-1), (mz_ * c2).sum(-1)
    ext = [v.max(axis=(-1, -2)).mean(-1), v.max(axis=(-1, -3)).mean(-1), v.max(axis=(-2, -3)).mean(-1)]
    r2 = c_np[:, None] ** 2 + c_np[None, :] ** 2
    h = 2.0 / n
    axis_np = (r2 <= (1.05 * h) ** 2).astype(np.float32)
    ring_np = ((r2 >= (2 * h) ** 2) & (r2 <= (3.2 * h) ** 2)).astype(np.float32)
    col = v.mean(-1)                                                          # (..., n, n) mean along z
    bore = (col * xp.array(ring_np / ring_np.sum())).sum(axis=(-1, -2)) - (col * xp.array(axis_np / axis_np.sum())).sum(axis=(-1, -2))
    return xp.stack([tot / n ** 3, ext[0], ext[1], ext[2], iou(flips[0]), iou(flips[1]), iou(flips[2]), iou(rot),
                     sx / (sx + sy + sz + eps), sy / (sx + sy + sz + eps), bore], axis=-1)


def properties(mat_grid: np.ndarray, palette: list[int], pitch: float = 1.0e-3) -> dict[str, Any]:
    """Mechanical / acoustic property vector of a voxel object (DERIVED from the material table)."""
    from holo.periodic_table import acoustic_contrast, resolve_material

    occ = mat_grid > 0
    vol = float(occ.sum()) * pitch ** 3
    mass, f1s, f2s, per = 0.0, [], [], {}
    for i, b in enumerate(palette):
        nvox = int((mat_grid == i + 1).sum())
        if not nvox:
            continue
        spec = palette_spec(b)
        f1, f2, rho, _ = acoustic_contrast(spec)
        mass += nvox * pitch ** 3 * rho
        f1s.append((f1, nvox)); f2s.append((f2, nvox))
        per[str(resolve_material(spec).get("key", spec))] = nvox
    g = goal_vector(occ.astype(np.float64))
    w = lambda pairs: float(sum(a * b for a, b in pairs) / max(sum(b for _, b in pairs), 1))
    return {"voxels": int(occ.sum()), "volume_mm3": vol * 1e9, "mass_mg": mass * 1e6, "voxels_per_material": per,
            "gorkov_f1_mean": w(f1s), "gorkov_f2_mean": w(f2s), "goal": {k: float(x) for k, x in zip(GOAL_NAMES, g)}}


# ----------------------------------------------------------------------------------------------------------
# functional verifiers (hub task #92, INS-41): what an object DOES, with gradients
# ----------------------------------------------------------------------------------------------------------
# Five numbers replace the 11 shape descriptors as the RENDER goal:
#   focal_gain_up_db / _down_db   change of |p|^2 at a point 5 mm above / below the origin when the object is put in the
#                                 chamber, 160 kHz, ports phased onto that point. Incident field: the cached r = 120 mm
#                                 operator (holo/runs/he3_closed_chamber_r120_p12_ops.npz). Scattering: first Born, one
#                                 Rayleigh bead per voxel (the scatterer of Prime's LISTEN operator), free-space path from
#                                 voxel to focus (the chamber's echo of the scattered wave is left out).
#   log10_stiffness_xy / _yx      log10 of k / E in metres: 8-node hexahedra (nu = 0.3) on the voxels, the first occupied
#                                 slice along x (y) clamped, a unit force along y (x) spread over the last. One element
#                                 through a thin leaf is shear-locked: the figure ranks shapes, it is not a design value.
#   clearance_mm                  DOVETAIL: 2 min max(d_tail, d_pocket) (the shoulders touch by construction); SPUR_GEAR: the same
#                                 against an identical gear at centre distance 2 r_pitch, turned half a pitch. Computed on
#                                 the program (0.3 mm is below a voxel); NaN for programs with neither motif.
# The first four are functions of the voxels with analytic gradients (the stiffness gradient is the self-adjoint
# compliance sensitivity). Clearance is differentiated by central differences on the program arguments.
# Registers: SIMULATED (focal gain), DERIVED (stiffness, clearance). None is a measurement.
FUNCTION_NAMES = ("focal_gain_up_db", "focal_gain_down_db", "log10_stiffness_xy", "log10_stiffness_yx", "clearance_mm")
VOXEL_FUNCTIONS = 4                                    # the first four are voxel functions
FOCAL_OPS = RUNS / "he3_closed_chamber_r120_p12_ops.npz"
FOCI_M = ((0.0, 0.0, 5.0e-3), (0.0, 0.0, -5.0e-3))
FOCAL_HZ = 160000.0
STIFFNESS_FLOOR = -7.0                                 # log10(k / E, m) reported for an object with no load path
SIMP_POWER, E_VOID = 3.0, 1.0e-6
SOFT_TAU_M = 0.12e-3                                   # width of the occupancy edge used for gradients
CONTINUOUS = {"SPHERE": (0, 1, 2, 3), "BOX": (0, 1, 2, 3, 4, 5), "CYL": (0, 1, 2, 3, 4), "TORUS": (0, 1, 2, 3, 4), "CONE": (0, 1, 2, 3, 4),
              "PRISM": (0, 1, 2, 3, 4), "HELIX": (0, 1, 2), "OFFSET": (0,), "TRANSLATE": (0, 1, 2), "SPUR_GEAR": (1, 2, 3, 4),
              "FLEXURE": (0, 1, 2, 3), "PHASE_SHIM": (0, 1, 2, 3), "DOVETAIL": (0, 1, 2, 3, 4), "REPEAT": (0,)}   # arguments a refine may move
_FOCAL_CACHE: dict[str, Any] = {}


def focal_operator(ops_path: str | Path | None = None, n: int = 12, field: dict | None = None) -> dict[str, np.ndarray]:
    """p0 (K,) and a (K, n^3), complex: the pressure at focus k is p0[k] + a[k] . v for occupancy v.

    field (tests, other chambers): {"points" (N, 3), "H" (ports, N), "gradH" (3, ports, N), "frequency", "sound_speed"}
    for one tone; by default the 160 kHz tone of the cached r = 120 mm operator."""
    key = str(ops_path or FOCAL_OPS) + ":%d" % n
    cached = field is None
    if cached and key in _FOCAL_CACHE:
        return _FOCAL_CACHE[key]
    from holo import holo_equation as he
    from holo.goal_cadence import BEAD_RADIUS_M

    if field is None:
        z = np.load(ops_path or FOCAL_OPS)
        t = int(np.argmin(np.abs(z["frequencies"] - FOCAL_HZ)))
        field = {"points": z["points"], "H": z["H"][t], "gradH": z["gradH"][:, t], "frequency": float(z["frequencies"][t]), "sound_speed": float(z["sound_speed"])}
    pts, grid = np.asarray(field["points"], dtype=np.float64), grid_points(n)
    look = {tuple(np.round(q * 1e6).astype(int)): i for i, q in enumerate(pts)}
    try:
        idx = np.array([look[tuple(np.round(q * 1e6).astype(int))] for q in grid])
        fidx = [look[tuple(np.round(np.array(q) * 1e6).astype(int))] for q in FOCI_M]
    except KeyError as exc:
        raise ValueError("voxel centres and foci must be points of the operator") from exc
    f1, f2, _ = he.contrast_factors("eps_foam_30", field["sound_speed"])
    vol, k = 4.0 / 3.0 * math.pi * BEAD_RADIUS_M ** 3, 2 * math.pi * field["frequency"] / field["sound_speed"]
    H, G = np.asarray(field["H"]).astype(np.complex128), np.asarray(field["gradH"]).astype(np.complex128)
    p0, a = [], []
    for fi, foc in zip(fidx, FOCI_M):
        u = np.conj(H[:, fi]) / np.maximum(np.abs(H[:, fi]), 1e-30)          # every port at unit amplitude, phased onto the focus
        pin, gin = u @ H[:, idx], np.einsum("p,apv->av", u, G[:, :, idx])
        d = grid - np.array(foc)
        r = np.linalg.norm(d, axis=1)
        rs = np.where(r > 1e-9, r, 1.0)
        g0 = np.exp(1j * k * rs) / rs
        dg = ((1j * k - 1.0 / rs) * g0)[None, :] * (d / rs[:, None]).T        # gradient of the free-space wave at the voxel
        row = vol / (4 * math.pi) * (k * k * f1 * g0 * pin - 1.5 * f2 * (dg * gin).sum(0))
        a.append(np.where(r > 1e-9, row, 0.0)); p0.append(u @ H[:, fi])            # a voxel on the focus itself is left out
    op = {"p0": np.array(p0), "a": np.array(a)}
    if cached:
        _FOCAL_CACHE[key] = op
    return op


def focal_gain_db(v: np.ndarray, op: dict | None = None, grad: bool = False) -> Any:
    """(B, K) dB for occupancies v (B, n, n, n) or (B, V); with grad=True also d / dv (B, K, V)."""
    op = focal_operator() if op is None else op
    flat = np.asarray(v, dtype=np.float64).reshape(len(v), -1)
    p = op["p0"][None, :] + flat @ op["a"].T
    pw2 = np.maximum(np.abs(p) ** 2, 1e-300)
    val = 10.0 * np.log10(pw2 / np.abs(op["p0"][None, :]) ** 2)
    if not grad:
        return val
    return val, (20.0 / math.log(10.0)) * np.real(np.conj(p)[:, :, None] * op["a"][None]) / pw2[:, :, None]


def _hex_stiffness(nu: float = 0.3) -> np.ndarray:
    """24 x 24 stiffness of a unit cube of unit modulus (8 nodes, node 4 i + 2 j + k, dof 3 node + axis, 2x2x2 Gauss)."""
    nodes = np.array([(i, j, k) for i in (-1.0, 1.0) for j in (-1.0, 1.0) for k in (-1.0, 1.0)])
    lam, mu = nu / ((1 + nu) * (1 - 2 * nu)), 1.0 / (2 * (1 + nu))
    D = np.zeros((6, 6)); D[:3, :3] = lam; D[np.arange(3), np.arange(3)] += 2 * mu; D[np.arange(3, 6), np.arange(3, 6)] = mu
    g, K = 1.0 / math.sqrt(3.0), np.zeros((24, 24))
    for xi in [(a, b, c) for a in (-g, g) for b in (-g, g) for c in (-g, g)]:
        dN = np.stack([0.25 * nodes[:, d] * (1 + nodes[:, (d + 1) % 3] * xi[(d + 1) % 3]) * (1 + nodes[:, (d + 2) % 3] * xi[(d + 2) % 3]) for d in range(3)], axis=1)
        B = np.zeros((6, 24))
        for a in range(8):
            dx, dy, dz = dN[a]
            B[:, 3 * a:3 * a + 3] = [[dx, 0, 0], [0, dy, 0], [0, 0, dz], [dy, dx, 0], [0, dz, dy], [dz, 0, dx]]
        K += B.T @ D @ B / 8.0
    return K


_KHEX = _hex_stiffness()
_CORNER = np.array([(i, j, k) for i in (0, 1) for j in (0, 1) for k in (0, 1)])


def _stiffness_one(v: np.ndarray, pitch: float, grad: bool) -> tuple[float, np.ndarray | None]:
    """log10(k / E, m) of one grid v (n, n, n) clamped at its first occupied x slice and pushed along y at its last."""
    n = v.shape[0]
    g = np.zeros(v.shape) if grad else None
    hard = v > 0.5
    xs = np.nonzero(hard.any(axis=(1, 2)))[0]
    if len(xs) == 0:
        return STIFFNESS_FLOOR, g
    i0, i1 = int(xs[0]), int(xs[-1])
    act = np.argwhere(v > 0.05)
    node = lambda ijk: (ijk[..., 0] * (n + 1) + ijk[..., 1]) * (n + 1) + ijk[..., 2]
    en = node(act[:, None, :] + _CORNER[None])                               # (elements, 8) grid node ids
    ids, comp = np.unique(en, return_inverse=True)
    comp = np.asarray(comp).reshape(en.shape)
    dof = (3 * comp[:, :, None] + np.arange(3)[None, None, :]).reshape(len(act), 24)
    ve = v[act[:, 0], act[:, 1], act[:, 2]]
    Ee = E_VOID + ve ** SIMP_POWER
    nd = 3 * len(ids)
    sparse = None
    if nd > 3000:                                                            # volumetric grids (task #100): sparse assembly and solve
        try:
            import scipy.sparse as sp
            import scipy.sparse.linalg as spl
            sparse = (sp, spl)
        except ImportError:
            pass
    if sparse is None:
        K = np.zeros((nd, nd))
        np.add.at(K, (dof[:, :, None], dof[:, None, :]), Ee[:, None, None] * _KHEX[None])
    else:
        rows, cols_ = np.broadcast_arrays(dof[:, :, None], dof[:, None, :])
        K = sparse[0].csr_matrix(((Ee[:, None, None] * _KHEX[None]).ravel(), (rows.ravel(), cols_.ravel())), shape=(nd, nd))
    nx = ids // ((n + 1) ** 2)
    last = act[(act[:, 0] == i1) & hard[act[:, 0], act[:, 1], act[:, 2]]]
    load_nodes = np.unique(node(last[:, None, :] + _CORNER[None][:, _CORNER[:, 0] == 1]))
    f = np.zeros(nd)
    f[3 * np.searchsorted(ids, load_nodes) + 1] = 1.0 / len(load_nodes)
    free = np.repeat(nx > i0, 3)
    if not free.any():
        return STIFFNESS_FLOOR, g
    u = np.zeros(nd)
    if sparse is None:
        Kff = K[np.ix_(free, free)]
        Kff[np.diag_indices_from(Kff)] += 1e-9 * np.trace(Kff) / len(Kff)    # parts with no path to the clamp stay solvable
        u[free] = np.linalg.solve(Kff, f[free])
    else:
        fi = np.nonzero(free)[0]
        Kff = K[fi][:, fi].tocsc()
        Kff = Kff + sparse[0].identity(len(fi), format="csc") * (1e-9 * Kff.diagonal().sum() / len(fi))
        u[free] = sparse[1].spsolve(Kff, f[free])
    c = float(f @ u)                                                         # displacement under the unit force, in 1 / (E pitch)
    val = math.log10(pitch / c) if c > 0 else STIFFNESS_FLOOR
    if val <= STIFFNESS_FLOOR:
        return STIFFNESS_FLOOR, g
    if grad:
        ue = u[dof]
        dc = -(SIMP_POWER * ve ** (SIMP_POWER - 1)) * np.einsum("ei,ij,ej->e", ue, _KHEX, ue)
        g[act[:, 0], act[:, 1], act[:, 2]] = -dc / (c * math.log(10.0))
    return val, g


def stiffness_log10(v: np.ndarray, pitch: float = 1.0e-3, grad: bool = False) -> Any:
    """(B, 2): log10(k / E, m) clamped along x and pushed along y, and clamped along y and pushed along x."""
    v = np.asarray(v, dtype=np.float64).reshape(len(v), *([round(np.asarray(v[0]).size ** (1 / 3))] * 3))
    val, gr = np.zeros((len(v), 2)), np.zeros((len(v), 2, v[0].size))
    for b, vb in enumerate(v):
        a, ga = _stiffness_one(vb, pitch, grad)
        c, gc_ = _stiffness_one(vb.transpose(1, 0, 2), pitch, grad)
        val[b] = a, c
        if grad:
            gr[b, 0], gr[b, 1] = ga.ravel(), gc_.transpose(1, 0, 2).ravel()
    return (val, gr) if grad else val


def voxel_function(v: np.ndarray, op: dict | None = None, pitch: float = 1.0e-3, grad: bool = False) -> Any:
    """(B, 4) focal gains and stiffnesses of occupancies in [0, 1]; with grad=True also the Jacobian (B, 4, V)."""
    v = np.asarray(v, dtype=np.float64)
    v = v.reshape(-1, *v.shape[-3:]) if v.ndim >= 3 else v
    if grad:
        (fv, fg), (sv, sg) = focal_gain_db(v, op, True), stiffness_log10(v, pitch, True)
        return np.concatenate([fv, sv], axis=1), np.concatenate([fg, sg], axis=1)
    return np.concatenate([focal_gain_db(v, op), stiffness_log10(v, pitch)], axis=1)


def clearance_mm(ast_or_prog: Any, step: float = 0.025e-3) -> float:
    """Fit clearance of the first DOVETAIL or SPUR_GEAR of a program, mm (negative: the parts overlap). NaN without one."""
    ast = disassemble(ast_or_prog) if isinstance(ast_or_prog, (bytes, bytearray)) else ast_or_prog
    ins = next((i for i in ast["body"] if i[0] in ("DOVETAIL", "SPUR_GEAR")), None)
    if ins is None:
        return float("nan")
    a = ins[1:]
    if ins[0] == "DOVETAIL":
        W, dep = a[0] * UNIT_M, max(a[1], 1) * UNIT_M
        xs, ys = np.arange(-W - 3 * step, W + 3 * step, step), np.arange(1.0e-4, dep + 1.0e-3, step)
        X, Y = np.meshgrid(xs, ys, indexing="ij")
        p = np.stack([X.ravel(), Y.ravel(), np.zeros(X.size)], axis=1)
        _, female, tail = _dovetail_parts(a)                                 # the shoulders of the two halves touch by construction: the fit is the tail in its pocket
        return float(2e3 * np.maximum(tail(p), female(p)).min())
    n, rp, dep = max(3, int(a[0])), a[1] * UNIT_M, a[2] * UNIT_M
    gear = _motif("SPUR_GEAR", (n, a[1], a[2], a[3], 0), 0, 1)                # bore left out: it is not part of the mesh
    xs, ys = np.arange(rp - dep, rp + dep + step / 2, step), np.arange(-math.pi * rp / n, math.pi * rp / n + step / 2, step)
    X, Y = np.meshgrid(xs, ys, indexing="ij")
    p = np.stack([X.ravel(), Y.ravel(), np.zeros(X.size)], axis=1)
    th = math.pi + math.pi / n                                               # the mate faces back and is turned half a pitch
    Rm = np.array([[math.cos(th), math.sin(th), 0], [-math.sin(th), math.cos(th), 0], [0, 0, 1]])
    return float(2e3 * np.maximum(gear(p)[0], gear((p - np.array([2 * rp, 0, 0])) @ Rm.T)[0]).min())


def function_vector(prog: Any, op: dict | None = None, n: int = 12) -> np.ndarray:
    """The five functional numbers of a program (bytes or AST with float arguments), from its hard voxels."""
    ast = disassemble(prog) if isinstance(prog, (bytes, bytearray)) else prog
    d, _ = compile_ast(ast)(grid_points(n))
    return np.r_[voxel_function((d < 0).astype(np.float64).reshape(1, n, n, n), op)[0], clearance_mm(ast)]


def function_goals(programs: list, op: dict | None = None) -> np.ndarray:
    return np.array([function_vector(p, op) for p in programs])


def function_scale(F: np.ndarray) -> np.ndarray:
    """Per-function spread of a library (ignoring NaN): the unit goal errors are quoted in."""
    return np.array([max(float(np.nanstd(F[:, k])), 1e-3) if np.isfinite(F[:, k]).any() else 1.0 for k in range(F.shape[1])])


def function_error(F: np.ndarray, target: np.ndarray, scale: np.ndarray) -> np.ndarray:
    """RMS over the functions the TARGET has of (F - target) / scale; a function the object lacks counts as 3 scales off."""
    F, target = np.atleast_2d(F), np.atleast_2d(target)
    d = np.where(np.isfinite(F), (F - target) / scale, 3.0)
    on = np.isfinite(target)
    return np.sqrt((np.where(on, d, 0.0) ** 2).sum(1) / np.maximum(on.sum(1), 1))


def retrieve(F_lib: np.ndarray, targets: np.ndarray, scale: np.ndarray) -> np.ndarray:
    """Index of the library program whose function is nearest to each target."""
    return np.array([int(np.argmin(function_error(F_lib, t[None], scale))) for t in np.atleast_2d(targets)])


def soft_voxelize(ast: dict[str, Any], n: int = 12, pitch: float = 1.0e-3, tau: float = SOFT_TAU_M) -> np.ndarray:
    d, _ = compile_ast(ast)(grid_points(n, pitch))
    return (1.0 / (1.0 + np.exp(np.clip(d / tau, -40, 40)))).reshape(n, n, n)


def _slots(ast: dict[str, Any]) -> list[tuple[int, int, int, int]]:
    """(instruction, argument, low, high) of every argument a refine may move."""
    out = []
    for i, ins in enumerate(ast["body"]):
        for j in CONTINUOUS.get(ins[0], ()):
            lo, hi = (-128, 127) if j in SIGNED.get(ins[0], ()) else (0, 255)
            out.append((i, j, lo, hi))
    return out


def _with_args(ast: dict[str, Any], slots: list, x: Any) -> dict[str, Any]:
    body = [list(ins) for ins in ast["body"]]
    for (i, j, _, _), val in zip(slots, x):
        body[i][1 + j] = val
    return dict(ast, body=[tuple(b) for b in body])


def refine_program(prog: bytes, target: np.ndarray, scale: np.ndarray, steps: int = 8, op: dict | None = None, min_voxels: int = 8, search_sweeps: int = 2) -> dict[str, Any]:
    """Retrieve -> Differentiable Refine in program space. Levenberg-Marquardt on the continuous arguments of `prog`
    towards the functional `target`; the Jacobian is (analytic d function / d voxels) x (d soft voxels / d argument),
    plus central differences for the clearance. A step is kept only if the ROUNDED program, scored on its hard voxels,
    is closer to the target: the verifier decides, and the result is always a valid byte program. After the gradient
    steps stall, up to `search_sweeps` sweeps of a one-argument search (+-0.4, +-0.1 mm) run on the same verifier;
    `gradient_error` is the error before that search."""
    ast0 = disassemble(prog)
    slots = _slots(ast0)
    x = np.array([ast0["body"][i][1 + j] for i, j, _, _ in slots], dtype=np.float64)
    lo, hi = np.array([s[2] for s in slots], dtype=np.float64), np.array([s[3] for s in slots], dtype=np.float64)
    on = np.isfinite(target)
    resid = lambda F: np.where(on & np.isfinite(F), (F - target) / scale, np.where(on, 3.0, 0.0))
    F = F_start = function_vector(prog, op)
    r = resid(F)
    start_err, lam, kept, evals = float(function_error(F, target, scale)[0]), 1.0, 0, 1
    for _ in range(steps if len(slots) else 0):
        ast = _with_args(ast0, slots, [int(v) for v in x])
        v = soft_voxelize(ast)
        _, g4 = voxel_function(v[None], op, grad=True)
        J = np.zeros((len(FUNCTION_NAMES), len(x)))
        for p in range(len(x)):
            xp, xm = x.copy(), x.copy()
            xp[p] += 1.0; xm[p] -= 1.0
            ap, am = _with_args(ast0, slots, xp), _with_args(ast0, slots, xm)
            J[:VOXEL_FUNCTIONS, p] = g4[0] @ ((soft_voxelize(ap) - soft_voxelize(am)).ravel() / 2.0)
            if on[-1] and np.isfinite(F[-1]):
                J[-1, p] = (clearance_mm(ap) - clearance_mm(am)) / 2.0
        Jm = J / scale[:, None] * (on & np.isfinite(F))[:, None]
        moved = False
        for _try in range(4):
            dx = -np.linalg.solve(Jm.T @ Jm + lam * np.eye(len(x)), Jm.T @ r)
            xn = np.clip(np.rint(x + np.clip(dx, -8, 8)), lo, hi)
            if np.array_equal(xn, x):
                lam *= 0.3
                continue
            cand = _with_args(ast0, slots, [int(q) for q in xn])
            try:
                d, _ = compile_ast(cand)(grid_points(12))
            except ProgramError:
                lam *= 4.0
                continue
            evals += 1
            Fn = np.r_[voxel_function((d < 0).astype(np.float64).reshape(1, 12, 12, 12), op)[0], clearance_mm(cand)]
            if int((d < 0).sum()) >= min_voxels and float((resid(Fn) ** 2).sum()) < float((r ** 2).sum()):
                x, F, r, lam, moved, kept = xn, Fn, resid(Fn), lam * 0.5, True, kept + 1
                break
            lam *= 4.0
        if not moved:
            break
    grad_err, grad_kept = float(function_error(F, target, scale)[0]), kept

    def hard(xn):
        cand = _with_args(ast0, slots, [int(q) for q in xn])
        try:
            d, _ = compile_ast(cand)(grid_points(12))
        except ProgramError:
            return None
        if int((d < 0).sum()) < min_voxels:
            return None
        return np.r_[voxel_function((d < 0).astype(np.float64).reshape(1, 12, 12, 12), op)[0], clearance_mm(cand)]

    for _sweep in range(search_sweeps if len(slots) else 0):                 # what the soft Jacobian cannot see: one argument at a time, on the verifier
        moved = False
        for p in range(len(x)):
            for step in (4.0, -4.0, 1.0, -1.0):
                xn = x.copy(); xn[p] = min(max(xn[p] + step, lo[p]), hi[p])
                if xn[p] == x[p]:
                    continue
                Fn = hard(xn); evals += 1
                if Fn is not None and float((resid(Fn) ** 2).sum()) < float((r ** 2).sum()):
                    x, F, r, moved, kept = xn, Fn, resid(Fn), True, kept + 1
                    break
        if not moved:
            break
    ast = _with_args(ast0, slots, [int(v) for v in x])
    out = assemble(ast["family"], ast["palette"], ast["body"])
    return {"program": out, "function": F, "error": float(function_error(F, target, scale)[0]), "start_error": start_err, "start_function": F_start, "gradient_error": grad_err,
            "gradient_steps_kept": grad_kept, "steps_kept": kept, "verifier_calls": evals, "arguments": len(x)}


def refine_voxels(hint: np.ndarray, target: np.ndarray, scale: np.ndarray, steps: int = 30, lr: float = 0.3, op: dict | None = None) -> np.ndarray:
    """The #80 baseline with the new goal: Adam on voxel logits (start +-4 from the hint) towards the four voxel
    functions. Returns the soft object (n, n, n); it has no program."""
    logit = 8.0 * hint.astype(np.float64) - 4.0
    m, s2 = np.zeros_like(logit), np.zeros_like(logit)
    on = np.isfinite(target[:VOXEL_FUNCTIONS])
    for it in range(1, steps + 1):
        v = 1.0 / (1.0 + np.exp(-logit))
        F, g = voxel_function(v[None], op, grad=True)
        w = np.where(on, (F[0] - target[:VOXEL_FUNCTIONS]) / scale[:VOXEL_FUNCTIONS] ** 2, 0.0)
        gl = (w @ g[0]).reshape(v.shape) * v * (1 - v)
        m, s2 = 0.9 * m + 0.1 * gl, 0.999 * s2 + 0.001 * gl * gl
        logit = logit - lr * (m / (1 - 0.9 ** it)) / (np.sqrt(s2 / (1 - 0.999 ** it)) + 1e-8)
    return 1.0 / (1.0 + np.exp(-logit))


def retrieve_refine(per_seen: int = 100, per_held: int = 16, steps: int = 8, seed: int = 92, log: Any = print) -> dict[str, Any]:
    """Functional RENDER on unseen families: the goal is the function of a HELD-OUT object, the library is SEEN
    families only. Returns the refined programs and the errors of every arm, in library standard deviations."""
    t0 = time.time()
    op = focal_operator()
    lib = dataset(SEEN_FAMILIES, per_seen, seed0=0)
    F_lib = function_goals(lib["programs"], op)
    scale = function_scale(F_lib)
    held = dataset(HELD_OUT_FAMILIES, per_held, seed0=30000)                 # seeds no receipt has used
    T = function_goals(held["programs"], op)
    log("library %d seen-family programs, %d held-out goals, function scale %s (%.0f s)" % (len(lib["programs"]), len(T), np.round(scale, 3).tolist(), time.time() - t0))
    rng = np.random.default_rng(seed)
    near, rand = retrieve(F_lib, T, scale), rng.integers(0, len(lib["programs"]), size=len(T))
    rows, t_ref = [], 0.0
    for i, t in enumerate(T):
        t1 = time.time()
        ref = refine_program(lib["programs"][near[i]], t, scale, steps, op)
        t_ref += time.time() - t1
        ref_rand = refine_program(lib["programs"][rand[i]], t, scale, steps, op)
        hint = (lib["grids"][near[i]] > 0).astype(np.float64)
        vox = (refine_voxels(hint, t, scale, op=op) > 0.5).astype(np.float64)
        Fv = np.r_[voxel_function(vox[None], op)[0], np.nan]
        on4 = np.r_[np.isfinite(t[:VOXEL_FUNCTIONS]), False]
        e4 = lambda F: float(np.sqrt((np.where(on4, (F - t) / scale, 0.0) ** 2).sum() / max(on4.sum(), 1)))
        rows.append({"family": held["family"][i], "seed": held["seed"][i], "target": t, "retrieved_family": lib["family"][near[i]], "retrieved_program": lib["programs"][near[i]],
                     "program": ref["program"], "function": ref["function"], "retrieved_function": ref["start_function"], "error_retrieved": ref["start_error"],
                     "error_gradient_refined": ref["gradient_error"], "error_refined": ref["error"], "gradient_steps_kept": ref["gradient_steps_kept"],
                     "error_random_start_refined": ref_rand["error"], "error_random_start": ref_rand["start_error"], "error_library_mean": float(function_error(np.nanmean(F_lib, 0), t, scale)[0]),
                     "steps_kept": ref["steps_kept"], "verifier_calls": ref["verifier_calls"], "arguments": ref["arguments"],
                     "voxel_refine_error_4": e4(Fv), "retrieved_error_4": e4(F_lib[near[i]]), "program_refine_error_4": e4(ref["function"]),
                     "voxel_refine_voxels": vox, "truth_voxels": (held["grids"][i] > 0)})
        if (i + 1) % 16 == 0:
            log("  %d / %d goals, refine %.2f s each" % (i + 1, len(T), t_ref / (i + 1)))
    return {"rows": rows, "scale": scale, "library_function": F_lib, "library": lib, "seconds_per_refine": t_ref / max(len(T), 1), "op": op, "seconds": time.time() - t0}


def _nanmean(x: list) -> float | None:
    a = np.array(x, dtype=np.float64)
    return float(a[np.isfinite(a)].mean()) if np.isfinite(a).any() else None


def summarise_volumetric(res: dict[str, Any]) -> dict[str, Any]:
    rows = res["rows"]
    out = {}
    for split in ("held_out", "seen_new_seed"):
        sel = [r for r in rows if r["split"] == split]
        if not sel:
            continue
        d = {"targets": len(sel), "families": sorted({r["family"] for r in sel}),
             "field_iou_mean": {k: float(np.mean([r["field_iou"][k] for r in sel])) for k in sel[0]["field_iou"]},
             "retrieved_shape_iou_mean": float(np.mean([r["retrieved"]["shape_iou"] for r in sel]))}
        if "verified" in sel[0]:
            arms = list(sel[0]["verified"])
            d["printed_iou_mean"] = {k: float(np.mean([r["verified"][k]["printed_iou"] for r in sel])) for k in arms}
            d["optical_path_cosine_mean"] = {k: float(np.mean([r["verified"][k]["optical_path_cosine_x"] for r in sel])) for k in arms}
            d["stiffness_error_log10_median"] = {k: float(np.median([r["verified"][k]["stiffness_abs_error_log10"] for r in sel])) for k in arms}
            d["capture_in_target_mean"] = {k: float(np.mean([np.mean([x["capture_in_target"] for x in r["verified"][k]["per_species"].values()]) for r in sel])) for k in arms}
            d["commits"] = int(sum(r["commit"]["commit"] for r in sel))
            d["commit_reasons"] = {}
            for r in sel:
                for why in r["commit"]["reasons"]:
                    d["commit_reasons"][why] = d["commit_reasons"].get(why, 0) + 1
            d["ideal_mould_would_commit"] = int(sum(vol_commit(r["verified"]["ideal_quarter_wave_mould"])["commit"] for r in sel))
        d["per_family"] = {f: {"field_iou_retrieve_refine": float(np.mean([r["field_iou"]["retrieve_refine"] for r in sel if r["family"] == f])),
                               **({"printed_iou_retrieve_refine": float(np.mean([r["verified"]["retrieve_refine"]["printed_iou"] for r in sel if r["family"] == f])),
                                   "printed_iou_ideal_mould": float(np.mean([r["verified"]["ideal_quarter_wave_mould"]["printed_iou"] for r in sel if r["family"] == f])),
                                   "commits": int(sum(r["commit"]["commit"] for r in sel if r["family"] == f))} if "verified" in sel[0] else {})}
                           for f in sorted({r["family"] for r in sel})}
        out[split] = d
    return out


def _merge_receipt(path: Path, key: str, section: dict) -> None:
    """Sections of the #100 receipt are written by two commands (volumetric here, u0ps in the surgeon): merge, do not clobber."""
    cur = json.loads(path.read_text()) if path.exists() else {}
    cur.update({"receipt": "prime_v2_volumetric", "task": 100, "insight": "INS-43", "status": "SIMULATED"})
    cur[key] = section
    cur["generated_utc"] = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")
    path.write_text(json.dumps(cur, indent=1, default=lambda o: o.tolist() if hasattr(o, "tolist") else str(o)))


PRIME_V2_RECEIPT = RUNS / "prime_v2_volumetric.json"


def run_volumetric(quick: bool = False, log: Any = print, out_path: str | Path | None = None, ports_list: tuple = (12, 36)) -> dict[str, Any]:
    """Task #100 part 1: volumetric single-shot Retrieve -> Refine for 12 and 36 ports, Verify-Before-Commit."""
    t0 = time.time()
    by_ports = {}
    for ports in ports_list:
        res = volumetric_retrieve_refine(per_seen=2 if quick else 5, per_target=1 if quick else 4, iters=20 if quick else 60, lib_iters=60 if quick else 300, log=log, ports=ports)
        summ = summarise_volumetric(res)
        by_ports[str(ports)] = {"summary": summ, "rows": [{k: v for k, v in r.items()} for r in res["rows"]], "library": res["library"], "operator": res["operator"],
                                "seconds": round(res["seconds"], 1)}
        for split, d in summ.items():
            log("%d ports, %s: field IoU %s | printed IoU %s | commits %s / %d (ideal mould would commit %s) | reasons %s" % (
                ports, split, {k: round(v, 3) for k, v in d["field_iou_mean"].items()}, {k: round(v, 3) for k, v in d.get("printed_iou_mean", {}).items()},
                d.get("commits"), d["targets"], d.get("ideal_mould_would_commit"), d.get("commit_reasons")))
    section = {"question": "can one field per target (12 or 36 ports x 5 tones, played together) mould continuous volumetric shapes in the Rev S water-filled chamber, "
                           "and does Retrieve (nearest seen-family exemplar's drive) -> Refine (L-BFGS on the drive) beat a random start on held-out families?",
               "families": {"seen": list(VOL_FAMILIES_SEEN), "held_out": list(VOL_FAMILIES_HELD_OUT)}, "grid": {"n": VOL_N, "pitch_m": VOL_PITCH, "centre": "mid-gap on the axis"},
               "medium": VOL_MEDIUM, "species": {str(k): dict(v, f1_f2_density=vol_contrast(k)) for k, v in VOL_SPECIES.items()},
               "verify": {"drift_seconds": VOL_T_MAX, "steps": VOL_STEPS, "parcels_per_voxel": VOL_CAP, "feedstock_over_target_packed_volume": VOL_FEED,
                          "commit_rule": vol_commit.__doc__.strip(), "ideal_mould": ideal_mould.__doc__.strip()},
               "by_ports": by_ports,
               "limits": ["medium, feedstock and end reflection ASSUMED, to sync with #98 S-VOL1; the glass wall is rigid in the duct-mode model, which water makes less true than air",
                          "wafer face velocity is the air-loaded solid FEM: water loading changes its shape; absolute pressure set by p_ref, not volts",
                          "first-order Gor'kov on isolated particles; no acoustic streaming, no particle-particle forces beyond the excluded-volume spill",
                          "feedstock is seeded only inside the 32 mm print cube", "the optical cure is ideal: exactly the target voxels, single shot",
                          "voxel FEM stiffness per unit modulus on 1 mm hexahedra (cured solid assumed homogeneous)", "one seed per target"],
               "seconds": round(time.time() - t0, 1)}
    _merge_receipt(PRIME_V2_RECEIPT if out_path is None else Path(out_path), "volumetric_single_shot", section)
    return section


def summarise_retrieve_refine(rr: dict[str, Any]) -> dict[str, Any]:
    rows = rr["rows"]
    keys = ("error_library_mean", "error_random_start", "error_random_start_refined", "error_retrieved", "error_gradient_refined", "error_refined", "retrieved_error_4", "program_refine_error_4", "voxel_refine_error_4")
    agg = lambda sel: {k: float(np.mean([r[k] for r in sel])) for k in keys}
    fams = sorted({r["family"] for r in rows})
    per_dim = {}
    for k, name in enumerate(FUNCTION_NAMES):
        sel = [r for r in rows if np.isfinite(r["target"][k])]
        per_dim[name] = {"goals": len(sel), "scale": float(rr["scale"][k]),
                         "abs_error_retrieved": _nanmean([abs(r["retrieved_function"][k] - r["target"][k]) for r in sel]),
                         "abs_error_refined": _nanmean([abs(r["function"][k] - r["target"][k]) for r in sel]),
                         "refined_lacks_function_share": float(np.mean([not np.isfinite(r["function"][k]) for r in sel])) if sel else None}
    return {"goals": len(rows), "unit": "RMS over the target's functions of (function - target) / library standard deviation; a missing function counts as 3",
            "mean": agg(rows), "per_family": {f: agg([r for r in rows if r["family"] == f]) for f in fams}, "per_function": per_dim,
            "gradient_steps_improve_on_retrieval_share": float(np.mean([r["error_gradient_refined"] < r["error_retrieved"] - 1e-12 for r in rows])),
            "refine_improves_on_retrieval_share": float(np.mean([r["error_refined"] < r["error_retrieved"] - 1e-12 for r in rows])),
            "refine_never_worse_than_retrieval": bool(all(r["error_refined"] <= r["error_retrieved"] + 1e-12 for r in rows)),
            "retrieved_family_counts": {f: int(sum(r["retrieved_family"] == f for r in rows)) for f in sorted({r["retrieved_family"] for r in rows})},
            "programs_valid": bool(all(is_valid(r["program"]) for r in rows)), "program_bytes_max": int(max(len(r["program"]) for r in rows)),
            "mean_gradient_steps_kept": float(np.mean([r["gradient_steps_kept"] for r in rows])), "mean_steps_kept": float(np.mean([r["steps_kept"] for r in rows])), "mean_verifier_calls": float(np.mean([r["verifier_calls"] for r in rows])),
            "seconds_per_refine": rr["seconds_per_refine"]}


# ----------------------------------------------------------------------------------------------------------
# volumetric single-shot targets (hub task #100, INS-43): one field moulds the whole shape, light locks it
# ----------------------------------------------------------------------------------------------------------
# A target is a program of one of VOL_FAMILIES, voxelised on a 32 mm cube at 1 mm in the middle of the Rev S chamber
# (r = 120 mm, gap 240 mm) filled with a density-matched aqueous medium. A .holo for it is (program, drive): 12 complex
# port amplitudes for each of the 5 comb tones, played together (time-averaged Gor'kov potentials add over tones).
#
#   field IoU           per species, the |T| voxels of lowest Gor'kov potential vs the target voxels T (surrogate)
#   drift + cure        Verify-Before-Commit: feedstock parcels seeded uniformly in the cube drift under -V grad U,
#                       residual buoyancy and Stokes drag for VOL_T_MAX s; then excluded volume: a voxel holds at most
#                       its packing and the excess spills to its lowest-potential neighbour (a pile spreading along the
#                       potential valley, iterated to rest). A voxel holding >= half its packing
#                       capacity is cured by the single-shot optical projection IF it is a target voxel. Printed =
#                       target voxels that are filled; scored by fill (printed IoU), concentration contrast, the
#                       optical path map of the printed part vs the target, and voxel-FEM stiffness (log10 k / E).
# Registers: SIMULATED. Medium, feedstock and reflection are ASSUMED here and must be synced to #98 S-VOL1 when its
# receipt lands. The wafer face velocity is the air-loaded solid-FEM one (water loading changes it; field SHAPES are
# what is scored, absolute pressures are set by VOL_MEDIUM["p_ref_pa"], not by volts).
VOL_FAMILIES_SEEN = ("ring", "hollow_cup", "lattice")
VOL_FAMILIES_HELD_OUT = ("helical_coil", "dual_index_lenslet")
VOL_FAMILIES = VOL_FAMILIES_SEEN + VOL_FAMILIES_HELD_OUT
VOL_N, VOL_PITCH = 32, 1.0e-3
VOL_MEDIUM = {"name": "density-matched aqueous medium (ASSUMED; sync to #98 S-VOL1)", "density": 1040.0, "sound_speed": 1500.0, "viscosity_pa_s": 1.2e-3,
              "optical_index": 1.34, "end_reflection": 0.79, "p_ref_pa": 2.5e5, "particle_radius_m": 25e-6, "packing": 0.6, "gravity": 9.81}
# feedstock: palette byte -> (density, bulk modulus Pa or None for the periodic-table value, optical index); DOCUMENTED
# handbook values; PDMS is the negative-contrast species of Shields et al. (Soft Matter 2014): it goes to pressure maxima
VOL_SPECIES = {202: {"key": "polystyrene", "density": 1050.0, "bulk_modulus": None, "optical_index": 1.59},
               206: {"key": "pdms", "density": 1030.0, "bulk_modulus": 1.09e9, "optical_index": 1.41}}
VOL_T_MAX, VOL_STEPS, VOL_CAP = 120.0, 1500, 8                                 # drift seconds, steps, parcels per voxel at packing
VOL_FEED = 4.0                     # feedstock in the cube = VOL_FEED x the target's packed volume (about 14 % solids for a 6 % target): what is not cured is recycled


def _vq(mm: float, scale_byte: int = 20) -> int:
    """mm -> program length units under SCALE scale_byte (scale = scale_byte / 8)."""
    return int(round(mm * 10.0 * 8.0 / scale_byte))


def generate_volumetric(family: str, seed: int) -> bytes:
    """Deterministic volumetric target program, about 20-30 mm across, centred on the origin."""
    if family not in VOL_FAMILIES:
        raise KeyError(family)
    rng = np.random.default_rng([100, VOL_FAMILIES.index(family), int(seed)])
    U = lambda a, b: float(rng.uniform(a, b))
    q = _vq
    fam_byte = FAMILIES.index("torus_ring")                                    # header family byte: nearest #74 family (the program body defines the shape)
    if family == "ring":
        body = [("TORUS", 0, 0, 0, q(U(8, 12)), q(U(2.2, 3.5)), int(rng.integers(0, 3)))]
        pal = [202]
    elif family == "hollow_cup":
        R, h, w = U(7, 11), U(5, 9), U(2.0, 3.5)
        body = [("CYL", 0, 0, 0, q(R), q(h), 2), ("CYL", 0, 0, q(w), q(R - w), q(h), 2), ("DIFF",)]
        pal, fam_byte = [202], FAMILIES.index("box_csg")
    elif family == "lattice":
        P, r = U(7, 9.5), U(1.0, 1.7)
        body = [("CYL", 0, 0, 0, q(r), q(P / 2), 0), ("CYL", 0, 0, 0, q(r), q(P / 2), 1), ("UNION",), ("CYL", 0, 0, 0, q(r), q(P / 2), 2), ("UNION",),
                ("REPEAT", q(P), 1)]
        pal, fam_byte = [202], FAMILIES.index("peg_array")
    elif family == "helical_coil":
        turns = int(rng.integers(8, 13))                                       # quarter turns
        body = [("HELIX", q(U(7, 11)), q(U(1.6, 2.6)), q(U(6, min(9.0, 21.0 / (turns / 4.0)))), turns)]   # coil height <= 21 mm
        pal, fam_byte = [202], FAMILIES.index("helix_thread")
    else:                                                                       # dual_index_lenslet: PS biconvex core, PDMS ring around it
        Rs, hh = U(12, 18), U(2.5, 4.0)
        ap = math.sqrt(Rs ** 2 - (Rs - hh) ** 2)
        r_in = min(ap + U(1.5, 2.5), 11.0)
        r_out = min(r_in + U(2.5, 4.0), 14.5)                                   # the cladding ring stays inside the 32 mm cube
        body = [("MAT", 0), ("SPHERE", 0, 0, q(Rs - hh), q(Rs)), ("SPHERE", 0, 0, -q(Rs - hh), q(Rs)), ("INTERSECT",),
                ("MAT", 1), ("CYL", 0, 0, 0, q(r_out), q(U(1.5, 2.5)), 2), ("CYL", 0, 0, 0, q(r_in), q(4.0), 2), ("DIFF",), ("UNION",)]
        pal, fam_byte = [202, 206], FAMILIES.index("cone_prism")
    body.append(("SCALE", 20))
    return assemble(FAMILIES[fam_byte], pal, body)


def voxelize_volumetric(prog: bytes) -> np.ndarray:
    return voxelize(prog, VOL_N, VOL_PITCH)


def species_masks(grid: np.ndarray, palette: list) -> dict[int, np.ndarray]:
    """Palette byte -> flat boolean target mask, for the species in VOL_SPECIES."""
    return {int(b): (grid.ravel() == i + 1) for i, b in enumerate(palette) if int(b) in VOL_SPECIES and (grid == i + 1).any()}


def vol_contrast(byte: int, medium: dict | None = None) -> tuple[float, float, float]:
    """(f1, f2, density) of a feedstock in the medium."""
    m = VOL_MEDIUM if medium is None else medium
    sp_ = VOL_SPECIES[int(byte)]
    if sp_["bulk_modulus"] is None:
        from holo.periodic_table import acoustic_contrast
        f1, f2, rho, _ = acoustic_contrast(sp_["key"], host_density=m["density"], host_sound_speed=m["sound_speed"])
        return f1, f2, rho
    rho = sp_["density"]
    return 1.0 - m["density"] * m["sound_speed"] ** 2 / sp_["bulk_modulus"], 2.0 * (rho - m["density"]) / (2.0 * rho + m["density"]), rho


_VOL_OP_CACHE: dict = {}


VOL_FACES = {12: "desktop200_ports6_O16x0.4_fem_face_velocity.npz", 36: "desktop200_ports18_O16x0.4_fem_face_velocity.npz"}


def volumetric_operator(medium: dict | None = None, log: Any = None, ports: int = 12) -> dict[str, Any]:
    """H (T, 12, V) Pa per unit drive and gradH (3, T, 12, V) on the 32 mm cube at mid-gap of the Rev S chamber filled
    with the medium: S-CH1 duct modes (holo/fem/chamber_closed.py) projected for the medium's wavelength, solid-FEM
    face velocity of the 6+6 O16 x 0.4 wafers (air-loaded: ASSUMED), end reflection medium["end_reflection"]."""
    m = VOL_MEDIUM if medium is None else medium
    key = json.dumps(m, sort_keys=True) + ":%d" % ports
    if key in _VOL_OP_CACHE:
        return _VOL_OP_CACHE[key]
    from holo import chamber_ops as co
    _, cc, _ = co._fem()
    z = np.load(RUNS / VOL_FACES[ports])
    xy, V, freqs = co._face_inputs(z)
    pts = grid_points(VOL_N, VOL_PITCH)
    c_air = cc.C0
    t0 = time.time()
    try:
        cc.C0 = m["sound_speed"]                                               # mode set and sampling for the medium's wavelength
        r = co.closed_chamber_field(xy, V, freqs, pts, gap=0.24, radius=0.12, r_src=co._geometry()["r_src"], reflection=m["end_reflection"],
                                    sound_speed=m["sound_speed"], derivatives=True, log=log)
    finally:
        cc.C0 = c_air
    scale = m["density"] / cc.RHO                                               # chamber_closed uses the air density in S = rho w v / kz
    op = {"H": r["H"].astype(np.complex128) * scale, "gradH": r["gradH"].astype(np.complex128) * scale, "frequencies": list(freqs), "points": pts,
          "medium": m, "ports": ports, "face": VOL_FACES[ports], "seconds": round(time.time() - t0, 1)}
    _VOL_OP_CACHE[key] = op
    return op


def _gorkov_ab(op: dict, byte: int) -> tuple[float, np.ndarray]:
    m = op["medium"]
    f1, f2, _ = vol_contrast(byte, m)
    w = 2 * math.pi * np.asarray(op["frequencies"])
    return f1 / (4 * m["density"] * m["sound_speed"] ** 2), 3 * f2 / (8 * m["density"] * w * w)


def gorkov_field(op: dict, u: np.ndarray, byte: int, grad: bool = False) -> Any:
    """U / V_p (J/m^3) on the grid for drive u (T, 12), summed over tones; with grad=True also the closure that maps
    dL/dU (V,) to dL/d conj(u) (T, 12)."""
    a, b = _gorkov_ab(op, byte)
    P = np.einsum("tp,tpv->tv", u, op["H"])
    G = np.einsum("tp,atpv->atv", u, op["gradH"])
    U = (a * np.abs(P) ** 2).sum(0) - (b[None, :, None] * np.abs(G) ** 2).sum((0, 1))
    if not grad:
        return U

    def back(w: np.ndarray) -> np.ndarray:
        return a * np.einsum("tpv,tv->tp", op["H"].conj(), w[None] * P) - np.einsum("t,atpv,atv->tp", b, op["gradH"].conj(), w[None, None] * G)
    return U, back


def _mould_loss(op: dict, u: np.ndarray, bias: np.ndarray, masks: dict, kappa: float = 3.0) -> tuple[float, np.ndarray, np.ndarray]:
    """Balanced logistic loss making each species' normalised potential low on its target voxels and high elsewhere.
    Returns loss, dL/d conj(u), dL/d bias."""
    L, gu, gb = 0.0, np.zeros_like(u), np.zeros(len(masks))
    for k, (byte, T) in enumerate(masks.items()):
        U, back = gorkov_field(op, u, byte, grad=True)
        mu, sd = U.mean(), U.std() + 1e-30
        Ut = (U - mu) / sd
        x = kappa * (Ut + bias[k])
        wi, wo = T / max(T.sum(), 1), (~T) / max((~T).sum(), 1)
        L += float((wi * np.logaddexp(0, x)).sum() + (wo * np.logaddexp(0, -x)).sum())
        sig = 1.0 / (1.0 + np.exp(-x))
        g = kappa * (wi * sig - wo * (1 - sig))                                 # dL/dUt
        gb[k] = g.sum()
        gU = (g - g.mean() - Ut * (g * Ut).mean()) / sd
        gu += back(gU)
    return L, gu, gb


def field_iou(op: dict, u: np.ndarray, masks: dict) -> dict[int, float]:
    """Per species: IoU of the |T| lowest-potential voxels with T."""
    out = {}
    for byte, T in masks.items():
        U = gorkov_field(op, u, byte)
        sel = np.zeros_like(T)
        sel[np.argsort(U)[:int(T.sum())]] = True
        out[byte] = float((sel & T).sum() / max((sel | T).sum(), 1))
    return out


def optimise_drive(op: dict, masks: dict, u0: np.ndarray | None = None, iters: int = 60, seed: int = 0) -> dict[str, Any]:
    """L-BFGS on the 2 x T x 12 real drive coordinates and one bias per species, from u0 (or a random drive)."""
    from scipy.optimize import minimize
    T_, P_ = op["H"].shape[:2]
    if u0 is None:
        rng = np.random.default_rng(seed)
        u0 = (rng.normal(size=(T_, P_)) + 1j * rng.normal(size=(T_, P_))) / math.sqrt(2)
    n = T_ * P_
    pack = lambda u, b: np.r_[u.real.ravel(), u.imag.ravel(), b]
    unpack = lambda x: ((x[:n] + 1j * x[n:2 * n]).reshape(T_, P_), x[2 * n:])

    def f(x):
        u, b = unpack(x)
        L, gu, gb = _mould_loss(op, u, b, masks)
        return L, np.r_[2 * gu.real.ravel(), 2 * gu.imag.ravel(), gb]
    t0 = time.time()
    L0 = f(pack(u0, np.zeros(len(masks))))[0]
    res = minimize(f, pack(u0, np.zeros(len(masks))), jac=True, method="L-BFGS-B", options={"maxiter": int(iters)}) if iters > 0 else None
    u = unpack(res.x)[0] if res is not None else u0
    u = u / np.abs(u).max()                                                     # the strongest port of the strongest tone at full drive
    return {"u": u, "loss_start": float(L0), "loss": float(res.fun) if res is not None else float(L0), "iters": int(res.nit) if res is not None else 0,
            "field_iou": field_iou(op, u, masks), "seconds": time.time() - t0}


def spill_excess(cnt: np.ndarray, U: np.ndarray, cap: float, max_passes: int = 600) -> tuple[np.ndarray, int]:
    """Excluded volume on the cube: every voxel above `cap` hands its excess to its lowest-potential neighbour that has
    room (or, if all are full, to its lowest-potential neighbour), until no voxel is over. Parcels are conserved."""
    n = round(len(cnt) ** (1 / 3))
    cnt = cnt.astype(np.float64).copy()
    ijk = np.stack(np.unravel_index(np.arange(n ** 3), (n, n, n)), 1)
    offs = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)])
    for it in range(max_passes):
        over = np.nonzero(cnt > cap + 1e-9)[0]
        if not len(over):
            return cnt, it
        nb = ijk[over][:, None, :] + offs[None]
        ok = ((nb >= 0) & (nb < n)).all(2)
        nid = np.where(ok, (np.clip(nb[..., 0], 0, n - 1) * n + np.clip(nb[..., 1], 0, n - 1)) * n + np.clip(nb[..., 2], 0, n - 1), 0)
        room = ok & (cnt[nid] < cap - 1e-9)
        score = np.where(room, U[nid], np.inf)
        score = np.where(room.any(1)[:, None], score, np.where(ok, U[nid], np.inf))
        dest = nid[np.arange(len(over)), np.argmin(score, 1)]
        excess = cnt[over] - cap
        cnt[over] = cap
        np.add.at(cnt, dest, excess)
    return cnt, max_passes


def drift_and_cure(op: dict, u: np.ndarray, masks: dict, seed: int = 0, medium: dict | None = None, U_override: dict | None = None) -> dict[str, Any]:
    """Verify-Before-Commit: feedstock parcels drift in the drive's field, the optical projection cures the filled target voxels.
    U_override {byte: U / V_p on the grid} replaces the drive's potentials (calibration of the verifier with an ideal mould)."""
    from scipy.ndimage import map_coordinates
    m = op["medium"] if medium is None else medium
    rng = np.random.default_rng(seed)
    n, h = VOL_N, VOL_PITCH
    a_p = m["particle_radius_m"]
    vol_p, drag = 4.0 / 3.0 * math.pi * a_p ** 3, 6 * math.pi * m["viscosity_pa_s"] * a_p
    pmax = np.abs(np.einsum("tp,tpv->tv", u, op["H"])).max()
    us = u * (m["p_ref_pa"] / pmax)                                              # peak pressure in the cube = p_ref (one tone)
    origin = -(n // 2) * h
    filled_all, report = np.zeros(n ** 3), {}
    phi_by = {}
    for byte, T in masks.items():
        U = (gorkov_field(op, us, byte) if U_override is None else np.asarray(U_override[byte], dtype=np.float64)).reshape(n, n, n)
        gx, gy, gz = np.gradient(U, h)
        _, _, rho = vol_contrast(byte, m)
        fg = -(rho - m["density"]) * m["gravity"]                              # per unit volume, along +z
        count = int(round(T.sum() * VOL_CAP * VOL_FEED))
        x = rng.uniform(origin, origin + (n - 1) * h, size=(count, 3))
        dt = VOL_T_MAX / VOL_STEPS
        cap_hist, tvec = [], []
        idx_T = T.reshape(n, n, n)
        for step in range(VOL_STEPS):
            c = ((x - origin) / h).T
            F = -vol_p * np.stack([map_coordinates(g, c, order=1, mode="nearest") for g in (gx, gy, gz)], axis=1)
            F[:, 2] += vol_p * fg
            dx = np.clip(F / drag * dt, -0.5 * h, 0.5 * h)
            x = np.clip(x + dx, origin, origin + (n - 1) * h)
            if step % 50 == 49 or step == VOL_STEPS - 1:
                vi = np.clip(np.rint((x - origin) / h).astype(int), 0, n - 1)
                cap_hist.append(float(idx_T[vi[:, 0], vi[:, 1], vi[:, 2]].mean())); tvec.append((step + 1) * dt)
        vi = np.clip(np.rint((x - origin) / h).astype(int), 0, n - 1)
        cnt = np.bincount((vi[:, 0] * n + vi[:, 1]) * n + vi[:, 2], minlength=n ** 3).astype(float)
        cnt, spill_passes = spill_excess(cnt, U.ravel(), VOL_CAP)
        phi = np.minimum(cnt / VOL_CAP, 1.0)
        printed = T & (phi >= 0.5)
        dense = phi >= 0.5
        final = cap_hist[-1]
        t80 = next((t for t, c_ in zip(tvec, cap_hist) if c_ >= 0.8 * final), None)
        report[byte] = {"species": VOL_SPECIES[byte]["key"], "parcels": count, "target_voxels": int(T.sum()), "capture_in_target": final,
                        "uniform_capture": float(T.mean()), "concentration_contrast_in_over_out": float(cnt[T].mean() / max(cnt[~T].mean(), 1e-9)),
                        "printed_fill": float(printed.sum() / max(T.sum(), 1)), "dense_iou_without_cure": float((dense & T).sum() / max((dense | T).sum(), 1)),
                        "t80_s": t80, "max_drift_speed_um_s": float(1e6 * np.abs(F / drag).max()), "spill_passes": spill_passes}
        filled_all[printed] = 1.0
        phi_by[byte] = np.where(T, phi, 0.0) * (phi >= 0.5)
    # optics: optical path map of the printed part vs the target, along x (the rear flat panels look in radially)
    n0 = m["optical_index"]
    opd_t, opd_p = np.zeros((n, n)), np.zeros((n, n))
    for byte, T in masks.items():
        dn = m["packing"] * (VOL_SPECIES[byte]["optical_index"] - n0) * h
        opd_t += dn * T.reshape(n, n, n).sum(0)
        opd_p += dn * (phi_by[byte] > 0).reshape(n, n, n).sum(0)
    cos = float((opd_t * opd_p).sum() / (np.linalg.norm(opd_t) * np.linalg.norm(opd_p) + 1e-30))
    tgt = np.zeros(n ** 3)
    for T in masks.values():
        tgt[T] = 1.0
    k_t = stiffness_log10(tgt.reshape(1, n, n, n), VOL_PITCH)[0]
    k_p = stiffness_log10(filled_all.reshape(1, n, n, n), VOL_PITCH)[0]
    out = {"per_species": report, "printed_iou": float(filled_all.sum() / max(tgt.sum(), 1)), "optical_path_cosine_x": cos,
           "log10_stiffness_target": k_t.tolist(), "log10_stiffness_printed": k_p.tolist(), "stiffness_abs_error_log10": float(np.abs(k_p - k_t).max()),
           "drive_scale_to_p_ref": float(m["p_ref_pa"] / pmax)}
    lens = [b for b in masks if VOL_SPECIES[b]["optical_index"] > n0 + 0.1]
    if len(masks) > 1 and lens:                                                 # dual-index lens: paraxial focal length of the core along z
        core = lens[0]
        dn = m["packing"] * (VOL_SPECIES[core]["optical_index"] - n0) * h

        def focal(occ3):
            opd = dn * occ3.sum(2)
            c = (np.arange(n) - n // 2) * h
            X, Y = np.meshgrid(c, c, indexing="ij")
            r2 = (X ** 2 + Y ** 2).ravel()
            sel = opd.ravel() > 0
            if sel.sum() < 6:
                return None
            A = np.c_[np.ones(sel.sum()), r2[sel]]
            c2 = np.linalg.lstsq(A, opd.ravel()[sel], rcond=None)[0][1]
            return float(-1.0 / (2 * c2)) if c2 < 0 else None
        f_t, f_p = focal(masks[core].reshape(n, n, n)), focal((phi_by[core] > 0).reshape(n, n, n))
        out["lens_focal_length_m"] = {"target": f_t, "printed": f_p}
    return out


def vol_commit(v: dict, ref: dict | None = None) -> dict[str, Any]:
    """Verify-Before-Commit rule for a volumetric .holo: printed fill >= 0.5 on every species, optical path cosine >= 0.8,
    stiffness within 0.5 decades, and no worse printed IoU than the reference it was refined from."""
    reasons = []
    if min(s_["printed_fill"] for s_ in v["per_species"].values()) < 0.5:
        reasons.append("printed fill < 0.5")
    if v["optical_path_cosine_x"] < 0.8:
        reasons.append("optical path cosine < 0.8")
    if v["stiffness_abs_error_log10"] > 0.5:
        reasons.append("stiffness off by > 0.5 decades")
    if ref is not None and v["printed_iou"] < ref["printed_iou"]:
        reasons.append("printed IoU below the retrieved exemplar's")
    return {"commit": not reasons, "reasons": reasons}


def ideal_mould(op: dict, masks: dict, byte: int) -> np.ndarray:
    """The best an acoustic mould can be: zero on the target, rising linearly to the depth alpha p_ref^2 a quarter
    wavelength (top tone) away from it and flat beyond. Calibrates the drift + cure verifier: feedstock farther than
    lambda / 4 from the target is not pulled in by any standing-wave field."""
    from scipy.ndimage import distance_transform_edt
    n = VOL_N
    T = masks[byte].reshape(n, n, n)
    a, _ = _gorkov_ab(op, byte)
    depth = abs(a) * op["medium"]["p_ref_pa"] ** 2
    quarter = op["medium"]["sound_speed"] / max(op["frequencies"]) / 4
    d = distance_transform_edt(~T) * VOL_PITCH
    return (depth * np.minimum(d / quarter, 1.0)).ravel()


def volumetric_retrieve_refine(per_seen: int = 6, per_target: int = 4, iters: int = 60, lib_iters: int = 300, verify: bool = True, log: Any = print, ports: int = 12) -> dict[str, Any]:
    """Library: SEEN volumetric families with drives optimised from scratch. Targets: held-out families (and new seeds
    of the seen ones). Arms at equal refine budget: retrieved drive alone, retrieved + refine, random + refine; plus a
    ceiling (random start, lib_iters). Verify-Before-Commit on the retrieved and refined drives."""
    t0 = time.time()
    op = volumetric_operator(log=log, ports=ports)
    log("volumetric operator (%d ports): %d points, %d tones, %.0f s" % (ports, op["H"].shape[2], op["H"].shape[0], op["seconds"]))

    def entry(fam, seed):
        prog = generate_volumetric(fam, seed)
        g = voxelize_volumetric(prog)
        return {"family": fam, "seed": seed, "program": prog, "grid": g, "masks": species_masks(g, disassemble(prog)["palette"])}
    lib = []
    for fam in VOL_FAMILIES_SEEN:
        for sd in range(per_seen):
            e = entry(fam, sd)
            e["drive"] = optimise_drive(op, e["masks"], iters=lib_iters, seed=sd)
            lib.append(e)
    log("library: %d seen-family targets, mean field IoU %.3f (%.0f s)" % (len(lib), np.mean([np.mean(list(e["drive"]["field_iou"].values())) for e in lib]), time.time() - t0))
    targets = [entry(f, 1000 + sd) for f in VOL_FAMILIES_HELD_OUT for sd in range(per_target)] + [entry(f, 1000 + sd) for f in VOL_FAMILIES_SEEN for sd in range(max(1, per_target // 4))]
    rows = []
    for i, tg in enumerate(targets):
        occ = tg["grid"].ravel() > 0
        ious = [float((occ & (e["grid"].ravel() > 0)).sum() / max((occ | (e["grid"].ravel() > 0)).sum(), 1)) for e in lib]
        j = int(np.argmax(ious))
        u_ret = lib[j]["drive"]["u"]
        arms = {"retrieved_only": optimise_drive(op, tg["masks"], u0=u_ret, iters=0), "retrieve_refine": optimise_drive(op, tg["masks"], u0=u_ret, iters=iters),
                "random_refine": optimise_drive(op, tg["masks"], iters=iters, seed=7 + i), "ceiling_random_long": optimise_drive(op, tg["masks"], iters=lib_iters, seed=99 + i)}
        row = {"family": tg["family"], "seed": tg["seed"], "split": "held_out" if tg["family"] in VOL_FAMILIES_HELD_OUT else "seen_new_seed", "program_hex": tg["program"].hex(),
               "program_bytes": len(tg["program"]), "species": [VOL_SPECIES[b]["key"] for b in tg["masks"]], "target_voxels": int(occ.sum()),
               "retrieved": {"family": lib[j]["family"], "seed": lib[j]["seed"], "shape_iou": ious[j]},
               "field_iou": {k: float(np.mean(list(a["field_iou"].values()))) for k, a in arms.items()},
               "field_iou_per_species": {k: {VOL_SPECIES[b]["key"]: v for b, v in a["field_iou"].items()} for k, a in arms.items()},
               "seconds": {k: round(a["seconds"], 2) for k, a in arms.items()}}
        if verify:
            vr, vf, vx = drift_and_cure(op, arms["retrieved_only"]["u"], tg["masks"], seed=i), drift_and_cure(op, arms["retrieve_refine"]["u"], tg["masks"], seed=i), \
                drift_and_cure(op, arms["random_refine"]["u"], tg["masks"], seed=i)
            vi = drift_and_cure(op, arms["retrieve_refine"]["u"], tg["masks"], seed=i, U_override={b: ideal_mould(op, tg["masks"], b) for b in tg["masks"]})
            row["verified"] = {"retrieved_only": vr, "retrieve_refine": vf, "random_refine": vx, "ideal_quarter_wave_mould": vi}
            row["commit"] = vol_commit(vf, vr)
            row["holo"] = {"format": "holo-vol/0.1 (task #100)", "program_hex": tg["program"].hex(), "tones_hz": op["frequencies"],
                           "drive_unit": "complex amplitude per port and tone, strongest = 1", "drive": [[[float(z.real), float(z.imag)] for z in row_] for row_ in arms["retrieve_refine"]["u"]]} if row["commit"]["commit"] else None
        rows.append(row)
        log("  %-19s %-13s retrieved %-10s shape IoU %.2f | field IoU: retrieved %.3f, +refine %.3f, random+refine %.3f, ceiling %.3f%s" % (
            tg["family"], row["split"], lib[j]["family"], ious[j], row["field_iou"]["retrieved_only"], row["field_iou"]["retrieve_refine"], row["field_iou"]["random_refine"],
            row["field_iou"]["ceiling_random_long"], "" if not verify else " | printed %.2f (retrieved %.2f, random %.2f) commit %s %s" % (
                row["verified"]["retrieve_refine"]["printed_iou"], row["verified"]["retrieved_only"]["printed_iou"], row["verified"]["random_refine"]["printed_iou"],
                row["commit"]["commit"], row["commit"]["reasons"])))
    return {"rows": rows, "library": [{"family": e["family"], "seed": e["seed"], "field_iou": float(np.mean(list(e["drive"]["field_iou"].values()))), "program_hex": e["program"].hex()} for e in lib],
            "operator": {"ports": ports, "face": op["face"], "points": int(op["H"].shape[2]), "tones_hz": op["frequencies"], "seconds": op["seconds"]}, "seconds": time.time() - t0}


# ----------------------------------------------------------------------------------------------------------
# dual compilation: holo-eq/0.3-mm and HLEQ v1
# ----------------------------------------------------------------------------------------------------------
def site_bias(mat_grid: np.ndarray, pitch: float = 1.0e-3, origin: Any = None, gain: float = 0.8) -> np.ndarray:
    """HLEQ stroke for the 64 trap sites of holo/goal_cadence.py: gain x (share of the voxels nearest to each site
    that are filled), scaled so the fullest site is at gain. Real, (64,)."""
    from holo.goal_cadence import site_points

    n = mat_grid.shape[0]
    pts, sites = grid_points(n, pitch, origin), site_points()
    near = np.argmin(((pts[:, None, :] - sites[None]) ** 2).sum(-1), axis=1)
    occ = (mat_grid.ravel() > 0).astype(np.float64)
    frac = np.bincount(near, weights=occ, minlength=len(sites)) / np.maximum(np.bincount(near, minlength=len(sites)), 1)
    return gain * frac / frac.max() if frac.max() > 0 else frac


def emit(prog: bytes, n: int = 12, pitch: float = 1.0e-3, origin: Any = None) -> dict[str, Any]:
    """Program -> ground truth, properties, holo-eq/0.3-mm equation and HLEQ v1 packet."""
    from holo import holo_equation as he
    from holo.multimaterial_scan import build_multimaterial_holo_eq

    ast = disassemble(prog)
    grid = voxelize(prog, n, pitch, origin)
    pts = grid_points(n, pitch, origin)
    flat = grid.ravel()
    sites = [{"r_m": pts[i].tolist(), "radius_m": pitch / 2, "material": palette_spec(ast["palette"][flat[i] - 1])} for i in np.nonzero(flat)[0]]
    eq = build_multimaterial_holo_eq(sites, object_id="%s_%s" % (ast["family"], hashlib.sha256(prog).hexdigest()[:8]))
    eq["provenance"].update({"source": "holo.procedural_worlds", "program_hex": prog.hex(), "program_bytes": len(prog), "family": ast["family"],
                             "voxel_pitch_m": pitch, "note": "one site per filled voxel: a sampling of the solid, not a scattering model"})
    bias = site_bias(grid, pitch, origin)
    return {"program": prog, "family": ast["family"], "palette": ast["palette"], "voxels": grid, "properties": properties(grid, ast["palette"], pitch),
            "holo_eq": eq, "hleq": he.export_hleq_blob(bias[None].astype(np.complex128)), "site_bias": bias}


# ----------------------------------------------------------------------------------------------------------
# family generators: seed -> program
# ----------------------------------------------------------------------------------------------------------
SOLID_PALETTES = [[13], [29], [22], [26], [14], [79], [47], [201], [200], [203], [204], [13, 29], [22, 201], [26, 14], [200, 13], [79, 203]]


def _q(x_mm: float) -> int:
    return int(round(x_mm * 10))


def generate(family: str, seed: int) -> bytes:
    """Deterministic program of `family` for `seed`. Lengths are drawn in mm to fit a 12 mm cube."""
    if family not in FAMILIES:
        raise KeyError(family)
    rng = np.random.default_rng([FAMILIES.index(family), int(seed)])
    U = lambda a, b: float(rng.uniform(a, b))
    Ri = lambda a, b: int(rng.integers(a, b + 1))
    pal = list(SOLID_PALETTES[Ri(0, len(SOLID_PALETTES) - 1)])
    two = len(pal) > 1
    body: list[tuple] = []
    if family == "sphere_cluster":
        k = Ri(2, 5)
        for i in range(k):
            if two:
                body.append(("MAT", i % 2))
            body.append(("SPHERE", _q(U(-3, 3)), _q(U(-3, 3)), _q(U(-3, 3)), _q(U(1.2, 2.6))))
            if i:
                body.append(("UNION",))
    elif family == "box_csg":
        body += [("BOX", _q(U(-1, 1)), _q(U(-1, 1)), _q(U(-1, 1)), _q(U(2, 4.5)), _q(U(2, 4.5)), _q(U(1.5, 4)))]
        for _ in range(Ri(1, 2)):
            cut = ("CYL", _q(U(-2, 2)), _q(U(-2, 2)), 0, _q(U(1, 2)), 60, Ri(0, 2)) if rng.random() < 0.5 else \
                  ("BOX", _q(U(-4, 4)), _q(U(-4, 4)), _q(U(-3, 3)), _q(U(1, 2.5)), _q(U(1, 2.5)), _q(U(1, 2.5)))
            body += [cut, ("DIFF",)]
        if rng.random() < 0.5:
            body.append(("ROTZ", Ri(0, 255)))
    elif family == "torus_ring":
        ax = Ri(0, 2)
        body.append(("TORUS", 0, 0, 0, _q(U(2.5, 4.2)), _q(U(0.8, 1.5)), ax))
        if rng.random() < 0.6:
            if two:
                body.append(("MAT", 1))
            body += [("TORUS", 0, 0, 0, _q(U(2.5, 4.0)), _q(U(0.8, 1.3)), (ax + 1) % 3), ("UNION",)]
    elif family == "peg_array":
        body.append(("CYL", 0, 0, 0, _q(U(3, 5)), _q(U(0.6, 1.2)), 2))
        if two:
            body.append(("MAT", 1))
        body += [("CYL", _q(U(2.2, 4)), 0, _q(U(1, 2.5)), _q(U(0.6, 1.1)), _q(U(1.5, 3)), 2), ("POLAR", Ri(3, 8)), ("UNION",)]
    elif family == "spur_gear":
        body.append(("SPUR_GEAR", Ri(5, 12), _q(U(3, 4.6)), _q(U(0.8, 1.6)), _q(U(0.8, 2.5)), _q(U(0.6, 1.6))))
        if rng.random() < 0.4:
            if two:
                body.append(("MAT", 1))
            body += [("CYL", 0, 0, 0, _q(U(1.7, 2.4)), _q(U(2.5, 4)), 2), ("CYL", 0, 0, 0, _q(U(0.6, 1.0)), 60, 2), ("DIFF",), ("UNION",)]
    elif family == "mirror_csg":
        body += [("SPHERE", _q(U(1, 3.5)), _q(U(1, 3.5)), _q(U(0, 3)), _q(U(1.2, 2.4))), ("BOX", _q(U(1, 3)), _q(U(0, 2)), _q(U(0, 2)), _q(U(1, 2.5)), _q(U(0.6, 1.5)), _q(U(0.6, 2)))]
        body += [("UNION",), ("MIRROR", Ri(1, 7))]
    elif family == "cone_prism":
        body.append(("PRISM", 0, 0, _q(U(-2, 0)), _q(U(2.5, 4.5)), _q(U(0.8, 2)), Ri(3, 8)))
        if two:
            body.append(("MAT", 1))
        body += [("CONE", 0, 0, _q(U(0.5, 2.5)), _q(U(1.5, 3.5)), _q(U(2.5, 5))), ("UNION",)]
    elif family == "helix_thread":
        body += [("CYL", 0, 0, 0, _q(U(1.2, 2.2)), _q(U(3.5, 5)), 2), ("HELIX", _q(U(2.2, 3.4)), _q(U(0.6, 1.0)), _q(U(2, 4)), Ri(6, 14)), ("UNION",)]
    elif family == "compliant_flexure":
        body.append(("FLEXURE", _q(U(3, 4.5)), _q(U(0.9, 1.4)), _q(U(0.8, 1.4)), _q(U(1, 3)), Ri(2, 4)))
        if rng.random() < 0.5:
            body.append(("ROTZ", 64 * Ri(0, 3)))
    elif family == "acoustic_phase_shim":
        body.append(("PHASE_SHIM", _q(U(4.2, 5.6)), _q(U(2, 8)), _q(U(0.5, 1.0)), _q(U(0.9, 1.6)), Ri(1, 4)))
    elif family == "dovetail_interlock":
        if not two:
            pal = pal + [201 if pal[0] != 201 else 13]
        body.append(("DOVETAIL", _q(U(3, 5)), _q(U(1.5, 3)), _q(U(0.5, 1.5)), _q(U(1, 3)), Ri(0, 30)))
        if rng.random() < 0.5:
            body.append(("ROTZ", 64 * Ri(0, 3)))
    else:                                                   # icosahedral_sym
        body += [("SPHERE", 0, _q(U(1.2, 2.2)), _q(U(2.6, 4.2)), _q(U(0.8, 1.5))), ("ICOSA",)]
        if rng.random() < 0.5:
            if two:
                body.append(("MAT", 1))
            body += [("SPHERE", 0, 0, 0, _q(U(1.5, 2.8))), ("UNION",)]
    return assemble(family, pal, body)


def sample_batch(families: Any, seeds: Any, n: int = 12, min_voxels: int = 8) -> dict[str, Any]:
    """Voxel occupancy (N, n, n, n) uint8 material grids for (family, seed) pairs; objects with fewer than
    min_voxels filled voxels are skipped (their seed is reported)."""
    grids, fams, used, skipped, progs = [], [], [], [], []
    for fam, seed in zip(families, seeds):
        p = generate(fam, int(seed))
        g = voxelize(p, n)
        if int((g > 0).sum()) < min_voxels:
            skipped.append((fam, int(seed)))
            continue
        grids.append(g); fams.append(fam); used.append(int(seed)); progs.append(p)
    return {"grids": np.stack(grids), "family": fams, "seed": used, "programs": progs, "skipped": skipped}


def dataset(families: tuple[str, ...], per_family: int, seed0: int = 0, n: int = 12) -> dict[str, Any]:
    fams = [f for f in families for _ in range(per_family)]
    seeds = [seed0 + i for _ in families for i in range(per_family)]
    return sample_batch(fams, seeds, n)


# ----------------------------------------------------------------------------------------------------------
# receipt
# ----------------------------------------------------------------------------------------------------------
def run_receipt(out_path: str | Path | None = None, log: Any = print, per_family: int = 200) -> dict[str, Any]:
    from holo import holo_equation as he

    t_start = time.time()
    rows, rng = {}, np.random.default_rng(74)
    for fam in FAMILIES:
        t0 = time.time()
        progs = [generate(fam, s) for s in range(per_family)]
        grids = [voxelize(p) for p in progs]
        dt_ms = 1e3 * (time.time() - t0) / per_family
        sizes = [len(p) for p in progs]
        vox = [int((g > 0).sum()) for g in grids]
        again = hashlib.sha256(b"".join(voxelize(generate(fam, s)).tobytes() for s in range(20))).hexdigest()
        first = hashlib.sha256(b"".join(g.tobytes() for g in grids[:20])).hexdigest()
        ex = emit(progs[0])
        parsed = he.parse_hleq_blob(ex["hleq"], 64)
        goals = np.array([goal_vector((g > 0).astype(np.float64)) for g in grids if (g > 0).sum() >= 8])
        fine = voxelize(progs[0], 24, 0.5e-3)                                # same program on a finer grid
        coarse_from_fine = fine.reshape(12, 2, 12, 2, 12, 2).astype(bool).mean(axis=(1, 3, 5))
        rows[fam] = {"split": "seen" if fam in SEEN_FAMILIES else "held_out", "programs": per_family, "program_bytes_min_median_max": [min(sizes), int(np.median(sizes)), max(sizes)],
                     "distinct_programs": len(set(progs)), "filled_voxels_min_median_max": [min(vox), int(np.median(vox)), max(vox)],
                     "objects_below_8_voxels": int(sum(v < 8 for v in vox)), "deterministic_rerun_identical": again == first,
                     "voxelise_ms_per_object": round(dt_ms, 2), "goal_mean": {k: round(float(x), 3) for k, x in zip(GOAL_NAMES, goals.mean(0))},
                     "resolution_check_mean_abs_difference_12_vs_24": float(np.abs(coarse_from_fine - (grids[0] > 0)).mean()),
                     "example": {"program_hex": progs[0].hex(), "disassembly": [" ".join(str(x) for x in ins) for ins in disassemble(progs[0])["body"]],
                                 "palette": [str(palette_spec(b)) for b in ex["palette"]], "properties": ex["properties"],
                                 "holo_eq_format": ex["holo_eq"]["format"], "holo_eq_sites": len(ex["holo_eq"]["sites"]),
                                 "holo_eq_json_bytes": len(json.dumps(ex["holo_eq"], separators=(",", ":"))),
                                 "hleq_bytes": len(ex["hleq"]), "hleq_parse_status": parsed.get("status"), "hleq_sites_biased": int((ex["site_bias"] > 0).sum())}}
        log("%-22s %-8s bytes %s voxels %s  %.1f ms/object  deterministic %s  eq %d sites %d B  HLEQ %s" % (
            fam, rows[fam]["split"], rows[fam]["program_bytes_min_median_max"], rows[fam]["filled_voxels_min_median_max"], dt_ms, again == first,
            rows[fam]["example"]["holo_eq_sites"], rows[fam]["example"]["holo_eq_json_bytes"], parsed.get("status")))
    # robustness of the interpreter: random byte strings and single-byte mutations either compile or are rejected, never crash
    good = generate("spur_gear", 0)
    fuzz = {"random_valid": 0, "random_rejected": 0, "mutant_valid": 0, "mutant_rejected": 0}
    for i in range(2000):
        rnd = MAGIC + bytes([VERSION]) + bytes(rng.integers(0, 256, size=int(rng.integers(3, 40))).tolist())
        mut = bytearray(generate(FAMILIES[i % len(FAMILIES)], i)); mut[int(rng.integers(0, len(mut)))] = int(rng.integers(0, 256))
        for key, pr in (("random", rnd), ("mutant", bytes(mut))):
            fuzz[key + ("_valid" if is_valid(pr) else "_rejected")] += 1
    all_sizes = [s for r in rows.values() for s in r["program_bytes_min_median_max"]]
    receipt = {
        "receipt": "procedural_worlds", "task": 74, "status": "DERIVED", "generated_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "format": {"magic": "PW", "version": VERSION, "length_unit_m": UNIT_M, "opcodes": {k: {"code": v[0], "argument_bytes": v[1]} for k, v in OPS.items()},
                   "palette": "1..118 = element Z; 200 + i = %s" % (COMPOSITE_KEYS,)},
        "families": {"seen": list(SEEN_FAMILIES), "held_out": list(HELD_OUT_FAMILIES),
                     "rule": "held-out families share primitives with the seen ones but none of their motif opcodes (FLEXURE, PHASE_SHIM, DOVETAIL, ICOSA) appears in a seen family"},
        "grid": {"n": 12, "pitch_m": 1.0e-3, "note": "voxel centres are points of the cached r = 120 mm operator grid"},
        "program_bytes_overall_min_max": [min(all_sizes), max(all_sizes)],
        "spec_budget_bytes": [50, 300],
        "per_family": rows, "interpreter_fuzz": fuzz,
        "limits": ["programs are shorter than the spec's 50 B floor for most families: they are not padded", "holo-eq/0.3-mm sites sample the solid, one sphere per voxel",
                   "HLEQ stroke is a 64-site occupancy map, the SIM proposal of task #56", "functional verifiers (focal gain, stiffness, clearance) are in the functional receipt of task #92, not here",
                   "materials come from holo/periodic_table.py as is (electrical and optical columns unaudited)"],
        "seconds": round(time.time() - t_start, 1),
    }
    out = RECEIPT if out_path is None else Path(out_path)
    out.write_text(json.dumps(receipt, indent=1))
    log("program bytes %s; fuzz %s; wrote %s (%.0f s)" % (receipt["program_bytes_overall_min_max"], fuzz, out, time.time() - t_start))
    return receipt


def verifier_checks(op: dict | None = None) -> dict[str, Any]:
    """Self-checks of the functional verifiers: analytic gradients against central differences, the voxel stiffness
    against a Timoshenko cantilever, the clearance against the DOVETAIL clearance argument."""
    v = soft_voxelize(disassemble(generate("compliant_flexure", 3)))[None]
    _, J = voxel_function(v, op, grad=True)
    worst = 0.0
    for k in range(VOXEL_FUNCTIONS):
        for i in np.argsort(-np.abs(J[0, k]))[[0, 5, 25]]:
            e = np.zeros(v.size); e[i] = 1e-4
            fd = (voxel_function((v.ravel() + e).reshape(v.shape), op)[0, k] - voxel_function((v.ravel() - e).reshape(v.shape), op)[0, k]) / 2e-4
            worst = max(worst, abs(fd - J[0, k, i]) / max(abs(fd), 1e-9))
    beam = np.zeros((1, 12, 12, 12)); beam[0, 1:11, 4:8, 4:8] = 1                # 10 x 4 x 4 mm cantilever
    L, b = 10e-3, 4e-3
    I, G = b ** 4 / 12, 1 / 2.6
    timo = 1.0 / (L ** 3 / (3 * I) + L / (5.0 / 6.0 * G * b * b))
    k_fem = 10 ** stiffness_log10(beam)[0, 0]
    dov = [clearance_mm(assemble("dovetail_interlock", [13, 201], [("DOVETAIL", 40, 25, 10, 20, c)])) for c in (0, 10, 20, 30)]
    return {"gradient_max_relative_error_vs_central_difference": float(worst), "cantilever_k_over_E_m": {"voxel_fem": float(k_fem), "timoshenko": float(timo), "ratio": float(k_fem / timo)},
            "dovetail_clearance_mm_for_argument_0_10_20_30": [float(x) for x in dov], "dovetail_clearance_expected_mm": [0.0, 0.1, 0.2, 0.3]}


def run_functional(out_path: str | Path | None = None, log: Any = print, quick: bool = False, rr: dict | None = None) -> dict[str, Any]:
    """Receipt of task #92: verifier self-checks, the function of every family, Retrieve -> Differentiable Refine on unseen families."""
    t_start = time.time()
    op = focal_operator()
    checks = verifier_checks(op)
    log("verifier checks: %s" % json.dumps(checks))
    fam = {}
    for f in FAMILIES:
        t0 = time.time()
        F = function_goals([generate(f, s) for s in range(1_000_000, 1_000_000 + (8 if quick else 40))], op)
        fam[f] = {"split": "seen" if f in SEEN_FAMILIES else "held_out", "ms_per_object": round(1e3 * (time.time() - t0) / len(F), 2),
                  "mean": {n: _nanmean(F[:, k].tolist()) for k, n in enumerate(FUNCTION_NAMES)},
                  "no_load_path_share": {"xy": float((F[:, 2] <= STIFFNESS_FLOOR).mean()), "yx": float((F[:, 3] <= STIFFNESS_FLOOR).mean())}}
    rr = retrieve_refine(per_seen=30 if quick else 150, per_held=4 if quick else 24, log=log) if rr is None else rr
    summ = summarise_retrieve_refine(rr)
    log("retrieve -> refine, %d held-out goals: library mean %.3f | random start %.3f, refined %.3f | retrieved %.3f, + gradient steps %.3f, + search %.3f | voxel refine (4 functions) %.3f vs program %.3f" % (
        summ["goals"], summ["mean"]["error_library_mean"], summ["mean"]["error_random_start"], summ["mean"]["error_random_start_refined"], summ["mean"]["error_retrieved"],
        summ["mean"]["error_gradient_refined"], summ["mean"]["error_refined"], summ["mean"]["voxel_refine_error_4"], summ["mean"]["program_refine_error_4"]))
    receipt = {"receipt": "procedural_worlds_functional", "task": 92, "insight": "INS-41", "status": "SIMULATED (focal gain) / DERIVED (stiffness, clearance)",
               "generated_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
               "functions": {"names": list(FUNCTION_NAMES), "focal": {"operator": FOCAL_OPS.name, "tone_hz": FOCAL_HZ, "foci_m": [list(f) for f in FOCI_M],
                                                                      "drive": "12 ports at unit amplitude phased onto the focus", "scatter": "first Born, one Rayleigh bead per voxel, free-space path voxel -> focus"},
                             "stiffness": {"element": "8-node hexahedron, nu 0.3, 1 mm", "simp_power": SIMP_POWER, "floor_log10": STIFFNESS_FLOOR, "unit": "log10(k / E in m)"},
                             "clearance": "2 min max(d_a, d_b): DOVETAIL tail in its pocket, SPUR_GEAR against an identical mate at 2 r_pitch; program level"},
               "verifier_checks": checks, "function_per_family": fam, "library": {"families": list(SEEN_FAMILIES), "programs": len(rr["library"]["programs"]), "seed0": 0},
               "goals": {"families": list(HELD_OUT_FAMILIES), "seed0": 30000}, "function_scale": {n: float(x) for n, x in zip(FUNCTION_NAMES, rr["scale"])},
               "retrieve_refine": summ,
               "limits": ["focal gain is first Born with a free-space path to the focus: a solid several wavelengths across scatters multiply, and the chamber returns the scattered wave",
                          "stiffness is per unit modulus on 1 mm hexahedra: a one-voxel leaf is shear-locked, so thin flexures read too stiff",
                          "clearance exists only for programs with a DOVETAIL or SPUR_GEAR; the gear profile distance is radial, not exact",
                          "a refined program stays in the family it was retrieved from: the goal is met by another kind of object, to the error reported",
                          "goals are functions of real held-out objects, so each is reachable by some object, not necessarily by a seen family",
                          "the one-argument search after the gradient steps is not gradient-based; its share of the gain is the difference of the two columns"],
               "seconds": round(time.time() - t_start, 1)}
    out = RUNS / "procedural_worlds_functional_receipt.json" if out_path is None else Path(out_path)
    out.write_text(json.dumps(receipt, indent=1))
    log("wrote %s (%.0f s)" % (out, time.time() - t_start))
    return receipt


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "receipt"
    out_arg = next((a.split("=", 1)[1] for a in sys.argv[2:] if a.startswith("--out=")), None)
    if cmd == "receipt":
        run_receipt(out_arg)
    elif cmd == "functional":
        run_functional(out_arg, quick="--quick" in sys.argv)
    elif cmd == "volumetric":
        run_volumetric(quick="--quick" in sys.argv, out_path=out_arg)
    else:
        raise SystemExit("usage: python3 -m holo.procedural_worlds receipt | functional | volumetric [--quick] [--out=path]")
