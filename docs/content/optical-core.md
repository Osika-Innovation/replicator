# Optical compute core and Prime

<div class="lead">The Replicator's long-term controller is meant to compute with light: a ring of laser diodes, a phase-change weight mesh and a holographic crystal store, with a digital checker that never leaves. Prime-Core, the spatial member of the Prime models, was designed from the start so that it could one day run on that hardware. This page puts the optical core and its link to Prime in one place: what the earlier optical-computer studies found, which design rules of Prime come from the optics, what the optical twin shows, and what is still only a plan.</div>

<div class="callout note"><strong>Status.</strong> No optical core has been built or measured. Everything below is a calculation (Derived), a project model run on a workstation (Simulated), published work by others (Documented), a choice the project has made (Design decision), untested (Open) or asserted without support (Claim). The optical core occupies the reserved <code>Card 3</code> slot in the compute bay; the machine runs without it.</div>

## The parts, in one table

| Part | What it is | Where it sits | State |
|---|---|---|---|
| **Optical Heart** | A ring of 12 laser diodes coupled through a shared cavity, run near the point where they start to lase. It keeps phase, timing and context | `Card 3` in bay `M03` ([compute and control](compute-control.html)) | Twin Simulated; bench Open |
| **Optical Mind** | A mesh of reciprocal couplers whose weights are set in a phase-change film (`Sb₂S₃`), closed into a loop that shrinks errors on every pass | `Card 3` | Component physics Documented; composed card Open |
| **Optical store** | An iron-doped lithium niobate crystal (`K-1`) holding weight tables and chords as volume holograms, and acting as a phase-conjugate mirror | Bay `M04` | Material Documented; project store Open |
| **Digital checker** | The permanent exact verifier (`Piece D`) on the FPGA card. Every optical answer passes through it before anything moves | `Card 2A` | Design decision |
| **Prime-Core** | The 25-million-weight settling model trained on the workstation ([Prime](prime.html)). It is the only Prime member meant to move to light | Workstation today | Simulated |
| **Optical twin** | A software copy of the optical card's flaws, wrapped around Prime-Core: 5-bit weights, phase jitter, photon noise, a saturable threshold | `holo/prime_core.py` | Simulated |

## Why Prime-Core is shaped for light

Prime-Core was not designed first and fitted to optics later. Each of its structural rules is the software form of a property a passive optical loop has, or must be given. That is why the optical twin adds no new weights: it only adds the flaws.

| Prime-Core rule | Optical counterpart | Why it matters | Evidence |
|---|---|---|---|
| **Tied, symmetric links** (`W = Wᵀ`): one matrix carries a link up and, transposed, back down | **Reciprocity.** A passive, non-magnetic optical path transmits the same way in both directions | An energy exists, so the loop settles instead of circling. Learning by a two-way nudge needs the backward path to be the transpose of the forward one | Derived for the model; reciprocity Documented |
| **Row mass at most 0.50** (the contraction certificate) | **A lossy loop.** Each round trip must lose more than it gains: spectral radius `ρ(I − ωK) < 1` | Without it the loop lases, oscillates or wanders. The certificate survives weight quantisation because levels are truncated towards zero | Derived; checked on the real weights |
| **Bounded activations** (soft threshold then `tanh`, both 1-Lipschitz) | A **saturable absorber** that passes only light above a threshold, then a saturating modulator | Keeps the contraction rate unchanged and gives the one light nonlinearity a settling network needs | Derived |
| **A few settling ticks** | **Round trips** in the cavity | Depth is set by how many passes survive the loss. A printed resin ring rings down in roughly ten passes (Claim; no measurement stored) | Open |
| **Abstain when the bound stays high** | Read the **settling margin** at the detector | A loop that has not settled must say so rather than answer | Derived |
| **Learning by a two-way nudge** (Cadence's centred rule) | A **phase-conjugate mirror** sends light back along `Wᵀ` physically, so the backward pass costs no electronics | Training could then happen in the medium. Today Prime-Core trains with ordinary gradient descent | Open (bench test D2 below) |

**What stays digital.** Compiling shapes and drive files, calibration tables, exact parity and safety checks, glass-stress and charge limits, and the decision to move anything. Light is fast at linear sums and relaxation; it cannot guarantee an exact invariant. The rule is the same at every rung: wave proposal, digital check, then actuation ([four-piece program](cadence-memory.html#four-optical-compute-regimes-and-the-four-piece-program)).

**Prime's other members do not move.** Prime-Edge stays on the 8-bit controller. The language bridge, PrimeOS and the shell are symbolic or verbal and stay on silicon. Only the non-verbal spatial core, the part that settles a picture of a shape and a drive, is a candidate for light.

## What the optical twin shows (Simulated)

The twin (`OpticalTwinConfig`, task `#123`) wraps the trained Prime-Core in the optical card's expected flaws and asks how much is lost, then whether a short fine-tune recovers it.

| Flaw modelled | Setting |
|---|---|
| Weight precision | 5 bits on one symmetric level ladder per block, truncated towards zero so `|q(w)| ≤ |w|` and the certificate holds |
| Cavity phase jitter | Each tick each channel is multiplied by `cos δθ`, `δθ ~ N(0, 0.05 rad)`; never expansive |
| Detector shot noise | `√(|a| / 10⁴ photons)` added to each transmitted activation |
| Saturable threshold | Per-layer threshold steered towards about 69.5 % exact zeros, never a fixed cap |

| Run | Result |
|---|---|
| Trained core, no flaws | Validation J 0.363 |
| Same core in the twin, zero shot | Validation J 0.226 |
| After 20 minutes of fine-tuning inside the twin | Validation J **0.334**, closing 78 % of the gap. Text-to-shape overlap 0.066 → 0.308 (ideal 0.350). Still improving when stopped |

**What this does and does not say.** The architecture tolerates the flaw budget assumed for a first optical card, and training through the flaws recovers most of the loss. It does not say that any real `Sb₂S₃` film or diode ring meets that budget; those numbers are assumptions until the bench measures them.

<a id="earlier-optical-computer-studies"></a>

## The earlier optical-computer studies

Before the Replicator programme adopted the optical core, a sister research programme designed and partly built a small optical computer, and later tried to recast Prime around it. Those studies are not public. This section keeps what an engineer needs from them, with their results re-graded by the same labels as the rest of the handbook.

### The bench device

| Item | Toroid version | Flat version |
|---|---|---|
| Cavity | One SLA-printed, clear-coated resin torus. Elliptical tube with axis ratio φ and sweep ratio φ (`a = 6.47 mm`, `b = 4.0 mm`, `R = 10.47 mm`), about 34 mm across and 3 g | A 3–4 mm acrylic annulus cut by CO₂ laser, `R_out = 40 mm`, `R_in = R_out/φ = 24.7 mm`; the slow-cut, flame-polished edge is the optical boundary |
| Ports | 12 Gaussian taps, 30° apart, alternating above and below the ring | 24 taps in 12 outer/inner pairs, lasers firing radially inward |
| Light | Twelve 5 mm, 650 nm commodity laser diodes. Each is both source and detector | Same |
| Electronics | One RP2350 microcontroller, one PIO state machine per diode, diodes soldered straight to the pins. The pin drive-strength setting (up to 12 mA, threshold about 3–4 mA) is the current limit. No driver chip, resistor or ADC | Same |
| Readout | Each state machine holds its diode at the lasing edge and logs the pump-and-bleed pattern that took. The timing of that pattern, not a voltage, is the measurement | Same |
| Parts | About US$9 | Unmeasured; never built to a result |

The handbook's planned [φ-annulus Optical Heart](cadence-memory.html#toroidal-or-spherical-optical-chamber) is the flat version scaled down to fit the compute bay. The CAD (task `#262`) puts it at `R_out = 22.1 mm`, `R_in = 13.7 mm`, `3.5 mm` thick. That is the largest ring for which twelve radial 5.6 mm diode cans still fit the bay's 58 mm width, with the ports turned 15° off the narrow axis (Design decision; diode size assumed until a part is chosen). Earlier pages quoted 23 mm, which does not fit.

### How it was meant to compute

- **One nonlinear operation.** A diode at threshold balances gain against carrier loss, which the studies model as `exp(x) − ln(y)`. That one operation, repeated, is claimed to build every elementary function (Claim; [Odrzywołek, preprint](https://arxiv.org/abs/2603.21852)).
- **A fixed coupling graph.** Light circulating by total internal reflection couples the 12 ports through a 12 × 12 complex matrix set by the printed geometry. The geometry is the hardware; the per-diode bias timing and phase offset are the program.
- **Settling, not stepping.** All 12 state machines are released on one clock edge and the cavity is left to settle. Firmware that intervenes every round trip would slow the cavity about a thousandfold.
- **Three-way vertices.** The finite-lattice version of the idea models every junction as an identical three-way splitter, `S = ⅓[[−1, 2, 2], [2, −1, 2], [2, 2, −1]]`: unitary, symmetric, no free parameter (Derived). This is the same −⅓ reflect, +⅔ transmit vertex the [Cadence lattices](cadence-memory.html) use.
- **The exact checker decides.** A decoded candidate counts only if an exact outside verifier accepts it. Any internal score standing in for that verdict was named drift.

### What held up and what did not

| Result | Label | Note |
|---|---|---|
| Parts list and build (three boards, three toroids) | Documented in the studies | Threshold current reported from the bench, no stored log |
| All 12 diodes lock and hold threshold on three toroids | Measured (in the sister programme) | Shows the drive works, not that anything is computed |
| The three-way splitter matrix and the bit-budget counts | Derived | |
| Nanosecond settling, a few hundred picoseconds per round trip | Derived from the speed of light in resin | Never timed on the bench |
| Cavity depth of 100 to 1,000 round trips | Projected | Cavity Q was never measured. The Replicator's own estimate for a printed ring is 10 to 100 |
| A 2,372-fold bias towards correct answers on a hash-search benchmark with an exact outside checker | **Retracted.** A later audit found it was produced by the candidate selector before controls existed; it was never reproduced, and every run with controls since shows no bias | The headline result of the toroid paper does not stand |
| Throughput and energy figures for search and inference | Projected | Not used anywhere in this handbook |
| The dominant ring mode is `m = ±4`, with antinodes at every third tap | Simulated, weakly | From a two-dimensional slice simulated as rigid-wall sound waves standing in for light (ring radius about 20 wavelengths against about 24,000 in the real part). Its authors call it a starting estimate. The same value is also a compiler default. No optical-scale simulation of the cavity exists |
| Settling time stays polynomial as problems grow | Open | In a toy numerical lab, settling success fell as the gate count rose |

### Prime as an optical oracle, and why that framing was retired

In May 2026 the sister programme recast Prime as a general constraint solver. A problem would be compiled into a three-way lattice, its boundary pinned by the constraints, the interior settled, and the result handed to an exact verifier. Only the settling stage would be swappable between silicon and the optical cavity. The language model was demoted to an adapter that turns words into boundary pins. Small simulations supported the plumbing: 61 of 100 toy worlds solved by plain belief propagation, 100 of 100 once a boundary-branching search was added, and 10 of 10 resistor-divider designs checked by Ohm's law (Simulated).

By September 2026 Prime's own architecture paper marked that framing as historical. Lattice topology with random couplings gave no advantage. Geometry helped only through the coupling values, and only on spatial tasks. Prime became the medium, score and chord design described in [Prime](prime.html). The optical cavity is now one optional medium that settles, and nothing in Prime depends on it.

**What the Replicator keeps from that work** is the division of labour, which matches the current design. Only the settling stage moves to light. The verifier is exact, digital and final. Language is an adapter, not the solver. The coupling values, not the lattice's shape, carry what is learned.

## The 12-diode ring in the twin (Simulated)

A separate twin (`TL-1`, task `#122`) models the 12-diode ring as coupled oscillators near threshold. Its main lesson is that the ring's state space is not fixed by the number of diodes. It is set by how strongly they are coupled and how far above threshold they run.

| Ring coupling K | 0 | 0.05 | 0.2 | ≥ 0.5 |
|---|---|---|---|---|
| Independent phases (torus dimension) | 12 | 10 | 5 | **1** (locked) |
| Error of a "phases advance at fixed rates" model, 100 steps ahead | 2 × 10⁻¹³ | 31 % | 78 % | 2 × 10⁻¹⁴ |

- **Uncoupled and fully locked rings are both easy to model.** The partial-locking band in between, where phases slip, is where a simple phase model fails.
- **Near threshold, amplitude becomes a live variable.** Ten-step error is 3 % well above threshold, 42 % just above it, and over 100 % below it, where there is no oscillation at all. The ring's most sensitive operating point is the one hardest to model.
- **A passive resin cavity has no ring state of its own.** With a quality factor of 10 to 100 it simply rings down.
- **Calibration is not optional.** A 0.5 % change in one wafer's resonance, seen through an uncalibrated decoder, gives a 108 % error in the predicted trapping potential.

Receipt: `holo/runs/toroidal_latent_twin_receipt.json`.

## Order of bench tests (Open)

The first optical bench is a 12-diode ring on a clear-resin toroid, biased and read by an RP2350 microcontroller. Nothing has been measured. The order below keeps every speed claim honest.

| Step | Test | Number it gives | Kill or keep |
|---|---|---|---|
| 0 | Sweep diode bias from 0.7 to 1.5 times threshold; record beat-note spectrum, intensity noise and cavity Q | Where the real ring sits on the locking curve | Nothing else runs until this is known |
| C1 | Fit the ring's real transfer map from known probe drives | Prediction error on held-out drives | Must be under 5 % |
| C2 | Compile small problems (12-variable Ising, small linear solves) onto bias and coupling | Whether the loop is contractive, `ρ(I − ωK_real) < 1` | No closed loop until the bound holds |
| C3 | Anneal near threshold, then lock above it | Solution quality against uncoupled lasers and a noise-free sweep | Must beat both (p < 0.01) |
| C4 | Head to head with the workstation | End-to-end time, energy per valid solution and quality, with input/output counted | Optical settle time alone is never quoted |
| D1–D2 | Phase-conjugate mirror in the `K-1` crystal: cancel thermal drift; check that the return path is the transpose `Wᵀ` | Drift cancelled; adjoint error | Decides whether in-medium learning is possible |

Published anchors: a coherent silicon-nitride loop inverting a 2 × 2 matrix in 1.2 ns ([Chen et al., 2024](https://doi.org/10.1038/s41467-024-50302-3)); phase conjugation by four-wave mixing (Hellwarth, 1979, patent US4145671A).

<a id="twelve-ports-threes-and-fours"></a>

## Twelve ports, threes and fours: what the geometry does and does not support

Twelve keeps coming up: twelve diodes on the optical ring, twelve pitch classes in the Prime Shell's Tonnetz, twelve pentagons on a closed geodesic shell. In December 2026 a set of public notebook sketches (a twelve-station clock with a four-armed driving face, a four-armed crest one station ahead, and a hexagram of two triangles) was read against this project. The table separates what holds from what does not. Nothing in it changes a hardware number.

| Statement | Status | What it means here |
|---|---|---|
| A ring of 12 equally spaced ports splits into a 4-fold and a 3-fold pattern at once: `ℤ₁₂ ≅ ℤ₄ × ℤ₃` | Derived (Chinese remainder theorem) | Twelve is the smallest ring holding both a quarter-turn (quadrature) symmetry and a third-turn (three-state) symmetry. In the Tonnetz this is exact: steps of a major third make 4 cycles of 3 notes; steps of a minor third make 3 cycles of 4 notes |
| The 12-port ring settles onto a four-fold mode, `m = ±4`, with antinodes at taps 0, 3, 6 and 9 | Simulated, weakly ([above](#earlier-optical-computer-studies)) | This is the four-fold half of the split. Its three-fold partner (120° or three-colour states) does not appear in the optical studies; it is an extrapolation |
| A four-armed drive with a crest one port (30°) ahead | Design idea (Open) | The studied firmware released all 12 diodes on one clock edge with per-diode phase offsets, not a travelling wave. A phase-lead pattern is a bias-timing experiment for step C2, not a result |
| The cost of a bit shared across sites in the plane is half the perimeter of their convex hull | Mean-width identity Documented (Cauchy's formula: perimeter = π × mean width for any convex shape). The tensor-cost theorem it was attached to: Claim; no paper with the cited title was found on 5 December 2026 | Echoes the boundary-cost idea behind the [observer-patch lens](oph.html), but is not a design input |
| The 1–2–√5 right triangle has semiperimeter φ² and inradius φ⁻², whose product is 1 | Derived, but generic | The product is the triangle's area, and area = inradius × semiperimeter for every triangle. The golden ratio enters only through √5. No mechanism follows |
| Four triangles pivoting round a central square open and close it, and grow wider when stretched (negative Poisson's ratio) | Documented mechanics (rotating-unit auxetics, Grima and Evans, 2000) | As a picture of Prime tightening unmet constraints while loosening met ones it is an analogy only. A test would have to beat Prime's existing sleep and sprout homeostat on the scoreboard |
| A square pressed into a round ring cracks at its four corners | Documented (contact stress concentration) | The Rev F2 wafers already avoid point contacts: each is held around its whole rim in a soft silicone O-ring, and glass stress is capped at 10 MPa ([Desktop Replicator](desktop-replicator.html)) |
| `4/√φ` is the circle constant π | False. `4/√φ = 3.14461`, 0.096 % above π = 3.14159 | Not used |
| The Earth's magnetic field drives the rotation | Claim, rejected. A field of about 50 µT supplies no usable work to a still device | Every drive on the machine is powered |

**Reading.** The twelve-fold ring is a sound choice for a ring that must carry both quadrature phase and three-way choices, and the Tonnetz already uses that split. The other correspondences are either exact but generic identities, or analogies that would have to win a pre-registered test before they shape Prime or the hardware.

## Open questions

1. Does a printed or machined cavity reach enough passes (quality factor) to settle Prime-Core's layers, or must depth come from the digital loop around it?
2. Can one operating point be both sensitive (near threshold) and contractive? The current answer is to split the jobs across Heart, Mind and store, and test the split in the twin first.
3. Does the phase-conjugate return match `Wᵀ` closely enough for the two-way nudge to train in the medium?
4. Do real `Sb₂S₃` films hold 5-bit weights across rewrites, and how many rewrites?
5. With input, output and conversion counted, does any optical run beat the workstation on energy per valid answer?
