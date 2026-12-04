#!/usr/bin/env python3
"""Prime: the 3D bulk fixed-point world model behind the live-M boundary adapter (hub tasks #75, #80, #92; INS-38, INS-41).

    <mlx python> -m holo.inner_eye run [--quick]     # train + score, writes holo/runs/inner_eye_receipt.json
    <mlx python> -m holo.inner_eye score             # score the saved weights again
    <mlx python> -m holo.inner_eye functional        # task #92: functional goal -> Retrieve -> Differentiable Refine -> Prime LISTEN

Naming (operator ruling 2026-11-24, INS-41): the model in this file is Prime. Cadence is the upstream library it is
based on (`cadence-net`, pinned at 0.11.0, MIT; upstream 0.101.0 is GPL-3.0 and must not be installed without operator
approval: cadence_pin() below refuses any other version). "Inner eye" survives in file names and in the keys of receipts
written before the ruling. Prime here is a convolutional cell trained by backpropagation; it holds no copy of an
equilibrium-propagation loop. Its Cadence checks (certificate, EP structure, shuffled-wiring control) are in
holo/inner_eye_surgeon.py.

Bulk: a 12 x 12 x 12 occupancy grid at 1 mm (the voxels of holo/procedural_worlds.py; their centres are points of
the cached r = 120 mm operator, so no field is interpolated). One weight-tied 3D convolutional cell is iterated to
a fixed point; whatever is known is clamped and the rest settles:

    LISTEN    the boundary adapter's 64 numbers are clamped       -> occupancy
    DENOISE   40-70 % of the voxels are clamped (5 % of them wrong) -> the rest
    RENDER    an 11-number shape goal is clamped                  -> occupancy that has those properties

Boundary (chamber-specific, rebuilt per calibration, never inside the network): the sensing operator S of the live
chamber (312 echo channels + 24 SMI rows, first-Born Rayleigh voxels on the true field) is reduced to its 64
best-seen voxel-space modes, z = A x with A (64 x 672) int8 = 43,264 bytes. The network only ever sees voxel-space
images made from z and from the adapter's own mode shapes V (what the chamber can see), so the same weights run on
any chamber state. Train chamber states: +0 K and +1 K. Test: +0.3 K, which the weights never saw.

Training: denoising / masked reconstruction by backpropagation through 8 settle steps (NOT equilibrium
propagation; the cell is damped and its contraction is measured, not assumed). Seen procedural families only.

Baselines (spec section 3.4), all scored on held-out families:
    LISTEN   ridge on the full 672 measurements, greedy rank-truncated SVD, box-constrained projected gradient,
             and the adapter's own back-projection
    RENDER   ridge goal -> voxels, rank-k SVD regression, nearest training object by goal, gradient descent on
             the goal error from an empty grid

Registers: SIMULATED. Limits: first-Born sum of Rayleigh voxels (a solid several wavelengths across scatters
multiply; this is the largest gap to a real object); acoustic echoes in air cannot tell solids apart (INS-33), so
only occupancy is inferred, not species; SMI rows are the Rev F geometry (ASSUMED); one wafer; RENDER returns
voxels, not a program (Codec_AST is OPEN). Bench OPEN.
"""
from __future__ import annotations

import datetime
import hashlib
import json
import math
import sys
import time
import warnings
from pathlib import Path
from typing import Any

import numpy as np

REPO = Path(__file__).resolve().parents[1]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from holo import goal_cadence as gc  # noqa: E402
from holo import holo_equation as he  # noqa: E402
from holo import procedural_worlds as pw  # noqa: E402

warnings.filterwarnings("ignore", message=".*encountered in matmul", category=RuntimeWarning)

RUNS = REPO / "holo/runs"
WEIGHTS = RUNS / "inner_eye_weights.npz"
RECEIPT = RUNS / "inner_eye_receipt.json"
N = 12
V = N ** 3
K_ADAPTER = 64
SNR_DB = 30.0
PRIOR_VAR = 0.08                         # variance of a voxel's occupancy over the seen families (about 8 % filled)
TRAIN_CHAMBERS = ("air_plus_0K", "air_plus_1K")
TEST_CHAMBER = "air_plus_0.3K"
SEED = 75
N_GOAL = len(pw.GOAL_NAMES)
FUNCTIONAL_RECEIPT = RUNS / "inner_eye_functional_receipt.json"
CADENCE_PIN = {"distribution": "cadence-net", "version": "0.11.0", "license": "MIT", "forbidden": "0.101.0 (GPL-3.0)"}


def cadence_pin(strict: bool = True) -> dict[str, Any]:
    """The installed Cadence against the pin of INS-41. Raises when another version or licence is installed (strict);
    returns installed False where the library is absent (the NumPy / SciPy interpreter)."""
    import importlib.metadata as md

    try:
        dist = md.distribution(CADENCE_PIN["distribution"])
    except md.PackageNotFoundError:
        return dict(CADENCE_PIN, installed=False, ok=None)
    lic = str(dist.metadata.get("License") or "") + " " + " ".join(c for c in (dist.metadata.get_all("Classifier") or []) if c.startswith("License"))
    ok = dist.version == CADENCE_PIN["version"] and "MIT" in lic and "GPL" not in lic.upper().replace("LGPL", "")
    if strict and not ok:
        raise RuntimeError("cadence-net %s (%s) is installed; Prime is pinned to %s %s (INS-41). Do not upgrade without operator approval."
                           % (dist.version, lic.strip(), CADENCE_PIN["version"], CADENCE_PIN["license"]))
    return dict(CADENCE_PIN, installed=True, installed_version=dist.version, installed_license=lic.strip(), ok=bool(ok))


# ----------------------------------------------------------------------------------------------------------
# boundary: sensing operator of a chamber on the voxel grid, and the 43 kB adapter
# ----------------------------------------------------------------------------------------------------------
def voxel_sensor_operator(ch: dict, norms: tuple[float, float] | None = None) -> dict[str, Any]:
    """S (336, V) complex for one bead-sized Rayleigh scatterer per voxel, on the chamber's TRUE field."""
    pts = pw.grid_points(N)
    idx = gc.site_indices(ch["points"], pts)
    f1, f2, _ = he.contrast_factors("eps_foam_30", ch["sound_speed"])
    vol = 4.0 / 3.0 * math.pi * gc.BEAD_RADIUS_M ** 3
    iu, ju = np.triu_indices(ch["ports"])
    rows = []
    for t in gc.ECHO_TONES:
        k = 2 * math.pi * ch["frequencies"][t] / ch["sound_speed"]
        h = np.asarray(ch["H"][t])[:, idx].astype(np.complex128)
        e = vol * k * k * f1 / (4 * math.pi) * h[iu] * h[ju]
        for a in range(3):
            g = np.asarray(ch["gradH"][a, t])[:, idx].astype(np.complex128)
            e = e - vol * 1.5 * f2 / (4 * math.pi) * g[iu] * g[ju]
        rows.append(e)
    A = np.concatenate(rows)
    W = gc.smi_shadow_matrix(pts)
    na, nw = (float(np.sqrt(np.mean(np.abs(A) ** 2))), float(np.sqrt(np.mean(W ** 2)))) if norms is None else norms
    S = np.concatenate([A / na, W / nw])
    return {"S": S, "Sr": np.concatenate([S.real, S.imag]).astype(np.float64), "norms": (na, nw), "n_echo": A.shape[0]}


def noise_sigma(Sr_nominal: np.ndarray, n_echo: int, n_rows: int, occ_ref: np.ndarray, snr_db: float = SNR_DB) -> np.ndarray:
    """Absolute sensor noise per real input (2 x rows): snr_db below the rms signal the NOMINAL chamber gives for the
    reference objects, separately for echo and SMI rows. The imaginary halves of the (real) SMI rows carry no noise."""
    x = occ_ref @ Sr_nominal.T
    sig = np.zeros(2 * n_rows)
    e = np.r_[np.arange(n_echo), n_rows + np.arange(n_echo)]
    s = np.arange(n_echo, n_rows)
    sig[e] = float(np.sqrt(np.mean(x[:, e] ** 2))) * 10 ** (-snr_db / 20.0)
    sig[s] = float(np.sqrt(np.mean(x[:, s] ** 2))) * 10 ** (-snr_db / 20.0)
    return sig


def boundary_adapter(Sr: np.ndarray, sigma: np.ndarray, k: int = K_ADAPTER, prior_var: float = PRIOR_VAR) -> dict[str, Any]:
    """The live boundary adapter of one chamber state: z = A x (k numbers) estimates the object's coordinates on the
    chamber's k best-seen voxel-space modes V (V x k), with Wiener shrink s_i = sv_i^2 / (sv_i^2 + 1 / prior_var)
    after whitening the noise. A is stored as int8 with one scale per row: k x 672 + 4 k bytes."""
    live = sigma > 0
    Sw = Sr[live] / sigma[live, None]
    U, sv, Vt = np.linalg.svd(Sw, full_matrices=False)
    U, sv, Vt = U[:, :k], sv[:k], Vt[:k]
    shrink = sv ** 2 / (sv ** 2 + 1.0 / prior_var)
    A = np.zeros((k, Sr.shape[0]))
    A[:, live] = (shrink / sv)[:, None] * U.T / sigma[live][None, :]
    sc = np.abs(A).max(axis=1, keepdims=True) / 127.0
    q = np.clip(np.rint(A / sc), -127, 127).astype(np.int8)
    Vk = Vt.T
    return {"A": q.astype(np.float64) * sc, "A_float": A, "q": q, "scale": sc, "bytes": int(q.size + 4 * k), "V": Vk, "shrink": shrink,
            "visibility": (Vk ** 2 * shrink[None, :]).sum(1), "singular_values": sv}


def measure(occ: np.ndarray, Sr: np.ndarray, sigma: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """x (B, 672): what the chamber returns for occupancies (B, V), with the absolute noise."""
    return occ @ Sr.T + rng.normal(size=(len(occ), Sr.shape[0])) * sigma[None, :]


# ----------------------------------------------------------------------------------------------------------
# baselines (NumPy)
# ----------------------------------------------------------------------------------------------------------
def iou(est: np.ndarray, truth: np.ndarray) -> np.ndarray:
    e, t = est > 0.5, truth > 0.5
    return (e & t).sum(1) / np.maximum((e | t).sum(1), 1)


def cosine(est: np.ndarray, truth: np.ndarray) -> np.ndarray:
    return (est * truth).sum(1) / (np.linalg.norm(est, axis=1) * np.linalg.norm(truth, axis=1) + 1e-12)


def best_threshold(soft: np.ndarray, truth: np.ndarray) -> float:
    """Threshold with the best mean IoU: chosen on SEEN-family objects, then frozen for the held-out ones."""
    grid = np.quantile(soft, np.linspace(0.5, 0.995, 40))
    return float(max(grid, key=lambda th: float(iou((soft > th) * 1.0, truth).mean())))


class ListenBaselines:
    """Non-learned LISTEN: everything here gets the full 672 measurements of the live chamber."""

    def __init__(self, Sr: np.ndarray, sigma: np.ndarray, prior_var: float = PRIOR_VAR) -> None:
        live = sigma > 0
        self.Sw = Sr[live] / sigma[live, None]
        self.live, self.sigma = live, sigma
        self.U, self.sv, self.Vt = np.linalg.svd(self.Sw, full_matrices=False)
        self.prior_var = prior_var
        self.L = float(self.sv[0] ** 2)

    def white(self, x: np.ndarray) -> np.ndarray:
        return x[:, self.live] / self.sigma[self.live][None, :]

    def ridge(self, x: np.ndarray) -> np.ndarray:
        c = self.white(x) @ self.U
        return (c * (self.sv / (self.sv ** 2 + 1.0 / self.prior_var))[None, :]) @ self.Vt

    def svd_rank(self, x: np.ndarray, rank: int) -> np.ndarray:
        c = self.white(x) @ self.U[:, :rank]
        return (c / self.sv[None, :rank]) @ self.Vt[:rank]

    def projected_gradient(self, x: np.ndarray, iters: int = 150, l1: float = 0.0) -> np.ndarray:
        """FISTA on ||Sw o - x||^2 / 2 + l1 |o| with 0 <= o <= 1."""
        y = self.white(x)
        o = np.zeros((len(x), self.Sw.shape[1])); w = o.copy(); tk = 1.0
        for _ in range(iters):
            g = (w @ self.Sw.T - y) @ self.Sw
            o_new = np.clip(w - (g + l1) / self.L, 0.0, 1.0)
            t_new = 0.5 * (1 + math.sqrt(1 + 4 * tk * tk))
            w = o_new + (tk - 1) / t_new * (o_new - o)
            o, tk = o_new, t_new
        return o


def isolated_fraction(occ: np.ndarray) -> np.ndarray:
    """Share of filled voxels with at most one filled face neighbour: speckle. Solids from the grammar are near 0."""
    g = (occ.reshape(-1, N, N, N) > 0.5).astype(np.int32)
    p = np.pad(g, ((0, 0), (1, 1), (1, 1), (1, 1)))
    nb = p[:, :-2, 1:-1, 1:-1] + p[:, 2:, 1:-1, 1:-1] + p[:, 1:-1, :-2, 1:-1] + p[:, 1:-1, 2:, 1:-1] + p[:, 1:-1, 1:-1, :-2] + p[:, 1:-1, 1:-1, 2:]
    return ((g == 1) & (nb <= 1)).sum(axis=(1, 2, 3)) / np.maximum(g.sum(axis=(1, 2, 3)), 1)


def goal_error(occ_bin: np.ndarray, goals: np.ndarray) -> np.ndarray:
    """RMS difference between the 11 goal properties of a BINARY object and the goal asked for."""
    g = pw.goal_vector(occ_bin.reshape(-1, N, N, N).astype(np.float64))
    return np.sqrt(((g - goals) ** 2).mean(1))


class RenderBaselines:
    """Non-learned RENDER, fitted on the seen-family training objects."""

    def __init__(self, occ: np.ndarray, goals: np.ndarray, lam: float = 1e-3) -> None:
        self.occ, self.goals = occ, goals
        self.mu_g, self.sd_g = goals.mean(0), goals.std(0) + 1e-6
        G = np.c_[(goals - self.mu_g) / self.sd_g, np.ones(len(goals))]
        self.mean = occ.mean(0)
        self.W = np.linalg.solve(G.T @ G + lam * len(G) * np.eye(G.shape[1]), G.T @ occ)
        _, _, Vt = np.linalg.svd(occ - self.mean, full_matrices=False)
        self.Vt, self.G, self.lam = Vt, G, lam

    def _g(self, goals: np.ndarray) -> np.ndarray:
        return np.c_[(goals - self.mu_g) / self.sd_g, np.ones(len(goals))]

    def ridge(self, goals: np.ndarray) -> np.ndarray:
        return self._g(goals) @ self.W

    def svd_rank(self, goals: np.ndarray, rank: int) -> np.ndarray:
        """Goal -> coefficients on the first `rank` principal shapes -> voxels (reduced-rank regression)."""
        C = (self.occ - self.mean) @ self.Vt[:rank].T
        Wk = np.linalg.solve(self.G.T @ self.G + self.lam * len(self.G) * np.eye(self.G.shape[1]), self.G.T @ C)
        return self.mean + (self._g(goals) @ Wk) @ self.Vt[:rank]

    def nearest(self, goals: np.ndarray) -> np.ndarray:
        d = (((goals[:, None, :] - self.goals[None]) / self.sd_g) ** 2).sum(-1)
        return self.occ[np.argmin(d, axis=1)]


# ----------------------------------------------------------------------------------------------------------
# the model (MLX)
# ----------------------------------------------------------------------------------------------------------
def build_model(channels: int = 32):
    import mlx.core as mx
    import mlx.nn as nn

    class Prime(nn.Module):
        """One weight-tied cell. State h (B, N, N, N, C). Per step:
            u = in([clamp, mask, back-projection, visibility, data residual, v, hint, x, y, z, r]) + film(goal)
                + conv(relu(conv(h))) + global(mean h)
            h <- (1 - alpha) h + alpha tanh(u);   v = sigmoid(out(h)), clamped voxels restored
        The data residual is V (z - shrink * V^T v): the boundary adapter applied to the current guess, so the
        measurement keeps correcting the bulk while it settles."""

        def __init__(self) -> None:
            super().__init__()
            self.inp = nn.Conv3d(11, channels, 3, padding=1)
            self.rec1 = nn.Conv3d(channels, channels, 3, padding=1)
            self.rec2 = nn.Conv3d(channels, channels, 3, padding=1)
            self.glob = nn.Linear(channels, channels)
            self.film = nn.Linear(N_GOAL + 1, channels)
            self.out = nn.Conv3d(channels, 1, 1)
            self.alpha = 0.5
            c = (np.arange(N) - N / 2.0) / (N / 2.0)
            X, Y, Z = np.meshgrid(c, c, c, indexing="ij")
            self._coords = mx.array(np.stack([X, Y, Z, np.sqrt(X * X + Y * Y + Z * Z)], axis=-1).astype(np.float32))[None]

        def settle(self, clamp, mask, z, Vk, shrink, vis, goal, goal_on, steps: int = 8, trace: bool = False, hint=None):
            """clamp, mask (B, N, N, N); z (B, k); Vk (V, k) or (B, V, k); shrink (k,) or (B, k); vis (B or 1, N, N, N);
            goal (B, 11); goal_on (B, 1). Rows with no sensor pass z = 0 and vis = 0."""
            Bn = clamp.shape[0]
            batched = Vk.ndim == 3
            proj = (lambda a: (Vk @ a[:, :, None])[:, :, 0]) if batched else (lambda a: a @ Vk.T)       # latent -> voxels
            lift = (lambda v: (v[:, None, :] @ Vk)[:, 0, :]) if batched else (lambda v: v @ Vk)         # voxels -> latent
            bp = proj(z).reshape(Bn, N, N, N)
            coords = mx.broadcast_to(self._coords, (Bn, N, N, N, 4))
            visb = mx.broadcast_to(vis, (Bn, N, N, N))
            film = self.film(mx.concatenate([goal * goal_on, goal_on], axis=1))[:, None, None, None, :]
            h = mx.zeros((Bn, N, N, N, self.rec1.weight.shape[0]))
            if hint is None:                                    # hint (B, N, N, N): a starting object to refine (IE-2), zeros when there is none
                hint = mx.zeros((Bn, N, N, N))
            v = mask * clamp + (1 - mask) * mx.maximum(hint, 0.08)
            moves = []
            for _ in range(steps):
                res = proj(z - shrink * lift(v.reshape(Bn, V))).reshape(Bn, N, N, N)
                x = mx.concatenate([mx.stack([clamp * mask, mask, bp, visb, res, v, hint], axis=-1), coords], axis=-1)
                u = self.inp(x) + film + self.rec2(nn.relu(self.rec1(h))) + self.glob(h.mean(axis=(1, 2, 3)))[:, None, None, None, :]
                h = (1 - self.alpha) * h + self.alpha * mx.tanh(u)
                logit = self.out(h)[..., 0]
                v_new = mask * clamp + (1 - mask) * mx.sigmoid(logit)
                if trace:
                    moves.append(mx.sqrt(((v_new - v) ** 2).sum(axis=(1, 2, 3))))
                v = v_new
            self._last_h = h                                    # hidden state after the settle, for diagnosis (holo/inner_eye_surgeon.py)
            return (v, logit, moves) if trace else (v, logit)

    return Prime()


def n_parameters(model) -> int:
    from mlx.utils import tree_flatten
    return int(sum(v.size for _, v in tree_flatten(model.parameters())))


def augment(occ: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Random quarter turns about z and mirror flips, about the origin (the 11 symmetric voxels per axis; the
    twelfth layer is dropped where the turned object would leave the grid)."""
    out = np.zeros_like(occ)
    core = occ[:, 1:, 1:, 1:]
    for i in range(len(occ)):
        c = np.rot90(core[i], k=int(rng.integers(4)), axes=(0, 1))
        for ax in range(3):
            if rng.random() < 0.5:
                c = np.flip(c, axis=ax)
        out[i, 1:, 1:, 1:] = c
    return out


def block_mask(Bn: int, rng: np.random.Generator) -> np.ndarray:
    """1 = voxel shown. Hides 30-60 % of the grid in 3^3..5^3 blocks (masked patches)."""
    m = np.ones((Bn, N, N, N), dtype=np.float32)
    for i in range(Bn):
        target = rng.uniform(0.3, 0.6)
        while 1 - m[i].mean() < target:
            s = int(rng.integers(3, 6))
            a = rng.integers(0, N - s + 1, size=3)
            m[i, a[0]:a[0] + s, a[1]:a[1] + s, a[2]:a[2] + s] = 0
    return m


def make_batch(occ: np.ndarray, rng: np.random.Generator, chambers: list[dict], task: str, hint: np.ndarray | None = None) -> dict[str, np.ndarray]:
    """One training / test batch for a task. occ (B, N, N, N) float. Tasks: listen, denoise, render (goal alone),
    refine (goal + hint: a retrieved object to edit until it has the goal properties)."""
    Bn = len(occ)
    flat = occ.reshape(Bn, V)
    b = {"truth": occ.astype(np.float32), "clamp": np.zeros((Bn, N, N, N), np.float32), "mask": np.zeros((Bn, N, N, N), np.float32),
         "z": np.zeros((Bn, K_ADAPTER), np.float32), "which": np.zeros(Bn, np.int64), "sensor": np.zeros(Bn, np.float32),
         "goal": pw.goal_vector(occ.astype(np.float64)).astype(np.float32), "goal_on": np.zeros((Bn, 1), np.float32),
         "hint": np.zeros((Bn, N, N, N), np.float32) if hint is None else hint.astype(np.float32)}
    if task == "listen":
        which = rng.integers(0, len(chambers), size=Bn)
        for ci, c in enumerate(chambers):
            sel = which == ci
            if sel.any():
                b["z"][sel] = (measure(flat[sel], c["Sr"], c["sigma"], rng) @ c["adapter"]["A"].T).astype(np.float32)
        b["which"], b["sensor"] = which, np.ones(Bn, np.float32)
    elif task == "denoise":
        m = block_mask(Bn, rng)
        wrong = (rng.random(occ.shape) < 0.05).astype(np.float32)
        b["mask"], b["clamp"] = m, np.abs(occ - wrong).astype(np.float32)
    else:
        b["goal_on"][:] = 1.0
    return b


def run_model(model, b: dict, chambers: list[dict], steps: int = 8, trace: bool = False):
    import mlx.core as mx

    Vs = mx.array(np.stack([c["adapter"]["V"] for c in chambers]).astype(np.float32))                # (n_ch, V, k)
    sh = mx.array(np.stack([c["adapter"]["shrink"] for c in chambers]).astype(np.float32))
    vi = mx.array(np.stack([c["adapter"]["visibility"].reshape(N, N, N) for c in chambers]).astype(np.float32))
    w = mx.array(b["which"])
    on = mx.array(b["sensor"])
    return model.settle(mx.array(b["clamp"]), mx.array(b["mask"]), mx.array(b["z"]), Vs[w], sh[w] * on[:, None], vi[w] * on[:, None, None, None],
                        mx.array(b["goal"]), mx.array(b["goal_on"]), steps=steps, trace=trace, hint=mx.array(b["hint"]) if "hint" in b else None)


def goal_neighbours(goals: np.ndarray, families: list[str] | None = None, chunk: int = 512) -> dict[str, np.ndarray]:
    """For every object, the index of the nearest OTHER object by goal (per-dimension standardised), and of the
    nearest object of another family: the hints the refine task trains on."""
    sd = goals.std(0) + 1e-6
    g = goals / sd
    fam = None if families is None else np.unique(np.array(families), return_inverse=True)[1]
    any_, other = np.zeros(len(g), np.int64), np.zeros(len(g), np.int64)
    for i in range(0, len(g), chunk):
        d = ((g[i:i + chunk, None, :] - g[None]) ** 2).sum(-1)
        d[np.arange(len(d)), i + np.arange(len(d))] = np.inf
        any_[i:i + chunk] = d.argmin(1)
        if fam is not None:
            d[fam[i:i + chunk, None] == fam[None, :]] = np.inf
            other[i:i + chunk] = d.argmin(1)
    return {"any": any_, "other_family": other if fam is not None else any_}


def augment_pair(a: np.ndarray, b: np.ndarray, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """The same random quarter turns and flips applied to two stacks of objects."""
    seed = int(rng.integers(1 << 62))
    return augment(a, np.random.default_rng(seed)), augment(b, np.random.default_rng(seed))


def gradient_refine(hint: np.ndarray, goals: np.ndarray, steps: int = 30, lr: float = 0.3) -> tuple[np.ndarray, float]:
    """Baseline for refine: gradient descent on the goal error, started from the hint (logits +-4). Returns the
    soft objects (B, V) and the seconds per object."""
    import mlx.core as mx
    import mlx.optimizers as optim

    g = mx.array(goals.astype(np.float32))
    state = {"l": mx.array((8.0 * hint.reshape(-1, N, N, N) - 4.0).astype(np.float32))}
    opt = optim.Adam(learning_rate=lr)
    f = mx.value_and_grad(lambda l: ((pw.goal_vector(mx.sigmoid(l), mx) - g) ** 2).mean())
    t0 = time.time()
    for _ in range(steps):
        _, gr = f(state["l"])
        state = opt.apply_gradients({"l": gr}, state)
        mx.eval(state["l"])
    return np.array(mx.sigmoid(state["l"])).reshape(len(goals), V), (time.time() - t0) / len(goals)


def train(model, occ_train: np.ndarray, chambers: list[dict], *, iters: int = 4000, batch: int = 48, lr: float = 2e-3, goal_weight: float = 20.0,
          log: Any = print, seed: int = SEED, tasks: tuple[str, ...] = ("listen", "denoise", "render"), families: list[str] | None = None) -> list:
    import mlx.core as mx
    import mlx.nn as nn
    import mlx.optimizers as optim

    rng = np.random.default_rng(seed)
    opt = optim.Adam(learning_rate=optim.cosine_decay(lr, iters, lr * 0.05))

    nbr = goal_neighbours(pw.goal_vector(occ_train.astype(np.float64)), families) if "refine" in tasks else None

    def loss_fn(model, b, render: bool):
        v, logit = run_model(model, b, chambers)
        t = mx.array(b["truth"])
        if render == "refine":                               # edit the hint until the BINARY object has the goal; stay close to the hint
            tg = mx.array(b["goal"])
            hard = mx.stop_gradient((v > 0.5).astype(mx.float32) - v) + v
            return (20.0 * ((pw.goal_vector(v, mx) - tg) ** 2).mean() + 40.0 * ((pw.goal_vector(hard, mx) - tg) ** 2).mean() + 0.5 * (v * (1 - v)).mean()
                    + 0.05 * nn.losses.binary_cross_entropy(logit, t, with_logits=True, reduction="none").mean())
        hidden = 1 - mx.array(b["mask"])
        bce = (nn.losses.binary_cross_entropy(logit, t, with_logits=True, reduction="none") * (0.25 + 0.75 * hidden) * (1.0 + t)).mean()   # filled voxels count double
        if render:                                           # the verifier in the loop: the settled object must HAVE the goal properties
            g = pw.goal_vector(v, mx)
            return 0.3 * bce + goal_weight * ((g - mx.array(b["goal"])) ** 2).mean()
        return bce

    grad_fn = nn.value_and_grad(model, loss_fn)
    hist, t0 = [], time.time()
    for it in range(1, iters + 1):
        task = tasks[it % len(tasks)]
        pick = rng.integers(0, len(occ_train), size=batch)
        if task == "refine":
            src = np.where(rng.random(batch) < 0.5, nbr["any"][pick], nbr["other_family"][pick])
            occ, hint = augment_pair(occ_train[pick], occ_train[src], rng)
            b = make_batch(occ, rng, chambers, "render", hint=hint)
        else:
            occ = augment(occ_train[pick], rng)
            b = make_batch(occ, rng, chambers, task)
        loss, grads = grad_fn(model, b, "refine" if task == "refine" else task == "render")
        opt.update(model, grads)
        mx.eval(model.parameters(), opt.state, loss)
        if it % 150 < len(tasks) or it > iters - len(tasks):
            hist.append((it, task, float(loss)))
        if it % 300 == 0 and log:
            log("  it %d  %s  (%.0f s)" % (it, "  ".join("%s %.4f" % (h[1], h[2]) for h in hist[-3:]), time.time() - t0))
    return hist


def save_weights(model, path: Path = WEIGHTS) -> None:
    from mlx.utils import tree_flatten
    np.savez_compressed(path, **{k: np.array(v) for k, v in tree_flatten(model.parameters())})


def load_weights(model, path: Path = WEIGHTS) -> None:
    import mlx.core as mx
    from mlx.utils import tree_unflatten
    z = np.load(path)
    w = {k: z[k] for k in z.files}
    if w["inp.weight"].shape[-1] == 10:                     # weights from before the hint channel (IE-1): insert it with zero weights
        a = w["inp.weight"]
        w["inp.weight"] = np.concatenate([a[..., :6], np.zeros_like(a[..., :1]), a[..., 6:]], axis=-1)
    model.update(tree_unflatten([(k, mx.array(v)) for k, v in w.items()]))


# ----------------------------------------------------------------------------------------------------------
# data and chambers
# ----------------------------------------------------------------------------------------------------------
def load_chambers(occ_ref: np.ndarray) -> dict[str, dict]:
    from holo.reciprocal_calibrator import load_drift_chambers

    drift = load_drift_chambers(gc.DRIFT_OPS)
    nominal = voxel_sensor_operator(drift["air_plus_0K"])
    sigma = noise_sigma(nominal["Sr"], nominal["n_echo"], nominal["S"].shape[0], occ_ref.reshape(len(occ_ref), V))
    out = {}
    for name, ch in drift.items():
        op = nominal if name == "air_plus_0K" else voxel_sensor_operator(ch, norms=nominal["norms"])
        out[name] = {"Sr": op["Sr"], "sigma": sigma, "adapter": boundary_adapter(op["Sr"], sigma), "name": name}
    return out


def family_sets(per_seen: int, per_test: int) -> dict[str, Any]:
    tr = pw.dataset(pw.SEEN_FAMILIES, per_seen, seed0=0)
    seen_te = pw.dataset(pw.SEEN_FAMILIES, per_test, seed0=1_000_000)
    held = pw.dataset(pw.HELD_OUT_FAMILIES, per_test, seed0=0)
    f = lambda d: (d["grids"] > 0).astype(np.float32)
    return {"train": f(tr), "seen_test": f(seen_te), "held_out": f(held), "held_out_family": held["family"], "seen_test_family": seen_te["family"],
            "train_family": tr["family"]}


def _summ(x: np.ndarray) -> dict[str, float]:
    return {"mean": float(np.mean(x)), "median": float(np.median(x))}


# ----------------------------------------------------------------------------------------------------------
# scoring
# ----------------------------------------------------------------------------------------------------------
def score(model, data: dict, chambers: dict, log: Any = print, quick: bool = False) -> dict[str, Any]:
    import mlx.core as mx

    rng = np.random.default_rng(SEED + 1)
    ch_list = [chambers[c] for c in chambers]                                # index 0, 1, 2 = +0, +0.3, +1 K
    names = list(chambers)
    sets = {"held_out_families": (data["held_out"], data["held_out_family"]), "seen_families_new_seeds": (data["seen_test"], data["seen_test_family"])}
    tune = data["train"][:: max(1, len(data["train"]) // 600)]              # seen-family objects for thresholds and ranks
    out: dict[str, Any] = {"listen": {}, "denoise": {}, "render": {}}

    def net(b: dict, steps: int = 8) -> np.ndarray:
        res = []
        for i in range(0, len(b["truth"]), 128):
            sub = {k: v[i:i + 128] for k, v in b.items()}
            res.append(np.array(run_model(model, sub, ch_list, steps=steps)[0]).reshape(-1, V))
        return np.concatenate(res)

    # ---- LISTEN
    for cname in names:
        c = chambers[cname]
        ci = names.index(cname)
        base = ListenBaselines(c["Sr"], c["sigma"])
        x_tune = measure(tune.reshape(len(tune), V), c["Sr"], c["sigma"], np.random.default_rng(SEED + 2))
        t_flat = tune.reshape(len(tune), V)
        ranks = (8, 16, 32, 64, 96, 128, 192, 256)
        rank_scores = {}
        for r in ranks:                                                      # greedy: grow the rank while the seen-family IoU improves
            soft = base.svd_rank(x_tune, r)
            rank_scores[r] = float(iou((soft > best_threshold(soft, t_flat)) * 1.0, t_flat).mean())
        best_rank = max(ranks, key=lambda r: rank_scores[r])
        soft_tune = {"ridge_672": base.ridge(x_tune), "greedy_svd": base.svd_rank(x_tune, best_rank), "projected_gradient": base.projected_gradient(x_tune, 60 if quick else 150),
                     "adapter_back_projection": (x_tune @ c["adapter"]["A"].T) @ c["adapter"]["V"].T}
        thr = {k: best_threshold(v, t_flat) for k, v in soft_tune.items()}
        row = {"chamber_seen_in_training": cname in TRAIN_CHAMBERS, "greedy_svd_rank": best_rank, "thresholds_from_seen_families": thr, "sets": {}}
        for sname, (occ, fams) in sets.items():
            flat = occ.reshape(len(occ), V)
            x = measure(flat, c["Sr"], c["sigma"], np.random.default_rng(SEED + 3))
            b = {"truth": occ, "clamp": np.zeros_like(occ), "mask": np.zeros_like(occ), "z": (x @ c["adapter"]["A"].T).astype(np.float32),
                 "which": np.full(len(occ), ci), "sensor": np.ones(len(occ), np.float32), "goal": np.zeros((len(occ), N_GOAL), np.float32),
                 "goal_on": np.zeros((len(occ), 1), np.float32)}
            est = {"inner_eye": net(b), "ridge_672": base.ridge(x), "greedy_svd": base.svd_rank(x, best_rank),
                   "projected_gradient": base.projected_gradient(x, 60 if quick else 150), "adapter_back_projection": (x @ c["adapter"]["A"].T) @ c["adapter"]["V"].T}
            r = {}
            for k, soft in est.items():
                binar = (soft > (0.5 if k == "inner_eye" else thr[k])) * 1.0
                i_, c_ = iou(binar, flat), cosine(np.maximum(soft, 0), flat)
                r[k] = {"iou": _summ(i_), "cosine": _summ(c_), "iou_per_family": {f: float(i_[np.array(fams) == f].mean()) for f in sorted(set(fams))}}
            wins = iou((est["inner_eye"] > 0.5) * 1.0, flat) > np.max([iou((est[k] > thr[k]) * 1.0, flat) for k in est if k != "inner_eye"], axis=0)
            r["inner_eye_beats_every_baseline_share_of_objects"] = float(wins.mean())
            row["sets"][sname] = r
            log("LISTEN %-13s %-24s IoU: inner eye %.3f | ridge %.3f | svd(r=%d) %.3f | proj-grad %.3f | back-proj %.3f" % (
                cname, sname, r["inner_eye"]["iou"]["mean"], r["ridge_672"]["iou"]["mean"], best_rank, r["greedy_svd"]["iou"]["mean"],
                r["projected_gradient"]["iou"]["mean"], r["adapter_back_projection"]["iou"]["mean"]))
        out["listen"][cname] = row

    # ---- DENOISE (masked patches), against the trivial fills
    for sname, (occ, fams) in sets.items():
        b = make_batch(occ, np.random.default_rng(SEED + 4), ch_list, "denoise")
        est = net(b)
        hid = (1 - b["mask"]).reshape(len(occ), V) > 0.5
        flat = occ.reshape(len(occ), V)

        def hid_iou(e: np.ndarray) -> np.ndarray:
            eb, tb = (e > 0.5) & hid, (flat > 0.5) & hid
            return (eb & tb).sum(1) / np.maximum((eb | tb).sum(1), 1)
        # baseline: 3D majority smoothing of the shown voxels (iterated neighbour mean), a diffusion inpainting
        g = (b["clamp"] * b["mask"]).copy()
        for _ in range(12):
            p = np.pad(g, ((0, 0), (1, 1), (1, 1), (1, 1)), mode="edge")
            avg = (p[:, :-2, 1:-1, 1:-1] + p[:, 2:, 1:-1, 1:-1] + p[:, 1:-1, :-2, 1:-1] + p[:, 1:-1, 2:, 1:-1] + p[:, 1:-1, 1:-1, :-2] + p[:, 1:-1, 1:-1, 2:]) / 6.0
            g = b["mask"] * b["clamp"] + (1 - b["mask"]) * avg
        diff = g.reshape(len(occ), V)
        out["denoise"][sname] = {"hidden_share": float(hid.mean()), "inner_eye_hidden_iou": _summ(hid_iou(est)), "diffusion_inpaint_hidden_iou": _summ(hid_iou(diff)),
                                 "inner_eye_whole_iou": _summ(iou(est, flat)), "shown_with_5pct_flips_iou": _summ(iou(b["clamp"].reshape(len(occ), V) * b["mask"].reshape(len(occ), V), flat))}
        log("DENOISE %-24s hidden-voxel IoU: inner eye %.3f | diffusion inpainting %.3f" % (sname, out["denoise"][sname]["inner_eye_hidden_iou"]["mean"],
                                                                                   out["denoise"][sname]["diffusion_inpaint_hidden_iou"]["mean"]))

    # ---- RENDER
    tr_flat = data["train"].reshape(len(data["train"]), V)
    rb = RenderBaselines(tr_flat, pw.goal_vector(data["train"].astype(np.float64)))
    tune_goals = pw.goal_vector(tune.astype(np.float64))
    k_scores = {k: float(goal_error((rb.svd_rank(tune_goals, k) > 0.5) * 1.0, tune_goals).mean()) for k in (4, 8, 16, 32, 64, 128)}
    best_k = min(k_scores, key=lambda k: k_scores[k])

    def gradient_render(goals: np.ndarray, steps: int = 200) -> tuple[np.ndarray, float]:
        import mlx.optimizers as optim
        g = mx.array(goals.astype(np.float32))
        logit = mx.zeros((len(goals), N, N, N)) - 2.0
        opt = optim.Adam(learning_rate=0.2)
        f = mx.value_and_grad(lambda l: ((pw.goal_vector(mx.sigmoid(l), mx) - g) ** 2).mean())
        state = {"l": logit}
        t0 = time.time()
        for _ in range(steps):
            _, gr = f(state["l"])
            state = opt.apply_gradients({"l": gr}, state)
            mx.eval(state["l"])
        return np.array(mx.sigmoid(state["l"])).reshape(len(goals), V), (time.time() - t0) / len(goals)

    for sname, (occ, fams) in sets.items():
        flat = occ.reshape(len(occ), V)
        goals = pw.goal_vector(occ.astype(np.float64))
        b = make_batch(occ, np.random.default_rng(SEED + 5), ch_list, "render")
        grad_soft, grad_s = gradient_render(goals, 60 if quick else 200)
        near = rb.nearest(goals)
        b_ref = make_batch(occ, np.random.default_rng(SEED + 5), ch_list, "render", hint=near.reshape(-1, N, N, N))
        ref_soft, ref_s = gradient_refine(near, goals, 10 if quick else 30)
        est = {"inner_eye": net(b), "inner_eye_refine_from_nearest": net(b_ref), "ridge_goal_to_voxels": rb.ridge(goals), "svd_rank_regression": rb.svd_rank(goals, best_k),
               "nearest_training_object": near, "nearest_plus_gradient_refine": ref_soft, "gradient_descent_on_goal": grad_soft}
        r = {"truth_isolated_fraction": float(isolated_fraction(flat).mean())}
        for k, soft in est.items():
            binar = (soft > 0.5) * 1.0
            ge = goal_error(binar, goals)
            r[k] = {"goal_error_rms": _summ(ge), "empty_objects_share": float((binar.sum(1) == 0).mean()), "isolated_fraction": float(isolated_fraction(binar).mean()),
                    "iou_with_the_object_the_goal_came_from": float(iou(binar, flat).mean()), "voxels_changed_from_nearest_share": float((binar != near).mean()),
                    "goal_error_per_family": {f: float(ge[np.array(fams) == f].mean()) for f in sorted(set(fams))}}
        r["gradient_descent_seconds_per_object"] = grad_s
        r["nearest_plus_gradient_refine_seconds_per_object"] = ref_s
        r["svd_rank"] = best_k
        ge_all = {k: goal_error((est[k] > 0.5) * 1.0, goals) for k in est}
        others = [k for k in est if not k.startswith("inner_eye")]
        r["inner_eye_beats_every_baseline_share_of_objects"] = float((ge_all["inner_eye"] < np.min([ge_all[k] for k in others], axis=0)).mean())
        r["refine_beats_every_baseline_share_of_objects"] = float((ge_all["inner_eye_refine_from_nearest"] < np.min([ge_all[k] for k in others], axis=0)).mean())
        r["refine_improves_on_its_hint_share_of_objects"] = float((ge_all["inner_eye_refine_from_nearest"] < ge_all["nearest_training_object"]).mean())
        out["render"][sname] = r
        log("REFINE %-24s goal error: inner eye from nearest %.3f | nearest %.3f | nearest + gradient %.3f (%.1f ms) | speckle eye %.2f grad %.2f | changed %.3f / %.3f" % (
            sname, r["inner_eye_refine_from_nearest"]["goal_error_rms"]["mean"], r["nearest_training_object"]["goal_error_rms"]["mean"],
            r["nearest_plus_gradient_refine"]["goal_error_rms"]["mean"], 1e3 * ref_s, r["inner_eye_refine_from_nearest"]["isolated_fraction"],
            r["nearest_plus_gradient_refine"]["isolated_fraction"], r["inner_eye_refine_from_nearest"]["voxels_changed_from_nearest_share"],
            r["nearest_plus_gradient_refine"]["voxels_changed_from_nearest_share"]))
        log("RENDER %-24s goal error: inner eye %.3f | ridge %.3f | svd(k=%d) %.3f | nearest %.3f | gradient %.3f (speckle: eye %.2f grad %.2f truth %.2f)" % (
            sname, r["inner_eye"]["goal_error_rms"]["mean"], r["ridge_goal_to_voxels"]["goal_error_rms"]["mean"], best_k, r["svd_rank_regression"]["goal_error_rms"]["mean"],
            r["nearest_training_object"]["goal_error_rms"]["mean"], r["gradient_descent_on_goal"]["goal_error_rms"]["mean"], r["inner_eye"]["isolated_fraction"],
            r["gradient_descent_on_goal"]["isolated_fraction"], r["truth_isolated_fraction"]))

    # ---- fixed point and timing
    occ = data["held_out"][:128]
    c1 = names.index(TEST_CHAMBER)
    x = measure(occ.reshape(len(occ), V), ch_list[c1]["Sr"], ch_list[c1]["sigma"], rng)
    b = {"truth": occ, "clamp": np.zeros_like(occ), "mask": np.zeros_like(occ), "z": (x @ ch_list[c1]["adapter"]["A"].T).astype(np.float32),
         "which": np.full(len(occ), c1), "sensor": np.ones(len(occ), np.float32), "goal": np.zeros((len(occ), N_GOAL), np.float32), "goal_on": np.zeros((len(occ), 1), np.float32)}
    v, _, moves = run_model(model, b, ch_list, steps=32, trace=True)
    mv = np.array(mx.stack(moves))                                           # (steps, B)
    ratio = mv[1:] / np.maximum(mv[:-1], 1e-9)
    v8, v32 = net(b, 8), net(b, 32)
    for _ in range(3):
        mx.eval(run_model(model, b, ch_list)[0])
    t0 = time.time()
    for _ in range(10):
        mx.eval(run_model(model, b, ch_list)[0])
    t_batch = (time.time() - t0) / 10 / len(occ)
    one = {k: v_[:1] for k, v_ in b.items()}
    for _ in range(5):
        mx.eval(run_model(model, one, ch_list)[0])
    t0 = time.time()
    for _ in range(30):
        mx.eval(run_model(model, one, ch_list)[0])
    t_one = (time.time() - t0) / 30
    out["fixed_point"] = {"move_per_step_mean": [float(m) for m in mv.mean(1)], "step_ratio_median_steps_4_to_8": float(np.median(ratio[3:7])),
                          "step_ratio_median_steps_16_to_31": float(np.median(ratio[15:])), "share_of_step_ratios_below_1_after_step_4": float((ratio[3:] < 1).mean()),
                          "iou_8_steps": float(iou(v8, occ.reshape(len(occ), V)).mean()), "iou_32_steps": float(iou(v32, occ.reshape(len(occ), V)).mean()),
                          "voxels_changed_between_8_and_32_steps_share": float(((v8 > 0.5) != (v32 > 0.5)).mean())}
    out["timing"] = {"ms_per_object_batch_of_128": 1e3 * t_batch, "ms_single_object": 1e3 * t_one, "settle_steps": 8, "budget_ms": 2.0,
                     "note": "MLX on this machine's GPU while other agents' jobs were running"}
    log("fixed point: step ratio %.2f (steps 4-8), %.2f (16-31); IoU 8 steps %.3f, 32 steps %.3f; %.2f ms/object in a batch, %.1f ms alone" % (
        out["fixed_point"]["step_ratio_median_steps_4_to_8"], out["fixed_point"]["step_ratio_median_steps_16_to_31"], out["fixed_point"]["iou_8_steps"],
        out["fixed_point"]["iou_32_steps"], 1e3 * t_batch, 1e3 * t_one))
    return out


def emit_object(occ_bin: np.ndarray, material: Any = "eps_foam_30") -> dict[str, Any]:
    """A settled occupancy grid -> holo-eq/0.3-mm equation + HLEQ v1 packet (the read-out of spec section 1)."""
    from holo.multimaterial_scan import build_multimaterial_holo_eq

    grid = (occ_bin.reshape(N, N, N) > 0.5).astype(np.uint8)
    pts = pw.grid_points(N)
    eq = build_multimaterial_holo_eq([{"r_m": pts[i].tolist(), "radius_m": 0.5e-3, "material": material} for i in np.nonzero(grid.ravel())[0]], object_id="inner_eye_object")
    bias = pw.site_bias(grid)
    return {"holo_eq": eq, "hleq": he.export_hleq_blob(bias[None].astype(np.complex128)), "site_bias": bias}


def run_functional(quick: bool = False, log: Any = print, out_path: str | Path | None = None) -> dict[str, Any]:
    """Task #92 end to end, on unseen families: the function of a held-out object is the goal; Retrieve -> Differentiable
    Refine (holo/procedural_worlds.py) returns a program from the seen families; its object is put in the chamber state
    Prime never trained on and Prime LISTENs to it through the 43 kB adapter. Scored: does what Prime reads back still
    have the function that was asked for, against the non-learned read-outs given all 672 measurements."""
    import mlx.core as mx

    t_start = time.time()
    mx.random.seed(SEED)
    pin = cadence_pin()
    rr = pw.retrieve_refine(per_seen=30 if quick else 150, per_held=4 if quick else 24, log=log)
    pw_receipt = pw.run_functional(None if not quick else str(FUNCTIONAL_RECEIPT.with_name("_quick_pw_functional.json")), log=log, quick=quick, rr=rr)
    rows, scale, op = rr["rows"], rr["scale"], rr["op"]
    data = family_sets(120 if quick else 1500, 8)
    chambers = load_chambers(data["train"][::10])
    names = list(chambers)
    ch_list = [chambers[c] for c in names]
    model = build_model()
    load_weights(model)
    mx.eval(model.parameters())
    tune = data["train"][:: max(1, len(data["train"]) // 600)]
    t_flat = tune.reshape(len(tune), V)
    objs = {"refined_program_objects": np.stack([(pw.voxelize(r["program"]) > 0) for r in rows]).astype(np.float32),
            "held_out_truth_objects": np.stack([r["truth_voxels"] for r in rows]).astype(np.float32)}
    goals = np.array([r["target"] for r in rows])
    on4 = np.isfinite(goals[:, :pw.VOXEL_FUNCTIONS])
    z4 = lambda F, T: np.sqrt((np.where(on4, (F - T) / scale[None, :pw.VOXEL_FUNCTIONS], 0.0) ** 2).sum(1) / np.maximum(on4.sum(1), 1))
    out: dict[str, Any] = {}
    for cname in (TEST_CHAMBER, "air_plus_1K"):
        c, ci = chambers[cname], names.index(cname)
        base = ListenBaselines(c["Sr"], c["sigma"])
        x_tune = measure(t_flat, c["Sr"], c["sigma"], np.random.default_rng(SEED + 2))
        thr = {"ridge_672": best_threshold(base.ridge(x_tune), t_flat), "projected_gradient": best_threshold(base.projected_gradient(x_tune, 60 if quick else 150), t_flat)}
        out[cname] = {"chamber_seen_in_training": cname in TRAIN_CHAMBERS}
        for oname, occ in objs.items():
            flat = occ.reshape(len(occ), V)
            x = measure(flat, c["Sr"], c["sigma"], np.random.default_rng(SEED + 92))
            b = {"truth": occ, "clamp": np.zeros_like(occ), "mask": np.zeros_like(occ), "z": (x @ c["adapter"]["A"].T).astype(np.float32), "which": np.full(len(occ), ci),
                 "sensor": np.ones(len(occ), np.float32), "goal": np.zeros((len(occ), N_GOAL), np.float32), "goal_on": np.zeros((len(occ), 1), np.float32), "hint": np.zeros_like(occ)}
            est = {"prime": (np.array(run_model(model, b, ch_list)[0]).reshape(-1, V) > 0.5) * 1.0, "ridge_672": (base.ridge(x) > thr["ridge_672"]) * 1.0,
                   "projected_gradient": (base.projected_gradient(x, 60 if quick else 150) > thr["projected_gradient"]) * 1.0}
            F_obj = pw.voxel_function(occ.reshape(-1, N, N, N), op)
            res = {"objects": int(len(occ)), "object_goal_error_4": _summ(z4(F_obj, goals[:, :pw.VOXEL_FUNCTIONS]))}
            for k, e in est.items():
                F_est = pw.voxel_function(e.reshape(-1, N, N, N), op)
                i_ = iou(e, flat)
                res[k] = {"iou": _summ(i_), "function_error_vs_the_object_4": _summ(z4(F_est, F_obj)), "function_error_vs_the_goal_4": _summ(z4(F_est, goals[:, :pw.VOXEL_FUNCTIONS])),
                          "per_function_abs_error_vs_the_object": {n: float(np.abs(F_est[:, j] - F_obj[:, j]).mean()) for j, n in enumerate(pw.FUNCTION_NAMES[:pw.VOXEL_FUNCTIONS])},
                          "iou_per_goal_family": {f: float(i_[np.array([r["family"] for r in rows]) == f].mean()) for f in sorted({r["family"] for r in rows})}}
            res["prime_beats_both_baselines"] = {"iou": bool(res["prime"]["iou"]["mean"] > max(res["ridge_672"]["iou"]["mean"], res["projected_gradient"]["iou"]["mean"])),
                                                 "function_vs_object": bool(res["prime"]["function_error_vs_the_object_4"]["mean"] < min(res["ridge_672"]["function_error_vs_the_object_4"]["mean"], res["projected_gradient"]["function_error_vs_the_object_4"]["mean"]))}
            out[cname][oname] = res
            log("LISTEN %-13s %-24s IoU prime %.3f | ridge %.3f | proj-grad %.3f ; function error vs object prime %.3f | ridge %.3f | proj-grad %.3f ; vs goal prime %.3f (object itself %.3f)" % (
                cname, oname, res["prime"]["iou"]["mean"], res["ridge_672"]["iou"]["mean"], res["projected_gradient"]["iou"]["mean"], res["prime"]["function_error_vs_the_object_4"]["mean"],
                res["ridge_672"]["function_error_vs_the_object_4"]["mean"], res["projected_gradient"]["function_error_vs_the_object_4"]["mean"],
                res["prime"]["function_error_vs_the_goal_4"]["mean"], res["object_goal_error_4"]["mean"]))
    receipt = {
        "receipt": "inner_eye_functional", "task": 92, "insight": "INS-41", "status": "SIMULATED", "generated_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "model": {"name": "Prime", "based_on": "Cadence (library)", "cadence_pin": pin, "weights": WEIGHTS.name, "weights_sha256": hashlib.sha256(WEIGHTS.read_bytes()).hexdigest(),
                  "parameters": n_parameters(model), "settle_steps": 8, "training": "backpropagation through the settle (no equilibrium propagation in this file)"},
        "render": {"method": "Retrieve (nearest seen-family program by function) -> Differentiable Refine (Levenberg-Marquardt on program arguments, verifier-gated)",
                   "functional_receipt": "procedural_worlds_functional_receipt.json", "summary": pw_receipt["retrieve_refine"], "function_scale": pw_receipt["function_scale"]},
        "listen": out,
        "units": "function errors: RMS over focal gain up / down and stiffness xy / yx of the difference in library standard deviations; clearance is not readable from occupancy and is left out of the LISTEN columns",
        "limits": ["one seed; the goals are %d held-out objects" % len(rows), "LISTEN returns occupancy: the two halves of a dovetail and their clearance are not separated (INS-33)",
                   "function of a read-back is computed on its binary voxels with the same verifiers, so verifier limits apply twice", "same physics limits as the #75 receipt (first-Born voxels, true-field adapter)",
                   "baseline thresholds are tuned on seen-family objects; Prime uses 0.5"],
        "seconds": round(time.time() - t_start, 1),
    }
    out_file = (FUNCTIONAL_RECEIPT if not quick else FUNCTIONAL_RECEIPT.with_name("_quick_inner_eye_functional.json")) if out_path is None else Path(out_path)
    out_file.write_text(json.dumps(receipt, indent=1))
    log("wrote %s (%.0f s)" % (out_file, time.time() - t_start))
    return receipt


def run(quick: bool = False, log: Any = print, train_it: bool = True, out_path: str | Path | None = None, finetune: bool = False) -> dict[str, Any]:
    import mlx.core as mx

    t_start = time.time()
    mx.random.seed(SEED)
    data = family_sets(120 if quick else 1500, 40 if quick else 250)
    chambers = load_chambers(data["train"][::10])
    ad = chambers["air_plus_0K"]["adapter"]
    log("data: %d train, %d seen-test, %d held-out objects; adapter %d B, int8 vs float error %.4f (%.0f s)" % (
        len(data["train"]), len(data["seen_test"]), len(data["held_out"]), ad["bytes"], float(np.linalg.norm(ad["A"] - ad["A_float"]) / np.linalg.norm(ad["A_float"])),
        time.time() - t_start))
    model = build_model()
    mx.eval(model.parameters())
    hist = []
    if finetune:                                             # IE-2: start from the saved weights, add the refine task, keep listen and denoise in rotation
        load_weights(model)
        hist = train(model, data["train"], [chambers[c] for c in TRAIN_CHAMBERS], iters=90 if quick else 2700, lr=1e-3, log=log, seed=SEED + 100,
                     tasks=("listen", "denoise", "refine"), families=data["train_family"])
        if not quick:
            save_weights(model)
    elif train_it:
        hist = train(model, data["train"], [chambers[c] for c in TRAIN_CHAMBERS], iters=300 if quick else 4500, log=log)
        save_weights(model)
    else:
        load_weights(model)
    # the scorer indexes chambers 0, 1, 2 = +0, +0.3, +1 K; training indexed 0, 1 = +0, +1 K: the weights carry no chamber index, only V and z
    sc = score(model, data, chambers, log=log, quick=quick)
    # one worked read-out: RENDER a held-out goal, emit its equation and packet
    occ = data["held_out"][:1]
    b = make_batch(occ, np.random.default_rng(SEED + 9), [chambers[c] for c in chambers], "render")
    v = np.array(run_model(model, b, [chambers[c] for c in chambers])[0]).reshape(1, V)
    em = emit_object(v[0])
    parsed = he.parse_hleq_blob(em["hleq"], 64)
    receipt = {
        "receipt": "inner_eye", "task": 75, "status": "SIMULATED", "generated_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "model": {"parameters": n_parameters(model), "channels": 32, "grid": [N, N, N], "voxel_pitch_m": 1.0e-3, "settle_steps": 8, "damping_alpha": 0.5,
                  "training": "backpropagation through 8 settle steps (not equilibrium propagation), Adam; IE-1: 4500 steps listen / denoise / render; "
                              + ("IE-2 fine-tune: %d more steps listen / denoise / refine (hint = nearest training object by goal, half of them from another family)" % hist[-1][0] if finetune and hist else "no fine-tune in this run"),
                  "weights": WEIGHTS.name, "weights_sha256": hashlib.sha256(WEIGHTS.read_bytes()).hexdigest() if WEIGHTS.exists() else None, "loss_history": hist[-9:]},
        "boundary_adapter": {"bytes": ad["bytes"], "modes": K_ADAPTER, "inputs_real": int(ad["q"].shape[1]), "int8_relative_error": float(np.linalg.norm(ad["A"] - ad["A_float"]) / np.linalg.norm(ad["A_float"])),
                             "operator": "TRUE field of each chamber state on the voxel grid (the probe-fitted case of #69); a calibrated M would add its own error",
                             "mean_visibility_per_voxel": {c: float(chambers[c]["adapter"]["visibility"].mean()) for c in chambers},
                             "noise": "%g dB below the nominal chamber's rms signal for the reference objects, absolute" % SNR_DB},
        "data": {"train_objects": int(len(data["train"])), "seen_families": list(pw.SEEN_FAMILIES), "held_out_families": list(pw.HELD_OUT_FAMILIES),
                 "held_out_objects": int(len(data["held_out"])), "seen_test_objects": int(len(data["seen_test"])),
                 "train_chambers": list(TRAIN_CHAMBERS), "unseen_chamber": TEST_CHAMBER},
        "scores": sc,
        "render_read_out_example": {"goal_family": data["held_out_family"][0], "voxels_rendered": int((v[0] > 0.5).sum()), "holo_eq_format": em["holo_eq"]["format"],
                                    "holo_eq_sites": len(em["holo_eq"]["sites"]), "hleq_bytes": len(em["hleq"]), "hleq_parse_status": parsed.get("status")},
        "limits": ["first-Born sum of Rayleigh voxels: no multiple scattering inside a solid", "occupancy only: acoustic echoes in air do not separate solid species (INS-33)",
                   "adapter built from the true field, not from a calibrated M", "SMI rows are the Rev F geometry (ASSUMED)", "one wafer, three air temperatures",
                   "RENDER returns voxels and their equation, not a procedural program", "trained by backpropagation through the settle, not by equilibrium propagation",
                   "thresholds and ranks of the baselines are tuned on seen-family objects; the network uses 0.5"],
        "seconds": round(time.time() - t_start, 1),
    }
    out = RECEIPT if out_path is None else Path(out_path)
    out.write_text(json.dumps(receipt, indent=1))
    log("wrote %s (%.0f s)" % (out, time.time() - t_start))
    return receipt


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    out = next((a.split("=", 1)[1] for a in sys.argv[2:] if a.startswith("--out=")), None)
    if cmd == "run":
        run(quick="--quick" in sys.argv, out_path=out)
    elif cmd == "finetune":
        run(quick="--quick" in sys.argv, out_path=out, finetune=True)
    elif cmd == "score":
        run(train_it=False, out_path=out)
    elif cmd == "functional":
        run_functional(quick="--quick" in sys.argv, out_path=out)
    else:
        raise SystemExit("usage: <mlx python> -m holo.inner_eye run [--quick] [--out=path] | finetune [--quick] | score | functional [--quick]")
