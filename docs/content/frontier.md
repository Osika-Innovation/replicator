# Frontier claims, in engineering terms

Patents, videos and older literature describe devices that are said to hover, lose weight, soften solids or cool themselves through coils, discs or high voltage. This chapter sorts those claims into physics the Replicator can use and questions it can only test. The aim is to take the claims seriously without letting any of them become a design input before a measurement does.

Three families cover almost everything:

1. **Medium forces.** Real forces that push on air, liquid or plasma. They change apparent weight, not gravity. Documented.
2. **Field-gated material effects.** Real, published changes in how materials flow, harden or cool under fields, sound and current. Documented, with replication that varies by effect.
3. **Sealed-vacuum metrology questions.** Claims that weight, inertia or bond strength change by some route other than the first two. These remain Claims until a sealed, blinded measurement says otherwise.

## Vocabulary

The handbook does not use "anti-gravity", "free energy" or "over-unity". Each names a conclusion before the test. The terms below name the mechanism or the test instead.

| Instead of | Say | Meaning |
|---|---|---|
| Anti-gravity, levitation, field propulsion | **Medium manipulation** or **force-balance suspension** | Buoyancy, acoustic radiation force, electrohydrodynamic (ion-wind) thrust, magnetohydrodynamic J × B force. Gravity and inertial mass are unchanged. |
| Gravity shielding, weight reduction by fields | **Boundary mode conditioning**, tested by **sealed-vacuum metrology** | Whether structures that suppress electromagnetic vacuum modes change measured weight or clock rate, in an evacuated cell where medium forces cannot act. |
| Softening by "energy" | **Field-gated plasticity** | Sound, current or spin resonance lowering the stress needed to move dislocations. |
| Free energy, over-unity | **Open-system energy balance** | Every reservoir and input counted, including heat, chemistry and the drive. |

## 1. Medium forces (Documented)

These forces need a medium. All vanish, or nearly vanish, in hard vacuum, which is what makes them easy to separate from anything else.

| Force | What it does | Typical claim it explains |
|---|---|---|
| **Acoustic radiation force** | A standing sound field holds and moves objects; the Replicator's main hand ([Acoustics](acoustics.html)) | Objects floating in a resonant field |
| **Electrohydrodynamic thrust (ion wind)** | Corona ions drag neutral air between electrodes at high voltage. Thrust scales with corona current. Air breakdown caps the space-charge pressure near ε₀E²/2 ≈ 90 Pa at about 3 MV/m (Derived). | Asymmetric-capacitor "lifters" and the high-voltage lineage of Townsend Brown. Plain asymmetric capacitors tested in vacuum show no comparable thrust (Documented). |
| **Magnetohydrodynamic force** | J × B on a conducting fluid or plasma | Silent water or plasma propulsion |
| **Ponderomotive force** | A non-uniform oscillating field pushes polarisable matter toward weaker or stronger field, in proportion to its polarisability | Plate-and-high-frequency devices that claim "induced gravity" |
| **Ion-acoustic wave** | The slow longitudinal wave of a plasma, speed √(kT_e/m_i): 8,971 m/s at an electron temperature of about 23 eV in N₂⁺ or 0.84 eV in H⁺ (Derived) | Claims of a slow "longitudinal" or "hyperspace" wave near coronas |
| **Vortex-core suction** | Pressure deficit ½ρv² in a swirling flow | Implosion and vortex machines. Core suction and particle sorting have been measured for the double-spiral pipe; separation of particles heavier than water was not reproduced. |
| **Buoyancy** | A body in a denser medium weighs less | Neutral-buoyancy suspension of feedstock |

**Test that separates them from everything else:** run the device in a bell jar at 1 Pa or below, with the load measured from outside. A medium force falls away with the pressure.

## 2. Field-gated material effects (Documented; replication varies)

Several published effects do what "softening" and "cooling" claims describe, by ordinary mechanisms. None supplies bond energy from a weak field. Sound and current supply energy or stress. Magnetic fields act as a gate on spin-dependent steps.

| Effect | Mechanism | Scale and status | Use in the Replicator |
|---|---|---|---|
| **Acoustoplasticity** | Ultrasound lowers the flow stress of metals (first reported by Blaha and Langenecker, 1955) | Large, widely reproduced; used in ultrasonic forming and welding | The chamber already drives ultrasound ([Acoustics](acoustics.html)) |
| **Electroplasticity** | Current pulses through a metal lower its flow stress beyond what Joule heating explains ([Conrad, 2000](https://doi.org/10.1016/S0921-5093(00)00786-3)) | Documented; the share not explained by heating is debated | A pulsed ring coil drives current only around loops that thread it ([Electromagnetic control](electromagnetics.html)) |
| **Magnetoplasticity** | In non-magnetic crystals, a field changes the spin state of electron pairs where dislocations pin on paramagnetic impurities, which changes how strongly they pin. Reported in NaCl, LiF, CsI, KCl, Zn, Al, InSb, ZnS and Si. Reviews: [Crystallography Reports 2003](https://repository.rudn.ru/en/records/article/record/44/), [Physics-Uspekhi 2017](https://ufn.ru/ufn17/ufn17_3/ufn173e.pdf). | Percent-level changes in microhardness and dislocation path. Threshold fields, sensitivity to impurities, irradiation and orientation. Mostly one research tradition; independent replication outside it is not established. | A candidate field-selected softening lever |
| **Resonant magnetoplasticity** | The same effect under electron-spin-resonance conditions: a static field of 26–261 µT (including the Earth's) plus a weak MHz pump. In NaCl, a 1.1–2.2 MHz pump at about 3 µT gives series of softening peaks ([JETP Letters](https://link.springer.com/10.1134/S0021364016170045), [Petrzhik and Alshits](https://pureportal.spbu.ru/en/publications/resonance-magnetoplasticity-in-the-epr-scheme-under-ultralow-magnetic-fields(567cf660-fa95-4458-b824-c432e145abcd)/export.html)). Related reports give 10–15 % microhardness changes 1–3 h after exposure ([arXiv:1903.03013](https://arxiv.org/pdf/1903.03013)). | Published; replication outside the originating groups is Open | **The first electromagnetic bench step:** reproduce it before building anything around it |
| **Magnetocaloric effect** | A field change reorders spins and heats or cools the lattice | About 2–3 K per tesla in gadolinium near room temperature (Documented) | Field-driven local cooling of magnetic inclusions |
| **Spin chemistry** | Weak fields change the yields of radical-pair reactions | Documented in photochemistry | Spin-selective curing or debonding at a resonance shell |

**Design consequence.** Combined with resonance addressing (a field gradient plus a tuned RF tone acting only in a chosen shell), these effects give the Replicator a way to *select* where a material change happens without focusing energy there. Sound pushes, light heats, and the field selects ([Electromagnetic control](electromagnetics.html)).

## 3. Sealed-vacuum metrology questions (Claim or Open)

Some claims go beyond the first two families. They say that a coil geometry, a rotating superconductor or a plate driven at high voltage changes weight, inertia or bond strength directly. The handbook records them as Claims and specifies how each would be tested.

| Claim (source) | Ordinary physics it contains | Status | Decisive test |
|---|---|---|---|
| Bucking ring coils soften solids, reduce weight and cool their axis (St. Clair patent applications, e.g. US 2003/0197093, US 2006/0180473; never granted) | Aharonov–Bohm geometry: field confined, vector potential outside ([Tonomura et al., 1986](https://doi.org/10.1103/PhysRevLett.56.792)); an induction cell; magnetostrictive ring modes | Claim. The published derivations contain arithmetic and unit errors; the geometry is real. | Bucking vs co-wound arm at equal current and heat. Sample in a sealed cell, weighed from outside the field, with a quartz witness and a calorimeter. Blinded arm order. |
| Plate-and-disc devices hover at high voltage and frequency | Ion wind, ponderomotive force, ion-acoustic waves, rotor airflow; together ≤ about 80 gram-force at 200 W in air (Derived) | Claim; reports are video only | The full device in a bell jar at ≤ 1 Pa, on a load cell |
| Rotating superconductors produce anomalous gravity-like fields | Gravitomagnetism exists but is tiny (measured by Gravity Probe B and LAGEOS) | Early claims were not reproduced; a later anomaly was traced to an artifact | None planned |
| A coil "writes" a local gravitational field through its energy density | Field energy gravitates as E/c²: about 10⁻¹⁴ kg per kilojoule stored | Claim. It predicts a push away from the coil; general relativity predicts a tiny pull toward it. | The sign of any force on a balance beside a driven coil, at fixed current |
| Vacuum (zero-point) energy can be extracted | Casimir forces are real ([Lamoreaux, 1997](https://doi.org/10.1103/PhysRevLett.78.5)). Static cycles return zero net work. Near-field thermophotovoltaics beat the far-field limit across nanometre gaps (Documented) using heat, not the vacuum. | Static extraction: Claim with a known null. Near-field heat transfer: Documented. | A calorimeter that accounts for every reservoir |

**What the project's own model says (Simulated, Derived).** The Replicator's physics framework ([OPH](oph.html)) was used to model the vacuum as a lattice medium and to ask which of these routes could change local weight at all. The results:

- **Adding energy never lightens.** In that model, any energy added to the vacuum compresses the medium and strengthens local gravity. That covers fields, field-free vector potentials, heat and any drive, including asymmetric travelling waves. The medium's energy scales as one over its edge length, so the weighted edge tension equals minus the energy in every state (Derived). Field energy is never below the field-free ground energy (Simulated and Derived).
- **Removing vacuum energy is the only route with the opposite sign.** Conducting plates that suppress vacuum modes between them relax the medium in the gap (Simulated). This is the effect that "boundary mode conditioning" refers to.
- **That effect is unmeasurably small with Planck-sized cells.** Its size scales as (cell size ÷ gap)⁴, which is negligible at any buildable gap if the cell is Planck-sized. Whether engineered layered or aperiodic structures change that scale is an Open research question, not a design input.

## How a claim becomes engineering

A claim earns a design role only through a measurement. A published null, or a failed replication, is weighed by four questions:

1. **Recipe.** Did the test match every variable the original says matters (materials, layering, drive, ramp rate, temperature)? If not, list what was missing and reopen.
2. **Sensitivity.** Did it state the smallest effect it could have seen?
3. **Conduct.** Was it run blinded or pre-registered?
4. **Completion.** Was the work finished, or abandoned midway? An abandoned thread is open, not refuted.

The project's own tests follow the same discipline:

- **Pre-register** the observable, the predicted sign and size, the controls and the falsifier before switch-on.
- **Measure the readout triple on one sample:** weight from outside the field, a quartz witness, and heat.
- **Report a null at its sensitivity.** It then closes the claim for that drive range.

Related: [Electromagnetic control](electromagnetics.html), [Research library](research.html), [Evidence](evidence.html) and [OPH](oph.html).
