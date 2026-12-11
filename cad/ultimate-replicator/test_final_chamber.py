"""Checks for final_chamber.py: every check must fail when its parameter is pushed (hub #70)."""
from __future__ import annotations

import dataclasses
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import final_chamber as fc


def test_baseline_all_pass():
    assert fc.checks(fc.Params())["all_pass"]


def test_triad_partition_is_real():
    L = fc.layout(fc.Params())
    flat = [i for t in L["triads"] for i in t]
    assert len(L["triads"]) == 4 and sorted(flat) == list(range(12))


def test_dump_must_fail_when_undersized():
    p = dataclasses.replace(fc.Params(), dump_annulus_h=0.02)
    assert not fc.checks(p)["thermal_dump"]["pass"]


def test_keeper_must_fail_when_undersized():
    p = dataclasses.replace(fc.Params(), keeper_cm3=0.1)
    assert not fc.checks(p)["keeper_capacity"]["pass"]


def test_pods_must_not_enter_work_volume():
    p = dataclasses.replace(fc.Params(), port_pod_len=0.30)
    assert not fc.checks(p)["pod_to_work_volume_m"]["pass"]


def test_mass_budget_must_fail_when_plinth_skin_fat():
    p = dataclasses.replace(fc.Params(), plinth_shell=0.050)
    assert not fc.checks(p)["mass_budget_kg"]["pass"]


def test_portal_ratio_must_be_three():
    p = dataclasses.replace(fc.Params(), portal_ratio=2.0)
    assert not fc.checks(p)["portal_ratio"]["pass"]


# ---- unified cylindrical family (hub #91)

def test_family_baseline_all_pass():
    b, p = fc.BarrelParams(), fc.Params()
    assert fc.ladder_checks(b, p)["all_pass"]
    assert all(c["pass"] for c in fc.barrel_checks(b, p).values() if isinstance(c, dict) and "pass" in c)


def test_ladder_rows_match_their_sources():
    import json
    root = Path(__file__).resolve().parents[2]
    d, rh, u = fc.unified_ladder(fc.BarrelParams(), fc.Params())
    g = json.loads((root / "coordination/system_constants.json").read_text())["desktop_geometry"]
    assert [d.chamber_id * 1e3, d.chamber_od * 1e3] == g["glass_cylinder_id_od_mm"]
    assert d.build_h * 1e3 == g["gap_mm"] and d.plate_d * 1e3 == g["wafer_diameter_mm"]
    r = json.loads((root / "cad/rh1-freestanding/rh1_params.json").read_text())["design"]
    assert rh.chamber_od * 1e3 == r["frontGlassOD"] and rh.plinth_d * 1e3 == r["bodyDiameter"]
    assert round(rh.chamber_id * 1e3) == r["rearGlassOD"] - 2 * r["glassWall"]
    assert round(rh.build_h * 1e3) == r["chamberCeiling"] - r["chamberFloor"]
    assert rh.plate_d * 1e3 == r["plateDiameter"] and rh.plinth_h * 1e3 == r["chamberFloor"]


def test_plate_must_fit_inside_the_wall():
    b = dataclasses.replace(fc.BarrelParams(), wafer_d=0.93)
    assert not fc.ladder_checks(b, fc.Params())["plate_inside_wall"]["pass"]


def test_plinth_must_carry_the_plate():
    b = dataclasses.replace(fc.BarrelParams(), plinth_radius=0.40)
    assert not fc.ladder_checks(b, fc.Params())["plinth_carries_plate"]["pass"]


def test_ultimate_must_stay_in_the_ruled_envelope():
    b = dataclasses.replace(fc.BarrelParams(), glass_od=0.80, wafer_d=0.78)
    assert not fc.ladder_checks(b, fc.Params())["ultimate_envelope_m"]["pass"]


def test_ladder_must_grow_rung_to_rung():
    b = dataclasses.replace(fc.BarrelParams(), gap=0.45)       # shorter than RH-1's 0.46 m
    assert not fc.ladder_checks(b, fc.Params())["scale_steps"]["pass"]


def test_barrel_mass_must_fail_with_full_length_pods():
    b = dataclasses.replace(fc.BarrelParams(), port_pod_len=0.18)
    assert not fc.barrel_checks(b, fc.Params())["mass_budget_kg"]["pass"]


# ---- M01-M08 bays and the M02 interconnect budget (hub #133, INS-47)

import module_ladder as ml


def test_rev_s_datums_are_copies_of_their_sources():
    live = ml.rev_s_sources()
    assert live, "Rev S sources unreadable"
    drift = {k: (v, ml.REV_S[k]) for k, v in live.items() if v != ml.REV_S[k]}
    assert not drift, drift


def test_desktop_rung_is_rev_s():
    d = fc.unified_ladder(fc.BarrelParams(), fc.Params())[0]
    assert "Rev S" in d.name and "Rev F2" not in d.name
    assert d.build_h * 1e3 == ml.REV_S["gap_mm"] and d.plinth_h * 1e3 == ml.REV_S["lower_bezel_top_mm"]


def test_module_ladder_baseline_all_pass():
    m = ml.module_ladder()
    assert m["all_pass"] and [x["id"] for x in m["modules"]] == [f"M{i:02d}" for i in range(1, 9)]
    assert set(m["retired"]) == {"UCL-04", "UCL-05", "UCL-09"}


def test_unplaced_ucl_row_must_fail(monkeypatch):
    monkeypatch.delitem(ml.UCL_TO_MODULE, "UCL-14")
    assert not ml.module_ladder()["every_ucl_row_placed"]["pass"]


def test_retired_row_must_not_also_be_live(monkeypatch):
    monkeypatch.setitem(ml.UCL_TO_MODULE, "UCL-05", "M07")
    assert not ml.module_ladder()["every_ucl_row_placed"]["pass"]


def test_interconnect_baseline_all_pass():
    ib = ml.interconnect_budget()
    assert ib["all_pass"]
    assert ib["optical_phase_page_transport"]["expected_fail"] and not ib["optical_phase_page_transport"]["pass"]


def test_standard_125um_fibre_must_fail_the_rev_s_loop():
    L = dataclasses.replace(ml.LinkParams(), clad_d=125e-6, proof_pa=ml.PROOF_100KPSI_PA)
    assert not ml.interconnect_budget(L)["loop_bend_stress_ratio"]["pass"]


def test_tighter_loop_must_fail():
    L = dataclasses.replace(ml.LinkParams(), loop_bend_r=0.006)
    assert not ml.interconnect_budget(L)["loop_bend_stress_ratio"]["pass"]


def test_lane_overload_must_fail():
    L = dataclasses.replace(ml.LinkParams(), slm_fps=600.0)
    assert not ml.interconnect_budget(L)["lane_utilisation"]["pass"]


def test_too_few_fibres_must_fail():
    L = dataclasses.replace(ml.LinkParams(), n_fibres=10)
    assert not ml.interconnect_budget(L)["lane_utilisation"]["pass"]


def test_skew_must_fail_when_lanes_mismatched_by_metres():
    L = dataclasses.replace(ml.LinkParams(), length_mismatch=0.5)
    assert not ml.interconnect_budget(L)["lane_skew_ns"]["pass"]


def test_rung3_relay_must_fail_over_long_path():
    assert not ml.interconnect_budget(rung3_path=20.0)["rung3_relay_fits_duct_slot"]["pass"]


def test_deletion_table_is_on_the_module_ladder():
    import json
    t = json.loads((Path(__file__).resolve().parent / "RUNG_DELETION_TABLE.json").read_text())
    assert t["version"] == 2 and list(t["modules"]) == ml.MODULE_IDS
    assert all(set(r["modules"]) <= set(ml.MODULE_IDS) for r in t["rungs"])
    assert all(d["module"] in ml.MODULE_IDS for d in t["deletions"])
    nodes = " ".join(d["node"] for d in t["deletions"])
    assert all(k in nodes for k in ("UCL-04", "UCL-05", "UCL-09", "RG-1"))
    assert "Rev S" in t["rungs"][0]["name"]
