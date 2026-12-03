# EM field module plan: St. Clair synthesis and a controllable field inside the chamber

- Status: **internal plan**, written for the operator on 2026-12-03 (hub task #180). Nothing is ordered or built. Each study is
  pre-registered before switch-on, and procurement needs separate operator authorisation (`AGENTS.md`).
- Companion documents:
  - `research/ST_CLAIR_BENCH_PROGRAMME_2026-11-24.md` (SC-SOFT / SC-LIFT);
  - the Handbook chapter `docs/content/electromagnetics.md` (handbook lane);
  - `karma-is-all-you-need/papers/driven_potentials.html` (draft 0.6; OPH programme O-1 to O-12);
  - `karma-is-all-you-need/papers/the_vortex_generator.html` (rulings VG1–VG4);
  - `lpoh/papers/REPLICATOR_CAP_STACK_RULINGS_2026-07-30.md` (R5: contrawound pairs, two feeds).
- Tags: DOCUMENTED (cited external art), DERIVED (math in this file), SIMULATED (a project receipt), OPEN (untested), CLAIM
  (unverified assertion). Literature marked *(from memory)* must be checked before any external use.

---

## 0. The idea in one paragraph

Coils outside the chamber cannot push, heat or hold millimetre matter across 120 mm. That is settled (Handbook, SIMULATED). The
same coils can do three things very precisely across the whole volume:
- set a **programmable, smooth magnetic field and its gradients**;
- deliver **radio-frequency energy tuned to a spin resonance**;
- drive **current around any closed conducting loop** that threads a ring core.

The first two together give **resonance addressing**, the trick MRI uses. A gradient makes the resonance frequency depend on
position, so a chosen RF tone acts only in a chosen shell or voxel, without focusing anything. Weak fields cannot supply bond
energy, but they can **gate** spin-dependent processes, and some of those processes change plasticity (magnetoplasticity,
DOCUMENTED). So the chamber's EM module is a **selector**, not a hammer:

> **Sound pushes. Light heats. The field selects.**

St. Clair's claimed effects (softening, lift, cold) are each tested inside this same module, with the measurements OPH says to make.

---

## 1. What St. Clair claims, and his hardware

| Claim | His device | His drive | Control he names |
|---|---|---|---|
| Softening ("soft as putty", a local change of h) | Coplanar 1:3 ring pair wound to buck (Magnetic Vortex Wormhole Generator, US 2003/0197093) | Pulsed: kV step-up, saturable-reactor switch, spikes below 20 MHz; also 60 Hz resonant (US 2006/0180473) | The same rings co-wound |
| Lift ("cranes", "inertia-less craft") | The same pair; rotating magnet discs; a slow travelling-wave bobbin array (US 2003/0209636) | The same | — |
| Cold ("negative energy cools") | The same pair | The same | — |

Physically, his pair is:
- an induction-accelerator cell;
- Aharonov–Bohm geometry (field confined, vector potential outside; centre ratio 8/9; axial nulls at ±2.53 R);
- a magnetostrictive ring transducer (rings breathe at 1.7–53 kHz).

(DERIVED; `the_vortex_generator.html`, `mvg_bench_probe.py`.)

---

## 2. What we know

### 2.1 Ordinary electromagnetism, at chamber scale (Handbook, SIMULATED or DERIVED)

- **Large coils across 300 mm** move, heat or hold mm-scale matter at 10⁻³ to 10⁻⁹ of what is needed. Ruled out.
- **A toroidal winding** keeps B inside its core (≤ 10⁻³ leakage). It acts, through E = −∂A/∂t, **only on closed conducting
  loops that thread the core**. An isolated grain only polarises.
- **Induction** works on mm metal shot within about one coil radius (376 A-turns for Ø2 mm Al at 100 kHz), not on fine powder.

### 2.2 OPH, computed (karma, Driven Potentials draft 0.6)

| Route | Result |
|---|---|
| Adding energy to the vacuum (real fields, holonomy, heat, any drive) | **Heavier** on net, in every case. Theorem L holds for any closed drive, reciprocal or not. Real fields shift weight by ≤ 10⁻¹⁷ (O-8). |
| Field-free vector potential (St. Clair's cancelled field) | Raises vacuum energy and decorrelates cells: heavier, local (O-3, O-6A, Theorem D). His "cancellation pocket" has the same sign (SC-Q1 fail). |
| Travelling-wave (bobbin) drive | Compresses every edge; no directional tilt (O-12). |
| **Removing vacuum energy (Casimir-type mode suppression)** | **The lift sign.** Plates attract and the medium between them relaxes, so gravity is locally weaker (O-11). Size ~(cell / gap)⁴: about 10⁻¹¹⁶ at a 1 µm gap if the cell is Planck-sized. |
| The pixel ("grain") knob | Exists. Lighter with slower clocks, quartz ≈ 0.9 × weight. Lift releases Δm c² (10⁸ J/kg per 10⁻⁹ quartz). Not reachable by any field, heat or screening tested. |
| Slow sector (St. Clair's 8,971 m/s) | The ion-acoustic wave of a plasma (N₂⁺ at 23 eV, H⁺ at 0.84 eV). A property of matter, not a second light cone (O-5). |

**Reading.** In OPH the part of his machines that points toward lift is the **mode-suppressing structure** (conducting caps,
laminated cores, micron gaps), not the cancelled field. Its size is the open question.

### 2.3 Real, documented effects that do what his claims describe, by ordinary means

These are the levers a controllable chamber field can actually pull. Each is DOCUMENTED in the literature (references from memory,
to verify) and OPEN in our chamber.

| His word | Documented effect | Mechanism | Scale |
|---|---|---|---|
| **Softening** | **Acoustoplasticity** (Blaha–Langenecker effect, 1955) | Ultrasound lowers the flow stress of metals | Tens of % at kHz–MHz. **Our chamber is already an ultrasound machine.** |
| **Softening** | **Electroplasticity** (Conrad, 2000) | Current pulses through a metal lower its flow stress beyond Joule heating | Needs current *through* the joint: the linked-loop toroid |
| **Softening by weak magnetic fields** | **Magnetoplasticity** in non-magnetic crystals (Alshits; Golovin, reviews c. 2004–2008, from memory) | A field flips spin states of radical pairs at dislocation–obstacle sites. It **gates** depinning, and supplies no bond energy | Visible at 0.1–1 T static, and **under ESR conditions in Earth-strength fields (~50 µT) plus ~1–2 MHz RF**, shown on NaCl microhardness (Golovin, Morgunov; from memory) |
| **Cold** | **Magnetocaloric effect** | Field change rearranges spins, so the lattice heats or cools | ~2–3 K per tesla in Gd near room temperature |
| **Lift (diamagnetic)** | Diamagnetic levitation | Force ∝ χ B∇B | Needs B∇B of 60 T²/m (pyrolytic graphite), 730 (Bi), 1,360 (water). Small magnets can float graphite flakes; chamber-scale coils cannot. |
| **Lift (the OPH sign)** | Casimir effect | Mode suppression between conductors | Force is real; its gravity-weakening is ~(cell/gap)⁴ |

The **magnetoplasticity** row is the closest documented thing to St. Clair's softening claim. It is spin-gated, not
energy-driven, so it evades the standard "10⁻⁸ eV vs 4.7 eV" rebuttal. His "spikes below 20 MHz" also fall into the right band for
ESR in weak fields: 1.4 MHz at 50 µT, 28 MHz at 1 mT. (Observation, not evidence.)

---

## 3. The module: EM-1, a programmable field around the chamber

### 3.1 Architecture

| Block | What | Why |
|---|---|---|
| **A. Twelve-coil icosahedral array** | 12 coils on the icosahedral directions around the DURAN cylinder. Each is a **contrawound pair with two independent feeds** (R5), so sum and difference modes are separately driven. | Synthesises a programmable field. Twelve currents are twelve degrees of freedom: enough to set the uniform field B₀ (3) and all five first-order gradients (5) independently, with 4 left to trim the next order. The icosahedral layout keeps that control matrix well conditioned (κ = 1.000 for icosa-12 vs 20 for random-12; `magnetometry_by_geometry.html` G3). Each pair's difference mode gives the AB / bucking configuration (VG1) with a sliding null (VG2), so **St. Clair's geometry is one setting of the array, not a separate rig**. |
| **B. RF launcher, 1–300 MHz** | The `--spiral` 12-arm chiral launchers already allowed on the undrilled Borofloat wafers, driven as RF coils; or a removable birdcage resonator inside the cylinder | Delivers resonant RF for ESR gating. Glass is transparent at these frequencies. |
| **C. Linked-loop pulsed toroid** (the existing Handbook candidate) | Ø15–40 mm ferrite toroid at a crucible throat | Pulsed current through any loop that threads it: electroplastic softening, induction welding, plasma reclaim. **"Linkage by design":** fixtures and part features are made as closed loops through the core when a joint must be softened or welded. |
| **D. Segmented ITO electrodes** | The antistatic bleed layer (< 50 nm ITO) on the inner wafer faces, patterned into segments | Electrostatic and dielectrophoretic forces near the faces (DC to MHz), with no new optical obstruction. The same layer bleeds charge when grounded. |
| **E. Sensing** | Fluxgate or Hall probes at the 12 coil stations; one 3-axis probe on a removable in-chamber wand; the existing TMP117 sensors; a quartz witness crystal; optional calorimetric cell | Closed-loop field control and in-chamber calibration (as for the acoustic transfer). The 12-station array is also an icosahedral magnetometer. |

### 3.2 Sizing (DERIVED, copper at 3 A/mm², continuous)

| Target in the work volume | Coil pair radius 150 mm | Radius 200 mm |
|---|---|---|
| Uniform B₀ = 1 mT | 167 A-turns/coil, ~16 W | 222 A-turns, ~29 W |
| B₀ = 10 mT | 1,670 A-turns, ~160 W | 2,220 A-turns, ~285 W |
| B₀ = 30 mT | 5,000 A-turns, ~480 W | 6,700 A-turns, ~855 W |
| Gradient 0.05 T/m | 1,400 A-turns, ~130 W | 2,480 A-turns, ~320 W |
| Gradient 0.1 T/m | 2,790 A-turns, ~270 W | 4,960 A-turns, ~640 W |

**Practical envelope:**
- continuous: B₀ ≤ 10 mT and G ≤ 0.1 T/m, air-cooled to a few hundred watts;
- pulsed or duty-cycled: about 3× higher.

Heat must stay away from the TMP117 budget (≤ 0.1 K drift), so the coils sit outside the cylinder on a thermally isolated frame,
and drive is duty-cycled around acoustic frames.

### 3.3 Resonance addressing (the key new capability; DERIVED, OPEN in chamber)

In a field B(r) = B₀ + G·r, the electron-spin resonance sits at f = 28 GHz/T × |B(r)|. An RF tone f₀ therefore acts only on the
shell where |B| = f₀/(28 GHz/T). Its thickness is Δx ≈ (linewidth)/G:

| Gradient G | Linewidth 0.01 mT | Linewidth 0.1 mT |
|---|---|---|
| 0.05 T/m | 0.2 mm | 2 mm |
| 0.1 T/m | 0.1 mm | 1 mm |
| 0.3 T/m (pulsed) | 0.03 mm | 0.33 mm |

- **3-D voxels** come from switching the gradient direction between pulses, as in MRI slice selection with phase encoding. The
  12-coil array provides all three gradient axes.
- **Operating points:**
  - B₀ ≈ 50 µT–1 mT puts ESR at 1.4–28 MHz (easy RF; matches the magnetoplasticity-in-Earth-field literature);
  - B₀ ≈ 10 mT puts it at 280 MHz.
- **Proton NMR** at the same fields (2 kHz–430 kHz) is a free **diagnostic**: with a prepolarising pulse from the array (tens of
  mT for ~1 s, as in low-field MRI), the chamber can image water-bearing work coarsely with the same hardware.

What addressing selects (each OPEN, with an ordinary control):
1. **Spin-gated plasticity** (magnetoplasticity) of a chosen voxel of a crystal or joint.
2. **Spin-selective chemistry** (radical-pair reactions, magnetic field effects in photochemistry and curing): curing or
   debonding only where the resonance sits, combined with the existing optics.
3. **Heating by resonance absorption** of spin-active inclusions (paramagnetic dopants) placed in the feedstock: frequency-addressed
   heat, the "frequency-selective" route the Handbook lists as long-term.

### 3.4 Stray-field and compatibility budget

- PZT discs and RP2350 boards see ≤ 10 mT. That is harmless to PZT; the boards' magnetics and SMI optics need a check (OPEN).
- The glass and DURAN are non-conductive, so they have no eddy loss and no shielding effect.
- The aluminium frame parts near the coils must be slotted to break eddy loops.
- No iron near the array: it distorts the synthesised field and would add its own magnetisation (also Schauberger's rule).

---

## 4. The St. Clair arms, run inside EM-1

Every arm logs the **grain triple** on one sample: weight on a balance outside the field (sealed cell), a quartz witness, and a
calorimeter. It also logs temperature, current and a Geiger counter. The arm order is blinded by a CRC-committed MCU choice.

| Arm | Array setting | OPH predicts | Ordinary physics predicts | St. Clair predicts |
|---|---|---|---|---|
| SC-A bucking | Difference mode of one or more pairs (AB geometry, null at the sample) | Heavier, ≤ 10⁻¹⁷; nothing measurable | Nothing beyond heating and magnetostriction | Softer, lighter, colder |
| SC-B co-wound | Sum mode, same current and heat | Heavier, ≤ 10⁻¹⁷ | Field forces only | No throat: no effect (his control) |
| SC-C pulsed | Saturable-reactor spikes < 20 MHz in SC-A | As SC-A | Magnetostriction, eddy heating, **possibly magnetoplasticity** in crystals | Threshold softening |
| SC-D ESR-resonant | B₀ ≈ 50 µT plus RF at the ESR line | No grain effect | **Magnetoplastic softening of NaCl or Si microhardness** (literature; replicate first) | — |
| SC-E travelling wave | Pairs phased as a travelling wave (bobbin drive) | No tilt; every region heavier (O-12) | Eddy stirring of conductors | Tilt, lift on one side |
| SC-F mode suppression | A Casimir-type stack (thin conducting layers, sub-µm gaps) on the sample, field off | Lift sign, ~(cell/gap)⁴: unmeasurable unless the cell is not Planck-sized | Nothing measurable | (his "negative energy" over a hull) |
| Uniphics sign arm | A three-orthogonal-toroid drive at fixed current, with a balance next to it | Toward the coil, or nothing | GR: field energy attracts, ~10⁻¹⁴ kg per kJ | — (Uniphics: away from the coil) |

**Decision rules** (frozen per pre-registration):
- A positive needs the effect in the active arm only, blinded, on ≥ 2 runs.
- A grain-type positive needs weight and quartz together (ratio 0.5–2, same sign).
- A positive weight change must show its energy in the calorimeter, or the absence of that energy is itself the finding.

---

## 5. Staging (minimum human time; reusable tools first)

| Stage | Build | Gate | Reusable for |
|---|---|---|---|
| **EM-0 (desk, no chamber)** | One Helmholtz pair + a Maxwell gradient pair + a 1–30 MHz RF coil around a small sample; Vickers or nanoindenter access; quartz + GPS comparator | **Replicate a documented effect first:** ESR-resonant magnetoplastic change of NaCl microhardness. If the literature effect is not reproduced, EM-2 is re-scoped | Calibrated field source, RF chain, hardness metrology |
| **EM-1 (array)** | The 12-coil contrawound array around the DURAN cylinder; fluxgates; field compiler (least-squares currents → target multipole field, same `.holo-eq` style objective) | Mapped field within 1 % of target in the work volume; stray at boards ≤ 10 mT; thermal drift ≤ 0.1 K | Every later EM experiment; magnetometry |
| **EM-2 (addressing)** | RF through the spiral launchers or a birdcage; gradient switching | A resonance shell placed within 1 mm, verified by proton-NMR imaging of a water phantom | Voxel-selective curing, heating and plasticity |
| **EM-3 (St. Clair arms)** | Arms SC-A to SC-F and the Uniphics arm, with the grain triple | Pre-registered per arm | — |
| **Throat toroid (parallel)** | Ø20 mm ferrite toroid + pulse driver at one crucible; a linked test loop | Electroplastic softening vs a temperature-matched resistive control | Matter loop (dissolve, weld, reclaim) |

**Cost estimates** (no quotes):

| Stage | Includes | Estimate |
|---|---|---|
| EM-0 | — | €400–900 (hardness testing outsourced or borrowed) |
| EM-1 | Copper, frame, 12 × 2 H-bridge channels, fluxgates | €1.5–3k |
| EM-2 | RF amplifier (10–50 W, 1–300 MHz), gradient drivers | €0.8–2k |
| EM-3 | Reuses the SC programme items | €1–2k |

---

## 6. Open questions, stated once

1. Does ESR-resonant magnetoplasticity replicate on our bench (EM-0)? It is the hinge for the whole "field selects" idea.
2. What linewidth do real feedstock defects have? This sets the voxel size.
3. Can the coil heat stay inside the 0.1 K budget at useful duty?
4. What sets OPH's effective cell in condensed matter? This decides whether the O-11 lift sign could ever reach bench size. It ties
   to HC-6's missing bare edge tension.
5. Does any St. Clair arm move weight, quartz or heat beyond its control? Only the bench answers this.

## 7. Not in scope

- Large coils pushing or heating matter across the chamber: ruled out (Handbook).
- Any public capability claim before a MEASURED receipt.
- The private testimony behind the programme. It motivates the arms and is not evidence (`research/intake/` only).
