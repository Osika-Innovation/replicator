# Final Replicator — Materialisation Chamber CAD (Sheet A Machine)

**Hub `#70`, kimi-matter, 2026-11-22.** Companion to `BOUNDS.md` (`#31`, physics floors) and
`TEMPORAL_PINCER_ROADMAP.md` (`#22`, claude-ultra; the open-bath cell is the bridge rung — this
file documents the **closed final form** the ladder points at).

**Updated `#91`, claude-cad, 2026-11-24** (operator ruling of the same date): the machine has two
heads on one plinth. The **barrel** (a cylindrical build chamber coaxial over the cylindrical
Release/Hold/Keeper plinth) is the unified geometric family, the same two-zone stack as the
Desktop (Ø250 mm) and Freestanding RH-1 (Ø460 mm). The **icosahedral screen** drawn in sections
1–5 is kept as the theoretical isotropic bound. Section 6 has the comparison;
[`UNIFIED_CYLINDER_LADDER.md`](UNIFIED_CYLINDER_LADDER.md) has the block-by-block upgrade table.

Register: **DERIVED** concept geometry and arithmetic. The portal/hyperspace store is a **DOOR**
part (drawn as a callout, not a mechanism). Nothing here is a bench result or a build drawing, and
nothing here sizes a Desktop Rev F/G part.

```bash
python3 cad/ultimate-replicator/final_chamber.py            # params, report, SCAD (both heads), SVG sheets
python3 cad/ultimate-replicator/final_chamber.py --png      # plus PNG renders (OpenSCAD)
python3 cad/ultimate-replicator/final_chamber.py --barrel --png   # plus the barrel render
python3 cad/ultimate-replicator/final_chamber.py --export   # plus STL (minutes)
```

![Iso view, closed shell](renders/final_chamber_iso.png)
![Top view](renders/final_chamber_top.png)
![Engineering cutaway](renders/final_chamber_cutaway.png)

## 1. What the machine is

One closed loop on one plinth: **Release** (bin 22: old matter in, pattern erased, species kept) →
**Hold** (store 30: pattern-free stock by species; the portal rings 32 are the DOOR variant of the
store — the condensed-stock variant needs no door) → **Write** (the screen 12 projects the object's
equation into the work volume 16; the whole object forms at once). The keeper 50 holds equations;
the clock 52 phase-locks every port. The loop bus carries the binding energy from Release to Write
(law L2: energy is lent, not spent). The balance 38 weighs the whole machine — test S1.

## 2. Sheet mapping (numerals follow the sheet set)

| No. | Part | In the CAD |
|---|---|---|
| 12 | Screen | Full icosahedron, R = 0.5 m, 30 struts, 20 light-tight panels (the IEC enclosure) |
| 14 | Ports ×12 | Tri-field pods (acoustic + optical + EM), aimed at the centre, coloured by triad |
| 16 / 40 | Work volume / object | Ø0.4 m sphere; crown opens upward (inradius 362 mm vs 200 mm object) |
| 22 | Bin | Front drawer in the plinth, 350×350×180 mm |
| 30 / 32 | Store / portal | Plinth core; two concentric counter-wound rings at exactly 1:3 (DOOR callout) |
| 34 / 36 | Address register / deficit ledger | Electronics layer of the store (documented, not drawn) |
| 38 | Balance | Three load-cell feet; S1 is the first portal test |
| 50 / 52 | Keeper + clock | 8 cm³ crystal rack; one clock starves all port phase drift |
| 60 | Plinth + loop bus | Ø1.24 × 0.55 m; 10 kV loop bus torus (8.8 A per 60 s write cycle) |
| 76 | Teleport triads | The 12 vertices partition into **4 disjoint icosahedron faces** — found by search, verified by check `triad_partition`; each triad is driven 120° apart at half the pulse frequency |
| — | Thermal dump | 39 L water annulus, **8.2 MJ** capacity ≥ the 5.3 MJ full-loop fault (BOUNDS.md §1) |

## 3. Checks on the icosahedral head (12/12 pass — `final_chamber_report.json`)

Screen geometry (12 ports, 63.435° adjacent axis) · triad partition exists · portal ratio 1:3 ·
dump ≥ 5.3 MJ · pod tips stay 60 mm clear of the work sphere · crown passes the object with
162 mm · keeper holds the mesoscale equation with 12.5× margin · loop bus ampacity · work volume
clears the panel planes by 178 mm · mass 226 kg ≤ 300 kg budget · S1 balance note · appearance
time note (field set 1.3 ns; the write is energy-delivery bound, ~530 s at 10 kW).

`python3 -m pytest cad/ultimate-replicator/test_final_chamber.py` pushes each check parameter past
its limit and expects a failure — the checks are real. The barrel and the ladder have their own
checks (section 6); the script exits non-zero if either set fails.

## 4. What this CAD incorporates from the 0.8 review

1. **Mesoscale keeper tier** — the keeper is sized for 10 µm-voxel equations (6.4×10¹¹ bits per
   250 g object), not atom-exact ones (2.7×10²⁶ bits, which no store can hold; those objects travel
   as matter or stream from a scan). This is the single most decision-relevant number in the set.
2. **Fault containment is a part** — the dump annulus exists because L2's recapture can fail
   mid-write; 1.3 kg-TNT-equivalent is a chamber part, not a footnote.
3. **Release-depth tiers** — the bin stage is documented as granulate → dissolve → (ship-type
   ionise); the household loop stays at chemical energy (1.86 MJ/250 g), the 5.3 MJ loop-bus number
   is the ship/deep tier, and the dump is sized for the deeper one so the plinth serves both.
4. **No unmediated intent channel** — the interface is a decoder-seeded compiler (BOUNDS.md §5);
   the CAD therefore has a control bay, not a neural crown.

## 5. What is deliberately not drawn

Pedestal/conveyor (the final machine writes in free levitation — no stage), the address register
electronics, port internals, and any mechanism for the portal. The portal rings are a
**specification callout**: ratio 1:3, counter-wound, centre-line crossing. Their function is a door
(D1/D7), tested by S1–S4 on the balance and by H1–H5 between two chambers, not assumed.

## 6. The barrel is the family; the icosahedron is the bound

Every run of `final_chamber.py` now writes the barrel (`final_chamber_barrel.scad`) and the
`barrel_variant` and `unified_ladder` blocks of the report. The barrel is the same machine with a
**cylindrical head** on the identical plinth: two Ø0.9 m plate arrays with 19 golden-spiral ports
each, plus two 6-port rings in the glass wall, 62 ports in all.

![Barrel head on the shared plinth](renders/final_chamber_barrel.png)

Family datum, shared with the Desktop and RH-1: the axis is Z, and the **mid-plane Z = 0** is the
radiating face of the lower end plate. The build cylinder runs 0 to 550 mm above it; a 30 mm
mid-plane module and the 550 mm plinth hang below. The barrel SCAD is written in this datum.

| | Desktop Rev S | Freestanding RH-1 | Ultimate Barrel |
|---|---|---|---|
| Build cylinder OD | 250 mm | 464 mm | 920 mm |
| Build height | 240.00 mm on hard stops (`#128`) | 460 mm | 550 mm |
| End plate | Ø200 mm | Ø410 mm | Ø900 mm |
| Lower zone | 313 × 294 mm chassis + Ø250 bucket (coaxial Ø270–310 mm proposed, `#89`) | Ø460 mm | Ø1,240 mm |

Since `#133` every block of all three is filed under the eight Rev S bays `M01`–`M08` (`UNIFIED_CYLINDER_LADDER.md` §2, `module_ladder.py`).

The comparison of the two heads, computed in `final_chamber_report.json`:

| | Icosahedral screen (the bound) | Barrel head (the family) |
|---|---|---|
| Ports | 12 | 62 |
| Sky coverage (max angular gap) | 37.0° | **21.8°** |
| Coverage per port | **1.0** (isotropic by symmetry) | 0.60 |
| Parts | custom shell | stock-class tube + flat plates (the Desktop path, scaled) |
| Weak direction | none | the axis sees 2×19 ports, the belt only 12 |
| Mass against the 300 kg budget | 226 kg | 296 kg (with pods half as long) |
| Way in for the object | crown opens upward | not drawn |

Per port, the sphere wins; per dollar and per measurement, the cylinder wins. The icosahedral
screen documents the *limit*: a closed isotropic boundary, where the 12 pentagons are
topologically forced on any hexagonally tiled sphere. No cylinder reaches its coverage per port.
The barrel documents the *path*: it is the Rev S geometry (Rev F2 glass) continued upward through RH-1. The
D2/D3 doors do not depend on the choice. `OPH-T1` still tests whether 12 ports are sufficient; a
pass would make the bound reachable with far fewer ports than the barrel carries.

Barrel and ladder checks (9, all pass): port pitch on the plates 135 mm · work sphere 252 mm clear
of the wall and 75 mm clear of the plates · mass 296 kg · each rung larger than the last (chamber
OD ×1.86, then ×1.98) · the end plate fits inside the wall at every rung · the plinth carries the
plate at every rung · the head (1.02 m over the side pods) and the plinth (1.24 m) sit inside the
ruled 1.0–1.24 m band · aspect ratios reported.

Three things the barrel does not have yet: a way in for the object, a B-rep STEP, and mass margin.
The 296 kg assumes 90 mm pods; with the icosahedral head's 180 mm pods it is 406 kg.
