"""M01-M08 module ladder and the M02 interconnect budget (hub #133, INS-47).

The Ultimate Replicator is organised by the same eight fixed-datum bays as the living Rev S
master CAD (cad/desktop-replicator/, read-only here). This file:

  * copies the Rev S datums it depends on from their sources (REV_S, checked by the tests against
    coordination/system_constants.json, desktop_replicator_params.json and the twin CAD source),
  * maps every UCL row of UNIFIED_CYLINDER_LADDER.md to exactly one module, or to a retirement,
  * computes the M02 "zero cables in final" budget: Rung 1 copper -> Rung 2 fibre ribbon across
    the Rev S rolling service loop -> Rung 3 free-space axial relay.

Register: DERIVED arithmetic on DOCUMENTED material constants and copied Rev S geometry. The
design choices are marked DESIGN DECISION; Rung 3 as a whole is a CLAIM. Nothing is MEASURED.

    python3 cad/ultimate-replicator/module_ladder.py      # prints the budget and the checks
"""
from __future__ import annotations

import json
import math
import re
from dataclasses import asdict, dataclass, replace
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

# ---------------------------------------------------------------- Rev S datums (copied, read-only)

REV_S = {
    # coordination/system_constants.json desktop_geometry
    "nominal_mass_kg": 17.08,
    "gap_mm": 240.0,
    "glass_cylinder_id_od_mm": [240.0, 250.0],
    "wafer_diameter_mm": 200.0,
    "lift_stroke_mm": 265.0,
    "lift_move_s": 2.5,
    "envelope_mm": [379.0, 294.0, 644.0],
    "holding_heat_w_during_jobs": 0.0,           # lift_hold, #128
    "seat_tolerance_mm": 0.5,                    # lift_hold, #128
    "power_loss_sink_mm_s": 55.0,                # lift_hold.power_loss text, #128 (windings shorted)
    # coordination/system_constants.json clock_and_bus (#119 / #129)
    "sys_clk_hz": 150_000_000,
    "ring_lock_n_ref_ticks": 18750,
    "ring_lock_range_ticks": 136,
    "sync_skew_max_ns": 2.0,
    "spinal_bus_mbps_range": [50, 150],
    # cad/desktop-replicator/desktop_replicator_params.json
    "plinth_top_mm": 76.0,                       # design.plinthTop: plinth foot z = 0..76
    "lower_bezel_top_mm": 340.0,                 # derived.lowerBezelTop
    "duct_slot_mm": [-153.0, -145.0, 50.0],      # derived.ductSlot0/1/2: x span and +-y half width
    # twin/Sources/FieldCore/CAD (read-only; owned by #132 claude-cad)
    "service_loop_bend_radius_mm": 15.0,         # HA0Structure.umbilicalBendRadius, HDR39 >= 15
    "service_loop_strip_mm": [8.0, 0.6],         # HA0Model umbilical boxes (width, thickness), ASSUMED FFC
    "spine_half_width_mm": 56.0,                 # HA0Lift.spineHalf (112 mm body)
    "spine_wall_mm": 2.5,                        # HA0Lift.spineWall
    "spine_rear_half_mm": 77.0,                  # HA0Lift.spineRearHalf (154 mm plates)
}


def rev_s_sources() -> dict:
    """Read the live Rev S sources (read-only) so the tests can prove REV_S is still a copy."""
    out: dict = {}
    g = json.loads((ROOT / "coordination/system_constants.json").read_text())
    dg, cb = g["desktop_geometry"], g["clock_and_bus"]
    out.update({k: dg[k] for k in ("nominal_mass_kg", "gap_mm", "glass_cylinder_id_od_mm",
                                     "wafer_diameter_mm", "lift_stroke_mm", "lift_move_s", "envelope_mm")})
    out["holding_heat_w_during_jobs"] = dg["lift_hold"]["holding_heat_w_during_jobs"]
    out["seat_tolerance_mm"] = dg["lift_hold"]["seat_tolerance_mm"]
    m = re.search(r"~?(\d+(?:\.\d+)?) mm/s", dg["lift_hold"]["power_loss"])
    out["power_loss_sink_mm_s"] = float(m.group(1)) if m else None
    out.update({k: cb[k] for k in ("sys_clk_hz", "ring_lock_n_ref_ticks", "ring_lock_range_ticks",
                                    "sync_skew_max_ns", "spinal_bus_mbps_range")})
    pj = ROOT / "cad/desktop-replicator/desktop_replicator_params.json"
    if pj.exists():
        p = json.loads(pj.read_text())
        out["plinth_top_mm"] = float(p["design"]["plinthTop"])
        out["lower_bezel_top_mm"] = float(p["derived"]["lowerBezelTop"])
        out["duct_slot_mm"] = [float(p["derived"][f"ductSlot{i}"]) for i in range(3)]
    cad = ROOT / "twin/Sources/FieldCore/CAD"
    for key, fname, pat in (("service_loop_bend_radius_mm", "HA0Structure.swift", r"umbilicalBendRadius\s*=\s*([\d.]+)"),
                            ("spine_half_width_mm", "HA0Lift.swift", r"spineHalf\s*=\s*([\d.]+)"),
                            ("spine_wall_mm", "HA0Lift.swift", r"spineWall\s*=\s*([\d.]+)"),
                            ("spine_rear_half_mm", "HA0Lift.swift", r"spineRearHalf\s*=\s*([\d.]+)")):
        f = cad / fname
        if f.exists():
            m = re.search(pat, f.read_text())
            if m:
                out[key] = float(m.group(1))
    return out


# ---------------------------------------------------------------- the eight bays

MODULES = [
    ("M01", "Boundary stacks (Stacks 1/2/3, O238 bore-plug datum)",
     "undrilled O200 x 1 Borofloat (2 mm liquid option, #124: 3.6-3.8x Pa/V at 32-64 kHz), 6 PZT-8 per stack, "
     "HAPTIC PCB, rim pogo pins", "MEASURED parts / SIMULATED response",
     "18-port lamina or optically addressed transducer tile on the same O238 plug", "DESIGN DECISION",
     "~1e5-pixel optically gated / phoxonic (X-1) aperture plate", "CLAIM"),
    ("M02", "Interconnect and signal/energy routing",
     "rolling copper service loop in the right corner piece (R 15 mm, 8 mm strip) + rim pogo pins, 18 V, "
     "SpinalBus 50-150 Mbps", "DERIVED (CAD)",
     "12-fibre ribbon across the same loop: 6 panel lanes, bus down/up, optical clock, loop monitor, 2 spare; "
     "copper kept for power only", "DESIGN DECISION",
     "free-space axial relay through the duct slot + inductive power at the seated stops: zero cables", "CLAIM"),
    ("M03", "Compute core (plinth compute bay)",
     "RP2350B Prime-Edge (59,548 B < 60 kB) + M.2 Prime-Core", "SIMULATED / host-tested",
     "hybrid Sb2S3 photonic tensor co-processor; analog light stays in the plinth, results cross M02 as data",
     "DESIGN DECISION", "all-optical toroidal / wave compute core (HOLO P_M twin, #123)", "CLAIM"),
    ("M04", "Pattern and equation memory (plinth memory bay)",
     "flash / host .holo / HLEQ v1", "DERIVED",
     "K-1 angle-multiplexed Fe:LiNbO3 volume-grating store (~1e5 bit/page)", "Documented components; integration OPEN",
     "petabit-class 3D holographic crystal memory (1 cm3, R138)", "CLAIM"),
    ("M05", "Six internal rear panels (180 deg, r_in 108.5 mm)",
     "passive Al Pinna baffles + TMP117/RH, clear windows; build-zone panels hang from Stack 3 and ride the head",
     "DERIVED (CAD)",
     "fibre-fed single-shot volumetric hologram projectors, one SLM per panel, pages sent as data", "DESIGN DECISION",
     "active programmable metasurface panels (R141, R084)", "CLAIM"),
    ("M06", "Lower storage bucket and matter feed (O250 x 5 DURAN)",
     "waterproof Stack 1 bore plug, O6 fill/drain, M1 sealed cassette with O12 rim transfer port (#90)",
     "SIMULATED (S-UNI1)",
     "6-sector feedstock carousel + rim louver ring + acoustic tubes without walls (R156)", "DESIGN DECISION",
     "closed-loop release and CPA reclaim bin", "CLAIM"),
    ("M07", "Chassis, brake-free hard-stop lift and spine",
     "Rev S 17.08 kg, 240.00 mm hard stops, 0 W hold, windings-shorted 55 mm/s sink (#128)", "DERIVED (CAD)",
     "same bay topology, parametric scale to Freestanding", "DERIVED",
     "same bay topology at the Ultimate barrel", "DERIVED"),
    ("M08", "Metrology, sensing and safety interlocks",
     "AD7380 HAPTIC + 150 MHz PIO ring-length lock (#119/#129) + Bench Gate 0 flood interlock (#117/#129)",
     "SIMULATED / host-tested",
     "fibre-coupled interferometry, multi-carrier material ID (INS-33), fibre loop monitor", "DESIGN DECISION",
     "same, per pod", "OPEN"),
]

MODULE_IDS = [m[0] for m in MODULES]

# Every UCL row lands in exactly one bay. Retired rows keep their ID and say what superseded them.
UCL_TO_MODULE = {
    "UCL-01": "M07", "UCL-02": "M01", "UCL-03": "M01", "UCL-06": "M01", "UCL-07": "M08",
    "UCL-08": "M05", "UCL-10": "M03", "UCL-11": "M04", "UCL-12": "M06", "UCL-13": "M06",
    "UCL-14": "M02", "UCL-15": "M07", "UCL-16": "M08", "UCL-17": "M07", "UCL-18": "M06",
    "UCL-19": "M03", "UCL-20": "M07", "UCL-21": "M02",
}
RETIRED = {
    "UCL-04": {"was": "RH-1 back-to-back plate stacks fed through a O12 axial bore",
               "by": "M06 + M01: M1 sealed cassette with a O12 rim transfer port (#90 S-UNI1 2.37x / 1.93x), "
                     "undrilled wafers at every stack, light routed through windows not bores (M05/M02)",
               "register": "SIMULATED (#90) + DESIGN DECISION (INS-47)"},
    "UCL-05": {"was": "+-1 mm / 0.02 mm gap actuator riding with Rung 1",
               "by": "M07 + M08: head on 240.00 mm hard stops, 0 W hold, no brake (#128); thermal gap/c drift "
                     "tracked in drive frequency by the 150 MHz PIO ring-length lock, 18,750 ticks, "
                     "107 ppm = 0.063 K per ring word (#119/#129)",
               "register": "SIMULATED (#119) + DERIVED (#128) + host-tested firmware (#129)"},
    "UCL-09": {"was": "RH-1 three contrawound toroids in the plinth (and the U4/U5 EM options as a rung module)",
               "by": "INS-09 / INS-25: a toroid acts only on matter that links its core; Rung 1 keeps a non-toroidal "
                     "linear drive; the toroidal idea moves to compute (M03 Rung 2-3, HOLO P_M twin #123); "
                     "M03/M04 take the plinth bays",
               "register": "DERIVED (INS-25) + SIMULATED twin (#123)"},
}
# UCL-21 is new in #133: the M02 interconnect row (copper -> fibre ribbon -> free-space relay).


def module_ladder() -> dict:
    out: dict = {"register": "bookkeeping; status per rung as listed",
                 "modules": [dict(id=m[0], name=m[1], rung1=m[2], rung1_status=m[3], rung2=m[4],
                                  rung2_status=m[5], rung3=m[6], rung3_status=m[7],
                                  ucl_rows=sorted(k for k, v in UCL_TO_MODULE.items() if v == m[0]))
                             for m in MODULES],
                 "retired": RETIRED}

    def add(name, value, limit, ok, note=""):
        out[name] = {"value": value, "limit": limit, "pass": bool(ok), "note": note}

    ids = [f"UCL-{i:02d}" for i in range(1, 22)]
    placed = set(UCL_TO_MODULE) | set(RETIRED)
    add("every_ucl_row_placed", sorted(set(ids) - placed), "no UCL row without a module or a retirement",
        placed == set(ids) and not (set(UCL_TO_MODULE) & set(RETIRED)))
    add("modules_are_m01_m08", MODULE_IDS, "exactly M01..M08, in order",
        MODULE_IDS == [f"M{i:02d}" for i in range(1, 9)] and set(UCL_TO_MODULE.values()) <= set(MODULE_IDS))
    add("every_module_has_a_row", [m for m in MODULE_IDS if m not in UCL_TO_MODULE.values() and m != "M04"],
        "every bay carries at least one UCL row (M04 carries UCL-11)",
        all(m in UCL_TO_MODULE.values() for m in MODULE_IDS))
    manifest = ROOT / "cad/desktop-replicator/module_manifest.json"
    if manifest.exists():          # #132 output; checked when it lands, never written here
        try:
            mm = json.loads(manifest.read_text())
            got = sorted({str(x.get("id", x.get("module", ""))) for x in (mm.get("modules", mm) if isinstance(mm, dict) else mm)
                          if isinstance(x, dict)})
        except Exception as e:      # malformed or in-progress manifest: report, do not guess
            got = [f"unreadable: {e}"]
        add("matches_rev_s_manifest", got, "the #132 manifest names the same eight bays",
            set(MODULE_IDS) <= set(got), "cad/desktop-replicator/module_manifest.json (#132)")
    out["all_pass"] = all(c["pass"] for c in out.values() if isinstance(c, dict) and "pass" in c)
    return out


# ---------------------------------------------------------------- M02 interconnect budget

E_SILICA_PA = 72e9            # DOCUMENTED, fused silica Young's modulus
PROOF_100KPSI_PA = 0.69e9     # DOCUMENTED, standard proof test (100 kpsi, ~1 % strain)
N_GROUP = 1.468               # DOCUMENTED order, SMF group index at 1310 nm
C0 = 299_792_458.0


@dataclass(frozen=True)
class LinkParams:
    """Rung 2 fibre ribbon across the Rev S rolling service loop. Lengths in metres."""
    loop_bend_r: float = REV_S["service_loop_bend_radius_mm"] * 1e-3
    clad_d: float = 80e-6               # DESIGN DECISION: reduced-cladding bend-insensitive SMF in the moving loop
    proof_pa: float = 1.38e9            # DESIGN DECISION: 200 kpsi proof test for the moving loop
    stress_ratio_max: float = 0.20      # DESIGN DECISION: long-life bend stress <= 1/5 of proof (practice rule)
    link_len: float = 1.0               # DERIVED upper bound, plinth -> loop -> spine -> head (see budget note)
    n_fibres: int = 12
    ribbon_pitch: float = 0.25e-3       # 12-fibre ribbon, 250 um pitch (DOCUMENTED class)
    lane_gbps: float = 10.0             # 10GBASE-LR class lanes (DOCUMENTED class)
    channel_loss_alloc_db: float = 6.2  # 10GBASE-LR channel insertion-loss allocation (IEEE 802.3 cl. 52, as recalled; verify)
    connector_db: float = 0.5           # per mated pair, ASSUMED
    n_connectors: int = 2
    bend_loss_db_per_half_turn: float = 0.0015   # G.657.A2: <= 0.03 dB / 10 turns at R 15 mm, 1550 nm (ITU-T G.657, as recalled)
    n_half_turns: int = 6               # the loop plus five static 90-deg-class bends counted as half turns (conservative)
    fibre_db_per_km: float = 0.4
    xt_db_per_km: float = -30.0         # ASSUMED worst homogeneous MCF; ribbon fibres are uncoupled
    xt_required_db: float = -20.0       # DOCUMENTED order: OOK penalty < ~1 dB
    length_mismatch: float = 0.010      # m, lane-to-lane, DESIGN DECISION
    panels: int = 6
    slm_px: tuple = (1920, 1080)        # ASSUMED SLM class per M05 panel
    slm_bits: int = 8
    slm_fps: float = 60.0               # ASSUMED closed-loop refresh; single-shot cure needs one frame
    k1_page_bits: float = 1e5           # CRYSTAL-1 K-1 page (one compiled drive or goal pattern)
    k1_pages_per_s: float = 1e3         # ASSUMED 1 kHz camera readout
    sense_channels: int = 18            # Rung 2 lamina receive
    sense_msps: float = 4.0             # AD7380 class
    sense_bits: int = 16


def interconnect_budget(L: LinkParams = LinkParams(), rung3_path: float = 0.70) -> dict:
    out: dict = {"register": "DERIVED arithmetic; constants DOCUMENTED or ASSUMED as marked; nothing MEASURED",
                 "params": asdict(L)}

    def add(name, value, limit, ok, note=""):
        out[name] = {"value": value, "limit": limit, "pass": bool(ok), "note": note}

    # bend strain at the glass surface of a fibre bent to radius R: eps = (d/2) / R
    def stress(d, R):
        return E_SILICA_PA * (d / 2) / R

    s = stress(L.clad_d, L.loop_bend_r)
    add("loop_bend_stress_ratio", round(s / L.proof_pa, 3), f"<= {L.stress_ratio_max} of proof",
        s / L.proof_pa <= L.stress_ratio_max,
        "rolling loop at the Rev S R; every section of fibre is bent and straightened once per stroke")
    table = {}
    for name, d, proof in (("125 um, 100 kpsi", 125e-6, PROOF_100KPSI_PA), ("125 um, 200 kpsi", 125e-6, 1.38e9),
                           ("80 um, 100 kpsi", 80e-6, PROOF_100KPSI_PA), ("80 um, 200 kpsi", 80e-6, 1.38e9),
                           ("7-core MCF 186 um, 100 kpsi", 186e-6, PROOF_100KPSI_PA),
                           ("105/125 MM cure fibre, 100 kpsi", 125e-6, PROOF_100KPSI_PA),
                           ("400/440 MM cure fibre, 100 kpsi", 440e-6, PROOF_100KPSI_PA)):
        r_min = E_SILICA_PA * (d / 2) / (L.stress_ratio_max * proof)
        table[name] = {"stress_ratio_at_loop": round(stress(d, L.loop_bend_r) / proof, 3),
                       "r_min_mm": round(r_min * 1e3, 1),
                       "fits_rev_s_loop": bool(r_min <= L.loop_bend_r + 1e-12)}
    out["fibre_vs_loop_radius"] = table

    ribbon_w = L.n_fibres * L.ribbon_pitch
    add("ribbon_fits_loop_strip", round(ribbon_w * 1e3, 2), f"<= {REV_S['service_loop_strip_mm'][0]} mm strip width",
        ribbon_w * 1e3 <= REV_S["service_loop_strip_mm"][0],
        "ribbon shares the loop with a narrowed power FFC; width split is a #132 keep-out request")

    loss = (L.n_connectors * L.connector_db + L.n_half_turns * L.bend_loss_db_per_half_turn
            + L.fibre_db_per_km * L.link_len / 1e3)
    add("link_loss_margin_db", round(L.channel_loss_alloc_db - loss, 2), ">= 3 dB",
        L.channel_loss_alloc_db - loss >= 3.0, f"loss {loss:.3f} dB against the {L.channel_loss_alloc_db} dB allocation")

    # dispersion is not the limit at 1 m: compare to the bit period
    chrom_ps = 18.0 * (L.link_len / 1e3) * 1.0           # D = 18 ps/(nm km) at 1550, 1 nm FP linewidth: worst case
    modal_si_ps = L.link_len * 0.22 ** 2 / (2 * 1.46 * C0) * 1e12   # step-index MM, NA 0.22, if ever used
    bit_ps = 1e12 / (L.lane_gbps * 1e9)
    add("dispersion_over_bit", {"chromatic_smf_ps": round(chrom_ps, 4), "modal_step_index_mm_ps": round(modal_si_ps, 1),
                                "bit_ps": bit_ps}, "chosen SMF spread < 0.01 bit",
        chrom_ps < 0.01 * bit_ps,
        "SMF spread is 5,000x below the bit: the budget is set by bend reliability, not dispersion. A step-index "
        "multimode fibre would spread 55 ps (0.55 bit at 10 Gb/s) even over 1 m, so multimode, if ever used, "
        "is graded-index (OM4 class, ~0.1 ps over 1 m)")

    skew_ns = L.length_mismatch * N_GROUP / C0 * 1e9
    add("lane_skew_ns", round(skew_ns, 4), f"<= {REV_S['sync_skew_max_ns']} ns (one clock, every port)",
        skew_ns <= REV_S["sync_skew_max_ns"],
        f"{N_GROUP / C0 * 1e9:.2f} ns/m group delay; fibre thermal delay ~0.04 ps/(m K) is negligible")
    tick_ns = 1e9 / REV_S["sys_clk_hz"]
    out["clock_note"] = {"pio_tick_ns": round(tick_ns, 3), "skew_in_ticks": round(skew_ns / tick_ns, 4),
                         "ring_word_ppm": round(2 / REV_S["ring_lock_n_ref_ticks"] * 1e6, 1)}

    xt = L.xt_db_per_km + 10 * math.log10(L.link_len / 1e3)
    add("crosstalk_margin_db", round(L.xt_required_db - xt, 1), ">= 20 dB",
        L.xt_required_db - xt >= 20.0, "coupled-power growth linear in length; ribbon fibres are uncoupled, "
        "so this bounds the MCF option for the static plinth and head runs")

    panel_gbps = L.slm_px[0] * L.slm_px[1] * L.slm_bits * L.slm_fps / 1e9
    k1_gbps = L.k1_page_bits * L.k1_pages_per_s / 1e9
    up_gbps = L.sense_channels * L.sense_msps * 1e6 * L.sense_bits / 1e9
    lanes = {"panel lanes (one per M05 panel)": L.panels, "bus down (K-1 pages, M01 patterns, control)": 1,
             "bus up (M01 sense, M08)": 1, "optical clock": 1, "loop monitor (break = interlock)": 1}
    spare = L.n_fibres - sum(lanes.values())
    out["traffic_gbps"] = {"per_panel": round(panel_gbps, 3), "k1_pages": round(k1_gbps, 4),
                           "sense_up": round(up_gbps, 3), "lanes": lanes, "spare_fibres": spare}
    add("lane_utilisation", round(max(panel_gbps, k1_gbps, up_gbps) / L.lane_gbps, 3), "<= 0.8 per lane, >= 1 spare fibre",
        max(panel_gbps, k1_gbps, up_gbps) <= 0.8 * L.lane_gbps and spare >= 1)

    # holograms must cross the loop as data: phase in 1 m of fibre moves ~44 rad per kelvin
    lam = 1.55e-6
    dphi_dT = 2 * math.pi / lam * (1.0e-5 + 1.46 * 0.55e-6) * L.link_len
    add("optical_phase_page_transport", round(dphi_dT, 1), "< pi rad over a 0.1 K job drift to relay a phase page",
        dphi_dT * 0.1 < math.pi, "DERIVED: fails by design; a phase hologram cannot be relayed through fibre cores "
        "across a moving loop without per-stroke recalibration, so pages travel as data and the SLM sits in the panel",
        )
    out["optical_phase_page_transport"]["expected_fail"] = True

    # Rung 3 (CLAIM): free-space axial relay parallel to the lift, through the duct slot
    lam3 = 1.31e-6
    w0 = math.sqrt(rung3_path * lam3 / math.pi)          # waist for a Rayleigh range equal to the longest path
    w_end = w0 * math.sqrt(2)
    slot = REV_S["duct_slot_mm"]
    slot_w, slot_len = slot[1] - slot[0], 2 * slot[2]
    aperture = 3.0 * 2 * w_end                           # clear aperture 3x the 1/e^2 diameter
    pitch = max(aperture + 2e-3, 8e-3)
    beams = int(slot_len * 1e-3 // pitch)
    add("rung3_relay_fits_duct_slot", {"waist_mm": round(w0 * 1e3, 3), "end_radius_mm": round(w_end * 1e3, 3),
                                       "aperture_mm": round(aperture * 1e3, 2), "beams_in_slot": beams,
                                       "slot_mm": [slot_w, slot_len]},
        f">= {L.panels + 4} beams in the {slot_w:.0f} x {slot_len:.0f} mm duct slot",
        beams >= L.panels + 4 and aperture * 1e3 <= slot_w,
        "CLAIM as a rung; arithmetic DERIVED. Beams run along Z, so the 265 mm stroke changes path length only")
    head_w = 6 * 0.39 + 6 * 0.78 + 1.0               # Stack 3: comb 0.39 W/ch + damper 0.78 W/ch worst + logic (README)
    pof_eff = 0.25                                   # DOCUMENTED order, power over fibre end to end
    out["rung3_power"] = {"head_load_w": round(head_w, 2),
                          "power_over_fibre_laser_w": round(head_w / pof_eff, 1),
                          "decision": "inductive coupler at the seated hard stops (61.6 N seat); head rides "
                                      "2.5 s moves on a supercap; power over fibre rejected (Class 4 source "
                                      "for ~8 W delivered)",
                          "register": "DERIVED load from Rev S README figures; coupler DESIGN DECISION; rung CLAIM"}
    out["all_pass"] = all(c["pass"] for k, c in out.items()
                          if isinstance(c, dict) and "pass" in c and not c.get("expected_fail"))
    return out


if __name__ == "__main__":
    ml, ib = module_ladder(), interconnect_budget()
    for grp in (ml, ib):
        for k, c in grp.items():
            if isinstance(c, dict) and "pass" in c:
                tag = "PASS" if c["pass"] else ("FAIL*" if c.get("expected_fail") else "FAIL")
                print("%-5s %-30s %s   (limit %s)" % (tag, k, json.dumps(c["value"]), c["limit"]))
    print(json.dumps(ib["fibre_vs_loop_radius"], indent=1))
    print(json.dumps(ib["traffic_gbps"]), json.dumps(ib["rung3_power"]["head_load_w"]))
    print("MODULES:", "ALL PASS" if ml["all_pass"] else "FAILED", "| M02:", "ALL PASS" if ib["all_pass"] else "FAILED")
