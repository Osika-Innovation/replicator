#!/usr/bin/env python3
"""PRIME-CORPUS (hub task #106, INS-44, coordination/PRIME_CORE_ARCHITECTURE.md section 4 / W8-3).

    PY=/Users/alexanderosika/Documents/karma-is-all-you-need/prime/.venv/bin/python
    $PY -m holo.prime_corpus build                     # offline hashed embedder, writes holo/datasets/prime_corpus/
    $PY -m holo.prime_corpus build --embedder mlx      # local mlx_lm encoder (Qwen3-0.6B-4bit from the HF cache, offline)
    $PY -m holo.prime_corpus verify                    # re-hash every shard against manifest.json
    $PY -m holo.prime_corpus query "glass stress below 4 MPa"

Two products, one manifest:

1. A spec index of the PUBLIC-SAFE corpus only. The allowlist is closed and checked on every read (`_guard`):
     <handbook>/docs/content/*.md      (replicator-worktrees/handbook-first-principles, or $PRIME_HANDBOOK_DIR)
     coordination/INSIGHT_GRAPH.md, coordination/system_constants.json, coordination/FOUNDER_INTENT.md,
     coordination/PRIME_CORE_ARCHITECTURE.md, research/register.json (the `entries` list only, never `intake_sources`)
   Nothing else is opened. Any line that so much as names a private location (FORBIDDEN_MARKERS) is dropped before
   chunking, and the count is reported. Chunks are tagged with the INS-xx ids they mention.

2. Paired samples (text spec, <= 300 B CAD program, 32^3 SDF + material Z, physics ground truth), one per PW-1 program
   of holo/procedural_worlds.py:
     ast      the PW v1 program bytes themselves (a byte-exact, executable CAD AST; <= AST_MAX = 300 B, asserted)
     sdf      signed distance in mm on a 32^3 grid over the 12 mm cube (pitch 0.375 mm, centres +-5.8125 mm), stored as
              int8 at SDF_STEP_MM = 0.05 mm and truncated at +-6.35 mm (a TSDF). The CSG min/max field is a distance BOUND,
              exact only away from boolean seams.
     z        material per voxel: 0 empty, else the palette byte (1..118 element Z of holo/periodic_table.py; 200 + i
              composite COMPOSITE_KEYS[i]). z > 0 exactly where sdf < 0.
     physics  PHYSICS_NAMES below. focal gains are evaluated on the Apple GPU with MLX (float32) from the cached r = 120 mm
              operator and cross-checked against the float64 NumPy reference of procedural_worlds on every build
              (manifest: mlx_parity_max_abs_db). Stiffness is the procedural_worlds voxel FEM. Registers: SIMULATED (focal
              gain), DERIVED (everything else). Nothing here is measured.
     hleq     the HLEQ v1 packet (holo_equation.export_hleq_blob) of the object's 64-trap-site stroke: the `.holo` drive
              the Rev F2 Cadence would accept for it.
     text     a deterministic English spec rendered from the program and its ground truth, plus the ids of the 3
              corpus chunks nearest to it (grounding for the Codec_Text adapter of #105).

Splits are fixed by rule, not by sampling:
     train               SEEN_FAMILIES, seeds 0..,       dT = 0
     val                 SEEN_FAMILIES, seeds 10000..,   dT = 0
     test_unseen_family  HELD_OUT_FAMILIES (never in train/val), seeds 20000.., dT = 0
     test_plus03k        SEEN_FAMILIES, seeds 30000.., chamber air at +0.3 K (the LISTEN drift of the scoreboard)
   Program hashes are unique across all splits (asserted). +0.3 K model: c = 343 + 0.6 x 0.3 m/s enters the Born
   scattering wavenumber and contrast; the port transfer H is the nominal-temperature solve (the cached operator has
   32 kHz frequency spacing, too coarse to re-tune), so cavity detuning is NOT in the label. The size of the shift the
   label does carry is reported as drift_mean_abs_db.

`.holo/stress/IoU` mapping (honest): `.holo` = hleq; stress = self_weight_stress_pa (weight over the thinnest occupied
horizontal section, a crude bearing figure) and log10 stiffness; IoU = lattice_iou_12, the IoU between the 32^3 solid
and what the 1 mm, 12^3 Rev F2 trap lattice can represent of it. holo/mlx_physics.py (#104) did not exist when this was
written; when it lands, its verifier should replace the focal/stiffness labels here and the parity figure re-checked.

Loader contract for #105 (holo/prime_core.py): BATCH_SPEC, iterate_batches(..., backend="numpy" | "mlx").
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import math
import os
import re
import sys
import time
from pathlib import Path
from typing import Any, Iterator

import numpy as np

REPO = Path(__file__).resolve().parents[1]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from holo import procedural_worlds as pw  # noqa: E402

VERSION = "prime-corpus/0.1"
OUT_DIR = REPO / "holo/datasets/prime_corpus"
HANDBOOK_DIR = Path(os.environ.get("PRIME_HANDBOOK_DIR", REPO.parent / "replicator-worktrees/handbook-first-principles/docs/content"))
PUBLIC_FILES = ("coordination/INSIGHT_GRAPH.md", "coordination/system_constants.json", "coordination/FOUNDER_INTENT.md",
                "coordination/PRIME_CORE_ARCHITECTURE.md", "research/register.json")
FORBIDDEN_MARKERS = re.compile(r"research/intake|\bintake/|DISCLOSURE[_]CONTEXT|private_terms|coordination/archive", re.IGNORECASE)
HOME_RE = re.compile(r"/(?:Users|home)/[^/\s`'\"]+/")            # absolute home paths (operator user name) -> ~/
INS_RE = re.compile(r"\bINS-(\d{2,3})\b")

N = 32
CUBE_M = 12.0e-3
PITCH_M = CUBE_M / N
ORIGIN_M = np.full(3, -CUBE_M / 2 + PITCH_M / 2)
SDF_STEP_MM = 0.05
AST_MAX = 300
TEXT_MAX = 512
HLEQ_MAX = 288
MIN_VOXELS_12 = 8
AIR_DC_DT = 0.6                                      # m/s per K, dry air near 20 C
PHYSICS_NAMES = ("focal_gain_up_db", "focal_gain_down_db", "log10_stiffness_xy", "log10_stiffness_yx", "volume_mm3",
                 "mass_mg", "self_weight_stress_pa", "lattice_iou_12", "gorkov_f1_mean", "gorkov_f2_mean")
SPLITS = {   # name: (families, first seed, per-family count key, delta_T_K)
    "train": (pw.SEEN_FAMILIES, 0, "train", 0.0),
    "val": (pw.SEEN_FAMILIES, 10_000, "val", 0.0),
    "test_unseen_family": (pw.HELD_OUT_FAMILIES, 20_000, "unseen", 0.0),
    "test_plus03k": (pw.SEEN_FAMILIES, 30_000, "plus03k", 0.3),
}
SCALES = {"default": {"train": 16, "val": 4, "unseen": 8, "plus03k": 4},
          "quick": {"train": 2, "val": 1, "unseen": 2, "plus03k": 1}}
BATCH_SPEC = {   # key: (per-sample shape, dtype); None = width from the manifest (embedding dim)
    "text_emb": ((None,), "float32"), "text_bytes": ((TEXT_MAX,), "int32"), "text_len": ((), "int32"),
    "ast": ((AST_MAX,), "int32"), "ast_len": ((), "int32"),
    "sdf": ((N, N, N), "float32"), "z": ((N, N, N), "int32"),
    "physics": ((len(PHYSICS_NAMES),), "float32"), "hleq": ((HLEQ_MAX,), "int32"), "hleq_len": ((), "int32"),
    "delta_T_K": ((), "float32"), "family_id": ((), "int32"),
}


class PrivacyError(RuntimeError):
    pass


# ----------------------------------------------------------------------------------------------------------
# public sources: closed allowlist
# ----------------------------------------------------------------------------------------------------------
def _allowed() -> set[Path]:
    return {(REPO / p).resolve() for p in PUBLIC_FILES}


def _guard(path: Path | str) -> Path:
    """Return the resolved path if it is on the public allowlist, else raise PrivacyError. Called before every read."""
    p = Path(path).resolve()
    if FORBIDDEN_MARKERS.search(str(p)) or FORBIDDEN_MARKERS.search(p.name):
        raise PrivacyError("refused private path: %s" % p.name)
    if p in _allowed():
        return p
    if p.suffix == ".md" and p.parent == HANDBOOK_DIR.resolve():
        return p
    raise PrivacyError("not on the public allowlist: %s" % p.name)


def public_sources() -> list[tuple[str, Path]]:
    if not HANDBOOK_DIR.is_dir():
        raise FileNotFoundError("handbook guides not found at %s (set PRIME_HANDBOOK_DIR)" % HANDBOOK_DIR)
    out = [("handbook/" + p.name, p) for p in sorted(HANDBOOK_DIR.glob("*.md"))]
    out += [(rel, REPO / rel) for rel in PUBLIC_FILES]
    return out


def _read_public(sid: str, path: Path) -> tuple[str, bytes]:
    raw = _guard(path).read_bytes()
    if sid == "research/register.json":
        reg = json.loads(raw)
        lines = []
        for e in reg.get("entries", []):                                   # `intake_sources` is never touched
            lines.append("## %s %s" % (e.get("id", ""), e.get("title", "")))
            for k in ("evidence_status", "possible_insight", "scope_limit", "canonical_url"):
                if e.get(k):
                    lines.append("%s: %s" % (k, e[k]))
            lines.append("")
        return "\n".join(lines), raw
    if sid.endswith(".json"):
        def flat(x: Any, pre: str) -> list[str]:
            if isinstance(x, dict):
                return [ln for k, v in x.items() for ln in flat(v, "%s.%s" % (pre, k) if pre else str(k))]
            return ["%s: %s" % (pre, json.dumps(x, ensure_ascii=False))]
        d = json.loads(raw)
        return "\n".join("## %s\n%s\n" % (k, "\n".join(flat(v, k))) for k, v in d.items()), raw
    return raw.decode("utf-8", errors="replace"), raw


def chunk_text(text: str, max_chars: int = 1200) -> list[tuple[str, str]]:
    """Markdown -> [(heading path, body)], split at headings, then at blank lines to stay under max_chars."""
    out, heads, levels, buf = [], [], [], []

    def flush():
        body = "\n".join(buf).strip()
        buf.clear()
        if not body:
            return
        title = " > ".join(heads)
        parts, cur = [], ""
        for para in re.split(r"\n\s*\n", body):
            while len(para) > max_chars:                                    # one giant paragraph: hard wrap
                parts.append(para[:max_chars]); para = para[max_chars:]
            if cur and len(cur) + len(para) + 2 > max_chars:
                parts.append(cur); cur = para
            else:
                cur = cur + "\n\n" + para if cur else para
        if cur:
            parts.append(cur)
        out.extend((title, p) for p in parts)

    for line in text.splitlines():
        m = re.match(r"^(#{1,6})\s+(.*)", line)
        if m:
            flush()
            lvl = len(m.group(1))
            while levels and levels[-1] >= lvl:
                levels.pop(); heads.pop()
            levels.append(lvl); heads.append(m.group(2).strip())
        buf.append(line)
    flush()
    return out


def build_chunks() -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    chunks, sources = [], []
    for sid, path in public_sources():
        text, raw = _read_public(sid, path)
        kept = [HOME_RE.sub("~/", ln) for ln in text.splitlines() if not FORBIDDEN_MARKERS.search(ln)]
        n0 = len(chunks)
        for i, (title, body) in enumerate(chunk_text("\n".join(kept))):
            chunks.append({"id": "%s#%03d" % (sid, i), "source": sid, "title": title, "text": body,
                           "ins": sorted({"INS-%02d" % int(x) for x in INS_RE.findall(body + " " + title)}),
                           "sha256": hashlib.sha256(body.encode()).hexdigest()[:16]})
        sources.append({"id": sid, "sha256": hashlib.sha256(raw).hexdigest(), "chunks": len(chunks) - n0,
                        "redacted_lines": len(text.splitlines()) - len(kept)})
    return chunks, sources


# ----------------------------------------------------------------------------------------------------------
# embedders
# ----------------------------------------------------------------------------------------------------------
class HashEmbedder:
    """Offline, dependency-free: signed feature hashing of word unigrams + bigrams (blake2b), L2-normalised."""

    def __init__(self, dim: int = 256):
        self.dim, self.name = dim, "hash-ngram-%d" % dim

    def embed(self, texts: list[str]) -> np.ndarray:
        out = np.zeros((len(texts), self.dim), dtype=np.float32)
        for r, t in enumerate(texts):
            w = re.findall(r"[a-z0-9][a-z0-9.\-]*", t.lower())
            for tok in w + [a + " " + b for a, b in zip(w, w[1:])]:
                h = int.from_bytes(hashlib.blake2b(tok.encode(), digest_size=8).digest(), "little")
                out[r, h % self.dim] += 1.0 if (h >> 63) & 1 else -1.0
        return out / np.maximum(np.linalg.norm(out, axis=1, keepdims=True), 1e-12)


class MLXEmbedder:
    """Mean-pooled last hidden state of a local mlx_lm model, loaded strictly offline from the HF cache."""

    def __init__(self, repo: str = "mlx-community/Qwen3-0.6B-4bit", max_tokens: int = 256):
        os.environ["HF_HUB_OFFLINE"] = "1"
        from mlx_lm import load

        self.model, self.tok = load(repo)
        self.max_tokens, self.name = max_tokens, "mlx_lm:%s:meanpool" % repo
        self.dim = None

    def embed(self, texts: list[str]) -> np.ndarray:
        import mlx.core as mx

        rows = []
        for t in texts:
            ids = self.tok.encode(t)[: self.max_tokens] or [0]
            h = self.model.model(mx.array([ids])).astype(mx.float32).mean(axis=1)[0]
            rows.append(np.array(h))
        out = np.stack(rows).astype(np.float32)
        self.dim = out.shape[1]
        return out / np.maximum(np.linalg.norm(out, axis=1, keepdims=True), 1e-12)


def make_embedder(kind: str) -> Any:
    return MLXEmbedder() if kind == "mlx" else HashEmbedder()


# ----------------------------------------------------------------------------------------------------------
# physics ground truth
# ----------------------------------------------------------------------------------------------------------
_OPS: dict[float, dict] = {}


def focal_operator_at(delta_T: float) -> dict:
    """procedural_worlds' Born focal operator, with the air sound speed raised by AIR_DC_DT * delta_T (H held nominal)."""
    if delta_T not in _OPS:
        if delta_T == 0.0:
            _OPS[delta_T] = pw.focal_operator()
        else:
            z = np.load(pw.FOCAL_OPS)
            t = int(np.argmin(np.abs(z["frequencies"] - pw.FOCAL_HZ)))
            field = {"points": z["points"], "H": z["H"][t], "gradH": z["gradH"][:, t], "frequency": float(z["frequencies"][t]),
                     "sound_speed": float(z["sound_speed"]) + AIR_DC_DT * delta_T}
            _OPS[delta_T] = pw.focal_operator(field=field)
    return _OPS[delta_T]


def focal_gain_mlx(occ12: np.ndarray, op: dict) -> np.ndarray:
    """(B, 2) dB on the Apple GPU: |p0 + v a^T|^2 / |p0|^2 in float32, real and imaginary parts carried separately.

    The contraction is a broadcast multiply + sum reduction, not `@`: on this M5 / MLX build the GPU matmul of a
    (B, 1728) x (1728, 2) product came out 3.5e-4 relative off the float64 result (CPU stream: 1.3e-7), the reduction
    5e-8. That is 1e-2 dB against 1e-6 dB on the focal gain."""
    import mlx.core as mx

    v = mx.array(occ12.reshape(len(occ12), -1).astype(np.float32))[:, None, :]
    a, p0 = op["a"], op["p0"]
    re_ = mx.array(p0.real.astype(np.float32))[None] + (v * mx.array(a.real.astype(np.float32))[None]).sum(-1)
    im_ = mx.array(p0.imag.astype(np.float32))[None] + (v * mx.array(a.imag.astype(np.float32))[None]).sum(-1)
    ref = mx.array((np.abs(p0) ** 2).astype(np.float32))[None]
    out = 10.0 * mx.log10(mx.maximum(re_ * re_ + im_ * im_, 1e-30) / ref)
    mx.eval(out)
    return np.array(out, dtype=np.float64)


def grid32() -> np.ndarray:
    return pw.grid_points(N, PITCH_M, ORIGIN_M)


_G32: np.ndarray | None = None
_IDX12: np.ndarray | None = None


def solid_sample(prog: bytes) -> dict[str, Any]:
    """Program -> 32^3 TSDF (int8), Z (uint8), 12^3 material grid and the geometric/material physics (no focal gain)."""
    from holo.periodic_table import acoustic_contrast

    global _G32, _IDX12
    if _G32 is None:
        _G32 = grid32()
        i = np.clip(np.round((_G32 + 6.0e-3) / 1.0e-3).astype(int), 0, 11)              # nearest 12^3 trap voxel
        _IDX12 = (i[:, 0] * 12 + i[:, 1]) * 12 + i[:, 2]
    f, ast = pw.compile_program(prog)
    d, m = f(_G32)
    pal = ast["palette"]
    inside = d < 0
    z = np.where(inside, np.asarray(pal, dtype=np.int64)[np.clip(m, 0, len(pal) - 1)], 0).astype(np.uint8)
    sdf_q = np.clip(np.round(d * 1e3 / SDF_STEP_MM), -127, 127).astype(np.int8)
    sdf_q = np.where(inside & (sdf_q >= 0), -1, np.where(~inside & (sdf_q <= 0), 1, sdf_q)).astype(np.int8)  # sign == occupancy
    g12 = pw.voxelize(prog, 12)
    occ12 = (g12 > 0).ravel()
    lat = occ12[_IDX12]
    iou = float((inside & lat).sum() / max((inside | lat).sum(), 1))
    vox_m3 = PITCH_M ** 3
    mass, f1w, f2w, nv = 0.0, 0.0, 0.0, 0
    for b in pal:
        cnt = int((z == b).sum())
        if cnt:
            f1, f2, rho, _ = acoustic_contrast(pw.palette_spec(b))
            mass += cnt * vox_m3 * rho; f1w += f1 * cnt; f2w += f2 * cnt; nv += cnt
    zs = inside.reshape(N, N, N).sum(axis=(0, 1))
    area = (zs[zs > 0].min() if (zs > 0).any() else 0) * PITCH_M ** 2
    stress = mass * 9.80665 / area if area > 0 else 0.0
    occ3 = inside.reshape(N, N, N)
    ext = [(np.nonzero(occ3.any(axis=tuple(j for j in range(3) if j != ax)))[0]) for ax in range(3)]
    bbox = [float((e.max() - e.min() + 1) * PITCH_M * 1e3) if len(e) else 0.0 for e in ext]
    return {"ast": ast, "sdf_q": sdf_q.reshape(N, N, N), "z": z.reshape(N, N, N), "g12": g12,
            "geo": {"volume_mm3": float(inside.sum() * vox_m3 * 1e9), "mass_mg": mass * 1e6, "self_weight_stress_pa": float(stress),
                    "lattice_iou_12": iou, "gorkov_f1_mean": f1w / max(nv, 1), "gorkov_f2_mean": f2w / max(nv, 1)},
            "bbox_mm": bbox}


def _material_name(b: int) -> str:
    from holo.periodic_table import resolve_material

    r = resolve_material(pw.palette_spec(b))
    return "%s (Z=%d)" % (r.get("name", b), b) if b <= 118 else "%s (composite)" % r.get("name", pw.COMPOSITE_KEYS[b - 200])


def render_spec(family: str, ast: dict, phys: dict[str, float], bbox: list[float], delta_T: float) -> str:
    ops = {}
    for ins in ast["body"]:
        if ins[0] != "MAT":
            ops[ins[0].lower()] = ops.get(ins[0].lower(), 0) + 1
    txt = ("%s object in %s, built from %s. Bounding box %.1f x %.1f x %.1f mm; volume %.1f mm3, mass %.1f mg. "
           "In the r = 120 mm Rev F2 chamber at 160 kHz%s it changes focal power by %+.2f dB 5 mm above and %+.2f dB 5 mm below the centre; "
           "stiffness log10(k/E) %.2f (xy) / %.2f (yx); self-weight bearing stress %.1f Pa; 1 mm lattice IoU %.2f.") % (
        family.replace("_", " ").capitalize(), " and ".join(_material_name(b) for b in ast["palette"]),
        ", ".join("%d %s" % (c, k) for k, c in ops.items()), *bbox, phys["volume_mm3"], phys["mass_mg"],
        " with the air %+.1f K from calibration" % delta_T if delta_T else "", phys["focal_gain_up_db"], phys["focal_gain_down_db"],
        phys["log10_stiffness_xy"], phys["log10_stiffness_yx"], phys["self_weight_stress_pa"], phys["lattice_iou_12"])
    return txt


# ----------------------------------------------------------------------------------------------------------
# build
# ----------------------------------------------------------------------------------------------------------
def _sha_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _pad(b: bytes, n: int) -> np.ndarray:
    if len(b) > n:
        raise ValueError("%d bytes > %d" % (len(b), n))
    out = np.zeros(n, dtype=np.uint8)
    out[:len(b)] = np.frombuffer(b, dtype=np.uint8)
    return out


def build_split(name: str, per_family: int, embedder: Any, chunk_emb: np.ndarray, chunk_ids: list[str], seen_hashes: set[str],
                log: Any = print) -> tuple[dict[str, np.ndarray], list[dict[str, Any]], dict[str, Any]]:
    from holo import holo_equation as he

    fams, seed0, _, dT = SPLITS[name]
    rows, skipped = [], 0
    for fam in fams:
        seed, got = seed0, 0
        while got < per_family:
            prog = pw.generate(fam, seed)
            seed += 1
            h = hashlib.sha256(prog).hexdigest()
            if h in seen_hashes or len(prog) > AST_MAX:
                skipped += 1; continue
            s = solid_sample(prog)
            if int((s["g12"] > 0).sum()) < MIN_VOXELS_12:
                skipped += 1; continue
            seen_hashes.add(h)
            s.update(family=fam, seed=seed - 1, prog=prog, sha=h)
            rows.append(s); got += 1
    occ12 = np.stack([(r["g12"] > 0) for r in rows]).astype(np.float64)
    op = focal_operator_at(dT)
    fg = focal_gain_mlx(occ12, op)
    fg_ref = pw.focal_gain_db(occ12, op)
    parity = float(np.abs(fg - fg_ref).max())
    drift = float(np.abs(fg_ref - pw.focal_gain_db(occ12, focal_operator_at(0.0))).mean()) if dT else 0.0
    stiff = pw.stiffness_log10(occ12)
    texts, meta = [], []
    for i, r in enumerate(rows):
        phys = dict(focal_gain_up_db=fg[i, 0], focal_gain_down_db=fg[i, 1], log10_stiffness_xy=stiff[i, 0],
                    log10_stiffness_yx=stiff[i, 1], **r["geo"])
        r["physics"] = np.array([phys[k] for k in PHYSICS_NAMES], dtype=np.float32)
        texts.append(render_spec(r["family"], r["ast"], phys, r["bbox_mm"], dT))
    emb = embedder.embed(texts)
    sims = emb @ chunk_emb.T
    for i, r in enumerate(rows):
        top = np.argsort(-sims[i])[:3]
        meta.append({"split": name, "i": i, "family": r["family"], "seed": r["seed"], "delta_T_K": dT, "program_hex": r["prog"].hex(),
                     "program_sha256": r["sha"], "text": texts[i], "grounding": [chunk_ids[j] for j in top]})
    hleq = [he.export_hleq_blob(pw.site_bias(r["g12"])[None].astype(np.complex128)) for r in rows]
    tb = [t.encode()[:TEXT_MAX] for t in texts]
    arrays = {
        "sdf_q": np.stack([r["sdf_q"] for r in rows]), "z": np.stack([r["z"] for r in rows]),
        "ast": np.stack([_pad(r["prog"], AST_MAX) for r in rows]), "ast_len": np.array([len(r["prog"]) for r in rows], dtype=np.int16),
        "physics": np.stack([r["physics"] for r in rows]),
        "hleq": np.stack([_pad(b, HLEQ_MAX) for b in hleq]), "hleq_len": np.array([len(b) for b in hleq], dtype=np.int16),
        "text_emb": emb.astype(np.float32), "text_bytes": np.stack([_pad(b, TEXT_MAX) for b in tb]),
        "text_len": np.array([len(b) for b in tb], dtype=np.int16),
        "family_id": np.array([pw.FAMILIES.index(r["family"]) for r in rows], dtype=np.int16),
        "seed": np.array([r["seed"] for r in rows], dtype=np.int32), "delta_T_K": np.full(len(rows), dT, dtype=np.float32),
    }
    info = {"n": len(rows), "families": sorted({r["family"] for r in rows}), "delta_T_K": dT, "skipped_programs": skipped,
            "mlx_parity_max_abs_db": parity, "drift_mean_abs_db": drift, "max_program_bytes": int(arrays["ast_len"].max()),
            "texts_truncated": int(sum(len(t.encode()) > TEXT_MAX for t in texts))}
    log("  %-19s n=%3d families=%d parity=%.2e dB drift=%.3f dB" % (name, len(rows), len(info["families"]), parity, drift))
    return arrays, meta, info


def build(out_dir: Path | str = OUT_DIR, scale: str = "default", embedder: str = "hash", log: Any = print) -> dict[str, Any]:
    t0 = time.time()
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    emb = make_embedder(embedder)
    chunks, sources = build_chunks()
    chunk_emb = emb.embed([c["title"] + "\n" + c["text"] for c in chunks])
    log("prime_corpus: %d chunks from %d public sources (%s, dim %d)" % (len(chunks), len(sources), emb.name, chunk_emb.shape[1]))
    with open(out / "chunks.jsonl", "w") as fh:
        for c in chunks:
            fh.write(json.dumps(c, ensure_ascii=False) + "\n")
    np.savez_compressed(out / "chunk_emb.npz", emb=chunk_emb)
    seen: set[str] = set()
    splits = {}
    for name, (_, _, key, _) in SPLITS.items():
        arrays, meta, info = build_split(name, SCALES[scale][key], emb, chunk_emb, [c["id"] for c in chunks], seen, log)
        np.savez_compressed(out / ("%s.npz" % name), **arrays)
        with open(out / ("%s.jsonl" % name), "w") as fh:
            for m in meta:
                fh.write(json.dumps(m, ensure_ascii=False) + "\n")
        splits[name] = info
    files = sorted(p.name for p in out.iterdir() if p.suffix in (".npz", ".jsonl"))
    manifest = {
        "version": VERSION, "created": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
        "scale": scale, "embedder": emb.name, "embedding_dim": int(chunk_emb.shape[1]), "chunks": len(chunks), "sources": sources,
        "grid": {"n": N, "pitch_mm": PITCH_M * 1e3, "origin_mm": (ORIGIN_M * 1e3).tolist(), "sdf_step_mm": SDF_STEP_MM},
        "physics_names": list(PHYSICS_NAMES), "families": list(pw.FAMILIES), "seen_families": list(pw.SEEN_FAMILIES),
        "held_out_families": list(pw.HELD_OUT_FAMILIES), "splits": splits,
        "batch_spec": {k: [list(s), d] for k, (s, d) in BATCH_SPEC.items()},
        "registers": {"focal_gain": "SIMULATED (Born, cached r=120 mm operator; MLX GPU, float64 NumPy cross-check)",
                      "stiffness": "DERIVED (voxel FEM, procedural_worlds)", "geometry_mass_stress_iou": "DERIVED",
                      "plus03k": "air c + 0.18 m/s in the Born term; port transfer H held at the nominal solve"},
        "files": {f: _sha_file(out / f) for f in files},
        "build_seconds": round(time.time() - t0, 2),
    }
    (out / "manifest.json").write_text(json.dumps(manifest, indent=1))
    log("prime_corpus: %d samples in %.1f s -> %s" % (sum(s["n"] for s in splits.values()), time.time() - t0, out))
    return manifest


# ----------------------------------------------------------------------------------------------------------
# load
# ----------------------------------------------------------------------------------------------------------
def verify(out_dir: Path | str = OUT_DIR) -> dict[str, Any]:
    """Re-hash every file against the manifest; raises ValueError on any mismatch or missing file."""
    out = Path(out_dir)
    man = json.loads((out / "manifest.json").read_text())
    bad = [f for f, h in man["files"].items() if not (out / f).is_file() or _sha_file(out / f) != h]
    if bad:
        raise ValueError("prime_corpus integrity failure: %s" % ", ".join(bad))
    for name, info in man["splits"].items():
        with np.load(out / ("%s.npz" % name)) as z:
            if len(z["ast"]) != info["n"] or sum(1 for _ in open(out / ("%s.jsonl" % name))) != info["n"]:
                raise ValueError("prime_corpus: %s row count differs from manifest" % name)
    return man


def load_split(name: str, out_dir: Path | str = OUT_DIR) -> dict[str, np.ndarray]:
    with np.load(Path(out_dir) / ("%s.npz" % name)) as z:
        return {k: z[k] for k in z.files}


def iterate_batches(split: str, batch_size: int = 16, out_dir: Path | str = OUT_DIR, backend: str = "numpy",
                    shuffle: bool = False, seed: int = 0, drop_last: bool = False) -> Iterator[dict[str, Any]]:
    """Batches in the BATCH_SPEC contract: sdf decoded to float32 mm, every integer field as int32."""
    d = load_split(split, out_dir)
    n = len(d["ast"])
    order = np.random.default_rng(seed).permutation(n) if shuffle else np.arange(n)
    conv = None
    if backend == "mlx":
        import mlx.core as mx
        conv = mx.array
    for s in range(0, n, batch_size):
        idx = order[s:s + batch_size]
        if drop_last and len(idx) < batch_size:
            break
        b = {"text_emb": d["text_emb"][idx], "text_bytes": d["text_bytes"][idx], "text_len": d["text_len"][idx],
             "ast": d["ast"][idx], "ast_len": d["ast_len"][idx], "sdf": d["sdf_q"][idx].astype(np.float32) * np.float32(SDF_STEP_MM),
             "z": d["z"][idx], "physics": d["physics"][idx], "hleq": d["hleq"][idx], "hleq_len": d["hleq_len"][idx],
             "delta_T_K": d["delta_T_K"][idx], "family_id": d["family_id"][idx]}
        b = {k: v.astype(BATCH_SPEC[k][1]) for k, v in b.items()}
        yield {k: conv(v) for k, v in b.items()} if conv else b


def check_batch(batch: dict[str, Any], spec: dict = BATCH_SPEC, emb_dim: int | None = None) -> list[str]:
    """Contract violations of one batch (empty list = conforms)."""
    errs = []
    for k, (shape, dtype) in spec.items():
        if k not in batch:
            errs.append("missing %s" % k); continue
        v = batch[k]
        tail = tuple(v.shape[1:])
        want = tuple(emb_dim if s is None else s for s in shape)
        if (emb_dim is not None or None not in shape) and tail != want:
            errs.append("%s shape %s != %s" % (k, tail, want))
        if str(v.dtype).split(".")[-1] != dtype:
            errs.append("%s dtype %s != %s" % (k, v.dtype, dtype))
    return errs


_INDEX: dict[str, Any] = {}


def query(text: str, k: int = 5, out_dir: Path | str = OUT_DIR) -> list[dict[str, Any]]:
    out = Path(out_dir)
    if _INDEX.get("dir") != str(out):
        man = json.loads((out / "manifest.json").read_text())
        _INDEX.update(dir=str(out), emb=np.load(out / "chunk_emb.npz")["emb"],
                      chunks=[json.loads(ln) for ln in open(out / "chunks.jsonl")],
                      embedder=MLXEmbedder() if man["embedder"].startswith("mlx_lm") else HashEmbedder(man["embedding_dim"]))
    q = _INDEX["embedder"].embed([text])[0]
    s = _INDEX["emb"] @ q
    return [dict(_INDEX["chunks"][i], score=float(s[i])) for i in np.argsort(-s)[:k]]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("build")
    b.add_argument("--out", default=str(OUT_DIR))
    b.add_argument("--scale", choices=sorted(SCALES), default="default")
    b.add_argument("--embedder", choices=("hash", "mlx"), default="hash")
    v = sub.add_parser("verify")
    v.add_argument("--out", default=str(OUT_DIR))
    q = sub.add_parser("query")
    q.add_argument("text")
    q.add_argument("-k", type=int, default=5)
    q.add_argument("--out", default=str(OUT_DIR))
    a = ap.parse_args(argv)
    if a.cmd == "build":
        build(a.out, a.scale, a.embedder)
    elif a.cmd == "verify":
        man = verify(a.out)
        print("prime_corpus verify: OK (%d files, %s)" % (len(man["files"]), ", ".join("%s=%d" % (k, s["n"]) for k, s in man["splits"].items())))
    else:
        for r in query(a.text, a.k, a.out):
            print("%.3f  %-45s %s" % (r["score"], r["id"], r["title"][:70]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
