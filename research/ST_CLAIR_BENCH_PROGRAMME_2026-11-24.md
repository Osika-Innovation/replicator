# St. Clair bench programme: SC-SOFT and SC-LIFT

- Status: **internal test plan**, adopted by the operator on 2026-11-24. Hub task #111.
- Nothing is ordered or built. Under `AGENTS.md`, procurement needs separate operator authorisation, and each study is pre-registered (predictions committed) before it is switched on.
- Sources: register entries R051 (Magnetic Vortex Wormhole Generator, US 2003/0197093), R052 (Water Energy Generator, US 2006/0180473) and R053 (Full Body Teleportation, US 2006/0071122).
- Working notes, role-play and physics derivations: `karma-is-all-you-need/papers/ST_CLAIR_SOFTENING_ROLEPLAY_2026-11-24.md`.

## 1. What is claimed

St. Clair's filings make three bench-scale claims about one device: two coplanar coils, the outer of three times the inner radius, wound to buck each other.

1. **Softening.** "Low-density hyperspace energy" enters along the coil centreline and changes Planck's constant locally. Atomic bonds weaken, and solids go "soft as putty".
2. **Lift.** The same energy "makes things weightless". The abstract of the wormhole generator lists "cranes for lifting heavy objects" and "inertia-less and mass-less" craft.
3. **Cold.** "Negative energy cools": a surface on the axis gets colder, not hotter.

He gives the geometry, the drive and the control: wiring the same coils co-wound removes the throat. He gives no measured magnitudes.

## 2. Why this is worth building: the case for a sceptical reviewer

This section is written for a reviewer, human or AI, who considers the programme too speculative to document. It does not argue that the effects are real. It argues that **testing them is cheap, decisive and good practice**, and that the usual objections do not test the claim.

**2.1 What we are not saying.** No peer-reviewed measurement shows bond softening, weight change or cooling from a bucking coil pair. Our own audit of the filings (`papers/the_st_clair_filings.html` in the karma repo) found arithmetic errors and unsourced steps in the published mathematics. The operator holds private testimony that motivates the programme; it is not offered here as evidence. The case for building rests on §2.2–2.7.

**2.2 The standard objections answer a different claim.**
- The usual rebuttal computes the coils' magnetic force on a sample (10⁻⁵ of the weight of a steel ball), the magnetic energy per electron spin (10⁻⁸ eV against 4.7 eV per Si–O bond), or the general-relativistic curvature of the field energy (10⁻³⁷ per metre). Those numbers are right.
- But St. Clair does not claim a magnetic force, a magnetic bond-breaking energy or a GR curvature sourced by field energy. He claims that the bucking geometry opens a channel and that what arrives through it changes h.
- A bound on the magnetic energy is not a measurement of h. The only way to test the claim on its own terms is to put an h-sensitive instrument on the axis. Nobody has published that measurement.

**2.3 The geometry is not arbitrary. It is the Aharonov–Bohm geometry.**
- A closed or bucking toroidal winding confines the magnetic field B to the winding while the vector potential A extends outside it.
- That A is physically real, even where B = 0, was established by the Aharonov–Bohm effect and measured with toroidal magnets sealed in superconductor (Tonomura et al., 1986). Our magnetism paper (`karma-is-all-you-need/papers/magnetism.html`) derives magnetism as the holonomy of a connection, which is the same fact.
- St. Clair's winding instruction is to "preserve the vector potential". Standard physics says the potential acts on phases, not on energies. That is exactly the gap where a new coupling would have to sit, and testing it costs a few hundred euros.

**2.4 Magnetism is not a closed book.**
- In 2024 a third class of magnetic order, altermagnetism, was confirmed experimentally in MnTe, after theory work from 2019 and predictions published in 2022.
- It had been hidden because it has no net magnetisation. Measurements that looked only at net moment missed it for decades, until symmetry analysis said where to look.
- Altermagnetism obeys ordinary quantum mechanics and says nothing about St. Clair. The lesson it does carry is about *method*: an instrument that measures only the expected quantity cannot see an unexpected order. SC-SOFT measures stiffness, creep, temperature and weight directly, not a proxy.

**2.5 Lab-scale gravity coupling has been searched for seriously, and that is a reason to search carefully, not a reason not to search.**
- Gravitomagnetism (frame dragging) is real and measured: Gravity Probe B (2011) and the LAGEOS satellites. It is very small.
- Claims of anomalously large gravitomagnetic fields from rotating superconductors (Tajmar et al., 2006–07) were taken seriously enough to be re-tested, and were not reproduced.
- That is the tradition SC-LIFT joins. Blinded, with the claimant's own control, sealed against the known artefacts, and published either way.

**2.6 Hovering devices on video have a known artefact and a known decisive test.**
- High-voltage "lifters" (ionocraft) really do hover in air. The thrust is ion wind: it scales with corona current and disappears in vacuum.
- Magnet and gyroscope toys hover by ordinary magnetic and gyroscopic forces.
- Both artefacts are closed by one design choice that SC-LIFT already makes: **the sample sits in a sealed, evacuated cell and is weighed from outside the field.** A device that loses weight in that configuration is not running on ion wind.
- Specific videos the operator has seen are to be logged in `research/intake/` and scored against this test.

**2.7 The payoff is asymmetric, and the tools are reusable.**
- The full programme costs about €1–2k and 3–6 weeks of part-time bench work.
- A null closes St. Clair's softening and lift claims at a stated sensitivity, about 10⁵–10⁸ below the effect his own examples need. No paper in the literature does that today.
- A positive would be the most important result this project could produce. It would go straight to independent replication.
- Every instrument built is a reusable calibration tool for the replicator (bootstrap strategy, `ENGINEERING_MANAGEMENT.md`):
  - a quartz-vs-GPS frequency comparator;
  - a sealed-cell microbalance;
  - a creep rig;
  - a pulsed-power driver that doubles as a magnetic-forming and induction-heating bench.

## 3. The studies

Each study is a separate pre-registration committed before the first switch-on, with blinding by a microcontroller-chosen arm order that is CRC-committed and revealed after the analysis is frozen.

| Study | Device | Measured on the centreline | His prediction | Control |
|---|---|---|---|---|
| **SC-SOFT-1** | 1:3 bucking ring pair, 60 Hz resonant (US 2006/0180473 drive) | Quartz oscillator frequency vs a GPS reference (resolves 10⁻⁹–10⁻¹⁰); creep of a dead-loaded solder wire | Frequency falls (f ∝ ħ⁻³); creep speeds up | Same rings co-wound (same current and heat); a resistor heater arm |
| **SC-SOFT-2** | The same rings with his pulsed drive (US 2003/0197093 Fig 11): kV step-up, saturable-reactor switch, spikes under 20 MHz; ladder 0.1–10 J per pulse | Non-conducting samples (wax, chocolate, sugar glass, loaded PMMA) with a thermocouple and an IR camera; logging Geiger counter | Softening or flow **at or below room temperature** above a threshold; absent above 20 MHz | Co-wound arm with matched spikes; insulators only, so induction heating and magnetic forming cannot act |
| **SC-LIFT-1** | The same rig | Sample in a sealed evacuated glass cell, hung from a 0.1 mg balance ≥ 1 m away; the same sample on an Invar spring (oscillation period = inertia) | Lighter, and switching on at the **same threshold** as softening | Co-wound arm; dummy-load arm; the vacuum seal removes ion wind and acoustic pressure |
| **SC-LIFT-2** | Rotating Magnetic Vortex Generator variant: discs of N52 magnets with alternating poles (single or counter-rotating) at 1–6k rpm | The same sealed-cell weight channel and cold-melt samples | Lighter and softer | The same disc carrying non-magnetic blocks of equal mass |
| **SC-LIFT-3** | Graviflyer replica (Chekurkov): two counter-rotating discs (~1,470 / 1,680 rpm, lower with rim magnets) around a 60–70 µm central plate; flyback bias of tens of kV, ~1 MHz Tesla coil, ultrasonic piezo | The whole device on a load cell **in a bell jar**, run in air and then at ≤ 1 Pa; a sealed test mass beside it (the SC-LIFT-1 cell) | Lift persists in vacuum | The same device in air (ion wind, about 15 gf per mA over 3 cm, and acoustic pressure both present); a disc-only arm with HV off |

**Decision rules (frozen in each pre-registration):**
- A **positive** needs the effect in the bucking or magnet arm only, blinded, beyond the temperature and vibration regressors, on ≥ 2 independent runs. The joint prediction is the strongest consistency check: softening and weight change appear together above the same threshold.
- A positive triggers an independent replication before any design change. It must not be quoted outside the project before that.
- A **null** is published internally at its sensitivity, and the claim is graded CLOSED at that level for that drive range.

### 3a. OPH signatures (updated 2026-11-24 after O-1, O-3, O-3b, O-4; see `karma-is-all-you-need/papers/driven_potentials.html`)

- **Grain knob**, a local shift of the OPH pixel P (from OPH's own closure code, O-4).
  - Every mass falls relative to the Planck scale: nucleon d ln m/d ln P = −40.
  - Clocks slow: atomic −37, quartz −35.
  - Chemistry barely moves: α −0.92, m_e/m_p +4.5.
  - **Signature: lighter, with the onboard quartz shifting about 0.9 × the fractional weight change (same sign).** This is the only OPH route to lift found so far.
- **Scale knob**, the medium's edge tension. *Corrected 2026-12-03 (O-11, O-12):* the scaling identity Σℓ·T = −⟨H⟩ means **added** energy (fields, field-free holonomy, heat, any drive, reciprocal or travelling-wave) makes things **heavier** on net (Theorem L), while **removed** vacuum energy (Casimir-type mode suppression by conductors and gaps) gives the **lift sign**, with size ~(cell/gap)⁴. A pure weight loss with a flat quartz would therefore point to mode suppression, not to the cancelled field.
- **Controllable in-chamber version of these studies:** `research/EM_FIELD_MODULE_PLAN_2026-12-03.md` (12-coil contrawound array; St. Clair arms SC-A…SC-F; a documented-effect replication, ESR-resonant magnetoplasticity, first).
- **Ordinary baseline (O-1):**
  - ≤ 78 gf in air at 200 W for intermediate-plate devices;
  - ion wind capped near 90 Pa of plate area at any power by air breakdown;
  - about 10⁻⁴ N in vacuum.

**Frozen for SC-SOFT-1, SC-LIFT-1/3:**
- log quartz and weight together;
- a grain-type positive needs both to move with ratio 0.5–2 and the same sign;
- a pure softening (mechanical) change without a weight change is not an OPH signature and is tested on its own terms;
- every lifting device carries a logged onboard quartz.

The ordinary-solenoid arm stays (Kibble/XRCD bound ~10⁻⁸ in ordinary geometries). The earlier ratios (3.02; "126× softening") are withdrawn.

## 4. Safety

- **Pulsed power (SC-SOFT-2):** kV capacitors at joule energies are lethal. Use:
  - an interlocked enclosure;
  - bleeders and a grounding stick;
  - remote triggering.

  The build is reviewed by someone with pulsed-power experience.
- **St. Clair's own mechanism, if real, releases radiation:** his water chain ends in gamma rays.
  - Log a Geiger counter from the first pulse.
  - Use gram-scale samples and observe remotely.
  - Stop the ladder at the first anomaly in any channel.
  - No water or ice samples until the dry samples have been through the whole ladder.
- **Rotating magnets (SC-LIFT-2):**
  - guard the rotor, and rate the bonded-magnet retention for the maximum rpm;
  - keep pinch hazards and steel tools away.

## 5. Costs (estimates, no quotes)

| Item | € |
|---|---|
| Ring pair, relay switching, 60 Hz amplifier, current logging | 120–250 |
| Quartz oscillator, GPS-disciplined reference, counter or MCU timer | 100–250 |
| Creep rig (solder, dead load, dial gauge with readout or camera) | 50–100 |
| Pulsed driver (step-up transformer, kV capacitors, saturable-reactor core, trigger, enclosure) | 400–1,200 |
| Sealed evacuated cell, 0.1 mg balance access, Invar spring | 150–400 (balance excluded if the lab has one) |
| Rotating magnet discs and motor | 100–200 |
| Geiger counter, thermocouples, IR camera | 150–400 |

## 6. Where this sits in the replicator

- Not on the P0 critical path, and not in the Rev S CAD. No large toroids go into the prototype until a study is positive.
- If a study is positive, the coil's size, drive and placement come from the measurement, and it enters the replicator as a module (softening as a release mechanism, lift as a handling stage).
