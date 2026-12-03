# Ideas from biology

Animals sense and act with few, cheap and noisy parts. A bat finds an insect with two ears and one voice. The [Desktop Replicator](desktop-replicator.html) is in the same position: twelve piezo discs, {{c:mosquito_smi.total_ommatidia}} lasers and a small microcontroller. This page lists each sensing and computing idea it borrows from biology and how far the idea has got. Biology is a source of engineering patterns here. The machine is not claimed to work as an animal does.

## How far this work has got

Every project result on this page is Simulated or Derived.

- The ideas were first written for an earlier, smaller chamber that is now retired. On 18 November 2026 the sensing models and checks were updated to the present machine: {{c:mosquito_smi.total_ommatidia}} lasers, undrilled plates {{c:desktop_geometry.gap_mm}} mm apart and a glass cylinder that closes the chamber.
- Three acceptance checks cover this page: sensing with sound, the laser ring with the pattern network, and the whole loop from scan to quality check. They were reported as passing on that date. No record of those runs is stored, so the result is a Claim.
- The checks make their test data with the same models that then read it. Passing shows the mathematics agrees with itself, not that a real echo or laser signal will be read correctly ([what each kind of check proves](digital-twin.html#what-each-kind-of-check-proves)). The next step is a test on data made another way, for example by the solid finite-element model.

## Sensing with sound: bats, dolphins and moths

The twelve piezo discs drive the plates and listen on the same wires ([self-sensing](acoustics.html#self-sensing-on-the-same-two-wires)). The animal studies are cited in words because they are not in the project's source catalogue. A specific figure taken from one is labelled Claim.

| Idea | Borrowed from | What it means for the machine | State |
|---|---|---|---|
| Steady tone with short chirps | Bats that hold a constant tone and add brief frequency sweeps (Schnitzler and Denzinger, 2011) | Hold the levitating tones about 95 % of the time and sweep for 5 %. The steady tone reveals motion. The sweep gives distance | Model and check |
| Motion read from a steady tone | The bat's sharply tuned hearing around its own call frequency | A liquid surface that is still setting ripples, which adds faint side tones to the echo. When they vanish, the material has set. This is the proposed quality check after joining | Model and check; the loop check reports a 72 dB change |
| Thickness from echo gaps | The big brown bat, which hears two closely spaced reflections as gaps in the spectrum (Saillant and Simmons, 1993) | Echoes from two surfaces of a small part interfere. The gap spacing gives the thickness without an image | Model and check |
| Direction from a shaped reflector | The folds of a bat's outer ear, which make an echo's spectrum depend on its direction (Zhuang and Müller, 2006) | A passive shaped surface would let a few receivers locate an object in three dimensions | Model only, for the earlier chamber. Not in the present design |
| Sum and difference steering | Dolphin echolocation (Au and Pawloski, 1992) and radar practice | Send two overlapping beams. Their sum shows an object is there. Their difference shows which way it is off centre: a fast correction signal without an image | Model and check |
| Graded coupling layer | The fatty tissue in a dolphin's forehead, which passes sound smoothly into water | A layer of gradually changing stiffness would pass more sound from plate to air than an abrupt surface | Calculation only |
| Thin sound absorber | Moth wing scales, which absorb bat calls in a layer far thinner than a wavelength (Claim: Neil and others, 2020) | A thin resonant layer behind the sources would suppress stray echoes | Calculation only |
| Tap and listen | Many animals; workshop practice | Excite the finished part and time its ring. A crack or poor joint shortens it | Model and check |

## Sensing with light: the compound eye

An insect's eye is thousands of simple units. Each looks in one direction and shares no lens. The laser ring follows that pattern and is nicknamed the mosquito eye. Each of the {{c:mosquito_smi.total_ommatidia}} lasers looks along one line across the chamber and is its own detector. No unit forms an image. Together the line readings narrow down what is in the chamber. The physics and limits are in [Optics and optical metamaterials](optics.html#coherent-self-mixing-optical-readout), and the electronics in [Compute, sensing and control](compute-control.html#laser-readout-electronics).

The beams pass through the glass cylinder to reflector film on its outer face.

## Computing: the insect brain

The network in these rows is Prime, the project's model built on the Cadence library.

| Idea | Borrowed from | What it means for the machine | State |
|---|---|---|---|
| Process at the sensor | The first layers of an insect's eye and antenna, which reduce raw signals before the brain | Each head board turns its own raw samples into a few amplitudes and phases and sends only those on [the bus](compute-control.html#the-bus) | Firmware source passes its tests on a workstation (Simulated) |
| Learning from local signals | Synapses, which change according to the activity at their two ends | The network learns with a rule that uses only the two units a connection joins ([the Cadence network](cadence-memory.html#the-cadence-network)) | Simulated |
| Sparse memory | The insect mushroom body, where only a few percent of cells respond to any one smell (Claim), which keeps memories from blurring together | A bank of units of which about 3 % are active at once stores known shapes and recalls the nearest ([chord memory](cadence-memory.html#chord-memory)) | Code only; no check of its own |
| Looking where it is uncertain | Animals' quick eye and head movements | Choose the next drive pattern to probe where the estimate is least sure | Code; partly covered by the laser-ring check |
| Subtracting your own signal | Animals cancel the sensation caused by their own movement | Subtract the echo expected from the machine's own drive, so only the unexpected part is analysed | Code only |
| Tracking temperature drift | Named after the mosquito's hearing organ | Correct the sound readings as the air warms. A stored calibration falls to a correlation of about 0.63 after 0.5 K (Simulated) | Code only |

## Whole-body patterns: global pacemaker, multi-field gating, and stress sensing (`INS-51`)

Earlier sections borrow from single organs: a bat's ear, an insect's eye, or a cortical wave. Extending the design lens to the coupled whole body highlights six architectural patterns that pair a global physical field ("Heart") with a learned pattern model ("Mind"), while keeping biology strictly as an engineering inspiration (unverified long-range cardiac EM claims and large chamber-spanning coils remain excluded):

| Pattern | Biological anchor (Documented) | What it means for the Replicator | State |
|---|---|---|---|
| **Bidirectional transceiver + global clock** | The heart (~40,000 intrinsic neurons) drives a body-wide pressure rhythm and alternates drive (*systole*) with quiet filling (*diastole*); broadly across visceral organs (not exclusively from the heart), ~80 % of vagus-nerve fibers carry afferent feedback upward, and cardiac-phase sensory modulation is classical physiological coupling (not precognition) | Drive and sense on the exact same piezo ports (`AD7380` impedance readout), split `125 µs` transmit from `500 µs` quiet capture, and lock the chamber to the `150 MHz` `ω/c` frequency clock; keep hardware sync, field phase, adaptive cognitive rhythm and multiscale memory distinct (`INS-52`) | Firmware timing + `AD7380` design; MLX ablation Simulated (`INS-51`) |
| **Graded "inverse cochlea" plate** | The spiral basilar membrane maps frequency continuously to spatial position with zero active switches | Break flat-disc symmetry via a bonded surface kinoform (`--sla`) or graded backing so superposed frequencies address distinct 3D zones without thinning bare glass past its `10 MPa` stress limit | Twin-first study `S-COCH1` queued (Open) |
| **Multi-field AND-gating** | Morphogen and bioelectric gradients overlap coarsely; local matter commits only where multiple fields cross threshold together | Combine coarse high-force acoustics (`M01`), optional compact EM/RF priming (`--spiral` / throat-scale pulsed toroid), and sharp optical lock-in (`M05`) instead of multiplying actuators | Architecture / Rung 2–3 plan (Design decision) |
| **In-situ stress interrogation ("Wolff's law")** | Piezoelectric bone remodels specifically at local mechanical stress concentrations | Pulse low-amplitude `-60 dB` chirps through a consolidating part to locate soft voids or delamination as acoustic impedance syndromes, then route targeted curing only to weak zones | Concept / twin check Open |
| **Toroidal confinement and phase manifolds** | Helical myocardial vortex rings (Torrent-Guasp) and entorhinal `T²` grid-cell maps (Gardner, 2022) | Use `Tⁿ` phase manifolds for wrap-around **phase coordinates** (with explicit amplitude capping, since phase coordinates alone do not bound energy; `INS-52`) and compact dynamic anapoles (`p = i k T`) or space–time toroidal pulses (`pulsed_fields.py`, where topological charge protects only under smooth boundary-preserving perturbations) | `T²⁵⁶` + `pulsed_fields.py` Simulated; `S-ANAP1` Open |
| **Calibration sleep ("sleep/hum")** | Offline sensorimotor replay during sleep keeps a growing body synced to its internal world model | After any module or wafer swap, run an automated broadband chamber sweep (empty or with one calibration sphere) to re-anchor `M(wafer; c, gap)` and update the digital twin | `LM-1` + `SleepConfig` Simulated; bench Open |

**What the Heart + Mind ablation showed (Simulated, Apple M5 MLX).** On 128 held-out 48-step closed-loop acoustic trajectories built on the 27,241-patch solid finite-element model (`holo/heart_mind_toroidal_bench.py`, 22.9 % sensor blackouts, thermal drift, and hidden stress/trap cliffs 1–3 steps ahead):

- **Heart-Only** (924 weights, toroidal phase + afferent load/strain, no cortex) catches impending cliffs (`AUROC 0.963`, 82 % recall at 5 % false positives) but fails 3D tracking (`NRMSE 1.000`).
- **Mind-Only** (40,759 weights, disembodied recurrent cortex) tracks 3D motion (`0.210`, blackout `0.278`) but is blind to physical cliffs (`AUROC 0.463`).
- **Ungrounded Toroid** (`T¹⁶` pacemaker without afferent interoception) actually hurts tracking (`0.282`, blackout `0.377`) because free-running oscillators drift against chamber temperature.
- **Full Heart + Mind** (`T¹⁶` pacemaker grounded by afferent interoception + cortex, 43,777 weights) achieves the lowest 3D tracking error overall (`0.195`) and across sensor blackouts (`0.258`) while holding `0.956` early-cliff AUROC.

*Next step from reactive homeostasis to predictive allostasis (`INS-52`, Open):* In that ablation, pre-cliff shifts appeared inside current internal sensors — proving afferent precursor observability rather than forecasting failures from proposed actions. [Prime as an embodied dynamical system](prime.html#prime-as-an-embodied-dynamical-system-ins-52-design-decision-open) extends this architecture from reactive homeostasis to action-conditioned **allostasis** (`R270`), transverse-contractive multiscale memory (`R268`, `R269`), a persistent body schema, and observability-first active perception (`R272`).

## Ideas that exist only on paper

- **A plate graded like the inner ear (`S-COCH1`).** The inner ear separates tones along its length because its stiffness changes gradually. Testing a bonded spiral or graded-stiffness profile against a flat wafer in the solid finite-element model (gated on `< 10 MPa` glass bending stress) is queued as a twin-first study.
- **Camera-free 3D bead tracking from piezo back-EMF alone (`S-TXRX1`).** Testing whether collocated impedance shifts on the 12 driving piezos clear the `AD7380` noise floor well enough to locate a 1–2 mm sphere without optics is queued in simulation.
- **Compact throat-scale toroidal / anapole EMI isolation (`S-ANAP1`).** Strictly at compact `15–40 mm` throat scale (large `300 mm` chamber coils remain retired/ruled out), comparing a counter-wound anapole geometry against a Helmholtz pair for stray EMI at nearby electronics is queued in simulation.
- **Computing in a physical medium.** The long-term design replaces the digital controller with a medium whose own relaxation performs the network's settling. It is described in the [substrate ladder](cadence-memory.html#long-term-direction-the-substrate-ladder) and has no model.
- **The plate as a reservoir computer.** In reservoir computing a fixed physical system is read out by a small trained layer. The reverberant glass plate is a candidate. It has not been examined.

## What the solid plate model changed

The solid finite-element model of the plates ([Acoustics](acoustics.html#known-limits)) changed the outlook in three ways (Simulated).

1. **Sensing is closer than levitation.** Holding a solid bead is out of reach on the present drive. One tone on the full supply lifts only about 1.2 times the weight of a foam bead. Listening needs far less sound pressure than holding, so a machine that scans and calibrates itself is a nearer goal than one that assembles.
2. **Calibration is a learning problem.** A plate's response cannot be predicted and drifts with temperature. A network trained on five plates fails on a sixth, and one sweep of a single sphere through 343 positions restores it. The calibration sweep is therefore also the network's training data.
3. **The echo is hard to compress.** On the solid model the echo pattern is close to random speckle, so the small form of the pattern network loses accuracy ([Cadence guide](cadence-memory.html#in-the-desktop-replicator)).

## Open questions

| Question | Who answers it |
|---|---|
| Do the sensing checks still pass on data from the solid finite-element model? | Sensing and simulation lanes |
| Can the pattern network learn one plate's response from a calibration sweep and then track temperature? | Simulation, then the assembled machine |
| Is a shaped reflector compatible with the glass cylinder? | Sensing lane and CAD |
| Does the reverberant plate work as a reservoir computer? | Not assigned |
