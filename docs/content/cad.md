# The machine in 3D: modular CAD timeline (`T0` → `T9`)

<div class="lead">Inspect the Replicator as a single living CAD assembly evolving subsystem by subsystem — from the Rev S prototype built with normal CNC machining, 3D printing and off-the-shelf glass (<code>T0</code>), through an RF toroidal Heart PCB (<code>T2</code>), multi-core fibre spine (<code>T3</code>), volumetric hologram tiles (<code>T4</code>), <code>K-1</code> crystal storage (<code>T5</code>) and a 12-port Planar φ-Annular Toroidal Optical Chamber (<code>T6</code>), all the way to the open-alcove, lift-free asymptotic desktop (<code>T8</code>) and its scaled Ø920 mm architectural sibling (<code>T9</code>).</div>

Every solid shown here is generated from code: the Rung 1 prototype (`T0`) comes from the native Swift digital twin (`fieldc desktop export`, 410 watertight solids, 11/11 geometry gates, `Derived`), while the Rung 1.5, Rung 2, Rung 3 and Ultimate Scale-Up modules (`T1`–`T9`) are parametric OpenCascade B-rep solids checked inside the exact Rev S fixed-datum bays and `HDR140`–`HDR160` keep-outs (`Derived` geometry; `Design decision` for Rung 1.5–2; `Claim` / `Open` for Rung 3). Across the entire trajectory `T0` → `T8` → `T9`, the machine preserves one iconic, bilaterally symmetrical full-width flat-backed D-arch silhouette: through `T0`–`T7` the matte porcelain-white Rev S shell stays continuous while the internal bays evolve; at `T8` and `T9`, perfected feed control and active confinement retire the top glass enclosure cylinder and every moving lift part while keeping the strong full-width rear D-arch cradle fused seamlessly into a single monolithic porcelain-titanium arch over an open reach-in work alcove. Every figure carries its evidence badge — no stage is `Measured`.

<div class="diagram cad" id="cad-viewer" data-model="../assets/cad/desktop" data-modules="../assets/cad/modules.json" data-timeline="../assets/cad/timeline.json">
<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.160.1/build/three.module.js","three/addons/":"https://cdn.jsdelivr.net/npm/three@0.160.1/examples/jsm/"}}</script>
<div class="cad-bar"><label>Explode <input id="cad-explode" type="range" min="0" max="100" value="0"></label><label>Cut open <input id="cad-cut" type="range" min="0" max="100" value="100"></label><label class="cad-check"><input id="cad-glass" type="checkbox" checked> Glass</label><span class="cad-views"><button type="button" class="cad-btn" data-view="iso">Iso</button><button type="button" class="cad-btn" data-view="front">Front</button><button type="button" class="cad-btn" data-view="side">Side</button><button type="button" class="cad-btn" data-view="rear">Rear</button><button type="button" class="cad-btn" data-view="top">Top</button><button type="button" class="cad-btn" id="cad-reset">Reset</button></span></div>
<div class="cad-body"><div class="cad-stage"><img class="cad-fallback" src="../assets/cad/desktop_revS_iso.png" alt="Studio CAD render of the Desktop Replicator Rev S prototype: white PA12 printed skins, twin DURAN borosilicate cylinders, three acoustic stacks and 45-degree touchscreen wedge." width="1400" height="1050"><div class="cad-tip" hidden></div></div><aside class="cad-side"><div class="cad-panel" aria-live="polite"></div><div class="cad-assemblies"><span class="eyebrow">Rung 1 assemblies</span><ul class="cad-legend"></ul></div></aside></div>
<p class="cad-note">Scrub or press <strong>Play upgrade timeline</strong> to watch modules swap in place from <code>T0</code> to <code>T9</code>. Switch coloring between <strong>Materials</strong>, <strong>Modules (M01–M08)</strong> and <strong>Manufacturing</strong> (CNC, 3D printing, metal 3D printing, RF PCB, self-made, photonic). Use <strong>Lift head</strong> on <code>T0</code>–<code>T7</code> (automatically disabled on lift-free open-alcove stages <code>T8</code>–<code>T9</code>), <strong>Explode</strong> to separate bays along their 3D manifest vectors, and <strong>Cut open</strong> for a 45° architectural cutaway. Click any <code>M01</code>–<code>M08</code> pill to isolate a module and preview individual rungs (including <code>M03 R1.5</code> RF Heart).</p>
</div>
<script type="module" src="../assets/cad-viewer.js"></script>

## Studio keyframes across the timeline

All keyframes below are rendered directly from the exact OpenCascade B-rep STEP and twin OBJ exports (`cad/timeline/render_timeline_blender.py`, which also writes a 450-frame 30 fps keyframed animation scene ready for full video rendering).

<div class="cad-gallery">
<figure>
<img src="../assets/cad/timeline_T0_prototype.png" alt="T0 Rev S prototype: CNC aluminium skeleton, white PA12 3D-printed skins, twin DURAN borosilicate glass cylinders and 45-degree touchscreen console." width="1400" height="1050">
<figcaption><strong>T0 · Rev S Prototype (Rung 1, Derived).</strong> Zero-tooling normal manufacturing: CNC aluminium skeleton, laser-bent sheet spine, matte-white PA12 3D-printed skins, SLA absorbers, COTS DURAN Ø250 × 5 mm glass tubes and three undrilled Borofloat wafer stacks.</figcaption>
</figure>
<figure>
<img src="../assets/cad/timeline_T2_rf_heart.png" alt="T2 plinth close-up showing the 6-layer Rogers RO4003C 5.8 GHz 12-node RF SIW toroidal Heart PCB paired with the finned Card 2A FPGA Mind and Verifier inside HDR140." width="1400" height="1050">
<figcaption><strong>T2 · RF Toroidal Heart PCB &amp; FPGA Backbone (M03 R1.5, Derived / Design decision).</strong> Plinth bay <code>HDR140</code>: 6-layer Rogers RO4003C <code>5.8 GHz</code> 12-node SIW coupled-resonator toroidal Heart PCB (genus-1 torus, &gt; 60 dB via-fence EMI isolation, NanoVNA launch ports) bridged straight to the deterministic <code>Card 2A</code> FPGA Mind &amp; Tier-1 Spinal Verifier.</figcaption>
</figure>
<figure>
<img src="../assets/cad/timeline_T3_fiber_spine.png" alt="T3 cutaway of the right corner piece showing the glowing cyan 12-fibre 80 micrometre rolling ribbon rising into the head fan-out tray." width="1400" height="1050">
<figcaption><strong>T3 · Multi-Core &amp; Photonic-Crystal Fibre Spine (M02 R2, Derived link budget / Design decision).</strong> Right-rear cutaway inside the continuous Rev S silhouette revealing the 12-fibre 80 µm rolling optical ribbon (R = 28.5 mm inside HDR145), plinth MCF/PCF harnesses, head fan-out manifold and 6-sector bucket carousel.</figcaption>
</figure>
<figure>
<img src="../assets/cad/timeline_T6_plinth_optical_core.png" alt="T6 plinth close-up showing the glowing sapphire 12-port Planar phi-Annular Toroidal Optical Chamber with 24 Gaussian bulbs beside the violet Sb2S3/SiN photonic Mind crossbar and amber K-1 Fe:LiNbO3 crystal." width="1400" height="1050">
<figcaption><strong>T5–T6 · Split Toroidal Optical Core &amp; K-1 Storage (M03 R2 + M04 R2, Documented physics / Design decision).</strong> Plinth bay <code>HDR140</code> (right): the glowing crystal-sapphire <strong>12-port Planar φ-Annular Toroidal Optical Chamber</strong> (exact <em>R</em><sub>out</sub>/<em>R</em><sub>in</sub> = φ, 24 paired OD/ID Gaussian bulb taps + 12 radial laser diodes — Regime II Heart) optically coupled to the violet Sb₂S₃/SiN photonic crossbar Mind, WDM light engine and permanent FPGA verifier inside an open-frame DMLS Cu cold bench; in <code>HDR141</code> (left): the amber 1 cm³ <code>K-1</code> Fe:LiNbO₃ crystal &amp; Phase-Conjugate Mirror.</figcaption>
</figure>
<figure>
<img src="../assets/cad/timeline_T7_huygens_em.png" alt="T7 Rev S with 18-port golden-spiral boundary stacks, four-layer Holographic EM Plates behind top and bottom wafers, and the copper-ferrite-titanium mid-height Huygens wall band encircling the Ø250 mm DURAN cylinder." width="1400" height="1050">
<figcaption><strong>T7 · 36-Port Apertures, Holographic EM Plates &amp; Huygens Band (M01 R2 + M07 R2, Derived geometry / Open).</strong> Inside the unchanged Rev S exterior, 18-port golden-spiral cartridges pair directly with the four-layer Holographic EM Plates (<code>L1</code>–<code>L4</code>) behind the top and bottom wafers plus the burnished-copper/ferrite mid-height Huygens wall band encircling the <code>Ø250 mm</code> DURAN cylinder.</figcaption>
</figure>
<figure>
<img src="../assets/cad/timeline_EM_holographic_plate.png" alt="Exploded B-rep studio render of the Ø200 mm four-layer Holographic EM Plate (L0 Borofloat glass wafer, L1 gold 60-300 GHz mm-wave patch metasurface, L2 bifilar micro-toroid and pancake pixel array, L3 cutaway conformal-cooled Bitter helical copper stack with cyan cooling channels, L4 dark ferrite mirror back-plate) beside the 50 by 50 mm 3 by 3 pixel bench test tile." width="1400" height="1050">
<figcaption><strong>Holographic EM Plate (L0–L4) &amp; 50 × 50 mm Bench Tile (M01 EM Upgrade, Derived geometry / Open).</strong> Exploded cross-section of the <code>Ø200 mm</code> Huygens plate stack (left) alongside the standalone <code>50 × 50 mm</code> <code>3 × 3</code> bifilar toroid + pancake bench test tile on sintered ferrite (right, <a href="electromagnetics.html#the-holographic-em-plate-huygens-box-open">Electromagnetic control</a>).</figcaption>
</figure>
<figure>
<img src="../assets/cad/timeline_T8_asymptotic_desktop.png" alt="T8 Asymptotic Open-Alcove Desktop: full-width bilaterally symmetrical monolithic porcelain-white D-arch preserving the exact Rev S silhouette with twin brushed-titanium cheek flutes, zero lift mechanism, zero top glass cylinder, and a 6-bay deep obsidian-sapphire active metasurface rear alcove." width="1400" height="1050">
<figcaption><strong>T8 · Asymptotic Open-Alcove Desktop (Rung 3, Claim / Derived geometry).</strong> Seamless architectural refinement inside the exact Rev S full-width D-arch outline (294 × 307 × 644 mm): perfected feed and active confinement retire the top glass cylinder, bolted seams and entire servo/ball-screw lift mechanism while keeping the strong full-width porcelain rear cradle fused seamlessly into the chamfered upper D-crown — framed by twin vertical satin-titanium cheek flutes, a 6-bay obsidian-sapphire vertical optical metasurface alcove, open 240 mm reach-in gap over satin-quartz <code>X-1</code> phoxonic plates, nested Clifford/Hopf optical toroids and 8-crystal vault.</figcaption>
</figure>
<figure>
<img src="../assets/cad/timeline_T9_ultimate_barrel.png" alt="T9 Ultimate Biomimetic and Crystalline D-Arch Monolith: scaled full-width porcelain-white D-arch (1,060 by 1,115 by 1,806 mm) with 51.83-degree alpha-quartz crown bevel, carved Wolff-law flank flutes with luminous optical vascular veins, flush curved panoramic obsidian visor, Inverse-Cochlea Fibonacci X-1 work plate with P-1 opal collars, 24 dragonfly SMI ommatidia lenses, and a lower optical-quartz cylinder housing a 12-flute hyperbolic quartz vortex, helical titanium vanes and six hexagonal return crystal prisms." width="1400" height="1050">
<figcaption><strong>T9 · Ultimate Biomimetic &amp; Crystalline D-Arch Monolith (Ø920 mm, Claim / Derived geometry).</strong> The exact iconic Rev S → T8 full-width D-arch architecture scaled to floor-standing stature (1,060 × 1,115 × 1,806 mm, zero lift, zero upper glass wall) and refined with natural crystal and whole-body biomimetic geometry: two-step <code>51.83°</code> (<code>arccos(1/φ)</code>) α-quartz crown/plinth bevels, carved Wolff's-law load-following flank flutes inlaid with optical vascular nerves, flush curved panoramic obsidian visor, Inverse-Cochlea <code>8:13</code> Fibonacci <code>X-1</code> plates with <code>P-1</code> iridescent opal collars, 62 hexagonal/circular tri-field apertures, 24 dragonfly <code>SMI</code> ommatidia lenses, and a 12-flute hyperbolic α-quartz vortex + 6 hexagonal crystal canisters inside the lower reclaim vessel.</figcaption>
</figure>
<figure>
<img src="../assets/cad/timeline_T9_ultimate_barrel_cutaway.png" alt="T9 Ultimate Biomimetic D-Arch cutaway revealing the scaled Ø880 mm Holographic EM plates behind the X-1 plates, 12-flute hyperbolic quartz vortex and helical vascular reclaim core, centered Dual-Organ Compute Core, hexagonal amber 8 cm3 crystal vault, finned emerald Verifier Blade, 10 kV copper torus, 45 L thermal quench water annulus, flush curved release drawer and 4 symmetrical balance feet." width="1400" height="1050">
<figcaption><strong>T9 · Ultimate D-Arch Full Architectural Cutaway (Derived bounds / Claim).</strong> Full axial cutaway showcasing the Ø880 mm four-layer Holographic EM Plates behind the upper and lower <code>X-1</code> work plates, the 12-flute hyperbolic quartz vortex &amp; helical titanium reclaim vanes ringed by burnished rose-copper <code>1:3</code> DOOR rings, the centered braided Torrent-Guasp Dual-Organ Core inside the 10 kV copper L2 torus, translucent 45 L (&gt; 39 L / 8.2 MJ) thermal quench water annulus, flush curved release drawer and 4 symmetrical brushed-titanium 1 mg balance feet.</figcaption>
</figure>
<figure>
<img src="../assets/cad/timeline_T9_biomimetic_heart.png" alt="Close-up studio macro of the T9 Biomimetic and Crystalline Dual-Organ Compute Core: a transparent faceted Ø150 mm CVD-diamond icosahedral Geodesic Mind with 30 champagne-gold ribs, 12 pentagonal GHz SAW transducers and a glowing inner bi-pyramidal crystal core suspended inside a concentric R = 155 mm Torrent-Guasp braided double-helix sapphire Toroidal Optical Heart Ring with 12 faceted hexagonal crystal EML prisms, flanked by 8 faceted hexagonal honey-amber Fe:LiNbO3 keeper prisms, the finned emerald Permanent FPGA Verifier Blade and the finned Master Coherent Light Engine." width="1400" height="1050">
<figcaption><strong>T9 · Biomimetic &amp; Crystalline Dual-Organ Compute Core Macro (M03 + M04, Claim / Open).</strong> Unobstructed plinth macro showing the transparent <strong>Ø150 mm CVD-Diamond Icosahedral Geodesic Mind</strong> (30 champagne-gold geodesic crystal ribs, 12 pentagonal GHz SAW transducers, luminous bi-pyramidal inner harmonic prism) suspended inside the concentric <strong>R = 155 mm Torrent-Guasp braided double-helix sapphire Toroidal Optical Heart Ring</strong> (two counter-wound optical helix bands, 6 radial evanescent Small-Gain bridges, 12 faceted hexagonal crystal EML prisms), flanked symmetrically by the <strong>8 cm³ faceted hexagonal Fe:LiNbO₃ keeper vault</strong>, finned <strong>Permanent FPGA Verifier Blade</strong>, and finned <strong>Master Coherent Light Engine</strong>.</figcaption>
</figure>
</div>

## Upgrading as a decrease in complexity (subtractive simplicity)

Upgrading the Replicator subsystem by subsystem does not accumulate layers of mechanical complexity — it **deletes** them. The first prototype (`T0`) needs `380` discrete mechanical and electronic parts (`126` of them moving: brushless servo, twin ball screws, linear rails, drive and sync belts, pulleys, corner lift towers, moving top glass cylinder, rolling copper umbilical, 18 spring pogo pins, 18 discrete PZT bridge channels and 60 passive Pinna facets). As wave confinement, optical interconnects and monolithic phoxonic apertures mature, moving hardware and wiring collapse toward zero:

<div class="diagram">
<svg viewBox="0 0 860 230" role="img" aria-labelledby="comp-t comp-d" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,-apple-system,sans-serif">
<title id="comp-t">Subtractive complexity reduction from T0 prototype to T9 ultimate scale-up</title>
<desc id="comp-d">Horizontal bar chart comparing discrete CAD part counts, moving parts and wired electrical parts across T0 (380 parts, 126 moving, 168 wired), T7 (276 parts, 74 moving, 62 wired), T8 (75 parts, 0 moving, 6 wired) and T9 (55 assemblies, 0 moving, 1 permanent verifier blade).</desc>
<rect width="860" height="230" rx="8" fill="#fffefa"/>
<text x="20" y="26" font-size="13" font-weight="700" fill="#173630">Live CAD part count, moving parts &amp; wired electronics across the upgrade trajectory (Derived from manifests)</text>
<g font-size="11.5" fill="#4a5a54">
<rect x="520" y="15" width="11" height="11" rx="2" fill="#186b60"/><text x="536" y="25">Total solids</text>
<rect x="625" y="15" width="11" height="11" rx="2" fill="#b87a4a"/><text x="641" y="25">Moving parts</text>
<rect x="735" y="15" width="11" height="11" rx="2" fill="#2f5aa0"/><text x="751" y="25">Wired / elec</text>
</g>
<g transform="translate(0 46)">
<text x="20" y="18" font-size="12.5" font-weight="700" fill="#173630">T0 · Rev S Prototype</text>
<rect x="195" y="4" width="520" height="13" rx="3" fill="#186b60"/><text x="723" y="15" font-size="11.5" font-weight="600" fill="#173630">380 parts</text>
<rect x="195" y="20" width="172" height="9" rx="2" fill="#b87a4a"/><text x="373" y="28" font-size="10.5" fill="#7a4c28">126 moving</text>
<rect x="460" y="20" width="230" height="9" rx="2" fill="#2f5aa0"/><text x="696" y="28" font-size="10.5" fill="#1d3a6b">168 wired/elec</text>
</g>
<g transform="translate(0 90)">
<text x="20" y="18" font-size="12.5" font-weight="700" fill="#173630">T7 · R2 Upgraded Desktop</text>
<rect x="195" y="4" width="378" height="13" rx="3" fill="#186b60"/><text x="581" y="15" font-size="11.5" font-weight="600" fill="#173630">276 parts (−27%)</text>
<rect x="195" y="20" width="101" height="9" rx="2" fill="#b87a4a"/><text x="302" y="28" font-size="10.5" fill="#7a4c28">74 moving (−41%)</text>
<rect x="460" y="20" width="85" height="9" rx="2" fill="#2f5aa0"/><text x="551" y="28" font-size="10.5" fill="#1d3a6b">62 wired/elec (−63%)</text>
</g>
<g transform="translate(0 134)">
<text x="20" y="18" font-size="12.5" font-weight="700" fill="#173630">T8 · Open-Alcove Desktop</text>
<rect x="195" y="4" width="103" height="13" rx="3" fill="#186b60"/><text x="306" y="15" font-size="11.5" font-weight="700" fill="#186b60">75 parts (−80%)</text>
<rect x="195" y="20" width="4" height="9" rx="2" fill="#b87a4a"/><text x="205" y="28" font-size="10.5" font-weight="600" fill="#186b60">0 moving (−100%, lift &amp; top cylinder retired)</text>
<rect x="460" y="20" width="10" height="9" rx="2" fill="#2f5aa0"/><text x="476" y="28" font-size="10.5" fill="#1d3a6b">6 elec (console &amp; verifier, −96%)</text>
</g>
<g transform="translate(0 178)">
<text x="20" y="18" font-size="12.5" font-weight="700" fill="#173630">T9 · Ultimate Scale-Up</text>
<rect x="195" y="4" width="75" height="13" rx="3" fill="#186b60"/><text x="278" y="15" font-size="11.5" font-weight="700" fill="#186b60">55 assemblies (−86%)</text>
<rect x="195" y="20" width="4" height="9" rx="2" fill="#b87a4a"/><text x="205" y="28" font-size="10.5" font-weight="600" fill="#186b60">0 moving (−100%)</text>
<rect x="460" y="20" width="4" height="9" rx="2" fill="#2f5aa0"/><text x="470" y="28" font-size="10.5" fill="#1d3a6b">1 permanent digital Verifier blade (−99%)</text>
</g>
</svg>
<p>Exact CAD solid counts (excluding 31 decorative touchscreen graphic polygons) computed directly from <code>desktop.json</code>, <code>upgrades.json</code> and <code>ultimate_barrel.json</code> (<em>Derived</em>). Every subsystem swap can also be inspected individually in Prototype vs. Upgraded 3D on the <a href="upgrades.html#swap-cards-m01-to-m08">Upgrade swap cards</a> and <a href="subsystems.html">Subsystems</a> pages.</p>
</div>

## Prototype manufacturing routes (`T0`, normal manufacturing)

Switch the viewer's color mode to **Manufacturing** at stage `T0` to inspect how every part of the first machine is produced with **zero hard tooling** (no injection moulds, castings, extrusions or stamping dies; audited in `cad/desktop-replicator/MANUFACTURING.md`), and how RF PCBs, metal 3D printing (DMLS) and self-made chamber parts enter cleanly along `T1`–`T7`.

| Manufacturing route | Where used at `T0` (prototype) | Where used in `T1`–`T7` upgrades |
|---|---|---|
| **CNC milled & turned metal** | Structural skeleton: Al 6082 bottom plate, four deck pillars, Al 6061 lower/upper decks, corner frame plates, nut arms, rim ring, bore-plug skirts, reflector annuli, phosphor-bronze contacts | 6-sector carousel hub (`M06` R2), `Card 2A` FPGA heatsink (`T2`), 12-port φ-annulus laser collar (`T6`) |
| **Laser-cut & bent sheet metal** | Moving centre spine (2.5 mm Al sheet bent and riveted with milled lips), cut silicone gaskets, wiper lips and melamine thermal baffle | Retained through `T7`; replaced by the full-width monolithic ceramic D-arch cradle at `T8` |
| **Polymer 3D print (SLS / MJF PA12 or FDM)** | Cosmetic & shroud skins: base shell, left/right corner skins, head shell, head top cap and 45° touchscreen console wedge (`--metal-skins` builds aluminium) | Preserved seamlessly through `T7`; evolves into monolithic porcelain ceramic at `T8`–`T9` (`Claim`) |
| **SLA resin 3D print** | Micro-perforated moth-scale acoustic backing absorbers and six matte-black rear panels with chirped Pinna steps | Superseded by self-made reliefs (`T1`) and obsidian-sapphire optical hologram tiles (`T4`) |
| **PCBs, RF boards & electronics** | 4-layer FR-4 HAPTIC laminae, RP2350B / IXDD604 / AD7380, PZT-8 discs | **`T2`** 6-layer Rogers RO4003C `5.8 GHz` 12-node RF SIW Toroidal Heart PCB + `Card 2A` FPGA Verifier · **`T6`** 12 radial HAPTIC laser diodes · **`T7`** 18-ch ZVS laminae |
| **Metal 3D print (DMLS / SLM)** | Optional prototype route for complex brackets | **`T1`** 316L `PX-1` 4-disc phononic isolators · **`T2`** Ti balance load-cell collars · **`T3`** optical ferrule trays · **`T5`** Ti `K-1` flexure cradle · **`T6`** open-frame Cu micro-channel optical cold bench · **`T7`** internal AlSi10Mg topology head truss & Ti `< 50 mK` thermal deck |
| **COTS glass & optical crystals** | Stock SCHOTT DURAN Ø250 × 5 mm tubes, undrilled Ø200 × 1 mm Borofloat 33 wafers | `2 mm` liquid wafer (`T1`), `80 µm` 200-kpsi 12-fibre ribbon & MCF/PCF (`T3`), `Fe:LiNbO₃` crystal & micro-optics (`T5`) |
| **Self-made in chamber** | None at `T0` | **`T1`** `U0` acoustic phase-relief kinoform & calibrated `U1` Bragg Pinna · **`T2`** acoustic "tubes without walls" feed guides · **`T4`** `P-1` acoustically annealed opal filters |
| **Photonic / phoxonic foundry & monolithic optics** | None at `T0` | **`T4`** `TiO₂` metasurfaces & SLMs · **`T6`** laser-glazed Planar φ-Annular Toroidal Optical Chamber & `Sb₂S₃`/SiN PIC · **`T8`/`T9`** `X-1` phoxonic halos, curved active metasurface alcoves, monolithic porcelain-titanium D-arch cradles & crowns, fused-silica optical spine buses, Nested Clifford/Hopf toroids & 8-crystal vault |

## Complete subsystem evolution matrix (`T0` → `T9`)

Every row tracks the exact state of all eight modules (`M01`–`M08`) on the fixed Rev S datums from the first buildable state (`T0`) through each single-subsystem swap to the lift-free open-alcove asymptotic desktop (`T8`) and scaled architectural sibling (`T9`).

| Stage | Upgraded | `M01` Stacks | `M02` Routing | `M03` Compute | `M04` Memory | `M05` Panels / Alcove | `M06` Bucket/Feed | `M07` Chassis | `M08` Metrology | Evidence |
|---|---|---|---|---|---|---|---|---|---|---|
| **T0** | Baseline | 3× Ø200 wafer + 6 PZT-8 | Copper FFC + pogo pins | RP2350B + M.2 card | Digital flash / host `.holo` | 6 passive Pinna panels | DURAN bucket + 12 mm rim port | 17.08 kg brake-free CNC+PA12 | AD7380 + ring lock + flood gate | *Derived / Simulated* |
| **T1** | `M01`, `M05` | **+ U0 self-made insert, PX-1 isolators, 2 mm opt.** | Copper FFC + pogo | RP2350B + M.2 | Digital flash | **Calibrated 48-facet Pinna** | DURAN bucket + rim port | Continuous Rev S shell | AD7380 + ring lock | *Simulated / Decision* |
| **T2** | `M03`, `M06`, `M08` | U0 + PX-1 | Copper FFC + pogo | **Card 2A FPGA + Card 2B 5.8 GHz RF Toroidal Heart PCB** | Digital flash | Calibrated Pinna | **6-sector carousel + acoustic tubes (R156)** | Continuous Rev S shell | **+ 4 balance load-cell feet** | *Derived / Decision* |
| **T3** | `M02`, `M08` | U0 + PX-1 | **12-fibre 80 µm loop + MCF/PCF spine** | RF Toroidal Heart + FPGA | Digital flash | Calibrated Pinna | 6-sector carousel | Continuous Rev S shell | **+ Fibre interferometry & loop monitor** | *Derived / Decision* |
| **T4** | `M05` | U0 + PX-1 | 12-fibre + MCF/PCF | RF Toroidal Heart + FPGA | Digital flash | **6 obsidian-sapphire SLM + TiO₂ metasurfaces** | 6-sector carousel | Continuous Rev S shell | Fibre interferometry + feet | *Documented / Decision* |
| **T5** | `M04` | U0 + PX-1 | 12-fibre + MCF/PCF | RF Toroidal Heart + FPGA | **K-1 1 cm³ Fe:LiNbO₃ crystal + PCM** | 6 hologram tiles | 6-sector carousel | Continuous Rev S shell | Fibre interferometry + feet | *Documented / Open* |
| **T6** | `M03` | U0 + PX-1 | 12-fibre + MCF/PCF | **12-port Planar φ-Annular Toroidal Optical Chamber + Sb₂S₃/SiN Mind + WDM + FPGA Verifier** | K-1 Fe:LiNbO₃ crystal + PCM | 6 hologram tiles | 6-sector carousel | Continuous Rev S shell | Fibre interferometry + feet | *Documented / Decision* |
| **T7** | `M01`, `M07` | **18-port spiral + 4-layer Holographic EM Plates & Huygens band** | 12-fibre + MCF/PCF | Split φ-annulus + Sb₂S₃ + FPGA | K-1 Fe:LiNbO₃ crystal + PCM | 6 hologram tiles | 6-sector carousel | **Internal DMLS truss + <50 mK Ti deck (same outer shell)** | Fibre interferometry + feet | *Simulated / Open* |
| **T8** | All (`R3`) | **Open-air X-1 phoxonic + self-made 7,800-px EM plates & rear Huygens band** | **Uninterrupted monolithic fused-silica optical spine (zero moving joints)** | **Nested Clifford/Hopf high-Q optical toroids + FPGA Verifier** | **8-crystal petabit vault** | **6-bay obsidian-sapphire rear alcove (216° open front)** | **Coaxial CPA reclaim core** | **Full-width monolithic porcelain-Ti D-arch (no lift)** | **Optical curtain rim + 1 mg feet** | *Claim / Derived geo.* |
| **T9** | `M07` Scale | **Ø900 Inverse-Cochlea `X-1` + `P-1` opal + Ø880 EM plates (38 ports)** | **10 kV L2 torus + 16-ch spine + optical vascular veins** | **Braided Torrent-Guasp Heart + faceted Ø150 mm Diamond Mind + finned Verifier** | **8 cm³ hexagonal `Fe:LiNbO₃` vault (12.5×)** | **6-bay deep-sapphire alcove + hexagonal bezels & `P-1` opal (24 ports, 214° open)** | **12-flute quartz vortex + 6 hex crystal prisms + helical vanes + flush curved drawer** | **51.83° α-quartz faceted D-arch + Wolff's-law flank coves + curved visor + 45 L quench** | **4× 1 mg balance feet + 24 dragonfly `SMI` ommatidia** | *Claim / Derived geo.* |

## How the models and verification tests are built

- **Rung 1 Prototype (`T0`):** Generated parametrically by the Swift digital twin (`fieldc desktop export`, `HA0Model.swift`, `HA0Modules.swift`) into `desktop_replicator.obj`, `module_manifest.json` (`replicator.module_manifest/1`, 410 built solids + 21 massless keep-outs) and OpenCascade B-rep STEP (`ha0_step.py`). Passes 11/11 geometry, thermal, lift and B-rep parity gates (`fieldc desktop check`).
- **Rung 1.5–3 Upgrades (`T1`–`T8`):** Generated as OpenCascade B-rep solids by `cad/timeline/build_upgrade_modules.py` (`replicator_upgrades_r2.step`, `replicator_upgrades_r3.step`, `upgrades.obj`, 101 B-rep parts) plus `cad/timeline/build_em_plate_hero.py` (`em_holographic_plate_hero.step`, `em_p0_test_tile.step`), verified by `pytest cad/timeline/test_timeline_cad.py` against exact Rev S bay bounds (`HDR140`, `HDR141`, `HDR145`, `M1` cassette `L1`–`L4` EM stack, `EM-P2` Huygens band `r = 125.6..131.6 mm`, open-alcove `R3` zero-moving-part checks, and `50 × 50 mm` bench tile dimensions).
- **Ultimate Biomimetic & Crystalline D-Arch Monolith (`T9`):** Generated as an OpenCascade B-rep assembly by `cad/ultimate-replicator/build_ultimate_barrel_cad.py` (`final_chamber_barrel.step`, 55 `M01`–`M08` assemblies uniting `51.83°` α-quartz facets, Wolff's-law flank flutes, Inverse-Cochlea `8:13` `X-1` plates with `P-1` opal collars, `Ø880 mm` Holographic EM plates, 24 dragonfly `SMI` ommatidia, 12-flute hyperbolic quartz vortex + 6 hexagonal crystal canisters, braided Torrent-Guasp Toroidal Heart, transparent icosahedral CVD-diamond Mind, and hexagonal `Fe:LiNbO₃` keeper prisms) verified by `pytest` (`40/40`) to match the `Ø900 mm` `X-1` end plates, `550.0 mm` open work gap, `> 39 L` thermal quench water volume, `62` tri-field apertures, centered `Ø150 mm` Diamond Geodesic Mind, and strict bilateral symmetry.
- **Video animation pipeline:** `cad/timeline/render_timeline_blender.py --save-blend` exports `cad/timeline/replicator_timeline_video.blend` (450 frames @ 30 fps) with animated part slide-in transforms along each module's 3D explode vector, ready for full animated rendering (`--animate`).

## What the CAD still leaves open

- **No bench measurement:** Every solid, link budget and mass figure is `Derived` or `Simulated` until a physical Rev S unit passes [Bench Gate 0](status.html) and [in-chamber calibration](upgrades.html).
- **Detailed Rung 1 mechanisms:** The 12 mm rim transfer gate shutter actuator, cassette kinematic vee grooves, landing-gasket groove and cable grommets are envelopes, not detailed mechanism drawings (`Open`).
- **Rung 1.5–3 integration gates:** NanoVNA `5.8 GHz` SIW ring `Q > 150` measurement for `Card 2B`, `INS-49` end-to-end parity for the 12-port φ-annular optical torus (`T6`), external `K-1` recording optics, `10⁵`-cycle rolling-loop fatigue of the `80 µm` ribbon, open-air acoustic/optical confinement margins that retire the upper glass cylinder and lift mechanism (`T8`–`T9`), and laser Class 1 safety curtain certification remain `Open`.

<div class="seealso">Related: <a href="upgrades.html">Upgrade loop</a> · <a href="desktop-replicator.html">Desktop Replicator</a> · <a href="ultimate-replicator.html">The long-term machine</a> · <a href="crystals.html">Crystals</a> · <a href="subsystems.html">Subsystems and interfaces</a></div>
