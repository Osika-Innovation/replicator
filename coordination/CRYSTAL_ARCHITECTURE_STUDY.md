# CRYSTAL-1 — Phononic, Photonic & Phoxonic Crystal Architecture Study (Rev S → Ultimate)

**Task:** `#117` (cto lane, `claude-crystal`) · **Date:** 2026-11-24 · **Rev b:** 2026-11-25, `#121` (Rung 2 re-ordered to the K-1 volume-grating store; matrix rows A9 and P7 added; RG-1 temperature margin, §2.6) · **Status:** study complete; every number below is `DOCUMENTED` (registered source), `DERIVED` (closed-form or transfer-matrix calculation in this study), `SIMULATED` (existing repo receipt), or `OPEN`. Nothing here is `MEASURED`. No parts chosen or ordered.

**Inputs (canon):** `coordination/system_constants.json` (Rev S, `Ø200 × 1 mm` Borofloat 33, gap `240 mm`, comb `32/64/96/128/160 kHz`, `18 V` rail, chamber `ID 240 mm`), `cad/desktop-replicator/desktop_replicator_params.json` (O-ring gland at `r = 91.5 mm`), `holo/mlx_physics.py` (duct-mode propagator, per-mode end reflection `r(kmn, kz, w)`), INS-40 (`r_eff ≥ 0.85`, annulus = 31 % of end area, ASSUMED `0.88`), #90 S-UNI1 (sealed M1 cassette), #98 S-VOL1 (water mode: `221 kHz` coincidence for the 1 mm wafer), #100 (axisymmetric U0PS phase inserts **retired**), `holo/runs/boro12_solid_fem_receipt.json` (gland ≈ free edge).

**Sources:** 37 new Crossref-verified records `R158–R194` (`research/register.json`, `engineering_task = CRYSTAL-1`) plus existing `R014`, `R058`, `R083`, `R004`, `R013`, `R087`, `R089`, `R147`. Rev b adds 4 Crossref-verified records `R195–R198` (`engineering_task = CRYSTAL-1b`: angle-multiplexed Fe:LiNbO₃ storage, the M# metric, Kogelnik coupled-wave theory, two-centre non-volatile LiNbO₃) and uses existing `R070`, `R092` (time reversal), `R100`, `R140` (holographic storage) and receipt `holo/runs/desktop200_chaotic_cavity_focus_receipt.json` (S-CC1). Three candidate DOIs failed Crossref and were re-resolved by title or dropped; none is cited unverified.

---

## 0. Verdict in one screen

| Rung | Pick | Why it wins | Status |
|---|---|---|---|
| **1 (Rev S, build first)** | **RG-1 — "radiation grating": a triangular lattice of small steel dots bonded to the dry back of the Ø200 wafer** | The lift and hold budget in water is limited by drive voltage (#98: unmatched water needs `49–61 V_rms` against an `18 V` rail). The 1 mm wafer radiates poorly because its bending waves are slower than sound in water at every comb tone. A scatterer lattice can move those waves into radiating directions (R176). Nothing touches the wet face, the glass or the annulus. The test can be undone. | `DERIVED` mechanism + lattice; gain `OPEN` → SIM screen first |
| 1b (conditional) | **PX-1 — "comb-stop seat": 4-cell steel mass–neck chain under each kinematic contact of a cassette** | Stiff when loaded (`≈ 1 µm` under a 20 N cassette, which keeps the #79 `±0.02 mm` gap control) but a stop band from `16.4 kHz` up to `> 400 kHz` (`22–52 dB` per cell at the comb tones). Only built if Bench Gate 0 shows structure-borne TX→RX crosstalk. | `DERIVED`; need `OPEN` (bench measures it) |
| 2 (photonic) | **K-1 — volume-grating pattern store: angle-multiplexed holograms in a bought Fe:LiNbO₃ crystal**, one compiled drive pattern per page; **P-1 sound-annealed colloidal opal coupon** (`D ≈ 260–295 nm` → `650 nm` stop band, `.boro12 Ø50.8 mm` wafer) runs alongside as a cheap side sample | A thick hologram is a light-written 1D Bragg grating, i.e. a photonic crystal the machine writes itself (Kogelnik, R197). Unlike the opal it does a job on the critical path: the "store" box of Memory & Compute. Thousands of pages per crystal are measured art (R195, R100); M# is the acceptance metric (R196); two-centre LiNbO₃ fixes read-erasure (R198). A costed store build plan already exists (`P1`, private track, nothing bought). The opal keeps its value as the first *sound-ordered* optical material (R180, R179). | K-1: `DOCUMENTED` physics, `OPEN` as our store (round-trip test §5.1a); P-1: `DOCUMENTED` route + `DERIVED` sizing |
| 3 (phoxonic) | **X-1 — bought foundry optomechanical crystal chips** (Si / LiNbO₃; R188, R190–R193) for an Ultimate boundary-tile experiment | A crystal that guides light and sound with one lattice needs phonons at a few to tens of GHz (`DERIVED`, §2.7). That needs a fab, and no such crystal exists at `32–160 kHz`. | `OPEN`; triggers below |

**What CRYSTAL-1 kills or parks (with numbers, §2):** a phononic-crystal **rim reflector** is unnecessary (an air-backed hard annulus already reflects `|r| ≥ 0.997` median per duct mode). A **permeable or fluid-backed crystal floor** fails (`p05 |r|` drops to `0.05–0.47` over the duct modes). A **GRIN plate** is too weak at 32 kHz (`1.4 rad`). **Wafer soft-clamping** is unneeded (gland ≈ free edge, field corr `0.9998`, SIMULATED). **Topological waveguides** wait for Rung 2+. **Multi-frequency kinoforms** wait for a non-axisymmetric, cavity-aware design space (post-#100).

---

## 1. Scale table (the numbers every crystal must hit)

Bragg rule (`DOCUMENTED`, R160/R161): the first stop band opens when the lattice constant `a ≈ λ/2` in the host. Below that, a lattice behaves as an effective medium (GRIN regime). Local resonance (R162) can go far below that size, but each gap is narrow.

| Tone | λ air | λ water | `a = λ/2` water | Flexural λ, 1 mm Borofloat, water-loaded | 2 mm Borofloat |
|---|---|---|---|---|---|
| 32 kHz | 10.72 mm | 46.31 mm | 23.16 mm | 14.63 mm | 21.33 mm |
| 64 kHz | 5.36 | 23.16 | 11.58 | 10.67 | 15.35 |
| 96 kHz | 3.57 | 15.44 | 7.72 | 8.82 | 12.49 |
| 128 kHz | 2.68 | 11.58 | 5.79 | 7.67 | 10.57 |
| 160 kHz | 2.14 | 9.26 | 4.63 | 6.87 | 9.00 |

`DERIVED`: thin-plate bending with one-sided water loading, `D k⁴ = ω²(ρ_g h + ρ_w / √(k² − k_w²))`, Borofloat `E 64 GPa, ν 0.20, ρ 2230` (same constants as `holo/mlx_physics.py`). The 1 mm wafer is **subsonic at all five tones**: its bending wavenumber is `429.6 / 589.1 / 712.6 / 818.7 / 915.1 rad/m`, above the water wavenumber `135.7 / 271.3 / 407.0 / 542.7 / 678.3 rad/m`. This agrees with #98's `221 kHz` coincidence. The chamber carries `39 / 148 / 317 / 557 / 861` propagating duct modes at the five tones (rigid wall, `r = 120 mm`).

**Consequences for the design.**
1. A Bragg crystal for the comb in water needs cells from **4.6 mm (160 kHz) to 23 mm (32 kHz)**. The whole `5:1` comb cannot sit in one gap.
2. The comb is **exactly harmonic**. A plain hard wall therefore keeps all five tones co-resonant on the plane-wave mode. Any crystal reflector whose reflection phase is not linear in frequency breaks that.

---

## 2. DERIVED findings

All transfer-matrix (TMM) results use thin sheets in water: sheet impedance `Z_s = j(ωm − D k_t⁴/ω)` with loss `D(1+jη)`, perforations added as a parallel inertance `jωρ t_eff/σ`, water layers as `[[cos kz d, jZ sin kz d],[j sin kz d/Z, cos kz d]]`, `Z = ρω/kz`. Each propagating duct mode is evaluated at its own transverse wavenumber `k_t = j'ₘₙ/0.120 m`. The reference code is in Appendix A. It is about 40 lines that SIM can paste into `holo/` as an `r0/rl` callable for `mlx_physics.modal_tables`.

### 2.1 Rim / annulus reflector — a crystal is not needed (`DERIVED`)
The end annulus (`r = 100–119 mm`, INS-40) sits on the **dry interior of a sealed cassette**, so air backs it. With air behind, the energy has nowhere to go except into loss.

| Air-backed annulus in water, per propagating duct mode | 32 kHz | 64 | 96 | 128 | 160 |
|---|---|---|---|---|---|
| Al 6 mm, η = 2·10⁻³: median / p05 / min `|r|` | .9996/.9983/.998 | .9971/.9893/.988 | .9993/.9854/.979 | .9997/.9892/.970 | .9999/.9929/.962 |
| Al 6 mm, η = 2·10⁻² (lossy bond or seal contact) | .9969/.9845/.984 | .9721/.9003/.891 | .9932/.8656/.811 | .9973/.8985/.741 | .9987/.9321/.676 |
| Borofloat 1 mm wafer, air-backed, η = 10⁻³ | .9996 median at every tone, min ≥ .999 |

The dips are bending-coincidence absorption at particular angles. They scale with the plate's loss, not its stiffness or periodicity.

**So:** the ASSUMED `0.88` in INS-40/S-RT2 is conservative for the annulus material. The `r_eff` budget is set by **interfaces**: the `Ø12 mm` transfer port, the annulus-to-glass gap, the O-ring groove slot, lossy adhesive on the wet side, and leaks. A phononic crystal adds frequency selectivity, and therefore Bode–Fano risk, without raising `|r|`. **Rim-reflector spec, if CAD wants one:** stiff metal (6061 Al ≥ 6 mm), air-backed, no viscoelastic layer between metal and water (keep `η ≲ 2·10⁻³`), flush to the wafer face, minimal slots.

### 2.2 Fluid-backed or permeable "crystal floor" — killed (`DERIVED`)
This is the only place a 1D phononic Bragg stack could beat a plain plate: a mid-plane with liquid on both sides that is open to flow, letting the bucket feed the chamber through its full area instead of the `0.25 %` port. The best normal-incidence design found was **3 × 3 mm perforated 316/304 stainless sheets** (`σ = 2 %`, `Ø0.7 mm` holes on a `4.4 mm` pitch, which is below `λ/2` at 160 kHz so the holes do not diffract), with `11.0 mm` water gaps, `31 mm` total and `71 kg/m²`. At normal incidence its worst `|r|` is `0.993` over `±5 %` gap/c tolerance, against `0.974` for a single plate of equal mass. Over the duct modes the picture changes:

| Fluid-backed, per duct mode: median / p05 `|r|` | 32 kHz | 64 | 96 | 128 | 160 |
|---|---|---|---|---|---|
| Bragg stack (above) | .638/.132 | .999/.212 | .982/.051 | .998/.152 | .999/.471 |
| Single 10 mm SS perforated plate | .925/.133 | .994/.726 | 1.000/.947 | 1.000/.980 | 1.000/.993 |
| Bare 1 mm wafer with water behind it | .113/.049 | .209/.053 | .299/.086 | .370/.096 | .427/.090 |

Oblique modes hit bending-coincidence transparency (3 mm stainless has coincidence at `≈ 78 kHz` in water) and the stack's off-angle pass bands. **Decision support for #90:** keep the M1 sealed, air-backed cassette. No permeable reflector, crystal or plain, holds `r_eff ≥ 0.85` across the duct's modes.

**New cross-lane insight (OS/CAD):** if water gets behind the wafer, the end reflection collapses from `≈ 0.9996` to `0.11–0.43`. A cassette leak is therefore a **Bench Gate 0 echo-ratio signature**, and `echo2/echo1` doubles as a leak detector. This should become an OS interlock and a CAD seal requirement.

### 2.3 GRIN phononic plate — parked (`DERIVED` + `DOCUMENTED`)
Near-rigid rods in water give `n_eff ≈ √(1 + f)`, at most about `1.26` for a dense lattice (`DERIVED` effective-medium limit). A 40 mm slab then adds `1.41 rad` of phase at 32 kHz and `7.05 rad` at 160 kHz. That is weak at low tones, strongly frequency-dependent, and sits inside a resonant cavity that the 12–36-port array already shapes. Feasibility is documented only in a free field and a narrow band (resin-printed FCC Luneburg lens, `30–38 kHz`, R166; printed vortex lens, R167). Park this until a free-field (open, absorbing) geometry exists.

### 2.4 Wafer soft clamping — not needed (`SIMULATED`, existing receipt)
`boro12_solid_fem_receipt.json`: field correlation **free vs gland = 0.9998** and pinned vs gland = 0.216. The silicone gland already behaves dynamically as a free edge. A phononic "soft-clamp" ring (R178 principle) would buy nothing.

### 2.5 Passive phase / hologram plates — wait for the #100 conditions (`SIMULATED` + `DOCUMENTED`)
#100 searched 1,089 axisymmetric reliefs. None beat the bare wafer at every 3D probe, and U0PS was retired. Multi-frequency kinoforms (R168), quantised brick metasurfaces (R169) and network-designed holograms (R170) are the documented next design space. They are worth revisiting only as non-axisymmetric plates with a cavity-aware (not free-field) model.

### 2.6 RG-1 radiation grating — the Rung-1 opportunity (`DERIVED`)
Maidanik 1962 (R176): ribs on a panel raise its radiation resistance by scattering subsonic bending waves into radiating wavenumbers. For the Ø200 wafer, a scatterer lattice with reciprocal vectors `G` radiates a bending wave `k_f` when `|k_f − G| < k_w` for some `G`. The six ports sit near the rim (`R_SRC ≈ 89.8 mm`), so waves cross the plate in every direction, and the condition must hold for **all** directions:

| Lattice (1 mm wafer, water-loaded) | Worst-direction margin `1 − min|k_f − G|/k_w`, tones 32→160 kHz |
|---|---|
| Concentric rings, 13.8 mm (radial waves only) | +.81 +.51 +.51 +.83 +.99, but fails off-radius |
| Triangular, 13.8 mm, orders ≤ 2 | −.95 −.09 +.36 +.46 +.62 ✗ |
| **Triangular, 37.4 mm, orders ≤ 3** | **+.28 +.60 +.67 +.60 +.57 ✓** (best isotropic) |
| Square, 39.8 mm, orders ≤ 3 | +.32 +.51 +.39 +.36 +.34 ✓ |

At this pitch the second-order Bragg condition sits near the coupling condition. This is the acoustic analogue of a photonic-crystal surface-emitting laser's Γ-point out-coupling. The dots must therefore stay **weak** (light), so they leak energy without opening a bending band gap at a comb tone (R177 caution). Whether periodicity beats a random scatterer set of the same mass is `OPEN`, and it is a pre-registered control below.

**Temperature (`DERIVED`, Rev b).** RG-1 needs no wavelength lock. Sound speed in water rises about `+2.9 m/s/K` (`≈ 0.20 %/K` at 20 °C), so `k_w` falls 0.20 %/K, while the Borofloat bending wavenumber barely moves. Since `1 − m = |k_f − G|/k_w`, the margin shifts by `(1 − m) × 0.0020` per kelvin: at most `0.0014/K` at the worst entry (`m = +.28`). Over `±10 K` that is `±0.014`, so the margin stays positive over the full lab range. Locking the comb to the speed of sound (which the acoustic-mould tolerance study needs, since a compiled mould fails at `+0.3 K` open-loop) would hold `k_w` fixed and move `k_f ∝ √ω` by only `≈ 0.1 %/K`. Either way RG-1 is temperature-robust. Only a sharp band-gap feature (a resonant crystal used at a gap edge) would need the lock.

### 2.7 Phoxonic scale — why Rung 3 is a fab product (`DERIVED` + `DOCUMENTED`)
One lattice can hold photonic and phononic gaps together only when both wavelengths are similar (R189). For `λ_opt = 650–1550 nm`, `a ≈ λ/(2n) ≈ 0.2–0.35 µm`, and phonons with that wavelength sit at **≈ 5–19 GHz**. Silicon optomechanical crystals work at about 5 GHz with 1.5 µm light (R188). There is no phoxonic crystal at `32–160 kHz`. At kHz, "light reads sound" is already done without a crystal by SMI LightRead (photoelastic air path, `0.01889 rad/(Pa·m)`, canon).

---

## 3. Manufacturing & selection matrix

Fabrication routes: **R-S** = Rev S in-house (FDM/SLA print, lathe/laser-cut, bonding); **B+I** = bought master + nanoimprint/replication; **FAB** = cleanroom lithography (buy-in only).

| # | Architecture | Lattice `a` | Operating band | Contrast needed | What ruins it (defects) | Fab route | Measurable gain on Replicator | Verdict |
|---|---|---|---|---|---|---|---|---|
| A1 | 1D Bragg end mirror / permeable floor (SS sheets in water) | 11–14 mm period | 32–160 kHz (harmonic gaps) | Z ratio ≳ 30 (steel/water) | Oblique duct modes, bending coincidence, ±5 % gap/c | R-S (laser-cut + spacers) | None over a sealed M1; fails `p05` when fluid-backed (§2.2) | **Kill** |
| A2 | 2D sonic crystal rim (rods) | 4.6–23 mm | One octave per lattice | Rigid rods | Too few cells in a 20 mm annulus; Bode–Fano | R-S | None (air backing already gives `|r| ≈ 1`) | **Kill** |
| A3 | Locally resonant isolator (R162) | ≪ λ | Narrow gaps | Heavy core + soft coating | Coating creep and loss; one gap per tone | R-S cast | Isolation at 1 tone | **Reject for comb paths** |
| A4 | **PX-1 lumped mass–neck chain** | 12 mm cell | Stop band **16.4 kHz → > 400 kHz** | Mass/stiffness only (monolithic steel) | Flanking paths, neck internal modes (> 417 kHz OK), joints | R-S turned/EDM, or printed metal (R174) | TX→RX structure-borne crosstalk `−22 dB/cell` at 32 kHz (ideal) | **Rung 1b, conditional** |
| A5 | **RG-1 back-face scatterer lattice** | **37.4 mm triangular** | All 5 tones couple (§2.6) | Weak point masses | Bending gap at a tone; bond loss; PZT keep-out | R-S (dots + removable wax/CA bond) | Pa/V per tone in water (target ≥ 1.3×) | **Rung 1 #1** |
| A6 | GRIN PnC plate (R165/R166) | < λ/2 | Effective-medium band | n ≤ 1.26 rods/water | Phase too small at 32 kHz; cavity, not free field | R-S SLA | Small (§2.3) | Park |
| A7 | Multi-freq kinoform / brick metasurface (R168/R169) | ≤ 4.6 mm pixels (water) | 5 tone-addressed fields | Printed resin vs water | One plate per target; cavity multipass | R-S SLA | Volumetric IoU, but #100 shows axisymmetric fails | Park until non-axisymmetric + cavity model |
| A8 | Topological sonic / phononic waveguide (R171–R173) | Many cells | Narrow band | Symmetry breaking | Few cells, narrow band | R-S (kHz), FAB (MHz, R173) | No routing need at Rung 1 | Rung 2+ (Ultimate apertures) |
| A9 | Reverberant-block "sender": thick fused-quartz or glass block, time-reversed drive (R070, R092), coupled through liquid | None (disorder, not a lattice) | Broadband; addressable foci per channel ≈ bandwidth × ring time `Q/(πf)` = `20 kHz × 16 ms ≈ 320` for `Q = 5000` at 100 kHz (`DERIVED`) | Bulk wave faster than water (Borofloat `Z ≈ 12.6 MRayl`): `≈ 38 %` power into water (`−4.2 dB`) vs `−40 dB` into air (`DERIVED`) | Mounting loss (lowers Q, fewer foci), temperature drift of the recorded responses, re-calibration per load | R-S (block + 2 PZT + hydrophone stage) | Fewer drive channels per focus; bypasses the subsonic-wafer problem RG-1 attacks, but by replacing the canon wafer | **Park.** Not Rung 1 (breaks Rev S canon). S-CC1 already runs time reversal on the wafer's own reverberation: it meets the 12-port pressure-focus gate but not standing-wave lift. Trigger: channel count (the 36-port Rev G question) becomes the blocker. Bench test: 2 channels → ≥ 100 foci at > 10 dB contrast in water |
| P1 | **Colloidal opal (SiO₂/PS)** | `D = 260–295 nm` for 650 nm; 162–184 nm for 405 nm | Stop band (no complete gap) | Δn ≥ 0.24 (PS/hydrogel) to 0.59 (PS/air) | Polydispersity, cracks, grain boundaries; index-matched matrix (SiO₂ in 1.50 resin → Δn 0.05 → kills it) | R-S: vertical deposition, shear (R181), centrifuge (R182), **acoustic annealing (R180)** | First machine-made ordered optical material | **Rung 2 pick** |
| P2 | TiO₂ inverse opal | λ ≈ 2.51·D | Stop band only | n(TiO₂) ≈ 2.5 | Shrinkage cracking on calcination | R-S template + sol-gel + furnace | Robust filter/colour standard | Rung 2 follow-on |
| P3 | Si inverse opal, complete 3D gap (R183) | Near-IR | Complete gap | Very high index (Si) | Infiltration voids | CVD (FAB) | Benchmark only | Not on ladder |
| P4 | Holographic interference lithography (R184/R185) | ~λ_laser | Visible 3D | Resist/air | Beam coherence, vibration | Coherent high-power laser | Breaks the Class-1-by-construction rule | Rung 2+ after an enclosed optics module |
| P5 | Nanoimprint 2D PhC slab (R186/R187, R013) | 200–800 nm | Visible–NIR | Resin vs high-index fill | Master defects copied | **B+I** | Gratings, BIC sensors, structural-colour labels | Rung 2 (bought master) |
| P6 | Bought 1D dielectric stack filters | — | Any line | High/low oxide | Angle shift | Buy | Laser-safety/cure-line filters with rated OD | **Buy, do not make** (self-assembled opals are not safety-rated) |
| P7 | **K-1 volume-grating store** (angle-multiplexed holograms in Fe:LiNbO₃; R195–R198, R100, R140) | Written by light: `Λ = λ/(2 sin θ)`, ≈ 0.2–1 µm at 532 nm (beam crossing angle) | One page per reference angle; Bragg-selective (R197) | Δn ~ 10⁻⁵–10⁻⁴ (photorefractive) is enough because the grating is thick | Read-erasure (single-doped), beam stability, scatter noise; fixed by thermal fixing or two-centre doping (R198) | Buy crystal; write in-house with a single-frequency laser | Drive patterns stored and recalled optically: `≈ 100 kbit` per page per held pattern; `500–1,600` practical pages/cm³ (`DERIVED` from M#) | **Rung 2 #1** (§5.1a) |
| X1 | Si / LN optomechanical crystals (R188, R190–R193) | 0.2–0.5 µm | GHz phonons + 1.5 µm light | Si / LN | Fab tolerance, release, heating | FAB (buy) | Per-tile GHz elastic readout, microwave↔optical transduction | **Rung 3 pick** |
| X2 | Colloidal inverse-opal phoxonic (R194) | Sub-µm | GHz | — | Results unread (likely numerical) | Template | — | Lookup only |

---

## 4. Rung 1 — what to build first

### 4.1 RG-1 radiation grating (#1)
**Geometry (`DERIVED`):**
- **Lattice:** triangular, pitch **`a = 37.4 mm`**, centred on the wafer axis. Rotate it so no site falls in a keep-out.
- **Sites:** inside `r ≤ 83 mm` (clear of the O-ring gland at `r = 91.5 mm`), and **≥ 10 mm from every PZT edge** (`Ø16 mm` discs at `R_SRC ≈ 89.8 mm`). That gives about 18 sites.
- **Scatterer:** 304 stainless disc **`Ø3.0 × 1.0 mm` (56 mg)**. That is about 1.0 g in total, 1.4 % of the wafer's 70 g, and 0.58 % of the area per site.
- **Placement and bond:** on the **dry, air-side back face** only. The wet face stays flat, undrilled Borofloat. Use a removable thermoplastic wax or cyanoacrylate for the screen, and thin rigid epoxy only if the part is kept.
- **Variants:** pitch `39.8 mm` square; dot mass ×2 (`Ø4 × 1 mm`, 99 mg).

**SIM pre-registration (`holo/`, owner `claude-sim`).** Run the existing pipeline: `desktop200_fem` with nodal point masses → face-velocity `.npz` → `mlx_physics` duct projection in water. Compare four arms at 18 V:
- (a) bare 1 mm wafer;
- (b) RG-1;
- (c) the same mass at random positions, as the periodicity control;
- (d) a 2 mm wafer, the non-crystal alternative from #98.

Metrics: radiated duct-mode `Pa/V` per tone; `V_rms` to hold SiO₂ and Al from the #98 table; wafer `p99` stress; field correlation after recalibration.

- **Pass:** median `Pa/V` gain ≥ 1.3× at 32–96 kHz, no tone below 0.9×, and stress still under the `10 MPa` cap at the new hold voltage.
- **Kill:** fails the pass condition, or (c) ≥ (b), which would mean periodicity does not matter.

**Caveat:** the FEM is dry and applies water loading as a factor. The pitch above is derived for **water-loaded** bending wavenumbers. For a dry-FEM screen, re-derive the pitch from the dry wavenumbers, or use a fluid-coupled solve. Otherwise the screen tests the wrong lattice.

**CAD (`claude-cad`):** a dot map on the Stack 2 / Stack 3 wafer back face with keep-outs, and a check that the dots clear the absorber and PCB stack in the cassette's air gap.

**Bench (later, `MEASURED`):** HAPTIC self-sensing or a hydrophone in water at the five tones, before and after on the same wafer. The wax bond makes this fully reversible.

### 4.2 PX-1 comb-stop seat (#1b, conditional)
**Geometry (`DERIVED`):**
- **Chain:** 4 cells in 304 stainless. Each mass is a disc **`Ø16 × 6 mm` (9.53 g)**. Each neck is **`Ø1.0 × 6.0 mm`**, giving `k = 2.53·10⁷ N/m`. Turn the chain monolithically from bar, or print it in metal (R174).
- **Dynamic performance:** cutoff `f_c = (1/π)√(k/m) = 16.4 kHz`. Ideal stop band per cell: `22.4 / 35.4 / 42.6 / 47.7 / 51.6 dB` at the five tones, and `55.5 dB` at 200 kHz (the HAPTIC band edge).
- **Internal modes:** neck length mode `417 kHz`, above the band.
- **Static performance:** `6.3 N/µm` per leg, so **`1.06 µm`** under a 20 N cassette on three legs. Euler buckling `10.4 kN`, stress `8.5 MPa`.
- **Lateral stiffness** is low (`5.3·10⁵ N/m` per neck). Lateral location must stay with the O-ring bore plug and the kinematic vees at the top mass.
- **Placement:** one chain under each kinematic ball of the Stack 2 slot and the Stack 3 head seat.

**Build trigger:** at Bench Gate 0, the dry-chamber, pulse-gated structure-borne TX(Stack 3)→RX(Stack 2) arrival (`≈ 43 µs` through glass, against `≈ 700 µs` acoustic in air) exceeds the threshold the OS lane sets for the `gap/c` lock and `echo2/echo1` bias. A suggested threshold is `−40 dB` relative to echo1 (`OPEN`).

### 4.3 Hand-off to SIM for the immediate `mlx_physics` runs
1. **Upper-bound end:** replace the ASSUMED scalar `0.9` with the air-backed Al callable (Appendix A, `η = 2·10⁻³` and `2·10⁻²`) to see how much lift INS-40 leaves on the table.
2. **Kill confirmation:** use the HB-1 fluid-backed stack callable as the mid-plane `r0`, with top-only drive. Expect lift to collapse against M1, as §2.2 predicts.
3. **RG-1 screen:** as §4.1.

---

## 5. Rung 2 photonic and Rung 3 phoxonic paths

### 5.1a Rung 2 #1 — K-1 volume-grating pattern store (Rev b)
A thick hologram is a Bragg grating written into the crystal by two interfering beams (Kogelnik, R197): a 1D photonic crystal that the machine writes and reads with light. In Fe:LiNbO₃, angle multiplexing stores thousands of pages in one crystal (R195, R100), and the reference beam alone recalls a page. This makes it the first photonic crystal on the ladder that does a job on the critical path: it is a candidate medium for the "store" box of `papers/holographic_memory_and_compute_plan.html`.
- **What a page holds (`DERIVED`):** one held drive pattern for today's plate model is `3,072` complex values. At 8-bit phase plus 8-bit amplitude that is `49,152 bits`, or `≈ 100 kbit` per page with rate-½ coding.
- **Capacity (`DERIVED`):** pages ≈ `M#/√η`. With `M# ≈ 5` (R196) and a readable efficiency `η = 10⁻⁴–10⁻⁵`, that gives `500–1,600` practical pages per cm³. The bit-per-λ³ ceiling (`≈ 10 TB/cm³` at 532 nm) is a mode count; no medium reaches it.
- **Known failure and fix (`DOCUMENTED`):** in single-doped Fe:LiNbO₃ every read partly erases the grating. Thermal fixing, or two-centre (Fe+Mn) crystals with UV-gated recording (R198), give non-destructive readout.
- **Round-trip test (pre-registered pass/fail; operator authorises any purchase):** write one grating, then one page, then ten; recall a real compiled drive pattern and play it in the twin. **Pass:** the recalled pattern holds the same trap, with measured M#, read-erase rate and retention reported. **Fail:** the store stays a phase-change film or disk and K-1 leaves the ladder. The costed build plan (`P1`, private track: about €1,600–4,300, most of it a single-frequency laser) is not duplicated here, and nothing is bought.
- **Link to Rung 3:** LiNbO₃ is also the X-1 chip material (R192), so K-1 builds the coherent-optics bench and the LiNbO₃ handling that X-1 later needs (counts toward T6).
- **Trigger to start:** the field compiler emits a stable page format, and the operator approves the optics spend. K-1 does **not** need liquid mode or Bench Gate 0, so it can run in parallel with Rung 1.

### 5.1b Rung 2 side coupon — P-1 sound-annealed colloidal photonic crystal
- **Target:** a stop band at **650 nm**, so the canon 650 nm diode or a white LED with a photodiode can read it.
- **Sizing (`DERIVED`):** fcc (111), `λ = 2·√(2/3)·D·n_eff`, packing fraction 0.74. That gives `D = 295 nm` for SiO₂ in air (Δn 0.45), `273 nm` for PS in air, or **`260 nm` for PS locked in a photo-cured low-index hydrogel** (n ≈ 1.35, assumed). **Do not** lock SiO₂ in a `n ≈ 1.50` photopolymer: Δn 0.05 erases the stop band.
- **Substrate:** the canon `.boro12 Ø50.8 mm` wafer.
- **Process:** colloid monolayer or multilayer by vertical deposition, then **acoustic annealing** using the R180 approach (airside excitation gave larger domains and fewer defects). The frequency and amplitude window is to be read from the full text (`OPEN`). Compare against a no-sound control.
- **Measurable gain:** domain size (microscope) and stop-band reflectance or linewidth.
- **Honest limit:** at 32–160 kHz the radiation force on a 260 nm sphere is only of order `kT`. Sound here anneals by agitation and surface motion; it does not place sub-µm spheres.

**Transition triggers for P-1, Rung 1 → 2** (all required; K-1 has its own trigger in §5.1a):
- **T1:** the S-VOL1 optical cure path qualifies under Class 1.
- **T2:** liquid-mode acoustic concentration is MEASURED at Bench.
- **T3:** monodisperse sphere supply is available (vendor CV spec is the gate).
- **T4:** an optical spectrum readout exists (photodiode + LED, or a spectrometer).

**Follow-ons:** TiO₂ inverse opal (P2); nanoimprint gratings and BIC sensors from a bought master (P5; R186, R187, R013).

### 5.2 Rung 3 — X-1 phoxonic boundary tile
Buy silicon or LiNbO₃ optomechanical-crystal chips (R188, R190–R193), packaged with fibre coupling, and test one as an Ultimate boundary-tile element: GHz elastic readout, and microwave↔optical conversion as a control/sensing fabric. Holographic lithography (P4) and fab-made 3D gaps (P3) stay off the ladder until the machine has an enclosed coherent-optics module.

**Transition triggers, Rung 2 → 3** (all required):
- **T5:** an Ultimate aperture specification needs per-tile elastic sensing above about 10 MHz bandwidth, or optical transduction of elastic state.
- **T6:** in-house fibre-coupled photonics and RF test exist.
- **T7:** Rung-2 photonic metrology (T4) is qualified.

Until then, **no phoxonic work touches Rev S**.

---

## 6. Handbook blueprint (for `claude-handbook`; do not edit the handbook worktree from this lane)

**Recommendation:** a new guide, **`crystals.md` — "Crystals: patterns that steer sound and light"**, linked from `materials.md` (§"Materials, modes and crystal engineering"), `acoustics.md` and `optics.md`. Also two one-line fixes in `acoustics.md`:
- "Documented for phononic crystals, **source not yet registered**" → cite R161 (Martínez-Sala 1995) and R160 (Kushwaha 1993).
- The Bode–Fano line **stays unregistered** (still `OPEN`; CRYSTAL-1 did not verify a source).

**Outline (plain language; every number keeps its label and register ID):**
1. **A crystal is a pattern that repeats.** Waves bounce off every row. When the rows sit about half a wavelength apart, the echoes add up and that tone cannot pass. That is a band gap (R161, R160 for sound; R158, R159 for light).
2. **How big the pattern must be** — the §1 table as a picture. In water, 32 kHz sound needs 23 mm rows; 160 kHz needs 4.6 mm; red light needs about 0.3 µm. A crystal for both sound and light needs rows that small, and that pushes its sound into gigahertz (R189, R188).
3. **What we do not need a crystal for.** Our chamber ends already bounce back almost all the sound because air is behind them (Derived, §2.1). A leak behind the glass is visible in the echo test (Derived, §2.2).
4. **Our first crystal: little weights on the back of the glass** (RG-1) — why slow bending waves stay quiet, and how a repeating pattern of tiny weights helps them sing into the water (R176). Mark it **Open until simulated**.
5. **The quiet seat** (PX-1) — a chain of steel discs that holds the plate still but blocks its hum (R178 principle). Derived, conditional.
6. **Making crystals of light** — opals from tiny balls, shaken into order by sound (R180, R179, R181, R182). Inverse opals and why a complete gap needs silicon (R183). Copying patterns from a bought master (R186, R187). Holograms as crystals written by light: a thick hologram is a Bragg grating, and a lithium niobate crystal can store thousands of them (R197, R195, R198).
7. **Light and sound in one crystal** — chips we buy, not make (R188, R190–R193). What would make us start (T5–T7).
8. **What we parked and why** — GRIN lenses (R165, R166), topological waveguides (R171–R173), printed holograms (R014, R058, R168, R169, plus #100).

The evidence table for `evidence.md` (crystal rows) is R160–R194 plus R014/R058, tagged by Rung.

---

## Appendix A — reference TMM (`DERIVED`; NumPy, plain functions)

```python
import numpy as np
rho, c = 998.0, 1482.0   # water
def sheet_Z(f, h, mat, kt=0.0, sigma=0.0, dh=0.7e-3, eta=2e-3):
    w = 2*np.pi*f; m = mat['rho']*h
    D = mat['E']*h**3/(12*(1-mat['nu']**2))*(1+1j*eta)
    Zp = 1j*(w*m - D*kt**4/w)                      # thin plate, oblique trace wavenumber kt
    if sigma <= 0: return Zp
    Zh = 1j*w*rho*(h+0.85*dh)/sigma                # perforation inertance in parallel
    return 1/((1-sigma)/Zp + 1/Zh)
def r_airbacked(f, h, mat, kt, eta):               # annulus/wafer over the dry cassette interior
    w = 2*np.pi*f; kz = np.sqrt((w/c)**2 - kt**2 + 0j); Zf = rho*w/kz
    Zin = sheet_Z(f, h, mat, kt, 0, eta=eta) + 415.0
    return (Zin - Zf)/(Zin + Zf)
def r_stack(f, sheets, gaps, kt=0.0):              # fluid-backed stack, water half-space behind
    w = 2*np.pi*f; kz = np.sqrt((w/c)**2 - kt**2 + 0j); Zf = rho*w/kz; M = np.eye(2, dtype=complex)
    for i, Zs in enumerate(sheets):
        M = M @ np.array([[1, Zs], [0, 1]])
        if i < len(gaps):
            d = gaps[i]; M = M @ np.array([[np.cos(kz*d), 1j*Zf*np.sin(kz*d)], [1j*np.sin(kz*d)/Zf, np.cos(kz*d)]])
    Zin = (M[0,0]*Zf + M[0,1])/(M[1,0]*Zf + M[1,1]); return (Zin - Zf)/(Zin + Zf)
# mlx_physics hook: r0 = lambda kmn, kz, w: np.array([r_airbacked(w/2/np.pi, 6e-3, AL, k, 2e-3) for k in kmn])
```

Materials: Al `E 70 GPa, ν 0.33, ρ 2700`; 304 SS `E 193 GPa, ν 0.29, ρ 7900`; Borofloat as in `mlx_physics.BORO` (`DOCUMENTED` typical datasheet values). Duct modes: `k_t = j'ₘₙ / 0.120 m`, all `k_t < ω/c`.
