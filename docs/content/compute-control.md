# Compute, sensing and control

<div class="lead">This guide covers the electronics that drive and listen to the chamber of the Desktop Replicator: boards, clock, drive stage, 16-bit receive converters, laser readout, bus and compute card. It also explains the files and the software interface that every machine, real or emulated, must follow.</div>

<div class="diagram">
<svg viewBox="0 0 880 540" role="group" aria-labelledby="cc-title cc-desc" xmlns="http://www.w3.org/2000/svg">
<title id="cc-title">Control electronics of the Desktop Replicator</title>
<desc id="cc-desc">One shared clock and frame-sync line feed two head boards, which drive and listen to the piezo discs, and two laser strip boards. Both send compact measurements over a bus to a plug-in compute card. Three card options exist: a microcontroller card, an optional FPGA card and a reserved slot for a future optical core. Firmware behind one machine interface plays the same drive files whether or not a workstation is attached.</desc>
<defs><marker id="cc-arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8" fill="#186b60"/></marker></defs>
<rect x="30" y="16" width="820" height="44" rx="8" fill="#e2ede5" stroke="#186b60" stroke-width="1.5"/>
<g fill="#f2f5ef" stroke="#186b60" stroke-width="1.5">
<a href="#receive-reading-each-disc-while-it-drives" aria-label="Head boards"><rect x="30" y="82" width="400" height="112" rx="9"/></a>
<a href="#laser-readout-electronics" aria-label="Laser strip boards"><rect x="450" y="82" width="400" height="112" rx="9"/></a>
<a href="#the-bus" aria-label="Bus between boards"><rect x="110" y="216" width="660" height="50" rx="8"/></a>
<rect x="30" y="288" width="820" height="148" rx="10" fill="#e2ede5"/>
<a href="#compute-card" aria-label="Card 1, microcontroller"><rect x="50" y="324" width="246" height="96" rx="8"/></a>
<a href="#compute-card" aria-label="Card 2, optional FPGA"><rect x="317" y="324" width="246" height="96" rx="8"/></a>
<a href="cadence-memory.html" aria-label="Card 3, reserved for a future optical core"><rect x="584" y="324" width="246" height="96" rx="8"/></a>
<a href="#one-contract-files-verbs-and-the-machine-interface" aria-label="Firmware and machine interface"><rect x="30" y="458" width="400" height="64" rx="9"/></a>
<a href="digital-twin.html" aria-label="Workstation twin and trainer"><rect x="450" y="458" width="400" height="64" rx="9"/></a>
</g>
<g pointer-events="none" fill="#173630" font-family="system-ui,sans-serif" text-anchor="middle">
<text x="440" y="36" font-size="14.5" font-weight="700">ONE CLOCK AND ONE FRAME-SYNC LINE FOR EVERY BOARD</text>
<text x="440" y="52" font-size="12">{{c:clock_and_bus.xin_hz|mhz}} MHz oscillator · {{c:clock_and_bus.sys_clk_hz|mhz}} MHz controller clock · skew target {{c:clock_and_bus.sync_skew_max_ns}} ns</text>
<text x="230" y="105" font-size="15" font-weight="600">Head boards (2)</text>
<text x="230" y="126" font-size="12">Six bridge drivers, six piezo discs each</text>
<text x="230" y="145" font-size="12">16-bit converter ({{c:haptic_pzt.adc_fallback_mpn}}) reads each disc while it drives</text>
<text x="230" y="164" font-size="12">Spare disc cancels capacitance drift</text>
<text x="230" y="183" font-size="11.5" fill="#186b60">→ amplitude and phase per tone, per disc</text>
<text x="650" y="105" font-size="15" font-weight="600">Laser strip boards (2)</text>
<text x="650" y="126" font-size="12">{{c:mosquito_smi.total_ommatidia}} self-mixing laser diodes in total</text>
<text x="650" y="145" font-size="12">Amplifier and fast comparator per laser</text>
<text x="650" y="164" font-size="12">No camera, no beam splitter</text>
<text x="650" y="183" font-size="11.5" fill="#186b60">→ shadow level and sound ripple per beam</text>
<text x="440" y="238" font-size="14.5" font-weight="600">Bus ({{c:clock_and_bus.spinal_bus_mbps_range|range}} Mbit/s design range)</text>
<text x="440" y="256" font-size="12">Carries differences from prediction, labelled as measurements</text>
<text x="440" y="311" font-size="14.5" font-weight="700">COMPUTE CARD SLOT: runs Prime, the project's pattern network</text>
<text x="173" y="346" font-size="14" font-weight="600">Card 1 · Microcontroller</text>
<text x="173" y="366" font-size="12">Default (RP2350B)</text>
<text x="173" y="384" font-size="12">Sparse 8-bit network, under {{c:cadence_brain.cadence_sparse_max_kb}} kB</text>
<text x="173" y="402" font-size="12">Settle target {{c:cadence_brain.rp2350_settle_target_ms_range|range}} ms</text>
<text x="440" y="346" font-size="14" font-weight="600">Card 2 · FPGA</text>
<text x="440" y="366" font-size="12">Optional</text>
<text x="440" y="384" font-size="12">Same network in block memory</text>
<text x="440" y="402" font-size="12">Only if speed demands it</text>
<text x="707" y="346" font-size="14" font-weight="600">Card 3 · Optical core</text>
<text x="707" y="366" font-size="12">Reserved, long-term</text>
<text x="707" y="384" font-size="12">Laser cavities, phase-change store</text>
<text x="707" y="402" font-size="12">Open research</text>
<text x="230" y="484" font-size="14.5" font-weight="600">Firmware and machine interface</text>
<text x="230" y="504" font-size="12">Plays .fcode frames · same parser tethered or standalone</text>
<text x="650" y="484" font-size="14.5" font-weight="600">Workstation twin and trainer</text>
<text x="650" y="504" font-size="12">Designs, trains and compiles; not needed at run time</text>
</g>
<g fill="none" stroke="#186b60" stroke-width="2" marker-end="url(#cc-arrow)">
<path d="M230 60 V82"/>
<path d="M650 60 V82"/>
<path d="M230 194 V216"/>
<path d="M650 194 V216"/>
<path d="M440 266 V288"/>
<path d="M230 436 V458"/>
</g>
<path d="M430 490 H450" fill="none" stroke="#186b60" stroke-width="2"/>
</svg>
</div>

*Status:* design decisions and derived estimates, built on Documented methods for piezo self-sensing ([Dosch, Inman &amp; Garcia, 1992](https://doi.org/10.1177/1045389X9200300109)) and laser self-mixing ([Giuliani et al., 2002](https://doi.org/10.1088/1464-4258/4/6/371); [Bertling et al., 2014](https://doi.org/10.1364/OE.22.030346)). Firmware results come from tests on a workstation and are Simulated. The machine is in [Desktop Replicator](desktop-replicator.html) and terms in the [Glossary](glossary.html).

## What this subsystem does

The control system turns a target into twelve timed drive signals, and the returning echoes and laser signals into an estimate of what is in the chamber. Three layers share the work, so edge timing never waits for heavy computing.

| Layer | Timescale | Job | Runs on |
|---|---|---|---|
| Boards at the chamber | Nanoseconds | Make drive edges, sample the returns, find amplitude and phase per tone | Microcontrollers on the head and laser boards |
| Compute card | Milliseconds | Choose the next drive pattern from the sensed state | Prime, the project's model built on the Cadence library, on the plug-in card |
| Workstation | Seconds to hours | Design geometry, train the network, compile patterns | The [digital twin](digital-twin.html); not needed at run time |

<a id="compiler-wire-contract-machinebackend-fcode-and-ring-0-parity"></a>

## One contract: files, verbs and the machine interface

Everything above the boards speaks one narrow interface, so hardware and emulator can be swapped. The exact fields of every file and packet are in [Subsystems and interfaces](subsystems.html#contracts).

**Three records are kept apart.**

| Record | What it is for |
|---|---|
| Holographic equation (`.holo`, format `holo-eq/0.2`) | The stored description of an object. It does not depend on any one machine. It says what to make |
| Chord | One set of drive values: an amplitude and a phase for each source at each tone. It belongs to one chamber in one state and is computed when needed |
| `.fcode` | What a machine plays: frames in time order, each with one chord, a duration, a verb and the channels to record |

The compiler turns a holographic equation into `.fcode` for one machine, using that machine's calibration. Every stored item states whether it was measured or inferred, and the compiler refuses an inferred item unless it has been explicitly promoted.

An earlier format, `.pattern`, stored chords. It is superseded as the store, because chords do not survive a change of chamber ([below](#holographic-equations)). The workbench and the [chord memory](cadence-memory.html#chord-memory) still use it.

**Verbs.** One per frame.

| Verb | Code | Meaning | State of the code |
|---|---|---|---|
| ADD | 1 | Apply the chord as written | Implemented |
| REMOVE | 2 | Release and remove material: the object absorbs sound at a resonance measured from its echo, then the freed material is carried to a crucible | Implemented in the simulation and the twin (Simulated) |
| LISTEN | 3 | Play the chord at one thousandth of the amplitude (60 dB down) to probe without disturbing | Implemented |

REMOVE is not ADD played backward. An earlier shortcut replayed a reversed holding pattern. That was wrong, because a reversed pattern rebuilds the same trap. It has been removed from the code ([why](matter-loop.html#why-reversing-a-holding-pattern-removes-nothing)).

**The machine interface.** Hardware and emulator implement the same four calls, named `MachineBackend` in the twin:

```text
describe()             -> geometry, channels, limits and the plate-response file
calibrate()            -> empty-chamber response and sensor baselines
play(frames)           -> plays .fcode frames, returns what the ports recorded
listen(gates, steps)   -> records the port response to a low-level probe
```

A feature that cannot be written as calibrate, play or listen belongs to the simulator (Design decision). A recorded job must replay through the emulator and give, byte for byte, the frame log the hardware link would receive.

The [plate-response file](digital-twin.html#the-plate-response-file) holds one machine's transfer from drive voltage to plate motion at each tone. Its current version, `body-response/0.2`, also holds the receive path, and it refuses an export sampled more coarsely than half a wavelength at the top tone. Version 0.1 had neither. The compiler maps the wanted field through this file. The presets are `desktop-200mm` and the small `boro12`.

### Unified nerve descriptor, four tempi and graduated autonomy (`INS-53`, Design decision)

Above the board firmware, `MachineBackend` implements one instance of Prime's general **nerve descriptor** contract (`afferent`, `efferent`, `reflexes`, `tempo`, `scope`; queued in `#155`). Using one declarative descriptor lets the same supervisory intelligence bind cleanly to a Desktop Replicator chamber, workstation telemetry, or an audio companion without changing board-level contracts.

All control paths obey **four tempi** that never invert priority:

| Tempo | Timescale | Role and hard boundary |
|---|---|---|
| **1 · Reflex** | Under `1 ms` hardware (`< 50 ms` local edge) | Hardware safety switch, flood shutdown, ring-lock freeze and `Prime-Edge` safety guards. Strictly inviolable; slower layers can never delay or override a reflex |
| **2 · Rhythmic** | `10–300 ms` | Closed-loop `.fcode` frame scheduling, active `LISTEN` probes and `HAPTIC` / `SMI` phase tracking |
| **3 · Deliberative** | `0.5–30 s` | Workstation `Prime-Core` counterfactual planning, exact MLX verification and operator communication |
| **4 · Reflective** | Minutes to hours (offline) | Grounded sleep replay of verified records, calibration updates and `PrimeOS` law consolidation |

Actuation authority follows **four-grade graduated autonomy** (**Listen** → **Predict** → **Act with Consent** → **Delegated**), automatically demoting to a lower grade whenever a hardware interlock trips or an unpredicted boundary error exceeds tolerance. See [Prime](prime.html#unified-personal-and-machine-architecture-ins-53-design-decision-open) for the full architecture.

### Holographic equations

**Why chords cannot be the record (Simulated).** In a pre-registered simulation, drives optimised per shape on the nominal plate scored 0.60 to 1.00 overlap with their targets. Replayed on plates half a percent different in thickness, they fell to chance. The same happens when the cylinder changes size, sources are added, or the air warms by a couple of kelvin. A stored chord describes a chamber, not an object.

**What the file holds.** It describes the object about its own centre, in two parts written as spherical waves.

- *The write form* is the sound field the object needs around it, in one or more steps called strokes.
- *The read form* is how the object scatters sound: a table that turns any incoming wave into the outgoing one.

Turning or moving the object is therefore an exact calculation and needs no new optimisation (Derived).

**How a machine uses it.** Each chamber measures, during calibration, what one volt on each source produces at the object's position. ADD compiles the goal through that measurement into drive values, within the voltage it has. LISTEN predicts the echo the object should return and compares it with the measured one. REMOVE uses the measured echo to compute the drive the object absorbs best.

**A build is finished when the echo matches (Design decision).** The machine drives, listens, and compares the echo with the one the finished object should give. The build is done when the two match, not when the frame list runs out. Listening uses little power, so it runs all through the build. One number, the echo mismatch, is the stop rule and is what the operator sees. A matching echo is still not a passed part ([what a scan may claim](matter-loop.html#what-a-scan-is-allowed-to-claim)).

**Carry the goal, not the field (Simulated).** Reproducing the stored field on each chamber wastes the supply: it lifts 50 to 1,000 times less than the chamber's own best. Carrying the goal (the sites to hold and the clearance around them) lets each chamber choose its own field. That matches a direct solve within 1 % on chambers with 12 and with 36 sources. The format therefore stores the goal.

**What the experiments support so far (Simulated, pre-registered, 22 November 2026).**

- A rule re-derived from each chamber's calibration beats a stored chord on plates it was not tuned for: mean overlap 0.32 against 0.04.
- Thirty further iterations on the chamber's own calibration bring that to 86 % of a full per-chamber optimisation, above chance on all 65 plate and shape pairs tested.
- The equation is not yet short: no compact list of modes reached 95 % of the fully optimised result. Deriving the drive from listening alone failed.
- Thin objects cost lift. Written one site at a time with neighbouring traps suppressed, three of six test objects fell below their own weight on twelve sources.

These scores measure where the pressure nodes fall on a 7 × 7 × 7 grid. They do not simulate material being held.

**Limits that are physics (Derived).** At the default detail the write form describes the field only within about 2 mm of the object's centre at the top tone, so larger objects need more terms or several centres. Twelve sources make only twelve independent fields per tone, so compilation reports how much of the equation it could not meet. A scan can recover only the part of the read form that the sources can see.

**Several materials.** A follow-on version, `holo-eq/0.3-mm`, stores a list of materials and where each sits, and rebuilds the scattering table from a material model.

**To the controller.** The controller receives not the file but a short packet (`HLEQ`) that sets the goal for the on-board pattern network without using extra memory.

**Calibration uses a symmetry of still air (Derived).** In still air the response from source A to source B equals the response from B to A. Calibration therefore measures 78 pairs of the twelve sources instead of 144, and recovers each channel's send and receive gains. A departure from the symmetry during a build means the air is moving or the machine has drifted, and serves as an alarm.

**Firmware.** The firmware source holds the drive and receive programs, the laser-strip readout, the bus, lock-in detection, the frame scheduler and the sparse pattern network. Its 59 tests pass on a workstation and its constants match the shared file (Simulated). There is no main program and no build for a board. It parses the same frames from a workstation over USB-C or from the compute card, so unplugging the workstation should leave the machine running.

## In the Desktop Replicator

### Boards and controllers

The count of {{c:clock_and_bus.pcb_count}} boards means the field boards: two identical head boards behind the wafers, and the backplane in the base with the clock, power conversion and compute-card socket. The bill of materials adds two laser strip boards, a display board and the compute card. With the first compute card there are six microcontrollers: one per head board, one per laser strip (an assumption), one on the compute card and one for the display.

Part numbers are in [Desktop Replicator](desktop-replicator.html#electronics). The power estimate is 17.0 W with the first compute card and 22.5 W with the second. The warmest internal air is 12.7 K above ambient against a 20 K limit (Derived; [Heat](desktop-replicator.html#heat)).

<div class="cad-mini" data-module="M03" data-initial="R1" data-title="M03 Compute core: RP2350B → RF Toroidal Heart → φ-Annulus Optical → Dual-Organ Core"></div>

<div class="cad-mini" data-module="M02" data-initial="R1" data-title="M02 Interconnect spine: copper FFC → 12-fibre ribbon → uninterrupted glass bus"></div>

<a id="shared-xin-sync-clock-and-the-topographic-spinal-bus"></a>

### Clock and timing

Every controller runs from one {{c:clock_and_bus.xin_hz|mhz}} MHz oscillator on the backplane, sent over matched traces, and multiplies it to {{c:clock_and_bus.sys_clk_hz|mhz}} MHz. Every frame starts on one shared sync line.

The shared clock is necessary. Two free-running crystals rated at ±30 parts per million can differ by 60. At 160 kHz that is a 9.6 Hz beat between the plates, so no trap would stay still.

The timing figures (Derived):

- One controller clock tick is {{c:clock_and_bus.pio_tick_ns}} ns, which is {{c:clock_and_bus.pio_tick_phase_deg_at_160khz}}° (about 0.38°) of phase at 160 kHz.
- The board-to-board skew target is {{c:clock_and_bus.sync_skew_max_ns}} ns, which is 0.12° at 160 kHz.
- No tone has a whole number of clock ticks per period: {{c:clock_and_bus.sys_clk_hz|mhz}} MHz divided by 32 kHz is 4687.5. Firmware needs fractional timing or must accept one tick of jitter.

**Following temperature with the clock (Simulated).** Gap over sound speed sets the resonance, and the gap is now fixed on two stops. The drive therefore changes its timing ring instead: the ring is 18,750 steps of a {{c:clock_and_bus.sys_clk_hz|mhz}} MHz clock, two steps shift all five tones by 107 parts per million (0.063 K of air), and the ring can move ±136 steps. The firmware measures the sign of the temperature slope from two readings 0.3 K apart and freezes the ring, refusing to drive, if it would leave its range ([Gap lock](subsystems.html#s05-gap-actuator-and-resonance-lock)). It passes workstation tests only.

How the multiplied clocks on different boards are brought into a known phase is Open.

### Drive stage

Each piezo disc ([piezo physics](acoustics.html#in-the-desktop-replicator)) is driven by a pair of gate-driver outputs wired as a full bridge. Diodes ({{c:haptic_pzt.clamp_diode_mpn}}) protect the receive path. The candidate driver is {{c:haptic_pzt.hbridge_driver_mpn}}, rated to {{c:haptic_pzt.hbridge_driver_v_max}} V. It can switch its outputs off so the disc can listen. Its values have not been re-read from a current datasheet. The bridge supply is {{c:haptic_pzt.bridge_rail_v}} V.

Each bridge has four states (Design decision): push (plus the supply across the disc), pull (minus the supply), brake (both sides at zero volts, which damps the disc) and float (disconnected, so the disc only listens). The electrical contract is in [Subsystems and interfaces](subsystems.html#contracts).

**Safety switch (Design decision).** A hardware switch sits in series with the supply that enables the bridges and with the laser supply. With the head up, the bridges are disconnected (high impedance) and the lasers are off. Firmware also refuses to drive. The laser class is Open ([Thermal and safety](subsystems.html#s11-thermal-and-safety)).

**Drive voltage is scarce (Derived).** A {{c:haptic_pzt.bridge_rail_v}} V bridge gives {{c:haptic_pzt.max_drive_vrms}} V rms at a single tone, and {{c:haptic_pzt.max_drive_vrms_5tone_per_tone}} V rms per tone when five tones share the swing. Force grows with voltage squared, and the planner refuses any plan above what the supply delivers. On 18 November 2026 the supply was raised from 12 V to {{c:haptic_pzt.bridge_rail_v}} V and the discs were enlarged, because the solid finite-element model shows that a first levitation needs both, with one tone and a foam bead. One 160 kHz tone on the full supply lifts about 1.2 times a foam bead's weight. Five tones sharing the supply lift about 7 % (Simulated; [Acoustics](acoustics.html#known-limits)). A front-end circuit with a grounded sensing node would need single-ended drive, which halves the voltage.

**Square-wave harmonics land on the tones (Derived).** A square wave at 32 kHz also contains weaker waves at three and five times its frequency: 96 and 160 kHz, exactly on two of the five tones.

The piezo port is modelled as a linear circuit: a capacitance in parallel with a series resonant branch for the mechanics.

<a id="acoustic-lamina-75-msas-1-bit-sigma-delta-piezo-haptic"></a>

### Receive: reading each disc while it drives

Each disc is read while it is driven. The echo is 1,000 to 10,000 times smaller than the drive current (60 to 80 dB down), and the disc's own capacitance drifts by about {{c:haptic_pzt.c0_tempco_pct_per_c}} % per kelvin, a larger change than the echo ([why](acoustics.html#self-sensing-on-the-same-two-wires)).

**What is fitted (Design decision; converter choice Simulated).** A 16-bit converter ({{c:haptic_pzt.adc_fallback_mpn}}) reads each disc through a tap that divides the signal by twenty. Each head board carries four of them, giving eight channels for six discs and one spare disc. The spare is bonded to nothing: it drifts like the others but hears nothing, so subtracting it removes the drift. The controller sits within millimetres of the discs, which holds stray capacitance under {{c:haptic_pzt.max_trace_cap_pf}} pF against about {{c:haptic_pzt.c0_nominal_pf}} pF for the disc. Each 10 ms frame holds one {{c:clock_and_bus.capture_burst_us}} µs capture. The receive band is {{c:haptic_pzt.ultrasonic_bw_hz|khz}} kHz. Whether this path resolves the echo with five tones present is Open.

**What it replaced: a 1-bit converter that failed (Simulated, 18 November 2026).** The first design used a comparator ({{c:haptic_pzt.comparator_mpn}}), a part that only answers "higher" or "lower", {{c:haptic_pzt.sigma_delta_fs_hz|mhz}} million times a second. It had to show at least {{c:haptic_pzt.sfdr_gate_min_db}} dB between the wanted tones and the largest false tone. A cycle-by-cycle simulation over 144 sets of part values reached {{c:haptic_pzt.sfdr_simulated_dbc}} dB at best. No part values could have passed: an ideal converter of this kind reaches only {{c:haptic_pzt.ideal_1bit_sqnr_200khz_db}} dB over the {{c:haptic_pzt.ultrasonic_bw_hz|khz}} kHz band at an oversampling ratio of {{c:haptic_pzt.osr}}, about 188 (Derived). The earlier estimate of {{c:haptic_pzt.enob_range|range}} bits was not supported. The 16-bit converter was then fitted on footprints already on the board. Two lessons carry over:

- An echo 70 dB below the drive was still recovered in one 14 ms frame at 80 to 87 dB, and at 75 to 78 dB under board-level stress, after filtering and a lower sample rate.
- Timing the zero crossings of the current cannot work: such an echo moves a crossing by less than 0.2 ns, and five tones mean ten unknowns where one crossing gives one number.

### Lock-in detection and its workload

Lock-in detection finds amplitude and phase at each tone: multiply the samples by a reference sine and cosine at that tone, and add up.

- **Piezo channels.** Demodulating the 8 converter channels of a head board takes an estimated 4 ms of each 10 ms frame (Derived from instruction counts). Whether one controller can take in the converter data while it also makes the drive edges is Open.
- **Square-wave references leak.** With a square-wave reference, the reading for 32 kHz picks up one third of the 96 kHz signal and one fifth of the 160 kHz signal. Firmware must subtract them in a fixed order (Simulated).
- **Laser channels.** A comparator gives single bits, so multiplying shrinks to an exclusive-or and a count of set bits. The twelve channels of one strip board, at {{c:haptic_pzt.sigma_delta_fs_hz|mhz}} million bits per second each, with five tones and two references per tone, still come to about 3 × 10⁸ word operations per second (Derived). The controller has 3 × 10⁸ clock cycles per second on each of two cores, so continuous demodulation does not fit. Firmware needs burst capture or a reduced sample rate. The scheme is Open.

<a id="optical-mosquito-eye-diffractive-facets-and-self-mixing-interferometry"></a>

### Laser readout electronics

The optical sensor is a ring of {{c:mosquito_smi.total_ommatidia}} laser diodes at {{c:mosquito_smi.laser_wavelength_nm}} nm. Each diode is its own detector, a method called self-mixing ([optics](optics.html#coherent-self-mixing-optical-readout)).

Each channel has one amplifier ({{c:mosquito_smi.tia_mpn}}) and one fast comparator ({{c:mosquito_smi.comparator_mpn}}), which turns the signal into single bits on the same clock as the piezo channels. Whether a comparator gives the laser signal enough range is Open.

Published work reports tens of microvolts to about a millivolt per optical fringe, on a level of about 2 V (Documented: Giuliani et al.). The level expected on this machine's beam path is Open.

The amplifier circuit is Open. The constants give a gain of {{c:mosquito_smi.tia_ac_gain}}. As voltage gain in a single stage, a part with about 20 MHz gain-bandwidth rolls off at about 100 kHz, below the top tone (Derived). Two stages or a current-input (transimpedance) design are needed.

### The bus

The head and laser boards do not send raw samples. Each subtracts what it expects: the drift reference and the predicted empty-chamber response to its own drive. It sends the difference as one complex number per tone, labelled as a measurement. Anything the network fills in is labelled inferred until a sensor confirms it.

The link is serial, with a design range of {{c:clock_and_bus.spinal_bus_mbps_range|range}} Mbit/s. Its message layout is Open.

<a id="central-complex-sparse-complex-hermitian-cadence-and-the-swappable-brain-slot"></a>

### Compute card

The backplane has one M.2 Key-E socket behind a side hatch, paired with the adjacent `HDR140` compute bay (`58 × 150 × 22.5 mm`) inside the plinth. The card stack runs Prime, the pattern network in [Cadence, memory and wave compute](cadence-memory.html). Swapping the compute substrate changes speed, topology and power without breaking the `.holo`, `HLEQ`, `LMQ8` or `.fcode` contracts above it.

| Card / Stage | Status | Organs & substrate | Enclosure & thermal budget | Settle time |
|---|---|---|---|---|
| **1 · RP2350B microcontroller** (`T0`) | Default | Sparse 8-bit `Prime-Edge` weights under {{c:cadence_brain.cadence_sparse_max_kb}} kB of {{c:cadence_brain.rp2350_sram_total_kb}} kB SRAM; accuracy at 5–10 % sparsity on solid-FEM echoes is disputed | M.2 slot (`~0.5 W`; `17.0 W` machine total) | Target {{c:cadence_brain.rp2350_settle_target_ms_range|range}} ms (Design target); `4.4–6.1 ms` from instruction counts (Derived) |
| **2A · FPGA mezzanine** (`R1.5`+) | Permanent spinal upgrade (Design decision; Open) | Full or sparse `Cadence` Mind in dual-port block RAM, multi-tone lock-in DSP, `150 MHz` ring lock, Control Barrier Function safety filter and exact verifier | M.2 slot (`≤ 3.0 W`; stays installed alongside Cards 2B, 3 and 4) | Under `5 µs` design target (Open) |
| **2B · 6-layer `5.8 GHz` RF SIW Torus Heart PCB** (`R1.5`) | Prototype wave Heart (Design decision; RF physics Derived; board Open) | 12 coupled split-ring resonators (`6` on L1 + `6` on L3 via L2 broadside aperture slots in Rogers `RO4003C`) forming a genus-1 torus with varactor weights, Schottky/SiGe threshold cells and grounded afferent bias | `HDR140` bay (`54 × 140 × 14 mm` incl. RF shield can, `≤ 2.0 W`; `Card 2A + 2B ≤ 5.0 W`, `22.5 W` machine cap) | Under `150 ns` coherent RF settle (`Q_u ≈ 150–300`, `τ ≈ 8–16 ns`; Derived) |
| **3 · Hybrid optical core** (`T5`–`T6`, `M03` R2) | Split photonic core (Component physics Documented; composed loop Open) | Master coherent seed-laser rail + **Optical Mind** (`Sb₂S₃` photonic crossbar + `1.2 ns` `SiN` contractive loopback) + **Optical Heart** (`12`-laser planar φ-annulus), bridged to `M04` `K-1` `Fe:LiNbO₃` store & passive phase-conjugate mirror (`E → E*`) | `HDR140` (`58 × 150 × 22.5 mm`) + `HDR141` (`42 × 60 × 22.5 mm`) with micro-channel cold plate; `Card 2A` retained | `1.2–20 ns` optical settle; under `5 µs` digital verification (Open) |
| **4 · High-Q optical / diamond geodesic core** (`T8` / `T9`, `M03` R3) | Long-term horizon (`Claim` / `Open`) | Desktop `T8`: high-Q nested planar optical toroids + dense `Sb₂S₃` Mind inside `HDR140`. Ultimate Barrel `T9` (`Ø1,240 × 550 mm` plinth): **Toroidal Optical Heart Ring** encircling a **CVD-diamond acousto-optic geodesic Mind** (`M` SAW × `N` waveguides = `M·N` couplings) | Desktop `HDR140` (`22.5 mm` cap) or Ultimate Barrel `T9` plinth (`550 mm` tall); permanent digital verifier retained | Picoseconds to nanoseconds wave settle (Open; gated on five bench checks) |

Card 1's firmware passes 452 workstation checks and uses 59.5 kB of the {{c:cadence_brain.cadence_sparse_max_kb}} kB static memory budget on the target chip. It also stops the drive if the empty-chamber echo shows a flooded cassette (Simulated). Cards 2A–4 follow module `M03`'s upgrade path; see the [upgrade map](upgrades.html#m03), the [end-state compute & light architecture](architecture.html#end-state-compute-and-light-architecture) and the [3D CAD timeline](cad-3d.html).

#### Why the digital spinal reflex and exact verifier stay permanent (Design decision)

Analogue wave hardware — whether an RF board (`Card 2B`), a planar photonic core (`Card 3`) or a diamond geodesic cavity (`Card 4`) — never deletes the digital spinal controller (`Card 2A` or a later low-power verifier blade). Three duties stay permanently digital:

1. **Inviolable Tempo-1 reflexes (under `1 ms`).** Head-up safety switch, cassette-flood latch, temperature-ring freeze and the Control Barrier Function enforcing the {{c:desktop_geometry.plate_bending_stress_limit_mpa}} MPa glass bending limit cannot depend on a 4-to-8-bit analogue settle.
2. **The `measured | inferred` firewall.** Any chord or state emerging from a wave cavity is tagged `inferred` until the verifier checks its safety margins and the chamber sensors (`{{c:haptic_pzt.adc_fallback_mpn}}` echoes and `SMI` beams) return a `measured` confirmation.
3. **Exact discrete verification.** Continuous analogue substrates excel at fast parallel relaxation but cannot guarantee zero-error algebraic or parity invariants on their own; every wave proposal passes through an exact digital check (`Piece D` in [Cadence, memory and wave compute](cadence-memory.html#four-optical-compute-regimes-and-the-four-piece-program)) before reaching the bridge drivers.

#### Scoring compute honestly: four axes, three energy denominators and six hidden resources (Design decision)

Raw peak operations per second and geometric cavity mode counts routinely flatter prototype wave hardware. Every compute card in this programme is therefore scored on four axes adopted from the programme's compute-optimisation study:

| Axis | What it measures | Why it stops inflated claims |
|---|---|---|
| **1 · Volumetric rate (`Os`)** | Verified useful operations per unit volume per second | Penalises fragile benchtop optics that fill a table for a tiny problem |
| **2 · Efficiency across three denominators (`Os / J`)** | Reported separately per **wall-plug joule (`J_wall`)**, **carrier injection joule (`J_inject`)**, and **irreversible dissipation (`J_irrev`)** | Never lets laser or cavity dissipation masquerade as wall-plug power; `J_wall` governs the machine's `17.0 W` / `22.5 W` thermal ceiling |
| **3 · Bekenstein fraction** | Usable independent states divided by the cavity's physical surface-area information bound | Explains why a 1D waveguide ring sits near `10⁻⁵⁰` while a 2D wave-active geodesic surface scales much further |
| **4 · Five-clause programmability** | Fraction of cavity modes that can actually be **prepared, coupled, kept coherent, committed and read out** | Separates raw mode ceilings from real addressability: a 12-port optical toroid addresses `~10⁻³` of its modes; `Card 2B` addresses `0.5–1.0` of its 12 RF modes; a diamond `M` SAW × `N` waveguide geodesic targets `~10⁻¹` |

No card may claim a speedup without also publishing a **six-row hidden-resource audit**: (1) host pre-compilation, (2) calibration sweeps after thermal drift, (3) DAC/ADC/modulator conversion power, (4) cooling and thermal stabilisation (`INS-15`), (5) verification and analog retry tax, and (6) external fabrication seeds. Bring-up progresses through a strict five-tier ladder: **`FILTER` → `MEMORY` → `ERROR_CORRECTION` → `FIXED_POINT` → `PRODUCTION_PASS`**. Clearing the first four tiers earns a **`MECHANISM_PASS`** (the physics works); only beating the digital baseline on `J_wall`, accuracy and latency with all six hidden rows included earns a **`PRODUCTION_PASS`** and authorizes replacing the incumbent card.

Card 2A is justified immediately by faster reflexes, dense block-RAM accuracy on solid-FEM echoes, and driving `Card 2B` or optical modulators. Tests of the sparse network for Card 1 are in the [Cadence guide](cadence-memory.html#in-the-desktop-replicator).

<a id="optimal-transducer-to-compute-coupling"></a>

### Optimal transducer-to-compute coupling: breaking the conversion wall (Design decision; R2–R3 Open)

Most analogue and optical computers fail at the **electronic conversion wall** (`O → E → ADC → Digital → DAC → E → O`): repeatedly digitising and re-modulating fast internal wave states burns nearly all of the wall-plug power budget (`J_wall` hidden-resource row 3), breaks phase coherence, and adds orders of magnitude more latency than the wave cavity itself. The optimal Replicator control loop therefore obeys one coupling law: **keep every fast physical signal wave-native across the inner loop, couple domains through phase-preserving physical transducers, and digitise only once per frame on the compact settled boundary chord entering the permanent Piece-D verifier.**

<!-- COMPUTE_SVG:COUPLING_LOOP:BEGIN -->
<div class="diagram">
<svg viewBox="0 0 960 718" role="group" aria-labelledby="cl-title cl-desc" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,-apple-system,Segoe UI,sans-serif">
<title id="cl-title">Optimal multi-carrier transducer and compute coupling architecture</title>
<desc id="cl-desc">Seven physical coupling junctions J1 through J7 linking the build chamber, zero-cable spine, holographic crystal vault, toroidal Heart, contractive or diamond geodesic Mind, and permanent digital Piece-D verifier while avoiding inner-loop analog-to-digital conversion.</desc>
<rect x="0" y="0" width="960" height="718" rx="12" fill="#fffefa" stroke="#cbd5cf" stroke-width="1"/>
<defs>
<marker id="cl-arr-teal" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#186b60"/></marker>
<marker id="cl-arr-teal-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#186b60"/></marker>
<marker id="cl-arr-gold" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#8f6d10"/></marker>
<marker id="cl-arr-gold-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#8f6d10"/></marker>
<marker id="cl-arr-purple" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#6b3fa0"/></marker>
<marker id="cl-arr-purple-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#6b3fa0"/></marker>
<marker id="cl-arr-blue" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#1e4985"/></marker>
<marker id="cl-arr-blue-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#1e4985"/></marker>
<marker id="cl-arr-copper" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#b45309"/></marker>
<marker id="cl-arr-copper-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#b45309"/></marker>
<marker id="cl-arr-crimson" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#9b2226"/></marker>
<marker id="cl-arr-crimson-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#9b2226"/></marker>
<marker id="cl-arr-dim" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#5e6f68"/></marker>
<marker id="cl-arr-dim-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#5e6f68"/></marker>
</defs>
<rect x="1" y="1" width="958" height="52" rx="11" fill="#f2f5ef"/>
<line x1="1" y1="53" x2="959" y2="53" stroke="#cbd5cf" stroke-width="1"/>
<text x="20" y="24" font-size="13.2" font-weight="800" letter-spacing="0.35" fill="#173630">OPTIMAL TRANSDUCER-TO-COMPUTE COUPLING · MINIMUM-CONVERSION-WALL LOOP</text>
<text x="20" y="42" font-size="10.2" fill="#3d4d47">Seven physical junctions (J1–J7): keep fast settling wave-native; digitise once per frame on the compact boundary chord</text>
<rect x="802.4" y="14" width="139.6" height="24" rx="5" fill="#fffefa" stroke="#186b60" stroke-width="1.1"/>
<text x="872.2" y="29.5" text-anchor="middle" font-size="9" font-weight="750" letter-spacing="0.4" fill="#186b60">DESIGN · R2–R3 OPEN</text>
<rect x="24" y="63" width="11" height="11" rx="2.5" fill="#186b60"/>
<text x="40" y="72.5" font-size="9.6" font-weight="600" fill="#3d4d47">Acoustic / mechanical</text>
<rect x="182" y="63" width="11" height="11" rx="2.5" fill="#8f6d10"/>
<text x="198" y="72.5" font-size="9.6" font-weight="600" fill="#3d4d47">Coherent optical wavefront</text>
<rect x="376" y="63" width="11" height="11" rx="2.5" fill="#6b3fa0"/>
<text x="392" y="72.5" font-size="9.6" font-weight="600" fill="#3d4d47">Photorefractive / PCM (E → E*)</text>
<rect x="586" y="63" width="11" height="11" rx="2.5" fill="#b45309"/>
<text x="602" y="72.5" font-size="9.6" font-weight="600" fill="#3d4d47">RF / microwave Heart</text>
<rect x="742" y="63" width="11" height="11" rx="2.5" fill="#9b2226"/>
<text x="758" y="72.5" font-size="9.6" font-weight="600" fill="#3d4d47">Permanent digital safety (Piece D)</text>
<rect x="20" y="86" width="920" height="48" rx="8" fill="#fdf6e3" stroke="#8f6d10" stroke-width="1.4"/>
<text x="480" y="106" text-anchor="middle" font-size="11.6" font-weight="800" fill="#6b5006">MASTER COHERENT OPTICAL COMB ENGINE + SHARED CLOCK ({{c:clock_and_bus.xin_hz|mhz}} / {{c:clock_and_bus.sys_clk_hz|mhz}} MHz · skew ≤ {{c:clock_and_bus.sync_skew_max_ns}} ns)</text>
<text x="480" y="124" text-anchor="middle" font-size="9.8" fill="#7c5d0a">One phase-locked frequency comb feeds every optical cavity · Two-color gating: λ_gate writes M04; λ_read computes non-destructively · Optical LO for homodyne readout</text>
<rect x="20" y="158" width="248" height="424" rx="10" fill="#f7faf8" stroke="#186b60" stroke-width="1.5"/>
<text x="144" y="177" text-anchor="middle" font-size="10.8" font-weight="800" letter-spacing="0.35" fill="#173630">BUILD CHAMBER (SEPARATE CAVITY)</text>
<text x="144" y="191" text-anchor="middle" font-size="8.9" fill="#5e6f68">Sound pushes 900,000× harder · Light senses &amp; locks</text>
<rect x="32" y="204" width="224" height="114" rx="8" fill="#fffefa" stroke="#186b60" stroke-width="1.4"/>
<text x="48" y="223" font-size="11" font-weight="750" fill="#173630">Chamber → Optical Carrier</text>
<text x="40" y="241" font-size="9.4" fill="#3d4d47">• Bulk LightRead: {{c:mosquito_smi.lightread_coef_rad_per_pa_m}} rad/(Pa·m)</text>
<text x="40" y="256" font-size="9.4" fill="#3d4d47">• X-1 / diaphragm boundary reflection</text>
<text x="40" y="271" font-size="9.4" fill="#3d4d47">• Sound rides as optical sidebands</text>
<text x="40" y="286" font-size="9.4" fill="#3d4d47">  (ω_opt ± Ω_ac) → homodyne wavefront</text>
<text x="40" y="301" font-size="9.4" fill="#3d4d47">• Zero inner-loop ADCs at ~10⁵ pixels</text>
<circle cx="32.0" cy="204.0" r="11.0" fill="#186b60" stroke="#fffefa" stroke-width="1.8"/><text x="32.0" y="207.5" text-anchor="middle" font-size="9.2" font-weight="800" fill="#fffefa">J1</text>
<rect x="32" y="330" width="224" height="78" rx="8" fill="#f2f5ef" stroke="#cbd5cf" stroke-width="1.1"/>
<rect x="54" y="337" width="180" height="4.5" rx="2" fill="#186b60" opacity="0.8"/>
<rect x="54" y="396" width="180" height="4.5" rx="2" fill="#186b60" opacity="0.8"/>
<polyline points="60.0,369.0 64.6,369.3 69.2,370.2 73.8,371.5 78.4,372.7 83.0,373.6 87.6,373.8 92.2,373.1 96.8,371.4 101.4,369.0 106.0,366.1 110.6,363.2 115.2,360.8 119.8,359.2 124.4,358.8 129.0,359.8 133.6,362.0 138.2,365.3 142.8,369.0 147.4,372.7 152.0,376.0 156.6,378.2 161.2,379.2 165.8,378.8 170.4,377.2 175.0,374.8 179.6,371.9 184.2,369.0 188.8,366.6 193.4,364.9 198.0,364.2 202.6,364.4 207.2,365.3 211.8,366.5 216.4,367.8 221.0,368.7 225.6,369.0" fill="none" stroke="#186b60" stroke-width="1.4" opacity="0.7"/>
<line x1="42" y1="354" x2="246" y2="384" stroke="#8f6d10" stroke-width="1.3" stroke-dasharray="4 2"/>
<line x1="42" y1="384" x2="246" y2="354" stroke="#8f6d10" stroke-width="1.3" stroke-dasharray="4 2"/>
<circle cx="144" cy="369" r="6" fill="#b45309" stroke="#fffefa" stroke-width="1.5"/>
<rect x="64" y="344" width="160" height="14" rx="4" fill="#fffefa" fill-opacity="0.86"/>
<text x="144" y="354" text-anchor="middle" font-size="8.4" font-weight="700" fill="#173630">Acoustic node + Optical AND-lock</text>
<rect x="58" y="381" width="172" height="13" rx="3" fill="#fffefa" fill-opacity="0.86"/>
<text x="144" y="390.5" text-anchor="middle" font-size="8.2" fill="#5e6f68">Neutral matter only (q ≤ {{c:electrostatics_and_matter_loop.max_bead_charge_pc}} pC)</text>
<rect x="32" y="420" width="224" height="148" rx="8" fill="#fffefa" stroke="#8f6d10" stroke-width="1.4"/>
<text x="48" y="439" font-size="11" font-weight="750" fill="#173630">Direct Wave Actuation</text>
<text x="40" y="457.0" font-size="9.4" fill="#3d4d47">• R1–R2: 6+6 PZT-8 ({{c:clock_and_bus.pio_tick_ns}} ns PIO)</text>
<text x="40" y="472.2" font-size="9.4" fill="#3d4d47">  + head-mounted M05 cure + 6 SLMs</text>
<text x="40" y="487.4" font-size="9.4" fill="#3d4d47">• R3 T9: Optically-gated piezo film</text>
<text x="40" y="502.6" font-size="9.4" fill="#3d4d47">  1 shared AC rail + 1 projected</text>
<text x="40" y="517.8" font-size="9.4" fill="#3d4d47">  optical hologram → ~10⁵ pixels</text>
<text x="40" y="533.0" font-size="9.4" fill="#3d4d47">• Zero per-pixel copper drive wires</text>
<text x="40" y="548.2" font-size="9.4" fill="#3d4d47">• Stops only when J1 echo matches</text>
<circle cx="32.0" cy="420.0" r="11.0" fill="#8f6d10" stroke="#fffefa" stroke-width="1.8"/><text x="32.0" y="423.5" text-anchor="middle" font-size="9.2" font-weight="800" fill="#fffefa">J7</text>
<rect x="284" y="158" width="130" height="424" rx="10" fill="#e2ede5" stroke="#186b60" stroke-width="1.4"/>
<text x="349" y="177" text-anchor="middle" font-size="10.8" font-weight="800" fill="#173630">M02 SPINE</text>
<text x="349" y="191" text-anchor="middle" font-size="8.9" fill="#5e6f68">Defeats fiber drift</text>
<rect x="294" y="204" width="110" height="148" rx="7" fill="#fffefa" stroke="#6b3fa0" stroke-width="1.3"/>
<text x="349" y="222" text-anchor="middle" font-size="9.6" font-weight="750" fill="#6b3fa0">Afferent Return</text>
<text x="349" y="238.0" text-anchor="middle" font-size="8.6" fill="#3d4d47">SM fiber drifts</text>
<text x="349" y="250.8" text-anchor="middle" font-size="8.6" fill="#3d4d47">43.8 rad/(m·K)</text>
<text x="349" y="263.6" text-anchor="middle" font-size="8.6" fill="#3d4d47">───────────</text>
<text x="349" y="276.4" text-anchor="middle" font-size="8.6" fill="#3d4d47">R2: 12-fibre 80 µm</text>
<text x="349" y="289.2" text-anchor="middle" font-size="8.6" fill="#3d4d47">digital ribbon</text>
<text x="349" y="302.0" text-anchor="middle" font-size="8.6" fill="#3d4d47">T8: 12 axial 1310 nm</text>
<text x="349" y="314.8" text-anchor="middle" font-size="8.6" fill="#3d4d47">free-space beams</text>
<text x="349" y="327.6" text-anchor="middle" font-size="8.6" fill="#3d4d47">T9: Double-pass</text>
<text x="349" y="340.4" text-anchor="middle" font-size="8.6" fill="#3d4d47">PCM (E → E*) heals</text>
<circle cx="294.0" cy="204.0" r="11.0" fill="#6b3fa0" stroke="#fffefa" stroke-width="1.8"/><text x="294.0" y="207.5" text-anchor="middle" font-size="9.2" font-weight="800" fill="#fffefa">J2</text>
<rect x="294" y="420" width="110" height="148" rx="7" fill="#fffefa" stroke="#186b60" stroke-width="1.3"/>
<text x="349" y="438" text-anchor="middle" font-size="9.6" font-weight="750" fill="#186b60">Certified Drive</text>
<text x="349" y="454.0" text-anchor="middle" font-size="8.6" fill="#3d4d47">Verified .fcode</text>
<text x="349" y="466.8" text-anchor="middle" font-size="8.6" fill="#3d4d47">+ SLM pages</text>
<text x="349" y="479.6" text-anchor="middle" font-size="8.6" fill="#3d4d47">───────────</text>
<text x="349" y="492.4" text-anchor="middle" font-size="8.6" fill="#3d4d47">R2: Head-mounted</text>
<text x="349" y="505.2" text-anchor="middle" font-size="8.6" fill="#3d4d47">M05 cure laser</text>
<text x="349" y="518.0" text-anchor="middle" font-size="8.6" fill="#3d4d47">(no bend loss)</text>
<text x="349" y="530.8" text-anchor="middle" font-size="8.6" fill="#3d4d47">T8: Hard-stop</text>
<text x="349" y="543.6" text-anchor="middle" font-size="8.6" fill="#3d4d47">inductive power</text>
<text x="349" y="556.4" text-anchor="middle" font-size="8.6" fill="#3d4d47">T9: Optical gate</text>
<rect x="430" y="158" width="510" height="424" rx="10" fill="#f7faf8" stroke="#173630" stroke-width="1.5"/>
<text x="685" y="177" text-anchor="middle" font-size="10.8" font-weight="800" letter-spacing="0.35" fill="#173630">PLINTH WAVE-NATIVE COMPUTE &amp; STORAGE BAY (ZERO INNER ADC/DAC)</text>
<text x="685" y="191" text-anchor="middle" font-size="9.1" fill="#5e6f68">All internal settling passes stay optical or RF · Only the compact final boundary chord hits digital silicon</text>
<rect x="444" y="204" width="230" height="144" rx="8" fill="#f4eff9" stroke="#6b3fa0" stroke-width="1.5"/>
<text x="462" y="223" font-size="11" font-weight="750" fill="#6b3fa0">M04 · Store &amp; Passive PCM</text>
<text x="454" y="241" font-size="9.3" fill="#3d4d47">• K-1 Fe:LiNbO₃ (10 mm → 8 cm³)</text>
<text x="454" y="256" font-size="9.3" fill="#3d4d47">• Two-color gating (R198): non-volatile</text>
<text x="454" y="271" font-size="9.3" fill="#3d4d47">• Parallel Bragg recall ⟨ψ_echo | ψ_k⟩</text>
<text x="454" y="286" font-size="9.3" fill="#3d4d47">  directly seeds M03 optically</text>
<text x="454" y="301" font-size="9.3" fill="#3d4d47">• Passive PCM (E → E*) supplies true</text>
<text x="454" y="316" font-size="9.3" fill="#3d4d47">  Hermitian adjoint W_fb = W_fwd†</text>
<text x="454" y="331" font-size="9.3" fill="#3d4d47">• Output tagged: inferred</text>
<circle cx="444.0" cy="204.0" r="11.0" fill="#6b3fa0" stroke="#fffefa" stroke-width="1.8"/><text x="444.0" y="207.5" text-anchor="middle" font-size="9.2" font-weight="800" fill="#fffefa">J3</text>
<rect x="698" y="204" width="228" height="134" rx="8" fill="#fff7ed" stroke="#b45309" stroke-width="1.5"/>
<text x="716" y="223" font-size="11" font-weight="750" fill="#b45309">HEART · Toroidal Context (χ = 0)</text>
<text x="708" y="241" font-size="9.3" fill="#3d4d47">• Damped complex resonators (#151):</text>
<text x="708" y="256" font-size="9.3" fill="#3d4d47">  m(t+1) = D·R(ωΔt)m(t) + B·e(t)</text>
<text x="708" y="271" font-size="9.3" fill="#3d4d47">• R1.5: 5.8 GHz 6-layer RF SIW PCB</text>
<text x="708" y="286" font-size="9.3" fill="#3d4d47">• R2: 12-laser planar φ-annulus</text>
<text x="708" y="301" font-size="9.3" fill="#3d4d47">• R3 T9: High-Q toroidal optical ring</text>
<text x="708" y="316" font-size="9.3" fill="#3d4d47">• Grounded by afferent errors (INS-51)</text>
<circle cx="698.0" cy="204.0" r="11.0" fill="#b45309" stroke="#fffefa" stroke-width="1.8"/><text x="698.0" y="207.5" text-anchor="middle" font-size="9.2" font-weight="800" fill="#fffefa">J4</text>
<rect x="700" y="349" width="224" height="24" rx="12" fill="#ecfeff" stroke="#0e7490" stroke-width="1.2"/>
<text x="812" y="364.5" text-anchor="middle" font-size="8.8" font-weight="750" fill="#0e7490">Evanescent tap κ = 0.05–0.15 (Small-Gain)</text>
<rect x="698" y="386" width="228" height="182" rx="8" fill="#eef4fb" stroke="#1e4985" stroke-width="1.5"/>
<text x="716" y="405" font-size="11" font-weight="750" fill="#1e4985">MIND · Contractive / Geodesic</text>
<text x="708" y="423.0" font-size="9.2" fill="#3d4d47">• Strictly contractive settle (q &lt; 1)</text>
<text x="708" y="438.2" font-size="9.2" fill="#3d4d47">• R1.5: FPGA BRAM Cadence (&lt; 5 µs)</text>
<text x="708" y="453.4" font-size="9.2" fill="#3d4d47">• R2: Sb₂S₃ crossbar + 1.2 ns SiN</text>
<text x="708" y="468.6" font-size="9.2" fill="#3d4d47">• R3 T9: Achiral / double-gyroid</text>
<text x="708" y="483.8" font-size="9.2" fill="#3d4d47">  CVD-diamond geodesic (|ξ| &lt; 10⁻¹²)</text>
<text x="708" y="499.0" font-size="9.2" fill="#3d4d47">• M GHz SAWs write Δn = −½n³p_eff·ε</text>
<text x="708" y="514.2" font-size="9.2" fill="#3d4d47">  across N waveguides → M·N weights</text>
<text x="708" y="529.4" font-size="9.2" fill="#3d4d47">• 10,000× Born–Oppenheimer split</text>
<text x="708" y="544.6" font-size="9.2" fill="#3d4d47">  (10 µs SAW frame · 1 ns light settle)</text>
<circle cx="698.0" cy="386.0" r="11.0" fill="#1e4985" stroke="#fffefa" stroke-width="1.8"/><text x="698.0" y="389.5" text-anchor="middle" font-size="9.2" font-weight="800" fill="#fffefa">J5</text>
<rect x="444" y="386" width="230" height="182" rx="8" fill="#fdeeee" stroke="#9b2226" stroke-width="1.6"/>
<text x="462" y="405" font-size="10.9" font-weight="800" fill="#9b2226">PERMANENT VERIFIER (Piece D)</text>
<text x="454" y="423.0" font-size="9.2" fill="#5c1a1d">• FPGA / ASIC — NEVER DELETED</text>
<text x="454" y="438.2" font-size="9.2" fill="#5c1a1d">• Taps ONLY compact settled chord</text>
<text x="454" y="453.4" font-size="9.2" fill="#5c1a1d">  (12–62 ports, 100 Hz–10 kHz)</text>
<text x="454" y="468.6" font-size="9.2" fill="#5c1a1d">• Tempo-1 &lt; 1 ms hardware interlocks</text>
<text x="454" y="483.8" font-size="9.2" fill="#5c1a1d">• &lt; {{c:desktop_geometry.plate_bending_stress_limit_mpa}} MPa glass CBF-QP filter</text>
<text x="454" y="499.0" font-size="9.2" fill="#5c1a1d">• Exact F₂ / discrete parity check</text>
<text x="454" y="514.2" font-size="9.2" fill="#5c1a1d">• measured | inferred firewall</text>
<text x="454" y="529.4" font-size="9.2" fill="#5c1a1d">• Streams grounded error e(t) → Heart</text>
<text x="454" y="544.6" font-size="9.2" fill="#5c1a1d">  &amp; fresh LMQ8 calibration → Mind</text>
<circle cx="444.0" cy="386.0" r="11.0" fill="#9b2226" stroke="#fffefa" stroke-width="1.8"/><text x="444.0" y="389.5" text-anchor="middle" font-size="9.2" font-weight="800" fill="#fffefa">J6</text>
<g fill="none" stroke-width="2">
<path d="M144 134 V156" stroke="#8f6d10" marker-end="url(#cl-arr-gold)"/>
<path d="M559 134 V156" stroke="#8f6d10" marker-end="url(#cl-arr-gold)"/>
<path d="M812 134 V156" stroke="#8f6d10" marker-end="url(#cl-arr-gold)"/>
<path d="M256 261 H292" stroke="#8f6d10" marker-end="url(#cl-arr-gold)"/>
<path d="M404 261 H442" stroke="#6b3fa0" marker-end="url(#cl-arr-purple)"/>
<path d="M674 252 H696" stroke="#6b3fa0" marker-end="url(#cl-arr-purple)"/>
<path d="M698 270 H676" stroke="#6b3fa0" marker-end="url(#cl-arr-purple)"/>
<path d="M620 348 V366 H686 V428 H696" stroke="#8f6d10" marker-end="url(#cl-arr-gold)"/>
<path d="M812 338 V349" stroke="#b45309"/>
<path d="M812 373 V384" stroke="#1e4985" marker-end="url(#cl-arr-blue)"/>
<path d="M698 476 H676" stroke="#9b2226" marker-end="url(#cl-arr-crimson)"/>
<path d="M559 386 V362 H686 V300 H696" stroke="#9b2226" stroke-width="1.5" stroke-dasharray="4 3" marker-end="url(#cl-arr-crimson)"/>
<path d="M444 494 H406" stroke="#186b60" marker-end="url(#cl-arr-teal)"/>
<path d="M294 494 H258" stroke="#186b60" marker-end="url(#cl-arr-teal)"/>
</g>
<rect x="20" y="596" width="296" height="104" rx="8" fill="#f2f5ef" stroke="#186b60" stroke-width="1.2"/>
<text x="34" y="618" font-size="10.2" font-weight="800" fill="#186b60">1 · CONVERSION WALL BROKEN</text>
<text x="34" y="638" font-size="9.5" fill="#3d4d47">Internal dimension (10⁴–10⁶ modes) never crosses</text>
<text x="34" y="655" font-size="9.5" fill="#3d4d47">an ADC/DAC; only 12–62 boundary ports digitise</text>
<text x="34" y="672" font-size="9.5" fill="#3d4d47">once per frame at Piece-D Verifier.</text>
<rect x="332" y="596" width="296" height="104" rx="8" fill="#f2f5ef" stroke="#1e4985" stroke-width="1.2"/>
<text x="346" y="618" font-size="10.2" font-weight="800" fill="#1e4985">2 · STABILITY BY GEOMETRY</text>
<text x="346" y="638" font-size="9.5" fill="#3d4d47">Fixed evanescent tap κ = 0.05–0.15 physically</text>
<text x="346" y="655" font-size="9.5" fill="#3d4d47">enforces Small-Gain stability so Heart memory</text>
<text x="346" y="672" font-size="9.5" fill="#3d4d47">never breaks Mind contraction (q &lt; 1).</text>
<rect x="644" y="596" width="296" height="104" rx="8" fill="#f2f5ef" stroke="#8f6d10" stroke-width="1.2"/>
<text x="658" y="618" font-size="10.2" font-weight="800" fill="#8f6d10">3 · DUAL-SCALE SOUND + LIGHT</text>
<text x="658" y="638" font-size="9.5" fill="#3d4d47">Chamber: sound writes matter, light senses/locks.</text>
<text x="658" y="655" font-size="9.5" fill="#3d4d47">T9 Diamond Core: GHz SAW writes Δn weights,</text>
<text x="658" y="672" font-size="9.5" fill="#3d4d47">optical waveguides settle M·N couplings in ns.</text>
</svg>
</div>
<!-- COMPUTE_SVG:COUPLING_LOOP:END -->

Seven physical junctions (`J1`–`J7`) close this loop from the build chamber through the plinth and back to actuation:

| Junction | Interface | Optimal coupling mechanism | Evolution (`R1.5 → R2 → R3 T9`) |
|---|---|---|---|
| **J1 · Readout** | Chamber acoustics → optical carrier | Bulk `LightRead` ({{c:mosquito_smi.lightread_coef_rad_per_pa_m}} rad/(Pa·m)) + boundary `X-1` optomechanical reflection impressing sound onto optical sidebands (`ω_opt ± Ω_ac`); optical homodyne with the master comb yields a complex wavefront without inner ADCs | `12` {{c:haptic_pzt.adc_fallback_mpn}} + `24` `SMI` → `U2` diffractive strips → `62` tri-field / `X-1` optomechanical tiles |
| **J2 · Spine (`M02`)** | Moving lift stroke & rigid barrel wall | Defeats standard single-mode fibre drift (`43.8 rad/(m·K)`) and moving bend loss by keeping phase-critical optics inside the rigid plinth on Desktop and healing barrel trunks with double-pass phase-conjugate mirrors (`E → E*`) at `T9` | `12`-fibre `80 µm` digital ribbon + head-mounted `M05` cure → `12` axial `1310 nm` free-space beams + inductive hard-stop power → double-pass PCM trunks |
| **J3 · Store (`M04`)** | Light engine → crystal vault ↔ compute core | One master coherent optical comb locked to the {{c:clock_and_bus.xin_hz|mhz}} / {{c:clock_and_bus.sys_clk_hz|mhz}} MHz clock; **two-color photorefractive gating** (`R198`, short `λ_gate` writes, long `λ_read` reads non-destructively); parallel Bragg recall seeds `M03`; passive PCM (`E → E*`) supplies true Hermitian feedback `W_fb = W_fwd†` | Plinth seed rail + `K-1` (`10×10×10 mm` `Fe:LiNbO₃`) → comb engine + `8 cm³` Keeper Vault & PCM |
| **J4 · Heart ↔ Mind** | Toroidal context (`χ = 0`) ↔ contractive inference (`q < 1`) | Hardware **Small-Gain Theorem** (`‖G_Heart‖·‖G_Mind‖ < 1`): a grounded bank of damped complex resonators (`#151`: Damped Complex LRU beat GRU and nonlinear Hopf-Tonnetz by `21.5–30.1 %` on blackout NRMSE in 5-seed solid-FEM simulation) couples through fixed weak evanescent tap bridges (`κ = 0.05–0.15`) so Heart memory never breaks Mind contraction | `Card 2B` `5.8 GHz` RF SIW torus ↔ `Card 2A` FPGA → `12`-laser φ-annulus ↔ `Sb₂S₃`/`SiN` → `6` evanescent bridges linking Heart Ring to Diamond Geodesic |
| **J5 · Inside `T9` Mind** | Programming `M·N` optical weights without `N²` wires | Inside an achiral or mirror-paired double-gyroid CVD-diamond geodesic shell (`|ξ| < 10⁻¹²`), `M` GHz SAW transducers write strain gratings (`Δn = −½ n³ p_eff ε`) Bragg-matched to `N` optical waveguides: `M + N` boundary ports yield `M · N` zero-wear dynamic weights with a `10,000×` internal Born–Oppenheimer split (`~10 µs` SAW frame vs. `~1 ns` optical settle) | Static/slow `Sb₂S₃` weights (`R2`) → CVD-diamond `M` SAW × `N` waveguide geodesic (`T9`, `Claim / Open`, gated on `G1`–`G5`) |
| **J6 · Verification** | Wave core → permanent digital Piece-D verifier | Never digitise internal iterations (`10⁴–10⁶` modes); tap **only the compact settled boundary chord** (`12`–`62` ports) at frame rate into `Card 2A` / the Verifier Blade for Tempo-1 `< 1 ms` interlocks, `< {{c:desktop_geometry.plate_bending_stress_limit_mpa}} MPa` glass CBF, exact `F₂`/parity checks and the `measured | inferred` firewall | `Card 2A` M.2 FPGA (`R1.5`–`T8`) → dedicated vertical FPGA/ASIC Verifier Blade (`T9`) |
| **J7 · Actuation** | Verified command → chamber `M01` + `M05` | Desktop uses wired PZT-8 bridges (`{{c:clock_and_bus.pio_tick_ns}} ns` PIO timing) + `M05` multi-field AND-gating. Long-term `T9` uses an **optically-gated photoconductive piezo film**: one shared AC ultrasonic power rail + one projected optical hologram switches conductivity locally, driving `~10⁵` virtual acoustic pixels with zero per-pixel wires | `6+6` PZT-8 + `6` flat SLM panels → `62` tri-field pods + optically-gated continuous piezo film (`~10⁵` elements) |

## Long-term direction

The long-term design keeps the contract above and replaces what implements it. None of this has been simulated as a composed system ([Architecture](architecture.html#long-term-architecture-and-the-desktop-replicator)).

- **Sources.** A continuous piezoelectric layer with about 10⁵ optically switched elements replaces the twelve wired discs ([Acoustics](acoustics.html#long-term-direction)).
- **Sensing.** Passive diffractive optics and fibre-coupled tomography replace discrete laser channels ([Optics](optics.html#long-term-direction)).
- **Computing.** Waves in optical cavities and, later, excitable soft-matter wave substrates replace the clocked controller ([substrate ladder](cadence-memory.html#long-term-direction-the-substrate-ladder)).

## Open questions

| Question | Who answers it |
|---|---|
| Does the 16-bit receive path resolve the echo with five tones present, and what is the front-end circuit? | Electrical design and simulation |
| What drive stage and voltage does a holding pressure require, given the solid plate model? | Electrical design and plate model together |
| How are fractional tick periods and shared square-wave harmonics handled? | Firmware design |
| How are the multiplied clocks on different boards phase-aligned? | Circuit and firmware design |
| Can one controller take in the converter data beside the drive output, and how are the laser channels demodulated? | Firmware in emulation |
| Is a comparator good enough for the laser signal? Which amplifier circuit, and what signal level reaches it? | Circuit design and simulation |
| What is the bus message layout? | Firmware design |
| What is the laser class? | Safety review |
