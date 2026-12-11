#!/usr/bin/env python3
"""Prime-Core v1: the workstation brain of Prime (hub task #105, INS-44 W8-2; design laws INS-39).

    <mlx python> -m holo.prime_core dryrun [--out receipt.json] [--no-text]   # < 60 s architecture gate, no training
    <mlx python> -m holo.prime_core params                                    # parameter count by block

MLX python: /Users/alexanderosika/Documents/karma-is-all-you-need/prime/.venv/bin/python (mlx, mlx_lm 0.31.3,
cadence-net 0.11.0 MIT; ie.cadence_pin() refuses any other Cadence, the GPL-3.0 0.101.0 included).

Prime-Edge (LMQ8 v1, < 60 kB int8 on the RP2350B, twin/Firmware/desktop/) is FROZEN and is not touched here. Prime-Core
is a separate 15M-30M parameter model on the M5 GPU. One shared latent (INS-39 law 4): an 8 x 8 x 8 grid of cells,
d channels per cell, L layers. Four codecs write into it and read out of it.

Certified contractive symmetric core (INS-39 laws 1, 2, 3, 7)
    Per tick, every layer l of every cell:
        h_l <- (1 - dt) h_l + dt tanh( W_l h_l + M_{l-1} h_{l-1} + M_l^T h_{l+1} + S_l * h_l + u_l )
    W_l = 0.5 (A_l + A_l^T) + U_l diag(g_l) U_l^T with a zero diagonal (Cadence forbids autapses; self-feedback is the
          leak). U_l, g_l are the sprouted rank units (g zero-initialised: sprouting does not change the function).
    M_l   the tied feedforward/feedback pair between layers l and l+1 (the layered tied-feedback wiring of the
          Cadence x Prime merge): the same matrix carries l -> l+1 and, transposed, l+1 -> l.
    S_l   a depthwise 3 x 3 x 3 stencil with one weight per channel for faces, edges and corners: invariant under all
          48 cube symmetries, reflections included (achiral, mirror-balanced), and a symmetric operator on the grid.
    The whole linear operator K is therefore symmetric (W = W^T: an energy exists, a +-beta contrast is its gradient).
    Contraction is built in, not hoped for: each block is rescaled in the forward pass so its largest absolute row
    (and column) sum is at most its share of the budget (intra 0.20, each tied pair 0.10, stencil 0.10), so every row of
    K has absolute mass <= 0.50 whatever the weights are. Cadence's certificate then gives the sup-norm rate
    1 - dt (1 - L rho) with L the Lipschitz constant of Cadence's neuron (1.0025 >= 1 = tanh'), rho <= 0.5, and
    rho(K) <= ||K||_inf < 1. Measured on the actual weights by cd.certificate on a Cadence brain of one interior cell
    column (every row of an interior cell is present, so its row mass is the row mass of the infinite grid).
    Across strokes: a complex diagonal oscillatory SSM m <- lambda m + B pool(h_top), |lambda| = 0.999 sigmoid(.) < 1,
    read back as an input drive of the next stroke; the settled h is kept as the zero-parameter warm start.
    Abstain: the Cadence error bound movement / (1 - rate) of the last tick; a sample whose bound stays above
    `abstain_tol` is flagged instead of answered.
    SleepConfig: (surprise, write_strain) homeostat; persistent strain after sleep sprouts a 5/7 rank pair (5 units on
    the strained layer, 7 on its tied neighbour), zero-initialised, never erasing weights (INS-39 law 5).

Codecs into / out of the shared latent
    Codec_Text  frozen local LM through mlx_lm (default mlx-community/Qwen3-0.6B-4bit from the local HF cache; never
                trained here) -> last hidden states of the spec and of retrieved Handbook chunks -> trainable projection
                and 2 cross-attention blocks (cells attend to text). A pooled alignment head maps the latent back to
                the LM space for a contrastive objective.
    Codec_3D    continuous 32^3 signed distance (mm) + material class (0 empty, 1..118 = Z, 119..125 = the composite
                palette of holo/procedural_worlds.py) <-> latent by strided 3D convolutions, plus a Fourier-feature
                coordinate MLP that answers SDF and material at any probe point. <= 300 B procedural AST bytes
                (holo/procedural_worlds.py programs) <-> latent: transformer encoder + cross-attention in, 300
                learned queries with direct per-byte prediction out (INS-39 law 4: direct prediction on compact tokens).
    Codec_Holo  Rev S drive in one tensor contract: 36 phased acoustic ports (complex, |a| <= 1), 6 flat-panel
                single-shot optical cure masks (32 x 32 each), LISTEN (24 SMI rows + chamber dT, +0.3 K calibration
                mode), medium (S-VOL1 density mismatch kg/m^3, sound-speed ratio, degassed flag, temperature) and a
                mode token (acoustic mold / optical lock / LISTEN). Out: the same contract plus a forward SMI head.
    Prime-Physics  < 1 ms surrogate head: (geometry code, drive, medium) -> |p| on a 16^3 grid, peak glass stress
                (MPa), holding margin, volumetric IoU, structural compliance. It is a screen; exact verification stays
                with holo/mlx_physics.py (task #104, the Feynman Gate).

Registers: the architecture, the certificate and the gate are DERIVED and checked on the real weights at init. Nothing
here is trained: every output is untrained and means nothing physically until #107. The surrogate's physics targets
in the dry run are random placeholders (shape and speed only). S-VOL1 numbers (100-130 kg/m^3 density match, glass
stress 2-5 MPa < 10 MPa, degassing) are quoted from the #98 receipt via PRIME_CORE_ARCHITECTURE.md, not re-derived.
"""
from __future__ import annotations

import argparse
import dataclasses
import hashlib
import json
import math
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
from mlx.utils import tree_flatten  # noqa: E402

from holo import inner_eye as ie  # noqa: E402  (cadence_pin: cadence-net 0.11.0 MIT, INS-41)

N_MAT = 126                         # 0 empty, 1..118 Z, 119..125 composites (procedural_worlds.COMPOSITE_KEYS, bytes 200..206)
AST_LEN, AST_PAD, AST_VOCAB = 300, 256, 257
SVOL1 = {"density_match_kg_m3": (100.0, 130.0), "glass_stress_typ_mpa": (2.0, 5.0), "glass_stress_limit_mpa": 10.0,
         "degassing_required": True, "optical_panels": 6, "panel_transmission": 0.96, "source": "#98 S-VOL1 via PRIME_CORE_ARCHITECTURE.md (quoted)"}
MODES = ("acoustic_mold", "optical_lock", "listen")
ISSUE_92_ROW_MASS = 8126.0          # the legacy 66,401-parameter Prime CNN (#92 surgeon receipt)
PRIME_EDGE = {"status": "FROZEN", "budget": "< 60 kB int8 (LMQ8 v1, RP2350B)", "touched_here": False}


@dataclasses.dataclass
class PrimeCoreConfig:
    grid: int = 8                    # latent cells per side
    d: int = 384                     # channels per cell
    layers: int = 6                  # core layers (tied-feedback stack)
    dt: float = 0.8                  # settle step (Cadence dt)
    ticks: int = 8                   # default settle ticks
    share_intra: float = 0.20        # row-mass budget per block; total 0.50
    share_tied: float = 0.10
    share_stencil: float = 0.10
    ssm: int = 256                   # complex modes of the across-stroke memory
    heads: int = 8
    sdf_res: int = 32
    sdf_clip_mm: float = 3.0
    mat_emb: int = 16
    fourier: int = 8                 # Fourier bands of the coordinate MLP
    text_dim: int = 1024             # hidden size of the frozen LM
    text_model: str = "mlx-community/Qwen3-0.6B-4bit"
    ports: int = 36                  # Rev S phased ports (12-port subset: first 12)
    panels: int = 6
    panel_res: int = 32
    smi: int = 24
    medium: int = 4                  # density mismatch kg/m^3 / 100, c ratio, degassed, dT K
    surrogate_res: int = 16
    surrogate_width: int = 512
    surrogate_modes: int = 256       # |p| = softplus(coefficients @ learned modal basis)
    abstain_tol: float = 1e-3
    sprout_ranks: tuple = ()         # rank units sprouted per layer (restored from checkpoints)

    @property
    def row_mass_budget(self) -> float:
        return self.share_intra + 2 * self.share_tied + self.share_stencil

    def to_json(self) -> str:
        return json.dumps(dataclasses.asdict(self), sort_keys=True)

    @staticmethod
    def from_json(s: str) -> "PrimeCoreConfig":
        d = json.loads(s)
        d["sprout_ranks"] = tuple(d.get("sprout_ranks", ()))
        return PrimeCoreConfig(**d)


@dataclasses.dataclass
class SleepConfig:
    """Two-signal homeostat (INS-39 law 5; One-Brain probes: mastery 0.04 / 0.00, fatigue 0.32 / 0.28)."""
    surprise_high: float = 0.20      # residual error that still needs learning
    strain_high: float = 0.15        # relative write size that means the weights are being overwritten
    mastery_surprise: float = 0.05
    mastery_strain: float = 0.02
    sleeps_before_sprout: int = 1    # strain that survives this many sleeps sprouts capacity
    sprout_pair: tuple = (5, 7)      # rank units: strained layer, tied neighbour
    ema: float = 0.9

    def decide(self, surprise: float, write_strain: float, sleeps_with_strain: int) -> str:
        if surprise <= self.mastery_surprise and write_strain <= self.mastery_strain:
            return "mastered"
        if write_strain > self.strain_high:
            return "sprout" if sleeps_with_strain >= self.sleeps_before_sprout else "sleep"
        if surprise > self.surprise_high:
            return "learn"
        return "consolidate"


def write_strain(before: dict, after: dict) -> float:
    """Relative size of one write: ||dW|| / ||W|| over the core coupling."""
    num = sum(float(((after[k] - before[k]) ** 2).sum()) for k in before)
    den = sum(float((before[k] ** 2).sum()) for k in before)
    return math.sqrt(num / max(den, 1e-30))


# ----------------------------------------------------------------------------------------------------------
# the certified contractive symmetric core
# ----------------------------------------------------------------------------------------------------------
def _abs_row_max(w):
    return mx.abs(w).sum(axis=1).max()


def _abs_col_max(w):
    return mx.abs(w).sum(axis=0).max()


def _cap(w, share: float, cols: bool):
    n = _abs_row_max(w)
    if cols:
        n = mx.maximum(n, _abs_col_max(w))
    return w * (share / mx.maximum(n, share))


STENCIL_TAPS = (6, 12, 8)            # faces, edges, corners of a 3 x 3 x 3 cube (centre excluded: no autapse)


def _pair(x, axis: int):
    """Sum of the two neighbours along spatial axis (1, 2 or 3), zero outside the grid."""
    G = x.shape[axis]
    pad = [(0, 0)] * x.ndim
    pad[axis] = (1, 1)
    xp = mx.pad(x, pad)
    lo = [slice(None)] * x.ndim
    hi = [slice(None)] * x.ndim
    lo[axis] = slice(0, G)
    hi[axis] = slice(2, G + 2)
    return xp[tuple(lo)] + xp[tuple(hi)]


def mirror_stencil(x, s):
    """Depthwise achiral 3x3x3 stencil. x (B, G, G, G, C); s (3, C) = face, edge, corner weight per channel."""
    a, b = _pair(x, 1), _pair(x, 2)
    c = _pair(x, 3)
    ab, ac, bc = _pair(a, 2), _pair(a, 3), _pair(b, 3)
    abc = _pair(ab, 3)
    return s[0] * (a + b + c) + s[1] * (ab + ac + bc) + s[2] * abc


class ContractiveCore(nn.Module):
    def __init__(self, cfg: PrimeCoreConfig) -> None:
        super().__init__()
        self.cfg = cfg
        d, L = cfg.d, cfg.layers
        self.A = [mx.random.normal((d, d)) * (1.0 / math.sqrt(d)) for _ in range(L)]
        self.M = [mx.random.normal((d, d)) * (1.0 / math.sqrt(d)) for _ in range(L - 1)]
        self.S = mx.random.normal((L, 3, d)) * 0.02
        ranks = cfg.sprout_ranks or (0,) * L
        self.U = [mx.random.normal((d, r)) * (1.0 / math.sqrt(d)) for r in ranks]
        self.g = [mx.zeros((r,)) for r in ranks]
        self.inp = [nn.Linear(d, d) for _ in range(L)]
        m = cfg.ssm
        self.ssm_r = mx.random.uniform(1.0, 4.0, (m,))           # |lambda| = 0.999 sigmoid(r): 0.73 .. 0.98
        self.ssm_theta = mx.random.uniform(0.0, math.pi, (m,))   # oscillation per stroke
        self.ssm_in = nn.Linear(d, 2 * m)
        self.ssm_out = nn.Linear(2 * m, d)
        self._eye = mx.eye(d)

    # effective (budget-capped) coupling, recomputed every forward so training can never leave the certified set
    def effective(self) -> dict[str, Any]:
        cfg = self.cfg
        off = 1.0 - self._eye
        W = []
        for l in range(cfg.layers):
            w = 0.5 * (self.A[l] + self.A[l].T)
            if self.U[l].shape[1]:
                w = w + (self.U[l] * self.g[l]) @ self.U[l].T
            W.append(_cap(w * off, cfg.share_intra, cols=False))
        M = [_cap(m, cfg.share_tied, cols=True) for m in self.M]
        mass = 6 * mx.abs(self.S[:, 0]) + 12 * mx.abs(self.S[:, 1]) + 8 * mx.abs(self.S[:, 2])     # (L, C)
        S = self.S * (cfg.share_stencil / mx.maximum(mass, cfg.share_stencil))[:, None, :]
        return {"W": W, "M": M, "S": S}

    def linear(self, h: list, eff: dict) -> list:
        """K h for the stacked state (no input, no nonlinearity)."""
        L = self.cfg.layers
        out = []
        for l in range(L):
            z = h[l] @ eff["W"][l] + mirror_stencil(h[l], eff["S"][l])
            if l > 0:
                z = z + h[l - 1] @ eff["M"][l - 1].T
            if l < L - 1:
                z = z + h[l + 1] @ eff["M"][l]
            out.append(z)
        return out

    def settle(self, u, h0: list | None = None, ticks: int | None = None, eff: dict | None = None, eval_each: bool = False):
        """u (B, G, G, G, d) drive -> settled stack, per-tick sup-norm movement of the last tick (B,)."""
        cfg = self.cfg
        ticks = cfg.ticks if ticks is None else ticks
        eff = self.effective() if eff is None else eff
        ul = [lin(u) for lin in self.inp]
        h = [mx.zeros_like(u) for _ in range(cfg.layers)] if h0 is None else list(h0)
        move = mx.zeros((u.shape[0],))
        for _ in range(ticks):
            z = self.linear(h, eff)
            new = [(1 - cfg.dt) * h[l] + cfg.dt * mx.tanh(z[l] + ul[l]) for l in range(cfg.layers)]
            move = mx.max(mx.stack([mx.abs(n - o).reshape(n.shape[0], -1).max(axis=1) for n, o in zip(new, h)]), axis=0)
            h = new
            if eval_each:                                   # inference: no graph kept across ticks
                mx.eval(h, move)
        return h, move

    def ssm_step(self, m_re, m_im, h_top):
        """Across-stroke complex diagonal memory. Returns new (re, im) and its drive into the next stroke."""
        r = 0.999 * mx.sigmoid(self.ssm_r)
        lr, li = r * mx.cos(self.ssm_theta), r * mx.sin(self.ssm_theta)
        b = self.ssm_in(h_top.mean(axis=(1, 2, 3)))
        br, bi = mx.split(b, 2, axis=-1)
        nr = lr * m_re - li * m_im + br
        ni = lr * m_im + li * m_re + bi
        return nr, ni

    def ssm_drive(self, m_re, m_im):
        return self.ssm_out(mx.concatenate([m_re, m_im], axis=-1))

    def ssm_modulus(self) -> float:
        return float((0.999 * mx.sigmoid(self.ssm_r)).max())

    def sprout(self, layer: int, k: int, seed: int = 0) -> None:
        """Grow k zero-gain rank units on one layer (function-preserving; optimizer state must be rebuilt)."""
        d = self.cfg.d
        U = mx.random.normal((d, k), key=mx.random.key(seed)) * (1.0 / math.sqrt(d))
        self.U[layer] = mx.concatenate([self.U[layer], U], axis=1)
        self.g[layer] = mx.concatenate([self.g[layer], mx.zeros((k,))])
        self.cfg.sprout_ranks = tuple(int(u.shape[1]) for u in self.U)

    def sprout_pair(self, layer: int, sleep: SleepConfig, seed: int = 0) -> tuple[int, int]:
        nb = layer + 1 if layer + 1 < self.cfg.layers else layer - 1
        self.sprout(layer, sleep.sprout_pair[0], seed)
        self.sprout(nb, sleep.sprout_pair[1], seed + 1)
        return layer, nb


# ----------------------------------------------------------------------------------------------------------
# shared blocks
# ----------------------------------------------------------------------------------------------------------
class XAttn(nn.Module):
    """Cells attend to modality tokens: x + attn(ln x, kv), then x + mlp(ln x)."""

    def __init__(self, d: int, kv: int, heads: int) -> None:
        super().__init__()
        self.ln_q, self.ln_kv, self.ln_m = nn.LayerNorm(d), nn.LayerNorm(kv), nn.LayerNorm(d)
        self.att = nn.MultiHeadAttention(d, heads, key_input_dims=kv, value_input_dims=kv)
        self.mlp = nn.Sequential(nn.Linear(d, 4 * d), nn.GELU(), nn.Linear(4 * d, d))

    def __call__(self, x, kv, kv_mask=None):
        k = self.ln_kv(kv)
        mask = None if kv_mask is None else mx.where(kv_mask, 0.0, -1e9)[:, None, None, :]
        x = x + self.att(self.ln_q(x), k, k, mask=mask)
        return x + self.mlp(self.ln_m(x))


def fourier_features(q, bands: int):
    f = (2.0 ** mx.arange(bands)) * math.pi
    a = q[..., None] * f                                         # (B, Q, 3, F)
    return mx.concatenate([q, mx.sin(a).reshape(*q.shape[:-1], -1), mx.cos(a).reshape(*q.shape[:-1], -1)], axis=-1)


def trilinear(feat, q):
    """feat (B, R, R, R, C), q (B, Q, 3) in [-1, 1] -> (B, Q, C)."""
    B, R, C = feat.shape[0], feat.shape[1], feat.shape[-1]
    x = mx.clip((q + 1) * 0.5 * (R - 1), 0, R - 1 - 1e-4)
    i0 = mx.floor(x).astype(mx.int32)
    w = x - i0
    flat = feat.reshape(B * R ** 3, C)
    base = (mx.arange(B) * R ** 3)[:, None]
    out = 0
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                idx = ((i0[..., 0] + dx) * R + (i0[..., 1] + dy)) * R + (i0[..., 2] + dz) + base
                wt = (w[..., 0] if dx else 1 - w[..., 0]) * (w[..., 1] if dy else 1 - w[..., 1]) * (w[..., 2] if dz else 1 - w[..., 2])
                out = out + mx.take(flat, idx.reshape(-1), axis=0).reshape(*idx.shape, C) * wt[..., None]
    return out


# ----------------------------------------------------------------------------------------------------------
# codecs
# ----------------------------------------------------------------------------------------------------------
def shuffle_up(x):
    """(B, G, G, G, 8 C) -> (B, 2G, 2G, 2G, C): each cell's channels become its 2 x 2 x 2 sub-voxels."""
    B, G, C8 = x.shape[0], x.shape[1], x.shape[-1]
    C = C8 // 8
    x = x.reshape(B, G, G, G, 2, 2, 2, C).transpose(0, 1, 4, 2, 5, 3, 6, 7)
    return x.reshape(B, 2 * G, 2 * G, 2 * G, C)


class Codec3D(nn.Module):
    def __init__(self, cfg: PrimeCoreConfig) -> None:
        super().__init__()
        d = cfg.d
        self.cfg = cfg
        self.mat_emb = nn.Embedding(N_MAT, cfg.mat_emb)
        self.enc1 = nn.Conv3d(1 + cfg.mat_emb, 64, 3, stride=2, padding=1)       # 32 -> 16
        self.enc2 = nn.Conv3d(64, 192, 3, stride=2, padding=1)                   # 16 -> 8
        self.enc3 = nn.Linear(192, d)
        self.dec1 = nn.Linear(d, 8 * 128)                                        # 8 -> 16 by sub-voxel shuffle (no 32^3 im2col)
        self.dec2 = nn.Conv3d(128, 64, 3, padding=1)                             # at 16
        self.dec3 = nn.Linear(64, 8 * 32)                                        # 16 -> 32 by sub-voxel shuffle
        self.head = nn.Linear(32, 1 + N_MAT)
        qin = 3 + 6 * cfg.fourier + 32
        self.query = nn.Sequential(nn.Linear(qin, 512), nn.GELU(), nn.Linear(512, 512), nn.GELU(), nn.Linear(512, 1 + N_MAT))
        # AST bytes
        self.ast_emb = nn.Embedding(AST_VOCAB, d)
        self.ast_pos = mx.random.normal((AST_LEN, d)) * 0.02
        self.ast_enc = nn.TransformerEncoder(1, d, cfg.heads, 4 * d)
        self.ast_in = XAttn(d, d, cfg.heads)
        self.ast_q = mx.random.normal((AST_LEN, d)) * 0.02
        self.ast_read = XAttn(d, d, cfg.heads)
        self.ast_dec = nn.TransformerEncoder(1, d, cfg.heads, 4 * d)
        self.ast_head = nn.Linear(d, AST_VOCAB)

    def encode_field(self, sdf_mm, mat):
        """sdf_mm (B, R, R, R) mm, mat (B, R, R, R) int -> (B, 8, 8, 8, d)."""
        x = mx.concatenate([mx.clip(sdf_mm, -self.cfg.sdf_clip_mm, self.cfg.sdf_clip_mm)[..., None] / self.cfg.sdf_clip_mm, self.mat_emb(mat)], axis=-1)
        x = nn.gelu(self.enc1(x))
        x = nn.gelu(self.enc2(x))
        return self.enc3(x)

    def decode_field(self, h_top):
        f = shuffle_up(nn.gelu(self.dec1(h_top)))               # (B, 16, 16, 16, 128)
        f = nn.gelu(self.dec2(f))
        f = shuffle_up(nn.gelu(self.dec3(f)))                   # (B, 32, 32, 32, 32)
        out = self.head(f)
        return out[..., 0] * self.cfg.sdf_clip_mm, out[..., 1:], f

    def query_points(self, feat32, q):
        """Continuous SDF (mm) and material logits at probe points q (B, Q, 3) in [-1, 1]."""
        x = mx.concatenate([fourier_features(q, self.cfg.fourier), trilinear(feat32, q)], axis=-1)
        o = self.query(x)
        return o[..., 0] * self.cfg.sdf_clip_mm, o[..., 1:]

    def encode_ast(self, cells, tokens):
        mask = tokens != AST_PAD
        x = self.ast_emb(tokens) + self.ast_pos
        am = mx.where(mask, 0.0, -1e9)[:, None, None, :]
        x = self.ast_enc(x, am)
        return self.ast_in(cells, x, mask)

    def decode_ast(self, cells_top):
        B = cells_top.shape[0]
        q = mx.broadcast_to(self.ast_q, (B, AST_LEN, self.ast_q.shape[-1]))
        q = self.ast_read(q, cells_top)
        return self.ast_head(self.ast_dec(q, None))


class CodecText(nn.Module):
    def __init__(self, cfg: PrimeCoreConfig) -> None:
        super().__init__()
        d = cfg.d
        self.proj = nn.Linear(cfg.text_dim, d)
        self.segment = nn.Embedding(2, d)                        # 0 spec, 1 Handbook chunk
        self.blocks = [XAttn(d, d, cfg.heads) for _ in range(2)]
        self.align = nn.Linear(d, cfg.text_dim)

    def __call__(self, cells, hidden, segment, mask):
        kv = self.proj(hidden) + self.segment(segment)
        for b in self.blocks:
            cells = b(cells, kv, mask)
        return cells

    def pooled(self, cells_top):
        return self.align(cells_top.mean(axis=1))


class CodecHolo(nn.Module):
    def __init__(self, cfg: PrimeCoreConfig) -> None:
        super().__init__()
        d = cfg.d
        self.cfg = cfg
        self.port = nn.Linear(2, d)
        self.port_pos = mx.random.normal((cfg.ports, d)) * 0.02
        self.panel = nn.Linear(cfg.panel_res ** 2, d)
        self.panel_pos = mx.random.normal((cfg.panels, d)) * 0.02
        self.listen = nn.Linear(cfg.smi + 1, d)
        self.medium = nn.Linear(cfg.medium, d)
        self.mode = nn.Embedding(len(MODES), d)
        self.inp = XAttn(d, d, cfg.heads)
        self.q = mx.random.normal((cfg.ports + cfg.panels + 1, d)) * 0.02
        self.read = XAttn(d, d, cfg.heads)
        self.port_head = nn.Linear(d, 2)
        self.panel_head = nn.Linear(d, cfg.panel_res ** 2)
        self.smi_head = nn.Linear(d, cfg.smi)

    def tokens(self, drive: dict):
        ports = self.port(drive["ports"]) + self.port_pos
        panels = self.panel(drive["panels"].reshape(*drive["panels"].shape[:2], -1)) + self.panel_pos
        rest = mx.stack([self.listen(drive["listen"]), self.medium(drive["medium"]), self.mode(drive["mode"])], axis=1)
        return mx.concatenate([ports, panels, rest], axis=1)

    def __call__(self, cells, drive):
        return self.inp(cells, self.tokens(drive))

    def decode(self, cells_top):
        cfg = self.cfg
        B = cells_top.shape[0]
        q = self.read(mx.broadcast_to(self.q, (B, *self.q.shape)), cells_top)
        a = self.port_head(q[:, :cfg.ports])
        mag = mx.sqrt((a * a).sum(-1, keepdims=True) + 1e-12)
        a = a * (mx.tanh(mag) / mag)                              # |a| <= 1 (rail-normalised)
        panels = mx.sigmoid(self.panel_head(q[:, cfg.ports:cfg.ports + cfg.panels])).reshape(B, cfg.panels, cfg.panel_res, cfg.panel_res)
        smi = self.smi_head(q[:, -1])
        return {"ports": a, "panels": panels, "smi": smi}


SURROGATE_SCALARS = ("glass_stress_mpa", "holding_margin", "volumetric_iou", "compliance")


class PrimePhysics(nn.Module):
    """(geometry code, drive, medium) -> |p| 16^3, glass stress MPa, holding margin, volumetric IoU, compliance."""

    def __init__(self, cfg: PrimeCoreConfig) -> None:
        super().__init__()
        self.cfg = cfg
        w = cfg.surrogate_width
        nin = cfg.d + 2 * cfg.ports + cfg.panels * 64 + cfg.medium
        self.geo = nn.Linear(cfg.d, cfg.d)
        self.mlp = nn.Sequential(nn.Linear(nin, w), nn.GELU(), nn.Linear(w, w), nn.GELU(), nn.Linear(w, w), nn.GELU())
        self.p_coef = nn.Linear(w, cfg.surrogate_modes)
        self.p_basis = mx.random.normal((cfg.surrogate_modes, cfg.surrogate_res ** 3)) * (1.0 / math.sqrt(cfg.surrogate_modes))
        self.p_bias = mx.zeros((cfg.surrogate_res ** 3,))
        self.s_head = nn.Linear(w, len(SURROGATE_SCALARS))

    @staticmethod
    def drive_vector(drive: dict, cfg: PrimeCoreConfig):
        B = drive["ports"].shape[0]
        k = cfg.panel_res // 8
        pan = drive["panels"].reshape(B, cfg.panels, 8, k, 8, k).mean(axis=(3, 5)).reshape(B, -1)
        return mx.concatenate([drive["ports"].reshape(B, -1), pan, drive["medium"]], axis=-1)

    def __call__(self, geo_code, drive_vec):
        x = self.mlp(mx.concatenate([self.geo(geo_code), drive_vec], axis=-1))
        R = self.cfg.surrogate_res
        p = nn.softplus(self.p_coef(x) @ self.p_basis + self.p_bias).reshape(-1, R, R, R)
        s = self.s_head(x)
        return {"p_abs": p, "glass_stress_mpa": nn.softplus(s[:, 0]), "holding_margin": s[:, 1],
                "volumetric_iou": mx.sigmoid(s[:, 2]), "compliance": nn.softplus(s[:, 3])}


# ----------------------------------------------------------------------------------------------------------
# Prime-Core
# ----------------------------------------------------------------------------------------------------------
class PrimeCore(nn.Module):
    def __init__(self, cfg: PrimeCoreConfig | None = None) -> None:
        super().__init__()
        cfg = cfg or PrimeCoreConfig()
        self.cfg = cfg
        G, d = cfg.grid, cfg.d
        self.pos = mx.random.normal((G ** 3, d)) * 0.02
        self.core = ContractiveCore(cfg)
        self.c3d = Codec3D(cfg)
        self.text = CodecText(cfg)
        self.holo = CodecHolo(cfg)
        self.physics = PrimePhysics(cfg)
        self.ln_out = nn.LayerNorm(d)

    def drive(self, batch: dict, state: dict | None = None):
        """All present modalities -> the core's input drive u (B, G, G, G, d)."""
        cfg = self.cfg
        G, d = cfg.grid, cfg.d
        B = next(v for v in batch.values() if isinstance(v, mx.array)).shape[0] if "B" not in batch else batch["B"]
        cells = mx.broadcast_to(self.pos, (B, G ** 3, d))
        if "sdf_mm" in batch:
            cells = cells + self.c3d.encode_field(batch["sdf_mm"], batch["mat"]).reshape(B, G ** 3, d)
        if "ast" in batch:
            cells = self.c3d.encode_ast(cells, batch["ast"])
        if "text_hidden" in batch:
            cells = self.text(cells, batch["text_hidden"], batch["text_segment"], batch["text_mask"])
        if "drive" in batch:
            cells = self.holo(cells, batch["drive"])
        if state is not None and "m_re" in state:
            cells = cells + self.core.ssm_drive(state["m_re"], state["m_im"])[:, None, :]
        return cells.reshape(B, G, G, G, d)

    def __call__(self, batch: dict, state: dict | None = None, ticks: int | None = None, decode: tuple = ("3d", "ast", "holo", "physics")):
        cfg = self.cfg
        u = self.drive(batch, state)
        B = u.shape[0]
        eff = self.core.effective()
        h, move = self.core.settle(u, None if state is None else state.get("h"), ticks, eff)
        top = h[-1]
        cells_top = self.ln_out(top.reshape(B, cfg.grid ** 3, cfg.d))
        rate = certificate_rate(cfg)
        bound = move / (1.0 - rate)
        out: dict[str, Any] = {"movement": move, "error_bound": bound, "abstain": bound > cfg.abstain_tol}
        if "3d" in decode:
            sdf, mat, feat = self.c3d.decode_field(top)
            out.update(sdf_mm=sdf, mat_logits=mat, feat32=feat)
        if "ast" in decode:
            out["ast_logits"] = self.c3d.decode_ast(cells_top)
        if "holo" in decode:
            out["holo"] = self.holo.decode(cells_top)
        if "text" in decode:
            out["text_pooled"] = self.text.pooled(cells_top)
        if "physics" in decode and "drive" in batch:
            out["physics"] = self.physics(cells_top.mean(axis=1), PrimePhysics.drive_vector(batch["drive"], cfg))
        m_re = mx.zeros((B, cfg.ssm)) if state is None or "m_re" not in state else state["m_re"]
        m_im = mx.zeros((B, cfg.ssm)) if state is None or "m_im" not in state else state["m_im"]
        m_re, m_im = self.core.ssm_step(m_re, m_im, top)
        out["state"] = {"h": h, "m_re": m_re, "m_im": m_im}
        return out

    def geometry_code(self, sdf_mm, mat):
        """Fast geometry code for the surrogate screen (no settle): pooled Codec_3D encoding."""
        return self.c3d.encode_field(sdf_mm, mat).mean(axis=(1, 2, 3))


# ----------------------------------------------------------------------------------------------------------
# certificate (cadence-net 0.11.0) and BNC_TUBE_GATE
# ----------------------------------------------------------------------------------------------------------
def _cadence():
    ie.cadence_pin(strict=True)                              # cadence-net 0.11.0 MIT only (INS-41)
    import cadence as cd
    return cd


def neuron_model(cfg: PrimeCoreConfig):
    cd = _cadence()
    return cd.NeuronModel(dt=float(cfg.dt), slope=4.0, gain=1.0)   # Cadence's logistic neuron: L = 1.0025 >= tanh' = 1; gain 1: brain weights = K


def certificate_rate(cfg: PrimeCoreConfig) -> float:
    """Worst-case rate the budget guarantees (used for the per-sample error bound)."""
    L = 1.0024787521766663                                   # cd.lipschitz_constant(NeuronModel(slope=4)) ; checked in certify()
    return 1.0 - cfg.dt * (1.0 - L * cfg.row_mass_budget)


def column_brain(core: ContractiveCore):
    """A Cadence brain of one interior cell column (all layers) with its 26 neighbours' stencil links, on the
    current effective weights. Every incoming synapse of the centre column is present, so its row mass is the row
    mass of the infinite grid; neighbour rows are subsets."""
    cd = _cadence()
    cfg = core.cfg
    d, L = cfg.d, cfg.layers
    eff = core.effective()
    W = [np.array(w, dtype=np.float64) for w in eff["W"]]
    M = [np.array(m, dtype=np.float64) for m in eff["M"]]
    S = np.array(eff["S"], dtype=np.float64)

    def uid(cell, l, c):
        return (cell * L + l) * d + c

    pre, post, w = [], [], []
    ii, jj = np.meshgrid(np.arange(d), np.arange(d), indexing="ij")
    off = ii != jj
    for l in range(L):
        pre.append(uid(13, l, jj[off])); post.append(uid(13, l, ii[off])); w.append(W[l][ii[off], jj[off]])
    for l in range(L - 1):                                    # M_l: layer l -> l+1 (rows of l+1), transpose back
        pre.append(uid(13, l, jj.ravel())); post.append(uid(13, l + 1, ii.ravel())); w.append(M[l].ravel())
        pre.append(uid(13, l + 1, ii.ravel())); post.append(uid(13, l, jj.ravel())); w.append(M[l].ravel())
    c = np.arange(d)
    for cell in range(27):
        if cell == 13:
            continue
        off3 = np.array([cell // 9, (cell // 3) % 3, cell % 3]) - 1
        k = int(np.abs(off3).sum()) - 1                       # 0 face, 1 edge, 2 corner
        for l in range(L):
            pre.append(uid(cell, l, c)); post.append(uid(13, l, c)); w.append(S[l, k])
            pre.append(uid(13, l, c)); post.append(uid(cell, l, c)); w.append(S[l, k])
    pre, post, w = np.concatenate(pre), np.concatenate(post), np.concatenate(w)
    order = np.lexsort((pre, post))                           # Cadence's synapse order
    n = 27 * L * d
    conn = cd.Connectome(n, pre, post, np.ones(len(pre)), np.ones(len(pre)), label="prime_core_column")
    assert np.array_equal(conn.pre, pre[order]) and np.array_equal(conn.post, post[order])
    brain = cd.Brain(conn, neuron_model(cfg), efficacy=w[order])
    analytic = max(float(np.abs(W[l]).sum(1).max() + (np.abs(M[l - 1]).sum(1).max() if l else 0.0)
                         + (np.abs(M[l]).sum(0).max() if l < L - 1 else 0.0)
                         + float((np.array(STENCIL_TAPS)[:, None] * np.abs(S[l])).sum(0).max())) for l in range(L))
    return brain, analytic


def spectral_radius(core: ContractiveCore, iters: int = 60, seed: int = 0) -> float:
    """Power iteration of the symmetric K on the full G^3 grid (MLX)."""
    cfg = core.cfg
    eff = core.effective()
    key = mx.random.key(seed)
    h = [mx.random.normal((1, cfg.grid, cfg.grid, cfg.grid, cfg.d), key=mx.random.split(key, cfg.layers)[l]) for l in range(cfg.layers)]
    lam = 0.0
    for _ in range(iters):
        nrm = mx.sqrt(sum((x * x).sum() for x in h))
        h = [x / nrm for x in h]
        k = core.linear(h, eff)
        lam = float(mx.sqrt(sum((x * x).sum() for x in k)))
        h = k
    return lam


def certify(model: PrimeCore) -> dict[str, Any]:
    cd = _cadence()
    t0 = time.perf_counter()
    brain, analytic = column_brain(model.core)
    cert = cd.certificate(brain)
    eps = cd.ep_structure(brain)
    rho = spectral_radius(model.core)
    return {"library": ie.cadence_pin(), "brain": "interior cell column + 26 stencil neighbours: %d units, %d synapses" % (brain.connectome.n, len(brain.connectome.pre)),
            "row_mass": cert.row_mass, "row_mass_bound": analytic, "row_mass_budget": model.cfg.row_mass_budget,
            "lipschitz": cert.lipschitz, "L_rho": cert.lipschitz * cert.row_mass, "dt": cert.dt, "rate": cert.rate,
            "certified": bool(cert.certified), "spectral_radius_K": rho, "ep_compatible": bool(eps.compatible),
            "ep": eps.to_dict(), "ssm_max_modulus": model.core.ssm_modulus(), "issue_92_row_mass": ISSUE_92_ROW_MASS,
            "seconds": time.perf_counter() - t0}


def bnc_tube_gate(model: PrimeCore, batch: dict, ticks: int = 48, seed: int = 1, det_tol: float = 1e-4,
                  min_sep_ratio: float = 100.0, min_spread: float = 0.05, min_rank: float = 2.0) -> dict[str, Any]:
    """BNC_TUBE_GATE (INS-39 law 3), before epoch 1.
    Determinism: the same input settles to the same state from a zero start, a random start and a repeat (sup norm).
    Separation: distinct inputs keep distinct settled states: smallest pairwise distance >= min_sep_ratio x the
    determinism spread, >= min_spread x the mean pairwise distance (no mono-attractor), and participation-ratio rank
    of the centred states >= min_rank."""
    t0 = time.perf_counter()
    cfg = model.cfg
    u = model.drive(batch)
    eff = model.core.effective()
    mx.eval(u, eff)
    hz, mz = model.core.settle(u, None, ticks, eff, eval_each=True)
    hz2, _ = model.core.settle(u, None, ticks, eff, eval_each=True)
    key = mx.random.key(seed)
    h0 = [mx.random.uniform(-1, 1, u.shape, key=k) for k in mx.random.split(key, cfg.layers)]
    hr, mr = model.core.settle(u, h0, ticks, eff, eval_each=True)
    flat = lambda h: mx.concatenate([x.reshape(x.shape[0], -1) for x in h], axis=1)
    A, A2, R = flat(hz), flat(hz2), flat(hr)
    mx.eval(A, A2, R, mz, mr)
    A, A2, R = np.array(A, np.float64), np.array(A2, np.float64), np.array(R, np.float64)
    spread = float(np.abs(A - R).max())
    repeat_exact = bool(np.array_equal(A, A2))
    D = np.sqrt(((A[:, None] - A[None]) ** 2).sum(-1))
    iu = np.triu_indices(len(A), 1)
    dmin, dmean = float(D[iu].min()), float(D[iu].mean())
    Xc = A - A.mean(0)
    sv = np.linalg.svd(Xc, compute_uv=False)
    pr = float(sv.sum() ** 2 / max((sv ** 2).sum(), 1e-30))
    rate = certificate_rate(cfg)
    det_ok = spread < det_tol and repeat_exact
    sep_ok = dmin >= min_sep_ratio * max(spread, 1e-12) and dmin >= min_spread * dmean and pr >= min_rank
    return {"pass": bool(det_ok and sep_ok), "determinism": {"pass": bool(det_ok), "zero_vs_random_start_sup": spread, "repeat_bitwise": repeat_exact,
            "tol": det_tol, "apriori_bound_exact_arith": float(2.0 * rate ** ticks / (1 - rate)), "note": "measured spread above the exact-arithmetic bound is the fp32 rounding floor"},
            "separation": {"pass": bool(sep_ok), "inputs": int(len(A)), "min_pairwise": dmin, "mean_pairwise": dmean, "min_over_spread": dmin / max(spread, 1e-30),
                           "min_over_mean": dmin / dmean, "participation_rank": pr},
            "ticks": ticks, "last_tick_movement_max": float(np.array(mz).max()), "seconds": time.perf_counter() - t0}


# ----------------------------------------------------------------------------------------------------------
# text encoder (frozen, local), batches from procedural worlds
# ----------------------------------------------------------------------------------------------------------
class TextEncoder:
    """Frozen local LM through mlx_lm; returns last hidden states (float32). Offline: the HF cache only."""

    def __init__(self, name: str) -> None:
        import os
        os.environ.setdefault("HF_HUB_OFFLINE", "1")
        from mlx_lm import load
        self.name = name
        self.model, self.tok = load(name)
        self.model.freeze()
        self.cache: dict[str, Any] = {}

    def encode(self, text: str):
        k = hashlib.sha256(text.encode()).hexdigest()
        if k not in self.cache:
            ids = mx.array([self.tok.encode(text)])
            h = self.model.model(ids)[0].astype(mx.float32)
            mx.eval(h)
            self.cache[k] = h
        return self.cache[k]

    def batch(self, specs: list[str], chunks: list[list[str]] | None = None, max_len: int = 96):
        rows = []
        for i, s in enumerate(specs):
            parts = [(self.encode(s), 0)] + [(self.encode(c), 1) for c in (chunks[i] if chunks else [])]
            h = mx.concatenate([p for p, _ in parts], axis=0)[:max_len]
            seg = mx.concatenate([mx.full((p.shape[0],), g, dtype=mx.int32) for p, g in parts])[:max_len]
            rows.append((h, seg))
        T = max(h.shape[0] for h, _ in rows)
        H = mx.stack([mx.pad(h, [(0, T - h.shape[0]), (0, 0)]) for h, _ in rows])
        S = mx.stack([mx.pad(s, [(0, T - s.shape[0])]) for _, s in rows])
        Mk = mx.stack([mx.arange(T) < h.shape[0] for h, _ in rows])
        return {"text_hidden": H, "text_segment": S, "text_mask": Mk}


def mat_class(palette_byte: int) -> int:
    return int(palette_byte) if palette_byte <= 118 else 119 + int(palette_byte) - 200


def world_sample(family: str, seed: int, res: int = 32, extent_m: float = 12e-3) -> dict[str, np.ndarray]:
    """A procedural_worlds program -> 32^3 SDF (mm) + material class grid + AST bytes."""
    from holo import procedural_worlds as pw
    prog = pw.generate(family, seed)
    f, ast = pw.compile_program(prog)
    pitch = extent_m / res
    d, m = f(pw.grid_points(res, pitch, np.full(3, -extent_m / 2 + pitch / 2)))
    pal = np.array([mat_class(b) for b in ast["palette"]] + [0])
    mat = np.where(d < 0, pal[np.clip(m, 0, len(pal) - 2)], 0)
    tok = np.full(AST_LEN, AST_PAD, np.int32)
    tok[:len(prog)] = np.frombuffer(prog, np.uint8)
    return {"sdf_mm": (d * 1e3).reshape(res, res, res).astype(np.float32), "mat": mat.reshape(res, res, res).astype(np.int32), "ast": tok, "nbytes": len(prog), "family": family}


SPEC_PROMPTS = {
    "sphere_cluster": "cluster of polystyrene beads held in a buoyancy-matched liquid, glass stress below 4 MPa",
    "box_csg": "boolean box part with a drilled bore, six-panel optical cure lock",
    "torus_ring": "buoyancy-matched silica ring, 6-panel optical lock, glass stress < 4 MPa",
    "peg_array": "array of pegs on a plate assembled by the phased 36-port acoustic mold",
    "spur_gear": "small spur gear in PCL, acoustic mold then single-shot optical cure",
    "mirror_csg": "mirror-symmetric bracket, LISTEN calibration at +0.3 K before printing",
    "cone_prism": "cone on a prism, degassed liquid fill, holding margin above one",
    "helix_thread": "helical thread, chiral part, achiral core must not bias handedness",
    "compliant_flexure": "compliant flexure hinge with target stiffness",
    "acoustic_phase_shim": "U0 self phase insert shim that focuses ultrasound on axis",
    "dovetail_interlock": "dovetail interlock pair with clearance 0.1 mm",
    "icosahedral_sym": "icosahedral shell matching the 12 port chamber family",
}
HANDBOOK_CHUNK = "S-VOL1: fluid density match about 100-130 kg/m3 keeps DURAN glass stress near 2-5 MPa, below the 10 MPa limit; degas before fill."


def synthetic_drive(B: int, cfg: PrimeCoreConfig, rng: np.random.Generator) -> dict:
    ph = rng.uniform(0, 2 * np.pi, (B, cfg.ports))
    amp = rng.uniform(0.2, 1.0, (B, cfg.ports))
    med = np.stack([rng.uniform(*SVOL1["density_match_kg_m3"], B) / 100.0, rng.uniform(0.95, 1.05, B), np.ones(B), rng.choice([0.0, 0.3], B)], axis=1)
    return {"ports": mx.array(np.stack([amp * np.cos(ph), amp * np.sin(ph)], -1).astype(np.float32)),
            "panels": mx.array((rng.random((B, cfg.panels, cfg.panel_res, cfg.panel_res)) < 0.3).astype(np.float32)),
            "listen": mx.array(rng.normal(0, 1, (B, cfg.smi + 1)).astype(np.float32)),
            "medium": mx.array(med.astype(np.float32)),
            "mode": mx.array(rng.integers(0, len(MODES), B).astype(np.int32))}


def make_batch(B: int, cfg: PrimeCoreConfig, seed: int = 0, text: TextEncoder | None = None, families: tuple | None = None) -> dict:
    from holo import procedural_worlds as pw
    fams = families or pw.FAMILIES
    rng = np.random.default_rng(seed)
    ws = [world_sample(fams[i % len(fams)], seed * 1000 + i, cfg.sdf_res) for i in range(B)]
    batch: dict[str, Any] = {"sdf_mm": mx.array(np.stack([w["sdf_mm"] for w in ws])), "mat": mx.array(np.stack([w["mat"] for w in ws])),
                             "ast": mx.array(np.stack([w["ast"] for w in ws])), "drive": synthetic_drive(B, cfg, rng)}
    if text is not None:
        batch.update(text.batch([SPEC_PROMPTS.get(w["family"], w["family"].replace("_", " ")) for w in ws], [[HANDBOOK_CHUNK]] * B))
    batch["_families"] = [w["family"] for w in ws]
    batch["_ast_bytes"] = [w["nbytes"] for w in ws]
    return batch


def placeholder_physics_targets(B: int, cfg: PrimeCoreConfig, rng: np.random.Generator) -> dict:
    """RANDOM placeholders with the surrogate's output shapes (shape/speed check only; real targets: #104 ledger)."""
    R = cfg.surrogate_res
    return {"p_abs": mx.array(rng.random((B, R, R, R)).astype(np.float32)), "scalars": mx.array(rng.random((B, 4)).astype(np.float32))}


def model_inputs(batch: dict) -> dict:
    return {k: v for k, v in batch.items() if not k.startswith("_")}


# ----------------------------------------------------------------------------------------------------------
# loss, parameters, checkpoint
# ----------------------------------------------------------------------------------------------------------
def dry_loss(model: PrimeCore, batch: dict, targets: dict, ticks: int):
    out = model(batch, ticks=ticks, decode=("3d", "ast", "holo", "physics", "text") if "text_hidden" in batch else ("3d", "ast", "holo", "physics"))
    l3d = mx.abs(out["sdf_mm"] - mx.clip(batch["sdf_mm"], -model.cfg.sdf_clip_mm, model.cfg.sdf_clip_mm)).mean()
    lmat = nn.losses.cross_entropy(out["mat_logits"], batch["mat"]).mean()
    last = nn.losses.cross_entropy(out["ast_logits"], batch["ast"]).mean()
    lholo = ((out["holo"]["ports"] - batch["drive"]["ports"]) ** 2).mean() + nn.losses.binary_cross_entropy(out["holo"]["panels"], batch["drive"]["panels"], with_logits=False).mean()
    ph = out["physics"]
    s = mx.stack([ph[k] for k in SURROGATE_SCALARS], axis=1)
    lphys = ((ph["p_abs"] - targets["p_abs"]) ** 2).mean() + ((s - targets["scalars"]) ** 2).mean()
    loss = l3d + lmat + last + lholo + lphys
    if "text_pooled" in out:
        t = batch["text_hidden"].mean(axis=1)
        a = out["text_pooled"]
        cos = (a * t).sum(-1) / (mx.sqrt((a * a).sum(-1) * (t * t).sum(-1)) + 1e-6)
        loss = loss + (1 - cos).mean()
    return loss


def param_count(model: nn.Module) -> int:
    return int(sum(v.size for _, v in tree_flatten(model.trainable_parameters())))


def param_breakdown(model: PrimeCore) -> dict[str, int]:
    return {k: param_count(getattr(model, k)) for k in ("core", "c3d", "text", "holo", "physics")} | {"pos+ln": int(model.pos.size + 2 * model.cfg.d)}


def save_checkpoint(model: PrimeCore, path: str | Path, extra: dict | None = None) -> str:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    flat = dict(tree_flatten(model.parameters()))
    meta = {"format": "prime_core/1", "config": model.cfg.to_json(), "cadence_pin": json.dumps(ie.cadence_pin()), "prime_edge": json.dumps(PRIME_EDGE)}
    meta.update({k: json.dumps(v) for k, v in (extra or {}).items()})
    mx.save_safetensors(str(path), flat, metadata=meta)
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_checkpoint(path: str | Path) -> tuple[PrimeCore, dict]:
    arrays, meta = mx.load(str(path), return_metadata=True)
    cfg = PrimeCoreConfig.from_json(meta["config"])
    model = PrimeCore(cfg)
    model.load_weights(list(arrays.items()), strict=True)
    mx.eval(model.parameters())
    return model, meta


# ----------------------------------------------------------------------------------------------------------
# < 60 s dry run (no training)
# ----------------------------------------------------------------------------------------------------------
def _median_ms(fn, reps: int) -> float:
    ts = []
    for _ in range(reps):
        t = time.perf_counter()
        fn()
        ts.append((time.perf_counter() - t) * 1e3)
    return float(np.median(ts))


def dry_run(use_text: bool = True, batch_size: int = 4, ckpt_dir: str | Path | None = None, log: Any = print) -> dict[str, Any]:
    import tempfile
    import mlx.optimizers as optim

    t_start = time.perf_counter()
    pin = ie.cadence_pin(strict=True)
    mx.random.seed(105)
    mx.reset_peak_memory()
    cfg = PrimeCoreConfig()
    model = PrimeCore(cfg)
    mx.eval(model.parameters())
    rec: dict[str, Any] = {"task": "#105", "insight": "INS-44 W8-2", "device": str(mx.default_device()), "mlx": mx.__version__, "cadence_pin": pin,
                           "prime_edge": PRIME_EDGE, "config": dataclasses.asdict(cfg)}
    rec["params"] = {"total": param_count(model), "by_block": param_breakdown(model), "frozen_lm_excluded": cfg.text_model}
    log("params %d %s" % (rec["params"]["total"], rec["params"]["by_block"]))

    peaks: dict[str, float] = {}
    rec["certificate"] = certify(model)
    peaks["certificate"] = mx.get_peak_memory() / 1e9
    log("certificate row_mass %.4f (bound %.4f, #92: %d) L*rho %.4f rate %.4f certified %s rho(K) %.4f ep %s" % (
        rec["certificate"]["row_mass"], rec["certificate"]["row_mass_bound"], ISSUE_92_ROW_MASS, rec["certificate"]["L_rho"],
        rec["certificate"]["rate"], rec["certificate"]["certified"], rec["certificate"]["spectral_radius_K"], rec["certificate"]["ep_compatible"]))

    text = None
    rec["text"] = {"used": False}
    if use_text:
        try:
            t = time.perf_counter()
            text = TextEncoder(cfg.text_model)
            rec["text"] = {"used": True, "model": cfg.text_model, "load_s": time.perf_counter() - t}
        except Exception as e:                                # noqa: BLE001  (no cached LM: the dry run continues without text)
            rec["text"] = {"used": False, "error": repr(e)[:200]}
    batch = make_batch(batch_size, cfg, seed=105, text=text)
    rec["batch"] = {"B": batch_size, "families": batch["_families"], "ast_bytes": batch["_ast_bytes"], "max_ast_bytes": max(batch["_ast_bytes"])}
    inp = model_inputs(batch)

    gate_batch = model_inputs(make_batch(8, cfg, seed=7, text=text))
    rec["bnc_tube_gate"] = bnc_tube_gate(model, gate_batch)
    peaks["bnc_tube_gate"] = mx.get_peak_memory() / 1e9
    g = rec["bnc_tube_gate"]
    log("BNC_TUBE_GATE %s: spread %.2e repeat %s | min pair %.3f mean %.3f ratio %.1e rank %.2f" % (
        g["pass"], g["determinism"]["zero_vs_random_start_sup"], g["determinism"]["repeat_bitwise"], g["separation"]["min_pairwise"],
        g["separation"]["mean_pairwise"], g["separation"]["min_over_spread"], g["separation"]["participation_rank"]))

    # forward/backward speed, 1 and 8 ticks
    rng = np.random.default_rng(105)
    targets = placeholder_physics_targets(batch_size, cfg, rng)
    opt = optim.AdamW(learning_rate=1e-4)
    vg = nn.value_and_grad(model, lambda m, b, t, k: dry_loss(m, b, t, k))
    speed = {}
    for ticks in (1, 8):
        def step():
            loss, grads = vg(model, inp, targets, ticks)
            opt.update(model, grads)
            mx.eval(loss, model.parameters(), opt.state)
            return loss
        l0 = float(step())                                    # warm-up (graph build)
        ms = _median_ms(step, 3)
        def fwd():
            mx.eval(model(inp, ticks=ticks)["sdf_mm"])
        peaks["train_ticks_%d" % ticks] = mx.get_peak_memory() / 1e9
        speed["ticks_%d" % ticks] = {"train_step_ms": ms, "forward_ms": _median_ms(fwd, 3), "loss_first": l0}
        log("ticks %d: fwd+bwd+AdamW %.1f ms/batch(B=%d), fwd %.1f ms, loss %.3f" % (ticks, ms, batch_size, speed["ticks_%d" % ticks]["forward_ms"], l0))
    rec["speed"] = speed
    rec["certificate_after_steps"] = {"row_mass": column_brain(model.core)[1], "budget": cfg.row_mass_budget}

    # surrogate < 1 ms
    geo = model.geometry_code(inp["sdf_mm"], inp["mat"])
    sur = {}
    for SB in (256, 1024):
        reps = SB // batch_size
        gB = mx.repeat(geo, reps, axis=0)
        dB = mx.repeat(PrimePhysics.drive_vector(inp["drive"], cfg), reps, axis=0)
        f = mx.compile(lambda a, b: model.physics(a, b))
        xs = [(gB + 1e-3 * i, dB) for i in range(100)]          # 100 distinct batches, screened back to back
        mx.eval(gB, dB, xs)
        for _ in range(5):
            mx.eval(f(gB, dB))
        sync = _median_ms(lambda: mx.eval(f(gB, dB)), 50)       # one call + host sync (includes the ~0.3 ms round trip)
        stream = []
        for _ in range(3):
            t = time.perf_counter()
            mx.eval([f(a, b) for a, b in xs])
            stream.append((time.perf_counter() - t) * 1e3 / len(xs))
        ms = float(np.median(stream))
        sur["batch_%d" % SB] = {"ms": ms, "mode": "streamed: 100 batches per host sync", "sync_latency_ms": sync, "candidates_per_s": SB / (ms * 1e-3)}
        log("surrogate batch %d: %.3f ms/batch streamed (%.0f candidates/s), %.3f ms single synced call" % (SB, ms, SB / (ms * 1e-3), sync))
    sur["outputs"] = {"p_abs": "16^3", "scalars": list(SURROGATE_SCALARS)}
    rec["surrogate"] = sur

    # sleep / sprout: function-preserving, certificate kept
    before = mx.array(model(inp, ticks=4, decode=("3d",))["sdf_mm"])
    sl = SleepConfig()
    decision = sl.decide(surprise=0.32, write_strain=0.28, sleeps_with_strain=1)
    a, b = model.core.sprout_pair(2, sl, seed=57)
    mx.eval(model.parameters())
    after = model(inp, ticks=4, decode=("3d",))["sdf_mm"]
    rec["sleep"] = {"decision_fatigue_after_sleep": decision, "decision_mastery": sl.decide(0.04, 0.0, 0), "sprouted_layers": [a, b], "ranks": list(cfg.sprout_ranks),
                    "max_output_change": float(mx.abs(after - before).max()), "row_mass_after": column_brain(model.core)[1],
                    "params_after": param_count(model)}
    log("sleep: %s -> sprout layers %s ranks %s, output change %.2e" % (decision, [a, b], cfg.sprout_ranks, rec["sleep"]["max_output_change"]))

    # safetensors save / reload
    tmp = Path(ckpt_dir) if ckpt_dir else Path(tempfile.mkdtemp(prefix="prime_core_"))
    path = tmp / "prime_core_dryrun.safetensors"
    t = time.perf_counter()
    sha = save_checkpoint(model, path, {"task": "#105 dry run, untrained"})
    m2, meta = load_checkpoint(path)
    o1 = model(inp, ticks=4, decode=("3d", "physics"))
    o2 = m2(inp, ticks=4, decode=("3d", "physics"))
    diff = max(float(mx.abs(o1["sdf_mm"] - o2["sdf_mm"]).max()), float(mx.abs(o1["physics"]["p_abs"] - o2["physics"]["p_abs"]).max()))
    rec["checkpoint"] = {"path": str(path), "bytes": path.stat().st_size, "sha256": sha, "reload_max_abs_diff": diff, "params_reloaded": param_count(m2),
                         "sprout_ranks_reloaded": list(m2.cfg.sprout_ranks), "seconds": time.perf_counter() - t}
    log("checkpoint %.1f MB, reload diff %.2e" % (path.stat().st_size / 1e6, diff))

    rec["peak_metal_gb"] = mx.get_peak_memory() / 1e9
    rec["peak_metal_gb_by_stage"] = peaks
    log("peaks by stage (GB, cumulative max) %s" % {k: round(v, 2) for k, v in peaks.items()})
    rec["wall_s"] = time.perf_counter() - t_start
    ok = {"params_15M_30M": 15e6 <= rec["params"]["total"] <= 30e6, "certified": rec["certificate"]["certified"],
          "row_mass_lt_1": rec["certificate"]["row_mass"] < 1.0, "ep_compatible": rec["certificate"]["ep_compatible"],
          "cadence_row_mass_le_bound": rec["certificate"]["row_mass"] <= rec["certificate"]["row_mass_bound"] + 1e-9,
          "spectral_radius_lt_1": rec["certificate"]["spectral_radius_K"] < 1.0, "ssm_modulus_lt_1": rec["certificate"]["ssm_max_modulus"] < 1.0,
          "budget_holds_after_steps": rec["certificate_after_steps"]["row_mass"] <= cfg.row_mass_budget + 1e-6,
          "bnc_tube_gate": rec["bnc_tube_gate"]["pass"], "surrogate_lt_1ms": rec["surrogate"]["batch_256"]["ms"] < 1.0,
          "sprout_preserves": rec["sleep"]["max_output_change"] == 0.0, "reload_exact": diff == 0.0,
          "peak_lt_6GB": rec["peak_metal_gb"] < 6.0, "wall_lt_60s": rec["wall_s"] < 60.0}
    rec["checks"] = ok
    rec["pass"] = all(ok.values())
    rec["registers"] = "DERIVED architecture + certificate on real init weights; untrained; surrogate targets random placeholders; S-VOL1 bounds quoted from #98"
    log("peak Metal %.2f GB, wall %.1f s, pass %s" % (rec["peak_metal_gb"], rec["wall_s"], rec["pass"]))
    return rec


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cmd", choices=("dryrun", "params"))
    ap.add_argument("--out", default=None)
    ap.add_argument("--no-text", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "params":
        m = PrimeCore()
        print(json.dumps({"total": param_count(m), "by_block": param_breakdown(m)}, indent=1))
        return 0
    rec = dry_run(use_text=not a.no_text, log=lambda s: print(s, flush=True))
    if a.out:
        Path(a.out).write_text(json.dumps(rec, indent=1, default=str))
    return 0 if rec["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
