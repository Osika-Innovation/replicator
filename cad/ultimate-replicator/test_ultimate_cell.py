"""Checks for the Ultimate Wave-Matter Cell concept model (hub #22).  python3 -m pytest cad/ultimate-replicator"""
import dataclasses
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ultimate_cell as uc  # noqa: E402


def test_default_cell_passes_every_check():
    rep = uc.checks(uc.Params())
    failed = [k for k, c in rep.items() if isinstance(c, dict) and "pass" in c and not c["pass"]]
    assert not failed, failed
    assert rep["all_pass"]


def test_icosahedron_and_open_top():
    L = uc.layout(uc.Params())
    assert len(L["edges"]) == 25                       # 30 edges less the 5 that met the removed vertex
    assert abs(L["rim"][0][2] - 0.5 / 5 ** 0.5) < 1e-9


def test_rising_bath_is_rejected():
    """A write plane near the vessel top puts the rim rays at grazing incidence; the check must catch it."""
    p = dataclasses.replace(uc.Params(), write_plane_z=0.18)
    rep = uc.checks(p)
    assert not rep["ray_elevation_deg"]["pass"] and rep["ray_elevation_deg"]["value"]["best_port_min"] < 10


def test_checks_bite():
    assert not uc.checks(dataclasses.replace(uc.Params(), visor=False))["specular_reflection"]["pass"]
    assert not uc.checks(dataclasses.replace(uc.Params(), horn_face_d=0.16))["side_face_immersion_m"]["pass"]
    assert not uc.checks(dataclasses.replace(uc.Params(), base_port_thickness=0.08))["base_port_above_base_node_m"]["pass"]
    assert not uc.checks(dataclasses.replace(uc.Params(), optic_aperture=0.03))["optic_aperture_for_voxel_m"]["pass"]
    assert not uc.checks(dataclasses.replace(uc.Params(), rod_azimuths_deg=(0.0, 120.0, 240.0)))["guide_rod_to_side_face_m"]["pass"]


def test_acoustic_reach_matches_water_absorption():
    r = uc.checks(uc.Params())["acoustic_reach"]["value"]
    assert 15 < r["side"]["f_max_mhz"] < 17 and 40 < r["side"]["half_wavelength_um"] < 55
    assert r["base"]["f_max_mhz"] < r["side"]["f_max_mhz"]
