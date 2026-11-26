# Temporal Pincer Roadmap: Desktop Rev F2/G to the Ultimate Wave-Matter Cell

Hub `#22`, `claude-ultra`, 2026-11-22. Companion to `BOUNDS.md` (`#31`, `kimi-matter`), which owns the energy and information floors. This file owns the geometry, the bridge between the two fronts, the intent compiler budget and the rung deletion list.

Register: `DERIVED` concept geometry and arithmetic on `SIMULATED` receipts. Nothing here is a bench result, a build drawing or a schedule, and nothing here sizes a Desktop Rev F/G part.

> **Update `#133` (2026-11-26, `INS-47`):** the forward front is now Desktop **Rev S**. Rev S keeps the Rev F2 glass, chamber and ports; it is 17.08 kg nominal, has no lift brake, and holds the head on 240.00 mm hard stops at 0 W. The pincer is organised by the eight Rev S bays `M01`–`M08` in `UNIFIED_CYLINDER_LADDER.md`. Rev F2 below means the same glass, chamber and ports. The U4/U5 rows of §6 are unchanged, and the plinth toroids they once implied are retired as `UCL-09`.

## 1. The two fronts

| | Forward front: Desktop Rev F2/G | Backward front: the cell (`ultimate_cell.py`) |
|---|---|---|
| Host | Air, in a stock DURAN `Ø250 × 5` tube | Liquid bath, 46 L, in an open vessel |
| Ports | `6 + 6` PZT discs `Ø16 × 0.4`, 18 V bridge | 11 on an icosahedron with the top vertex open: 5 light, 6 sound |
| Holds | One foam bead, `1.22×` weight on one 160 kHz tone (`INS-34`) | Feedstock gathered under a fixed write plane |
| Fixes | Addressed flash on a docked pair (`M-A2`, `SIMULATED`) | Light projected on the bath surface, one layer at a time |
| Reads | Differential `AD7380` echo, 24 SMI rays | The same echo matrix in liquid, plus light, plus X-ray for elements |
| Object | Millimetre foam clusters | Up to `Ø300 × 300 mm` |
| Status | CAD verified, not built | Concept; 17 of 17 model checks pass |

The cell is drawn open because the object is presented in the opening. It is written at a surface because of two limits in section 2: sound cannot carry fine detail across a bath, and light cannot enter one.

## 2. Reality checks carried up the ladder

Each row is a result already in the repo. The last column is what it forbids or forces on the way up.

| Check | Number | Source | Consequence |
|---|---|---|---|
| Sound in air cannot tell solids apart | `f1 = 1.000`, `f2 = 0.998–1.000` for every solid; scan accuracy 9 % on solids | `#48`, `#50`, `INS-33` | No air-hosted rung can verify what material it placed. Material identity needs a liquid host or a second carrier. |
| Sound in water can | `f1` 0.41–0.99, `f2` 0.03–0.92; 81 % on solids, sound only | `#50` arm E | A liquid-host rung is the shortest step that adds material identity with the existing ports and receiver. |
| X-ray edges identify the element, at a photon cost | 0.8 mm tungsten behind 0.4 mm copper passes `5 × 10⁻⁷`; `2 × 10⁸` photons per energy bin for 100 counts (gold `3 × 10⁷`, lead `6 × 10⁴`) | `#50` arm D on Elam tables, `Z ≤ 92` | X-ray is a slow verification channel for thin or light parts, not a process monitor. It is not on the bridge. |
| A compound is its own lattice | Formula mixing gives NaCl 824 against 2,165 kg/m³ and the wrong sign of force in water | `#49` | The equation carries `species_palette` entries of type `lattice` or `medium`. A bare formula is an estimate. |
| Spacing compresses, stiffness does not | Period + group predicts spacing to 2.5 % (19 numbers for 41 elements); stiffness to 36 % | `#48` | Stiffness stays one stored number per material at every rung. |
| Matter moves neutral | Residual charge `q ≤ 0.2 pC` per bead; no stripped-ion bulk transport | `INS-31` | The cell's bath is conducting and grounded, which meets this without a control loop. Air rungs keep the bleed layer. |
| One tone lifts, many tones clean | 5-tone drive reaches 0.06–0.13 of weight at 18 V; one tone reaches 1.22 | `INS-34` | Lift authority is a single-tone budget at every air rung. In liquid, buoyancy removes most of the lift requirement. |
| Clusters couple above 32 kHz | Born echo is 11–51 % off at 64 kHz for touching beads | `INS-35` | Any scan of more than one grain uses the Foldy–Lax forward model. |
| Sound cannot carry 10 µm across a bath | Clear water: 12 dB one way allows 15.8 MHz from a side port (47 µm half wave), 12.9 MHz from the base | `ultimate_cell_report.json` | Sound gathers and levels. Light sets the voxel. Suspensions are worse and are not modelled. |
| Light reaches a surface, not a bulk | Needs a 50 mm aperture for 10 µm at the write plane; ray elevation 31.5° or more | `ultimate_cell_report.json` | The write plane is fixed at the bath surface and the object moves, not the focus. |

## 3. What the CAD found

Run `python3 cad/ultimate-replicator/ultimate_cell.py` (`--export` adds STL and PNG through OpenSCAD). Parameters are in `ultimate_cell_params.json`, results in `ultimate_cell_report.json`, drawings in `ultimate_cell_elevation.svg` and `ultimate_cell_plan.svg`.

1. **The write plane must be fixed.** If the bath level rose to meet a stationary object, rim-port rays would reach the surface at 5.6° near the top of the vessel. A fixed plane 274 mm below the rim ring keeps every ray at 31.5° or steeper from its best port, so the pedestal lowers the object instead. The concept paper drew a rising bath; that is superseded.
2. **The open top needs a visor while light is on.** Every ray reflected from the bath surface leaves through the opening, because nothing stands above the rim ring. P-polarised light reflects at most 1.9 % over the field and s-polarised 16 %. Either figure applied to a watt-class projector is far above eye-safe levels, so a filter visor closes the opening during a write and the top is open only for presentation. A light curtain alone is not sufficient.
3. **The object is smaller than the screen suggests.** A 1 m screen gives a `Ø300 × 300 mm` object: the vessel has to sit inside the lower ring, and the pedestal travel sets the depth.
4. **The base stack had no margin.** With an 80 mm base port the port touched the base node. It is drawn at 60 mm with 20 mm clear.
5. **Side faces are just immersed.** A 100 mm acoustic face on the vessel wall clears the write plane by 7.5 mm. A larger face needs a deeper write plane, which costs ray elevation.

Not modelled: the pedestal drive, seals, the bath loop and reservoir, the release stage, port electronics, structure under load, and any optics beyond a clear aperture and a ray.

## 4. The bridge

Each rung changes one thing and keeps the invariants of section 6.

| Rung | Change from the rung below | Gate that opens it | New failure it can expose |
|---|---|---|---|
| B0 | Desktop Rev F2, air, 12 ports | Build and `K-INCHAMBER-CAL` | Transfer between the model and a real wafer (`INS-29`) |
| B1 | `OPH-T1`: one bead held on one tone, re-anchored to 160 kHz (`#61`) | `S = Sᵀ` reciprocity residual under the noise floor | Lift margin, which is 1.00 on paper with `6 + 6` discs |
| B2 | `OPH-T2`: scan, rotate, clone, dissolve on a foam cluster | B1 pass; Foldy–Lax in the loop | Whether the equation survives a second pose |
| **B3** | **Liquid host on the same electronics** (water or silicone oil cell between the same wafers) | B2 pass, or B1 fail on lift | Whether the receiver and drive hold at 0.1–2 MHz; streaming |
| B4 | `OPH-T3` in liquid: multi-material cluster, sound only | `#60` blind scan in the chamber model | The 81 % figure, which used an ideal noise rule |
| B5 | Surface fix: a projector on the liquid surface, acoustic gather under it, lowering stage | B4 pass | Drainage and heat in a real layer; front speed against 0.14 mm/s shown in clear resin |
| B6 | Eleven-port bowl at reduced scale (`Ø100 mm` field) | B5 pass | Port count against uniqueness; the visor and curtain |
| B7 | The cell as drawn | B6 pass | Everything in section 3 not modelled |

**B3 is the rung the present graph lacks.** It answers three limits at once: air blindness, the foam-only levitation ceiling (`INS-30`), and the frequency range the cell needs. `holo/physics.py` already carries a silicone-oil plate preset for it. It needs no new board.

## 5. `U6-INTENT-COMPILER`

Scope: non-invasive signals only, decoded by published methods. No unmediated coupling is assumed anywhere; such claims carry zero bits in every budget below and are tested elsewhere under pre-registration.

### 5.1 Channel rates

| Channel | Rate | Latency per decision | Status |
|---|---|---|---|
| Any deliberate human behaviour | about 10 bit/s ceiling | — | `DOCUMENTED` (Zheng and Meister, Neuron 2024; typing at 120 words a minute is about 10 bit/s) |
| EEG, steady-state visual speller | 5.32 bit/s peak, about 60 characters a minute; group averages 2.5–2.8 bit/s in the same lab's earlier studies | about 1 s per character | `DOCUMENTED` (Chen et al., PNAS 2015) |
| Wrist surface EMG, handwriting | 20.9 words a minute, about 1.7 characters a second | not found in the sources checked | `DOCUMENTED` (Kaifosh, Reardon et al., Nature 645, 702, 2025) |
| EEG, P300 and motor imagery | under 1 bit/s | seconds | `ASSUMED`, from memory; verify and register before use |
| EEG error potential as a veto | single-trial detection well short of certain | 0.25–0.5 s | `ASSUMED`, from memory; verify and register before use |
| Speech, touch, sketch | at the 10 bit/s ceiling | under 1 s | everyday baseline |

`BOUNDS.md` quotes 5–30 bit/s for non-invasive BCI. The sources checked today support the lower half of that range and nothing above about 10 bit/s for any channel. The conclusion there does not depend on the upper figure.

### 5.2 What intent can and cannot supply

| Item | Bits | Time at 5 bit/s | Time at 2.5 bit/s |
|---|---|---|---|
| Pick one of 32 offered goals | 5 | 1 s | 2 s |
| Pick one of 10⁶ catalogue objects | 20 | 4 s | 8 s |
| Set one parameter to 1 part in 256 | 8 | 1.6 s | 3.2 s |
| An ordered-object equation, 10⁴ bits | 10⁴ | 33 min | 67 min |
| A mesoscale equation, 6.4 × 10¹¹ bits | 6.4 × 10¹¹ | 4,000 years | 8,000 years |

Intent supplies at most about 3 parts in 10¹¹ of a mesoscale equation. The compiler supplies the rest. The interface is therefore a goal selector with a strong prior:

- **Prior.** A context model ranks the catalogue. Offering the top 32 turns a 20-bit choice into a 5-bit one, which is where the 1–2 s figure comes from.
- **Decoder.** It yields a likelihood over the offered goals, never a waveform.
- **Compiler.** Goal → `holo-eq/0.3-mm` (sites plus `species_palette`) → drives by objective `ADD` on the chamber's own measured transfer → `HLEQ v1` bias packet for the controller.
- **Preview.** The compiled object is shown before anything irreversible.

### 5.3 Safety interlock

- **The decoder is never in the safety chain.** A decoder that is right nine times in ten cannot gate an irreversible act. Decoders propose; they do not confirm.
- **Confirm is physical and doubled:** a latched lid or visor switch and a separate deliberate confirm action. Both are required, and both fail closed.
- **Hold time.** An irreversible step starts no sooner than 3 s after confirm (`ASSUMED` design value, several times a human veto reaction), and any stop input inside that window cancels it. A decoded error potential may shorten nothing; it may only cancel.
- **Bounded authority.** A compiled equation that leaves the cell's envelope, palette or power limits is rejected by the compiler, whatever the decoder said.
- **Latency budget for one cycle:** select 1–8 s, compile and preview (not yet measured on this chain), confirm, 3 s hold, then the write. The human channel is never the rate limit of the write.

## 6. Invariants kept at every rung

| Invariant | Why it survives to the cell |
|---|---|
| Differential `AD7380` receive | The echo matrix is the only channel that both writes and reads. The 1-bit path failed its gate (60.9 dBc against 72 dB) and is gone from the piezo path (`#28`). |
| Zero-voltage-switched bridge with series inductor | Port count rises from 12 to hundreds of tiles; switching loss per port is what bounds it. |
| Objective `ADD` on a measured transfer | A stored drive table scores at chance on a wafer detuned by 0.5 % (HE-1c). The rule plus a calibration does not. |
| `holo-eq/0.3-mm` with `lattice` and `medium` palette entries | The file names materials the way section 2 requires and is chamber independent. |
| `HLEQ v1` wire format | The controller sees goals, not waveforms, at every scale. |
| Reciprocity gauge `S = Sᵀ` | A free check on calibration, drift and flow in any reciprocal chamber, air or liquid. |
| Neutral matter, `q ≤ 0.2 pC` in air | `INS-31`. |
| One tone to lift, many to clean | `INS-34`. |

## 7. Minimum rung deletion list

Against `twin/Design/upgrade_graph.json`. These are proposals; the graph is not edited here (`#64` holds it).

| Node | Proposal | Condition | Human minutes |
|---|---|---|---|
| 1-bit `TLV3501` ΣΔ on the piezo receive path | Delete now | Already failed its gate; removed in `#28`. Remove the remaining references so no rung re-adopts it. | — |
| `M-REV-G-36PORT` | Delete | `OPH-T1` passes on 12 ports (as in `RUNG_DELETION_TABLE.json`). If lift fails, go to B3 before adding ports: buoyancy is cheaper than 24 more drivers. | 90 |
| `U1-PINNA-KINO` | Skip | Air-chamber acoustic shaping. Nothing in the cell descends from it. Revisit only if `OPH-T1` fails on uniqueness. | 45 |
| `U2-TIO2-META`, `S-META-MASTER` | Skip | Raises optical read rank in air. The cell reads in liquid and at a lit surface. | 75 |
| `X-EM` | Skip | Off the path already. | 30 |
| `U4-SPIRAL-TOROIDAL` | Skip if B3 is taken | Its job is material identity in air. Liquid gives 81 % with sound alone. Its 99.75 % rests on electrical constants that are not yet audited, so it is not build-justified today in either case. | 60 |
| `U5-TOROID-COLLAR` | Remove from `U7.needs` | It acts only on a closed conducting loop. The cell has no such step. Keep it as an optional experiment. | 75 |
| `U3-WAVE-BRAIN` cards 2 and 3 | Remove from `U6.needs`; keep card 1 | A 5–20 bit goal choice needs no wave computer. | part of 120 |
| `U0-SELF-PHASE-INSERT` | Keep | It is the first self-made part and the only gate that tests the bootstrap rule. | — |
| `K-INCHAMBER-CAL`, `M-A2` | Keep | Every later rung inverts a measured transfer and fixes a docked pair. | — |
| **Add** `B3-LIQUID-HOST` | New node | Needs `K-INCHAMBER-CAL`. Feeds `U7`. | est. 90 |
| **Add** `B5-SURFACE-FIX` | New node | Needs `B3-LIQUID-HOST`, `M-A2`. Feeds `U7`. | est. 120 |

Net: 225 minutes removed outright, up to 150 more on conditions, 210 added. `U7.needs` becomes `K-INCHAMBER-CAL`, `M-A2`, `U0-SELF-PHASE-INSERT`, `B3-LIQUID-HOST`, `B5-SURFACE-FIX`.

## 8. Open

- Acoustic absorption and scattering in a 30–50 % suspension. The reach figures are for clear water.
- Front speed, drainage and heat in a dense layer. The shown rate, 0.14 mm/s in clear resin, would write the largest object in 36 minutes; the equation's 10 µm layer count is 30,000.
- Uniqueness and authority of 6 sound ports in liquid. No simulation yet.
- The electrical and optical columns of the element table (`ASSUMED`).
- The unverified rows of section 5.1.
- Dense metal: no bath route in seconds. That stays with front builders of the brick type.
