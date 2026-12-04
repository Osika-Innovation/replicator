#!/usr/bin/env python3
"""IE-3: verifier gate, edit set, lift collars and U0PS phase-shim module for Prime (hub tasks #83 and #92, INS-38 section 4, INS-41).

    <mlx python> -m holo.inner_eye_surgeon run [--quick]     # gate + ratchet, writes holo/runs/inner_eye_surgeon_receipt.json
    python3      -m holo.inner_eye_surgeon shim3d [--quick]  # U0PS-1 on the all-mode r = 120 mm chamber (SciPy), writes holo/runs/u0ps_3d_fem_check_receipt.json

Task #92 folds in from holo/weight_surgeon.py (#76, whose stand-in dense net is NOT carried over):
    LiftCollars     bead clusters are read by Prime through the live adapter, the reading is compiled to port volts on the
                    cached r = 120 mm chamber, and the TRUE sites must lift >= 1.0 x weight at the rail (INS-34) with the
                    32 kHz echo of the reading within 0.10 of the truth (INS-35). Two gate metrics, no regression allowed.
    U0PS            the 26-byte U0-SELF-PHASE-INSERT program codec and the axis model (ShimChamber), plus ShimChamber3D:
                    the same raised-mirror boundary on EVERY duct mode of the solid-FEM face velocity, evaluated on the
                    whole cached grid, so a relief is scored where the #57 / S-HE3 operators are scored, not only on the axis.
    Cadence checks  Prime is based on Cadence; Cadence is the upstream library, pinned at cadence-net 0.11.0 (MIT) by
                    ie.cadence_pin(). cd.row_mass / cd.certificate / cd.Certificate give the contraction bound of the bulk
                    recurrence, cd.ep_structure says whether the settle is an EP energy descent, and cd.shuffled supplies
                    the negative control (same weights, shuffled wiring) that the gate must reject.
    Gate speed      one MLX launch per chamber, and a candidate whose primary metric cannot commit is rejected after the
                    LISTEN stage (the other metrics are not computed for it).

holo/weight_surgeon.py (task #76, agent self-surgeon) builds the surgeon on a stand-in dense net and lists the port
to the #75 convolutional inner eye as open. This file is that port's verifier side and a first edit library. It
does not import or change holo/weight_surgeon.py.

    evaluate(candidate, bench)      -> metrics on a fixed benchmark (deterministic seeds)
    gate(base, candidate)           -> commit / reject with the reason
    ratchet(...)                    -> rounds of: diagnose, propose, evaluate every candidate, commit the best that
                                       passes, else stop. Every candidate and its verdict is logged.

Names: the model is Prime; "inner eye" survives in file names and old receipt keys.

A candidate is (weights, damping alpha, settle steps). Weights of record are never overwritten here: the result is
written beside them as inner_eye_weights_surgeon.npz with its alpha and steps in the receipt.

Three disjoint sets of objects, all from the HELD-OUT families of holo/procedural_worlds.py:
    gate    seeds 5000..      what commits are decided on
    audit   seeds 20000..     scored once, at the end, on the base and on the final candidate
  (the #75 receipt used seeds 0..249; fine-tune candidates train on SEEN families only)
Choosing edits on held-out FAMILIES means the final weights are selected for those families; the audit seeds check
that the selection did not fit the gate objects, not that it carries to a fifth family.

Gate metrics (higher is better unless noted)
    listen_iou_mean / listen_iou_min   LISTEN IoU over +0, +0.3, +1 K, and the worst of the three     (primary: mean)
    masked_hidden_iou                  hidden-voxel IoU with 30-60 % of the grid hidden
    iou_32_steps                       LISTEN IoU at +0.3 K when settled 4x longer than trained: stability
    packet_cosine                      HLEQ site-bias of the estimate vs of the truth (what the firmware would get)
    echo_residual  (lower)             physics collar on the cached operators: the binarised estimate, pushed back
                                       through the live boundary adapter, must explain the measurement it came from
Commit: primary up by >= MIN_GAIN, and no other metric worse by more than TOLERANCE.

Not here: any self-inspection by the model (R109, arXiv:2611.21885v2, a preprint read at abstract level: its
scale threshold is the authors' report and is not tested here). Edits are proposed by fixed rules, not by a model.

Registers: SIMULATED. Same limits as holo/inner_eye.py (first-Born voxels, true-field adapter, occupancy only).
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
import zlib
from pathlib import Path
from typing import Any

import numpy as np

REPO = Path(__file__).resolve().parents[1]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from holo import inner_eye as ie  # noqa: E402
from holo import procedural_worlds as pw  # noqa: E402

warnings.filterwarnings("ignore", message=".*encountered in matmul", category=RuntimeWarning)

RUNS = REPO / "holo/runs"
RECEIPT = RUNS / "inner_eye_surgeon_receipt.json"
OUT_WEIGHTS = RUNS / "inner_eye_weights_surgeon.npz"
GATE_SEED0, AUDIT_SEED0 = 5000, 20000
MIN_GAIN, TOLERANCE = 0.003, 0.003
HIGHER = ("listen_iou_mean", "listen_iou_min", "masked_hidden_iou", "iou_32_steps", "packet_cosine", "collar_lift_min", "collar_pass_share")
LOWER = ("echo_residual",)
PRIMARY = "listen_iou_mean"
SEED = 83
N, V = ie.N, ie.V
CHAMBER_OPS = RUNS / "he3_closed_chamber_r120_p12_ops.npz"
FACE = RUNS / "desktop200_ports6_O16x0.4_fem_face_velocity.npz"
SHIM_RECEIPT = RUNS / "u0ps_3d_fem_check_receipt.json"
U0PS_1_HEX = "553050530120031800280a0100030312141400060802aade3fbd"      # the winning 26-byte program of the #76 receipt


# ----------------------------------------------------------------------------------------------------------
# candidates
# ----------------------------------------------------------------------------------------------------------
def get_weights(model) -> dict[str, np.ndarray]:
    from mlx.utils import tree_flatten
    return {k: np.array(v) for k, v in tree_flatten(model.parameters())}


def set_candidate(model, cand: dict) -> None:
    import mlx.core as mx
    from mlx.utils import tree_unflatten
    model.update(tree_unflatten([(k, mx.array(v)) for k, v in cand["weights"].items()]))
    model.alpha = float(cand["alpha"])


def candidate(weights: dict, alpha: float = 0.5, steps: int = 8, name: str = "base") -> dict:
    return {"weights": {k: v.copy() for k, v in weights.items()}, "alpha": float(alpha), "steps": int(steps), "name": name}


def _as_matrix(w: np.ndarray) -> np.ndarray:
    return w.reshape(w.shape[0], -1)                       # conv weight (out, k, k, k, in) -> (out, 27 in)


# ---- gradient-free edits: each takes a candidate and returns a new one (or None when it does not apply)
def edit_spectral_cap(c: dict, layer: str, factor: float) -> dict:
    """Clip the singular values of a recurrent conv at factor x its largest: a smaller loop gain, towards contraction."""
    w = c["weights"][layer + ".weight"]
    U, s, Vt = np.linalg.svd(_as_matrix(w), full_matrices=False)
    out = candidate(c["weights"], c["alpha"], c["steps"], "spectral_cap_%s_%g" % (layer, factor))
    out["weights"][layer + ".weight"] = ((U * np.minimum(s, factor * s[0])) @ Vt).reshape(w.shape).astype(w.dtype)
    return out


def edit_spectral_floor(c: dict, layer: str, floor: float) -> dict:
    """Raise singular values below floor x the largest to that floor: rejuvenate collapsed directions."""
    w = c["weights"][layer + ".weight"]
    U, s, Vt = np.linalg.svd(_as_matrix(w), full_matrices=False)
    out = candidate(c["weights"], c["alpha"], c["steps"], "spectral_floor_%s_%g" % (layer, floor))
    out["weights"][layer + ".weight"] = ((U * np.maximum(s, floor * s[0])) @ Vt).reshape(w.shape).astype(w.dtype)
    return out


def edit_mirror_symmetrise(c: dict, blend: float) -> dict:
    """Blend the recurrent kernels towards their average over the 8 mirror images: a mirror-equivariant bulk update."""
    out = candidate(c["weights"], c["alpha"], c["steps"], "mirror_symmetrise_%g" % blend)
    for layer in ("rec1", "rec2"):
        w = c["weights"][layer + ".weight"]
        acc = np.zeros_like(w)
        for fx in (1, -1):
            for fy in (1, -1):
                for fz in (1, -1):
                    acc += w[:, ::fx, ::fy, ::fz, :]
        out["weights"][layer + ".weight"] = ((1 - blend) * w + blend * acc / 8.0).astype(w.dtype)
    return out


def edit_prune(c: dict, share: float) -> dict:
    """Sleep prune: zero the smallest-magnitude share of the recurrent kernel taps."""
    out = candidate(c["weights"], c["alpha"], c["steps"], "prune_%g" % share)
    for layer in ("rec1", "rec2"):
        w = c["weights"][layer + ".weight"]
        thr = np.quantile(np.abs(w), share)
        out["weights"][layer + ".weight"] = np.where(np.abs(w) >= thr, w, 0.0).astype(w.dtype)
    return out


def edit_graft_dead(c: dict, activity: np.ndarray, floor: float = 0.02) -> dict | None:
    """Channels whose hidden activity (rms over a probe batch) is below floor x the median get the weights of the most
    active channel at half strength. None when no channel is dead."""
    dead = np.nonzero(activity < floor * np.median(activity))[0]
    if len(dead) == 0:
        return None
    donor = int(np.argmax(activity))
    out = candidate(c["weights"], c["alpha"], c["steps"], "graft_dead_x%d" % len(dead))
    W = out["weights"]
    for d in dead:
        for layer in ("inp", "rec2"):                       # what writes the channel
            W[layer + ".weight"][d] = 0.5 * W[layer + ".weight"][donor]
            W[layer + ".bias"][d] = 0.5 * W[layer + ".bias"][donor]
        W["rec1.weight"][..., d] = 0.5 * W["rec1.weight"][..., donor]         # what reads it
        W["out.weight"][..., d] = 0.5 * W["out.weight"][..., donor]
    return out


def edit_output_bias(c: dict, delta: float) -> dict:
    """Shift the read-out bias: the same as moving the 0.5 decision threshold, without touching the bulk."""
    out = candidate(c["weights"], c["alpha"], c["steps"], "output_bias_%+g" % delta)
    out["weights"]["out.bias"] = (c["weights"]["out.bias"] + delta).astype(c["weights"]["out.bias"].dtype)
    return out


def edit_global_gain(c: dict, gain: float) -> dict:
    out = candidate(c["weights"], c["alpha"], c["steps"], "global_gain_%g" % gain)
    for k in ("glob.weight", "glob.bias"):
        out["weights"][k] = (c["weights"][k] * gain).astype(c["weights"][k].dtype)
    return out


def edit_settle(c: dict, alpha: float | None = None, steps: int | None = None) -> dict:
    a, s = c["alpha"] if alpha is None else alpha, c["steps"] if steps is None else steps
    return candidate(c["weights"], a, s, "settle_alpha_%g_steps_%d" % (a, s))


def edit_noise(c: dict, rel: float, seed: int) -> dict:
    """Negative control: an unverified random edit (Gaussian, rel x each tensor's rms)."""
    rng = np.random.default_rng(seed)
    out = candidate(c["weights"], c["alpha"], c["steps"], "random_noise_%g" % rel)
    for k, w in c["weights"].items():
        out["weights"][k] = (w + rel * float(np.sqrt(np.mean(w ** 2)) + 1e-12) * rng.normal(size=w.shape)).astype(w.dtype)
    return out


def propose(c: dict, diag: dict) -> list[dict]:
    """The gradient-free candidates for one round. Order is fixed; nothing here looks at a score."""
    out = [edit_spectral_cap(c, layer, f) for layer in ("rec1", "rec2") for f in (0.9, 0.75)]
    out += [edit_spectral_floor(c, layer, 0.05) for layer in ("rec1", "rec2")]
    out += [edit_mirror_symmetrise(c, b) for b in (0.25, 1.0)]
    out += [edit_prune(c, s) for s in (0.1, 0.3)]
    out += [edit_output_bias(c, d) for d in (-0.4, -0.2, 0.2, 0.4)]
    out += [edit_global_gain(c, g) for g in (0.5, 1.5)]
    out += [edit_settle(c, alpha=a) for a in (0.35, 0.65) if abs(a - c["alpha"]) > 1e-9]
    out += [edit_settle(c, steps=s) for s in (6, 10, 12) if s != c["steps"]]
    g = edit_graft_dead(c, np.array(diag["channel_activity_rms"]))
    return out + ([g] if g is not None else [])


# ----------------------------------------------------------------------------------------------------------
# Cadence (cadence-net 0.11.0, MIT) on Prime: shuffled-wiring control, contraction certificate, EP structure
# ----------------------------------------------------------------------------------------------------------
def _cadence():
    ie.cadence_pin(strict=True)                               # refuses anything but the MIT 0.11.0 pin
    import cadence as cd
    return cd


def kernel_connectome(w: np.ndarray):
    """A recurrent kernel (out, 3, 3, 3, in) as a Cadence connectome: one synapse per tap, from input channel i to
    the (output channel, tap) it feeds. Cadence sorts synapses, so each carries its index + 1 as its contact count;
    returns the connectome and the signed weights in index order."""
    cd = _cadence()
    out_c, in_c = w.shape[0], w.shape[-1]
    o, t, i = np.meshgrid(np.arange(out_c), np.arange(27), np.arange(in_c), indexing="ij")
    pre, post = i.ravel(), in_c + (o * 27 + t).ravel()
    conn = cd.Connectome(in_c + 27 * out_c, pre, post, np.arange(1, len(pre) + 1, dtype=np.float64), np.ones(len(pre)), label="prime_kernel")
    return conn, w.reshape(out_c, 27, in_c).ravel().astype(np.float64)


def edit_shuffled_wiring(c: dict, seed: int) -> dict:
    """Negative control (cd.shuffled): every recurrent synapse keeps its weight and its input channel and lands on a
    random (output channel, tap). Fan-out, signs and the weight histogram are those of Prime; the learned wiring is gone."""
    cd = _cadence()
    out = candidate(c["weights"], c["alpha"], c["steps"], "cadence_shuffled_wiring_seed_%d" % seed)
    for n, layer in enumerate(("rec1", "rec2")):
        w = c["weights"][layer + ".weight"]
        conn, eff = kernel_connectome(w)
        sh = cd.shuffled(conn, seed + n)
        in_c = w.shape[-1]
        k = sh.count.astype(np.int64) - 1                      # which synapse of Prime this is
        assert np.array_equal(sh.pre, k % in_c), "a shuffled synapse must keep its input channel"
        new = np.zeros((w.shape[0], 27, in_c))
        np.add.at(new, ((sh.post - in_c) // 27, (sh.post - in_c) % 27, sh.pre), eff[k])     # synapses that meet are summed, as Cadence sums parallel edges
        out["weights"][layer + ".weight"] = new.reshape(w.shape).astype(w.dtype)
    return out


def cadence_checks(c: dict) -> dict[str, Any]:
    """Prime's bulk recurrence h -> relu(rec1 h) -> rec2 -> tanh on a 3 x 3 x 3 voxel patch (the centre voxel has every
    tap, so its rows are the rows of the infinite grid), as Cadence brains.

    certificate: sup-norm contraction of h <- (1 - alpha) h + alpha tanh(rec2 relu(rec1 h) + glob mean h + input):
        rate = 1 - alpha (1 - L rho), rho = row_mass(rec1) x row_mass(rec2) + row_mass(glob), L = 1 (tanh and relu).
        The measurement loop through the read-out v is NOT in rho, so `certified` True would still not cover LISTEN.
    ep_structure: is the patch's free/free coupling symmetric (rec2 the transpose of rec1)? If not, the settle is not the
        descent of an energy and a +-beta contrast is not its gradient."""
    cd = _cadence()
    W = c["weights"]
    C = W["rec1.weight"].shape[0]
    vox = np.array([(i, j, k) for i in range(3) for j in range(3) for k in range(3)])
    pre, post, eff = {"rec1": [], "rec2": []}, {"rec1": [], "rec2": []}, {"rec1": [], "rec2": []}
    oi, ii = np.meshgrid(np.arange(C), np.arange(C), indexing="ij")
    for p_, pv in enumerate(vox):
        for d in vox:                                          # tap d reads voxel p + d - 1 (cross-correlation)
            q = pv + d - 1
            if (q < 0).any() or (q > 2).any():
                continue
            q_ = int(q[0] * 9 + q[1] * 3 + q[2])
            for layer, src, dst in (("rec1", 0, 27 * C), ("rec2", 27 * C, 0)):
                pre[layer].append(src + q_ * C + ii.ravel()); post[layer].append(dst + p_ * C + oi.ravel())
                eff[layer].append(W[layer + ".weight"][:, d[0], d[1], d[2], :].ravel())
    model = cd.NeuronModel(dt=float(c["alpha"]), slope=4.0, gain=1.0)

    def brain_of(layers: tuple, label: str):
        a, b = np.concatenate(sum((pre[l] for l in layers), [])), np.concatenate(sum((post[l] for l in layers), []))
        e = np.concatenate(sum((eff[l] for l in layers), [])).astype(np.float64)
        dense = np.zeros((54 * C, 54 * C))
        dense[b, a] = e                                        # each (post, pre) pair occurs once in the patch
        conn = cd.Connectome(54 * C, a, b, np.ones(len(a)), np.ones(len(a)), label=label)
        return cd.Brain(conn, model, efficacy=dense[conn.post, conn.pre])  # Cadence sorts synapses: weights follow its order

    mass = {layer: cd.certificate(brain_of((layer,), "prime_" + layer)).row_mass for layer in ("rec1", "rec2")}
    brain = brain_of(("rec1", "rec2"), "prime_bulk_patch")
    a = brain.connectome.pre
    eps = cd.ep_structure(brain)
    mass["glob"] = float(np.abs(W["glob.weight"]).sum(1).max())
    rho = mass["rec1"] * mass["rec2"] + mass["glob"]
    cert = cd.Certificate(row_mass=float(rho), lipschitz=1.0, dt=float(c["alpha"]), adaptation=False)
    return {"library": ie.cadence_pin(), "patch": "3 x 3 x 3 voxels, %d units, %d synapses" % (54 * C, len(a)), "row_mass": {k: float(v) for k, v in mass.items()},
            "composite_row_mass": float(rho), "certificate": cert.to_dict(), "ep_structure": eps.to_dict(),
            "reading": "certified False: contraction is not guaranteed by the weights, it is what the step ratios of the #75 receipt measure. compatible False: "
                       "Prime's settle is not an EP energy descent (it is trained by backpropagation through the settle)."}


# ----------------------------------------------------------------------------------------------------------
# lift collars on the cached r = 120 mm chamber (from #76, now judging what Prime reads)
# ----------------------------------------------------------------------------------------------------------
class LiftCollars:
    """Bead cluster -> chamber echo (+0.3 K state, the bench's noise) -> 43 kB adapter -> Prime LISTEN -> sites ->
    port volts (holo_equation.direct_port_strokes on the cached chamber) -> Gor'kov lift at the TRUE sites.

    Gated probes are the smallest clusters Prime reads at all (8 to 12 beads). The #76 probes of 1, 2 and 4 beads are
    scored too and reported as `below_read_floor`: Prime, trained on solids, returns nothing for them."""

    BOUND, MAX_SITES = 0.004, 24
    PROBES = {"cube_2mm_centre": [(i, j, k) for i in (6, 7) for j in (6, 7) for k in (6, 7)],
              "cube_2mm_offset": [(i, j, k) for i in (5, 6) for j in (5, 6) for k in (5, 6)],
              "bar_2x2x3": [(i, j, k) for i in (5, 6, 7) for j in (6, 7) for k in (6, 7)]}
    FLOOR_PROBES = {"one_site": [(6, 6, 6)], "pair_2mm_x": [(5, 6, 6), (7, 6, 6)], "tetrahedron_3mm": [(7, 7, 7), (7, 5, 5), (5, 7, 5), (5, 5, 7)]}

    def __init__(self, chambers: dict, chamber: str = ie.TEST_CHAMBER) -> None:
        from holo import goal_cadence as gc
        from holo import holo_equation as he
        self.he = he
        const = json.loads((REPO / "coordination/system_constants.json").read_text())
        self.rail = float(const["haptic_pzt"]["max_drive_v_peak_single_tone"])
        el = const["electrostatics_and_matter_loop"]
        self.ins31_static = bool(el["max_bead_charge_pc"] <= 0.2 and el["transport_charge_rule"] == "neutral_bound_counterparts_only")
        self.ch = he._load_chamber(CHAMBER_OPS)
        self.pts = pw.grid_points(N)
        self.grid_idx = gc.site_indices(self.ch["points"], self.pts)
        self.names = list(self.PROBES) + list(self.FLOOR_PROBES)
        self.gated = len(self.PROBES)
        self.sites = [sorted(i * N * N + j * N + k for i, j, k in v) for v in list(self.PROBES.values()) + list(self.FLOOR_PROBES.values())]
        occ = np.zeros((len(self.sites), V), np.float32)
        for r, sv in enumerate(self.sites):
            occ[r, sv] = 1.0
        names = list(chambers)
        c = chambers[chamber]
        x = ie.measure(occ, c["Sr"], c["sigma"], np.random.default_rng([SEED, 92]))
        g = occ.reshape(-1, N, N, N)
        self.batch = {"truth": g, "clamp": np.zeros_like(g), "mask": np.zeros_like(g), "z": (x @ c["adapter"]["A"].T).astype(np.float32),
                      "which": np.full(len(g), names.index(chamber)), "sensor": np.ones(len(g), np.float32), "goal": np.zeros((len(g), ie.N_GOAL), np.float32),
                      "goal_on": np.zeros((len(g), 1), np.float32), "hint": np.zeros_like(g)}
        self.cache: dict = {}
        self.ref = [self._score(sv, sv) for sv in self.sites]

    def _echo(self, sv: list) -> np.ndarray:
        return self.he.chamber_echo(self.ch, [int(self.grid_idx[i]) for i in sv], 0.5e-3)[0]

    def _score(self, rec: list, true: list) -> dict:
        key = tuple(rec)
        if key not in self.cache:
            self.cache[key] = self.he.direct_port_strokes(self.ch, self.pts[list(rec)], self.rail, n_strokes=1, bound_radius=self.BOUND)
        ts = self.he.truth_scores(self.ch, self.cache[key], self.pts[list(true)], bound_radius=self.BOUND)
        a, b = self._echo(rec), self._echo(true)
        return {"lift_over_weight": float(ts["weakest_lift_over_weight_at_rail"]), "parasitic": float(ts["parasitic_fraction_in_bound_ball"]),
                "echo_rel_err_32k": float(np.linalg.norm(a - b) / np.linalg.norm(b))}

    def check(self, model, cand: dict, ch_list: list) -> dict[str, Any]:
        est = np.array(ie.run_model(model, self.batch, ch_list, steps=cand["steps"])[0]).reshape(-1, V) > 0.5
        rows = []
        for r, name in enumerate(self.names):
            rec = [int(i) for i in np.nonzero(est[r])[0]]
            row = {"probe": name, "true_sites": len(self.sites[r]), "read_sites": len(rec), "exact": rec == self.sites[r], "reference_lift_over_weight": self.ref[r]["lift_over_weight"]}
            row.update(self._score(rec, self.sites[r]) if 0 < len(rec) <= self.MAX_SITES else {"lift_over_weight": 0.0, "parasitic": 1.0, "echo_rel_err_32k": 1.0})
            row["pass"] = bool(row["lift_over_weight"] >= 1.0 and row["echo_rel_err_32k"] <= 0.10 and self.ins31_static and row["parasitic"] <= max(0.02, self.ref[r]["parasitic"]) + 1e-9)
            rows.append(row)
        gated = rows[:self.gated]
        return {"collar_lift_min": float(min(r["lift_over_weight"] for r in gated)), "collar_pass_share": float(np.mean([r["pass"] for r in gated])),
                "rows": gated, "below_read_floor": rows[self.gated:], "rail_v": self.rail, "ins31_static_constants_ok": self.ins31_static}


# ----------------------------------------------------------------------------------------------------------
# benchmark and evaluation
# ----------------------------------------------------------------------------------------------------------
def site_assignment() -> np.ndarray:
    from holo.goal_cadence import site_points
    return np.argmin(((pw.grid_points(N)[:, None, :] - site_points()[None]) ** 2).sum(-1), axis=1)


def packet_bias(occ_bin: np.ndarray, near: np.ndarray) -> np.ndarray:
    """pw.site_bias for a batch (B, V): the HLEQ stroke each object would be sent as."""
    cnt = np.maximum(np.bincount(near, minlength=64), 1)
    frac = np.stack([np.bincount(near, weights=o, minlength=64) for o in occ_bin]) / cnt[None, :]
    m = frac.max(1, keepdims=True)
    return 0.8 * frac / np.where(m > 0, m, 1.0)


def make_bench(seed0: int, per_family: int, chambers: dict) -> dict[str, Any]:
    """A fixed benchmark: held-out objects, their measurements in every chamber state, and one masked-patch batch."""
    d = pw.dataset(pw.HELD_OUT_FAMILIES, per_family, seed0=seed0)
    occ = (d["grids"] > 0).astype(np.float32)
    flat = occ.reshape(len(occ), V)
    names = list(chambers)
    ch_list = [chambers[c] for c in names]
    listen = {}
    for ci, cname in enumerate(names):
        c = chambers[cname]
        x = ie.measure(flat, c["Sr"], c["sigma"], np.random.default_rng([seed0, ci]))
        listen[cname] = {"truth": occ, "clamp": np.zeros_like(occ), "mask": np.zeros_like(occ), "z": (x @ c["adapter"]["A"].T).astype(np.float32),
                         "which": np.full(len(occ), ci), "sensor": np.ones(len(occ), np.float32), "goal": np.zeros((len(occ), ie.N_GOAL), np.float32),
                         "goal_on": np.zeros((len(occ), 1), np.float32), "hint": np.zeros_like(occ)}
    masked = ie.make_batch(occ, np.random.default_rng([seed0, 99]), ch_list, "denoise")
    near = site_assignment()
    return {"occ": flat, "family": d["family"], "listen": listen, "masked": masked, "chambers": ch_list, "names": names, "near": near,
            "truth_packet": packet_bias(flat, near), "seed0": seed0}


def _net(model, b: dict, ch_list: list, steps: int) -> np.ndarray:
    res = []
    for i in range(0, len(b["truth"]), 128):
        res.append(np.array(ie.run_model(model, {k: v[i:i + 128] for k, v in b.items()}, ch_list, steps=steps)[0]).reshape(-1, V))
    return np.concatenate(res)


def _launch(model, batches: list[tuple[dict, int]], ch_list: list) -> list[np.ndarray]:
    """Every (batch, steps) queued as one lazy MLX graph and evaluated together: one launch instead of one per chunk."""
    import mlx.core as mx
    outs = [ie.run_model(model, {k: v[i:i + 128] for k, v in b.items()}, ch_list, steps=st)[0] for b, st in batches for i in range(0, len(b["truth"]), 128)]
    mx.eval(*outs)
    res, j = [], 0
    for b, _ in batches:
        n = -(-len(b["truth"]) // 128)
        res.append(np.concatenate([np.array(o).reshape(-1, V) for o in outs[j:j + n]])); j += n
    return res


def evaluate(model, cand: dict, bench: dict, collars: Any = None, commit_floor: float | None = None) -> dict[str, Any]:
    """All gate metrics of one candidate on one benchmark. Deterministic: the measurements and masks are part of the bench.

    commit_floor: the primary metric a candidate must reach to be committable (base + MIN_GAIN). Below it the candidate
    is returned after the LISTEN stage with early_reject True and the remaining metrics None: gate() rejects it on the
    primary alone, exactly as it would have with every metric computed."""
    t0 = time.time()
    set_candidate(model, cand)
    flat, ious, resid, pcos, per_fam = bench["occ"], {}, [], [], {}
    ests = _launch(model, [(b, cand["steps"]) for b in bench["listen"].values()], bench["chambers"])
    for (cname, b), est in zip(bench["listen"].items(), ests):
        binar = (est > 0.5).astype(np.float64)
        i_ = ie.iou(binar, flat)
        ious[cname] = float(i_.mean())
        ad = bench["chambers"][bench["names"].index(cname)]["adapter"]
        z = b["z"].astype(np.float64)
        resid.append(float(np.mean(np.linalg.norm(z - (binar @ ad["V"]) * ad["shrink"][None, :], axis=1) / (np.linalg.norm(z, axis=1) + 1e-12))))
        pk = packet_bias(binar, bench["near"])
        pcos.append(float(np.mean((pk * bench["truth_packet"]).sum(1) / (np.linalg.norm(pk, axis=1) * np.linalg.norm(bench["truth_packet"], axis=1) + 1e-12))))
        fams = np.array(bench["family"])
        for f in sorted(set(bench["family"])):
            per_fam.setdefault(f, []).append(float(i_[fams == f].mean()))
    out = {"listen_iou_mean": float(np.mean(list(ious.values()))), "listen_iou_min": float(min(ious.values())), "listen_iou_per_chamber": ious,
           "listen_iou_per_family": {f: float(np.mean(v)) for f, v in per_fam.items()}, "packet_cosine": float(np.mean(pcos)), "echo_residual": float(np.mean(resid))}
    if commit_floor is not None and not out["listen_iou_mean"] >= commit_floor:
        return dict(out, masked_hidden_iou=None, iou_32_steps=None, collar_lift_min=None, collar_pass_share=None, early_reject=True, seconds=round(time.time() - t0, 2))
    mid = bench["names"][1]
    sub = {k: v[:128] for k, v in bench["listen"][mid].items()}
    mb = bench["masked"]
    long_est, est = _launch(model, [(sub, 4 * cand["steps"]), (mb, cand["steps"])], bench["chambers"])
    long_iou = float(ie.iou(long_est, flat[:128]).mean())
    hid = (1 - mb["mask"]).reshape(len(flat), V) > 0.5
    eb, tb = (est > 0.5) & hid, (flat > 0.5) & hid
    out.update(masked_hidden_iou=float(((eb & tb).sum(1) / np.maximum((eb | tb).sum(1), 1)).mean()), iou_32_steps=long_iou, early_reject=False)
    if collars is not None:
        col = collars.check(model, cand, bench["chambers"])
        out.update(collar_lift_min=col["collar_lift_min"], collar_pass_share=col["collar_pass_share"], collars=col)
    return dict(out, seconds=round(time.time() - t0, 2))


def gate(base: dict, cand: dict, min_gain: float = MIN_GAIN, tol: float = TOLERANCE) -> dict[str, Any]:
    """Commit only on a real gain of the primary metric with nothing else getting worse. Metrics absent from either
    side are skipped (collars need the operator files); an early-rejected candidate fails on the primary alone."""
    reasons = []
    gain = cand[PRIMARY] - base[PRIMARY]
    if not np.isfinite(gain) or gain < min_gain:
        reasons.append("%s %+.4f < +%.3f" % (PRIMARY, gain, min_gain))
    if cand.get("early_reject"):
        return {"commit": False, "gain": float(gain), "reasons": reasons or ["%s below the commit floor" % PRIMARY]}
    have = lambda k: base.get(k) is not None and cand.get(k) is not None
    for k in HIGHER:
        if k != PRIMARY and have(k) and not cand[k] >= base[k] - tol:
            reasons.append("%s regressed %+.4f" % (k, cand[k] - base[k]))
    for k in LOWER:
        if have(k) and not cand[k] <= base[k] + tol:
            reasons.append("%s regressed %+.4f" % (k, cand[k] - base[k]))
    return {"commit": not reasons, "gain": float(gain), "reasons": reasons}


# ----------------------------------------------------------------------------------------------------------
# diagnosis
# ----------------------------------------------------------------------------------------------------------
def diagnose(model, cand: dict, bench: dict, metrics: dict) -> dict[str, Any]:
    """What the proposals are derived from: per-family error, singular spectra, hidden-channel activity, how far the
    recurrent kernels are from mirror symmetry, and how the read-out behaves under a mirror of a masked object."""
    set_candidate(model, cand)
    W = cand["weights"]
    spec = {}
    for layer in ("inp", "rec1", "rec2"):
        s = np.linalg.svd(_as_matrix(W[layer + ".weight"]), compute_uv=False)
        spec[layer] = {"largest": float(s[0]), "smallest": float(s[-1]), "condition": float(s[0] / max(s[-1], 1e-12)),
                       "effective_rank": float(np.exp(-np.sum((s / s.sum()) * np.log(s / s.sum() + 1e-12))))}
    mid = bench["names"][1]
    sub = {k: v[:128] for k, v in bench["listen"][mid].items()}
    ie.run_model(model, sub, bench["chambers"], steps=cand["steps"])
    h = np.array(model._last_h)
    act = np.sqrt((h ** 2).mean(axis=(0, 1, 2, 3)))
    asym = {}
    for layer in ("rec1", "rec2"):
        w = W[layer + ".weight"]
        acc = sum(w[:, ::fx, ::fy, ::fz, :] for fx in (1, -1) for fy in (1, -1) for fz in (1, -1)) / 8.0
        asym[layer] = float(np.linalg.norm(w - acc) / np.linalg.norm(w))
    # equivariance defect with no sensor (the chamber is not mirror-symmetric, the bulk prior should be): masked batch, mirrored in x
    mb = {k: v[:128] for k, v in bench["masked"].items()}
    flip = lambda a: np.concatenate([a[:, :1], a[:, :0:-1]], axis=1) if a.ndim == 4 else a      # mirror about the origin voxel (index 6)
    fb = dict(mb, clamp=flip(mb["clamp"]), mask=flip(mb["mask"]), truth=flip(mb["truth"]), hint=flip(mb["hint"]))
    a = _net(model, mb, bench["chambers"], cand["steps"]).reshape(-1, N, N, N)
    b = _net(model, fb, bench["chambers"], cand["steps"]).reshape(-1, N, N, N)
    return {"listen_iou_per_family": metrics["listen_iou_per_family"], "weakest_family": min(metrics["listen_iou_per_family"], key=metrics["listen_iou_per_family"].get),
            "singular_spectra": spec, "channel_activity_rms": [float(x) for x in act], "dead_channels": int((act < 0.02 * np.median(act)).sum()),
            "saturated_channels": int((act > 0.98).sum()), "kernel_mirror_asymmetry": asym,
            "mirror_equivariance_defect_masked_task": float(np.abs(flip(b) - a).mean() / (np.abs(a).mean() + 1e-12)),
            "stability_drop_8_to_32_steps": float(ie.iou(_net(model, sub, bench["chambers"], cand["steps"]), bench["occ"][:128]).mean() - metrics["iou_32_steps"])}


# ----------------------------------------------------------------------------------------------------------
# gradient candidates (the fast loop): short fine-tunes, judged by the same gate
# ----------------------------------------------------------------------------------------------------------
def finetune_candidate(model, c: dict, train_occ: np.ndarray, train_fam: list, chambers: list, tasks: tuple, iters: int, lr: float, name: str, seed: int) -> dict:
    set_candidate(model, c)
    ie.train(model, train_occ, chambers, iters=iters, lr=lr, log=None, seed=seed, tasks=tasks, families=train_fam if "refine" in tasks else None)
    return candidate(get_weights(model), c["alpha"], c["steps"], name)


# ----------------------------------------------------------------------------------------------------------
# the ratchet
# ----------------------------------------------------------------------------------------------------------
def ratchet(model, base: dict, bench: dict, extra_candidates: Any = None, max_rounds: int = 4, log: Any = print, collars: Any = None, early_reject: bool = True) -> dict[str, Any]:
    cur = base
    m_cur = evaluate(model, cur, bench, collars)
    rounds, history = [], [dict(m_cur, name="base", round=0)]
    for r in range(1, max_rounds + 1):
        diag = diagnose(model, cur, bench, m_cur)
        cands = propose(cur, diag) + (extra_candidates(cur, r) if extra_candidates else [])
        rows, best = [], None
        for c in cands:
            m = evaluate(model, c, bench, collars, commit_floor=m_cur[PRIMARY] + MIN_GAIN if early_reject else None)
            verdict = gate(m_cur, m)
            rows.append({"name": c["name"], "commit_allowed": verdict["commit"], "gain": verdict["gain"], "reasons": verdict["reasons"],
                         **{k: m.get(k) for k in HIGHER + LOWER}, "early_reject": m["early_reject"], "seconds": m["seconds"]})
            if verdict["commit"] and (best is None or verdict["gain"] > best[2]["gain"]):
                best = (c, m, verdict)
        rounds.append({"round": r, "diagnosis": {k: v for k, v in diag.items() if k != "channel_activity_rms"}, "candidates": rows,
                       "committed": best[0]["name"] if best else None})
        passed = [x["name"] for x in rows if x["commit_allowed"]]
        log("round %d: %d candidates, %d pass the gate %s -> %s" % (r, len(rows), len(passed), passed[:4], "commit %s (%+.4f)" % (best[0]["name"], best[2]["gain"]) if best else "nothing to commit, stop"))
        if best is None:
            break
        cur, m_cur = best[0], best[1]
        history.append(dict(m_cur, name=cur["name"], round=r))
    mono = all(history[i + 1][PRIMARY] > history[i][PRIMARY] for i in range(len(history) - 1))
    return {"final": cur, "final_metrics": m_cur, "rounds": rounds, "history": [{k: h.get(k) for k in ("name", "round") + HIGHER + LOWER} for h in history],
            "monotonic": mono, "commits": [h["name"] for h in history[1:]]}


def run(quick: bool = False, log: Any = print, out_path: str | Path | None = None) -> dict[str, Any]:
    import mlx.core as mx

    t_start = time.time()
    mx.random.seed(SEED)
    data = ie.family_sets(120 if quick else 1500, 8)
    chambers = ie.load_chambers(data["train"][::10])
    train_ch = [chambers[c] for c in ie.TRAIN_CHAMBERS]
    per = 16 if quick else 64
    gate_bench, audit_bench = make_bench(GATE_SEED0, per, chambers), make_bench(AUDIT_SEED0, per, chambers)
    model = ie.build_model()
    ie.load_weights(model)
    mx.eval(model.parameters())
    base = candidate(get_weights(model), 0.5, 8, "base")
    collars = LiftCollars(chambers)
    evaluate(model, base, gate_bench, collars)                                          # warm-up: kernels compiled, collar drives cached
    m0 = evaluate(model, base, gate_bench, collars)
    t_full = float(np.median([evaluate(model, base, gate_bench, collars)["seconds"] for _ in range(3)]))
    t_early = float(np.median([evaluate(model, base, gate_bench, collars, commit_floor=2.0)["seconds"] for _ in range(3)]))
    cad_base = cadence_checks(base)
    log("gate set: %d held-out objects; base %s (full evaluation %.2f s, early reject %.2f s)" % (len(gate_bench["occ"]), {k: round(m0[k], 3) for k in HIGHER + LOWER}, t_full, t_early))
    log("collars (Prime reading -> drive -> lift at the true sites): %s; below the read floor: %s" % (
        [(r["probe"], r["read_sites"], round(r["lift_over_weight"], 2), r["pass"]) for r in m0["collars"]["rows"]],
        [(r["probe"], r["read_sites"]) for r in m0["collars"]["below_read_floor"]]))
    log("Cadence %s: composite row mass %.2f, certified %s; EP free asymmetry %.3f, compatible %s" % (
        cad_base["library"]["installed_version"], cad_base["composite_row_mass"], cad_base["certificate"]["certified"], cad_base["ep_structure"]["free_asymmetry"], cad_base["ep_structure"]["compatible"]))

    ft_iters = (20, 30) if quick else (200, 400)

    def extras(cur: dict, rnd: int) -> list[dict]:
        out = [edit_noise(cur, 0.05, SEED + rnd), edit_shuffled_wiring(cur, SEED + rnd)]   # controls: unverified random edit; Prime's weights on shuffled wiring (cd.shuffled)
        if rnd == 1:
            out.append(finetune_candidate(model, cur, data["train"], data["train_family"], train_ch, ("listen", "denoise"), ft_iters[0], 3e-4,
                                          "finetune_listen_denoise_%d_steps" % ft_iters[0], SEED + 10))
            out.append(finetune_candidate(model, cur, data["train"], data["train_family"], train_ch, ("listen", "denoise", "refine"), ft_iters[1], 1e-3,
                                          "ie2_replay_finetune_with_refine_%d_steps" % ft_iters[1], SEED + 100))   # the fine-tune task #80 rolled back
        return out

    res = ratchet(model, base, gate_bench, extra_candidates=extras, max_rounds=2 if quick else 4, log=log, collars=collars)
    final = res["final"]
    a_base, a_final = evaluate(model, base, audit_bench, collars), evaluate(model, final, audit_bench, collars)
    cad_final = cadence_checks(final) if res["commits"] else cad_base
    audit = {"base": {k: a_base[k] for k in HIGHER + LOWER}, "final": {k: a_final[k] for k in HIGHER + LOWER}, "verdict_on_audit": gate(a_base, a_final, min_gain=0.0),
             "listen_iou_per_chamber": {"base": a_base["listen_iou_per_chamber"], "final": a_final["listen_iou_per_chamber"]},
             "listen_iou_per_family": {"base": a_base["listen_iou_per_family"], "final": a_final["listen_iou_per_family"]}}
    log("audit set: base %s" % {k: round(a_base[k], 3) for k in HIGHER + LOWER})
    log("audit set: final %s  (commits: %s)" % ({k: round(a_final[k], 3) for k in HIGHER + LOWER}, res["commits"]))
    if res["commits"] and not quick:
        np.savez_compressed(OUT_WEIGHTS, **final["weights"])
    all_rows = [dict(c, round=r["round"]) for r in res["rounds"] for c in r["candidates"]]
    controls = [c for c in all_rows if c["name"].startswith(("random_noise", "ie2_replay", "cadence_shuffled"))]
    secs = [c["seconds"] for c in all_rows]
    receipt = {
        "receipt": "inner_eye_surgeon", "task": 92, "continues_task": 83, "insight": "INS-41", "model": "Prime (based on Cadence)", "status": "SIMULATED", "generated_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "base_weights": {"file": ie.WEIGHTS.name, "sha256": hashlib.sha256(ie.WEIGHTS.read_bytes()).hexdigest(), "alpha": 0.5, "steps": 8},
        "sets": {"gate": {"families": list(pw.HELD_OUT_FAMILIES), "seed0": GATE_SEED0, "objects": int(len(gate_bench["occ"]))},
                 "audit": {"families": list(pw.HELD_OUT_FAMILIES), "seed0": AUDIT_SEED0, "objects": int(len(audit_bench["occ"]))},
                 "note": "edits are selected on held-out families (gate seeds); audit seeds are scored once at the end"},
        "gate_rule": {"primary": PRIMARY, "min_gain": MIN_GAIN, "tolerance": TOLERANCE, "higher_is_better": list(HIGHER), "lower_is_better": list(LOWER)},
        "gate_seconds": {"full_evaluation_median_of_3": t_full, "early_reject_median_of_3": t_early, "mean_per_candidate_in_this_ratchet": float(np.mean(secs)) if secs else None,
                         "max_per_candidate_in_this_ratchet": float(np.max(secs)) if secs else None, "early_rejected_share": float(np.mean([c["early_reject"] for c in all_rows])) if all_rows else None,
                         "task_83_seconds": 5.01, "target_seconds": 1.5, "spec_budget_seconds": 2.0,
                         "note": "settle is conv3d-bound (about 35 us per object-convolution on this GPU; fp16 and matmul forms were not faster). The full evaluation "
                                 "computes the same %d object-steps as #83 in fewer launches; the mean is lower because a candidate that cannot reach the commit floor stops after LISTEN" % (
                                     (3 * len(gate_bench["occ"]) + len(gate_bench["occ"])) * 8 + 128 * 32)},
        "lift_collars": {"base": m0["collars"], "final": res["final_metrics"].get("collars"), "chamber_ops": CHAMBER_OPS.name,
                         "rule": "no regression of collar_lift_min and collar_pass_share (Prime reads occupancy; the collar judges the drive compiled from the reading)"},
        "cadence": {"base": cad_base, "final": cad_final, "shuffled_control": "cadence_shuffled_wiring_* in controls: cd.shuffled on the recurrent kernels' synapse graph"},
        "ratchet": {"commits": res["commits"], "monotonic": res["monotonic"], "history": res["history"], "rounds": res["rounds"]},
        "controls": controls,
        "candidates_total": len(all_rows), "candidates_passing_gate": int(sum(c["commit_allowed"] for c in all_rows)),
        "audit": audit,
        "result_weights": {"file": OUT_WEIGHTS.name if (res["commits"] and not quick) else None, "alpha": final["alpha"], "steps": final["steps"],
                           "note": "weights of record (inner_eye_weights.npz) are not changed by this run"},
        "limits": ["edits come from fixed rules, not from a model inspecting itself", "selection happens on the held-out families; a fifth family was not tested",
                   "lift collars use clusters of 8 to 12 beads: Prime returns nothing for the 1, 2 and 4 bead probes of #76 (below_read_floor)",
                   "the contraction certificate covers the bulk recurrence only, not the measurement loop", "one run, one seed", "same physics limits as holo/inner_eye.py"],
        "seconds": round(time.time() - t_start, 1),
    }
    out = RECEIPT if out_path is None else Path(out_path)
    out.write_text(json.dumps(receipt, indent=1))
    log("controls: %s" % [(c["name"], c["commit_allowed"], round(c["gain"], 4)) for c in controls])
    log("wrote %s (%.0f s)" % (out, time.time() - t_start))
    return receipt


# ----------------------------------------------------------------------------------------------------------
# U0-SELF-PHASE-INSERT: program codec, axis model (#76) and the all-mode 3D check (#92). SciPy; run under python3.
# ----------------------------------------------------------------------------------------------------------
SHIM = dict(disc_r=0.020, seat_r0=0.017, seat_r1=0.023, seat_top=0.0065, base_top=0.0078, n_rings=10, ring_w=0.002, quantum=5e-5, max_relief=1.0e-3, tol=0.15e-3)
SHIM_SPECIES = ("eps_foam_30", "pcl_1145", "Al")


def encode_shim(units: list, species: int = 1) -> bytes:
    """'U0PS' v1: diameter and base in 0.05 mm units, ring width in 0.05 mm units, n rings, relief per ring (0.05 mm units), species, crc32."""
    body = b"U0PS" + struct.pack("<BHHBBB", 1, int(round(2 * SHIM["disc_r"] / 5e-5)), int(round(1.2e-3 / 5e-5)), int(round(SHIM["ring_w"] / 5e-5)), len(units), species)
    body += bytes(int(u) for u in units)
    return body + struct.pack("<I", zlib.crc32(body))


def decode_shim(b: bytes) -> dict:
    if b[:4] != b"U0PS" or zlib.crc32(b[:-4]) != struct.unpack("<I", b[-4:])[0]:
        raise ValueError("bad U0PS program")
    ver, dia, base, rw, n, sp = struct.unpack("<BHHBBB", b[4:12])
    units = list(b[12:12 + n])
    return {"version": ver, "diameter_mm": dia * 0.05, "base_mm": base * 0.05, "ring_width_mm": rw * 0.05, "species": SHIM_SPECIES[sp - 1], "relief_units": units,
            "rings_mm": [{"r0": q * rw * 0.05, "r1": (q + 1) * rw * 0.05, "z0": 0.0, "z1": round(base * 0.05 + u * 0.05, 3)} for q, u in enumerate(units)]}


class ShimChamber:
    """The closed r = 120 mm chamber with an axisymmetric raised mirror on the lower wafer, on duct modes.

    The lower end wall reflects mode j into mode i with  R_ij = r delta_ij + (2 pi / norm_i) int J_m(k_i s) J_m(k_j s)
    [r_s e^{-i (kz_i + kz_j) h(s)} - r] s ds  over the insert footprint (Kirchhoff raised mirror, propagating modes only),
    and the wafer does not radiate under the footprint. An axisymmetric insert does not mix azimuthal orders m, so the
    solve is one small dense block per m.

    points None: the #76 axis model, orders |m| <= 1, fields on the axis around mid-gap (operators / lift_form / best_lift).
    points (N, 3): every order of the solid-FEM face velocity is kept and field() returns H, gradH, dz_gradH at those
    points (mid-gap frame), the shapes of the cached operator file, so holo_equation scores an insert in 3D."""

    def __init__(self, log: Any = print, points: np.ndarray | None = None, tones: Any = None, delta: float = 5.0e-5) -> None:
        from scipy.special import jv
        sys.path.insert(0, str(REPO / "holo/fem"))
        import chamber_closed as cc
        from holo import chamber_ops as co
        from holo import holo_equation as he
        self.cc, self.jv, self.he, self.d = cc, jv, he, float(delta)
        z, ops = np.load(FACE), np.load(CHAMBER_OPS)
        self.gap, self.radius, self.refl, self.c = float(ops["gap"]), float(ops["radius"]), float(ops["reflection"]), float(ops["sound_speed"])
        xy, V, freqs = co._face_inputs(z)
        self.tone_ids = list(range(len(freqs))) if tones is None else [int(t) for t in tones]
        self.freqs = [freqs[t] for t in self.tone_ids]
        self.all_modes = points is not None
        if self.all_modes:
            pts = np.asarray(points, dtype=np.float64).reshape(-1, 3)
            self.uq, self.inv = np.unique(np.round(pts[:, :2], 9), axis=0, return_inverse=True)
            self.zs, self.zinv = np.unique(np.round(pts[:, 2], 9), return_inverse=True)
            self.inv, self.zinv, self.n_pts = np.asarray(self.inv).ravel(), np.asarray(self.zinv).ravel(), len(pts)
            d = self.d
            sten = np.concatenate([self.uq, self.uq + [d, 0], self.uq - [d, 0], self.uq + [0, d], self.uq - [0, d]])
        else:
            sten = np.zeros((1, 2))
        rl = np.hypot(xy["lower"][:, 0], xy["lower"][:, 1])
        keep = {"bare": np.ones_like(rl), "seat": ((rl < SHIM["seat_r0"]) | (rl > SHIM["seat_r1"])).astype(float), "disc": (rl > SHIM["seat_r1"]).astype(float)}
        self.src = {"bare": slice(0, 6), "seat": slice(6, 12), "disc": slice(12, 18)}
        r_src = co._geometry()["r_src"]
        self.tones = []
        for t in self.tone_ids:
            f, t0 = freqs[t], time.time()
            Vt = {"lower": np.concatenate([V[t]["lower"] * keep[k][:, None] for k in ("bare", "seat", "disc")], axis=1), "upper": V[t]["upper"]}
            ch = cc.Chamber(xy, Vt, self.radius, r_src, f, sten)
            blocks = []
            for mo, kmn, coef, basis in ch.modes:
                if self.all_modes or abs(mo) <= 1:
                    zz = kmn * self.radius
                    with np.errstate(divide="ignore", invalid="ignore"):
                        norm = math.pi * self.radius ** 2 * np.where(zz > 0, (1 - (abs(mo) / np.maximum(zz, 1e-30)) ** 2) * jv(abs(mo), zz) ** 2, 1.0)
                    blocks.append((mo, kmn, coef, norm, basis if self.all_modes else None))
            self.tones.append(blocks)
            if log:
                log("  %6.0f Hz: %d duct modes projected, %d kept (%d azimuthal blocks), %.0f s" % (f, ch.n_modes, sum(len(b[1]) for b in blocks), len(blocks), time.time() - t0))
        self.s = (np.arange(460) + 0.5) * SHIM["seat_r1"] / 460
        self.ds = SHIM["seat_r1"] / 460
        self.zrel = np.arange(-3.0e-3, 1.0e-3 + 1e-9, 5e-5)
        self.col = (self.zrel >= -2.1e-3 - 1e-9) & (self.zrel <= 1e-9)
        self.alpha, self.beta, self.rho_p = he.gorkov_constants(self.freqs, "eps_foam_30", self.c)
        self._jcache: dict = {}
        self._bare_term: dict = {}
        self.rail = float(json.loads((REPO / "coordination/system_constants.json").read_text())["haptic_pzt"]["max_drive_v_peak_single_tone"])

    def height(self, config: str, relief: np.ndarray | None = None) -> np.ndarray | None:
        """Mirror height above the wafer along the footprint radius; NaN where the wafer itself is seen."""
        if config == "bare":
            return None
        h = np.full(len(self.s), np.nan)
        h[self.s >= SHIM["seat_r0"]] = SHIM["seat_top"]
        if config == "disc":
            q = np.minimum((self.s / SHIM["ring_w"]).astype(int), SHIM["n_rings"] - 1)
            inside = self.s < SHIM["disc_r"]
            h[inside] = SHIM["base_top"] + np.asarray(relief, dtype=np.float64)[q[inside]]
        return h

    def _waves(self, t: int, config: str, relief: Any = None, r_shim: float | None = None):
        """Per azimuthal block: (m, k_mn, kz, A, B), the up- and down-going amplitudes (n, 12) per volt."""
        f, L, r = self.freqs[t], self.gap, self.refl
        rs = r if r_shim is None else r_shim
        w = 2 * math.pi * f
        k = w / self.c + 1j * self.cc.ALPHA_AIR * f ** 2
        h = self.height(config, relief)
        cols = list(range(*self.src[config].indices(18))) + list(range(18, 24))
        seen = None if h is None else np.isfinite(h)
        wq = None if h is None else (self.s * self.ds * seen)[:, None]
        cache = self._jcache.setdefault(t, {})
        for bi, (mo, kmn, coef, norm, basis) in enumerate(self.tones[t]):
            kz = np.sqrt(k * k - kmn ** 2 + 0j)
            kz = np.where(kz.imag < 0, -kz, kz)
            S = self.cc.RHO * w * coef[:, cols] / kz[:, None]
            S0, SL = S.copy(), S.copy()
            S0[:, 6:] = 0; SL[:, :6] = 0
            e = np.exp(1j * kz * L)
            Rm = r * np.eye(len(kmn), dtype=np.complex128)
            if h is not None:
                if bi not in cache:                            # relief-independent: Bessel profiles under the footprint
                    prop = kz.real > np.abs(kz.imag)
                    cache[bi] = self.jv(abs(mo), np.outer(self.s, kmn)) * prop[None, :]
                J = cache[bi]
                key = (bi, config)
                if key not in self._bare_term:                 # r J^T W J over the seen footprint: depends on the configuration only
                    self._bare_term[key] = (2 * math.pi / norm)[:, None] * (r * (J * wq).T @ J)
                Jd = J * np.exp(-1j * np.outer(np.where(seen, h, 0.0), kz))
                Rm = Rm + (2 * math.pi / norm)[:, None] * (rs * (Jd * wq).T @ Jd) - self._bare_term[key]
            A = np.linalg.solve(np.eye(len(kmn)) - r * Rm * (e * e)[None, :], S0 + Rm @ (e[:, None] * SL))
            yield mo, kmn, kz, A, SL + r * e[:, None] * A, basis

    def operators(self, t: int, config: str, relief: Any = None, r_shim: float | None = None) -> dict:
        """Axis model: P, Gx, Gy, Gz (n_z, 12) on the axis around mid-gap, Pa/V and Pa/m/V, for one tone."""
        z = 0.5 * self.gap + self.zrel
        out = {q: np.zeros((len(z), 12), dtype=np.complex128) for q in ("P", "Gx", "Gy", "Gz")}
        for mo, kmn, kz, A, B, _ in self._waves(t, config, relief, r_shim):
            if abs(mo) > 1:
                continue
            up, dn = np.exp(1j * np.outer(z, kz)), np.exp(1j * np.outer(self.gap - z, kz))
            if mo == 0:
                out["P"] += up @ A + dn @ B
                out["Gz"] += (up * (1j * kz)[None, :]) @ A - (dn * (1j * kz)[None, :]) @ B
            else:
                g = (up * (0.5 * kmn)[None, :]) @ A + (dn * (0.5 * kmn)[None, :]) @ B
                out["Gx"] += g
                out["Gy"] += 1j * np.sign(mo) * g
        return out

    def field(self, t: int, config: str, relief: Any = None, r_shim: float | None = None) -> dict:
        """All-mode field at the points given to the constructor: H (12, N), gradH and dz_gradH (3, 12, N) for one tone.
        x and y derivatives by central differences over 2 x 50 um (as the cached file), z derivatives analytic."""
        assert self.all_modes, "construct with points for the 3D field"
        n_u, zz = len(self.uq), 0.5 * self.gap + self.zs
        P = np.zeros((len(zz), 5 * n_u, 12), dtype=np.complex128)
        Pz, Pzz = np.zeros_like(P), np.zeros((len(zz), n_u, 12), dtype=np.complex128)
        for mo, kmn, kz, A, B, basis in self._waves(t, config, relief, r_shim):
            up, dn = np.exp(1j * np.outer(zz, kz))[:, :, None] * A[None], np.exp(1j * np.outer(self.gap - zz, kz))[:, :, None] * B[None]
            ikz = (1j * kz)[None, :, None]
            P += basis @ (up + dn)
            Pz += basis @ (ikz * (up - dn))
            Pzz += basis[:n_u] @ (ikz * ikz * (up + dn))
        part = lambda X, k: X[:, k * n_u:(k + 1) * n_u]
        d = self.d
        q = {"H": part(P, 0), "gx": (part(P, 1) - part(P, 2)) / (2 * d), "gy": (part(P, 3) - part(P, 4)) / (2 * d), "gz": part(Pz, 0),
             "zx": (part(Pz, 1) - part(Pz, 2)) / (2 * d), "zy": (part(Pz, 3) - part(Pz, 4)) / (2 * d), "zz": Pzz}
        at = lambda X: X[self.zinv, self.inv].T                                # (12, N) in the order of the points
        return {"H": at(q["H"]), "gradH": np.stack([at(q["gx"]), at(q["gy"]), at(q["gz"])]), "dz_gradH": np.stack([at(q["zx"]), at(q["zy"]), at(q["zz"])])}

    def chamber(self, config: str, relief: Any = None, r_shim: float | None = None, points: np.ndarray | None = None) -> dict:
        """A chamber dict for holo_equation.truth_scores / direct_port_strokes with this insert on the lower wafer."""
        fl = [self.field(t, config, relief, r_shim) for t in range(len(self.freqs))]
        return {"H": np.stack([f["H"] for f in fl]), "gradH": np.stack([f["gradH"] for f in fl], axis=1), "dz_gradH": np.stack([f["dz_gradH"] for f in fl], axis=1),
                "points": points, "frequencies": list(self.freqs), "sound_speed": self.c, "ports": 12, "file": "ShimChamber(%s)" % config, "pzt": "O16x0.4"}

    def lift_form(self, op: dict, t: int) -> np.ndarray:
        """Hermitian forms Q (n_z, 12, 12) with lift / weight = u^H Q u on the axis."""
        U = self.alpha * np.einsum("zp,zq->zpq", op["P"].conj(), op["P"])
        for q in ("Gx", "Gy", "Gz"):
            U = U - self.beta[t] * np.einsum("zp,zq->zpq", op[q].conj(), op[q])
        return -np.gradient(U, self.zrel, axis=0) / (self.rho_p * self.he.G_ACCEL)

    def best_lift(self, Q: np.ndarray, sweeps: int = 2) -> tuple[float, np.ndarray]:
        """Largest lift / weight on the 2 mm column under the centre site with every port at the rail (phase-only drive)."""
        best, ubest = -np.inf, None
        ph = np.exp(2j * math.pi * np.arange(16) / 16)
        for i in np.nonzero(self.col)[0][::6]:
            Qi = 0.5 * (Q[i] + Q[i].conj().T)
            _, vec = np.linalg.eigh(Qi)
            u = np.exp(1j * np.angle(vec[:, -1]))
            for _ in range(sweeps):
                for p in range(12):
                    rest = Qi[p] @ u - Qi[p, p] * u[p]
                    u[p] = ph[np.argmax(np.real(np.conj(ph) * rest))]
            val = float(np.real(u.conj() @ Qi @ u)) * self.rail ** 2
            if val > best:
                best, ubest = val, u * self.rail
        return best, ubest

    def score(self, relief_units: Any, t: int = -1, config: str = "disc", r_shim: Any = None, dh: Any = None) -> float:
        rel = np.asarray(relief_units, dtype=np.float64) * SHIM["quantum"] + (0.0 if dh is None else dh)
        return self.best_lift(self.lift_form(self.operators(t, config, rel, r_shim), t))[0]


PROBES_3D = {"centre_site": [(0, 0, 0)], "pair_2mm_x": [(-1e-3, 0, 0), (1e-3, 0, 0)], "tetrahedron_3mm": [(1e-3, 1e-3, 1e-3), (1e-3, -1e-3, -1e-3), (-1e-3, 1e-3, -1e-3), (-1e-3, -1e-3, 1e-3)],
             "cube_2mm": [(i * 1e-3, j * 1e-3, k * 1e-3) for i in (0, 1) for j in (0, 1) for k in (0, 1)],
             "off_axis_4mm": [(4e-3, 0, 0)], "off_axis_diag_4mm": [(3e-3, 3e-3, 2e-3)]}


def phase_only_column_lift(ch: dict, col: np.ndarray, rail: float, t: int = 0) -> float:
    """The #76 figure: every port at the rail, phase only, best lift / weight over the points `col` (a column under a site)."""
    from holo import holo_equation as he
    alpha, beta, rho_p = he.gorkov_constants(ch["frequencies"], "eps_foam_30", ch["sound_speed"])
    best = -np.inf
    ph = np.exp(2j * math.pi * np.arange(16) / 16)
    for i in col:
        p, g, zg = ch["H"][t][:, i], ch["gradH"][:, t, :, i], ch["dz_gradH"][:, t, :, i]
        Q = alpha * (np.outer(p.conj(), g[2]) + np.outer(g[2].conj(), p)) - beta[t] * sum(np.outer(g[a].conj(), zg[a]) + np.outer(zg[a].conj(), g[a]) for a in range(3))
        Q = -0.5 * (Q + Q.conj().T) / (rho_p * he.G_ACCEL)
        u = np.exp(1j * np.angle(np.linalg.eigh(Q)[1][:, -1]))
        for _ in range(2):
            for q in range(12):
                rest = Q[q] @ u - Q[q, q] * u[q]
                u[q] = ph[np.argmax(np.real(np.conj(ph) * rest))]
        best = max(best, float(np.real(u.conj() @ Q @ u)) * rail ** 2)
    return best


def score_3d(ch: dict, pts: np.ndarray, rail: float) -> dict[str, Any]:
    """#92 scores of one configuration on the full cached grid: S-HE3 direct solve + truth_scores per probe, and the
    phase-only axis figure of #76 on the 2 mm column under the centre."""
    from holo import holo_equation as he
    out = {}
    for name, tg in PROBES_3D.items():
        tg = np.array(tg)
        u = he.direct_port_strokes(ch, tg, rail, n_strokes=1, bound_radius=0.004)
        ts = he.truth_scores(ch, u, tg, bound_radius=0.004)
        out[name] = {"weakest_lift_over_weight_at_rail": float(ts["weakest_lift_over_weight_at_rail"]), "parasitic_fraction_in_bound_ball": float(ts["parasitic_fraction_in_bound_ball"]),
                     "targets_grid_minimum_fraction": float(ts["targets_grid_minimum_fraction"])}
    ax = np.nonzero((np.abs(pts[:, 0]) < 1e-9) & (np.abs(pts[:, 1]) < 1e-9) & (pts[:, 2] <= 1e-9) & (pts[:, 2] >= -2.1e-3))[0]
    out["axis_phase_only_best_lift"] = phase_only_column_lift(ch, ax, rail)
    return out


SEARCH_SITES_M = ((0.0, 0.0, 0.0), (2e-3, 0.0, 0.0), (0.0, 0.0, 3e-3), (4e-3, 0.0, 0.0), (0.0, -4e-3, 0.0), (3e-3, 3e-3, 2e-3), (-3e-3, -3e-3, -2e-3))


def reopt_u0ps(quick: bool = False, log: Any = print) -> dict[str, Any]:
    """Task #100: re-optimise the U0PS relief on the 3D off-axis objective, then verify the winner on the full grid.

    Search objective (fast: the all-mode chamber on the 2 mm columns under 7 sites, 0.3 s per configuration): for each
    site the phase-only best lift with the insert over the same figure for the bare wafer; per site the 25th percentile
    over shared +-0.15 mm thickness draws; the objective is the WORST site. One ring at a time, +-0.40 / +-0.15 / +-0.05 mm,
    committed only on a strict gain (the #76 move set), from U0PS-1, flat, full relief, the CAD example and random starts.
    Verify-Before-Commit: the best two reliefs are scored as in #92 (S-HE3 direct solve on all 5577 points, 16 draws).
    PASS only if the p10 lift beats the bare wafer on every #92 probe, off-axis ones included; otherwise RETIRE."""
    from holo import holo_equation as he
    t_start = time.time()
    ops = np.load(CHAMBER_OPS)
    t160 = int(np.argmin(np.abs(ops["frequencies"] - 160000.0)))
    nr, umax = SHIM["n_rings"], int(round(SHIM["max_relief"] / SHIM["quantum"]))
    zl = np.round(np.arange(0.0, -2.01e-3, -0.25e-3), 6)
    cols = np.array([(x, y, z + dz) for x, y, z in SEARCH_SITES_M for dz in zl])
    fast = ShimChamber(log, points=cols, tones=[t160])
    per = len(zl)
    rel = lambda u, dh=None: np.asarray(u, dtype=np.float64) * SHIM["quantum"] + (0.0 if dh is None else dh)

    def site_lifts(config: str, relief: Any = None) -> np.ndarray:
        ch = fast.chamber(config, relief, points=cols)
        return np.array([phase_only_column_lift(ch, np.arange(k * per, (k + 1) * per), fast.rail) for k in range(len(SEARCH_SITES_M))])

    t0 = time.time()
    bare = site_lifts("bare")
    log("  bare wafer, phase-only lift per search site: %s (%.1f s after the Bessel cache)" % (np.round(bare, 2).tolist(), time.time() - t0))
    n_mc = 3 if quick else 4
    dh = np.random.default_rng(10001).uniform(-SHIM["tol"], SHIM["tol"], (n_mc, nr))
    memo: dict = {}

    def robust(units) -> tuple[float, np.ndarray]:
        key = tuple(int(u) for u in units)
        if key not in memo:
            r = np.array([site_lifts("disc", rel(key, d)) / bare for d in dh])        # (draws, sites)
            q = np.quantile(r, 0.25, axis=0)
            memo[key] = (float(np.log(max(q.min(), 1e-9))), q)
        return memo[key]

    rng = np.random.default_rng(10002)
    u0ps1 = decode_shim(bytes.fromhex(U0PS_1_HEX))["relief_units"]
    starts = [list(u0ps1), [0] * nr, [umax] * nr, [0, 0, 0, 16, 16, 16, 0, 8, 8, 0]] + [list(rng.integers(0, umax + 1, nr)) for _ in range(2 if quick else 6)]
    trails = []
    for start in starts[:3 if quick else len(starts)]:
        cur, (cur_s, _) = list(start), robust(start)
        commits = 0
        for _sweep in range(1 if quick else 3):
            moved = False
            for q in rng.permutation(nr):
                for step in (8, -8, 3, -3, 1, -1):
                    cand = list(cur); cand[q] = int(np.clip(cand[q] + step, 0, umax))
                    if cand == cur:
                        continue
                    sc_, _ = robust(cand)
                    if sc_ > cur_s:
                        cur, cur_s, moved, commits = cand, sc_, True, commits + 1
            if not moved:
                break
        q = robust(cur)[1]
        trails.append({"start": [int(u) for u in start], "end": [int(u) for u in cur], "commits": commits, "worst_site_p25_ratio": float(math.exp(cur_s)),
                       "p25_ratio_per_site": dict(zip(["%+.0f,%+.0f,%+.0f mm" % tuple(1e3 * np.array(s_)) for s_ in SEARCH_SITES_M], np.round(q, 3).tolist()))})
        log("  search from %s -> %s worst-site p25 lift ratio %.3f (%d commits, %d configurations so far, %.0f s)" % (start, cur, math.exp(cur_s), commits, len(memo), time.time() - t_start))
    ranked = sorted({tuple(t["end"]) for t in trails}, key=lambda u: -robust(u)[0])
    uniq = []
    for u in ranked:
        if all(np.abs(np.array(u) - np.array(v)).max() > 1 for v in uniq):
            uniq.append(u)
    sites_tag = ["%+.0f,%+.0f,%+.0f mm" % tuple(1e3 * np.array(s_)) for s_ in SEARCH_SITES_M]
    all_ratio_best = max(robust(u)[0] for u in memo)

    # Verify-Before-Commit on the full grid (as #92)
    pts = ops["points"]
    full = ShimChamber(log, points=pts, tones=[t160])
    bare_full = score_3d(full.chamber("bare", points=pts), pts, full.rail)
    n_v = 6 if quick else 16
    dv = np.random.default_rng(10003).uniform(-SHIM["tol"], SHIM["tol"], (n_v, nr))
    val = lambda r, k: r[k] if k == "axis_phase_only_best_lift" else r[k]["weakest_lift_over_weight_at_rail"]
    keys = list(PROBES_3D) + ["axis_phase_only_best_lift"]
    verified = []
    for rank, u in enumerate(uniq[:1 if quick else 2]):
        nom = score_3d(full.chamber("disc", rel(u), points=pts), pts, full.rail)
        draws = [score_3d(full.chamber("disc", rel(u, d), points=pts), pts, full.rail) for d in dv]
        p10 = {k: float(np.percentile([val(r, k) for r in draws], 10)) for k in keys}
        per_probe = {k: {"bare": val(bare_full, k), "nominal": val(nom, k), "p10": p10[k], "p10_gain_over_bare": p10[k] / val(bare_full, k) - 1.0, "p10_beats_bare": bool(p10[k] > val(bare_full, k))} for k in keys}
        ok = all(per_probe[k]["p10_beats_bare"] for k in PROBES_3D)
        prog = encode_shim(list(u))
        verified.append({"id": "U0PS-3D-%d" % (rank + 1), "relief_units": [int(x) for x in u], "program_hex": prog.hex(), "program_bytes": len(prog),
                         "search_worst_site_p25_ratio": float(math.exp(robust(u)[0])), "search_p25_ratio_per_site": dict(zip(sites_tag, np.round(robust(u)[1], 3).tolist())),
                         "full_grid": per_probe, "beats_bare_on_every_probe_at_p10": ok,
                         "parasitic_fraction_nominal": {k: nom[k]["parasitic_fraction_in_bound_ball"] for k in PROBES_3D}})
        log("  verify %s %s: %s" % (verified[-1]["id"], list(u), {k: "%+.0f%%" % (100 * v["p10_gain_over_bare"]) for k, v in per_probe.items()}))
    best = verified[0]
    verdict = "PASS" if best["beats_bare_on_every_probe_at_p10"] else "RETIRE"
    return {"question": "is a positive p10 lift gain over the bare wafer achievable at every #92 probe, off-axis included, with a U0PS relief (10 rings x 2 mm, 0-1.0 mm relief on a 1.2 mm base, 40 mm disc on its 17-23 mm seat ring)?",
            "verdict": verdict, "search": {"sites_m": [list(s_) for s_ in SEARCH_SITES_M], "bare_phase_only_lift_per_site": dict(zip(sites_tag, np.round(bare, 3).tolist())),
                                           "draws_per_configuration": n_mc, "configurations_evaluated": len(memo), "trails": trails,
                                           "best_worst_site_p25_ratio_over_every_configuration_evaluated": float(math.exp(all_ratio_best))},
            "verification": {"draws": n_v, "bare_full_grid": {k: val(bare_full, k) for k in keys}, "candidates": verified},
            "u0ps_1_reference": "the #92 receipt (u0ps_3d_fem_check_receipt.json): p10 -51 % at 4 mm, -57 % at the diagonal site",
            "limits": ["the design space is the U0PS codec of #76 (axisymmetric, fixed footprint); a non-axisymmetric or larger insert was not searched",
                       "Kirchhoff raised-mirror phase screen on duct modes, 160 kHz only, dry air (the #92 chamber), not a meshed FEM of the insert",
                       "the search objective is a phase-only full-rail figure on 7 site columns; the verdict comes from the #92 direct-solve probes",
                       "Rev S water operation (INS-43) changes the wavelength 4.3x; this verdict is for the dry-air diagnostic chamber in which U0 was specified"],
            "seconds": round(time.time() - t_start, 1)}


def shim3d(quick: bool = False, log: Any = print, out_path: str | Path | None = None) -> dict[str, Any]:
    """Does U0PS-1 beat the bare wafer in 3D? The axis model of #76 said +34 % (p10). Here every duct mode of the
    solid-FEM face velocity sees the insert and the field is scored on the whole cached grid at 160 kHz with the
    solver and scores of S-HE3 / #57 (direct_port_strokes, truth_scores), next to the axis figure of #76."""
    from holo import holo_equation as he
    t_start = time.time()
    ops = np.load(CHAMBER_OPS)
    pts = ops["points"]
    t160 = int(np.argmin(np.abs(ops["frequencies"] - 160000.0)))
    prog = bytes.fromhex(U0PS_1_HEX)
    dec = decode_shim(prog)
    units = dec["relief_units"]
    assert encode_shim(units) == prog
    sc = ShimChamber(log, points=pts, tones=[t160])
    nr = SHIM["n_rings"]
    rel = lambda u, dh=None: np.asarray(u, dtype=np.float64) * SHIM["quantum"] + (0.0 if dh is None else dh)

    # anchor: the all-mode model without an insert must be the cached operator, everywhere on the grid
    bare = sc.chamber("bare", points=pts)
    cached = {"H": ops["H"][t160], "gradH": ops["gradH"][:, t160], "dz_gradH": ops["dz_gradH"][:, t160]}
    mine = {"H": bare["H"][0], "gradH": bare["gradH"][:, 0], "dz_gradH": bare["dz_gradH"][:, 0]}
    anchor = {k: float(np.linalg.norm(mine[k] - cached[k]) / np.linalg.norm(cached[k])) for k in cached}
    anchor_ok = bool(max(anchor.values()) < 0.02)
    log("  all-mode bare model vs cached 3D operator at 160 kHz (5577 points): %s" % ", ".join("%s %.2e" % kv for kv in anchor.items()))

    probes = PROBES_3D
    score = lambda ch: score_3d(ch, pts, sc.rail)

    cad_example = [0, 0, 0, 16, 16, 16, 0, 8, 8, 0]
    configs = {"bare_wafer_cached_operator": {"H": ops["H"][t160:t160 + 1], "gradH": ops["gradH"][:, t160:t160 + 1], "dz_gradH": ops["dz_gradH"][:, t160:t160 + 1], "points": pts,
                                              "frequencies": [float(ops["frequencies"][t160])], "sound_speed": sc.c, "ports": 12},
               "bare_wafer_all_mode_model": bare, "seat_ring_only": sc.chamber("seat", points=pts), "flat_disc": sc.chamber("disc", rel([0] * nr), points=pts),
               "cad_example_relief": sc.chamber("disc", rel(cad_example), points=pts), "U0PS-1": sc.chamber("disc", rel(units), points=pts)}
    nominal = {}
    for name, ch in configs.items():
        nominal[name] = score(ch)
        log("  %-28s %s" % (name, "  ".join("%s %.2f" % (k, v if isinstance(v, float) else v["weakest_lift_over_weight_at_rail"]) for k, v in nominal[name].items())))
    sens = {("r_shim_%.2f" % r): score(sc.chamber("disc", rel(units), r_shim=r, points=pts)) for r in ((0.80,) if quick else (0.80, 0.97))}

    # thickness tolerance: the same +-0.15 mm per-ring draws for U0PS-1 and for the flat disc
    n_mc = 4 if quick else 16
    dh = np.random.default_rng(9203).uniform(-SHIM["tol"], SHIM["tol"], (n_mc, nr))
    mc = {"U0PS-1": [score(sc.chamber("disc", rel(units, d), points=pts)) for d in dh], "flat_disc": [score(sc.chamber("disc", rel([0] * nr, d), points=pts)) for d in dh]}
    keys = list(probes) + ["axis_phase_only_best_lift"]
    val = lambda r, k: r[k] if k == "axis_phase_only_best_lift" else r[k]["weakest_lift_over_weight_at_rail"]
    p10 = {name: {k: float(np.percentile([val(r, k) for r in runs], 10)) for k in keys} for name, runs in mc.items()}
    ref = nominal["bare_wafer_all_mode_model"]
    verdict = {}
    for k in keys:
        b, u_nom, u_p10, f_p10 = val(ref, k), val(nominal["U0PS-1"], k), p10["U0PS-1"][k], p10["flat_disc"][k]
        verdict[k] = {"bare": b, "U0PS-1_nominal": u_nom, "U0PS-1_p10": u_p10, "flat_disc_p10": f_p10, "nominal_gain_over_bare": u_nom / b - 1.0 if b > 0 else None,
                      "p10_gain_over_bare": u_p10 / b - 1.0 if b > 0 else None, "p10_beats_bare": bool(u_p10 > b), "p10_beats_flat_disc": bool(u_p10 > f_p10)}
    par = {name: {k: nominal[name][k]["parasitic_fraction_in_bound_ball"] for k in probes} for name in ("bare_wafer_all_mode_model", "flat_disc", "U0PS-1")}
    wins = [k for k in probes if verdict[k]["p10_beats_bare"]]
    receipt = {
        "receipt": "u0ps_3d_fem_check", "task": 92, "insight": "INS-41", "status": "SIMULATED", "generated_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "question": "does the U0PS-1 relief, which gained +34 % p10 lift over the bare wafer in the #76 axis model, beat the bare wafer on the full 3D cached r = 120 mm operator grid?",
        "program": {"id": "U0PS-1", "hex": U0PS_1_HEX, "bytes": len(prog), "sha256": hashlib.sha256(prog).hexdigest(), "decoded": dec},
        "model": ShimChamber.__doc__, "chamber": {"ops": CHAMBER_OPS.name, "face": FACE.name, "radius_m": sc.radius, "gap_m": sc.gap, "end_reflection": sc.refl, "tone_hz": sc.freqs[0], "rail_v": sc.rail,
                                                  "grid_points": int(len(pts)), "duct_modes": int(sum(len(b[1]) for b in sc.tones[0])), "azimuthal_blocks": len(sc.tones[0])},
        "anchor_all_mode_bare_vs_cached_3d_operator": {"pass": anchor_ok, "limit": 0.02, "relative_error": anchor},
        "scores": {"direct solve": "holo_equation.direct_port_strokes on each configuration's own operator (drive recalibrated per configuration), truth_scores: weakest lift / weight at the rail on the 2 mm column under every target, 160 kHz only",
                   "axis_phase_only_best_lift": "the #76 objective evaluated on the 3D operator: every port at the rail, phase only, best lift on the cached z levels of the 2 mm column under the centre"},
        "nominal": nominal, "reflection_sensitivity_U0PS-1": sens, "tolerance": {"draws": n_mc, "per_ring_uniform_m": SHIM["tol"], "p10": p10},
        "parasitic_fraction_nominal": par, "verdict_per_probe": verdict,
        "summary": {"probes_where_U0PS-1_p10_beats_bare": wins, "probes_total": len(probes), "axis_objective_p10_gain_over_bare": verdict["axis_phase_only_best_lift"]["p10_gain_over_bare"],
                    "task_76_axis_model_p10_gain_over_bare": 82.88735856803366 / 62.01481917356784 - 1.0},
        "limits": ["still the Kirchhoff raised-mirror phase screen of #76: no edge diffraction, no air cavity under the disc, carrier arm and datum pins ignored. 3D here means every duct mode and the whole cached grid, not a meshed acoustic FEM of the insert",
                   "one tone (160 kHz); the S-HE3 22.7 x figure used five", "drive is recalibrated per configuration (K-INCHAMBER-CAL is a prerequisite of U0)", "one wafer (nominal 6+6 O16 x 0.4 face velocity), nominal air, end reflection 0.88",
                   "tolerance draws: %d per configuration" % n_mc, "U0 itself stays blocked on INS-29 drive authority and INS-24 consolidation"],
        "seconds": round(time.time() - t_start, 1),
    }
    out = (SHIM_RECEIPT if not quick else SHIM_RECEIPT.with_name("_quick_u0ps_3d.json")) if out_path is None else Path(out_path)
    out.write_text(json.dumps(receipt, indent=1))
    log("verdict: %s" % json.dumps({k: {q: (round(x, 3) if isinstance(x, float) else x) for q, x in v.items()} for k, v in verdict.items()}))
    log("wrote %s (%.0f s)" % (out, time.time() - t_start))
    return receipt


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    out_arg = next((a.split("=", 1)[1] for a in sys.argv[2:] if a.startswith("--out=")), None)
    if cmd == "run":
        run(quick="--quick" in sys.argv, out_path=out_arg)
    elif cmd == "shim3d":
        shim3d(quick="--quick" in sys.argv, out_path=out_arg)
    elif cmd == "reopt":
        res = reopt_u0ps(quick="--quick" in sys.argv)
        Path(out_arg or RUNS / ("_quick_u0ps_reopt.json" if "--quick" in sys.argv else "u0ps_reopt_section.json")).write_text(json.dumps(res, indent=1))
        print("verdict", res["verdict"])
    else:
        raise SystemExit("usage: <mlx python> -m holo.inner_eye_surgeon run [--quick] [--out=path] | python3 -m holo.inner_eye_surgeon shim3d [--quick]")
