"""Reproducible Publication Engine for PRIME Engineering Handbook 2.0 (`#422`).

Builds the complete public-safe release bundle under `papers/prime_handbook_v2/`:
  1. `index.html`                           — Navigable rendered HTML Handbook 2.0 (all 20 sections,
                                              inline SVG lifecycle diagram, live filterable Capability Registry,
                                              audited POT #419 dashboard, and versioned changelog).
  2. `architecture_explorer_v2.html`        — Registry-driven Interactive Architecture Explorer consuming
                                              `coordination/PRIME_CAPABILITY_REGISTRY.json` & `#422` receipt.
  3. `PRIME_Engineering_Handbook_v2.0.pdf`  — Downloadable PDF edition (headless Chrome print-to-PDF or reportlab).
  4. `RELEASE_MANIFEST_v2.0.json`           — SHA-256 checksums, public/private leak audit, git HEAD, repro command.

Enforces strict public/private hygiene:
  - Reads directly from canonical `coordination/PRIME_ENGINEERING_HANDBOOK.md` and mirrors
    verbatim to `papers/prime_handbook_v2/PRIME_ENGINEERING_HANDBOOK_v2.0.md` (zero divergence).
  - Delegates private-term scanning to `tools/cto_git.py::scan_privacy_violations` AND fails
    loudly if ANY release file contains `/Users/`, sealed verifier secrets, or API tokens.
  - Never pushes to remote or alters repository visibility automatically from the build script.
"""

from __future__ import annotations

import hashlib
import html as html_lib
import json
from pathlib import Path
import re
import shutil
import subprocess
from typing import Any, Dict, List, Optional, Tuple

from tools.cto_git import scan_privacy_violations

ROOT = Path(__file__).resolve().parents[2]
PUB_DIR = ROOT / "papers" / "prime_handbook_v2"
HANDBOOK_MD_SRC = PUB_DIR / "PRIME_ENGINEERING_HANDBOOK_v2.0.md"
CANONICAL_HANDBOOK_MD = ROOT / "coordination" / "PRIME_ENGINEERING_HANDBOOK.md"
REGISTRY_PATH = ROOT / "coordination" / "PRIME_CAPABILITY_REGISTRY.json"
LIVE_419_RECEIPT_PATH = ROOT / "coordination" / "PRIME_INTEGRATION_RECEIPT_419_POT_LIVE.json"
CHANGELOG_PATH = ROOT / "coordination" / "HANDBOOK_2_0_CHANGELOG.md"
RECEIPT_422_PATH = ROOT / "holo" / "runs" / "bill_and_ted" / "bill_and_ted_vi_422_receipt.json"
RECEIPT_423_PATH = ROOT / "holo" / "runs" / "bill_and_ted" / "bill_and_ted_vii_423_receipt.json"
RECEIPT_424_PATH = ROOT / "holo" / "runs" / "bill_and_ted" / "project_spiral_424_receipt.json"
RECEIPT_426_PATH = ROOT / "holo" / "runs" / "bill_and_ted" / "spiral_ii_426_receipt.json"
RECEIPT_427_PATH = ROOT / "holo" / "runs" / "bill_and_ted" / "project_breaker_427_receipt.json"
RECEIPT_429_PATH = ROOT / "holo" / "runs" / "bill_and_ted" / "spiral_iii_429_receipt.json"
RECEIPT_431_PATH = ROOT / "holo" / "runs" / "bill_and_ted" / "logos_dna_semiosis_theseus_0_receipt.json"
RECEIPT_434_PATH = ROOT / "holo" / "runs" / "bill_and_ted" / "invariant_dna_0_434_receipt.json"
RECEIPT_436_PATH = ROOT / "holo" / "runs" / "bill_and_ted" / "depth_law_0_436_receipt.json"
RECEIPT_439_PATH = ROOT / "holo" / "runs" / "bill_and_ted" / "port_hamiltonian_dna_0_439_receipt.json"
RECEIPT_440_PATH = ROOT / "holo" / "runs" / "bill_and_ted" / "hankel_atlas_0_440_receipt.json"
RECEIPT_443_PATH = ROOT / "holo" / "runs" / "bill_and_ted" / "molecule_dna_0_443_receipt.json"
RECEIPT_444_PATH = ROOT / "holo" / "runs" / "bill_and_ted" / "meta_type_dna_0_444_receipt.json"
RECEIPT_446_PATH = ROOT / "holo" / "runs" / "bill_and_ted" / "composed_dna_0_446_receipt.json"
RECEIPT_450_PATH = ROOT / "holo" / "runs" / "bill_and_ted" / "zero_param_delta_dna_0_450_receipt.json"
RECEIPT_460_PATH = ROOT / "holo" / "runs" / "bill_and_ted" / "inferential_partial_crossing_0_460_receipt.json"
RECEIPT_464_PATH = ROOT / "holo" / "runs" / "bill_and_ted" / "regeneration_calculus_observer_0_464_receipt.json"
RECEIPT_471_PATH = ROOT / "holo" / "runs" / "bill_and_ted" / "schur_farkas_brain_0_471_receipt.json"

OUT_HTML = PUB_DIR / "index.html"
OUT_EXPLORER = PUB_DIR / "architecture_explorer_v2.html"
OUT_PDF = PUB_DIR / "PRIME_Engineering_Handbook_v2.0.pdf"
OUT_MANIFEST = PUB_DIR / "RELEASE_MANIFEST_v2.0.json"

FORBIDDEN_PUBLIC_PATTERNS = [
    "/Users/",
    "bt5_sealed_verifier_private",
    "bt7_sealed_verifier_private",
    "research/intake/",
    "ghp_",
    "sk-ant-",
    "AIzaSy",
]


def _sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _pretty_math(expr: str) -> str:
    """Convert LaTeX expressions to crisp offline-safe Unicode/HTML math."""
    s = expr.strip()
    # Handle structured commands first (recursive inner braces)
    s = re.sub(r"\\frac\{([^{}]+)\}\{([^{}]+)\}", r"(\1)/(\2)", s)
    s = re.sub(r"\\sqrt\{([^{}]+)\}", r"√\1", s)
    s = re.sub(r"\\overline\{([^{}]+)\}", r"conj(\1)", s)
    s = re.sub(r"\\tilde\{([^{}]+)\}", r"\1̃", s)
    s = re.sub(r"\\operatorname\{([^{}]+)\}", r"\1", s)
    s = re.sub(r"\\text\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\mathrm\{([^{}]+)\}", r"\1", s)
    s = re.sub(r"\\mathbb\{C\}", "ℂ", s)
    s = re.sub(r"\\mathbb\{R\}", "ℝ", s)
    s = re.sub(r"\\mathbb\{F\}", "𝔽", s)
    s = re.sub(r"\\mathbb\{Z\}", "ℤ", s)
    s = re.sub(r"\\mathbb\{E\}", "𝔼", s)
    s = re.sub(r"\\mathbb\{T\}", "𝕋", s)
    s = re.sub(r"\\pmod\s*([A-Za-z0-9]+)", r"(mod \1)", s)
    s = re.sub(r"\\pmod\{([^{}]+)\}", r"(mod \1)", s)
    s = re.sub(r"\\mathcal\{L\}", "𝓛", s)
    s = re.sub(r"\\mathcal\{O\}", "𝒪", s)
    s = re.sub(r"\\mathcal\{R\}", "ℛ", s)
    s = re.sub(r"\\mathcal\{W\}", "𝒲", s)

    # Longer tokens strictly BEFORE shorter prefixes (e.g. \top before \to)
    replacements = [
        (r"\leftrightarrow", "↔"),
        (r"\not\Rightarrow", "⇏"),
        (r"\Rightarrow", "⇒"),
        (r"\implies", "⇒"),
        (r"\varepsilon", "ε"),
        (r"\Lambda", "Λ"),
        (r"\Delta", "Δ"),
        (r"\Omega", "Ω"),
        (r"\Theta", "Θ"),
        (r"\Gamma", "Γ"),
        (r"\lfloor", "⌊"),
        (r"\rfloor", "⌋"),
        (r"\lambda", "λ"),
        (r"\kappa", "κ"),
        (r"\theta", "θ"),
        (r"\delta", "δ"),
        (r"\omega", "ω"),
        (r"\alpha", "α"),
        (r"\sigma", "σ"),
        (r"\equiv", "≡"),
        (r"\oint", "∮"),
        (r"\qquad", "   "),
        (r"\quad", "  "),
        (r"\dagger", "†"),
        (r"\sharp", "♯"),
        (r"\approx", "≈"),
        (r"\times", "×"),
        (r"\cdots", "⋯"),
        (r"\langle", "⟨"),
        (r"\rangle", "⟩"),
        (r"\cong", "≅"),
        (r"\circ", "∘"),
        (r"\cdot", "·"),
        (r"\rho", "ρ"),
        (r"\tau", "τ"),
        (r"\chi", "χ"),
        (r"\psi", "ψ"),
        (r"\phi", "φ"),
        (r"\sum", "∑"),
        (r"\min", "min"),
        (r"\max", "max"),
        (r"\log", "log"),
        (r"\exp", "exp"),
        (r"\top", "ᵀ"),
        (r"\neq", "≠"),
        (r"\pm", "±"),
        (r"\pi", "π"),
        (r"\le", "≤"),
        (r"\ge", "≥"),
        (r"\ll", "≪"),
        (r"\gg", "≫"),
        (r"\ln", "ln"),
        (r"\to", "→"),
        (r"\|", "‖"),
        (r"\;", "  "),
        (r"\,", " "),
        (r"^{-1}", "⁻¹"),
        (r"^{2}", "²"),
        (r"^{3}", "³"),
        (r"^{4}", "⁴"),
    ]
    for old, new in replacements:
        s = s.replace(old, new)
    # Second pass for \overline wrapping superscripts/subscripts like \overline{S⁻¹}
    s = re.sub(r"\\overline\{([^{}]+)\}", r"conj(\1)", s)
    # Handle subscripts/superscripts cleanly (two passes for nested braces)
    for _ in range(2):
        s = re.sub(r"_\{([^{}]+)\}", r"<sub>\1</sub>", s)
        s = re.sub(r"\^\{([^{}]+)\}", r"<sup>\1</sup>", s)
    s = re.sub(r"_([A-Za-z0-9ε])", r"<sub>\1</sub>", s)
    s = re.sub(r"\^([A-Za-z0-9\*†ᵀ♯])", r"<sup>\1</sup>", s)
    return f'<span class="math">{s}</span>'


def _inline_md(text: str) -> str:
    # Protect escaped literal dollars \$ before processing math
    protected = text.replace("\\$", "%%LIT_DOLLAR%%")
    esc = html_lib.escape(protected)
    # Protect inline code `...` spans FIRST so math inside code isn't altered
    code_slots: List[str] = []
    def _save_code(m: re.Match) -> str:
        code_slots.append(f"<code>{m.group(1)}</code>")
        return f"%%CODE_{len(code_slots) - 1}%%"
    esc = re.sub(r"`([^`]+)`", _save_code, esc)
    # Display math $$...$$ first, then inline math $...$
    esc = re.sub(r"\$\$([^$]+)\$\$", lambda m: f'<div class="math-block">{_pretty_math(m.group(1))}</div>', esc)
    esc = re.sub(r"\$([^$\n]+)\$", lambda m: _pretty_math(m.group(1)), esc)
    # Links [label](url)
    esc = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>',
        esc,
    )
    # Bold **...**
    esc = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", esc)
    # Italic *...*
    esc = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", esc)
    for idx, code_html in enumerate(code_slots):
        esc = esc.replace(f"%%CODE_{idx}%%", code_html)
    esc = esc.replace("%%LIT_DOLLAR%%", "$")
    return esc


def markdown_to_html_with_toc(md_text: str) -> Tuple[str, List[Tuple[str, str]]]:
    """Deterministic zero-dependency Markdown -> HTML converter with section anchors & TOC."""
    lines = md_text.splitlines()
    out: List[str] = []
    toc: List[Tuple[str, str]] = []
    in_code = False
    code_lang = ""
    code_buf: List[str] = []
    in_ul = False
    in_ol = False
    in_table = False
    table_rows: List[List[str]] = []

    def close_lists() -> None:
        nonlocal in_ul, in_ol
        if in_ul:
            out.append("</ul>")
            in_ul = False
        if in_ol:
            out.append("</ol>")
            in_ol = False

    def flush_table() -> None:
        nonlocal in_table, table_rows
        if not in_table:
            return
        if len(table_rows) >= 2:
            out.append('<div class="tbl-wrap"><table><thead><tr>')
            for cell in table_rows[0]:
                out.append(f"<th>{_inline_md(cell.strip())}</th>")
            out.append("</tr></thead><tbody>")
            for row in table_rows[2:]:
                out.append("<tr>")
                for cell in row:
                    out.append(f"<td>{_inline_md(cell.strip())}</td>")
                out.append("</tr>")
            out.append("</tbody></table></div>")
        in_table = False
        table_rows = []

    for raw in lines:
        line = raw.rstrip("\r\n")
        if line.strip().startswith("```"):
            close_lists()
            flush_table()
            if not in_code:
                in_code = True
                code_lang = line.strip()[3:].strip().lower()
                code_buf = []
            else:
                raw_block = "\n".join(code_buf)
                if code_lang == "mermaid":
                    if "SPIRAL2_CONTOUR" in raw_block:
                        out.append(SVG_SPIRAL_II_CONTOUR_DIAGRAM)
                    elif "BREAKER_NOISE" in raw_block:
                        out.append(SVG_BREAKER_NOISE_GEOMETRY_DIAGRAM)
                    elif "SPIRAL" in raw_block:
                        out.append(SVG_SPIRAL_DIAGRAM)
                    elif "RP2350" in raw_block or "STEEL" in raw_block:
                        out.append(SVG_POT_ARCH_DIAGRAM)
                    else:
                        out.append(SVG_LIFECYCLE_DIAGRAM)
                else:
                    out.append("<pre><code>" + html_lib.escape(raw_block) + "</code></pre>")
                in_code = False
                code_lang = ""
            continue
        if in_code:
            code_buf.append(line)
            continue

        if line.strip().startswith("|") and line.strip().endswith("|"):
            close_lists()
            inner = line.strip()[1:-1]
            # Protect pipes inside inline code `...` so `|v|` never splits a table cell!
            inner_safe = re.sub(r"`([^`]+)`", lambda m: "`" + m.group(1).replace("|", "%%PIPE%%") + "`", inner)
            cells = [c.replace("%%PIPE%%", "|") for c in re.split(r"(?<!\\)\|", inner_safe)]
            table_rows.append(cells)
            in_table = True
            continue
        else:
            flush_table()

        if not line.strip():
            close_lists()
            continue

        if line.strip() == "---":
            close_lists()
            out.append("<hr />")
            continue

        if line.startswith("# "):
            close_lists()
            out.append(f"<h1>{_inline_md(line[2:].strip())}</h1>")
            continue
        if line.startswith("## "):
            close_lists()
            title = line[3:].strip()
            slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
            toc.append((slug, title))
            out.append(f'<h2 id="{slug}">{_inline_md(title)}</h2>')
            continue
        if line.startswith("### "):
            close_lists()
            out.append(f"<h3>{_inline_md(line[4:].strip())}</h3>")
            continue
        if line.startswith("> "):
            close_lists()
            out.append(f"<blockquote>{_inline_md(line[2:].strip())}</blockquote>")
            continue
        if line.lstrip().startswith("- "):
            if in_ol:
                out.append("</ol>")
                in_ol = False
            if not in_ul:
                out.append("<ul>")
                in_ul = True
            out.append(f"<li>{_inline_md(line.lstrip()[2:].strip())}</li>")
            continue
        m_ol = re.match(r"^\s*\d+\.\s+(.*)$", line)
        if m_ol:
            if in_ul:
                out.append("</ul>")
                in_ul = False
            if not in_ol:
                out.append("<ol>")
                in_ol = True
            out.append(f"<li>{_inline_md(m_ol.group(1).strip())}</li>")
            continue

        close_lists()
        out.append(f"<p>{_inline_md(line.strip())}</p>")

    close_lists()
    flush_table()
    return "\n".join(out), toc


SVG_LIFECYCLE_DIAGRAM = """
<svg viewBox="0 0 1120 210" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;background:#0a1120;border:1px solid #23324e;border-radius:12px;margin:14px 0;">
  <defs>
    <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#38bdf8" />
    </marker>
  </defs>
  <text x="20" y="28" fill="#38bdf8" font-size="13" font-weight="700" font-family="system-ui,sans-serif">PRIME 2.0 — 6-STAGE UNIFIED COMPUTATIONAL LIFECYCLE &amp; MULTI-SUBSTRATE SIGNAL FLOW</text>
  <g font-family="system-ui,sans-serif" font-size="11" fill="#e7eef8">
    <rect x="20" y="48" width="155" height="92" rx="10" fill="#131e33" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="32" y="70" font-weight="700" fill="#38bdf8">1. FORMULATE</text>
    <text x="32" y="90" fill="#9fb2cc">Problem (#1)</text>
    <text x="32" y="106" fill="#9fb2cc">ObserverPatch (#3)</text>
    <text x="32" y="122" fill="#9fb2cc">Observable (#13)</text>
    <line x1="175" y1="94" x2="202" y2="94" stroke="#38bdf8" stroke-width="1.8" marker-end="url(#arr)"/>

    <rect x="205" y="48" width="158" height="92" rx="10" fill="#131e33" stroke="#a78bfa" stroke-width="1.5"/>
    <text x="217" y="70" font-weight="700" fill="#a78bfa">2. COMPRESS</text>
    <text x="217" y="90" fill="#9fb2cc">Ho-Kalman (#14/#23)</text>
    <text x="217" y="106" fill="#9fb2cc">Intertwiner RT=QR (#6)</text>
    <text x="217" y="122" fill="#9fb2cc">256 → Rank 1 / 4 / 6</text>
    <line x1="363" y1="94" x2="390" y2="94" stroke="#38bdf8" stroke-width="1.8" marker-end="url(#arr)"/>

    <rect x="393" y="48" width="165" height="92" rx="10" fill="#131e33" stroke="#10b981" stroke-width="1.5"/>
    <text x="405" y="70" font-weight="700" fill="#10b981">3. CHART &amp; ISA</text>
    <text x="405" y="90" fill="#9fb2cc">PhysicalChart S (#21)</text>
    <text x="405" y="106" fill="#9fb2cc">10-Op PRIME ISA</text>
    <text x="405" y="122" fill="#9fb2cc">Chronos-VI Scheduler</text>
    <line x1="558" y1="94" x2="585" y2="94" stroke="#38bdf8" stroke-width="1.8" marker-end="url(#arr)"/>

    <rect x="588" y="48" width="160" height="92" rx="10" fill="#131e33" stroke="#f59e0b" stroke-width="1.5"/>
    <text x="600" y="70" font-weight="700" fill="#f59e0b">4. EXECUTE</text>
    <text x="600" y="90" fill="#9fb2cc">CPU / GPU / ANE</text>
    <text x="600" y="106" fill="#9fb2cc">POT v2.7 (Live #419)</text>
    <text x="600" y="122" fill="#9fb2cc">BATS / ZER (Read-Only)</text>
    <line x1="748" y1="94" x2="775" y2="94" stroke="#38bdf8" stroke-width="1.8" marker-end="url(#arr)"/>

    <rect x="778" y="48" width="150" height="92" rx="10" fill="#131e33" stroke="#10b981" stroke-width="1.5"/>
    <text x="790" y="70" font-weight="700" fill="#10b981">5. VERIFY t=0</text>
    <text x="790" y="90" fill="#9fb2cc">Witness Lift (#11/#16)</text>
    <text x="790" y="106" fill="#9fb2cc">External Verifier (#12)</text>
    <text x="790" y="122" fill="#9fb2cc">Counterfactual Gap</text>
    <line x1="928" y1="94" x2="955" y2="94" stroke="#38bdf8" stroke-width="1.8" marker-end="url(#arr)"/>

    <rect x="958" y="48" width="142" height="92" rx="10" fill="#131e33" stroke="#a78bfa" stroke-width="1.5"/>
    <text x="970" y="70" font-weight="700" fill="#a78bfa">6. ACCUMULATE</text>
    <text x="970" y="90" fill="#9fb2cc">5-Level Knowledge</text>
    <text x="970" y="106" fill="#9fb2cc">D8/D9 Templates</text>
    <text x="970" y="122" fill="#9fb2cc">OOD Safe Fallback</text>

    <path d="M 1029 140 L 1029 178 L 284 178 L 284 144" fill="none" stroke="#a78bfa" stroke-width="1.4" stroke-dasharray="5,4" marker-end="url(#arr)"/>
    <text x="530" y="196" fill="#a78bfa" font-size="11">Cumulative Verified Knowledge Feedback Loop (Zero Unverified Smuggling — Lean BillAndTedVI/VII)</text>
  </g>
</svg>
"""

SVG_POT_ARCH_DIAGRAM = """
<svg viewBox="0 0 1120 220" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;background:#0a1120;border:1px solid #23324e;border-radius:12px;margin:14px 0;">
  <defs>
    <marker id="arr-pot" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#10b981" />
    </marker>
  </defs>
  <text x="20" y="26" fill="#10b981" font-size="13" font-weight="700" font-family="system-ui,sans-serif">POT CHRONOS VI–VII — HOST COMPILER, RP2350-ZERO CONTROLLER &amp; 304SS STEEL SUBSTRATE SIGNAL FLOW</text>
  <g font-family="system-ui,sans-serif" font-size="11" fill="#e7eef8">
    <rect x="20" y="44" width="290" height="140" rx="10" fill="#131e33" stroke="#38bdf8" stroke-width="1.5"/>
    <text x="34" y="66" font-weight="700" fill="#38bdf8">HOST OBSERVER &amp; PRIME COMPILER</text>
    <text x="34" y="88" fill="#9fb2cc">• Ho-Kalman MinReal (256 → rank 4)</text>
    <text x="34" y="106" fill="#9fb2cc">• PhysicalChart S &amp; MinPoly Synthesis</text>
    <text x="34" y="124" fill="#9fb2cc">• Serial Firewall (POT 57420812DFD04E6F)</text>
    <text x="34" y="142" fill="#9fb2cc">• Sovereign External t=0 Verifier</text>
    <text x="34" y="162" fill="#6ee7b7">CPU_M5: 0.010 ms/inst (Exact Reference)</text>

    <line x1="310" y1="95" x2="365" y2="95" stroke="#10b981" stroke-width="1.8" marker-end="url(#arr-pot)"/>
    <text x="337" y="84" text-anchor="middle" fill="#9fb2cc" font-size="9">F, W, B</text>

    <rect x="368" y="44" width="335" height="140" rx="10" fill="#131e33" stroke="#f59e0b" stroke-width="1.5"/>
    <text x="382" y="66" font-weight="700" fill="#f59e0b">RP2350-ZERO (pot_v2_fw v2.7 | GP16 LOCKED)</text>
    <text x="382" y="88" fill="#9fb2cc">• Core-0: USB CLI + PIO TX (L0..L4, L6..L8)</text>
    <text x="382" y="106" fill="#9fb2cc">• Core-1: 250 kS/s DMA (MMODE / SW_MODE 1,4,6)</text>
    <text x="382" y="124" fill="#9fb2cc">• 12-bit Diff ADC: L10 &amp; L11 @ 125 kS/s/ch</text>
    <text x="382" y="142" fill="#9fb2cc">• Tier-2 Closed-Loop: 37.5k–195k MCU ops</text>
    <text x="382" y="162" fill="#fde68a">• Tier-3 Autonomous 7E: 0 MCU loop ops!</text>

    <line x1="703" y1="95" x2="758" y2="95" stroke="#10b981" stroke-width="1.8" marker-end="url(#arr-pot)"/>
    <text x="708" y="86" fill="#9fb2cc" font-size="9.5">TX + Pump</text>

    <rect x="762" y="44" width="338" height="140" rx="10" fill="#131e33" stroke="#10b981" stroke-width="1.5"/>
    <text x="776" y="66" font-weight="700" fill="#10b981">PASSIVE 304SS STEEL LID (Ø275×0.5mm)</text>
    <text x="776" y="88" fill="#9fb2cc">• 12× Ø15mm PZT-8 (7.1–41.5 kHz, Q=247–658)</text>
    <text x="776" y="106" fill="#9fb2cc">• Native 2f / f0+f2 Parametric Conjugation</text>
    <text x="776" y="124" fill="#9fb2cc">• Live 7A: 24/24 t=0 (Gap 0.9167) | 7C L2∘L1</text>
    <text x="776" y="142" fill="#9fb2cc">• Live 7E Steel ODE: 0.0793 rel err (12 RHS)</text>
    <text x="776" y="162" fill="#cbd5e1">• Tier-1 TMUX1108 ($18 BOM): PROPOSED_UNBUILT</text>

    <path d="M 930 184 L 930 205 L 165 205 L 165 186" fill="none" stroke="#38bdf8" stroke-width="1.4" stroke-dasharray="5,4" marker-end="url(#arr-pot)"/>
    <text x="410" y="201" fill="#38bdf8" font-size="10.5">Coherent I/Q Demodulation → Chart Decode S → External t=0 Witness Verification (fifo=0, clip=0)</text>
  </g>
</svg>
"""

SVG_SPIRAL_DIAGRAM = """
<svg viewBox="0 0 1120 270" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;background:#0a1120;border:1px solid #23324e;border-radius:12px;margin:14px 0;">
  <defs>
    <marker id="arr-sp" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#38bdf8" />
    </marker>
    <marker id="arr-sp-g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#10b981" />
    </marker>
  </defs>
  <text x="20" y="26" fill="#38bdf8" font-size="13" font-weight="700" font-family="system-ui,sans-serif">PROJECT SPIRAL (#424) — UNITARY ROTATION / TRAPPED ORBIT VS. PRIME ADAPTIVE COMPUTATIONAL SPIRAL</text>
  <g font-family="system-ui,sans-serif" font-size="11" fill="#e7eef8">
    <!-- Left panel: Unitary Grover / Fixed Trapped Circle -->
    <rect x="20" y="42" width="335" height="210" rx="10" fill="#131e33" stroke="#f43f5e" stroke-width="1.3"/>
    <text x="34" y="64" font-weight="700" fill="#f43f5e">FIXED OPERATOR / UNITARY GROVER</text>
    <circle cx="187" cy="146" r="64" fill="none" stroke="#f43f5e" stroke-width="2" stroke-dasharray="6,4"/>
    <circle cx="187" cy="146" r="34" fill="none" stroke="#f59e0b" stroke-width="1.4" stroke-dasharray="3,3"/>
    <circle cx="251" cy="146" r="5" fill="#f43f5e"/>
    <text x="187" y="143" text-anchor="middle" fill="#fda4af" font-size="10" font-weight="700">Constant Dim N=256</text>
    <text x="187" y="158" text-anchor="middle" fill="#fde68a" font-size="9.5">Grover Overshoots (M=4 → 0.02)</text>
    <text x="187" y="232" text-anchor="middle" fill="#9fb2cc" font-size="10">Fixed Trap Stagnates at Residual 0.50+</text>

    <!-- Right panel: Contracting Adaptive Computational Spiral -->
    <rect x="378" y="42" width="722" height="210" rx="10" fill="#131e33" stroke="#10b981" stroke-width="1.5"/>
    <text x="394" y="64" font-weight="700" fill="#10b981">PRIME ADAPTIVE COMPUTATIONAL SPIRAL: x(k+1) = F_θ(x(k)),  θ(k+1) = G(θ(k), y(k))</text>

    <!-- Contracting inward spiral curve on left half of right panel -->
    <path d="M 525 148
             C 525 84, 425 84, 425 148
             C 425 204, 510 204, 510 152
             C 510 108, 444 108, 444 150
             C 444 182, 492 182, 492 150
             C 492 128, 464 128, 464 148"
          fill="none" stroke="#38bdf8" stroke-width="2.4" marker-end="url(#arr-sp-g)"/>
    <circle cx="476" cy="148" r="7" fill="#10b981"/>
    <text x="488" y="232" text-anchor="middle" fill="#6ee7b7" font-size="9.5" font-weight="700">Monotone Attractor → Exact t=0 Witness</text>
    <text x="422" y="96" fill="#9fb2cc" font-size="9">Rev 0 (N=256)</text>
    <text x="518" y="106" fill="#a78bfa" font-size="9">Rev 1 (r=16)</text>
    <text x="514" y="198" fill="#38bdf8" font-size="9">Rev 2 (Cut r=4)</text>

    <!-- Revolution steps table/pipeline on right half -->
    <rect x="595" y="78" width="486" height="28" rx="6" fill="#0f172a" stroke="#334155"/>
    <text x="607" y="96" fill="#e2e8f0" font-size="10"><tspan font-weight="700" fill="#38bdf8">Rev 0→1:</tspan> Shor FFT / Ho-Kalman SVD collapses N=256 → r=16 (+12 dB SNR)</text>

    <rect x="595" y="112" width="486" height="28" rx="6" fill="#0f172a" stroke="#334155"/>
    <text x="607" y="130" fill="#e2e8f0" font-size="10"><tspan font-weight="700" fill="#a78bfa">Rev 1→2:</tspan> Orbit-to-Cut shatters trap (ρ(K): 1.0 → 0.0) &amp; MinReal r=16 → 4</text>

    <rect x="595" y="146" width="486" height="28" rx="6" fill="#0f172a" stroke="#334155"/>
    <text x="607" y="164" fill="#e2e8f0" font-size="10"><tspan font-weight="700" fill="#f59e0b">Rev 2→3:</tspan> 2-Mode WL Conjugation + YLC/Selective Damping (0 overshoot, res 0.018)</text>

    <rect x="595" y="180" width="486" height="28" rx="6" fill="#0f172a" stroke="#10b981"/>
    <text x="607" y="198" fill="#6ee7b7" font-size="10"><tspan font-weight="700">Rev 3→4:</tspan> Margin Decode + MCU External t=0 Verify (res 0.000, 0 hidden oracle)</text>

    <text x="838" y="232" text-anchor="middle" fill="#cbd5e1" font-size="10">G0 → G3 Learning Shortens Mean Revolutions 4.50 → 1.375 (3.27×) · Expander Control: Honest Fallback</text>
  </g>
</svg>
"""

SVG_SPIRAL_II_CONTOUR_DIAGRAM = """
<svg viewBox="0 0 1120 270" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;background:#0a1120;border:1px solid #23324e;border-radius:12px;margin:14px 0;">
  <text x="20" y="26" fill="#38bdf8" font-size="13" font-weight="700" font-family="system-ui,sans-serif">PROJECT SPIRAL II (#426) — ARITHMETIC CIRCLE (MAJOR/MINOR ARCS) &amp; RIESZ-FEAST CONTOUR DEUTSCH PROJECTOR</text>
  <g font-family="system-ui,sans-serif" font-size="10.5" fill="#e7eef8">
    <rect x="20" y="42" width="510" height="212" rx="10" fill="#131e33" stroke="#38bdf8" stroke-width="1.3"/>
    <text x="34" y="64" font-weight="700" fill="#38bdf8">1. ARITHMETIC CIRCLE [0, 1) — MAJOR vs. CERTIFIED MINOR ARCS (R462/R464)</text>
    <line x1="42" y1="196" x2="508" y2="196" stroke="#334155" stroke-width="1.4"/>
    <rect x="44" y="88" width="24" height="108" rx="3" fill="#10b981" opacity="0.85"/>
    <rect x="264" y="102" width="24" height="94" rx="3" fill="#10b981" opacity="0.85"/>
    <rect x="190" y="124" width="20" height="72" rx="3" fill="#38bdf8" opacity="0.8"/>
    <rect x="342" y="124" width="20" height="72" rx="3" fill="#38bdf8" opacity="0.8"/>
    <rect x="120" y="164" width="56" height="32" rx="2" fill="#475569" opacity="0.5"/>
    <rect x="380" y="164" width="90" height="32" rx="2" fill="#475569" opacity="0.5"/>
    <rect x="422" y="110" width="8" height="86" rx="2" fill="#f43f5e"/>
    <text x="56" y="82" text-anchor="middle" fill="#6ee7b7" font-size="9">0/1</text>
    <text x="200" y="118" text-anchor="middle" fill="#7dd3fc" font-size="9">1/3</text>
    <text x="276" y="96" text-anchor="middle" fill="#6ee7b7" font-size="9">1/2</text>
    <text x="352" y="118" text-anchor="middle" fill="#7dd3fc" font-size="9">2/3</text>
    <text x="426" y="104" text-anchor="middle" fill="#fda4af" font-size="9" font-weight="700">Adv q=37</text>
    <text x="275" y="216" text-anchor="middle" fill="#9fb2cc" font-size="9.5">Vinogradov r₃(101)=210 Exact · Lean Thm 4: Truncate iff Margin &gt; 2ε_minor</text>
    <text x="275" y="236" text-anchor="middle" fill="#6ee7b7" font-size="9.5">Vaughan Type I/II (1.33e-15) + 6/6 Harmonic Constraint Classes Exact</text>

    <rect x="550" y="42" width="550" height="212" rx="10" fill="#131e33" stroke="#a78bfa" stroke-width="1.4"/>
    <text x="566" y="64" font-weight="700" fill="#a78bfa">2. COMPLEX PLANE C — ADAPTIVE RIESZ-FEAST CONTOUR P₁ = (1/2πi) ∮ (zI−Q)⁻¹ dz</text>
    <line x1="572" y1="148" x2="808" y2="148" stroke="#334155" stroke-width="1.2"/>
    <line x1="650" y1="78" x2="650" y2="218" stroke="#334155" stroke-width="1.2"/>
    <circle cx="745" cy="148" r="56" fill="none" stroke="#f59e0b" stroke-width="1.3" stroke-dasharray="5,3"/>
    <circle cx="745" cy="148" r="24" fill="none" stroke="#10b981" stroke-width="2.2"/>
    <circle cx="745" cy="148" r="5" fill="#10b981"/>
    <circle cx="705" cy="148" r="4.5" fill="#f43f5e"/>
    <circle cx="604" cy="148" r="4" fill="#94a3b8"/>
    <circle cx="762" cy="131" r="4" fill="#38bdf8"/>
    <circle cx="728" cy="131" r="4" fill="#38bdf8"/>
    <text x="745" y="138" text-anchor="middle" fill="#6ee7b7" font-size="9" font-weight="700">z=1</text>
    <text x="705" y="164" text-anchor="middle" fill="#fda4af" font-size="8.5">λ=0.84</text>
    <text x="745" y="88" text-anchor="middle" fill="#fcd34d" font-size="8.5">Rev0 Γ₀ (r=0.35)</text>
    <text x="745" y="186" text-anchor="middle" fill="#38bdf8" font-size="8.5">Upper-Half 2× Halving</text>
    <rect x="822" y="82" width="262" height="44" rx="6" fill="#0f172a" stroke="#334155"/>
    <text x="832" y="100" fill="#7dd3fc" font-size="9.5" font-weight="700">Ho-Kalman 256→3 Intertwining</text>
    <text x="832" y="116" fill="#e2e8f0" font-size="9">Err 3.65e-14 · 621,378× Flop Cut</text>
    <rect x="822" y="134" width="262" height="44" rx="6" fill="#0f172a" stroke="#334155"/>
    <text x="832" y="152" fill="#a78bfa" font-size="9.5" font-weight="700">POT/BATS 4-Ch Conjugate Halving</text>
    <text x="832" y="168" fill="#e2e8f0" font-size="9">Inner Re(z)&lt;1 Stabilized by H_z=(zI−Q)ᴴ(zI−Q)&gt;0</text>
    <rect x="822" y="186" width="262" height="44" rx="6" fill="#0f172a" stroke="#10b981"/>
    <text x="832" y="204" fill="#6ee7b7" font-size="9.5" font-weight="700">Adaptive Rev 0→3 + Orbit-to-Cut</text>
    <text x="832" y="220" fill="#e2e8f0" font-size="9">Witness 0.999999992 · 425.6× vs Ambient</text>
  </g>
</svg>
"""

SVG_BREAKER_NOISE_GEOMETRY_DIAGRAM = """
<svg viewBox="0 0 1120 265" xmlns="http://www.w3.org/2000/svg" style="width:100%;height:auto;background:#0a1120;border:1px solid #23324e;border-radius:12px;margin:14px 0;">
  <text x="20" y="26" fill="#10b981" font-size="13" font-weight="700" font-family="system-ui,sans-serif">PROJECT BREAKER (#427) — NOISE-STABLE CHART GEOMETRY (R467 q-STABILITY) &amp; 169.7 GiB PROOF COMPRESSION</text>
  <g font-family="system-ui,sans-serif" font-size="10.5" fill="#e7eef8">
    <rect x="20" y="42" width="530" height="206" rx="10" fill="#131e33" stroke="#10b981" stroke-width="1.3"/>
    <text x="34" y="64" font-weight="700" fill="#10b981">1. PRE-NOISE CHART JUMP TO DICTATOR CEILING (Javanmard-Mirrokni-Woodruff q∈[1/2,9])</text>
    <rect x="38" y="84" width="150" height="96" rx="8" fill="#1e1b2e" stroke="#f43f5e"/>
    <text x="113" y="106" text-anchor="middle" fill="#fda4af" font-weight="700" font-size="10">Chart A: Orig Deg-4</text>
    <text x="113" y="128" text-anchor="middle" fill="#f43f5e" font-size="18" font-weight="700">36.9% Err</text>
    <text x="113" y="148" text-anchor="middle" fill="#9fb2cc" font-size="9">Post-noise relabeling</text>
    <text x="113" y="164" text-anchor="middle" fill="#9fb2cc" font-size="9">gives ZERO gain (DPI)</text>

    <rect x="208" y="84" width="150" height="96" rx="8" fill="#1c2438" stroke="#f59e0b"/>
    <text x="283" y="106" text-anchor="middle" fill="#fcd34d" font-weight="700" font-size="10">Chart B: Deg-1 κ=8.5</text>
    <text x="283" y="128" text-anchor="middle" fill="#f59e0b" font-size="18" font-weight="700">24.3% Err</text>
    <text x="283" y="148" text-anchor="middle" fill="#9fb2cc" font-size="9">Lower degree ONLY</text>
    <text x="283" y="164" text-anchor="middle" fill="#9fb2cc" font-size="9">hurt by mode κ=8.5</text>

    <rect x="378" y="84" width="154" height="96" rx="8" fill="#0f2922" stroke="#10b981" stroke-width="1.6"/>
    <text x="455" y="106" text-anchor="middle" fill="#6ee7b7" font-weight="700" font-size="10">Chart C: Joint POT P6</text>
    <text x="455" y="128" text-anchor="middle" fill="#10b981" font-size="18" font-weight="700">11.3% Err</text>
    <text x="455" y="148" text-anchor="middle" fill="#6ee7b7" font-size="9">3.27× lower error</text>
    <text x="455" y="164" text-anchor="middle" fill="#6ee7b7" font-size="9">Blind: 0/12 → 12/12!</text>
    <text x="285" y="206" text-anchor="middle" fill="#7dd3fc" font-size="9.5">Sharp Integer Ceiling Proved in Lean: q=9 Dictator Optimal vs. q=10 Maj₃ Counterexample (ρ=1/2)</text>
    <text x="285" y="226" text-anchor="middle" fill="#fcd34d" font-size="9.5">Stochastic Resonance: 40% (σ=0) → 100% (σ=1.2) on Crit 3-SAT · Potts 3f: 6/6 on TF24 3-COL!</text>

    <rect x="570" y="42" width="530" height="206" rx="10" fill="#131e33" stroke="#38bdf8" stroke-width="1.3"/>
    <text x="586" y="64" font-weight="700" fill="#38bdf8">2. GOOGLE 169.7 GiB LEAN PROOF-COMPRESSION BENCHMARK (656,221 Files · 20.56 h)</text>
    <rect x="588" y="82" width="494" height="30" rx="6" fill="#0f172a" stroke="#475569"/>
    <text x="600" y="101" fill="#cbd5e1" font-size="9.8"><tspan font-weight="700" fill="#94a3b8">Level A (zlib/zstd):</tspan> 8.3× smaller disk · <tspan fill="#f43f5e" font-weight="700">1.0× kernel speedup</tspan> (still 235M constants)</text>
    <rect x="588" y="118" width="494" height="30" rx="6" fill="#0f172a" stroke="#475569"/>
    <text x="600" y="137" fill="#cbd5e1" font-size="9.8"><tspan font-weight="700" fill="#f59e0b">Level B (Base-97 Gen):</tspan> 571.8× source · <tspan fill="#f43f5e" font-weight="700">1.0× kernel speedup</tspan> (103 GiB RSS unchanged)</text>
    <rect x="588" y="154" width="494" height="30" rx="6" fill="#0f172a" stroke="#38bdf8"/>
    <text x="600" y="173" fill="#e2e8f0" font-size="9.8"><tspan font-weight="700" fill="#38bdf8">Level C (Reflective Table):</tspan> 8.3× size · <tspan fill="#38bdf8" font-weight="700">8.04× kernel speedup</tspan> (still O(M) slabs)</text>
    <rect x="588" y="190" width="494" height="34" rx="6" fill="#0f2922" stroke="#10b981" stroke-width="1.4"/>
    <text x="600" y="211" fill="#6ee7b7" font-size="9.8"><tspan font-weight="700" fill="#10b981">Level D (Symbolic Family Proof):</tspan> 266.1× size · <tspan fill="#10b981" font-weight="700">253.8× kernel speedup (O(M)→O(1), Lean Thm 10)</tspan></text>
  </g>
</svg>
"""


def build_handbook_html(
    md_text: str,
    registry: Dict[str, Any],
    live419: Dict[str, Any],
    changelog_md: str,
) -> str:
    body_html, toc = markdown_to_html_with_toc(md_text)
    changelog_html, _ = markdown_to_html_with_toc(changelog_md)
    toc_links = "\n".join(
        f'<a class="toc-link" href="#{slug}">{html_lib.escape(title.replace("`", ""))}</a>'
        for slug, title in toc
    )

    # Inject SVG diagram right after Section 1 heading
    body_html = body_html.replace(
        '<h2 id="1-architectural-vision-and-mathematical-foundations">',
        '<h2 id="1-architectural-vision-and-mathematical-foundations">',
    )
    body_html = body_html.replace(
        "<pre><code>[1. FORMULATE]",
        SVG_LIFECYCLE_DIAGRAM + "\n<pre><code>[1. FORMULATE]",
        1,
    )

    reg_json = json.dumps(registry, separators=(",", ":"), ensure_ascii=True)
    live_json = json.dumps(live419, separators=(",", ":"), ensure_ascii=True)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>PRIME Engineering Handbook 2.0 — The Recursive Consistency Computer</title>
<style>
  :root {{
    --bg: #070b12; --panel: #0f1624; --panel2: #151f33; --border: #23324e;
    --text: #e7eef8; --muted: #93a7c4; --cyan: #38bdf8; --emerald: #10b981;
    --amber: #f59e0b; --violet: #a78bfa; --rose: #f43f5e;
  }}
  * {{ box-sizing: border-box; }}
  html, body {{ margin:0; padding:0; max-width:100%; overflow-x:hidden; background:var(--bg); color:var(--text); font-family:-apple-system,BlinkMacSystemFont,"Inter","SF Pro Display",system-ui,sans-serif; line-height:1.58; }}
  .layout {{ display:grid; grid-template-columns:290px minmax(0, 1fr); min-height:100vh; width:100%; }}
  .layout > * {{ min-width:0; }}
  aside {{ background:var(--panel); border-right:1px solid var(--border); padding:18px 14px; position:sticky; top:0; height:100vh; overflow-y:auto; max-width:100%; }}
  .brand {{ font-size:1.05rem; font-weight:800; color:var(--cyan); margin-bottom:4px; }}
  .ver {{ font-size:0.75rem; color:var(--muted); margin-bottom:12px; }}
  .nav-actions {{ display:flex; flex-direction:column; gap:6px; margin-bottom:14px; }}
  .btn {{ display:inline-block; text-align:center; text-decoration:none; background:rgba(56,189,248,0.14); color:var(--cyan); border:1px solid rgba(56,189,248,0.45); padding:6px 10px; border-radius:8px; font-size:0.78rem; font-weight:700; }}
  .btn.sec {{ background:rgba(167,139,250,0.14); color:var(--violet); border-color:rgba(167,139,250,0.45); }}
  .toc-link {{ display:block; color:var(--muted); text-decoration:none; font-size:0.77rem; padding:4px 7px; border-radius:6px; margin:1px 0; overflow-wrap:anywhere; }}
  .toc-link:hover {{ background:var(--panel2); color:var(--text); }}
  main {{ max-width:1060px; padding:26px 36px 60px; margin:0 auto; width:100%; }}
  h1 {{ font-size:1.95rem; margin:0 0 10px; letter-spacing:-0.02em; }}
  h2 {{ font-size:1.32rem; margin:34px 0 12px; padding-bottom:6px; border-bottom:1px solid var(--border); color:var(--cyan); }}
  h3 {{ font-size:1.02rem; margin:18px 0 8px; color:var(--violet); }}
  p, li {{ font-size:0.93rem; color:#dbe6f5; }}
  a {{ color:var(--cyan); }}
  code {{ background:#111b2e; padding:1px 5px; border-radius:5px; font-family:ui-monospace,Menlo,monospace; font-size:0.83rem; color:#bae6fd; word-break:break-word; }}
  .math {{ font-family:"STIX Two Math","Cambria Math",Georgia,serif; font-style:italic; color:#e0f2fe; padding:0 1px; }}
  .math-block {{ background:#0a1120; border:1px solid var(--border); border-radius:8px; padding:10px 14px; margin:10px 0; text-align:center; overflow-x:auto; }}
  .axis-grid {{ display:flex; flex-wrap:wrap; gap:3px; margin-top:4px; }}
  .axis-chip {{ font-size:0.64rem; padding:1px 6px; border-radius:4px; background:#111b2e; border:1px solid #23324e; color:#cbd5e1; font-family:ui-monospace,Menlo,monospace; }}
  pre {{ background:#0a1120; border:1px solid var(--border); border-radius:10px; padding:13px 15px; overflow-x:auto; }}
  pre code {{ background:none; padding:0; color:#d8e7ff; }}
  blockquote {{ margin:14px 0; padding:10px 16px; border-left:3px solid var(--cyan); background:var(--panel); border-radius:0 8px 8px 0; }}
  .tbl-wrap {{ overflow-x:auto; margin:12px 0; -webkit-overflow-scrolling:touch; }}
  table {{ width:100%; border-collapse:collapse; font-size:0.82rem; background:var(--panel); border:1px solid var(--border); }}
  th, td {{ padding:7px 9px; border-bottom:1px solid #1c2a44; text-align:left; vertical-align:top; }}
  th {{ color:var(--muted); font-size:0.73rem; text-transform:uppercase; background:var(--panel2); }}
  .card {{ background:var(--panel); border:1px solid var(--border); border-radius:12px; padding:15px 18px; margin:16px 0; }}
  .pill {{ display:inline-block; padding:2px 8px; border-radius:999px; font-size:0.69rem; font-weight:800; margin:2px; border:1px solid transparent; cursor:pointer; }}
  .c-FORMALLY {{ background:rgba(167,139,250,0.16); color:var(--violet); border-color:rgba(167,139,250,0.45); }}
  .c-IMPLEMENTED {{ background:rgba(56,189,248,0.16); color:var(--cyan); border-color:rgba(56,189,248,0.45); }}
  .c-MEASURED {{ background:rgba(16,185,129,0.16); color:var(--emerald); border-color:rgba(16,185,129,0.45); }}
  .c-LIVE {{ background:rgba(16,185,129,0.28); color:#6ee7b7; border-color:#10b981; }}
  .c-INDEPENDENTLY {{ background:rgba(56,189,248,0.25); color:#7dd3fc; border-color:#38bdf8; }}
  .c-SIMULATED {{ background:rgba(245,158,11,0.16); color:var(--amber); border-color:rgba(245,158,11,0.45); }}
  .c-PROPOSED {{ background:rgba(148,163,184,0.16); color:#cbd5e1; border-color:rgba(148,163,184,0.4); }}
  .c-SUPERSEDED {{ background:rgba(244,63,94,0.16); color:var(--rose); border-color:rgba(244,63,94,0.45); }}
  .filter-bar {{ display:flex; flex-wrap:wrap; gap:6px; margin:10px 0; align-items:center; }}
  .filter-btn {{ background:var(--panel2); color:var(--text); border:1px solid var(--border); padding:4px 10px; border-radius:999px; font-size:0.74rem; cursor:pointer; font-weight:700; }}
  .filter-btn.active {{ border-color:var(--cyan); color:var(--cyan); background:rgba(56,189,248,0.15); }}
  @media (max-width: 960px) {{ .layout {{ display:block; width:100%; }} aside {{ position:static; height:auto; width:100%; border-right:none; border-bottom:1px solid var(--border); padding:14px 12px; }} main {{ display:block; padding:16px 12px 40px; width:100%; max-width:100%; }} h1 {{ font-size:1.4rem; }} table {{ font-size:0.75rem; }} }}
  @page {{ size: A4; margin: 14mm 12mm; }}
  @media print {{
    body {{ background:#ffffff; color:#0f172a; font-size:9.2pt; }}
    aside, .no-print {{ display:none !important; }}
    .layout {{ display:block; width:100%; }}
    main {{ max-width:100%; width:100%; padding:0; }}
    h1, h2, h3 {{ color:#0f172a; border-color:#cbd5e1; break-after:avoid; page-break-after:avoid; }}
    .card, svg, pre, blockquote {{ break-inside:avoid; page-break-inside:avoid; }}
    table {{ width:100%; table-layout:auto; border-collapse:collapse; font-size:8.2pt; }}
    th {{ white-space:nowrap; }}
    td {{ overflow-wrap:break-word; }}
    td:first-child {{ white-space:nowrap; }}
    .tbl-wrap {{ overflow:visible; width:100%; }}
    p, li, td {{ color:#1e293b; }}
    .math {{ color:#0f172a; }}
    .math-block {{ background:#f8fafc; border-color:#cbd5e1; }}
    .axis-chip {{ background:#f1f5f9; border-color:#cbd5e1; color:#1e293b; }}
    table, .card, pre, blockquote {{ background:#f8fafc; border-color:#cbd5e1; color:#0f172a; }}
    code {{ background:#e2e8f0; color:#0f172a; }}
  }}
</style>
</head>
<body>
<div class="layout">
  <aside class="no-print">
    <div class="brand">PRIME Handbook 2.0</div>
    <div class="ver">Release v2.0.10 · 2026-12-11 · #401–#440</div>
    <div class="nav-actions">
      <a class="btn" href="architecture_explorer_v2.html">Open Interactive Explorer v2</a>
      <a class="btn sec" href="PRIME_Engineering_Handbook_v2.0.pdf">Download PDF Edition</a>
      <a class="btn sec" href="#live-registry">Jump to Capability Registry</a>
      <a class="btn sec" href="#changelog">Versioned Changelog</a>
    </div>
    <div style="font-size:0.72rem;text-transform:uppercase;color:var(--muted);margin:8px 0 4px;font-weight:700;">26-Section Contents</div>
    {toc_links}
  </aside>
  <main>
    {body_html}

    <h2 id="live-registry">Appendix A — Canonical Capability &amp; Evidence Registry (Dynamic)</h2>
    <div class="card">
      <div class="filter-bar no-print" id="reg-filters"></div>
      <div class="tbl-wrap" id="reg-table"></div>
    </div>

    <h2 id="live-419-audit">Appendix B — Audited Live POT #419 Integration Summary</h2>
    <div class="card" id="live-419-box"></div>

    <h2 id="changelog">Appendix C — Versioned Changelog (v1.0 → v2.0.0)</h2>
    {changelog_html}
  </main>
</div>
<script>
const REGISTRY = {reg_json};
const LIVE419 = {live_json};

function clsFor(tag) {{
  const first = tag.split(" ")[0];
  return "pill c-" + first;
}}

let activeFilter = "ALL";
function renderRegistry() {{
  const bar = document.getElementById("reg-filters");
  const classes = ["ALL"].concat(REGISTRY.evidence_classifications_canonical);
  bar.innerHTML = classes.map(c =>
    `<button class="filter-btn ${{c === activeFilter ? "active" : ""}}" data-cls="${{c}}">${{c}}</button>`
  ).join("");
  bar.querySelectorAll("button").forEach(b => {{
    b.onclick = () => {{ activeFilter = b.dataset.cls; renderRegistry(); }};
  }});
  const rows = REGISTRY.capabilities.filter(cap =>
    activeFilter === "ALL" || cap.evidence_classifications.includes(activeFilter)
  );
  document.getElementById("reg-table").innerHTML = `<table>
    <thead><tr><th>ID</th><th>Capability &amp; 8 Independent Evidence Axes</th><th>Class Badges</th><th>Substrate</th><th>Limitations &amp; Review</th></tr></thead>
    <tbody>${{rows.map(r => {{
      const ax = r.eight_axis_status || {{}};
      const axHtml = Object.entries(ax).map(([k, v]) => `<span class="axis-chip"><strong>${{k.split("_")[0]}}:</strong> ${{v}}</span>`).join("");
      return `<tr>
      <td><code>${{r.capability_id}}</code></td>
      <td><strong>${{r.name}}</strong><br/><span style="font-size:0.76rem;color:#93a7c4">${{r.mathematical_definition}}</span><div class="axis-grid">${{axHtml}}</div></td>
      <td>${{r.evidence_classifications.map(c => `<span class="${{clsFor(c)}}">${{c}}</span>`).join("")}}</td>
      <td><code>${{r.hardware_substrate}}</code></td>
      <td style="font-size:0.77rem;">${{r.current_limitations}}<br/><em>Review: ${{r.independent_review_status}}</em></td>
    </tr>`;
    }}).join("")}}</tbody></table>`;
}}

function renderLive419() {{
  const op = LIVE419.operator_contract_vs_witness_audit;
  const ctrl = LIVE419.live_attribution_controls;
  const sep = LIVE419.four_way_epistemic_separation;
  document.getElementById("live-419-box").innerHTML = `
    <div><strong>Job:</strong> <code>${{LIVE419.artifacts_and_hashes.public_job_packet_path}}</code> · <strong>Firmware:</strong> <code>${{LIVE419.artifacts_and_hashes.firmware_version}}</code> · <strong>Witnesses:</strong> <strong style="color:#10b981">${{op.witness_t0_verified_count}} t=0 verified</strong></div>
    <div style="margin-top:6px;"><strong>Operator L1 Audit:</strong> max live L1 = <code>${{op.measured_live_max_l1}}</code> vs v2.4 ceiling <code>${{op.preregistered_v24_intertwining_l1_bound}}</code> (${{op.instances_strictly_within_v24_bound}} strictly inside; max exceedance +${{op.max_exceedance_over_v24_bound_pct}}%).</div>
    <div style="margin-top:6px;"><strong>Attribution Controls:</strong> C=${{ctrl.C_LIVE_PHYSICAL.accuracy}} (L1=${{ctrl.C_LIVE_PHYSICAL.max_l1}}) vs D=${{ctrl.D_OFF_RESONANCE_BYPASS.accuracy}}, E=${{ctrl.E_WRONG_COUPLING.accuracy}}, F=${{ctrl.F_MATCHED_ENERGY_SHAM.accuracy}} (L1=${{ctrl.F_MATCHED_ENERGY_SHAM.max_l1}}) → <strong>Gap = +${{ctrl.counterfactual_accuracy_gap_min}}</strong>.</div>
    <ul style="margin-top:8px;">
      <li><strong>Commitment Integrity:</strong> ${{sep["1_commitment_integrity"]}}</li>
      <li><strong>Experimental Blinding:</strong> ${{sep["2_experimental_blinding"]}}</li>
      <li><strong>Physical Attribution:</strong> ${{sep["3_physical_attribution"]}}</li>
      <li><strong>Computational Advantage:</strong> ${{sep["4_computational_advantage"]}}</li>
    </ul>`;
}}

renderRegistry();
renderLive419();
</script>
</body>
</html>
"""


def build_registry_driven_explorer_html(
    registry: Dict[str, Any],
    rec422: Dict[str, Any],
    rec424: Optional[Dict[str, Any]] = None,
    rec426: Optional[Dict[str, Any]] = None,
    rec427: Optional[Dict[str, Any]] = None,
    rec429: Optional[Dict[str, Any]] = None,
    rec431: Optional[Dict[str, Any]] = None,
    rec434: Optional[Dict[str, Any]] = None,
    rec436: Optional[Dict[str, Any]] = None,
    rec439: Optional[Dict[str, Any]] = None,
    rec440: Optional[Dict[str, Any]] = None,
    rec443: Optional[Dict[str, Any]] = None,
    rec444: Optional[Dict[str, Any]] = None,
    rec446: Optional[Dict[str, Any]] = None,
    rec450: Optional[Dict[str, Any]] = None,
    rec460: Optional[Dict[str, Any]] = None,
    rec464: Optional[Dict[str, Any]] = None,
    rec471: Optional[Dict[str, Any]] = None,
) -> str:
    """Standalone Registry-Driven Interactive Architecture Explorer v2 consuming PRIME_CAPABILITY_REGISTRY.json & #424–#471."""
    reg_json = json.dumps(registry, separators=(",", ":"), ensure_ascii=True)
    r422_json = json.dumps(rec422, separators=(",", ":"), ensure_ascii=True)
    r424_json = json.dumps(rec424 or {}, separators=(",", ":"), ensure_ascii=True)
    r426_json = json.dumps(rec426 or {}, separators=(",", ":"), ensure_ascii=True)
    r427_json = json.dumps(rec427 or {}, separators=(",", ":"), ensure_ascii=True)
    r429_json = json.dumps(rec429 or {}, separators=(",", ":"), ensure_ascii=True)
    r431_json = json.dumps(rec431 or {}, separators=(",", ":"), ensure_ascii=True)
    r434_json = json.dumps(rec434 or {}, separators=(",", ":"), ensure_ascii=True)
    r436_json = json.dumps(rec436 or {}, separators=(",", ":"), ensure_ascii=True)
    r439_json = json.dumps(rec439 or {}, separators=(",", ":"), ensure_ascii=True)
    r440_json = json.dumps(rec440 or {}, separators=(",", ":"), ensure_ascii=True)
    r443_json = json.dumps(rec443 or {}, separators=(",", ":"), ensure_ascii=True)
    r444_json = json.dumps(rec444 or {}, separators=(",", ":"), ensure_ascii=True)
    r446_json = json.dumps(rec446 or {}, separators=(",", ":"), ensure_ascii=True)
    r450_json = json.dumps(rec450 or {}, separators=(",", ":"), ensure_ascii=True)
    r460_json = json.dumps(rec460 or {}, separators=(",", ":"), ensure_ascii=True)
    r464_json = json.dumps(rec464 or {}, separators=(",", ":"), ensure_ascii=True)
    r471_json = json.dumps(rec471 or {}, separators=(",", ":"), ensure_ascii=True)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>PRIME 2.0 Registry-Driven Architecture Explorer (#422–#471)</title>
<style>
  :root {{
    --bg:#070b12; --panel:#0f1624; --panel2:#151f33; --border:#23324e;
    --text:#e7eef8; --muted:#93a7c4; --cyan:#38bdf8; --emerald:#10b981;
    --amber:#f59e0b; --violet:#a78bfa; --rose:#f43f5e;
  }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; padding:18px; background:var(--bg); color:var(--text); font-family:-apple-system,BlinkMacSystemFont,"Inter",system-ui,sans-serif; line-height:1.48; }}
  .wrap {{ max-width:1440px; margin:0 auto; }}
  header {{ display:flex; justify-content:space-between; align-items:flex-end; flex-wrap:wrap; gap:10px; border-bottom:1px solid var(--border); padding-bottom:12px; margin-bottom:14px; }}
  h1 {{ margin:0; font-size:1.55rem; }}
  .sub {{ color:var(--muted); font-size:0.86rem; margin-top:3px; }}
  .tabs {{ display:flex; gap:8px; flex-wrap:wrap; margin-bottom:14px; }}
  .tab-btn {{ background:var(--panel); color:var(--muted); border:1px solid var(--border); padding:8px 14px; border-radius:9px; font-weight:700; cursor:pointer; font-size:0.83rem; }}
  .tab-btn.active {{ background:rgba(56,189,248,0.14); color:var(--cyan); border-color:var(--cyan); }}
  .pane {{ display:none; }}
  .pane.active {{ display:block; }}
  .grid-2 {{ display:grid; grid-template-columns:1.35fr 1fr; gap:14px; align-items:start; }}
  @media (max-width:1020px) {{ .grid-2 {{ grid-template-columns:1fr; }} }}
  .card {{ background:var(--panel); border:1px solid var(--border); border-radius:12px; padding:14px 16px; margin-bottom:14px; }}
  .card h2 {{ margin:0 0 10px; font-size:1rem; color:var(--cyan); }}
  .cap-grid {{ display:grid; grid-template-columns:repeat(auto-fill, minmax(230px, 1fr)); gap:9px; }}
  .cap-node {{ background:var(--panel2); border:1px solid var(--border); border-radius:10px; padding:10px; cursor:pointer; }}
  .cap-node.sel, .cap-node:hover {{ border-color:var(--cyan); }}
  .pill {{ display:inline-block; padding:2px 7px; border-radius:999px; font-size:0.67rem; font-weight:800; margin:2px; border:1px solid transparent; }}
  .c-FORMALLY {{ background:rgba(167,139,250,0.16); color:var(--violet); border-color:rgba(167,139,250,0.45); }}
  .c-IMPLEMENTED {{ background:rgba(56,189,248,0.16); color:var(--cyan); border-color:rgba(56,189,248,0.45); }}
  .c-MEASURED {{ background:rgba(16,185,129,0.16); color:var(--emerald); border-color:rgba(16,185,129,0.45); }}
  .c-LIVE {{ background:rgba(16,185,129,0.28); color:#6ee7b7; border-color:#10b981; }}
  .c-INDEPENDENTLY {{ background:rgba(56,189,248,0.25); color:#7dd3fc; border-color:#38bdf8; }}
  .c-SIMULATED {{ background:rgba(245,158,11,0.16); color:var(--amber); border-color:rgba(245,158,11,0.45); }}
  .c-PROPOSED {{ background:rgba(148,163,184,0.16); color:#cbd5e1; border-color:rgba(148,163,184,0.4); }}
  .c-SUPERSEDED {{ background:rgba(244,63,94,0.16); color:var(--rose); border-color:rgba(244,63,94,0.45); }}
  table {{ width:100%; border-collapse:collapse; font-size:0.8rem; }}
  th, td {{ padding:6px 8px; border-bottom:1px solid #1c2a44; text-align:left; }}
  th {{ color:var(--muted); font-size:0.72rem; text-transform:uppercase; }}
  .mono {{ font-family:ui-monospace,Menlo,monospace; font-size:0.78rem; }}
  .good {{ color:var(--emerald); font-weight:700; }}
  .warn {{ color:var(--amber); font-weight:700; }}
  .bad {{ color:var(--rose); font-weight:700; }}
  a {{ color:var(--cyan); }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <div>
      <h1>PRIME 2.0 Registry-Driven Architecture Explorer <span style="color:var(--cyan)">(#422–#471)</span></h1>
      <div class="sub">Driven directly by <code>coordination/PRIME_CAPABILITY_REGISTRY.json</code> (16+18 × 8-axis single source) · Live POT 4,535-Shot Rung-0 Bridge (Sec 14) · EML Gen XXI–XXXVI (36 Lean Mods) · Company Brain + Schur/Maj3/CS &amp; Live Diffo (#431–#471) · <a href="prime_geometric_atlas.html">Geometric Visual Atlas</a> · <a href="index.html">Back to Handbook 2.0</a></div>
    </div>
    <div class="mono" id="hdr-sha"></div>
  </header>

  <div class="tabs">
    <button class="tab-btn active" data-t="reg">1. Capability &amp; Evidence Registry (16+18×8)</button>
    <button class="tab-btn" data-t="live">2. Audited Live POT #419 &amp; Ledger</button>
    <button class="tab-btn" data-t="isa">3. PRIME ISA &amp; Scheduler</button>
    <button class="tab-btn" data-t="scale">4. Compositional Ladder (A–H)</button>
    <button class="tab-btn" data-t="spiral">5. Project Spiral (#424)</button>
    <button class="tab-btn" data-t="spiral2">6. Spiral II — Arithmetic Circle &amp; Contour-FEAST (#426)</button>
    <button class="tab-btn" data-t="breaker">7. Project Breaker — Noise Geometry &amp; Proof Compression (#427)</button>
    <button class="tab-btn" data-t="spiral3">8. Spiral III — Dual-Field Stability, Exact Filter &amp; Real Lean Compression (#429)</button>
    <button class="tab-btn" data-t="dna">9. Mathematical DNA, Theseus &amp; Blind Invariants (#431/#434)</button>
    <button class="tab-btn" data-t="depth">10. Depth-Law &amp; Valiant Holographic DNA (#436)</button>
    <button class="tab-btn" data-t="port">11. Port-Hamiltonian, Redheffer ★ &amp; Progress Φ (#439)</button>
    <button class="tab-btn" data-t="hankel">12. Spectral Hankel Atlas &amp; #439 Audit (#440)</button>
    <button class="tab-btn" data-t="molecule">13. Generative Molecules &amp; E8 (#443)</button>
    <button class="tab-btn" data-t="metatype">14. Meta-Type Grammar &amp; Progress (#444)</button>
    <button class="tab-btn" data-t="composed">15. Composed DNA, Key-Join &amp; EML/POT Merge (#446)</button>
    <button class="tab-btn" data-t="zeroparam">16. 0p Alignment, Orbital Δ→0p&#39; &amp; Gen XXVI (#450)</button>
    <button class="tab-btn" data-t="inferential">17. Inferential Memory, Partial Answers &amp; Signed Crossing (#460)</button>
    <button class="tab-btn" data-t="regeneration">18. CRBC, Mixed-Algebra, Hopf/RF Observer &amp; Live Diffo (#464)</button>
    <button class="tab-btn" data-t="schurbrain">19. Company Brain, Schur/Maj3/CS &amp; POT Sec 14 / EML #467–#468 (#471)</button>
  </div>

  <div id="pane-reg" class="pane active">
    <div class="grid-2">
      <div class="card">
        <h2>Canonical Capabilities (Click Any Card to Inspect)</h2>
        <div id="exp-filters" style="margin-bottom:10px;"></div>
        <div class="cap-grid" id="cap-grid"></div>
      </div>
      <div class="card" style="position:sticky;top:14px;">
        <h2 id="insp-name">Select a capability</h2>
        <div id="insp-body"></div>
      </div>
    </div>
    <div class="card">
      <h2>Five Mandatory Epistemic Distinctions</h2>
      <div id="dist-table"></div>
    </div>
  </div>

  <div id="pane-live" class="pane">
    <div class="card">
      <h2>Audited First Live Blinded PRIME–POT Computation (#419 Pilot)</h2>
      <div id="live-detail"></div>
    </div>
    <div class="card">
      <h2>Cross-Session Live Experimental Coordination Ledger (Section 5)</h2>
      <div id="ledger-table"></div>
    </div>
  </div>

  <div id="pane-isa" class="pane">
    <div class="card">
      <h2>28 Objects Consolidated Into 6 Lifecycle Stages + Live End-to-End Trace</h2>
      <div id="lifecycle-box"></div>
    </div>
    <div class="card">
      <h2>7 Chronos-VI-Updated Substrate Profiles &amp; 10 Typed PRIME ISA Primitives</h2>
      <div id="sub-table"></div>
    </div>
  </div>

  <div id="pane-scale" class="pane">
    <div class="card">
      <h2>8-Rung Compositional Computational Scaling Ladder (A–H)</h2>
      <div id="ladder-table"></div>
    </div>
    <div class="card">
      <h2>5-Level Cumulative Mathematical Knowledge (Frozen Independent Test + OOD Regressions)</h2>
      <div id="k5-table"></div>
    </div>
  </div>

  <div id="pane-spiral" class="pane">
    <div class="grid-2">
      <div class="card">
        <h2>Interactive 7-Mechanism Convergence Trajectory (N = 64: Grover Overshoot vs. YLC &amp; Selective Gain)</h2>
        <div id="spiral-toggles" style="margin-bottom:8px;display:flex;flex-wrap:wrap;gap:6px;"></div>
        <div id="spiral-chart"></div>
      </div>
      <div class="card">
        <h2>Coupled Adaptive Spiral (x<sub>k+1</sub> = F<sub>θ<sub>k</sub></sub>(x<sub>k</sub>), θ<sub>k+1</sub> = G) vs. Trapped Fixed Operator</h2>
        <div id="spiral-revs"></div>
      </div>
    </div>
    <div class="grid-2">
      <div class="card">
        <h2>6-Rung 10-Channel Project Spiral Benchmark Ladder (S1–S6)</h2>
        <div id="spiral-rungs"></div>
      </div>
      <div class="card">
        <h2>Observer Learning Shortens the Spiral (G0 → G3, 16 Held-Out + 4 OOD)</h2>
        <div id="spiral-learning"></div>
      </div>
    </div>
  </div>

  <div id="pane-spiral2" class="pane">
    <div class="grid-2">
      <div class="card">
        <h2>Arithmetic Circle [0, 1) — Vinogradov Major vs. Minor Arcs (N = 101, r<sub>3</sub> = 210)</h2>
        <div id="s2-arc-toggles" style="margin-bottom:8px;display:flex;flex-wrap:wrap;gap:6px;"></div>
        <div id="s2-arc-chart"></div>
      </div>
      <div class="card">
        <h2>Complex Plane ℂ — Interactive Riesz-FEAST Adaptive Contour Deformation (Rev 0 → 3)</h2>
        <div id="s2-contour-btns" style="margin-bottom:8px;display:flex;flex-wrap:wrap;gap:6px;"></div>
        <div id="s2-contour-chart"></div>
      </div>
    </div>
    <div class="grid-2">
      <div class="card">
        <h2>POT &amp; BATS Complex-Shift Stability Audit (Conjugate-Symmetric 2× Halving &amp; H<sub>z</sub> &gt; 0)</h2>
        <div id="s2-pot-table"></div>
      </div>
      <div class="card">
        <h2>Hidden Complexity Torture Suite (7 Adversarial Pathologies)</h2>
        <div id="s2-torture-table"></div>
      </div>
    </div>
  </div>

  <div id="pane-breaker" class="pane">
    <div class="grid-2">
      <div class="card">
        <h2>Bonami–Beckner &amp; Javanmard–Mirrokni–Woodruff q-Stability (q ∈ [1/2, 9] vs q = 10 Ceiling)</h2>
        <div id="brk-qstab-chart"></div>
      </div>
      <div class="card">
        <h2>Stochastic Resonance on Frustrated Critical 3-SAT (n = 16: 40% → 100% Solve Peak)</h2>
        <div id="brk-sr-chart"></div>
      </div>
    </div>
    <div class="grid-2">
      <div class="card">
        <h2>Decisive 3-Chart Physical Noise Benchmark (Charts A, B, C &amp; Blind 12-Instance Test)</h2>
        <div id="brk-3chart-table"></div>
      </div>
      <div class="card">
        <h2>Google 169.7 GiB Lean Proof-Compression Benchmark (Levels A–D, 656,221 Files)</h2>
        <div id="brk-proof-table"></div>
      </div>
    </div>
  </div>

  <div id="pane-spiral3" class="pane">
    <div class="grid-2">
      <div class="card">
        <h2>7-Dynamics Shifted-Resolvent Comparison (κ² Normal-Eq vs. Linear-κ Primal–Dual &amp; Chebyshev)</h2>
        <div id="s3-dyn-table"></div>
      </div>
      <div class="card">
        <h2>Real Lean 4 v4.31.0 Kernel Compression on Unmodified Google QStab/Cert (ClosureCert0..9.lean)</h2>
        <div id="s3-lean-chart"></div>
      </div>
    </div>
    <div class="grid-2">
      <div class="card">
        <h2>Untouched Final Critical 3-SAT Suite (24×3 = 72 Runs/Method) &amp; Exact #400 TF24 (24v, 56e)</h2>
        <div id="s3-sat-chart"></div>
      </div>
      <div class="card">
        <h2>Non-Normal Jordan m=1..4 Failure of Scalar Bounds &amp; Unified K=1 Shortening Audit (#418–#429)</h2>
        <div id="s3-jordan-table"></div>
      </div>
    </div>
  </div>
  <div id="pane-dna" class="pane">
    <div class="grid-2">
      <div class="card">
        <h2>THESEUS-0 Progressive Replacement (0/3 → 3/3 on M5 MLX + Live POT Probe C) &amp; Frontier Plasticity (#431)</h2>
        <div id="dna-theseus-table"></div>
      </div>
      <div class="card">
        <h2>Blind OxiGen Conservation Discovery, Epigenetic Ionic/Metal Split &amp; Identifiability Controls (#434)</h2>
        <div id="dna-oxigen-table"></div>
      </div>
    </div>
    <div class="grid-2">
      <div class="card">
        <h2>Blind Symmetry Discovery (Scrambled Z6 vs. Hardcoded FFT, Eisenstein Z[ω] &amp; POT Broken-Symmetry Audit)</h2>
        <div id="dna-sym-table"></div>
      </div>
      <div class="card">
        <h2>Recursive 2-Stage Invariant Chain (16 → 4 → 2), Pleroma Parseval Litmus &amp; P vs. NP Seam (#434 / #433)</h2>
        <div id="dna-rec-table"></div>
      </div>
    </div>
  </div>
  <div id="pane-depth" class="pane">
    <div class="grid-2">
      <div class="card">
        <h2>DEPTH-LAW-0 (Crystallize-Before-Evict): 6-Regime 4-Property Separation (Hidden Gauge S ∈ SL(2, Z<sub>1019</sub>), 5 Unseen ICs)</h2>
        <div id="depth-regimes-table"></div>
      </div>
      <div class="card">
        <h2>Complete Memory, Precision &amp; Compute Cost Ledger (vs. RevNet, Float64 DMD, Revolve &amp; MoDA)</h2>
        <div id="depth-cost-table"></div>
      </div>
    </div>
    <div class="grid-2">
      <div class="card">
        <h2>HOLOGRAPHIC-DNA-0 (Valiant arXiv:1307.7430 + Green Interior Cancellation M M<sup>−1</sup> = I &amp; #P-Hard OR<sub>3</sub> Barrier)</h2>
        <div id="depth-holo-table"></div>
      </div>
      <div class="card">
        <h2>Cross-Session Synthesis: #433 Project Logos Sync &amp; Lean 4 Pure-Init Certificate Ledger (22/22, 145 Cumulative)</h2>
        <div id="depth-logos-table"></div>
      </div>
    </div>
  </div>
  <div id="pane-port" class="pane">
    <div class="grid-2">
      <div class="card">
        <h2>Desktop Replicator Rev S/F2 4-Stage Stokes–Dirac &amp; Redheffer ★ (= GoI Execution Formula) Audit</h2>
        <div id="port-replicator-table"></div>
      </div>
      <div class="card">
        <h2>6-Substrate DimSum Compatibility Matrix &amp; Explicit #435 EML Gen XXIV Domain Guards</h2>
        <div id="port-substrates-table"></div>
      </div>
    </div>
    <div class="grid-2">
      <div class="card">
        <h2>Dependency-Breaking Symbol Invention Progress Measure (ΔΦ<sub>port</sub> = Σ Δ log<sub>2</sub> MN-rank)</h2>
        <div id="port-progress-table"></div>
      </div>
      <div class="card">
        <h2>O(log L) Redheffer Fast-Forward (L = 10<sup>6</sup> in 26 Stars), Lean 4 (28/28, 151 Cumulative) &amp; #435/#437 Sync</h2>
        <div id="port-fast-table"></div>
      </div>
    </div>
  </div>
  <div id="pane-hankel" class="pane">
    <div class="grid-2">
      <div class="card">
        <h2>Domain 1: Structured Symbolic Sequences (Unseen L = 14..20 Parity WFA, OxiGen N = 12 &amp; Dyck-1 Ceiling)</h2>
        <div id="hankel-d1-table"></div>
      </div>
      <div class="card">
        <h2>Domains 2 &amp; 3: Real Frozen Lean 4 Proofs (9,481 Test Toks) &amp; Technical Prose (2,111 Test Toks) — CPU-Only</h2>
        <div id="hankel-d23-table"></div>
      </div>
    </div>
    <div class="grid-2">
      <div class="card">
        <h2>Honest Audit of #439 Progress Theorem: Zeno Counterexample &amp; Certifiable Sandwich (rank(H<sub>sub</sub>) ≤ MN ≤ U<sub>cert</sub>)</h2>
        <div id="hankel-audit-table"></div>
      </div>
      <div class="card">
        <h2>Scalar-Field + Morphogenesis (INS-55) + Balle-2014 Unification &amp; Lean 4 Ledger (31/31, 154 Cumulative)</h2>
        <div id="hankel-synth-table"></div>
      </div>
    </div>
  </div>
  <div id="pane-molecule" class="pane">
    <div class="grid-2">
      <div class="card">
        <h2>E8 Positive Control: 8 Simple Roots → 240 Roots, Coxeter h = 30 &amp; Exact Theta Series Θ<sub>E8</sub>(q) = E<sub>4</sub>(q)</h2>
        <div id="mol-theta-table"></div>
      </div>
      <div class="card">
        <h2>Blind Rotation/Permutation-Invariant Generator &amp; Cartan Discovery (+ Honest Abstentions)</h2>
        <div id="mol-blind-table"></div>
      </div>
    </div>
    <div class="grid-2">
      <div class="card">
        <h2>Shape-DNA (Reuter 2006) vs. Signed Chirality &amp; 4-Complex-Mode Harmonia Bridge (ℂ<sup>4</sup> ≅ ℝ<sup>8</sup>)</h2>
        <div id="mol-chiral-table"></div>
      </div>
      <div class="card">
        <h2>Construction-A [8,4,4] EC &amp; Equal-Covolume (det = 1) L<sub>2</sub> vs. L<sub>∞</sub> Shootout + Lean 4 (36/36, 159 Cumulative)</h2>
        <div id="mol-ec-table"></div>
      </div>
    </div>
  </div>
  <div id="pane-metatype" class="pane">
    <div class="grid-2">
      <div class="card">
        <h2>Blind 6-Type Mathematical Representation Discovery &amp; Large-Scale Unseen Generalization (Labai–Makowsky 2015 × Rabusseau 2022)</h2>
        <div id="meta-6type-table"></div>
      </div>
      <div class="card">
        <h2>Shared 0.0%-UNK BPE-Byte Subword LM (V = 395) — Real Frozen Lean 4 &amp; Technical Prose (CPU-Only)</h2>
        <div id="meta-lm-table"></div>
      </div>
    </div>
    <div class="grid-2">
      <div class="card">
        <h2>Actual Held-Out Reasoning Benchmarks (Real Lean 4 Multi-Delimiter Nesting &amp; Prose Quantitative Invariants)</h2>
        <div id="meta-reason-table"></div>
      </div>
      <div class="card">
        <h2>Progress Audit (#440 Exponential Additive Gap → Multiplicative Halving &amp; Discovery-Cost Wall) + Lean 4 (42/42, 165 Cumulative)</h2>
        <div id="meta-progress-table"></div>
      </div>
    </div>
  </div>
  <div id="pane-composed" class="pane">
    <div class="grid-2">
      <div class="card">
        <h2>Blind Composition of Previously Unseen Hybrid Languages (Where Every Single #444 Type Fails Alone)</h2>
        <div id="comp-hybrid-table"></div>
      </div>
      <div class="card">
        <h2>Recursive Safe Variable Elimination on Mixed-Algebra CSPs (Key-Join [TAS-028R1] × OPH Protected-Collar Repair)</h2>
        <div id="comp-elim-table"></div>
      </div>
    </div>
    <div class="grid-2">
      <div class="card">
        <h2>Honest Negative Controls (Unsafe 1:N Fan-Trap Blocked &amp; Critical 3-SAT Expander Abstain) + Lean 4 (47/47, 170 Cumulative)</h2>
        <div id="comp-neg-table"></div>
      </div>
      <div class="card">
        <h2>Merged Sister-Session Cryptographic Audit — EML Gen XXV (#442), POT 301-Shot Live Addendum (#405) &amp; Project Logos (#438/#441)</h2>
        <div id="comp-sister-table"></div>
      </div>
    </div>
  </div>
  <div id="pane-zeroparam" class="pane">
    <div class="grid-2">
      <div class="card">
        <h2>Boger–Doudna 0p Zero-Parameter Structural Alignment vs. Trained MLP, Brute Matching &amp; Cold Symbolic</h2>
        <div id="zp-align-table"></div>
      </div>
      <div class="card">
        <h2>Orbital Transferable Δ-Learning → Crystallize to Zero-Parameter 0p&#39; LOGOS DNA (Unseen N = 6 → 24)</h2>
        <div id="zp-orbital-table"></div>
      </div>
    </div>
    <div class="grid-2">
      <div class="card">
        <h2>Adaptive Collision-Driven Observable Invention (0 Trained Weights Added) + Lean 4 (52/52, 175 Cumulative)</h2>
        <div id="zp-obs-table"></div>
      </div>
      <div class="card">
        <h2>Merged v2.0.14 Sister Milestones — EML Gen XXVI (#447), Project Logos (#445) &amp; POT Section 6 (247 Live Shots → 548 Total)</h2>
        <div id="zp-sister-table"></div>
      </div>
    </div>
  </div>
  <div id="pane-inferential" class="pane">
    <div class="grid-2">
      <div class="card">
        <h2>Soulblocks Partial-Answers Geometry (Thms 2, 3 &amp; 6) &amp; Minimum Additional Observable Discovery</h2>
        <div id="inf-soulblocks-table"></div>
      </div>
      <div class="card">
        <h2>Inferons &amp; Inferomorphisms (2605.05368) + Closure-Guarded BIRD IB vs. Dead State Cache (Steiner Living Thinking)</h2>
        <div id="inf-bird-table"></div>
      </div>
    </div>
    <div class="grid-2">
      <div class="card">
        <h2>Boss-Coordinated Signed Tensor Crossing → Certified Boolean Conversion &amp; Nonmonotone Compression (#456/#458)</h2>
        <div id="inf-crossing-table"></div>
      </div>
      <div class="card">
        <h2>Merged v2.0.15 Sister Receipts (13/13 Verified) + Lean 4 Pure-Init Audit (57/57, 180 Cumulative)</h2>
        <div id="inf-sister-table"></div>
      </div>
    </div>
  </div>
  <div id="pane-regeneration" class="pane">
    <div class="grid-2">
      <div class="card">
        <h2>Certified Regeneration-Boundary Calculus (Signed / Modular / Ternary / Boolean + Pleccative ℤ[ω], Rodin 3-6-9 &amp; PhiQ ℤ[φ])</h2>
        <div id="crbc-matrix-table"></div>
      </div>
      <div class="card">
        <h2>Unseen Mixed-Algebra Compositional Discovery (No Parity-Only Scaling) via Unified Primitive M = (lift, op<sub>R</sub>, regen)</h2>
        <div id="crbc-mixed-table"></div>
      </div>
    </div>
    <div class="grid-2">
      <div class="card">
        <h2>POT Sec 12-Calibrated Event-Driven Adaptive Hopf/RF + BIRD + Hidden Tension + Inferential Memory Observer</h2>
        <div id="crbc-hopf-table"></div>
      </div>
      <div class="card">
        <h2>Live Executable Diffo (2612.15219) Lean 4 ↔ Python Audit (362/362, 4/4 Mutants) + POT Sec 12 / EML #461 / Boss #462 Merge</h2>
        <div id="crbc-diffo-table"></div>
      </div>
    </div>
  </div>
  <div id="pane-schurbrain" class="pane">
    <div class="grid-2">
      <div class="card">
        <h2>Non-Adiabatic 2×2 Schur Contour, d=4 Maj<sub>3</sub>-Edge &amp; Putnam D1 Coboundary (#471)</h2>
        <div id="sb-schur-table"></div>
      </div>
      <div class="card">
        <h2>Farkas Sign Cones + Cauchy–Schwarz Defect D<sub>CS</sub> &amp; Period-6 Incommensurability Controls</h2>
        <div id="sb-farkas-table"></div>
      </div>
    </div>
    <div class="grid-2">
      <div class="card">
        <h2>Phase 1 Live Company Brain Hub Teammate (Zero-Drift Spherical Settling vs. SVD Shatter)</h2>
        <div id="sb-brain-table"></div>
      </div>
      <div class="card">
        <h2>Live Diffo (196/196, 4/4 Mutants) + Merged POT Sec 14 (4,535 Shots) / EML #467–#468 / Logos #454</h2>
        <div id="sb-sister-table"></div>
      </div>
    </div>
  </div>
</div>

<script>
const REGISTRY = {reg_json};
const R422 = {r422_json};
const R424 = {r424_json};
const R426 = {r426_json};
const R427 = {r427_json};
const R429 = {r429_json};
const R431 = {r431_json};
const R434 = {r434_json};
const R436 = {r436_json};
const R439 = {r439_json};
const R440 = {r440_json};
const R443 = {r443_json};
const R444 = {r444_json};
const R446 = {r446_json};
const R450 = {r450_json};
const R460 = {r460_json};
const R464 = {r464_json};
const R471 = {r471_json};

document.getElementById("hdr-sha").textContent =
  "reg=" + REGISTRY.registry_sha256.slice(0, 8) +
  (R450.science_sha256 ? " | #450=" + R450.science_sha256.slice(0, 8) : "") +
  (R460.science_sha256 ? " | #460=" + R460.science_sha256.slice(0, 8) : "") +
  (R464.science_sha256 ? " | #464=" + R464.science_sha256.slice(0, 8) : "") +
  (R471.science_sha256 ? " | #471=" + R471.science_sha256.slice(0, 8) : "");

document.querySelectorAll(".tab-btn").forEach(b => {{
  b.onclick = () => {{
    document.querySelectorAll(".tab-btn").forEach(x => x.classList.remove("active"));
    document.querySelectorAll(".pane").forEach(x => x.classList.remove("active"));
    b.classList.add("active");
    document.getElementById("pane-" + b.dataset.t).classList.add("active");
  }};
}});

function badge(c) {{
  return `<span class="pill c-${{c.split(" ")[0]}}">${{c}}</span>`;
}}

let flt = "ALL";
function selectCap(id) {{
  const c = REGISTRY.capabilities.find(x => x.capability_id === id);
  if (!c) return;
  document.querySelectorAll(".cap-node").forEach(el => el.classList.toggle("sel", el.dataset.id === id));
  document.getElementById("insp-name").textContent = c.capability_id + " — " + c.name;
  const ax = c.eight_axis_status || {{}};
  const axTable = Object.keys(ax).length
    ? `<table style="margin:8px 0;"><thead><tr><th>Evidence Axis</th><th>Status</th></tr></thead><tbody>` +
      Object.entries(ax).map(([k, v]) => `<tr><td class="mono">${{k}}</td><td class="mono">${{v}}</td></tr>`).join("") +
      `</tbody></table>`
    : "";
  document.getElementById("insp-body").innerHTML = `
    <div style="margin-bottom:8px;">${{c.evidence_classifications.map(badge).join("")}}</div>
    ${{axTable}}
    <p><strong>Math Definition:</strong> ${{c.mathematical_definition}}</p>
    <p><strong>Implementation:</strong> <span class="mono">${{c.implementation_location}}</span></p>
    <p><strong>Applicable Theorem:</strong> <span class="mono" style="color:var(--violet)">${{c.applicable_theorem}}</span></p>
    <p><strong>Receipt:</strong> <span class="mono">${{c.experimental_receipt}}</span></p>
    <p><strong>Substrate:</strong> <span class="mono">${{c.hardware_substrate}}</span></p>
    <p><strong>Limitations:</strong> <span class="warn">${{c.current_limitations}}</span></p>
    <p><strong>Reproduce:</strong> <span class="mono">${{c.reproduction_procedure}}</span></p>
    <p><strong>Review Status:</strong> <span class="mono">${{c.independent_review_status}}</span></p>`;
}}

function renderCapTab() {{
  const bar = document.getElementById("exp-filters");
  const allCls = ["ALL"].concat(REGISTRY.evidence_classifications_canonical);
  bar.innerHTML = allCls.map(c =>
    `<button class="tab-btn ${{c === flt ? "active" : ""}}" style="padding:4px 9px;font-size:0.72rem;margin:2px;" data-c="${{c}}">${{c}}</button>`
  ).join("");
  bar.querySelectorAll("button").forEach(b => {{ b.onclick = () => {{ flt = b.dataset.c; renderCapTab(); }}; }});
  const items = REGISTRY.capabilities.filter(x => flt === "ALL" || x.evidence_classifications.includes(flt));
  document.getElementById("cap-grid").innerHTML = items.map(c => `
    <div class="cap-node" data-id="${{c.capability_id}}">
      <div class="mono" style="color:var(--cyan);font-weight:700;">${{c.capability_id}}</div>
      <div style="font-weight:700;font-size:0.84rem;margin:3px 0;">${{c.name}}</div>
      <div>${{c.evidence_classifications.map(badge).join("")}}</div>
    </div>`).join("");
  document.querySelectorAll(".cap-node").forEach(el => {{ el.onclick = () => selectCap(el.dataset.id); }});
  if (items.length) selectCap(items[0].capability_id);
}}

renderCapTab();
document.getElementById("dist-table").innerHTML = `<table>
  <thead><tr><th>ID</th><th>Epistemic Distinction</th><th>Formal &amp; Empirical Grounding</th></tr></thead>
  <tbody>${{REGISTRY.five_mandatory_epistemic_distinctions.map(d =>
    `<tr><td class="mono">${{d.id}}</td><td><strong>${{d.distinction}}</strong></td><td>${{d.proof_and_evidence}}</td></tr>`
  ).join("")}}</tbody></table>`;

const p419 = R422.sec1_live_pot_419_integration_audit;
document.getElementById("live-detail").innerHTML = `
  <p><strong>Scope:</strong> <span class="warn">${{p419.pilot_scope_disclosure}}</span></p>
  <table><thead><tr><th>Instance</th><th>Decoded / True</th><th>256-State Witness</th><th>t=0</th><th>Live L1</th><th>Inside v2.4 0.068655?</th></tr></thead>
  <tbody>${{p419.operator_contract_vs_witness_audit.per_instance_breakdown.map(r => `<tr>
    <td class="mono">${{r.instance_id}}</td>
    <td class="mono">${{r.decoded_mode}} / ${{r.true_mode_unblinded}}</td>
    <td class="mono">${{r.lifted_256_state}}</td>
    <td class="good">${{r.t0_verified}}</td>
    <td class="mono">${{r.measured_resolvent_l1_err}}</td>
    <td class="${{r.within_v24_operator_bound_0p068655 ? "good" : "warn"}}">${{r.within_v24_operator_bound_0p068655 ? "YES" : "EXCEEDS (+" + ((r.ratio_to_v24_bound - 1)*100).toFixed(2) + "%)"}}</td>
  </tr>`).join("")}}</tbody></table>`;

document.getElementById("ledger-table").innerHTML = `<table>
  <thead><tr><th>ID</th><th>Program</th><th>Owner</th><th>Status</th><th>Next Gate</th></tr></thead>
  <tbody>${{R422.sec5_pending_live_experiments_ledger.programs.map(p => `<tr>
    <td class="mono">${{p.id}}</td><td><strong>${{p.title}}</strong></td><td class="mono">${{p.owner_session}}</td>
    <td class="mono">${{p.status || p.pilot_status}}</td><td>${{p.next_gate}}</td>
  </tr>`).join("")}}</tbody></table>`;

const lc = R422.sec2_eml420_consolidation_and_trace;
document.getElementById("lifecycle-box").innerHTML = `
  <div><strong>Consolidated:</strong> ${{lc.audit.total_objects_across_414_418_420}} objects → ${{lc.audit.consolidated_lifecycle_stages}} stages ·
  <strong>R⁴→C² Iso Err:</strong> <span class="good">${{lc.end_to_end_trace.stage3_chart_and_wl.r4_to_c2_isomorphism_err.toExponential(2)}}</span> ·
  <strong>Perf Schedule:</strong> <code>${{JSON.stringify(lc.end_to_end_trace.stage4_poly_and_schedules.schedule_min_latency_energy)}}</code> ·
  <strong>Research Schedule:</strong> <code>${{JSON.stringify(lc.end_to_end_trace.stage4_poly_and_schedules.schedule_physical_wave_research)}}</code></div>
  <table style="margin-top:8px;"><thead><tr><th>Stage</th><th>Name</th><th>Unified Objects</th></tr></thead>
  <tbody>${{lc.audit.six_stage_lifecycle.map(s => `<tr><td class="mono">${{s.stage}}</td><td><strong>${{s.name}}</strong></td><td class="mono">${{s.objects.join(", ")}}</td></tr>`).join("")}}</tbody></table>`;

const subs = Object.values(R422.sec3_sec4_prime_isa_and_chronos6_substrates.substrates);
document.getElementById("sub-table").innerHTML = `<table>
  <thead><tr><th>Substrate</th><th>Tag</th><th>Max Real / C Dim</th><th>Conj Ratio</th><th>Err Floor</th><th>Overhead ms</th><th>Energy mJ</th></tr></thead>
  <tbody>${{subs.map(s => `<tr>
    <td class="mono"><strong>${{s.substrate_id}}</strong></td>
    <td>${{badge(s.evidence_tag.replace("_", " "))}}</td>
    <td class="mono">${{s.max_real_dim}} / ${{s.max_complex_dim}}</td>
    <td class="mono">${{s.native_conjugation_ratio}}</td>
    <td class="mono">${{s.base_error_floor}}</td>
    <td class="mono">${{s.fixed_overhead_ms}}</td>
    <td class="mono">${{s.energy_per_shot_mJ}}</td>
  </tr>`).join("")}}</tbody></table>`;

document.getElementById("ladder-table").innerHTML = `<table>
  <thead><tr><th>Rung</th><th>Benchmark</th><th>Verified</th><th>Key Metric / Audit Finding</th></tr></thead>
  <tbody>${{R422.sec6_compositional_scaling_ladder.rungs.map(r => `<tr>
    <td class="mono"><strong>${{r.rung}}</strong></td>
    <td>${{r.name}}</td>
    <td class="good">${{r.correct}}</td>
    <td class="mono">${{JSON.stringify(r).slice(0, 145)}}</td>
  </tr>`).join("")}}</tbody></table>`;

document.getElementById("k5-table").innerHTML = `<table>
  <thead><tr><th>Level</th><th>Upfront Learn Ops</th><th>Structured Speedup</th><th>Net Speedup</th><th>OOD Ratio</th><th>FP</th></tr></thead>
  <tbody>${{R422.sec7_five_level_cumulative_knowledge.levels.map(l => `<tr>
    <td class="mono"><strong>${{l.level}}</strong></td>
    <td class="mono">${{l.upfront_learning_and_proof_ops.toLocaleString()}}</td>
    <td class="good">${{l.structured_speedup_x}}×</td>
    <td class="mono">${{l.all_test_ops_including_upfront_learning ? l.all_instance_net_speedup_x + "×" : "—"}}</td>
    <td class="${{l.ood_regression_ratio > 1.0 ? "warn" : "mono"}}">${{l.ood_regression_ratio}}×</td>
    <td class="good">${{l.false_positives}}</td>
  </tr>`).join("")}}</tbody></table>`;

if (R424 && R424.sec2_seven_convergence_mechanisms) {{
  const traces = R424.sec2_seven_convergence_mechanisms.traces_for_interactive_visualizer;
  const seriesMeta = [
    {{ key: "grover_m1", label: "Grover M=1 (overshoots r=12)", color: "#f43f5e", on: true }},
    {{ key: "grover_m4_overshoot", label: "Grover Unknown M=4 (crashes)", color: "#fb923c", on: true }},
    {{ key: "ylc_m1", label: "YLC Fixed-Point M=1 (R461)", color: "#38bdf8", on: true }},
    {{ key: "ylc_m4", label: "YLC Fixed-Point M=4 (0 overshoot)", color: "#a78bfa", on: true }},
    {{ key: "regen_m1_clean", label: "Regen Selective Gain (Clean)", color: "#10b981", on: true }},
    {{ key: "regen_m1_noisy_barrier", label: "Regen Noise-Floor Collapse", color: "#94a3b8", on: true }},
    {{ key: "hybrid_wl_m1", label: "Hybrid WL Conjugation+Damp", color: "#facc15", on: false }},
  ];
  function renderSpiralChart() {{
    const tDiv = document.getElementById("spiral-toggles");
    tDiv.innerHTML = seriesMeta.map((s, i) =>
      `<button class="tab-btn ${{s.on ? "active" : ""}}" style="padding:3px 8px;font-size:0.71rem;border-color:${{s.on ? s.color : "#23324e"}};color:${{s.on ? s.color : "#93a7c4"}}" data-i="${{i}}">${{s.label}}</button>`
    ).join("");
    tDiv.querySelectorAll("button").forEach(b => {{
      b.onclick = () => {{ const idx = Number(b.dataset.i); seriesMeta[idx].on = !seriesMeta[idx].on; renderSpiralChart(); }};
    }});
    const W = 680, H = 260, padL = 44, padR = 16, padT = 16, padB = 34;
    const xOf = r => padL + (r / 12.0) * (W - padL - padR);
    const yOf = p => H - padB - p * (H - padT - padB);
    let grid = "";
    for (let g = 0; g <= 4; g++) {{
      const p = g * 0.25, y = yOf(p);
      grid += `<line x1="${{padL}}" y1="${{y}}" x2="${{W - padR}}" y2="${{y}}" stroke="#1c2a44" stroke-width="1"/>`;
      grid += `<text x="${{padL - 6}}" y="${{y + 4}}" text-anchor="end" fill="#8ea3c2" font-size="10">${{p.toFixed(2)}}</text>`;
    }}
    for (let r = 0; r <= 12; r += 2) {{
      const x = xOf(r);
      grid += `<text x="${{x}}" y="${{H - 12}}" text-anchor="middle" fill="#8ea3c2" font-size="10">r=${{r}}</text>`;
    }}
    let paths = "";
    seriesMeta.filter(s => s.on).forEach(s => {{
      const pts = (traces[s.key] || []).map(pt => `${{xOf(pt.round).toFixed(1)}},${{yOf(pt.marked_prob).toFixed(1)}}`).join(" ");
      paths += `<polyline fill="none" stroke="${{s.color}}" stroke-width="2.2" points="${{pts}}"/>`;
    }});
    document.getElementById("spiral-chart").innerHTML =
      `<svg viewBox="0 0 ${{W}} ${{H}}" style="width:100%;height:auto;background:#0a1120;border:1px solid #23324e;border-radius:10px;">${{grid}}${{paths}}</svg>`;
  }}
  renderSpiralChart();

  const s4 = R424.sec4_adaptive_computational_spiral;
  document.getElementById("spiral-revs").innerHTML =
    `<p class="mono" style="color:var(--emerald)">${{s4.spiral_summary.effective_dim_contraction}} · Residual: ${{s4.spiral_summary.residual_contraction}}</p>` +
    `<table><thead><tr><th>Rev</th><th>Eff Dim</th><th>WL Modes</th><th>ρ(K)</th><th>Residual</th><th>Exec+Adapt Ops</th></tr></thead><tbody>` +
    s4.adaptive_spiral_revolutions.map(r => `<tr>
      <td class="mono">${{r.rev}}</td><td class="mono"><strong>${{r.effective_dim}}</strong></td>
      <td class="mono">${{r.physical_wl_modes}}</td><td class="mono">${{r.trap_rho_K}}</td>
      <td class="${{r.solution_residual === 0 ? "good" : "mono"}}">${{r.solution_residual}}</td>
      <td class="mono">${{(r.exec_ops + r.discovery_adapt_ops).toLocaleString()}}</td>
    </tr>`).join("") +
    `</tbody></table><p class="warn" style="font-size:0.78rem;margin-top:8px;">Negative Control (Incompressible Expander N=64): ${{s4.negative_control_incompressible_expander_N64.verdict}}</p>`;

  const s6 = R424.sec6_benchmark_ladder_and_learning;
  document.getElementById("spiral-rungs").innerHTML =
    `<table><thead><tr><th>Rung</th><th>DOF</th><th>Settle (ms)</th><th>SNR (dB)</th><th>Outcome</th></tr></thead><tbody>` +
    s6.rungs.map(r => `<tr>
      <td class="mono"><strong>${{r.rung.split("_")[0]}}</strong></td>
      <td class="mono">${{r.channels_10["2_independent_physical_dof"]}}</td>
      <td class="mono">${{r.channels_10["7_settling_time_ms"]}}</td>
      <td class="mono">${{r.channels_10["4_snr_db"]}}</td>
      <td style="font-size:0.76rem;">${{r.spiral_outcome}}</td>
    </tr>`).join("") + `</tbody></table>`;

  const lrn = s6.observer_learning_shortening_G0_to_G3;
  document.getElementById("spiral-learning").innerHTML =
    `<p class="good">${{lrn.mean_revolutions_drop}}</p>` +
    `<table><thead><tr><th>Gen</th><th>Mean Revs</th><th>Net Ops (incl Learn)</th><th>Struct Speedup</th><th>OOD Tax</th><th>FP</th></tr></thead><tbody>` +
    lrn.generations.map(g => `<tr>
      <td class="mono"><strong>${{g.generation}}</strong></td>
      <td class="good">${{g.mean_revolutions_structured}}</td>
      <td class="mono">${{g.total_ops_incl_upfront_learning.toLocaleString()}}</td>
      <td class="good">${{g.structured_inference_speedup_x}}×</td>
      <td class="${{g.ood_overhead_ratio > 1.0 ? "warn" : "mono"}}">${{g.ood_overhead_ratio}}×</td>
      <td class="good">${{g.false_positives}}</td>
    </tr>`).join("") + `</tbody></table>`;
}}

if (R426 && R426.sec4_major_minor_arcs) {{
  const samples = R426.sec4_major_minor_arcs.arc_vis_samples || [];
  const arcFlags = {{ major: true, minor: true, spike: true }};
  function renderArcPlot() {{
    const tDiv = document.getElementById("s2-arc-toggles");
    tDiv.innerHTML = [
      ["major", "Major Arcs (q≤6)", "#10b981"],
      ["minor", "Minor Arcs", "#64748b"],
      ["spike", "Adversarial q=37 Spike", "#f43f5e"],
    ].map(([k, lbl, col]) =>
      `<button class="tab-btn ${{arcFlags[k] ? "active" : ""}}" style="padding:3px 8px;font-size:0.71rem;border-color:${{arcFlags[k] ? col : "#23324e"}};color:${{arcFlags[k] ? col : "#93a7c4"}}" data-k="${{k}}">${{lbl}}</button>`
    ).join("");
    tDiv.querySelectorAll("button").forEach(b => {{
      b.onclick = () => {{ arcFlags[b.dataset.k] = !arcFlags[b.dataset.k]; renderArcPlot(); }};
    }});
    const W = 640, H = 220, padL = 38, padR = 14, padT = 16, padB = 30;
    const maxS = Math.max(26, ...samples.map(s => s.abs_S));
    let bars = "";
    const bw = (W - padL - padR) / Math.max(1, samples.length);
    samples.forEach((s, i) => {{
      if (s.is_major && !arcFlags.major) return;
      if (!s.is_major && !arcFlags.minor) return;
      const h = (s.abs_S / maxS) * (H - padT - padB);
      const x = padL + i * bw;
      const y = H - padB - h;
      bars += `<rect x="${{x.toFixed(1)}}" y="${{y.toFixed(1)}}" width="${{Math.max(2, bw - 1).toFixed(1)}}" height="${{h.toFixed(1)}}" fill="${{s.is_major ? "#10b981" : "#475569"}}" opacity="0.88"/>`;
    }});
    if (arcFlags.spike) {{
      const sx = padL + 0.108 * (W - padL - padR);
      bars += `<line x1="${{sx.toFixed(1)}}" y1="${{padT + 14}}" x2="${{sx.toFixed(1)}}" y2="${{H - padB}}" stroke="#f43f5e" stroke-width="2.5"/>`;
      bars += `<text x="${{(sx + 6).toFixed(1)}}" y="${{padT + 22}}" fill="#fda4af" font-size="10" font-weight="700">Adv Minor Spike (q=37) Caught by Lean Thm 4!</text>`;
    }}
    const axis = `<line x1="${{padL}}" y1="${{H - padB}}" x2="${{W - padR}}" y2="${{H - padB}}" stroke="#334155"/>` +
      `<text x="${{padL}}" y="${{H - 10}}" fill="#8ea3c2" font-size="10">α=0</text>` +
      `<text x="${{(padL + (W - padL - padR) / 2).toFixed(1)}}" y="${{H - 10}}" text-anchor="middle" fill="#8ea3c2" font-size="10">α=1/2</text>` +
      `<text x="${{W - padR}}" y="${{H - 10}}" text-anchor="end" fill="#8ea3c2" font-size="10">α=1</text>`;
    document.getElementById("s2-arc-chart").innerHTML =
      `<svg viewBox="0 0 ${{W}} ${{H}}" style="width:100%;height:auto;background:#0a1120;border:1px solid #23324e;border-radius:10px;">${{axis}}${{bars}}</svg>` +
      `<p class="mono" style="font-size:0.75rem;color:var(--emerald);margin-top:6px;">Vinogradov r₃(101) = ${{R426.sec4_major_minor_arcs.vinogradov_three_primes_N101.exact_r3_101}} exact · 6/6 harmonic constraint classes verified · Vaughan error 1.33e-15</p>`;
  }}
  renderArcPlot();

  const revs = R426.sec6_adaptive_contour_spiral.revolutions || [];
  let activeRev = 3;
  function renderContourPlot() {{
    const bDiv = document.getElementById("s2-contour-btns");
    bDiv.innerHTML = revs.map((r, i) =>
      `<button class="tab-btn ${{activeRev === i ? "active" : ""}}" style="padding:3px 9px;font-size:0.71rem;" data-i="${{i}}">Rev ${{r.rev}} (r=${{r.contour_radius}}, Nq=${{r.n_quad_nodes}})</button>`
    ).join("");
    bDiv.querySelectorAll("button").forEach(b => {{ b.onclick = () => {{ activeRev = Number(b.dataset.i); renderContourPlot(); }}; }});
    const rev = revs[activeRev] || revs[0];
    const W = 640, H = 220, cx0 = 260, cy0 = 112, scale = 165;
    const px = x => cx0 + x * scale;
    const py = y => cy0 - y * scale;
    const poles = activeRev >= 2 ? R426.sec6_adaptive_contour_spiral.poles_after_cut : R426.sec6_adaptive_contour_spiral.poles_before_cut;
    let svg = `<line x1="20" y1="${{cy0}}" x2="${{W - 20}}" y2="${{cy0}}" stroke="#1e293b"/><line x1="${{cx0}}" y1="12" x2="${{cx0}}" y2="${{H - 12}}" stroke="#1e293b"/>`;
    svg += `<circle cx="${{cx0}}" cy="${{cy0}}" r="${{scale}}" fill="none" stroke="#334155" stroke-dasharray="4,4"/>`;
    const rPx = rev.contour_radius * scale;
    svg += `<circle cx="${{px(1)}}" cy="${{py(0)}}" r="${{rPx.toFixed(1)}}" fill="rgba(16,185,129,0.10)" stroke="#10b981" stroke-width="2.2"/>`;
    for (let j = 0; j < rev.n_quad_nodes; j++) {{
      const th = (j + 0.5) * 2 * Math.PI / rev.n_quad_nodes;
      const zx = 1 + rev.contour_radius * Math.cos(th), zy = rev.contour_radius * Math.sin(th);
      const upper = zy > 0;
      svg += `<circle cx="${{px(zx).toFixed(1)}}" cy="${{py(zy).toFixed(1)}}" r="${{upper ? 4.2 : 3.0}}" fill="${{upper ? "#38bdf8" : "#475569"}}"/>`;
    }}
    poles.forEach(p => {{
      const isOne = Math.abs(p.re - 1.0) < 0.01 && Math.abs(p.im) < 0.01;
      svg += `<circle cx="${{px(p.re).toFixed(1)}}" cy="${{py(p.im).toFixed(1)}}" r="${{isOne ? 5.5 : 4.5}}" fill="${{isOne ? "#10b981" : "#f43f5e"}}"/>`;
    }});
    svg += `<text x="24" y="24" fill="#7dd3fc" font-size="10.5" font-weight="700">Cyan = Upper-Half Physical Shifts (${{rev.physical_solves}} solves via 2× Conjugate Halving)</text>`;
    svg += `<text x="24" y="42" fill="#6ee7b7" font-size="10">Witness Mass: ${{rev.witness_mass}} · Trap Leak: ${{rev.trap_leak_mass}} · Residual: ${{rev.residual}}</text>`;
    document.getElementById("s2-contour-chart").innerHTML =
      `<svg viewBox="0 0 ${{W}} ${{H}}" style="width:100%;height:auto;background:#0a1120;border:1px solid #23324e;border-radius:10px;">${{svg}}</svg>` +
      `<p style="font-size:0.75rem;color:var(--muted);margin-top:6px;">${{rev.action}}</p>`;
  }}
  renderContourPlot();

  const p8 = R426.sec8_physical_pot_bats_contour;
  document.getElementById("s2-pot-table").innerHTML =
    `<p class="warn" style="font-size:0.77rem;margin-bottom:8px;">${{p8.physical_stability_discovery}}</p>` +
    `<table><thead><tr><th>Ch</th><th>POT Hz</th><th>BATS Hz</th><th>Shift z</th><th>Naive ρ(Q/z)</th><th>Adjoint H<sub>z</sub> ρ</th></tr></thead><tbody>` +
    p8.shift_stability_audit.map(s => `<tr>
      <td class="mono">${{s.channel_idx}}</td><td class="mono">${{s.pot_parallel_freq_hz}}</td>
      <td class="mono">${{s.bats_parallel_freq_hz}}</td><td class="mono">${{s.shift_z.re}}+${{s.shift_z.im}}i</td>
      <td class="${{s.naive_single_loop_stable ? "good" : "bad"}}">${{s.naive_feedback_rho}} ${{s.naive_single_loop_stable ? "OK" : "UNSTABLE"}}</td>
      <td class="good">${{s.conjugate_adjoint_loop_rho}} STABLE</td>
    </tr>`).join("") + `</tbody></table>`;

  const t7 = R426.sec7_hidden_complexity_torture.cases || [];
  document.getElementById("s2-torture-table").innerHTML =
    `<table><thead><tr><th>Adversarial Pathology</th><th>Hidden Cost Exposed</th></tr></thead><tbody>` +
    t7.map(c => `<tr><td class="mono" style="font-size:0.75rem;"><strong>${{c.pathology}}</strong></td><td style="font-size:0.75rem;">${{c.hidden_cost_exposed}}</td></tr>`).join("") +
    `</tbody></table>`;
}}

if (R427 && R427.sec2_boolean_fourier_q_stability) {{
  const rc = R427.sec2_boolean_fourier_q_stability.rho_stability_curve || [];
  const W = 640, H = 220, padL = 42, padR = 16, padT = 18, padB = 30;
  const xR = r => padL + ((r - 0.1) / 0.8) * (W - padL - padR);
  const yS = v => H - padB - ((v - 0.5) / 0.5) * (H - padT - padB);
  let qSvg = `<line x1="${{padL}}" y1="${{H - padB}}" x2="${{W - padR}}" y2="${{H - padB}}" stroke="#334155"/>`;
  [0.5, 0.75, 1.0].forEach(v => {{
    qSvg += `<line x1="${{padL}}" y1="${{yS(v)}}" x2="${{W - padR}}" y2="${{yS(v)}}" stroke="#1c2a44"/>`;
    qSvg += `<text x="${{padL - 5}}" y="${{yS(v) + 4}}" text-anchor="end" fill="#8ea3c2" font-size="9.5">${{v.toFixed(2)}}</text>`;
  }});
  [
    ["dictator_q2", "#10b981", "Dictator (deg 1 — JMW Optimal)"],
    ["maj3_q2", "#38bdf8", "Maj₃ (deg 1+3)"],
    ["parity2_q2", "#f59e0b", "Parity₂ (deg 2)"],
    ["parity5_q2", "#f43f5e", "Parity₅ (deg 5)"],
  ].forEach(([k, col, lbl], idx) => {{
    const pts = rc.map(p => `${{xR(p.rho).toFixed(1)}},${{yS(p[k]).toFixed(1)}}`).join(" ");
    qSvg += `<polyline fill="none" stroke="${{col}}" stroke-width="2.2" points="${{pts}}"/>`;
    qSvg += `<text x="${{padL + 10}}" y="${{24 + idx * 14}}" fill="${{col}}" font-size="9.5" font-weight="700">— ${{lbl}}</text>`;
  }});
  document.getElementById("brk-qstab-chart").innerHTML =
    `<svg viewBox="0 0 ${{W}} ${{H}}" style="width:100%;height:auto;background:#0a1120;border:1px solid #23324e;border-radius:10px;">${{qSvg}}</svg>` +
    `<p class="mono" style="font-size:0.75rem;color:var(--emerald);margin-top:6px;">Lean Thm 2 at ρ=1/2: q=9 Maj₃ &lt; Dictator (-3.92e-3) · q=10 Maj₃ &gt; Dictator (+5.31e-4, sharp ceiling!)</p>`;

  const sr = (R426 && R426.sec9_breaker_and_complexity_barriers) ? R426.sec9_breaker_and_complexity_barriers.breaker_stochastic_resonance_sweep_n16.curve : [];
  if (sr.length) {{
    let srSvg = `<line x1="${{padL}}" y1="${{H - padB}}" x2="${{W - padR}}" y2="${{H - padB}}" stroke="#334155"/>`;
    const bw = (W - padL - padR) / sr.length;
    sr.forEach((pt, i) => {{
      const h = pt.solve_rate * (H - padT - padB - 14);
      const x = padL + i * bw + 8;
      const y = H - padB - h;
      const peak = pt.solve_rate >= 0.99;
      srSvg += `<rect x="${{x.toFixed(1)}}" y="${{y.toFixed(1)}}" width="${{(bw - 16).toFixed(1)}}" height="${{h.toFixed(1)}}" rx="4" fill="${{peak ? "#10b981" : (pt.noise_sigma === 0 ? "#f43f5e" : "#38bdf8")}}"/>`;
      srSvg += `<text x="${{(x + (bw - 16) / 2).toFixed(1)}}" y="${{(y - 5).toFixed(1)}}" text-anchor="middle" fill="#e2e8f0" font-size="10" font-weight="700">${{(pt.solve_rate * 100).toFixed(0)}}%</text>`;
      srSvg += `<text x="${{(x + (bw - 16) / 2).toFixed(1)}}" y="${{H - 10}}" text-anchor="middle" fill="#8ea3c2" font-size="9.5">σ=${{pt.noise_sigma}}</text>`;
    }});
    document.getElementById("brk-sr-chart").innerHTML =
      `<svg viewBox="0 0 ${{W}} ${{H}}" style="width:100%;height:auto;background:#0a1120;border:1px solid #23324e;border-radius:10px;">${{srSvg}}</svg>` +
      `<p class="mono" style="font-size:0.75rem;color:var(--emerald);margin-top:6px;">Noiseless σ=0: 40% → Optimal Noise σ=1.2: 100% Verified t=0! Potts 3f TF24 3-COL: 6/6 (vs #400 0/12).</p>`;
  }}

  const c3 = R427.sec9_decisive_3chart_physical_noise_benchmark;
  document.getElementById("brk-3chart-table").innerHTML =
    `<table><thead><tr><th>Chart</th><th>Deg</th><th>κ</th><th>Error</th><th>Accuracy</th><th>POT ms / mJ</th></tr></thead><tbody>` +
    c3.phase1_three_chart_comparison_N3000.map(r => `<tr>
      <td style="font-size:0.75rem;"><strong>${{r.chart}}</strong></td>
      <td class="mono">${{r.fourier_degree}}</td><td class="mono">${{r.physical_kappa}}</td>
      <td class="${{r.observable_error_rate < 0.15 ? "good" : "warn"}}">${{(r.observable_error_rate * 100).toFixed(2)}}%</td>
      <td class="mono">${{(r.witness_accuracy * 100).toFixed(2)}}%</td>
      <td class="mono">${{r.latency_ms_pot_model}} / ${{r.energy_mj_pot_model}}</td>
    </tr>`).join("") + `</tbody></table>` +
    `<p class="good" style="font-size:0.78rem;margin-top:8px;">Blind Unsupplied-Chart Discovery (12 Frozen Instances): Original Coords ${{c3.phase2_blind_unsupplied_chart_discovery_12_frozen_instances.original_coords_pass_ge_80pct_acc}} → PRIME Blind Chart ${{c3.phase2_blind_unsupplied_chart_discovery_12_frozen_instances.prime_blind_chart_pass_ge_80pct_acc}}!</p>`;

  const pc = R427.sec7_google_lean_proof_compression_benchmark.executable_29_slab_benchmark.four_strictly_separated_compression_levels;
  document.getElementById("brk-proof-table").innerHTML =
    `<table><thead><tr><th>Compression Level</th><th>Size Cut</th><th>Kernel Speedup</th><th>Verdict</th></tr></thead><tbody>` +
    pc.map(l => `<tr>
      <td style="font-size:0.74rem;"><strong>${{l.level}}</strong></td>
      <td class="mono">${{l.size_compression_x}}×</td>
      <td class="${{l.kernel_verification_speedup_x > 10 ? "good" : "warn"}}">${{l.kernel_verification_speedup_x}}×</td>
      <td style="font-size:0.73rem;">${{l.verdict}}</td>
    </tr>`).join("") + `</tbody></table>`;
}}

if (R429 && R429.section1_dual_field_stability) {{
  const s1 = R429.section1_dual_field_stability;
  document.getElementById("s3-dyn-table").innerHTML =
    `<table><thead><tr><th>Shifted-Resolvent Dynamics (z = 0.80+0.14i, ρ(Q/z)=1.23)</th><th>Eff. κ</th><th>Steps</th><th>Status</th></tr></thead><tbody>` +
    s1.seven_dynamics_comparison.map(d => `<tr>
      <td style="font-size:0.75rem;"><strong>${{d.method}}</strong></td>
      <td class="mono">${{d.effective_kappa === null ? "—" : d.effective_kappa}}</td>
      <td class="mono">${{d.steps_to_tol}}</td>
      <td class="${{d.diverged ? "bad" : (d.converged ? "good" : "warn")}}">${{d.diverged ? "DIVERGED" : (d.converged ? "CONVERGED" : "STALLED (κ²)")}}</td>
    </tr>`).join("") + `</tbody></table>` +
    `<p class="mono" style="font-size:0.74rem;color:var(--amber);margin-top:8px;">Physical Non-Idealities: H_z &gt; 0 is NOT unconditional physical stability (fails at η ≥ 2/λ_max, τ ≥ π/2λ_max, or ||Δ|| ≥ σ_min). Direct instability uses |z| &lt; ρ(Q), not Re(z) &lt; 1.</p>`;

  const s9 = R429.section9_real_external_google_proof_compression.five_separated_compression_axes;
  const uS = s9.axis_3_real_lean4_kernel_wall_time.unmodified_google_10_files_s;
  const hS = s9.axis_2_generator_hoisting_ablation.hoisting_only_kernel_s;
  const cS = s9.axis_3_real_lean4_kernel_wall_time.prime_compressed_file_s;
  const maxS = Math.max(uS, hS, cS) * 1.12;
  const bars = [
    {{label: "Unmodified Google (100 deg-26 V)", val: uS, col: "#38bdf8"}},
    {{label: "Hoisting-Only Ablation (100 deg-26 V)", val: hS, col: "#f43f5e"}},
    {{label: "PRIME Symbolic Domination (60/100 V)", val: cS, col: "#10b981"}},
  ];
  let lSvg = "";
  bars.forEach((b, idx) => {{
    const y = 26 + idx * 54;
    const w = (b.val / maxS) * 340;
    lSvg += `<text x="14" y="${{y - 6}}" fill="#cbd5e1" font-size="11" font-weight="700">${{b.label}}</text>`;
    lSvg += `<rect x="14" y="${{y}}" width="${{w.toFixed(1)}}" height="22" rx="5" fill="${{b.col}}"/>`;
    lSvg += `<text x="${{(22 + w).toFixed(1)}}" y="${{y + 15}}" fill="#e2e8f0" font-size="11" font-weight="700">${{b.val.toFixed(2)}} s</text>`;
  }});
  document.getElementById("s3-lean-chart").innerHTML =
    `<svg viewBox="0 0 470 190" style="width:100%;height:auto;background:#0a1120;border:1px solid #23324e;border-radius:10px;">${{lSvg}}</svg>` +
    `<p class="good" style="font-size:0.78rem;margin-top:8px;">Real Lean 4 v4.31.0 Kernel Win: 359.94s → 270.77s (1.33×, -89.17s saved, 40/100 deg-26 obligations eliminated, 0 sorry, [propext, Quot.sound] only). Hoisting alone was 0.70× SLOWER!</p>`;

  const s6 = R429.section6_untouched_3sat_adaptive_noise.eight_method_comparison;
  const tf = R429.section7_factorized_oscillator_scaling.exact_400_tf24_benchmark;
  let satSvg = "";
  const bw3 = 48;
  s6.forEach((m, i) => {{
    const h = m.verified_solve_rate_runs * 125;
    const x = 22 + i * (bw3 + 7);
    const y = 148 - h;
    const col = m.verified_solve_rate_runs >= 0.99 ? "#10b981" : (i === 0 ? "#f59e0b" : "#38bdf8");
    satSvg += `<rect x="${{x}}" y="${{y.toFixed(1)}}" width="${{bw3}}" height="${{h.toFixed(1)}}" rx="4" fill="${{col}}"/>`;
    satSvg += `<text x="${{x + bw3/2}}" y="${{(y - 5).toFixed(1)}}" text-anchor="middle" fill="#e2e8f0" font-size="9.5" font-weight="700">${{m.solved_runs}}</text>`;
    satSvg += `<text x="${{x + bw3/2}}" y="164" text-anchor="middle" fill="#8ea3c2" font-size="8.5">M${{i+1}}</text>`;
  }});
  document.getElementById("s3-sat-chart").innerHTML =
    `<svg viewBox="0 0 470 176" style="width:100%;height:auto;background:#0a1120;border:1px solid #23324e;border-radius:10px;">${{satSvg}}</svg>` +
    `<p class="mono" style="font-size:0.74rem;color:var(--emerald);margin-top:6px;">M4 (Frustration Adaptive, 0 external schedule), M6 (Orbit-to-Cut), M8 (Combined): 72/72 (100%, 0 FP). Exact #400 TF24 (24v, 56e): 3f Potts ${{tf.factorized_3f_potts_oscillator.solved_count}} vs #400 0/12 (CPU DSATUR still faster).</p>`;

  const jRows = R429.section4_certified_contour_filter.nonnormal_jordan_matrix_audit;
  const uRows = R429.section10_unified_shortening_model.audit_table;
  document.getElementById("s3-jordan-table").innerHTML =
    `<table><thead><tr><th>Jordan Size m</th><th>Scalar Bound</th><th>True Matrix Err</th><th>Underprediction</th></tr></thead><tbody>` +
    jRows.map(j => `<tr><td class="mono">m = ${{j.jordan_block_size_m}}</td><td class="mono">${{j.scalar_eigenvalue_bound}}</td><td class="${{j.scalar_bound_fails ? "bad" : "good"}}">${{j.true_matrix_quadrature_err}}</td><td class="${{j.scalar_bound_fails ? "bad" : "good"}}">${{j.underprediction_factor}}×</td></tr>`).join("") +
    `</tbody></table>` +
    `<table style="margin-top:10px;"><thead><tr><th>Shortening Audit (#418–#429)</th><th>K=1 Win?</th><th>Breakeven</th></tr></thead><tbody>` +
    uRows.map(u => `<tr><td style="font-size:0.73rem;">${{u.experiment}}</td><td class="${{u.single_shot_k1_wins_vs_digital ? "good" : "warn"}}">${{u.single_shot_k1_wins_vs_digital ? "YES" : "NO"}}</td><td style="font-size:0.72rem;">${{u.amortized_k_breakeven_vs_digital}}</td></tr>`).join("") +
    `</tbody></table>`;
}}

if (R431 && R431.theseus_0 && R434 && R434.experiment_a_blind_oxigen_conservation) {{
  const pr = R431.theseus_0.progressive_plank_replacement;
  const pl = R431.theseus_0.plasticity_frontier_negative_control;
  const thsRows = [
    ["Stage 0 (Pure Neural StepJEPA)", "0/3", pr.stage_0_neural_3of3.active_neural_params, (pr.stage_0_neural_3of3.id_acc*100).toFixed(1)+"%", (pr.stage_0_neural_3of3.ood_acc*100).toFixed(2)+"%"],
    ["Stage 1 (Plank 1 -> G_GAUGE_DECODE)", "1/3", pr.stage_1_plank1_symbolic_stitch.active_neural_params, (pr.stage_1_plank1_symbolic_stitch.theseus_aligned_bridge_id_acc*100).toFixed(1)+"%", (pr.stage_1_plank1_symbolic_stitch.theseus_aligned_bridge_ood_acc*100).toFixed(2)+"%"],
    ["Stage 2 (Planks 1-2 -> + G_OPERATOR_STEP)", "2/3", pr.stage_2_planks12_symbolic_stitch.active_neural_params, (pr.stage_2_planks12_symbolic_stitch.theseus_aligned_bridge_id_acc*100).toFixed(1)+"%", (pr.stage_2_planks12_symbolic_stitch.theseus_aligned_bridge_ood_acc*100).toFixed(2)+"%"],
    ["Stage 3a (Full Symbolic CPU Organ)", "3/3", 0, (pr.stage_3a_full_symbolic_cpu_organ.id_acc*100).toFixed(1)+"%", (pr.stage_3a_full_symbolic_cpu_organ.ood_acc*100).toFixed(2)+"%"],
    ["Stage 3b (Live POT Probe C1/C2 Intertwiner)", "3/3", 0, (pr.stage_3b_live_pot_physical_intertwiner.id_acc*100).toFixed(1)+"%", (pr.stage_3b_live_pot_physical_intertwiner.ood_acc_probe_c1*100).toFixed(2)+"%"],
    ["Stage 4a (Novel Mod-3, Frozen 3/3 DNA)", "Frozen", 0, "—", (pl.frozen_3of3_symbolic_novel_ood_acc*100).toFixed(1)+"%"],
    ["Stage 4b (Novel Mod-3, Core + Plastic Frontier)", "Hybrid", 114, (pl.hybrid_certified_core_plus_plastic_frontier_novel_id_acc*100).toFixed(1)+"%", (pl.hybrid_certified_core_plus_plastic_frontier_novel_ood_acc*100).toFixed(1)+"%"],
  ];
  document.getElementById("dna-theseus-table").innerHTML =
    `<table><thead><tr><th>Stage</th><th>Swapped</th><th>Params</th><th>ID Acc</th><th>Unseen OOD</th></tr></thead><tbody>` +
    thsRows.map(r => `<tr><td style="font-size:0.74rem;"><strong>${{r[0]}}</strong></td><td class="mono">${{r[1]}}</td><td class="mono">${{r[2]}}</td><td class="mono">${{r[3]}}</td><td class="${{r[4].startsWith("100") ? "good" : "warn"}}">${{r[4]}}</td></tr>`).join("") +
    `</tbody></table><p class="mono" style="font-size:0.74rem;color:var(--emerald);margin-top:8px;">INS-48 5/5 Gates PASS on M5 Metal MLX (Overfit-16=1.0, GradRatio=1.372, PR=7.59/3.49). SEMIOSIS-0: 32/32 unseen transfer (2.884× amortized vs backtrack, N*=2, 0 mirages).</p>`;

  const ea = R434.experiment_a_blind_oxigen_conservation;
  const fsa = ea.auto_compiled_oxigen_doob_fsa;
  const ctl = ea.identifiability_vs_empirical_coincidence_controls;
  document.getElementById("dna-oxigen-table").innerHTML =
    `<table><thead><tr><th>Blind OxiGen Conservation Audit (9 Shared Elements)</th><th>Result</th><th>Status</th></tr></thead><tbody>` +
    `<tr><td>Unlabeled Mixed Matrix (16 Ionic + 10 Alloys, No Split)</td><td class="mono">dim ker = ${{ea.mixed_corpus_without_domain_split_nullspace_dim}}</td><td class="warn">COLLAPSES</td></tr>` +
    `<tr><td>Blind Epigenetic Domain Split (D1 Ionic / D2 Alloys)</td><td class="mono">${{ea.blind_epigenetic_domain_split.D1_true_ionic_captured}}/16 ionic, ${{ea.blind_epigenetic_domain_split.D1_metallic_false_positives}} FP, ${{ea.blind_epigenetic_domain_split.D2_metallic_correctly_abstained}}/10 abstained</td><td class="good">100% PURITY</td></tr>` +
    `<tr><td>Rediscovered Primitive Vector ẑ (dim=1, +8 excess eqs)</td><td class="mono">[${{ea.discovered_conservation_law.discovered_primitive_vector.join(",")}}]</td><td class="good">EXACT MATCH</td></tr>` +
    `<tr><td>Strictly Unseen Multi-Cation Crystals (CaTiO3, MgFe2O4...)</td><td class="mono">${{ea.discovered_conservation_law.unseen_heldout_crystals_zero_residual}}/${{ea.discovered_conservation_law.unseen_heldout_crystals_total}} zero residual</td><td class="good">100% EXACT</td></tr>` +
    `<tr><td>Underdetermined Fit (5 random rows) / Disconnected ({{NaCl,KCl}}+{{MgO,CaO}})</td><td class="mono">dim=${{ctl.underdetermined_5rows_nullspace_dim}} (0/8 heldout) / dim=${{ctl.disconnected_components_dim_before_bridge}}→${{ctl.disconnected_dim_after_single_Na2O_bridge}}</td><td class="good">REJECTED</td></tr>` +
    `<tr><td>Auto-Compiled Doob FSA vs. Unconstrained Sampling</td><td class="mono">${{(fsa.doob_fsa_neutral_rate*100).toFixed(0)}}% vs. ${{(fsa.unconstrained_neutral_rate*100).toFixed(0)}}% (cut drift ${{fsa.max_cut_conservation_drift}})</td><td class="good">20× GAIN</td></tr>` +
    `</tbody></table>`;

  const eb = R434.experiment_b_blind_symmetry_dna_0;
  const b1 = eb.world_b1_scrambled_z6_vs_hardcoded_fft;
  const b2 = eb.world_b2_hidden_eisenstein_cubic;
  const b3 = eb.world_b3_real_pot_broken_symmetry_audit;
  document.getElementById("dna-sym-table").innerHTML =
    `<table><thead><tr><th>Symmetry / Broken-Symmetry World</th><th>Baseline</th><th>Symmetry DNA</th></tr></thead><tbody>` +
    `<tr><td>Scrambled Z6 Ring (secret π=[0,3,1,4,2,5])</td><td class="warn">Raw ${{(b1.arm_blind_raw_linear_ood_acc*100).toFixed(1)}}% / Human FFT ${{(b1.arm_hardcoded_human_fft_ood_acc*100).toFixed(1)}}%</td><td class="good">${{(b1.arm_symmetry_dna_theseus_ood_acc*100).toFixed(1)}}% (comm=${{b1.discovered_commutator_defect}})</td></tr>` +
    `<tr><td>Hidden Eisenstein Cubic C3 / Z[ω] (1+ω+ω²=0)</td><td class="warn">Raw Linear ${{(b2.blind_raw_linear_ood_acc*100).toFixed(1)}}%</td><td class="good">${{(b2.eisenstein_dna_intertwiner_ood_acc*100).toFixed(1)}}% (|Σ|=${{b2.pleroma_3way_unit_sum_abs}})</td></tr>` +
    `<tr><td>Live POT Passive Lid (Unanchored vs. Capacitive Anchor)</td><td class="bad">Unanchored ${{(b3.unanchored_passive_lid_gauge_err*100).toFixed(2)}}% REJECTED</td><td class="good">Anchored ${{(b3.capacitive_anchored_mag_gauge_err*100).toFixed(2)}}% CERTIFIED (rep 0.23%)</td></tr>` +
    `<tr><td>Live POT #405 OOD Progression (750 + 3,966 shots)</td><td class="mono">MLP 50% · POT Heart 79.2%</td><td class="good">2/2 Steel of Theseus 95.8% · |FFT| 100%</td></tr>` +
    `</tbody></table>`;

  const ec = R434.experiment_c_recursive_invariant_chain;
  const b4 = eb.world_b4_asymmetry_abstention_and_pleroma_litmus;
  document.getElementById("dna-rec-table").innerHTML =
    `<table><thead><tr><th>Recursive Invariant &amp; Pleroma Check</th><th>Measured</th><th>Verdict</th></tr></thead><tbody>` +
    `<tr><td>Cycle 1 Blind Bisimulation (Scrambled 16-state T)</td><td class="mono">16 → ${{ec.cycle_1_fiber_quotient.quotient_dim}} (defect ${{ec.cycle_1_fiber_quotient.intertwiner_defect}})</td><td class="good">4.0× COLLAPSE</td></tr>` +
    `<tr><td>Cycle 2 Quotient Automorphism (R2 ∘ R1 on Q1)</td><td class="mono">4 → ${{ec.cycle_2_quotient_symmetry_invariant.compressed_dim}} (composed ${{ec.cycle_2_quotient_symmetry_invariant.composed_R2_o_R1_defect}})</td><td class="good">8.0× TOTAL</td></tr>` +
    `<tr><td>Random Asymmetric Expander (P vs. NP Seam w/ #433)</td><td class="mono">16 → ${{ec.p_vs_np_expander_negative_control.quotient_dim}} (1.0×; Aut={{e}} comm=${{b4.asymmetric_graph_min_nonid_commutator}})</td><td class="warn">ABSTAINS (OPEN)</td></tr>` +
    `<tr><td>Pleroma Litmus: Opposite Contradictions (+1, -1)</td><td class="mono">Signed sum=${{b4.pleroma_opposite_contradictions_plus1_minus1.signed_global_sum}} (MIRAGE) vs Parseval=${{b4.pleroma_opposite_contradictions_plus1_minus1.parseval_orthogonal_power}}</td><td class="good">CAUGHT</td></tr>` +
    `<tr><td>Pleroma Litmus: Dead Zero (x=0) vs. Nonzero Consistent</td><td class="mono">Dead rejected (${{b4.pleroma_dead_zero_activity_rejected.genuine_pleroma_consistent}}) vs Consistent (${{b4.pleroma_genuine_consistent_zero_nonzero_field.genuine_pleroma_consistent}})</td><td class="good">SEPARATED</td></tr>` +
    `</tbody></table><p class="mono" style="font-size:0.74rem;color:var(--cyan);margin-top:8px;">Lean 4: LogosDnaSemiosisTheseus.lean 17/17 pure-Init theorems in #434 (expanded to 22/22 in #436; 145 cumulative PRIME thms, 0 sorry, 0 Classical.choice).</p>`;
}}

if (R436 && R436.experiment_1_depth_law_0_crystallize_before_evict && R436.experiment_2_valiant_holographic_green_dna) {{
  const e1 = R436.experiment_1_depth_law_0_crystallize_before_evict;
  const regMap = e1.six_operator_regimes;
  const rNames = [
    ["1_golden_arnold_cat", "1. Golden Arnold Cat (SL(2,Z))"],
    ["2_nongolden_dyadic_sl2z", "2. Non-Golden Dyadic [[2,1],[3,2]]"],
    ["3_elliptic_rotation", "3. Elliptic Rotation (Period 4)"],
    ["4_rank1_irreversible_quotient", "4. Rank-1 Irreversible (det=0)"],
    ["5_nonlinear_reversible_feistel", "5. Nonlinear Reversible Feistel"],
    ["6_noisy_unstructured_control", "6. Noisy Unstructured Control"],
  ];
  const yn = v => v ? `<span class="good">YES</span>` : `<span class="warn">NO</span>`;
  document.getElementById("depth-regimes-table").innerHTML =
    `<table><thead><tr><th>Operator Regime (Hidden Gauge S=[[3,5],[1,2]], N=${{e1.prime_modulus_N}})</th><th>Period</th><th>Rev</th><th>Pred</th><th>Fast-Fwd</th><th>Underst.</th><th>L=10⁶ Unseen</th><th>Tier</th></tr></thead><tbody>` +
    rNames.map(([k, lbl]) => {{
      const r = regMap[k];
      const t = r.four_property_taxonomy;
      const per = r.exact_recurrence_period > 0 ? String(r.exact_recurrence_period) : "N/A";
      const tier = r.blind_law_certified_tier_a ? `<span class="good">A (Evicted B)</span>` : `<span class="warn">B (MoDA)</span>`;
      return `<tr><td style="font-size:0.74rem;"><strong>${{lbl}}</strong></td><td class="mono">${{per}}</td><td>${{yn(t.reversible)}}</td><td>${{yn(t.one_step_predictable)}}</td><td>${{yn(t.O_log_L_fast_forwardable)}}</td><td>${{yn(t.certified_understanding)}}</td><td class="mono">${{r.unseen_L1M_forward_exact}}/${{r.unseen_ics_tested}} (${{r.fast_forward_L1M_matmuls}} mm)</td><td>${{tier}}</td></tr>`;
    }}).join("") +
    `</tbody></table><p class="mono" style="font-size:0.74rem;color:var(--emerald);margin-top:8px;">4-Property Separation Proven: Rank-1 is Fast-Forwardable (5/5 @ L=10⁶) but NOT Reversible (0/5); Nonlinear Feistel is Reversible (5/5) &amp; Predictable but NOT Fast-Forwardable (Lean Thm 16) → clean Tier B MoDA fallback (0 fake laws).</p>`;

  const bc = e1.baseline_comparison_and_cost_ledger;
  const pA = bc.prime_crystallize_before_evict_tier_a;
  const rev = bc.revnet_reversible_layer;
  const dmd = bc.float64_ordinary_system_id_dmd;
  const chp = bc.binomial_checkpointing_revolve;
  const bM = bc.bounded_moda_raw_S4;
  const uM = bc.unbounded_moda_raw_O_L;
  document.getElementById("depth-cost-table").innerHTML =
    `<table><thead><tr><th>Architecture / Memory Strategy</th><th>Mem (L=10⁶)</th><th>Ops (L=10⁶)</th><th>Unseen IC?</th><th>Exact Horizon</th></tr></thead><tbody>` +
    `<tr><td><strong>PRIME Crystallize-Before-Evict (Tier A)</strong></td><td class="good">${{pA.memory_ints_L1M}} ints</td><td class="good">${{pA.L1M_forward_matmuls}} mm (+${{pA.discovery_and_cert_ops}} disc)</td><td class="good">5/5 (100%)</td><td class="good">Unbounded mod N</td></tr>` +
    `<tr><td>RevNet (Reversible Layer)</td><td class="mono">${{rev.memory_ints_L1M}} ints</td><td class="warn">${{rev.L1M_forward_ops.toLocaleString()}} steps</td><td class="mono">O(L) replay</td><td class="mono">Sequential only</td></tr>` +
    `<tr><td>Float64 Ordinary System ID (DMD)</td><td class="mono">4 f64</td><td class="mono">O(log L) f64</td><td class="bad">FAILS</td><td class="bad">Explodes @ depth ${{dmd.unwrapped_float64_integer_explosion_depth}} (t≤6 err ${{dmd.unwrapped_train_t0_to_t6_err}})</td></tr>` +
    `<tr><td>Binomial Checkpointing (Revolve)</td><td class="mono">${{chp.memory_ints_L1M}} ints</td><td class="warn">${{chp.L1M_recompute_ops.toLocaleString()}} ops</td><td class="warn">NO</td><td class="mono">Replay only</td></tr>` +
    `<tr><td>Bounded MoDA Raw (S=4 slots)</td><td class="mono">${{bM.memory_ints_L1M}} ints</td><td class="bad">Evicts t=0</td><td class="bad">NO</td><td class="bad">Amnesia &gt; 4</td></tr>` +
    `<tr><td>Unbounded MoDA Raw (O(L) KV)</td><td class="bad">${{uM.memory_ints_L1M.toLocaleString()}} ints</td><td class="warn">Lookup only</td><td class="warn">NO</td><td class="mono">O(L) wall</td></tr>` +
    `</tbody></table><p class="mono" style="font-size:0.74rem;color:var(--cyan);margin-top:8px;">Speedup vs. RevNet @ L=10⁶: <strong>${{pA.compute_speedup_vs_revnet_at_L1M.toLocaleString()}}×</strong> · Memory cut vs. Unbounded MoDA: <strong>${{pA.memory_reduction_vs_unbounded_moda_at_L1M.toLocaleString()}}×</strong> · Float64 DMD proves finite numerical agreement ≠ exact certification.</p>`;

  const e2 = R436.experiment_2_valiant_holographic_green_dna;
  const c1 = e2.case1_nonplanar_k33_and_cube_even_parity;
  const c2 = e2.case2_hidden_37deg_rotated_basis_discovery;
  const c3 = e2.case3_sharp_p_hard_or3_negative_control;
  document.getElementById("depth-holo-table").innerHTML =
    `<table><thead><tr><th>Valiant Holant / Green Boundary Case</th><th>Basis &amp; Defect</th><th>Contraction / Count</th><th>Verdict</th></tr></thead><tbody>` +
    `<tr><td>Non-Planar K<sub>3,3</sub> (9 edges) Even-Parity</td><td class="mono">H (45°), joint=${{c1.joint_vertex_and_edge_defect}}</td><td class="mono">${{c1.k33_brute_configs}} → ${{c1.k33_holographic_terms}} terms (cnt=${{c1.k33_holographic_count}}, err=${{c1.k33_abs_err}})</td><td class="good">256× COLLAPSE</td></tr>` +
    `<tr><td>12-Edge Cubic Graph Even-Parity</td><td class="mono">Green cancel err=${{c1.green_interior_edge_cancellation_err}}</td><td class="mono">${{c1.cube_brute_configs}} → ${{c1.cube_holographic_terms}} terms (cnt=${{c1.cube_holographic_count}}, err=${{c1.cube_abs_err}})</td><td class="good">${{c1.contraction_collapse_ratio_cube}}× COLLAPSE</td></tr>` +
    `<tr><td>Hidden 37°-Rotated Parity (Blind Search)</td><td class="mono">Std H fails (${{c2.standard_hadamard_defect_fails}}) → Blind ${{c2.blind_discovered_basis_defect}}</td><td class="mono">K<sub>3,3</sub> cnt=${{c2.k33_holographic_count}} (err=${{c2.k33_abs_err}})</td><td class="good">BLIND DISCOVERED</td></tr>` +
    `<tr><td>#P-Hard OR<sub>3</sub> (#3-SAT) Negative Control</td><td class="warn">Vertex-only M=[[0,1],[1,-1]]: 0.0 (ILLUSION!)<br/>Complementary edge → [[2,1],[1,1]] ratio=${{c3.scale_invariant_edge_entanglement_ratio}}</td><td class="mono">min joint GL(2)=${{c3.min_joint_vertex_and_edge_defect_GL2}} &gt; tol ${{c3.holographic_cert_tol}}</td><td class="warn">ABSTAINED (EXACT)</td></tr>` +
    `</tbody></table><p style="font-size:0.74rem;color:var(--amber);margin-top:8px;"><strong>Arnold-Cat Obstruction on OR<sub>3</sub>:</strong> Diagonalizing OR<sub>3</sub> alone twists every complementary edge (M<sup>−1</sup>)<sup>⊤</sup>M<sup>−1</sup> into Arnold's Cat Map [[2,1],[1,1]] (scale-invariant entanglement 1/√2 = 0.7071)! True holographic collapse requires BOTH halves of Green's (M, M<sup>−1</sup>) pair to be tractable.</p>`;

  const la = R436.lean_audit;
  document.getElementById("depth-logos-table").innerHTML =
    `<table><thead><tr><th>Cross-Session &amp; Formal Proof Verification</th><th>Result</th><th>Status</th></tr></thead><tbody>` +
    `<tr><td>#433 Project Logos: Masked Feistel vs. Cyclic NLFSR</td><td class="mono">Masked Feistel 16/16 (comm 8→17) vs. Cyclic NLFSR (8→88)</td><td class="good">EXACT MIRROR</td></tr>` +
    `<tr><td>#433 Project Logos: Scrambled AND-Petersen Blind ER</td><td class="mono">278 → 85 clauses (0 FP, P0 refuted) vs. random 4-SAT width wall</td><td class="good">SEAM ALIGNED</td></tr>` +
    `<tr><td>#433 Project Logos: OxiGen N=16 &amp; Haralambis k=3,4</td><td class="mono">267,498,660 exact; 76 k=3 certs; k=4 strict gap μ=1/4 &gt; κ=2/9</td><td class="good">SYNCED</td></tr>` +
    `<tr><td>Lean 4 Pure-Init Audit (v4.29.1 &amp; v4.31.0)</td><td class="mono">${{la.theorem_count_checked}}/22 thms in LogosDnaSemiosisTheseus.lean (145 cumulative)</td><td class="good">0 SORRY · 0 CHOICE</td></tr>` +
    `<tr><td>Dual-Run Determinism &amp; Epistemic Guardrails</td><td class="mono">dual_run=${{R436.dual_run_bit_identical}} · sha=${{R436.science_sha256.slice(0, 12)}} · P_vs_NP=${{R436.epistemic_contract.p_vs_np_claim}}</td><td class="good">SEALED</td></tr>` +
    `</tbody></table><p class="mono" style="font-size:0.74rem;color:var(--muted);margin-top:8px;">Unified Principle: Every LOGOS gene is a certified boundary law; Green/Valiant interior cancellation (M M<sup>−1</sup> = I) &amp; Crystallize-Before-Evict turn O(L) trajectories or 2<sup>E</sup> bulk sums into O(1) navigable symbols whenever algebraic structure exists — and cleanly abstain when it does not.</p>`;
}}

if (R439 && R439.experiment_1_stokes_dirac_redheffer_replicator) {{
  const p1 = R439.experiment_1_stokes_dirac_redheffer_replicator;
  document.getElementById("port-replicator-table").innerHTML =
    `<table><thead><tr><th>Desktop Replicator Rev S/F2 Stokes–Dirac Verification</th><th>Measured</th><th>Status</th></tr></thead><tbody>` +
    `<tr><td>Interior Port Complementarity (e<sub>R</sub>=e<sub>L</sub>, f<sub>R</sub>+f<sub>L</sub>=0)</td><td class="mono">${{p1.interior_port_complementarity_err}}</td><td class="good">EXACT 0.0</td></tr>` +
    `<tr><td>Interior Power Cancellation (Σ Re(e<sup>†</sup>f))</td><td class="mono">${{p1.interior_power_cancellation_err}}</td><td class="good">EXACT 0.0</td></tr>` +
    `<tr><td>Cayley DIMSUM Parseval (½(||a||²−||b||²) = Re(e<sup>†</sup>f))</td><td class="mono">${{p1.cayley_dimsum_wave_power_parseval_err}}</td><td class="good">EXACT</td></tr>` +
    `<tr><td>Redheffer ★ vs. Direct Stokes–Dirac Solve (Lossless / Damped)</td><td class="mono">${{p1.redheffer_vs_direct_stokes_dirac_lossless_err}} / ${{p1.redheffer_vs_direct_stokes_dirac_damped_err}}</td><td class="good">IDENTICAL</td></tr>` +
    `<tr><td>Redheffer ★ vs. Geometry of Interaction Neumann Trace (ρ=${{p1.goi_execution_formula_loop_spectral_radius}})</td><td class="mono">${{p1.redheffer_vs_goi_neumann_series_err}}</td><td class="good">★ = GoI</td></tr>` +
    `<tr><td>Lossless 4-Stage Unitarity &amp; Associativity (★<sub>LR</sub> = ★<sub>RL</sub>)</td><td class="mono">${{p1.lossless_cascade_unitarity_err}} / ${{p1.redheffer_associativity_err}}</td><td class="good">CLOSED</td></tr>` +
    `<tr><td>1.2 mm Moth-Scale Backing Absorber Passivity (σ<sub>max</sub> &lt; 1)</td><td class="mono">σ=${{p1.damped_moth_absorber_sigma_max}} · P<sub>in</sub>=${{p1.damped_energy_balance_p_in_p_out_p_diss[0]}} = ${{p1.damped_energy_balance_p_in_p_out_p_diss[1]}} + ${{p1.damped_energy_balance_p_in_p_out_p_diss[2]}}</td><td class="good">PASSIVE</td></tr>` +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--cyan);margin-top:8px;">4-Stage Cascade: DRV8870/2×43µH (V,I) → PZT-8 Gyrator/Borofloat33 (F,v; S₁₂=−S₂₁) → 240mm DURAN r=120mm Cavity/Moth Absorber (p,u) → 650nm SMI Retro r=125.05mm (E,H).</p>`;

  const p2 = R439.experiment_2_six_substrate_dimsum_and_logL_redheffer;
  const sm = p2.six_substrate_dimsum_compatibility_matrix;
  const rows6 = [
    ["1. Boolean Support", sm["1_BOOLEAN_SUPPORT"].native_algebra, "OxiGen N=12 feasible=" + sm["1_BOOLEAN_SUPPORT"].oxigen_n12_feasible, sm["1_BOOLEAN_SUPPORT"].dimsum_guard],
    ["2. Probabilistic Log-DP", sm["2_PROBABILISTIC_LOG"].native_algebra, "OxiGen N=12 cnt=" + sm["2_PROBABILISTIC_LOG"].oxigen_n12_exact_count.toLocaleString() + " (p=" + sm["2_PROBABILISTIC_LOG"].oxigen_n12_prob + ")", sm["2_PROBABILISTIC_LOG"].dimsum_guard],
    ["3. Complex Harmonic", sm["3_COMPLEX_HARMONIC"].native_algebra, "|S₁₁|=" + sm["3_COMPLEX_HARMONIC"].reference_S11_mag, sm["3_COMPLEX_HARMONIC"].dimsum_guard],
    ["4. Electrical LC (DRV8870)", sm["4_ELECTRICAL_LC_DRV8870"].native_algebra, "Theseus err=" + sm["4_ELECTRICAL_LC_DRV8870"].theseus_port_err_vs_harmonic, sm["4_ELECTRICAL_LC_DRV8870"].status],
    ["5. Mechanical PZT-8 Wafer", sm["5_MECHANICAL_PZT8_WAFER"].native_algebra, "Theseus err=" + sm["5_MECHANICAL_PZT8_WAFER"].theseus_port_err_vs_harmonic, sm["5_MECHANICAL_PZT8_WAFER"].status],
    ["6. Optical 650nm SMI", sm["6_OPTICAL_650NM_SMI_CAVITY"].native_algebra, "Theseus err=" + sm["6_OPTICAL_650NM_SMI_CAVITY"].theseus_port_err_vs_harmonic, sm["6_OPTICAL_650NM_SMI_CAVITY"].status],
  ];
  document.getElementById("port-substrates-table").innerHTML =
    `<table><thead><tr><th>Substrate</th><th>Native Algebra</th><th>Verified Parity</th><th>DimSum Guard</th></tr></thead><tbody>` +
    rows6.map(r => `<tr><td style="font-size:0.74rem;"><strong>${{r[0]}}</strong></td><td style="font-size:0.73rem;">${{r[1]}}</td><td class="mono">${{r[2]}}</td><td class="good" style="font-size:0.72rem;">${{r[3]}}</td></tr>`).join("") +
    `</tbody></table><p class="warn" style="font-size:0.73rem;margin-top:8px;">Explicit #435 DimSum Barriers Enforced: Signed cancellation blocked on Boolean (G24_3); Tropical (max,+) Viterbi blocked on passive linear physical waves (G24_4); nonlinear Boolean requires active thresholds.</p>`;

  const p3 = R439.experiment_3_dependency_breaking_progress_measure;
  const r1 = p3.regime_1_ip6_parity_cut, r2 = p3.regime_2_oxigen_n12_charge_cut, r3 = p3.regime_3_hierarchical_3level_xor_tree, r4 = p3.regime_4_steiner_pair_er_anti_progress_control, r5 = p3.regime_5_split_equality_w6_expander_wall;
  document.getElementById("port-progress-table").innerHTML =
    `<table><thead><tr><th>Cut Regime</th><th>Interface Collapse</th><th>ΔΦ<sub>port</sub> (bits)</th><th>Gate Verdict</th></tr></thead><tbody>` +
    `<tr><td>1. Hidden IP<sub>6</sub> Parity Cut</td><td class="mono">${{r1.raw_left_states}} → ${{r1.certified_mn_rank}} (${{r1.compression_ratio}}×)</td><td class="good">+${{r1.delta_phi_bits}}</td><td class="good">ADMITTED</td></tr>` +
    `<tr><td>2. OxiGen N=12 Prefix Charge</td><td class="mono">${{r2.raw_left_states.toLocaleString()}} → ${{r2.certified_mn_rank}}</td><td class="good">+${{r2.delta_phi_bits}}</td><td class="good">ADMITTED</td></tr>` +
    `<tr><td>3. 3-Level XOR Tree</td><td class="mono">${{r3.phi_bits_trajectory.join(" → ")}} bits</td><td class="good">+4, +2, +1</td><td class="good">MONOTONE (Thm 22)</td></tr>` +
    `<tr><td>4. Coupled Steiner Pair-ER (#435)</td><td class="mono">clauses 8→11 · cut 4→5 bits</td><td class="bad">${{r4.delta_phi_bits}}</td><td class="bad">REJECTED</td></tr>` +
    `<tr><td>5. Split-Equality w=6 Expander</td><td class="mono">MN rank=${{r5.exact_mn_rank}} (${{r5.local_binary_pair_candidates_tested}} pairs)</td><td class="warn">best ${{r5.best_semantically_sound_delta_phi_bits}}</td><td class="warn">ABSTAINED (OPEN)</td></tr>` +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--emerald);margin-top:8px;">Lean Thm 22 (phi k + k ≤ phi 0): ΔΦ<sub>port</sub> &gt; 0 is a sound, monotone Lyapunov progress measure — without falsely claiming to break worst-case P vs NP.</p>`;

  const ff = p2.redheffer_logL_fast_forward_crystallize_before_evict;
  const la = R439.lean_audit;
  document.getElementById("port-fast-table").innerHTML =
    `<table><thead><tr><th>Fast-Forward, Lean 4 &amp; Cross-Session Sync</th><th>Measured</th><th>Status</th></tr></thead><tbody>` +
    `<tr><td>Periodic L=64 / L=10<sup>6</sup> Passband Redheffer ★</td><td class="mono">${{ff.L64_star_ops}} / ${{ff.L1M_star_ops}} stars (${{ff.L1M_speedup_vs_sequential.toLocaleString()}}×; err ${{ff.L1M_vs_chebyshev_eig_err}})</td><td class="good">|t|=${{ff.L1M_nontrivial_transmission_mag}}</td></tr>` +
    `<tr><td>Aperiodic Disordered 16-Cell Chain</td><td class="mono">forced periodic err=${{ff.aperiodic_disordered_16cell_err_if_forced_periodic}}</td><td class="warn">TIER B FALLBACK</td></tr>` +
    `<tr><td>Lean 4 Pure-Init (v4.29.1 &amp; v4.31.0)</td><td class="mono">${{la.theorem_count_checked}}/28 thms in LogosDnaSemiosisTheseus.lean (151 cumulative)</td><td class="good">0 SORRY · 0 CHOICE</td></tr>` +
    `<tr><td>#435 EML Gen XXIV Sync</td><td class="mono">Objects #51–#54 · 24 Lean mods (492 pub/964 thms) · 204/204 pytest</td><td class="good">SYNCED</td></tr>` +
    `<tr><td>#437 Project Logos CAT-MODA Sync</td><td class="mono">13 pure-Init thms · T=50 saddle 2.95e-13 vs 9.91e8 · 10<sup>18</sup> warp</td><td class="good">SYNCED</td></tr>` +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--muted);margin-top:8px;">dual_run=${{R439.dual_run_bit_identical}} · sha=${{R439.science_sha256.slice(0, 12)}} · P_vs_NP=${{R439.epistemic_contract.p_vs_np_claim}} · 0 USB touches · 0 new subsystems.</p>`;
}}

if (R440 && R440.domain_1_structured_symbolic) {{
  const d1 = R440.domain_1_structured_symbolic;
  const t1a = d1.task_1a_hidden_4state_parity_wfa_unseen_L14_to_20;
  const t1b = d1.task_1b_oxigen_unseen_length_N8_to_N12_reasoning;
  const t1c = d1.task_1c_nonrational_dyck1_honest_ceiling;
  document.getElementById("hankel-d1-table").innerHTML =
    `<table><thead><tr><th>Model (Entropy Floor=${{t1a.true_entropy_floor_bits}} bpt)</th><th>bpt / PPL</th><th>Params</th><th>Unseen L≥10 Parity</th></tr></thead><tbody>` +
    `<tr><td><strong>PRIME Spectral Hankel + CBE</strong></td><td class="good">${{t1a.prime_hankel_atlas_cbe.bits_per_tok}} / ${{t1a.prime_hankel_atlas_cbe.perplexity}}</td><td class="good">${{t1a.prime_hankel_atlas_cbe.n_params}}</td><td class="good">${{(t1a.prime_hankel_atlas_cbe.unseen_L10plus_parity_reasoning_acc*100).toFixed(1)}}%</td></tr>` +
    `<tr><td>Small CPU Backprop MLP</td><td class="mono">${{t1a.small_cpu_backprop_lm.bits_per_tok}} / ${{t1a.small_cpu_backprop_lm.perplexity}}</td><td class="mono">${{t1a.small_cpu_backprop_lm.n_params_or_entries}}</td><td class="warn">ctx-3 blind</td></tr>` +
    `<tr><td>Backoff Trigram</td><td class="mono">${{t1a.backoff_ngram.bits_per_tok}} / ${{t1a.backoff_ngram.perplexity}}</td><td class="mono">${{t1a.backoff_ngram.n_params_or_entries}}</td><td class="warn">${{(t1a.backoff_ngram.unseen_L10plus_parity_reasoning_acc*100).toFixed(1)}}%</td></tr>` +
    `<tr><td>Prefix-Suffix Retrieval</td><td class="mono">${{t1a.prefix_suffix_retrieval.bits_per_tok}} / ${{t1a.prefix_suffix_retrieval.perplexity}}</td><td class="mono">${{t1a.prefix_suffix_retrieval.n_params_or_entries}}</td><td class="warn">lookup only</td></tr>` +
    `<tr><td>Balle-2014 Raw WFA (rank 4)</td><td class="bad">${{t1a.balle2014_spectral_wfa.bits_per_tok}} / ${{t1a.balle2014_spectral_wfa.perplexity}}</td><td class="mono">${{t1a.balle2014_spectral_wfa.n_params}}</td><td class="warn">${{(t1a.balle2014_spectral_wfa.unseen_L10plus_parity_reasoning_acc*100).toFixed(1)}}% (${{(t1a.balle2014_spectral_wfa.neg_prob_oscillation_rate*100).toFixed(1)}}% neg-osc)</td></tr>` +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--emerald);margin-top:8px;">OxiGen N=8→N=12 unseen exact reasoning: <strong>${{(t1b.unseen_N12_exact_reasoning_acc*100).toFixed(0)}}%</strong> (z=[${{t1b.prime_crystallized_charge_vector.join(",")}}]) · Honest Dyck-1 context-free ceiling: rank-4 WFA fails unseen depth 5 (${{t1c.score_balanced_depth5}} vs ${{t1c.score_unbalanced_depth5}}).</p>`;

  const d2 = R440.domain_2_real_lean4_proofs;
  const d3 = R440.domain_3_real_natural_language;
  document.getElementById("hankel-d23-table").innerHTML =
    `<table><thead><tr><th>CPU Baseline</th><th>Lean 4 Proofs bpt / top-1</th><th>Tech Prose bpt / top-1</th><th>Neg-Osc / Notes</th></tr></thead><tbody>` +
    `<tr><td><strong>PRIME Hankel + 1 Global Scalar</strong></td><td class="good">${{d2.prime_hankel_atlas_cbe.bits_per_tok}} / ${{(d2.prime_hankel_atlas_cbe.top1_acc*100).toFixed(2)}}%</td><td class="good">${{d3.prime_hankel_atlas_cbe.bits_per_tok}} / ${{(d3.prime_hankel_atlas_cbe.top1_acc*100).toFixed(2)}}% (BEST)</td><td class="good">β=${{d2.prime_hankel_atlas_cbe.global_scalar_beta}} / ${{d3.prime_hankel_atlas_cbe.global_scalar_beta}} · 0% forget</td></tr>` +
    `<tr><td>Backoff Trigram</td><td class="good">${{d2.backoff_ngram.bits_per_tok}} / ${{(d2.backoff_ngram.top1_acc*100).toFixed(2)}}%</td><td class="mono">${{d3.backoff_ngram.bits_per_tok}} / ${{(d3.backoff_ngram.top1_acc*100).toFixed(2)}}%</td><td class="mono">1.13–1.31M tok/s CPU</td></tr>` +
    `<tr><td>Small CPU Backprop MLP</td><td class="mono">${{d2.small_cpu_backprop_lm.bits_per_tok}} / ${{(d2.small_cpu_backprop_lm.top1_acc*100).toFixed(2)}}%</td><td class="mono">${{d3.small_cpu_backprop_lm.bits_per_tok}} / ${{(d3.small_cpu_backprop_lm.top1_acc*100).toFixed(2)}}%</td><td class="mono">Adam CPU backprop</td></tr>` +
    `<tr><td>Balle-2014 Raw WFA (rank 10)</td><td class="warn">${{d2.balle2014_spectral_wfa.bits_per_tok}} / ${{(d2.balle2014_spectral_wfa.top1_acc*100).toFixed(2)}}%</td><td class="warn">${{d3.balle2014_spectral_wfa.bits_per_tok}} / ${{(d3.balle2014_spectral_wfa.top1_acc*100).toFixed(2)}}%</td><td class="bad">${{(d2.balle2014_spectral_wfa.neg_prob_oscillation_rate*100).toFixed(1)}}% / ${{(d3.balle2014_spectral_wfa.neg_prob_oscillation_rate*100).toFixed(1)}}% neg-osc!</td></tr>` +
    `<tr><td>Prefix-Suffix Retrieval</td><td class="bad">${{d2.prefix_suffix_retrieval.bits_per_tok}} / ${{(d2.prefix_suffix_retrieval.top1_acc*100).toFixed(2)}}%</td><td class="bad">${{d3.prefix_suffix_retrieval.bits_per_tok}} / ${{(d3.prefix_suffix_retrieval.top1_acc*100).toFixed(2)}}%</td><td class="mono">63K / 23K entries</td></tr>` +
    `</tbody></table><p class="warn" style="font-size:0.73rem;margin-top:8px;">Parzival Audit: Streaming at 355K–1.31M tok/s on CPU proves ZERO reasoning by itself (raw Balle WFA trails n-grams &amp; backprop on open text until stabilized by global normalization or symbolic crystallization). Test UNK frac disclosed: Lean ${{(d2.test_unk_fraction*100).toFixed(1)}}%, Prose ${{(d3.test_unk_fraction*100).toFixed(1)}}%.</p>`;

  const a4 = R440.part_4_audit_of_439_progress_and_certifiable_bounds;
  const rowsS = a4.defect_2_exact_mn_intractability_fixed_by_sandwich.width_scaling_table;
  document.getElementById("hankel-audit-table").innerHTML =
    `<table><thead><tr><th>Width w</th><th>Exact MN O(4<sup>w</sup>)</th><th>Certifiable Ops</th><th>Reduction</th><th>LB ≤ MN ≤ U<sub>cert</sub></th><th>ΔU (≥1)</th></tr></thead><tbody>` +
    rowsS.map(r => `<tr><td class="mono">w=${{r.cut_width_w}}</td><td class="warn">${{r.exact_mn_bruteforce_entries_4pow_w.toLocaleString()}}</td><td class="good">${{r.cert_ops_poly}}</td><td class="good">${{r.certification_work_reduction_x}}×</td><td class="good">${{r.sampled_hankel_lower_bound}} ≤ ${{r.true_mn_rank}} ≤ ${{r.certified_witness_upper_bound_U_after}}</td><td class="mono">-${{r.integer_descent_delta_U}}</td></tr>`).join("") +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--amber);margin-top:8px;">Defect 1 (#439 Zeno Gap): exact rational Φ<sub>k</sub>=1+2<sup>−k</sup> gives 100/100 ΔΦ&gt;0 yet fails to terminate → fixed by Lean Thm 23 (U<sub>k</sub>+k·δ<sub>min</sub>≤U<sub>0</sub>). Expander w=8: sampled Hankel LB=${{a4.defect_2_exact_mn_intractability_fixed_by_sandwich.expander_w8_sampled_hankel_lb_refutes_low_rank}} refutes low-rank collapse instantly.</p>`;

  const la40 = R440.lean_audit;
  document.getElementById("hankel-synth-table").innerHTML =
    `<table><thead><tr><th>Unified Concept</th><th>Verified Bridge</th><th>Status</th></tr></thead><tbody>` +
    `<tr><td>Ho–Kalman = Balle-2014 Spectral WFA</td><td class="mono">Lean Thm 25: P<sup>+</sup>(P A<sub>σ</sub> S)S<sup>+</sup> = A<sub>σ</sub></td><td class="good">PROVED (0 CHOICE)</td></tr>` +
    `<tr><td>Karma Scalar Field (the_scalar_field.html §6)</td><td class="mono">Local law + 1 global scalar (6/6 aufbau vs 0/6 bare; β<sub>global</sub>)</td><td class="good">UNIFIED</td></tr>` +
    `<tr><td>Project Morphogenesis &amp; PHS Body (INS-55)</td><td class="mono">10-param PHS 0.326 OOD &amp; 0% passivity fail vs 724-param MLP 1.926 (100% fail)</td><td class="good">SAME OPERATION</td></tr>` +
    `<tr><td>Lean 4 Pure-Init Suite (v4.29.1 &amp; v4.31.0)</td><td class="mono">${{la40.theorem_count_checked}}/31 thms in LogosDnaSemiosisTheseus.lean (154 cumulative)</td><td class="good">0 SORRY · 0 CHOICE</td></tr>` +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--muted);margin-top:8px;">dual_run=${{R440.dual_run_bit_identical}} · sha=${{R440.science_sha256.slice(0, 12)}} · CPU-only (0 GPU, 0 USB) · 92/92 pytest PASS.</p>`;
}}

if (R443 && R443.part_2_e8_positive_control_and_theta_series) {{
  const p2 = R443.part_2_e8_positive_control_and_theta_series;
  document.getElementById("mol-theta-table").innerHTML =
    `<table><thead><tr><th>Shell m (‖v‖²=2m)</th><th>σ<sub>3</sub>(m)</th><th>E<sub>4</sub>(q) = 240·σ<sub>3</sub>(m)</th><th>Direct Enum</th><th>Cumul. Compress vs 8 Roots</th></tr></thead><tbody>` +
    p2.theta_series_E4_verification_shells_1_to_4.map(r =>
      `<tr><td class="mono">m=${{r.shell_m}} (‖v‖²=${{r.norm_sq}})</td><td class="mono">${{r.sigma_3_m}}</td><td class="good">${{r.e4_predicted_count.toLocaleString()}}</td><td class="good">${{r.direct_enumerated_count.toLocaleString()}}</td><td class="good">${{r.cumulative_compression_vs_8_simple_roots_x.toLocaleString()}}× (${{r.cumulative_vectors_up_to_m.toLocaleString()}} vecs)</td></tr>`
    ).join("") +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--emerald);margin-top:8px;">8 simple roots (512 B) → 240 roots (kissing valence 56), Coxeter h=${{p2.coxeter_number_h}} (exp [${{p2.coxeter_exponents_discovered.join(",")}}]), braid/comm err=${{p2.braid_s_i_s_j_s_i_max_err}}, |W(E8)|=${{p2.weyl_group_order.toLocaleString()}}. Prior E8 receipts recovered: #259/#260/#264 falsified, #261 home-turf 0.719, #310 Kimi D8/W3 failed kill-test, #394 3-bit Voronoi 3.49× win.</p>`;

  const p3 = R443.part_3_blind_generator_discovery;
  const bKeys = [
    ["E_8 (240, random O(8) + shuffle)", "POS_1_E8_ROTATED_SHUFFLED_240"],
    ["D_8 (112, random O(8) + shuffle)", "POS_2_D8_ROTATED_SHUFFLED_112"],
    ["D_4 (24, random O(4) + shuffle)", "POS_3_D4_ROTATED_SHUFFLED_24"],
    ["A_2 (6, random O(2) + shuffle)", "POS_4_A2_ROTATED_SHUFFLED_6"],
    ["Noisy E8 (σ=0.15) → Conway–Sloane EC", "POS_5_NOISY_E8_AFTER_CONWAY_SLOANE_EC"],
    ["NEG: Random 240-pt Sphere in ℝ⁸", "NEG_1_RANDOM_ANTIPODAL_SPHERE_240"],
    ["NEG: Raw Noisy E8 (σ=0.15, no EC)", "NEG_2_NOISY_E8_SIGMA_015_RAW"],
  ];
  document.getElementById("mol-blind-table").innerHTML =
    `<table><thead><tr><th>Blind Input (No Labels / No Basis)</th><th>Discovered Molecule</th><th>Hausdorff / Residual</th><th>Compress</th></tr></thead><tbody>` +
    bKeys.map(([lbl, k]) => {{
      const d = p3[k];
      if (d.certified) {{
        return `<tr><td style="font-size:0.74rem;">${{lbl}}</td><td class="good">${{d.discovered_dynkin.dynkin_family}} (r=${{d.discovered_simple_root_count}}, h=${{d.discovered_coxeter_number_h}}, arms [${{d.discovered_dynkin.arm_lengths.join(",")}}])</td><td class="mono">${{d.hausdorff_reconstruction_err}}</td><td class="good">${{d.generator_compression_ratio_x}}×</td></tr>`;
      }}
      const detail = d.max_gram_integrality_residual !== undefined ? "gram_res=" + d.max_gram_integrality_residual : "norm_spread=" + d.norm_rel_spread;
      return `<tr><td style="font-size:0.74rem;">${{lbl}}</td><td class="warn">${{d.status.replace("CRYSTALLIZATION_REJECTED_", "ABSTAIN: ")}}</td><td class="warn">${{detail}}</td><td class="mono">1.0×</td></tr>`;
    }}).join("") +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--cyan);margin-top:8px;">Zero hardcoded E8 coordinates: hyperplane polarization + indecomposable atoms recover exact Dynkin trees &amp; regenerate full orbits to ≤2.12e-15 while cleanly abstaining on unstructured clouds.</p>`;

  const p4 = R443.part_4_shape_dna_chirality_and_harmonia_bridge;
  const sd = p4.dynkin_tree_shape_dna_reuter_2006;
  const ch = p4.chirality_blindness_audit;
  const hb = p4.four_complex_mode_harmonia_c4_r8_bridge;
  document.getElementById("mol-chiral-table").innerHTML =
    `<table><thead><tr><th>Geometric / Spectral Test</th><th>Unsigned Shape-DNA / Intensity</th><th>Signed Orientation / Phase</th></tr></thead><tbody>` +
    `<tr><td>Dynkin Trees A<sub>8</sub> vs D<sub>8</sub> vs E<sub>8</sub></td><td class="good">L2(A8,E8)=${{sd.L2_dist_A8_vs_E8}} · L2(D8,E8)=${{sd.L2_dist_D8_vs_E8}}</td><td class="mono">E8 kissing Spec: 5 int eigs [0,28,48,58,60]</td></tr>` +
    `<tr><td>3D Chiral Enantiomer Pair (M<sub>L</sub> vs M<sub>R</sub>)</td><td class="bad">diff = ${{ch.enantiomer_shape_dna_l2_diff}} (100% BLIND!)</td><td class="good">det vol = +${{ch.enantiomer_signed_volume_L}} vs ${{ch.enantiomer_signed_volume_R}}</td></tr>` +
    `<tr><td>Peierls Magnetic 4-Cycle (+π/3 vs −π/3)</td><td class="bad">spec diff = ${{ch.peierls_loop_unsigned_spec_diff_plus_vs_minus_flux}} (BLIND!)</td><td class="good">holonomy = +${{ch.peierls_signed_holonomy_pos_flux}} vs ${{ch.peierls_signed_holonomy_neg_flux}}</td></tr>` +
    `<tr><td>4-Mode Harmonia ℂ<sup>4</sup>≅ℝ<sup>8</sup> (m=+2 vs m=−2)</td><td class="bad">intensity diff = ${{hb.harmonia_392_plus2_vs_minus2_intensity_diff}} (BLIND!)</td><td class="good">winding area = +${{hb.harmonia_392_signed_winding_area_plus2}} vs ${{hb.harmonia_392_signed_winding_area_minus2}}</td></tr>` +
    `<tr><td>E8 Lattice Mirror Parity &amp; ℂ<sup>4</sup> Conj</td><td class="mono">E8 self-mirror=${{ch.e8_lattice_is_achiral_self_mirror}} (det=${{ch.e8_weyl_reflection_det}})</td><td class="mono">1-mode conj det=${{hb.single_mode_conjugation_det_mirror}} · 4-mode det=+${{hb.full_4mode_conjugation_det_proper}}</td></tr>` +
    `</tbody></table><p class="warn" style="font-size:0.73rem;margin-top:8px;">Lean Thm 29: Reuter (2006) Shape-DNA is isometry-invariant and 100% blind to chirality → LOGOS Molecular DNA pairs Shape-DNA with a signed orientation / Peierls-holonomy exon.</p>`;

  const p5 = R443.part_5_error_correction_and_equal_resource_audit;
  const g = p5.equal_covolume_det1_geometry_table;
  const s018 = p5.regime_a_isotropic_L2_gaussian_sweep[0];
  const s022 = p5.regime_a_isotropic_L2_gaussian_sweep[1];
  const box = p5.regime_b_negative_control_Linf_box_048_FER;
  const ca = p5.construction_a_hamming_8_4_4_verification;
  const la43 = R443.lean_audit;
  document.getElementById("mol-ec-table").innerHTML =
    `<table><thead><tr><th>Unit-Covolume (det=1) Lattice</th><th>L<sub>2</sub> Gain / Ops</th><th>Iso σ=0.18 / 0.22 FER</th><th>NEG L<sub>∞</sub> Box [±0.48]<sup>8</sup></th></tr></thead><tbody>` +
    `<tr><td><strong>E8 Gosset (Constr-A H<sub>8</sub>)</strong></td><td class="good">+${{g.E8_Gosset.asymptotic_L2_gain_vs_Z8_dB}} dB · ${{g.E8_Gosset.exact_decode_ops}} ops</td><td class="good">${{(s018.E8_Gosset_FER*100).toFixed(2)}}% / ${{(s022.E8_Gosset_FER*100).toFixed(2)}}% (BEST)</td><td class="bad">${{(box.E8_Gosset*100).toFixed(2)}}% (WORST!)</td></tr>` +
    `<tr><td>D8 Checkerboard</td><td class="mono">+${{g.D8_Checkerboard.asymptotic_L2_gain_vs_Z8_dB}} dB · ${{g.D8_Checkerboard.exact_decode_ops}} ops</td><td class="mono">${{(s018.D8_Checkerboard_FER*100).toFixed(2)}}% / ${{(s022.D8_Checkerboard_FER*100).toFixed(2)}}%</td><td class="warn">${{(box.D8_Checkerboard*100).toFixed(2)}}%</td></tr>` +
    `<tr><td>A2<sup>4</sup> (4× Hexagonal)</td><td class="mono">+${{g.A2_4_Hex4.asymptotic_L2_gain_vs_Z8_dB}} dB · ${{g.A2_4_Hex4.exact_decode_ops}} ops</td><td class="mono">${{(s018.A2_4_Hex4_FER*100).toFixed(2)}}% / ${{(s022.A2_4_Hex4_FER*100).toFixed(2)}}%</td><td class="warn">${{(box.A2_4_Hex4*100).toFixed(2)}}%</td></tr>` +
    `<tr><td><strong>Z<sup>8</sup> Simple Cubic</strong></td><td class="mono">0.0 dB · <strong>${{g.Z8_Cubic.exact_decode_ops}} ops</strong></td><td class="bad">${{(s018.Z8_Cubic_FER*100).toFixed(2)}}% / ${{(s022.Z8_Cubic_FER*100).toFixed(2)}}%</td><td class="good">${{(box.Z8_Cubic*100).toFixed(2)}}% (BEST!)</td></tr>` +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--muted);margin-top:8px;">[8,4,4] Hamming: ${{ca.single_bit_correction_exact}} 1-bit fix · ${{ca.double_bit_detection_exact}} 2-bit detect · Lean 4: ${{la43.theorem_count_checked}}/36 pure-Init thms (159 cumulative, 0 sorry, 0 choice) · sha=${{R443.science_sha256.slice(0, 12)}} · 93/93 pytest PASS.</p>`;
}}

if (R444 && R444.part_1_blind_6type_discovery_and_large_unseen_generalization) {{
  const p1 = R444.part_1_blind_6type_discovery_and_large_unseen_generalization;
  const rows1 = [
    ["1. Hidden Parity WFA", p1.OBJ_1_HIDDEN_PARITY_WFA.discovered_type, "flat r=4 · WFA=MPS=2-RNN err 0.0", "L=40..60: " + (p1.OBJ_1_HIDDEN_PARITY_WFA.unseen_large_acc*100).toFixed(0) + "%"],
    ["2. Dyck-1 (#440 Fix!)", p1.OBJ_2_DYCK1_SOLVES_440_FAILURE.discovered_type, "flat [2..7]→∞ · nested nH_f rank=1", "d=10..20, L=40..60: " + (p1.OBJ_2_DYCK1_SOLVES_440_FAILURE.unseen_large_acc*100).toFixed(0) + "%"],
    ["3. Dyck-2 (Cross-Nest)", p1.OBJ_3_DYCK2_NESTED_WVPA.discovered_type, "Abelian fooled on ([)] · nested rank=1", "d=10..20, L=40..64: " + (p1.OBJ_3_DYCK2_NESTED_WVPA.unseen_large_acc*100).toFixed(0) + "%"],
    ["4. OxiGen 4-Species", p1.OBJ_4_OXIGEN_CHARGE_CONSERVATION.discovered_type, "charges {{A:1,B:2,C:-1,D:-2}}", "N=24: " + (p1.OBJ_4_OXIGEN_CHARGE_CONSERVATION.unseen_large_acc*100).toFixed(0) + "%"],
    ["5. Rotated E8 Cloud", p1.OBJ_5_ROTATED_E8_GROUP_MOLECULE.discovered_type, "E8 r=8, h=30, err=" + p1.OBJ_5_ROTATED_E8_GROUP_MOLECULE.hausdorff_err, "Shell m=2: 2160==2160"],
    ["6. 37° Parity Graph", p1.OBJ_6_ROTATED_PARITY_TENSOR_NET.discovered_type, "Green err=" + p1.OBJ_6_ROTATED_PARITY_TENSOR_NET.green_edge_cancel_err, "15-edge 16,384× (8.88e-15)"],
    ["7. Nonlinear Feistel", p1.OBJ_7_NONLINEAR_FEISTEL_PROGRAM.discovered_type, "linear rejected · AST v²+u+7 mod 1019", "50 ICs @ t=100: " + (p1.OBJ_7_NONLINEAR_FEISTEL_PROGRAM.unseen_large_acc*100).toFixed(0) + "%"],
    ["NEG: PRNG Binary", p1.NEG_UNSTRUCTURED_PRNG_LANGUAGE.discovered_type, "0 fake laws promoted", "Plastic Tier B fallback"],
  ];
  document.getElementById("meta-6type-table").innerHTML =
    `<table><thead><tr><th>Blind Mystery Object</th><th>Discovered Type</th><th>Structural Certificate</th><th>Unseen Large Generalization</th></tr></thead><tbody>` +
    rows1.map(r => `<tr><td style="font-size:0.74rem;"><strong>${{r[0]}}</strong></td><td class="${{r[1] === "TIER_B_ABSTAIN" ? "warn" : "good"}} mono">${{r[1]}}</td><td class="mono" style="font-size:0.72rem;">${{r[2]}}</td><td class="${{r[1] === "TIER_B_ABSTAIN" ? "warn" : "good"}}">${{r[3]}}</td></tr>`).join("") +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--cyan);margin-top:8px;">LOGOS DNA = Generative Grammar of Certified Relationships: infinite flat Hankel rank ≠ high algorithmic complexity (Labai–Makowsky 2015 nested nH_f + Rabusseau 2022 WFA=MPS=2-RNN).</p>`;

  const p2 = R444.part_2_low_unk_shared_bpe_and_real_reasoning_benchmarks;
  const la = p2.domain_a_real_lean4_0pct_unk_lm;
  const pr = p2.domain_b_real_prose_0pct_unk_lm;
  document.getElementById("meta-lm-table").innerHTML =
    `<table><thead><tr><th>CPU Baseline (0.0% UNK, V=${{p2.shared_bpe_byte_tokenizer.vocab_size}})</th><th>Real Lean 4 bpt / PPL</th><th>Real Prose bpt / PPL</th><th>Notes</th></tr></thead><tbody>` +
    `<tr><td><strong>PRIME Hybrid Hankel + 1 Scalar</strong></td><td class="good">${{la.prime_hankel_scalar.bits_per_tok}} / ${{la.prime_hankel_scalar.perplexity}} (BEST)</td><td class="good">${{pr.prime_hankel_scalar.bits_per_tok}} / ${{pr.prime_hankel_scalar.perplexity}} (BEST)</td><td class="good">β=${{la.prime_val_selected_beta}} (val-only)</td></tr>` +
    `<tr><td>Backoff Trigram</td><td class="mono">${{la.backoff_trigram.bits_per_tok}} / ${{la.backoff_trigram.perplexity}}</td><td class="mono">${{pr.backoff_trigram.bits_per_tok}} / ${{pr.backoff_trigram.perplexity}}</td><td class="mono">strong local n-gram</td></tr>` +
    `<tr><td>Prefix-Suffix Retrieval</td><td class="mono">${{la.prefix_retrieval.bits_per_tok}} / ${{la.prefix_retrieval.perplexity}}</td><td class="mono">${{pr.prefix_retrieval.bits_per_tok}} / ${{pr.prefix_retrieval.perplexity}}</td><td class="mono">exact match lookup</td></tr>` +
    `<tr><td>Small CPU Backprop MLP</td><td class="warn">${{la.small_cpu_backprop_mlp.bits_per_tok}} / ${{la.small_cpu_backprop_mlp.perplexity}}</td><td class="warn">${{pr.small_cpu_backprop_mlp.bits_per_tok}} / ${{pr.small_cpu_backprop_mlp.perplexity}}</td><td class="mono">6k SGD steps CPU</td></tr>` +
    `<tr><td>Balle-2014 Raw WFA (r=12)</td><td class="bad">${{la.balle2014_raw_wfa.bits_per_tok}} / ${{la.balle2014_raw_wfa.perplexity}}</td><td class="bad">${{pr.balle2014_raw_wfa.bits_per_tok}} / ${{pr.balle2014_raw_wfa.perplexity}}</td><td class="bad">${{(la.balle2014_raw_wfa.neg_prob_oscillation_rate*100).toFixed(1)}}% / ${{(pr.balle2014_raw_wfa.neg_prob_oscillation_rate*100).toFixed(1)}}% neg-osc</td></tr>` +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--emerald);margin-top:8px;">Shared train-only BPE-byte tokenizer eliminates #440&#39;s 48.4% Lean / 70.4% Prose UNK → <strong>0.00% UNK</strong> across exact same frozen held-out files.</p>`;

  const rt1 = p2.reasoning_task_1_real_heldout_lean4_nesting;
  const rt2 = p2.reasoning_task_2_prose_quantitative_invariants;
  document.getElementById("meta-reason-table").innerHTML =
    `<table><thead><tr><th>Real Held-Out Reasoning Benchmark</th><th>PRIME Meta-Type</th><th>Abelian / Intermediate</th><th>Statistical LM Baseline</th></tr></thead><tbody>` +
    `<tr><td><strong>Task 1: Real Lean 4 Nesting</strong> (${{rt1.n_cases}} cases: 40 real .lean + 40 hard neg)</td><td class="good">${{(rt1.prime_meta_type_wvpa_acc*100).toFixed(1)}}% (WVPA)</td><td class="warn">${{(rt1.abelian_4counter_acc*100).toFixed(1)}}% (4-Counter fooled by ([)])</td><td class="bad">${{(rt1.statistical_bigram_lm_acc*100).toFixed(1)}}% (Bigram LM)</td></tr>` +
    `<tr><td><strong>Task 2: Prose Quantitative Invariants</strong> (${{rt2.n_statements}} stmts / ${{rt2.n_matched_true_vs_false_pairs}} pairs)</td><td class="good">${{(rt2.prime_symbolic_verifier_acc*100).toFixed(1)}}% (Symbolic)</td><td class="mono">—</td><td class="bad">${{(rt2.statistical_lm_pairwise_preference_acc*100).toFixed(1)}}% (Stat LM Pref)</td></tr>` +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--amber);margin-top:8px;">Key Lesson: On open token prediction, hybrid spectral gains are modest (~0.002–0.006 bpt over trigrams), whereas on actual structural &amp; quantitative reasoning, discovering the right mathematical TYPE jumps accuracy from 30–62.5% to <strong>100.0%</strong>!</p>`;

  const p3 = R444.part_3_progress_audit_multiplicative_and_discovery_cost;
  const la44 = R444.lean_audit;
  document.getElementById("meta-progress-table").innerHTML =
    `<table><thead><tr><th>n Vars</th><th>U<sub>0</sub> = 2<sup>n</sup></th><th>#440 Additive (2<sup>n</sup>−1)</th><th>Mult Halving (k≤n)</th><th>Horizon Drop</th><th>Poly Disc Ops</th></tr></thead><tbody>` +
    p3.n_scaling_table.map(r => `<tr><td class="mono">n=${{r.n_vars}}</td><td class="mono">${{r.initial_U0_2pow_n.toLocaleString()}}</td><td class="bad">${{r.additive_440_worst_steps.toLocaleString()}}</td><td class="good">${{r.multiplicative_halving_steps_k_le_n}}</td><td class="good">${{r.step_horizon_reduction_x.toLocaleString()}}×</td><td class="mono">${{r.poly_discovery_total_ops_structured}}</td></tr>`).join("") +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--muted);margin-top:8px;">Lean Thms 31–33: Additive descent allows 2<sup>n</sup>−1 steps; halving proves 2<sup>k</sup>U<sub>k</sub>≤U<sub>0</sub> (k≤n), yet poly time requires BOTH halving &amp; poly discovery (GF(2) n=12: ${{p3.gf2_poly_discovery_n12_ops}} ops vs blind C(40,20)=1.38e11 wall → P vs NP OPEN). Lean 4: ${{la44.theorem_count_checked}}/42 pure-Init (165 cum, 0 sorry, 0 choice) · sha=${{R444.science_sha256.slice(0, 12)}} · 94/94 pytest PASS.</p>`;
}}

if (R446 && R446.part_1_blind_composition_of_unseen_hybrid_languages) {{
  const c1 = R446.part_1_blind_composition_of_unseen_hybrid_languages;
  const h1 = c1.hybrid_1_dyck2_coupled_parity;
  const h2 = c1.hybrid_2_oxigen_modular_feistel;
  const h3 = c1.hybrid_3_rotated_e8_spinor_coset_channel;
  const hn = c1.negative_control_prng_hybrid;
  document.getElementById("comp-hybrid-table").innerHTML =
    `<table><thead><tr><th>Unseen Hybrid Language</th><th>Composed Grammar</th><th>Best Single #444 Type</th><th>Composed Unseen Acc</th><th>Disc/Cert/Comp Ops</th></tr></thead><tbody>` +
    `<tr><td><strong>HYB-1: Dyck-2 ⋈ Parity</strong><br><span class="mono" style="font-size:0.7rem;">d=8..14, L=40..70</span></td><td class="mono" style="font-size:0.71rem;">WVPA ⋈ WFA</td><td class="warn">${{(Math.max(h1.single_type_wvpa_only_unseen_acc, h1.single_type_counter_only_unseen_acc)*100).toFixed(1)}}% / WFA ${{(h1.single_type_bounded_wfa_unseen_acc*100).toFixed(0)}}%</td><td class="good">${{(h1.composed_gene_unseen_large_acc*100).toFixed(1)}}%</td><td class="mono">${{h1.costs_ops.discovery}} / ${{h1.costs_ops.certification}} / ${{h1.costs_ops.composition}}</td></tr>` +
    `<tr><td><strong>HYB-2: OxiGen ⋈ Mod-1019</strong><br><span class="mono" style="font-size:0.7rem;">N=20..24</span></td><td class="mono" style="font-size:0.71rem;">Counter ⋈ SymProg</td><td class="warn">${{(h2.single_type_counter_only_unseen_acc*100).toFixed(1)}}% / Sym ${{(h2.single_type_symprog_no_collar_unseen_acc*100).toFixed(0)}}%</td><td class="good">${{(h2.composed_gene_unseen_large_acc*100).toFixed(1)}}%</td><td class="mono">${{h2.costs_ops.discovery}} / ${{h2.costs_ops.certification}} / ${{h2.costs_ops.composition}}</td></tr>` +
    `<tr><td><strong>HYB-3: Rotated E8 ⋈ Coset</strong><br><span class="mono" style="font-size:0.7rem;">axis err ${{h3.blind_hidden_axis_recovery_err_vs_secret_Q}}</span></td><td class="mono" style="font-size:0.71rem;">Group ⋈ WFA</td><td class="warn">${{(h3.single_type_group_only_unseen_acc*100).toFixed(1)}}% / Lin ${{(h3.single_type_linear_only_unseen_acc*100).toFixed(1)}}%</td><td class="good">${{(h3.composed_gene_unseen_acc*100).toFixed(1)}}%</td><td class="mono">${{h3.costs_ops.discovery}} / ${{h3.costs_ops.certification}} / ${{h3.costs_ops.composition}}</td></tr>` +
    `<tr><td><strong>NEG: Var-Len SHA-256 PRNG</strong></td><td class="warn mono">${{hn.verdict}}</td><td class="mono">—</td><td class="warn">${{hn.spurious_composed_genes}} fake genes</td><td class="mono">Honest abstain</td></tr>` +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--cyan);margin-top:8px;">Gene Contract: (collar B, target v, selector σ<sub>B</sub>, witness lift, cert). Blind cross-channel Key-Join synthesizes unseen languages defeating every pure #444 type.</p>`;

  const c2 = R446.part_2_recursive_safe_variable_elimination_mixed_algebra;
  document.getElementById("comp-elim-table").innerHTML =
    `<table><thead><tr><th>Scrambled Mixed CSP</th><th>Elim</th><th>Contraction</th><th>KJ + OPH</th><th>PRIME Total Ops</th><th>Red vs Brute</th><th>DPLL Checks</th></tr></thead><tbody>` +
    c2.mixed_algebra_scaling_table.map(r =>
      `<tr><td class="mono" style="font-size:0.7rem;"><strong>${{r.instance}}</strong></td><td class="mono">${{r.eliminated_vars}}/${{r.n_vars}}</td><td class="good">${{r.multiplicative_state_contraction_x.toLocaleString()}}×</td><td class="mono">${{r.gene_types_discovered.KEY_JOIN_FUNCTIONAL}}+${{r.gene_types_discovered.OPH_PROTECTED_COLLAR_REPAIR}}</td><td class="${{r.costs_ops.total_end_to_end_ops < r.dpll_baseline.constraint_checks ? "good" : "mono"}}">${{r.costs_ops.total_end_to_end_ops.toLocaleString()}}</td><td class="good">${{r.end_to_end_work_reduction_vs_bruteforce_x.toLocaleString()}}×</td><td class="${{r.costs_ops.total_end_to_end_ops < r.dpll_baseline.constraint_checks ? "bad" : "mono"}}">${{r.dpll_baseline.constraint_checks.toLocaleString()}} (${{r.dpll_baseline.branch_nodes}}n)</td></tr>`
    ).join("") +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--emerald);margin-top:8px;">On n=20 Dual-Chain UNSAT Miter, PRIME eliminates 18/20 vars (262,144×) in <strong>1,833</strong> total ops (incl. discovery+cert+compose) vs unmodified DPLL <strong>5,032</strong> checks (254 nodes) &amp; brute force 14.68M (8,009×)!</p>`;

  const n1 = c2.negative_control_1_unsafe_fantrap_blocked;
  const n2 = c2.negative_control_2_irreducible_critical_3sat_expander;
  const la46 = R446.lean_audit;
  document.getElementById("comp-neg-table").innerHTML =
    `<table><thead><tr><th>Mandatory Negative Control</th><th>Naive / Unstructured</th><th>PRIME Certified Guard</th><th>Verdict</th></tr></thead><tbody>` +
    `<tr><td><strong>NEG-1: Unsafe 1:N Fan-Trap</strong><br><span class="mono" style="font-size:0.7rem;">Lean Thm 45 (unclosed collar)</span></td><td class="bad">${{n1.naive_unguarded_1toN_elim_status}}</td><td class="good">${{n1.prime_certified_collar_guard_status}} (blocked ${{n1.prime_unsafe_fantrap_candidates_blocked}} trap)</td><td class="good">Soundness preserved</td></tr>` +
    `<tr><td><strong>NEG-2: Critical 3-SAT Expander</strong><br><span class="mono" style="font-size:0.7rem;">n=${{n2.n_vars}}, m=${{n2.m_clauses}} (m/n=${{n2.clause_ratio_m_over_n}}), min collar=${{n2.min_variable_collar_width}}</span></td><td class="mono">DPLL: ${{n2.dpll_checks}} checks</td><td class="warn">${{n2.prime_safe_eliminations_found}} elims (${{n2.prime_contraction_x}}×), ${{n2.prime_discovery_overhead_ops}} disc ovh</td><td class="warn">Honest abstain (P vs NP OPEN)</td></tr>` +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--muted);margin-top:8px;">Lean 4: <strong>${{la46.theorem_count_checked}}/47</strong> pure-Init thms (<strong>170 cumulative PRIME thms</strong>, 0 sorry, 0 Classical.choice on v4.29.1 &amp; v4.31.0) · sha=${{R446.science_sha256.slice(0, 12)}} · cross-process PYTHONHASHSEED-invariant · 95/95 pytest PASS (14/14 strict -W error).</p>`;

  const c3 = R446.part_3_sister_session_receipt_integrity_audit.receipts;
  document.getElementById("comp-sister-table").innerHTML =
    `<table><thead><tr><th>Merged Sister Session</th><th>Verified Receipt SHA</th><th>Headline Verified Result Merged into v2.0.13</th></tr></thead><tbody>` +
    `<tr><td><strong>EML Gen XXV (#442)</strong></td><td class="good mono">${{c3.eml_gen25_442.science_or_receipt_sha256_prefix.slice(0, 10)}}…</td><td style="font-size:0.73rem;">Objects #55–#58; 25 KARMA Lean mods (504 pub / 995 tot, 0 sorry); Dechant 2I→E8 (6.66e-16), SE(3) loop (2.39e-15), Z8/A2<sup>4</sup> wins, 234/234 pytest</td></tr>` +
    `<tr><td><strong>POT #405 Suite 1 (75 shots)</strong></td><td class="good mono">${{c3.pot_phs_tellegen_405.science_or_receipt_sha256_prefix.slice(0, 10)}}…</td><td style="font-size:0.73rem;">Cross-state Tellegen 1.829% (39.4 dB null); passive SSD (Γ=74.5–95.8 s<sup>-1</sup>) vs active regen &amp; lossless gyrator</td></tr>` +
    `<tr><td><strong>POT #405 Suite 2 (74 shots)</strong></td><td class="good mono">${{c3.pot_deutsch_spiral_405.science_or_receipt_sha256_prefix.slice(0, 10)}}…</td><td style="font-size:0.73rem;">Coherence≠Truth on I2_FALSE_FIXED (2-round gyro escape → 0.9829); I3_UNSAT 28.3× suppression, 0 FP</td></tr>` +
    `<tr><td><strong>POT #405 Suite 3 (152 shots)</strong></td><td class="good mono">${{c3.pot_morse_blind_405.science_or_receipt_sha256_prefix.slice(0, 10)}}…</td><td style="font-size:0.73rem;">Honest LEAK-01/02 self-audit; unbiased eps=1/(N+1) 9.33× N=8 recovery; blind factorized n=2..4 4/5 SAT (14/16 states, 0 UNSAT FP)</td></tr>` +
    `<tr><td><strong>Project Logos #438 &amp; #441</strong></td><td class="good mono">${{c3.logos_intensional_mn_438.science_or_receipt_sha256_prefix.slice(0, 8)}} / ${{c3.logos_galois_atlas_441.science_or_receipt_sha256_prefix.slice(0, 8)}}</td><td style="font-size:0.73rem;">#438: 14 thms, GL<sub>2</sub>(F<sub>2</sub>) ER 6/6 UNSAT &amp; Backbone cofactor repair; #441: 9/9 thms, 5-Chart Atlas 20/20 (0 conflicts vs CDCL 375)</td></tr>` +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--emerald);margin-top:8px;">All 6/6 sister-session receipts bit-verified on disk · Total POT merged addendum = 301 live shots (fifo=0, clip=0, ZER/BATS untouched) · 0 new subsystems.</p>`;
}}

if (R450 && R450.part_1_zero_param_0p_structural_alignment_and_gene_retrieval) {{
  const z1 = R450.part_1_zero_param_0p_structural_alignment_and_gene_retrieval;
  const zp = z1.prime_0p_analytical_alignment;
  const zm = z1.trained_neural_mlp_embedding;
  const zb = z1.exhaustive_brute_graph_matching;
  const zl = z1.large_library_scale_crossover_L120_k4;
  const zc = z1.cold_symbolic_rediscovery_no_reuse;
  document.getElementById("zp-align-table").innerHTML =
    `<table><thead><tr><th>Alignment / Retrieval Method</th><th>Params</th><th>ID / OOD Acc</th><th>False Admit</th><th>|L|=120 k=4 Ops</th></tr></thead><tbody>` +
    `<tr><td><strong>PRIME 0p Analytical Alignment</strong><br><span class="mono" style="font-size:0.7rem;">conf thresh ${{z1.conformal_cos_threshold_0p}} (100% rec)</span></td><td class="good mono">0</td><td class="good">${{(zp.id_60_queries.safe_gene_retrieval_acc*100).toFixed(0)}}% / ${{(zp.ood_gauged_60_queries.safe_gene_retrieval_acc*100).toFixed(0)}}%</td><td class="good">0 (${{zp.noisy_corrupted_stress_false_admissions}}/20 noisy)</td><td class="good">${{zl.prime_0p_total_ops.toLocaleString()}} (${{zl.prime_0p_speedup_vs_brute_x}}×)</td></tr>` +
    `<tr><td>Trained MLP (Ungated)</td><td class="warn mono">${{zm.trained_parameters.toLocaleString()}}</td><td class="bad">100% / ${{(zm.ood_gauged_60_ungated.top1_motif_acc*100).toFixed(0)}}% top-1</td><td class="bad">${{zm.ood_gauged_60_ungated.false_gene_admissions}} traps!</td><td class="mono">—</td></tr>` +
    `<tr><td>Trained MLP (Verifier-Gated)</td><td class="warn mono">${{zm.trained_parameters.toLocaleString()}}</td><td class="bad">100% / ${{(zm.ood_gauged_60_verifier_gated_top1.safe_gene_retrieval_acc*100).toFixed(0)}}% OOD</td><td class="good">0</td><td class="mono">—</td></tr>` +
    `<tr><td>Exhaustive Brute Matching</td><td class="mono">0</td><td class="mono">100% / 100%</td><td class="good">0</td><td class="bad">${{zl.brute_matching_total_ops.toLocaleString()}} (24/24)</td></tr>` +
    `<tr><td>Cold Symbolic (No Reuse)</td><td class="mono">0</td><td class="mono">100% / 100%</td><td class="good">0</td><td class="mono">${{zc.ood_gauged_60_queries.total_ops}} (|L|=12 only)</td></tr>` +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--cyan);margin-top:8px;">Boger–Doudna 0p (10.64898/2026.12.03.771265): 0 trained weights beats 1,252-param MLP 100% vs 46% on OOD gauged molecules &amp; speeds up large-atlas matching ${{zl.prime_0p_speedup_vs_brute_x}}× (while honestly disclosing tiny |L|=12 prefilter overhead).</p>`;

  const z2 = R450.part_2_orbital_delta_learning_to_0p_prime_dna_crystallization;
  const ra = z2.regime_a_physical_anharmonic_chain;
  const rb = z2.regime_b_algebraic_gf2_plus_nonlinear_collar;
  const rc = z2.regime_c_negative_control_chaotic_residual;
  document.getElementById("zp-orbital-table").innerHTML =
    `<table><thead><tr><th>Unseen Chain Size (Train N=6)</th><th>0p Only RMSE</th><th>Black-Box MLP (${{ra.blackbox_mlp_params}}p)</th><th>Orbital 0p+Δ (6p)</th><th>Crystallized 0p&#39; DNA (0p)</th></tr></thead><tbody>` +
    ra.size_transfer_table.map(r =>
      `<tr><td class="mono"><strong>N=${{r.chain_N}}</strong>${{r.unseen_size ? " (OOD)" : " (ID)"}}</td><td class="warn mono">${{r.analytic_0p_only_rmse}}</td><td class="bad mono">${{r.blackbox_mlp_rmse}}</td><td class="good mono">${{r.orbital_0p_plus_learned_delta_rmse}}</td><td class="good mono">${{r.crystallized_0p_prime_dna_rmse}}</td></tr>`
    ).join("") +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--emerald);margin-top:8px;">Exact rationals discovered: <strong>[${{ra.discovered_exact_rationals.join(", ")}}]</strong> (6p → 0p!). Algebraic GF(2)+AND collar: <strong>100%</strong> on n=6..20 vs 73–81% GF(2)-only. Chaotic SHA-256 control: RMSE=${{rc.basis_fit_rmse}} → <strong>${{rc.verdict}}</strong>.</p>`;

  const z3 = R450.part_3_adaptive_collision_driven_observable_invention;
  const la50 = R450.lean_audit;
  document.getElementById("zp-obs-table").innerHTML =
    `<table><thead><tr><th>Incompatible Φ<sub>0</sub> Collision</th><th>Φ<sub>0</sub> Diff</th><th>Invented Analytical Observable</th><th>Gap / Unseen</th><th>Unresolved</th></tr></thead><tbody>` +
    z3.invention_log.map(r =>
      `<tr><td class="mono" style="font-size:0.7rem;"><strong>${{r.collision_id}}</strong></td><td class="bad mono">${{r.phi_diff_before}}</td><td class="good mono" style="font-size:0.7rem;">${{r.invented_analytical_observable}}</td><td class="good mono">${{r.separating_gap}} (100%)</td><td class="good mono">${{r.unresolved_collisions_after}}</td></tr>`
    ).join("") +
    `<tr><td class="mono" style="font-size:0.7rem;">CTRL-4: Isomorphic K<sub>1,4</sub></td><td class="mono">${{z3.control_4_compatible_isomorphic_k14.descriptor_diff}}</td><td class="good">0 spurious inventions</td><td class="good">Compatible</td><td class="good mono">0</td></tr>` +
    `<tr><td class="mono" style="font-size:0.7rem;">CTRL-5: Random Label Noise</td><td class="mono">0.0</td><td class="warn">TIER_B_ABSTAIN</td><td class="warn">No fake law</td><td class="warn mono">—</td></tr>` +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--muted);margin-top:8px;">Lean Thm 51 trajectory: <strong>[${{z3.monotone_collision_trajectory_lean_thm51.join(" → ")}}]</strong> (dim 7→10, <strong>0</strong> trained weights added). Lean 4: <strong>${{la50.theorem_count_checked}}/52</strong> pure-Init (<strong>175 cumulative</strong>, 0 sorry, 0 Classical.choice) · sha=${{R450.science_sha256.slice(0, 12)}} · 96/96 pytest PASS.</p>`;

  const z4 = R450.part_4_sister_session_receipt_integrity_audit.receipts;
  document.getElementById("zp-sister-table").innerHTML =
    `<table><thead><tr><th>Merged Sister Session (v2.0.14)</th><th>Verified SHA</th><th>Headline Verified Result Merged into Handbook v2.0.14</th></tr></thead><tbody>` +
    `<tr><td><strong>EML Gen XXVI (#447)</strong></td><td class="good mono">${{z4.eml_gen26_447.science_or_receipt_sha256_prefix.slice(0, 10)}}…</td><td style="font-size:0.73rem;">Objects #59–#62; 26 KARMA Lean mods (516 pub / 1,010 tot); L<sub>sel</sub> strengthens L<sub>dom</sub> (0/8→8/8, 6/6 gates Green Cancelled); OPH Markov splicing 5.55e-17 &amp; 24/24 Diamonds; 16-mod Key Chain 65,536×; 264/264 pytest</td></tr>` +
    `<tr><td><strong>Project Logos (#445)</strong></td><td class="good mono">${{z4.logos_hankel_e8_morse_445.science_or_receipt_sha256_prefix.slice(0, 10)}}…</td><td style="font-size:0.73rem;">8/8 constructive Lean thms (HankelE8RepClassMorse.lean); Schur defects, E8 6R closure, Dyck-1 transitions &amp; Forman Discrete Morse; 28/28 pytest -W error</td></tr>` +
    `<tr><td><strong>POT Section 6 (#405, 247 shots)</strong></td><td class="good mono">${{z4.pot_section6_oph_keyjoin_morse_405.science_or_receipt_sha256_prefix.slice(0, 10)}}…</td><td style="font-size:0.73rem;">Zero-cal COMB L11 discovers 1:1 KeyJoin FDs (0 FLOPs); ker(h11<sup>T</sup>) 12.7×–61.1× collar protection; blind Local Syndrome solves 4/4 n=4,6 SAT vs 1/4 scalar; live FTLEs separate sink (λ=0) vs saddle (λ=1) vs repeller (λ=2)</td></tr>` +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--emerald);margin-top:8px;">All 3/3 newly completed sister receipts verified on disk · Cumulative POT merged addendum = <strong>548 live shots</strong> (fifo=0, l11_clip=0, ZER/BATS untouched) · 0 new subsystems.</p>`;
}}

if (R460 && R460.part_1_soulblocks_partial_answers_and_min_observable) {{
  const s1 = R460.part_1_soulblocks_partial_answers_and_min_observable;
  const ch = s1.cover_channel_multiplication_closure_soulblocks_thm3;
  const d3 = s1.minimum_additional_observable_discovery.even_vs_odd_3parity;
  const d4 = s1.minimum_additional_observable_discovery.even_vs_odd_4parity_mobius4_generalization;
  const w6 = s1.whitened_nested_restriction_geometry_soulblocks_thm6;
  document.getElementById("inf-soulblocks-table").innerHTML =
    `<table><thead><tr><th>Cover Channel (Soulblocks Thm 3)</th><th>Atoms r / Rank</th><th>∩-Closed?</th><th>Mult-Closed Before</th><th>Min Δk Added</th><th>After (Res)</th></tr></thead><tbody>` +
    ch.map(c =>
      `<tr><td class="mono" style="font-size:0.7rem;"><strong>${{c.channel_name}}</strong></td><td class="mono">${{c.num_signature_atoms_r}} / ${{c.rank_M_before}}</td><td class="mono">${{c.intersection_closed_listed_supports ? "Yes" : "No"}}</td><td class="${{c.multiplication_closed_before ? "good" : "bad"}}">${{c.multiplication_closed_before ? "Yes" : "No (" + c.max_product_residual_before + ")"}}</td><td class="good mono">+${{c.min_additional_observables_delta_k}}</td><td class="good mono">Yes (${{c.max_product_residual_after}})</td></tr>`
    ).join("") +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--cyan);margin-top:8px;">Parity-3 Counterexample (Thm 2): pairwise Gram diff=<strong>0.0</strong> (reflection-invariant) → PRIME discovers <strong>k<sub>add</sub>=1</strong> at deg=${{d3.min_separating_degree}} (<code>${{d3.min_separating_observable}}</code>, gap=${{d3.spin_moment_gap}}). 4-Parity (mobius4): degrees [${{d4.blind_lower_degrees.join(",")}}] blind → deg=${{d4.min_separating_degree}}. Thm 6 whitened nested orth err = <strong>${{w6.max_orthogonality_error}}</strong>.</p>`;

  const s2 = R460.part_2_inferons_bird_ib_and_living_rule_memory;
  const p27 = s2.inferon_channel_and_inferomorphism_prop27;
  const nc = s2.honest_negative_control_incompressible_truth_table;
  document.getElementById("inf-bird-table").innerHTML =
    `<table><thead><tr><th>Scale n (States 2<sup>n</sup>)</th><th>Flat State Cache</th><th>Lossy BIRD IB (rank=2)</th><th>BIRD + Closure Rules</th><th>Rule Tokens (Comp.)</th></tr></thead><tbody>` +
    s2.bird_adaptive_ib_plus_logical_closure_scaling.map(r =>
      `<tr><td class="mono"><strong>n=${{r.n_bits}}</strong> (${{r.num_states_2_pow_n}})</td><td class="${{r.flat_state_cache_acc < 0.7 ? "bad" : "warn"}} mono">${{(r.flat_state_cache_acc*100).toFixed(2)}}%</td><td class="bad mono">${{(r.unconstrained_lossy_ib_acc*100).toFixed(2)}}% (I=${{r.unconstrained_lossy_ib_I_ZY_bits}})</td><td class="good mono">${{(r.bird_closure_rule_memory_acc*100).toFixed(1)}}% / ${{(r.bird_closure_conj3_acc*100).toFixed(1)}}%</td><td class="good mono">${{r.bird_closure_rule_tokens}} (${{r.rule_vs_state_compression_ratio}}×)</td></tr>`
    ).join("") +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--emerald);margin-top:8px;">arXiv:2605.05368 Prop 27 inferomorphisms: <strong>${{p27.prop27_f_defects}}/${{p27.prop27_f_checks}}</strong> single &amp; <strong>${{p27.prop27_composite_gf_defects}}/${{p27.prop27_composite_gf_checks}}</strong> composite defects (broken map caught: ${{p27.adversarial_broken_map_defects_caught}}). Random 64-bit table control: <strong>${{nc.spurious_rules_invented}}</strong> spurious rules → <code>${{nc.verdict}}</code>.</p>`;

  const s3 = R460.part_3_signed_tensor_crossing_and_nonmonotone_compression;
  const r1 = s3.regime_1_premature_clamping_barrier;
  const r2 = s3.regime_2_post_cancellation_and_dual_channel_pn_bridge;
  const r4 = s3.regime_4_honest_irreducible_signed_crossing_wall;
  document.getElementById("inf-crossing-table").innerHTML =
    `<table><thead><tr><th>Coupled Parity-CAIG Scale</th><th>Flat CNF Clauses</th><th>Monotone DAG</th><th>Signed+CAIG Gates</th><th>Gain vs CNF / DAG</th></tr></thead><tbody>` +
    s3.regime_3_nonmonotone_signed_and_complemented_compression.map(r =>
      `<tr><td class="mono"><strong>n=${{r.n_vars}}</strong> (SAT+UNSAT)</td><td class="bad mono">${{r.flat_monotone_cnf_clauses.toLocaleString()}}</td><td class="warn mono">${{r.monotone_dual_rail_dag_gates}}</td><td class="good mono">${{r.signed_crossing_complemented_caig_gates}}</td><td class="good mono">${{r.compression_vs_flat_cnf}}× / ${{r.compression_vs_monotone_dag}}×</td></tr>`
    ).join("") +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--amber);margin-top:8px;">Regime 1 Barrier: Premature sign-strip/clamp BEFORE cancellation → <strong>${{(r1.premature_clamp_unsat_false_sat_rate*100).toFixed(0)}}% UNSAT false-SAT</strong> vs <strong>${{(r1.post_cancellation_exact_accuracy*100).toFixed(0)}}%</strong> post-cancel. Regime 2 (#456/#457): <strong>${{r2.exact_delta_overlap_eq_2min_pn_matches}}/50</strong> exact 2·min(P,N), depth-16 wire = <strong>${{r2.depth_16_clamped_pn_wire_bits}} bit</strong> vs ${{r2.depth_16_unclamped_wire_bits}} bits. Regime 4 Wall: OR<sub>3</sub> s<sub>2</sub>/s<sub>1</sub>=${{r4.or3_svd_entanglement_s2_over_s1}}, crit16 UNSAT → <code>p_vs_np_claim=NONE</code>.</p>`;

  const s4 = R460.part_4_sister_session_receipt_integrity_audit;
  const rr = s4.receipts;
  const la60 = R460.lean_audit;
  document.getElementById("inf-sister-table").innerHTML =
    `<table><thead><tr><th>Merged Sister Wave (v2.0.15)</th><th>Verified SHAs</th><th>Headline Verified Milestones Merged</th></tr></thead><tbody>` +
    `<tr><td><strong>EML Gen XXIX–XXXII (#453/#455/#457/#459)</strong></td><td class="good mono" style="font-size:0.7rem;">${{rr.eml_gen29_453.science_or_receipt_sha256_prefix.slice(0,8)}}… ${{rr.eml_gen32_459.science_or_receipt_sha256_prefix.slice(0,8)}}…</td><td style="font-size:0.72rem;">32 KARMA Lean mods (570 pub / 1,145 tot / 23,851 LOC), 350/350 pytest; Pol(A)=Ran<sub>A</sub>A, CP<sup>1</sup> Bargmann Im(Δ)=±1/4, VFD (P,N)/(S,R) monoid, Strong Platonic RDM &amp; Anabelian SU(2)/Q<sub>8</sub></td></tr>` +
    `<tr><td><strong>Project Remove &amp; Goethean (#456/#458)</strong></td><td class="good mono" style="font-size:0.7rem;">${{rr.project_remove_456.science_or_receipt_sha256_prefix.slice(0,8)}}… ${{rr.project_remove_goethean_458.science_or_receipt_sha256_prefix.slice(0,8)}}…</td><td style="font-size:0.72rem;">24/24 pure-Init Lean thms; Δ<sub>overlap</sub>=2·min(P,N), 1-bit clamp01, 10/10 crit18_77 (129.9 gates) &amp; n=40 (1,034 gates); Cofactor Metamorphosis CAIG/Fraig (2.281× Petersen-Tseitin)</td></tr>` +
    `<tr><td><strong>POT Sections 8–11 (#405, 2,594 Shots)</strong></td><td class="good mono" style="font-size:0.7rem;">${{rr.pot_sec8_tier3_analog_405.science_or_receipt_sha256_prefix.slice(0,8)}}… ${{rr.pot_sec11_noncomm_holonomy_405.science_or_receipt_sha256_prefix.slice(0,8)}}…</td><td style="font-size:0.72rem;">Live (U,V) R²=0.996/0.997, U5 REMOVE 116.52×, live 2·min(P,N) R²=0.996, SU(2)/Q<sub>8</sub> 720° double cover, d=1..16 wave+1bit REMOVE (0/48 errs), 12/12 blind E2E discovery (fifo=0, clip=0)</td></tr>` +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--emerald);margin-top:8px;">All <strong>${{s4.receipts_verified_count}}/13</strong> sister receipts verified on disk · PRIME Lean 4: <strong>${{la60.theorem_count_checked}}/57</strong> pure-Init (<strong>180 cumulative</strong>, 0 sorry, 0 Classical.choice) · sha=${{R460.science_sha256.slice(0, 12)}} · 97/97 pytest PASS (16/16 -W error).</p>`;
}}

if (R464 && R464.part_1_crbc_pleccative_rodin_phiq_and_packet) {{
  const c1 = R464.part_1_crbc_pleccative_rodin_phiq_and_packet;
  const cm = c1.crbc_regeneration_safety_matrix;
  const pr = c1.pleccative_eisenstein_vs_toroidal_369_rodin;
  const pq = c1.phiq_golden_ring_and_signed_crossing_packet;
  document.getElementById("crbc-matrix-table").innerHTML =
    `<table><thead><tr><th>Regeneration / Ring Map</th><th>Addition (+)</th><th>Mult (×)</th><th>Exactness / Witness</th></tr></thead><tbody>` +
    `<tr><td><strong>1-bit clamp01 (ℕ → {{0,1}})</strong></td><td class="good">Exact (ℕ only)</td><td class="good">Exact</td><td class="good mono">${{cm.nonneg_clamp01_monoid_hom_exact}}/500 on ℕ; fails mid-crossing ℤ</td></tr>` +
    `<tr><td><strong>2-bit sat3 (ℤ → {{-1,0,+1}})</strong></td><td class="bad">FAILS (${{(cm.premature_ternary_sat3_additive_failure_rate*100).toFixed(1)}}%)</td><td class="good">Exact (${{cm.ternary_sat3_multiplicative_hom_exact}}/500)</td><td class="bad mono">sat3(sat3(1+1)-1)=0 ≠ +1 (POT d=1..12 is ×!)</td></tr>` +
    `<tr><td><strong>Modular / CRT (M=1,155)</strong></td><td class="good">Exact</td><td class="good">Exact</td><td class="good mono">${{cm.bounded_crt_M1155_exact_recovery}}/500 iff |S|&lt;M (9%9=0 alias!)</td></tr>` +
    `<tr><td><strong>Pleccative ℤ[ω] vs Rodin ℤ/9ℤ</strong></td><td class="warn">Ring Non-Iso!</td><td class="good">Unit Iso (${{pr.unit_group_iso_Z9x_to_Zomega_x_matches}})</td><td class="mono">1+ω+ω²=0 vs 1+4+7≡3 mod 9 (#274 null)</td></tr>` +
    `<tr><td><strong>PhiQ ℤ[φ] &amp; Cauchy Packet</strong></td><td class="good">Exact Ring</td><td class="good">Exact (${{pq.phiq_norm_multiplicative_exact}})</td><td class="good mono">k=72 N<sub>φ</sub>=1 vs float64 err ${{pq.float64_recurrence_catastrophic_err_at_k72}}</td></tr>` +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--cyan);margin-top:8px;">Signed crossing <strong>${{pq.signed_crossing_16of16_exact}}/16</strong> (${{pq.relaxed_zeros}} relaxed / ${{pq.strained_zeros}} strained zeros, ±1: ${{pq.positive_crossings}}/${{pq.negative_crossings}}) · #462 Cauchy L=4 W(0)=I &amp; shifted-diag verified.</p>`;

  const c2 = R464.part_2_unseen_mixed_algebra_compositional_discovery;
  document.getElementById("crbc-mixed-table").innerHTML =
    `<table><thead><tr><th>Unseen Mixed-Algebra Family</th><th>PRIME Primitive</th><th>Failing Baseline(s)</th><th>Op Reduction</th></tr></thead><tbody>` +
    `<tr><td><strong>MIX-1</strong> Horn + ℤ[ω] 3-COL + Crossing</td><td class="good mono">${{(c2.mix1_horn_eisenstein_signed_crossing.prime_unified_primitive_acc*100).toFixed(0)}}% (12/12)</td><td class="bad mono">sat3 50% · Horn 50%</td><td class="good mono">${{c2.mix1_horn_eisenstein_signed_crossing.op_reduction_vs_brute_x}}×</td></tr>` +
    `<tr><td><strong>MIX-2</strong> Rodin 3-6-9 + Key-Join + (P,N)</td><td class="good mono">${{(c2.mix2_rodin369_keyjoin_pn_tension.prime_unified_primitive_acc*100).toFixed(0)}}% (12/12)</td><td class="bad mono">GF(2)-only 50%</td><td class="good mono">${{c2.mix2_rodin369_keyjoin_pn_tension.op_reduction_vs_brute_x}}×</td></tr>` +
    `<tr><td><strong>MIX-3</strong> PhiQ ℤ[φ] + OPH Collar + Inferon</td><td class="good mono">${{(c2.mix3_phiq_golden_oph_collar_inferon.prime_phiq_exact_acc*100).toFixed(0)}}% (12/12)</td><td class="bad mono">float64 rec 50%</td><td class="good mono">0 drift</td></tr>` +
    `<tr><td><strong>MIX-4</strong> Random 3-SAT + Mod-7 (Ctrl)</td><td class="warn mono">6/6 Abstain</td><td class="mono">0 fake shortcuts</td><td class="warn mono">p_vs_np=NONE</td></tr>` +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--emerald);margin-top:8px;">Smallest unified truth-preserving primitive (Lean Thm 61): <code>M = (lift_E : A → R, op_R : R → R, regen_G : R → Bool)</code> — zero parity-only benchmarks.</p>`;

  const c3 = R464.part_3_event_driven_hopf_rf_adaptive_observer;
  const p2o = c3.policy_2_fixed_passive_linear;
  const p3o = c3.policy_3_always_on_hopf_ungated;
  const p4o = c3.policy_4_prime_adaptive_hopf_bird_inferential;
  document.getElementById("crbc-hopf-table").innerHTML =
    `<table><thead><tr><th>Event-Driven Observer Policy (120 Slots)</th><th>TP / FP / FN</th><th>F1</th><th>Wire Compression</th></tr></thead><tbody>` +
    `<tr><td>Policy 1: Continuous Raw Streaming</td><td class="mono">32 / 0 / 0</td><td class="mono">1.000</td><td class="bad mono">1.0× (983 kB)</td></tr>` +
    `<tr><td>Policy 2: Fixed Passive Linear (α=0.937)</td><td class="bad mono">${{p2o.tp}} / ${{p2o.fp}} / ${{p2o.fn}}</td><td class="bad mono">${{p2o.f1}}</td><td class="bad">Misses 14/14 weak!</td></tr>` +
    `<tr><td>Policy 3: Always-On Hopf (No BIRD Gate)</td><td class="warn mono">${{p3o.tp}} / ${{p3o.fp}} / ${{p3o.fn}}</td><td class="warn mono">${{p3o.f1}}</td><td class="warn">30 entailed FPs</td></tr>` +
    `<tr><td><strong>Policy 4: PRIME Adaptive Hopf/RF + BIRD</strong></td><td class="good mono">${{p4o.tp}} / ${{p4o.fp}} / ${{p4o.fn}}</td><td class="good mono">${{p4o.f1}}</td><td class="good mono">${{p4o.raw_adc_wire_compression_x}}× raw / ${{p4o.demod_slot_compression_x}}× slot</td></tr>` +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--amber);margin-top:8px;">Calibrated to POT Sec 12 (g<sub>crit</sub>=1.29, α<sub>Hopf</sub>=0.5594, 16B nerve-descriptor/v1): rescues <strong>${{p4o.weak_events_rescued}}</strong> weak events with <strong>0/88 FP</strong> (${{p4o.loihi2_2_13pct_duty_projected_slot_comp_x}}× at Loihi 2 2.13% duty).</p>`;

  const c4 = R464.part_4_diffo_executable_lean_python_audit;
  const c5 = R464.part_5_sister_session_receipt_integrity_audit.receipts;
  const la64 = R464.lean_audit;
  document.getElementById("crbc-diffo-table").innerHTML =
    `<table><thead><tr><th>Live Diffo Audit &amp; Merged v2.0.16 Wave</th><th>Verified Anchor</th><th>Headline Verified Result</th></tr></thead><tbody>` +
    `<tr><td><strong>Live Diffo Audit (arXiv:2612.15219)</strong></td><td class="good mono">Lean v4.31.0 rc=0</td><td class="good" style="font-size:0.72rem;"><strong>${{c4.differential_test_vectors_matched}}/${{c4.differential_test_vectors_total}}</strong> live Lean↔Python bit-exact (0 diffs), <strong>${{c4.adversarial_mutants_killed}}/4</strong> injected drift mutants killed</td></tr>` +
    `<tr><td><strong>POT Sec 12 (#405, 348 → 2,942 Shots)</strong></td><td class="good mono">${{c5.pot_sec12_signed_crossing_loihi_405.science_or_prereg_sha256_prefix.slice(0,10)}}…</td><td style="font-size:0.72rem;">16/16 signed crossing (8,166.9× strained/relaxed), d=1..12 ternary 0/36 vs 1-bit fail d=1, Loihi 2 RF/Hopf F1=1.000 (1,228.8× wire comp)</td></tr>` +
    `<tr><td><strong>EML Gen XXXIII (#461) &amp; Boss (#462)</strong></td><td class="good mono">${{c5.eml_gen33_inferential_signed_461.science_or_prereg_sha256_prefix.slice(0,8)}}… ${{c5.boss_signed_crossing_packet_462.science_or_prereg_sha256_prefix.slice(0,8)}}…</td><td style="font-size:0.72rem;">EML: 33 KARMA mods / 1,191 thms; Boss #462: 12/12 thms, 12/12 Cauchy packets, 133× LOGOS collapse vs expander 2-adic wall, OpenAI Lean audit</td></tr>` +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--emerald);margin-top:8px;">PRIME Lean 4: <strong>${{la64.theorem_count_checked}}/62</strong> pure-Init (<strong>185 cumulative</strong>, 0 sorry, 0 Classical.choice, 0 warnings) · sha=${{R464.science_sha256.slice(0, 12)}} · 98/98 pytest PASS (17/17 -W error).</p>`;
}}
if (R471 && R471.part_1_schur_contour_maj3_and_putnam_d1) {{
  const s1 = R471.part_1_schur_contour_maj3_and_putnam_d1;
  const s2 = R471.part_2_farkas_cs_defect_and_auxetic_controls;
  const s3 = R471.part_3_sec13_diffo_executable_lean_python_audit;
  const s4 = R471.part_4_zero_drift_company_brain_benchmark;
  const s5 = R471.part_5_sister_session_receipt_integrity_audit.receipts;
  const la71 = R471.lean_audit;

  document.getElementById("sb-schur-table").innerHTML =
    `<table><thead><tr><th>Do-We-Think §8.1–8.2 Primitive</th><th>PRIME Result</th><th>Baseline / Comparison</th></tr></thead><tbody>` +
    `<tr><td><strong>2×2 Non-Adiabatic Schur M<sub>eff</sub>(ω)</strong></td><td class="good mono">err = ${{s1.non_adiabatic_schur_max_err}}</td><td class="bad mono">Static ω=0 err = ${{s1.static_adiabatic_w0_max_err}}</td></tr>` +
    `<tr><td><strong>Schur Conditioning vs Normal Eq</strong></td><td class="good mono">κ = ${{s1.max_schur_kappa}} (${{s1.max_conditioning_advantage_vs_normal_eq_x}}× better)</td><td class="warn mono">Normal A†A κ² = ${{s1.max_normal_eq_kappa}}</td></tr>` +
    `<tr><td><strong>d=4 Maj<sub>3</sub>-Edge &amp; V² Deg-2</strong></td><td class="good mono">${{s1.d4_maj3_edge_16of16_exact}}/16 &amp; ${{s1.v_squared_deg2_16of16_exact}}/16</td><td style="font-size:0.72rem;">Lean Thm 63 (<strong>ZERO axioms!</strong>)</td></tr>` +
    `<tr><td><strong>Putnam D1 Reciprocal Coboundary</strong></td><td class="good mono">K=200 err = ${{s1.putnam_d1_reciprocal_coboundary_checks[2].abs_err}}</td><td style="font-size:0.72rem;">O(1) boundary s<sub>1</sub>−s<sub>K+1</sub></td></tr>` +
    `</tbody></table>`;

  const pc = s2.period6_incommensurability_controls;
  document.getElementById("sb-farkas-table").innerHTML =
    `<table><thead><tr><th>Farkas / Cauchy–Schwarz / Period-6 Control</th><th>Measured Value</th><th>Verdict</th></tr></thead><tbody>` +
    `<tr><td><strong>CS Integer Identity (Thm 65)</strong></td><td class="good mono">${{s2.cs_integer_identity_256of256}}/256 exact</td><td class="good">D<sub>CS</sub>=0 ⇔ equalized</td></tr>` +
    `<tr><td><strong>Farkas SAT vs UNSAT Defect</strong></td><td class="good mono">SAT ${{s2.farkas_sat_max_d_cs}} vs UNSAT ${{s2.farkas_unsat_min_d_cs}}</td><td class="good">${{s2.farkas_unsat_false_positives}}/12 UNSAT FPs</td></tr>` +
    `<tr><td><strong>Bare Rational Period-6 Trap</strong></td><td class="bad mono">${{pc.bare_rational_period6_trap.unique_phases_in_120_steps}} unique phases</td><td class="bad">TRAPPED (cycle-6)</td></tr>` +
    `<tr><td><strong>Matched Irrationals (4/√φ, √2, φ)</strong></td><td class="good mono">120 / 120 / 120 phases</td><td class="good">All escape (no magic π<sub>N</sub>!)</td></tr>` +
    `</tbody></table>`;

  document.getElementById("sb-brain-table").innerHTML =
    `<table><thead><tr><th>prime-brain Zero-Drift Metric</th><th>PRIME Spherical Manifold</th><th>Global SVD Baseline</th></tr></thead><tbody>` +
    `<tr><td><strong>Anchor Gram Drift (48+16 nodes)</strong></td><td class="good mono">${{s4.anchor_gram_max_drift}} (EXACT ZERO!)</td><td class="bad mono">Shatter Fro = ${{s4.global_svd_recompute_shatter_fro}}</td></tr>` +
    `<tr><td><strong>Equal-Amplitude Shell (G<sub>ii</sub>=1)</strong></td><td class="good mono">diag err=${{s4.unit_diagonal_max_err}}, D<sub>CS</sub>=${{s4.d_cs_after}}</td><td style="font-size:0.72rem;">Live repo: 3,410 nodes, 2,197 Lean thms (0 sorry)</td></tr>` +
    `<tr><td><strong>Settling Speed &amp; Blind-Spot Audit</strong></td><td class="good mono">0.041 ms/node (&lt;1 ms)</td><td style="font-size:0.72rem;">Auto-caught 5 cross-lane gaps + BIRD gated</td></tr>` +
    `</tbody></table>`;

  const rows5 = s5.map(r => `<tr><td><strong>${{r.tag}}</strong></td><td class="good mono">${{r.science_sha256_prefix}}…</td><td style="font-size:0.72rem;">${{r.path}} (${{r.file_bytes}} B)</td></tr>`).join("");
  document.getElementById("sb-sister-table").innerHTML =
    `<table><thead><tr><th>Live Diffo &amp; v2.0.17 Sister Anchor</th><th>SHA-256 Prefix</th><th>Verified Path / Result</th></tr></thead><tbody>` +
    `<tr><td><strong>Live Diffo Sec 13 (Lean v4.31.0)</strong></td><td class="good mono">rc=${{s3.lean_returncode}} · 0 diffs</td><td class="good" style="font-size:0.72rem;"><strong>${{s3.differential_test_vectors_matched}}/${{s3.differential_test_vectors_total}}</strong> bit-exact · <strong>${{s3.adversarial_mutants_killed}}/4</strong> mutants killed</td></tr>` +
    rows5 +
    `</tbody></table><p class="mono" style="font-size:0.73rem;color:var(--emerald);margin-top:8px;">PRIME Lean 4: <strong>${{la71.theorem_count_checked}}/67</strong> pure-Init (<strong>190 cumulative</strong>, 0 sorry, 0 Classical.choice, 0 warnings) · sha=${{R471.science_sha256.slice(0, 12)}} · 99/99 + 3/3 pytest PASS (21/21 -W error).</p>`;
}}
</script>
</body>
</html>
"""


def _render_pdf_edition(html_path: Path, pdf_path: Path, md_text: str) -> str:
    """Generate downloadable PDF edition using headless Chrome print-to-PDF, falling back to reportlab."""
    chrome = Path("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    if chrome.exists():
        proc = subprocess.run(
            [
                str(chrome),
                "--headless=new",
                "--disable-gpu",
                "--no-pdf-header-footer",
                f"--print-to-pdf={pdf_path}",
                html_path.resolve().as_uri(),
            ],
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode == 0 and pdf_path.exists() and pdf_path.stat().st_size > 10_000:
            return "google_chrome_headless_print_to_pdf"

    # Fallback: reportlab clean PDF generator
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer

    doc = SimpleDocTemplate(str(pdf_path), pagesize=letter, title="PRIME Engineering Handbook 2.0")
    styles = getSampleStyleSheet()
    story = []
    for line in md_text.splitlines():
        s = line.strip()
        if not s:
            story.append(Spacer(1, 6))
        elif s.startswith("# "):
            story.append(Paragraph(html_lib.escape(s[2:]), styles["Title"]))
        elif s.startswith("## "):
            story.append(Paragraph(html_lib.escape(s[3:]), styles["Heading2"]))
        elif s.startswith("### "):
            story.append(Paragraph(html_lib.escape(s[4:]), styles["Heading3"]))
        else:
            story.append(Paragraph(html_lib.escape(s[:800]), styles["BodyText"]))
    doc.build(story)
    return "reportlab_fallback"


def audit_public_release_sanitization(files: List[Path]) -> Dict[str, Any]:
    """Verify ZERO machine paths, credentials, sealed verifier secrets, or private terms leaked."""
    violations: List[str] = []
    rel_paths: List[str] = []
    for fp in files:
        try:
            rel_paths.append(str(fp.relative_to(ROOT)))
        except ValueError:
            pass
        if fp.suffix.lower() == ".pdf":
            continue
        txt = fp.read_text(encoding="utf-8")
        for pat in FORBIDDEN_PUBLIC_PATTERNS:
            if pat in txt:
                violations.append(f"{fp.name}: contains forbidden pattern '{pat}'")
    if rel_paths:
        violations.extend(scan_privacy_violations(rel_paths))
    return {"passed": len(violations) == 0, "violations": violations}


def publish_handbook_v2() -> Dict[str, Any]:
    PUB_DIR.mkdir(parents=True, exist_ok=True)
    # Single source of truth: read DIRECTLY from canonical coordination/PRIME_ENGINEERING_HANDBOOK.md
    # and mirror verbatim to papers/prime_handbook_v2/PRIME_ENGINEERING_HANDBOOK_v2.0.md so
    # canonical Markdown and rendered HTML/PDF/Explorer CANNOT silently diverge.
    md_text = CANONICAL_HANDBOOK_MD.read_text(encoding="utf-8")
    HANDBOOK_MD_SRC.write_text(md_text, encoding="utf-8")
    canonical_sha = _sha256_file(CANONICAL_HANDBOOK_MD)
    mirror_sha = _sha256_file(HANDBOOK_MD_SRC)
    if canonical_sha != mirror_sha:
        raise RuntimeError("Canonical handbook source and release mirror diverged!")

    registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    live419 = json.loads(LIVE_419_RECEIPT_PATH.read_text(encoding="utf-8"))
    changelog_md = CHANGELOG_PATH.read_text(encoding="utf-8")
    rec422 = json.loads(RECEIPT_422_PATH.read_text(encoding="utf-8"))
    rec423 = json.loads(RECEIPT_423_PATH.read_text(encoding="utf-8")) if RECEIPT_423_PATH.exists() else {}
    rec424 = json.loads(RECEIPT_424_PATH.read_text(encoding="utf-8")) if RECEIPT_424_PATH.exists() else {}
    rec426 = json.loads(RECEIPT_426_PATH.read_text(encoding="utf-8")) if RECEIPT_426_PATH.exists() else {}
    rec427 = json.loads(RECEIPT_427_PATH.read_text(encoding="utf-8")) if RECEIPT_427_PATH.exists() else {}
    rec429 = json.loads(RECEIPT_429_PATH.read_text(encoding="utf-8")) if RECEIPT_429_PATH.exists() else {}
    rec431 = json.loads(RECEIPT_431_PATH.read_text(encoding="utf-8")) if RECEIPT_431_PATH.exists() else {}
    rec434 = json.loads(RECEIPT_434_PATH.read_text(encoding="utf-8")) if RECEIPT_434_PATH.exists() else {}
    rec436 = json.loads(RECEIPT_436_PATH.read_text(encoding="utf-8")) if RECEIPT_436_PATH.exists() else {}
    rec439 = json.loads(RECEIPT_439_PATH.read_text(encoding="utf-8")) if RECEIPT_439_PATH.exists() else {}
    rec440 = json.loads(RECEIPT_440_PATH.read_text(encoding="utf-8")) if RECEIPT_440_PATH.exists() else {}
    rec443 = json.loads(RECEIPT_443_PATH.read_text(encoding="utf-8")) if RECEIPT_443_PATH.exists() else {}
    rec444 = json.loads(RECEIPT_444_PATH.read_text(encoding="utf-8")) if RECEIPT_444_PATH.exists() else {}
    rec446 = json.loads(RECEIPT_446_PATH.read_text(encoding="utf-8")) if RECEIPT_446_PATH.exists() else {}
    rec450 = json.loads(RECEIPT_450_PATH.read_text(encoding="utf-8")) if RECEIPT_450_PATH.exists() else {}
    rec460 = json.loads(RECEIPT_460_PATH.read_text(encoding="utf-8")) if RECEIPT_460_PATH.exists() else {}
    rec464 = json.loads(RECEIPT_464_PATH.read_text(encoding="utf-8")) if RECEIPT_464_PATH.exists() else {}
    rec471 = json.loads(RECEIPT_471_PATH.read_text(encoding="utf-8")) if RECEIPT_471_PATH.exists() else {}

    handbook_html = build_handbook_html(md_text, registry, live419, changelog_md)
    OUT_HTML.write_text(handbook_html, encoding="utf-8")

    explorer_html = build_registry_driven_explorer_html(
        registry, rec422, rec424, rec426, rec427, rec429, rec431, rec434, rec436, rec439, rec440, rec443, rec444, rec446, rec450, rec460, rec464, rec471
    )
    OUT_EXPLORER.write_text(explorer_html, encoding="utf-8")

    pdf_engine = _render_pdf_edition(OUT_HTML, OUT_PDF, md_text)

    release_files = [HANDBOOK_MD_SRC, OUT_HTML, OUT_EXPLORER, OUT_PDF]
    san = audit_public_release_sanitization(release_files)
    if not san["passed"]:
        raise RuntimeError(f"Public release sanitization FAILED: {san['violations']}")

    # Validate JS syntax in BOTH HTML artifacts if node is installed
    js_checked = False
    if shutil.which("node"):
        import tempfile
        for hf in (OUT_HTML, OUT_EXPLORER):
            m = re.search(r"<script>(.*)</script>", hf.read_text(encoding="utf-8"), re.DOTALL)
            assert m is not None, f"Missing <script> in {hf}"
            with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
                f.write(m.group(1))
                tmp_js = Path(f.name)
            try:
                subprocess.check_call(["node", "--check", str(tmp_js)])
            finally:
                tmp_js.unlink(missing_ok=True)
        js_checked = True

    git_head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=str(ROOT), text=True).strip()
    git_remote = subprocess.check_output(["git", "remote", "get-url", "origin"], cwd=str(ROOT), text=True).strip()

    manifest: Dict[str, Any] = {
        "schema": "prime.handbook_release_manifest/v2.0",
        "release_version": "2.0.0",
        "edition_patch": "2.0.17",
        "hub_task": 471,
        "canonical_source_path": str(CANONICAL_HANDBOOK_MD.relative_to(ROOT)),
        "canonical_handbook_sha256": canonical_sha,
        "canonical_source_sync_verified": canonical_sha == mirror_sha,
        "git_head_commit": git_head,
        "authorized_repository": git_remote,
        "external_push_performed": False,
        "external_publication_note": (
            "Offline deterministic build script never pushes automatically; authorized git/Pages "
            "deployment is recorded in papers/prime_handbook_v2/PUBLICATION_RECEIPT_v2.0.json."
        ),
        "reproducible_build_command": "python3 -m holo.bill_and_ted.handbook_v2_publisher",
        "pdf_engine": pdf_engine,
        "js_node_check_passed": js_checked,
        "public_sanitization_audit": san,
        "registry_sha256": registry["registry_sha256"],
        "receipt_422_sha256": rec422["science_sha256"],
        "receipt_423_sha256": rec423.get("science_sha256", ""),
        "receipt_424_sha256": rec424.get("science_sha256", ""),
        "receipt_426_sha256": rec426.get("science_sha256", ""),
        "receipt_427_sha256": rec427.get("science_sha256", ""),
        "receipt_429_sha256": rec429.get("science_sha256", ""),
        "receipt_431_sha256": rec431.get("science_sha256", ""),
        "receipt_434_sha256": rec434.get("science_sha256", ""),
        "receipt_436_sha256": rec436.get("science_sha256", ""),
        "receipt_439_sha256": rec439.get("science_sha256", ""),
        "receipt_440_sha256": rec440.get("science_sha256", ""),
        "receipt_443_sha256": rec443.get("science_sha256", ""),
        "receipt_444_sha256": rec444.get("science_sha256", ""),
        "receipt_446_sha256": rec446.get("science_sha256", ""),
        "receipt_450_sha256": rec450.get("science_sha256", ""),
        "receipt_460_sha256": rec460.get("science_sha256", ""),
        "receipt_464_sha256": rec464.get("science_sha256", ""),
        "receipt_471_sha256": rec471.get("science_sha256", ""),
        "artifacts": {
            fp.name: {
                "repo_rel_path": str(fp.relative_to(ROOT)),
                "bytes": fp.stat().st_size,
                "sha256": _sha256_file(fp),
            }
            for fp in release_files
        },
    }
    OUT_MANIFEST.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return manifest


if __name__ == "__main__":
    m = publish_handbook_v2()
    print(json.dumps(m, indent=2))
