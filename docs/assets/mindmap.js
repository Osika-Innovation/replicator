(() => {
  'use strict';

  const rootEl = document.getElementById('mindmap-app');
  if (!rootEl) return;

  const SVG_NS = 'http://www.w3.org/2000/svg';

  const FALLBACK_SPEC = {
    "schema_version": "1.0",
    "title": "THE REPLICATOR — First-Principles Temporal-Pincer Map",
    "hub": {
      "id": "replicator",
      "label": "THE REPLICATOR",
      "eyebrow": "FIRST PRINCIPLES",
      "subtitle": "Boundary-shaped order",
      "domain": "vessel",
      "accent": "#166b60",
      "tagline": "One chamber where waves shape, lock, read, and recover matter without contact.",
      "reciprocity": {
        "write": "Boundary apertures project coordinated acoustic, optical, and electromagnetic fields into one shared volume.",
        "read": "The exact same ports and optical lines sample scattered waves and shadows to reconstruct state and verify reality."
      },
      "today": {
        "headline": "Desktop Replicator (benchtop CAD & simulation)",
        "badges": ["Derived", "Simulated", "Design decision"],
        "points": [
          "Coaxial two-zone glass stack ({{desktop.gap_mm}} mm build chamber over lower storage tube), {{desktop.envelope_mm}} mm closed, {{desktop.nominal_mass_kg}} kg.",
          "Undrilled Ø{{desktop.wafer_diameter_mm}}×{{desktop.wafer_thickness_mm}} mm {{desktop.wafer_material}} plates with {{desktop.ports_per_plate}}+{{desktop.ports_per_plate}} PZT-8 discs and {{smi.total_ommatidia}} self-mixing lasers.",
          "Zero hardware built yet; four active gates govern hardware release (Bench Gate 0, fluid S-VOL1, laser class, one-shot locking)."
        ],
        "links": [
          {"label": "Desktop Replicator", "href": "desktop-replicator.html"},
          {"label": "Architecture", "href": "architecture.html"},
          {"label": "The machine in 3D", "href": "cad-3d.html"},
          {"label": "Current state", "href": "status.html"}
        ]
      },
      "frontier": {
        "headline": "Single-shot volumetric assembly & modular platform swaps",
        "badges": ["Design decision", "Open"],
        "points": [
          "Transition from dry foam-bead calibration lifts in air to density-matched fluid volumetric shaping locked in one optical exposure.",
          "Eight swappable modules across fixed mechanical and electrical seats (Boundary, Interconnect, Compute, Memory, Rear Panels, Storage, Chassis, Metrology).",
          "Prime-Loop simulation flywheel coupling neural proposal with exact GPU physics verification."
        ],
        "links": [
          {"label": "Upgrade loop", "href": "upgrades.html"},
          {"label": "Manufacturing", "href": "manufacturing.html"},
          {"label": "Prime guide", "href": "prime.html"}
        ]
      },
      "limit": {
        "headline": "Materialisation chamber at physical energy & bit floors",
        "badges": ["Derived", "Documented", "Open"],
        "points": [
          "Parallel boundary control (~10⁵ elements) needed to place ~10²² atoms/s for macroscopic parts in minutes.",
          "For a 250 g iron reference: 1.9 MJ chemical write floor, 5.3 MJ deep release, 10 µm description in 1 cm³ crystal (~6×10¹¹ bits).",
          "Decisive physical tests (Doors D2 & D3) gate progression from grain scale to atomic precision."
        ],
        "links": [
          {"label": "The long-term machine", "href": "ultimate-replicator.html"},
          {"label": "Physics overview", "href": "physics.html"},
          {"label": "Proven in the lab", "href": "evidence.html"}
        ]
      },
      "today_badge": "{{desktop.gap_mm}} mm stack · CAD/Sim",
      "limit_badge": "~10⁵ elements · 1.9 MJ floor",
      "loops": ["sense-act", "matter-loop", "think-verify", "self-upgrade"],
      "guides": ["home", "start", "architecture", "desktop-replicator", "ultimate-replicator"]
    },
    "domains": [
      {
        "id": "boundary",
        "index": "1",
        "label": "Bidirectional Boundary",
        "subtitle": "Actuation = Sensing by Reciprocity",
        "accent": "#166b60",
        "soft": "#e7f1ec",
        "summary": "Every channel that projects fields into the work volume also reads the chamber back through the same physical boundary operator (H and H†).",
        "today_badge": "12× PZT-8 · 24× SMI",
        "limit_badge": "~10⁵ opt-gated pixels",
        "today": {
          "headline": "Two-way piezo plates + self-mixing laser ring",
          "badges": ["Derived", "Simulated"],
          "points": [
            "Acoustic plates both radiate {{desktop.comb_tones_hz}} kHz comb fields and read echoes on the same wires via {{haptic.adc_fallback_mpn}}.",
            "{{smi.total_ommatidia}} self-mixing laser diodes ({{smi.laser_wavelength_nm}} nm) sense shadows and pressure waves without cameras or holes.",
            "Passive rear baffles and undrilled wafers keep the boundary mechanically simple while calibration tracks real plate modes."
          ],
          "links": [
            {"label": "Acoustics", "href": "acoustics.html"},
            {"label": "Optics & metamaterials", "href": "optics.html"},
            {"label": "The machine in 3D", "href": "cad-3d.html"}
          ]
        },
        "frontier": {
          "headline": "2 mm water-coupled plates, fibre-fed projectors & P-1 crystals",
          "badges": ["Open", "Design decision"],
          "points": [
            "After RG-1 steel dots failed simulation (1.08× vs 1.3× needed), bare 2 mm wafers lead for liquid-coupled pressure gain.",
            "Fibre-fed rear panel projectors planned to cure acoustically shaped matter in one exposure.",
            "Multi-channel material identification fusing EM, optical reflectance, and acoustic density."
          ],
          "links": [
            {"label": "Crystals", "href": "crystals.html"},
            {"label": "Electromagnetic control", "href": "electromagnetics.html"},
            {"label": "Upgrade loop", "href": "upgrades.html"}
          ]
        },
        "limit": {
          "headline": "10⁵-element optically switched phoxonic & metasurface walls",
          "badges": ["Documented", "Derived", "Open"],
          "points": [
            "Acoustic force (2.9 mN/W air, 0.68 mN/W water) pairs with optical tweezers (10 µm to 10 nm) and metasurface wavefront control.",
            "Full Kirchhoff-Helmholtz surface control eliminates blind spots and stray traps."
          ],
          "links": [
            {"label": "The long-term machine", "href": "ultimate-replicator.html"},
            {"label": "Physics overview", "href": "physics.html"},
            {"label": "Proven in the lab", "href": "evidence.html"}
          ]
        },
        "loops": ["sense-act", "matter-loop", "think-verify"],
        "guides": ["acoustics", "optics", "electromagnetics", "crystals", "materials", "light-matter", "evidence"],
        "nodes": [
          {
            "id": "boundary-acoustic",
            "domain": "boundary",
            "label": "Acoustic / Mechanical Wave",
            "short": "Acoustic / Mechanical",
            "write_arrow": "Force, traps & comb",
            "read_arrow": "Wire echo & impedance",
            "today_badge": "{{desktop.ports_per_plate}}+{{desktop.ports_per_plate}} PZT · {{haptic.adc_fallback_mpn}}",
            "limit_badge": "2.9 mN/W · 10⁵ opt-piezo",
            "summary": "High-force mechanical waves shape 3D pressure potentials across the chamber while the same transducers sense echoes and wall reflections.",
            "reciprocity": {
              "write": "Standing and focused ultrasonic fields apply Gor'kov radiation forces (~200,000–900,000× force per watt over light) to gather and hold matter.",
              "read": "Every transducer measures voltage/current push-back on its drive wires while transmitting, capturing echoes, cluster scatter, and cavity Q."
            },
            "today": {
              "headline": "Undrilled wafers, {{desktop.ports_per_plate}}+{{desktop.ports_per_plate}} PZT-8 & 16-bit self-sensing",
              "badges": ["Design decision", "Simulated"],
              "points": [
                "Two Ø{{desktop.wafer_diameter_mm}}×{{desktop.wafer_thickness_mm}} mm wafers driven at {{desktop.comb_tones_hz}} kHz on {{haptic.bridge_rail_v}} V ({{haptic.hbridge_driver_mpn}}); sealed cassette lifts 1.9–2.4× foam bead weight.",
                "Receive switched to 16-bit {{haptic.adc_fallback_mpn}} after 1-bit ΣΔ scored {{haptic.sfdr_simulated_dbc}} dBc against the {{haptic.sfdr_gate_min_db}} dB gate; spare disc cancels {{haptic.c0_nominal_pf}} pF thermal drift.",
                "Glass bending stress limit is {{desktop.plate_bending_stress_limit_mpa}} MPa; dry foam-bead lift stays as a calibration check."
              ],
              "links": [
                {"label": "Acoustics", "href": "acoustics.html"},
                {"label": "S04 Acoustic array", "href": "subsystems.html#s04-acoustic-array"},
                {"label": "The machine in 3D", "href": "cad-3d.html"},
                {"label": "M01 Boundary stacks", "href": "upgrades.html#m01"}
              ]
            },
            "frontier": {
              "headline": "2 mm water-coupled plate, 18-port lamina & S-VOL1 fluid solve",
              "badges": ["Simulated", "Open"],
              "points": [
                "Bare 2 mm wafer yields 3.6–3.8× pressure per volt in water at 32–64 kHz after RG-1 steel-dot grating failed (1.08× vs 1.3× pass).",
                "Next-rung 18-port lamina or optically addressed tile drops into the same Ø238 mm bore-plug cartridge seat."
              ],
              "links": [
                {"label": "Crystals", "href": "crystals.html#a-thicker-wafer-is-the-lead-that-works-at-low-tones"},
                {"label": "Upgrade loop", "href": "upgrades.html#m01"}
              ]
            },
            "limit": {
              "headline": "~10⁵ optically gated acoustic pixels & time-reversal closure",
              "badges": ["Documented", "Open"],
              "points": [
                "Continuous boundary sampling across ~10⁵ optically switched elements removes stray wells and unseen faces.",
                "Grounded in Draeger & Fink time-reversal focusing, TinyLev low-voltage traps, and Zhang et al. (2025) cavity matrix control."
              ],
              "links": [
                {"label": "The long-term machine", "href": "ultimate-replicator.html"},
                {"label": "Physics overview", "href": "physics.html"},
                {"label": "Proven in the lab", "href": "evidence.html#1-shaping-sound-in-three-dimensions-and-holding-heavy-things-with-it"}
              ]
            },
            "loops": ["sense-act", "matter-loop", "think-verify"],
            "guides": ["acoustics", "subsystems"]
          },
          {
            "id": "boundary-optical",
            "domain": "boundary",
            "label": "Optical / Photonic",
            "short": "Optical / Photonic",
            "write_arrow": "One-shot lock & traps",
            "read_arrow": "SMI shadow & ∫ p dx",
            "today_badge": "{{smi.total_ommatidia}}× SMI @ {{smi.laser_wavelength_nm}} nm",
            "limit_badge": "~7×10¹⁷ modes · 19 µm cure",
            "summary": "Light carries fine spatial resolution and massive mode capacity: it probes shadows and acoustic pressure lines non-invasively today and locks 3D shapes.",
            "reciprocity": {
              "write": "Patterned light locks acoustically gathered shapes in one exposure and tweezers micro/nanoscale particles below sound's half-wavelength floor.",
              "read": "Self-mixing laser diodes detect returning phase and shadow interruptions directly on their built-in photodiodes without cameras."
            },
            "today": {
              "headline": "{{smi.total_ommatidia}} self-mixing lasers across 6 flat interior windows",
              "badges": ["Design decision", "Simulated", "Open"],
              "points": [
                "{{smi.laser_wavelength_nm}} nm diodes capped at {{smi.emitter_cap_mw}} mW (Class 1 limit {{smi.class1_limit_mw}} mW), read via {{smi.comparator_mpn}}; off in default CAD (--smi enables).",
                "Reads acoustic pressure line integrals at {{smi.lightread_coef_rad_per_pa_m}} rad/(Pa·m), tracking 0.0005 K air temp and 0.28 µm gap shifts in simulation.",
                "One-shot curing light is not yet fitted and overall laser enclosure class remains Open."
              ],
              "links": [
                {"label": "Optics & metamaterials", "href": "optics.html"},
                {"label": "S06 Optical tomography", "href": "subsystems.html#s06-optical-tomography"},
                {"label": "The machine in 3D", "href": "cad-3d.html"},
                {"label": "M05 Rear active panels", "href": "upgrades.html#m05"}
              ]
            },
            "frontier": {
              "headline": "Fibre-fed multi-lens volumetric projectors in the 6 rear bays",
              "badges": ["Design decision", "Documented", "Open"],
              "points": [
                "Six 30° flat panel slots inside the glass cylinder prevent curved-wall distortion while accepting fibre-fed volumetric cure optics.",
                "Photoacoustic surface light spots add virtual acoustic scan viewpoints without adding piezo discs."
              ],
              "links": [
                {"label": "Optics locking", "href": "optics.html#locking-the-shape-in-one-shot"},
                {"label": "Upgrade loop", "href": "upgrades.html#m05"}
              ]
            },
            "limit": {
              "headline": "8πV/3λ³ optical capacity (~7×10¹⁷ modes) & atom-tweezer arrays",
              "badges": ["Documented", "Derived"],
              "points": [
                "Volumetric photopolymerisation reached 19 µm detail in 0.6 s (Wang et al. 2026); metasurfaces form ~360,000 optical atom traps (Holman 2026).",
                "Optical tweezers (10 µm down to ~10 nm) meet acoustic transport cleanly at the crossover scale."
              ],
              "links": [
                {"label": "The long-term machine", "href": "ultimate-replicator.html"},
                {"label": "Light, fields & matter", "href": "light-matter.html"},
                {"label": "Proven in the lab", "href": "evidence.html#3-seeing-sound-with-laser-light"}
              ]
            },
            "loops": ["sense-act", "matter-loop", "think-verify"],
            "guides": ["optics", "light-matter", "evidence"]
          },
          {
            "id": "boundary-em",
            "domain": "boundary",
            "label": "Electromagnetic",
            "short": "Electromagnetic",
            "write_arrow": "Local induction & orient",
            "read_arrow": "Eddy & dielectric ID",
            "today_badge": "Bleed ≤{{em.max_bead_charge_pc}} pC · no coils",
            "limit_badge": "J×B melt · anapole p=ikT",
            "summary": "Local electric and magnetic fields handle conductive melts, particle orientation, static control, and dielectric material discrimination.",
            "reciprocity": {
              "write": "Local pulsed ring coils and electric fields orient inclusions, drive induced currents around closed conductive paths, and soften materials.",
              "read": "Pulsed EM response separates metals, dielectrics, and ceramics where airborne sound echoes alone perform near chance (9%)."
            },
            "today": {
              "headline": "No large chamber coils; static bleed & optional local placeholders",
              "badges": ["Derived", "Simulated", "Open"],
              "points": [
                "Large chamber-wide coils are ruled out (short by 10⁷–10⁹× for non-magnetic grains; 8.5×10⁻⁵ weight on steel).",
                "Grounded slightly conductive glass + {{em.chamber_ambient_rh_pct_range}}% RH keeps charge ≤ {{em.max_bead_charge_pc}} pC (vs {{em.eps_r0p5mm_image_clamp_1g_pc}} pC dry sticking).",
                "Optional CAD placeholders only: Ø{{toroidal.compact_toroid_collar_id_mm_range}} mm crucible collar and 12-arm {{toroidal.borofloat_chiral_spiral_trace_thickness_um}} µm wafer spiral."
              ],
              "links": [
                {"label": "Electromagnetic control", "href": "electromagnetics.html"},
                {"label": "S07 EM & joining", "href": "subsystems.html#s07-electromagnetics-and-consolidation"},
                {"label": "The machine in 3D", "href": "cad-3d.html"}
              ]
            },
            "frontier": {
              "headline": "Resolving charge-control tension & multi-modal material sensing",
              "badges": ["Open", "Documented"],
              "points": [
                "Investigating Shi et al. (2025) controlled-charge spacing against the ≤ {{em.max_bead_charge_pc}} pC bleed policy.",
                "Electrodynamic modelling of compact crucible ring coils for conductive residue softening and recovery."
              ],
              "links": [
                {"label": "Evidence charge note", "href": "evidence.html#1-shaping-sound-in-three-dimensions-and-holding-heavy-things-with-it"},
                {"label": "Electromagnetic control", "href": "electromagnetics.html#what-remains-open-a-small-pulsed-ring-coil-at-a-crucible"}
              ]
            },
            "limit": {
              "headline": "Containerless J×B melt shaping, toroidal pulses & anapoles",
              "badges": ["Documented", "Derived", "Open"],
              "points": [
                "0.1–0.3 T local induction shapes molten metal drops against surface tension; frequency-selective radiative heating heats chosen zones.",
                "Propagating toroidal pulses and non-radiating anapoles (p = ikT, Miroshnichenko 2015) enable sub-wavelength material signatures."
              ],
              "links": [
                {"label": "The long-term machine", "href": "ultimate-replicator.html"},
                {"label": "Physics overview", "href": "physics.html"},
                {"label": "Proven in the lab", "href": "evidence.html#5-doughnut-shaped-pulses-hidden-resonances-and-surfaces-that-light-can-rewrite"}
              ]
            },
            "loops": ["sense-act", "matter-loop"],
            "guides": ["electromagnetics"]
          },
          {
            "id": "boundary-surfaces",
            "domain": "boundary",
            "label": "Structured Surfaces & Crystals",
            "short": "Structured Surfaces",
            "write_arrow": "Wavefront & dispersion",
            "read_arrow": "Bandgaps & spectra",
            "today_badge": "Bare wafer · RG-1 killed",
            "limit_badge": "756 nm metasurface · phoxonic",
            "summary": "Geometry and periodic lattice structure compile desired wave transfer matrices directly into passive or light-rewritable matter.",
            "reciprocity": {
              "write": "Dispersive plates, phononic seats, and metasurface lattices transform few drive inputs into rich spatial wavefronts and focal patterns.",
              "read": "Scattering spectra, stop-band shifts, and modal couplings reveal surface geometry, crystal order, and acoustic leaks."
            },
            "today": {
              "headline": "Dispersive borosilicate plates, hard annulus & passive baffles",
              "badges": ["Derived", "Simulated"],
              "points": [
                "Flexural waves in {{desktop.wafer_thickness_mm}} mm Borofloat plates span ~900 to 22,000 half-wave DOF from 32–160 kHz.",
                "RG-1 steel-dot grating was killed on its pre-registered test; PX-1 phononic neck isolator (22–52 dB/link) sits derived on standby.",
                "Hard end annulus (R ≥ 0.85) holds cavity modes; Bench Gate 0 turns flood loss (R = 0.11–0.43) into a zero-hardware leak sensor."
              ],
              "links": [
                {"label": "Crystals", "href": "crystals.html"},
                {"label": "Materials & modes", "href": "materials.html"},
                {"label": "The machine in 3D", "href": "cad-3d.html"}
              ]
            },
            "frontier": {
              "headline": "P-1 sound-ordered opals, TiO₂ strips & K-1 photorefractive slabs",
              "badges": ["Documented", "Open"],
              "points": [
                "Sound annealing of 260–295 nm spheres (P-1) and nanoimprinted TiO₂ optical light-spreading strips on chamber windows.",
                "Thick 2 mm bare wafers tested for better acoustic-to-liquid impedance matching."
              ],
              "links": [
                {"label": "Crystals Rung 2", "href": "crystals.html#rung-2-crystals-of-light"},
                {"label": "From atoms to hardware", "href": "physics-to-hardware.html"}
              ]
            },
            "limit": {
              "headline": "Rewritable metasurfaces & GHz optomechanical phoxonic chips",
              "badges": ["Documented", "Claim"],
              "points": [
                "Optically addressed 756 nm metasurfaces (Fan 2026) and 100 ms laser-redrawn liquid-crystal waveguides (Ropač 2026).",
                "Unified phononic-photonic (phoxonic) lattice engineering compiles H(ω) = R(ω)[K − ω²M + iωC]⁻¹B directly in solid geometry."
              ],
              "links": [
                {"label": "The long-term machine", "href": "ultimate-replicator.html"},
                {"label": "From atoms to hardware", "href": "physics-to-hardware.html"},
                {"label": "Proven in the lab", "href": "evidence.html#9-crystals-that-steer-sound-and-light"}
              ]
            },
            "loops": ["sense-act", "self-upgrade"],
            "guides": ["crystals", "materials", "evidence"]
          }
        ]
      },
      {
        "id": "matter",
        "index": "2",
        "label": "The Matter Loop",
        "subtitle": "Stock, transport, joining & recovery",
        "accent": "#9a542e",
        "soft": "#f7ebe1",
        "summary": "Only descriptions enter from outside; neutral feedstock cycles continuously from safe storage through contactless assembly, consolidation, and clean recovery.",
        "today_badge": "Neutral grains · fluid queued",
        "limit_badge": "10²² atoms/s · 99%+ loop",
        "today": {
          "headline": "Coaxial storage bucket, dry check & physical REMOVE law",
          "badges": ["Design decision", "Simulated", "Open"],
          "points": [
            "~10.0 L lower glass bucket feeds neutral matter up through the mid-plane cassette.",
            "Dry {{haptic.first_particle}} lift is calibration-only; target process is fluid-coupled volumetric single-shot assembly (S-VOL1 queued).",
            "Fake phase-conjugate removal purged; REMOVE uses resonance poles & CPA absorption."
          ],
          "links": [
            {"label": "Manufacturing", "href": "manufacturing.html"},
            {"label": "Scan, recover & stores", "href": "matter-loop.html"},
            {"label": "The machine in 3D", "href": "cad-3d.html"}
          ]
        },
        "frontier": {
          "headline": "Buoyant fluid shaping, one-shot locking & closed mass balance",
          "badges": ["Open", "Design decision"],
          "points": [
            "S-VOL1 volumetric fluid simulation scoring 3D fill vs stray deposit under the {{desktop.plate_bending_stress_limit_mpa}} MPa wafer cap.",
            "Six-sector feedstock carousel + curved acoustic feeding + closed-loop gram accounting."
          ],
          "links": [
            {"label": "Current state gates", "href": "status.html#active-engineering-gates"},
            {"label": "M06 Lower bucket", "href": "upgrades.html#m06"}
          ]
        },
        "limit": {
          "headline": "Release-Hold-Write loop at chemical & thermodynamic floors",
          "badges": ["Derived", "Documented", "Open"],
          "points": [
            "5.3 MJ deep release energy for 250 g iron is lent, not spent (only 53 kJ–530 J lost at 99–99.99% capture); unmixing floor is ~10 µJ.",
            "Room-temperature cold welding and ~10²² atoms/s parallel volumetric writes."
          ],
          "links": [
            {"label": "The long-term machine", "href": "ultimate-replicator.html"},
            {"label": "Physics overview", "href": "physics.html"},
            {"label": "Proven in the lab", "href": "evidence.html"}
          ]
        },
        "loops": ["matter-loop", "sense-act", "self-upgrade"],
        "guides": ["manufacturing", "matter-loop", "periodic-table", "physics-to-hardware"],
        "nodes": [
          {
            "id": "matter-stock",
            "domain": "matter",
            "label": "Media & Elemental Stock",
            "short": "Media & Elemental Stock",
            "subtitle_clean": "Neutral grains & carrier media",
            "today_badge": "10 L bucket · ≤{{em.max_bead_charge_pc}} pC",
            "limit_badge": "Oxide/salt stores · 10 µJ",
            "summary": "Safe, non-volatile storage of neutral grains, droplets, density-matched carrier fluids, and stable elemental compounds.",
            "reciprocity": {
              "write": "Meters calibrated neutral feedstock and buoyancy-matched media into the active build volume.",
              "read": "Tracks remaining inventory, mass balance, optical inspection in the plinth bucket, and spectral identity."
            },
            "today": {
              "headline": "Coaxial glass storage bucket & neutral-charge policy",
              "badges": ["Design decision", "Derived"],
              "points": [
                "Lower DURAN {{desktop.glass_cylinder_id_od_mm}} mm cylinder (~10.0 L) sealed by Stack 1 bore plug with Ø6 mm fill/drain port and rim camera.",
                "Material moves strictly as neutral grains/droplets (≤ {{em.max_bead_charge_pc}} pC), never unneutralized ion beams; dry {{haptic.first_particle}} serves calibration.",
                "Fluid-assisted volumetric build targets density-matched liquid (~100–130 kg/m³ effective weight differential)."
              ],
              "links": [
                {"label": "Matter stores", "href": "matter-loop.html#the-stores-equation-library-vs-matter-pantry"},
                {"label": "S02 Storage plinth", "href": "subsystems.html#s02-storage-and-release-plinth"},
                {"label": "M06 Lower bucket", "href": "upgrades.html#m06"},
                {"label": "The machine in 3D", "href": "cad-3d.html"}
              ]
            },
            "frontier": {
              "headline": "Six-sector carousel, rim louver feed & gram accounting",
              "badges": ["Design decision", "Open"],
              "points": [
                "Multi-material six-sector feedstock carousel feeding upward through the 12 mm cassette transfer port via acoustic curved guidance.",
                "Automated mass-balance accounting in twin simulations (currently Open)."
              ],
              "links": [
                {"label": "Upgrade loop M06", "href": "upgrades.html#m06"},
                {"label": "Current state", "href": "status.html"}
              ]
            },
            "limit": {
              "headline": "Stable salt/ash/noble-gas pantry & 10 µJ unmixing floor",
              "badges": ["Derived", "Open"],
              "points": [
                "Thermodynamic minimum to unmix 250 g of mixed atoms is ~10 µJ; sorting speed is an engineering challenge, not a physics wall.",
                "Door D1 (non-spatial storage) stays strictly quarantined behind decisive mass-balance weighing tests; normal stores need no D1."
              ],
              "links": [
                {"label": "The long-term machine", "href": "ultimate-replicator.html#one-loop-release-hold-write"},
                {"label": "Periodic table & tones", "href": "periodic-table.html"},
                {"label": "Proven in the lab", "href": "evidence.html"}
              ]
            },
            "loops": ["matter-loop"],
            "guides": ["matter-loop", "periodic-table"]
          },
          {
            "id": "matter-transport",
            "domain": "matter",
            "label": "Contactless Transport",
            "short": "Contactless Transport",
            "subtitle_clean": "Potential traps & field steering",
            "today_badge": "160 kHz lift · 1.2× dry",
            "limit_badge": "Sound + optical handoff",
            "summary": "Shaped standing and travelling wave gradients suspend, translate, orient, and gather matter with zero physical manipulators.",
            "reciprocity": {
              "write": "Acoustic Gor'kov potential pockets and optical traps move bulk grains and fine inclusions along obstacle-free trajectories.",
              "read": "Forward vs backward scatter separates compressibility (γ_κ) from density (γ_ρ) — what grips well also reads clearly."
            },
            "today": {
              "headline": "Split-job harmonic comb & sealed-cassette standing traps",
              "badges": ["Simulated", "Derived"],
              "points": [
                "One 160 kHz tone lifts ~1.2× a {{haptic.first_particle}} bead in air (1.9–2.4× with sealed M1 cassette); five-tone comb ({{desktop.comb_tones_hz}} kHz) clears stray wells.",
                "Solid bead levitation in dry air would overstress the {{desktop.wafer_thickness_mm}} mm glass past {{desktop.plate_bending_stress_limit_mpa}} MPa.",
                "Coupled cluster scattering shifts field by 2–51% above 32 kHz when 2–4 beads touch."
              ],
              "links": [
                {"label": "Acoustics radiation force", "href": "acoustics.html#the-radiation-force-and-where-traps-sit"},
                {"label": "Manufacturing", "href": "manufacturing.html"},
                {"label": "The machine in 3D", "href": "cad-3d.html"}
              ]
            },
            "frontier": {
              "headline": "S-VOL1 fluid buoyancy & coupled multi-grain streaming solve",
              "badges": ["Open", "Simulated"],
              "points": [
                "Buoyancy-matched fluid cuts required holding weight 10–100× and couples glass 3,600× better, reducing wafer stress to ~0.3–1.4 MPa.",
                "Testing particle settling rate against acoustic streaming inside the closed {{desktop.glass_cylinder_id_od_mm}} mm cylinder."
              ],
              "links": [
                {"label": "Current state gate 2", "href": "status.html#active-engineering-gates"},
                {"label": "Manufacturing", "href": "manufacturing.html#volumetric-single-shot-assembly"}
              ]
            },
            "limit": {
              "headline": "Seamless acoustic-bulk to optical-atom placement",
              "badges": ["Documented", "Derived"],
              "points": [
                "Single 0.1 mm droplet already carries ~10¹⁶ atoms; sound transports millimetres-to-10 µm while optical holograms position 10 µm down to single atoms.",
                "Continuous conveyor-refilled optical lattices hold thousands of atoms (Manetsch 2025, Chiu 2025; vacuum regimes noted honestly)."
              ],
              "links": [
                {"label": "The long-term machine", "href": "ultimate-replicator.html#why-the-write-must-be-parallel"},
                {"label": "Optics trap ladder", "href": "optics.html#the-size-ladder-for-optical-traps"},
                {"label": "Proven in the lab", "href": "evidence.html#8-holding-thousands-of-single-atoms-with-light-and-joining-metal-without-heat"}
              ]
            },
            "loops": ["sense-act", "matter-loop"],
            "guides": ["acoustics", "manufacturing"]
          },
          {
            "id": "matter-join",
            "domain": "matter",
            "label": "Transformation & Joining",
            "short": "Transformation & Joining",
            "subtitle_clean": "Volumetric lock & consolidation",
            "today_badge": "Volumetric plan · recipe Open",
            "limit_badge": "Athermal & cold-weld · 10²²/s",
            "summary": "Locking arranged matter into permanent solids using parallel volumetric fields, targeted energy delivery, and athermal softening.",
            "reciprocity": {
              "write": "Patterned light exposure, targeted thermal/EM pulses, or acoustic pressure consolidate shaped matter into rigid solids.",
              "read": "Sideband ripples in steady acoustic echoes drop by ~72 dB in simulation as a liquid or slurry cures solid, confirming set."
            },
            "today": {
              "headline": "Volumetric single-shot goal; bead-by-bead & hand glue retired",
              "badges": ["Design decision", "Open"],
              "points": [
                "Manual adhesive gluing and sequential bead placement are retired; sound forms the whole 3D shape in parallel for patterned light locking.",
                "No joining or light-locking hardware is fitted in default CAD yet; active Gate 4 requires recoverable one-shot locking.",
                "Candidate shear pass bar: locked joint holds ≥10× trapping force without exceeding thermal or stress ceilings."
              ],
              "links": [
                {"label": "Manufacturing", "href": "manufacturing.html#consolidation"},
                {"label": "Current state gate 4", "href": "status.html#active-engineering-gates"},
                {"label": "The machine in 3D", "href": "cad-3d.html"}
              ]
            },
            "frontier": {
              "headline": "Combined sound-shape + light-lock & athermal softening",
              "badges": ["Documented", "Open"],
              "points": [
                "Building on Greenhall & Raeymaekers (sound+resin) and Wang et al. 2026 (0.6 s volumetric optical curing at 19 µm).",
                "Exploring acoustoplasticity, electroplasticity ({{toroidal.electroplastic_energy_reduction_vs_melt_x}}× energy savings claim), and magnetic particle orientation."
              ],
              "links": [
                {"label": "Combined-field recipe", "href": "manufacturing.html#a-candidate-combined-field-recipe"},
                {"label": "From atoms to hardware", "href": "physics-to-hardware.html"}
              ]
            },
            "limit": {
              "headline": "Room-temperature cold welding & 10²² atoms/s parallel write",
              "badges": ["Documented", "Derived", "Open"],
              "points": [
                "Whole-boundary projection sets composition and outline simultaneously; ~530 s build time for 250 g iron at 10 kW.",
                "Cold welding of nanowires (Lu 2010) and silica spheres (Guo 2024) + Door D3 pattern-seeded crystal growth."
              ],
              "links": [
                {"label": "The long-term machine", "href": "ultimate-replicator.html#appearance-time"},
                {"label": "Physics overview", "href": "physics.html"},
                {"label": "Proven in the lab", "href": "evidence.html#8-holding-thousands-of-single-atoms-with-light-and-joining-metal-without-heat"}
              ]
            },
            "loops": ["matter-loop", "self-upgrade"],
            "guides": ["manufacturing", "physics-to-hardware"]
          },
          {
            "id": "matter-recover",
            "domain": "matter",
            "label": "Unmaking & Recovery",
            "short": "Unmaking & Recovery",
            "subtitle_clean": "Tomography & resonant release",
            "today_badge": "CPA S(ω) law · {{desktop.golomb_band_khz}} kHz",
            "limit_badge": "99.8% CPA · Door D2 release",
            "summary": "Non-destructive 3D tomography verifies what exists, while coherent absorption selectively loosens bonds and returns stock to the bin.",
            "reciprocity": {
              "write": "Targeted min-singular-vector S(ω) excitations dump wave energy exclusively into target joints to release them.",
              "read": "Full scattering matrix S(f) poles, eigenvectors, and 24-ray optical shadows enforce seen-full / seen-empty / unseen honesty."
            },
            "today": {
              "headline": "Resonance-pole CPA REMOVE law & non-moving tomography",
              "badges": ["Simulated", "Derived", "Open"],
              "points": [
                "Twin and firmware enforce physical REMOVE via S(ω) singular absorption + crucible return (reversing holding traps does nothing).",
                "{{desktop.golomb_band_khz}} kHz Welch-Costas scan + optical rays resolve ~0.9 mm features; inferred interior voxels cannot pass verification unpromoted.",
                "Physical disassembly recipe in the fluid chamber remains Open."
              ],
              "links": [
                {"label": "Scan, recover & stores", "href": "matter-loop.html"},
                {"label": "S10 Metrology", "href": "subsystems.html#s10-metrology-and-calibration"},
                {"label": "The machine in 3D", "href": "cad-3d.html"}
              ]
            },
            "frontier": {
              "headline": "Reclaimable light-set chemistries & pulsed crucible breakdown",
              "badges": ["Open", "Derived"],
              "points": [
                "Ensuring one-shot photopolymer or composite parts can cleanly debond and return every gram to the storage bucket.",
                "Compact toroid collar (Ø{{toroidal.compact_toroid_collar_id_mm_range}} mm) candidate for conductive loop softening/plasma breakdown."
              ],
              "links": [
                {"label": "Recover (Dissolve)", "href": "matter-loop.html#recover-dissolve-material-specific-separation-and-reuse"},
                {"label": "Electromagnetic control", "href": "electromagnetics.html"}
              ]
            },
            "limit": {
              "headline": "99.8% coherent perfect absorption & reversible energy recapture",
              "badges": ["Documented", "Open"],
              "points": [
                "Coherent perfect absorption in complex reverberant cavities (Pichler 2019) and time-modulated media (Galiffi 2026).",
                "Door D2 coherent condensation aims to return binding energy cleanly into boundary ports rather than waste heat."
              ],
              "links": [
                {"label": "The long-term machine", "href": "ultimate-replicator.html#the-floors-derived-from-the-programmes-bounds-model"},
                {"label": "Physics overview", "href": "physics.html"},
                {"label": "Proven in the lab", "href": "evidence.html#4-soaking-up-wave-energy-completely-to-take-things-apart"}
              ]
            },
            "loops": ["matter-loop", "sense-act"],
            "guides": ["matter-loop"]
          }
        ]
      },
      {
        "id": "mind",
        "index": "3",
        "label": "The Mind",
        "subtitle": "Model, memory, safety & intent",
        "accent": "#2b5fa8",
        "soft": "#e8eef7",
        "summary": "Symmetric, contractive settling networks grounded by exact physics verifiers, machine-independent holographic memory, self-calibration, and honest language translation.",
        "today_badge": "Prime-Core J=0.363 · <{{cadence.cadence_sparse_max_kb}} kB",
        "limit_badge": "Optical wave core · 1 cm³ crystal",
        "today": {
          "headline": "Certified Prime networks, Feynman Gate & Swift/Metal twin",
          "badges": ["Simulated", "Derived"],
          "points": [
            "Prime-Edge (58.7 kB / 59.5 kB static SRAM) targets {{cadence.rp2350_settle_target_ms_range}} ms settle on controller; Prime-Core (~25.4M params) trains on Apple GPU.",
            "Exact MLX verifier (Feynman Gate) scores every candidate; no surrogate or language head is trusted without exact physics.",
            "Reciprocity calibration (A→B = B→A) and Bench Gate 0 guard against drift and flooded cassettes."
          ],
          "links": [
            {"label": "Prime guide", "href": "prime.html"},
            {"label": "Cadence & memory", "href": "cadence-memory.html"},
            {"label": "Digital twin", "href": "digital-twin.html"}
          ]
        },
        "frontier": {
          "headline": "Prime-Loop self-refinement, K-1 crystal store & silent-first speech",
          "badges": ["Simulated", "Open"],
          "points": [
            "Prime-Loop exact gradient refinement beats random search on 97% of shapes (57,600 labels in 67 s); optical twin reaches J = 0.334.",
            "K-1 Fe:LiNbO₃ crystal memory test and blind language-grounding retest (spatial prefix vs shuffled null)."
          ],
          "links": [
            {"label": "Prime flywheel", "href": "prime.html#the-loop-imagine-refine-exactly-amortise-speak"},
            {"label": "Crystals K-1", "href": "crystals.html#rung-2-crystals-of-light"}
          ]
        },
        "limit": {
          "headline": "Equilibrium wave compute, photorefractive memory & OPH closure",
          "badges": ["Documented", "Derived", "Open"],
          "points": [
            "All-optical wave networks trained via local equilibrium propagation (ΔW = η(z⁺z̄⁺ − z⁻z̄⁻)) in Sb₂S₃ phase-change media.",
            "10 µm part descriptions stored in 1 cm³ crystal (<1 ms read) under safety-by-construction interlocks."
          ],
          "links": [
            {"label": "The long-term machine", "href": "ultimate-replicator.html"},
            {"label": "Observer Patch Holography", "href": "oph.html"},
            {"label": "Proven in the lab", "href": "evidence.html#6-computing-with-waves-instead-of-chips"}
          ]
        },
        "loops": ["think-verify", "sense-act", "self-upgrade"],
        "guides": ["digital-twin", "cadence-memory", "prime", "biology", "physics", "oph", "research", "glossary"],
        "nodes": [
          {
            "id": "mind-world",
            "domain": "mind",
            "label": "Physics World Model",
            "short": "Physics World Model",
            "subtitle_clean": "Twin & certified settling core",
            "today_badge": "Prime-Core J=0.363 · MLX",
            "limit_badge": "Toroidal optical EqProp",
            "summary": "A coupled hierarchy of exact continuum physics and contractive settling neural operators that predict fields, stresses, and drives.",
            "reciprocity": {
              "write": "Hermitian-symmetric couplings (W_fb = W_fwdᴴ, ||W||₂ ≤ {{cadence.spectral_norm_max}}) settle to optimal drive chords under stress limits.",
              "read": "Reconstructs 3D chamber occupancy and material fields from boundary echo and optical measurements."
            },
            "today": {
              "headline": "Swift/Metal twin (`fieldc`) + certified MLX `Prime-Core`",
              "badges": ["Simulated", "Derived"],
              "points": [
                "Twin tiers span ms patch-sum H, BEM, and 3D FDTD; `fieldc` passes 74 tests and 11/11 CAD checks.",
                "Prime-Core (~25.4M weights, row mass 0.4836 ≤ 0.50) hits validation J = 0.36318; fast physics head screens only—Feynman Gate MLX verifier decides.",
                "GPU verifier runs 21–22× faster than CPU with 2.3×10⁻⁶ parity vs 64-bit NumPy."
              ],
              "links": [
                {"label": "Prime guide", "href": "prime.html"},
                {"label": "Digital twin", "href": "digital-twin.html"},
                {"label": "S09 Prime model", "href": "subsystems.html#s09-prime-world-model"},
                {"label": "M03 Compute core", "href": "upgrades.html#m03"}
              ]
            },
            "frontier": {
              "headline": "Prime-Loop self-improving flywheel & Sb₂S₃ photonic tensor card",
              "badges": ["Simulated", "Open"],
              "points": [
                "Prime-Loop exact gradient refinement generated 57,600 labels in 67 s, beating random search on 97% of unseen objects.",
                "Optical-hardware twin (5-bit, 0.05 rad jitter, 68% sparse) fine-tunes from J = 0.226 to 0.334; M03 Rung 2 moves to Sb₂S₃ photonic tensor card."
              ],
              "links": [
                {"label": "Prime-Loop", "href": "prime.html#the-loop-imagine-refine-exactly-amortise-speak"},
                {"label": "Upgrade loop M03", "href": "upgrades.html#m03"}
              ]
            },
            "limit": {
              "headline": "All-optical toroidal wave core & excitable soft-matter substrates",
              "badges": ["Documented", "Open", "Claim"],
              "points": [
                "Physical settling computes without clocked arithmetic using bidirectional light propagation and local equilibrium propagation.",
                "Grounded in Wright et al. (2022), Pai et al. (2023), Ashtiani et al. (2026), and OPH boundary-to-bulk observer algebras."
              ],
              "links": [
                {"label": "The long-term machine", "href": "ultimate-replicator.html"},
                {"label": "Observer Patch Holography", "href": "oph.html"},
                {"label": "Proven in the lab", "href": "evidence.html#6-computing-with-waves-instead-of-chips"}
              ]
            },
            "loops": ["think-verify", "sense-act", "self-upgrade"],
            "guides": ["prime", "digital-twin", "physics", "oph"]
          },
          {
            "id": "mind-memory",
            "domain": "mind",
            "label": "Pattern & Field Memory",
            "short": "Pattern & Field Memory",
            "subtitle_clean": "Portable equations & chord store",
            "today_badge": "<{{cadence.cadence_sparse_max_kb}} kB · HLEQ v1",
            "limit_badge": "1 cm³ crystal · 10¹² bit/cm³",
            "summary": "Chamber-independent object equations (.holo) paired with associative chord recall and high-density volume optical storage.",
            "reciprocity": {
              "write": "Compiles portable holographic equations (`holo-eq/0.2`) through current chamber calibration (`body-response/0.2`) into `.fcode` frames.",
              "read": "Associative chord memory recalls known wave patterns in one settle, strictly tagging recalled data as inferred until sensors verify."
            },
            "today": {
              "headline": "Factored `.holo` equations & <{{cadence.cadence_sparse_max_kb}} kB sparse controller weights",
              "badges": ["Simulated", "Derived", "Open"],
              "points": [
                "Factored material × shape `.holo` equations compile within 1% across 12- and 36-port simulated chambers (shrinking files >100×).",
                "Sparse 8-bit Prime-Edge fits in 58.7 kB working RAM (59.5 kB static SRAM on RP2350B), though solid-plate speckle accuracy (0.24–0.39) misses the 0.90 target.",
                "Compiled `.pattern` chords act strictly as per-chamber cache; `.holo` is canonical."
              ],
              "links": [
                {"label": "Cadence & memory", "href": "cadence-memory.html#chord-memory"},
                {"label": "File contracts", "href": "compute-control.html#one-contract-files-verbs-and-the-machine-interface"},
                {"label": "M04 Pattern memory", "href": "upgrades.html#m04"}
              ]
            },
            "frontier": {
              "headline": "Resolving speckle compression & K-1 LiNbO₃ crystal bay",
              "badges": ["Documented", "Open"],
              "points": [
                "Ruling between smaller Prime-Edge scope vs M.2 FPGA/core offload for dense solid-plate echo maps.",
                "K-1 angle-multiplexed Fe:LiNbO₃ crystal (~100 kbit/page, 500–1,600 pages/cm³, doubly doped non-destructive read) entering plinth memory bay."
              ],
              "links": [
                {"label": "Crystals K-1", "href": "crystals.html#k-1-a-light-written-crystal-that-stores-drive-patterns"},
                {"label": "Upgrade loop M04", "href": "upgrades.html#m04"}
              ]
            },
            "limit": {
              "headline": "1 cm³ volume hologram (10 µm resolution) & Sb₂S₃ weight memory",
              "badges": ["Derived", "Documented", "Claim"],
              "points": [
                "10 µm volumetric description (~6.35×10¹¹ bits for 250 g iron) fits 1 cm³ of crystal and reads in <1 ms; atom-exact 10²⁶ bits is ruled out by physics.",
                "Non-volatile Sb₂S₃/Sb₂Se₃ phase-change films (Δn ≈ 0.6–0.8, Delaney 2020) and petabit-scale 3D optical disks (Zhao 2024)."
              ],
              "links": [
                {"label": "The long-term machine", "href": "ultimate-replicator.html#the-floors-derived-from-the-programmes-bounds-model"},
                {"label": "Cadence substrate ladder", "href": "cadence-memory.html#long-term-direction-the-substrate-ladder"},
                {"label": "Proven in the lab", "href": "evidence.html#7-storing-data-as-holograms-inside-a-crystal"}
              ]
            },
            "loops": ["think-verify"],
            "guides": ["cadence-memory", "compute-control"]
          },
          {
            "id": "mind-calibration",
            "domain": "mind",
            "label": "Self-Calibration & Safety",
            "short": "Self-Calibration & Safety",
            "subtitle_clean": "Reciprocity sweeps & interlocks",
            "today_badge": "Gate 0 · 78-pair A↔B · 452 tests",
            "limit_badge": "Safety by construction",
            "summary": "Continuous empty-chamber probing, acoustic reciprocity checks, and hardware interlocks ensure the model matches reality before any field acts.",
            "reciprocity": {
              "write": "Pings low-level LISTEN probes (-60 dB) and 156–164 kHz sweeps after every lift or 0.1 K drift.",
              "read": "Detects A→B ≠ B→A airflow (>10%), cassette flooding (R < 0.50), and temperature shift without external test rigs."
            },
            "today": {
              "headline": "In-chamber reciprocity calibration, Bench Gate 0 & hardware interlock",
              "badges": ["Derived", "Simulated", "Open"],
              "points": [
                "Reciprocity halves full-matrix measurements (78 vs 144 pairs); removable 1–2 mm spheres replace disposable coupons.",
                "Bench Gate 0 firmware checks R ≥ 0.85 and latches off on flooded cassette (R = 0.11–0.43 < 0.50); 452 workstation tests pass, not yet on board.",
                "Hardware switch on spine cuts bridge & laser supply when head rises; tolerances ±{{desktop.air_temp_tolerance_k}} K, ±{{desktop.calibration_phase_tol_deg}}°, ±{{desktop.calibration_gain_tol_pct}}%."
              ],
              "links": [
                {"label": "S10 Metrology", "href": "subsystems.html#s10-metrology-and-calibration"},
                {"label": "S11 Thermal & safety", "href": "subsystems.html#s11-thermal-and-safety"},
                {"label": "Ideas from biology", "href": "biology.html"},
                {"label": "M08 Metrology", "href": "upgrades.html#m08"}
              ]
            },
            "frontier": {
              "headline": "Live optical+echo boundary adapter & physical parameter identification",
              "badges": ["Simulated", "Open"],
              "points": [
                "Tiny live adapter recalibrates boundary conditions in real time using 24 laser rays + 343-point sweeps without overwriting core world knowledge.",
                "Pre-registered `BNC_TUBE_GATE` determinism tests and held-out physics verification gate all self-rewriting model weights."
              ],
              "links": [
                {"label": "Current state", "href": "status.html#active-engineering-gates"},
                {"label": "Prime checks", "href": "prime.html#what-prime-takes-from-cadence-and-what-it-adds"}
              ]
            },
            "limit": {
              "headline": "Safety by construction & biologically optimal active sensing",
              "badges": ["Derived", "Documented", "Open"],
              "points": [
                "Writes strictly into measured-empty volume, refuses overlapping matter, excludes living material from release, and commits transfers receiver-verified.",
                "Active-inference echo steering inspired by biosonar (bats/dolphins) and compound eyes."
              ],
              "links": [
                {"label": "The long-term machine", "href": "ultimate-replicator.html#safety-by-construction"},
                {"label": "Physics overview", "href": "physics.html"},
                {"label": "Proven in the lab", "href": "evidence.html#2-focusing-sound-with-a-few-discs-on-a-plain-glass-plate-and-listening-with-the-same-discs"}
              ]
            },
            "loops": ["sense-act", "think-verify", "self-upgrade"],
            "guides": ["biology", "subsystems", "status"]
          },
          {
            "id": "mind-intent",
            "domain": "mind",
            "label": "Human Intent <-> Language",
            "short": "Human Intent <-> Language",
            "subtitle_clean": "Silent physics -> grounded words",
            "today_badge": "Truth ledger · blind exam queued",
            "limit_badge": "Lossless intent->field",
            "summary": "Physical reasoning settles silently in geometric wave space first; frozen language layers translate human intent in and verified explanations out.",
            "reciprocity": {
              "write": "Maps human specifications and natural language prompts into bounded 3D shape programs and verifiable `.holo` goals.",
              "read": "Translates settled latent physical states, stress margins, and epistemic labels into auditable language without hallucinating."
            },
            "today": {
              "headline": "Shared handbook truth ledger & frozen-LLM bridge test",
              "badges": ["Derived", "Simulated", "Open"],
              "points": [
                "Handbook enforces 7 honest epistemic labels, machine-checked constants (`canon.json`), and clean public scope across `catalog.json` & `llms-full.txt`.",
                "Prime-Core pairs frozen Qwen3-0.6B text codec with shape & drive codecs in one 8×8×8 latent.",
                "First Prime-Workspace rotation adapter tied the shuffled null (0.812 pass/fail) and was retired; spatial-prefix retest is queued."
              ],
              "links": [
                {"label": "Prime language bridge", "href": "prime.html#the-first-language-test-failed-and-what-that-taught"},
                {"label": "Glossary", "href": "glossary.html"},
                {"label": "Research library", "href": "research.html"},
                {"label": "For agents", "href": "agents.html"}
              ]
            },
            "frontier": {
              "headline": "Silent non-verbal settling first, blind prefix translation second",
              "badges": ["Documented", "Open"],
              "points": [
                "Modelled on Fedorenko et al. (2024): keep spatial/physics core strictly separate from frozen language circuits.",
                "Must beat vanilla LLM, ungrounded map, and shuffled-pairs nulls on counterfactual stress exams before adoption."
              ],
              "links": [
                {"label": "Brain-inspired plan", "href": "cadence-memory.html#how-prime-borrows-from-the-human-brain-silent-imagination-first-words-second"},
                {"label": "Evidence section 10", "href": "evidence.html#10-how-brains-think-and-the-models-that-copy-them"}
              ]
            },
            "limit": {
              "headline": "Verified human-machine dialogue anchored to physical truth",
              "badges": ["Open", "Design decision"],
              "points": [
                "Human intent flows smoothly into certified field programs while every system utterance carries traceable physics margins and uncertainty bounds."
              ],
              "links": [
                {"label": "The long-term machine", "href": "ultimate-replicator.html"},
                {"label": "Physics overview", "href": "physics.html"},
                {"label": "Proven in the lab", "href": "evidence.html#10-how-brains-think-and-the-models-that-copy-them"}
              ]
            },
            "loops": ["think-verify"],
            "guides": ["prime", "glossary", "research"]
          }
        ]
      },
      {
        "id": "routing",
        "index": "4",
        "label": "Routing & Coherence",
        "subtitle": "Phase, signal path & thermal order",
        "accent": "#a1463a",
        "soft": "#f7e9e6",
        "summary": "Shared timing locks, lossless signal transport from compute to boundary, and thermal stability keep interfering fields coherent across the entire chamber.",
        "today_badge": "{{clock.xin_hz}} MHz · Copper · 24–29 W",
        "limit_badge": "0-cable optics · 8.2 MJ dump",
        "today": {
          "headline": "Shared 12 MHz clock, copper service loop & thermal stratification",
          "badges": ["Derived", "Simulated", "Open"],
          "points": [
            "One {{clock.xin_hz}} MHz oscillator drives {{clock.mcu_count_full_machine}} MCUs at {{clock.sys_clk_hz}} MHz ({{clock.pio_tick_ns}} ns step, ≤{{clock.sync_skew_max_ns}} ns skew) with software ring-length thermal tracking.",
            "Rung 1 flexible copper loop & rim pogo pins connect backplane and local head boards ({{clock.spinal_bus_mbps_range}} Mbit/s delta bus).",
            "Thermal inversion goal keeps ceiling warmer than floor; plinth leak currently +0.61 K / +0.18 K vs 0.05 K target (Open)."
          ],
          "links": [
            {"label": "Compute, sensing & control", "href": "compute-control.html"},
            {"label": "Subsystems & ICD", "href": "subsystems.html#interface-control-matrix"},
            {"label": "The machine in 3D", "href": "cad-3d.html"}
          ]
        },
        "frontier": {
          "headline": "Photonic fibre-optic bundles & plinth thermal isolation",
          "badges": ["Design decision", "Open"],
          "points": [
            "M02 Rung 2 shifts spine routing from copper to multi-core / photonic-crystal fibre bundles carrying optical clock, pages, and telemetry.",
            "Designing plinth thermal break compatible with rim gap pads and wiring temperature ring scheduler on hardware."
          ],
          "links": [
            {"label": "Zero-cables ladder", "href": "upgrades.html#the-zero-cables-ladder-m02"},
            {"label": "Desktop Replicator heat", "href": "desktop-replicator.html#heat"}
          ]
        },
        "limit": {
          "headline": "Cable-free optical waveguides, ns settling & energy recovery",
          "badges": ["Derived", "Documented", "Claim"],
          "points": [
            "M02 Rung 3 replaces all electrical spine cables with integrated optical waveguides and free-space micro-optical relays.",
            "Landauer information floor (~7 µJ) is tiny; fault heat dump (39 L / 8.2 MJ) and wave/TPV energy recapture bound industrial scale."
          ],
          "links": [
            {"label": "The long-term machine", "href": "ultimate-replicator.html"},
            {"label": "Physics overview", "href": "physics.html"},
            {"label": "Proven in the lab", "href": "evidence.html"}
          ]
        },
        "loops": ["sense-act", "think-verify", "self-upgrade"],
        "guides": ["compute-control", "subsystems"],
        "nodes": [
          {
            "id": "routing-timing",
            "domain": "routing",
            "label": "Shared Phase & Timing",
            "short": "Shared Phase & Timing",
            "subtitle_clean": "Common clock & drift phase lock",
            "today_badge": "{{clock.xin_hz}} MHz · ±{{clock.ring_lock_range_ticks}} ticks",
            "limit_badge": "ns phase lock · 7 µJ floor",
            "summary": "A single deterministic time base and drift-tracking phase lock keep every boundary channel interfering coherently.",
            "reciprocity": {
              "write": "Distributes phase-locked frame sync and sub-degree drive steps across all boundary plates.",
              "read": "Timestamps burst captures and locks receive demodulation identically across every port without per-board crystal drift."
            },
            "today": {
              "headline": "{{clock.xin_hz}} MHz master clock & brake-free ring-length thermal lock",
              "badges": ["Derived", "Simulated"],
              "points": [
                "{{clock.sys_clk_hz}} MHz PIO clock gives {{clock.pio_tick_ns}} ns step ({{clock.pio_tick_phase_deg_at_160khz}}° at 160 kHz) with ≤{{clock.sync_skew_max_ns}} ns skew across {{clock.pcb_count}} boards.",
                "Fixed hard-stop gap tracks air temp drift by adjusting the {{clock.ring_lock_n_ref_ticks}}-tick ring ±{{clock.ring_lock_range_ticks}} ticks (±3 K + ±0.5 mm seat, 0.063 K/2 steps).",
                "Workstation 0.9 K ramp test achieves 0.037 K worst tracking error vs 0.899 K unlocked; board integration Open."
              ],
              "links": [
                {"label": "Clock & timing", "href": "compute-control.html#clock-and-timing"},
                {"label": "S05 Gap lock", "href": "subsystems.html#s05-gap-actuator-and-resonance-lock"},
                {"label": "S08 Control", "href": "subsystems.html#s08-control-and-firmware"},
                {"label": "The machine in 3D", "href": "cad-3d.html"}
              ]
            },
            "frontier": {
              "headline": "21-entry scheduler firmware & optical clock distribution",
              "badges": ["Open", "Design decision"],
              "points": [
                "Rebuilding scheduler tables and lock-in references for variable ring lengths and bringing firmware onto real boards.",
                "Migrating shared timing reference onto optical pulses carried through spine fibre bundles."
              ],
              "links": [
                {"label": "S05 open items", "href": "subsystems.html#s05-gap-actuator-and-resonance-lock"},
                {"label": "Upgrade loop M02", "href": "upgrades.html#m02"}
              ]
            },
            "limit": {
              "headline": "Nanosecond global optical coherence & Landauer limit",
              "badges": ["Derived", "Open"],
              "points": [
                "Field propagation across the chamber settles in nanoseconds once coherent optical phases are locked across ~10⁵ boundary nodes.",
                "Landauer erasure floor (~7 µJ for 250 g) confirms timing and state updates impose negligible thermodynamic cost."
              ],
              "links": [
                {"label": "The long-term machine", "href": "ultimate-replicator.html#appearance-time"},
                {"label": "Physics overview", "href": "physics.html"},
                {"label": "Proven in the lab", "href": "evidence.html"}
              ]
            },
            "loops": ["sense-act", "think-verify"],
            "guides": ["compute-control", "subsystems"]
          },
          {
            "id": "routing-wavefront",
            "domain": "routing",
            "label": "Wavefront & Signal Path",
            "short": "Wavefront & Signal Path",
            "subtitle_clean": "Edge deltas & zero-cable optics",
            "today_badge": "Copper · {{clock.spinal_bus_mbps_range}} Mbit/s",
            "limit_badge": "Fibre -> 0-cable waveguides",
            "summary": "Carries commands outward and edge-compressed measurement deltas inward along an upgradeable interconnect hierarchy.",
            "reciprocity": {
              "write": "Delivers high-integrity drive frames and holographic pages from compute bays to active boundary surfaces.",
              "read": "Processes raw waveforms locally at the wafer (≤{{haptic.max_trace_cap_pf}} pF trace) and transmits only compact deviations back."
            },
            "today": {
              "headline": "Copper service loop, rim pogo pins & invariant `MachineBackend`",
              "badges": ["Derived", "Simulated"],
              "points": [
                "Flexible copper service loop in the right spine corner + spring pogo pins on cartridge rims remove manual cable plugging.",
                "{{clock.spinal_bus_mbps_range}} Mbit/s differential bus carries delta telemetry; local head boards keep parasitic capacitance ≤{{haptic.max_trace_cap_pf}} pF.",
                "`MachineBackend` (`describe`, `calibrate`, `play`, `listen`) guarantees byte-exact `.fcode` parity between twin and hardware."
              ],
              "links": [
                {"label": "The bus & MachineBackend", "href": "compute-control.html#the-bus"},
                {"label": "ICD contracts", "href": "subsystems.html#interface-control-matrix"},
                {"label": "M02 Interconnect", "href": "upgrades.html#m02"},
                {"label": "The machine in 3D", "href": "cad-3d.html"}
              ]
            },
            "frontier": {
              "headline": "Photonic fibre-optic bundles carrying ~480k spatial modes",
              "badges": ["Design decision", "Open"],
              "points": [
                "M02 Rung 2 swaps copper data lines for photonic-crystal or multi-core optical fibre bundles inside the same spine channel.",
                "A 1 mm core multimode fibre (~480,000 modes at 500 nm) links plinth optical stores to plates; bend & connector link budget Open."
              ],
              "links": [
                {"label": "Zero-cables ladder", "href": "upgrades.html#the-zero-cables-ladder-m02"},
                {"label": "Cadence link analysis", "href": "cadence-memory.html#long-term-direction-the-substrate-ladder"}
              ]
            },
            "limit": {
              "headline": "Zero-cables optical waveguides & free-space micro-relays",
              "badges": ["Claim", "Open"],
              "points": [
                "M02 Rung 3 eliminates all electrical cables in favour of integrated photonic waveguide chips and free-space optical bridges.",
                "Hologram pages and phase-conjugated wavefronts route directly between memory crystals and boundary apertures."
              ],
              "links": [
                {"label": "The long-term machine", "href": "ultimate-replicator.html#the-bridge-from-the-desktop-replicator"},
                {"label": "Upgrade loop M02", "href": "upgrades.html#the-zero-cables-ladder-m02"},
                {"label": "Proven in the lab", "href": "evidence.html#6-computing-with-waves-instead-of-chips"}
              ]
            },
            "loops": ["sense-act", "think-verify", "self-upgrade"],
            "guides": ["compute-control", "subsystems", "upgrades"]
          },
          {
            "id": "routing-energy",
            "domain": "routing",
            "label": "Energy & Thermal Flow",
            "short": "Energy & Thermal Flow",
            "subtitle_clean": "Power rail, stratification & sink",
            "today_badge": "{{haptic.bridge_rail_v}} V · 24–29 W · +0.67 K cap",
            "limit_badge": "8.2 MJ dump · CPA/TPV return",
            "summary": "Delivers clean power to wave actuators, preserves calm thermally stratified chamber gas, and safely absorbs or recovers process energy.",
            "reciprocity": {
              "write": "Supplies regulated electrical/optical power into fields and targeted heating/consolidation steps.",
              "read": "Monitors thermal inversion gradients, current limits, and recovered wave/heat returns to protect coherence."
            },
            "today": {
              "headline": "USB-C {{haptic.bridge_rail_v}} V rail, rear-tower cooling & inversion rule",
              "badges": ["Derived", "Open"],
              "points": [
                "23.8–29.3 W peak electrical load; brake-free hard stops hold head at 0 W (~4.3 W heat saved); rear louvres exhaust cooling air outside chamber.",
                "Floor must never exceed ceiling temperature (Rayleigh-Bénard rule): model yields +0.67 K ceiling margin, but plinth leaks +0.61 K bottom / +0.18 K floor vs 0.05 K goal (Open).",
                "Power loss shorts servo windings so head sinks safely at ~55 mm/s (<75 N pinch limit)."
              ],
              "links": [
                {"label": "Desktop Replicator heat", "href": "desktop-replicator.html#heat"},
                {"label": "S11 Thermal & safety", "href": "subsystems.html#s11-thermal-and-safety"},
                {"label": "Four flow budgets", "href": "architecture.html#four-flows-and-their-budgets"},
                {"label": "The machine in 3D", "href": "cad-3d.html"}
              ]
            },
            "frontier": {
              "headline": "Plinth thermal break & fluid-process thermal budget",
              "badges": ["Open"],
              "points": [
                "Inserting a thermal break between plinth and lower wafer socket while preserving rim pogo-pin and gap-pad geometry.",
                "Validating fluid-volume thermal convection and curing energy dissipation in S-VOL1."
              ],
              "links": [
                {"label": "Current state thermal", "href": "status.html#state-at-a-glance"},
                {"label": "S11 Thermal & safety", "href": "subsystems.html#s11-thermal-and-safety"}
              ]
            },
            "limit": {
              "headline": "Fault-rated water heat sink (8.2 MJ) & lent-energy recapture",
              "badges": ["Derived", "Documented", "Open"],
              "points": [
                "39 L water ring absorbs full 5.3 MJ fault dissipation; build rate is governed by power loop capacity (~530 s at 10 kW for 250 g iron).",
                "Candidate recapture: piezo mechanical recovery, CPA field absorption, rectennas, and TPV (~40% documented at 2,400 °C, LaPotin 2022)."
              ],
              "links": [
                {"label": "The long-term machine", "href": "ultimate-replicator.html#the-floors-derived-from-the-programmes-bounds-model"},
                {"label": "Physics overview", "href": "physics.html"},
                {"label": "Proven in the lab", "href": "evidence.html#4-soaking-up-wave-energy-completely-to-take-things-apart"}
              ]
            },
            "loops": ["sense-act", "matter-loop"],
            "guides": ["desktop-replicator", "architecture", "subsystems"]
          }
        ]
      },
      {
        "id": "vessel",
        "index": "5",
        "label": "Vessel & Recursion",
        "subtitle": "Datums, evolution & self-building",
        "accent": "#445863",
        "soft": "#e9eff2",
        "summary": "An enduring coaxial vessel geometry with fixed mechanical and software interfaces, evolving module by module until the chamber fabricates its own upgrades.",
        "today_badge": "Rev S stack · M01–M08",
        "limit_badge": "Scale ratios · self-upgrading",
        "today": {
          "headline": "Coaxial Rev S tower & 8 fixed-seat modules",
          "badges": ["Derived", "Design decision"],
          "points": [
            "Build cylinder, hand-removable mid-plane cassette, and lower storage bucket share one coaxial axis ({{desktop.envelope_mm}} mm, {{desktop.nominal_mass_kg}} kg).",
            "Eight replaceable modules track Rung 1 -> 2 -> 3 honestly with zero Measured claims until hardware is bought and tested.",
            "Digital twin checks geometry closure & STEP match (11/11 gates)."
          ],
          "links": [
            {"label": "The machine in 3D", "href": "cad-3d.html"},
            {"label": "Upgrade loop", "href": "upgrades.html"},
            {"label": "Desktop Replicator", "href": "desktop-replicator.html"}
          ]
        },
        "frontier": {
          "headline": "Bore tolerance fix, tagged module CAD & first self-made part",
          "badges": ["Open", "Design decision"],
          "points": [
            "Resolving glass bore tolerance vs O-ring compression and laser panel clearances, plus designing the 12 mm transfer gate.",
            "Enforcing the Swap Rule: replace a module only when a before-and-after task benchmark improves."
          ],
          "links": [
            {"label": "Swap rule", "href": "upgrades.html#the-swap-rule"},
            {"label": "Current state", "href": "status.html"}
          ]
        },
        "limit": {
          "headline": "Scale-invariant vessel ratios & recursive self-fabrication",
          "badges": ["Derived", "Open"],
          "points": [
            "Dimensionless ratios (width/gap, spacing/λ, port/area) bridge benchtop chambers to large materialisation systems.",
            "Five-step bridge scales from mm grains -> µm liquid cells -> crystal bricks -> atom arrays -> full materialisation."
          ],
          "links": [
            {"label": "The long-term machine", "href": "ultimate-replicator.html#the-bridge-from-the-desktop-replicator"},
            {"label": "From atoms to hardware", "href": "physics-to-hardware.html"},
            {"label": "Proven in the lab", "href": "evidence.html"}
          ]
        },
        "loops": ["self-upgrade", "matter-loop"],
        "guides": ["home", "start", "map", "architecture", "desktop-replicator", "cad-3d", "upgrades", "ultimate-replicator", "status", "insights", "agents"],
        "nodes": [
          {
            "id": "vessel-chamber",
            "domain": "vessel",
            "label": "Chamber & Fixed Datums",
            "short": "Chamber & Fixed Datums",
            "subtitle_clean": "Coaxial zones & fixed datums",
            "today_badge": "Rev S · {{desktop.glass_cylinder_id_od_mm}} mm · {{desktop.lift_stroke_mm}} mm lift",
            "limit_badge": "Ratio-invariant 2-zone stack",
            "summary": "The coaxial cylindrical containment, hard mechanical stops, and shared coordinate frame that stay invariant as active internals evolve.",
            "reciprocity": {
              "write": "Holds plate spacing, rear panel alignment, and boundary symmetry fixed against external draughts and vibration.",
              "read": "Provides stable optical/acoustic reference walls and lifts cleanly ({{desktop.lift_stroke_mm}} mm stroke) for inspection and part removal."
            },
            "today": {
              "headline": "Rev S coaxial stack: build tube, mid-plane cassette & plinth",
              "badges": ["Derived", "Design decision", "Open"],
              "points": [
                "Upper DURAN {{desktop.glass_cylinder_id_od_mm}} mm tube lifts {{desktop.lift_stroke_mm}} mm ({{desktop.lift_moving_mass_kg}} kg moving) and rests on 240.00 mm hard stops at 0 W during jobs.",
                "Drop-in mid-plane M1 cassette seals acoustic cavity while keeping a 12 mm transfer port (0.25% end area) to the lower bucket.",
                "Open fit checks: glass bore catalogue tolerance (±2.15 mm radius) vs plug O-rings and −0.4 mm laser clearance."
              ],
              "links": [
                {"label": "Desktop Replicator", "href": "desktop-replicator.html#the-enclosure"},
                {"label": "The machine in 3D", "href": "cad-3d.html"},
                {"label": "Architecture three zones", "href": "architecture.html#three-zones"},
                {"label": "M07 Chassis & spine", "href": "upgrades.html#m07"}
              ]
            },
            "frontier": {
              "headline": "Transfer gate mechanism, fluid seals & tagged module manifest",
              "badges": ["Open"],
              "points": [
                "Mechanical actuation for the cassette transfer port and liquid seal compliance against the 20 N hard-stop seating margin.",
                "Acoustic finite-element validation of the full stacked bucket + mid-plane cassette geometry."
              ],
              "links": [
                {"label": "What the model does not settle", "href": "cad-3d.html#what-the-model-does-not-settle"},
                {"label": "S01 Chamber & stack", "href": "subsystems.html#s01-chamber-and-stack-topology"}
              ]
            },
            "limit": {
              "headline": "Scale-invariant two-zone topology across chamber sizes",
              "badges": ["Derived", "Open"],
              "points": [
                "Aspect ratios, port-to-wavelength spacing, and coaxial storage-under-build topology carry smoothly from desktop to freestanding and industrial scales.",
                "Comparing 62-port barrel vs 12-port three-field icosahedral shell geometry at full scale."
              ],
              "links": [
                {"label": "The long-term machine", "href": "ultimate-replicator.html"},
                {"label": "Architecture comparison", "href": "architecture.html#long-term-architecture-and-the-desktop-replicator"},
                {"label": "Start here", "href": "start.html"}
              ]
            },
            "loops": ["matter-loop", "self-upgrade"],
            "guides": ["architecture", "desktop-replicator", "cad-3d"]
          },
          {
            "id": "vessel-evolution",
            "domain": "vessel",
            "label": "Modular Evolution",
            "short": "Modular Evolution",
            "subtitle_clean": "Fixed seats & gated swaps",
            "today_badge": "8 modules · 4 active gates",
            "limit_badge": "Acyclic capability graph",
            "summary": "Every subsystem evolves independently across fixed interface boundaries, gated strictly by objective pre-registered verification.",
            "reciprocity": {
              "write": "Replaces the bottleneck subsystem inside an unchanged seat and electrical/optical contract.",
              "read": "Measures identical before-and-after task performance and enforces epistemic tags so aspirations never pose as bench truth."
            },
            "today": {
              "headline": "M01–M08 swap platform, shared canon & 5 purchase prerequisites",
              "badges": ["Design decision", "Derived"],
              "points": [
                "Eight swappable modules across Rev S, each documented across Rung 1 (Today), Rung 2 (Next), and Rung 3 (Target) with honest epistemic badges.",
                "Automated checks (`check_canon.py`, `check_docs.py`, `hub.py insights`) bind prose, CAD, firmware, and twin to one truth table.",
                "Four active gates + five release conditions block any hardware purchase."
              ],
              "links": [
                {"label": "Upgrade loop", "href": "upgrades.html"},
                {"label": "Current state", "href": "status.html"},
                {"label": "For agents", "href": "agents.html"},
                {"label": "The machine in 3D", "href": "cad-3d.html"}
              ]
            },
            "frontier": {
              "headline": "Enforcing the Swap Rule & automated design search",
              "badges": ["Design decision", "Open"],
              "points": [
                "Spending workstation/GPU search hours to eliminate parts and manual calibration before committing physical hardware.",
                "Resolving acyclic upgrade dependencies across boundary stacks, optical routing, and photonic compute."
              ],
              "links": [
                {"label": "The swap rule", "href": "upgrades.html#the-swap-rule"},
                {"label": "Digital twin", "href": "digital-twin.html"}
              ]
            },
            "limit": {
              "headline": "Continuous cross-generation compatibility via `.holo` & fixed seats",
              "badges": ["Derived", "Open"],
              "points": [
                "Machine-independent `.holo` object descriptions remain playable as chambers scale from 12 transducers to 10⁵ optical pixels.",
                "Zero-cable photonic interfaces turn module upgrades into snap-in optical coupling."
              ],
              "links": [
                {"label": "The long-term machine", "href": "ultimate-replicator.html"},
                {"label": "Physics overview", "href": "physics.html"},
                {"label": "Proven in the lab", "href": "evidence.html"}
              ]
            },
            "loops": ["self-upgrade"],
            "guides": ["upgrades", "status", "agents"]
          },
          {
            "id": "vessel-recursion",
            "domain": "vessel",
            "label": "Self-Building Loop",
            "short": "Self-Building Loop",
            "subtitle_clean": "Machine upgrades its successor",
            "today_badge": "Insight register · seed unnamed",
            "limit_badge": "5-step constructor bridge",
            "summary": "The defining recursion: spend fields and computation so each generation of the machine fabricates better parts for its own successor.",
            "reciprocity": {
              "write": "Fabricates improved inserts, calibration artifacts, structured optics, and crystal components inside its own chamber.",
              "read": "Qualifies each self-made part by geometric, acoustic, and optical verification before promoting it into the machine."
            },
            "today": {
              "headline": "Insight flywheel & search for the first machine-made part",
              "badges": ["Documented", "Open"],
              "points": [
                "Cross-lane insight register tracks design corrections across CAD, firmware, simulation, and handbook verification points.",
                "INS-27 flags that the first self-made upgrade candidate is still unnamed; candidates are low-load inserts, composites, or calibration artifacts.",
                "Nothing is self-fabricated yet until the chamber finishes its simulation and Bench Gate 0 tests."
              ],
              "links": [
                {"label": "Insight register", "href": "insights.html"},
                {"label": "Start here", "href": "start.html"},
                {"label": "Build the upgrade chain", "href": "physics-to-hardware.html#4-build-the-upgrade-chain"},
                {"label": "Home", "href": "../index.html"}
              ]
            },
            "frontier": {
              "headline": "First closed-loop fabrication & qualification of an in-chamber insert",
              "badges": ["Open", "Design decision"],
              "points": [
                "Closing the 4-step loop (Feed -> Shape -> Lock -> Check -> Recover) on a simple functional insert or P-1 optical sample.",
                "Five-step Desktop-to-Materialisation bridge: mm grains -> µm fluid cell -> grown crystal bricks -> atom array -> materialisation chamber."
              ],
              "links": [
                {"label": "Bridge from Desktop", "href": "ultimate-replicator.html#the-bridge-from-the-desktop-replicator"},
                {"label": "Upgrade loop", "href": "upgrades.html"}
              ]
            },
            "limit": {
              "headline": "Full recursive constructor closing boundary, memory & vessel fabrication",
              "badges": ["Open", "Derived"],
              "points": [
                "A chamber capable of producing its own metasurface apertures, structured crystals, and structural modules from stored descriptions and recycled stock.",
                "Progress measured strictly as verified new capability per hour of human engineering effort."
              ],
              "links": [
                {"label": "The long-term machine", "href": "ultimate-replicator.html"},
                {"label": "Physics overview", "href": "physics.html"},
                {"label": "Proven in the lab", "href": "evidence.html"}
              ]
            },
            "loops": ["self-upgrade", "matter-loop"],
            "guides": ["insights", "start", "ultimate-replicator", "home", "map"]
          }
        ]
      }
    ],
    "loops": [
      {
        "id": "sense-act",
        "label": "Sense <-> Act",
        "accent": "#166b60",
        "summary": "Reciprocity loop: Mind proposes a drive -> Routing locks phase & delivers frames -> Bidirectional Boundary writes fields (H) -> Matter shifts -> Boundary reads echoes/shadows (H†) -> Mind updates state.",
        "nodes": [
          "replicator",
          "mind", "mind-world", "mind-calibration",
          "routing", "routing-timing", "routing-wavefront",
          "boundary", "boundary-acoustic", "boundary-optical", "boundary-em", "boundary-surfaces",
          "matter", "matter-transport"
        ]
      },
      {
        "id": "matter-loop",
        "label": "Matter Loop",
        "accent": "#9a542e",
        "summary": "Conservation loop: Neutral stock leaves the lower store through fixed vessel datums -> Acoustic/optical fields shape and lock it -> Coherent absorption & tomography unmake and return every gram to stock.",
        "nodes": [
          "replicator",
          "matter", "matter-stock", "matter-transport", "matter-join", "matter-recover",
          "boundary", "boundary-acoustic", "boundary-optical", "boundary-em",
          "vessel", "vessel-chamber",
          "routing", "routing-energy"
        ]
      },
      {
        "id": "think-verify",
        "label": "Think <-> Verify",
        "accent": "#2b5fa8",
        "summary": "Epistemic Feynman Gate: Human intent & recalled equations settle silently in Prime -> Exact physics & real boundary sensors check reality -> Only verified patterns commit to memory or speak.",
        "nodes": [
          "replicator",
          "mind", "mind-intent", "mind-memory", "mind-world", "mind-calibration",
          "routing", "routing-timing", "routing-wavefront",
          "boundary", "boundary-acoustic", "boundary-optical"
        ]
      },
      {
        "id": "self-upgrade",
        "label": "Self-Upgrade",
        "accent": "#445863",
        "summary": "Temporal Pincer recursion: Fixed datums pinpoint the bottleneck module -> World model designs the upgrade -> Chamber fabricates or tests structured matter -> Calibration verifies improvement -> Module swaps in place.",
        "nodes": [
          "replicator",
          "vessel", "vessel-chamber", "vessel-evolution", "vessel-recursion",
          "mind", "mind-world", "mind-calibration",
          "matter", "matter-join",
          "boundary", "boundary-surfaces",
          "routing", "routing-wavefront"
        ]
      }
    ],
    "catalog_domains": {
      "acoustics": {"domain": "boundary", "node": "boundary-acoustic"},
      "optics": {"domain": "boundary", "node": "boundary-optical"},
      "electromagnetics": {"domain": "boundary", "node": "boundary-em"},
      "crystals": {"domain": "boundary", "node": "boundary-surfaces"},
      "materials": {"domain": "boundary", "node": "boundary-surfaces"},
      "light-matter": {"domain": "boundary", "node": "boundary-optical"},
      "evidence": {"domain": "boundary", "node": "boundary-acoustic"},
      "manufacturing": {"domain": "matter", "node": "matter-join"},
      "matter-loop": {"domain": "matter", "node": "matter-recover"},
      "periodic-table": {"domain": "matter", "node": "matter-stock"},
      "physics-to-hardware": {"domain": "matter", "node": "matter-join"},
      "digital-twin": {"domain": "mind", "node": "mind-world"},
      "cadence-memory": {"domain": "mind", "node": "mind-memory"},
      "prime": {"domain": "mind", "node": "mind-world"},
      "biology": {"domain": "mind", "node": "mind-calibration"},
      "physics": {"domain": "mind", "node": "mind-world"},
      "oph": {"domain": "mind", "node": "mind-world"},
      "research": {"domain": "mind", "node": "mind-intent"},
      "glossary": {"domain": "mind", "node": "mind-intent"},
      "compute-control": {"domain": "routing", "node": "routing-timing"},
      "subsystems": {"domain": "routing", "node": "routing-wavefront"},
      "home": {"domain": "vessel", "node": "replicator"},
      "start": {"domain": "vessel", "node": "vessel-recursion"},
      "map": {"domain": "vessel", "node": "replicator"},
      "architecture": {"domain": "vessel", "node": "vessel-chamber"},
      "desktop-replicator": {"domain": "vessel", "node": "vessel-chamber"},
      "cad-3d": {"domain": "vessel", "node": "vessel-chamber"},
      "upgrades": {"domain": "vessel", "node": "vessel-evolution"},
      "ultimate-replicator": {"domain": "vessel", "node": "vessel-recursion"},
      "status": {"domain": "vessel", "node": "vessel-evolution"},
      "insights": {"domain": "vessel", "node": "vessel-recursion"},
      "agents": {"domain": "vessel", "node": "vessel-evolution"}
    }
  };

  function readEmbeddedJson(id) {
    const el = document.getElementById(id);
    if (!el) return null;
    try { return JSON.parse(el.textContent || '{}'); } catch (_) { return null; }
  }

  function svgEl(tag, attrs, parent) {
    const el = document.createElementNS(SVG_NS, tag);
    if (attrs) {
      for (const [k, v] of Object.entries(attrs)) {
        if (v !== undefined && v !== null) el.setAttribute(k, String(v));
      }
    }
    if (parent) parent.appendChild(el);
    return el;
  }

  function resolveTokens(str, canon) {
    if (!str || typeof str !== 'string') return str;
    return str.replace(/\{\{([a-z0-9_.]+)\}\}/gi, (_, key) => {
      const parts = key.split('.');
      let cur = canon;
      for (const p of parts) {
        if (cur && Object.prototype.hasOwnProperty.call(cur, p)) cur = cur[p];
        else return _;
      }
      return cur !== undefined && cur !== null ? String(cur) : _;
    });
  }

  function badgeClass(label) {
    const s = String(label || '').toLowerCase();
    if (s.includes('derived')) return 'bd-derived';
    if (s.includes('sim')) return 'bd-sim';
    if (s.includes('doc')) return 'bd-doc';
    if (s.includes('decision')) return 'bd-dec';
    if (s.includes('claim')) return 'bd-claim';
    return 'bd-open';
  }

  function formatInlineCode(parent, text) {
    const parts = String(text || '').split(/(`[^`]+`)/g);
    parts.forEach((part) => {
      if (part.startsWith('`') && part.endsWith('`') && part.length > 2) {
        const code = document.createElement('code');
        code.textContent = part.slice(1, -1);
        parent.appendChild(code);
      } else if (part) {
        parent.appendChild(document.createTextNode(part));
      }
    });
  }

  async function init() {
    const spec = window.REPLICATOR_MINDMAP || FALLBACK_SPEC;
    const canon = readEmbeddedJson('mm-canon') || {};

    let catalogDocs = [];
    if (location.protocol === 'http:' || location.protocol === 'https:') {
      try {
        const catRes = await fetch(rootEl.dataset.catalog || '../catalog.json');
        if (catRes.ok) {
          const catJson = await catRes.json();
          if (Array.isArray(catJson.documents)) catalogDocs = catJson.documents;
        }
      } catch (_) {
        catalogDocs = [];
      }
    }

    const docsById = Object.fromEntries(catalogDocs.map((d) => [d.id, d]));

    // Build flat lookup of all selectable nodes (hub + 5 domains + 18 sub-nodes)
    const nodesById = {};
    nodesById[spec.hub.id] = { ...spec.hub, kind: 'hub', domainObj: null };
    spec.domains.forEach((dom) => {
      nodesById[dom.id] = { ...dom, kind: 'domain', domainObj: dom };
      dom.nodes.forEach((n) => {
        nodesById[n.id] = { ...n, kind: 'node', accent: dom.accent, soft: dom.soft, domainObj: dom };
      });
    });

    const loopsById = Object.fromEntries(spec.loops.map((l) => [l.id, l]));

    // State
    let state = {
      selected: 'replicator',
      lens: 'concept', // 'concept' | 'today' | 'limit'
      loop: null,      // null | loopId
    };

    // Parse initial query/hash deep link
    function readRouteFromLocation() {
      const params = new URLSearchParams(location.search);
      const qNode = params.get('node');
      const qLens = params.get('lens');
      const qLoop = params.get('loop');
      const hash = decodeURIComponent((location.hash || '').replace(/^#/, '')).trim();
      if (qLens && ['concept', 'today', 'limit'].includes(qLens)) state.lens = qLens;
      if (qLoop && loopsById[qLoop]) state.loop = qLoop;
      if (qNode && nodesById[qNode]) state.selected = qNode;
      else if (hash && nodesById[hash]) state.selected = hash;
      else if (hash && loopsById[hash]) state.loop = hash;
    }
    readRouteFromLocation();

    // Build DOM skeleton inside rootEl (preserving <noscript> fallback only if JS never ran)
    rootEl.replaceChildren();
    rootEl.classList.add('mm-ready');

    // Top control bar
    const toolbar = document.createElement('div');
    toolbar.className = 'mm-toolbar';

    const lensGroup = document.createElement('div');
    lensGroup.className = 'mm-control-group';
    const lensLabel = document.createElement('span');
    lensLabel.className = 'mm-control-label';
    lensLabel.textContent = 'Lens';
    lensGroup.appendChild(lensLabel);

    const lensSegmented = document.createElement('div');
    lensSegmented.className = 'mm-segmented';
    lensSegmented.setAttribute('role', 'group');
    lensSegmented.setAttribute('aria-label', 'Temporal lens');

    const lensButtons = {};
    [
      ['concept', 'Concept'],
      ['today', '<- Today'],
      ['limit', 'Limit ->'],
    ].forEach(([key, label]) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'mm-seg-btn';
      btn.dataset.lens = key;
      btn.textContent = label;
      btn.addEventListener('click', () => {
        state.lens = key;
        syncUI(true);
      });
      lensButtons[key] = btn;
      lensSegmented.appendChild(btn);
    });
    lensGroup.appendChild(lensSegmented);
    toolbar.appendChild(lensGroup);

    const loopGroup = document.createElement('div');
    loopGroup.className = 'mm-control-group mm-loop-group';
    const loopLabel = document.createElement('span');
    loopLabel.className = 'mm-control-label';
    loopLabel.textContent = 'Trace loop';
    loopGroup.appendChild(loopLabel);

    const loopPillsWrap = document.createElement('div');
    loopPillsWrap.className = 'mm-loop-pills';
    const loopButtons = {};
    spec.loops.forEach((loop) => {
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = 'mm-loop-pill';
      btn.dataset.loop = loop.id;
      btn.style.setProperty('--loop-color', loop.accent);
      btn.textContent = loop.label;
      btn.addEventListener('click', () => {
        state.loop = state.loop === loop.id ? null : loop.id;
        syncUI(true);
      });
      loopButtons[loop.id] = btn;
      loopPillsWrap.appendChild(btn);
    });
    const clearBtn = document.createElement('button');
    clearBtn.type = 'button';
    clearBtn.className = 'mm-clear-btn';
    clearBtn.textContent = 'All';
    clearBtn.title = 'Clear loop filter and return to center hub';
    clearBtn.addEventListener('click', () => {
      state.loop = null;
      state.selected = 'replicator';
      syncUI(true);
    });
    loopPillsWrap.appendChild(clearBtn);
    loopGroup.appendChild(loopPillsWrap);
    toolbar.appendChild(loopGroup);

    rootEl.appendChild(toolbar);

    // Loop status banner
    const loopBanner = document.createElement('div');
    loopBanner.className = 'mm-loop-banner';
    loopBanner.setAttribute('aria-live', 'polite');
    loopBanner.hidden = true;
    rootEl.appendChild(loopBanner);

    // Workspace: SVG diagram left + Temporal Pincer Drawer right
    const workspace = document.createElement('div');
    workspace.className = 'mm-workspace';

    const canvasWrap = document.createElement('div');
    canvasWrap.className = 'mm-canvas-wrap';

    const svg = svgEl('svg', {
      viewBox: '0 0 840 672',
      class: 'mm-svg',
      role: 'group',
      'aria-labelledby': 'mm-svg-title mm-svg-desc',
    }, canvasWrap);
    svgEl('title', { id: 'mm-svg-title' }, svg).textContent = 'The Replicator — First-Principles 5-Domain Mind Map';
    svgEl('desc', { id: 'mm-svg-desc' }, svg).textContent =
      'Interactive geometric mind map centered on THE REPLICATOR surrounded by Bidirectional Boundary, The Matter Loop, The Mind, Routing and Coherence, and Vessel and Recursion. Click any node to open its Temporal Pincer Card.';

    // Defs & directional arrow markers
    const defs = svgEl('defs', null, svg);
    [
      ['mm-arr-sense-act', '#166b60'],
      ['mm-arr-matter-loop', '#9a542e'],
      ['mm-arr-think-verify', '#2b5fa8'],
      ['mm-arr-self-upgrade', '#445863'],
    ].forEach(([id, color]) => {
      const m = svgEl('marker', {
        id,
        markerWidth: '8',
        markerHeight: '8',
        refX: '6.5',
        refY: '4',
        orient: 'auto',
        markerUnits: 'userSpaceOnUse',
      }, defs);
      svgEl('path', { d: 'M0 .8 L7 4 L0 7.2 Z', fill: color }, m);
    });

    // Background archival geometry (concentric circles + subtle crosshairs)
    const bgLayer = svgEl('g', { class: 'mm-bg-layer', 'aria-hidden': 'true' }, svg);
    svgEl('rect', { x: 0, y: 0, width: 840, height: 672, fill: '#fffefa' }, bgLayer);
    svgEl('circle', { cx: 420, cy: 300, r: 205, fill: 'none', stroke: '#e6ebe0', 'stroke-width': 1, 'stroke-dasharray': '4 6' }, bgLayer);
    svgEl('circle', { cx: 420, cy: 300, r: 120, fill: 'none', stroke: '#ebefe6', 'stroke-width': 1 }, bgLayer);
    svgEl('line', { x1: 420, y1: 150, x2: 420, y2: 454, stroke: '#edf0e8', 'stroke-width': 1 }, bgLayer);
    svgEl('line', { x1: 270, y1: 300, x2: 570, y2: 300, stroke: '#edf0e8', 'stroke-width': 1 }, bgLayer);

    // Structural radial spokes from center hub (420, 300) to each domain
    const spokeLayer = svgEl('g', { class: 'mm-spokes', 'aria-hidden': 'true' }, svg);
    const spokes = [
      { id: 'boundary', d: 'M420 250 V154 M110 154 H730 M110 154 V144 M316 154 V144 M522 154 V144 M730 154 V144', color: '#166b60' },
      { id: 'matter', d: 'M508 300 H556 V198 H578', color: '#9a542e' },
      { id: 'mind', d: 'M332 300 H284 V198 H262', color: '#2b5fa8' },
      { id: 'routing', d: 'M372 348 C345 398 315 430 260 462', color: '#a1463a' },
      { id: 'vessel', d: 'M468 348 C495 398 525 430 580 462', color: '#445863' },
    ];
    const spokeEls = {};
    spokes.forEach((s) => {
      const p = svgEl('path', {
        d: s.d,
        fill: 'none',
        stroke: '#c6cfc4',
        'stroke-width': 1.5,
        'stroke-linecap': 'round',
        'stroke-linejoin': 'round',
        'data-domain': s.id,
      }, spokeLayer);
      spokeEls[s.id] = p;
    });

    // Loop tracer SVG paths layer (highlighted when a loop pill is selected)
    const loopLayer = svgEl('g', { class: 'mm-loop-paths', 'aria-hidden': 'true' }, svg);
    const loopSpecs = {
      'sense-act': [
        { d: 'M264 252 C310 212 320 176 316 148', marker: 'url(#mm-arr-sense-act)' },
        { d: 'M358 148 C420 178 492 192 574 282', marker: 'url(#mm-arr-sense-act)' },
        { d: 'M574 314 C510 380 470 432 390 526', marker: 'url(#mm-arr-sense-act)' },
        { d: 'M240 460 C210 422 218 386 218 360', marker: 'url(#mm-arr-sense-act)' },
      ],
      'matter-loop': [
        { d: 'M828 248 C836 260 836 286 828 296', marker: 'url(#mm-arr-matter-loop)' },
        { d: 'M828 300 C836 312 836 338 828 348', marker: 'url(#mm-arr-matter-loop)' },
        { d: 'M828 352 C836 364 836 390 828 400', marker: 'url(#mm-arr-matter-loop)' },
        { d: 'M574 404 C520 408 498 434 510 460', marker: 'url(#mm-arr-matter-loop)' },
        { d: 'M574 246 C540 210 530 176 524 148', marker: 'url(#mm-arr-matter-loop)' },
      ],
      'think-verify': [
        { d: 'M12 400 C4 384 4 342 12 328', marker: 'url(#mm-arr-think-verify)' },
        { d: 'M12 296 C4 280 4 254 12 244', marker: 'url(#mm-arr-think-verify)' },
        { d: 'M12 350 C4 366 4 388 12 402', marker: 'url(#mm-arr-think-verify)' },
        { d: 'M264 246 C298 212 308 176 312 148', marker: 'url(#mm-arr-think-verify)' },
        { d: 'M116 148 C116 184 116 212 116 224', marker: 'url(#mm-arr-think-verify)' },
      ],
      'self-upgrade': [
        { d: 'M828 584 C836 598 836 620 828 632', marker: 'url(#mm-arr-self-upgrade)' },
        { d: 'M580 632 C450 450 380 356 266 264', marker: 'url(#mm-arr-self-upgrade)' },
        { d: 'M266 246 C390 214 510 178 680 148', marker: 'url(#mm-arr-self-upgrade)' },
        { d: 'M728 148 C710 274 660 382 610 460', marker: 'url(#mm-arr-self-upgrade)' },
      ],
    };
    const loopPathGroups = {};
    spec.loops.forEach((loop) => {
      const g = svgEl('g', { class: 'mm-loop-trace', 'data-loop-id': loop.id }, loopLayer);
      (loopSpecs[loop.id] || []).forEach((seg) => {
        svgEl('path', {
          d: seg.d,
          fill: 'none',
          stroke: loop.accent,
          'stroke-width': 2.8,
          'stroke-dasharray': '7 4',
          'stroke-linecap': 'round',
          'marker-end': seg.marker,
        }, g);
      });
      loopPathGroups[loop.id] = g;
    });

    const nodeEls = {};

    function makeInteractiveGroup(id, ariaLabel, domainId) {
      const g = svgEl('g', {
        class: 'mm-node',
        tabindex: '0',
        role: 'button',
        'aria-label': ariaLabel,
        'aria-pressed': 'false',
        'data-id': id,
        'data-domain': domainId,
      }, svg);
      g.addEventListener('click', () => {
        state.selected = id;
        syncUI(true);
      });
      g.addEventListener('keydown', (ev) => {
        if (ev.key === 'Enter' || ev.key === ' ') {
          ev.preventDefault();
          state.selected = id;
          syncUI(true);
        }
      });
      nodeEls[id] = g;
      return g;
    }

    // 1. Center Hub: THE REPLICATOR
    {
      const g = makeInteractiveGroup(spec.hub.id, 'THE REPLICATOR — Center Hub', 'vessel');
      g.classList.add('mm-node-hub');
      svgEl('rect', {
        x: 326, y: 246, width: 188, height: 108, rx: 18,
        fill: '#ffffff', stroke: '#b8c6bb', 'stroke-width': 1, class: 'mm-hub-halo',
      }, g);
      svgEl('rect', {
        x: 332, y: 252, width: 176, height: 96, rx: 14,
        fill: '#fffefa', stroke: '#173630', 'stroke-width': 2.2, class: 'mm-box',
      }, g);
      svgEl('text', {
        x: 420, y: 274, 'text-anchor': 'middle', 'font-size': 9.5, 'font-weight': 700,
        'letter-spacing': '1.6', fill: '#9a542e',
      }, g).textContent = spec.hub.eyebrow;
      svgEl('text', {
        x: 420, y: 299, 'text-anchor': 'middle', 'font-size': 16.5, 'font-weight': 700,
        'font-family': 'Georgia, "Times New Roman", serif', fill: '#173630',
      }, g).textContent = spec.hub.label;
      svgEl('text', {
        x: 420, y: 318, 'text-anchor': 'middle', 'font-size': 11, fill: '#4f6059',
      }, g).textContent = spec.hub.subtitle;
      const badgeBg = svgEl('rect', {
        x: 350, y: 326, width: 140, height: 17, rx: 8.5,
        fill: '#e7f1ec', class: 'mm-lens-pill-bg',
      }, g);
      const badgeTx = svgEl('text', {
        x: 420, y: 337.5, 'text-anchor': 'middle', 'font-size': 9.5, 'font-weight': 700,
        fill: '#166b60', class: 'mm-lens-pill-txt',
      }, g);
      g._lensBg = badgeBg;
      g._lensTx = badgeTx;
    }

    function renderDomainHeader(dom, x, y, w, h) {
      const g = makeInteractiveGroup(dom.id, `${dom.index}. ${dom.label}: ${dom.subtitle}`, dom.id);
      g.classList.add('mm-node-domain');
      g.style.setProperty('--dom-accent', dom.accent);
      g.style.setProperty('--dom-soft', dom.soft);
      svgEl('rect', {
        x, y, width: w, height: h, rx: 10,
        fill: dom.soft, stroke: dom.accent, 'stroke-width': 1.7, class: 'mm-box',
      }, g);
      svgEl('text', {
        x: x + w / 2, y: y + 17, 'text-anchor': 'middle', 'font-size': 12.2, 'font-weight': 750,
        'letter-spacing': '0.5', fill: '#173630',
      }, g).textContent = `${dom.index} · ${dom.label.toUpperCase()}`;
      svgEl('text', {
        x: x + w / 2, y: y + 32, 'text-anchor': 'middle', 'font-size': 10.2,
        fill: '#3d5049', class: 'mm-dom-sub',
      }, g).textContent = dom.subtitle;
      const pillTx = svgEl('text', {
        x: x + w / 2, y: y + 32, 'text-anchor': 'middle', 'font-size': 10, 'font-weight': 700,
        fill: dom.accent, class: 'mm-dom-lens',
      }, g);
      g._domSub = g.querySelector('.mm-dom-sub');
      g._lensTx = pillTx;
    }

    // Domain 1: Bidirectional Boundary (top)
    const dBoundary = spec.domains[0];
    renderDomainHeader(dBoundary, 250, 10, 340, 40);
    dBoundary.nodes.forEach((node, idx) => {
      const x = 12 + idx * 206;
      const y = 58;
      const w = 196;
      const h = 86;
      const g = makeInteractiveGroup(node.id, `${node.label} — Write: ${node.write_arrow}; Read: ${node.read_arrow}`, dBoundary.id);
      g.classList.add('mm-node-channel');
      g.style.setProperty('--dom-accent', dBoundary.accent);
      g.style.setProperty('--dom-soft', dBoundary.soft);

      svgEl('rect', {
        x, y, width: w, height: h, rx: 8,
        fill: '#fffefa', stroke: '#166b60', 'stroke-width': 1.3, class: 'mm-box',
      }, g);
      svgEl('text', {
        x: x + w / 2, y: y + 18, 'text-anchor': 'middle', 'font-size': 11.8, 'font-weight': 700,
        fill: '#173630',
      }, g).textContent = node.short;
      svgEl('line', {
        x1: x + 10, y1: y + 25, x2: x + w - 10, y2: y + 25,
        stroke: '#e3e8de', 'stroke-width': 1,
      }, g);

      // Write field ->
      svgEl('rect', { x: x + 8, y: y + 30, width: 46, height: 15, rx: 4, fill: '#e7f1ec' }, g);
      svgEl('text', {
        x: x + 31, y: y + 40.5, 'text-anchor': 'middle', 'font-size': 8.5, 'font-weight': 750,
        fill: '#166b60',
      }, g).textContent = 'Write →';
      svgEl('text', {
        x: x + 60, y: y + 41, 'font-size': 9.8, fill: '#33443f',
      }, g).textContent = node.write_arrow;

      // <- Read state
      svgEl('rect', { x: x + 8, y: y + 49, width: 46, height: 15, rx: 4, fill: '#e8eef7' }, g);
      svgEl('text', {
        x: x + 31, y: y + 59.5, 'text-anchor': 'middle', 'font-size': 8.5, 'font-weight': 750,
        fill: '#2b5fa8',
      }, g).textContent = '← Read';
      svgEl('text', {
        x: x + 60, y: y + 60, 'font-size': 9.8, fill: '#33443f',
      }, g).textContent = node.read_arrow;

      const lensBg = svgEl('rect', {
        x: x + 8, y: y + 68, width: w - 16, height: 14, rx: 4,
        fill: '#f5eade', class: 'mm-lens-pill-bg',
      }, g);
      const lensTx = svgEl('text', {
        x: x + w / 2, y: y + 78, 'text-anchor': 'middle', 'font-size': 8.8, 'font-weight': 700,
        fill: '#864827', class: 'mm-lens-pill-txt',
      }, g);
      g._lensBg = lensBg;
      g._lensTx = lensTx;
    });

    function renderStackedSubnodes(dom, x0, yStart, w, h, gap) {
      dom.nodes.forEach((node, idx) => {
        const y = yStart + idx * (h + gap);
        const g = makeInteractiveGroup(node.id, `${dom.label}: ${node.label}`, dom.id);
        g.classList.add('mm-node-sub');
        g.style.setProperty('--dom-accent', dom.accent);
        g.style.setProperty('--dom-soft', dom.soft);

        svgEl('rect', {
          x: x0, y, width: w, height: h, rx: 8,
          fill: '#fffefa', stroke: dom.accent, 'stroke-width': 1.25, class: 'mm-box',
        }, g);
        svgEl('circle', {
          cx: x0 + 13, cy: y + 16, r: 3.4, fill: dom.accent,
        }, g);
        svgEl('text', {
          x: x0 + 24, y: y + 20, 'font-size': 11.8, 'font-weight': 700, fill: '#173630',
        }, g).textContent = node.label;

        const subTx = svgEl('text', {
          x: x0 + 24, y: y + 36, 'font-size': 10, fill: '#57675e', class: 'mm-sub-clean',
        }, g);
        subTx.textContent = node.subtitle_clean || '';

        const lensBg = svgEl('rect', {
          x: x0 + 22, y: y + 26, width: w - 32, height: 15, rx: 4,
          fill: dom.soft, class: 'mm-lens-pill-bg',
        }, g);
        const lensTx = svgEl('text', {
          x: x0 + 28, y: y + 37, 'font-size': 9.2, 'font-weight': 700,
          fill: dom.accent, class: 'mm-lens-pill-txt',
        }, g);

        g._subClean = subTx;
        g._lensBg = lensBg;
        g._lensTx = lensTx;
      });
    }

    // Domain 2: The Matter Loop (right)
    const dMatter = spec.domains[1];
    renderDomainHeader(dMatter, 578, 178, 250, 40);
    renderStackedSubnodes(dMatter, 578, 226, 250, 46, 6);

    // Domain 3: The Mind (left)
    const dMind = spec.domains[2];
    renderDomainHeader(dMind, 12, 178, 250, 40);
    renderStackedSubnodes(dMind, 12, 226, 250, 46, 6);

    // Domain 4: Routing & Coherence (lower-left)
    const dRouting = spec.domains[3];
    renderDomainHeader(dRouting, 12, 462, 374, 40);
    renderStackedSubnodes(dRouting, 12, 510, 374, 46, 6);

    // Domain 5: Vessel & Recursion (lower-right)
    const dVessel = spec.domains[4];
    renderDomainHeader(dVessel, 454, 462, 374, 40);
    renderStackedSubnodes(dVessel, 454, 510, 374, 46, 6);

    const caption = document.createElement('p');
    caption.className = 'mm-canvas-note';
    caption.textContent =
      'Click any node on the 5-domain map to inspect its Temporal Pincer card (Bench Reality <-> Active Frontier <-> Physics Limit). Use the top controls to switch lens or trace closed loops.';
    canvasWrap.appendChild(caption);

    // Right Panel: Non-destructive Temporal Pincer Inspector Drawer
    const drawer = document.createElement('aside');
    drawer.className = 'mm-drawer';
    drawer.setAttribute('aria-label', 'Temporal Pincer Inspector');
    drawer.setAttribute('aria-live', 'polite');

    workspace.append(canvasWrap, drawer);
    rootEl.appendChild(workspace);

    function renderPincerCol(cls, labelMain, labelSub, colData) {
      const col = document.createElement('section');
      col.className = `mm-pincer-col ${cls}`;

      const eb = document.createElement('span');
      eb.className = 'mm-pincer-eyebrow';
      eb.textContent = labelMain;
      if (labelSub) {
        const sub = document.createElement('small');
        sub.textContent = labelSub;
        eb.appendChild(sub);
      }
      col.appendChild(eb);

      const h4 = document.createElement('h4');
      h4.textContent = resolveTokens(colData.headline, canon);
      col.appendChild(h4);

      if (Array.isArray(colData.badges) && colData.badges.length) {
        const badgesWrap = document.createElement('div');
        badgesWrap.className = 'mm-badges';
        colData.badges.forEach((b) => {
          const span = document.createElement('span');
          span.className = `bd ${badgeClass(b)}`;
          span.textContent = b;
          badgesWrap.appendChild(span);
        });
        col.appendChild(badgesWrap);
      }

      const ul = document.createElement('ul');
      ul.className = 'mm-pincer-list';
      (colData.points || []).forEach((pt) => {
        const li = document.createElement('li');
        formatInlineCode(li, resolveTokens(pt, canon));
        ul.appendChild(li);
      });
      col.appendChild(ul);

      if (Array.isArray(colData.links) && colData.links.length) {
        const linksWrap = document.createElement('div');
        linksWrap.className = 'mm-pincer-links';
        colData.links.forEach((lnk) => {
          const a = document.createElement('a');
          a.href = lnk.href;
          a.textContent = lnk.label;
          linksWrap.appendChild(a);
        });
        col.appendChild(linksWrap);
      }
      return col;
    }

    function renderDrawer(node) {
      drawer.replaceChildren();
      const accent = node.accent || (node.domainObj && node.domainObj.accent) || '#166b60';
      drawer.style.setProperty('--dom-accent', accent);

      // Header row
      const head = document.createElement('header');
      head.className = 'mm-drawer-head';

      const metaRow = document.createElement('div');
      metaRow.className = 'mm-drawer-meta';
      const crumb = document.createElement('span');
      crumb.className = 'mm-crumb';
      if (node.kind === 'hub') crumb.textContent = 'CENTER HUB · FIRST PRINCIPLES';
      else if (node.kind === 'domain') crumb.textContent = `DOMAIN ${node.index} OF 5`;
      else crumb.textContent = `${node.domainObj.index}. ${node.domainObj.label.toUpperCase()}`;
      metaRow.appendChild(crumb);

      const copyBtn = document.createElement('button');
      copyBtn.type = 'button';
      copyBtn.className = 'mm-copy-btn';
      copyBtn.textContent = 'Copy link';
      copyBtn.addEventListener('click', () => {
        const url = new URL(location.href);
        url.hash = node.id;
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(url.href).then(() => {
            copyBtn.textContent = 'Copied';
            setTimeout(() => { copyBtn.textContent = 'Copy link'; }, 1400);
          }).catch(() => {});
        }
      });
      metaRow.appendChild(copyBtn);
      head.appendChild(metaRow);

      const title = document.createElement('h2');
      title.className = 'mm-drawer-title';
      title.textContent = node.label;
      head.appendChild(title);

      const summary = document.createElement('p');
      summary.className = 'mm-drawer-summary';
      summary.textContent = resolveTokens(node.summary, canon);
      head.appendChild(summary);

      // Domain children quick-pills when a domain header is selected
      if (node.kind === 'domain' && Array.isArray(node.nodes)) {
        const subRow = document.createElement('div');
        subRow.className = 'mm-sub-jumps';
        node.nodes.forEach((child) => {
          const b = document.createElement('button');
          b.type = 'button';
          b.className = 'mm-sub-jump';
          b.textContent = child.short || child.label;
          b.addEventListener('click', () => {
            state.selected = child.id;
            syncUI(true);
          });
          subRow.appendChild(b);
        });
        head.appendChild(subRow);
      } else if (node.kind === 'node' && node.domainObj) {
        const backBtn = document.createElement('button');
        backBtn.type = 'button';
        backBtn.className = 'mm-parent-jump';
        backBtn.textContent = `↑ ${node.domainObj.index}. ${node.domainObj.label}`;
        backBtn.addEventListener('click', () => {
          state.selected = node.domainObj.id;
          syncUI(true);
        });
        head.appendChild(backBtn);
      }

      drawer.appendChild(head);

      // Reciprocity pair box
      if (node.reciprocity) {
        const recip = document.createElement('div');
        recip.className = 'mm-recip-box';
        const wRow = document.createElement('div');
        wRow.className = 'mm-recip-row write';
        const wTag = document.createElement('strong');
        wTag.textContent = 'Write field -> ';
        wRow.appendChild(wTag);
        formatInlineCode(wRow, resolveTokens(node.reciprocity.write, canon));

        const rRow = document.createElement('div');
        rRow.className = 'mm-recip-row read';
        const rTag = document.createElement('strong');
        rTag.textContent = '<- Read state ';
        rRow.appendChild(rTag);
        formatInlineCode(rRow, resolveTokens(node.reciprocity.read, canon));

        recip.append(wRow, rRow);
        drawer.appendChild(recip);
      }

      // 3-Column Temporal Pincer Card
      const pincer = document.createElement('div');
      pincer.className = 'mm-pincer-grid';
      pincer.appendChild(renderPincerCol('mm-col-today', '<- From Today', 'Bench Reality', node.today));
      pincer.appendChild(renderPincerCol('mm-col-frontier', 'Active Frontier', 'Modular Bridge', node.frontier));
      pincer.appendChild(renderPincerCol('mm-col-limit', 'From the Limit ->', 'Physics Bound', node.limit));
      drawer.appendChild(pincer);

      // Connected loops
      if (Array.isArray(node.loops) && node.loops.length) {
        const loopSec = document.createElement('div');
        loopSec.className = 'mm-drawer-section';
        const eb = document.createElement('span');
        eb.className = 'eyebrow';
        eb.textContent = 'Closed loops through this node';
        loopSec.appendChild(eb);
        const row = document.createElement('div');
        row.className = 'mm-drawer-loops';
        node.loops.forEach((lid) => {
          const lp = loopsById[lid];
          if (!lp) return;
          const btn = document.createElement('button');
          btn.type = 'button';
          btn.className = 'mm-loop-pill';
          btn.style.setProperty('--loop-color', lp.accent);
          btn.setAttribute('aria-pressed', String(state.loop === lp.id));
          btn.textContent = lp.label;
          btn.addEventListener('click', () => {
            state.loop = state.loop === lp.id ? null : lp.id;
            syncUI(true);
          });
          row.appendChild(btn);
        });
        loopSec.appendChild(row);
        drawer.appendChild(loopSec);
      }

      // Live catalog.json mapped guides
      if (Array.isArray(node.guides) && node.guides.length) {
        const guideSec = document.createElement('div');
        guideSec.className = 'mm-drawer-section';
        const eb = document.createElement('span');
        eb.className = 'eyebrow';
        eb.textContent = 'Mapped handbook guides';
        guideSec.appendChild(eb);
        const list = document.createElement('div');
        list.className = 'mm-guide-chips';
        node.guides.forEach((gid) => {
          const doc = docsById[gid];
          const a = document.createElement('a');
          a.className = 'mm-guide-chip';
          if (doc) {
            a.href = doc.url === 'index.html' ? '../index.html' : `../${doc.url}`;
            const t = document.createElement('strong');
            t.textContent = doc.title;
            const s = document.createElement('span');
            s.textContent = doc.reviewed ? `Reviewed ${doc.reviewed}` : (doc.status || 'Guide');
            a.append(t, s);
            if (doc.summary) a.title = doc.summary;
          } else {
            a.href = gid === 'home' ? '../index.html' : `${gid}.html`;
            const t = document.createElement('strong');
            t.textContent = gid;
            a.append(t);
          }
          list.appendChild(a);
        });
        guideSec.appendChild(list);
        drawer.appendChild(guideSec);
      }
    }

    function syncUI(pushUrl) {
      // Lens buttons
      Object.entries(lensButtons).forEach(([k, btn]) => {
        btn.setAttribute('aria-pressed', String(state.lens === k));
      });
      rootEl.dataset.lens = state.lens;

      // Loop buttons + banner
      Object.entries(loopButtons).forEach(([k, btn]) => {
        btn.setAttribute('aria-pressed', String(state.loop === k));
      });
      clearBtn.hidden = !state.loop && state.selected === 'replicator';

      const activeLoop = state.loop ? loopsById[state.loop] : null;
      if (activeLoop) {
        loopBanner.hidden = false;
        loopBanner.style.setProperty('--loop-color', activeLoop.accent);
        loopBanner.replaceChildren();
        const tag = document.createElement('strong');
        tag.textContent = `${activeLoop.label}: `;
        const txt = document.createElement('span');
        txt.textContent = activeLoop.summary;
        loopBanner.append(tag, txt);
      } else {
        loopBanner.hidden = true;
      }

      // Loop SVG paths
      Object.entries(loopPathGroups).forEach(([lid, g]) => {
        g.classList.toggle('is-active', state.loop === lid);
      });

      // Nodes state & lens badges
      const activeLoopNodes = activeLoop ? new Set(activeLoop.nodes) : null;
      Object.entries(nodeEls).forEach(([id, g]) => {
        const node = nodesById[id];
        const isSel = state.selected === id;
        const inLoop = activeLoopNodes ? activeLoopNodes.has(id) : true;
        g.classList.toggle('is-selected', isSel);
        g.classList.toggle('is-dimmed', Boolean(activeLoopNodes && !inLoop && !isSel));
        g.setAttribute('aria-pressed', String(isSel));

        // Update lens text
        if (node.kind === 'domain') {
          const text = state.lens === 'today' ? resolveTokens(node.today_badge, canon)
            : state.lens === 'limit' ? resolveTokens(node.limit_badge, canon) : '';
          if (g._domSub) g._domSub.style.display = state.lens === 'concept' ? '' : 'none';
          if (g._lensTx) {
            g._lensTx.textContent = text;
            g._lensTx.style.display = state.lens === 'concept' ? 'none' : '';
          }
        } else {
          const text = state.lens === 'today' ? resolveTokens(node.today_badge, canon)
            : state.lens === 'limit' ? resolveTokens(node.limit_badge, canon) : '';
          const show = state.lens !== 'concept' && Boolean(text);
          if (g._subClean) g._subClean.style.display = show ? 'none' : '';
          if (g._lensBg) {
            g._lensBg.style.display = show ? '' : 'none';
            if (show) {
              g._lensBg.setAttribute('fill', state.lens === 'today' ? '#f6eee4' : '#e8eef7');
            }
          }
          if (g._lensTx) {
            g._lensTx.style.display = show ? '' : 'none';
            if (show) {
              g._lensTx.setAttribute('fill', state.lens === 'today' ? '#864827' : '#234c8a');
              g._lensTx.textContent = text;
            }
          }
        }
      });

      // Spoke dimming
      Object.entries(spokeEls).forEach(([domId, path]) => {
        const domHasLoop = !activeLoopNodes || activeLoopNodes.has(domId);
        path.style.opacity = domHasLoop ? '1' : '0.22';
        path.style.stroke = activeLoop && domHasLoop ? activeLoop.accent : '#c6cfc4';
      });

      const current = nodesById[state.selected] || nodesById.replicator;
      renderDrawer(current);

      if (pushUrl) {
        const nextUrl = new URL(location.href);
        nextUrl.hash = current.id;
        if (state.lens !== 'concept') nextUrl.searchParams.set('lens', state.lens);
        else nextUrl.searchParams.delete('lens');
        if (state.loop) nextUrl.searchParams.set('loop', state.loop);
        else nextUrl.searchParams.delete('loop');
        history.replaceState(null, '', nextUrl.toString());
      }
    }

    window.addEventListener('hashchange', () => {
      readRouteFromLocation();
      syncUI(false);
    });

    syncUI(false);
  }

  init();
})();
