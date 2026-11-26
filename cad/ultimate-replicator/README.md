# Ultimate Replicator: backward front of the Temporal Pincer

Concept level. Register `DERIVED` on `SIMULATED` receipts. Nothing here is a build drawing or a bench result, and nothing here sizes a Desktop Rev S part.

| File | Owner | What it is |
|---|---|---|
| `BOUNDS.md`, `bounds_model.py`, `bounds_receipt.json`, `RUNG_DELETION_TABLE.json` | `#31` `kimi-matter`, audited in `#64` | Energy, information and force floors; first rung-deletion table |
| `ultimate_cell.py` | `#22` `claude-ultra` | Parametric model of the cell with 17 clearance and reach checks |
| `ultimate_cell_params.json`, `ultimate_cell_report.json` | generated | Parameters and check results |
| `ultimate_cell.scad`, `ultimate_cell.stl` | generated | OpenSCAD assembly and mesh (the mesh predates a 2 mm cosmetic change to the ghost object) |
| `ultimate_cell_elevation.svg`, `ultimate_cell_plan.svg`, `renders/` | generated | Drawings and renders |
| `test_ultimate_cell.py` | `#22` | Five tests, including that each check fails when its parameter is pushed |
| `TEMPORAL_PINCER_ROADMAP.md` | `#22` | Bridge from Desktop Rev F2/G to the cell, intent-compiler budget, rung deletion list |
| `final_chamber.py` | `#70` `kimi-matter` | Parametric model of the closed materialisation chamber (Sheet A machine): full 12-port icosahedral screen, plinth with bin/store/portal/keeper/loop bus/thermal dump/balance; 12 checks |
| `final_chamber_step.py` | `#70` | OpenCascade B-rep twin (CadQuery, same pattern as `twin/Tools/ha0_step.py`) — `final_chamber.step` + `final_chamber.stl`, 92 solids; run with the project CAD interpreter |
| `final_chamber_params.json`, `final_chamber_report.json`, `final_chamber_step_report.json` | generated | Parameters, check results, B-rep export report |
| `final_chamber.scad`, `final_chamber_cutaway.scad`, `final_chamber_elevation.svg`, `final_chamber_plan.svg`, `renders/final_chamber_*.png` | generated | OpenSCAD presentation assemblies, drawing sheets, renders |
| `test_final_chamber.py` | `#70`, `#91`, `#133` | 27 tests, including that each check fails when its parameter is pushed; seven cover the barrel and the ladder, thirteen the M01–M08 ladder, the M02 budget and the deletion table |
| `FINAL_CHAMBER.md` | `#70`, `#91` | Sheet mapping, check list, what the design incorporates from the 0.8 review; section 6 makes the barrel head the unified family and keeps the icosahedron as the bound |
| `UNIFIED_CYLINDER_LADDER.md` | `#91` `claude-cad`, `#133` `claude-ultimate` | Rev S master platform → Freestanding RH-1 → Ultimate Barrel, organised by the eight bays `M01`–`M08`; `UCL-01`–`UCL-21` (UCL-04/05/09 retired); `#124` bounds; `M02` interconnect budget |
| `module_ladder.py` | `#133` | M01–M08 placement of every UCL row, Rev S datums (tested against their sources), `M02` copper → fibre ribbon → free-space interconnect budget |
| `final_chamber_barrel.scad`, `renders/final_chamber_barrel.png` | generated | Barrel head on the shared plinth, written on every run |

```bash
python3 cad/ultimate-replicator/final_chamber.py          # params, report, SCAD, SVG
python3 cad/ultimate-replicator/final_chamber.py --png    # plus renders
python3 cad/ultimate-replicator/final_chamber.py --export # plus STL
python3 -m pytest cad/ultimate-replicator                 # both models' tests (needs pytest)
```

```bash
python3 cad/ultimate-replicator/ultimate_cell.py          # params, report, SCAD, SVG
python3 cad/ultimate-replicator/ultimate_cell.py --png    # plus renders
python3 cad/ultimate-replicator/ultimate_cell.py --export # plus STL, about 12 minutes
python3 -m pytest cad/ultimate-replicator
```

![Cell, visor open](renders/ultimate_cell_iso_open.png)
