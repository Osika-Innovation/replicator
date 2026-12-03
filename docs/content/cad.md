# The machine in 3D: modular CAD timeline (`T0` → `T9`)

<div class="lead">Inspect the Replicator as a single living CAD assembly evolving subsystem by subsystem — from the Rev S prototype built with normal CNC machining, 3D printing and off-the-shelf glass (<code>T0</code>), through self-made acoustic inserts, multi-core fibre bundles, volumetric hologram projectors, <code>K-1</code> holographic crystal storage and a <code>Sb₂S₃</code> photonic tensor core, all the way to the cable-free asymptotic desktop (<code>T8</code>) and the scaled Ø920 mm Ultimate Barrel (<code>T9</code>).</div>

Every solid shown here is generated from code: the Rung 1 prototype (`T0`) comes from the native Swift digital twin (`fieldc desktop export`, 410 watertight solids, 11/11 geometry gates, `Derived`), while the Rung 1.5, Rung 2, Rung 3 and Ultimate Barrel modules (`T1`–`T9`) are parametric OpenCascade B-rep solids checked inside the exact Rev S fixed-datum bays and `HDR140`–`HDR160` keep-outs (`Derived` geometry; `Design decision` for Rung 2; `Claim` / `Open` for Rung 3). Every figure carries its evidence badge — no stage is `Measured`.

<div class="diagram cad" id="cad-viewer" data-model="../assets/cad/desktop" data-modules="../assets/cad/modules.json" data-timeline="../assets/cad/timeline.json">
<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.160.1/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.160.1/examples/jsm/"}}</script>
<div class="cad-bar"><label>Explode <input id="cad-explode" type="range" min="0" max="100" value="0"></label><label>Cut open <input id="cad-cut" type="range" min="0" max="100" value="100"></label><label class="cad-check"><input id="cad-glass" type="checkbox" checked> Glass</label><span class="cad-views"><button type="button" class="cad-btn" data-view="iso">Iso</button><button type="button" class="cad-btn" data-view="front">Front</button><button type="button" class="cad-btn" data-view="side">Side</button><button type="button" class="cad-btn" data-view="rear">Rear</button><button type="button" class="cad-btn" data-view="top">Top</button><button type="button" class="cad-btn" id="cad-reset">Reset</button></span></div>
<div class="cad-body"><div class="cad-stage"><img class="cad-fallback" src="../assets/cad/desktop_revS_iso.png" alt="Studio CAD render of the Desktop Replicator Rev S prototype: white PA12 printed skins, twin DURAN borosilicate cylinders, three acoustic stacks and 45-degree touchscreen wedge." width="1400" height="1050"><div class="cad-tip" hidden></div></div><aside class="cad-side"><div class="cad-panel" aria-live="polite"></div><div class="cad-assemblies"><span class="eyebrow">Rung 1 assemblies</span><ul class="cad-legend"></ul></div></aside></div>
<p class="cad-note">Scrub or press <strong>Play upgrade timeline</strong> to watch modules swap in place from <code>T0</code> to <code>T9</code>. Switch coloring between <strong>Materials</strong>, <strong>Modules (M01–M08)</strong> and <strong>Manufacturing</strong> (CNC, 3D printing, metal 3D printing, self-made, photonic). Use <strong>Lift head</strong> to raise the 265 mm moving stage, <strong>Explode</strong> to separate bays along their 3D manifest vectors, and <strong>Cut open</strong> for a 45° architectural corner cutaway. Click any <code>M01</code>–<code>M08</code> pill to isolate a module and preview its individual rungs.</p>
</div>
<script type="module" src="../assets/cad-viewer.js"></script>

## Studio keyframes across the timeline

All six keyframes below are rendered directly from the exact OpenCascade B-rep STEP and twin OBJ exports (`cad/timeline/render_timeline_blender.py`, which also writes a 450-frame 30 fps keyframed animation scene ready for full video rendering).

<div class="cad-gallery">
<figure>
<img src="../assets/cad/timeline_T0_prototype.png" alt="T0 Rev S prototype: CNC aluminium skeleton, white PA12 3D-printed skins, twin DURAN borosilicate glass cylinders and 45-degree touchscreen console." width="1400" height="1050">
<figcaption><strong>T0 · Rev S Prototype (Rung 1, Derived).</strong> Zero-tooling normal manufacturing: CNC aluminium skeleton, laser-bent sheet spine, white PA12 3D-printed skins, SLA absorbers, COTS DURAN Ø250 × 5 mm glass tubes and three undrilled Borofloat wafer stacks.</figcaption>
</figure>
<figure>
<img src="../assets/cad/timeline_T3_fiber_spine.png" alt="T3 cutaway of the right corner piece showing the glowing teal 12-fibre 80 micrometre rolling ribbon rising into the head fan-out tray." width="1400" height="1050">
<figcaption><strong>T3 · Multi-Core & Photonic-Crystal Fibre Spine (M02 R2, Derived link budget / Design decision).</strong> Right-rear cutaway revealing the 12-fibre 80 µm rolling optical ribbon (R ≈ 29 mm inside HDR145), plinth MCF/PCF harnesses, head fan-out manifold, golden self-made U0 insert and 6-sector bucket carousel.</figcaption>
</figure>
<figure>
<img src="../assets/cad/timeline_T6_plinth_optical_core.png" alt="T6 plinth cutaway close-up showing the violet Sb2S3 photonic tensor co-processor in a DMLS copper cold plate linked by cyan optical fibres to the amber K-1 Fe:LiNbO3 holographic crystal." width="1400" height="1050">
<figcaption><strong>T5–T6 · Optical Compute Core & Holographic Storage (M03 R2 + M04 R2, Documented physics / Design decision).</strong> Plinth close-up: on the right, the violet Sb₂S₃ photonic tensor crossbar + 1.2 ns SiN loopback inside a DMLS copper micro-channel cold plate (HDR140); on the left, the amber-gold 1 cm³ K-1 Fe:LiNbO₃ holographic crystal in a DMLS Ti flexure cradle (HDR141) linked by static MCF/PCF fibre bundles.</figcaption>
</figure>
<figure>
<img src="../assets/cad/timeline_T8_asymptotic_desktop.png" alt="T8 Asymptotic Desktop: zero-cable architecture with hexagonal X-1 phoxonic crystal plates, active programmable metasurface panels, CPA reclaim rings and optical plinth core." width="1400" height="1050">
<figcaption><strong>T8 · Asymptotic Desktop (Rung 3, Claim / Derived geometry).</strong> Every copper cable, pogo pin and fibre ribbon is gone: hexagonal X-1 phoxonic crystal plates, six active programmable metasurface panels, coaxial CPA reclaim rings, 12 collimated 1310 nm axial beams up the spine duct, inductive hard-stop couplers, nested toroidal optical wave core and 8-crystal petabit rack.</figcaption>
</figure>
<figure>
<img src="../assets/cad/timeline_T9_ultimate_barrel.png" alt="T9 Ultimate Barrel closed view: Ø920 mm build cylinder with 24 radial tri-field belt pods, monolithic lifting crown collar and Ø1,240 mm plinth." width="1400" height="1050">
<figcaption><strong>T9 · Ultimate Barrel Scale-Up (Ø920 mm, Claim / Derived geometry).</strong> The identical M01–M08 two-zone topology scaled to a Ø0.4 m work volume: 62 tri-field pods (2 × 19 golden-spiral end pods + 2 × 12 belt pods, 21.8° sky coverage) and a brake-free lifting crown collar.</figcaption>
</figure>
<figure>
<img src="../assets/cad/timeline_T9_ultimate_barrel_cutaway.png" alt="T9 Ultimate Barrel cutaway showing the 19 upper tri-field pods, translucent blue 39-litre thermal quench water annulus, 10 kV copper loop bus torus, 8 cm3 crystal vault and release drawer." width="1400" height="1050">
<figcaption><strong>T9 · Ultimate Barrel Interior Cutaway (Derived bounds / Claim).</strong> Plinth interior revealing the translucent 39 L / 8.2 MJ thermal quench water annulus (1.3 kg TNT fault containment), 10 kV L2 energy-recapture loop bus torus, 8 cm³ Fe:LiNbO₃ keeper vault, nested toroidal optical core, 350 × 350 × 180 mm release drawer and 3 precision balance feet.</figcaption>
</figure>
</div>

## Prototype manufacturing routes (`T0`, normal manufacturing)

Switch the viewer's color mode to **Manufacturing** at stage `T0` to inspect how every part of the first machine is produced with **zero hard tooling** (no injection moulds, castings, extrusions or stamping dies; audited in `cad/desktop-replicator/MANUFACTURING.md`), and how metal 3D printing (DMLS) and self-made chamber parts enter along `T1`–`T7`.

| Manufacturing route | Where used at `T0` (prototype) | Where used in `T1`–`T7` upgrades |
|---|---|---|
| **CNC milled & turned metal** | Structural skeleton: Al 6082 bottom plate, four deck pillars, Al 6061 lower/upper decks, corner frame plates, nut arms, rim ring, bore-plug skirts, reflector annuli, phosphor-bronze contacts | 6-sector carousel hub & acoustic rim louver ring (`M06` R2) |
| **Laser-cut & bent sheet metal** | Moving centre spine (2.5 mm Al sheet bent and riveted with milled lips), cut silicone gaskets, wiper lips and melamine thermal baffle | Retained as the structural spine carrier |
| **Polymer 3D print (SLS / MJF PA12 or FDM)** | Cosmetic & shroud skins: base shell, left/right corner skins, head shell, head top cap and 45° touchscreen console wedge (`--metal-skins` builds aluminium) | Replaced by monolithic ceramic-metamaterial shells at `T8` (`Claim`) |
| **SLA resin 3D print** | Micro-perforated moth-scale acoustic backing absorbers and six matte-black rear panels with chirped Pinna steps | Superseded by self-made reliefs (`T1`) and optical hologram tiles (`T4`) |
| **Metal 3D print (DMLS / SLM)** | Optional prototype route for complex brackets | **`T1`** 316L `PX-1` 4-disc phononic isolators · **`T2`** Ti balance load-cell collars · **`T3`** optical ferrule trays · **`T5`** Ti `K-1` flexure cradle · **`T6`** Cu micro-channel photonic cold plate · **`T7`** AlSi10Mg topology head truss & Ti `< 50 mK` thermal deck |
| **COTS glass, motion & electronics** | Stock SCHOTT DURAN Ø250 × 5 mm tubes, undrilled Ø200 × 1 mm Borofloat 33 wafers, SFU1210 ball screws, MGN12H rails, HTD-3M belts, brushless servo, PZT-8 discs, 4-layer FR-4 PCBs, RP2350B / IXDD604 / AD7380 | `2 mm` liquid wafer (`T1`), `80 µm` 200-kpsi 12-fibre ribbon & MCF/PCF (`T3`), `Fe:LiNbO₃` crystal & micro-optics (`T5`) |
| **Self-made in chamber** | None at `T0` | **`T1`** `U0` acoustic phase-relief kinoform & calibrated `U1` Bragg Pinna · **`T2`** acoustic "tubes without walls" feed guides · **`T4`** `P-1` acoustically annealed opal filters & optical mounts |
| **Photonic / phoxonic foundry & monolithic waveguides** | None at `T0` | **`T4`** `TiO₂` metasurfaces & SLMs · **`T6`** `Sb₂S₃`/SiN PIC die · **`T8`/`T9`** `X-1` phoxonic apertures, active metasurface panels, laser-written glass waveguides, toroidal wave core & 8-crystal petabit rack |

## Complete subsystem evolution matrix (`T0` → `T9`)

Every row tracks the exact state of all eight modules (`M01`–`M08`) on the fixed Rev S datums from the first buildable state (`T0`) through each single-subsystem swap to the asymptotic desktop (`T8`) and scaled barrel (`T9`).

| Stage | Upgraded | `M01` Stacks | `M02` Routing | `M03` Compute | `M04` Memory | `M05` Panels | `M06` Bucket/Feed | `M07` Chassis | `M08` Metrology | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| **T0** | Baseline | 3× Ø200 wafer + 6 PZT-8 | Copper FFC + pogo pins | RP2350B + M.2 card | Digital flash / host `.holo` | 6 passive Pinna panels | DURAN bucket + 12 mm rim port | 17.08 kg brake-free CNC+PA12 | AD7380 + ring lock + flood gate | *Derived / Simulated* |
| **T1** | `M01`, `M05` | **+ U0 self-made insert, PX-1 isolators, 2 mm opt.** | Copper FFC + pogo | RP2350B + M.2 | Digital flash | **Calibrated 48-facet Pinna** | DURAN bucket + rim port | Rev S CNC+PA12 | AD7380 + ring lock | *Simulated / Decision* |
| **T2** | `M06`, `M08` | U0 + PX-1 | Copper FFC + pogo | RP2350B + M.2 | Digital flash | Calibrated Pinna | **6-sector carousel + acoustic tubes (R156)** | Rev S CNC+PA12 | **+ 4 balance load-cell feet** | *Decision / Documented* |
| **T3** | `M02`, `M08` | U0 + PX-1 | **12-fibre 80 µm loop + MCF/PCF spine** | RP2350B + M.2 | Digital flash | Calibrated Pinna | 6-sector carousel | Rev S CNC+PA12 | **+ Fibre interferometry & loop monitor** | *Derived / Decision* |
| **T4** | `M05` | U0 + PX-1 | 12-fibre + MCF/PCF | RP2350B + M.2 | Digital flash | **6 fibre-fed SLM + TiO₂ metasurfaces** | 6-sector carousel | Rev S CNC+PA12 | Fibre interferometry + feet | *Documented / Decision* |
| **T5** | `M04` | U0 + PX-1 | 12-fibre + MCF/PCF | RP2350B + M.2 | **K-1 1 cm³ Fe:LiNbO₃ crystal + PCM** | 6 hologram tiles | 6-sector carousel | Rev S CNC+PA12 | Fibre interferometry + feet | *Documented / Open* |
| **T6** | `M03` | U0 + PX-1 | 12-fibre + MCF/PCF | **+ Sb₂S₃ photonic tensor + 1.2 ns SiN** | K-1 Fe:LiNbO₃ crystal | 6 hologram tiles | 6-sector carousel | Rev S CNC+PA12 | Fibre interferometry + feet | *Documented / Decision* |
| **T7** | `M01`, `M07` | **18-port spiral / opto-addressed tiles** | 12-fibre + MCF/PCF | Hybrid Sb₂S₃ + M.2 | K-1 Fe:LiNbO₃ crystal | 6 hologram tiles | 6-sector carousel | **DMLS head truss + <50 mK Ti deck** | Fibre interferometry + feet | *Simulated / Decision* |
| **T8** | All (`R3`) | **X-1 ~10⁵-px phoxonic crystal plates** | **Zero cables: 12 axial beams + hard-stop coils** | **All-optical toroidal wave core** | **8-crystal petabit rack** | **6 active programmable metasurfaces** | **Closed-loop CPA reclaim core** | **Monolithic ceramic-metamaterial** | **Optical tomography + 1 mg feet** | *Claim / Derived geo.* |
| **T9** | `M07` Scale | **Ø900 phoxonic + 38 golden-spiral pods** | **10 kV L2 loop bus + 16 axial beams** | **Scaled toroidal wave core** | **8 cm³ keeper vault (12.5×)** | **24 belt pods + 6 metasurfaces** | **Release drawer + species store** | **Ø920 barrel + 39 L / 8.2 MJ dump** | **3× 1 mg balance feet (test S1)** | *Claim / Derived geo.* |

## How the models and verification tests are built

- **Rung 1 Prototype (`T0`):** Generated parametrically by the Swift digital twin (`fieldc desktop export`, `HA0Model.swift`, `HA0Modules.swift`) into `desktop_replicator.obj`, `module_manifest.json` (`replicator.module_manifest/1`, 410 built solids + 21 massless keep-outs) and OpenCascade B-rep STEP (`ha0_step.py`). Passes 11/11 geometry, thermal, lift and B-rep parity gates (`fieldc desktop check`).
- **Rung 1.5–3 Upgrades (`T1`–`T8`):** Generated as OpenCascade B-rep solids by `cad/timeline/build_upgrade_modules.py` (`replicator_upgrades_r2.step`, `replicator_upgrades_r3.step`, `upgrades.obj`, 91 B-rep parts) and verified by `pytest cad/timeline/test_timeline_cad.py` against exact Rev S bay bounds (`HDR140`, `HDR141`, `HDR145`, the 8 × 100 mm spine duct, glass bore clearance `r <= 117 mm < 120 mm` and Stack 1 / M1 axial clearances).
- **Ultimate Barrel (`T9`):** Generated as an OpenCascade B-rep assembly by `cad/ultimate-replicator/build_ultimate_barrel_cad.py` (`final_chamber_barrel.step`, 24 `M01`–`M08` assemblies, 62 tri-field pods) verified to match `final_chamber.py` (`BarrelParams`) and `UNIFIED_CYLINDER_LADDER.md`.
- **Video animation pipeline:** `cad/timeline/render_timeline_blender.py --save-blend` exports `cad/timeline/replicator_timeline_video.blend` (450 frames @ 30 fps) with animated part slide-in transforms along each module's 3D explode vector, ready for full animated rendering (`--animate`).

## What the CAD still leaves open

- **No bench measurement:** Every solid, link budget and mass figure is `Derived` or `Simulated` until a physical Rev S unit passes [Bench Gate 0](status.html) and [in-chamber calibration](upgrades.html).
- **Detailed Rung 1 mechanisms:** The 12 mm rim transfer gate shutter actuator, cassette kinematic vee grooves, landing-gasket groove and cable grommets are envelopes, not detailed mechanism drawings (`Open`).
- **Rung 2–3 integration gates:** Plinth thermal dissipation of the `M03` photonic co-processor and `M04` `K-1` read head, external `K-1` hologram recording optics, `10⁵`-cycle rolling-loop fatigue of the `80 µm` ribbon, free-space axial relay tilt alignment across the 265 mm lift stroke, and cure-light Class 1 enclosure remain `Open`.

<div class="seealso">Related: <a href="upgrades.html">Upgrade loop</a> · <a href="desktop-replicator.html">Desktop Replicator</a> · <a href="ultimate-replicator.html">The long-term machine</a> · <a href="crystals.html">Crystals</a> · <a href="subsystems.html">Subsystems and interfaces</a></div>
