# Cadence, memory and wave compute

<div class="lead">The pattern network chooses drive signals from what the sensors report. Its numbers carry a size and a timing, as waves do, and every link works in both directions. The same equations can therefore run on a microcontroller now and in a physical wave medium later. This guide covers the network, its chord memory and the long-term route to computing with waves. Every result here is Simulated or Derived.</div>

<div class="diagram">
<svg viewBox="0 0 880 510" role="group" aria-labelledby="cm-title cm-desc" xmlns="http://www.w3.org/2000/svg">
<title id="cm-title">Prime pattern network and chord memory</title>
<desc id="cm-desc">Measurements from the piezo discs and the laser ring enter the Prime network, built on the Cadence library, which settles to an equilibrium and exchanges stored chords with a chord memory. Recalled chords stay labelled as inferred until a sensor confirms them. The compiler maps the result through the machine's calibrated response into drive frames. Below, three substrates for the same equations: the prototype controller, an optical cavity with phase-change storage, and long-term wave media.</desc>
<defs><marker id="cm-arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8" fill="#186b60"/></marker></defs>
<g fill="#f2f5ef" stroke="#186b60" stroke-width="1.5">
<a href="compute-control.html" aria-label="Sensor measurements"><rect x="30" y="34" width="185" height="122" rx="9"/></a>
<a href="#the-cadence-network" aria-label="Cadence network"><rect x="255" y="24" width="370" height="142" rx="9"/></a>
<a href="compute-control.html#one-contract-files-verbs-and-the-machine-interface" aria-label="Compiler"><rect x="665" y="34" width="185" height="122" rx="9"/></a>
<a href="#chord-memory" aria-label="Chord memory"><rect x="255" y="198" width="370" height="92" rx="9" fill="#e2ede5"/></a>
</g>
<rect x="30" y="324" width="820" height="162" rx="10" fill="#e2ede5" stroke="#186b60" stroke-width="1.5"/>
<g fill="#f2f5ef" stroke="#186b60" stroke-width="1.5">
<a href="#in-the-desktop-replicator" aria-label="Prototype controller"><rect x="48" y="362" width="248" height="106" rx="8"/></a>
<a href="#long-term-direction-the-substrate-ladder" aria-label="Optical cavity and phase-change store"><rect x="316" y="362" width="248" height="106" rx="8"/></a>
<a href="#long-term-direction-the-substrate-ladder" aria-label="Long-term wave media"><rect x="584" y="362" width="248" height="106" rx="8"/></a>
</g>
<g pointer-events="none" fill="#173630" font-family="system-ui,sans-serif" text-anchor="middle">
<text x="122" y="64" font-size="14.5" font-weight="650">Sensor measurements</text>
<text x="122" y="86" font-size="12">Piezo discs and laser ring</text>
<text x="122" y="106" font-size="12">Drift and prediction removed</text>
<text x="122" y="128" font-size="11.5" fill="#186b60">Labelled measured</text>
<text x="440" y="54" font-size="15.5" font-weight="700">Prime network (Cadence library)</text>
<text x="440" y="76" font-size="12.5">Complex states z = a·exp(iφ)</text>
<text x="440" y="96" font-size="12.5">Feedback weights = conjugate transpose of forward weights</text>
<text x="440" y="116" font-size="12">Weight norm at most 1, so settling converges</text>
<text x="440" y="138" font-size="11.5" fill="#186b60">Trained by two nudged equilibria, local updates only</text>
<text x="757" y="64" font-size="14.5" font-weight="650">Compiler</text>
<text x="757" y="86" font-size="12">Calibrated machine response</text>
<text x="757" y="106" font-size="12">ADD · REMOVE · LISTEN</text>
<text x="757" y="128" font-size="11.5" fill="#186b60">Writes .fcode frames</text>
<text x="440" y="224" font-size="14.5" font-weight="650">Chord memory</text>
<text x="440" y="245" font-size="12">Stored chords · recall efficiency η = (M# / M)²</text>
<text x="440" y="264" font-size="12">Recall by correlation · labelled inferred until a sensor confirms</text>
<text x="440" y="346" font-size="14" font-weight="700">SAME EQUATIONS, THREE SUBSTRATES</text>
<text x="172" y="388" font-size="14" font-weight="650">1 · Prototype</text>
<text x="172" y="408" font-size="12">Trained on a workstation</text>
<text x="172" y="426" font-size="12">Sparse 8-bit copy on the compute card</text>
<text x="172" y="444" font-size="12">Under {{c:cadence_brain.cadence_sparse_max_kb}} kB (target)</text>
<text x="440" y="388" font-size="14" font-weight="650">2 · Optical cavity</text>
<text x="440" y="408" font-size="12">Laser cavities as the nonlinearity</text>
<text x="440" y="426" font-size="12">Phase-change hologram as the weights</text>
<text x="440" y="444" font-size="12">Composed loop: Open</text>
<text x="708" y="388" font-size="14" font-weight="650">3 · Wave media</text>
<text x="708" y="408" font-size="12">Passive wave networks</text>
<text x="708" y="426" font-size="12">Excitable soft-matter substrates</text>
<text x="708" y="444" font-size="12">Research hypothesis</text>
</g>
<g fill="none" stroke="#186b60" stroke-width="2" marker-end="url(#cm-arrow)">
<path d="M215 95 H255"/>
<path d="M625 95 H665"/>
<path d="M405 166 V198"/>
<path d="M475 198 V166"/>
</g>
</svg>
</div>

*Status:* the training method is Documented ([Scellier &amp; Bengio, 2017](https://doi.org/10.3389/fncom.2017.00024)). The boards that run the network are in [Compute, sensing and control](compute-control.html). Terms are in the [Glossary](glossary.html).

<div class="callout"><strong>Two names.</strong> <strong>Cadence</strong> is the upstream research library of settling networks (<code>cadence-net</code>, by Bernhard Mueller, MIT licence). <strong>Prime</strong> is the model this project trains on it. Prime has a small member that runs on the machine's controller (Prime-Edge, covered below) and a large member on the workstation (Prime-Core). The whole architecture, the training method, the Apple GPU work and what has failed are on one page: <a href="prime.html"><strong>Prime: the model this project trains on Cadence</strong></a>.</div>

## What this subsystem does

Prime takes the measurements from the piezo discs and the laser ring, and a target. It settles on a chord: an amplitude and a phase for each source at each tone. A chord memory stores chords for known shapes, so a familiar shape is recalled instead of solved again.

Objects are stored as holographic equations (`.holo` files), which do not depend on the chamber. A chord is what one chamber computes from an equation. Both are defined in [Compute, sensing and control](compute-control.html#one-contract-files-verbs-and-the-machine-interface).

<a id="why-three-cavities-the-8v-33-mode-count-theorem"></a>

**Why the sound field is not the computer (Derived).** Sound carries force and light carries information ([Architecture](architecture.html#two-carriers-five-wavelength-decades-and-volume-crossings)). A closed volume V holds about 8πV ÷ 3λ³ distinguishable wave patterns at wavelength λ, and half that for sound, which has one polarisation. The 10.9 L chamber gives about 9 × 10⁶ for 160 kHz sound and 7 × 10¹⁷ for 500 nm light, about 80 billion times more. *(Important bound, `INS-52`: a volume's geometric mode count is an upper physical ceiling, never the number of independently addressable, usable computational states — preparation, dissipation, bandwidth, coupling rank, noise and readout set actual usable capacity.)*

<a id="the-cadence-wave-equilibrium-model-eqprop"></a>

## The Cadence network

Prime is recurrent: its units feed each other until the whole network comes to rest. Three properties define it.

**Wave-like states.** Each unit holds a complex number z = a·exp(iφ): a size a and a timing φ. Amplitude and phase are what the machine measures and drives at every tone.

**Links that work both ways.** The link from unit B back to unit A is the mirror of the link from A to B, with its phase reversed. The links are also kept weak enough that each pass makes a disturbance smaller:

    W_fb = W_fwdᴴ        ‖W‖₂ ≤ {{c:cadence_brain.spectral_norm_max}}

The feedback weights are the conjugate transpose of the forward weights, and the largest gain of the weight matrix stays at or below the bound. The network therefore comes to rest at one answer and noise dies away. The simulated network is held at about 0.68.

**Local learning.** Training uses equilibrium propagation (Documented: Scellier &amp; Bengio). The network settles freely. Its outputs are nudged toward the target with strength +β and it settles again, then the same with −β. Each link is updated from the states at its own two ends only, where the bar means the complex conjugate:

    ΔW_ij = η · ( z_i⁺ · z̄_j⁺ − z_i⁻ · z̄_j⁻ )

These choices suit physical hardware (Derived), with one essential physics distinction (`INS-52`): **reciprocity (`S = Sᵀ`), reverse propagation, phase conjugation (`E → E*`), and a complex Hermitian adjoint (`K† = K̄ᵀ`) are not automatically the same operation**. A passive linear reciprocal medium guarantees symmetric transmission (`S = Sᵀ`), not the complex conjugation required for a Hermitian feedback operator; obtaining conjugate feedback optically requires explicit phase conjugation (such as the `K-1` photorefractive phase-conjugate mirror) or matched complex detection. Likewise, interference of two fields supplies cross-terms related to `z_i z̄_j`, and whether a real medium performs both forward/adjoint settling and local updates with usable precision remains Open.

**In simulation.** The outputs account for how the air pushes back on each source. They are also coupled to the chord memory, so a stored shape can be recalled within one settle (Simulated).

The network's output does not depend on the machine. The compiler maps it through one machine's calibrated [plate-response file](digital-twin.html#the-plate-response-file). On the solid plate model a trained network does not carry over from one plate to the next and must be retrained from a calibration sweep ([below](#in-the-desktop-replicator)).

<a id="holographic-memory-two-layers-and-chords-not-bits"></a>

## Chord memory

A hologram keeps the pattern two waves make where they meet, and gives one wave back when lit with the other ([what a sound hologram is](acoustics.html#what-a-sound-hologram-is)). The project uses that step to shape the chamber field, to store patterns, and to compute with light.

Memory has two layers (Design decision).

| Layer | Holds | In the prototype | Long-term |
|---|---|---|---|
| Working state | The network's state while it settles | Controller memory | The field in an optical or wave cavity |
| Store | Holographic equations for known objects, calibration data, and chords compiled for this chamber | `.holo` files on storage; compiled chords as a cache | Low-loss phase-change or photorefractive media |

The store is rewritten rarely on purpose: phase-change material is expected to wear out after 10⁶ to 10⁹ rewrites (Claim, no source registered).

**Expanding to a six-tier embodied memory hierarchy (`INS-52`, Design decision).** Above the two hardware tiers (volatile working state vs. non-volatile store), Prime separates knowledge into six functional stores with distinct update and provenance rules: (1) persistent multiscale dynamical context `m_t`, (2) recent episodic sensor/action/mismatch traces, (3) machine-specific calibration memory (`body-response/0.2` and live body schema `b_t`), (4) portable semantic knowledge (`.holo` equations and procedural 3D ASTs), (5) machine-specific procedural memory (compiled chamber chords invalidated when `b_t` shifts), and (6) verified mathematical and physical abstractions (`PrimeOS` scaling laws and exact rewrite rules). Speculative simulated discoveries are never allowed to enter the store silently as measured facts ([Prime](prime.html#prime-as-an-embodied-dynamical-system-ins-52-design-decision-open)).

**Capacity is set by noise, not geometry (Derived).** A hologram spreads each pattern through the whole thickness, and many patterns share the same volume. The ceiling is the number of modes that fit. For 500 nm light, one mode per wavelength cube at 1 bit each is 8 × 10¹² modes per cubic centimetre, about 1 TB. One per half-wavelength cube is about 8 TB, and 8 bits per mode would be about 64 TB at very low noise.

More than one bit per mode means coding in strength, timing and polarisation together, which one experiment reports (Documented: [Chen et al., Optica 13, 591, 2026](https://doi.org/10.1364/OPTICA.586593)).

Real media do not approach the ceiling. A material can only be changed so much: call that budget M#. With M pages stored, each page sends back this fraction of the light:

    η = (M# / M)²

With M# = 20, 1,000 pages give η of 4 × 10⁻⁴ and 10,000 give 4 × 10⁻⁶. Detector noise and crosstalk end usable recall long before the geometric limit. Volume holographic storage of digital pages is Documented ([Heanue, Bashaw &amp; Hesselink, 1994](https://doi.org/10.1126/science.265.5173.749)).

A holographic memory is judged by five measured things: light returned, errors, speed, retention and rewrites survived (Design decision). Four consequences follow.

- **Material.** Sb₂S₃ and Sb₂Se₃ stay clear in both of their states, where the common Ge₂Sb₂Te₅ turns dark in one. M# grows with how much a material can change its refractive index, and these two change it by about 0.6 to 0.8 (Documented: [Delaney et al., 2020](https://doi.org/10.1002/adfm.202002447)). Films today are tens of nanometres thick. Thick, low-loss stacks are Open.
- **Wave amplitudes, not bits.** Equations and chords hold complex wave amplitudes, which allows recall by likeness: one flash of light, and every stored pattern answers at once, each as strongly as it matches (textbook principle; not built here). Today's recall code works on chords compiled for one chamber, in the earlier `.pattern` format. Recall over the equations has not been written.
- **Recall and capacity share one limit (Derived).** The more patterns are stored, the more alike the weak answers look, on the same η curve. The honest score is patterns that can still be told apart per cubic centimetre, not bytes.
- **Recall is a hypothesis (Design decision).** The memory returns a ranked guess. Only a sensor can confirm it. Every stored entry states whether it was measured or inferred, and an inferred one names its model and inputs. Writing weights into a material makes them fast, not more true. The same rule governs scans ([what a scan may claim](matter-loop.html#what-a-scan-is-allowed-to-claim)).

## How Prime borrows from the human brain: silent imagination first, words second

Research task BRAIN-BIO-1 (#126) asked which ideas from the human brain are worth copying into Prime, and which are not. It added no hardware and ran no simulation. It is a reading of 32 sources (`R199`–`R230`) and a plan for the next experiments (Design decision; Open). The network it concerns is the research version of Prime, not the small controller card.

The human brain does not think in English sentences. Brain scans and patient studies show that silent thinking happens in quiet spatial and problem-solving networks: picturing a shape, judging whether a glass plate will crack, or asking "what if I push here instead?". The language circuits act mostly as a translator that packs a finished thought into words ([Fedorenko et al., *Nature* 2024](https://doi.org/10.1038/s41586-024-07522-w), `R216`) † (Documented).

The plan copies that split on purpose. The wave network settles the sound, light and shape fields silently, and only afterwards a small frozen language model turns its settled state into words.

| Brain idea | What the lab work shows (Documented) | What the plan does with it (Derived or Open) |
|---|---|---|
| **Thinking in shape-waves** | Activity in the cortex follows the natural standing waves set by the folded shape of the cortex ([Pang et al., *Nature* 2023](https://doi.org/10.1038/s41586-023-06098-1), `R209`) †. Travelling waves sweep one way while a memory is stored and the other way while it is recalled ([Mohan et al., *Nat. Hum. Behav.* 2024](https://doi.org/10.1038/s41562-024-01838-3), `R214`) † | Prime already settles to rest on a symmetric wave grid (Derived). Sensor drive and goal drive are applied at the boundary, so the two directions are two kinds of input and the symmetric network, which keeps settling guaranteed, is not touched (Design decision; Open) |
| **Maps shaped like a doughnut** | Navigation cells in the entorhinal cortex trace out a doughnut-shaped surface (a torus), also during sleep ([Gardner et al., *Nature* 2022](https://doi.org/10.1038/s41586-021-04268-7), `R210`) † | Prime's phases already wrap onto a bounded torus, so values cannot blow up in long runs (Derived). The fast and slow bands of the state may be split to match several map scales (Open) |
| **Trying futures before acting** | Before a path is chosen, the hippocampus flicks about eight times a second between candidate futures ([Kay et al., *Cell* 2020](https://doi.org/10.1016/j.cell.2020.01.014), `R218`) † | Prime checks several "what if" drives against the exact wave physics before it commits, and keeps the existing rule that it learns only from real errors (Open) |
| **Silent thought, then words** | Non-verbal thought reaches the language network only at the end, to be spoken or to be understood (`R216`) † | Prime thinks silently, then a frozen local language model reads its settled state through a simple geometric map, so its words stay tied to the physics (Open; task #127 is building the first test) |

**What a first test would be.** The bridge is judged against three controls on the same questions: the language model alone, the language model with only the geometric map, and a random map. The map is adopted only if it beats all three (Open; not run). The ideas on the machine-learning side come from 2024–2026 preprints: models that learn in an internal space and are translated outward ([LLM-JEPA](https://arxiv.org/abs/2509.14252), `R223`; [LeJEPA](https://arxiv.org/abs/2511.08544), `R224`; [H-JEPA](https://arxiv.org/abs/2610.06805), `R227`; [Counterfactual world models](https://arxiv.org/abs/2611.24778), `R228`). Plato's Key (`R222`) is a lab blog post, not a peer-reviewed paper. All of these are Documented as reports and none has been reproduced here.

**What is left out.** The plan assumes no quantum effects in the brain. A calculation of how fast delicate quantum states scramble in warm, wet tissue gives between 10⁻¹³ and 10⁻²⁰ seconds, far too short to drive thought ([Tegmark, *Phys. Rev. E* 2000](https://doi.org/10.1103/PhysRevE.61.4194), `R202`) † (Documented). The older "holonomic" brain idea, that memory is spread like a hologram, is kept only as a mathematical picture of overlapping phase patterns ([Plate, 1995](https://doi.org/10.1109/72.377968), `R203`; [Pribram and Carlton, 1986](https://doi.org/10.1016/0001-6918(86)90062-4), `R199`) †. Laser reference beams in the cortex and quantum claims about microtubules are not used.

<a id="3d-form-drawing-curriculum-oph-quarantine-and-teacher-distillation"></a>

## Training and checks in simulation

All training happens on a workstation (Simulated).

- **Curriculum.** The network learns to form thirteen basic shapes at any orientation: the five regular polyhedra and eight primitives such as sphere, ring, rod and helix.
- **Boundary inputs only.** The true three-dimensional field is used only for training and scoring. In operation the network sees port responses and laser beams. It is also tested with each sensor alone.
- **Teachers.** Large pretrained vision and shape models are distilled offline. They never run on the machine.
- **Larger research network, Prime-Core (#123, Simulated).** Prime-Core runs on the workstation's graphics chip, not on the controller. Its best validation score is J = 0.36318, reached at step 4,843. A further 330 cycles (9,894 steps) ran with no numerical failure and no gain, because every cycle used its limit of four new connection groups. The next lever is a higher limit or a wider layer, not more steps. The same checkpoint scores 0.334 on the test set.
- **Optical-hardware twin (#123, Simulated).** A model of the phase-change optical card (5-bit weights, 0.05 rad of phase jitter, 10,000 photons per reading, 68 to 70 % of weights zero) scores 0.226 on validation and 0.237 on test with no retraining, against 0.363 and 0.334 for the ideal network. The overlap between a text request and the 3D shape falls from 0.35 to 0.07. That drop is the cost of the hardware conversion. Fine-tuning the twin first failed on a noise term, which is fixed. One cycle then needs 8.66 GB at batch size 8, so it has to run at batch size 4 (Open).
- **Four deployment tiers.** Each network is re-scored as: full-precision floating point; 8-bit weights on the microcontroller with converter noise and drift; pruned 8-bit weights on an FPGA; analogue weights in a phase-change medium with limited precision and crosstalk.

The curriculum was run on the earlier small chamber. It has not been repeated for the Desktop Replicator's {{c:mosquito_smi.total_ommatidia}} beams and {{c:desktop_geometry.gap_mm}} mm spacing. Removal is modelled as absorption at a measured resonance, then transport to a crucible; an earlier shortcut that replayed a reversed holding pattern was wrong and has been taken out of the code (Simulated; [why](matter-loop.html#why-reversing-a-holding-pattern-removes-nothing)).

**A learned part may speed up a solver. It may not replace one (Design decision).** The project has the exact equations for sound in air, so a network that guesses the whole field can only be less accurate. It is also slower: touching whole 192³ fields costs about 63 ms of memory traffic on the workstation (Derived), while the fast [field solver](digital-twin.html#solver-tiers) answers in milliseconds. Published comparisons flatter such networks: of 76 papers claiming a learned method beat a standard solver for fluid equations, 79 % had used a weak baseline (Documented: [McGreivy &amp; Hakim, 2024](https://doi.org/10.1038/s42256-024-00897-5)). Prime sits beside the solver, chooses drives, and is always scored against the direct physics solve.

## In the Desktop Replicator

The first [compute card](compute-control.html#compute-card) is an RP2350B microcontroller with {{c:cadence_brain.rp2350_sram_total_kb}} kB of memory. It receives the trained network as 8-bit weights and can then make small corrections, such as for thermal drift, with the same update rule.

**Three networks share the Cadence name** and are not one result.

| Network | Job | Size | State |
|---|---|---|---|
| Shape drawer | Turns a target shape into a sequence of drive patterns | 1,024 hidden units; about 457,000 weights | Simulated on the earlier small chamber. Far too large for the first card |
| Occupancy estimator | Turns sensor readings into a 7 × 7 × 7 map of where material is | 256 hidden units, 343 outputs; 361 to 387 kB at 8 bits | Simulated. The job meant for the first card |
| Sparse occupancy estimator | The same job with most connections removed, in 8 × 8 blocks | 32 to 53 kB at 5 to 10 % of connections | Simulated; firmware source exists. Accuracy disputed, below |

**Why it must be sparse (Derived).** The dense estimator nearly fills the controller's {{c:cadence_brain.rp2350_sram_total_kb}} kB and settles in an estimated 23 ms. The target is to keep {{c:cadence_brain.target_block_sparsity_range|pct}} % of the connections, which brings storage under {{c:cadence_brain.cadence_sparse_max_kb}} kB. The settle target is {{c:cadence_brain.rp2350_settle_target_ms_range|range}} ms (Design target). Instruction counts put the sparse network at 4.4 to 6.1 ms (Derived). No time has been taken on a controller.

**What the sparse network can and cannot do (Simulated).** Two simulations on 18 November 2026 reached opposite conclusions.

- *On the solid plate model it fits but does not work.* Trained on echoes from the solid finite-element model to locate one to four beads, it takes 34 to 53 kB at 5 to 10 % of connections. Its agreement with the true map is 0.24 to 0.39, against 0.92 for the dense network and a required 0.90. The first size that identifies the beads keeps 40 % of connections and takes 164 kB. The stated reason is that the echo from the reverberant plate is close to random speckle, with little structure for a sparse network to use.
- *On the simpler plate model it works.* A network at 5.9 % of connections, 44.9 kB, is reported to agree with the dense network at 0.96 and to settle in 15 ms. It was compared with the dense network, not the true map, and no record of the run is stored (Claim).

The first is the harder test and is the current position: the memory and speed targets are met, the accuracy target is not. A later sizing is in the [subsystem datasheet](subsystems.html#s09-prime-world-model): 15.4 kB of working memory plus a 43.3 kB calibration slot, 58.7 kB of the {{c:cadence_brain.cadence_sparse_max_kb}} kB allowed (Simulated).

**Choices awaiting a ruling.** Give the first card a smaller job, such as locating one bead; raise its memory budget to between 165 and 390 kB; or move the full map to the second card.

**The network must be trained per machine (Simulated).** A dense network trained on five simulated plates scores 0.28 on a sixth. After one sweep of a single sphere through the 343 grid positions on that plate, it scores 0.80 and names the correct beads 99 % of the time. It then forgets the earlier plates. The calibration sweep is therefore also the network's training set. It has to be repeated when the air temperature drifts by more than about {{c:desktop_geometry.air_temp_tolerance_k}} K: a simple linear read-out falls from 0.91 to 0.62 between 0.1 and 0.3 K. Stored calibration goes stale in the same way: its correlation falls to about 0.63 after 0.5 K of air temperature change and 0.65 after 200 µm of gap change ([Acoustics](acoustics.html#known-limits)).

<a id="compute-substrate-ladder-from-prototype-sram-to-near-zero-electricity-wave-media"></a>

## Long-term direction: the substrate ladder

The equations stay fixed while the hardware changes, and each step separates functional regimes instead of forcing one cavity at one bias to do incompatible jobs (`INS-52`). Each rung is meant to cut latency and wall-plug power while keeping the digital spinal reflex and exact verifier (`Card 2A`) permanently in place.

| Rung | Hardware & organs | Evidence |
|---|---|---|
| **1 · Workstation trainer & `Card 1` MCU** | Full-precision MLX training; sparse 8-bit `Prime-Edge` on RP2350B (`< {{c:cadence_brain.cadence_sparse_max_kb}} kB`) | Simulated; sparse solid-FEM accuracy target not yet met |
| **1.5 · `Card 2A` FPGA + `Card 2B` RF SIW Heart PCB** | Dual-port BRAM Mind + permanent reflex/verifier on FPGA, paired with a 6-layer `5.8 GHz` Rogers `RO4003C` coupled-resonator torus Heart PCB inside `HDR140` | Substrate and SIW physics Documented; RF geometry Derived; board build and NanoVNA bring-up Open |
| **2 · `Card 3` hybrid optical core (`T5`–`T6`)** | Master coherent seed-laser rail + contractive `Sb₂S₃`/`SiN` Optical Mind + `12`-laser planar φ-annulus Optical Heart + `M04` `K-1` `Fe:LiNbO₃` store and passive phase-conjugate mirror (`E → E*`) | Component physics Documented; 5-bit optical twin Simulated (`#123`); composed loop Open |
| **3 · `Card 4` high-Q planar (`T8`) & diamond geodesic (`T9`)** | Desktop `T8`: nested planar high-Q optical toroids in `HDR140`. Ultimate Barrel `T9`: Toroidal Optical Heart Ring encircling a CVD-diamond acousto-optic geodesic Mind (`M` SAW × `N` waveguides = `M·N` couplings) | Material bounds Documented; geometry Derived; shell integration Claim / Open (gated on five bench checks) |
| **4 · Excitable soft-matter wave media** | Passive wave networks and excitable soft-matter wave substrates settling to fixed points without clocked logic | Research hypothesis (Open) |

<div class="cad-mini" data-module="M03" data-initial="R1.5" data-title="M03 Compute substrate ladder: 5.8 GHz RF Torus → φ-Annulus Optical → Dual-Organ Diamond + Torus"></div>

<div class="cad-mini" data-module="M04" data-initial="R2" data-title="M04 Holographic storage: reserved bay → K-1 Fe:LiNbO₃ crystal/PCM → 8-crystal vault"></div>

<a id="rf-heart-pcb-card-2b"></a>

### Prototyping the Heart on a multilayer RF coupled-resonator PCB (`Card 2B`, Design decision; Open)

Before paying for custom optics, the fastest, lowest-cost way to put a real physical wave **Heart** inside the Desktop Replicator is a **6-layer `5.8 GHz` hybrid RF substrate-integrated-waveguide (SIW) PCB** (`54 × 140 × 1.6 mm`, total height under `14 mm` with shield can, fitting cleanly inside the `58 × 150 × 22.5 mm` `HDR140` plinth bay). Recent 5-seed solid-FEM ablations (`#151`, Simulated) reinforce this hardware choice: a **Damped Complex Linear Recurrent Unit** (`m_{t+1} = D·R(ωΔt)m_t + B·e_t`) beat both a matched GRU and a strongly nonlinear Hopf-Tonnetz by `21.5–30.1 %` on blackout tracking (`0.2056` NRMSE), which corresponds physically to a bank of weakly damped, frequency-diverse coupled physical resonators (`Q_u ≈ 150–300`) continuously grounded by real chamber errors.

<!-- COMPUTE_SVG:CARD2B_RF_PCB:BEGIN -->
<div class="diagram">
<svg viewBox="0 0 960 624" role="group" aria-labelledby="rf-title rf-desc" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,-apple-system,Segoe UI,sans-serif">
<title id="rf-title">CAD blueprint of Card 2B 6-layer 5.8 GHz RF SIW Torus Heart PCB inside HDR140</title>
<desc id="rf-desc">Left panel shows the top plan view of the 54 by 140 mm Rogers RO4003C PCB seated inside the 58 by 150 mm HDR140 keep-out with 6 top L1 and 6 embedded L3 split-ring resonators coupled through L2 broadside aperture slots to form a genus-1 torus, stitched SIW via fences, two edge-launch NanoVNA ports, and the FPGA bias strip. Right panel shows the Z-axis clearance stackup inside the 22.5 mm HDR140 cavity and the magnified 6-layer hybrid copper-dielectric cross-section.</desc>
<rect x="0" y="0" width="960" height="624" rx="12" fill="#fffefa" stroke="#cbd5cf" stroke-width="1"/>
<defs>
<marker id="rf-arr-teal" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#186b60"/></marker>
<marker id="rf-arr-teal-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#186b60"/></marker>
<marker id="rf-arr-copper" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#b45309"/></marker>
<marker id="rf-arr-copper-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#b45309"/></marker>
<marker id="rf-arr-crimson" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#9b2226"/></marker>
<marker id="rf-arr-crimson-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#9b2226"/></marker>
<marker id="rf-arr-blue" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#1e4985"/></marker>
<marker id="rf-arr-blue-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#1e4985"/></marker>
<marker id="rf-arr-dim" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#5e6f68"/></marker>
<marker id="rf-arr-dim-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#5e6f68"/></marker>
</defs>
<rect x="1" y="1" width="958" height="52" rx="11" fill="#f2f5ef"/>
<line x1="1" y1="53" x2="959" y2="53" stroke="#cbd5cf" stroke-width="1"/>
<text x="20" y="24" font-size="13.2" font-weight="800" letter-spacing="0.35" fill="#173630">CAD BLUEPRINT · CARD 2B: 6-LAYER 5.8 GHz RF SIW TORUS HEART PCB (M03 R1.5)</text>
<text x="20" y="42" font-size="10.2" fill="#3d4d47">Exact Rev S HDR140 envelope (x = 30..88, y = −75..+75, z = 21.5..44.0 mm) · Rogers RO4003C / FR-4 hybrid · Axis 4 ≈ 0.5–1.0 · ≤ 2.0 W</text>
<rect x="796.0" y="14" width="146.0" height="24" rx="5" fill="#fffefa" stroke="#186b60" stroke-width="1.1"/>
<text x="869.0" y="29.5" text-anchor="middle" font-size="9" font-weight="750" letter-spacing="0.4" fill="#186b60">DERIVED · BOARD OPEN</text>
<rect x="18" y="64" width="474" height="542" rx="9" fill="#f7faf8" stroke="#cbd5cf" stroke-width="1.2"/>
<g stroke="#cbd5cf" stroke-width="0.5" opacity="0.42">
<line x1="40.0" y1="64.0" x2="40.0" y2="606.0"/>
<line x1="62.0" y1="64.0" x2="62.0" y2="606.0"/>
<line x1="84.0" y1="64.0" x2="84.0" y2="606.0"/>
<line x1="106.0" y1="64.0" x2="106.0" y2="606.0"/>
<line x1="128.0" y1="64.0" x2="128.0" y2="606.0"/>
<line x1="150.0" y1="64.0" x2="150.0" y2="606.0"/>
<line x1="172.0" y1="64.0" x2="172.0" y2="606.0"/>
<line x1="194.0" y1="64.0" x2="194.0" y2="606.0"/>
<line x1="216.0" y1="64.0" x2="216.0" y2="606.0"/>
<line x1="238.0" y1="64.0" x2="238.0" y2="606.0"/>
<line x1="260.0" y1="64.0" x2="260.0" y2="606.0"/>
<line x1="282.0" y1="64.0" x2="282.0" y2="606.0"/>
<line x1="304.0" y1="64.0" x2="304.0" y2="606.0"/>
<line x1="326.0" y1="64.0" x2="326.0" y2="606.0"/>
<line x1="348.0" y1="64.0" x2="348.0" y2="606.0"/>
<line x1="370.0" y1="64.0" x2="370.0" y2="606.0"/>
<line x1="392.0" y1="64.0" x2="392.0" y2="606.0"/>
<line x1="414.0" y1="64.0" x2="414.0" y2="606.0"/>
<line x1="436.0" y1="64.0" x2="436.0" y2="606.0"/>
<line x1="458.0" y1="64.0" x2="458.0" y2="606.0"/>
<line x1="480.0" y1="64.0" x2="480.0" y2="606.0"/>
<line x1="18.0" y1="86.0" x2="492.0" y2="86.0"/>
<line x1="18.0" y1="108.0" x2="492.0" y2="108.0"/>
<line x1="18.0" y1="130.0" x2="492.0" y2="130.0"/>
<line x1="18.0" y1="152.0" x2="492.0" y2="152.0"/>
<line x1="18.0" y1="174.0" x2="492.0" y2="174.0"/>
<line x1="18.0" y1="196.0" x2="492.0" y2="196.0"/>
<line x1="18.0" y1="218.0" x2="492.0" y2="218.0"/>
<line x1="18.0" y1="240.0" x2="492.0" y2="240.0"/>
<line x1="18.0" y1="262.0" x2="492.0" y2="262.0"/>
<line x1="18.0" y1="284.0" x2="492.0" y2="284.0"/>
<line x1="18.0" y1="306.0" x2="492.0" y2="306.0"/>
<line x1="18.0" y1="328.0" x2="492.0" y2="328.0"/>
<line x1="18.0" y1="350.0" x2="492.0" y2="350.0"/>
<line x1="18.0" y1="372.0" x2="492.0" y2="372.0"/>
<line x1="18.0" y1="394.0" x2="492.0" y2="394.0"/>
<line x1="18.0" y1="416.0" x2="492.0" y2="416.0"/>
<line x1="18.0" y1="438.0" x2="492.0" y2="438.0"/>
<line x1="18.0" y1="460.0" x2="492.0" y2="460.0"/>
<line x1="18.0" y1="482.0" x2="492.0" y2="482.0"/>
<line x1="18.0" y1="504.0" x2="492.0" y2="504.0"/>
<line x1="18.0" y1="526.0" x2="492.0" y2="526.0"/>
<line x1="18.0" y1="548.0" x2="492.0" y2="548.0"/>
<line x1="18.0" y1="570.0" x2="492.0" y2="570.0"/>
<line x1="18.0" y1="592.0" x2="492.0" y2="592.0"/>
</g>
<text x="32" y="84" font-size="10.8" font-weight="800" fill="#173630">A · TOP PLAN VIEW (HDR140 KEEP-OUT · 1:1 PROPORTIONAL)</text>
<rect x="124.0" y="118.0" width="171.1" height="442.5" rx="4" fill="none" stroke="#9b2226" stroke-width="1.4" stroke-dasharray="6 4"/>
<rect x="129.9" y="132.8" width="159.3" height="413.0" rx="4" fill="#efe5cf" stroke="#b45309" stroke-width="1.8"/>
<circle cx="140.2" cy="535.4" r="5.2" fill="#d4a017" stroke="#173630" stroke-width="1"/>
<circle cx="140.2" cy="535.4" r="2.2" fill="#fffefa"/>
<circle cx="140.2" cy="143.1" r="5.2" fill="#d4a017" stroke="#173630" stroke-width="1"/>
<circle cx="140.2" cy="143.1" r="2.2" fill="#fffefa"/>
<circle cx="278.9" cy="535.4" r="5.2" fill="#d4a017" stroke="#173630" stroke-width="1"/>
<circle cx="278.9" cy="535.4" r="2.2" fill="#fffefa"/>
<circle cx="278.9" cy="143.1" r="5.2" fill="#d4a017" stroke="#173630" stroke-width="1"/>
<circle cx="278.9" cy="143.1" r="2.2" fill="#fffefa"/>
<rect x="135.8" y="138.7" width="147.5" height="312.7" rx="3" fill="#f8f2e4" stroke="#64748b" stroke-width="2.2"/>
<g fill="#475569">
<circle cx="135.8" cy="141.0" r="1.2"/>
<circle cx="135.8" cy="449.0" r="1.2"/>
<circle cx="144.7" cy="141.0" r="1.2"/>
<circle cx="144.7" cy="449.0" r="1.2"/>
<circle cx="153.5" cy="141.0" r="1.2"/>
<circle cx="153.5" cy="449.0" r="1.2"/>
<circle cx="162.3" cy="141.0" r="1.2"/>
<circle cx="162.3" cy="449.0" r="1.2"/>
<circle cx="171.2" cy="141.0" r="1.2"/>
<circle cx="171.2" cy="449.0" r="1.2"/>
<circle cx="180.1" cy="141.0" r="1.2"/>
<circle cx="180.1" cy="449.0" r="1.2"/>
<circle cx="188.9" cy="141.0" r="1.2"/>
<circle cx="188.9" cy="449.0" r="1.2"/>
<circle cx="197.8" cy="141.0" r="1.2"/>
<circle cx="197.8" cy="449.0" r="1.2"/>
<circle cx="206.6" cy="141.0" r="1.2"/>
<circle cx="206.6" cy="449.0" r="1.2"/>
<circle cx="215.4" cy="141.0" r="1.2"/>
<circle cx="215.4" cy="449.0" r="1.2"/>
<circle cx="224.3" cy="141.0" r="1.2"/>
<circle cx="224.3" cy="449.0" r="1.2"/>
<circle cx="233.2" cy="141.0" r="1.2"/>
<circle cx="233.2" cy="449.0" r="1.2"/>
<circle cx="242.0" cy="141.0" r="1.2"/>
<circle cx="242.0" cy="449.0" r="1.2"/>
<circle cx="250.9" cy="141.0" r="1.2"/>
<circle cx="250.9" cy="449.0" r="1.2"/>
<circle cx="259.7" cy="141.0" r="1.2"/>
<circle cx="259.7" cy="449.0" r="1.2"/>
<circle cx="268.6" cy="141.0" r="1.2"/>
<circle cx="268.6" cy="449.0" r="1.2"/>
<circle cx="277.4" cy="141.0" r="1.2"/>
<circle cx="277.4" cy="449.0" r="1.2"/>
<circle cx="138.2" cy="147.5" r="1.2"/>
<circle cx="280.9" cy="147.5" r="1.2"/>
<circle cx="138.2" cy="156.3" r="1.2"/>
<circle cx="280.9" cy="156.3" r="1.2"/>
<circle cx="138.2" cy="165.2" r="1.2"/>
<circle cx="280.9" cy="165.2" r="1.2"/>
<circle cx="138.2" cy="174.1" r="1.2"/>
<circle cx="280.9" cy="174.1" r="1.2"/>
<circle cx="138.2" cy="182.9" r="1.2"/>
<circle cx="280.9" cy="182.9" r="1.2"/>
<circle cx="138.2" cy="191.8" r="1.2"/>
<circle cx="280.9" cy="191.8" r="1.2"/>
<circle cx="138.2" cy="200.6" r="1.2"/>
<circle cx="280.9" cy="200.6" r="1.2"/>
<circle cx="138.2" cy="209.4" r="1.2"/>
<circle cx="280.9" cy="209.4" r="1.2"/>
<circle cx="138.2" cy="218.3" r="1.2"/>
<circle cx="280.9" cy="218.3" r="1.2"/>
<circle cx="138.2" cy="227.2" r="1.2"/>
<circle cx="280.9" cy="227.2" r="1.2"/>
<circle cx="138.2" cy="236.0" r="1.2"/>
<circle cx="280.9" cy="236.0" r="1.2"/>
<circle cx="138.2" cy="244.9" r="1.2"/>
<circle cx="280.9" cy="244.9" r="1.2"/>
<circle cx="138.2" cy="253.7" r="1.2"/>
<circle cx="280.9" cy="253.7" r="1.2"/>
<circle cx="138.2" cy="262.6" r="1.2"/>
<circle cx="280.9" cy="262.6" r="1.2"/>
<circle cx="138.2" cy="271.4" r="1.2"/>
<circle cx="280.9" cy="271.4" r="1.2"/>
<circle cx="138.2" cy="280.2" r="1.2"/>
<circle cx="280.9" cy="280.2" r="1.2"/>
<circle cx="138.2" cy="289.1" r="1.2"/>
<circle cx="280.9" cy="289.1" r="1.2"/>
<circle cx="138.2" cy="298.0" r="1.2"/>
<circle cx="280.9" cy="298.0" r="1.2"/>
<circle cx="138.2" cy="306.8" r="1.2"/>
<circle cx="280.9" cy="306.8" r="1.2"/>
<circle cx="138.2" cy="315.6" r="1.2"/>
<circle cx="280.9" cy="315.6" r="1.2"/>
<circle cx="138.2" cy="324.5" r="1.2"/>
<circle cx="280.9" cy="324.5" r="1.2"/>
<circle cx="138.2" cy="333.4" r="1.2"/>
<circle cx="280.9" cy="333.4" r="1.2"/>
<circle cx="138.2" cy="342.2" r="1.2"/>
<circle cx="280.9" cy="342.2" r="1.2"/>
<circle cx="138.2" cy="351.1" r="1.2"/>
<circle cx="280.9" cy="351.1" r="1.2"/>
<circle cx="138.2" cy="359.9" r="1.2"/>
<circle cx="280.9" cy="359.9" r="1.2"/>
<circle cx="138.2" cy="368.8" r="1.2"/>
<circle cx="280.9" cy="368.8" r="1.2"/>
<circle cx="138.2" cy="377.6" r="1.2"/>
<circle cx="280.9" cy="377.6" r="1.2"/>
<circle cx="138.2" cy="386.4" r="1.2"/>
<circle cx="280.9" cy="386.4" r="1.2"/>
<circle cx="138.2" cy="395.3" r="1.2"/>
<circle cx="280.9" cy="395.3" r="1.2"/>
<circle cx="138.2" cy="404.2" r="1.2"/>
<circle cx="280.9" cy="404.2" r="1.2"/>
<circle cx="138.2" cy="413.0" r="1.2"/>
<circle cx="280.9" cy="413.0" r="1.2"/>
<circle cx="138.2" cy="421.9" r="1.2"/>
<circle cx="280.9" cy="421.9" r="1.2"/>
<circle cx="138.2" cy="430.7" r="1.2"/>
<circle cx="280.9" cy="430.7" r="1.2"/>
<circle cx="138.2" cy="439.6" r="1.2"/>
<circle cx="280.9" cy="439.6" r="1.2"/>
</g>
<circle cx="209.6" cy="295.0" r="51.6" fill="none" stroke="#b45309" stroke-width="1" stroke-dasharray="3 3" opacity="0.5"/>
<circle cx="254.3" cy="269.2" r="13.0" fill="#eef4fb" fill-opacity="0.45" stroke="#1e4985" stroke-width="1.6" stroke-dasharray="4 2.5"/>
<text x="254.3" y="272.2" text-anchor="middle" font-size="8.2" font-weight="700" fill="#1e4985">B0</text>
<circle cx="209.6" cy="243.4" r="13.0" fill="#eef4fb" fill-opacity="0.45" stroke="#1e4985" stroke-width="1.6" stroke-dasharray="4 2.5"/>
<text x="209.6" y="246.4" text-anchor="middle" font-size="8.2" font-weight="700" fill="#1e4985">B1</text>
<circle cx="164.8" cy="269.2" r="13.0" fill="#eef4fb" fill-opacity="0.45" stroke="#1e4985" stroke-width="1.6" stroke-dasharray="4 2.5"/>
<text x="164.8" y="272.2" text-anchor="middle" font-size="8.2" font-weight="700" fill="#1e4985">B2</text>
<circle cx="164.8" cy="320.8" r="13.0" fill="#eef4fb" fill-opacity="0.45" stroke="#1e4985" stroke-width="1.6" stroke-dasharray="4 2.5"/>
<text x="164.8" y="323.8" text-anchor="middle" font-size="8.2" font-weight="700" fill="#1e4985">B3</text>
<circle cx="209.6" cy="346.6" r="13.0" fill="#eef4fb" fill-opacity="0.45" stroke="#1e4985" stroke-width="1.6" stroke-dasharray="4 2.5"/>
<text x="209.6" y="349.6" text-anchor="middle" font-size="8.2" font-weight="700" fill="#1e4985">B4</text>
<circle cx="254.3" cy="320.8" r="13.0" fill="#eef4fb" fill-opacity="0.45" stroke="#1e4985" stroke-width="1.6" stroke-dasharray="4 2.5"/>
<text x="254.3" y="323.8" text-anchor="middle" font-size="8.2" font-weight="700" fill="#1e4985">B5</text>
<rect x="254.9" y="280.0" width="9.0" height="3.2" rx="1" transform="rotate(-15.0 259.4 281.6)" fill="#9b2226" opacity="0.9"/>
<rect x="241.6" y="256.9" width="9.0" height="3.2" rx="1" transform="rotate(-45.0 246.1 258.5)" fill="#9b2226" opacity="0.9"/>
<rect x="218.4" y="243.5" width="9.0" height="3.2" rx="1" transform="rotate(-75.0 222.9 245.1)" fill="#9b2226" opacity="0.9"/>
<rect x="191.7" y="243.5" width="9.0" height="3.2" rx="1" transform="rotate(-105.0 196.2 245.1)" fill="#9b2226" opacity="0.9"/>
<rect x="168.5" y="256.9" width="9.0" height="3.2" rx="1" transform="rotate(-135.0 173.0 258.5)" fill="#9b2226" opacity="0.9"/>
<rect x="155.2" y="280.0" width="9.0" height="3.2" rx="1" transform="rotate(-165.0 159.7 281.6)" fill="#9b2226" opacity="0.9"/>
<rect x="155.2" y="306.8" width="9.0" height="3.2" rx="1" transform="rotate(-195.0 159.7 308.4)" fill="#9b2226" opacity="0.9"/>
<rect x="168.5" y="329.9" width="9.0" height="3.2" rx="1" transform="rotate(-225.0 173.0 331.5)" fill="#9b2226" opacity="0.9"/>
<rect x="191.7" y="343.3" width="9.0" height="3.2" rx="1" transform="rotate(-255.0 196.2 344.9)" fill="#9b2226" opacity="0.9"/>
<rect x="218.4" y="343.3" width="9.0" height="3.2" rx="1" transform="rotate(-285.0 222.9 344.9)" fill="#9b2226" opacity="0.9"/>
<rect x="241.6" y="329.9" width="9.0" height="3.2" rx="1" transform="rotate(-315.0 246.1 331.5)" fill="#9b2226" opacity="0.9"/>
<rect x="254.9" y="306.8" width="9.0" height="3.2" rx="1" transform="rotate(-345.0 259.4 308.4)" fill="#9b2226" opacity="0.9"/>
<circle cx="261.2" cy="295.0" r="13.0" fill="#fce7cc" stroke="#b45309" stroke-width="2.4"/>
<circle cx="274.2" cy="295.0" r="2.7" fill="#fffefa" stroke="#173630" stroke-width="1.1"/>
<text x="261.2" y="298.2" text-anchor="middle" font-size="8.6" font-weight="800" fill="#b45309">T0</text>
<circle cx="235.4" cy="250.3" r="13.0" fill="#fce7cc" stroke="#b45309" stroke-width="2.4"/>
<circle cx="241.9" cy="239.1" r="2.7" fill="#fffefa" stroke="#173630" stroke-width="1.1"/>
<text x="235.4" y="253.5" text-anchor="middle" font-size="8.6" font-weight="800" fill="#b45309">T1</text>
<circle cx="183.7" cy="250.3" r="13.0" fill="#fce7cc" stroke="#b45309" stroke-width="2.4"/>
<circle cx="177.2" cy="239.1" r="2.7" fill="#fffefa" stroke="#173630" stroke-width="1.1"/>
<text x="183.7" y="253.5" text-anchor="middle" font-size="8.6" font-weight="800" fill="#b45309">T2</text>
<circle cx="157.9" cy="295.0" r="13.0" fill="#fce7cc" stroke="#b45309" stroke-width="2.4"/>
<circle cx="144.9" cy="295.0" r="2.7" fill="#fffefa" stroke="#173630" stroke-width="1.1"/>
<text x="157.9" y="298.2" text-anchor="middle" font-size="8.6" font-weight="800" fill="#b45309">T3</text>
<circle cx="183.7" cy="339.7" r="13.0" fill="#fce7cc" stroke="#b45309" stroke-width="2.4"/>
<circle cx="177.2" cy="350.9" r="2.7" fill="#fffefa" stroke="#173630" stroke-width="1.1"/>
<text x="183.7" y="342.9" text-anchor="middle" font-size="8.6" font-weight="800" fill="#b45309">T4</text>
<circle cx="235.4" cy="339.7" r="13.0" fill="#fce7cc" stroke="#b45309" stroke-width="2.4"/>
<circle cx="241.9" cy="350.9" r="2.7" fill="#fffefa" stroke="#173630" stroke-width="1.1"/>
<text x="235.4" y="342.9" text-anchor="middle" font-size="8.6" font-weight="800" fill="#b45309">T5</text>
<text x="209.6" y="291.0" text-anchor="middle" font-size="8.4" font-weight="800" fill="#173630">12-NODE</text>
<text x="209.6" y="302.0" text-anchor="middle" font-size="8.1" font-weight="700" fill="#b45309">GENUS-1 TORUS</text>
<rect x="285.2" y="288.5" width="16" height="13" rx="1.5" fill="#d4a017" stroke="#173630" stroke-width="1.1"/>
<text x="293.2" y="298.0" text-anchor="middle" font-size="7.6" font-weight="800" fill="#173630">P1</text>
<rect x="285.2" y="377.0" width="16" height="13" rx="1.5" fill="#d4a017" stroke="#173630" stroke-width="1.1"/>
<text x="293.2" y="386.5" text-anchor="middle" font-size="7.6" font-weight="800" fill="#173630">P2</text>
<rect x="138.8" y="463.2" width="141.6" height="70.8" rx="4" fill="#e2ede5" stroke="#186b60" stroke-width="1.3"/>
<text x="209.6" y="482.2" text-anchor="middle" font-size="8.4" font-weight="800" fill="#173630">BIAS &amp; INTEROCEPTION</text>
<text x="209.6" y="498.2" text-anchor="middle" font-size="7.7" fill="#3d4d47">12-ch SPI DAC (SMV123x)</text>
<text x="209.6" y="512.2" text-anchor="middle" font-size="7.7" fill="#3d4d47">I-Q tap + coax → Card 2A</text>
<line x1="124.0" y1="118.0" x2="124.0" y2="102.0" stroke="#9b2226" stroke-width="0.8" stroke-dasharray="2 2"/>
<line x1="295.1" y1="118.0" x2="295.1" y2="102.0" stroke="#9b2226" stroke-width="0.8" stroke-dasharray="2 2"/>
<line x1="124.0" y1="102.0" x2="295.1" y2="102.0" stroke="#9b2226" stroke-width="1.1" marker-start="url(#rf-arr-dim-start)" marker-end="url(#rf-arr-dim)"/>
<text x="209.6" y="97.0" text-anchor="middle" font-size="9.2" font-weight="650" fill="#9b2226">58.0 mm HDR140 (x = 30..88)</text>
<line x1="129.9" y1="545.8" x2="129.9" y2="586.0" stroke="#b45309" stroke-width="0.8" stroke-dasharray="2 2"/>
<line x1="289.2" y1="545.8" x2="289.2" y2="586.0" stroke="#b45309" stroke-width="0.8" stroke-dasharray="2 2"/>
<line x1="129.9" y1="586.0" x2="289.2" y2="586.0" stroke="#b45309" stroke-width="1.1" marker-start="url(#rf-arr-dim-start)" marker-end="url(#rf-arr-dim)"/>
<text x="209.6" y="598.0" text-anchor="middle" font-size="9.2" font-weight="650" fill="#b45309">54.0 mm PCB</text>
<line x1="124.0" y1="118.0" x2="74.0" y2="118.0" stroke="#9b2226" stroke-width="0.8" stroke-dasharray="2 2"/>
<line x1="124.0" y1="560.5" x2="74.0" y2="560.5" stroke="#9b2226" stroke-width="0.8" stroke-dasharray="2 2"/>
<line x1="74.0" y1="118.0" x2="74.0" y2="560.5" stroke="#9b2226" stroke-width="1.1" marker-start="url(#rf-arr-dim-start)" marker-end="url(#rf-arr-dim)"/>
<text transform="rotate(-90 66.0 339.2)" x="66.0" y="339.2" text-anchor="middle" font-size="9.2" font-weight="650" fill="#9b2226">150.0 mm HDR140 (y = −75..+75)</text>
<line x1="129.9" y1="132.8" x2="102.0" y2="132.8" stroke="#b45309" stroke-width="0.8" stroke-dasharray="2 2"/>
<line x1="129.9" y1="545.8" x2="102.0" y2="545.8" stroke="#b45309" stroke-width="0.8" stroke-dasharray="2 2"/>
<line x1="102.0" y1="132.8" x2="102.0" y2="545.8" stroke="#b45309" stroke-width="1.1" marker-start="url(#rf-arr-dim-start)" marker-end="url(#rf-arr-dim)"/>
<text transform="rotate(-90 94.0 339.2)" x="94.0" y="339.2" text-anchor="middle" font-size="9.2" font-weight="650" fill="#b45309">140.0 mm PCB</text>
<path d="M301.2 295.0 L316 376" stroke="#8f6d10" stroke-width="1" stroke-dasharray="3 2" fill="none"/>
<path d="M301.2 383.5 L316 388" stroke="#8f6d10" stroke-width="1" stroke-dasharray="3 2" fill="none"/>
<rect x="316" y="116" width="166" height="36" rx="5" fill="#fffefa" fill-opacity="0.95" stroke="#b45309" stroke-width="1"/>
<text x="322" y="128" font-size="8.7" font-weight="750" fill="#b45309">L1 Top: 6× Ø8.8 mm</text>
<text x="322" y="142" font-size="8.7" font-weight="500" fill="#3d4d47">copper split-rings (T0–T5)</text>
<rect x="316" y="162" width="166" height="36" rx="5" fill="#fffefa" fill-opacity="0.95" stroke="#1e4985" stroke-width="1"/>
<text x="322" y="174" font-size="8.7" font-weight="750" fill="#1e4985">L3 Embedded: 6× rings</text>
<text x="322" y="188" font-size="8.7" font-weight="500" fill="#3d4d47">(B0–B5), rotated 30°</text>
<rect x="316" y="208" width="166" height="50" rx="5" fill="#fffefa" fill-opacity="0.95" stroke="#9b2226" stroke-width="1"/>
<text x="322" y="220" font-size="8.7" font-weight="750" fill="#9b2226">L2 Broadside slots:</text>
<text x="322" y="234" font-size="8.7" font-weight="500" fill="#3d4d47">12× vertical H-coupling</text>
<text x="322" y="248" font-size="8.7" font-weight="500" fill="#3d4d47">non-planar torus (0 crossovers)</text>
<rect x="316" y="270" width="166" height="50" rx="5" fill="#fffefa" fill-opacity="0.95" stroke="#475569" stroke-width="1"/>
<text x="322" y="282" font-size="8.7" font-weight="750" fill="#475569">SIW via fence ≤ 2.5 mm</text>
<text x="322" y="296" font-size="8.7" font-weight="500" fill="#3d4d47">+ 50×106 mm shield frame</text>
<text x="322" y="310" font-size="8.7" font-weight="500" fill="#3d4d47">(&gt; 60 dB @ 160 kHz)</text>
<rect x="316" y="364" width="166" height="50" rx="5" fill="#fffefa" fill-opacity="0.95" stroke="#8f6d10" stroke-width="1"/>
<text x="322" y="376" font-size="8.7" font-weight="750" fill="#8f6d10">P1 &amp; P2: Edge-launch SMA</text>
<text x="322" y="390" font-size="8.7" font-weight="500" fill="#3d4d47">flush to x = 88 mm hatch</text>
<text x="322" y="404" font-size="8.7" font-weight="500" fill="#3d4d47">for 6.3 GHz NanoVNA</text>
<rect x="316" y="484" width="166" height="50" rx="5" fill="#fffefa" fill-opacity="0.95" stroke="#186b60" stroke-width="1"/>
<text x="322" y="496" font-size="8.7" font-weight="750" fill="#186b60">Grounded bias (INS-51):</text>
<text x="322" y="510" font-size="8.7" font-weight="500" fill="#3d4d47">AD7380 + TMP117 errors</text>
<text x="322" y="524" font-size="8.7" font-weight="500" fill="#3d4d47">from Card 2A M.2 FPGA</text>
<rect x="504" y="64" width="438" height="264" rx="9" fill="#f7faf8" stroke="#cbd5cf" stroke-width="1.2"/>
<text x="518" y="84" font-size="10.8" font-weight="800" fill="#173630">B · Z-AXIS CLEARANCE INSIDE HDR140 (22.5 mm CAP)</text>
<rect x="556" y="104.0" width="290" height="10" fill="#cbd5e1" stroke="#173630" stroke-width="1.1"/>
<text x="701" y="111.8" text-anchor="middle" font-size="8.2" font-weight="750" fill="#173630">INS-15 THERMAL BAFFLE CEILING (z = 44.0 mm)</text>
<rect x="556" y="294.0" width="290" height="10" fill="#94a3b8" stroke="#173630" stroke-width="1.1"/>
<text x="701" y="302.2" text-anchor="middle" font-size="8.2" font-weight="750" fill="#fffefa">PLINTH FLOOR DATUM (z = 21.5 mm)</text>
<rect x="572" y="114.0" width="258" height="67.2" fill="#d6ece7" fill-opacity="0.45"/>
<text x="701" y="151.1" text-anchor="middle" font-size="9.8" font-weight="800" fill="#186b60">8.4 mm CLEARANCE HEADROOM</text>
<rect x="578" y="181.2" width="218" height="76.0" rx="2" fill="#e2e8f0" fill-opacity="0.82" stroke="#475569" stroke-width="2"/>
<text x="687" y="215.2" text-anchor="middle" font-size="9.2" font-weight="750" fill="#173630">Nickel-Silver RF Shield Can</text>
<text x="687" y="229.2" text-anchor="middle" font-size="8.3" fill="#3d4d47">9.5 mm tall · cutaway lid · z_max = 35.6 mm</text>
<rect x="810" y="241.2" width="24" height="16" fill="#d4a017" stroke="#173630" stroke-width="1"/>
<text x="822" y="237.2" text-anchor="middle" font-size="8" font-weight="700" fill="#173630">SMA</text>
<rect x="572" y="257.2" width="244" height="12.8" fill="#d97706" stroke="#173630" stroke-width="1.1"/>
<text x="694" y="266.6" text-anchor="middle" font-size="8.2" font-weight="800" fill="#fffefa">6-LAYER HYBRID PCB (1.6 mm)</text>
<rect x="584" y="270.0" width="12" height="24.0" fill="#d4a017" stroke="#173630" stroke-width="1"/>
<rect x="796" y="270.0" width="12" height="24.0" fill="#d4a017" stroke="#173630" stroke-width="1"/>
<text x="696" y="285.5" text-anchor="middle" font-size="8.6" font-weight="650" fill="#3d4d47">4× M2.5 brass standoffs (3.0 mm)</text>
<line x1="556.0" y1="114.0" x2="534.0" y2="114.0" stroke="#9b2226" stroke-width="0.8" stroke-dasharray="2 2"/>
<line x1="556.0" y1="294.0" x2="534.0" y2="294.0" stroke="#9b2226" stroke-width="0.8" stroke-dasharray="2 2"/>
<line x1="534.0" y1="114.0" x2="534.0" y2="294.0" stroke="#9b2226" stroke-width="1.1" marker-start="url(#rf-arr-dim-start)" marker-end="url(#rf-arr-dim)"/>
<text transform="rotate(-90 526.0 204.0)" x="526.0" y="204.0" text-anchor="middle" font-size="9.2" font-weight="650" fill="#9b2226">22.5 mm HDR140</text>
<line x1="846.0" y1="181.2" x2="872.0" y2="181.2" stroke="#173630" stroke-width="0.8" stroke-dasharray="2 2"/>
<line x1="846.0" y1="294.0" x2="872.0" y2="294.0" stroke="#173630" stroke-width="0.8" stroke-dasharray="2 2"/>
<line x1="872.0" y1="181.2" x2="872.0" y2="294.0" stroke="#173630" stroke-width="1.1" marker-start="url(#rf-arr-dim-start)" marker-end="url(#rf-arr-dim)"/>
<text transform="rotate(-90 884.0 237.6)" x="884.0" y="237.6" text-anchor="middle" font-size="9.2" font-weight="650" fill="#173630">14.1 mm stack</text>
<line x1="846.0" y1="114.0" x2="872.0" y2="114.0" stroke="#186b60" stroke-width="0.8" stroke-dasharray="2 2"/>
<line x1="846.0" y1="181.2" x2="872.0" y2="181.2" stroke="#186b60" stroke-width="0.8" stroke-dasharray="2 2"/>
<line x1="872.0" y1="114.0" x2="872.0" y2="181.2" stroke="#186b60" stroke-width="1.1" marker-start="url(#rf-arr-dim-start)" marker-end="url(#rf-arr-dim)"/>
<text transform="rotate(-90 884.0 147.6)" x="884.0" y="147.6" text-anchor="middle" font-size="9.2" font-weight="650" fill="#186b60">8.4 mm</text>
<rect x="504" y="342" width="438" height="264" rx="9" fill="#f7faf8" stroke="#cbd5cf" stroke-width="1.2"/>
<text x="518" y="362" font-size="10.8" font-weight="800" fill="#173630">C · MAGNIFIED 6-LAYER HYBRID STACKUP (1.60 mm)</text>
<rect x="518" y="374" width="218" height="14" fill="#d97706" stroke="#173630" stroke-width="0.7"/>
<text x="524" y="384.1" font-size="8.3" font-weight="750" fill="#fffefa">L1 · RF Top (Cu 1 oz)</text>
<text x="744" y="384.1" font-size="8.2" fill="#3d4d47">6× split-rings (T0–T5) + SMV123x</text>
<rect x="518" y="390" width="218" height="24" fill="#efe5cf" stroke="#173630" stroke-width="0.7"/>
<text x="524" y="405.1" font-size="8.3" font-weight="750" fill="#173630">Core 1 · RO4003C (0.508 mm)</text>
<text x="744" y="405.1" font-size="8.2" fill="#3d4d47">ε_r = 3.55 · tan δ = 0.0027 · λ_g = 27.4</text>
<rect x="518" y="416" width="218" height="14" fill="#64748b" stroke="#173630" stroke-width="0.7"/>
<text x="524" y="426.1" font-size="8.3" font-weight="750" fill="#fffefa">L2 · Internal RF GND (slot)</text>
<text x="744" y="426.1" font-size="8.2" fill="#3d4d47">Broadside aperture → genus-1 torus</text>
<rect x="518" y="432" width="218" height="24" fill="#efe5cf" stroke="#173630" stroke-width="0.7"/>
<text x="524" y="447.1" font-size="8.3" font-weight="750" fill="#173630">Core 2 · RO4003C (0.508 mm)</text>
<text x="744" y="447.1" font-size="8.2" fill="#3d4d47">Symmetric embedded stripline cavity</text>
<rect x="518" y="458" width="218" height="14" fill="#2563eb" stroke="#173630" stroke-width="0.7"/>
<text x="524" y="468.1" font-size="8.3" font-weight="750" fill="#fffefa">L3 · RF Embedded (Cu 1 oz)</text>
<text x="744" y="468.1" font-size="8.2" fill="#3d4d47">6× rings (B0–B5, rotated 30°)</text>
<rect x="518" y="474" width="218" height="14" fill="#334155" stroke="#173630" stroke-width="0.7"/>
<text x="524" y="484.1" font-size="8.3" font-weight="750" fill="#fffefa">L4 · Solid Faraday GND</text>
<text x="744" y="484.1" font-size="8.2" fill="#3d4d47">Unbroken RF / digital EMI shield</text>
<rect x="518" y="490" width="218" height="18" fill="#d6e6da" stroke="#173630" stroke-width="0.7"/>
<text x="524" y="502.1" font-size="8.3" font-weight="750" fill="#173630">Prepreg · FR-4 (0.35 mm)</text>
<text x="744" y="502.1" font-size="8.2" fill="#3d4d47">Standard low-cost digital stack</text>
<rect x="518" y="510" width="218" height="13" fill="#186b60" stroke="#173630" stroke-width="0.7"/>
<text x="524" y="519.6" font-size="8.3" font-weight="750" fill="#fffefa">L5 · Digital Power &amp; SPI</text>
<text x="744" y="519.6" font-size="8.2" fill="#3d4d47">Low-noise 3.3 V / 5 V LDOs + DACs</text>
<rect x="518" y="525" width="218" height="13" fill="#0f5249" stroke="#173630" stroke-width="0.7"/>
<text x="524" y="534.6" font-size="8.3" font-weight="750" fill="#fffefa">L6 · Bottom Bias &amp; Readout</text>
<text x="744" y="534.6" font-size="8.2" fill="#3d4d47">λ/4 chokes + envelope/I-Q tap</text>
<rect x="710" y="416" width="16" height="14" fill="#9b2226"/>
<line x1="718" y1="400" x2="718" y2="446" stroke="#9b2226" stroke-width="1.8" marker-start="url(#rf-arr-crimson-start)" marker-end="url(#rf-arr-crimson)"/>
<rect x="518" y="558" width="410" height="38" rx="6" fill="#fdf6e3" stroke="#8f6d10" stroke-width="1.1"/>
<text x="723" y="573" text-anchor="middle" font-size="8.2" font-weight="800" fill="#6b5006">f₀ = 5.80 GHz · Q_u ≈ 150–300 · τ ≈ 8–16 ns · Settle &lt; 150 ns (30,000× faster)</text>
<text x="723" y="587" text-anchor="middle" font-size="8.0" fill="#7c5d0a">Isolation &gt; 60 dB @ 160 kHz · ≤ 2.0 W (Card 2A+2B ≤ 5.0 W) · Round-26 R26.1–R26.4</text>
</svg>
</div>
<!-- COMPUTE_SVG:CARD2B_RF_PCB:END -->

- **Why `5.8 GHz` on Rogers `RO4003C` (Derived).** At `5.8 GHz`, frequency separation from the `160 kHz` piezo bridges exceeds `36,000×`, and the guided wavelength in `RO4003C` (`ε_r = 3.55`, `tan δ = 0.0027`) shrinks to `λ_g ≈ 27.4 mm` (`λ_g/2 ≈ 13.7 mm`), giving split-ring resonators about `8.8 mm` wide. Twelve coupled resonators therefore fit on one card and can be characterised completely on a standard `6.3 GHz` NanoVNA.
- **Building a true non-planar torus on a flat board.** A 12-node toroidal Tonnetz (`INS-54`) is non-planar and would require messy crossovers on a single layer. The 6-layer hybrid stack puts **6 resonators on L1 (`RO4003C`)** and **6 resonators on L3 (`RO4003C`)**, coupled vertically through precision broadside aperture slots in **L2 (internal RF ground)** above an unbroken **L4 shield ground** and **L5–L6 FR-4** digital bias/SPI layers. Every node connects symmetrically (`W = Wᵀ`) to its toroidal neighbours.
- **Isolation, speed and full mode addressability.** Stitched SIW ground-via fences (pitch under `2.5 mm`) and a nickel-silver RF shield can deliver over `60 dB` isolation from the piezo drivers and an unloaded `Q_u ≈ 150–300` (`τ ≈ 8–16 ns`, full coherent settling under `150 ns` — over `30,000×` faster than a `10 ms` acoustic frame). Varactor diodes (`SMV123x`) under `Card 2A` FPGA DAC control tune each node's frequency and coupling, while Schottky or SiGe marginal-oscillator cells tune the Hopf bifurcation threshold (`μ`) and return amplitude and phase to the FPGA. Because every one of the 12 modes is directly tuned and read, `Card 2B` achieves high programmability (`Axis 4 ≈ 0.5–1.0`) within a `≤ 2.0 W` thermal envelope.
- **Grounded afferent interoception (`INS-51`).** The FPGA continuously feeds live `{{c:haptic_pzt.adc_fallback_mpn}}` echo mismatch, air-temperature drift and ring-lock slip into the varactor biases so the RF torus stays grounded to the physical chamber. In solid-FEM benchmarks (`INS-51`), an ungrounded torus degraded tracking (`0.210` to `0.282` NRMSE), whereas a grounded Heart + Mind beat every single-organ baseline (`0.195` overall, `0.258` across `22.9 %` sensor blackouts, `0.9562` early-cliff AUROC).
- **Bring-up ladder (`Round-26`, Open).** `R26.1 (FILTER)`: NanoVNA confirms `5.8 GHz` comb, `Q_u ≥ 150` and `> 60 dB` isolation at `160 kHz`. `R26.2 (MEMORY)`: verify winding persistence across a `200 ms` sensor blackout. `R26.3 (ERROR_CORRECTION)`: hold phase lock within `5°` under `±1 K` plinth warming. `R26.4 (FIXED_POINT)`: match the digital twin at `≥ 0.90` parity and `> 0.90` early-cliff AUROC.

<a id="toroidal-or-spherical-optical-chamber"></a>

### Toroidal or spherical optical chamber? A two-axis verdict (Derived & Design decision; Rung 3 Open)

Choosing between a **toroidal** and a **spherical/geodesic** optical compute chamber is not an either/or contest — topology, chirality physics and the programme's compute-optimisation study (`Optimizing Compute`) resolve it cleanly along two axes: **across functional organs** and **across hardware rungs**.

| Property | Toroid / planar φ-annulus (`χ = 0`) | Geodesic spherical shell (`χ = 2`, `GP(f,0)`) | Architectural consequence |
|---|---|---|---|
| **Euler curvature** (`P − H₇ = 6χ`, Derived) | `0` forced curvature defects: flat 6-regular hexagonal / 12-node Tonnetz lattice | `12` pentagonal curvature defects: isotropic 12-port spherical 5-design | Torus fits uniform periodic phase clocks; geodesic fits isotropic 3D bulk inference |
| **Loops (`π₁`, Documented)** | Non-contractible winding cycles (`π₁ = ℤ²`) | Simply connected (`π₁ = 0`); every loop contracts | **Toroid owns the Heart** (persistent winding/phase context); **Geodesic owns the Mind** (strictly contractive bulk inference) |
| **Wave-active surface & mode count** | 1D loop on a 3D ring (`Bekenstein fraction ~10⁻⁵⁰`; 12-port `Axis 4 ~10⁻³`) | Full 2D wave-active closed surface maximizing usable modes per volume | Toroid is simpler at Rung 1.5–2; **Geodesic wins asymptotically at Rung 3** |
| **Degeneracy & birefringence** | Clean planar TE/TM TIR; printed photopolymer resin rings are limited to `Q ≈ 10–100` (depth `~10` passes) | Bare spheres are degenerate; textured or internal split-and-mix shells break degeneracy. Single-handed chiral `srs` gyroids leak `|ξ| = 0.004–0.021`, whereas **achiral or mirror-paired double-gyroids** drop `|ξ| < 10⁻¹²` (Simulated) | Outer symmetry must pair with internal texture, and any Rung 3 geodesic shell must be **achiral or mirror-paired double-gyroid**, never single-handed chiral `srs` |
| **Mechanical envelope** | Planar `3.5 mm` φ-annulus (`R_out = 23 mm`, `R_in = 14.2 mm`) fits inside Rev S `HDR140` (`22.5 mm` tall) | `Ø140–160 mm` 3D shell cannot fit `HDR140`, but fits easily inside the Ultimate Barrel `T9` plinth (`Ø1,240 × 550 mm`) | Packaging reinforces the rung progression |

- **At Rung 2 (`Card 3`, Desktop `HDR140`):** The **planar φ-annulus** (`R_out = 23.0 mm`, `R_in = R_out / φ = 14.2 mm`, `24` paired outer/inner Gaussian bulb taps supporting outer and inner toroidal whispering-gallery modes plus a central 12-beam interference pocket) serves as the compact **Optical Heart** beside a flat `Sb₂S₃`/`SiN` **Optical Mind** and the `M04` `K-1` photorefractive phase-conjugate mirror, while `Card 2A` stays permanently installed in the M.2 slot.

<!-- COMPUTE_SVG:PLINTH_OPTICAL_R2:BEGIN -->
<div class="diagram">
<svg viewBox="0 0 960 600" role="group" aria-labelledby="po-title po-desc" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,-apple-system,Segoe UI,sans-serif">
<title id="po-title">CAD blueprint of Rev S plinth optical floorplan for M03 R2, M04 R2 and permanent Card 2A</title>
<desc id="po-desc">Exact coordinate floorplan of the Ø188 mm Rev S plinth backplane showing HDR140 partitioned into the Master Light Seed rail, Sb2S3/SiN Optical Mind on a micro-channel cold plate, and the 12-laser 24-tap planar phi-annulus Optical Heart, linked by a rigid optical bridge to the HDR141 K-1 Fe:LiNbO3 crystal store and passive phase-conjugate mirror, with the permanent Card 2A FPGA in the M.2 slot. Right panel magnifies the golden-ratio phi-annulus and bottom panel shows the 22.5 mm Z-axis elevation.</desc>
<rect x="0" y="0" width="960" height="600" rx="12" fill="#fffefa" stroke="#cbd5cf" stroke-width="1"/>
<defs>
<marker id="po-arr-teal" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#186b60"/></marker>
<marker id="po-arr-teal-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#186b60"/></marker>
<marker id="po-arr-gold" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#8f6d10"/></marker>
<marker id="po-arr-gold-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#8f6d10"/></marker>
<marker id="po-arr-purple" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#6b3fa0"/></marker>
<marker id="po-arr-purple-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#6b3fa0"/></marker>
<marker id="po-arr-blue" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#1e4985"/></marker>
<marker id="po-arr-blue-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#1e4985"/></marker>
<marker id="po-arr-copper" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#b45309"/></marker>
<marker id="po-arr-copper-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#b45309"/></marker>
<marker id="po-arr-crimson" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#9b2226"/></marker>
<marker id="po-arr-crimson-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#9b2226"/></marker>
<marker id="po-arr-dim" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#5e6f68"/></marker>
<marker id="po-arr-dim-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#5e6f68"/></marker>
</defs>
<rect x="1" y="1" width="958" height="52" rx="11" fill="#f2f5ef"/>
<line x1="1" y1="53" x2="959" y2="53" stroke="#cbd5cf" stroke-width="1"/>
<text x="20" y="24" font-size="13.2" font-weight="800" letter-spacing="0.35" fill="#173630">CAD BLUEPRINT · REV S PLINTH OPTICAL FLOORPLAN (M03 R2 + M04 R2 + PERMANENT CARD 2A)</text>
<text x="20" y="42" font-size="10.2" fill="#3d4d47">Stages T5–T6 · Exact coordinates on Ø188 mm backplane · HDR140 3-zone optical bay + HDR141 K-1 PCM + M.2 FPGA Verifier</text>
<rect x="776.8" y="14" width="165.2" height="24" rx="5" fill="#fffefa" stroke="#186b60" stroke-width="1.1"/>
<text x="859.4" y="29.5" text-anchor="middle" font-size="9" font-weight="750" letter-spacing="0.4" fill="#186b60">DERIVED CAD · LOOP OPEN</text>
<rect x="18" y="64" width="600" height="380" rx="9" fill="#f7faf8" stroke="#cbd5cf" stroke-width="1.2"/>
<g stroke="#cbd5cf" stroke-width="0.5" opacity="0.42">
<line x1="38.0" y1="64.0" x2="38.0" y2="444.0"/>
<line x1="58.0" y1="64.0" x2="58.0" y2="444.0"/>
<line x1="78.0" y1="64.0" x2="78.0" y2="444.0"/>
<line x1="98.0" y1="64.0" x2="98.0" y2="444.0"/>
<line x1="118.0" y1="64.0" x2="118.0" y2="444.0"/>
<line x1="138.0" y1="64.0" x2="138.0" y2="444.0"/>
<line x1="158.0" y1="64.0" x2="158.0" y2="444.0"/>
<line x1="178.0" y1="64.0" x2="178.0" y2="444.0"/>
<line x1="198.0" y1="64.0" x2="198.0" y2="444.0"/>
<line x1="218.0" y1="64.0" x2="218.0" y2="444.0"/>
<line x1="238.0" y1="64.0" x2="238.0" y2="444.0"/>
<line x1="258.0" y1="64.0" x2="258.0" y2="444.0"/>
<line x1="278.0" y1="64.0" x2="278.0" y2="444.0"/>
<line x1="298.0" y1="64.0" x2="298.0" y2="444.0"/>
<line x1="318.0" y1="64.0" x2="318.0" y2="444.0"/>
<line x1="338.0" y1="64.0" x2="338.0" y2="444.0"/>
<line x1="358.0" y1="64.0" x2="358.0" y2="444.0"/>
<line x1="378.0" y1="64.0" x2="378.0" y2="444.0"/>
<line x1="398.0" y1="64.0" x2="398.0" y2="444.0"/>
<line x1="418.0" y1="64.0" x2="418.0" y2="444.0"/>
<line x1="438.0" y1="64.0" x2="438.0" y2="444.0"/>
<line x1="458.0" y1="64.0" x2="458.0" y2="444.0"/>
<line x1="478.0" y1="64.0" x2="478.0" y2="444.0"/>
<line x1="498.0" y1="64.0" x2="498.0" y2="444.0"/>
<line x1="518.0" y1="64.0" x2="518.0" y2="444.0"/>
<line x1="538.0" y1="64.0" x2="538.0" y2="444.0"/>
<line x1="558.0" y1="64.0" x2="558.0" y2="444.0"/>
<line x1="578.0" y1="64.0" x2="578.0" y2="444.0"/>
<line x1="598.0" y1="64.0" x2="598.0" y2="444.0"/>
<line x1="18.0" y1="84.0" x2="618.0" y2="84.0"/>
<line x1="18.0" y1="104.0" x2="618.0" y2="104.0"/>
<line x1="18.0" y1="124.0" x2="618.0" y2="124.0"/>
<line x1="18.0" y1="144.0" x2="618.0" y2="144.0"/>
<line x1="18.0" y1="164.0" x2="618.0" y2="164.0"/>
<line x1="18.0" y1="184.0" x2="618.0" y2="184.0"/>
<line x1="18.0" y1="204.0" x2="618.0" y2="204.0"/>
<line x1="18.0" y1="224.0" x2="618.0" y2="224.0"/>
<line x1="18.0" y1="244.0" x2="618.0" y2="244.0"/>
<line x1="18.0" y1="264.0" x2="618.0" y2="264.0"/>
<line x1="18.0" y1="284.0" x2="618.0" y2="284.0"/>
<line x1="18.0" y1="304.0" x2="618.0" y2="304.0"/>
<line x1="18.0" y1="324.0" x2="618.0" y2="324.0"/>
<line x1="18.0" y1="344.0" x2="618.0" y2="344.0"/>
<line x1="18.0" y1="364.0" x2="618.0" y2="364.0"/>
<line x1="18.0" y1="384.0" x2="618.0" y2="384.0"/>
<line x1="18.0" y1="404.0" x2="618.0" y2="404.0"/>
<line x1="18.0" y1="424.0" x2="618.0" y2="424.0"/>
</g>
<text x="32" y="84" font-size="10.8" font-weight="800" fill="#173630">A · PLINTH FLOORPLAN (TRUE REV S mm DATUMS)</text>
<circle cx="352.0" cy="260.0" r="158.4" fill="none" stroke="#cbd5cf" stroke-width="1.2" stroke-dasharray="6 4"/>
<circle cx="352.0" cy="260.0" r="124.1" fill="#f2f5ef" fill-opacity="0.55" stroke="#186b60" stroke-width="1.5"/>
<text x="306.0" y="153.9" text-anchor="middle" font-size="8.2" font-weight="700" fill="#186b60">Ø188 mm Backplane</text>
<text x="352.0" y="430.4" text-anchor="middle" font-size="8.0" fill="#5e6f68">Dashed reference: Ø240 mm glass cylinder ID</text>
<line x1="342.0" y1="260.0" x2="362.0" y2="260.0" stroke="#5e6f68" stroke-width="0.9"/>
<line x1="352.0" y1="250.0" x2="352.0" y2="270.0" stroke="#5e6f68" stroke-width="0.9"/>
<text x="357.0" y="271.0" font-size="7.8" fill="#5e6f68">(0,0)</text>
<rect x="209.4" y="312.8" width="55.4" height="79.2" rx="4" fill="#f4eff9" stroke="#6b3fa0" stroke-width="1.6"/>
<rect x="230.6" y="345.8" width="13.2" height="13.2" transform="rotate(22 237.2 352.4)" fill="#c084fc" stroke="#6b3fa0" stroke-width="1.6"/>
<text x="237.2" y="324.8" text-anchor="middle" font-size="8.0" font-weight="800" fill="#6b3fa0">HDR141</text>
<rect x="30" y="328" width="160" height="58" rx="6" fill="#fffefa" stroke="#6b3fa0" stroke-width="1.2"/>
<text x="110" y="344" text-anchor="middle" font-size="8.8" font-weight="800" fill="#6b3fa0">M04 · K-1 Fe:LiNbO₃</text>
<text x="110" y="358" text-anchor="middle" font-size="8.1" fill="#3d4d47">10×10×10 mm Store + PCM</text>
<text x="110" y="372" text-anchor="middle" font-size="7.9" fill="#5e6f68">x=−108..−66, y=−100..−40</text>
<line x1="190" y1="356" x2="209.4" y2="352.4" stroke="#6b3fa0" stroke-width="1.1" stroke-dasharray="3 2"/>
<rect x="254.3" y="186.1" width="89.8" height="31.7" rx="4" fill="#fdeeee" stroke="#9b2226" stroke-width="1.6"/>
<text x="299.2" y="199.1" text-anchor="middle" font-size="7.3" font-weight="800" fill="#9b2226">CARD 2A · M.2 FPGA</text>
<text x="299.2" y="210.6" text-anchor="middle" font-size="6.8" fill="#6b1d23">PERMANENT VERIFIER</text>
<rect x="207.3" y="241.5" width="46" height="26" rx="4" fill="#e2ede5" stroke="#186b60" stroke-width="1.4"/>
<text x="230.3" y="253.0" text-anchor="middle" font-size="8.0" font-weight="800" fill="#186b60">M02</text>
<text x="230.3" y="263.0" text-anchor="middle" font-size="7.2" fill="#3d4d47">12-fibre</text>
<rect x="391.6" y="161.0" width="76.6" height="198.0" rx="4" fill="#fffefa" stroke="#173630" stroke-width="1.8"/>
<rect x="395.6" y="172.9" width="68.6" height="73.9" rx="4" fill="#fff7ed" stroke="#b45309" stroke-width="1.3"/>
<circle cx="429.9" cy="209.8" r="30.4" fill="#fde68a" fill-opacity="0.45" stroke="#b45309" stroke-width="1.6"/>
<circle cx="429.9" cy="209.8" r="18.7" fill="#fffefa" stroke="#b45309" stroke-width="1.2"/>
<circle cx="462.9" cy="209.8" r="1.7" fill="#b45309"/>
<circle cx="458.5" cy="193.3" r="1.7" fill="#b45309"/>
<circle cx="446.4" cy="181.3" r="1.7" fill="#b45309"/>
<circle cx="429.9" cy="176.8" r="1.7" fill="#b45309"/>
<circle cx="413.4" cy="181.3" r="1.7" fill="#b45309"/>
<circle cx="401.3" cy="193.3" r="1.7" fill="#b45309"/>
<circle cx="396.9" cy="209.8" r="1.7" fill="#b45309"/>
<circle cx="401.3" cy="226.3" r="1.7" fill="#b45309"/>
<circle cx="413.4" cy="238.4" r="1.7" fill="#b45309"/>
<circle cx="429.9" cy="242.8" r="1.7" fill="#b45309"/>
<circle cx="446.4" cy="238.4" r="1.7" fill="#b45309"/>
<circle cx="458.5" cy="226.3" r="1.7" fill="#b45309"/>
<text x="429.9" y="207.8" text-anchor="middle" font-size="7.2" font-weight="800" fill="#b45309">ZONE C</text>
<text x="429.9" y="217.3" text-anchor="middle" font-size="6.9" font-weight="700" fill="#173630">φ-Annulus</text>
<rect x="395.6" y="252.1" width="68.6" height="71.3" rx="4" fill="#eef4fb" stroke="#1e4985" stroke-width="1.3"/>
<line x1="406.6" y1="272.1" x2="406.6" y2="305.4" stroke="#1e4985" stroke-width="0.85" opacity="0.45"/>
<line x1="402.6" y1="276.1" x2="457.2" y2="276.1" stroke="#1e4985" stroke-width="0.85" opacity="0.45"/>
<line x1="420.6" y1="272.1" x2="420.6" y2="305.4" stroke="#1e4985" stroke-width="0.85" opacity="0.45"/>
<line x1="402.6" y1="286.1" x2="457.2" y2="286.1" stroke="#1e4985" stroke-width="0.85" opacity="0.45"/>
<line x1="434.6" y1="272.1" x2="434.6" y2="305.4" stroke="#1e4985" stroke-width="0.85" opacity="0.45"/>
<line x1="402.6" y1="296.1" x2="457.2" y2="296.1" stroke="#1e4985" stroke-width="0.85" opacity="0.45"/>
<line x1="448.6" y1="272.1" x2="448.6" y2="305.4" stroke="#1e4985" stroke-width="0.85" opacity="0.45"/>
<line x1="402.6" y1="306.1" x2="457.2" y2="306.1" stroke="#1e4985" stroke-width="0.85" opacity="0.45"/>
<text x="429.9" y="265.1" text-anchor="middle" font-size="7.4" font-weight="800" fill="#1e4985">ZONE B · MIND</text>
<text x="429.9" y="317.4" text-anchor="middle" font-size="6.9" font-weight="700" fill="#173630">Sb₂S₃ + SiN</text>
<rect x="395.6" y="328.6" width="68.6" height="26.4" rx="4" fill="#fdf6e3" stroke="#8f6d10" stroke-width="1.3"/>
<text x="429.9" y="339.6" text-anchor="middle" font-size="7.2" font-weight="800" fill="#6b5006">ZONE A · SEED</text>
<text x="429.9" y="349.6" text-anchor="middle" font-size="6.8" fill="#7c5d0a">532/650/1310</text>
<g fill="none" stroke-width="1.9">
<path d="M395.6 341.6 H255.2 L243.2 356.4" stroke="#8f6d10" marker-end="url(#po-arr-gold)"/>
<path d="M243.2 348.4 L269.2 318.4 H393.6" stroke="#6b3fa0" marker-end="url(#po-arr-purple)"/>
<path d="M373.1 318.4 V219.8 H393.6" stroke="#6b3fa0" stroke-dasharray="4 2.5" marker-end="url(#po-arr-purple)"/>
<path d="M344.1 201.1 H393.6" stroke="#9b2226" stroke-width="1.6" marker-start="url(#po-arr-crimson-start)" marker-end="url(#po-arr-crimson)"/>
<path d="M254.3 201.1 H230.3 V241.5" stroke="#186b60" stroke-width="1.6" marker-end="url(#po-arr-teal)"/>
</g>
<rect x="268" y="346" width="122" height="28" rx="4" fill="#fffefa" fill-opacity="0.95" stroke="#6b3fa0" stroke-width="0.9"/>
<text x="329" y="358" text-anchor="middle" font-size="8.0" font-weight="750" fill="#6b3fa0">Rigid Optical Bridge</text>
<text x="329" y="369" text-anchor="middle" font-size="7.3" fill="#3d4d47">λ_gate / λ_read + PCM</text>
<line x1="391.6" y1="161.0" x2="391.6" y2="134.0" stroke="#173630" stroke-width="0.8" stroke-dasharray="2 2"/>
<line x1="468.2" y1="161.0" x2="468.2" y2="134.0" stroke="#173630" stroke-width="0.8" stroke-dasharray="2 2"/>
<line x1="391.6" y1="134.0" x2="468.2" y2="134.0" stroke="#173630" stroke-width="1.1" marker-start="url(#po-arr-dim-start)" marker-end="url(#po-arr-dim)"/>
<text x="429.9" y="129.0" text-anchor="middle" font-size="9.2" font-weight="650" fill="#173630">58 mm HDR140</text>
<line x1="468.2" y1="161.0" x2="514.0" y2="161.0" stroke="#173630" stroke-width="0.8" stroke-dasharray="2 2"/>
<line x1="468.2" y1="359.0" x2="514.0" y2="359.0" stroke="#173630" stroke-width="0.8" stroke-dasharray="2 2"/>
<line x1="514.0" y1="161.0" x2="514.0" y2="359.0" stroke="#173630" stroke-width="1.1" marker-start="url(#po-arr-dim-start)" marker-end="url(#po-arr-dim)"/>
<text transform="rotate(-90 526.0 260.0)" x="526.0" y="260.0" text-anchor="middle" font-size="9.2" font-weight="650" fill="#173630">150 mm (y = −75..+75)</text>
<rect x="632" y="64" width="310" height="380" rx="9" fill="#f7faf8" stroke="#cbd5cf" stroke-width="1.2"/>
<text x="646" y="84" font-size="10.8" font-weight="800" fill="#173630">B · PLANAR φ-ANNULUS HEART (2×)</text>
<text x="646" y="99" font-size="9.0" fill="#3d4d47">R_out = 23.0 mm · R_in = 14.2 mm (R_out / φ) · 3.5 mm slab</text>
<circle cx="787.0" cy="224.0" r="84.0" fill="#fef3c7" fill-opacity="0.7" stroke="#b45309" stroke-width="2.2"/>
<circle cx="787.0" cy="224.0" r="51.9" fill="#fffefa" stroke="#b45309" stroke-width="1.8"/>
<circle cx="787.0" cy="224.0" r="76.0" fill="none" stroke="#8f6d10" stroke-width="1.4" stroke-dasharray="6 3"/>
<circle cx="787.0" cy="224.0" r="58.9" fill="none" stroke="#6b3fa0" stroke-width="1.3" stroke-dasharray="5 3"/>
<line x1="838.9" y1="224.0" x2="735.1" y2="224.0" stroke="#8f6d10" stroke-width="0.9" opacity="0.55"/>
<circle cx="871.0" cy="224.0" r="3.4" fill="#b45309" stroke="#fffefa" stroke-width="0.8"/>
<circle cx="838.9" cy="224.0" r="2.8" fill="#6b3fa0" stroke="#fffefa" stroke-width="0.8"/>
<rect x="879.0" y="221.0" width="10" height="6" rx="1.5" transform="rotate(-0.0 884.0 224.0)" fill="#173630"/>
<line x1="832.0" y1="198.0" x2="742.0" y2="250.0" stroke="#8f6d10" stroke-width="0.9" opacity="0.55"/>
<circle cx="859.7" cy="182.0" r="3.4" fill="#b45309" stroke="#fffefa" stroke-width="0.8"/>
<circle cx="832.0" cy="198.0" r="2.8" fill="#6b3fa0" stroke="#fffefa" stroke-width="0.8"/>
<rect x="866.0" y="172.5" width="10" height="6" rx="1.5" transform="rotate(-30.0 871.0 175.5)" fill="#173630"/>
<line x1="813.0" y1="179.0" x2="761.0" y2="269.0" stroke="#8f6d10" stroke-width="0.9" opacity="0.55"/>
<circle cx="829.0" cy="151.3" r="3.4" fill="#b45309" stroke="#fffefa" stroke-width="0.8"/>
<circle cx="813.0" cy="179.0" r="2.8" fill="#6b3fa0" stroke="#fffefa" stroke-width="0.8"/>
<rect x="830.5" y="137.0" width="10" height="6" rx="1.5" transform="rotate(-60.0 835.5 140.0)" fill="#173630"/>
<line x1="787.0" y1="172.1" x2="787.0" y2="275.9" stroke="#8f6d10" stroke-width="0.9" opacity="0.55"/>
<circle cx="787.0" cy="140.0" r="3.4" fill="#b45309" stroke="#fffefa" stroke-width="0.8"/>
<circle cx="787.0" cy="172.1" r="2.8" fill="#6b3fa0" stroke="#fffefa" stroke-width="0.8"/>
<rect x="782.0" y="124.0" width="10" height="6" rx="1.5" transform="rotate(-90.0 787.0 127.0)" fill="#173630"/>
<line x1="761.0" y1="179.0" x2="813.0" y2="269.0" stroke="#8f6d10" stroke-width="0.9" opacity="0.55"/>
<circle cx="745.0" cy="151.3" r="3.4" fill="#b45309" stroke="#fffefa" stroke-width="0.8"/>
<circle cx="761.0" cy="179.0" r="2.8" fill="#6b3fa0" stroke="#fffefa" stroke-width="0.8"/>
<rect x="733.5" y="137.0" width="10" height="6" rx="1.5" transform="rotate(-120.0 738.5 140.0)" fill="#173630"/>
<line x1="742.0" y1="198.0" x2="832.0" y2="250.0" stroke="#8f6d10" stroke-width="0.9" opacity="0.55"/>
<circle cx="714.3" cy="182.0" r="3.4" fill="#b45309" stroke="#fffefa" stroke-width="0.8"/>
<circle cx="742.0" cy="198.0" r="2.8" fill="#6b3fa0" stroke="#fffefa" stroke-width="0.8"/>
<rect x="698.0" y="172.5" width="10" height="6" rx="1.5" transform="rotate(-150.0 703.0 175.5)" fill="#173630"/>
<circle cx="703.0" cy="224.0" r="3.4" fill="#b45309" stroke="#fffefa" stroke-width="0.8"/>
<circle cx="735.1" cy="224.0" r="2.8" fill="#6b3fa0" stroke="#fffefa" stroke-width="0.8"/>
<rect x="685.0" y="221.0" width="10" height="6" rx="1.5" transform="rotate(-180.0 690.0 224.0)" fill="#173630"/>
<circle cx="714.3" cy="266.0" r="3.4" fill="#b45309" stroke="#fffefa" stroke-width="0.8"/>
<circle cx="742.0" cy="250.0" r="2.8" fill="#6b3fa0" stroke="#fffefa" stroke-width="0.8"/>
<rect x="698.0" y="269.5" width="10" height="6" rx="1.5" transform="rotate(-210.0 703.0 272.5)" fill="#173630"/>
<circle cx="745.0" cy="296.7" r="3.4" fill="#b45309" stroke="#fffefa" stroke-width="0.8"/>
<circle cx="761.0" cy="269.0" r="2.8" fill="#6b3fa0" stroke="#fffefa" stroke-width="0.8"/>
<rect x="733.5" y="305.0" width="10" height="6" rx="1.5" transform="rotate(-240.0 738.5 308.0)" fill="#173630"/>
<circle cx="787.0" cy="308.0" r="3.4" fill="#b45309" stroke="#fffefa" stroke-width="0.8"/>
<circle cx="787.0" cy="275.9" r="2.8" fill="#6b3fa0" stroke="#fffefa" stroke-width="0.8"/>
<rect x="782.0" y="318.0" width="10" height="6" rx="1.5" transform="rotate(-270.0 787.0 321.0)" fill="#173630"/>
<circle cx="829.0" cy="296.7" r="3.4" fill="#b45309" stroke="#fffefa" stroke-width="0.8"/>
<circle cx="813.0" cy="269.0" r="2.8" fill="#6b3fa0" stroke="#fffefa" stroke-width="0.8"/>
<rect x="830.5" y="305.0" width="10" height="6" rx="1.5" transform="rotate(-300.0 835.5 308.0)" fill="#173630"/>
<circle cx="859.7" cy="266.0" r="3.4" fill="#b45309" stroke="#fffefa" stroke-width="0.8"/>
<circle cx="832.0" cy="250.0" r="2.8" fill="#6b3fa0" stroke="#fffefa" stroke-width="0.8"/>
<rect x="866.0" y="269.5" width="10" height="6" rx="1.5" transform="rotate(-330.0 871.0 272.5)" fill="#173630"/>
<circle cx="787.0" cy="224.0" r="22" fill="#fffefa" fill-opacity="0.90" stroke="#8f6d10" stroke-width="1.1"/>
<text x="787.0" y="222.0" text-anchor="middle" font-size="7.4" font-weight="800" fill="#173630">12-BEAM</text>
<text x="787.0" y="232.0" text-anchor="middle" font-size="7.0" font-weight="700" fill="#6b5006">POCKET</text>
<rect x="646" y="346" width="282" height="86" rx="6" fill="#fffefa" stroke="#b45309" stroke-width="1.1"/>
<text x="656" y="363" font-size="8.9" font-weight="800" fill="#b45309">• 24 paired OD/ID Gaussian bulb taps</text>
<text x="656" y="378" font-size="8.6" fill="#3d4d47">  Outer/inner toroidal WGMs + central interference</text>
<text x="656" y="394" font-size="8.9" font-weight="800" fill="#9b2226">• Gate 5 → 6 Bench Blockers (OPEN):</text>
<text x="656" y="409" font-size="8.4" fill="#6b1d23">  (1) TARGET_REACHES_FREE_FIELD verification</text>
<text x="656" y="423" font-size="8.4" fill="#6b1d23">  (2) Per-port HAPTIC correction-stream FIFO</text>
<rect x="18" y="458" width="924" height="128" rx="9" fill="#f7faf8" stroke="#cbd5cf" stroke-width="1.2"/>
<text x="32" y="477" font-size="10.6" font-weight="800" fill="#173630">C · PLINTH Z-ELEVATION PROFILE (z = 21.5..44.0 mm · STRICT 22.5 mm CAP)</text>
<line x1="68" y1="494.0" x2="922" y2="494.0" stroke="#9b2226" stroke-width="1.5" stroke-dasharray="5 3"/>
<line x1="68" y1="562.0" x2="922" y2="562.0" stroke="#173630" stroke-width="1.6"/>
<text x="72" y="490.0" font-size="8.3" font-weight="750" fill="#9b2226">INS-15 Thermal Baffle (z = 44.0 mm)</text>
<text x="72" y="574.0" font-size="8.3" font-weight="750" fill="#173630">Plinth Floor Datum (z = 21.5 mm)</text>
<line x1="68.0" y1="494.0" x2="46.0" y2="494.0" stroke="#9b2226" stroke-width="0.8" stroke-dasharray="2 2"/>
<line x1="68.0" y1="562.0" x2="46.0" y2="562.0" stroke="#9b2226" stroke-width="0.8" stroke-dasharray="2 2"/>
<line x1="46.0" y1="494.0" x2="46.0" y2="562.0" stroke="#9b2226" stroke-width="1.1" marker-start="url(#po-arr-dim-start)" marker-end="url(#po-arr-dim)"/>
<text transform="rotate(-90 38.0 528.0)" x="38.0" y="528.0" text-anchor="middle" font-size="9.2" font-weight="650" fill="#9b2226">22.5 mm</text>
<line x1="120" y1="527.0" x2="720" y2="527.0" stroke="#8f6d10" stroke-width="1.8" stroke-dasharray="6 3"/>
<rect x="106" y="511" width="98" height="51" rx="3" fill="#f4eff9" stroke="#6b3fa0" stroke-width="1.3"/>
<text x="155.0" y="534.5" text-anchor="middle" font-size="8.2" font-weight="750" fill="#6b3fa0">HDR141 · K-1</text>
<text x="155.0" y="546.0" text-anchor="middle" font-size="7.5" fill="#3d4d47">10 mm crystal + stage</text>
<rect x="252" y="532" width="108" height="30" rx="3" fill="#fdeeee" stroke="#9b2226" stroke-width="1.3"/>
<text x="306.0" y="545.0" text-anchor="middle" font-size="8.2" font-weight="750" fill="#9b2226">M.2 Card 2A</text>
<text x="306.0" y="556.5" text-anchor="middle" font-size="7.5" fill="#3d4d47">FPGA (4.5 mm)</text>
<rect x="394" y="548" width="146" height="14" rx="3" fill="#cbd5e1" stroke="#173630" stroke-width="1.3"/>
<text x="467.0" y="558.0" text-anchor="middle" font-size="8.0" font-weight="750" fill="#173630">DMLS cold plate (4 mm)</text>
<rect x="402" y="520" width="130" height="28" rx="3" fill="#eef4fb" stroke="#1e4985" stroke-width="1.3"/>
<text x="467.0" y="532.0" text-anchor="middle" font-size="8.2" font-weight="750" fill="#1e4985">Zone B · Mind</text>
<text x="467.0" y="543.5" text-anchor="middle" font-size="7.5" fill="#3d4d47">Sb₂S₃ / SiN (8 mm)</text>
<rect x="556" y="519" width="110" height="15" rx="3" fill="#fff7ed" stroke="#b45309" stroke-width="1.3"/>
<text x="611.0" y="529.5" text-anchor="middle" font-size="8.0" font-weight="750" fill="#b45309">Zone C · φ-Annulus</text>
<rect x="684" y="516" width="102" height="46" rx="3" fill="#fdf6e3" stroke="#8f6d10" stroke-width="1.3"/>
<text x="735.0" y="537.0" text-anchor="middle" font-size="8.2" font-weight="750" fill="#8f6d10">Zone A · Seed</text>
<text x="735.0" y="548.5" text-anchor="middle" font-size="7.5" fill="#3d4d47">14 mm laser + TEC</text>
<rect x="570" y="534" width="8" height="28" fill="#94a3b8"/>
<rect x="644" y="534" width="8" height="28" fill="#94a3b8"/>
<rect x="802" y="501" width="128" height="54" rx="5" fill="#fdf6e3" stroke="#8f6d10" stroke-width="1.1"/>
<text x="866" y="516" text-anchor="middle" font-size="8.2" font-weight="800" fill="#6b5006">M05 Cure Source:</text>
<text x="866" y="529" text-anchor="middle" font-size="7.7" fill="#3d4d47">Mounts on Head Crown</text>
<text x="866" y="541" text-anchor="middle" font-size="7.5" fill="#3d4d47">(avoids tight fibre bends</text>
<text x="866" y="551" text-anchor="middle" font-size="7.5" fill="#3d4d47">across 265 mm lift)</text>
</svg>
</div>
<!-- COMPUTE_SVG:PLINTH_OPTICAL_R2:END -->
- **At Rung 3 (`Card 4`, Ultimate Barrel `T9`):** Inside the `550 mm`-tall barrel plinth, the architecture graduates to a **dual-organ core**: a **Toroidal High-Q Optical Heart Ring** encircling a **CVD synthetic-diamond acousto-optic geodesic Mind** (`UV 225 nm–THz` transparency, intrinsic `Q > 10⁹`). `M` gigahertz surface-acoustic-wave (SAW) transducers write dynamic photoelastic strain gratings (`Δn = −½ n³ p_eff ε`) while `N` optical waveguides propagate light across them — yielding **`M · N` programmable optical couplings from only `M + N` boundary transducers** (`Axis 4` target `~10⁻¹`). This unifies **"sound writes, light reads"** across both the build chamber and the computer itself (`Claim` / `Open`).

<a id="four-optical-compute-regimes-and-the-four-piece-program"></a>

### Four optical compute regimes and the four-piece program (Design decision & Open)

Optical computing spans four distinct physical regimes. Keeping them strictly labelled prevents conflating proven linear photonics with open complexity-theory questions:

| Regime | Physical mechanism | Role in Replicator | Current evidence & honest boundary |
|---|---|---|---|
| **I · Classical photonic** | Linear waveguide matrix multiplication, passive diffraction, `SiN` contractive loopback (`ρ(I − ωK) < 1`), `Sb₂S₃` weights | **Optical Mind (`Card 3`):** fast contractive spatial inference and chord recall | Component physics Documented (`R129`, `R134`, `R243`); 5-bit optical twin Simulated (`#123`); composed card Open |
| **II · Analog regenerative** | Coupled marginal oscillators near Hopf/lasing threshold (`HAPTIC` diodes, three-wave mixing, varactor/Schottky RF rings) | **Heart (`Card 2B` RF & `Card 3` φ-annulus):** persistent phase context, blackout continuity, cliff anticipation | RF physics Documented; 12-laser optical bench gated before Gate 6 on free-field target coupling (`TARGET_REACHES_FREE_FIELD`) and per-port correction-stream FIFO (Open) |
| **III · Coherent wave interference** | High-Q multimode constructive/destructive phase interference across amplitude and phase | **Ultimate Mind (`Card 4` `T9`):** parallel inverse scattering and holographic search | Claim / Open; requires diamond geodesic Gates `G1`–`G5` below |
| **IV · Single coherent settle** | Hypothesised adiabatic ground-state settling of hard combinatorial constraints in one coherent relaxation | **Research horizon only — never assumed in any Replicator budget** | **Strictly Open.** Blocked by two unproved theorems: (1) adiabatic multimode ground-state reachability past the 1-RSB clustering barrier on hard high-nullity instances, and (2) bounded-`Q` projection (how finite cavity ringdown limits usable depth). This programme neither assumes P ≠ NP nor claims P = NP |

Every hard control or planning query therefore runs through a **four-piece operating program (`A / B / C / D`)**: **Piece A** compiles `.holo` geometry and `LMQ8` calibration digitally; **Piece B** executes fast contractive linear/field settling (Regime I Mind); **Piece C** supplies regenerative toroidal context and basin-escape nudges (Regime II Heart); and **Piece D** (the permanent FPGA verifier) enforces exact safety, stress, parity and `measured | inferred` checks before actuation.

### Rung 3: light does the sum

A network needs a linear step and a bend. Without the bend, many layers act like one.

**The hologram does the linear step.** Light crossing a hologram is multiplied by a fixed table of weights, which is the sum a network layer does (Documented for photonic chips: [Pai et al., 2023](https://doi.org/10.1126/science.ade8450)). At one mode per wavelength cube of 500 nm light, a table of 1,024 × 1,024 weights needs a block about 51 µm on a side (Derived). Learning would mean rewriting spots with small light or heat pulses. This buys speed, not exact arithmetic.

**A laser near switch-on supplies the bend.** A laser diode near threshold responds as exp(x) − ln(y). On paper, that one operation repeated can build every ordinary calculator function (Claim: [Odrzywołek, preprint](https://arxiv.org/abs/2603.21852)). That a real diode follows the law well enough to compute with is also a Claim. The law does not apply to the piezo sources, which are modelled as linear circuits.

**Known limits.**

- *Precision and wear.* Four to eight bits of analogue precision, the rewrite limit and the recall law above.
- *Depth, not width.* Each pass through the cavity loses light. The steps that finish before the signal sinks into noise are set by the cavity's quality factor Q, how long it rings. An earlier project note reports Q of 10 to 100 for a printed photopolymer cavity and a usable depth near ten steps (Claim; no record stored). The number of programs a cavity could be set to is far larger and must not be quoted as depth.
- *Settling fights sensitivity.* The network must shrink disturbances on every pass. The laser is run at switch-on because it is most sensitive there, and a very sensitive system shrinks disturbances least. Whether one operating point does both is Open. `INS-52` therefore adopts an explicit architectural separation (Design decision / Open): rather than forcing one cavity operating point to satisfy conflicting objectives, separate **operating regimes** or functional subsystems across sensitive near-threshold acquisition/sampling (Heart), strictly contractive inference (Mind), non-volatile persistent memory (`Fe:LiNbO₃`/`Sb₂S₃` Store/PCM), and verified output (permanent digital Verifier), and test the split in the digital twin before building hardware.

Until rewritable phase-change stores pass an endurance test, all training stays on a workstation and every result is checked outside the optical loop (Design decision).

**The link between plate and store (Open).** One multimode fibre with a 1 mm core could carry about 480,000 spots of 500 nm light, enough for a whole plate pattern (Derived: (π × core width × numerical aperture of 0.22 ÷ wavelength)² ÷ 4). A hologram recorded through the fibre undoes its fixed scramble. The weak point is thermal and bend drift (`43.8 rad/(m·K)` in standard single-mode fibre), which is why Desktop `M02` carries hologram pages digitally over its 12-fibre `80 µm` ribbon (`10–120 Gbit/s`) while keeping volumetric cure light local to the head (`M05`) and reserving free-space `1310 nm` axial beams for Rung 3.

### Five pre-registered gates for the diamond geodesic core (Open)

Before the `T9` CVD-diamond acousto-optic geodesic Mind can leave research status, it must clear five pre-registered bench measurements:

| Gate | Required measurement | Status |
|---|---|---|
| **G1 · Cavity Q** | Unloaded optical `Q > 10⁶` in a machined/textured synthetic-diamond shell | Open |
| **G2 · `M · N` photoelastic coupling** | GHz SAW-to-optical modulation contrast (`Δn = −½ n³ p_eff ε`) with `M · N` independently resolvable cross-couplings | Open |
| **G3 · Polarisation purity** | Achiral or mirror-paired double-gyroid birefringence leakage `|ξ| < 10⁻⁴` on the bench (toward `< 10⁻¹²` ideal) | Open |
| **G4 · Coherent wall-plug stability** | Sustained multi-pass phase coherence without thermal runaway under full `J_wall` metering | Open |
| **G5 · Production parity** | Beat a matched FPGA/GPU baseline on `PRODUCTION_PASS` including all six hidden-resource rows on an unseen physical inverse-scattering task | Open |

### Rung 4: the medium settles itself

The aim is a medium whose own chemical, dielectric or mechanical relaxation settles to the network's fixed point, so that physics replaces clocked logic. Material, noise, drift and speed are all Open.

## Order of tests for the optical store

None has been run (Open). Each step gives one number, and nothing after step 3 should be argued for until step 3 has its number. The upgrade is tracked in [Upgrades](upgrades.html).

| Step | Test | Number it gives |
|---|---|---|
| 1 | Write one hologram in a phase-change film and read back a known pattern | Bit errors on one page |
| 2 | Store N pages and plot light returned per page against N | The material's M#, and capacity as a share of the ceiling |
| 3 | Send light through one stored weight table | Error against the same sum done digitally |
| 4 | Write, use, rewrite, use again | Contrast kept after N rewrites |
| 5 | Give the store a real echo and ask which stored chord matches | Match rate against the software matcher |
| 6 | Score speed, energy and accuracy against a digital baseline | A filled comparison table |

## Open questions

| Question | Who answers it |
|---|---|
| Which of the two sparse-network results holds when both use the same data? | Simulation and sensing lanes together |
| Does the first card take a smaller job, more memory, or hand the map to the second card? | Ruling by the coordination lane |
| Does it settle in the estimated 4.4 to 6.1 ms on a real controller? | Firmware on a board |
| Do the training results hold for the Desktop Replicator's geometry and sensors? | Simulation on the `desktop-200mm` preset |
| Can a real reciprocal medium supply feedback and local updates at useful precision, at an operating point that is sensitive and still shrinks noise? | Optical experiment; not scheduled |
| Can thick, low-loss phase-change stacks be made? | Materials research |
| Can the machine make its own memory material? Plastics and doped glass look possible; phase-change films of exact composition look hard | Materials research |
| Does a frozen language model, reading Prime's settled state through a simple geometric map, beat the three controls above? | Direct overwrite (`arm1`) failed (`parse 0.00`), while a trained residual adapter (`arm2`) **passed** `#138` (`80.8 %` vs. `50.0 %` shuffled null) and `92.5 %` in `Bicameral v3` ([Prime](prime.html)); `Mimi` audio tokens (`#157`) and real plate echoes remain Open |
| Does the sound field in the chamber do any useful computing for free while it shapes material? | Not assigned. It must not be counted on in any budget ([reservoir question](biology.html#ideas-that-exist-only-on-paper)) |
