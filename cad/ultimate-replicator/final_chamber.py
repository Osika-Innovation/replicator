"""Final Replicator materialisation chamber: parametric concept CAD of the Sheet-A machine (hub #70).

The closed, final form: a full icosahedral screen of twelve tri-field ports around a 0.4 m work
volume, on a plinth that carries the release bin, the hold store with its portal rings, the keeper
crystal and clock, the loop bus, a thermal fault dump sized for a full-loop recapture failure, and
the balance that weighs the machine (test S1). Reference numerals follow the sheet set
(Sheet A general arrangement; Sheets B/C store, E write, F loop, G lock, H teleport).

Register of everything here: DERIVED concept geometry and arithmetic. The hyperspace store is drawn
as a DOOR part (portal rings are a callout, not a mechanism). Nothing here is a build drawing, and
nothing here sizes a Desktop Rev S part or the open-bath cell (claude-ultra #22, the bridge rung).

Two heads share the one plinth (hub #91, operator ruling 2026-11-24):
  * the BARREL (coaxial cylindrical build chamber over the cylindrical Release/Hold/Keeper plinth,
    joined at a mid-plane module) is the unified geometric family, the same two-zone stack as
    Desktop Rev S (O250) and Freestanding RH-1 (O460) grown to the 0.4 m work volume;
  * the ICOSAHEDRAL screen is kept as the theoretical isotropic bound (FINAL_CHAMBER.md section 6).
Every run writes both, the `unified_ladder` block, and (#133, INS-47) the `module_ladder` (M01-M08
bays) and `m02_interconnect` blocks from module_ladder.py. Family datum: the axis is Z and
the mid-plane Z = 0 is the radiating face of the lower end plate (the build floor); the build
cylinder runs 0..H above it, the mid-plane module and the plinth hang below it.

    python3 cad/ultimate-replicator/final_chamber.py            # params, report, SCAD, SVG sheets
    python3 cad/ultimate-replicator/final_chamber.py --barrel --png   # plus the barrel render
    python3 cad/ultimate-replicator/final_chamber.py --png      # plus PNG renders through OpenSCAD
    python3 cad/ultimate-replicator/final_chamber.py --export   # plus STL (minutes)
"""
from __future__ import annotations

import json
import math
import shutil
import subprocess
import sys
from dataclasses import asdict, dataclass
from itertools import combinations
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


@dataclass(frozen=True)
class Params:
    screen_radius: float = 0.500          # m, icosahedron circumradius (1 m across vertices)
    strut_d: float = 0.035
    panel_thickness: float = 0.006        # light-tight visor panels, the IEC enclosure
    port_pod_d: float = 0.100             # tri-field port pod (acoustic + optical + EM)
    port_pod_len: float = 0.180
    port_protrusion: float = 0.060        # m, pod face protrusion inside the shell
    work_radius: float = 0.200            # m, work volume (16) radius; object (40) max Ø0.4 m
    plinth_radius: float = 0.620
    plinth_height: float = 0.550
    portal_r_in: float = 0.060            # m, portal (32) inner ring
    portal_ratio: float = 3.0             # concentric counter-wound rings, 1:3 (Sheet C)
    portal_turns: int = 400               # per ring, one current, wound against each other
    dump_annulus_r: tuple = (0.48, 0.56)  # m, thermal dump annulus radii
    dump_annulus_h: float = 0.150         # m
    dump_cp: float = 4186.0               # water, J/(kg K)
    dump_max_rise_k: float = 50.0
    loop_energy_j: float = 5.3e6          # J, one release-write loop for the 250 g reference object
    loop_bus_kv: float = 10.0
    loop_cycle_s: float = 60.0
    bus_copper_mm2: float = 25.0
    keeper_cm3: float = 8.0               # Fe:LiNbO3 rack volume
    keeper_bits_per_cm3: float = 1e12     # DOCUMENTED order (BOUNDS.md)
    mesoscale_equation_bits: float = 6.4e11   # 250 g object at 10 um voxels (BOUNDS.md)
    bin_drawer: tuple = (0.35, 0.35, 0.18)  # m, release bin (22) drawer
    plinth_shell: float = 0.005           # m, plinth skin thickness (aluminium)
    crown_clearance_min: float = 0.050
    mass_budget_kg: float = 300.0


def icosahedron(radius: float) -> np.ndarray:
    """12 vertices, one straight up. Index 0 top, 1-5 upper ring, 6-10 lower ring, 11 base."""
    zr, rr = radius / math.sqrt(5), 2 * radius / math.sqrt(5)
    up = [(rr * math.cos(math.radians(72 * k)), rr * math.sin(math.radians(72 * k)), zr) for k in range(5)]
    lo = [(rr * math.cos(math.radians(36 + 72 * k)), rr * math.sin(math.radians(36 + 72 * k)), -zr) for k in range(5)]
    return np.array([(0, 0, radius)] + up + lo + [(0, 0, -radius)])


def edges(v: np.ndarray) -> list[tuple[int, int]]:
    a = 4 * np.linalg.norm(v[0]) / math.sqrt(10 + 2 * math.sqrt(5))
    return [(i, j) for i in range(12) for j in range(i + 1, 12) if abs(np.linalg.norm(v[i] - v[j]) - a) < 1e-6]


def faces(v: np.ndarray) -> list[tuple[int, int, int]]:
    """The 20 triangular faces (vertex triples whose mutual distances are all one edge)."""
    es = {frozenset(e) for e in edges(v)}
    return [(i, j, k) for i, j, k in combinations(range(12), 3)
            if frozenset((i, j)) in es and frozenset((i, k)) in es and frozenset((j, k)) in es]


def triad_partition(v: np.ndarray) -> list[tuple[int, int, int]]:
    """The twelve ports grouped into four disjoint triangular triads (Sheet H, part 76):
    four pairwise vertex-disjoint faces of the icosahedron, driven 120 deg apart."""
    fs = faces(v)
    for quad in combinations(range(len(fs)), 4):
        flat = [i for q in quad for i in fs[q]]
        if len(set(flat)) == 12:
            return [fs[q] for q in quad]
    return []


def layout(p: Params) -> dict:
    v = icosahedron(p.screen_radius)
    triads = triad_partition(v)
    zr, rr = p.screen_radius / math.sqrt(5), 2 * p.screen_radius / math.sqrt(5)
    crown_inradius = rr * math.cos(math.radians(36))
    ico_inradius = p.screen_radius * 0.7558         # centre-to-face distance
    return dict(v=v, edges=edges(v), faces=faces(v), triads=triads,
                crown_inradius=crown_inradius, ico_inradius=ico_inradius,
                ring_r=rr, ring_z=zr)


# ---------------------------------------------------------------- barrel variant (cylindrical head)

@dataclass(frozen=True)
class BarrelParams:
    """The same machine with a cylindrical chamber head: two wafer arrays + a glass cylinder,
    i.e. the Desktop Rev F geometry scaled to the 0.4 m work volume (the engineering path).
    Since #91 this is the unified family member, not a variant: see unified_ladder()."""
    wafer_d: float = 0.900                # m, two plates
    gap: float = 0.550                    # m between plates
    glass_od: float = 0.920               # m, stock-tube-class closing cylinder
    glass_t: float = 0.008
    ports_per_wafer: int = 19             # golden-spiral array
    side_ports: int = 12                  # ring band in the glass wall
    side_rows: tuple = (-0.16, 0.16)      # m, two rings about mid-gap
    port_pod_d: float = 0.100
    port_pod_len: float = 0.090           # m, pod body as drawn (shorter than the icosahedral pod)
    work_radius: float = 0.200
    plinth_radius: float = 0.620
    plinth_height: float = 0.550
    midplane_module_h: float = 0.030      # m, reflector annulus + transfer gate + thermal barrier
    wafer_t: float = 0.012                # m, end plate as drawn
    wafer_density: float = 2230.0         # kg/m3, borosilicate (ASSUMED; the plate material is open)
    glass_density: float = 2230.0


def golden_spiral(n: int, r_max: float) -> np.ndarray:
    g = math.pi * (3 - math.sqrt(5))
    return np.array([(r_max * math.sqrt((i + 0.5) / n) * math.cos(i * g),
                      r_max * math.sqrt((i + 0.5) / n) * math.sin(i * g)) for i in range(n)])


def barrel_ports(b: BarrelParams) -> np.ndarray:
    """Port positions (on the chamber walls) and inward directions, for coverage metrics."""
    cap = golden_spiral(b.ports_per_wafer, b.wafer_d / 2 - 0.07)
    pts = [(x, y, b.gap / 2) for x, y in cap] + [(x, y, -b.gap / 2) for x, y in cap]
    for zr in b.side_rows:
        for k in range(b.side_ports):
            a = 2 * math.pi * k / b.side_ports + (0 if zr < 0 else math.pi / b.side_ports)
            pts.append(((b.glass_od / 2) * math.cos(a), (b.glass_od / 2) * math.sin(a), zr))
    return np.array(pts)


def covering_radius_deg(dirs: np.ndarray, n_grid: int = 2562) -> float:
    """Max over the sky of the angular distance to the nearest port direction (DERIVED)."""
    d = dirs / np.linalg.norm(dirs, axis=1, keepdims=True)
    g = []
    ga = math.pi * (3 - math.sqrt(5))
    for i in range(n_grid):
        z = 1 - 2 * (i + 0.5) / n_grid
        r = math.sqrt(max(0.0, 1 - z * z))
        g.append((r * math.cos(i * ga), r * math.sin(i * ga), z))
    g = np.array(g)
    cos = g @ d.T
    return float(np.degrees(np.arccos(np.clip(cos.max(1), -1, 1)).max()))


def barrel_checks(b: BarrelParams, p: "Params | None" = None) -> dict:
    pts = barrel_ports(b)
    dirs = -pts / np.linalg.norm(pts, axis=1, keepdims=True)   # inward directions
    cov = covering_radius_deg(dirs)
    # port-to-port clearance on each wafer
    cap = golden_spiral(b.ports_per_wafer, b.wafer_d / 2 - 0.07)
    dmin = float(np.min([np.linalg.norm(cap[i] - cap[j]) for i in range(len(cap)) for j in range(i + 1, len(cap))]))
    # work sphere vs glass wall and wafers
    wall_clear = b.glass_od / 2 - b.glass_t - b.work_radius
    gap_clear = b.gap / 2 - b.work_radius
    out = dict(
        covering_radius_deg=dict(value=round(cov, 2), limit="minimise",
                                 note="sky coverage of the port directions; icosahedron-12 = 37.0 deg"),
        n_ports=dict(value=len(pts)),
        wafer_port_pitch_m=dict(value=round(dmin, 3), limit=">= 0.11", **{"pass": bool(dmin >= 0.11)}),
        wall_clear_m=dict(value=round(wall_clear, 3), limit=">= 0.05", **{"pass": bool(wall_clear >= 0.05)}),
        gap_clear_m=dict(value=round(gap_clear, 3), limit=">= 0.05", **{"pass": bool(gap_clear >= 0.05)}),
    )
    if p is not None:
        # same bookkeeping as the icosahedral mass budget: head + plinth shell + dump water + 25 kg
        tube = math.pi * (b.glass_od - b.glass_t) * b.glass_t * (b.gap - 0.02) * b.glass_density
        plates = 2 * math.pi * (b.wafer_d / 2) ** 2 * b.wafer_t * b.wafer_density
        pods = len(pts) * math.pi * (b.port_pod_d / 2) ** 2 * b.port_pod_len * 2500
        plinth = (2 * math.pi * p.plinth_radius * p.plinth_height + 2 * math.pi * p.plinth_radius ** 2) * p.plinth_shell * 2700
        dump = math.pi * (p.dump_annulus_r[1] ** 2 - p.dump_annulus_r[0] ** 2) * p.dump_annulus_h * 1e3
        total = tube + plates + pods + plinth + dump + 25.0
        out["mass_budget_kg"] = {
            "value": {"total": round(total, 1), "tube": round(tube, 1), "plates": round(plates, 1),
                      "pods": round(pods, 1), "plinth": round(plinth, 1), "dump_water": round(dump, 1)},
            "limit": f"<= {p.mass_budget_kg} kg", "pass": bool(total <= p.mass_budget_kg),
            "note": "same budget as the icosahedral head; plate material and pod mass are ASSUMED"}
    return out


# ---------------------------------------------------------------- unified cylindrical ladder (#91)

@dataclass(frozen=True)
class CylinderRung:
    """One member of the coaxial two-zone family, in the shared datum (axis Z, mid-plane Z = 0 at
    the lower end plate's radiating face). Lengths in metres. None = not dimensioned at the source."""
    key: str
    name: str
    chamber_od: float          # build-cylinder outer diameter
    chamber_id: float          # tightest inner diameter of the closing wall
    build_h: float             # H, end plate to end plate (the acoustic gap)
    plate_d: float             # end-plate (aperture) diameter
    plinth_d: float            # lower-zone outer diameter
    plinth_h: float | None     # lower-zone height below the mid-plane
    plinth_is_cylinder: bool
    register: str
    source: str


def unified_ladder(b: BarrelParams, p: Params) -> list[CylinderRung]:
    """Desktop -> Freestanding RH-1 -> Ultimate Barrel. The first two rows are copied from their
    own sources (they are not sized here); the last row is this file's BarrelParams."""
    return [
        CylinderRung("desktop", "Desktop Replicator Rev S", 0.250, 0.240, 0.240, 0.200, 0.294, 0.340, False,
                     "CAD verified, not built; 17.08 kg nominal, brake-free 240.00 mm hard stops, 0 W hold (#128)",
                     "coordination/system_constants.json desktop_geometry (Rev S); lower zone = 313 x 294 mm "
                     "chassis (plinth foot z 0-76) + O250 x 5 DURAN bucket; lower bezel top z = 340 mm "
                     "(desktop_replicator_params.json derived.lowerBezelTop). Bays M01-M08: module_ladder.py"),
        CylinderRung("freestanding", "Freestanding RH-1", 0.464, 0.436, 0.460, 0.410, 0.460, 1.060, True,
                     "twin-generated CAD; base and crown contents are envelopes only",
                     "cad/rh1-freestanding/rh1_params.json design: frontGlassOD 464, rearGlassOD 444 - "
                     "2 x 4 wall, chamberFloor 1060 -> chamberCeiling 1520, plateDiameter 410, bodyDiameter 460"),
        CylinderRung("ultimate", "Ultimate Barrel", b.glass_od, b.glass_od - 2 * b.glass_t, b.gap, b.wafer_d,
                     2 * b.plinth_radius, b.plinth_height + b.midplane_module_h, True,
                     "DERIVED concept geometry", "final_chamber.py BarrelParams"),
    ]


def ladder_checks(b: BarrelParams, p: Params) -> dict:
    rungs = unified_ladder(b, p)
    out: dict = {"datum": "axis Z; mid-plane Z = 0 at the lower end plate's radiating face; build "
                          "cylinder 0..H; mid-plane module and plinth below",
                 "rungs": []}
    for r in rungs:
        out["rungs"].append({
            **asdict(r),
            "aspect_h_over_id": round(r.build_h / r.chamber_id, 3),
            "plate_fill": round(r.plate_d / r.chamber_id, 3),
            "end_annulus_m": round((r.chamber_id - r.plate_d) / 2, 4),
            "plinth_over_chamber": round(r.plinth_d / r.chamber_od, 3)})

    def add(name, value, limit, ok, note=""):
        out[name] = {"value": value, "limit": limit, "pass": bool(ok), "note": note}

    add("scale_steps", [round(rungs[i + 1].chamber_od / rungs[i].chamber_od, 2) for i in range(len(rungs) - 1)],
        "each rung larger than the last in chamber OD, plate and build height",
        all(rungs[i + 1].chamber_od > rungs[i].chamber_od and rungs[i + 1].plate_d > rungs[i].plate_d
            and rungs[i + 1].build_h > rungs[i].build_h for i in range(len(rungs) - 1)),
        "chamber OD ratio rung to rung")
    add("plate_inside_wall", {r.key: round((r.chamber_id - r.plate_d) / 2, 4) for r in rungs},
        "end plate fits inside the closing wall at every rung", all(r.plate_d <= r.chamber_id for r in rungs),
        "radial room left for the hard reflector annulus (INS-40); 2 mm at the Ultimate rung is not a "
        "designed annulus, the plate is the end")
    add("plinth_carries_plate", {r.key: round(r.plinth_d / r.plate_d, 3) for r in rungs},
        "plinth diameter >= end-plate diameter at every rung", all(r.plinth_d >= r.plate_d for r in rungs),
        "the lower end plate and its annulus sit wholly on the lower zone (coaxial two-zone stack)")
    head_env = b.glass_od + b.port_pod_d
    add("ultimate_envelope_m", {"head_over_side_pods": round(head_env, 3), "plinth": round(2 * b.plinth_radius, 3),
                                "height_floor_to_upper_plate": round(b.plinth_height + b.midplane_module_h + b.gap, 3)},
        "1.0 m <= head <= plinth <= 1.24 m (2026-11-24 ruling)",
        1.0 <= head_env <= 2 * b.plinth_radius <= 1.24)
    add("aspect_note", {r.key: round(r.build_h / r.chamber_id, 3) for r in rungs}, "informational", True,
        "H/D is about 1 at Desktop and RH-1 and 0.61 at the Ultimate rung: the family shares axis, "
        "datum and stack order, not one aspect ratio. A similar-aspect barrel (H = 0.9 m) needs a "
        "third side ring (74 ports) to match the 62-port coverage of the squat one.")
    out["all_pass"] = all(c["pass"] for c in out.values() if isinstance(c, dict) and "pass" in c)
    return out


def scad_barrel(b: BarrelParams, p: Params) -> str:
    """Barrel assembly in the family datum: mid-plane Z = 0 at the lower end plate's radiating face."""
    up = np.array([0.0, 0.0, b.gap / 2])                 # work-centred -> datum coordinates
    f = lambda q: "[%.1f,%.1f,%.1f]" % tuple(float(x) * 1000 for x in (np.asarray(q) + up))
    H, mm = b.gap * 1e3, b.midplane_module_h * 1e3
    s = ["// Final Replicator, unified cylindrical family (barrel head) - final_chamber.py (hub #91). Units mm.",
         "// DERIVED concept. Datum: axis Z, mid-plane Z = 0 at the lower end plate's radiating face.",
         "$fn = 48;", "module seg(a, b, da, db) { hull() { translate(a) sphere(d = da); translate(b) sphere(d = db); } }",
         "module torus(r1, r2) { rotate_extrude() translate([r1,0,0]) circle(r = r2); }"]
    pts = barrel_ports(b)
    cap = pts[:2 * b.ports_per_wafer]
    ring = pts[2 * b.ports_per_wafer:]
    wt = b.wafer_t * 1e3
    # end plates: radiating faces at Z = 0 and Z = H
    s.append('color("#5a6472") translate([0,0,%.1f]) cylinder(d = %.1f, h = %.1f);' % (-wt, b.wafer_d * 1e3, wt))
    s.append('color("#5a6472") translate([0,0,%.1f]) cylinder(d = %.1f, h = %.1f);' % (H, b.wafer_d * 1e3, wt))
    # build cylinder
    s.append('color("#9fc2d8", 0.25) translate([0,0,10]) difference() { cylinder(d = %.1f, h = %.1f);'
             ' translate([0,0,-1]) cylinder(d = %.1f, h = %.1f); }'
             % (b.glass_od * 1e3, H - 20, (b.glass_od - 2 * b.glass_t) * 1e3, H - 18))
    # ports: plate pods point along the axis, ring pods point inward
    for q in cap:
        u = np.array([0.0, 0.0, -1.0 if q[2] > 0 else 1.0])
        s.append('color("#22262c") seg(%s, %s, %.1f, %.1f);' % (f(q), f(q + u * b.port_pod_len), b.port_pod_d * 1e3, b.port_pod_d * 1e3))
    for q in ring:
        u = np.array([-q[0], -q[1], 0.0])
        u = u / np.linalg.norm(u)
        s.append('color("#22262c") seg(%s, %s, %.1f, %.1f);' % (f(q), f(q + u * b.port_pod_len), b.port_pod_d * 1e3, b.port_pod_d * 1e3))
    # ghost object at the work centre
    s.append('color("#e0a428") translate([0,0,%.1f]) rotate([90,0,0]) torus(90, 28);' % (H / 2 - 40))
    # mid-plane module (reflector annulus + transfer gate + thermal barrier), then the plinth of the
    # icosahedral machine unchanged: Release bin drawer, Hold store, Keeper, loop bus, dump, balance
    ph, pr = p.plinth_height * 1e3, p.plinth_radius * 1e3
    top = -mm
    s.append('color("#39404c") translate([0,0,%.1f]) cylinder(r = %.1f, h = %.1f);' % (top, pr + 6, mm - wt))
    s.append('color("#262b33") translate([0,0,%.1f]) cylinder(r = %.1f, h = %.1f);' % (top - ph, pr, ph))
    s.append('color("#171b21") translate([0,0,%.1f]) cylinder(r = %.1f, h = 18);' % (top - ph, pr + 4))
    s.append('color("#0f1216") translate([%.1f,%.1f,%.1f]) cube([%.1f,%.1f,%.1f]);'
             % (pr - p.bin_drawer[0] * 1e3 - 25, -120.0, top - ph + 90, p.bin_drawer[0] * 1e3, 240.0, p.bin_drawer[2] * 1e3))
    for a in (0, 120, 240):
        s.append('color("black") translate([%.1f,%.1f,%.1f]) cylinder(d = 60, h = 30);'
                 % ((pr - 40) * math.cos(math.radians(a)), (pr - 40) * math.sin(math.radians(a)), top - ph - 30))
    return "\n".join(s) + "\n"


# ---------------------------------------------------------------- checks

def checks(p: Params) -> dict:
    L = layout(p)
    out: dict = {}

    def add(name, value, limit, ok, note=""):
        out[name] = {"value": value, "limit": limit, "pass": bool(ok), "note": note}

    v = L["v"]
    ang = math.degrees(math.acos(float(v[1] @ v[2]) / p.screen_radius ** 2))
    add("screen", {"ports": 12, "adjacent_axis_angle_deg": round(ang, 3)}, "12 ports, 63.435 deg",
        len(v) == 12 and abs(ang - 63.4349) < 1e-3, "full icosahedron, no vertex removed (closed machine)")

    triads = L["triads"]
    add("triad_partition", {"n_triads": len(triads), "triads": [list(t) for t in triads]},
        "4 disjoint triangular triads cover all 12 ports", len(triads) == 4,
        "Sheet H pulse triads; each triad is an icosahedron face, so its three ports are equidistant")

    add("portal_ratio", p.portal_ratio, "1:3 concentric, counter-wound", p.portal_ratio == 3.0,
        "centre-line field 8/9 of the inner ring; DOOR part, callout only")

    dump_vol_l = math.pi * (p.dump_annulus_r[1] ** 2 - p.dump_annulus_r[0] ** 2) * p.dump_annulus_h * 1e3
    dump_kg = dump_vol_l                      # water
    dump_cap = dump_kg * p.dump_cp * p.dump_max_rise_k
    add("thermal_dump", {"volume_l": round(dump_vol_l, 1), "capacity_mj": round(dump_cap / 1e6, 2)},
        ">= 5.3 MJ (one loop, full recapture failure)", dump_cap >= p.loop_energy_j,
        "BOUNDS.md fault floor: a mid-write recapture failure thermalizes the 5.3 MJ loop; the dump "
        "absorbs it within 50 K; never the room")

    pod_tip = p.screen_radius - p.port_protrusion - p.port_pod_len
    add("pod_to_work_volume_m", round(pod_tip - p.work_radius, 3), ">= 0.020",
        pod_tip - p.work_radius >= 0.020, "pod faces must not enter the work sphere")

    add("crown_opening", {"inradius_m": round(L["crown_inradius"], 3), "object_radius_m": p.work_radius},
        f">= {p.crown_clearance_min} m clear", L["crown_inradius"] - p.work_radius >= p.crown_clearance_min,
        "top vertex pod hinges out with the crown pentagon; the written object leaves upward")

    keeper_bits = p.keeper_cm3 * p.keeper_bits_per_cm3
    add("keeper_capacity", {"bits": keeper_bits, "mesoscale_equation_bits": p.mesoscale_equation_bits},
        "keeper >= mesoscale equation", keeper_bits >= p.mesoscale_equation_bits,
        "the household machine is a mesoscale machine (BOUNDS.md §2); atom-exact is never stored")

    current = p.loop_energy_j / p.loop_cycle_s / (p.loop_bus_kv * 1e3)
    ampacity = p.bus_copper_mm2 * 4.0        # ~4 A/mm2 conservative continuous
    add("loop_bus", {"current_a": round(current, 1), "bus_ampacity_a": ampacity},
        "current < ampacity", current < ampacity,
        "10 kV bus: one 250 g loop cycle per minute is 8.8 A; the bus is a control cable, not a power plant")

    add("work_volume_vs_panels_m", round(L["ico_inradius"] - p.work_radius, 3), ">= 0.100",
        L["ico_inradius"] - p.work_radius >= 0.100, "work sphere clears the inscribed panel planes")

    # mass budget: struts + panels + pods + plinth shell + dump water + keeper
    edge = float(np.linalg.norm(v[1] - v[2]))
    struts = 30 * edge * math.pi * (p.strut_d / 2) ** 2 * 2700
    panels = 20 * (math.sqrt(3) / 4 * edge ** 2) * p.panel_thickness * 1200
    pods = 12 * math.pi * (p.port_pod_d / 2) ** 2 * p.port_pod_len * 2500
    plinth = (2 * math.pi * p.plinth_radius * p.plinth_height + 2 * math.pi * p.plinth_radius ** 2) * p.plinth_shell * 2700
    total = struts + panels + pods + plinth + dump_kg + 25.0
    add("mass_budget_kg", {"total": round(total, 1), "struts": round(struts, 1), "panels": round(panels, 1),
                           "pods": round(pods, 1), "plinth": round(plinth, 1), "dump_water": round(dump_kg, 1)},
        f"<= {p.mass_budget_kg} kg", total <= p.mass_budget_kg)

    add("s1_balance", {"machine_kg": round(total, 1), "test_resolution_mg": 1.0},
        "informational", True,
        "Sheet C test S1: the whole chamber sits on the balance (38); a 1 kg parcel entering the "
        "store moves the reading by 9.8 N if D1 is open, nothing if it is closed")

    add("appearance_time", {"field_set_ns": round(0.4 / 2.998e8 * 1e9, 2)},
        "informational", True,
        "BOUNDS.md §4: appearance time is energy-delivery bound (~530 s at 10 kW), not field bound")

    out["quantities"] = {
        "envelope_m": [round(2 * L["ring_r"] + p.port_pod_d, 3),
                       round(p.screen_radius + p.plinth_height + 0.10, 3)],
        "screen_edge_m": round(edge, 4), "triads": [list(map(int, t)) for t in triads],
        "work_volume_litres": round(4 / 3 * math.pi * p.work_radius ** 3 * 1e3, 1),
        "dump_litres": round(dump_vol_l, 1), "keeper_bits": keeper_bits,
        "loop_bus_current_a": round(current, 1)}
    out["all_pass"] = all(c["pass"] for k, c in out.items() if isinstance(c, dict) and "pass" in c)
    return out


# ---------------------------------------------------------------- OpenSCAD

TRIAD_COLORS = ["#c0392b", "#1c6b6b", "#b7791f", "#5b3a8e"]


def _panel_prism(v, tri, thickness):
    """Six vertices of a face plate: outer triangle + inward-offset triangle."""
    a, b, c = (v[i] for i in tri)
    n = np.cross(b - a, c - a)
    n = n / np.linalg.norm(n)
    ctr = (a + b + c) / 3
    if n @ ctr < 0:
        n = -n
    inner = [x - n * thickness for x in (a, b, c)]
    return [a, b, c] + inner


def scad(p: Params, view: str = "beauty") -> str:
    """view='beauty': closed product exterior. view='cutaway': wedged engineering view."""
    L = layout(p)
    f = lambda q: "[%.4f,%.4f,%.4f]" % tuple(float(x) * 1000 for x in q)
    cut = view == "cutaway"
    s = ["// Final Replicator materialisation chamber, generated by final_chamber.py (hub #70). Units mm.",
         "// Concept geometry, DERIVED; portal rings are a DOOR callout, not a mechanism.",
         "$fn = 48;",
         "module seg(a, b, da, db) { hull() { translate(a) sphere(d = da); translate(b) sphere(d = db); } }",
         "module torus(r1 = 90, r2 = 28) { rotate_extrude() translate([r1,0,0]) circle(r = r2); }"]
    v = L["v"]
    centre = np.zeros(3)

    # ---- screen: struts (slim in beauty) + panel plates
    if not cut:
        s.append('color("#5a6472") {')
        for i, j in L["edges"]:
            s.append("  seg(%s, %s, %.1f, %.1f);" % (f(v[i]), f(v[j]), p.strut_d * 0.7 * 1e3, p.strut_d * 0.7 * 1e3))
        s.append("}")
        # dark glass panel prisms, slightly inward of the struts
        s.append('color("#1d2733", 0.88) {')
        for tri in L["faces"]:
            pts6 = _panel_prism(v, tri, p.panel_thickness)
            pp = ", ".join(f(q) for q in pts6)
            s.append("  polyhedron(points=[%s], faces=[[0,1,2],[5,4,3],[0,3,4],[1,4,5],[2,5,3],[0,2,5],[1,0,3],[2,1,5]], convexity=2);" % pp)
        s.append("}")
    else:
        s.append('color("silver") {')
        for i, j in L["edges"]:
            s.append("  seg(%s, %s, %.1f, %.1f);" % (f(v[i]), f(v[j]), p.strut_d * 1e3, p.strut_d * 1e3))
        s.append("}")
        s.append('color("#2c3e50", 0.30) {')
        for tri in L["faces"]:
            c3 = (v[tri[0]] + v[tri[1]] + v[tri[2]]) / 3
            if c3[0] > 0.05:
                continue
            pts6 = _panel_prism(v, tri, p.panel_thickness)
            pp = ", ".join(f(q) for q in pts6)
            s.append("  polyhedron(points=[%s], faces=[[0,1,2],[5,4,3],[0,3,4],[1,4,5],[2,5,3],[0,2,5],[1,0,3],[2,1,5]], convexity=2);" % pp)
        s.append("}")

    # ---- ports: flush domed caps at the vertices with triad accent rings
    triad_of = {}
    for ti, tri in enumerate(L["triads"]):
        for vi in tri:
            triad_of[vi] = ti
    for i, q in enumerate(v):
        u = q / np.linalg.norm(q)                       # outward
        col = TRIAD_COLORS[triad_of.get(i, 0)]
        if cut:
            tip = q - u * (p.port_protrusion + p.port_pod_len)
            s.append('color("%s") seg(%s, %s, %.1f, %.1f);' % (col, f(q), f(tip), p.port_pod_d * 1e3, p.port_pod_d * 1e3))
        else:
            cap = q + u * p.port_pod_d * 0.55
            ring = q + u * p.port_pod_d * 0.10
            s.append('color("#22262c") seg(%s, %s, %.1f, %.1f);' % (f(q - u * 0.01), f(cap), p.port_pod_d * 1.15 * 1e3, p.port_pod_d * 1.15 * 1e3))
            s.append('color("%s") seg(%s, %s, %.1f, %.1f);' % (col, f(ring), f(ring + u * 0.012), p.port_pod_d * 0.95 * 1e3, p.port_pod_d * 0.95 * 1e3))
            s.append('color("#0d1117") translate(%s) sphere(d = %.1f);' % (f(cap), p.port_pod_d * 0.45 * 1e3))

    # ---- work volume ghost + the written object
    if cut:
        s.append('color("#8b261d", 0.10) sphere(r = %.1f);' % (p.work_radius * 1e3))
    else:
        s.append('color("#8b261d", 0.05) sphere(r = %.1f);' % (p.work_radius * 1e3))
    s.append('color("#e0a428") translate([0,0,-40]) rotate([90,0,0]) torus();')

    # ---- plinth
    ph, pr = p.plinth_height * 1e3, p.plinth_radius * 1e3
    base_z = -p.screen_radius * 1e3 - 30
    if cut:
        s.append('module wedgekeep() { difference() { translate([0,0,%0.1f]) cylinder(r = %0.1f, h = %0.1f);'
                 ' translate([-%0.1f,0,%0.1f]) cube([%0.1f,%0.1f,%0.1f]); } }'
                 % (base_z - ph, pr + 5, ph, pr + 5, base_z - ph - 2, pr + 5, pr + 5, ph + 4))
        s.append('color("#3a3f4a") intersection() { wedgekeep();'
                 ' translate([0,0,%.1f]) difference() {'
                 ' cylinder(r = %.1f, h = %.1f);'
                 ' translate([0,0,-1]) cylinder(r = %.1f, h = %.1f);'
                 ' translate([%.1f,%.1f,%.1f]) cube([%.1f,%.1f,%.1f]); } }'
                 % (base_z - ph, pr, ph, pr - 12, ph + 2,
                    pr - p.bin_drawer[0] * 1e3 - 40, pr - 20, 60.0,
                    p.bin_drawer[0] * 1e3, p.bin_drawer[1] * 1e3, p.bin_drawer[2] * 1e3))
        s.append('color("steelblue", 0.55) intersection() { wedgekeep(); translate([0,0,%.1f]) difference() { cylinder(r = %.1f, h = %.1f); translate([0,0,-1]) cylinder(r = %.1f, h = %.1f); } }'
                 % (base_z - ph + 40, p.dump_annulus_r[1] * 1e3, p.dump_annulus_h * 1e3,
                    p.dump_annulus_r[0] * 1e3, p.dump_annulus_h * 1e3 + 2))
        s.append('color("orange") intersection() { wedgekeep(); union() { translate([0,0,%.1f]) torus(%.1f, 6); translate([0,0,%.1f]) torus(%.1f, 6); } }'
                 % (base_z - ph + 260, p.portal_r_in * 1e3, base_z - ph + 300, p.portal_r_in * p.portal_ratio * 1e3))
        s.append('color("#d4a017") intersection() { wedgekeep(); union() {')
        for k in range(4):
            s.append("  translate([%.1f,%.1f,%.1f]) cube([100,50,150]);" % (-280.0, -120.0 + 70 * k, base_z - ph + 60))
        s.append("} }")
        s.append('color("#7d3c98", 0.7) intersection() { wedgekeep(); translate([0,0,%.1f]) torus(%.1f, 10); }' % (base_z - 60, pr * 0.72))
    else:
        # clean exterior: matte shell, top collar ring, drawer seam, base ring
        s.append('color("#262b33") translate([0,0,%.1f]) cylinder(r = %.1f, h = %.1f);' % (base_z - ph, pr, ph))
        s.append('color("#39404c") translate([0,0,%.1f]) cylinder(r = %.1f, h = %.1f);' % (base_z - 14, pr + 6, 14))
        s.append('color("#171b21") translate([0,0,%.1f]) cylinder(r = %.1f, h = 18);' % (base_z - ph, pr + 4))
        s.append('color("#0f1216") translate([%.1f,%.1f,%.1f]) cube([%.1f,%.1f,%.1f]);'
                 % (pr - p.bin_drawer[0] * 1e3 - 25, -120.0, base_z - ph + 90,
                    p.bin_drawer[0] * 1e3, 240.0, p.bin_drawer[2] * 1e3))
    # balance feet (test S1)
    for a in (0, 120, 240):
        x = (pr - 40) * math.cos(math.radians(a))
        y = (pr - 40) * math.sin(math.radians(a))
        s.append('color("black") translate([%.1f,%.1f,%.1f]) cylinder(d = 60, h = 30);' % (x, y, base_z - ph - 30))
    # screen support struts from lower ring to plinth
    s.append('color("#454c57") {')
    for q in v[6:11]:
        s.append("  seg(%s, [%.1f,%.1f,%.1f], %.1f, %.1f);" % (f(q), q[0] * 1e3, q[1] * 1e3, base_z, p.strut_d * 1e3, p.strut_d * 1e3))
    s.append("}")
    return "\n".join(s) + "\n"


# ---------------------------------------------------------------- SVG sheets

def _svg(w, h, body, title):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" font-family="Helvetica,Arial,sans-serif">\n<rect width="%d" height="%d" fill="#fdfcf9"/>\n'
            '<text x="18" y="26" font-size="13" font-weight="700" fill="#8b261d">%s</text>\n%s</svg>\n') % (w, h, w, h, title, "\n".join(body))


def svg_elevation(p: Params, rep: dict) -> str:
    L, k, ox, oy = layout(p), 520.0, 330.0, 380.0
    X = lambda x: ox + k * x
    Z = lambda z: oy - k * z
    b = []
    R = p.screen_radius
    rr, zr = L["ring_r"], L["ring_z"]
    # screen outline (section through the axis)
    b.append('<path d="M %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f L %.1f %.1f Z" fill="#f3f7fa" stroke="#1a1815" stroke-width="2"/>'
             % (X(0), Z(R), X(-rr), Z(zr), X(-rr), Z(-zr), X(0), Z(-R), X(rr), Z(-zr), X(rr), Z(zr)))
    # work volume
    b.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="#8b261d" stroke-width="1.5" stroke-dasharray="5,4"/>'
             % (X(0), Z(0), p.work_radius * k))
    b.append('<text x="%.1f" y="%.1f" font-size="11" fill="#8b261d">16 work volume Ø0.4 m · 40 written object</text>' % (X(-0.19), Z(0.24)))
    # ports: two in section + pods
    for sx, vz in ((-1, zr), (1, zr), (-1, -zr), (1, -zr), (0, R), (0, -R)):
        px = sx * (rr if vz in (zr, -zr) else 0.0)
        ux, uz = -px, -vz
        n = math.hypot(ux, uz) or 1.0
        ux, uz = ux / n, uz / n
        b.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#1c6b6b" stroke-width="10" stroke-linecap="round"/>'
                 % (X(px), Z(vz), X(px + ux * (p.port_protrusion + p.port_pod_len)), Z(vz + uz * (p.port_protrusion + p.port_pod_len))))
        b.append('<circle cx="%.1f" cy="%.1f" r="8" fill="#1c6b6b"/>' % (X(px), Z(vz)))
    b.append('<text x="%.1f" y="%.1f" font-size="11" fill="#1c6b6b">14 port x12 (tri-field)</text>' % (X(rr) + 8, Z(zr)))
    # plinth (section) with internals
    ph = p.plinth_height
    bz = -R - 0.03
    b.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#ede7da" stroke="#1a1815" stroke-width="1.5"/>'
             % (X(-p.plinth_radius), Z(bz), 2 * p.plinth_radius * k, ph * k))
    # dump annulus in section
    b.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#bcd4ea" stroke="#1c447c"/>'
             % (X(-p.dump_annulus_r[1]), Z(bz - 0.07), (p.dump_annulus_r[1] - p.dump_annulus_r[0]) * k, p.dump_annulus_h * k))
    b.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#bcd4ea" stroke="#1c447c"/>'
             % (X(p.dump_annulus_r[0]), Z(bz - 0.07), (p.dump_annulus_r[1] - p.dump_annulus_r[0]) * k, p.dump_annulus_h * k))
    # portal rings in section (two concentric -> two circles fore-aft; draw as sectioned toroids)
    for r_, lbl in ((p.portal_r_in, "32"), (p.portal_r_in * p.portal_ratio, "")):
        b.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="#b7791f" stroke-width="3"/>'
                 % (X(0), Z(bz - 0.30), r_ * k))
    b.append('<text x="%.1f" y="%.1f" font-size="10.5" fill="#b7791f">32 portal 1:3 (DOOR)</text>' % (X(0.10), Z(bz - 0.30)))
    # bin drawer
    b.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#d9d2c3" stroke="#1a1815"/>'
             % (X(p.plinth_radius - p.bin_drawer[0] - 0.04), Z(bz - ph + 0.34), p.bin_drawer[0] * k, p.bin_drawer[2] * k))
    b.append('<text x="%.1f" y="%.1f" font-size="10.5" fill="#1a1815">22 bin</text>' % (X(p.plinth_radius - p.bin_drawer[0] - 0.02), Z(bz - ph + 0.33)))
    # keeper rack
    b.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#f0e2b6" stroke="#8b6d1f"/>'
             % (X(-p.plinth_radius + 0.10), Z(bz - ph + 0.30), 0.22 * k, 0.16 * k))
    b.append('<text x="%.1f" y="%.1f" font-size="10.5" fill="#8b6f1f">50 keeper · 52 clock</text>' % (X(-p.plinth_radius + 0.09), Z(bz - ph + 0.29)))
    # balance feet
    b.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#1a1815"/>'
             % (X(-p.plinth_radius + 0.06), Z(bz - ph) , 0.06 * k, 0.03 * k))
    b.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="#1a1815"/>'
             % (X(p.plinth_radius - 0.12), Z(bz - ph), 0.06 * k, 0.03 * k))
    b.append('<text x="%.1f" y="%.1f" font-size="10.5" fill="#1a1815">38 balance (S1: weigh the machine, 1 mg)</text>' % (X(-0.30), Z(bz - ph - 0.05)))
    q = rep["quantities"]
    notes = ["screen 12: full icosahedron, Ø1.0 m across vertices, 20 light-tight panels (IEC enclosure)",
             "12 tri-field ports, 4 teleport triads (Sheet H); crown opens upward for the object",
             "loop energy per 250 g write: 5.3 MJ; dump capacity %.1f MJ (%.0f L water)" % (rep["thermal_dump"]["value"]["capacity_mj"], q["dump_litres"]),
             "keeper %d cm3 = %.1e bits; mesoscale equation %.1e bits (BOUNDS.md)" % (p.keeper_cm3, q["keeper_bits"], p.mesoscale_equation_bits),
             "loop bus 10 kV, %.1f A per 60 s cycle (a control cable, not a power plant)" % q["loop_bus_current_a"],
             "appearance: field set 1.3 ns; write time is energy-delivery bound",
             "mass %.0f kg (budget %.0f)" % (rep["mass_budget_kg"]["value"]["total"], p.mass_budget_kg),
             "checks: %s" % ("all pass" if rep["all_pass"] else "FAIL, see report")]
    for i, t in enumerate(notes):
        b.append('<text x="680" y="%d" font-size="11.5" fill="#1a1815">%s</text>' % (70 + 19 * i, t))
    b.append('<text x="680" y="%d" font-size="10.5" fill="#5a544a">teal: tri-field ports · red dashed: work volume · blue: thermal dump · amber: portal (DOOR)</text>'
             % (70 + 19 * len(notes) + 8))
    return _svg(1180, 780, b, "FINAL REPLICATOR · SHEET A GENERAL ARRANGEMENT, ELEVATION · CONCEPT, DERIVED")


def svg_plan(p: Params, rep: dict) -> str:
    L, k, ox, oy = layout(p), 520.0, 350.0, 380.0
    X = lambda x: ox + k * x
    Y = lambda y: oy - k * y
    b = []
    pent = lambda idxs: " ".join("%.1f,%.1f" % (X(L["v"][i][0]), Y(L["v"][i][1])) for i in idxs)
    b.append('<polygon points="%s" fill="#f3f7fa" stroke="#1a1815" stroke-width="2"/>' % pent([1, 2, 3, 4, 5]))
    b.append('<polygon points="%s" fill="none" stroke="#1a1815" stroke-width="1.5" stroke-dasharray="4,4"/>' % pent([6, 7, 8, 9, 10]))
    b.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="#8b261d" stroke-width="1.5" stroke-dasharray="5,4"/>'
             % (X(0), Y(0), p.work_radius * k))
    # triad colouring of the 12 ports
    triad_of = {}
    for ti, tri in enumerate(L["triads"]):
        for vi in tri:
            triad_of[vi] = ti
    for i, qv in enumerate(L["v"]):
        col = TRIAD_COLORS[triad_of.get(i, 0)]
        b.append('<circle cx="%.1f" cy="%.1f" r="9" fill="%s"/>' % (X(qv[0]), Y(qv[1]), col))
        b.append('<text x="%.1f" y="%.1f" font-size="9" fill="#fff" text-anchor="middle">%d</text>' % (X(qv[0]), Y(qv[1]) + 3, i))
    for ti, tri in enumerate(L["triads"]):
        pts3 = " ".join("%.1f,%.1f" % (X(L["v"][i][0]), Y(L["v"][i][1])) for i in tri)
        b.append('<polygon points="%s" fill="none" stroke="%s" stroke-width="1.2" stroke-dasharray="6,3" opacity="0.8"/>'
                 % (pts3, TRIAD_COLORS[ti]))
    # plinth outline + internals in plan
    b.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="#1a1815" stroke-width="2"/>'
             % (X(0), Y(0), p.plinth_radius * k))
    b.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="#b7791f" stroke-width="2.5"/>'
             % (X(0), Y(0), p.portal_r_in * p.portal_ratio * k))
    b.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="#1c447c" stroke-width="1.5"/>'
             % (X(0), Y(0), p.dump_annulus_r[1] * k))
    notes = ["plan: 12 ports = 4 teleport triads (colours), each triad an icosahedron face",
             "triads driven 120 deg apart at half the pulse frequency (Sheet H, 76)",
             "portal rings on the centre line (amber), dump annulus (blue), bin drawer at front",
             "crown opening inradius %.0f mm passes the Ø400 mm object with %.0f mm clear"
             % (L["crown_inradius"] * 1e3, (L["crown_inradius"] - p.work_radius) * 1e3)]
    for i, t in enumerate(notes):
        b.append('<text x="720" y="%d" font-size="11.5" fill="#1a1815">%s</text>' % (90 + 19 * i, t))
    return _svg(1180, 760, b, "FINAL REPLICATOR · SHEET A GENERAL ARRANGEMENT, PLAN · CONCEPT, DERIVED")


# ---------------------------------------------------------------- main

def build(p: Params = Params(), export: bool = False) -> dict:
    rep = checks(p)
    (HERE / "final_chamber_params.json").write_text(json.dumps(asdict(p), indent=1))
    (HERE / "final_chamber.scad").write_text(scad(p, "beauty"))
    (HERE / "final_chamber_cutaway.scad").write_text(scad(p, "cutaway"))
    (HERE / "final_chamber_elevation.svg").write_text(svg_elevation(p, rep))
    (HERE / "final_chamber_plan.svg").write_text(svg_plan(p, rep))
    # the unified cylindrical family is written on every run (#91); --barrel only adds its render
    b = BarrelParams()
    rep["barrel_variant"] = barrel_checks(b, p)
    rep["barrel_variant"]["icosahedron_covering_radius_deg"] = round(
        covering_radius_deg(-(v2 := icosahedron(p.screen_radius)) / np.linalg.norm(v2, axis=1, keepdims=True)), 2)
    rep["unified_ladder"] = ladder_checks(b, p)
    # M01-M08 bays and the M02 interconnect budget (#133, INS-47)
    from module_ladder import interconnect_budget, module_ladder
    rep["module_ladder"] = module_ladder()
    rep["m02_interconnect"] = interconnect_budget()
    rep["family_pass"] = bool(rep["unified_ladder"]["all_pass"] and rep["module_ladder"]["all_pass"]
                              and rep["m02_interconnect"]["all_pass"] and all(
        c["pass"] for c in rep["barrel_variant"].values() if isinstance(c, dict) and "pass" in c))
    (HERE / "final_chamber_barrel.scad").write_text(scad_barrel(b, p))
    rep["exports"] = {}
    exe = shutil.which("openscad")
    if export and exe:
        (HERE / "renders").mkdir(exist_ok=True)
        jobs = {} if "--png" in sys.argv else {"final_chamber.stl": []}
        jobs.update({
            "renders/final_chamber_iso.png": ("final_chamber.scad",
                ["--imgsize=1600,1200", "--camera=40,-30,-140,62,0,20,4000", "--colorscheme=Cornfield"]),
            "renders/final_chamber_top.png": ("final_chamber.scad",
                ["--imgsize=1400,1400", "--camera=0,0,0,0,0,0,2600", "--colorscheme=Cornfield"]),
            "renders/final_chamber_cutaway.png": ("final_chamber_cutaway.scad",
                ["--imgsize=1600,1200", "--camera=0,0,-150,60,0,24,3200", "--colorscheme=Tomorrow"])})
        if "--barrel" in sys.argv:
            jobs["renders/final_chamber_barrel.png"] = ("final_chamber_barrel.scad",
                ["--imgsize=1600,1200", "--camera=0,0,-10,68,0,25,4700", "--colorscheme=Cornfield"])
        for name, (scadfile, args) in jobs.items():
            r = subprocess.run([exe, "-o", str(HERE / name), *args, str(HERE / scadfile)],
                               capture_output=True, text=True, timeout=1500)
            rep["exports"][name] = "ok" if r.returncode == 0 and (HERE / name).exists() else "failed: " + r.stderr.strip()[-200:]
    (HERE / "final_chamber_report.json").write_text(json.dumps(rep, indent=1))
    return rep


if __name__ == "__main__":
    r = build(export="--export" in sys.argv or "--png" in sys.argv)
    for k, c in r.items():
        if isinstance(c, dict) and "pass" in c:
            print("%-4s %-28s %s   (limit %s)" % ("PASS" if c["pass"] else "FAIL", k, json.dumps(c["value"]), c["limit"]))
    print(json.dumps(r["quantities"]))
    print("-- unified cylindrical family (barrel head, same plinth) --")
    for grp in ("barrel_variant", "unified_ladder", "module_ladder", "m02_interconnect"):
        for k, c in r[grp].items():
            if isinstance(c, dict) and "pass" in c:
                tag = "PASS" if c["pass"] else ("XFAIL" if c.get("expected_fail") else "FAIL")
                print("%-5s %-28s %s   (limit %s)" % (tag, k, json.dumps(c["value"]), c["limit"]))
    for g in r["unified_ladder"]["rungs"]:
        print("     %-26s OD %.3f  H %.3f  plate %.3f  plinth %.3f  H/D %.2f" % (
            g["name"], g["chamber_od"], g["build_h"], g["plate_d"], g["plinth_d"], g["aspect_h_over_id"]))
    print("ICOSAHEDRON:", "ALL PASS" if r["all_pass"] else "CHECKS FAILED",
          "| FAMILY:", "ALL PASS" if r["family_pass"] else "CHECKS FAILED", r["exports"])
    sys.exit(0 if r["all_pass"] and r["family_pass"] else 1)
