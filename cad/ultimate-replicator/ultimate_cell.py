"""Ultimate Wave-Matter Cell: parametric concept model with clearance and reach checks (hub #22).

An open icosahedral bowl. Eleven ports sit on the vertices of an icosahedron whose top vertex is removed; the
opening is where the object is presented. The object is written at a fixed plane at the surface of a feedstock bath:
five rim ports project light onto that plane through air, six immersed ports gather feedstock under it with sound,
and a pedestal lowers the object one layer at a time. Register of everything here: DERIVED concept geometry. Nothing
in this folder is a build drawing, and nothing in it sizes a Desktop Rev F/G part.

    python3 cad/ultimate-replicator/ultimate_cell.py            # params, report, SCAD, SVG sheets
    python3 cad/ultimate-replicator/ultimate_cell.py --export   # also STL (about 12 minutes) and PNG through OpenSCAD
    python3 cad/ultimate-replicator/ultimate_cell.py --png      # PNG renders only
"""
from __future__ import annotations

import json
import math
import shutil
import subprocess
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


@dataclass(frozen=True)
class Params:
    screen_radius: float = 0.500          # m, icosahedron circumradius
    strut_d: float = 0.030
    node_d: float = 0.070
    write_plane_z: float = -0.050         # m, bath surface and focal plane, fixed
    field_radius: float = 0.150           # m, largest object radius
    object_height: float = 0.300          # m, largest object height (pedestal travel)
    vessel_ri: float = 0.210
    vessel_wall: float = 0.005
    freeboard: float = 0.040              # m, vessel rim above the bath
    pedestal_radius: float = 0.160
    pedestal_thickness: float = 0.010     # open grid, acoustically thin
    floor_gap: float = 0.020              # m, lowest pedestal underside to vessel floor
    rod_radius_pos: float = 0.195
    rod_d: float = 0.012
    rod_azimuths_deg: tuple = (0.0, 144.0, 288.0)
    optic_aperture: float = 0.060         # m, clear aperture of a rim port
    optic_housing_d: float = 0.090
    optic_housing_len: float = 0.120
    wavelength: float = 405e-9            # m
    voxel: float = 10e-6                  # m, lateral detail required at the write plane
    horn_face_d: float = 0.100            # m, acoustic face of a side port on the vessel wall
    base_port_d: float = 0.200
    base_port_thickness: float = 0.060
    water_alpha_db_m_mhz2: float = 0.217  # clear water, 20 C
    acoustic_budget_db: float = 12.0      # one-way absorption allowed from port face to the work point
    sound_speed: float = 1482.0
    bath_density: float = 1200.0          # kg/m3, 40 % suspension, order of magnitude
    plinth_radius: float = 0.520
    plinth_height: float = 0.250
    visor: bool = True                    # laser-filter lid closed during a write
    n_water: float = 1.33


# ---------------------------------------------------------------- geometry

def icosahedron(radius: float) -> np.ndarray:
    """12 vertices, one straight up. Index 0 top, 1-5 upper ring, 6-10 lower ring, 11 base."""
    zr, rr = radius / math.sqrt(5), 2 * radius / math.sqrt(5)
    up = [(rr * math.cos(math.radians(72 * k)), rr * math.sin(math.radians(72 * k)), zr) for k in range(5)]
    lo = [(rr * math.cos(math.radians(36 + 72 * k)), rr * math.sin(math.radians(36 + 72 * k)), -zr) for k in range(5)]
    return np.array([(0, 0, radius)] + up + lo + [(0, 0, -radius)])


def edges(v: np.ndarray) -> list[tuple[int, int]]:
    a = 4 * np.linalg.norm(v[0]) / math.sqrt(10 + 2 * math.sqrt(5))
    return [(i, j) for i in range(12) for j in range(i + 1, 12) if abs(np.linalg.norm(v[i] - v[j]) - a) < 1e-6]


def layout(p: Params) -> dict:
    v = icosahedron(p.screen_radius)
    ro = p.vessel_ri + p.vessel_wall
    rim_z = p.write_plane_z + p.freeboard
    floor_z = p.write_plane_z - p.object_height - p.pedestal_thickness - p.floor_gap
    faces = []
    for q in v[6:11]:                       # a side horn runs from its node to the vessel wall along the radius to the centre
        t = ro / math.hypot(q[0], q[1])
        faces.append(q * t)
    return {"v": v, "edges": [e for e in edges(v) if 0 not in e], "rim": v[1:6], "lower": v[6:11], "base": v[11],
            "vessel_ro": ro, "rim_z": rim_z, "floor_z": floor_z, "faces": np.array(faces),
            "rods": np.array([(p.rod_radius_pos * math.cos(math.radians(a)), p.rod_radius_pos * math.sin(math.radians(a))) for a in p.rod_azimuths_deg])}


def field_points(p: Params, n: int = 13) -> np.ndarray:
    g = np.linspace(-p.field_radius, p.field_radius, n)
    return np.array([(x, y, p.write_plane_z) for x in g for y in g if x * x + y * y <= p.field_radius ** 2 + 1e-12])


def fresnel(inc: np.ndarray, n: float) -> tuple[np.ndarray, np.ndarray]:
    ct = np.sqrt(1 - (np.sin(inc) / n) ** 2)
    rs = ((np.cos(inc) - n * ct) / (np.cos(inc) + n * ct)) ** 2
    rp = ((n * np.cos(inc) - ct) / (n * np.cos(inc) + ct)) ** 2
    return rs, rp


# ---------------------------------------------------------------- checks

def checks(p: Params) -> dict:
    L = layout(p)
    out: dict = {}

    def add(name, value, limit, ok, note=""):
        out[name] = {"value": value, "limit": limit, "pass": bool(ok), "note": note}

    v = L["v"]
    ang = math.degrees(math.acos(float(v[1] @ v[2]) / p.screen_radius ** 2))
    add("ports", {"count": 11, "adjacent_axis_angle_deg": round(ang, 3)}, "11 ports, 63.435 deg", abs(ang - 63.4349) < 1e-3)

    # light: every field point is served by the rim port that sees it most steeply
    pts, rim = field_points(p), L["rim"]
    d = pts[None, :, :] - rim[:, None, :]
    horiz, drop = np.hypot(d[..., 0], d[..., 1]), -d[..., 2]
    elev, rng = np.arctan2(drop, horiz), np.linalg.norm(d, axis=-1)
    need = 1.22 * p.wavelength * rng / (p.voxel * np.sin(elev))     # aperture for the voxel, with foreshortening on the plane
    best = np.argmin(need, axis=0)
    cols = np.arange(pts.shape[0])
    add("optic_aperture_for_voxel_m", round(float(need[best, cols].max()), 4), p.optic_aperture,
        need[best, cols].max() <= p.optic_aperture, "largest aperture any field point needs from its best port")
    add("ray_elevation_deg", {"best_port_min": round(float(np.degrees(elev[best, cols].min())), 1),
                              "any_port_min": round(float(np.degrees(elev.min())), 1)}, ">= 25 from the best port",
        np.degrees(elev[best, cols].min()) >= 25.0)

    # line of sight over the vessel rim, all ports to all points
    ro, clear = L["vessel_ro"], []
    for i in range(5):
        for j in range(pts.shape[0]):
            a, b = rim[i], pts[j]
            dx, dy = b[0] - a[0], b[1] - a[1]
            A, B, C = dx * dx + dy * dy, 2 * (a[0] * dx + a[1] * dy), a[0] ** 2 + a[1] ** 2 - ro * ro
            t = (-B - math.sqrt(B * B - 4 * A * C)) / (2 * A)          # first crossing of the vessel's outer cylinder
            clear.append(a[2] + t * (b[2] - a[2]) - L["rim_z"])
    add("ray_clearance_over_vessel_rim_m", round(min(clear), 4), ">= 0.005", min(clear) >= 0.005)

    # reflections off the bath surface
    inc = math.pi / 2 - elev
    rs, rp = fresnel(inc, p.n_water)
    add("specular_reflection", {"incidence_deg": [round(float(np.degrees(inc.min())), 1), round(float(np.degrees(inc.max())), 1)],
                                "p_polarised_max": round(float(rp.max()), 4), "s_polarised_max": round(float(rs.max()), 4),
                                "leaves_through_open_top": True},
        "visor closed during a write", p.visor,
        "every reflected ray rises at its own incidence angle and no structure stands above the rim; a watt-class "
        "projector reflected at 0.1-10 % exceeds eye-safe levels, so the opening carries a filter visor while light is on")

    # sound: side faces immersed, spaced, and within the absorption budget
    faces = L["faces"]
    top = float(faces[:, 2].max()) + p.horn_face_d / 2
    add("side_face_immersion_m", round(p.write_plane_z - top, 4), ">= 0.005", p.write_plane_z - top >= 0.005)
    chord = float(np.linalg.norm(faces[0] - faces[1]))
    add("side_face_spacing_m", round(chord - p.horn_face_d, 4), ">= 0.020", chord - p.horn_face_d >= 0.020)
    centre = np.array([0, 0, p.write_plane_z])
    path_side = float(np.linalg.norm(faces[0] - centre))
    path_base = p.write_plane_z - L["floor_z"]
    fmax = lambda path: math.sqrt(p.acoustic_budget_db / (p.water_alpha_db_m_mhz2 * path))
    reach = {"side": {"path_m": round(path_side, 3), "f_max_mhz": round(fmax(path_side), 1), "half_wavelength_um": round(p.sound_speed / (2 * fmax(path_side) * 1e6) * 1e6, 1)},
             "base": {"path_m": round(path_base, 3), "f_max_mhz": round(fmax(path_base), 1), "half_wavelength_um": round(p.sound_speed / (2 * fmax(path_base) * 1e6) * 1e6, 1)}}
    add("acoustic_reach", reach, "half wavelength <= 100 um in clear water", max(r["half_wavelength_um"] for r in reach.values()) <= 100.0,
        "clear water; a 30-50 % suspension absorbs and scatters more and is not modelled")
    add("sound_cannot_carry_the_voxel", {"voxel_um": p.voxel * 1e6, "best_half_wavelength_um": reach["side"]["half_wavelength_um"]},
        "informational", True, "the voxel is set by light; sound gathers and levels")

    # mechanics
    faz = np.degrees(np.arctan2(faces[:, 1], faces[:, 0])) % 360
    gap = min(min(abs(a - f), 360 - abs(a - f)) for a in p.rod_azimuths_deg for f in faz)
    arc = math.radians(gap) * p.rod_radius_pos - p.horn_face_d / 2 - p.rod_d / 2
    add("guide_rod_to_side_face_m", round(arc, 4), ">= 0.010", arc >= 0.010)
    add("pedestal_to_vessel_wall_m", round(p.vessel_ri - p.pedestal_radius, 4), ">= 0.020", p.vessel_ri - p.pedestal_radius >= 0.020)
    add("pedestal_to_guide_rods_m", round(p.rod_radius_pos - p.rod_d / 2 - p.pedestal_radius, 4), ">= 0.010",
        p.rod_radius_pos - p.rod_d / 2 - p.pedestal_radius >= 0.010)
    add("field_inside_pedestal_m", round(p.pedestal_radius - p.field_radius, 4), ">= 0.005", p.pedestal_radius - p.field_radius >= 0.005)
    inradius = float(np.hypot(rim[0][0], rim[0][1])) * math.cos(math.radians(36))
    add("object_through_opening_m", round(inradius - p.field_radius, 4), ">= 0.050", inradius - p.field_radius >= 0.050)
    present = L["rim_z"] + p.object_height - float(rim[0][2])
    add("object_stands_above_rim_ring_m", round(present, 4), "> 0", present > 0, "pedestal parked at the vessel rim")
    stack = (L["floor_z"] - p.vessel_wall - p.base_port_thickness) - (float(L["base"][2]) + p.node_d / 2)
    add("base_port_above_base_node_m", round(stack, 4), ">= 0.010", stack >= 0.010)
    add("vessel_inside_lower_ring_m", round(float(np.hypot(*L["lower"][0][:2])) - ro, 4), ">= 0.100", np.hypot(*L["lower"][0][:2]) - ro >= 0.100)

    # quantities
    bath_l = math.pi * p.vessel_ri ** 2 * (p.write_plane_z - L["floor_z"]) * 1e3
    glass = (2 * math.pi * (p.vessel_ri + p.vessel_wall / 2) * (L["rim_z"] - L["floor_z"]) + math.pi * ro ** 2) * p.vessel_wall * 2230
    edge = float(np.linalg.norm(v[1] - v[2]))
    frame = len(L["edges"]) * edge * math.pi * ((p.strut_d / 2) ** 2 - (p.strut_d / 2 - 0.002) ** 2) * 2700
    out["quantities"] = {"bath_litres": round(bath_l, 1), "bath_kg": round(bath_l * p.bath_density / 1e3, 1), "vessel_glass_kg": round(glass, 1),
                         "frame_struts": len(L["edges"]), "strut_length_m": round(edge, 4), "frame_kg": round(frame, 1),
                         "opening_across_m": round(2 * float(np.hypot(*rim[0][:2])), 3), "opening_inradius_m": round(inradius, 3),
                         "envelope_m": [round(2 * float(np.hypot(*rim[0][:2])) + p.node_d, 3), round(float(rim[0][2]) + p.screen_radius + p.node_d / 2 + p.plinth_height + 0.06, 3)],
                         "object_max_m": [2 * p.field_radius, p.object_height], "pedestal_travel_m": p.object_height,
                         "layers_at_voxel": int(round(p.object_height / p.voxel))}
    out["all_pass"] = all(c["pass"] for k, c in out.items() if isinstance(c, dict) and "pass" in c)
    return out


# ---------------------------------------------------------------- OpenSCAD

def scad(p: Params) -> str:
    L = layout(p)
    f = lambda q: "[%.4f,%.4f,%.4f]" % tuple(float(x) * 1000 for x in q)
    s = ["// Ultimate Wave-Matter Cell, generated by ultimate_cell.py (hub #22). Units mm. Concept geometry, DERIVED.",
         "$fn = 32;", "show_visor = %s; show_object = true; show_bath = true;" % ("true" if p.visor else "false"),
         "module seg(a, b, da, db) { hull() { translate(a) sphere(d = da); translate(b) sphere(d = db); } }"]
    s.append('color("silver") {')
    for i, j in L["edges"]:
        s.append("  seg(%s, %s, %.1f, %.1f);" % (f(L["v"][i]), f(L["v"][j]), p.strut_d * 1e3, p.strut_d * 1e3))
    for q in L["v"][1:]:
        s.append("  translate(%s) sphere(d = %.1f);" % (f(q), p.node_d * 1e3))
    s.append("}")
    ro, rz, fz, wz = L["vessel_ro"] * 1e3, L["rim_z"] * 1e3, L["floor_z"] * 1e3, p.write_plane_z * 1e3
    s.append('color("lightblue", 0.35) difference() { translate([0,0,%.1f]) cylinder(r = %.1f, h = %.1f); translate([0,0,%.1f]) cylinder(r = %.1f, h = %.1f); }'
             % (fz - p.vessel_wall * 1e3, ro, rz - fz + p.vessel_wall * 1e3, fz, p.vessel_ri * 1e3, rz - fz + 1))
    s.append('if (show_bath) color("steelblue", 0.25) translate([0,0,%.1f]) cylinder(r = %.1f, h = %.1f);' % (fz, p.vessel_ri * 1e3 - 0.5, wz - fz))
    centre = np.array([0, 0, p.write_plane_z])
    s.append('color("darkorange") {')
    for q in L["rim"]:
        u = (centre - q) / np.linalg.norm(centre - q)
        s.append("  seg(%s, %s, %.1f, %.1f);" % (f(q), f(q + u * p.optic_housing_len), p.optic_housing_d * 1e3, p.optic_aperture * 1e3))
    s.append("}")
    s.append('color("teal") {')
    for q, w in zip(L["lower"], L["faces"]):
        s.append("  seg(%s, %s, %.1f, %.1f);" % (f(q), f(w), p.node_d * 1e3, p.horn_face_d * 1e3))
    s.append("  translate([0,0,%.1f]) cylinder(d = %.1f, h = %.1f);" % (fz - (p.vessel_wall + p.base_port_thickness) * 1e3, p.base_port_d * 1e3, p.base_port_thickness * 1e3))
    s.append("}")
    ped_top = wz - 0.5 * p.object_height * 1e3      # drawn mid-write
    s.append('color("dimgray") { translate([0,0,%.1f]) cylinder(r = %.1f, h = %.1f);' % (ped_top - p.pedestal_thickness * 1e3, p.pedestal_radius * 1e3, p.pedestal_thickness * 1e3))
    for x, y in L["rods"]:
        s.append("  translate([%.1f,%.1f,%.1f]) cylinder(d = %.1f, h = %.1f);" % (x * 1e3, y * 1e3, fz, p.rod_d * 1e3, rz - fz + 60))
        s.append("  seg([%.1f,%.1f,%.1f], [%.1f,%.1f,%.1f], 14, 14);" % (x * 1e3, y * 1e3, ped_top - 5, x * 0.8 * 1e3, y * 0.8 * 1e3, ped_top - 5))
    s.append("}")
    s.append('if (show_object) color("goldenrod") translate([0,0,%.1f]) cylinder(r = %.1f, h = %.1f);' % (ped_top, 0.6 * p.field_radius * 1e3, wz - ped_top + 2))
    s.append('color("dimgray") translate([0,0,%.1f]) cylinder(r = %.1f, h = %.1f);' % ((float(L["base"][2]) - p.node_d / 2 - 0.06 - p.plinth_height) * 1e3, p.plinth_radius * 1e3, p.plinth_height * 1e3))
    for q in L["lower"]:
        s.append('color("silver") seg(%s, [%.1f,%.1f,%.1f], %.1f, %.1f);' % (f(q), q[0] * 1e3, q[1] * 1e3, (float(L["base"][2]) - p.node_d / 2 - 0.06) * 1e3, p.strut_d * 1e3, p.strut_d * 1e3))
    rr = float(np.hypot(*L["rim"][0][:2])) * 1e3
    s.append('if (show_visor) color("orange", 0.18) translate([0,0,%.1f]) rotate([0,0,0]) cylinder(r1 = %.1f, r2 = %.1f, h = 120, $fn = 5);' % (float(L["rim"][0][2]) * 1e3 + 40, rr, rr * 0.55))
    return "\n".join(s) + "\n"


# ---------------------------------------------------------------- SVG sheets

def _svg(w, h, body, title):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="Helvetica,Arial,sans-serif">\n<rect width="%d" height="%d" fill="#fdfcf9"/>\n'
            '<text x="18" y="26" font-size="13" font-weight="700" fill="#8b261d">%s</text>\n%s</svg>\n') % (w, h, w, h, title, "\n".join(body))


def svg_elevation(p: Params, rep: dict) -> str:
    L, k, ox, oy = layout(p), 560.0, 420.0, 330.0
    X = lambda x: ox + k * x
    Z = lambda z: oy - k * z
    b = []
    rr, zr = float(np.hypot(*L["rim"][0][:2])), float(L["rim"][0][2])
    b.append('<path d="M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f" fill="#f3f7fa" stroke="#1a1815" stroke-width="2"/>'
             % (X(-rr), Z(zr), X(-rr), Z(-zr), X(0), Z(-p.screen_radius), X(rr), Z(-zr), X(rr), Z(zr)))
    b.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#1a1815" stroke-dasharray="4,5"/>' % (X(-rr), Z(zr), X(rr), Z(zr)))
    ro, ri, rz, fz, wz = L["vessel_ro"], p.vessel_ri, L["rim_z"], L["floor_z"], p.write_plane_z
    b.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#d8e3ee"/>' % (X(-ri), Z(wz), 2 * ri * k, (wz - fz) * k))
    b.append('<path d="M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f" fill="none" stroke="#1c447c" stroke-width="3"/>' % (X(-ro), Z(rz), X(-ro), Z(fz), X(ro), Z(fz), X(ro), Z(rz)))
    pt = wz - 0.5 * p.object_height
    b.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#5a544a"/>' % (X(-p.pedestal_radius), Z(pt), 2 * p.pedestal_radius * k, p.pedestal_thickness * k))
    b.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#cfc8b8" stroke="#1a1815"/>' % (X(-0.6 * p.field_radius), Z(wz), 1.2 * p.field_radius * k, (wz - pt) * k))
    b.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#8b261d" stroke-width="3"/>' % (X(-p.field_radius), Z(wz), X(p.field_radius), Z(wz)))
    for sx in (-1, 1):
        for tx in (-p.field_radius, 0.0, p.field_radius):
            b.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#b7791f" stroke-dasharray="5,3"/>' % (X(sx * rr), Z(zr), X(tx), Z(wz)))
        b.append('<circle cx="%.1f" cy="%.1f" r="9" fill="#b7791f"/>' % (X(sx * rr), Z(zr)))
        b.append('<circle cx="%.1f" cy="%.1f" r="9" fill="#1c6b6b"/>' % (X(sx * rr), Z(-zr)))
        fzc = float(L["faces"][0][2])
        b.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#1c6b6b" stroke-width="7" opacity=".6"/>' % (X(sx * rr), Z(-zr), X(sx * ro), Z(fzc)))
    b.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#1c6b6b"/>' % (X(-p.base_port_d / 2), Z(fz - p.vessel_wall), p.base_port_d * k, p.base_port_thickness * k))
    b.append('<circle cx="%.1f" cy="%.1f" r="9" fill="#1c6b6b"/>' % (X(0), Z(-p.screen_radius)))
    b.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#ede7da" stroke="#1a1815"/>' % (X(-p.plinth_radius), Z(-p.screen_radius - 0.095), 2 * p.plinth_radius * k, 40))
    if p.visor:
        b.append('<path d="M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z" fill="#f6ad55" opacity=".25" stroke="#b7791f"/>'
                 % (X(-rr), Z(zr + 0.04), X(-0.55 * rr), Z(zr + 0.16), X(0.55 * rr), Z(zr + 0.16), X(rr), Z(zr + 0.04)))
    q, c = rep["quantities"], rep
    notes = ["screen: icosahedron R %.0f mm, top vertex open, 11 ports" % (p.screen_radius * 1e3),
             "opening %.0f mm across; object up to %.0f x %.0f mm" % (q["opening_across_m"] * 1e3, 2 * p.field_radius * 1e3, p.object_height * 1e3),
             "write plane z = %.0f mm, fixed; pedestal travel %.0f mm" % (wz * 1e3, p.object_height * 1e3),
             "rim ports (light): aperture %.0f mm, need %.0f mm for %.0f um" % (p.optic_aperture * 1e3, c["optic_aperture_for_voxel_m"]["value"] * 1e3, p.voxel * 1e6),
             "ray elevation at the plane >= %.1f deg" % c["ray_elevation_deg"]["value"]["best_port_min"],
             "side ports (sound): to %.1f MHz, %.0f um half wave" % (c["acoustic_reach"]["value"]["side"]["f_max_mhz"], c["acoustic_reach"]["value"]["side"]["half_wavelength_um"]),
             "base port: to %.1f MHz" % c["acoustic_reach"]["value"]["base"]["f_max_mhz"],
             "bath %.0f L; vessel glass %.1f kg" % (q["bath_litres"], q["vessel_glass_kg"]),
             "visor closed while light is on (reflections leave the open top)",
             "checks: %s" % ("all pass" if rep["all_pass"] else "FAIL, see report")]
    for i, t in enumerate(notes):
        b.append('<text x="770" y="%d" font-size="11.5" fill="#1a1815">%s</text>' % (70 + 19 * i, t))
    b.append('<text x="770" y="%d" font-size="10.5" fill="#5a544a">orange: light ports and rays · teal: sound ports · red: write plane</text>' % (70 + 19 * len(notes) + 8))
    return _svg(1120, 680, b, "ULTIMATE WAVE-MATTER CELL · ELEVATION THROUGH THE AXIS, MID-WRITE · CONCEPT, DERIVED")


def svg_plan(p: Params, rep: dict) -> str:
    L, k, ox, oy = layout(p), 560.0, 340.0, 350.0
    X = lambda x: ox + k * x
    Y = lambda y: oy - k * y
    b = []
    pent = lambda pts: " ".join("%.1f,%.1f" % (X(q[0]), Y(q[1])) for q in pts)
    b.append('<polygon points="%s" fill="#f3f7fa" stroke="#1a1815" stroke-width="2"/>' % pent(L["rim"]))
    b.append('<polygon points="%s" fill="none" stroke="#1a1815" stroke-dasharray="4,4"/>' % pent(L["lower"]))
    b.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="#d8e3ee" stroke="#1c447c" stroke-width="3"/>' % (X(0), Y(0), L["vessel_ro"] * k))
    b.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="#5a544a" stroke-width="2"/>' % (X(0), Y(0), p.pedestal_radius * k))
    b.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="#8b261d" stroke-width="2"/>' % (X(0), Y(0), p.field_radius * k))
    for q in L["rim"]:
        b.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#b7791f" stroke-dasharray="5,3"/>' % (X(q[0]), Y(q[1]), X(0), Y(0)))
        b.append('<circle cx="%.1f" cy="%.1f" r="9" fill="#b7791f"/>' % (X(q[0]), Y(q[1])))
    for q, w in zip(L["lower"], L["faces"]):
        b.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#1c6b6b" stroke-width="7" opacity=".6"/>' % (X(q[0]), Y(q[1]), X(w[0]), Y(w[1])))
        b.append('<circle cx="%.1f" cy="%.1f" r="9" fill="#1c6b6b"/>' % (X(q[0]), Y(q[1])))
    for x, y in L["rods"]:
        b.append('<circle cx="%.1f" cy="%.1f" r="5" fill="#1a1815"/>' % (X(x), Y(y)))
    c = rep
    notes = ["five rim ports (light) on the upper ring", "five side ports (sound) on the lower ring, 36 deg offset", "base port on the axis, under the vessel",
             "three guide rods, %.0f mm clear of the side faces" % (c["guide_rod_to_side_face_m"]["value"] * 1e3),
             "pedestal %.0f mm clear of the wall" % (c["pedestal_to_vessel_wall_m"]["value"] * 1e3),
             "object clears the opening by %.0f mm" % (c["object_through_opening_m"]["value"] * 1e3)]
    for i, t in enumerate(notes):
        b.append('<text x="700" y="%d" font-size="11.5" fill="#1a1815">%s</text>' % (80 + 19 * i, t))
    return _svg(1040, 700, b, "ULTIMATE WAVE-MATTER CELL · PLAN · CONCEPT, DERIVED")


# ---------------------------------------------------------------- main

def build(p: Params = Params(), export: bool = False) -> dict:
    rep = checks(p)
    (HERE / "ultimate_cell_params.json").write_text(json.dumps(asdict(p), indent=1))
    (HERE / "ultimate_cell.scad").write_text(scad(p))
    (HERE / "ultimate_cell_elevation.svg").write_text(svg_elevation(p, rep))
    (HERE / "ultimate_cell_plan.svg").write_text(svg_plan(p, rep))
    rep["exports"] = {}
    exe = shutil.which("openscad")
    if export and exe:
        (HERE / "renders").mkdir(exist_ok=True)
        jobs = {} if "--png" in sys.argv else {"ultimate_cell.stl": []}
        jobs.update({"renders/ultimate_cell_iso.png": ["--imgsize=1600,1200", "--camera=0,0,-200,62,0,28,3900", "--colorscheme=Tomorrow"],
                "renders/ultimate_cell_top.png": ["--imgsize=1400,1400", "--camera=0,0,0,0,0,0,3000", "--colorscheme=Tomorrow", "-D", "show_visor=false"],
                "renders/ultimate_cell_iso_open.png": ["--imgsize=1600,1200", "--camera=0,0,-150,62,0,28,3400", "--colorscheme=Tomorrow", "-D", "show_visor=false"]})
        for name, args in jobs.items():
            r = subprocess.run([exe, "-o", str(HERE / name), *args, str(HERE / "ultimate_cell.scad")], capture_output=True, text=True, timeout=1500)
            rep["exports"][name] = "ok" if r.returncode == 0 and (HERE / name).exists() else "failed: " + r.stderr.strip()[-200:]
    (HERE / "ultimate_cell_report.json").write_text(json.dumps(rep, indent=1))
    return rep


if __name__ == "__main__":
    r = build(export="--export" in sys.argv or "--png" in sys.argv)
    for k, c in r.items():
        if isinstance(c, dict) and "pass" in c:
            print("%-4s %-36s %s   (limit %s)" % ("PASS" if c["pass"] else "FAIL", k, json.dumps(c["value"]), c["limit"]))
    print(json.dumps(r["quantities"]))
    print("ALL PASS" if r["all_pass"] else "CHECKS FAILED", r["exports"])
    sys.exit(0 if r["all_pass"] else 1)
