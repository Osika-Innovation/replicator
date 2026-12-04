# Unified Cylinder Ladder: Rev S Master Platform, Modules M01–M08, Desktop to Ultimate Barrel

**Hub `#133`, `claude-ultimate`, 2026-11-26** (converges `#91`, `claude-cad`, 2026-11-24). Implements the
operator rulings of 2026-11-24 and 2026-11-26 Wave 11 (`coordination/FOUNDER_INTENT.md`, `INS-47`):
one coaxial two-zone cylindrical family, organised by the eight fixed-datum bays of the living
Desktop master CAD (`cad/desktop-replicator/`, **Rev S**). Every row keeps its stable ID (`UCL-01`
to `UCL-21`) so Handbook `#88` / `#134` can keep citing it.

**Register.** Status tags are kept apart throughout:

| Tag | Meaning here |
|---|---|
| `MEASURED` | Bench data. **None in this file.** |
| `SIMULATED` | A receipt in `holo/runs/` or a twin test. |
| `DERIVED` | Arithmetic on documented constants or copied geometry, done here or at the cited source. |
| `DESIGN DECISION` | A choice, not a result. It can be changed without contradicting any physics. |
| `OPEN` | Not settled; the condition that settles it is named. |
| `CLAIM` | A target with no receipt behind it. Rung 3 of every module is a `CLAIM`. |

A trigger marked **GATE** already exists in the repo under the ID given. A trigger marked **PROPOSED**
is new, has no receipt, and needs CTO adoption.

```bash
python3 cad/ultimate-replicator/module_ladder.py   # M01-M08 placement + M02 interconnect budget
python3 cad/ultimate-replicator/final_chamber.py   # writes unified_ladder, module_ladder, m02_interconnect into final_chamber_report.json
python3 -m pytest cad/ultimate-replicator/test_final_chamber.py cad/ultimate-replicator/test_ultimate_cell.py   # 32 tests
```

## 0. What changed in `#133`

- The Rung 1 column is **Desktop Rev S**: `17.08 kg` nominal, brake-free head on `240.00 mm` hard
  stops, `0 W` hold, windings shorted for a `~55 mm/s` safe sink on power loss (`#128`; thermal
  drift tracked by the ring-length lock of `#119`/`#129`). It was Rev F2.
- Rows are grouped by module `M01`–`M08`. In each module, Rung 1 is the Rev S part, Rung 2 is the
  first upgrade on the same bay datum, and Rung 3 is the final form. Body size (Desktop →
  Freestanding → Ultimate barrel) is the `M07` scaling axis. It is not a rung of its own. Old
  column "Rung 2–3: self-made upgrade or RH-1" maps to Rung 2. Old "Rung 4: Ultimate barrel" maps
  to Rung 3.
- **Retired** (section 3), with their content kept:
  - `UCL-04`: the RH-1 axial bore.
  - `UCL-05`: the ±1 mm gap actuator.
  - `UCL-09`: the RH-1 toroids.
- **Added:**
  - `UCL-21` (`M02` interconnect).
  - The `#124` acoustic and fluid bounds (section 4).
  - The `M02` interconnect budget (section 5). Every figure in section 5 is computed in
    `module_ladder.py` and tested.
- The Rev S datums used here are copied into `module_ladder.REV_S`. A test re-reads them from
  `system_constants.json`, `desktop_replicator_params.json` and the twin CAD source. The test fails
  on any drift, so this ladder cannot move away from the master CAD unnoticed. The bay manifest
  `cad/desktop-replicator/module_manifest.json` is `#132`'s deliverable. It is checked against
  `M01`–`M08` automatically when it lands, and it is never written here.

## 1. The family and its datum

Datum at every size: the axis is Z. **Z = 0** is the radiating face of the build floor (Stack 2,
the `M1` cassette at Desktop scale). The build cylinder runs from 0 to H above it. The lower zone
(the `M06` bucket and the `M03`/`M04` plinth bays) hangs below it.

| | Desktop **Rev S** (Rung 1 master) | Freestanding RH-1 (`M07` scale step) | Ultimate Barrel (`M07` scale step) |
|---|---|---|---|
| Build cylinder OD / ID | 250 / 240 mm (stock DURAN Ø250 × 5) | 464 (front) / 436 mm (rear glass) | 920 / 904 mm |
| Build height H (the gap) | 240.00 mm on hard stops | 460 mm | 550 mm |
| End plate | Ø200 × 1 mm (2 mm liquid option, §4) | Ø410 × 12 mm | Ø900 × 12 mm |
| Room for an end annulus | 20 mm | 13 mm | 2 mm |
| Lower zone | 313 × 294 mm chassis, plinth foot z = 0–76 mm, Ø250 × 5 bucket; lower bezel top z = 340 mm | Ø460 × 1,060 mm | Ø1,240 × 580 mm, of which 30 mm is the mid-plane module |
| Mass | 17.08 kg nominal (`DERIVED`, not weighed) | not budgeted | 296 kg of 300 kg |
| H / ID | 1.00 | 1.05 | 0.61 |
| Chamber OD step | — | × 1.86 | × 1.98 |
| Source | `system_constants.json` `desktop_geometry` (Rev S) | `rh1_params.json` | `final_chamber.py` `BarrelParams` |

What the family shares is the axis, the datum, the stack order and the eight bays. It does not
share one aspect ratio: the Ultimate barrel is squat. A barrel with the Desktop's proportions
(H = 0.9 m) needs a third side ring, 74 ports, to reach the sky coverage that the squat one gets from
62 ports (21.7° against 21.8°), so the squat one is kept.

The icosahedral screen stays in `FINAL_CHAMBER.md` section 6 as the isotropic bound: 12 ports with
no weak direction. The barrel is what gets built toward.

Two limits on the barrel as drawn:

- **Mass is at the budget.** The barrel comes to 296 kg against the 300 kg budget, where the
  icosahedral head comes to 226 kg. The figure rests on pods half the length of the icosahedral
  ones (90 mm against 180 mm). With full-length pods it is 406 kg and the check fails.
- **No way in is drawn.** The icosahedral head opens at the crown. The barrel has no lift, door or
  crown yet (`UCL-17`). The Rev S answer, a brake-free lifting head, scales as an `M07` row.

## 2. Module table (`M01`–`M08`)

Each row is one physical block. The interface column is what stays fixed, so the module on the
right drops in without rework of its neighbours.

### `M01` Boundary stacks (Stacks 1/2/3, Ø238 bore-plug datum)

| ID | Block | Fixed interface | Rung 1: Rev S | Trigger | Rung 2 | Trigger | Rung 3 (`CLAIM`) |
|---|---|---|---|---|---|---|---|
| UCL-02 | End plates (aperture) | Radiating faces at Z = 0 and Z = H; plate on the axis; Ø238 bore plug | Undrilled Ø200 × 1 Borofloat 33, 6 + 6 PZT-8 Ø16 × 0.4, HAPTIC PCB, rim pogo pins. In liquid, a bare 2 mm wafer gives 3.6–3.8× Pa/V at 32–64 kHz (`#124`, `SIMULATED`) | **GATE** `M-REV-G-36PORT`: if `OPH-T1` fails on lift or uniqueness with 12 ports, the 18 + 18 golden-spiral lamina drops in on the same wafer (accept at parasitic wells < 2 % on `G-D6b`). If `OPH-T1` passes, the module is deleted (`RUNG_DELETION_TABLE.json`) | 18-port lamina, then an optically addressed transducer tile on the same plug (`DESIGN DECISION`). RH-1 proposal: Ø410 × 12 aluminium face, 2,560 resonant transmitters, 52.8–97.2 kHz (the operator's last ruling was 192; none measured) | **PROPOSED:** the feedstock's pressure puts the glass over its 10 MPa bending limit (solid polystyrene already asks > 18 MPa in air, `C-SIM-GATES`; liquid at density match holds 2–5 MPa, `S-VOL1`) | Ø900 plates, 19 tri-field pods each on a golden spiral, 135 mm pitch. Horizon: ~10⁵ optically gated / phoxonic (`X-1`) pixels |
| UCL-03 | Side ports (belt) | Rings in the wall, heights from Z = H/2 | No acoustic belt. SMI off by default (`#108`); the `M05` panels sit inside the glass | **PROPOSED:** `OPH-T1` uniqueness fails across the axis while passing along it | RH-1: 7 arcade columns over the rear 180°, 6 photonic tiles | **PROPOSED:** adopted with the barrel head | Two rings of 6 tri-field pods at ±160 mm |
| UCL-06 | Drive | Zero-voltage-switched bridge with a series inductor | 18 V rail, IXDD604 bridge, 2 × 33 µH, 12 channels | **GATE** `M-REV-G-36PORT`: rides with `UCL-02`; switching loss < 3.0 W at 160 kHz | 24 V full bridge, 36 channels; RH-1 one channel per transmitter | **PROPOSED:** rides with `UCL-02` | Inside the pods |

### `M02` Interconnect and signal/energy routing ("zero cables in final")

| ID | Block | Fixed interface | Rung 1: Rev S | Trigger | Rung 2 (`DESIGN DECISION`) | Trigger | Rung 3 (`CLAIM`) |
|---|---|---|---|---|---|---|---|
| UCL-14 | Power and loop bus | Enters at the plinth; crosses Z = 0 only at the stack rims | 18 V rail, rim pogo pins; 4.7 W with Card 1, ~10 W with Card 2 | **GATE** rides with `UCL-06` | 24 V on copper, power only. The fibre ribbon of `UCL-21` takes every signal | **PROPOSED:** the Release-to-Write energy loop (law L2) is switched on | Inductive coupler at the seated hard stops, supercap for the 2.5 s move (§5.4). Barrel: 10 kV loop bus, 8.8 A for 5.3 MJ each 60 s |
| UCL-21 | Signal routing plinth → head (new) | The Rev S rolling service loop: R 15 mm, 8 mm strip, in the right corner piece, then up the spine (112 mm body, 2.5 mm wall) | Copper FFC: SpinalBus 50–150 Mbps, SYNC, interlock | **PROPOSED:** first `M05` panel that needs a page stream > 150 Mbps, or the first `M03` co-processor | One 12-fibre ribbon across the same loop. Fibres: 80 µm cladding, 200 kpsi proof. Lanes: 6 panel, bus down, bus up, clock, loop monitor, 2 spare (§5.2) | **PROPOSED:** the loop's flex count, or its fibre monitor, shows wear; or a module needs more than 12 lanes | Free-space axial relay: 12 collimated beams along Z through the 8 × 100 mm duct slot. No cable crosses the moving joint (§5.3) |

### `M03` Compute core (plinth compute bay)

| ID | Block | Fixed interface | Rung 1: Rev S | Trigger | Rung 2 | Trigger | Rung 3 (`CLAIM`) |
|---|---|---|---|---|---|---|---|
| UCL-10 | Compute | M.2 slot, `.pattern` / `.fcode` bus, `HLEQ v1` | RP2350B Prime-Edge, 59,548 B < 60 kB static SRAM (`#129`), + M.2 Prime-Core | **GATE** `U3-WAVE-BRAIN`: the same `MachineBackend` suite on the swapped card; cosine ≥ 0.90, settle ≤ 5 µs | Hybrid Sb₂S₃ photonic tensor co-processor (`R129`/`R134`). Its light stays in the plinth; results cross `M02` as data (§5.2) (`DESIGN DECISION`) | **GATE** `U3-WAVE-BRAIN` Card 3: same suite, physical round trip | All-optical toroidal / wave compute core. The toroid now lives here as compute (`HOLO` `P_M` twin, `#123`, `SIMULATED` twin only) |
| UCL-19 | Interface | Goals in, never waveforms (`HLEQ v1`) | Host menu and CAD | **GATE** `U6-INTENT-COMPILER`: IoU ≥ 0.90 within 250 ms | Decoder-seeded compiler | None. Full BCI streaming is ruled out by `BOUNDS.md` §5 | Control bay |

### `M04` Pattern and equation memory (plinth memory bay)

| ID | Block | Fixed interface | Rung 1: Rev S | Trigger | Rung 2 | Trigger | Rung 3 (`CLAIM`) |
|---|---|---|---|---|---|---|---|
| UCL-11 | Keeper and clock | `holo-eq` file; one clock to every port, skew < 2 ns | Flash / host `.holo`; 12 MHz XIN, 150 MHz system clock, SYNC | **PROPOSED:** the first job whose equation is written at 10 µm voxels (6.4 × 10¹¹ bits for the 250 g reference); `K-1` round trip passes | `K-1` angle-multiplexed Fe:LiNbO₃ volume-grating store, ~10⁵ bit/page, 500–1,600 practical pages/cm³ (`R100`, `R195–R198`; components documented, integration `OPEN`) | **PROPOSED:** same condition, on the machine instead of the host | 8 cm³ Fe:LiNbO₃ rack (12.5× the mesoscale equation), one optical clock; petabit-class 1 cm³ store (`R138`) |

### `M05` Six internal rear panels (180°, r_in ≈ 108.5 mm)

| ID | Block | Fixed interface | Rung 1: Rev S | Trigger | Rung 2 (`DESIGN DECISION`) | Trigger | Rung 3 (`CLAIM`) |
|---|---|---|---|---|---|---|---|
| UCL-08 | Optical read and write | Six 57 × 2.5 mm panels inside the glass; the build-zone set hangs from Stack 3 and rides the head | Passive Al Pinna baffles, TMP117/RH, clear windows; SMI off; flat panels transmit 0.96 and avoid the 193–250 mm rod-lens focus of the curved wall (`S-VOL1`, `SIMULATED`) | **GATE** `U2-TIO2-META`: `K-INCHAMBER-CAL` measured and `S-META-MASTER` in hand; accept at 2× the LightRead Fisher rank | Fibre-fed single-shot volumetric hologram projectors (`R083`, `R151`). One SLM per panel; pages arrive as data on one lane each (§5.2) | **PROPOSED:** the write needs 10 µm voxels, which light sets and sound cannot (`S-VOL1`: 3-D IoU 0.03–0.10 from sound alone) | Active programmable metasurface panels (`R141`, `R084`); the optical channel of each barrel pod |

### `M06` Lower storage bucket and matter feed (Ø250 × 5 DURAN)

| ID | Block | Fixed interface | Rung 1: Rev S | Trigger | Rung 2 | Trigger | Rung 3 (`CLAIM`) |
|---|---|---|---|---|---|---|---|
| UCL-12 | Hold (store) | Below Z = 0, on the axis; feeds up through the build floor's rim transfer port | Waterproof Stack 1 bore plug, Ø6 fill/drain to a dry-break coupling, `M1` sealed cassette with a Ø12 mm rim transfer port (0.25 % of end area, `#90`) | **PROPOSED:** refilling by hand becomes the largest share of human minutes per job | 6-sector feedstock/ingot carousel, rim louver ring, acoustic "tubes without walls" (`R156`) (`DESIGN DECISION`) | **PROPOSED:** stock held by species for the Release loop | Plinth core store (30). The portal (32) is its door variant and is not assumed |
| UCL-13 | Release | Below Z = 0; returns to the store | Reclaim through the same rim port | **GATE** `M-A2` and `U0-SELF-PHASE-INSERT` | Reservoir, pump, graphite bay (RH-1 envelopes only) | **PROPOSED:** whole objects come back, not loose grains | Closed-loop release and CPA reclaim; bin drawer 350 × 350 × 180 mm |
| UCL-18 | Host medium | Same plates, same electronics | Liquid for writing (density-matched, `S-VOL1`); dry air for calibration only | **GATE** roadmap `B3`: `OPH-T2` passes, or `OPH-T1` fails on lift (`B3-LIQUID-HOST`) | Liquid between the same wafers | **OPEN:** `FINAL_CHAMBER.md` writes in free levitation; light cannot write inside an opaque bulk | Liquid; volumetric or front mode chosen per job |

### `M07` Chassis, brake-free hard-stop lift and spine

| ID | Block | Fixed interface | Rung 1: Rev S | Trigger | Rung 2 (Freestanding) | Trigger | Rung 3 (Ultimate barrel) |
|---|---|---|---|---|---|---|---|
| UCL-01 | Build cylinder wall | Seats at Z = 0; length H | Stock DURAN Ø250 × 5, ID 240, on the lifting head | **PROPOSED:** `K-INCHAMBER-CAL` measured and the job needs a clear bore > 240 mm | RH-1 glass: Ø444 fixed rear, Ø464 rotating front, 4 mm wall | **PROPOSED:** the Ø0.4 m reference object needs ID ≥ 0.5 m for the 50 mm wall clearance | Ø920 × 8 tube, 252 mm clear of the work sphere |
| UCL-15 | Thermal | Heat leaves sideways or down; build floor never warmer than ceiling (`INS-15`) | Shell conduction, passive chimney; ceiling − floor +0.65 K; plinth heat at the build floor +0.19 K against a 0.05 K target (not met) | **GATE** `#89`: barrier under the lower plate | RH-1 intake filter and base bays (envelopes only) | **PROPOSED:** rides with `UCL-14` | 39 L water annulus, 8.2 MJ against the 5.3 MJ fault |
| UCL-17 | Access and interlock | Transmit gated off above listen level whenever the glass is open | Servo lift without brake, 265 mm in 2.5 s; head rests on two hardened stops at 240.00 mm, seat ±0.5 mm (±1.22 K of air), servo off, 0 W hold; on power loss the windings are shorted and the head sinks ~55 mm/s onto its stops (`#128`; part check REQUIRED) | **PROPOSED:** rides with `UCL-01` | RH-1 rotating front glass on V-rollers | **OPEN:** no access drawn on the barrel; the Rev S lifting head is the candidate | Not drawn. The icosahedral head opens at the crown |
| UCL-20 | Plinth shell | Coaxial; top flange carries the build floor | 313 × 294 mm chassis, CNC skeleton + white PA12 skins (`#118`) | **GATE** `#89`: coaxial cylinder Ø270–310 mm | RH-1 Ø460 body, 4 mm anodized shell | **PROPOSED:** rides with `UCL-01` | Ø1,240 × 550 mm, 5 mm aluminium |

### `M08` Metrology, sensing and safety interlocks

| ID | Block | Fixed interface | Rung 1: Rev S | Trigger | Rung 2 | Trigger | Rung 3 |
|---|---|---|---|---|---|---|---|
| UCL-07 | Receive and gap lock | Differential `AD7380`, reciprocity S = Sᵀ; one clock | `AD7380` fallback (the 1-bit path missed 72 dB at 60.9 dBc). 150 MHz PIO ring-length lock: 18,750 ticks, ±136 range, 107 ppm = 0.063 K per ring word (`#119` `SIMULATED`, `#129` host-tested) | None. Kept at every rung | Fibre-coupled interferometry; multi-carrier material ID (`INS-33`); fibre loop monitor as interlock (`DESIGN DECISION`) | None | Same channel, per pod (`OPEN`) |
| UCL-16 | Balance and flood interlock | Under the store, then under the machine | Bench Gate 0 cassette-flood interlock: an air-backed end at \|r\| ≥ 0.997 collapses to 0.11–0.43 when water is behind the wafer (`#124`, `#129`) | **GATE** `#84` (done), `#93`: load cells on the plinth I/O | Per-bottle cradles | **PROPOSED:** test S1; the machine weighed to 1 mg | Three load-cell feet |

## 3. Retired rows (closed in `#133`)

Each retired row keeps its ID, so citations still resolve. Nothing it held is lost: the result
that closed it is named, and its old content is quoted below.

| ID | Was | Closed by | Register |
|---|---|---|---|
| **UCL-04** Mid-plane module | RH-1 back-to-back plate stacks fed through a **Ø12 axial bore** in the lower crystal; the Desktop's undrilled wafer disagreed, and one of them had to change when `S-UNI1` closed | **`S-UNI1` closed it** (`#90`). A sealed `M1` cassette has an undrilled Ø200 wafer, a hard flat reflector annulus at r = 0.90, and a discrete Ø12 mm flush **rim** transfer port. It reaches 2.37× lift (12 ports) / 1.93× (36 ports). A retracted or mesh mid-plane gives 0.17–0.74×. A **permeable** floor is killed: 5th-percentile \|r\| 0.05–0.47 (`#124`). Wafers stay undrilled at every stack (`M01`). Light reaches the build zone through the `M05` windows and the `M02` routing, never through a bore. The 30 mm barrel collar becomes the barrel-scale `M1` cassette | `SIMULATED` (`#90`, `#124`) + `DESIGN DECISION` (`INS-47`) |
| **UCL-05** Gap actuator | ±1 mm travel, 0.02 mm steps, gap / c = 0.41 mm/K (`#79`), to ship with Rung 1 because the 160 kHz lift is an axial resonance (4.7–4.9× peak to trough over 1.07 mm); 0.79 mm/K at H = 460, 0.94 mm/K at H = 550 | **Drift is tracked in drive frequency, and the head rests on hard stops.** `#119` (`SIMULATED`): 150 MHz system clock, ring of 18,750 ticks, step of one ring word = 107 ppm = 0.063 K of air, ±3 K plus the ±0.5 mm seat needs 135 of 136 ticks. `#128` (`DERIVED`): no brake, servo off, 0 W hold, 240.00 mm stops, windings shorted for a ~55 mm/s safe sink. `#129` (host-tested firmware): ring-length lock, slew ≤ 2 ticks/frame. The stroke-scaling arithmetic stays valid and becomes a ring-range requirement per body: the range in ticks must cover ±3 K plus the seat tolerance at each H | `SIMULATED` + `DERIVED` + host-tested; bench `OPEN` |
| **UCL-09** EM channel | `U4-SPIRAL-TOROIDAL` / `U5-TOROID-COLLAR` gates. RH-1 three contrawound tori, Ø290 major, 44 turns, two feeds, in the plinth. Pod EM channel at the barrel | **`INS-09` / `INS-25`**: a toroid acts only on matter that links its core, and a quasi-static coil acts within about one coil radius. So the plinth tori reach nothing in the build zone. Rung 1 keeps the non-toroidal linear drive. The toroid idea moves to compute (`M03` Rung 2–3, `HOLO` `P_M` torus-manifold twin, `#123`). `M03`/`M04` take the freed plinth bays. `U4`/`U5` stay as optional experiments under `RUNG_DELETION_TABLE.json`. The pod EM channel at the barrel is not retired; it rides with `UCL-02` | `DERIVED` (`INS-25`) + `SIMULATED` twin (`#123`) |

## 4. Acoustic and fluid bounds after `#124`

From `holo/runs/s_rg1_crystal_screen_receipt.json` (`SIMULATED` plate FEM with water added mass,
duct-mode radiation; ends \|r\| 0.9 `ASSUMED`; lower wafer only). Pre-registered pass: ≥ 1.3× Pa/V
at 32–96 kHz, no tone below 0.9×.

| Arm | Pa/V over the bare 1 mm wafer (32, 64, 96, 128, 160 kHz) | Verdict |
|---|---|---|
| B: RG-1, 37.4 mm triangular lattice of Ø3 × 1 mm steel dots | 0.97, 1.08, 1.09, 0.95, 1.60 | **Killed** at ~1.08× in the band. It fails the 1.3× bar, and 128 kHz falls below 1×. |
| C1 / C2: the same mass placed at random | 0.67–1.08 in band, 1.85–1.96 at 160 kHz | The 160 kHz rise is the added mass, not the lattice. |
| D: bare **2 mm** wafer | **3.59, 3.84**, 0.55, 0.09, 0.44 | It wins at 32–64 kHz and loses above, where it is supersonic in water and the receipt's radiation model is rough. |
| End reflection | Air-backed 1 mm wafer with a 6 mm Al annulus: \|r\| ≥ 0.997 (5th percentile ≥ 0.998). Water behind the wafer: 0.11–0.43 | No crystal reflector is needed. The collapse is the `M08` flood signature. |

Consequences for the ladder:
- `M01` Rung 1 keeps the 1 mm wafer for air calibration. For liquid low-comb work it offers the
  2 mm wafer as a swap on the same Ø238 plug (`DESIGN DECISION`, `OPEN` until a bench sweep).
- The RG-1 row of the crystal sheet is closed.
- 128–160 kHz in water still needs either the 1 mm wafer or a non-axisymmetric design.

## 5. `M02` interconnect budget: copper → fibre ribbon → no cable

Everything in this section is computed by `module_ladder.interconnect_budget()` and tested in
`test_final_chamber.py`. The material constants are `DOCUMENTED`: silica E = 72 GPa; proof test
100 kpsi = 0.69 GPa; group index 1.468. Values marked "as recalled" are standards limits quoted from
memory and must be checked against the standard before any purchase.

### 5.1 The Rev S path it must fit (copied, read-only)

| Datum | Value | Source |
|---|---|---|
| Rolling service loop bend radius | 15 mm (rule `HDR39` ≥ 15) | `HA0Structure.umbilicalBendRadius` |
| Loop strip | 8 mm wide, 0.6 mm thick (`ASSUMED` FFC envelope) | `HA0Model` umbilical bodies |
| Stroke | 265 mm in 2.5 s; loop travels 132.5 mm | `system_constants.json` |
| Spine | 112 mm body, 2.5 mm wall, 154 mm rear plates | `HA0Lift.spineHalf / spineWall / spineRearHalf` |
| Duct slot | x −153 to −145 mm, y ±50 mm: 8 × 100 mm | `desktop_replicator_params.json` `derived.ductSlot*` |
| Plinth foot | z 0–76 mm; lower bezel top z 340 mm | `design.plinthTop`, `derived.lowerBezelTop` |
| Link length | ≤ 1.0 m (`DERIVED` upper bound: 0.15 m plinth run + 0.18 m loop + 0.64 m to the head top) | here |

The build-zone `M05` panels hang from Stack 3 and ride the head. Every panel signal therefore
crosses the moving joint. That joint is the whole problem.

### 5.2 Rung 2: a 12-fibre ribbon across the same loop (`DESIGN DECISION`, arithmetic `DERIVED`)

**What sets the fibre: bend reliability, not optics.** At the glass surface of a fibre bent to
radius R, the strain is ε = (d/2)/R. For long life, the design rule here is a bend stress of at
most 1/5 of proof stress (`DESIGN DECISION`, from fibre-reliability practice).

| Fibre | Stress / proof at the Rev S R = 15 mm | R_min at 1/5 proof | Fits the loop? |
|---|---|---|---|
| Standard 125 µm, 100 kpsi | 0.435 | 32.6 mm | **no** |
| 125 µm, 200 kpsi | 0.217 | 16.3 mm | no (by 1.3 mm) |
| 80 µm, 100 kpsi | 0.278 | 20.9 mm | no |
| **80 µm, 200 kpsi** (chosen) | **0.139** | **10.4 mm** | **yes** |
| 7-core MCF, 186 µm cladding (`ASSUMED` class) | 0.647 | 48.5 mm | no: static runs only |
| 105/125 µm multimode cure fibre | 0.435 | 32.6 mm | no |
| 400/440 µm multimode cure fibre | 1.53 (breaks) | 114.8 mm | no |

So the moving loop takes single-core 80 µm, 200 kpsi bend-insensitive fibre in a ribbon. Multi-core
fibre and photonic-crystal (hollow-core) fibre go only where a run is static and R ≥ 50 mm: inside
the plinth bays and inside the head. The alternative is to grow the loop to R ≥ 33 mm so that
standard G.657 ribbon fits. That is a keep-out request to `#132`, not a change made here.

| Quantity | Value | Check |
|---|---|---|
| Ribbon width, 12 × 250 µm | 3.0 mm, sharing the 8 mm strip with a narrowed power FFC | pass |
| Loss: 2 connectors × 0.5 dB (`ASSUMED`) + 6 half-turn bends × ≤ 0.0015 dB (G.657.A2 class, as recalled) + 1 m fibre | 1.01 dB, against a 6.2 dB 10GBASE-LR channel allocation (as recalled) → **5.19 dB margin** | ≥ 3 dB |
| Chromatic spread, 1 m SMF, 1 nm source | 0.018 ps against a 100 ps bit | Not a limit. A step-index multimode fibre would spread 55 ps (0.55 bit), so any multimode used is graded-index. |
| Lane-to-lane skew, 10 mm length mismatch | 0.049 ns against the 2 ns one-clock budget (0.007 PIO ticks) | pass |
| Crosstalk | Ribbon fibres are uncoupled. MCF option at an `ASSUMED` −30 dB/km: −60 dB at 1 m, so the margin to −20 dB is 40 dB | ≥ 20 dB |
| Traffic per `M05` panel: 1920 × 1080 × 8 bit × 60 Hz (`ASSUMED` SLM class) | 0.995 Gb/s on a 10 Gb/s lane | ≤ 0.8 |
| `K-1` pages to the head, 10⁵ bit × 1 kHz (`ASSUMED` readout) | 0.10 Gb/s | — |
| `M01` sense up, 18 ch × 4 MSa/s × 16 bit | 1.15 Gb/s | — |
| Fibre allocation | 6 panel lanes, bus down, bus up, clock, loop monitor (a break trips `M08`), **2 spare** | ≥ 1 spare |
| Optical power per lane | 10GBASE-LR class: ~1 mW average, ~2 mW peak (`DOCUMENTED` class), enclosed in the spine. Class 1 classification `OPEN` (IEC 60825-1, to verify) | — |

**Holograms cross as data, not as light.** In 1 m of fibre the optical phase moves 43.8 rad per
kelvin (`DERIVED`: (2π/λ)(dn/dT + nα)L at 1550 nm). A 0.1 K drift during a job therefore moves it
4.4 rad, more than π. Each stroke also re-bends the loop. A phase page relayed core by core through
a fibre bundle across a moving joint would decorrelate within one job. The budget records this as an
expected failure (`optical_phase_page_transport`). It is the reason for the architecture:
- The `K-1` crystal (`M04`) and the Sb₂S₃ co-processor (`M03`) do their optical work inside the
  plinth.
- Only digital results and the clock cross `M02`.
- Each `M05` panel re-creates its light field on its own SLM.

**Cure light stays `OPEN`.** No fibre that carries watts fits the Rev S loop (table above). Either
the source rides the head with the panels, or a static R ≥ 115 mm run is found for 400 µm fibre. In
both cases the source is a Class 4 source inside an `M08` interlock.

### 5.3 Rung 3: free-space axial relay, zero cables (`CLAIM`; arithmetic `DERIVED`)

The head moves only along Z, so a link that also runs along Z sees only a change of path length.

- **Beams.** Twelve collimated 1310 nm beams run parallel to the lift, from fixed emitters at the
  corner-piece top to receivers on the spine foot. They pass through the existing 8 × 100 mm duct
  slot.
- **Beam size.** For a Rayleigh range equal to the 0.70 m longest path, the waist is 0.54 mm and the
  beam radius at the far end is 0.76 mm.
- **Fit.** With a clear aperture of 3× the 1/e² diameter (4.6 mm) at an 8 mm pitch, twelve beams
  fit the 100 mm slot.
- **Alignment.** Each beam lands on a lensed photodiode, not a single-mode core, so the lateral
  tolerance is of order the beam, ~0.5 mm. That is far looser than the rail parallelism.
- **Alignment is `OPEN`.** Whether the spine's tilt during a move and at the seat stays inside that
  tolerance is the first bench question.

Inside the plinth and the head, routing becomes monolithic. Laser-written glass waveguides and
micro-optical relays replace ribbon and connectors (`CLAIM`).

### 5.4 Power without a cable (`DESIGN DECISION` inside a `CLAIM` rung)

The head load is `DERIVED` from Rev S README figures: Stack 3 comb at 0.39 W/ch, damper at
0.78 W/ch worst case, and ~1 W of logic, which comes to **8.0 W**.

**Power over fibre is rejected.** At ~25 % end-to-end efficiency (`DOCUMENTED` order), 8 W
delivered needs a ~32 W laser, which is a Class 4 source in the spine.

**Chosen: an inductive coupler at the seated hard stops.**
- During jobs the head rests on its stops with a 61.6 N seat. A coupler there transfers power
  through a fixed sub-millimetre gap, with no exposed contact in a wet machine.
- The 2.5 s move runs from a supercap. Interlock logic at ≤ 0.5 W needs ≤ 1.25 J.
- Power is therefore absent exactly when the head is away from its stops. That agrees with the
  `#128` rule that the head is passive on power loss.

### 5.5 What this asks of `#132` (keep-out requests, not edits)

1. The rolling loop carries a 3.0 mm ribbon beside a power FFC narrowed to ≤ 4.5 mm, at R = 15 mm.
   **Or**, preferred if the corner piece allows it, the loop grows to R ≥ 33 mm so that standard
   125 µm G.657 ribbon fits.
2. Keep the 8 × 100 mm duct slot clear along Z from the corner-piece top to the spine foot, as the
   Rung 3 beam corridor.
3. Reserve static fibre-bend envelopes of R ≥ 50 mm in the `M03`/`M04` plinth bays (MCF and
   hollow-core runs), and a `K-1` crystal bay.

## 6. Where `#81` and `#65` land (unchanged from `#91`)

**`#81`, Rev H (open front, rear magazine), `kimi-matter`.** Superseded in layout by the
2026-11-24 ruling: the store goes under the build cylinder, and the cylinder stays. Its content
carries over:
- The three stores by kind become `UCL-12`.
- The feed throat and separate reclaim become the rim-port option (`UCL-12`, after the retirement of
  `UCL-04`).
- A coaxial store does not shift the centre of mass rearward. The magazine shifted it 100 mm.
- An open front costs 1.2–2.8× chamber pressure, which is why the cylinder stays.

The Rev H files in `cad/desktop-replicator/` are untouched.

**`#65`, Ultimate cell CAD.** Every deliverable already exists:
- `ultimate_cell.py` (`#22`, 17 checks) and `final_chamber.py` (`#70`).
- The `thermal_dump` and `loop_bus` checks.
- `keeper_capacity`: an 8 cm³ rack.
- The SVGs and `final_chamber.step` (icosahedral head only).

The barrel has no B-rep STEP. Recommended to the CTO, as before:
- Close `#81` as superseded.
- Close `#65` as delivered.
- Open one small task for the barrel STEP.

Neither is closed here.

## 7. Open

- **Bench:** nothing in this file is measured.
  - First bench questions for `M02`: a 10⁵-cycle rolling-loop flex test of the 80 µm ribbon at
    R = 15 mm with a live power monitor, and the alignment of the free-space beams through a full
    stroke.
  - For `M07`: the ±0.5 mm seat and the shorted-winding sink.
- **`#132` manifest:** when `module_manifest.json` lands, the `matches_rev_s_manifest` check runs
  automatically. If its bay IDs differ, that manifest wins and this file follows.
- **Upgrade graph:** `twin/Design/upgrade_graph.json` has no Freestanding node and no `M02` fibre
  node, so every trigger above that needs one is PROPOSED. Not edited here.
- **Barrel items:** access (`UCL-17`), B-rep STEP, host medium (`UCL-18`), cure-light source (§5.2).
- **Ring range:** it must grow with H. At the barrel, ±3 K plus the seat tolerance needs a ring
  range sized there, because the barrel is drawn without stops. The `UCL-05` retirement moves the
  question; it does not answer it at H = 550 mm.
