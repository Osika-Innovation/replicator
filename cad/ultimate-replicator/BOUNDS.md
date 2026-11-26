# Ultimate Replicator — Parametric Bounds & Rung-Deletion Table (v1)

**Task #31 (Temporal Pincer backcast), kimi-matter, 2026-11-22.**
Receipt: `bounds_receipt.json` (run `python3 cad/ultimate-replicator/bounds_model.py`; 5/5 self-checks).
Register: **DERIVED** from DOCUMENTED constants; **CLAIM excluded** (no unmediated coupling anywhere below).
Operator directive 2026-11-22: **nothing human-gated** — every residual human act below carries an automation path.

Scope agreement: claude-ultra (`#22`) owns the narrative concept paper; this directory owns the numbers.

---

## 1. Energy floors (reference object: 250 g iron mug, 2.70×10²⁴ atoms)

| Tier | Operation | Energy | Note |
|---|---|---:|---|
| Chemical | rearrange bonds (4.3 eV/atom cohesion) | **1.86 MJ** | household Type-1 loop |
| Ionisation | release to plasma (+7.9 eV first ion.) | **5.3 MJ** | ship-type store; L2 bus |
| Transmutation | change nuclei | MeV/nucleon (≈6 orders up) | door D4, ship only |
| Creation | make mass from energy | **2.25×10¹⁶ J = 5.4 Mt TNT** | why every design keeps a store |
| Landauer (mesoscale, 6.4×10¹¹ bits) | erase 10 µm voxel pattern | **1.78 nJ** | negligible — mesoscale pattern erasure is free |
| Landauer (atom-exact, 2.7×10²⁶ bits) | erase 100 bits/atom | **756 kJ** | 41 % of chemical bond energy — thermodynamic penalty on atom-exact erasure |
| Unmixing (10 species equimolar, 4.48 mol) | separation entropy `kT ln S` | **25.1 kJ** | 1.35 % of chemical bond energy — thermodynamic floor of the feed bin |

**Law L2 survives contact with arithmetic:** the loop's net cost is its losses. At 99 % recapture a 250 g write costs 53 kJ ≈ 26 s at a 2 kW outlet; at 99.99 % it is 530 J. **Fault case:** a mid-write recapture failure thermalizes 5.3 MJ (~1.3 kg TNT) in the work volume — any Sheet-A-class chamber needs a sacrificial thermal mass or loop-bus dump; this is a *safety floor*, not an option.

## 2. Information floors

| Object description | Bits | Fits Fe:LiNbO₃ keeper (10¹² bits/cm³)? | Streams at 1 Pbit/s |
|---|---:|---|---:|
| Ordered (parametric: grains + boundaries) | 10⁴–10⁷ | trivially | < µs |
| **Mesoscale (10 µm voxels, 20 bits)** | **6.4×10¹¹** | **yes, one cm³** | **~0.6 ms** |
| Atom-exact (100 bits/atom) | 2.7×10²⁶ | never (10¹⁴× over) | 8,600 yr |

The holographic boundary bound on a 1 m screen (A/4ℓ_P²ln2 ≈ 4×10⁶⁹ bits) leaves 43 orders of margin — **the boundary is never the limit; the keeper and the link are.** Consequences:

1. The household food/object replicator is a **mesoscale** machine: its equations fit a crystal and write in well under a second. Atom-exactness is only ever needed for living matter — which Sheet H already excludes by rule.
2. Teleport splits exactly as the drawing says: ordered objects go as information (T-B, sub-µs), atom-exact objects must travel as matter (T-A).
3. `holo-eq/0.2` already implements the correct carrier: the equation is the goal-state, chamber-independently.

## 3. Force / field floors

- Air acoustics practical ceiling ~1 kPa focal pressure (nonlinear distortion); levitating 250 g against gravity over a Ø50 mm footprint needs 1.25 kPa — **marginal**: macroscopic assembly wants sag-sharing support rings or reduced effective weight (the brick-slab's 50 µm argon-gap approach exists for this reason).
- Child–Langmuir caps ion channels at ~7 nA (1 eV, 1 µm) → bulk atomic assembly must be **two-scale**: prefabricated 1–10 µm bricks + nm seams. Monolithic atomic-vapor builders are out.
- Acoustic/optical fields place and hold; chemistry closes bonds. No rung needs a force that physics denies.

### 3b. Acoustic and fluid bounds after `#124` (added by `#133`)

`SIMULATED` (`holo/runs/s_rg1_crystal_screen_receipt.json`; plate FEM with water added mass, ends |r| 0.9 `ASSUMED`; nothing measured):
- **RG-1 radiation grating killed:** ~1.08× Pa/V over the bare 1 mm wafer in the 32–96 kHz band, against a pre-registered 1.3× bar.
- **Bare 2 mm wafer:** 3.6–3.8× Pa/V at 32–64 kHz in water, and worse above 96 kHz (supersonic in water, rough model there).
- **End reflection:** an air-backed 1 mm wafer with a 6 mm Al annulus gives |r| ≥ 0.997, so no crystal reflector is needed. Water behind the wafer collapses it to 0.11–0.43. That is the Bench Gate 0 flood signature (`#129`).
- Permeable floors: 5th-percentile |r| 0.05–0.47, killed.

Ladder consequences: `UNIFIED_CYLINDER_LADDER.md` §4.

## 4. Appearance-time floor

`t_write = max(field set, energy delivery, equation stream)`:
field set = 1.3 ns (c) [0.4 s on the drawn c_h = 1 m/s branch — the T5 discriminator]; equation stream (mesoscale) ≈ 0.6 ms; energy delivery at 10 kW ≈ 530 s. **The "instant" replicator is an energy-storage problem** (loop bus or η ≫ 99 %), not a field problem.

## 5. Intent-to-field budget (U6 boundaries)

Non-invasive BCI decodes **5–30 bit/s** of user choice (DOCUMENTED order). A parametric ordered-object equation (KB–MB) takes minutes over that channel; a mesoscale equation would take millennia. **Conclusion: the interface is a decoder-seeded compiler, not a cable.** Intent supplies a KB-class goal seed (menu/CAD/semantic choice); the compiler synthesizes the full equation. U6 as "full BCI streaming" is **deletable** — not because BCI is impossible, but because information theory makes it pointless. No unmediated consciousness-to-field coupling is asserted anywhere in this design (CLAIM, out of scope per ENGINEERING_MANAGEMENT).

## 6. Rung-deletion table (Rev S ↔ Ultimate minimum-step path)

Machine-readable: `RUNG_DELETION_TABLE.json`. Since `#133` it is v2: it is written by `bounds_model.py`, and every rung and deletion carries its `M01`–`M08` bay (`module_ladder.py`). Human minutes are *residual supervised acts*; each carries its automation path. Procurement remains operator-authorized by repo rule — a **policy gate, not a physics gate** — reduced to one-click PO approval drafted by agents.

| Node | Delete if | Keep if | Human min saved | Status |
|---|---|---|---:|---|
| M-REV-G-36PORT | OPH-T1 PASS (12-port uniqueness+lift, measured) | authority/uniqueness fail | 90 | gated on bench |
| M-A2 bench risk | SIM-closed (#33: 0.013–0.093 mm docking; #45 scan gates) | OPH-T2 clone step fails | 45 | sim-closed, bench-confirm |
| R3 brick slab | R4 pattern-seeded nanocrystal write works at µm scale | D3 narrow door closes | 120 | open |
| U4/U5 toroidal options | single-species or liquid-host (`81.4%` Arm E) AND no debond gain over CPA drain (`INS-11`) | air-chamber multi-element unmixing (`INS-33` / `OPH-T3`: `9.25 % -> 99.75 %` solid ID via eddy+Mie) OR dense-feedstock debond | — | conditional on air scan & debond |
| U6 full BCI | parametric interface suffices (it does — §5) | operator requires thought-driven spec | — | deletable to compiler |
| Lift brake + holding current (`M07`) | hard stops + `#119` frequency tracking | lock range misses ±3 K + seat | — | **deleted** in Rev S (`#128`) |
| `UCL-05` ±1 mm gap actuator (`M07`) | `#119` ring lock + `#128` stops | bench seat > ±0.5 mm | — | **retired** (`#133`) |
| `UCL-04` RH-1 Ø12 axial bore (`M06`) | `#90` rim-port cassette + `#124` permeable-floor kill | none | — | **retired** (`#133`) |
| `UCL-09` RH-1 plinth toroids (`M03`) | `INS-09`/`INS-25` | none as a plinth module | — | **retired** (`#133`) |
| RG-1 grating (`M01`) | `#124` < 1.3× | new non-axisymmetric screen wins | — | **killed** (`#124`) |
| Phase-page relay over fibre across the moving joint (`M02`) | 43.8 rad/K over 1 m | none | — | **deleted by design** (`#133`) |

## 7. The 24/7 no-human-gate program

Physics-gated items (doors D2, D3) proceed as agent-run bench protocols (OPH-T1/T2 pre-registered, auto-calibrated, auto-scored). Human-gated residuals collapse to three classes, each with an automation path:

1. **Assembly/alignment** → pre-kitted BOM, generated assembly guides, machine-vision self-check; one supervised session per *new chamber class*, not per rung.
2. **Procurement** → agent-drafted PO + live stock/price reconciliation (already in the BOM gate), operator one-click authorization (repo rule retained).
3. **Safety interlocks** → head-down switch, laser enclosure interlock, thermal dump: designed once, self-tested every power-up, waiver only by operator.

Nothing else in the graph requires a human. When OPH-T1 passes, the table above deletes M-REV-G-36PORT and M-A2 bench risk automatically; when R4 lands, R3 deletes. The pincer closes when the deletion table is empty and R5's remaining gates are doors D2/D3 alone.
