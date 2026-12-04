#!/usr/bin/env python3
"""PRIME-FLYWHEEL: thermally paced, compounding Prime-Core trainer with the Feynman Gate (hub #107, INS-44 W8-4, INS-39).

    PY=/Users/alexanderosika/Documents/karma-is-all-you-need/prime/.venv/bin/python
    $PY holo/train_prime_core.py run --minutes 5 --sleep-ms 50          # smoke (resumes from latest.safetensors if present)
    $PY holo/train_prime_core.py verify                                 # re-check the scoreboard hash chain + checkpoint hashes

v0.2 (#112, before the 10 h run), four changes to the #107 smoke trainer:
    1. the commit gate reads ONLY val_seen (corpus "val": seen families, seeds 10000.., + a +0.3 K LISTEN copy of it);
       test_unseen_family / test_plus03k are scored every cycle and reported, never selected on. Evaluation and commits use
       EMA weights (decay --ema, 0.995); the LR follows a cosine over the wall-clock budget down to --lr-floor x lr.
    2. the Feynman candidate pool gains stress-capped refined drives: Adam on the drive (MLX autograd, real/imag) of a soft
       equal-volume combined IoU on the normalised Gor'kov potential + a penalty on the glass stress needed to hold (above
       0.9 x --stress-cap, 9.5 MPa), projected by a second pass at 10x the penalty for any drive still over the cap. They are
       always exactly verified; only exact scores enter the replay and the policy targets.
    3. surprise = mean of four head residuals (surrogate rel-L2 on the verified drives, 1 - text->SDF IoU, |surrogate IoU -
       exact IoU|, 1 - LISTEN IoU) on the cycle's objects. Capacity saturation = surprise EMA above SleepConfig.surprise_high
       with no val commit for --plateau-cycles: it is fed to SleepConfig as strain (sleep first, then 5/7 sprout), because
       the measured per-cycle write strain of the row-mass-budgeted core is ~1e-4, far below the 0.15 probe threshold.
    4. #109's exact labels (holo/datasets/physics_ledger/surrogate_labels: train_seen / val_seen / test_unseen_family) train
       a second PrimePhysics head, `physics36`, on the shared (stop-gradient) Codec_3D geometry code every step. It is a
       separate head because #109's contract differs from this verifier's: 36 ports (18+18 O8x0.4) vs 12 + 6 rear emitters,
       acoustic IoU vs IoU after the optical cure, glass stress at the rail vs stress needed to hold, linear vs log margin;
       one head on both would be trained on contradictory targets for the same inputs. Saved as a sidecar
       (latest_physics36.npz, physics36_step_*.npz) so prime_core.load_checkpoint stays strict.

One persistent checkpoint line in holo/checkpoints/prime_core/:
    latest.safetensors          the last COMMITTED Prime-Core (holo/prime_core.save_checkpoint format, config in metadata)
    best_step_<step>.safetensors  written once per commit, never overwritten; held-out composite strictly increases
                                along the sequence (monotonic); older ones pruned beyond --keep-best (baseline kept)
    scoreboard.jsonl            append-only; every row carries prev_sha + row_sha (sha256 chain), so an edited or deleted
                                row is detected by `verify`
    state.json                  trainer state (step, best metrics, sleep counters); replay.npz: verified replay buffer

Held-out benchmarks (never trained on; fixed by holo/prime_corpus.py split rules):
    surrogate_rel_l2      Prime-Physics surrogate vs the exact verifier below on test_unseen_family objects x 8 fixed
                          drives: mean of rel-L2(|p| 16^3) and rel-L2(4 scalars). Lower is better.
    text_to_3d_sdf_iou    text spec only -> 32^3 SDF; IoU of (sdf < 0) on test_unseen_family (4 families never seen).
    volumetric_field_iou  text + geometry -> Prime-Core's own .holo drive -> EXACT verification: acoustic equal-volume
                          Gor'kov fill AND the 6-panel single-shot optical cure region, IoU vs the target, counted only
                          when the glass stress needed to hold the part is <= 10 MPa (S-VOL1). test_unseen_family.
    listen_iou_plus03k    LISTEN only (24 readings + dT, no camera, no geometry) -> 32^3 SDF IoU on test_plus03k
                          (seen families, unseen seeds, chamber air at +0.3 K).
    composite J = mean(text, volumetric, listen, 1 / (1 + rel_l2)).

Feynman Gate, once per cycle (INS-39 law 6):
    1. imagine   Prime-Core proposes a drive for each of N objects (train objects + freshly generated procedural designs of
                 SEEN families, hash-checked against every held-out program); N_cand candidates per object around it
                 (phase/amplitude perturbations, random phasings, and the exact min-Gor'kov eigen-drive of the target).
    2. screen    the < 1 ms Prime-Physics surrogate scores every candidate; the top-k, plus the model's own proposal, go on.
    3. verify    the exact MLX verifier (below) scores them; the labels it returns REPLACE the surrogate's guess
                 (relabel) and enter the replay buffer; the best verified drive per object becomes the policy target.
    4. adapt     surprise = surrogate error on what was verified, write_strain = ||dW|| / ||W|| of the core coupling over
                 the cycle; prime_core.SleepConfig decides learn / consolidate / sleep (half LR next cycle) / sprout (5/7
                 rank pair on the most strained layer, function preserving) / mastered.
    5. commit    held-out scoreboard; latest + best_step_* are written ONLY if J strictly improves, no metric regresses
                 by more than --regress-tol, and the physics invariants hold (core row mass <= budget, SSM |lambda| < 1,
                 cadence-net 0.11.0 certificate re-run on the actual weights). Working weights keep training either way.

Exact verifier (holo/mlx_physics.py operators and kernels, #104): the cached float64 r = 120 mm duct-mode operator of the
12-port (6+6 O16x0.4) Rev S layout at 160 kHz with the 6 rear-panel wall emitters (18 drive channels: Prime-Core's
ports[0:12] = end ports, ports[12:18] = rear-panel emitters; ports[18:36] are not physical in this layout and ignored),
water fill, transverse tables + modal tables evaluated on a 16^3 grid (0.75 mm pitch) over the 12 mm object cube at
mid-gap. Per drive: |p| and Gor'kov U (SiO2 in water) by mlx_physics.gorkov_mx; equal-volume fill IoU (score_mx's
rule); trap force by mlx_physics.force_grid (fused Metal kernel); glass stress = mlx_physics.glass_table's formula
(sigma per volt x volts needed to hold d_rho = the drive's S-VOL1 density mismatch); optical cure region =
mlx_physics.cure_mx on the same grid (6 rear panels, Beer-Lambert, threshold curing the whole target).
LISTEN forward model: monostatic Born scattering of the 12^3 occupancy at each of the 12 ports of the cached
he3 r = 120 mm air operator (the procedural_worlds focal operator's physics, reciprocity), re/im -> 24 readings,
+0.3 K = air c + 0.18 m/s in k and the contrast factors (H held nominal, as prime_corpus). Registers: SIMULATED
(duct modes, Born LISTEN), DERIVED (verifier composition, optics geometry, stress formula). Nothing measured.
"""
from __future__ import annotations

import argparse
import dataclasses
import datetime
import fcntl
import hashlib
import json
import math
import os
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np

REPO = Path(__file__).resolve().parents[1]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

import mlx.core as mx  # noqa: E402
import mlx.nn as nn  # noqa: E402
import mlx.optimizers as optim  # noqa: E402
from mlx.utils import tree_flatten  # noqa: E402

from holo import mlx_physics as mp  # noqa: E402
from holo import prime_core as pcore  # noqa: E402
from holo import prime_corpus as corpus  # noqa: E402
from holo import procedural_worlds as pw  # noqa: E402

VERSION = "train_prime_core/0.2"
GATE = "val_seen"
CKPT_DIR = REPO / "holo/checkpoints/prime_core"
METRICS = ("surrogate_rel_l2", "text_to_3d_sdf_iou", "volumetric_field_iou", "listen_iou_plus03k")
LOWER_BETTER = {"surrogate_rel_l2"}
LAYOUT = "12 ports (6+6 O16x0.4)"
TONE = 160e3
P_PHYS = 18                                   # 12 end ports + 6 rear-panel wall emitters of the cached operator
R16, PITCH16 = 16, 0.75e-3
STRESS_LIMIT_MPA = pcore.SVOL1["glass_stress_limit_mpa"]
STRESS_CLIP_MPA = 1000.0
MODE = {m: i for i, m in enumerate(pcore.MODES)}
FRESH_SEED0 = 1_000_000
PRIME_PY = "/Users/alexanderosika/Documents/karma-is-all-you-need/prime/.venv/bin/python"
LABELS109 = REPO / "holo/datasets/physics_ledger/surrogate_labels"


# ----------------------------------------------------------------------------------------------------------
# exact physics (mlx_physics) on the 16^3 object grid
# ----------------------------------------------------------------------------------------------------------
def _axis16() -> np.ndarray:
    return (np.arange(R16) - (R16 - 1) / 2) * PITCH16


class ExactVerifier:
    """Exact MLX scoring of (object, drive) pairs. Everything float64 is built once (operator, tables, optics geometry)."""

    def __init__(self, layout: str = LAYOUT, tone: float = TONE, particle: str = "SiO2") -> None:
        op, _, meta = mp.operator_for(layout, tone, h_grid=1e-3)          # cached float64 operator (rear emitters on)
        assert op.n_end + len(op.walls) == P_PHYS, "operator has %d channels" % (op.n_end + len(op.walls))
        med = mp.MEDIA["water"]
        xs = _axis16()
        X, Y = np.meshgrid(xs, xs, indexing="ij")
        T = mp.transverse_np(op, np.column_stack([X.ravel(), Y.ravel()]))
        refl = mp.plate_end_reflection(mp.H_WAFER, med, 0.9)
        tab = mp.modal_tables(op, np.array([mp.GAP0]), refl, refl, mp.GAP0 / 2 + xs)
        F = mp.fields_np(T, tab)                                          # float64 reference fields (S=1, Z, N, P) x4
        self.G64 = np.stack([mp._vox(f, (R16,) * 3)[0] for f in F])        # (4, nvox, P) complex128, voxel order (ix, iy, iz)
        self.G = mx.array(self.G64.astype(np.complex64))
        f1, f2 = mp.contrast(*mp.PARTICLES[particle], med["rho"], med["c"])
        self.ca, self.cb = mp.gorkov_consts(f1, f2, med, op.w)
        self.sigma_per_volt = mp.STRESS_PER_VELOCITY * 1e-6 * meta["p99_dry"]   # MPa per volt amplitude
        self.meta = {"operator": meta["path"], "layout": layout, "tone_hz": tone, "particle": particle, "medium": "water",
                     "grid": "16^3 @ 0.75 mm over the 12 mm object cube at mid-gap", "channels": P_PHYS}
        geo = mp.panel_geometry(xs, xs, xs, PITCH16)
        self.gd = mp.geo_to_device(geo, mp.ray_samples(geo, 48))
        wl = mp.Workload()
        self.mu0 = 3 * 2.0 * wl.slurry_vol_frac / (2 * 1e-6 * wl.slurry_diameter_um)
        rng = np.random.default_rng(107)
        u = np.exp(2j * np.pi * rng.random((64, P_PHYS)))
        pa = np.abs(np.einsum("vp,dp->dv", self.G64[0], u))
        self.p_scale = float(np.median(pa))                               # fixed |p| unit for the surrogate (deterministic)

    def cure_region(self, occ: np.ndarray) -> mx.array:
        """6-panel single-shot cure region (threshold that cures the whole target), (K, nvox) bool."""
        m = mx.array(occ.astype(bool))
        cu = mp.cure_mx(m, mx.ones(m.shape), self.gd, self.mu0)
        cured = cu["dose"] >= cu["dose_min_in"][:, None]
        mx.eval(cured)
        return cured

    def potentials(self, u):
        """u (B, D, P) complex -> |p| (B, D, nvox) and Gor'kov U per V^2 (B, D, nvox)."""
        uT = mx.array(np.asarray(u).astype(np.complex64)).transpose(0, 2, 1)
        a2 = lambda z: mx.square(mx.real(z)) + mx.square(mx.imag(z))
        H = [self.G[q][None] @ uT for q in range(4)]                       # (B, nvox, D)
        p2 = a2(H[0])
        U = self.ca * p2 - self.cb * (a2(H[1]) + a2(H[2]) + a2(H[3]))
        return mx.sqrt(p2).transpose(0, 2, 1), U.transpose(0, 2, 1)

    def verify(self, u: np.ndarray, occ: np.ndarray, drho: np.ndarray, cured: mx.array) -> dict[str, np.ndarray]:
        B, D, _ = u.shape
        pabs, U = self.potentials(u)
        m = mx.array(occ.astype(bool))[:, None, :]
        n_t = mx.array(np.maximum(occ.sum(1), 1).astype(np.int32))
        srt = mx.sort(U, axis=-1)
        thr = mx.take_along_axis(srt, mx.broadcast_to((n_t - 1)[:, None, None], (B, D, 1)), axis=-1)
        fill = U <= thr                                                    # equal-volume fill (mlx_physics.score_mx rule)
        iou = (fill & m).sum(-1) / mx.maximum((fill | m).sum(-1), 1)
        comb = fill & cured[:, None, :]
        ciou = (comb & m).sum(-1) / mx.maximum((comb | m).sum(-1), 1)
        Fz = mp.force_grid(mx, U.reshape(B * D, R16, R16, R16), PITCH16)[:, 2].reshape(B, D, -1)   # -dU/dz per V^2
        K = mx.maximum(mx.max(mx.where(m, Fz, 0.0), axis=-1), 1e-30)       # best upward hold inside the target
        dr = mx.array(drho.astype(np.float32))[:, None]
        v_amp = mx.sqrt(dr * mp.G / K)                                     # = mlx_physics.glass_table
        stress = mx.minimum(self.sigma_per_volt * v_amp, STRESS_CLIP_MPA)
        margin = K * mp.AMP_RAIL ** 2 / (dr * mp.G)
        out = {"p_abs": pabs / self.p_scale, "acoustic_iou": iou, "combined_iou": ciou, "glass_mpa": stress,
               "log10_margin": mx.log10(mx.maximum(margin, 1e-12))}
        mx.eval(*out.values())
        return {k: np.array(v) for k, v in out.items()}

    def eigen_drive(self, occ_row: np.ndarray) -> np.ndarray:
        """Exact min-Gor'kov eigen-drive of one target (float64, mlx_physics.drive_matrices + eigen_drives_np)."""
        Hw, He = mp.drive_matrices(np, self.G64, occ_row[None].astype(float), self.ca, self.cb)
        return mp.eigen_drives_np(Hw, He)[0]


def objective(ciou, stress):
    return np.asarray(ciou) * (np.asarray(stress) <= STRESS_LIMIT_MPA)


def canonical(u: np.ndarray) -> np.ndarray:
    """Global phase and scale are free for Gor'kov: max |u| = 1, channel 0 real >= 0."""
    u = np.asarray(u, np.complex128)
    s = np.abs(u).max(-1, keepdims=True)
    u = u / np.maximum(s, 1e-12)
    return u * np.exp(-1j * np.angle(u[..., :1]))


# ----------------------------------------------------------------------------------------------------------
# LISTEN forward model (24 readings) and data
# ----------------------------------------------------------------------------------------------------------
class ListenModel:
    def __init__(self) -> None:
        from holo import holo_equation as he
        from holo.goal_cadence import BEAD_RADIUS_M
        self.he = he
        z = np.load(pw.FOCAL_OPS)
        t = int(np.argmin(np.abs(z["frequencies"] - pw.FOCAL_HZ)))
        pts, grid = z["points"], pw.grid_points(12)
        look = {tuple(np.round(q * 1e6).astype(int)): i for i, q in enumerate(pts)}
        idx = np.array([look[tuple(np.round(q * 1e6).astype(int))] for q in grid])
        self.H = z["H"][t][:, idx].astype(np.complex128)                   # (12 ports, 1728)
        self.Gd = z["gradH"][:, t][:, :, idx].astype(np.complex128)        # (3, 12, 1728)
        self.f, self.c0 = float(z["frequencies"][t]), float(z["sound_speed"])
        self.vol = 4.0 / 3.0 * math.pi * BEAD_RADIUS_M ** 3
        self.ref = np.abs(self._kernel(0.0)).sum(1)                        # per-port full-cube magnitude at nominal T

    def _kernel(self, dT: float) -> np.ndarray:
        c = self.c0 + corpus.AIR_DC_DT * dT
        f1, f2, _ = self.he.contrast_factors("eps_foam_30", c)
        k = 2 * math.pi * self.f / c
        return self.vol / (4 * math.pi) * (k * k * f1 * self.H ** 2 - 1.5 * f2 * (self.Gd ** 2).sum(0))

    def readings(self, occ12: np.ndarray, dT: float) -> np.ndarray:
        s = occ12.reshape(len(occ12), -1).astype(np.float64) @ self._kernel(dT).T / self.ref
        return np.concatenate([s.real, s.imag], axis=1).astype(np.float32)   # (B, 24)


def _mat_class(z: np.ndarray) -> np.ndarray:
    z = z.astype(np.int32)
    return np.where(z > 118, 119 + z - 200, z).astype(np.int32)


def _silhouettes(occ32: np.ndarray, res: int = 32) -> np.ndarray:
    """6 rear-panel silhouettes (orthographic along each panel normal), (B, 6, res, res) float32."""
    g = corpus.grid32() * 1e3                                              # (32768, 3) mm
    out = np.zeros((len(occ32), len(mp.REAR_PANEL_DEG), res, res), np.float32)
    iz = np.clip(((g[:, 2] + 6.0) / 12.0 * res).astype(int), 0, res - 1)
    for p, deg in enumerate(mp.REAR_PANEL_DEG):
        ph = math.radians(deg)
        u = -g[:, 0] * math.sin(ph) + g[:, 1] * math.cos(ph)
        iu = np.clip(((u + 8.5) / 17.0 * res).astype(int), 0, res - 1)
        pix = iu * res + iz
        for b in range(len(occ32)):
            sil = np.zeros(res * res, np.float32)
            sil[pix[occ32[b].ravel()]] = 1.0
            out[b, p] = sil.reshape(res, res)
    return out


@dataclasses.dataclass
class Objects:
    sdf: np.ndarray            # (n, 32, 32, 32) float32 mm
    mat: np.ndarray            # (n, 32, 32, 32) int32 material class
    ast: np.ndarray            # (n, 300) int32, AST_PAD after the program
    text: list
    text_emb: np.ndarray       # (n, 256) hashed corpus embedding (fallback text channel)
    listen: np.ndarray         # (n, 25) 24 readings + dT
    occ16: np.ndarray          # (n, 4096) bool
    panels: np.ndarray         # (n, 6, 32, 32)
    compliance: np.ndarray     # (n,) -log10 stiffness (procedural_worlds voxel FEM)
    drho: np.ndarray           # (n,) S-VOL1 density mismatch kg/m^3
    dT: np.ndarray
    family: list
    sha: list

    def __len__(self) -> int:
        return len(self.sdf)

    def take(self, idx) -> "Objects":
        idx = np.asarray(idx)
        return Objects(**{f.name: ([getattr(self, f.name)[i] for i in idx] if isinstance(getattr(self, f.name), list) else getattr(self, f.name)[idx])
                          for f in dataclasses.fields(self)})

    def extend(self, o: "Objects") -> "Objects":
        return Objects(**{f.name: (getattr(self, f.name) + getattr(o, f.name) if isinstance(getattr(self, f.name), list)
                                   else np.concatenate([getattr(self, f.name), getattr(o, f.name)])) for f in dataclasses.fields(self)})


def _occ16(sdf32: np.ndarray) -> np.ndarray:
    n = len(sdf32)
    return ((sdf32 < 0).reshape(n, 16, 2, 16, 2, 16, 2).mean(axis=(2, 4, 6)) >= 0.5).reshape(n, -1)


def _drho(shas) -> np.ndarray:
    """S-VOL1 density mismatch per object, a deterministic function of its program hash (stable across resumes)."""
    lo, hi = pcore.SVOL1["density_match_kg_m3"]
    return np.array([lo + (hi - lo) * int(h[:8], 16) / 0xFFFFFFFF for h in shas], np.float32)


def _finish(sdf, z, progs, texts, emb, dT, families, shas, listen: ListenModel, compliance, rng) -> Objects:
    ast = np.full((len(progs), pcore.AST_LEN), pcore.AST_PAD, np.int32)
    for i, p in enumerate(progs):
        ast[i, :len(p)] = np.frombuffer(p, np.uint8)
    occ12 = np.stack([(pw.voxelize(p, 12) > 0).ravel() for p in progs])
    rd = np.concatenate([listen.readings(occ12[i:i + 1], float(dT[i])) for i in range(len(progs))])
    return Objects(sdf=sdf.astype(np.float32), mat=_mat_class(z), ast=ast, text=list(texts), text_emb=emb.astype(np.float32),
                   listen=np.concatenate([rd, np.asarray(dT, np.float32)[:, None]], 1), occ16=_occ16(sdf), panels=_silhouettes(sdf < 0),
                   compliance=np.asarray(compliance, np.float32), drho=_drho(shas),
                   dT=np.asarray(dT, np.float32), family=list(families), sha=list(shas))


def load_objects(split: str, listen: ListenModel, seed: int) -> Objects:
    d = corpus.load_split(split)
    progs = [bytes(d["ast"][i, :d["ast_len"][i]].astype(np.uint8)) for i in range(len(d["ast"]))]
    texts = [bytes(d["text_bytes"][i, :d["text_len"][i]].astype(np.uint8)).decode("utf-8", "ignore") for i in range(len(progs))]
    fams = [pw.FAMILIES[int(f)] for f in d["family_id"]]
    comp = -d["physics"][:, corpus.PHYSICS_NAMES.index("log10_stiffness_xy")]
    return _finish(d["sdf_q"].astype(np.float32) * corpus.SDF_STEP_MM, d["z"], progs, texts, d["text_emb"], d["delta_T_K"], fams,
                   [hashlib.sha256(p).hexdigest() for p in progs], listen, comp, np.random.default_rng(seed))


def fresh_objects(n: int, seed0: int, exclude: set, listen: ListenModel, emb_dim: int) -> tuple[Objects, int]:
    """Self-imagined designs: new procedural programs of SEEN families, never a held-out (or already used) program."""
    from holo.prime_corpus import HashEmbedder
    progs, fams, seed = [], [], seed0
    while len(progs) < n:
        fam = pw.SEEN_FAMILIES[seed % len(pw.SEEN_FAMILIES)]
        p = pw.generate(fam, seed)
        seed += 1
        h = hashlib.sha256(p).hexdigest()
        if h in exclude or len(p) > corpus.AST_MAX or int((pw.voxelize(p, 12) > 0).sum()) < corpus.MIN_VOXELS_12:
            continue
        exclude.add(h); progs.append(p); fams.append(fam)
    ss = [corpus.solid_sample(p) for p in progs]
    occ12 = np.stack([(s["g12"] > 0).ravel() for s in ss]).astype(np.float64)
    comp = -pw.stiffness_log10(occ12)[:, 0]
    texts = [pcore.SPEC_PROMPTS.get(f, f.replace("_", " ")) for f in fams]
    try:
        emb = HashEmbedder().embed(texts)
    except Exception:                                                     # noqa: BLE001
        emb = np.zeros((n, emb_dim), np.float32)
    o = _finish(np.stack([s["sdf_q"] for s in ss]).astype(np.float32) * corpus.SDF_STEP_MM, np.stack([s["z"] for s in ss]), progs, texts, emb,
                np.zeros(n), fams, [hashlib.sha256(p).hexdigest() for p in progs], listen, comp, np.random.default_rng(seed0))
    return o, seed


# ----------------------------------------------------------------------------------------------------------
# model batches
# ----------------------------------------------------------------------------------------------------------
class TextChannel:
    """Frozen local LM (prime_core.TextEncoder) or, with --no-text, the corpus' hashed embedding as one token."""

    def __init__(self, use_lm: bool, model_name: str) -> None:
        self.lm = pcore.TextEncoder(model_name) if use_lm else None

    def batch(self, objs: Objects, max_len: int = 128) -> dict:
        if self.lm is not None:
            return self.lm.batch(objs.text, None, max_len=max_len)
        B = len(objs)
        return {"text_hidden": mx.array(objs.text_emb[:, None, :]), "text_segment": mx.zeros((B, 1), dtype=mx.int32), "text_mask": mx.ones((B, 1), dtype=mx.bool_)}


def ports36(u18: np.ndarray, cfg: pcore.PrimeCoreConfig) -> np.ndarray:
    u18 = np.asarray(u18)
    out = np.zeros((*u18.shape[:-1], cfg.ports, 2), np.float32)
    out[..., :P_PHYS, 0], out[..., :P_PHYS, 1] = u18.real, u18.imag
    return out


def drive_dict(objs: Objects, cfg, ports=None, mode: str = "acoustic_mold", listen: bool = False) -> dict:
    B = len(objs)
    med = np.stack([objs.drho / 100.0, np.ones(B), np.ones(B), objs.dT], 1).astype(np.float32)
    return {"ports": mx.array(ports if ports is not None else np.zeros((B, cfg.ports, 2), np.float32)),
            "panels": mx.array(objs.panels if mode != "listen" else np.zeros_like(objs.panels)),
            "listen": mx.array(objs.listen if listen else np.zeros_like(objs.listen)),
            "medium": mx.array(med), "mode": mx.full((B,), MODE[mode], dtype=mx.int32)}


def inputs(objs: Objects, cfg, text: TextChannel, kind: str) -> dict:
    """kind: 'policy' (text + geometry + AST, no drive given), 'text' (text only), 'listen' (LISTEN only)."""
    if kind == "text":
        return text.batch(objs)
    if kind == "listen":
        return {"B": len(objs), "drive": drive_dict(objs, cfg, mode="listen", listen=True)}
    b = {"sdf_mm": mx.array(objs.sdf), "mat": mx.array(objs.mat), "ast": mx.array(objs.ast), "drive": drive_dict(objs, cfg)}
    b.update(text.batch(objs))
    return b


def surrogate_forward(model: pcore.PrimeCore, objs: Objects, u18: np.ndarray, geo=None):
    """Screen-path surrogate: pooled Codec_3D code (no settle) + drive vector. u18 (B, D, 18) complex."""
    cfg = model.cfg
    B, D, _ = u18.shape
    if geo is None:      # stop-gradient: Codec_3D learns from reconstruction; its strided Conv3d backward at 32 objects is ~11 GB
        geo = mx.stop_gradient(model.geometry_code(mx.array(objs.sdf), mx.array(objs.mat)))
    dv = pcore.PrimePhysics.drive_vector(drive_dict(objs, cfg, ports=None), cfg)          # (B, nin) with zero ports
    pv = mx.array(ports36(u18, cfg).reshape(B, D, -1))                                      # (B, D, 72)
    nport = 2 * cfg.ports
    dvD = mx.concatenate([pv, mx.broadcast_to(dv[:, None, nport:], (B, D, dv.shape[1] - nport))], axis=-1)
    gD = mx.broadcast_to(geo[:, None, :], (B, D, geo.shape[-1]))
    out = model.physics(gD.reshape(B * D, -1), dvD.reshape(B * D, -1))
    return out


def iou32(pred_sdf, true_sdf) -> np.ndarray:
    a, b = np.asarray(pred_sdf) < 0, np.asarray(true_sdf) < 0
    a, b = a.reshape(len(a), -1), b.reshape(len(b), -1)
    return (a & b).sum(1) / np.maximum((a | b).sum(1), 1)


# ----------------------------------------------------------------------------------------------------------
# scoreboard (append-only, sha256 chained) and commit rule
# ----------------------------------------------------------------------------------------------------------
def _row_sha(row: dict) -> str:
    return hashlib.sha256(json.dumps({k: v for k, v in row.items() if k != "row_sha"}, sort_keys=True, default=float).encode()).hexdigest()


def scoreboard_tail(path: Path) -> str:
    if not path.exists() or path.stat().st_size == 0:
        return "0" * 64
    last = path.read_text().strip().splitlines()[-1]
    return json.loads(last)["row_sha"]


def scoreboard_append(path: Path, row: dict) -> dict:
    row = dict(row, prev_sha=scoreboard_tail(path))
    row["row_sha"] = _row_sha(row)
    with open(path, "a") as f:
        f.write(json.dumps(row, sort_keys=True, default=float) + "\n")
        f.flush(); os.fsync(f.fileno())
    return row


def scoreboard_verify(path: Path) -> dict:
    prev, n, bad = "0" * 64, 0, []
    best: dict = {}
    mono = True
    for i, line in enumerate(path.read_text().splitlines() if path.exists() else []):
        r = json.loads(line)
        if r.get("prev_sha") != prev or _row_sha(r) != r.get("row_sha"):
            bad.append(i)
        prev = r.get("row_sha"); n += 1
        if r.get("committed"):                                            # monotonic within one gate definition (v0.1 gated on test, v0.2 on val)
            g = r.get("gate", "test_unseen_family")
            if g in best and not r["composite"] > best[g]:
                mono = False
            best[g] = r["composite"]
    return {"rows": n, "chain_ok": not bad, "bad_rows": bad, "committed_monotonic": mono}


def composite(m: dict) -> float:
    return float(np.mean([m["text_to_3d_sdf_iou"], m["volumetric_field_iou"], m["listen_iou_plus03k"], 1.0 / (1.0 + m["surrogate_rel_l2"])]))


def should_commit(m: dict, best: dict | None, best_J: float, tol: float, min_delta: float = 1e-6) -> tuple[bool, str]:
    J = composite(m)
    if best is None:
        return True, "first"
    if not J > best_J + max(min_delta, 0.0):                            # strictness cannot be configured away
        return False, "composite %.5f <= best %.5f" % (J, best_J)
    for k in METRICS:
        a, b = (1 / (1 + m[k]), 1 / (1 + best[k])) if k in LOWER_BETTER else (m[k], best[k])
        if a < b - tol:
            return False, "%s regressed %.4f -> %.4f" % (k, best[k], m[k])
    return True, "strict improvement %.5f -> %.5f" % (best_J, J)


def row_mass(core) -> float:
    """Analytic per-row absolute mass of the effective core operator (= prime_core.column_brain's bound, no Cadence brain)."""
    eff = core.effective()
    L = core.cfg.layers
    W = [np.abs(np.array(w)) for w in eff["W"]]
    M = [np.abs(np.array(m)) for m in eff["M"]]
    S = np.abs(np.array(eff["S"]))
    return max(float(W[l].sum(1).max() + (M[l - 1].sum(1).max() if l else 0.0) + (M[l].sum(0).max() if l < L - 1 else 0.0)
                     + (np.array(pcore.STENCIL_TAPS)[:, None] * S[l]).sum(0).max()) for l in range(L))


def with_dT(objs: Objects, listen: ListenModel, dT: float) -> Objects:
    """The same objects read by LISTEN at a chamber air offset dT (the +0.3 K copy of val_seen)."""
    progs = [bytes(a[a != pcore.AST_PAD].astype(np.uint8)) for a in objs.ast]
    occ12 = np.stack([(pw.voxelize(p, 12) > 0).ravel() for p in progs])
    rd = listen.readings(occ12, float(dT))
    o = dataclasses.replace(objs, listen=np.concatenate([rd, np.full((len(progs), 1), dT, np.float32)], 1), dT=np.full(len(progs), dT, np.float32))
    return o


def cosine_lr(frac: float, floor: float) -> float:
    """Multiplier: 1 at the start, floor at the end of the wall-clock budget (smooth)."""
    f = min(max(frac, 0.0), 1.0)
    return floor + (1.0 - floor) * 0.5 * (1.0 + math.cos(math.pi * f))


def save_core(model, path: Path, extra: dict) -> str:
    """prime_core.save_checkpoint without the trainer-only `physics36.*` sidecar head (load_checkpoint is strict)."""
    flat = {k: v for k, v in tree_flatten(model.parameters()) if not k.startswith("physics36.")}
    meta = {"format": "prime_core/1", "config": model.cfg.to_json(), "cadence_pin": json.dumps(pcore.ie.cadence_pin()), "prime_edge": json.dumps(pcore.PRIME_EDGE)}
    meta.update({k: json.dumps(v) for k, v in extra.items()})
    mx.save_safetensors(str(path), flat, metadata=meta)
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


class Labels109:
    """#109 exact mlx_physics labels (36-port contract) as a training stream for the physics36 head."""

    def __init__(self, root: Path = LABELS109) -> None:
        self.ok = all((root / ("%s.npz" % s)).exists() for s in ("train_seen", "val_seen", "test_unseen_family"))
        self.split = {}
        if not self.ok:
            return
        from holo import prime_physics_bridge as pb
        self.pb = pb
        for s in ("train_seen", "val_seen", "test_unseen_family"):
            z = np.load(root / ("%s.npz" % s))
            self.split[s] = {k: z[k] for k in z.files}
        tr = self.split["train_seen"]
        self.norm = pb.Norm({k: mx.array(tr[k]) for k in ("p_abs",) + pb.SCALARS})
        self.sha = {s: hashlib.sha256(np.ascontiguousarray(d["ast"]).tobytes()).hexdigest() for s, d in self.split.items()}

    def batch(self, split: str, idx, cfg) -> tuple[dict, dict]:
        d = self.split[split]
        B = len(idx)
        drive = {"ports": mx.array(d["ports"][idx]), "panels": mx.zeros((B, cfg.panels, cfg.panel_res, cfg.panel_res)), "medium": mx.array(d["medium"][idx])}
        b = {"sdf_mm": mx.array(d["sdf_mm"][idx]), "mat": mx.array(d["mat"][idx].astype(np.int32)), "drive": drive}
        lab = {k: mx.array(d[k][idx]) for k in ("p_abs",) + self.pb.SCALARS}
        return b, lab

    def loss(self, model, b: dict, lab: dict):
        geo = mx.stop_gradient(model.geometry_code(b["sdf_mm"], b["mat"]))
        out = model.physics36(geo, pcore.PrimePhysics.drive_vector(b["drive"], model.cfg))
        l = 0.0
        for k in ("p_abs",) + self.pb.SCALARS:
            l = l + mx.mean(mx.square(self.norm.z(k, out[k]) - self.norm.z(k, lab[k])))
        return l / (1 + len(self.pb.SCALARS))

    def nrmse(self, model, split: str, bs: int = 16) -> dict:
        """Normalised RMSE per target (1 = the training mean), #109's eval_errors on one split."""
        d = self.split[split]
        acc = {k: [] for k in ("p_abs",) + self.pb.SCALARS}
        for s in range(0, len(d["ports"]), bs):
            b, lab = self.batch(split, np.arange(s, min(s + bs, len(d["ports"]))), model.cfg)
            geo = model.geometry_code(b["sdf_mm"], b["mat"])
            out = model.physics36(geo, pcore.PrimePhysics.drive_vector(b["drive"], model.cfg))
            for k in acc:
                e = mx.square(self.norm.z(k, out[k]) - self.norm.z(k, lab[k]))
                acc[k].append(np.array(e.reshape(e.shape[0], -1).mean(axis=1)))
        r = {k: float(np.sqrt(np.concatenate(v).mean())) for k, v in acc.items()}
        r["mean"] = float(np.mean(list(r.values())))
        return r


# ----------------------------------------------------------------------------------------------------------
# stress-capped drive refinement (MLX autograd on re / im of the drive)
# ----------------------------------------------------------------------------------------------------------
def refine_drives(ver: "ExactVerifier", occ: np.ndarray, drho: np.ndarray, u0: np.ndarray, steps: int = 60, cap: float = 9.5,
                  lr: float = 0.003, temp: float = 0.3, lam: float = 3.0, cured=None) -> np.ndarray:
    """u0 (N, P) complex starts, occ (N, nvox) targets, drho (N,), cured (N, nvox) cure regions (default: everywhere).

    Adam (MLX autograd on re / im) maximising a soft version of the verifier's combined IoU: the Gor'kov potential is
    normalised per drive (mean / std, with gradient: the drive's overall scale is free and must not be what moves), the
    equal-volume threshold is the n_target-th smallest normalised value (held fixed within a step), fill = sigmoid((thr - z)
    / temp) x cured. Minus lam * relu(stress / (0.9 cap) - 1)^2 with the glass stress needed to hold (the verifier's
    formula; smooth max of the upward force over the target). Projection: drives still over `cap` after the run are
    refined again from where they are with 10x lam. Returns canonical drives; the exact verifier decides what they are worth."""
    if not hasattr(ver, "Gr"):
        ver.Gr, ver.Gi = mx.array(ver.G64.real.astype(np.float32)), mx.array(ver.G64.imag.astype(np.float32))
    N = len(occ)
    m = mx.array(occ.astype(np.float32))
    cu = mx.ones(m.shape) if cured is None else mx.array(np.asarray(cured).astype(np.float32))
    nt = mx.array(np.maximum(occ.sum(1), 1).astype(np.int32))
    dr = mx.array(drho.astype(np.float32))

    def parts(x):
        ur, ui = x[0], x[1]                                                # (N, P)
        s = mx.stop_gradient(mx.max(mx.sqrt(ur * ur + ui * ui), axis=1, keepdims=True)) + 1e-9
        ur, ui = ur / s, ui / s                                            # canonical scale (stress is defined there)
        a2 = []
        for q in range(4):
            re = ur @ ver.Gr[q].T - ui @ ver.Gi[q].T
            im = ur @ ver.Gi[q].T + ui @ ver.Gr[q].T
            a2.append(re * re + im * im)
        U = ver.ca * a2[0] - ver.cb * (a2[1] + a2[2] + a2[3])              # (N, nvox), per V^2
        g = U.reshape(-1, R16, R16, R16)
        Fz = -(g[:, :, :, 2:] - g[:, :, :, :-2]) / (2 * PITCH16)          # upward force per V^2 (interior z)
        Fz = mx.pad(Fz, [(0, 0), (0, 0), (0, 0), (1, 1)]).reshape(N, -1)
        sc = mx.maximum(mx.max(mx.abs(Fz), axis=1, keepdims=True), 1e-30)
        K = sc[:, 0] * 0.05 * mx.logsumexp(mx.where(m > 0, Fz / sc, -1e4) / 0.05, axis=1)
        stress = ver.sigma_per_volt * mx.sqrt(dr * mp.G / mx.maximum(K, 1e-30))
        mu = U.mean(1, keepdims=True)
        z = (U - mu) / (mx.sqrt(((U - mu) ** 2).mean(1, keepdims=True)) + 1e-30)
        return z, stress

    def loss(x, lam_):
        z, stress = parts(x)
        srt = mx.sort(mx.stop_gradient(z), axis=1)
        thr = mx.take_along_axis(srt, (nt - 1)[:, None], axis=1)
        fill = mx.sigmoid((thr - z) / temp) * cu
        siou = (fill * m).sum(1) / mx.maximum((fill + m - fill * m).sum(1), 1e-9)
        return (-siou + lam_ * mx.square(mx.maximum(stress / (0.9 * cap) - 1.0, 0.0))).sum()

    x = mx.array(np.stack([u0.real, u0.imag]).astype(np.float32))
    for lam_ in (lam, 10 * lam):
        opt = optim.Adam(learning_rate=lr)
        state = {"x": x}
        vg = mx.value_and_grad(lambda st, lam_=lam_: loss(st["x"], lam_))
        for _ in range(steps):
            _, gr = vg(state)
            opt.update(state, gr)
            mx.eval(state["x"], opt.state)
        x = state["x"]
        _, st = parts(x)
        if float(mx.max(st).item()) <= cap:                               # all under the cap: no projection pass
            break
    xn = np.array(x)
    return canonical(xn[0] + 1j * xn[1])


# ----------------------------------------------------------------------------------------------------------
# trainer
# ----------------------------------------------------------------------------------------------------------
@dataclasses.dataclass
class RunConfig:
    minutes: float = 5.0
    sleep_ms: float = 50.0
    batch: int = 8
    ticks: int = 4
    eval_ticks: int = 8
    lr: float = 2e-4
    warmup: int = 30
    cycle_steps: int = 30
    imagine_objects: int = 8
    fresh_per_cycle: int = 4
    candidates: int = 64
    topk: int = 4
    replay_batch: int = 32
    replay_cap: int = 8192
    regress_tol: float = 0.02
    min_delta: float = 1e-4        # composite must rise by more than this to commit
    keep_best: int = 8
    max_sprouts: int = 4
    max_metal_gb: float = 6.0
    use_text_lm: bool = True
    tiny: bool = False
    seed: int = 107
    max_cycles: int = 0            # 0 = until the time budget
    ema: float = 0.995             # EMA of the weights; evaluation and commits use it
    lr_floor: float = 0.1          # cosine over the wall-clock budget ends at lr_floor x lr
    stress_cap: float = 9.5        # MPa: refined drives are projected under this (S-VOL1 limit 10 MPa)
    refine_steps: int = 60
    refine_starts: int = 2         # per object: from the model proposal and from the best verified / eigen drive
    plateau_cycles: int = 30       # cycles without a val commit before high surprise counts as saturation
    phys36_batch: int = 8          # #109 labelled samples per step (0 = off)


def tiny_config(text_dim: int) -> pcore.PrimeCoreConfig:
    return pcore.PrimeCoreConfig(d=64, layers=2, ssm=32, heads=4, surrogate_width=64, surrogate_modes=32, text_dim=text_dim)


def _gpu_jobs() -> list[str]:
    """Other python processes that look like sustained MLX GPU jobs of this repo (Wave 8 law: at most one)."""
    import re
    try:
        rows = subprocess.run(["ps", "-axo", "pid=,ppid=,command="], capture_output=True, text=True).stdout.splitlines()
    except Exception:                                                     # noqa: BLE001
        return []
    parent = {}
    for r in rows:
        f = r.split(None, 2)
        if len(f) == 3:
            parent[int(f[0])] = (int(f[1]), f[2])
    mine, p = set(), os.getpid()
    while p in parent and p not in mine:
        mine.add(p); p = parent[p][0]
    pat = re.compile(r"train_prime_core\.py run|mlx_physics\.py --|holo\.prime_core |prime_core\.py dryrun|holo\.mlx_physics ")
    return ["%d %s" % (pid, cmd[:160]) for pid, (_, cmd) in parent.items()
            if pid not in mine and pat.search(cmd) and re.match(r"\S*python[\d.]*\b", cmd.split()[0] if cmd.split() else "")]


class Trainer:
    def __init__(self, rc: RunConfig, ckpt_dir: Path = CKPT_DIR, log: Any = print) -> None:
        self.rc, self.dir, self.log = rc, Path(ckpt_dir), log
        self.dir.mkdir(parents=True, exist_ok=True)
        gi = self.dir / ".gitignore"
        if not gi.exists():
            gi.write_text("*.safetensors\n*.npz\n*.log\n.gpu_job.lock\n")
        self.scoreboard = self.dir / "scoreboard.jsonl"
        self.t0 = time.perf_counter()
        np.random.seed(rc.seed); mx.random.seed(rc.seed)
        self.rng = np.random.default_rng(rc.seed + int(time.time()) % 100000)
        mx.set_memory_limit(int(rc.max_metal_gb * 1e9))
        mx.reset_peak_memory()

        # data
        t = time.perf_counter()
        self.listen = ListenModel()
        self.pool = load_objects("train", self.listen, rc.seed)
        self.unseen = load_objects("test_unseen_family", self.listen, rc.seed + 1)
        self.plus03k = load_objects("test_plus03k", self.listen, rc.seed + 2)
        self.val = load_objects("val", self.listen, rc.seed + 3)            # the ONLY set the commit gate reads
        self.val03k = with_dT(self.val, self.listen, 0.3)
        self.heldout_sha = set(self.unseen.sha) | set(self.plus03k.sha) | set(self.val.sha)
        self.used_sha = set(self.pool.sha) | self.heldout_sha
        assert not (set(self.pool.sha) & self.heldout_sha), "train / held-out overlap"
        assert not (set(self.val.sha) & (set(self.unseen.sha) | set(self.plus03k.sha))), "val / test overlap"
        self.verifier = ExactVerifier()
        self.cured_unseen = self.verifier.cure_region(self.unseen.occ16)
        self.cured_val = self.verifier.cure_region(self.val.occ16)
        self.lab109 = Labels109() if rc.phys36_batch > 0 else None
        self.data_s = time.perf_counter() - t

        # model (resume from the committed line when present)
        self.state = {"step": 0, "best_J": None, "best": None, "best_step": None, "commits": 0, "sprouts": 0, "sleeps_with_strain": 0,
                      "fresh_seed": FRESH_SEED0, "lr_scale": 1.0, "cycles": 0, "gate": GATE, "surprise_ema": None, "cycles_since_commit": 0,
                      "last_sprout_cycle": -10 ** 9}
        latest = self.dir / "latest.safetensors"
        st = self.dir / "state.json"
        if latest.exists() and st.exists():
            self.model, meta = pcore.load_checkpoint(latest)
            old = json.loads(st.read_text())
            self.state.update(old)
            if old.get("gate") != GATE:                                    # v0.1 gated on test_unseen_family: re-baseline on val
                self.state.update(best=None, best_J=None, best_step=None, gate=GATE, surprise_ema=None, cycles_since_commit=0)
            self.resumed = True
        else:
            emb_dim = self.pool.text_emb.shape[1]
            cfg = tiny_config(emb_dim if not rc.use_text_lm else 1024) if rc.tiny else pcore.PrimeCoreConfig(**({} if rc.use_text_lm else {"text_dim": emb_dim}))
            self.model = pcore.PrimeCore(cfg)
            mx.eval(self.model.parameters())
            self.resumed = False
        self.cfg = self.model.cfg
        self.model.physics36 = pcore.PrimePhysics(self.cfg)                # #109 contract head (sidecar)
        p36 = self.dir / "latest_physics36.npz"
        if self.resumed and p36.exists():
            z = np.load(p36)
            self.model.physics36.load_weights([(k, mx.array(z[k])) for k in z.files], strict=True)
        mx.eval(self.model.parameters())
        self._ema_reset()
        if rc.use_text_lm != (self.cfg.text_dim == 1024):
            raise SystemExit("text channel mismatch: checkpoint text_dim %d, --no-text=%s" % (self.cfg.text_dim, not rc.use_text_lm))
        t = time.perf_counter()
        self.text = TextChannel(rc.use_text_lm, self.cfg.text_model)
        self.text_s = time.perf_counter() - t

        # replay + per-object best verified drive
        self.best_u = np.zeros((len(self.pool), P_PHYS), np.complex64)
        self.best_obj = np.full(len(self.pool), -1.0, np.float32)
        self.replay = {"obj": np.zeros(0, np.int32), "u": np.zeros((0, P_PHYS), np.complex64), "p": np.zeros((0, R16 ** 3), np.float16),
                       "s": np.zeros((0, 4), np.float32)}
        self._load_replay()
        self.heldout_phys = self._heldout_physics()
        self.val_phys = self._heldout_physics(self.val, self.cured_val, ceiling=False)
        self.opt = self._new_opt()
        self.counters = {"train_samples": 0, "train_steps": 0, "screened": 0, "verified": 0, "imagined_objects": 0, "fresh_objects": 0,
                         "train_s": 0.0, "feynman_s": 0.0, "eval_s": 0.0, "sleep_s": 0.0}

    # ------------------------------------------------------------------ persistence
    def _load_replay(self) -> None:
        f = self.dir / "replay.npz"
        if not (self.resumed and f.exists()):
            return
        z = np.load(f, allow_pickle=False)
        n_pool = int(z["n_pool"])
        if n_pool > len(self.pool):                                       # re-materialise fresh objects from their seeds
            fresh, _ = fresh_objects(n_pool - len(self.pool), int(z["fresh_seed0"]), set(self.used_sha), self.listen, self.pool.text_emb.shape[1])
            self.pool = self.pool.extend(fresh)
            self.used_sha |= set(fresh.sha)
        self.best_u, self.best_obj = z["best_u"][:len(self.pool)], z["best_obj"][:len(self.pool)]
        self.replay = {k: z["replay_" + k] for k in ("obj", "u", "p", "s")}

    def _save_replay(self) -> None:
        tmp = self.dir / "replay.tmp.npz"
        np.savez(tmp, n_pool=len(self.pool), fresh_seed0=FRESH_SEED0, best_u=self.best_u, best_obj=self.best_obj,
                 **{"replay_" + k: v for k, v in self.replay.items()})
        os.replace(tmp, self.dir / "replay.npz")

    def _new_opt(self):
        return optim.AdamW(learning_rate=self.rc.lr * self.state["lr_scale"], weight_decay=0.01)

    # ------------------------------------------------------------------ EMA weights (evaluation and commits)
    def _ema_reset(self, keep: dict | None = None) -> None:
        """EMA <- current weights; after a sprout, unchanged tensors keep their EMA (`keep`), resized ones restart."""
        cur = dict(tree_flatten(self.model.parameters()))
        self.ema = {k: (keep[k] if keep is not None and k in keep and keep[k].shape == v.shape else mx.array(v)) for k, v in cur.items()}
        mx.eval(list(self.ema.values()))

    def _ema_update(self) -> None:
        d = self.rc.ema
        cur = dict(tree_flatten(self.model.parameters()))
        self.ema = {k: d * self.ema[k] + (1 - d) * v for k, v in cur.items()}
        mx.eval(list(self.ema.values()))

    def _swap(self, weights: dict) -> dict:
        from mlx.utils import tree_unflatten
        cur = dict(tree_flatten(self.model.parameters()))
        self.model.update(tree_unflatten(list(weights.items())))
        mx.eval(self.model.parameters())
        return cur

    # ------------------------------------------------------------------ held-out physics labels (exact, computed once)
    def _heldout_physics(self, o: Objects | None = None, cured=None, ceiling: bool = True) -> dict:
        o = self.unseen if o is None else o
        cured = self.cured_unseen if cured is None else cured
        rng = np.random.default_rng(10_107)
        U = []
        for i in range(len(o)):
            e = canonical(self.verifier.eigen_drive(o.occ16[i]))
            rnd = np.exp(2j * np.pi * rng.random((4, P_PHYS))) * rng.uniform(0.3, 1.0, (4, P_PHYS))
            per = e[None] * np.exp(1j * rng.normal(0, 0.5, (3, P_PHYS)))
            U.append(canonical(np.concatenate([e[None], per, rnd])))
        U = np.stack(U)
        lab = self.verifier.verify(U, o.occ16, o.drho, cured)
        if not ceiling:
            return {"u": U, "p": lab["p_abs"], "s": self._scalars(lab, o.compliance)}
        self.eigen_ceiling = float(objective(lab["combined_iou"][:, 0], lab["glass_mpa"][:, 0]).mean())
        self.eigen_raw = {"combined_iou": float(lab["combined_iou"][:, 0].mean()), "acoustic_iou": float(lab["acoustic_iou"][:, 0].mean()),
                          "glass_mpa_median": float(np.median(lab["glass_mpa"][:, 0])), "stress_ok_share": float((lab["glass_mpa"][:, 0] <= STRESS_LIMIT_MPA).mean())}
        return {"u": U, "p": lab["p_abs"], "s": self._scalars(lab, o.compliance)}

    @staticmethod
    def _scalars(lab: dict, compliance: np.ndarray) -> np.ndarray:
        B, D = lab["combined_iou"].shape
        return np.stack([lab["glass_mpa"], lab["log10_margin"], lab["combined_iou"], np.broadcast_to(compliance[:, None], (B, D))], -1).astype(np.float32)

    # ------------------------------------------------------------------ losses
    def _recon_loss(self, out, objs: Objects):
        cfg = self.cfg
        sdf = mx.array(objs.sdf)
        l = mx.abs(out["sdf_mm"] - mx.clip(sdf, -cfg.sdf_clip_mm, cfg.sdf_clip_mm)).mean()
        return l + nn.losses.cross_entropy(out["mat_logits"], mx.array(objs.mat)).mean()

    def _surrogate_loss(self, idx):
        objs = self.pool.take(self.replay["obj"][idx])
        out = surrogate_forward(self.model, objs, self.replay["u"][idx][:, None, :])
        tp = mx.array(self.replay["p"][idx].astype(np.float32)).reshape(-1, R16, R16, R16)
        ts = mx.array(self.replay["s"][idx])
        s = mx.stack([out[k] for k in pcore.SURROGATE_SCALARS], axis=1)
        w = mx.array(np.array([0.1, 1.0, 4.0, 1.0], np.float32))               # stress MPa ~ 1-100: down-weighted
        return ((out["p_abs"] - tp) ** 2).mean() + (w * (s - ts) ** 2).mean()

    def _loss(self, kind: str, objs: Objects, inp: dict, has_best, best_ports, rep_idx):
        if kind == "policy":
            out = self.model(inp, ticks=self.rc.ticks, decode=("3d", "ast", "holo", "text"))
            loss = self._recon_loss(out, objs) + nn.losses.cross_entropy(out["ast_logits"], mx.array(objs.ast)).mean()
            loss = loss + nn.losses.binary_cross_entropy(out["holo"]["panels"], mx.array(objs.panels), with_logits=False).mean()
            pe = ((out["holo"]["ports"][:, :P_PHYS] - best_ports) ** 2).sum((1, 2))
            loss = loss + 0.5 * (pe * has_best).sum() / mx.maximum(has_best.sum(), 1.0)
            t = inp["text_hidden"].mean(axis=1)
            a = out["text_pooled"]
            loss = loss + 0.1 * (1 - (a * t).sum(-1) / (mx.sqrt((a * a).sum(-1) * (t * t).sum(-1)) + 1e-6)).mean()
        elif kind == "text":
            out = self.model(inp, ticks=self.rc.ticks, decode=("3d", "ast"))
            loss = self._recon_loss(out, objs) + 0.5 * nn.losses.cross_entropy(out["ast_logits"], mx.array(objs.ast)).mean()
        else:
            out = self.model(inp, ticks=self.rc.ticks, decode=("3d",))
            loss = self._recon_loss(out, objs)
        if rep_idx is not None:
            loss = loss + self._surrogate_loss(rep_idx)
        return loss

    def train_step(self) -> float:
        rc = self.rc
        kind = ("policy", "text", "listen")[self.state["step"] % 3]
        idx = self.rng.choice(len(self.pool), rc.batch, replace=False)
        objs = self.pool.take(idx)
        inp = inputs(objs, self.cfg, self.text, kind)
        has_best = mx.array((self.best_obj[idx] >= 0).astype(np.float32))
        best_ports = mx.array(ports36(self.best_u[idx], self.cfg)[:, :P_PHYS])
        n_rep = len(self.replay["obj"])
        rep_idx = self.rng.choice(n_rep, min(rc.replay_batch, n_rep), replace=False) if n_rep else None
        warm = min(1.0, (self.counters["train_steps"] + 1) / max(rc.warmup, 1))
        frac = (time.perf_counter() - self.t0) / max(rc.minutes * 60.0, 1e-9)
        self.opt.learning_rate = rc.lr * self.state["lr_scale"] * warm * cosine_lr(frac, rc.lr_floor)
        b36 = None
        if self.lab109 is not None and self.lab109.ok:
            n36 = len(self.lab109.split["train_seen"]["ports"])
            b36 = self.lab109.batch("train_seen", self.rng.choice(n36, min(rc.phys36_batch, n36), replace=False), self.cfg)

        def total():
            l = self._loss(kind, objs, inp, has_best, best_ports, rep_idx)
            return l + self.lab109.loss(self.model, *b36) if b36 is not None else l
        vg = nn.value_and_grad(self.model, total)
        loss, grads = vg()
        grads, _ = optim.clip_grad_norm(grads, 1.0)
        self.opt.update(self.model, grads)
        mx.eval(loss, self.model.parameters(), self.opt.state)
        self._ema_update()
        self.state["step"] += 1
        self.counters["train_steps"] += 1
        self.counters["train_samples"] += rc.batch
        return float(loss)

    # ------------------------------------------------------------------ Feynman Gate
    def _propose(self, objs: Objects) -> np.ndarray:
        out = self.model(inputs(objs, self.cfg, self.text, "policy"), ticks=self.rc.eval_ticks, decode=("holo",))
        a = np.array(out["holo"]["ports"][:, :P_PHYS])
        return canonical(a[..., 0] + 1j * a[..., 1])

    def _core_coupling(self) -> dict:
        c = self.model.core
        d = {"A%d" % i: mx.array(a) for i, a in enumerate(c.A)}
        d.update({"M%d" % i: mx.array(m) for i, m in enumerate(c.M)})
        mx.eval(list(d.values()))
        return d

    def feynman_cycle(self, before: dict, losses: list) -> dict:
        rc = self.rc
        t = time.perf_counter()
        # 1. imagine: train objects + fresh self-imagined designs
        fresh, self.state["fresh_seed"] = fresh_objects(rc.fresh_per_cycle, self.state["fresh_seed"], self.used_sha, self.listen, self.pool.text_emb.shape[1])
        n0 = len(self.pool)
        self.pool = self.pool.extend(fresh)
        self.best_u = np.concatenate([self.best_u, np.zeros((len(fresh), P_PHYS), np.complex64)])
        self.best_obj = np.concatenate([self.best_obj, np.full(len(fresh), -1.0, np.float32)])
        old = self.rng.choice(n0, max(rc.imagine_objects - len(fresh), 1), replace=False)
        idx = np.concatenate([old, np.arange(n0, len(self.pool))])
        objs = self.pool.take(idx)
        prop = self._propose(objs)                                         # (B, 18)
        B, D = len(idx), rc.candidates
        cand = np.empty((B, D, P_PHYS), np.complex128)
        cand[:, 0] = prop
        for b in range(B):
            cand[b, 1] = canonical(self.verifier.eigen_drive(objs.occ16[b]))
            if self.best_obj[idx[b]] >= 0:
                cand[b, 2] = self.best_u[idx[b]]
            else:
                cand[b, 2] = cand[b, 1]
        nper = (D - 3) * 3 // 4
        base = np.where(self.rng.random((B, nper, 1)) < 0.5, cand[:, :1], cand[:, 1:2])
        sig = self.rng.choice([0.15, 0.5, 1.2], (B, nper, 1))
        cand[:, 3:3 + nper] = base * np.exp(1j * sig * self.rng.normal(size=(B, nper, P_PHYS))) * np.clip(1 + 0.3 * self.rng.normal(size=(B, nper, P_PHYS)), 0.1, 1.5)
        cand[:, 3 + nper:] = np.exp(2j * np.pi * self.rng.random((B, D - 3 - nper, P_PHYS)))
        cand = canonical(cand)
        # 1b. stress-capped refined drives (always verified, like the proposal)
        tr = time.perf_counter()
        starts = [cand[:, 0], cand[:, 2]][:max(rc.refine_starts, 0)]
        if starts:
            u0 = np.concatenate(starts)
            cured_np = np.array(self.verifier.cure_region(objs.occ16))
            ref = refine_drives(self.verifier, np.tile(objs.occ16, (len(starts), 1)), np.tile(objs.drho, len(starts)), u0, rc.refine_steps, rc.stress_cap,
                                cured=np.tile(cured_np, (len(starts), 1)))
            nref = len(starts)
            cand[:, 3:3 + nref] = ref.reshape(nref, B, P_PHYS).transpose(1, 0, 2)
        else:
            nref = 0
        refine_ms = (time.perf_counter() - tr) * 1e3
        # 2. screen (surrogate, < 1 ms class)
        ts = time.perf_counter()
        so = surrogate_forward(self.model, objs, cand)
        pred_iou = np.array(so["volumetric_iou"]).reshape(B, D)
        pred_st = np.array(so["glass_stress_mpa"]).reshape(B, D)
        screen_ms = (time.perf_counter() - ts) * 1e3
        score = pred_iou - 0.05 * np.maximum(pred_st - STRESS_LIMIT_MPA, 0)
        f0 = 3 + nref
        keep = np.argsort(-score[:, f0:], axis=1)[:, :rc.topk] + f0
        sel = np.concatenate([np.zeros((B, 1), int), np.tile(np.arange(3, f0), (B, 1)), keep], axis=1)   # proposal + refined always verified
        U = np.take_along_axis(cand, sel[..., None], axis=1)
        # 3. exact verification + relabel
        tv = time.perf_counter()
        cured = self.verifier.cure_region(objs.occ16)
        lab = self.verifier.verify(U, objs.occ16, objs.drho, cured)
        verify_ms = (time.perf_counter() - tv) * 1e3
        obj = objective(lab["combined_iou"], lab["glass_mpa"])
        sur_sel_iou = np.take_along_axis(pred_iou, sel, axis=1)
        r_vol = float(np.abs(sur_sel_iou - lab["combined_iou"]).mean())
        scal = self._scalars(lab, objs.compliance)
        # multi-head surprise: the four heads' residuals on this cycle's objects
        pp = np.array(so["p_abs"]).reshape(B, D, -1)
        pp = np.take_along_axis(pp, sel[..., None], axis=1).reshape(-1, R16 ** 3)
        ps = np.stack([np.array(so[k]).reshape(B, D) for k in pcore.SURROGATE_SCALARS], -1)
        ps = np.take_along_axis(ps, sel[..., None], axis=1).reshape(-1, 4)
        tp, tsc = lab["p_abs"].reshape(-1, R16 ** 3), scal.reshape(-1, 4)
        r_sur = min(1.0, 0.5 * (np.linalg.norm(pp - tp) / max(np.linalg.norm(tp), 1e-12) + np.linalg.norm(ps - tsc) / max(np.linalg.norm(tsc), 1e-12)))
        r_text = 1.0 - float(iou32(self._decode_sdf(objs, "text"), objs.sdf).mean())
        r_listen = 1.0 - float(iou32(self._decode_sdf(objs, "listen"), objs.sdf).mean())
        surprise = float(np.mean([r_sur, r_text, r_vol, r_listen]))
        sl0 = pcore.SleepConfig()
        se = self.state.get("surprise_ema")
        self.state["surprise_ema"] = surprise if se is None else sl0.ema * se + (1 - sl0.ema) * surprise
        self.replay["obj"] = np.concatenate([self.replay["obj"], np.repeat(idx, sel.shape[1]).astype(np.int32)])
        self.replay["u"] = np.concatenate([self.replay["u"], U.reshape(-1, P_PHYS).astype(np.complex64)])
        self.replay["p"] = np.concatenate([self.replay["p"], lab["p_abs"].reshape(-1, R16 ** 3).astype(np.float16)])
        self.replay["s"] = np.concatenate([self.replay["s"], scal.reshape(-1, 4)])
        if len(self.replay["obj"]) > rc.replay_cap:
            self.replay = {k: v[-rc.replay_cap:] for k, v in self.replay.items()}
        improved = 0
        for b in range(B):
            j = int(np.argmax(obj[b]))
            if obj[b, j] > self.best_obj[idx[b]]:
                self.best_obj[idx[b]] = obj[b, j]; self.best_u[idx[b]] = U[b, j]; improved += 1
        # 4. adapt: surprise x write_strain homeostat, 5/7 sprouting
        strain = pcore.write_strain(before, self._core_coupling())
        sl = pcore.SleepConfig()
        saturated = bool(self.state["surprise_ema"] > sl.surprise_high and self.state.get("cycles_since_commit", 0) >= rc.plateau_cycles
                         and self.state["cycles"] - self.state.get("last_sprout_cycle", -10 ** 9) >= rc.plateau_cycles)
        strain_eff = max(strain, 1.5 * sl.strain_high) if saturated else strain
        decision = sl.decide(self.state["surprise_ema"], strain_eff, self.state["sleeps_with_strain"])
        sprouted = None
        if decision == "sprout" and self.state["sprouts"] < rc.max_sprouts:
            per = [float(((self._core_coupling()["A%d" % l] - before["A%d" % l]) ** 2).sum()) for l in range(self.cfg.layers)]
            keep = self.ema
            sprouted = list(self.model.core.sprout_pair(int(np.argmax(per)), sl, seed=self.state["step"]))
            mx.eval(self.model.parameters())
            self._ema_reset(keep)
            self.opt = self._new_opt()
            self.state["sprouts"] += 1; self.state["sleeps_with_strain"] = 0
            self.state["last_sprout_cycle"] = self.state["cycles"]; self.state["cycles_since_commit"] = 0
        elif decision == "sleep":
            self.state["sleeps_with_strain"] += 1
            self.state["lr_scale"] = max(0.25, self.state["lr_scale"] * 0.5)
        else:
            self.state["lr_scale"] = min(1.0, self.state["lr_scale"] * 1.25)
            if decision != "sprout":
                self.state["sleeps_with_strain"] = 0
        self.counters["screened"] += B * D
        self.counters["verified"] += int(U.shape[0] * U.shape[1])
        self.counters["imagined_objects"] += B
        self.counters["fresh_objects"] += len(fresh)
        self.counters["feynman_s"] += time.perf_counter() - t
        n_ok = int((lab["glass_mpa"][:, 1:1 + nref] <= rc.stress_cap).sum()) if nref else 0
        return {"objects": int(B), "fresh": len(fresh), "screened": int(B * D), "verified": int(U.size // P_PHYS), "screen_ms": screen_ms,
                "verify_ms": verify_ms, "refine_ms": refine_ms, "surprise": surprise, "surprise_ema": self.state["surprise_ema"],
                "surprise_heads": {"surrogate": r_sur, "text_sdf": r_text, "volumetric": r_vol, "listen": r_listen},
                "write_strain": strain, "saturated": saturated, "decision": decision, "sprouted": sprouted,
                "refined": {"drives": int(nref * B), "under_cap": n_ok,
                            "objective_mean": float(obj[:, 1:1 + nref].mean()) if nref else None,
                            "best_is_refined_share": float(np.mean([1 <= int(np.argmax(obj[b])) <= nref for b in range(B)])) if nref else 0.0},
                "best_improved": improved, "proposal_objective": float(obj[:, 0].mean()), "best_verified_objective": float(obj.max(1).mean()),
                "replay": int(len(self.replay["obj"])), "pool": int(len(self.pool)), "train_loss_mean": float(np.mean(losses)) if losses else None}

    # ------------------------------------------------------------------ held-out scoreboard
    def _decode_sdf(self, objs: Objects, kind: str, bs: int = 8) -> np.ndarray:
        out = []
        for s in range(0, len(objs), bs):
            o = objs.take(np.arange(s, min(s + bs, len(objs))))
            r = self.model(inputs(o, self.cfg, self.text, kind), ticks=self.rc.eval_ticks, decode=("3d",))
            out.append(np.array(r["sdf_mm"]))
        return np.concatenate(out)

    def evaluate(self) -> dict:
        """Gate metrics on val_seen and report metrics on the test sets, both with the EMA weights."""
        t = time.perf_counter()
        work = self._swap(self.ema)
        try:
            val = self._evaluate_set(self.val, self.val03k, self.cured_val, self.val_phys)
            test = self._evaluate_set(self.unseen, self.plus03k, self.cured_unseen, self.heldout_phys)
            if self.lab109 is not None and self.lab109.ok:
                val["detail"]["physics36_nrmse"] = self.lab109.nrmse(self.model, "val_seen")
                test["detail"]["physics36_nrmse"] = self.lab109.nrmse(self.model, "test_unseen_family")
        finally:
            self._ema_weights = dict(tree_flatten(self.model.parameters()))
            self._swap(work)
        self.counters["eval_s"] += time.perf_counter() - t
        return {"metrics": val["metrics"], "detail": val["detail"], "test_metrics": test["metrics"], "test_detail": test["detail"],
                "seconds": time.perf_counter() - t}

    def _evaluate_set(self, u: Objects, lis: Objects, cured, h: dict) -> dict:
        m: dict[str, Any] = {}
        m["text_to_3d_sdf_iou"] = float(iou32(self._decode_sdf(u, "text"), u.sdf).mean())
        m["listen_iou_plus03k"] = float(iou32(self._decode_sdf(lis, "listen"), lis.sdf).mean())
        props = np.concatenate([self._propose(u.take(np.arange(s, min(s + 8, len(u))))) for s in range(0, len(u), 8)])
        lab = self.verifier.verify(props[:, None, :], u.occ16, u.drho, cured)
        ob = objective(lab["combined_iou"][:, 0], lab["glass_mpa"][:, 0])
        m["volumetric_field_iou"] = float(ob.mean())
        so = surrogate_forward(self.model, u, h["u"])
        Bn, Dn = h["u"].shape[:2]
        pp = np.array(so["p_abs"]).reshape(Bn * Dn, -1)
        tp = h["p"].reshape(Bn * Dn, -1)
        ps = np.stack([np.array(so[k]) for k in pcore.SURROGATE_SCALARS], 1)
        tsc = h["s"].reshape(Bn * Dn, 4)
        rel_p = float(np.linalg.norm(pp - tp) / max(np.linalg.norm(tp), 1e-12))
        rel_s = float(np.linalg.norm(ps - tsc) / max(np.linalg.norm(tsc), 1e-12))
        m["surrogate_rel_l2"] = 0.5 * (rel_p + rel_s)
        detail = {"surrogate_rel_l2_p": rel_p, "surrogate_rel_l2_scalars": rel_s,
                  "volumetric_combined_iou_raw": float(lab["combined_iou"][:, 0].mean()), "volumetric_acoustic_iou": float(lab["acoustic_iou"][:, 0].mean()),
                  "volumetric_stress_ok_share": float((lab["glass_mpa"][:, 0] <= STRESS_LIMIT_MPA).mean()),
                  "volumetric_glass_mpa_median": float(np.median(lab["glass_mpa"][:, 0])), "volumetric_exact_eigen_drive_reference": self.eigen_ceiling,
                  "volumetric_exact_eigen_drive_raw": self.eigen_raw}
        return {"metrics": m, "detail": detail}

    def invariants(self, full_certificate: bool) -> dict:
        inv = {"row_mass": row_mass(self.model.core), "row_mass_budget": self.cfg.row_mass_budget, "ssm_max_modulus": self.model.core.ssm_modulus()}
        inv["ok"] = inv["row_mass"] <= inv["row_mass_budget"] + 1e-6 and inv["ssm_max_modulus"] < 1.0
        if full_certificate:
            c = pcore.certify(self.model)
            inv.update(certified=c["certified"], cadence_row_mass=c["row_mass"], rate=c["rate"], spectral_radius_K=c["spectral_radius_K"], cadence=c["library"])
            inv["ok"] = inv["ok"] and c["certified"]
        return inv

    def commit(self, ev: dict, extra: dict) -> dict:
        """Gate on val_seen metrics only; what is saved and certified are the EMA weights that were evaluated."""
        m = ev["metrics"]
        J = composite(m)
        ok, why = should_commit(m, self.state["best"], self.state["best_J"] if self.state["best_J"] is not None else -1.0, self.rc.regress_tol, self.rc.min_delta)
        work = self._swap(self._ema_weights)
        try:
            return self._commit(ev, extra, m, J, ok, why)
        finally:
            self._swap(work)

    def _commit(self, ev, extra, m, J, ok, why) -> dict:
        inv = self.invariants(full_certificate=ok)
        if ok and not inv["ok"]:
            ok, why = False, "physics invariant failed: %s" % {k: inv[k] for k in inv if k != "cadence"}
        row = {"v": VERSION, "gate": GATE, "ts": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), "step": self.state["step"],
               "kind": ("rebaseline" if self.resumed else "baseline") if self.state["best"] is None else "eval", "metrics": m, "composite": J, "detail": ev["detail"],
               "test_metrics": ev["test_metrics"], "test_composite": composite(ev["test_metrics"]), "test_detail": ev["test_detail"], "weights": "ema(%g)" % self.rc.ema,
               "committed": ok, "reason": why, "invariants": inv, "params": pcore.param_count(self.model), "sprout_ranks": list(self.cfg.sprout_ranks),
               "registers": "SIMULATED duct modes + Born LISTEN; DERIVED verifier composition/optics/stress; nothing measured"}
        row.update(extra)
        if ok:
            name = "best_step_%08d.safetensors" % self.state["step"]
            meta = {"task": "#112", "gate": GATE, "step": self.state["step"], "metrics": m, "composite": J, "test_metrics": ev["test_metrics"],
                    "weights": "ema(%g)" % self.rc.ema, "verifier": self.verifier.meta, "p_scale": self.verifier.p_scale}
            tmp = self.dir / ("tmp_" + name)                              # mlx appends .safetensors to other suffixes
            sha = save_core(self.model, tmp, meta)
            best = self.dir / name
            if best.exists():
                raise RuntimeError("refusing to overwrite %s" % best)
            os.link(tmp, best)                                             # immutable snapshot
            os.replace(tmp, self.dir / "latest.safetensors")
            p36 = {k[len("physics36."):]: np.array(v) for k, v in tree_flatten(self.model.parameters()) if k.startswith("physics36.")}
            np.savez(self.dir / ("physics36_step_%08d.npz" % self.state["step"]), **p36)
            np.savez(self.dir / "latest_physics36.tmp.npz", **p36)
            os.replace(self.dir / "latest_physics36.tmp.npz", self.dir / "latest_physics36.npz")
            self.state.update(best=m, best_J=J, best_step=self.state["step"], commits=self.state["commits"] + 1, cycles_since_commit=0)
            row.update(checkpoint=name, checkpoint_sha256=sha)
            self._prune()
            self._save_replay()
            (self.dir / "state.json").write_text(json.dumps(self.state, indent=1, default=float))
        else:
            row.update(checkpoint=None, best_composite=self.state["best_J"])
            self.state["cycles_since_commit"] = self.state.get("cycles_since_commit", 0) + 1
        return scoreboard_append(self.scoreboard, row)

    def _prune(self) -> None:
        snaps = sorted(self.dir.glob("best_step_*.safetensors"))
        for p in snaps[1:-self.rc.keep_best] if len(snaps) > self.rc.keep_best + 1 else []:
            p.unlink()
            side = self.dir / p.name.replace("best_step_", "physics36_step_").replace(".safetensors", ".npz")
            if side.exists():
                side.unlink()

    # ------------------------------------------------------------------ main loop
    def run(self) -> dict:
        rc = self.rc
        deadline = self.t0 + rc.minutes * 60.0
        self.log("data %.1f s, text channel %.1f s, pool %d, held-out %d unseen + %d plus03k, replay %d, resumed %s, params %d" % (
            self.data_s, self.text_s, len(self.pool), len(self.unseen), len(self.plus03k), len(self.replay["obj"]), self.resumed, pcore.param_count(self.model)))
        rows = []
        if self.state["best"] is None:
            ev = self.evaluate()
            rows.append(self.commit(ev, {"feynman": None, "peak_metal_gb": mx.get_peak_memory() / 1e9}))
            self.log("%s on val %s J=%.4f | test J=%.4f (%.1f s)" % (rows[-1]["kind"], {k: round(v, 4) for k, v in ev["metrics"].items()}, rows[-1]["composite"],
                                                                      rows[-1]["test_composite"], ev["seconds"]))
        peak_all = mx.get_peak_memory() / 1e9
        while time.perf_counter() < deadline - 20 and (rc.max_cycles <= 0 or self.state["cycles"] < rc.max_cycles):   # no 1-step tail cycles
            before = self._core_coupling()
            mx.reset_peak_memory()
            losses = []
            tc = time.perf_counter()
            for _ in range(rc.cycle_steps):
                ts = time.perf_counter()
                losses.append(self.train_step())
                self.counters["train_s"] += time.perf_counter() - ts
                if rc.sleep_ms > 0:
                    time.sleep(rc.sleep_ms / 1e3); self.counters["sleep_s"] += rc.sleep_ms / 1e3
                if time.perf_counter() > deadline - 20:
                    break
            train_wall = time.perf_counter() - tc
            fy = self.feynman_cycle(before, losses)
            ev = self.evaluate()
            peak = mx.get_peak_memory() / 1e9
            peak_all = max(peak_all, peak)
            self.state["cycles"] += 1
            rows.append(self.commit(ev, {"feynman": fy, "peak_metal_gb": peak, "cycle_train_wall_s": train_wall,
                                         "samples_per_s": len(losses) * rc.batch / max(train_wall, 1e-9)}))
            if not rows[-1]["committed"]:
                (self.dir / "state.json").write_text(json.dumps(self.state, indent=1, default=float)) if (self.dir / "latest.safetensors").exists() else None
            self.log("step %d loss %.3f | val %s J=%.4f %s | test J=%.4f | feynman %s surprise %.3f (ema %.3f) strain %.1e sat %s refined %d/%d under cap obj %.3f->%.3f | lr x%.3f | peak %.2f GB" % (
                self.state["step"], fy["train_loss_mean"] or float("nan"), {k: round(v, 4) for k, v in ev["metrics"].items()}, rows[-1]["composite"],
                "COMMIT" if rows[-1]["committed"] else "hold (%s)" % rows[-1]["reason"], rows[-1]["test_composite"], fy["decision"], fy["surprise"], fy["surprise_ema"],
                fy["write_strain"], fy["saturated"], fy["refined"]["under_cap"], fy["refined"]["drives"], fy["proposal_objective"], fy["best_verified_objective"],
                self.opt.learning_rate.item() / self.rc.lr if hasattr(self.opt.learning_rate, "item") else float(self.opt.learning_rate) / self.rc.lr, peak))
            if peak > rc.max_metal_gb:
                self.log("STOP: peak Metal %.2f GB > %.1f GB budget" % (peak, rc.max_metal_gb))
                break
            time.sleep(rc.sleep_ms / 1e3)
        wall = time.perf_counter() - self.t0
        c = self.counters
        return {"task": "#112", "version": VERSION, "gate": GATE, "wall_s": wall, "minutes_budget": rc.minutes, "run_config": dataclasses.asdict(rc),
                "device": str(mx.default_device()), "mlx": mx.__version__, "params": pcore.param_count(self.model), "sprout_ranks": list(self.cfg.sprout_ranks),
                "peak_metal_gb": peak_all, "counters": c, "steps_per_s": c["train_steps"] / max(c["train_s"], 1e-9),
                "train_samples_per_s": c["train_samples"] / max(c["train_s"], 1e-9),
                "gpu_duty_estimate": (c["train_s"] + c["feynman_s"] + c["eval_s"]) / max(wall, 1e-9),
                "baseline": next((r for r in self._rows() if r["kind"] == "baseline"), None), "last": rows[-1] if rows else None,
                "state": self.state, "scoreboard": scoreboard_verify(self.scoreboard), "verifier": self.verifier.meta,
                "eigen_reference_volumetric": self.eigen_ceiling, "resumed": self.resumed}

    def _rows(self) -> list[dict]:
        return [json.loads(l) for l in self.scoreboard.read_text().splitlines()] if self.scoreboard.exists() else []


def verify_dir(ckpt_dir: Path = CKPT_DIR) -> dict:
    sb = scoreboard_verify(ckpt_dir / "scoreboard.jsonl")
    shas = {}
    for r in (json.loads(l) for l in (ckpt_dir / "scoreboard.jsonl").read_text().splitlines()) if (ckpt_dir / "scoreboard.jsonl").exists() else []:
        if r.get("checkpoint"):
            p = ckpt_dir / r["checkpoint"]
            shas[r["checkpoint"]] = "pruned" if not p.exists() else ("ok" if hashlib.sha256(p.read_bytes()).hexdigest() == r["checkpoint_sha256"] else "MISMATCH")
    sb["checkpoints"] = shas
    sb["ok"] = sb["chain_ok"] and sb["committed_monotonic"] and "MISMATCH" not in shas.values()
    return sb


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    for f in dataclasses.fields(RunConfig):
        if f.type in ("bool", bool):
            continue
        r.add_argument("--" + f.name.replace("_", "-"), type=type(f.default), default=f.default)
    r.add_argument("--no-text", action="store_true", help="hashed corpus embedding instead of the frozen LM")
    r.add_argument("--tiny", action="store_true", help="tiny model (tests)")
    r.add_argument("--ckpt-dir", default=str(CKPT_DIR))
    r.add_argument("--receipt", default=None)
    r.add_argument("--force", action="store_true", help="run even if another MLX GPU job is detected")
    v = sub.add_parser("verify")
    v.add_argument("--ckpt-dir", default=str(CKPT_DIR))
    a = ap.parse_args(argv)
    if a.cmd == "verify":
        res = verify_dir(Path(a.ckpt_dir))
        print(json.dumps(res, indent=1))
        return 0 if res["ok"] else 1
    rc = RunConfig(**{f.name: getattr(a, f.name) for f in dataclasses.fields(RunConfig) if hasattr(a, f.name)})
    rc.use_text_lm, rc.tiny = not a.no_text, a.tiny
    d = Path(a.ckpt_dir)
    d.mkdir(parents=True, exist_ok=True)
    others = _gpu_jobs()
    if others and not a.force:
        print("REFUSED: another MLX GPU job is running (Wave 8 law: 1 at a time):\n  " + "\n  ".join(others))
        return 2
    lock = open(d / ".gpu_job.lock", "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        print("REFUSED: %s is locked by another trainer" % (d / ".gpu_job.lock"))
        return 2
    tr = Trainer(rc, d, log=lambda s: print(s, flush=True))
    res = tr.run()
    out = Path(a.receipt) if a.receipt else d / "last_run_receipt.json"
    out.write_text(json.dumps(res, indent=1, default=float))
    print("receipt -> %s" % out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
