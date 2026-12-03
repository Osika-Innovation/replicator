# Architecture

The Replicator shapes sound, light and electric or magnetic fields in one shared work volume, where material is arranged, locked, inspected and taken apart with no tool touching it. The build mode is volumetric single-shot assembly: the whole 3D field is set at once, and matter settles into the programmed shape in parallel ([how](manufacturing.html#volumetric-single-shot-assembly)). Every size of the machine, from the [Desktop Replicator](desktop-replicator.html) to the [long-term machine](ultimate-replicator.html), is the same two-zone cylinder: a build chamber on top, a plinth below for storage, release, power and compute, and one mid-plane between. Growing the machine changes diameters and swaps modules across fixed interfaces. It does not change the layout.

- **The layout is fixed by ratios, not millimetres** (*Design decision*): plate width against gap height, source spacing against the sound wavelength, and any opening in a plate against the plate's width.
- **The numbers do not carry over** (*Derived*). Force, heat, loss, bandwidth, manufacture and measurement are worked out again at every size.

Subsystem datasheets, the interface control matrix and the log of deleted parts are in [Subsystems and interfaces](subsystems.html). Every figure carries an evidence label, defined in [Current state](status.html#evidence-labels). No row on this page is Measured.

## The machine in one picture

<div class="diagram master">
<input class="flowradio" type="radio" name="msflow" id="fl-all" checked><label for="fl-all">All flows</label>
<input class="flowradio" type="radio" name="msflow" id="fl-matter"><label for="fl-matter">Matter</label>
<input class="flowradio" type="radio" name="msflow" id="fl-act"><label for="fl-act">Actuation</label>
<input class="flowradio" type="radio" name="msflow" id="fl-sense"><label for="fl-sense">Sensing</label>
<input class="flowradio" type="radio" name="msflow" id="fl-power"><label for="fl-power">Power and heat</label>
<!-- MASTER_STACK:BEGIN -->
<svg viewBox="0 0 912 1140" role="group" aria-labelledby="ms-title ms-desc" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,-apple-system,Segoe UI,sans-serif">
<title id="ms-title">Master subsystem block diagram of the unified cylindrical two-zone stack</title>
<desc id="ms-desc">An upper build cylinder sits on a mid-plane reflector and transfer gate, which sits on a lower plinth holding storage, release, power and compute. A workstation is tethered below. Four colour-coded buses run alongside: matter and return, actuation, sensing and telemetry, and power and heat. Every block links to its subsystem guide.</desc>
<defs>
<marker id="ms-matter" markerWidth="8" markerHeight="8" refX="6.5" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 .8 L7 4 L0 7.2z" fill="#9a542e"/></marker>
<marker id="ms-act" markerWidth="8" markerHeight="8" refX="6.5" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 .8 L7 4 L0 7.2z" fill="#166b60"/></marker>
<marker id="ms-sense" markerWidth="8" markerHeight="8" refX="6.5" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 .8 L7 4 L0 7.2z" fill="#2b5fa8"/></marker>
<marker id="ms-power" markerWidth="8" markerHeight="8" refX="6.5" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 .8 L7 4 L0 7.2z" fill="#a8323a"/></marker>
</defs>
<text x="120" y="30" font-size="14" font-weight="700" fill="#173630">Unified cylindrical two-zone stack</text>
<text x="800" y="30" font-size="10.5" text-anchor="end" fill="#3d4d47">Desktop Replicator · every block is a link · dots mark its flows</text>
<g class="fl fl-matter" stroke="#9a542e" fill="none" stroke-width="2.6">
<path d="M40 300 V866"/>
<path d="M120 866 H40"/><circle cx="120" cy="866" r="4" fill="#9a542e" stroke="none"/>
<path d="M40 545 H113" marker-end="url(#ms-matter)"/><path d="M120 557 H47" stroke-dasharray="5 3" marker-end="url(#ms-matter)"/>
<path d="M40 300 H113" marker-end="url(#ms-matter)"/><path d="M120 312 H47" stroke-dasharray="5 3" marker-end="url(#ms-matter)"/>
</g>
<g class="fl fl-power" stroke="#a8323a" fill="none" stroke-width="2.6">
<path d="M100 125 V884"/>
<path d="M120 884 H100"/><circle cx="120" cy="884" r="4" fill="#a8323a" stroke="none"/>
<path d="M100 690 H113" marker-end="url(#ms-power)"/>
<path d="M100 125 H113" marker-end="url(#ms-power)"/>
</g>
<g class="fl fl-act" stroke="#166b60" fill="none" stroke-width="2.6">
<path d="M820 112 V778"/>
<path d="M800 778 H820"/><circle cx="800" cy="778" r="4" fill="#166b60" stroke="none"/>
<path d="M800 676 H820"/><circle cx="800" cy="676" r="4" fill="#166b60" stroke="none"/>
<path d="M820 536 H807" marker-end="url(#ms-act)"/>
<path d="M820 250 H807" marker-end="url(#ms-act)"/>
<path d="M820 112 H807" marker-end="url(#ms-act)"/>
</g>
<g class="fl fl-sense" stroke="#2b5fa8" fill="none" stroke-width="2.6">
<path d="M866 138 V705"/>
<path d="M800 138 H866"/><circle cx="800" cy="138" r="4" fill="#2b5fa8" stroke="none"/>
<path d="M800 360 H866"/><circle cx="800" cy="360" r="4" fill="#2b5fa8" stroke="none"/>
<path d="M800 568 H866"/><circle cx="800" cy="568" r="4" fill="#2b5fa8" stroke="none"/>
<path d="M866 705 H807" marker-end="url(#ms-sense)"/>
</g>
<text class="fl fl-matter" transform="rotate(-90 16 480)" x="16" y="480" text-anchor="middle" font-size="10" font-weight="600" fill="#9a542e" stroke="#fffefa" stroke-width="3.5" paint-order="stroke">MATTER AND RETURN · neutral grains and droplets only · charge ≤ {{c:electrostatics_and_matter_loop.max_bead_charge_pc}} pC per bead</text>
<text class="fl fl-matter" transform="rotate(-90 29 480)" x="29" y="480" text-anchor="middle" font-size="10" font-weight="600" fill="#9a542e" stroke="#fffefa" stroke-width="3.5" paint-order="stroke">air at {{c:electrostatics_and_matter_loop.chamber_ambient_rh_pct_range|range}} % RH · fed up from the storage bucket through the cassette gate · gate mechanism OPEN · return (dashed)</text>
<text class="fl fl-power" transform="rotate(-90 76 480)" x="76" y="480" text-anchor="middle" font-size="10" font-weight="600" fill="#a8323a" stroke="#fffefa" stroke-width="3.5" paint-order="stroke">POWER AND HEAT · USB-C in · {{c:haptic_pzt.bridge_rail_v}} V bridge rail · 5 V driver logic · 3.3 V logic and lasers</text>
<text class="fl fl-power" transform="rotate(-90 89 480)" x="89" y="480" text-anchor="middle" font-size="10" font-weight="600" fill="#a8323a" stroke="#fffefa" stroke-width="3.5" paint-order="stroke">17.0 W in total (22.5 W with the gate-array card) · ceiling kept 1.9 K warmer than floor</text>
<text class="fl fl-act" transform="rotate(-90 838 480)" x="838" y="480" text-anchor="middle" font-size="10" font-weight="600" fill="#166b60" stroke="#fffefa" stroke-width="3.5" paint-order="stroke">ACTUATION · 12 channels ≤ {{c:haptic_pzt.max_drive_v_peak_single_tone}} V peak · tones {{c:desktop_geometry.comb_tones_hz|khz}} kHz · timing step {{c:clock_and_bus.pio_tick_ns}} ns</text>
<text class="fl fl-act" transform="rotate(-90 851 480)" x="851" y="480" text-anchor="middle" font-size="10" font-weight="600" fill="#166b60" stroke="#fffefa" stroke-width="3.5" paint-order="stroke">pattern ring {{c:clock_and_bus.transmit_ring_us}} µs · frame 10 ms · {{c:mosquito_smi.total_ommatidia}} lasers ≤ 5 mW each · no EM drive fitted</text>
<text class="fl fl-sense" transform="rotate(-90 884 480)" x="884" y="480" text-anchor="middle" font-size="10" font-weight="600" fill="#2b5fa8" stroke="#fffefa" stroke-width="3.5" paint-order="stroke">SENSING AND TELEMETRY · 16-bit echo read · one {{c:clock_and_bus.capture_burst_us}} µs capture per 10 ms frame</text>
<text class="fl fl-sense" transform="rotate(-90 897 480)" x="897" y="480" text-anchor="middle" font-size="10" font-weight="600" fill="#2b5fa8" stroke="#fffefa" stroke-width="3.5" paint-order="stroke">lock-in 4 ms for 8 channels · {{c:mosquito_smi.total_ommatidia}} optical rays · board bus 75 Mbit/s · calibrated read 2.3 ms</text>
<rect x="120" y="44" width="680" height="414" rx="12" fill="#e9f1e9" stroke="#173630" stroke-width="1.5"/>
<text x="135" y="65" font-size="12.5" font-weight="700" letter-spacing=".6" fill="#173630">UPPER BUILD CYLINDER</text>
<text x="135" y="80" font-size="10" fill="#3d4d47">stock glass tube {{c:desktop_geometry.glass_cylinder_id_od_mm|x}} mm · {{c:desktop_geometry.gap_mm}} mm between the plates · lifts {{c:desktop_geometry.lift_stroke_mm}} mm with the head</text>
<a href="acoustics.html" class="bk on-act on-sense on-power" aria-label="Upper acoustic lamina (in the head)">
<rect x="135" y="92" width="318" height="66" rx="7" fill="#fffefa" stroke="#173630" stroke-width="1.2"/>
<text x="145" y="110" font-size="12.5" font-weight="600" fill="#173630">Upper acoustic lamina (in the head)</text>
<text x="145" y="125" font-size="10" fill="#3d4d47">{{c:desktop_geometry.ports_per_plate}} × PZT-8 Ø{{c:desktop_geometry.pzt_diameter_mm}} × {{c:desktop_geometry.pzt_thickness_mm}} mm · {{c:haptic_pzt.hbridge_driver_mpn}} full bridges</text>
<text x="145" y="138" font-size="10" fill="#3d4d47">echo read on the drive wires by {{c:haptic_pzt.adc_fallback_mpn}}, 16 bit</text>
<text x="444" y="152" font-size="8.3" letter-spacing=".4" text-anchor="end" fill="#166b60">DESIGN · SIMULATED</text>
<circle class="fl fl-act" cx="148" cy="149" r="3.6" fill="#166b60"/>
<circle class="fl fl-sense" cx="158" cy="149" r="3.6" fill="#2b5fa8"/>
<circle class="fl fl-power" cx="168" cy="149" r="3.6" fill="#a8323a"/>
</a>
<a href="acoustics.html#known-limits" class="bk on-act on-sense" aria-label="Gap actuator and resonance lock">
<rect x="467" y="92" width="318" height="66" rx="7" fill="#fffefa" stroke="#173630" stroke-width="1.2"/>
<text x="477" y="110" font-size="12.5" font-weight="600" fill="#173630">Gap actuator and resonance lock</text>
<text x="477" y="125" font-size="10" fill="#3d4d47">follows gap ÷ sound speed: 0.41 mm per kelvin, ± 0.15 K</text>
<text x="477" y="138" font-size="10" fill="#3d4d47">drive-timing lock, gap fixed on stops · host-tested</text>
<text x="776" y="152" font-size="8.3" letter-spacing=".4" text-anchor="end" fill="#166b60">SIMULATED NEED · NOT ON A BOARD</text>
<circle class="fl fl-act" cx="480" cy="149" r="3.6" fill="#166b60"/>
<circle class="fl fl-sense" cx="490" cy="149" r="3.6" fill="#2b5fa8"/>
</a>
<a href="acoustics.html" class="bk on-act on-sense" aria-label="Upper wafer">
<rect x="135" y="168" width="650" height="30" rx="7" fill="#fffefa" stroke="#173630" stroke-width="1.2"/>
<text x="145" y="187" font-size="11.5" fill="#173630"><tspan font-weight="600">Upper wafer</tspan> · undrilled Ø{{c:desktop_geometry.wafer_diameter_mm}} × {{c:desktop_geometry.wafer_thickness_mm}} mm borosilicate: source, reflector and microphone in one part</text>
<text x="752" y="186.5" font-size="8.3" letter-spacing=".4" text-anchor="end" fill="#166b60">DESIGN</text>
<circle class="fl fl-act" cx="774" cy="183" r="3.6" fill="#166b60"/>
<circle class="fl fl-sense" cx="764" cy="183" r="3.6" fill="#2b5fa8"/>
</a>
<a href="optics.html" class="bk on-sense on-power" aria-label="Optical ring (LightRead)">
<rect x="135" y="208" width="190" height="198" rx="7" fill="#fffefa" stroke="#173630" stroke-width="1.2"/>
<text x="145" y="226" font-size="12.5" font-weight="600" fill="#173630">Optical ring (LightRead)</text>
<text x="145" y="241" font-size="10" fill="#3d4d47">{{c:mosquito_smi.total_ommatidia}} self-mixing lasers, {{c:mosquito_smi.laser_wavelength_nm}} nm</text>
<text x="145" y="254" font-size="10" fill="#3d4d47">each laser is its own detector</text>
<text x="145" y="267" font-size="10" fill="#3d4d47">shadow image of the object</text>
<text x="145" y="280" font-size="10" fill="#3d4d47">optical phase of the sound field</text>
<text x="145" y="293" font-size="10" fill="#3d4d47">tracks air temperature and gap</text>
<text x="145" y="306" font-size="10" fill="#3d4d47">no cameras, no beam splitters</text>
<text x="145" y="319" font-size="10" fill="#3d4d47"></text>
<text x="145" y="332" font-size="10" fill="#3d4d47">amplifier bandwidth at the</text>
<text x="145" y="345" font-size="10" fill="#3d4d47">top tone: OPEN</text>
<text x="316" y="400" font-size="8.3" letter-spacing=".4" text-anchor="end" fill="#9a542e">SIMULATED · OPEN</text>
<circle class="fl fl-sense" cx="148" cy="397" r="3.6" fill="#2b5fa8"/>
<circle class="fl fl-power" cx="158" cy="397" r="3.6" fill="#a8323a"/>
</a>
<rect x="337" y="208" width="246" height="198" rx="9" fill="#d6e6da" stroke="#173630" stroke-width="1" stroke-dasharray="3 3"/>
<text x="460" y="226" font-size="11" font-weight="700" letter-spacing=".5" text-anchor="middle" fill="#173630">ONE SHARED WORK VOLUME</text>
<a href="manufacturing.html" class="bk on-act on-matter" aria-label="Arrange and hold">
<rect x="349" y="234" width="222" height="50" rx="7" fill="#fffefa" stroke="#173630" stroke-width="1.2"/>
<text x="359" y="252" font-size="12.5" font-weight="600" fill="#173630">Arrange and hold</text>
<text x="359" y="267" font-size="10" fill="#3d4d47">one 160 kHz tone lifts; the comb shapes</text>
<text x="562" y="278" font-size="8.3" letter-spacing=".4" text-anchor="end" fill="#166b60">SIMULATED</text>
<circle class="fl fl-act" cx="362" cy="275" r="3.6" fill="#166b60"/>
<circle class="fl fl-matter" cx="372" cy="275" r="3.6" fill="#9a542e"/>
</a>
<a href="manufacturing.html#consolidation" class="bk on-act on-matter" aria-label="Join and consolidate">
<rect x="349" y="290" width="222" height="50" rx="7" fill="#fffefa" stroke="#173630" stroke-width="1.2"/>
<text x="359" y="308" font-size="12.5" font-weight="600" fill="#173630">Join and consolidate</text>
<text x="359" y="323" font-size="10" fill="#3d4d47">addressed heat step; no recipe yet</text>
<text x="562" y="334" font-size="8.3" letter-spacing=".4" text-anchor="end" fill="#9a542e">OPEN</text>
<circle class="fl fl-act" cx="362" cy="331" r="3.6" fill="#166b60"/>
<circle class="fl fl-matter" cx="372" cy="331" r="3.6" fill="#9a542e"/>
</a>
<a href="matter-loop.html" class="bk on-sense on-matter" aria-label="Scan, verify and remove">
<rect x="349" y="346" width="222" height="50" rx="7" fill="#fffefa" stroke="#173630" stroke-width="1.2"/>
<text x="359" y="364" font-size="12.5" font-weight="600" fill="#173630">Scan, verify and remove</text>
<text x="359" y="379" font-size="10" fill="#3d4d47">echo check (LISTEN), absorb (REMOVE)</text>
<text x="562" y="390" font-size="8.3" letter-spacing=".4" text-anchor="end" fill="#166b60">SIMULATED</text>
<circle class="fl fl-sense" cx="362" cy="387" r="3.6" fill="#2b5fa8"/>
<circle class="fl fl-matter" cx="372" cy="387" r="3.6" fill="#9a542e"/>
</a>
<a href="electromagnetics.html" class="bk on-act on-power" aria-label="Electric and magnetic">
<rect x="595" y="208" width="190" height="198" rx="7" fill="#fffefa" stroke="#173630" stroke-width="1.2"/>
<text x="605" y="226" font-size="12.5" font-weight="600" fill="#173630">Electric and magnetic</text>
<text x="605" y="241" font-size="10" fill="#3d4d47">none fitted by default</text>
<text x="605" y="254" font-size="10" fill="#3d4d47"></text>
<text x="605" y="267" font-size="10" fill="#3d4d47">option: 12-arm spiral on wafer</text>
<text x="605" y="280" font-size="10" fill="#3d4d47">option: Ø{{c:dissolve_and_toroidal.compact_toroid_collar_id_mm_range|range}} mm pulsed</text>
<text x="605" y="293" font-size="10" fill="#3d4d47">ring coil at one crucible</text>
<text x="605" y="306" font-size="10" fill="#3d4d47"></text>
<text x="605" y="319" font-size="10" fill="#3d4d47">large coils across the</text>
<text x="605" y="332" font-size="10" fill="#3d4d47">chamber: ruled out</text>
<text x="605" y="345" font-size="10" fill="#3d4d47">static bleed coating: OPEN</text>
<text x="776" y="400" font-size="8.3" letter-spacing=".4" text-anchor="end" fill="#9a542e">SIMULATED · OPEN</text>
<circle class="fl fl-act" cx="608" cy="397" r="3.6" fill="#166b60"/>
<circle class="fl fl-power" cx="618" cy="397" r="3.6" fill="#a8323a"/>
</a>
<a href="desktop-replicator.html#the-enclosure" class="bk on-act" aria-label="Glass wall">
<rect x="135" y="416" width="650" height="30" rx="7" fill="#fffefa" stroke="#173630" stroke-width="1.2"/>
<text x="145" y="435" font-size="11.5" fill="#173630"><tspan font-weight="600">Glass wall</tspan> · draught shield · raises sound pressure {{c:desktop_geometry.chamber_gain_closed_gap_median|range}} × (gap median) · not a laser enclosure</text>
<text x="762" y="434.5" font-size="8.3" letter-spacing=".4" text-anchor="end" fill="#166b60">SIMULATED</text>
<circle class="fl fl-act" cx="774" cy="431" r="3.6" fill="#166b60"/>
</a>
<rect x="120" y="470" width="680" height="122" rx="12" fill="#f5eade" stroke="#173630" stroke-width="1.5"/>
<text x="135" y="491" font-size="12.5" font-weight="700" letter-spacing=".6" fill="#173630">MID-PLANE REFLECTOR AND TRANSFER GATE</text>
<text x="135" y="506" font-size="10" fill="#3d4d47">one plane, two duties: reflect sound up, pass material up · layout trade in simulation</text>
<a href="acoustics.html" class="bk on-act on-sense" aria-label="Lower wafer">
<rect x="135" y="518" width="155" height="64" rx="7" fill="#fffefa" stroke="#173630" stroke-width="1.2"/>
<text x="145" y="536" font-size="12.5" font-weight="600" fill="#173630">Lower wafer</text>
<text x="145" y="551" font-size="10" fill="#3d4d47">same part as the upper</text>
<text x="145" y="564" font-size="10" fill="#3d4d47">source and reflector</text>
<text x="281" y="576" font-size="8.3" letter-spacing=".4" text-anchor="end" fill="#166b60">DESIGN</text>
<circle class="fl fl-act" cx="148" cy="573" r="3.6" fill="#166b60"/>
<circle class="fl fl-sense" cx="158" cy="573" r="3.6" fill="#2b5fa8"/>
</a>
<a href="acoustics.html#known-limits" class="bk on-act" aria-label="Hard end annulus">
<rect x="300" y="518" width="155" height="64" rx="7" fill="#fffefa" stroke="#173630" stroke-width="1.2"/>
<text x="310" y="536" font-size="12.5" font-weight="600" fill="#173630">Hard end annulus</text>
<text x="310" y="551" font-size="10" fill="#3d4d47">end reflection ≥ 0.85</text>
<text x="310" y="564" font-size="10" fill="#3d4d47">measured first, no bead</text>
<text x="446" y="576" font-size="8.3" letter-spacing=".4" text-anchor="end" fill="#166b60">SIMULATED</text>
<circle class="fl fl-act" cx="313" cy="573" r="3.6" fill="#166b60"/>
</a>
<a href="matter-loop.html" class="bk on-matter" aria-label="Transfer gate">
<rect x="465" y="518" width="155" height="64" rx="7" fill="#fffefa" stroke="#173630" stroke-width="1.2"/>
<text x="475" y="536" font-size="12.5" font-weight="600" fill="#173630">Transfer gate</text>
<text x="475" y="551" font-size="10" fill="#3d4d47">gate slot in the cassette</text>
<text x="475" y="564" font-size="10" fill="#3d4d47">mechanism not designed</text>
<text x="611" y="576" font-size="8.3" letter-spacing=".4" text-anchor="end" fill="#9a542e">DESIGN · OPEN</text>
<circle class="fl fl-matter" cx="478" cy="573" r="3.6" fill="#9a542e"/>
</a>
<a href="desktop-replicator.html#heat" class="bk on-power" aria-label="Thermal barrier">
<rect x="630" y="518" width="155" height="64" rx="7" fill="#fffefa" stroke="#173630" stroke-width="1.2"/>
<text x="640" y="536" font-size="12.5" font-weight="600" fill="#173630">Thermal barrier</text>
<text x="640" y="551" font-size="10" fill="#3d4d47">floor never warmer</text>
<text x="640" y="564" font-size="10" fill="#3d4d47">than the ceiling</text>
<text x="776" y="576" font-size="8.3" letter-spacing=".4" text-anchor="end" fill="#166b60">DERIVED</text>
<circle class="fl fl-power" cx="643" cy="573" r="3.6" fill="#a8323a"/>
</a>
<rect x="120" y="604" width="680" height="312" rx="12" fill="#e8ecf3" stroke="#173630" stroke-width="1.5"/>
<text x="135" y="625" font-size="12.5" font-weight="700" letter-spacing=".6" fill="#173630">LOWER PLINTH: STORAGE, RELEASE, POWER, COMPUTE</text>
<text x="135" y="640" font-size="10" fill="#3d4d47">coaxial under the build cylinder (ruled 24 Nov 2026) · drawn in the CAD as Rev S, the default build</text>
<a href="compute-control.html#drive-stage" class="bk on-act on-sense on-power" aria-label="Lower acoustic lamina">
<rect x="135" y="652" width="208" height="76" rx="7" fill="#fffefa" stroke="#173630" stroke-width="1.2"/>
<text x="145" y="670" font-size="12.5" font-weight="600" fill="#173630">Lower acoustic lamina</text>
<text x="145" y="685" font-size="10" fill="#3d4d47">6 drive channels + 1 reference</text>
<text x="145" y="698" font-size="10" fill="#3d4d47">3 enable groups: 1 listens, 2 drive</text>
<text x="334" y="722" font-size="8.3" letter-spacing=".4" text-anchor="end" fill="#166b60">DESIGN</text>
<circle class="fl fl-act" cx="148" cy="719" r="3.6" fill="#166b60"/>
<circle class="fl fl-sense" cx="158" cy="719" r="3.6" fill="#2b5fa8"/>
<circle class="fl fl-power" cx="168" cy="719" r="3.6" fill="#a8323a"/>
</a>
<a href="compute-control.html#clock-and-timing" class="bk on-act on-sense on-power" aria-label="Clock and bus backplane">
<rect x="356" y="652" width="208" height="76" rx="7" fill="#fffefa" stroke="#173630" stroke-width="1.2"/>
<text x="366" y="670" font-size="12.5" font-weight="600" fill="#173630">Clock and bus backplane</text>
<text x="366" y="685" font-size="10" fill="#3d4d47">{{c:clock_and_bus.xin_hz|mhz}} MHz + frame sync, skew ≤ {{c:clock_and_bus.sync_skew_max_ns}} ns</text>
<text x="366" y="698" font-size="10" fill="#3d4d47">board bus 75 Mbit/s with CRC-32</text>
<text x="555" y="722" font-size="8.3" letter-spacing=".4" text-anchor="end" fill="#166b60">DERIVED</text>
<circle class="fl fl-act" cx="369" cy="719" r="3.6" fill="#166b60"/>
<circle class="fl fl-sense" cx="379" cy="719" r="3.6" fill="#2b5fa8"/>
<circle class="fl fl-power" cx="389" cy="719" r="3.6" fill="#a8323a"/>
</a>
<a href="compute-control.html#in-the-desktop-replicator" class="bk on-sense" aria-label="Chamber and plinth sensors">
<rect x="577" y="652" width="208" height="76" rx="7" fill="#fffefa" stroke="#173630" stroke-width="1.2"/>
<text x="587" y="670" font-size="12.5" font-weight="600" fill="#173630">Chamber and plinth sensors</text>
<text x="587" y="685" font-size="10" fill="#3d4d47">I²C: 2 air thermometers, humidity</text>
<text x="587" y="698" font-size="10" fill="#3d4d47">head-down switch · LED ring, camera</text>
<text x="776" y="722" font-size="8.3" letter-spacing=".4" text-anchor="end" fill="#9a542e">DESIGN · PARTS OPEN</text>
<circle class="fl fl-sense" cx="590" cy="719" r="3.6" fill="#2b5fa8"/>
</a>
<a href="cadence-memory.html" class="bk on-act on-sense on-power" aria-label="Compute card: Prime network">
<rect x="135" y="740" width="208" height="76" rx="7" fill="#fffefa" stroke="#173630" stroke-width="1.2"/>
<text x="145" y="758" font-size="12.5" font-weight="600" fill="#173630">Compute card: Prime network</text>
<text x="145" y="773" font-size="10" fill="#3d4d47">sparse, under {{c:cadence_brain.cadence_sparse_max_kb}} kB of memory</text>
<text x="145" y="786" font-size="10" fill="#3d4d47">settle 15.4 kB + calibration 43.3 kB</text>
<text x="334" y="810" font-size="8.3" letter-spacing=".4" text-anchor="end" fill="#166b60">SIMULATED</text>
<circle class="fl fl-act" cx="148" cy="807" r="3.6" fill="#166b60"/>
<circle class="fl fl-sense" cx="158" cy="807" r="3.6" fill="#2b5fa8"/>
<circle class="fl fl-power" cx="168" cy="807" r="3.6" fill="#a8323a"/>
</a>
<a href="digital-twin.html" class="bk on-sense" aria-label="Calibration and metrology">
<rect x="356" y="740" width="208" height="76" rx="7" fill="#fffefa" stroke="#173630" stroke-width="1.2"/>
<text x="366" y="758" font-size="12.5" font-weight="600" fill="#173630">Calibration and metrology</text>
<text x="366" y="773" font-size="10" fill="#3d4d47">in-chamber spheres, reciprocity</text>
<text x="366" y="786" font-size="10" fill="#3d4d47">new LMQ8 image per calibration</text>
<text x="555" y="810" font-size="8.3" letter-spacing=".4" text-anchor="end" fill="#166b60">SIMULATED</text>
<circle class="fl fl-sense" cx="369" cy="807" r="3.6" fill="#2b5fa8"/>
</a>
<a href="compute-control.html#drive-stage" class="bk on-act on-power" aria-label="Safety interlocks">
<rect x="577" y="740" width="208" height="76" rx="7" fill="#fffefa" stroke="#173630" stroke-width="1.2"/>
<text x="587" y="758" font-size="12.5" font-weight="600" fill="#173630">Safety interlocks</text>
<text x="587" y="773" font-size="10" fill="#3d4d47">head up: bridges off, lasers off</text>
<text x="587" y="786" font-size="10" fill="#3d4d47">humidity gate in firmware: OPEN</text>
<text x="776" y="810" font-size="8.3" letter-spacing=".4" text-anchor="end" fill="#9a542e">DESIGN · OPEN</text>
<circle class="fl fl-act" cx="590" cy="807" r="3.6" fill="#166b60"/>
<circle class="fl fl-power" cx="600" cy="807" r="3.6" fill="#a8323a"/>
</a>
<a href="matter-loop.html" class="bk on-matter on-sense" aria-label="Storage bucket">
<rect x="135" y="828" width="208" height="76" rx="7" fill="#fffefa" stroke="#173630" stroke-width="1.2"/>
<text x="145" y="846" font-size="12.5" font-weight="600" fill="#173630">Storage bucket</text>
<text x="145" y="861" font-size="10" fill="#3d4d47">fixed glass tube under the cassette</text>
<text x="145" y="874" font-size="10" fill="#3d4d47">same stock tube as the build tube</text>
<text x="334" y="898" font-size="8.3" letter-spacing=".4" text-anchor="end" fill="#9a542e">DESIGN · SIM OPEN</text>
<circle class="fl fl-matter" cx="148" cy="895" r="3.6" fill="#9a542e"/>
<circle class="fl fl-sense" cx="158" cy="895" r="3.6" fill="#2b5fa8"/>
</a>
<a href="matter-loop.html" class="bk on-matter on-act" aria-label="Release and reclaim">
<rect x="356" y="828" width="208" height="76" rx="7" fill="#fffefa" stroke="#173630" stroke-width="1.2"/>
<text x="366" y="846" font-size="12.5" font-weight="600" fill="#173630">Release and reclaim</text>
<text x="366" y="861" font-size="10" fill="#3d4d47">crucibles: powder, liquid, seed</text>
<text x="366" y="874" font-size="10" fill="#3d4d47">removing joined material: OPEN</text>
<text x="555" y="898" font-size="8.3" letter-spacing=".4" text-anchor="end" fill="#9a542e">OPEN</text>
<circle class="fl fl-matter" cx="369" cy="895" r="3.6" fill="#9a542e"/>
<circle class="fl fl-act" cx="379" cy="895" r="3.6" fill="#166b60"/>
</a>
<a href="desktop-replicator.html#heat" class="bk on-power" aria-label="Power and heat reject">
<rect x="577" y="828" width="208" height="76" rx="7" fill="#fffefa" stroke="#173630" stroke-width="1.2"/>
<text x="587" y="846" font-size="12.5" font-weight="600" fill="#173630">Power and heat reject</text>
<text x="587" y="861" font-size="10" fill="#3d4d47">USB-C in → {{c:haptic_pzt.bridge_rail_v}} V, 5 V, 3.3 V</text>
<text x="587" y="874" font-size="10" fill="#3d4d47">17.0 W · air path outside chamber</text>
<text x="776" y="898" font-size="8.3" letter-spacing=".4" text-anchor="end" fill="#166b60">DERIVED</text>
<circle class="fl fl-power" cx="590" cy="895" r="3.6" fill="#a8323a"/>
</a>
<g class="fl fl-sense fl-act" stroke="#2b5fa8" stroke-width="2.6" fill="none"><path d="M452 920 V943" marker-end="url(#ms-sense)"/><path d="M468 946 V923" marker-end="url(#ms-sense)"/></g>
<text class="fl fl-sense fl-act" x="442" y="937" font-size="10" text-anchor="end" fill="#2b5fa8" font-weight="600">USB-C tether · down: frames, goal packet (1,556 B), calibration (≤ 43.3 kB)</text>
<text class="fl fl-sense fl-act" x="478" y="937" font-size="10" fill="#2b5fa8" font-weight="600">up: recorded echoes and optical readings</text>
<rect x="120" y="950" width="680" height="112" rx="12" fill="#fffefa" stroke="#173630" stroke-width="1.5" stroke-dasharray="6 4"/>
<text x="135" y="971" font-size="12.5" font-weight="700" letter-spacing=".6" fill="#173630">WORKSTATION (OFF THE MACHINE)</text>
<text x="135" y="986" font-size="10" fill="#3d4d47">plans, trains and keeps the record · the machine is meant to keep running when unplugged</text>
<a href="digital-twin.html" class="bk on-act on-sense" aria-label="Digital twin and planner">
<rect x="135" y="996" width="208" height="56" rx="7" fill="#fffefa" stroke="#173630" stroke-width="1.2"/>
<text x="145" y="1014" font-size="12.5" font-weight="600" fill="#173630">Digital twin and planner</text>
<text x="145" y="1029" font-size="10" fill="#3d4d47">CAD · field models · equation → frames</text>
<text x="334" y="1046" font-size="8.3" letter-spacing=".4" text-anchor="end" fill="#166b60">SIMULATED</text>
<circle class="fl fl-act" cx="148" cy="1043" r="3.6" fill="#166b60"/>
<circle class="fl fl-sense" cx="158" cy="1043" r="3.6" fill="#2b5fa8"/>
</a>
<a href="cadence-memory.html" class="bk on-sense" aria-label="Prime training">
<rect x="356" y="996" width="208" height="56" rx="7" fill="#fffefa" stroke="#173630" stroke-width="1.2"/>
<text x="366" y="1014" font-size="12.5" font-weight="600" fill="#173630">Prime training</text>
<text x="366" y="1029" font-size="10" fill="#3d4d47">world model · verifier-gated updates</text>
<text x="555" y="1046" font-size="8.3" letter-spacing=".4" text-anchor="end" fill="#166b60">SIMULATED</text>
<circle class="fl fl-sense" cx="369" cy="1043" r="3.6" fill="#2b5fa8"/>
</a>
<a href="evidence.html" class="bk " aria-label="Evidence ledger">
<rect x="577" y="996" width="208" height="56" rx="7" fill="#fffefa" stroke="#173630" stroke-width="1.2"/>
<text x="587" y="1014" font-size="12.5" font-weight="600" fill="#173630">Evidence ledger</text>
<text x="587" y="1029" font-size="10" fill="#3d4d47">labels, gates and published basis</text>
<text x="776" y="1046" font-size="8.3" letter-spacing=".4" text-anchor="end" fill="#166b60">DOCUMENTED</text>
</a>
<text x="120" y="1088" font-size="10.5" font-weight="700" fill="#173630">FLOWS</text>
<g class="fl fl-matter"><path d="M176 1084 H200" stroke="#9a542e" stroke-width="3"/><text x="206" y="1088" font-size="10.5" fill="#9a542e" font-weight="600">Matter and return</text></g>
<g class="fl fl-act"><path d="M334 1084 H358" stroke="#166b60" stroke-width="3"/><text x="364" y="1088" font-size="10.5" fill="#166b60" font-weight="600">Actuation</text></g>
<g class="fl fl-sense"><path d="M492 1084 H516" stroke="#2b5fa8" stroke-width="3"/><text x="522" y="1088" font-size="10.5" fill="#2b5fa8" font-weight="600">Sensing and telemetry</text></g>
<g class="fl fl-power"><path d="M650 1084 H674" stroke="#a8323a" stroke-width="3"/><text x="680" y="1088" font-size="10.5" fill="#a8323a" font-weight="600">Power and heat</text></g>
<text x="120" y="1108" font-size="10.5" font-weight="700" fill="#173630">LABELS</text>
<text x="176" y="1108" font-size="10.5" fill="#3d4d47">DESIGN decision · DOCUMENTED external source · DERIVED calculation · SIMULATED project model</text>
<text x="176" y="1124" font-size="10.5" fill="#3d4d47"><tspan fill="#9a542e" font-weight="600">OPEN</tspan> not settled · no block in this diagram is MEASURED</text>
</svg>
<!-- MASTER_STACK:END -->
<p>Master subsystem block diagram. Choose a flow to isolate it. Every block opens its subsystem guide. The stack is drawn as ruled on 24 November 2026; the parts named are those of the current Desktop Replicator model, which the CAD now draws with the storage bucket under the chamber (Rev S, the default build).</p>
</div>

The diagram shows where things are and what crosses between them, not a sequence. The prototype fits the acoustic column and optical sensing only. The electric and magnetic block is empty by default.

## Three zones

| Zone | What it holds | What fixes its size | Evidence |
|---|---|---|---|
| Upper build cylinder | The mid-plane wafer and the ceiling wafer, {{c:desktop_geometry.gap_mm}} mm apart, six flat panels inside the glass, the optical ring, the work volume | The stock glass tube ({{c:desktop_geometry.glass_cylinder_id_od_mm|x}} mm inside and outside diameter) and the plate spacing | Design decision; acoustics Simulated |
| Mid-plane | A drop-in cassette: M1 is an undrilled wafer in a hard flat ring that reflects sound back up, with one 12 mm transfer port. M2 is a mesh that only passes matter and does not levitate | The end reflection the lift needs, and a material route that cuts neither wafer nor glass | Simulated (S-UNI1); M1 is the default |
| Lower stack | A waterproof storage bucket (the same glass tube, 10 litres, floor wafer plugged in with two O-rings) over the plinth with power, compute and the touchscreen wedge | The store volume and the electronics, not the acoustics | Design decision of 24 November 2026; in the CAD as Rev S |

On the mid-plane, sound wants a hard, flat, unbroken end and material wants a way through. The simulation settled it for now: the sealed cassette M1 reaches 1.9 to 2.4 times a foam bead's weight, and a mesh or retracted plane only 0.17 to 0.74 times (*Simulated*, S-UNI1). All three driven plates use one sandwich cartridge: wafer, hard ring, discs, absorber and a small board ([comparison table](#long-term-architecture-and-the-desktop-replicator)).

## Four flows and their budgets

The diagram's four colours are the four things that cross subsystem boundaries. Figures are for the Desktop Replicator.

| Flow | What it carries | Voltage or level | Bandwidth | Power | Latency | Evidence |
|---|---|---|---|---|---|---|
| Matter and return | Feedstock from the storage bucket to the build zone; unwanted material back | Grains or slurry in a fluid of matching density (design target). Dry runs: at most {{c:electrostatics_and_matter_loop.max_bead_charge_pc}} pC per bead, air at {{c:electrostatics_and_matter_loop.chamber_ambient_rh_pct_range|range}} % relative humidity | One 12 mm port through the mid-plane cassette. No pump, no liquid line, no weigh cells in revision S | n/a | Not yet budgeted | Design decision; route Open |
| Actuation (sound) | Twelve drive signals from the two boards to the piezo discs | {{c:haptic_pzt.bridge_rail_v}} V bridge supply; up to {{c:haptic_pzt.max_drive_v_peak_single_tone}} V peak on one tone, {{c:haptic_pzt.max_drive_vrms_5tone_per_tone}} V rms per tone when five share the supply | Tones at {{c:desktop_geometry.comb_tones_hz|khz}} kHz; timing step {{c:clock_and_bus.pio_tick_ns}} ns | 0.78 W per channel at the worst pattern; 10.9 W for 14 channels | Pattern repeats every {{c:clock_and_bus.transmit_ring_us}} µs; one frame is 10 ms; network settle target {{c:cadence_brain.rp2350_settle_target_ms_range|range}} ms (Design target), 4.4 to 6.1 ms from instruction counts (Derived) | Derived; lift Simulated |
| Actuation (light, EM) | Laser light for sensing; no electric or magnetic drive is fitted | {{c:mosquito_smi.total_ommatidia}} lasers at {{c:mosquito_smi.laser_wavelength_nm}} nm, at most 5 mW each, on the 3.3 V supply | n/a | 2.0 W for the lasers | n/a | Derived; laser class Open |
| Sensing and telemetry | Echo on the drive wires, optical readings, air temperature, humidity, store weight | 16-bit converter ({{c:haptic_pzt.adc_fallback_mpn}}) behind a one-twentieth tap; echo floor 6.3 mV at the disc | Receive band {{c:haptic_pzt.ultrasonic_bw_hz|khz}} kHz; board bus 75 Mbit/s inside a design range of {{c:clock_and_bus.spinal_bus_mbps_range|range}} Mbit/s | 0.33 W per board for the converters | One {{c:clock_and_bus.capture_burst_us}} µs capture per 10 ms frame; picking the tones out of 8 channels takes 4 ms; a calibrated read 2.3 ms | Derived from instruction counts; converter choice Simulated |
| Power and heat | Supply in, heat out | USB-C inlet converted to {{c:haptic_pzt.bridge_rail_v}} V, 5 V and 3.3 V | n/a | 17.0 W with the first compute card, 22.5 W with the second | n/a | Derived from candidate-part datasheets |
| Timing (shared) | One clock and one frame-start signal to every board | {{c:clock_and_bus.xin_hz|mhz}} MHz | n/a | n/a | At most {{c:clock_and_bus.sync_skew_max_ns}} ns between boards | Derived |

Two budgets shape the layout most.

- **Heat.** Warm air under cool air turns over and drags on levitated material, so the chamber floor must not be warmer than its ceiling. The lumped model has the bottom wafer 0.61 K and the build floor 0.18 K above the room from the base's heat, against a goal of under 0.05 K. The goal is not met (*Derived*, Open). The ceiling-minus-floor figure rests on an assumed heat path. No cooling air crosses the work volume. See [Heat](desktop-replicator.html#heat).
- **Lift.** In the dry calibration case, one 160 kHz tone on the full supply lifts about 1.2 times a foam bead's weight, and five tones sharing the supply lift about 7 % of it (*Simulated*). In a fluid of matching density the weight to carry is 10 to 100 times smaller (*Derived*; S-VOL1 will check). Lifting and field shaping take turns in the dry case, and the machine must hold a gap [resonance](glossary.html) ([S05](subsystems.html#s05-gap-actuator-and-resonance-lock)). See [Acoustics](acoustics.html#drive-strength-and-lift).

**Build speed is set by the slowest step** (*Derived*). A build must feed, shape, lock and check, and the slowest of these sets the pace ([Manufacturing](manufacturing.html)).

## Long-term architecture and the Desktop Replicator

The table below lists every part and its replacement. The [upgrade page](upgrades.html#the-rev-s-master-platform-pulled-apart) groups the same parts into eight modules (M01 to M08) on the Rev S frame. Its [zero-cables ladder](upgrades.html#the-zero-cables-ladder-m02) shows the wiring path from copper, to fibre bundles, to no cable (a design plan; the link budget is Open).

This is the handbook's one comparison of the prototype, the options still being traded, and the final machine. The final machine is a research direction, Open throughout ([The long-term machine](ultimate-replicator.html)). The last column is the test that must pass on the machine before the prototype part is replaced.

| Subsystem | Prototype 1 (Desktop, coaxial) | Engineering options and trade space | Final machine | Gate that triggers the swap |
|---|---|---|---|---|
| [Chamber and stack topology](subsystems.html#s01-chamber-and-stack-topology) | Two stock glass tubes of the same size stand on one axis. The lower one is a fixed storage bucket. The upper one closes the {{c:desktop_geometry.gap_mm}} mm build gap and lifts with the head. A drop-in cassette sits between them. *Design decision; in the CAD as Rev S* | Open front with no lift; rotating glass door; the small `boro12` plate pair ({{c:desktop_geometry.boro12_reducer_wafer_mm}} mm wafers, {{c:desktop_geometry.boro12_gap_mm}} mm gap) in the same frame | Same two zones at Ø0.9 m: a barrel head with 62 ports on a Ø1.24 × 0.55 m plinth. The limit: a ball shell with 12 evenly spread ports, each carrying all three fields. *Derived concept geometry* | A measured test of whether 12 ports are enough. If not, the barrel is the reference. *Open* |
| [Storage and release plinth](subsystems.html#s02-storage-and-release-plinth) | A fixed 10-litre storage bucket under the chamber with a waterproof bore plug as its floor. No bottles, pump, load cells or crucibles in the revision S CAD. How matter crosses the mid-plane is not designed. *Derived CAD; route Open* | A rear store behind the tower (the retired Rev F2 layout, kept as a CAD flag) against the fixed bucket. Feeding: powder suspended in the bucket's fluid and passed through the port, or a raised glass seat with screw feeders | Release bin, a store sorted by species, a loop bus carrying binding energy from release to write. *Derived; store beyond ordinary condensed stock Open* | Part mass plus store mass constant through a build. The weigh cells were removed from the default CAD, so the measuring method is Open. *No threshold fixed* |
| [Mid-plane interface](subsystems.html#s03-mid-plane-interface) | Cassette M1: an undrilled 200 mm wafer on a soft ring, a hard flat aluminium ring out to the glass, one 12 mm port (0.25 % of the end area). M2, a mesh, is a test and catch option. *Simulated (S-UNI1) and Derived CAD* | One tall cylinder with a perforated or retractable separator lifts only 0.17 to 0.74 times a bead's weight, so it lost. Open: the port gate mechanism, and port size against lift. *Simulated* | No plate in the way: the object is written in free levitation from boundary ports. *Derived concept* | End reflection of at least 0.85, from a one-source sweep across the gap resonance in an empty chamber. *Simulated requirement; measurement Open* |
| [Acoustic array](subsystems.html#s04-acoustic-array) | {{c:desktop_geometry.ports_per_plate}} PZT-8 discs (Ø{{c:desktop_geometry.pzt_diameter_mm}} × {{c:desktop_geometry.pzt_thickness_mm}} mm) behind each of two undrilled Ø{{c:desktop_geometry.wafer_diameter_mm}} mm wafers, on {{c:haptic_pzt.bridge_rail_v}} V. Foam-bead voltage margin 1.19 at the median gap, 0.87 at the worst. *Simulated* | 36 sources: 18 smaller discs per plate on 24 V give a margin of 1.60 (1.27 at the worst gap). A field free of unwanted traps needs 113 V with 12 sources and 30.5 V with 36; {{c:haptic_pzt.max_drive_v_peak_single_tone}} V is available | A piezo film of about 100,000 elements switched by light, with no wire to each ([how](acoustics.html#long-term-direction)), plus side-facing sources and sensors. *Documented components; integration Open* | Unwanted-trap volume under 2.0 % at twice the 12-source focal pressure, with under 3.0 W of bridge loss at 160 kHz. Skipped if 12 sources pass the lift and clean-trap test on the bench. *Open* |
| [Gap actuator and resonance lock](subsystems.html#s05-gap-actuator-and-resonance-lock) | Hold gap over sound speed constant: 0.41 mm per kelvin, to ± 0.07 mm. No actuator moves: the head rests on two stops and the drive's 150 MHz timing ring follows temperature (±136 steps, 0.063 K per two steps). *Simulated need; lock and flood interlock host-tested, not run on a board* | Set point from an optical reading or a one-source resonance sweep; recalibrate after every head lift and every few tenths of a kelvin | One clock phase-locks every port and the boundary reads the field back. *Derived concept* | Measured resonance width and lift in an empty chamber agree with the simulated law. *Open* |
| [Optical tomography](subsystems.html#s06-optical-tomography) | {{c:mosquito_smi.total_ommatidia}} self-mixing laser diodes at {{c:mosquito_smi.laser_wavelength_nm}} nm give a shadow image and read the sound field; they track air temperature to 0.0005 K and gap to 0.28 µm. *Simulated* | One-stage or two-stage amplifier (one stage rolls off near 100 kHz, below the top tone); replicated diffractive strips on the windows | Surfaces addressed by light, structured pulses, tomography, fine optical traps; X-ray absorption edges for shielded parts. *Documented components; integration Open* | Diffractive strips at least double what the optical reading can tell apart in the calibrated chamber. *Open* |
| [Electromagnetics and consolidation](subsystems.html#s07-electromagnetics-and-consolidation) | No electric or magnetic drive. Locking is planned as patterned light, and the CAD has no light source for it yet. Joining by heat is modelled only. *Design decision; recipe Open* | A twelve-arm conductor spiral on the wafer; a pulsed ring coil of {{c:dissolve_and_toroidal.compact_toroid_collar_id_mm_range|range}} mm at one crucible. Large coils across the chamber are ruled out. *Simulated* | Ports combining sound, light and electromagnetic fields; binding energy returned to the loop as a coherent wave. *Open: needs physics not yet demonstrated* | S-VOL1 shows a 3D shape filled and held in a fluid-loaded cylinder, and a locked sample holds ten times the trapping force in shear. *Open* |
| [Control and firmware](subsystems.html#s08-control-and-firmware) | Six microcontrollers on {{c:clock_and_bus.pcb_count}} field boards, a plug-in compute card, one {{c:clock_and_bus.xin_hz|mhz}} MHz clock, {{c:haptic_pzt.adc_fallback_mpn}} receive converters. Firmware passes workstation tests; never run on a board. *Simulated* | The 1-bit receive converter failed ({{c:haptic_pzt.sfdr_simulated_dbc}} dB against {{c:haptic_pzt.sfdr_gate_min_db}} dB) and is replaced. Compute card 1 (microcontroller) against card 2 (gate array, 5 W ceiling) | Wave-based computing in optical or excitable soft-matter substrates, on little electrical power. *Documented components; integration Open* | A swapped card matches the reference network on the same jobs (match score at least 0.90, where 1 is identical) and settles within 5 µs. *Open* |
| [Prime world model](subsystems.html#s09-prime-world-model) | Prime, the project's model built on the Cadence library: a sparse network under {{c:cadence_brain.cadence_sparse_max_kb}} kB on the card, reading the chamber through a calibration image replaced after every calibration. *Simulated* | Chamber response fixed in flash against a live calibration image (42 to 50 % against 99.9 to 100 % of sites read correctly after a 0.3 K change). Retrieve-then-refine drawing against multi-task fine-tuning. Rule-only self-edits against verifier-gated gradient updates | The network's settling done by a physical wave medium; object descriptions held in a photorefractive crystal. *Documented components; integration Open* | Same test as the compute card swap. *Open* |
| [Metrology and calibration](subsystems.html#s10-metrology-and-calibration) | With removable Ø1 to 2 mm spheres in the assembled chamber: a frequency sweep, a plate-to-plate phase reference, air temperature to {{c:desktop_geometry.air_temp_tolerance_k}} K. Repeated after every head lift (the servo raises it). *Simulated procedure* | Calibrate with a bead echo, or with no bead from the optical ring and the symmetry of the source-to-source response ([78 pairs in place of 144](compute-control.html)) | Full-aperture acoustic and optical scattering measurement with reference objects; the whole machine on a balance. *Derived concept* | Phase within {{c:desktop_geometry.calibration_phase_tol_deg}}° and gain within {{c:desktop_geometry.calibration_gain_tol_pct}} %; sphere placement repeatable to 0.3 mm over ten runs. *Open* |
| [Thermal and quench safety](subsystems.html#s11-thermal-and-safety) | 17.0 W with the first compute card; cooling air stays outside the chamber; ceiling warmer than floor; a hardware switch cuts bridge and laser power when the head is up; glass bending stress under {{c:desktop_geometry.plate_bending_stress_limit_mpa}} MPa. *Derived; laser class Open* | Thermal pads on the lower board only, an insulated baffle, an optional guard heater at about 0.8 K per watt | A 39-litre water ring holding 8.2 MJ, above the 5.3 MJ released if energy recapture fails during a write. *Derived* | A dump at least as large as the stored loop energy exists before any experiment stores it. *Derived rule* |

Two things in this table are easy to misread.

1. **The prototype electronics are scaffolding**: what can be bought now, not a small version of the final design. Each sits behind an interface, so it can be replaced.
2. **A gate is a measurement** on an assembled, calibrated chamber, not a simulation. So every gate is Open.

## Interfaces that survive upgrades

A module can be replaced because what crosses each interface is fixed. Every module declares its identity and revision, its position in the shared frame, its ports with their limits, and whether its response data is a made-up reference, simulated or measured.

| Contract | What it fixes | What can change behind it |
|---|---|---|
| `holo-eq/0.2`, `holo-eq/0.3-mm` | A file: an object described about its own centre, the field it needs, how it scatters and, in the later version, its materials | The chamber, the number of sources, the air temperature |
| `.fcode` | File and wire: time-ordered frames of drive values, duration, verb and channels to record | Emulator or hardware; the compute card |
| `HLEQ v1` | Wire: the goal packet to the on-board network, 1,556 bytes for six strokes, with a checksum | The object, without rewriting the network |
| `LMQ8 v1` | Wire: the chamber's calibration as the network sees it, up to 43,296 bytes, replaced after every calibration | Temperature, gap, the plates themselves |
| `body-response/0.2` | A file: how each drive input moves each patch of the radiating faces at each tone, and how the face is heard back | The plates and sources: the present wafers, 36 sources, a future surface addressed by light |
| Drive port and enable groups | Two bridge outputs per disc, three enable groups per board, enable low is high impedance | The driver part; the supply voltage up to the driver's limit |
| Clock, bus and environment | One {{c:clock_and_bus.xin_hz|mhz}} MHz clock with a frame-start signal; the board bus; I²C for air temperature and humidity | Boards, controllers, sensors |

Exact fields, limits and open points, the compute card socket and the mechanical datums are in the [interface control matrix](subsystems.html#interface-control-matrix). The file formats are explained in [Compute, sensing and control](compute-control.html#one-contract-files-verbs-and-the-machine-interface).

<a id="end-state-compute-and-light-architecture"></a>

## End-state compute, light engine, holographic store and volumetric projector

When the machine graduates from prototype microcontrollers (`Card 1`) through the FPGA + RF Heart (`Card 2A/2B`) to the optical cores (`Card 3` and `Card 4`), **three cavities stay physically separate** — the build chamber, the wave compute core (`M03`), and the holographic crystal vault (`M04`) — while **one permanent digital spinal verifier (`Card 2A` / verifier blade)** enforces safety, exact discrete checks and the `measured | inferred` firewall at every rung (*Design decision*; Rungs 2–3 *Open*).

<div class="diagram">
<svg viewBox="0 0 920 650" role="group" aria-labelledby="ec-title ec-desc" xmlns="http://www.w3.org/2000/svg">
<title id="ec-title">End-state Replicator compute, coherent light engine, holographic store and build-chamber architecture</title>
<desc id="ec-desc">Top row shows the shared master clock and coherent light engine feeding the plinth cavities below. Inside the plinth, the M04 holographic crystal store and passive phase-conjugate mirror couple to the M03 split wave compute core containing a toroidal Heart, a contractive or geodesic Mind, and a permanent digital spinal reflex and Piece-D verifier. Below the plinth, the M02 zero-cable spine relays digital frames and optical telemetry to the separate build chamber containing the M01 acoustic array, M05 volumetric projector, M08 boundary sensing ring and M06 neutral matter store.</desc>
<defs>
<marker id="ec-arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#186b60"/></marker>
<marker id="ec-arrow-amber" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#8f6d10"/></marker>
<marker id="ec-arrow-purple" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#7a4f9a"/></marker>
<marker id="ec-arrow-red" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8 Z" fill="#a8323a"/></marker>
</defs>

<!-- Row 1: Clock and Light Engine -->
<a href="compute-control.html#clock-and-timing" aria-label="Master clock and frame sync">
<rect x="24" y="14" width="424" height="58" rx="8" fill="#e2ede5" stroke="#186b60" stroke-width="1.5"/>
</a>
<a href="optics.html" aria-label="Master coherent light engine">
<rect x="472" y="14" width="424" height="58" rx="8" fill="#fdf6e3" stroke="#8f6d10" stroke-width="1.5"/>
</a>

<!-- Row 2: Plinth container -->
<rect x="24" y="96" width="872" height="252" rx="10" fill="#f7faf8" stroke="#186b60" stroke-width="1.5"/>
<a href="crystals.html" aria-label="M04 Holographic store and passive phase-conjugate mirror">
<rect x="38" y="124" width="234" height="208" rx="8" fill="#f4eff9" stroke="#7a4f9a" stroke-width="1.5"/>
</a>
<rect x="296" y="124" width="586" height="208" rx="8" fill="#f2f5ef" stroke="#186b60" stroke-width="1.5"/>
<a href="cadence-memory.html#rf-heart-pcb-card-2b" aria-label="Heart toroidal context">
<rect x="310" y="138" width="272" height="100" rx="8" fill="#fff7ed" stroke="#b45309" stroke-width="1.5"/>
</a>
<a href="cadence-memory.html#toroidal-or-spherical-optical-chamber" aria-label="Mind contractive and geodesic inference">
<rect x="598" y="138" width="270" height="100" rx="8" fill="#eef4fb" stroke="#2b5fa8" stroke-width="1.5"/>
</a>
<a href="compute-control.html#compute-card" aria-label="Permanent spinal reflex and Piece-D verifier">
<rect x="310" y="258" width="558" height="62" rx="8" fill="#fdeeee" stroke="#a8323a" stroke-width="1.5"/>
</a>

<!-- Row 3: M02 Zero-cable spine -->
<a href="upgrades.html#m02" aria-label="M02 Zero-cable spine and power transfer">
<rect x="56" y="378" width="808" height="54" rx="8" fill="#e2ede5" stroke="#186b60" stroke-width="1.5"/>
</a>

<!-- Row 4: Build chamber container -->
<rect x="24" y="462" width="872" height="174" rx="10" fill="#f7faf8" stroke="#186b60" stroke-width="1.5"/>
<g fill="#f2f5ef" stroke="#186b60" stroke-width="1.5">
<a href="acoustics.html" aria-label="M01 Acoustic array"><rect x="38" y="492" width="200" height="130" rx="8"/></a>
<a href="optics.html" aria-label="M05 Volumetric projector"><rect x="252" y="492" width="200" height="130" rx="8"/></a>
<a href="compute-control.html#receive-reading-each-disc-while-it-drives" aria-label="M08 Boundary sensing"><rect x="466" y="492" width="200" height="130" rx="8"/></a>
<a href="matter-loop.html" aria-label="M06 Neutral matter store"><rect x="680" y="492" width="200" height="130" rx="8"/></a>
</g>

<!-- Connectors -->
<g fill="none" stroke-width="1.8">
<path d="M236 72 V96" stroke="#186b60" marker-end="url(#ec-arrow)"/>
<path d="M684 72 V96" stroke="#8f6d10" marker-end="url(#ec-arrow-amber)"/>
<path d="M272 184 H310" stroke="#7a4f9a" marker-end="url(#ec-arrow-purple)"/>
<path d="M310 198 H272" stroke="#7a4f9a" marker-end="url(#ec-arrow-purple)"/>
<path d="M582 188 H598" stroke="#186b60"/>
<path d="M446 238 V258" stroke="#a8323a" marker-end="url(#ec-arrow-red)"/>
<path d="M733 238 V258" stroke="#a8323a" marker-end="url(#ec-arrow-red)"/>
<path d="M490 320 V378" stroke="#186b60" marker-end="url(#ec-arrow)"/>
<path d="M690 378 V320" stroke="#186b60" marker-end="url(#ec-arrow)"/>
<path d="M138 432 V492" stroke="#186b60" marker-end="url(#ec-arrow)"/>
<path d="M352 432 V492" stroke="#8f6d10" marker-end="url(#ec-arrow-amber)"/>
<path d="M566 492 V432" stroke="#186b60" marker-end="url(#ec-arrow)"/>
<path d="M452 556 H466" stroke="#186b60"/>
<path d="M238 556 H252" stroke="#8f6d10"/>
<path d="M666 556 H680" stroke="#186b60"/>
</g>

<!-- Text labels -->
<g pointer-events="none" fill="#173630" font-family="system-ui,sans-serif" text-anchor="middle">
<text x="236" y="36" font-size="13.5" font-weight="700">MASTER CLOCK &amp; FRAME SYNC</text>
<text x="236" y="55" font-size="11.5">{{c:clock_and_bus.xin_hz|mhz}} MHz / {{c:clock_and_bus.sys_clk_hz|mhz}} MHz · skew ≤ {{c:clock_and_bus.sync_skew_max_ns}} ns · optical comb</text>
<text x="684" y="36" font-size="13.5" font-weight="700" fill="#705208">MASTER COHERENT LIGHT ENGINE</text>
<text x="684" y="55" font-size="11.5" fill="#705208">Stabilised 532 / 650 / 1310 nm seed lasers · feeds M04 &amp; M03</text>

<text x="460" y="115" font-size="12" font-weight="700" letter-spacing="0.4">PLINTH CAVITIES · HOLOGRAPHIC VAULT (M04) &amp; SPLIT WAVE COMPUTE CORE (M03)</text>

<text x="155" y="148" font-size="13.5" font-weight="700" fill="#5b347a">M04 · Holographic Store</text>
<text x="155" y="166" font-size="12" font-weight="600" fill="#5b347a">&amp; Passive PCM</text>
<text x="155" y="190" font-size="11.5">HDR141 (K-1) → T9: 8 cm³ vault</text>
<text x="155" y="210" font-size="11.5">Fe:LiNbO₃ / Sb₂S₃ crystal</text>
<text x="155" y="230" font-size="11.5">Stores .holo &amp; chord pages</text>
<text x="155" y="252" font-size="11.5">Phase-conjugate mirror (E → E*)</text>
<text x="155" y="272" font-size="11.5">cancels slow optical drift</text>
<text x="155" y="314" font-size="11" font-weight="600" fill="#7a4f9a">Recall tagged: inferred</text>

<text x="446" y="159" font-size="13" font-weight="700" fill="#92400e">HEART · Toroidal Context (χ = 0)</text>
<text x="446" y="178" font-size="11.3">R1.5: 6-layer 5.8 GHz RF SIW PCB</text>
<text x="446" y="195" font-size="11.3">R2: 12-laser planar φ-annulus</text>
<text x="446" y="212" font-size="11.3">R3: High-Q toroidal optical ring</text>
<text x="446" y="229" font-size="10.8" fill="#92400e">Grounded by afferent sensors (INS-51)</text>

<text x="733" y="159" font-size="13" font-weight="700" fill="#1e4985">MIND · Contractive / Geodesic</text>
<text x="733" y="178" font-size="11.3">R1.5: FPGA BRAM Cadence (q &lt; 1)</text>
<text x="733" y="195" font-size="11.3">R2: Sb₂S₃ crossbar + 1.2 ns SiN</text>
<text x="733" y="212" font-size="11.3">R3 (T9): CVD-diamond geodesic</text>
<text x="733" y="229" font-size="10.8" fill="#1e4985">M SAW × N waveguides = M·N (Open)</text>

<text x="589" y="278" font-size="12.5" font-weight="700" fill="#8b2028">PERMANENT SPINAL REFLEX &amp; PIECE-D VERIFIER (FPGA / ASIC — NEVER DELETED)</text>
<text x="589" y="296" font-size="11.2" fill="#6b1d23">Tempo-1 &lt; 1 ms interlocks · &lt; {{c:desktop_geometry.plate_bending_stress_limit_mpa}} MPa glass CBF · exact F₂/parity check · measured | inferred firewall</text>
<text x="589" y="312" font-size="10.8" fill="#6b1d23">Routes grounded interoception to Heart and fresh LMQ8 calibration to Mind</text>

<text x="415" y="366" font-size="10.5" fill="#186b60">Verified .fcode + SLM pages ↓</text>
<text x="772" y="366" font-size="10.5" fill="#186b60">↑ measured telemetry</text>

<text x="460" y="400" font-size="13" font-weight="700">M02 · ZERO-CABLE SPINE &amp; POWER TRANSFER</text>
<text x="460" y="420" font-size="11.2">R1: Copper → R2: 12-fibre 80 µm digital ribbon (avoids 43.8 rad/(m·K) phase drift) → R3: 12 axial 1310 nm beams + inductive power</text>

<text x="460" y="482" font-size="12" font-weight="700" letter-spacing="0.4">BUILD CHAMBER — SEPARATE CAVITY (SOUND PUSHES · LIGHT SENSES &amp; LOCKS)</text>

<text x="138" y="514" font-size="13" font-weight="700">M01 · Acoustic Array</text>
<text x="138" y="535" font-size="11.3">Sound writes matter (force)</text>
<text x="138" y="554" font-size="11.3">{{c:desktop_geometry.ports_per_plate}}+{{c:desktop_geometry.ports_per_plate}} Ø{{c:desktop_geometry.pzt_diameter_mm}}×{{c:desktop_geometry.pzt_thickness_mm}} mm PZT-8</text>
<text x="138" y="573" font-size="11.3">Undrilled Ø{{c:desktop_geometry.wafer_diameter_mm}} mm wafers</text>
<text x="138" y="596" font-size="11" fill="#186b60">T9: 62 tri-field pods</text>

<text x="352" y="514" font-size="13" font-weight="700" fill="#705208">M05 · Volumetric Projector</text>
<text x="352" y="535" font-size="11.3">Light locks (AND-gating)</text>
<text x="352" y="554" font-size="11.3">Head-mounted cure source</text>
<text x="352" y="573" font-size="11.3">6 flat SLM + TiO₂ panels</text>
<text x="352" y="596" font-size="11" fill="#8f6d10">Single-shot 3D cure (Open)</text>

<text x="566" y="514" font-size="13" font-weight="700">M08 · Boundary Sensing</text>
<text x="566" y="535" font-size="11.3">Reads without disturbing</text>
<text x="566" y="554" font-size="11.3">{{c:haptic_pzt.adc_fallback_mpn}} HAPTIC echoes</text>
<text x="566" y="573" font-size="11.3">{{c:mosquito_smi.total_ommatidia}} SMI {{c:mosquito_smi.laser_wavelength_nm}} nm + temp</text>
<text x="566" y="596" font-size="11" font-weight="600" fill="#186b60">Output tagged: measured</text>

<text x="780" y="514" font-size="13" font-weight="700">M06 · Neutral Store</text>
<text x="780" y="535" font-size="11.3">Neutral matter only</text>
<text x="780" y="554" font-size="11.3">Coaxial bucket / carousel</text>
<text x="780" y="573" font-size="11.3">Charge ≤ {{c:electrostatics_and_matter_loop.max_bead_charge_pc}} pC bleed</text>
<text x="780" y="596" font-size="11" fill="#186b60">ADD · REMOVE · LISTEN</text>
</g>
</svg>
</div>

**What happens when you turn the machine on (closed-loop sequence):**

1. **Interlocks and clock lock (under `1 ms`).** The hardware safety switch confirms the head is seated on its {{c:desktop_geometry.gap_mm}} mm hard stops, the cassette is dry (flood gate reflection at least `0.50`), and the shared {{c:clock_and_bus.xin_hz|mhz}} MHz / {{c:clock_and_bus.sys_clk_hz|mhz}} MHz time base is locked.
2. **Coherent light engine and phase-conjugate reference.** In optical rungs (`T5`+), the stabilised seed lasers warm to lock, the `M04` `K-1` crystal establishes its passive phase-conjugate reference (`E → E*`) to cancel slow drift, and the Heart ramps smoothly from damped bias to its grounded operating point.
3. **Empty-chamber calibration (`LISTEN` → `LMQ8`).** `M01` pings at `−60 dB`, `M08` reads the 78 reciprocal source pairs, optical beams and air temperature, and the permanent verifier refreshes `LMQ8` while grounding the Heart's bias to the real chamber (`INS-51`).
4. **Object recall (`M04` → `HLEQ`).** The target object's chamber-independent `.holo` equation is recalled (from flash in Rung 1/1.5 or optically from `M04` in Rung 2/3) and formatted as an `inferred` goal bias.
5. **Coupled Heart–Mind settle.** The toroidal Heart contributes persistent phase context and early-cliff awareness while the contractive Mind settles (`< 5 µs` FPGA, `< 150 ns` RF Heart, or nanoseconds photonically) to a candidate acoustic chord and volumetric hologram.
6. **Permanent verifier gate (`Piece D`).** The FPGA/ASIC verifier enforces the {{c:desktop_geometry.plate_bending_stress_limit_mpa}} MPa glass stress bound, {{c:haptic_pzt.bridge_rail_v}} V rail ceiling, empty-volume collision check and exact discrete invariants before anything reaches the drivers.
7. **Multi-field write and echo-match stop.** Verified `.fcode` frames and digital SLM pages cross `M02` to `M01` (acoustic positioning) and `M05` (head-mounted curing light locked in multi-field AND-gating). `M08` listens continuously and stops the write when the `measured` echo matches the `.holo` read form.

See [Compute, sensing and control](compute-control.html#compute-card) for the full card ladder and honesty scorecard, [Cadence, memory and wave compute](cadence-memory.html#toroidal-or-spherical-optical-chamber) for the RF Heart PCB, Toroid-vs-Geodesic analysis and four optical regimes, and [The long-term machine](ultimate-replicator.html) for the `T9` dual-organ barrel plinth.

## What has been deleted

Removed parts are logged, each with the finding that removed it, in [Subsystems and interfaces](subsystems.html#deleted-parts-and-retired-baselines). Earlier machine baselines are in [Desktop Replicator](desktop-replicator.html#what-this-design-replaced).

## One work volume, coordinated fields

Each field is given the job its physics suits (*Design decision*).

| Field | Best at | Finest detail | In the Desktop Replicator |
|---|---|---|---|
| Sound ([Acoustics](acoustics.html)) | Pushing: by far the most force per watt | About half a wavelength: 1.1 mm at 160 kHz in air (*Derived*) | Fitted: holds and moves feedstock at millimetre scale |
| Light ([Optics](optics.html)) | Measuring. Long term also fine detail: curing exposure and trapping below a micrometre | Micrometres | Fitted for sensing only |
| Electric and magnetic fields ([Electromagnetics](electromagnetics.html)) | Force, torque or local heat on material that conducts or is magnetic, and only close to the coil | Centimetres for microwaves; no fine detail from coils | Not fitted; an optional spiral on the wafer only |

- **Placing is finer than making.** Where a feature can be placed follows the drive timing. How small it can be made follows the wavelength.
- **Electricity in wires has a narrow job** (*Design decision*): power and amplification at the edge of the chamber, one band per wire. A thin metal pattern looks solid to microwaves and is nearly invisible to sound, so two fields can share a surface.
- **One frame, one time base.** The fields share a coordinate frame and a clock. Sound and light meet inside the volume only through weak effects, so light can check sound without disturbing it.
- **The edge sets the field, within limits** (*Derived; in-chamber test Open*). A few sources cannot make any field or see everything inside. The reach depends on the number of independent sources, their spread, their tones, the loss and the power. Some different objects give the same reading. Useful control must be shown on the real object ([why a few sources give many patterns](acoustics.html#why-a-few-sources-give-many-patterns)).

## What more wall buys

Two facing plates are the smallest machine that can both hold material in a standing wave and take sound energy back out ([why two plates](acoustics.html#why-two-plates)). More controlled wall buys more control.

| Controlled boundary | What it can do | Evidence |
|---|---|---|
| One plate | Holds and shapes from one side; absorbs only part | Documented ([Marzo et al., 2015](https://doi.org/10.1038/ncomms9661)) |
| Two facing plates | Holds; can absorb along the line between the plates; weak sideways | Holding Simulated. Two-sided absorption Documented for light ([Wan et al., 2011](https://doi.org/10.1126/science.1200735)); here Open |
| Six faces of a box | Control along all three directions | Derived concept |
| Twelve ports spread evenly on a ball | Nearly the same control in every direction | Open: the first gate in the comparison table |
| A full shell of small elements | Every pattern inside can be reached | Long-term; Open |

## Two carriers, five wavelength decades and volume crossings

Sound carries force better and light carries information better. Both follow from their speeds: 3 × 10⁸ m/s for light, about 343 m/s for sound in air and about 5,000 m/s for sound in solids.

**Force per watt (Derived).** A fully absorbed wave of power P pushes with a force of P divided by its speed. One watt of light gives 3.3 nN. One watt of sound in air gives 2.9 mN, about 900,000 times more.

**Wavelength (Derived).** At one frequency, sound in air is about 900,000 times shorter than light (nearly six decades) and sound in a solid about 60,000 times (nearly five). So ordinary kilohertz electronics make millimetre features in air.

| Frequency | Light | Sound in air | Sound in a solid | What it means for the machine |
|---|---|---|---|---|
| 1 kHz | 300 km | 343 mm | 5 m | Room-scale acoustic modes |
| 100 kHz | 3 km | 3.4 mm | 50 mm | The prototype's band: millimetre features in air |
| 1 MHz | 300 m | 0.34 mm | 5 mm | Sub-millimetre features in a liquid or melt. Air absorbs ultrasound strongly above a few hundred kilohertz, so megahertz work belongs to liquids and solids ([why](acoustics.html#air-sets-the-top-frequency)) |
| 1 GHz | 300 mm | 0.34 µm | 5 µm | Sound in solids nears optical wavelengths; acousto-optic devices work here and above |

### What each wave can carry

Sound and light share one short list of knobs (*Documented*: textbook wave physics).

| Knob | Light | Sound | What it is used for |
|---|---|---|---|
| Strength | Field strength | Pressure | Energy and force |
| Timing ([phase](glossary.html)) | Yes | Yes | Where the pattern lands |
| Pitch (frequency) | Microwave to visible | {{c:desktop_geometry.comb_tones_hz|khz}} kHz in this machine | An address: each tone makes a different pattern |
| Wavefront shape | Any shape (a hologram) | Any shape (a sound hologram) | The master knob: it sets the whole pattern |
| Pulse shape in time | Yes | Yes | Arrival time gives distance |
| Direction of the wiggle (polarisation) | 2 kinds, both sideways | 1 kind in air or liquid (push-pull); 3 in a solid | An address that only light has in air |
| Waves that hug a surface or a plate | Few | Many. Plates carry them whether designed to or not | The prototype's plates work this way ([bending waves](acoustics.html#bending-waves-in-a-plate)) |
| Twist round the beam axis (a vortex) | Yes | Yes. A sound vortex can spin a held object (*Documented*: [Marzo et al., 2015](https://doi.org/10.1038/ncomms9661)) | Turning objects |
| Shape in space tied to shape in time | Yes ([toroidal pulses](optics.html#toroidal-optical-pulses)) | Not used | Long-term optical sensing |
| New tones made by the medium (nonlinearity) | Weak in ordinary materials | Strong: overtones and difference tones appear easily | A risk at holding level; a possible tool |
| Speed that depends on frequency (dispersion) | Weak in open space | Strong, and it can be designed into a structure | Why a few sources give many patterns |
| Needs a medium | No | Yes. There is no sound in a vacuum | Chooses the carrier for each job |

Force is never a knob. It comes from the knobs squared and averaged over time.

### Which waves can be aimed across the gap

A plate can beam a wave at the facing plate only if it is wide compared with the wavelength ([the rule](acoustics.html#why-two-plates)). Sound passes at every tone. With a free glass radius of 89.8 mm (half of {{c:desktop_geometry.clear_glass_diameter_mm}} mm) and a {{c:desktop_geometry.gap_mm}} mm gap, the limit is a 34 mm wavelength (*Derived*). Radio waves below about 9 GHz are longer, so they fill the chamber and the walls must contain them. The rule uses only ratios, so it holds at every size.

### When sound and light meet

When light scatters off sound, three things must balance, and each balance is a tool (*Documented*: textbook physics).

- **Energy.** The light's frequency shifts by exactly the sound's frequency. So measuring the light reads the sound.
- **Momentum.** The light's direction changes by an amount set by the sound's wavelength. So it works only at chosen angles.
- **Twist.** A twist in the sound can pass to the light (*Open* in this machine).

The couplings between sound, light and electricity follow. None is a project result.

| Mechanism | Direction | Plain description |
|---|---|---|
| [Acousto-optic effect](glossary.html) | Sound to light | Squeezing a material changes how much it bends light. A sound wave becomes a moving grating that deflects a beam |
| Electrostriction | Light to sound | The reverse: a strong light field squeezes the material |
| Brillouin scattering | Both | Light bounces off a sound wave and shifts by the sound's frequency: about 11 GHz for 1,550 nm light in silica glass (*Derived*) |
| Photoacoustic effect | Light to sound | Absorbed light heats a spot, which swells and launches sound. Wasteful, but it works on anything that absorbs |
| Piezoelectricity | Electric field to and from sound | Voltage strains a crystal, and strain makes voltage. This is the machine's real transducer |

### Cross-carrier verbs inside the work volume

Inside the gas or melt, sound and light address, trim and cross-check each other. They never move bulk power from one carrier to the other.

| Interaction | Mechanism | Use in the machine | Evidence |
|---|---|---|---|
| Light reads sound | Pressure changes the refractive index of air, which shifts the phase of a beam passing through: {{c:mosquito_smi.lightread_coef_rad_per_pa_m}} radians per pascal per metre at {{c:mosquito_smi.laser_wavelength_nm}} nm | Optical measurement of the real sound field, independent of the acoustic sensors ([worked number](optics.html#coherent-self-mixing-optical-readout)) | Derived; in-chamber performance Open |
| Sound trims light | A sound field acts as a weak, fast lens | A fine trim in air; real beam shaping needs a liquid or melt, which tolerates far higher pressure | Documented in acousto-optic modulators; melt shaping Open |
| Light writes sound | Patterned light absorbed on a surface heats it and launches sound | A reprogrammable sound source on any lit surface, with no moving parts | Documented effect; in-chamber use Open |
| Sound hands a signal to light | In a tiny solid resonator, one vibration is linked to both a microwave and a light wave | Passing a signal between carriers inside a part | Documented components; integration Open |

### Unused knobs

The Desktop Replicator uses strength, timing and pitch on 12 sources and five tones, plus the frequency-dependent bending of its plates. These knobs exist and are not used (all *Open*).

| Unused knob | What it could buy |
|---|---|
| Sound vortex, difference tones, shear and designed plate waves | See [Acoustics](acoustics.html#handles-not-yet-used) |
| Optical twist number | A whole-number address for each light channel |
| Twist passed from sound to light | A tag written by the sound field into the optical reading |
| Squeezed light | Lower noise, once photon counting limits the readout. Today it does not |

**Rule.** Write here why a knob stays unused. Do not start using one quietly.
