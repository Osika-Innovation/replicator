#!/usr/bin/env python3
"""Generate CAD-blueprint-grade SVGs for the Replicator Compute & Coupling Handbook.

    python3 docs/diagrams/compute_architecture_svgs.py            # splice into guides
    python3 docs/diagrams/compute_architecture_svgs.py --check    # verify guides match
    python3 docs/diagrams/compute_architecture_svgs.py --dump DIR # dump expanded SVGs

Each SVG is spliced between marker comments:
    <!-- COMPUTE_SVG:<NAME>:BEGIN --> ... <!-- COMPUTE_SVG:<NAME>:END -->
Numbers stay as {{c:...}} tokens in the markdown so tools/build_docs.py expands
them from docs/canon.json.
"""
from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CANON_PATH = ROOT / "docs" / "canon.json"

# Shared Handbook visual palette
INK = "#173630"
BODY = "#3d4d47"
MUTED = "#5e6f68"
PAPER = "#fffefa"
SURFACE = "#f7faf8"
SAGE = "#f2f5ef"
SAGE_DEEP = "#e2ede5"
TEAL = "#186b60"
TEAL_LIGHT = "#d6ece7"
GOLD = "#8f6d10"
GOLD_FILL = "#fdf6e3"
COPPER = "#b45309"
COPPER_FILL = "#fff7ed"
BLUE = "#1e4985"
BLUE_FILL = "#eef4fb"
CYAN = "#0e7490"
CYAN_FILL = "#ecfeff"
PURPLE = "#6b3fa0"
PURPLE_FILL = "#f4eff9"
CRIMSON = "#9b2226"
CRIMSON_FILL = "#fdeeee"
GRID = "#cbd5cf"

FONT = "system-ui,-apple-system,Segoe UI,sans-serif"


def tok(path: str) -> str:
    """Return a canonical {{c:...}} token safely inside Python f-strings."""
    return "{{c:" + path + "}}"


def esc(s: str) -> str:
    return (
        s.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def svg_open(w: int, h: int, prefix: str, title: str, desc: str) -> list[str]:
    return [
        f'<svg viewBox="0 0 {w} {h}" role="group" '
        f'aria-labelledby="{prefix}-title {prefix}-desc" '
        f'xmlns="http://www.w3.org/2000/svg" font-family="{FONT}">',
        f'<title id="{prefix}-title">{esc(title)}</title>',
        f'<desc id="{prefix}-desc">{esc(desc)}</desc>',
        f'<rect x="0" y="0" width="{w}" height="{h}" rx="12" fill="{PAPER}" stroke="{GRID}" stroke-width="1"/>',
    ]


def defs_markers(prefix: str, colors: dict[str, str]) -> str:
    lines = ["<defs>"]
    for name, col in colors.items():
        lines.append(
            f'<marker id="{prefix}-arr-{name}" markerWidth="8" markerHeight="8" '
            f'refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse">'
            f'<path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="{col}"/></marker>'
        )
        lines.append(
            f'<marker id="{prefix}-arr-{name}-start" markerWidth="8" markerHeight="8" '
            f'refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse">'
            f'<path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="{col}"/></marker>'
        )
    lines.append("</defs>")
    return "\n".join(lines)


def dim_h(
    x1: float,
    x2: float,
    y: float,
    label: str,
    prefix: str,
    col: str = MUTED,
    above: bool = True,
    ext_from: float | None = None,
) -> str:
    out = []
    if ext_from is not None:
        out.append(
            f'<line x1="{x1:.1f}" y1="{ext_from:.1f}" x2="{x1:.1f}" y2="{y:.1f}" '
            f'stroke="{col}" stroke-width="0.8" stroke-dasharray="2 2"/>'
        )
        out.append(
            f'<line x1="{x2:.1f}" y1="{ext_from:.1f}" x2="{x2:.1f}" y2="{y:.1f}" '
            f'stroke="{col}" stroke-width="0.8" stroke-dasharray="2 2"/>'
        )
    out.append(
        f'<line x1="{x1:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y:.1f}" '
        f'stroke="{col}" stroke-width="1.1" '
        f'marker-start="url(#{prefix}-arr-dim-start)" marker-end="url(#{prefix}-arr-dim)"/>'
    )
    ly = y - 5 if above else y + 12
    mx = (x1 + x2) / 2
    out.append(
        f'<text x="{mx:.1f}" y="{ly:.1f}" text-anchor="middle" font-size="9.2" '
        f'font-weight="650" fill="{col}">{esc(label)}</text>'
    )
    return "\n".join(out)


def dim_v(
    x: float,
    y1: float,
    y2: float,
    label: str,
    prefix: str,
    col: str = MUTED,
    left: bool = True,
    ext_from: float | None = None,
) -> str:
    out = []
    if ext_from is not None:
        out.append(
            f'<line x1="{ext_from:.1f}" y1="{y1:.1f}" x2="{x:.1f}" y2="{y1:.1f}" '
            f'stroke="{col}" stroke-width="0.8" stroke-dasharray="2 2"/>'
        )
        out.append(
            f'<line x1="{ext_from:.1f}" y1="{y2:.1f}" x2="{x:.1f}" y2="{y2:.1f}" '
            f'stroke="{col}" stroke-width="0.8" stroke-dasharray="2 2"/>'
        )
    out.append(
        f'<line x1="{x:.1f}" y1="{y1:.1f}" x2="{x:.1f}" y2="{y2:.1f}" '
        f'stroke="{col}" stroke-width="1.1" '
        f'marker-start="url(#{prefix}-arr-dim-start)" marker-end="url(#{prefix}-arr-dim)"/>'
    )
    my = (y1 + y2) / 2
    lx = x - 8 if left else x + 12
    out.append(
        f'<text transform="rotate(-90 {lx:.1f} {my:.1f})" x="{lx:.1f}" y="{my:.1f}" '
        f'text-anchor="middle" font-size="9.2" font-weight="650" fill="{col}">{esc(label)}</text>'
    )
    return "\n".join(out)


def badge(cx: float, cy: float, text: str, fill: str, r: float = 11.0) -> str:
    return (
        f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{PAPER}" stroke-width="1.8"/>'
        f'<text x="{cx:.1f}" y="{cy + 3.5:.1f}" text-anchor="middle" font-size="9.2" '
        f'font-weight="800" fill="{PAPER}">{esc(text)}</text>'
    )


def header_band(w: int, title: str, subtitle: str, tag: str = "") -> str:
    out = [
        f'<rect x="1" y="1" width="{w - 2}" height="52" rx="11" fill="{SAGE}"/>',
        f'<line x1="1" y1="53" x2="{w - 1}" y2="53" stroke="{GRID}" stroke-width="1"/>',
        f'<text x="20" y="24" font-size="13.2" font-weight="800" letter-spacing="0.35" fill="{INK}">{esc(title)}</text>',
        f'<text x="20" y="42" font-size="10.2" fill="{BODY}">{esc(subtitle)}</text>',
    ]
    if tag:
        tw = max(98, len(tag) * 6.4 + 18)
        tx = w - 18 - tw
        out.append(
            f'<rect x="{tx:.1f}" y="14" width="{tw:.1f}" height="24" rx="5" '
            f'fill="{PAPER}" stroke="{TEAL}" stroke-width="1.1"/>'
        )
        out.append(
            f'<text x="{tx + tw / 2:.1f}" y="29.5" text-anchor="middle" font-size="9" '
            f'font-weight="750" letter-spacing="0.4" fill="{TEAL}">{esc(tag)}</text>'
        )
    return "\n".join(out)


def blueprint_grid(x: float, y: float, w: float, h: float, step: float = 20.0) -> str:
    out = [f'<g stroke="{GRID}" stroke-width="0.5" opacity="0.42">']
    gx = x + step
    while gx < x + w:
        out.append(f'<line x1="{gx:.1f}" y1="{y:.1f}" x2="{gx:.1f}" y2="{y + h:.1f}"/>')
        gx += step
    gy = y + step
    while gy < y + h:
        out.append(f'<line x1="{x:.1f}" y1="{gy:.1f}" x2="{x + w:.1f}" y2="{gy:.1f}"/>')
        gy += step
    out.append("</g>")
    return "\n".join(out)


# =============================================================================
# SVG 1: OPTIMAL MULTI-CARRIER TRANSDUCER & COMPUTE COUPLING LOOP (J1-J7)
# =============================================================================
def svg_coupling_loop() -> str:
    W, H = 960, 718
    p = svg_open(
        W,
        H,
        "cl",
        "Optimal multi-carrier transducer and compute coupling architecture",
        "Seven physical coupling junctions J1 through J7 linking the build chamber, zero-cable spine, holographic crystal vault, toroidal Heart, contractive or diamond geodesic Mind, and permanent digital Piece-D verifier while avoiding inner-loop analog-to-digital conversion.",
    )
    p.append(
        defs_markers(
            "cl",
            {
                "teal": TEAL,
                "gold": GOLD,
                "purple": PURPLE,
                "blue": BLUE,
                "copper": COPPER,
                "crimson": CRIMSON,
                "dim": MUTED,
            },
        )
    )
    p.append(
        header_band(
            W,
            "OPTIMAL TRANSDUCER-TO-COMPUTE COUPLING · MINIMUM-CONVERSION-WALL LOOP",
            "Seven physical junctions (J1–J7): keep fast settling wave-native; digitise once per frame on the compact boundary chord",
            "DESIGN · R2–R3 OPEN",
        )
    )

    # Domain legend row (y=60..80)
    legend = [
        (24, TEAL, "Acoustic / mechanical"),
        (182, GOLD, "Coherent optical wavefront"),
        (376, PURPLE, "Photorefractive / PCM (E → E*)"),
        (586, COPPER, "RF / microwave Heart"),
        (742, CRIMSON, "Permanent digital safety (Piece D)"),
    ]
    for lx, col, lbl in legend:
        p.append(f'<rect x="{lx}" y="63" width="11" height="11" rx="2.5" fill="{col}"/>')
        p.append(
            f'<text x="{lx + 16}" y="72.5" font-size="9.6" font-weight="600" fill="{BODY}">{esc(lbl)}</text>'
        )

    # Top Master Light Engine + Clock Bus (y=86..136)
    p.append(
        f'<rect x="20" y="86" width="920" height="48" rx="8" fill="{GOLD_FILL}" stroke="{GOLD}" stroke-width="1.4"/>'
    )
    comb_hdr = (
        f'MASTER COHERENT OPTICAL COMB ENGINE + SHARED CLOCK '
        f'({tok("clock_and_bus.xin_hz|mhz")} / {tok("clock_and_bus.sys_clk_hz|mhz")} MHz · '
        f'skew ≤ {tok("clock_and_bus.sync_skew_max_ns")} ns)'
    )
    p.append(
        f'<text x="480" y="106" text-anchor="middle" font-size="11.6" font-weight="800" fill="#6b5006">{esc(comb_hdr)}</text>'
    )
    p.append(
        f'<text x="480" y="124" text-anchor="middle" font-size="9.8" fill="#7c5d0a">'
        f'One phase-locked frequency comb feeds every optical cavity · Two-color gating: λ_gate writes M04; λ_read computes non-destructively · Optical LO for homodyne readout</text>'
    )

    # Left container: BUILD CHAMBER (x=20..268, y=158..582)
    p.append(
        f'<rect x="20" y="158" width="248" height="424" rx="10" fill="{SURFACE}" stroke="{TEAL}" stroke-width="1.5"/>'
    )
    p.append(
        f'<text x="144" y="177" text-anchor="middle" font-size="10.8" font-weight="800" letter-spacing="0.35" fill="{INK}">BUILD CHAMBER (SEPARATE CAVITY)</text>'
    )
    p.append(
        f'<text x="144" y="191" text-anchor="middle" font-size="8.9" fill="{MUTED}">Sound pushes 900,000× harder · Light senses &amp; locks</text>'
    )

    # J1 Box inside chamber (y=204..318)
    p.append(
        f'<rect x="32" y="204" width="224" height="114" rx="8" fill="{PAPER}" stroke="{TEAL}" stroke-width="1.4"/>'
    )
    p.append(
        f'<text x="48" y="223" font-size="11" font-weight="750" fill="{INK}">Chamber → Optical Carrier</text>'
    )
    j1_lines = [
        f'• Bulk LightRead: {tok("mosquito_smi.lightread_coef_rad_per_pa_m")} rad/(Pa·m)',
        "• X-1 / diaphragm boundary reflection",
        "• Sound rides as optical sidebands",
        "  (ω_opt ± Ω_ac) → homodyne wavefront",
        "• Zero inner-loop ADCs at ~10⁵ pixels",
    ]
    for i, ln in enumerate(j1_lines):
        p.append(
            f'<text x="40" y="{241 + 15 * i}" font-size="9.4" fill="{BODY}">{esc(ln)}</text>'
        )
    p.append(badge(32, 204, "J1", TEAL))

    # Mini Chamber Physics Graphic (y=330..408)
    p.append(
        f'<rect x="32" y="330" width="224" height="78" rx="8" fill="{SAGE}" stroke="{GRID}" stroke-width="1.1"/>'
    )
    p.append(f'<rect x="54" y="337" width="180" height="4.5" rx="2" fill="{TEAL}" opacity="0.8"/>')
    p.append(f'<rect x="54" y="396" width="180" height="4.5" rx="2" fill="{TEAL}" opacity="0.8"/>')
    pts = []
    for k in range(37):
        xx = 60 + k * 4.6
        yy = 369 + 11 * math.sin(k * math.pi / 9.0) * math.sin(k * math.pi / 36.0)
        pts.append(f"{xx:.1f},{yy:.1f}")
    p.append(
        f'<polyline points="{" ".join(pts)}" fill="none" stroke="{TEAL}" stroke-width="1.4" opacity="0.7"/>'
    )
    p.append(f'<line x1="42" y1="354" x2="246" y2="384" stroke="{GOLD}" stroke-width="1.3" stroke-dasharray="4 2"/>')
    p.append(f'<line x1="42" y1="384" x2="246" y2="354" stroke="{GOLD}" stroke-width="1.3" stroke-dasharray="4 2"/>')
    p.append(f'<circle cx="144" cy="369" r="6" fill="{COPPER}" stroke="{PAPER}" stroke-width="1.5"/>')
    p.append(f'<rect x="64" y="344" width="160" height="14" rx="4" fill="{PAPER}" fill-opacity="0.86"/>')
    p.append(
        f'<text x="144" y="354" text-anchor="middle" font-size="8.4" font-weight="700" fill="{INK}">Acoustic node + Optical AND-lock</text>'
    )
    p.append(f'<rect x="58" y="381" width="172" height="13" rx="3" fill="{PAPER}" fill-opacity="0.86"/>')
    p.append(
        f'<text x="144" y="390.5" text-anchor="middle" font-size="8.2" fill="{MUTED}">'
        f'{esc("Neutral matter only (q ≤ " + tok("electrostatics_and_matter_loop.max_bead_charge_pc") + " pC)")}</text>'
    )

    # J7 Box inside chamber (y=420..568)
    p.append(
        f'<rect x="32" y="420" width="224" height="148" rx="8" fill="{PAPER}" stroke="{GOLD}" stroke-width="1.4"/>'
    )
    p.append(
        f'<text x="48" y="439" font-size="11" font-weight="750" fill="{INK}">Direct Wave Actuation</text>'
    )
    j7_lines = [
        f'• R1–R2: 6+6 PZT-8 ({tok("clock_and_bus.pio_tick_ns")} ns PIO)',
        "  + head-mounted M05 cure + 6 SLMs",
        "• R3 T9: Optically-gated piezo film",
        "  1 shared AC rail + 1 projected",
        "  optical hologram → ~10⁵ pixels",
        "• Zero per-pixel copper drive wires",
        "• Stops only when J1 echo matches",
    ]
    for i, ln in enumerate(j7_lines):
        p.append(
            f'<text x="40" y="{457 + 15.2 * i:.1f}" font-size="9.4" fill="{BODY}">{esc(ln)}</text>'
        )
    p.append(badge(32, 420, "J7", GOLD))

    # Middle-Left Column: J2 SPINE & PHASE-CONJUGATE LINK (x=284..414, y=158..582)
    p.append(
        f'<rect x="284" y="158" width="130" height="424" rx="10" fill="{SAGE_DEEP}" stroke="{TEAL}" stroke-width="1.4"/>'
    )
    p.append(
        f'<text x="349" y="177" text-anchor="middle" font-size="10.8" font-weight="800" fill="{INK}">M02 SPINE</text>'
    )
    p.append(
        f'<text x="349" y="191" text-anchor="middle" font-size="8.9" fill="{MUTED}">Defeats fiber drift</text>'
    )

    # Upper return trunk card (y=204..352)
    p.append(
        f'<rect x="294" y="204" width="110" height="148" rx="7" fill="{PAPER}" stroke="{PURPLE}" stroke-width="1.3"/>'
    )
    p.append(
        f'<text x="349" y="222" text-anchor="middle" font-size="9.6" font-weight="750" fill="{PURPLE}">Afferent Return</text>'
    )
    j2u = [
        "SM fiber drifts",
        "43.8 rad/(m·K)",
        "───────────",
        "R2: 12-fibre 80 µm",
        "digital ribbon",
        "T8: 12 axial 1310 nm",
        "free-space beams",
        "T9: Double-pass",
        "PCM (E → E*) heals",
    ]
    for i, ln in enumerate(j2u):
        p.append(
            f'<text x="349" y="{238 + 12.8 * i:.1f}" text-anchor="middle" font-size="8.6" fill="{BODY}">{esc(ln)}</text>'
        )
    p.append(badge(294, 204, "J2", PURPLE))

    # Lower drive trunk card (y=420..568)
    p.append(
        f'<rect x="294" y="420" width="110" height="148" rx="7" fill="{PAPER}" stroke="{TEAL}" stroke-width="1.3"/>'
    )
    p.append(
        f'<text x="349" y="438" text-anchor="middle" font-size="9.6" font-weight="750" fill="{TEAL}">Certified Drive</text>'
    )
    j2d = [
        "Verified .fcode",
        "+ SLM pages",
        "───────────",
        "R2: Head-mounted",
        "M05 cure laser",
        "(no bend loss)",
        "T8: Hard-stop",
        "inductive power",
        "T9: Optical gate",
    ]
    for i, ln in enumerate(j2d):
        p.append(
            f'<text x="349" y="{454 + 12.8 * i:.1f}" text-anchor="middle" font-size="8.6" fill="{BODY}">{esc(ln)}</text>'
        )

    # Right container: PLINTH WAVE-NATIVE CORE & PERMANENT VERIFIER (x=430..940, y=158..582)
    p.append(
        f'<rect x="430" y="158" width="510" height="424" rx="10" fill="{SURFACE}" stroke="{INK}" stroke-width="1.5"/>'
    )
    p.append(
        f'<text x="685" y="177" text-anchor="middle" font-size="10.8" font-weight="800" letter-spacing="0.35" fill="{INK}">PLINTH WAVE-NATIVE COMPUTE &amp; STORAGE BAY (ZERO INNER ADC/DAC)</text>'
    )
    p.append(
        f'<text x="685" y="191" text-anchor="middle" font-size="9.1" fill="{MUTED}">All internal settling passes stay optical or RF · Only the compact final boundary chord hits digital silicon</text>'
    )

    # J3: M04 Holographic Store & PCM (x=444..674, y=204..348)
    p.append(
        f'<rect x="444" y="204" width="230" height="144" rx="8" fill="{PURPLE_FILL}" stroke="{PURPLE}" stroke-width="1.5"/>'
    )
    p.append(
        f'<text x="462" y="223" font-size="11" font-weight="750" fill="{PURPLE}">M04 · Store &amp; Passive PCM</text>'
    )
    j3_lines = [
        "• K-1 Fe:LiNbO₃ (10 mm → 8 cm³)",
        "• Two-color gating (R198): non-volatile",
        "• Parallel Bragg recall ⟨ψ_echo | ψ_k⟩",
        "  directly seeds M03 optically",
        "• Passive PCM (E → E*) supplies true",
        "  Hermitian adjoint W_fb = W_fwd†",
        "• Output tagged: inferred",
    ]
    for i, ln in enumerate(j3_lines):
        p.append(
            f'<text x="454" y="{241 + 15 * i}" font-size="9.3" fill="{BODY}">{esc(ln)}</text>'
        )
    p.append(badge(444, 204, "J3", PURPLE))

    # J4: Toroidal Heart (x=698..926, y=204..338)
    p.append(
        f'<rect x="698" y="204" width="228" height="134" rx="8" fill="{COPPER_FILL}" stroke="{COPPER}" stroke-width="1.5"/>'
    )
    p.append(
        f'<text x="716" y="223" font-size="11" font-weight="750" fill="{COPPER}">HEART · Toroidal Context (χ = 0)</text>'
    )
    j4_lines = [
        "• Damped complex resonators (#151):",
        "  m(t+1) = D·R(ωΔt)m(t) + B·e(t)",
        "• R1.5: 5.8 GHz 6-layer RF SIW PCB",
        "• R2: 12-laser planar φ-annulus",
        "• R3 T9: High-Q toroidal optical ring",
        "• Grounded by afferent errors (INS-51)",
    ]
    for i, ln in enumerate(j4_lines):
        p.append(
            f'<text x="708" y="{241 + 15 * i}" font-size="9.3" fill="{BODY}">{esc(ln)}</text>'
        )
    p.append(badge(698, 204, "J4", COPPER))

    # Evanescent Small-Gain Bridge pill between J4 and J5 (y=349..373, wider 224 px)
    p.append(
        f'<rect x="700" y="349" width="224" height="24" rx="12" fill="{CYAN_FILL}" stroke="{CYAN}" stroke-width="1.2"/>'
    )
    p.append(
        f'<text x="812" y="364.5" text-anchor="middle" font-size="8.8" font-weight="750" fill="{CYAN}">Evanescent tap κ = 0.05–0.15 (Small-Gain)</text>'
    )

    # J5: Contractive / Geodesic Mind (x=698..926, y=386..568)
    p.append(
        f'<rect x="698" y="386" width="228" height="182" rx="8" fill="{BLUE_FILL}" stroke="{BLUE}" stroke-width="1.5"/>'
    )
    p.append(
        f'<text x="716" y="405" font-size="11" font-weight="750" fill="{BLUE}">MIND · Contractive / Geodesic</text>'
    )
    j5_lines = [
        "• Strictly contractive settle (q < 1)",
        "• R1.5: FPGA BRAM Cadence (< 5 µs)",
        "• R2: Sb₂S₃ crossbar + 1.2 ns SiN",
        "• R3 T9: Achiral / double-gyroid",
        "  CVD-diamond geodesic (|ξ| < 10⁻¹²)",
        "• M GHz SAWs write Δn = −½n³p_eff·ε",
        "  across N waveguides → M·N weights",
        "• 10,000× Born–Oppenheimer split",
        "  (10 µs SAW frame · 1 ns light settle)",
    ]
    for i, ln in enumerate(j5_lines):
        p.append(
            f'<text x="708" y="{423 + 15.2 * i:.1f}" font-size="9.2" fill="{BODY}">{esc(ln)}</text>'
        )
    p.append(badge(698, 386, "J5", BLUE))

    # J6: PERMANENT DIGITAL SPINAL REFLEX & PIECE-D VERIFIER (x=444..674, y=386..568)
    p.append(
        f'<rect x="444" y="386" width="230" height="182" rx="8" fill="{CRIMSON_FILL}" stroke="{CRIMSON}" stroke-width="1.6"/>'
    )
    p.append(
        f'<text x="462" y="405" font-size="10.9" font-weight="800" fill="{CRIMSON}">PERMANENT VERIFIER (Piece D)</text>'
    )
    j6_lines = [
        "• FPGA / ASIC — NEVER DELETED",
        "• Taps ONLY compact settled chord",
        "  (12–62 ports, 100 Hz–10 kHz)",
        "• Tempo-1 < 1 ms hardware interlocks",
        f'• < {tok("desktop_geometry.plate_bending_stress_limit_mpa")} MPa glass CBF-QP filter',
        "• Exact F₂ / discrete parity check",
        "• measured | inferred firewall",
        "• Streams grounded error e(t) → Heart",
        "  & fresh LMQ8 calibration → Mind",
    ]
    for i, ln in enumerate(j6_lines):
        p.append(
            f'<text x="454" y="{423 + 15.2 * i:.1f}" font-size="9.2" fill="#5c1a1d">{esc(ln)}</text>'
        )
    p.append(badge(444, 386, "J6", CRIMSON))

    # Signal routing arrows across J1-J7 (cleanly terminating on outer containers so ZERO text is crossed!)
    p.append('<g fill="none" stroke-width="2">')
    p.append(f'<path d="M144 134 V156" stroke="{GOLD}" marker-end="url(#cl-arr-gold)"/>')
    p.append(f'<path d="M559 134 V156" stroke="{GOLD}" marker-end="url(#cl-arr-gold)"/>')
    p.append(f'<path d="M812 134 V156" stroke="{GOLD}" marker-end="url(#cl-arr-gold)"/>')
    # J1 -> J2 -> J3
    p.append(f'<path d="M256 261 H292" stroke="{GOLD}" marker-end="url(#cl-arr-gold)"/>')
    p.append(f'<path d="M404 261 H442" stroke="{PURPLE}" marker-end="url(#cl-arr-purple)"/>')
    # J3 <-> J4
    p.append(f'<path d="M674 252 H696" stroke="{PURPLE}" marker-end="url(#cl-arr-purple)"/>')
    p.append(f'<path d="M698 270 H676" stroke="{PURPLE}" marker-end="url(#cl-arr-purple)"/>')
    # J3 -> J5 Bragg optical seed
    p.append(
        f'<path d="M620 348 V366 H686 V428 H696" stroke="{GOLD}" marker-end="url(#cl-arr-gold)"/>'
    )
    # J4 -> Evanescent -> J5
    p.append(f'<path d="M812 338 V349" stroke="{COPPER}"/>')
    p.append(f'<path d="M812 373 V384" stroke="{BLUE}" marker-end="url(#cl-arr-blue)"/>')
    # J5 -> J6 compact boundary chord tap
    p.append(f'<path d="M698 476 H676" stroke="{CRIMSON}" marker-end="url(#cl-arr-crimson)"/>')
    # J6 -> J4 grounded error e(t)
    p.append(
        f'<path d="M559 386 V362 H686 V300 H696" stroke="{CRIMSON}" stroke-width="1.5" '
        f'stroke-dasharray="4 3" marker-end="url(#cl-arr-crimson)"/>'
    )
    # J6 -> J2 lower -> J7 certified drive
    p.append(f'<path d="M444 494 H406" stroke="{TEAL}" marker-end="url(#cl-arr-teal)"/>')
    p.append(f'<path d="M294 494 H258" stroke="{TEAL}" marker-end="url(#cl-arr-teal)"/>')
    p.append("</g>")

    # Bottom 3-column physical principles bar (y=596..700)
    cards = [
        (
            20,
            TEAL,
            "1 · CONVERSION WALL BROKEN",
            [
                "Internal dimension (10⁴–10⁶ modes) never crosses",
                "an ADC/DAC; only 12–62 boundary ports digitise",
                "once per frame at Piece-D Verifier.",
            ],
        ),
        (
            332,
            BLUE,
            "2 · STABILITY BY GEOMETRY",
            [
                "Fixed evanescent tap κ = 0.05–0.15 physically",
                "enforces Small-Gain stability so Heart memory",
                "never breaks Mind contraction (q < 1).",
            ],
        ),
        (
            644,
            GOLD,
            "3 · DUAL-SCALE SOUND + LIGHT",
            [
                "Chamber: sound writes matter, light senses/locks.",
                "T9 Diamond Core: GHz SAW writes Δn weights,",
                "optical waveguides settle M·N couplings in ns.",
            ],
        ),
    ]
    for cx, col, title, lines in cards:
        p.append(
            f'<rect x="{cx}" y="596" width="296" height="104" rx="8" fill="{SAGE}" stroke="{col}" stroke-width="1.2"/>'
        )
        p.append(
            f'<text x="{cx + 14}" y="618" font-size="10.2" font-weight="800" fill="{col}">{esc(title)}</text>'
        )
        for i, ln in enumerate(lines):
            p.append(
                f'<text x="{cx + 14}" y="{638 + 17 * i}" font-size="9.5" fill="{BODY}">{esc(ln)}</text>'
            )

    p.append("</svg>")
    return "\n".join(p)


# =============================================================================
# SVG 2: CARD 2B — 6-LAYER 5.8 GHz RF SIW TORUS HEART PCB CAD BLUEPRINT
# =============================================================================
def svg_card2b_rf_pcb() -> str:
    W, H = 960, 624
    p = svg_open(
        W,
        H,
        "rf",
        "CAD blueprint of Card 2B 6-layer 5.8 GHz RF SIW Torus Heart PCB inside HDR140",
        "Left panel shows the top plan view of the 54 by 140 mm Rogers RO4003C PCB seated inside the 58 by 150 mm HDR140 keep-out with 6 top L1 and 6 embedded L3 split-ring resonators coupled through L2 broadside aperture slots to form a genus-1 torus, stitched SIW via fences, two edge-launch NanoVNA ports, and the FPGA bias strip. Right panel shows the Z-axis clearance stackup inside the 22.5 mm HDR140 cavity and the magnified 6-layer hybrid copper-dielectric cross-section.",
    )
    p.append(
        defs_markers(
            "rf",
            {
                "teal": TEAL,
                "copper": COPPER,
                "crimson": CRIMSON,
                "blue": BLUE,
                "dim": MUTED,
            },
        )
    )
    p.append(
        header_band(
            W,
            "CAD BLUEPRINT · CARD 2B: 6-LAYER 5.8 GHz RF SIW TORUS HEART PCB (M03 R1.5)",
            "Exact Rev S HDR140 envelope (x = 30..88, y = −75..+75, z = 21.5..44.0 mm) · Rogers RO4003C / FR-4 hybrid · Axis 4 ≈ 0.5–1.0 · ≤ 2.0 W",
            "DERIVED · BOARD OPEN",
        )
    )

    # LEFT PANEL: PLAN VIEW (x=18..492, y=64..606)
    p.append(
        f'<rect x="18" y="64" width="474" height="542" rx="9" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.2"/>'
    )
    p.append(blueprint_grid(18, 64, 474, 542, 22))
    p.append(
        f'<text x="32" y="84" font-size="10.8" font-weight="800" fill="{INK}">A · TOP PLAN VIEW (HDR140 KEEP-OUT · 1:1 PROPORTIONAL)</text>'
    )

    sc = 2.95
    hx0 = 124.0
    hy0 = 118.0
    hw = 58.0 * sc
    hh = 150.0 * sc

    def mm_to_px(x_mm: float, y_mm: float) -> tuple[float, float]:
        return hx0 + (x_mm - 30.0) * sc, hy0 + (75.0 - y_mm) * sc

    # HDR140 dashed keep-out
    p.append(
        f'<rect x="{hx0:.1f}" y="{hy0:.1f}" width="{hw:.1f}" height="{hh:.1f}" rx="4" '
        f'fill="none" stroke="{CRIMSON}" stroke-width="1.4" stroke-dasharray="6 4"/>'
    )

    # PCB 54 x 140 mm
    px0, py0 = mm_to_px(32.0, 70.0)
    pw, ph = 54.0 * sc, 140.0 * sc
    p.append(
        f'<rect x="{px0:.1f}" y="{py0:.1f}" width="{pw:.1f}" height="{ph:.1f}" rx="4" '
        f'fill="#efe5cf" stroke="{COPPER}" stroke-width="1.8"/>'
    )

    # 4x M2.5 brass standoffs
    for mx in (35.5, 82.5):
        for my in (-66.5, 66.5):
            sx, sy = mm_to_px(mx, my)
            p.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="5.2" fill="#d4a017" stroke="{INK}" stroke-width="1"/>')
            p.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="2.2" fill="{PAPER}"/>')

    # RF Shield Fence perimeter (50 x 106 mm)
    shx, shy = mm_to_px(34.0, 68.0)
    shw, shh = 50.0 * sc, 106.0 * sc
    p.append(
        f'<rect x="{shx:.1f}" y="{shy:.1f}" width="{shw:.1f}" height="{shh:.1f}" rx="3" '
        f'fill="#f8f2e4" stroke="#64748b" stroke-width="2.2"/>'
    )

    # Stitched SIW ground via fence dots
    p.append('<g fill="#475569">')
    for step_mm in range(0, 51, 3):
        vx, vy1 = mm_to_px(34.0 + step_mm, 67.2)
        _, vy2 = mm_to_px(34.0 + step_mm, -37.2)
        p.append(f'<circle cx="{vx:.1f}" cy="{vy1:.1f}" r="1.2"/>')
        p.append(f'<circle cx="{vx:.1f}" cy="{vy2:.1f}" r="1.2"/>')
    for step_mm in range(3, 104, 3):
        vx1, vy = mm_to_px(34.8, 68.0 - step_mm)
        vx2, _ = mm_to_px(83.2, 68.0 - step_mm)
        p.append(f'<circle cx="{vx1:.1f}" cy="{vy:.1f}" r="1.2"/>')
        p.append(f'<circle cx="{vx2:.1f}" cy="{vy:.1f}" r="1.2"/>')
    p.append("</g>")

    # 12-node torus center at (x=59, y=+15)
    tcx, tcy = mm_to_px(59.0, 15.0)
    R_tor = 17.5 * sc
    r_res = 4.4 * sc

    p.append(
        f'<circle cx="{tcx:.1f}" cy="{tcy:.1f}" r="{R_tor:.1f}" fill="none" '
        f'stroke="{COPPER}" stroke-width="1" stroke-dasharray="3 3" opacity="0.5"/>'
    )

    # 6 Bottom L3 Resonators
    for k in range(6):
        ang = math.radians(30 + 60 * k)
        rx = tcx + R_tor * math.cos(ang)
        ry = tcy - R_tor * math.sin(ang)
        p.append(
            f'<circle cx="{rx:.1f}" cy="{ry:.1f}" r="{r_res:.1f}" fill="{BLUE_FILL}" '
            f'fill-opacity="0.45" stroke="{BLUE}" stroke-width="1.6" stroke-dasharray="4 2.5"/>'
        )
        p.append(
            f'<text x="{rx:.1f}" y="{ry + 3:.1f}" text-anchor="middle" font-size="8.2" '
            f'font-weight="700" fill="{BLUE}">B{k}</text>'
        )

    # 12 L2 Broadside Aperture Slots
    for k in range(12):
        ang = math.radians(15 + 30 * k)
        sx = tcx + R_tor * math.cos(ang)
        sy = tcy - R_tor * math.sin(ang)
        rot_deg = -math.degrees(ang)
        p.append(
            f'<rect x="{sx - 4.5:.1f}" y="{sy - 1.6:.1f}" width="9.0" height="3.2" rx="1" '
            f'transform="rotate({rot_deg:.1f} {sx:.1f} {sy:.1f})" fill="{CRIMSON}" opacity="0.9"/>'
        )

    # 6 Top L1 Split-Ring Resonators
    for k in range(6):
        ang = math.radians(60 * k)
        rx = tcx + R_tor * math.cos(ang)
        ry = tcy - R_tor * math.sin(ang)
        p.append(
            f'<circle cx="{rx:.1f}" cy="{ry:.1f}" r="{r_res:.1f}" fill="#fce7cc" '
            f'stroke="{COPPER}" stroke-width="2.4"/>'
        )
        gx = rx + r_res * math.cos(ang)
        gy = ry - r_res * math.sin(ang)
        p.append(f'<circle cx="{gx:.1f}" cy="{gy:.1f}" r="2.7" fill="{PAPER}" stroke="{INK}" stroke-width="1.1"/>')
        p.append(
            f'<text x="{rx:.1f}" y="{ry + 3.2:.1f}" text-anchor="middle" font-size="8.6" '
            f'font-weight="800" fill="{COPPER}">T{k}</text>'
        )

    p.append(f'<text x="{tcx:.1f}" y="{tcy - 4:.1f}" text-anchor="middle" font-size="8.4" font-weight="800" fill="{INK}">12-NODE</text>')
    p.append(f'<text x="{tcx:.1f}" y="{tcy + 7:.1f}" text-anchor="middle" font-size="8.1" font-weight="700" fill="{COPPER}">GENUS-1 TORUS</text>')

    # 2x Edge-launch SMA/SMP NanoVNA ports cleanly marked P1/P2 inside connector
    p1_x, p1_y = mm_to_px(86.0, 15.0)
    p2_x, p2_y = mm_to_px(86.0, -15.0)
    for sx, sy, plbl in ((p1_x, p1_y, "P1"), (p2_x, p2_y, "P2")):
        p.append(
            f'<rect x="{sx - 4:.1f}" y="{sy - 6.5:.1f}" width="16" height="13" rx="1.5" '
            f'fill="#d4a017" stroke="{INK}" stroke-width="1.1"/>'
        )
        p.append(
            f'<text x="{sx + 4:.1f}" y="{sy + 3:.1f}" text-anchor="middle" font-size="7.6" font-weight="800" fill="{INK}">{plbl}</text>'
        )

    # Bottom Bias / DAC / Interoception Strip (cleanly padded text!)
    bx, by = mm_to_px(35.0, -42.0)
    bw, bh = 48.0 * sc, 24.0 * sc
    p.append(
        f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="4" '
        f'fill="{SAGE_DEEP}" stroke="{TEAL}" stroke-width="1.3"/>'
    )
    p.append(f'<text x="{bx + bw / 2:.1f}" y="{by + 19:.1f}" text-anchor="middle" font-size="8.4" font-weight="800" fill="{INK}">BIAS &amp; INTEROCEPTION</text>')
    p.append(f'<text x="{bx + bw / 2:.1f}" y="{by + 35:.1f}" text-anchor="middle" font-size="7.7" fill="{BODY}">12-ch SPI DAC (SMV123x)</text>')
    p.append(f'<text x="{bx + bw / 2:.1f}" y="{by + 49:.1f}" text-anchor="middle" font-size="7.7" fill="{BODY}">I-Q tap + coax → Card 2A</text>')

    # CAD Dimension callouts
    p.append(dim_h(hx0, hx0 + hw, 102.0, "58.0 mm HDR140 (x = 30..88)", "rf", CRIMSON, True, hy0))
    p.append(dim_h(px0, px0 + pw, 586.0, "54.0 mm PCB", "rf", COPPER, False, py0 + ph))
    p.append(dim_v(74.0, hy0, hy0 + hh, "150.0 mm HDR140 (y = −75..+75)", "rf", CRIMSON, True, hx0))
    p.append(dim_v(102.0, py0, py0 + ph, "140.0 mm PCB", "rf", COPPER, True, px0))

    # Right-side callout annotations cleanly clear of SMA ports (x=320..484)
    callouts = [
        (322, 128, COPPER, "L1 Top: 6× Ø8.8 mm", "copper split-rings (T0–T5)"),
        (322, 174, BLUE, "L3 Embedded: 6× rings", "(B0–B5), rotated 30°"),
        (322, 220, CRIMSON, "L2 Broadside slots:", "12× vertical H-coupling", "non-planar torus (0 crossovers)"),
        (322, 282, "#475569", "SIW via fence ≤ 2.5 mm", "+ 50×106 mm shield frame", "(> 60 dB @ 160 kHz)"),
        (322, 376, GOLD, "P1 & P2: Edge-launch SMA", "flush to x = 88 mm hatch", "for 6.3 GHz NanoVNA"),
        (322, 496, TEAL, "Grounded bias (INS-51):", "AD7380 + TMP117 errors", "from Card 2A M.2 FPGA"),
    ]
    # Thin leader lines from P1 and P2 to the SMA callout box
    p.append(f'<path d="M{p1_x + 12:.1f} {p1_y:.1f} L316 376" stroke="{GOLD}" stroke-width="1" stroke-dasharray="3 2" fill="none"/>')
    p.append(f'<path d="M{p2_x + 12:.1f} {p2_y:.1f} L316 388" stroke="{GOLD}" stroke-width="1" stroke-dasharray="3 2" fill="none"/>')
    for cx, cy, col, *lines in callouts:
        p.append(
            f'<rect x="{cx - 6}" y="{cy - 12}" width="166" height="{14 * len(lines) + 8}" rx="5" '
            f'fill="{PAPER}" fill-opacity="0.95" stroke="{col}" stroke-width="1"/>'
        )
        for i, ln in enumerate(lines):
            fw = "750" if i == 0 else "500"
            p.append(
                f'<text x="{cx}" y="{cy + 14 * i}" font-size="8.7" font-weight="{fw}" fill="{col if i == 0 else BODY}">{esc(ln)}</text>'
            )

    # RIGHT TOP PANEL: Z-AXIS CLEARANCE IN HDR140 (x=504..942, y=64..328)
    p.append(
        f'<rect x="504" y="64" width="438" height="264" rx="9" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.2"/>'
    )
    p.append(
        f'<text x="518" y="84" font-size="10.8" font-weight="800" fill="{INK}">B · Z-AXIS CLEARANCE INSIDE HDR140 (22.5 mm CAP)</text>'
    )

    def z_to_y(z_mm: float) -> float:
        return 294.0 - (z_mm - 21.5) * 8.0

    y_ceil = z_to_y(44.0)
    y_flr = z_to_y(21.5)
    p.append(f'<rect x="556" y="{y_ceil - 10:.1f}" width="290" height="10" fill="#cbd5e1" stroke="{INK}" stroke-width="1.1"/>')
    p.append(f'<text x="701" y="{y_ceil - 2.2:.1f}" text-anchor="middle" font-size="8.2" font-weight="750" fill="{INK}">INS-15 THERMAL BAFFLE CEILING (z = 44.0 mm)</text>')
    p.append(f'<rect x="556" y="{y_flr:.1f}" width="290" height="10" fill="#94a3b8" stroke="{INK}" stroke-width="1.1"/>')
    p.append(f'<text x="701" y="{y_flr + 8.2:.1f}" text-anchor="middle" font-size="8.2" font-weight="750" fill="{PAPER}">PLINTH FLOOR DATUM (z = 21.5 mm)</text>')

    y_can_top = z_to_y(35.6)
    p.append(f'<rect x="572" y="{y_ceil:.1f}" width="258" height="{y_can_top - y_ceil:.1f}" fill="{TEAL_LIGHT}" fill-opacity="0.45"/>')
    p.append(f'<text x="701" y="{(y_ceil + y_can_top) / 2 + 3.5:.1f}" text-anchor="middle" font-size="9.8" font-weight="800" fill="{TEAL}">8.4 mm CLEARANCE HEADROOM</text>')

    y_pcb_top = z_to_y(26.1)
    y_pcb_bot = z_to_y(24.5)
    p.append(
        f'<rect x="578" y="{y_can_top:.1f}" width="218" height="{y_pcb_top - y_can_top:.1f}" rx="2" '
        f'fill="#e2e8f0" fill-opacity="0.82" stroke="#475569" stroke-width="2"/>'
    )
    p.append(f'<text x="687" y="{(y_can_top + y_pcb_top) / 2 - 4:.1f}" text-anchor="middle" font-size="9.2" font-weight="750" fill="{INK}">Nickel-Silver RF Shield Can</text>')
    p.append(f'<text x="687" y="{(y_can_top + y_pcb_top) / 2 + 10:.1f}" text-anchor="middle" font-size="8.3" fill="{BODY}">9.5 mm tall · cutaway lid · z_max = 35.6 mm</text>')

    p.append(f'<rect x="810" y="{y_pcb_top - 16:.1f}" width="24" height="16" fill="#d4a017" stroke="{INK}" stroke-width="1"/>')
    p.append(f'<text x="822" y="{y_pcb_top - 20:.1f}" text-anchor="middle" font-size="8" font-weight="700" fill="{INK}">SMA</text>')

    p.append(f'<rect x="572" y="{y_pcb_top:.1f}" width="244" height="{y_pcb_bot - y_pcb_top:.1f}" fill="#d97706" stroke="{INK}" stroke-width="1.1"/>')
    p.append(f'<text x="694" y="{(y_pcb_top + y_pcb_bot) / 2 + 3:.1f}" text-anchor="middle" font-size="8.2" font-weight="800" fill="{PAPER}">6-LAYER HYBRID PCB (1.6 mm)</text>')

    for sx in (584, 796):
        p.append(f'<rect x="{sx}" y="{y_pcb_bot:.1f}" width="12" height="{y_flr - y_pcb_bot:.1f}" fill="#d4a017" stroke="{INK}" stroke-width="1"/>')
    p.append(f'<text x="696" y="{(y_pcb_bot + y_flr) / 2 + 3.5:.1f}" text-anchor="middle" font-size="8.6" font-weight="650" fill="{BODY}">4× M2.5 brass standoffs (3.0 mm)</text>')

    p.append(dim_v(534.0, y_ceil, y_flr, "22.5 mm HDR140", "rf", CRIMSON, True, 556.0))
    p.append(dim_v(872.0, y_can_top, y_flr, "14.1 mm stack", "rf", INK, False, 846.0))
    p.append(dim_v(872.0, y_ceil, y_can_top, "8.4 mm", "rf", TEAL, False, 846.0))

    # RIGHT BOTTOM PANEL: MAGNIFIED 6-LAYER STACKUP (x=504..942, y=342..606)
    p.append(
        f'<rect x="504" y="342" width="438" height="264" rx="9" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.2"/>'
    )
    p.append(
        f'<text x="518" y="362" font-size="10.8" font-weight="800" fill="{INK}">C · MAGNIFIED 6-LAYER HYBRID STACKUP (1.60 mm)</text>'
    )

    layers = [
        ("L1 · RF Top (Cu 1 oz)", 14, "#d97706", PAPER, "6× split-rings (T0–T5) + SMV123x"),
        ("Core 1 · RO4003C (0.508 mm)", 24, "#efe5cf", INK, "ε_r = 3.55 · tan δ = 0.0027 · λ_g = 27.4"),
        ("L2 · Internal RF GND (slot)", 14, "#64748b", PAPER, "Broadside aperture → genus-1 torus"),
        ("Core 2 · RO4003C (0.508 mm)", 24, "#efe5cf", INK, "Symmetric embedded stripline cavity"),
        ("L3 · RF Embedded (Cu 1 oz)", 14, "#2563eb", PAPER, "6× rings (B0–B5, rotated 30°)"),
        ("L4 · Solid Faraday GND", 14, "#334155", PAPER, "Unbroken RF / digital EMI shield"),
        ("Prepreg · FR-4 (0.35 mm)", 18, "#d6e6da", INK, "Standard low-cost digital stack"),
        ("L5 · Digital Power & SPI", 13, "#186b60", PAPER, "Low-noise 3.3 V / 5 V LDOs + DACs"),
        ("L6 · Bottom Bias & Readout", 13, "#0f5249", PAPER, "λ/4 chokes + envelope/I-Q tap"),
    ]
    ly = 374
    for lbl, lh, fill, tcol, note in layers:
        p.append(f'<rect x="518" y="{ly}" width="218" height="{lh}" fill="{fill}" stroke="{INK}" stroke-width="0.7"/>')
        p.append(f'<text x="524" y="{ly + lh / 2 + 3.1:.1f}" font-size="8.3" font-weight="750" fill="{tcol}">{esc(lbl)}</text>')
        p.append(f'<text x="744" y="{ly + lh / 2 + 3.1:.1f}" font-size="8.2" fill="{BODY}">{esc(note)}</text>')
        ly += lh + 2

    # Broadside slot cleanly placed at right end of L2 bar (x=710..726), completely clear of text!
    l2_y = 374 + 16 + 26
    p.append(f'<rect x="710" y="{l2_y}" width="16" height="14" fill="{CRIMSON}"/>')
    p.append(
        f'<line x1="718" y1="{l2_y - 16}" x2="718" y2="{l2_y + 30}" stroke="{CRIMSON}" stroke-width="1.8" '
        f'marker-start="url(#rf-arr-crimson-start)" marker-end="url(#rf-arr-crimson)"/>'
    )

    # Bottom RF Specs Bar (padded cleanly inside 410 px box)
    p.append(f'<rect x="518" y="558" width="410" height="38" rx="6" fill="{GOLD_FILL}" stroke="{GOLD}" stroke-width="1.1"/>')
    p.append(
        f'<text x="723" y="573" text-anchor="middle" font-size="8.2" font-weight="800" fill="#6b5006">'
        f'f₀ = 5.80 GHz · Q_u ≈ 150–300 · τ ≈ 8–16 ns · Settle &lt; 150 ns (30,000× faster)</text>'
    )
    p.append(
        f'<text x="723" y="587" text-anchor="middle" font-size="8.0" fill="#7c5d0a">'
        f'Isolation &gt; 60 dB @ 160 kHz · ≤ 2.0 W (Card 2A+2B ≤ 5.0 W) · Round-26 R26.1–R26.4</text>'
    )

    p.append("</svg>")
    return "\n".join(p)


# =============================================================================
# SVG 3: REV S PLINTH OPTICAL FLOORPLAN (M03 R2 + M04 R2 + CARD 2A)
# =============================================================================
def svg_plinth_optical_r2() -> str:
    W, H = 960, 600
    p = svg_open(
        W,
        H,
        "po",
        "CAD blueprint of Rev S plinth optical floorplan for M03 R2, M04 R2 and permanent Card 2A",
        "Exact coordinate floorplan of the Ø188 mm Rev S plinth backplane showing HDR140 partitioned into the Master Light Seed rail, Sb2S3/SiN Optical Mind on a micro-channel cold plate, and the 12-laser 24-tap planar phi-annulus Optical Heart, linked by a rigid optical bridge to the HDR141 K-1 Fe:LiNbO3 crystal store and passive phase-conjugate mirror, with the permanent Card 2A FPGA in the M.2 slot. Right panel magnifies the golden-ratio phi-annulus and bottom panel shows the 22.5 mm Z-axis elevation.",
    )
    p.append(
        defs_markers(
            "po",
            {
                "teal": TEAL,
                "gold": GOLD,
                "purple": PURPLE,
                "blue": BLUE,
                "copper": COPPER,
                "crimson": CRIMSON,
                "dim": MUTED,
            },
        )
    )
    p.append(
        header_band(
            W,
            "CAD BLUEPRINT · REV S PLINTH OPTICAL FLOORPLAN (M03 R2 + M04 R2 + PERMANENT CARD 2A)",
            "Stages T5–T6 · Exact coordinates on Ø188 mm backplane · HDR140 3-zone optical bay + HDR141 K-1 PCM + M.2 FPGA Verifier",
            "DERIVED CAD · LOOP OPEN",
        )
    )

    # LEFT PANEL: PLINTH PLAN VIEW (x=18..618, y=64..444)
    p.append(
        f'<rect x="18" y="64" width="600" height="380" rx="9" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.2"/>'
    )
    p.append(blueprint_grid(18, 64, 600, 380, 20))
    p.append(
        f'<text x="32" y="84" font-size="10.8" font-weight="800" fill="{INK}">A · PLINTH FLOORPLAN (TRUE REV S mm DATUMS)</text>'
    )

    # Clean scale: 1.32 px/mm, origin at (352, 260) -> Ø240 top = 101.6, bottom = 418.4 (100% clear!)
    sc = 1.32
    ox, oy = 352.0, 260.0

    def c2p(x_mm: float, y_mm: float) -> tuple[float, float]:
        return ox + x_mm * sc, oy - y_mm * sc

    # Reference circles: Ø240 mm glass ID (dashed) and Ø188 mm backplane PCB
    p.append(
        f'<circle cx="{ox:.1f}" cy="{oy:.1f}" r="{120.0 * sc:.1f}" fill="none" '
        f'stroke="{GRID}" stroke-width="1.2" stroke-dasharray="6 4"/>'
    )
    p.append(
        f'<circle cx="{ox:.1f}" cy="{oy:.1f}" r="{94.0 * sc:.1f}" fill="{SAGE}" fill-opacity="0.55" '
        f'stroke="{TEAL}" stroke-width="1.5"/>'
    )
    p.append(
        f'<text x="{ox - 46:.1f}" y="{oy - 94.0 * sc + 18:.1f}" text-anchor="middle" font-size="8.2" font-weight="700" fill="{TEAL}">Ø188 mm Backplane</text>'
    )
    p.append(
        f'<text x="{ox:.1f}" y="{oy + 120.0 * sc + 12:.1f}" text-anchor="middle" font-size="8.0" fill="{MUTED}">Dashed reference: Ø240 mm glass cylinder ID</text>'
    )
    # Origin crosshair
    p.append(f'<line x1="{ox - 10}" y1="{oy}" x2="{ox + 10}" y2="{oy}" stroke="{MUTED}" stroke-width="0.9"/>')
    p.append(f'<line x1="{ox}" y1="{oy - 10}" x2="{ox}" y2="{oy + 10}" stroke="{MUTED}" stroke-width="0.9"/>')
    p.append(f'<text x="{ox + 5}" y="{oy + 11}" font-size="7.8" fill="{MUTED}">(0,0)</text>')

    # HDR141 (M04): x=-108..-66, y=-100..-40
    h141_x, h141_y = c2p(-108.0, -40.0)
    h141_w, h141_h = 42.0 * sc, 60.0 * sc
    p.append(
        f'<rect x="{h141_x:.1f}" y="{h141_y:.1f}" width="{h141_w:.1f}" height="{h141_h:.1f}" rx="4" '
        f'fill="{PURPLE_FILL}" stroke="{PURPLE}" stroke-width="1.6"/>'
    )
    kx, ky = c2p(-87.0, -70.0)
    ks = 10.0 * sc
    p.append(
        f'<rect x="{kx - ks / 2:.1f}" y="{ky - ks / 2:.1f}" width="{ks:.1f}" height="{ks:.1f}" '
        f'transform="rotate(22 {kx:.1f} {ky:.1f})" fill="#c084fc" stroke="{PURPLE}" stroke-width="1.6"/>'
    )
    p.append(
        f'<text x="{h141_x + h141_w / 2:.1f}" y="{h141_y + 12:.1f}" text-anchor="middle" font-size="8.0" font-weight="800" fill="{PURPLE}">HDR141</text>'
    )
    # Clean exterior callout box to the left of HDR141 (plenty of open space!)
    p.append(f'<rect x="30" y="328" width="160" height="58" rx="6" fill="{PAPER}" stroke="{PURPLE}" stroke-width="1.2"/>')
    p.append(f'<text x="110" y="344" text-anchor="middle" font-size="8.8" font-weight="800" fill="{PURPLE}">M04 · K-1 Fe:LiNbO₃</text>')
    p.append(f'<text x="110" y="358" text-anchor="middle" font-size="8.1" fill="{BODY}">10×10×10 mm Store + PCM</text>')
    p.append(f'<text x="110" y="372" text-anchor="middle" font-size="7.9" fill="{MUTED}">x=−108..−66, y=−100..−40</text>')
    p.append(f'<line x1="190" y1="356" x2="{h141_x:.1f}" y2="{ky:.1f}" stroke="{PURPLE}" stroke-width="1.1" stroke-dasharray="3 2"/>')

    # Permanent Card 2A FPGA in M.2 slot (drawn cleanly clear of optical paths!)
    m2x, m2y = c2p(-74.0, 56.0)
    m2w, m2h = 68.0 * sc, 24.0 * sc
    p.append(
        f'<rect x="{m2x:.1f}" y="{m2y:.1f}" width="{m2w:.1f}" height="{m2h:.1f}" rx="4" '
        f'fill="{CRIMSON_FILL}" stroke="{CRIMSON}" stroke-width="1.6"/>'
    )
    p.append(f'<text x="{m2x + m2w / 2:.1f}" y="{m2y + 13:.1f}" text-anchor="middle" font-size="7.3" font-weight="800" fill="{CRIMSON}">CARD 2A · M.2 FPGA</text>')
    p.append(f'<text x="{m2x + m2w / 2:.1f}" y="{m2y + 24.5:.1f}" text-anchor="middle" font-size="6.8" fill="#6b1d23">PERMANENT VERIFIER</text>')

    # M02 12-Fiber Digital Ribbon Spine port (clean exterior left-upper callout)
    spx, spy = c2p(-96.0, 14.0)
    p.append(f'<rect x="{spx - 18:.1f}" y="{spy:.1f}" width="46" height="26" rx="4" fill="{SAGE_DEEP}" stroke="{TEAL}" stroke-width="1.4"/>')
    p.append(f'<text x="{spx + 5:.1f}" y="{spy + 11.5:.1f}" text-anchor="middle" font-size="8.0" font-weight="800" fill="{TEAL}">M02</text>')
    p.append(f'<text x="{spx + 5:.1f}" y="{spy + 21.5:.1f}" text-anchor="middle" font-size="7.2" fill="{BODY}">12-fibre</text>')

    # HDR140 (M03): x=30..88, y=-75..+75
    h140_x, h140_y = c2p(30.0, 75.0)
    h140_w, h140_h = 58.0 * sc, 150.0 * sc
    p.append(
        f'<rect x="{h140_x:.1f}" y="{h140_y:.1f}" width="{h140_w:.1f}" height="{h140_h:.1f}" rx="4" '
        f'fill="{PAPER}" stroke="{INK}" stroke-width="1.8"/>'
    )

    # Zone C: Optical Heart (Planar phi-Annulus)
    zcx, zcy = c2p(33.0, 66.0)
    p.append(
        f'<rect x="{zcx:.1f}" y="{zcy:.1f}" width="{52.0 * sc:.1f}" height="{56.0 * sc:.1f}" rx="4" '
        f'fill="{COPPER_FILL}" stroke="{COPPER}" stroke-width="1.3"/>'
    )
    acx, acy = c2p(59.0, 38.0)
    p.append(f'<circle cx="{acx:.1f}" cy="{acy:.1f}" r="{23.0 * sc:.1f}" fill="#fde68a" fill-opacity="0.45" stroke="{COPPER}" stroke-width="1.6"/>')
    p.append(f'<circle cx="{acx:.1f}" cy="{acy:.1f}" r="{14.2 * sc:.1f}" fill="{PAPER}" stroke="{COPPER}" stroke-width="1.2"/>')
    for k in range(12):
        ang = math.radians(30 * k)
        p.append(f'<circle cx="{acx + 25.0 * sc * math.cos(ang):.1f}" cy="{acy - 25.0 * sc * math.sin(ang):.1f}" r="1.7" fill="{COPPER}"/>')
    p.append(f'<text x="{acx:.1f}" y="{acy - 2:.1f}" text-anchor="middle" font-size="7.2" font-weight="800" fill="{COPPER}">ZONE C</text>')
    p.append(f'<text x="{acx:.1f}" y="{acy + 7.5:.1f}" text-anchor="middle" font-size="6.9" font-weight="700" fill="{INK}">φ-Annulus</text>')

    # Zone B: Optical Mind
    zbx, zby = c2p(33.0, 6.0)
    zbw, zbh = 52.0 * sc, 54.0 * sc
    p.append(f'<rect x="{zbx:.1f}" y="{zby:.1f}" width="{zbw:.1f}" height="{zbh:.1f}" rx="4" fill="{BLUE_FILL}" stroke="{BLUE}" stroke-width="1.3"/>')
    for g in range(4):
        p.append(f'<line x1="{zbx + 11 + g * 14:.1f}" y1="{zby + 20:.1f}" x2="{zbx + 11 + g * 14:.1f}" y2="{zby + zbh - 18:.1f}" stroke="{BLUE}" stroke-width="0.85" opacity="0.45"/>')
        p.append(f'<line x1="{zbx + 7:.1f}" y1="{zby + 24 + g * 10:.1f}" x2="{zbx + zbw - 7:.1f}" y2="{zby + 24 + g * 10:.1f}" stroke="{BLUE}" stroke-width="0.85" opacity="0.45"/>')
    p.append(f'<text x="{zbx + zbw / 2:.1f}" y="{zby + 13:.1f}" text-anchor="middle" font-size="7.4" font-weight="800" fill="{BLUE}">ZONE B · MIND</text>')
    p.append(f'<text x="{zbx + zbw / 2:.1f}" y="{zby + zbh - 6:.1f}" text-anchor="middle" font-size="6.9" font-weight="700" fill="{INK}">Sb₂S₃ + SiN</text>')

    # Zone A: Master Light Seed Rail
    zax, zay = c2p(33.0, -52.0)
    zaw, zah = 52.0 * sc, 20.0 * sc
    p.append(f'<rect x="{zax:.1f}" y="{zay:.1f}" width="{zaw:.1f}" height="{zah:.1f}" rx="4" fill="{GOLD_FILL}" stroke="{GOLD}" stroke-width="1.3"/>')
    p.append(f'<text x="{zax + zaw / 2:.1f}" y="{zay + 11:.1f}" text-anchor="middle" font-size="7.2" font-weight="800" fill="#6b5006">ZONE A · SEED</text>')
    p.append(f'<text x="{zax + zaw / 2:.1f}" y="{zay + 21:.1f}" text-anchor="middle" font-size="6.8" fill="#7c5d0a">532/650/1310</text>')

    # Rigid Optical Bridge routed cleanly around Card 2A (ZERO line-over-box collisions!)
    corr_x = ox + 16.0 * sc  # clean vertical corridor at x = +16 mm between center and HDR140!
    p.append('<g fill="none" stroke-width="1.9">')
    # Seed laser -> K-1 (gold)
    p.append(f'<path d="M{zax:.1f} {zay + 13:.1f} H{kx + 18:.1f} L{kx + 6:.1f} {ky + 4:.1f}" stroke="{GOLD}" marker-end="url(#po-arr-gold)"/>')
    # K-1 PCM (E -> E*) -> Mind & up clean corridor -> Heart (purple)
    p.append(f'<path d="M{kx + 6:.1f} {ky - 4:.1f} L{kx + 32:.1f} {ky - 34:.1f} H{zbx - 2:.1f}" stroke="{PURPLE}" marker-end="url(#po-arr-purple)"/>')
    p.append(f'<path d="M{corr_x:.1f} {ky - 34:.1f} V{acy + 10:.1f} H{zcx - 2:.1f}" stroke="{PURPLE}" stroke-dasharray="4 2.5" marker-end="url(#po-arr-purple)"/>')
    # Card 2A <-> M03 chord tap (crimson) & Card 2A -> M02 digital spine (teal)
    p.append(
        f'<path d="M{m2x + m2w:.1f} {m2y + 15:.1f} H{zcx - 2:.1f}" stroke="{CRIMSON}" stroke-width="1.6" '
        f'marker-start="url(#po-arr-crimson-start)" marker-end="url(#po-arr-crimson)"/>'
    )
    p.append(f'<path d="M{m2x:.1f} {m2y + 15:.1f} H{spx + 5:.1f} V{spy:.1f}" stroke="{TEAL}" stroke-width="1.6" marker-end="url(#po-arr-teal)"/>')
    p.append("</g>")

    # Rigid Plinth Optical Bridge label pill cleanly placed below the beam
    p.append(f'<rect x="268" y="346" width="122" height="28" rx="4" fill="{PAPER}" fill-opacity="0.95" stroke="{PURPLE}" stroke-width="0.9"/>')
    p.append(f'<text x="329" y="358" text-anchor="middle" font-size="8.0" font-weight="750" fill="{PURPLE}">Rigid Optical Bridge</text>')
    p.append(f'<text x="329" y="369" text-anchor="middle" font-size="7.3" fill="{BODY}">λ_gate / λ_read + PCM</text>')

    # Clean CAD dimensions on HDR140 (completely clear of circles & labels!)
    p.append(dim_h(h140_x, h140_x + h140_w, 134.0, "58 mm HDR140", "po", INK, True, h140_y))
    p.append(dim_v(514.0, h140_y, h140_y + h140_h, "150 mm (y = −75..+75)", "po", INK, False, h140_x + h140_w))

    # RIGHT PANEL: MAGNIFIED 12-LASER PLANAR PHI-ANNULUS DETAIL (x=632..942, y=64..444)
    p.append(
        f'<rect x="632" y="64" width="310" height="380" rx="9" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.2"/>'
    )
    p.append(f'<text x="646" y="84" font-size="10.8" font-weight="800" fill="{INK}">B · PLANAR φ-ANNULUS HEART (2×)</text>')
    p.append(f'<text x="646" y="99" font-size="9.0" fill="{BODY}">R_out = 23.0 mm · R_in = 14.2 mm (R_out / φ) · 3.5 mm slab</text>')

    pcx, pcy = 787.0, 224.0
    r_out_px = 84.0
    r_in_px = 84.0 / 1.6180339887

    p.append(f'<circle cx="{pcx:.1f}" cy="{pcy:.1f}" r="{r_out_px:.1f}" fill="#fef3c7" fill-opacity="0.7" stroke="{COPPER}" stroke-width="2.2"/>')
    p.append(f'<circle cx="{pcx:.1f}" cy="{pcy:.1f}" r="{r_in_px:.1f}" fill="{PAPER}" stroke="{COPPER}" stroke-width="1.8"/>')
    p.append(f'<circle cx="{pcx:.1f}" cy="{pcy:.1f}" r="{r_out_px - 8:.1f}" fill="none" stroke="{GOLD}" stroke-width="1.4" stroke-dasharray="6 3"/>')
    p.append(f'<circle cx="{pcx:.1f}" cy="{pcy:.1f}" r="{r_in_px + 7:.1f}" fill="none" stroke="{PURPLE}" stroke-width="1.3" stroke-dasharray="5 3"/>')

    for k in range(12):
        ang = math.radians(30 * k)
        ca, sa = math.cos(ang), math.sin(ang)
        if k < 6:
            p.append(
                f'<line x1="{pcx + r_in_px * ca:.1f}" y1="{pcy - r_in_px * sa:.1f}" '
                f'x2="{pcx - r_in_px * ca:.1f}" y2="{pcy + r_in_px * sa:.1f}" '
                f'stroke="{GOLD}" stroke-width="0.9" opacity="0.55"/>'
            )
        p.append(f'<circle cx="{pcx + r_out_px * ca:.1f}" cy="{pcy - r_out_px * sa:.1f}" r="3.4" fill="{COPPER}" stroke="{PAPER}" stroke-width="0.8"/>')
        p.append(f'<circle cx="{pcx + r_in_px * ca:.1f}" cy="{pcy - r_in_px * sa:.1f}" r="2.8" fill="{PURPLE}" stroke="{PAPER}" stroke-width="0.8"/>')
        dx, dy = pcx + (r_out_px + 13) * ca, pcy - (r_out_px + 13) * sa
        p.append(
            f'<rect x="{dx - 5:.1f}" y="{dy - 3:.1f}" width="10" height="6" rx="1.5" '
            f'transform="rotate({-math.degrees(ang):.1f} {dx:.1f} {dy:.1f})" fill="{INK}"/>'
        )

    p.append(f'<circle cx="{pcx:.1f}" cy="{pcy:.1f}" r="22" fill="{PAPER}" fill-opacity="0.90" stroke="{GOLD}" stroke-width="1.1"/>')
    p.append(f'<text x="{pcx:.1f}" y="{pcy - 2:.1f}" text-anchor="middle" font-size="7.4" font-weight="800" fill="{INK}">12-BEAM</text>')
    p.append(f'<text x="{pcx:.1f}" y="{pcy + 8:.1f}" text-anchor="middle" font-size="7.0" font-weight="700" fill="#6b5006">POCKET</text>')

    p.append(f'<rect x="646" y="346" width="282" height="86" rx="6" fill="{PAPER}" stroke="{COPPER}" stroke-width="1.1"/>')
    p.append(f'<text x="656" y="363" font-size="8.9" font-weight="800" fill="{COPPER}">• 24 paired OD/ID Gaussian bulb taps</text>')
    p.append(f'<text x="656" y="378" font-size="8.6" fill="{BODY}">  Outer/inner toroidal WGMs + central interference</text>')
    p.append(f'<text x="656" y="394" font-size="8.9" font-weight="800" fill="{CRIMSON}">• Gate 5 → 6 Bench Blockers (OPEN):</text>')
    p.append(f'<text x="656" y="409" font-size="8.4" fill="#6b1d23">  (1) TARGET_REACHES_FREE_FIELD verification</text>')
    p.append(f'<text x="656" y="423" font-size="8.4" fill="#6b1d23">  (2) Per-port HAPTIC correction-stream FIFO</text>')

    # BOTTOM PANEL: Z-AXIS ELEVATION CUTAWAY (x=18..942, y=458..586)
    p.append(f'<rect x="18" y="458" width="924" height="128" rx="9" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.2"/>')
    p.append(f'<text x="32" y="477" font-size="10.6" font-weight="800" fill="{INK}">C · PLINTH Z-ELEVATION PROFILE (z = 21.5..44.0 mm · STRICT 22.5 mm CAP)</text>')

    ey_ceil, ey_flr = 494.0, 562.0
    p.append(f'<line x1="68" y1="{ey_ceil}" x2="922" y2="{ey_ceil}" stroke="{CRIMSON}" stroke-width="1.5" stroke-dasharray="5 3"/>')
    p.append(f'<line x1="68" y1="{ey_flr}" x2="922" y2="{ey_flr}" stroke="{INK}" stroke-width="1.6"/>')
    p.append(f'<text x="72" y="{ey_ceil - 4}" font-size="8.3" font-weight="750" fill="{CRIMSON}">INS-15 Thermal Baffle (z = 44.0 mm)</text>')
    p.append(f'<text x="72" y="{ey_flr + 12}" font-size="8.3" font-weight="750" fill="{INK}">Plinth Floor Datum (z = 21.5 mm)</text>')
    p.append(dim_v(46.0, ey_ceil, ey_flr, "22.5 mm", "po", CRIMSON, True, 68.0))

    ey_opt = 527.0
    p.append(f'<line x1="120" y1="{ey_opt}" x2="720" y2="{ey_opt}" stroke="{GOLD}" stroke-width="1.8" stroke-dasharray="6 3"/>')

    eblocks = [
        (106, 511, 98, 51, PURPLE_FILL, PURPLE, "HDR141 · K-1", "10 mm crystal + stage"),
        (252, 532, 108, 30, CRIMSON_FILL, CRIMSON, "M.2 Card 2A", "FPGA (4.5 mm)"),
        (394, 548, 146, 14, "#cbd5e1", INK, "DMLS cold plate (4 mm)", ""),
        (402, 520, 130, 28, BLUE_FILL, BLUE, "Zone B · Mind", "Sb₂S₃ / SiN (8 mm)"),
        (556, 519, 110, 15, COPPER_FILL, COPPER, "Zone C · φ-Annulus", ""),
        (684, 516, 102, 46, GOLD_FILL, GOLD, "Zone A · Seed", "14 mm laser + TEC"),
    ]
    for ex, ey, ew, eh, efill, ecol, t1, t2 in eblocks:
        p.append(f'<rect x="{ex}" y="{ey}" width="{ew}" height="{eh}" rx="3" fill="{efill}" stroke="{ecol}" stroke-width="1.3"/>')
        if t2:
            p.append(f'<text x="{ex + ew / 2:.1f}" y="{ey + eh / 2 - 2:.1f}" text-anchor="middle" font-size="8.2" font-weight="750" fill="{ecol}">{esc(t1)}</text>')
            p.append(f'<text x="{ex + ew / 2:.1f}" y="{ey + eh / 2 + 9.5:.1f}" text-anchor="middle" font-size="7.5" fill="{BODY}">{esc(t2)}</text>')
        else:
            p.append(f'<text x="{ex + ew / 2:.1f}" y="{ey + eh / 2 + 3:.1f}" text-anchor="middle" font-size="8.0" font-weight="750" fill="{ecol}">{esc(t1)}</text>')
    p.append('<rect x="570" y="534" width="8" height="28" fill="#94a3b8"/>')
    p.append('<rect x="644" y="534" width="8" height="28" fill="#94a3b8"/>')

    p.append(f'<rect x="802" y="501" width="128" height="54" rx="5" fill="{GOLD_FILL}" stroke="{GOLD}" stroke-width="1.1"/>')
    p.append('<text x="866" y="516" text-anchor="middle" font-size="8.2" font-weight="800" fill="#6b5006">M05 Cure Source:</text>')
    p.append(f'<text x="866" y="529" text-anchor="middle" font-size="7.7" fill="{BODY}">Mounts on Head Crown</text>')
    p.append(f'<text x="866" y="541" text-anchor="middle" font-size="7.5" fill="{BODY}">(avoids tight fibre bends</text>')
    p.append(f'<text x="866" y="551" text-anchor="middle" font-size="7.5" fill="{BODY}">across 265 mm lift)</text>')

    p.append("</svg>")
    return "\n".join(p)


# =============================================================================
# SVG 4: ULTIMATE BARREL T9 DUAL-ORGAN CORE & OPTICALLY-GATED APERTURE
# =============================================================================
def svg_t9_dual_organ_core() -> str:
    W, H = 960, 646
    p = svg_open(
        W,
        H,
        "t9",
        "CAD blueprint of Ultimate Barrel T9 dual-organ compute core and optically-gated chamber aperture",
        "Left panel shows the equatorial plan view inside the Ø1,240 by 550 mm T9 plinth: a central Ø150 mm achiral CVD-diamond acousto-optic geodesic Mind shell with 12 gold GHz SAW transducers and 12 cyan optical waveguides creating M times N photoelastic couplings, encircled by a concentric R_major 155 mm toroidal high-Q optical Heart ring linked by six radial evanescent small-gain bridges, flanked by the Master Light Comb Engine, 8 cm3 Fe:LiNbO3 Keeper Vault with passive PCM, and permanent digital Verifier Blade. Right panels show the full T9 Ultimate Barrel axial cutaway and the optically-gated photoconductive piezo film inset.",
    )
    p.append(
        defs_markers(
            "t9",
            {
                "teal": TEAL,
                "gold": GOLD,
                "purple": PURPLE,
                "blue": BLUE,
                "cyan": CYAN,
                "copper": COPPER,
                "crimson": CRIMSON,
                "dim": MUTED,
            },
        )
    )
    p.append(
        header_band(
            W,
            "CAD BLUEPRINT · ULTIMATE BARREL T9: DUAL-ORGAN CORE & OPTICALLY-GATED APERTURE",
            "Optimizing Compute §10 · Toroidal Heart Ring + CVD-Diamond SAW×Waveguide Geodesic Mind (M·N) + Permanent Verifier",
            "CLAIM / OPEN · GATES G1–G5",
        )
    )

    # LEFT PANEL: EQUATORIAL PLAN VIEW OF DUAL-ORGAN CORE (x=18..536, y=64..628)
    p.append(
        f'<rect x="18" y="64" width="518" height="564" rx="9" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.2"/>'
    )
    p.append(blueprint_grid(18, 64, 518, 564, 24))
    p.append(
        f'<text x="32" y="84" font-size="10.8" font-weight="800" fill="{INK}">A · T9 PLINTH DUAL-ORGAN CORE (EQUATORIAL PLAN VIEW)</text>'
    )
    p.append(
        f'<text x="32" y="99" font-size="9.0" fill="{BODY}">Inside Ø1,240 × 550 mm plinth (free of Rev S 22.5 mm flat-slot cap)</text>'
    )

    # Shifted slightly lower & compact so ZERO collision with Master Light Comb box!
    cx, cy = 277.0, 352.0
    R_heart = 134.0  # R_major = 155 mm
    r_geo = 70.0  # OD = 150 mm

    p.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="168" fill="none" stroke="{GRID}" stroke-width="1.2" stroke-dasharray="6 4"/>')

    # 6 Radial Evanescent Bridges
    for k in range(6):
        ang = math.radians(30 + 60 * k)
        x1, y1 = cx + (r_geo + 4) * math.cos(ang), cy - (r_geo + 4) * math.sin(ang)
        x2, y2 = cx + (R_heart - 10) * math.cos(ang), cy - (R_heart - 10) * math.sin(ang)
        p.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{CYAN}" stroke-width="3.8" opacity="0.75"/>')
        p.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{PAPER}" stroke-width="1.2" stroke-dasharray="3 2"/>')
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        p.append(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="5.2" fill="{CYAN_FILL}" stroke="{CYAN}" stroke-width="1.3"/>')

    # Concentric Toroidal High-Q Optical Heart Ring
    p.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R_heart:.1f}" fill="none" stroke="{TEAL}" stroke-width="20" opacity="0.22"/>')
    p.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R_heart + 10:.1f}" fill="none" stroke="{TEAL}" stroke-width="1.8"/>')
    p.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R_heart - 10:.1f}" fill="none" stroke="{TEAL}" stroke-width="1.8"/>')
    p.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{R_heart:.1f}" fill="none" stroke="{TEAL}" stroke-width="1.3" stroke-dasharray="10 6"/>')

    # Ring title cleanly placed above ring, 100% clear of top-left Master Light Comb & gold wire!
    p.append(
        f'<rect x="130" y="180" width="356" height="20" rx="4" fill="{PAPER}" fill-opacity="0.94" stroke="{TEAL}" stroke-width="0.9"/>'
    )
    p.append(
        f'<text x="308" y="193.2" text-anchor="middle" font-size="7.9" font-weight="800" fill="{TEAL}">'
        f'TOROIDAL HIGH-Q OPTICAL HEART RING (R_maj = 155 · r_min = 18 mm · χ = 0)</text>'
    )

    # Central CVD-Diamond Geodesic Mind Shell
    p.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r_geo:.1f}" fill="{BLUE_FILL}" stroke="{BLUE}" stroke-width="2.4"/>')
    p.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r_geo - 8:.1f}" fill="{PAPER}" fill-opacity="0.5" stroke="{BLUE}" stroke-width="1.1" stroke-dasharray="3 2"/>')

    ring1 = [(cx + 25 * math.cos(math.radians(60 * i)), cy - 25 * math.sin(math.radians(60 * i))) for i in range(6)]
    ring2 = [(cx + 51 * math.cos(math.radians(30 * i)), cy - 51 * math.sin(math.radians(30 * i))) for i in range(12)]
    p.append(f'<g stroke="{BLUE}" stroke-width="0.9" opacity="0.48" fill="none">')
    p.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ring1)}"/>')
    p.append(f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in ring2)}"/>')
    for i in range(6):
        x1, y1 = ring1[i]
        for j in ((2 * i - 1) % 12, (2 * i) % 12, (2 * i + 1) % 12):
            x2, y2 = ring2[j]
            p.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>')
    p.append("</g>")

    for rr in (19, 34, 48):
        p.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rr}" fill="none" stroke="{GOLD}" stroke-width="1.1" stroke-dasharray="4 3" opacity="0.72"/>')
    for k in range(6):
        ang = math.radians(15 + 30 * k)
        p.append(
            f'<line x1="{cx + (r_geo - 9) * math.cos(ang):.1f}" y1="{cy - (r_geo - 9) * math.sin(ang):.1f}" '
            f'x2="{cx - (r_geo - 9) * math.cos(ang):.1f}" y2="{cy + (r_geo - 9) * math.sin(ang):.1f}" '
            f'stroke="{CYAN}" stroke-width="1.1" opacity="0.65"/>'
        )

    for k in range(12):
        ang_s = math.radians(30 * k)
        sx, sy = cx + (r_geo + 2) * math.cos(ang_s), cy - (r_geo + 2) * math.sin(ang_s)
        p.append(
            f'<rect x="{sx - 3.8:.1f}" y="{sy - 5:.1f}" width="7.6" height="10" rx="1.5" '
            f'transform="rotate({-math.degrees(ang_s):.1f} {sx:.1f} {sy:.1f})" fill="#eab308" stroke="#713f12" stroke-width="1"/>'
        )
        ang_o = math.radians(15 + 30 * k)
        p.append(
            f'<circle cx="{cx + (r_geo + 3) * math.cos(ang_o):.1f}" cy="{cy - (r_geo + 3) * math.sin(ang_o):.1f}" '
            f'r="3.4" fill="{CYAN}" stroke="{PAPER}" stroke-width="0.9"/>'
        )

    # Central Diamond Mind badge (wider 126 px so zero edge touch!)
    p.append(f'<rect x="{cx - 63:.1f}" y="{cy - 22:.1f}" width="126" height="44" rx="6" fill="{PAPER}" fill-opacity="0.94" stroke="{BLUE}" stroke-width="1.2"/>')
    p.append(f'<text x="{cx:.1f}" y="{cy - 7:.1f}" text-anchor="middle" font-size="8.4" font-weight="800" fill="{BLUE}">CVD-DIAMOND MIND</text>')
    p.append(f'<text x="{cx:.1f}" y="{cy + 5:.1f}" text-anchor="middle" font-size="7.7" font-weight="700" fill="{INK}">OD 150 mm · M SAW × N opt</text>')
    p.append(f'<text x="{cx:.1f}" y="{cy + 16:.1f}" text-anchor="middle" font-size="7.4" fill="{MUTED}">Achiral / 2-gyroid · |ξ| &lt; 10⁻¹²</text>')

    # Small-Gain Evanescent Coupler Callout Pill (cleanly clear on right-top)
    p.append(f'<rect x="358" y="218" width="166" height="28" rx="5" fill="{CYAN_FILL}" stroke="{CYAN}" stroke-width="1.1"/>')
    p.append('<text x="441" y="230" text-anchor="middle" font-size="8.2" font-weight="800" fill="#0e7490">6× Evanescent Tap Bridges</text>')
    p.append(f'<text x="441" y="241" text-anchor="middle" font-size="7.5" fill="{BODY}">κ = 0.05–0.15 (Small-Gain lock)</text>')

    # 3 Flanking Plinth Modules
    p.append(f'<rect x="30" y="110" width="152" height="54" rx="7" fill="{GOLD_FILL}" stroke="{GOLD}" stroke-width="1.4"/>')
    p.append('<text x="106" y="127" text-anchor="middle" font-size="9.0" font-weight="800" fill="#6b5006">MASTER LIGHT COMB</text>')
    p.append(f'<text x="106" y="140" text-anchor="middle" font-size="8.0" fill="{BODY}">160×90×55 mm enclosure</text>')
    p.append('<text x="106" y="153" text-anchor="middle" font-size="7.8" fill="#7c5d0a">Feeds Heart, Mind &amp; 62 pods</text>')

    p.append(f'<rect x="30" y="514" width="174" height="66" rx="7" fill="{PURPLE_FILL}" stroke="{PURPLE}" stroke-width="1.5"/>')
    p.append(f'<text x="117" y="532" text-anchor="middle" font-size="9.0" font-weight="800" fill="{PURPLE}">8 cm³ KEEPER VAULT (M04)</text>')
    p.append(f'<text x="117" y="547" text-anchor="middle" font-size="8.0" fill="{BODY}">Fe:LiNbO₃ + Passive PCM (E→E*)</text>')
    p.append(f'<text x="117" y="560" text-anchor="middle" font-size="7.8" fill="{PURPLE}">Two-color non-destructive recall</text>')
    p.append(f'<text x="117" y="572" text-anchor="middle" font-size="7.6" fill="{MUTED}">Heals barrel trunk phase drift</text>')

    p.append(f'<rect x="348" y="514" width="174" height="66" rx="7" fill="{CRIMSON_FILL}" stroke="{CRIMSON}" stroke-width="1.5"/>')
    p.append(f'<text x="435" y="532" text-anchor="middle" font-size="9.0" font-weight="800" fill="{CRIMSON}">PERMANENT VERIFIER BLADE</text>')
    p.append('<text x="435" y="547" text-anchor="middle" font-size="8.0" fill="#6b1d23">FPGA / ASIC · 140×12×95 mm</text>')
    p.append('<text x="435" y="560" text-anchor="middle" font-size="7.8" fill="#6b1d23">Compact 62-pod chord tap ONLY</text>')
    p.append(f'<text x="435" y="572" text-anchor="middle" font-size="7.6" fill="{CRIMSON}">Tempo-1 safety + Piece-D check</text>')

    # Trunks connecting the 3 flanking modules to the Dual-Organ Core
    p.append('<g fill="none" stroke-width="2">')
    p.append(f'<path d="M88 164 V246 L166 276" stroke="{GOLD}" marker-end="url(#t9-arr-gold)"/>')
    p.append(f'<path d="M132 514 V468 L174 446" stroke="{PURPLE}" marker-end="url(#t9-arr-purple)"/>')
    p.append(f'<path d="M178 442 L138 464 V514" stroke="{PURPLE}" stroke-dasharray="4 2.5"/>')
    p.append(f'<path d="M380 448 L422 478 V512" stroke="{CRIMSON}" marker-end="url(#t9-arr-crimson)"/>')
    p.append("</g>")

    # Micro legend neatly padded inside 492 px box
    p.append(f'<rect x="30" y="592" width="492" height="24" rx="4" fill="{SAGE}"/>')
    p.append(
        f'<text x="276" y="607" text-anchor="middle" font-size="7.9" font-weight="700" fill="{INK}">'
        f'■ Gold = M GHz SAW (AlN/ScAlN)   ● Cyan = N optical waveguides   → M·N couplings (Δn = −½n³p_eff·ε)</text>'
    )

    # RIGHT TOP PANEL: T9 ULTIMATE BARREL AXIAL ELEVATION (x=550..942, y=64..424)
    p.append(f'<rect x="550" y="64" width="392" height="360" rx="9" fill="{SURFACE}" stroke="{GRID}" stroke-width="1.2"/>')
    p.append(f'<text x="564" y="84" font-size="10.8" font-weight="800" fill="{INK}">B · T9 BARREL AXIAL CUTAWAY</text>')
    p.append(f'<text x="564" y="98" font-size="8.9" fill="{BODY}">Ø920 mm chamber + 39 L quench + Ø1,240 × 550 mm plinth</text>')

    bx = 746.0
    p.append(f'<rect x="{bx - 122:.1f}" y="122" width="244" height="148" rx="10" fill="#dbeafe" fill-opacity="0.72" stroke="{BLUE}" stroke-width="1.4"/>')
    p.append(f'<rect x="{bx - 94:.1f}" y="132" width="188" height="128" rx="6" fill="{PAPER}" stroke="{TEAL}" stroke-width="1.8"/>')
    for k in range(7):
        px = bx - 72 + k * 24
        p.append(f'<rect x="{px - 5:.1f}" y="126" width="10" height="7" rx="1.5" fill="{TEAL}"/>')
        p.append(f'<rect x="{px - 5:.1f}" y="259" width="10" height="7" rx="1.5" fill="{TEAL}"/>')
    for py in (154, 182, 210, 238):
        p.append(f'<rect x="{bx - 101:.1f}" y="{py - 4}" width="8" height="8" rx="1.5" fill="{TEAL}"/>')
        p.append(f'<rect x="{bx + 93:.1f}" y="{py - 4}" width="8" height="8" rx="1.5" fill="{TEAL}"/>')

    p.append(f'<text x="{bx:.1f}" y="176" text-anchor="middle" font-size="10.0" font-weight="800" fill="{INK}">Ø920 × 8 mm CHAMBER</text>')
    p.append(f'<text x="{bx:.1f}" y="192" text-anchor="middle" font-size="8.7" fill="{TEAL}">62 Tri-Field Pods (Sound+Light+EM)</text>')
    p.append(f'<text x="{bx:.1f}" y="207" text-anchor="middle" font-size="8.3" fill="{BLUE}">39 L / 8.2 MJ Quench Water Jacket</text>')
    p.append(f'<text x="{bx:.1f}" y="222" text-anchor="middle" font-size="8.1" fill="{MUTED}">Optically-gated continuous aperture</text>')

    p.append(f'<rect x="{bx - 134:.1f}" y="274" width="268" height="16" rx="8" fill="#fed7aa" stroke="{COPPER}" stroke-width="1.5"/>')
    p.append(f'<text x="{bx:.1f}" y="285.2" text-anchor="middle" font-size="8.3" font-weight="800" fill="{COPPER}">10 kV L2 ENERGY-RECAPTURE BUS TORUS</text>')

    p.append(f'<rect x="{bx - 146:.1f}" y="294" width="292" height="100" rx="8" fill="{SAGE}" stroke="{INK}" stroke-width="1.6"/>')
    p.append(f'<circle cx="{bx:.1f}" cy="340" r="24" fill="{BLUE_FILL}" stroke="{BLUE}" stroke-width="1.8"/>')
    p.append(f'<text x="{bx:.1f}" y="343" text-anchor="middle" font-size="7.4" font-weight="800" fill="{BLUE}">Geodesic</text>')
    p.append(f'<path d="M{bx - 14:.1f} 361 L{bx - 24:.1f} 394 M{bx + 14:.1f} 361 L{bx + 24:.1f} 394 M{bx:.1f} 364 V394" stroke="{INK}" stroke-width="1.5"/>')
    p.append(f'<circle cx="{bx - 48:.1f}" cy="340" r="9" fill="{TEAL_LIGHT}" stroke="{TEAL}" stroke-width="1.8"/>')
    p.append(f'<circle cx="{bx + 48:.1f}" cy="340" r="9" fill="{TEAL_LIGHT}" stroke="{TEAL}" stroke-width="1.8"/>')
    p.append(f'<line x1="{bx - 39:.1f}" y1="340" x2="{bx - 24:.1f}" y2="340" stroke="{CYAN}" stroke-width="2.2"/>')
    p.append(f'<line x1="{bx + 24:.1f}" y1="340" x2="{bx + 39:.1f}" y2="340" stroke="{CYAN}" stroke-width="2.2"/>')
    p.append(f'<rect x="{bx - 134:.1f}" y="318" width="56" height="46" rx="4" fill="{PURPLE_FILL}" stroke="{PURPLE}" stroke-width="1.3"/>')
    p.append(f'<text x="{bx - 106:.1f}" y="338" text-anchor="middle" font-size="7.7" font-weight="800" fill="{PURPLE}">8 cm³</text>')
    p.append(f'<text x="{bx - 106:.1f}" y="350" text-anchor="middle" font-size="7.4" fill="{BODY}">Vault/PCM</text>')
    p.append(f'<rect x="{bx + 78:.1f}" y="318" width="56" height="46" rx="4" fill="{CRIMSON_FILL}" stroke="{CRIMSON}" stroke-width="1.3"/>')
    p.append(f'<text x="{bx + 106:.1f}" y="338" text-anchor="middle" font-size="7.7" font-weight="800" fill="{CRIMSON}">Verifier</text>')
    p.append(f'<text x="{bx + 106:.1f}" y="350" text-anchor="middle" font-size="7.4" fill="#6b1d23">Piece D</text>')

    p.append(f'<path d="M{bx - 106:.1f} 318 V266" stroke="{PURPLE}" stroke-width="1.8" stroke-dasharray="4 2" marker-end="url(#t9-arr-purple)"/>')
    p.append(f'<path d="M{bx + 106:.1f} 318 V266" stroke="{GOLD}" stroke-width="1.8" marker-end="url(#t9-arr-gold)"/>')

    for fx in (bx - 110, bx, bx + 110):
        p.append(f'<rect x="{fx - 14:.1f}" y="394" width="28" height="12" rx="3" fill="{INK}"/>')
    p.append(f'<text x="{bx:.1f}" y="417" text-anchor="middle" font-size="8.0" font-weight="700" fill="{MUTED}">3× Load-Cell Balance Feet · Plinth Ø1,240 × 550 mm (≥ 25 mm clearances)</text>')

    # RIGHT BOTTOM PANEL: J7 INSET — OPTICALLY-GATED PHOTOCONDUCTIVE PIEZO FILM (x=550..942, y=436..628)
    p.append(f'<rect x="550" y="436" width="392" height="192" rx="9" fill="{SURFACE}" stroke="{GOLD}" stroke-width="1.3"/>')
    p.append(f'<text x="564" y="456" font-size="10.4" font-weight="800" fill="{INK}">C · INSET J7: OPTICALLY-GATED PIEZO FILM (~10⁵ PIXELS)</text>')
    p.append(f'<text x="564" y="470" font-size="8.7" fill="{BODY}">1 shared AC rail + 1 projected hologram replaces 10⁵ drive wires</text>')

    # Label cleanly on LEFT clear of the 3 upward acoustic arrows!
    sx0, sw = 572, 344
    p.append(f'<text x="{sx0}" y="495" font-size="7.9" font-weight="750" fill="{TEAL}">Lit patches launch</text>')
    p.append(f'<text x="{sx0}" y="505" font-size="7.9" font-weight="750" fill="{TEAL}">acoustic wave →</text>')

    # 4-layer aperture stack moved down 16 px so upward arrows sit in pure empty space!
    p.append(f'<rect x="{sx0}" y="510" width="{sw}" height="8" fill="#475569"/>')
    p.append(f'<rect x="{sx0}" y="518" width="{sw}" height="22" fill="{TEAL_LIGHT}" stroke="{TEAL}" stroke-width="1.1"/>')
    p.append(f'<text x="{sx0 + 8}" y="532" font-size="8.2" font-weight="750" fill="{INK}">Continuous Piezo Film</text>')
    p.append(f'<rect x="{sx0}" y="540" width="{sw}" height="21" fill="#e2e8f0" stroke="#64748b" stroke-width="1.1"/>')
    p.append(f'<text x="{sx0 + 8}" y="553.5" font-size="8.2" font-weight="750" fill="#334155">Photoconductive Layer</text>')
    p.append(f'<rect x="{sx0}" y="561" width="{sw}" height="12" fill="{GOLD_FILL}" stroke="{GOLD}" stroke-width="1.1"/>')
    p.append(f'<text x="{sx0 + 8}" y="570" font-size="7.8" font-weight="800" fill="#6b5006">1 Shared Global AC Ultrasonic Rail (ITO transparent electrode)</text>')

    for lx in (728, 796, 864):
        p.append(f'<path d="M{lx} 604 V575" stroke="{GOLD}" stroke-width="2.8" marker-end="url(#t9-arr-gold)"/>')
        p.append(f'<rect x="{lx - 13}" y="540" width="26" height="21" fill="#fde047" opacity="0.88" stroke="{GOLD}" stroke-width="1"/>')
        p.append(f'<text x="{lx}" y="553.5" text-anchor="middle" font-size="7.5" font-weight="800" fill="#713f12">ON</text>')
        p.append(f'<rect x="{lx - 13}" y="518" width="26" height="22" fill="{TEAL}" opacity="0.35"/>')
        p.append(f'<path d="M{lx} 509 V486" stroke="{TEAL}" stroke-width="2" marker-end="url(#t9-arr-teal)"/>')

    p.append('<text x="762" y="553.5" text-anchor="middle" font-size="7.2" fill="#64748b">OFF</text>')
    p.append('<text x="830" y="553.5" text-anchor="middle" font-size="7.2" fill="#64748b">OFF</text>')
    p.append(
        '<text x="746" y="618" text-anchor="middle" font-size="8.0" font-weight="750" fill="#6b5006">'
        'Projected optical control wavefront from M03 / M05 (sets local amplitude &amp; phase)</text>'
    )

    p.append("</svg>")
    return "\n".join(p)


GENERATORS = {
    "COUPLING_LOOP": (ROOT / "docs" / "content" / "compute-control.md", svg_coupling_loop),
    "CARD2B_RF_PCB": (ROOT / "docs" / "content" / "cadence-memory.md", svg_card2b_rf_pcb),
    "PLINTH_OPTICAL_R2": (ROOT / "docs" / "content" / "cadence-memory.md", svg_plinth_optical_r2),
    "T9_DUAL_ORGAN_CORE": (ROOT / "docs" / "content" / "ultimate-replicator.md", svg_t9_dual_organ_core),
}


def assert_no_malformed_tokens(name: str, svg: str) -> None:
    if re.search(r"(?<!\{)\{c:", svg):
        raise ValueError(f"Malformed single-brace {{c: token in {name}")


def expand_tokens_for_preview(svg: str) -> str:
    """Expand {{c:...}} tokens from docs/canon.json for standalone preview renders."""
    canon = json.loads(CANON_PATH.read_text(encoding="utf-8"))["constants"]

    def repl(m: re.Match[str]) -> str:
        raw = m.group(1)
        path, *fmt = raw.split("|")
        val = canon
        for part in path.split("."):
            val = val[part]
        if fmt and fmt[0] == "mhz":
            v = val / 1e6
            return f"{int(v)}" if v == int(v) else f"{v:g}"
        return str(val)

    return re.sub(r"\{\{c:([^}]+)\}\}", repl, svg)


def splice_block(text: str, name: str, svg: str) -> str:
    begin = f"<!-- COMPUTE_SVG:{name}:BEGIN -->"
    end = f"<!-- COMPUTE_SVG:{name}:END -->"
    pat = re.compile(re.escape(begin) + r".*?" + re.escape(end), re.S)
    if not pat.search(text):
        raise ValueError(f"Missing markers {begin} .. {end}")
    block = f'{begin}\n<div class="diagram">\n{svg}\n</div>\n{end}'
    return pat.sub(lambda _: block, text, count=1)


def main(argv: list[str]) -> int:
    for name, (_, fn) in GENERATORS.items():
        assert_no_malformed_tokens(name, fn())

    if len(argv) >= 2 and argv[1] == "--dump":
        out_dir = Path(argv[2] if len(argv) > 2 else ".")
        out_dir.mkdir(parents=True, exist_ok=True)
        for name, (_, fn) in GENERATORS.items():
            svg = expand_tokens_for_preview(fn())
            dest = out_dir / f"{name.lower()}.svg"
            dest.write_text(svg, encoding="utf-8")
            print(f"Wrote {dest} ({len(svg)} bytes)")
        return 0

    check_only = "--check" in argv
    by_file: dict[Path, list[tuple[str, str]]] = {}
    for name, (md_path, fn) in GENERATORS.items():
        by_file.setdefault(md_path, []).append((name, fn()))

    drift = 0
    for md_path, items in by_file.items():
        orig = md_path.read_text(encoding="utf-8")
        updated = orig
        for name, svg in items:
            updated = splice_block(updated, name, svg)
        if check_only:
            if updated != orig:
                print(f"DRIFT: {md_path.relative_to(ROOT)} is out of sync with compute_architecture_svgs.py")
                drift += 1
        else:
            md_path.write_text(updated, encoding="utf-8")
            print(f"Updated {md_path.relative_to(ROOT)} ({', '.join(n for n, _ in items)})")

    if check_only:
        if drift:
            return 1
        print(f"PASS: all {len(GENERATORS)} compute architecture SVGs are in sync.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
