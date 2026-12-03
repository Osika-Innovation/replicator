# The long-term machine: a materialisation chamber

<div class="lead">The long-term machine is a chamber that moves matter between forms without touching it. Old objects are released into stock, the stock is held sorted by kind, and new objects are written whole from a stored description. This chapter gives its physical floors and open questions. The machine being built first is the <a href="desktop-replicator.html">Desktop Replicator</a>. The steps between them are in <a href="upgrades.html">Upgrades</a>.</div>

Everything here is standard physics, arithmetic on published values (Derived), or an open question with a stated test. Nothing here is a demonstrated capability or a schedule. Each generation is tuned for a named task and then measured (Design decision).

## One loop: release, hold, write

1. **Release.** Old matter goes into a bin. Its bonds, order and shape are removed, and every atom is still counted. Release has three depths: grind to grains, dissolve into a carrier liquid, or ionise (strip electrons from the atoms). A household machine stays at the shallow depths and at chemical energies.
2. **Hold.** The stock waits, sorted by kind of atom, in [ordinary solid or liquid stores](matter-loop.html#the-stores-equation-library-vs-matter-pantry). More exotic stores are open questions below.
3. **Write.** A stored description, the object's [holographic equation](compute-control.html#holographic-equations), is projected from the chamber's boundary into the volume, and the object forms throughout the volume at once. The same ports read the result back against the description.

Only the description comes from outside. The matter goes round. The energy is borrowed and, at best, mostly given back (Open).

**Layout.** The chamber is the same [two-zone cylinder](architecture.html#long-term-architecture-and-the-desktop-replicator) as the prototype. That table compares two port layouts: a barrel head with 62 ports, and a twenty-faced shell with 12 ports that each carry three fields. A measured test of whether 12 ports are enough decides (Open).

## The floors (Derived, from the programme's bounds model)

A floor is the least that physics allows. The values are for a 250 g iron object.

| Floor | Value | Consequence |
|---|---|---|
| Making mass from energy | 2.25 × 10¹⁶ J (5.4 Mt of TNT) | Every design keeps a matter store. The machine supplies order, not mass |
| Chemical write (bonds, 4.3 eV per atom) | 1.9 MJ | The scale of the household loop |
| Deep release (bonds plus first ionisation, 7.9 eV per atom more) | 5.3 MJ | Lent, not spent. If 99 % is caught again, the outside supply is 53 kJ per object. At 99.99 % it is 530 J |
| Forgetting the old shape (Landauer's limit, the least energy to erase information) | about 7 µJ | Information costs almost nothing here |
| Unmixing the bin (the least energy to sort mixed atoms) | about 10 µJ | Sorting speed is an engineering problem, not a limit of physics |

Each floor answers one question under its stated assumptions. Two floors shape everything else.

- **The fault floor.** If the energy is not caught during a write, it turns to heat inside the chamber. 5.3 MJ is as much as 1.3 kg of TNT, so the chamber carries a heat dump sized for a full fault. The concept design uses a 39-litre ring of water that can take 8.2 MJ (Derived, see [Architecture](architecture.html#long-term-architecture-and-the-desktop-replicator)).
- **The information tier.** A description carries the least detail that still predicts what the part does: shape, material, fit, tolerances and tests, not the place of every atom (Design decision). An ordered object, such as a metal, ceramic or device, is kilobytes to megabytes. A disordered object in 10 µm cells, such as food, wood or tissue, is about 6 × 10¹¹ bits and fits one cubic centimetre of photorefractive crystal, which stores light patterns. An atom-exact description of 250 g is 2.7 × 10²⁶ bits, or 8,600 years at a petabit per second. Atom-exact objects must travel as matter. Everything else can travel as a description.

**How lent energy could come back (Open).** Each row is an ordinary catcher, not a source of energy. No return fraction is claimed.

| Energy left over as | Part that could catch it | Evidence |
|---|---|---|
| Microwaves of one steady frequency | An antenna with a built-in rectifier, a one-way valve for current | Above 80 % (Claim, no source registered) |
| Glow of a hot part as it cools | Solar-cell-like panels tuned to heat glow | About 40 %, with a 2,400 °C emitter (Documented: [LaPotin et al., 2022](https://doi.org/10.1038/s41586-022-04473-y)). Iron melts near 1,540 °C, where the efficiency is lower |
| Sound and vibration | The piezo sources, which work both ways | Open |
| A field still ringing in the chamber | Absorbing it back through the ports as work, not heat ([coherent perfect absorption](matter-loop.html#the-four-stage-sequence)) | Open |

## Why the write must be parallel

A cup holds about 3 × 10²⁴ atoms. Building it in five minutes means placing about 10²² atoms every second (Derived: 3 × 10²⁴ ÷ 300 s).

| How atoms are placed | Rate | Time for one cup |
|---|---|---|
| One nozzle or beam | 10⁹ atoms per second | about 95 million years |
| A million tips working together | 10¹⁵ per second | about 95 years |
| The whole boundary shaping the whole volume at once | 10²² per second (needed, not shown) | minutes |

Only a field that addresses the whole volume at once can do this. Bulk does not need atom-by-atom placing: a 0.1 mm droplet already carries about 10¹⁶ atoms ([Manufacturing](manufacturing.html#the-physics-that-matters)). The limit is how many independent controls the walls offer, not their power (Open).

## Appearance time

A write takes as long as the slowest of: setting the field across the volume (nanoseconds), streaming the description (under a millisecond for grain-scale detail), and delivering the energy (about 530 s for 250 g at 10 kW). Speed is therefore set by how much energy the loop can store and release, not by the field.

## Open questions, with the tests that close them

Each condition beyond present physics is a numbered door with a decisive, conventional measurement.

| Door | Condition | Decisive test |
|---|---|---|
| D2 · Coherent condensation | Binding energy leaves as an orderly wave back into the boundary, not as heat | Heat and light given off by a nanoparticle formed in a shaped field, against the same particle formed freely |
| D3 · Pattern-seeded bulk write | A field sets composition and outline throughout a volume. Chemistry sets the crystal lattice | Shaped-field growth of a nanocrystal of set outline, at many sites in parallel |
| D1 · Matter held without extent | Stock stored outside ordinary space, recovered by kind and number | Weigh the whole machine to 1 mg while a 1 kg parcel enters the store. Regenerate it through a sealed wall |
| D7 · Recall elsewhere | A held parcel returns at a different chamber | Two chambers on two balances. Arrival time over 300 m with nanosecond clocks |

The chamber works without D1 and D7, as a release and write machine fed from ordinary stock. It cannot work without D2 and D3, so the steps below test them at grain scale first.

## The bridge from the Desktop Replicator

Each step is a smaller case of the same write operation.

1. The Desktop Replicator writes millimetre grains in one shaped field (D3 at grain scale).
2. A liquid-filled cell adds material identity and micrometre particles.
3. A brick stage writes solid objects from grown crystal bricks.
4. An atom-array chamber tests D2 and D3 at atomic scale.
5. The materialisation chamber writes whole objects.

The Desktop Replicator's eight fixed-datum modules (`M01`–`M08`) carry directly up the ladder (`UNIFIED_CYLINDER_LADDER.md`, `#133`, `Derived` scaling rule; full machine `Claim` / `Open`). Three legacy concepts were retired in `#133`: the central axial wafer bore (`UCL-04`, replaced by undrilled wafers and the sealed `M1` rim transfer port), the moving `±1 mm` gap actuator (`UCL-05`, replaced by `240.00 mm` hard stops and the `150 MHz` PIO ring-length lock), and plinth propulsion toroids (`UCL-09`, whose toroidal topology moved into `M03` optical wave compute). Their wiring culminates in `M02` Rung 3's cable-free free-space axial optical relay and inductive hard-stop power couplers ([upgrade map](upgrades.html#the-rev-s-master-platform-pulled-apart)).

Inspect the full `M01`–`M08` Ultimate Biomimetic & Crystalline D-Arch Monolith B-rep CAD — scaling the exact iconic `Rev S` → `T8` bilaterally symmetrical full-width porcelain-titanium D-arch silhouette cleanly at its full vertical aspect ratio (`1,060 × 1,115 × 2,300 mm`, `H/W = 2.17:1` matching `T8`'s `2.19:1`, sleek `336 mm` plinth, tall `840 mm` lower optical-quartz storage/reclaim vessel with `H/D = 0.91`, tall `860.0 mm` open reach-in work gap with `H/D = 0.935`, `Ø900 mm` `X-1` phoxonic end plates backed by `Ø880 mm` Holographic EM Plates, no lift mechanism and no outer top cylinder wall, `74` flush tri-field apertures — `2 × 19` end + `3 × 12` rear matching `final_chamber.py`'s full-aspect coverage note — 24 dragonfly-inspired `SMI` ommatidia lenses, centered Dual-Organ Compute Core with transparent `Ø150 mm` CVD-diamond icosahedral Geodesic Mind inside a concentric `R = 155 mm` Torrent-Guasp braided sapphire Toroidal Heart Ring, symmetrical `8 cm³` faceted hexagonal `Fe:LiNbO₃` keeper vault and finned Master Light Engine, finned Permanent Verifier Blade, `10 kV` copper loop bus torus, `45.4 L` (`> 39 L / 8.2 MJ`) thermal quench water annulus, flush curved panoramic obsidian visor, curved release drawer and 4 symmetrical precision balance feet) interactively at stage **`T9`** on the [3D CAD timeline page](cad-3d.html?stage=T9).

<div class="diagram">
<img src="../assets/cad/timeline_T9_ultimate_barrel_cutaway.png" alt="Cutaway B-rep CAD render of the Ø920 mm full-aspect Ultimate Biomimetic and Crystalline D-Arch Monolith (2,300 mm tall) showing the 51.83-degree alpha-quartz faceted porcelain-titanium D-arch cradle with Wolff-law flank coves, Ø880 mm Holographic EM plates, Inverse-Cochlea X-1 work plates with P-1 opal collars, 74 flush tri-field apertures across the 860 mm open build gap, tall 840 mm 12-flute hyperbolic quartz vortex and helical titanium reclaim vanes, centered braided Torrent-Guasp Dual-Organ Compute Core, 45.4-litre translucent thermal quench water annulus, 10 kV copper torus, hexagonal amber 8 cm3 crystal vault, flush curved release drawer and 4 symmetrical balance feet." width="1400" height="1050">
<p>Ultimate Biomimetic &amp; Crystalline D-Arch Monolith B-rep cutaway (<code>cad/ultimate-replicator/final_chamber_barrel.step</code>, stage <code>T9</code>): exact proportional 3.6× scale-up of Rev S / T8 (<code>1,060 × 1,115 × 2,300 mm</code>, <code>860 mm</code> open build alcove + <code>840 mm</code> lower quartz storage vessel, no lift, no top glass wall) refined with natural α-quartz facets, Wolff's-law flank flutes, Inverse-Cochlea <code>8:13</code> <code>X-1</code> plates, Ø880 mm Holographic EM plates, 74 flush tri-field apertures, 24 dragonfly <code>SMI</code> ommatidia, 12-flute hyperbolic quartz vortex &amp; helical reclaim core, centered braided Dual-Organ Core, translucent 45.4 L (&gt; 39 L / 8.2 MJ) thermal quench annulus, 10 kV copper torus, hexagonal 8 cm³ keeper vault, flush curved release drawer and 4 symmetrical load-cell feet (<em>Derived</em> concept geometry; <em>Claim / Open</em> machine).</p>
</div>

### Biomimetic and crystalline geometry at T9 (`Derived` geometry · `Claim` / `Open`)

Rather than treating the asymptotic machine as an arbitrary sci-fi shell, the `T9` B-rep geometry translates verified structural and optical motifs from [Crystals](crystals.html) and our whole-body biomimicry architecture (`WHOLE_BODY_BIOMIMICRY_SPEC.md`, `INS-51`; `WHOLE_BODY_BIOMIMICRY_V2.md`, `INS-55`) directly into the load-bearing, acoustic and optical hardware while preserving the exact `Rev S` → `T8` full-width D-arch proportions (`H/W = 2.17:1` vs. `T8`'s `2.19:1`, so both build and storage chambers expand cleanly without vertical compression):

| Subsystem | Biological / crystalline motif | Geometric & physical role at `T9` | Evidence |
|---|---|---|---|
| **Crown, plinth & flanks (`M07`, `M02`)** | Natural α-quartz `51.83°` (`arccos(1/φ)`) rhombohedral habit + Wolff's-law bone stress trajectories | Sleek `336 mm` plinth (`16%` of height, matching `T8`), two-step crystalline porcelain crown/plinth bevels, carved load-following side flank coves with satin-titanium trabecular ribs and solid-state optical vascular veins, plus a flush curved panoramic obsidian visor | *Derived* geometry / *Claim* |
| **Work plates & alcove (`M01`, `M05`)** | Inverse-Cochlea `8:13` Fibonacci phyllotaxis + `P-1` iridescent colloidal opal | `Ø900 mm` `X-1` quartz plates across the full-aspect `860.0 mm` open build gap (`H/D = 0.935`) with logarithmic spiral guide ribs and `P-1` opal collars around 38 golden-spiral ports, paired with 3 tiers of 12 hexagonal-bezel deep-sapphire rear alcove ports (`74` total, matching `final_chamber.py`'s full-aspect coverage note) and `Ø880 mm` Holographic EM Plates | *Documented* optics / *Claim* |
| **Alcove sensing (`M08`)** | Dragonfly compound-eye ommatidia | `24` bilaterally symmetrical `SMI` sapphire optical ommatidia lenses arrayed along the floating mid-plane halo and upper crown rims for continuous line-of-sight geometry verification across the open `860.0 mm` gap | *Derived* layout / *Open* |
| **Lower storage & reclaim vessel (`M06`)** | Hyperbolic vascular vortex + hexagonal α-quartz habit | Inside the tall `840 mm` (`H/D = 0.91`) translucent `Ø920 mm` quartz vessel: a `778 mm` 12-flute hyperbolic quartz vortex funnel, four counter-wound helical titanium sorting vanes, six tall faceted hexagonal α-quartz return canisters with `51.83°` pyramid caps, and burnished rose-copper `1:3` DOOR harmonic rings | *Derived* geometry / *Claim* |
| **Dual-Organ Compute Core (`M03`, `M04`)** | Torrent-Guasp helical double-loop heart + icosahedral diamond + hexagonal `Fe:LiNbO₃` | Concentric `R = 155 mm` sapphire Toroidal Heart Ring wrapped in counter-wound double-helix optical waveguides (12 hexagonal crystal EML prisms) encircling a transparent `Ø150 mm` icosahedral CVD-diamond Geodesic Mind (30 gold ribs, 12 pentagonal SAW pads, inner harmonic prism), flanked by 8 faceted hexagonal `Fe:LiNbO₃` keeper prisms and a finned FPGA Verifier Blade | *Claim* / *Open* (`G1`–`G5`) |

<div class="diagram">
<img src="../assets/cad/timeline_T9_biomimetic_heart.png" alt="Close-up studio CAD macro of the T9 Biomimetic and Crystalline Dual-Organ Compute Core: transparent Ø150 mm CVD-diamond icosahedral Geodesic Mind with 30 gold ribs, 12 pentagonal GHz SAW pads and a glowing inner bi-pyramidal crystal core suspended inside the concentric R = 155 mm Torrent-Guasp braided double-helix sapphire Toroidal Optical Heart Ring with 12 faceted hexagonal EML prisms, flanked by 8 faceted hexagonal honey-amber Fe:LiNbO3 keeper prisms, the finned emerald Permanent FPGA Verifier Blade and the finned Master Coherent Light Engine." width="1400" height="1050">
<p>Plinth macro of the <code>T9</code> Biomimetic &amp; Crystalline Dual-Organ Compute Core (<code>M03</code> + <code>M04</code>): transparent <strong>Ø150 mm CVD-diamond icosahedral Geodesic Mind</strong> suspended inside the <strong>Torrent-Guasp braided double-helix Toroidal Optical Heart Ring</strong> (<code>R = 155 mm</code>, 6 evanescent Small-Gain bridges, 12 hexagonal crystal EML prisms), flanked symmetrically by the 8 faceted hexagonal honey-amber <code>Fe:LiNbO₃</code> keeper vault prisms, finned Permanent FPGA Verifier Blade, and finned Master Coherent Light Engine (<em>Derived</em> concept geometry; <em>Claim / Open</em> pending Gates <code>G1</code>–<code>G5</code>).</p>
</div>

<div class="cad-mini" data-module="M03" data-initial="T9" data-title="M03 Compute core: prototype to T9 Dual-Organ Core"></div>

### Compute core at T9: toroidal Heart and diamond geodesic Mind (`Claim` / `Open`)

Unlike the Desktop Replicator's `22.5 mm`-tall `HDR140` plinth slot — which forces Rung 2–3 optical compute (`Card 3` and Desktop `T8`) into flat planar optics — the Ultimate Barrel sits on a `Ø1,240 × 550 mm` plinth with room for a true three-dimensional optical cavity. Following the programme's compute-optimisation study (`Optimizing Compute` §8–§10) and operating-regime separation (`INS-52`), the target `T9` plinth compute core splits into two coupled optical organs flanked by a permanent digital verifier:

1. **Toroidal High-Q Optical Heart Ring (`χ = 0`):** A concentric crystalline optical torus (`R_major ≈ 155 mm`) sustaining non-contractible phase/winding context, blackout continuity and grounded interoception (`INS-51`, `INS-54`), optically linked to the `8 cm³` `Fe:LiNbO₃` keeper vault and its passive phase-conjugate mirror (`E → E*`).
2. **CVD-Diamond Acousto-Optic Geodesic Mind (`χ = 2`):** A `Ø140–160 mm` achiral or mirror-paired double-gyroid synthetic-diamond geodesic shell (`UV 225 nm–THz` transparency, intrinsic `Q > 10⁹`, birefringence leakage suppressed below `10⁻¹²` in simulation) where `M` gigahertz surface-acoustic-wave transducers write dynamic strain gratings (`Δn = −½ n³ p_eff ε`) across `N` optical waveguides, yielding `M · N` programmable couplings from `M + N` transducers — extending *"sound writes, light reads"* from the build chamber into the computer itself.
3. **Master Coherent Optical Engine and Permanent Digital Verifier Blade:** Supplies phase-locked coherent optical power to the compute core and the 62 tri-field pods while enforcing immutable safety interlocks, exact discrete verification (`Piece D`) and the `measured | inferred` firewall.

<!-- COMPUTE_SVG:T9_DUAL_ORGAN_CORE:BEGIN -->
<div class="diagram">
<svg viewBox="0 0 960 646" role="group" aria-labelledby="t9-title t9-desc" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,-apple-system,Segoe UI,sans-serif">
<title id="t9-title">CAD blueprint of Ultimate Barrel T9 dual-organ compute core and optically-gated chamber aperture</title>
<desc id="t9-desc">Left panel shows the equatorial plan view inside the Ø1,240 by 550 mm T9 plinth: a central Ø150 mm achiral CVD-diamond acousto-optic geodesic Mind shell with 12 gold GHz SAW transducers and 12 cyan optical waveguides creating M times N photoelastic couplings, encircled by a concentric R_major 155 mm toroidal high-Q optical Heart ring linked by six radial evanescent small-gain bridges, flanked by the Master Light Comb Engine, 8 cm3 Fe:LiNbO3 Keeper Vault with passive PCM, and permanent digital Verifier Blade. Right panels show the full T9 Ultimate Barrel axial cutaway and the optically-gated photoconductive piezo film inset.</desc>
<rect x="0" y="0" width="960" height="646" rx="12" fill="#fffefa" stroke="#cbd5cf" stroke-width="1"/>
<defs>
<marker id="t9-arr-teal" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#186b60"/></marker>
<marker id="t9-arr-teal-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#186b60"/></marker>
<marker id="t9-arr-gold" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#8f6d10"/></marker>
<marker id="t9-arr-gold-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#8f6d10"/></marker>
<marker id="t9-arr-purple" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#6b3fa0"/></marker>
<marker id="t9-arr-purple-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#6b3fa0"/></marker>
<marker id="t9-arr-blue" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#1e4985"/></marker>
<marker id="t9-arr-blue-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#1e4985"/></marker>
<marker id="t9-arr-cyan" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#0e7490"/></marker>
<marker id="t9-arr-cyan-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#0e7490"/></marker>
<marker id="t9-arr-copper" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#b45309"/></marker>
<marker id="t9-arr-copper-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#b45309"/></marker>
<marker id="t9-arr-crimson" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#9b2226"/></marker>
<marker id="t9-arr-crimson-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#9b2226"/></marker>
<marker id="t9-arr-dim" markerWidth="8" markerHeight="8" refX="6.8" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0.5 0.8 L7.5 4 L0.5 7.2 Z" fill="#5e6f68"/></marker>
<marker id="t9-arr-dim-start" markerWidth="8" markerHeight="8" refX="1.2" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M7.5 0.8 L0.5 4 L7.5 7.2 Z" fill="#5e6f68"/></marker>
</defs>
<rect x="1" y="1" width="958" height="52" rx="11" fill="#f2f5ef"/>
<line x1="1" y1="53" x2="959" y2="53" stroke="#cbd5cf" stroke-width="1"/>
<text x="20" y="24" font-size="13.2" font-weight="800" letter-spacing="0.35" fill="#173630">CAD BLUEPRINT · ULTIMATE BARREL T9: DUAL-ORGAN CORE &amp; OPTICALLY-GATED APERTURE</text>
<text x="20" y="42" font-size="10.2" fill="#3d4d47">Optimizing Compute §10 · Toroidal Heart Ring + CVD-Diamond SAW×Waveguide Geodesic Mind (M·N) + Permanent Verifier</text>
<rect x="757.6" y="14" width="184.4" height="24" rx="5" fill="#fffefa" stroke="#186b60" stroke-width="1.1"/>
<text x="849.8" y="29.5" text-anchor="middle" font-size="9" font-weight="750" letter-spacing="0.4" fill="#186b60">CLAIM / OPEN · GATES G1–G5</text>
<rect x="18" y="64" width="518" height="564" rx="9" fill="#f7faf8" stroke="#cbd5cf" stroke-width="1.2"/>
<g stroke="#cbd5cf" stroke-width="0.5" opacity="0.42">
<line x1="42.0" y1="64.0" x2="42.0" y2="628.0"/>
<line x1="66.0" y1="64.0" x2="66.0" y2="628.0"/>
<line x1="90.0" y1="64.0" x2="90.0" y2="628.0"/>
<line x1="114.0" y1="64.0" x2="114.0" y2="628.0"/>
<line x1="138.0" y1="64.0" x2="138.0" y2="628.0"/>
<line x1="162.0" y1="64.0" x2="162.0" y2="628.0"/>
<line x1="186.0" y1="64.0" x2="186.0" y2="628.0"/>
<line x1="210.0" y1="64.0" x2="210.0" y2="628.0"/>
<line x1="234.0" y1="64.0" x2="234.0" y2="628.0"/>
<line x1="258.0" y1="64.0" x2="258.0" y2="628.0"/>
<line x1="282.0" y1="64.0" x2="282.0" y2="628.0"/>
<line x1="306.0" y1="64.0" x2="306.0" y2="628.0"/>
<line x1="330.0" y1="64.0" x2="330.0" y2="628.0"/>
<line x1="354.0" y1="64.0" x2="354.0" y2="628.0"/>
<line x1="378.0" y1="64.0" x2="378.0" y2="628.0"/>
<line x1="402.0" y1="64.0" x2="402.0" y2="628.0"/>
<line x1="426.0" y1="64.0" x2="426.0" y2="628.0"/>
<line x1="450.0" y1="64.0" x2="450.0" y2="628.0"/>
<line x1="474.0" y1="64.0" x2="474.0" y2="628.0"/>
<line x1="498.0" y1="64.0" x2="498.0" y2="628.0"/>
<line x1="522.0" y1="64.0" x2="522.0" y2="628.0"/>
<line x1="18.0" y1="88.0" x2="536.0" y2="88.0"/>
<line x1="18.0" y1="112.0" x2="536.0" y2="112.0"/>
<line x1="18.0" y1="136.0" x2="536.0" y2="136.0"/>
<line x1="18.0" y1="160.0" x2="536.0" y2="160.0"/>
<line x1="18.0" y1="184.0" x2="536.0" y2="184.0"/>
<line x1="18.0" y1="208.0" x2="536.0" y2="208.0"/>
<line x1="18.0" y1="232.0" x2="536.0" y2="232.0"/>
<line x1="18.0" y1="256.0" x2="536.0" y2="256.0"/>
<line x1="18.0" y1="280.0" x2="536.0" y2="280.0"/>
<line x1="18.0" y1="304.0" x2="536.0" y2="304.0"/>
<line x1="18.0" y1="328.0" x2="536.0" y2="328.0"/>
<line x1="18.0" y1="352.0" x2="536.0" y2="352.0"/>
<line x1="18.0" y1="376.0" x2="536.0" y2="376.0"/>
<line x1="18.0" y1="400.0" x2="536.0" y2="400.0"/>
<line x1="18.0" y1="424.0" x2="536.0" y2="424.0"/>
<line x1="18.0" y1="448.0" x2="536.0" y2="448.0"/>
<line x1="18.0" y1="472.0" x2="536.0" y2="472.0"/>
<line x1="18.0" y1="496.0" x2="536.0" y2="496.0"/>
<line x1="18.0" y1="520.0" x2="536.0" y2="520.0"/>
<line x1="18.0" y1="544.0" x2="536.0" y2="544.0"/>
<line x1="18.0" y1="568.0" x2="536.0" y2="568.0"/>
<line x1="18.0" y1="592.0" x2="536.0" y2="592.0"/>
<line x1="18.0" y1="616.0" x2="536.0" y2="616.0"/>
</g>
<text x="32" y="84" font-size="10.8" font-weight="800" fill="#173630">A · T9 PLINTH DUAL-ORGAN CORE (EQUATORIAL PLAN VIEW)</text>
<text x="32" y="99" font-size="9.0" fill="#3d4d47">Inside Ø1,240 × 550 mm plinth (free of Rev S 22.5 mm flat-slot cap)</text>
<circle cx="277.0" cy="352.0" r="168" fill="none" stroke="#cbd5cf" stroke-width="1.2" stroke-dasharray="6 4"/>
<line x1="341.1" y1="315.0" x2="384.4" y2="290.0" stroke="#0e7490" stroke-width="3.8" opacity="0.75"/>
<line x1="341.1" y1="315.0" x2="384.4" y2="290.0" stroke="#fffefa" stroke-width="1.2" stroke-dasharray="3 2"/>
<circle cx="362.7" cy="302.5" r="5.2" fill="#ecfeff" stroke="#0e7490" stroke-width="1.3"/>
<line x1="277.0" y1="278.0" x2="277.0" y2="228.0" stroke="#0e7490" stroke-width="3.8" opacity="0.75"/>
<line x1="277.0" y1="278.0" x2="277.0" y2="228.0" stroke="#fffefa" stroke-width="1.2" stroke-dasharray="3 2"/>
<circle cx="277.0" cy="253.0" r="5.2" fill="#ecfeff" stroke="#0e7490" stroke-width="1.3"/>
<line x1="212.9" y1="315.0" x2="169.6" y2="290.0" stroke="#0e7490" stroke-width="3.8" opacity="0.75"/>
<line x1="212.9" y1="315.0" x2="169.6" y2="290.0" stroke="#fffefa" stroke-width="1.2" stroke-dasharray="3 2"/>
<circle cx="191.3" cy="302.5" r="5.2" fill="#ecfeff" stroke="#0e7490" stroke-width="1.3"/>
<line x1="212.9" y1="389.0" x2="169.6" y2="414.0" stroke="#0e7490" stroke-width="3.8" opacity="0.75"/>
<line x1="212.9" y1="389.0" x2="169.6" y2="414.0" stroke="#fffefa" stroke-width="1.2" stroke-dasharray="3 2"/>
<circle cx="191.3" cy="401.5" r="5.2" fill="#ecfeff" stroke="#0e7490" stroke-width="1.3"/>
<line x1="277.0" y1="426.0" x2="277.0" y2="476.0" stroke="#0e7490" stroke-width="3.8" opacity="0.75"/>
<line x1="277.0" y1="426.0" x2="277.0" y2="476.0" stroke="#fffefa" stroke-width="1.2" stroke-dasharray="3 2"/>
<circle cx="277.0" cy="451.0" r="5.2" fill="#ecfeff" stroke="#0e7490" stroke-width="1.3"/>
<line x1="341.1" y1="389.0" x2="384.4" y2="414.0" stroke="#0e7490" stroke-width="3.8" opacity="0.75"/>
<line x1="341.1" y1="389.0" x2="384.4" y2="414.0" stroke="#fffefa" stroke-width="1.2" stroke-dasharray="3 2"/>
<circle cx="362.7" cy="401.5" r="5.2" fill="#ecfeff" stroke="#0e7490" stroke-width="1.3"/>
<circle cx="277.0" cy="352.0" r="134.0" fill="none" stroke="#186b60" stroke-width="20" opacity="0.22"/>
<circle cx="277.0" cy="352.0" r="144.0" fill="none" stroke="#186b60" stroke-width="1.8"/>
<circle cx="277.0" cy="352.0" r="124.0" fill="none" stroke="#186b60" stroke-width="1.8"/>
<circle cx="277.0" cy="352.0" r="134.0" fill="none" stroke="#186b60" stroke-width="1.3" stroke-dasharray="10 6"/>
<rect x="130" y="180" width="356" height="20" rx="4" fill="#fffefa" fill-opacity="0.94" stroke="#186b60" stroke-width="0.9"/>
<text x="308" y="193.2" text-anchor="middle" font-size="7.9" font-weight="800" fill="#186b60">TOROIDAL HIGH-Q OPTICAL HEART RING (R_maj = 155 · r_min = 18 mm · χ = 0)</text>
<circle cx="277.0" cy="352.0" r="70.0" fill="#eef4fb" stroke="#1e4985" stroke-width="2.4"/>
<circle cx="277.0" cy="352.0" r="62.0" fill="#fffefa" fill-opacity="0.5" stroke="#1e4985" stroke-width="1.1" stroke-dasharray="3 2"/>
<g stroke="#1e4985" stroke-width="0.9" opacity="0.48" fill="none">
<polygon points="302.0,352.0 289.5,330.3 264.5,330.3 252.0,352.0 264.5,373.7 289.5,373.7"/>
<polygon points="328.0,352.0 321.2,326.5 302.5,307.8 277.0,301.0 251.5,307.8 232.8,326.5 226.0,352.0 232.8,377.5 251.5,396.2 277.0,403.0 302.5,396.2 321.2,377.5"/>
<line x1="302.0" y1="352.0" x2="321.2" y2="377.5"/>
<line x1="302.0" y1="352.0" x2="328.0" y2="352.0"/>
<line x1="302.0" y1="352.0" x2="321.2" y2="326.5"/>
<line x1="289.5" y1="330.3" x2="321.2" y2="326.5"/>
<line x1="289.5" y1="330.3" x2="302.5" y2="307.8"/>
<line x1="289.5" y1="330.3" x2="277.0" y2="301.0"/>
<line x1="264.5" y1="330.3" x2="277.0" y2="301.0"/>
<line x1="264.5" y1="330.3" x2="251.5" y2="307.8"/>
<line x1="264.5" y1="330.3" x2="232.8" y2="326.5"/>
<line x1="252.0" y1="352.0" x2="232.8" y2="326.5"/>
<line x1="252.0" y1="352.0" x2="226.0" y2="352.0"/>
<line x1="252.0" y1="352.0" x2="232.8" y2="377.5"/>
<line x1="264.5" y1="373.7" x2="232.8" y2="377.5"/>
<line x1="264.5" y1="373.7" x2="251.5" y2="396.2"/>
<line x1="264.5" y1="373.7" x2="277.0" y2="403.0"/>
<line x1="289.5" y1="373.7" x2="277.0" y2="403.0"/>
<line x1="289.5" y1="373.7" x2="302.5" y2="396.2"/>
<line x1="289.5" y1="373.7" x2="321.2" y2="377.5"/>
</g>
<circle cx="277.0" cy="352.0" r="19" fill="none" stroke="#8f6d10" stroke-width="1.1" stroke-dasharray="4 3" opacity="0.72"/>
<circle cx="277.0" cy="352.0" r="34" fill="none" stroke="#8f6d10" stroke-width="1.1" stroke-dasharray="4 3" opacity="0.72"/>
<circle cx="277.0" cy="352.0" r="48" fill="none" stroke="#8f6d10" stroke-width="1.1" stroke-dasharray="4 3" opacity="0.72"/>
<line x1="335.9" y1="336.2" x2="218.1" y2="367.8" stroke="#0e7490" stroke-width="1.1" opacity="0.65"/>
<line x1="320.1" y1="308.9" x2="233.9" y2="395.1" stroke="#0e7490" stroke-width="1.1" opacity="0.65"/>
<line x1="292.8" y1="293.1" x2="261.2" y2="410.9" stroke="#0e7490" stroke-width="1.1" opacity="0.65"/>
<line x1="261.2" y1="293.1" x2="292.8" y2="410.9" stroke="#0e7490" stroke-width="1.1" opacity="0.65"/>
<line x1="233.9" y1="308.9" x2="320.1" y2="395.1" stroke="#0e7490" stroke-width="1.1" opacity="0.65"/>
<line x1="218.1" y1="336.2" x2="335.9" y2="367.8" stroke="#0e7490" stroke-width="1.1" opacity="0.65"/>
<rect x="345.2" y="347.0" width="7.6" height="10" rx="1.5" transform="rotate(-0.0 349.0 352.0)" fill="#eab308" stroke="#713f12" stroke-width="1"/>
<circle cx="347.5" cy="333.1" r="3.4" fill="#0e7490" stroke="#fffefa" stroke-width="0.9"/>
<rect x="335.6" y="311.0" width="7.6" height="10" rx="1.5" transform="rotate(-30.0 339.4 316.0)" fill="#eab308" stroke="#713f12" stroke-width="1"/>
<circle cx="328.6" cy="300.4" r="3.4" fill="#0e7490" stroke="#fffefa" stroke-width="0.9"/>
<rect x="309.2" y="284.6" width="7.6" height="10" rx="1.5" transform="rotate(-60.0 313.0 289.6)" fill="#eab308" stroke="#713f12" stroke-width="1"/>
<circle cx="295.9" cy="281.5" r="3.4" fill="#0e7490" stroke="#fffefa" stroke-width="0.9"/>
<rect x="273.2" y="275.0" width="7.6" height="10" rx="1.5" transform="rotate(-90.0 277.0 280.0)" fill="#eab308" stroke="#713f12" stroke-width="1"/>
<circle cx="258.1" cy="281.5" r="3.4" fill="#0e7490" stroke="#fffefa" stroke-width="0.9"/>
<rect x="237.2" y="284.6" width="7.6" height="10" rx="1.5" transform="rotate(-120.0 241.0 289.6)" fill="#eab308" stroke="#713f12" stroke-width="1"/>
<circle cx="225.4" cy="300.4" r="3.4" fill="#0e7490" stroke="#fffefa" stroke-width="0.9"/>
<rect x="210.8" y="311.0" width="7.6" height="10" rx="1.5" transform="rotate(-150.0 214.6 316.0)" fill="#eab308" stroke="#713f12" stroke-width="1"/>
<circle cx="206.5" cy="333.1" r="3.4" fill="#0e7490" stroke="#fffefa" stroke-width="0.9"/>
<rect x="201.2" y="347.0" width="7.6" height="10" rx="1.5" transform="rotate(-180.0 205.0 352.0)" fill="#eab308" stroke="#713f12" stroke-width="1"/>
<circle cx="206.5" cy="370.9" r="3.4" fill="#0e7490" stroke="#fffefa" stroke-width="0.9"/>
<rect x="210.8" y="383.0" width="7.6" height="10" rx="1.5" transform="rotate(-210.0 214.6 388.0)" fill="#eab308" stroke="#713f12" stroke-width="1"/>
<circle cx="225.4" cy="403.6" r="3.4" fill="#0e7490" stroke="#fffefa" stroke-width="0.9"/>
<rect x="237.2" y="409.4" width="7.6" height="10" rx="1.5" transform="rotate(-240.0 241.0 414.4)" fill="#eab308" stroke="#713f12" stroke-width="1"/>
<circle cx="258.1" cy="422.5" r="3.4" fill="#0e7490" stroke="#fffefa" stroke-width="0.9"/>
<rect x="273.2" y="419.0" width="7.6" height="10" rx="1.5" transform="rotate(-270.0 277.0 424.0)" fill="#eab308" stroke="#713f12" stroke-width="1"/>
<circle cx="295.9" cy="422.5" r="3.4" fill="#0e7490" stroke="#fffefa" stroke-width="0.9"/>
<rect x="309.2" y="409.4" width="7.6" height="10" rx="1.5" transform="rotate(-300.0 313.0 414.4)" fill="#eab308" stroke="#713f12" stroke-width="1"/>
<circle cx="328.6" cy="403.6" r="3.4" fill="#0e7490" stroke="#fffefa" stroke-width="0.9"/>
<rect x="335.6" y="383.0" width="7.6" height="10" rx="1.5" transform="rotate(-330.0 339.4 388.0)" fill="#eab308" stroke="#713f12" stroke-width="1"/>
<circle cx="347.5" cy="370.9" r="3.4" fill="#0e7490" stroke="#fffefa" stroke-width="0.9"/>
<rect x="214.0" y="330.0" width="126" height="44" rx="6" fill="#fffefa" fill-opacity="0.94" stroke="#1e4985" stroke-width="1.2"/>
<text x="277.0" y="345.0" text-anchor="middle" font-size="8.4" font-weight="800" fill="#1e4985">CVD-DIAMOND MIND</text>
<text x="277.0" y="357.0" text-anchor="middle" font-size="7.7" font-weight="700" fill="#173630">OD 150 mm · M SAW × N opt</text>
<text x="277.0" y="368.0" text-anchor="middle" font-size="7.4" fill="#5e6f68">Achiral / 2-gyroid · |ξ| &lt; 10⁻¹²</text>
<rect x="358" y="218" width="166" height="28" rx="5" fill="#ecfeff" stroke="#0e7490" stroke-width="1.1"/>
<text x="441" y="230" text-anchor="middle" font-size="8.2" font-weight="800" fill="#0e7490">6× Evanescent Tap Bridges</text>
<text x="441" y="241" text-anchor="middle" font-size="7.5" fill="#3d4d47">κ = 0.05–0.15 (Small-Gain lock)</text>
<rect x="30" y="110" width="152" height="54" rx="7" fill="#fdf6e3" stroke="#8f6d10" stroke-width="1.4"/>
<text x="106" y="127" text-anchor="middle" font-size="9.0" font-weight="800" fill="#6b5006">MASTER LIGHT COMB</text>
<text x="106" y="140" text-anchor="middle" font-size="8.0" fill="#3d4d47">160×90×55 mm enclosure</text>
<text x="106" y="153" text-anchor="middle" font-size="7.8" fill="#7c5d0a">Feeds Heart, Mind &amp; 62 pods</text>
<rect x="30" y="514" width="174" height="66" rx="7" fill="#f4eff9" stroke="#6b3fa0" stroke-width="1.5"/>
<text x="117" y="532" text-anchor="middle" font-size="9.0" font-weight="800" fill="#6b3fa0">8 cm³ KEEPER VAULT (M04)</text>
<text x="117" y="547" text-anchor="middle" font-size="8.0" fill="#3d4d47">Fe:LiNbO₃ + Passive PCM (E→E*)</text>
<text x="117" y="560" text-anchor="middle" font-size="7.8" fill="#6b3fa0">Two-color non-destructive recall</text>
<text x="117" y="572" text-anchor="middle" font-size="7.6" fill="#5e6f68">Heals barrel trunk phase drift</text>
<rect x="348" y="514" width="174" height="66" rx="7" fill="#fdeeee" stroke="#9b2226" stroke-width="1.5"/>
<text x="435" y="532" text-anchor="middle" font-size="9.0" font-weight="800" fill="#9b2226">PERMANENT VERIFIER BLADE</text>
<text x="435" y="547" text-anchor="middle" font-size="8.0" fill="#6b1d23">FPGA / ASIC · 140×12×95 mm</text>
<text x="435" y="560" text-anchor="middle" font-size="7.8" fill="#6b1d23">Compact 62-pod chord tap ONLY</text>
<text x="435" y="572" text-anchor="middle" font-size="7.6" fill="#9b2226">Tempo-1 safety + Piece-D check</text>
<g fill="none" stroke-width="2">
<path d="M88 164 V246 L166 276" stroke="#8f6d10" marker-end="url(#t9-arr-gold)"/>
<path d="M132 514 V468 L174 446" stroke="#6b3fa0" marker-end="url(#t9-arr-purple)"/>
<path d="M178 442 L138 464 V514" stroke="#6b3fa0" stroke-dasharray="4 2.5"/>
<path d="M380 448 L422 478 V512" stroke="#9b2226" marker-end="url(#t9-arr-crimson)"/>
</g>
<rect x="30" y="592" width="492" height="24" rx="4" fill="#f2f5ef"/>
<text x="276" y="607" text-anchor="middle" font-size="7.9" font-weight="700" fill="#173630">■ Gold = M GHz SAW (AlN/ScAlN)   ● Cyan = N optical waveguides   → M·N couplings (Δn = −½n³p_eff·ε)</text>
<rect x="550" y="64" width="392" height="360" rx="9" fill="#f7faf8" stroke="#cbd5cf" stroke-width="1.2"/>
<text x="564" y="84" font-size="10.8" font-weight="800" fill="#173630">B · T9 BARREL AXIAL CUTAWAY</text>
<text x="564" y="98" font-size="8.9" fill="#3d4d47">Ø920 mm chamber + 39 L quench + Ø1,240 × 550 mm plinth</text>
<rect x="624.0" y="122" width="244" height="148" rx="10" fill="#dbeafe" fill-opacity="0.72" stroke="#1e4985" stroke-width="1.4"/>
<rect x="652.0" y="132" width="188" height="128" rx="6" fill="#fffefa" stroke="#186b60" stroke-width="1.8"/>
<rect x="669.0" y="126" width="10" height="7" rx="1.5" fill="#186b60"/>
<rect x="669.0" y="259" width="10" height="7" rx="1.5" fill="#186b60"/>
<rect x="693.0" y="126" width="10" height="7" rx="1.5" fill="#186b60"/>
<rect x="693.0" y="259" width="10" height="7" rx="1.5" fill="#186b60"/>
<rect x="717.0" y="126" width="10" height="7" rx="1.5" fill="#186b60"/>
<rect x="717.0" y="259" width="10" height="7" rx="1.5" fill="#186b60"/>
<rect x="741.0" y="126" width="10" height="7" rx="1.5" fill="#186b60"/>
<rect x="741.0" y="259" width="10" height="7" rx="1.5" fill="#186b60"/>
<rect x="765.0" y="126" width="10" height="7" rx="1.5" fill="#186b60"/>
<rect x="765.0" y="259" width="10" height="7" rx="1.5" fill="#186b60"/>
<rect x="789.0" y="126" width="10" height="7" rx="1.5" fill="#186b60"/>
<rect x="789.0" y="259" width="10" height="7" rx="1.5" fill="#186b60"/>
<rect x="813.0" y="126" width="10" height="7" rx="1.5" fill="#186b60"/>
<rect x="813.0" y="259" width="10" height="7" rx="1.5" fill="#186b60"/>
<rect x="645.0" y="150" width="8" height="8" rx="1.5" fill="#186b60"/>
<rect x="839.0" y="150" width="8" height="8" rx="1.5" fill="#186b60"/>
<rect x="645.0" y="178" width="8" height="8" rx="1.5" fill="#186b60"/>
<rect x="839.0" y="178" width="8" height="8" rx="1.5" fill="#186b60"/>
<rect x="645.0" y="206" width="8" height="8" rx="1.5" fill="#186b60"/>
<rect x="839.0" y="206" width="8" height="8" rx="1.5" fill="#186b60"/>
<rect x="645.0" y="234" width="8" height="8" rx="1.5" fill="#186b60"/>
<rect x="839.0" y="234" width="8" height="8" rx="1.5" fill="#186b60"/>
<text x="746.0" y="176" text-anchor="middle" font-size="10.0" font-weight="800" fill="#173630">Ø920 × 8 mm CHAMBER</text>
<text x="746.0" y="192" text-anchor="middle" font-size="8.7" fill="#186b60">62 Tri-Field Pods (Sound+Light+EM)</text>
<text x="746.0" y="207" text-anchor="middle" font-size="8.3" fill="#1e4985">39 L / 8.2 MJ Quench Water Jacket</text>
<text x="746.0" y="222" text-anchor="middle" font-size="8.1" fill="#5e6f68">Optically-gated continuous aperture</text>
<rect x="612.0" y="274" width="268" height="16" rx="8" fill="#fed7aa" stroke="#b45309" stroke-width="1.5"/>
<text x="746.0" y="285.2" text-anchor="middle" font-size="8.3" font-weight="800" fill="#b45309">10 kV L2 ENERGY-RECAPTURE BUS TORUS</text>
<rect x="600.0" y="294" width="292" height="100" rx="8" fill="#f2f5ef" stroke="#173630" stroke-width="1.6"/>
<circle cx="746.0" cy="340" r="24" fill="#eef4fb" stroke="#1e4985" stroke-width="1.8"/>
<text x="746.0" y="343" text-anchor="middle" font-size="7.4" font-weight="800" fill="#1e4985">Geodesic</text>
<path d="M732.0 361 L722.0 394 M760.0 361 L770.0 394 M746.0 364 V394" stroke="#173630" stroke-width="1.5"/>
<circle cx="698.0" cy="340" r="9" fill="#d6ece7" stroke="#186b60" stroke-width="1.8"/>
<circle cx="794.0" cy="340" r="9" fill="#d6ece7" stroke="#186b60" stroke-width="1.8"/>
<line x1="707.0" y1="340" x2="722.0" y2="340" stroke="#0e7490" stroke-width="2.2"/>
<line x1="770.0" y1="340" x2="785.0" y2="340" stroke="#0e7490" stroke-width="2.2"/>
<rect x="612.0" y="318" width="56" height="46" rx="4" fill="#f4eff9" stroke="#6b3fa0" stroke-width="1.3"/>
<text x="640.0" y="338" text-anchor="middle" font-size="7.7" font-weight="800" fill="#6b3fa0">8 cm³</text>
<text x="640.0" y="350" text-anchor="middle" font-size="7.4" fill="#3d4d47">Vault/PCM</text>
<rect x="824.0" y="318" width="56" height="46" rx="4" fill="#fdeeee" stroke="#9b2226" stroke-width="1.3"/>
<text x="852.0" y="338" text-anchor="middle" font-size="7.7" font-weight="800" fill="#9b2226">Verifier</text>
<text x="852.0" y="350" text-anchor="middle" font-size="7.4" fill="#6b1d23">Piece D</text>
<path d="M640.0 318 V266" stroke="#6b3fa0" stroke-width="1.8" stroke-dasharray="4 2" marker-end="url(#t9-arr-purple)"/>
<path d="M852.0 318 V266" stroke="#8f6d10" stroke-width="1.8" marker-end="url(#t9-arr-gold)"/>
<rect x="622.0" y="394" width="28" height="12" rx="3" fill="#173630"/>
<rect x="732.0" y="394" width="28" height="12" rx="3" fill="#173630"/>
<rect x="842.0" y="394" width="28" height="12" rx="3" fill="#173630"/>
<text x="746.0" y="417" text-anchor="middle" font-size="8.0" font-weight="700" fill="#5e6f68">3× Load-Cell Balance Feet · Plinth Ø1,240 × 550 mm (≥ 25 mm clearances)</text>
<rect x="550" y="436" width="392" height="192" rx="9" fill="#f7faf8" stroke="#8f6d10" stroke-width="1.3"/>
<text x="564" y="456" font-size="10.4" font-weight="800" fill="#173630">C · INSET J7: OPTICALLY-GATED PIEZO FILM (~10⁵ PIXELS)</text>
<text x="564" y="470" font-size="8.7" fill="#3d4d47">1 shared AC rail + 1 projected hologram replaces 10⁵ drive wires</text>
<text x="572" y="495" font-size="7.9" font-weight="750" fill="#186b60">Lit patches launch</text>
<text x="572" y="505" font-size="7.9" font-weight="750" fill="#186b60">acoustic wave →</text>
<rect x="572" y="510" width="344" height="8" fill="#475569"/>
<rect x="572" y="518" width="344" height="22" fill="#d6ece7" stroke="#186b60" stroke-width="1.1"/>
<text x="580" y="532" font-size="8.2" font-weight="750" fill="#173630">Continuous Piezo Film</text>
<rect x="572" y="540" width="344" height="21" fill="#e2e8f0" stroke="#64748b" stroke-width="1.1"/>
<text x="580" y="553.5" font-size="8.2" font-weight="750" fill="#334155">Photoconductive Layer</text>
<rect x="572" y="561" width="344" height="12" fill="#fdf6e3" stroke="#8f6d10" stroke-width="1.1"/>
<text x="580" y="570" font-size="7.8" font-weight="800" fill="#6b5006">1 Shared Global AC Ultrasonic Rail (ITO transparent electrode)</text>
<path d="M728 604 V575" stroke="#8f6d10" stroke-width="2.8" marker-end="url(#t9-arr-gold)"/>
<rect x="715" y="540" width="26" height="21" fill="#fde047" opacity="0.88" stroke="#8f6d10" stroke-width="1"/>
<text x="728" y="553.5" text-anchor="middle" font-size="7.5" font-weight="800" fill="#713f12">ON</text>
<rect x="715" y="518" width="26" height="22" fill="#186b60" opacity="0.35"/>
<path d="M728 509 V486" stroke="#186b60" stroke-width="2" marker-end="url(#t9-arr-teal)"/>
<path d="M796 604 V575" stroke="#8f6d10" stroke-width="2.8" marker-end="url(#t9-arr-gold)"/>
<rect x="783" y="540" width="26" height="21" fill="#fde047" opacity="0.88" stroke="#8f6d10" stroke-width="1"/>
<text x="796" y="553.5" text-anchor="middle" font-size="7.5" font-weight="800" fill="#713f12">ON</text>
<rect x="783" y="518" width="26" height="22" fill="#186b60" opacity="0.35"/>
<path d="M796 509 V486" stroke="#186b60" stroke-width="2" marker-end="url(#t9-arr-teal)"/>
<path d="M864 604 V575" stroke="#8f6d10" stroke-width="2.8" marker-end="url(#t9-arr-gold)"/>
<rect x="851" y="540" width="26" height="21" fill="#fde047" opacity="0.88" stroke="#8f6d10" stroke-width="1"/>
<text x="864" y="553.5" text-anchor="middle" font-size="7.5" font-weight="800" fill="#713f12">ON</text>
<rect x="851" y="518" width="26" height="22" fill="#186b60" opacity="0.35"/>
<path d="M864 509 V486" stroke="#186b60" stroke-width="2" marker-end="url(#t9-arr-teal)"/>
<text x="762" y="553.5" text-anchor="middle" font-size="7.2" fill="#64748b">OFF</text>
<text x="830" y="553.5" text-anchor="middle" font-size="7.2" fill="#64748b">OFF</text>
<text x="746" y="618" text-anchor="middle" font-size="8.0" font-weight="750" fill="#6b5006">Projected optical control wavefront from M03 / M05 (sets local amplitude &amp; phase)</text>
</svg>
</div>
<!-- COMPUTE_SVG:T9_DUAL_ORGAN_CORE:END -->

Both the `T9` B-rep cutaway and interactive 3D viewer above now implement this full dual-organ Geodesic Mind + Toroidal Heart Ring + Permanent Verifier Blade blueprint inside the `Ø1,240 × 550 mm` plinth (`COMPUTE_HARDWARE_ARCHITECTURE_SPEC.md` §7–§8), while the entire diamond geodesic core remains strictly `Claim` / `Open` pending all five pre-registered bench measurements ([Gates `G1`–`G5`](cadence-memory.html#five-pre-registered-gates-for-the-diamond-geodesic-core-open)).

A step can be skipped once its test passes. A prototype part is replaced only when its measured test passes ([the swap rule](upgrades.html#the-swap-rule)).

## Safety by construction

The chamber writes only into a volume its own ports have measured as empty, and refuses a write that would overlap matter already present. It releases only what is in the bin, and the bin admits nothing alive. A transfer between two chambers releases the original last, after the receiver reports the object written and verified, so a failure at any step leaves it whole.

<div class="seealso">Related: <a href="architecture.html">Architecture</a> · <a href="matter-loop.html">Scan, recover and matter stores</a> · <a href="upgrades.html">Upgrades</a> · <a href="status.html">Current state</a></div>
