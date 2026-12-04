"""Final Replicator materialisation chamber — OpenCascade B-rep twin of final_chamber.py (hub #70).

Same pattern as twin/Tools/ha0_step.py: CadQuery B-rep solids -> STEP + STL, so the concept
chamber sits on the production CAD toolchain (the desktop machine's path: Swift HA0Model ->
fieldc -> B-rep STEP with the G-HA0-STEP parity gate). Geometry parameters and checks live in
final_chamber.py; this file reuses them and adds nothing new to the design.

Run with the project CAD interpreter (CadQuery):  python3 cad/ultimate-replicator/final_chamber_step.py
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import cadquery as cq

sys.path.insert(0, str(Path(__file__).resolve().parent))
import final_chamber as fc

HERE = Path(__file__).resolve().parent


def cyl_between(a, b, d):
    a, b = cq.Vector(*a), cq.Vector(*b)
    h = (b - a).Length
    return cq.Solid.makeCylinder(d / 2, h, a, (b - a).normalized())


def sphere(c, d):
    return cq.Solid.makeSphere(d / 2, cq.Vector(*c))


def torus(c, r1, r2, normal=(0, 0, 1)):
    return cq.Solid.makeTorus(r1, r2, cq.Vector(*c), cq.Vector(*normal))


def panel_plate(v, tri, t):
    pts6 = fc._panel_prism(v, tri, t)
    w = cq.Wire.makePolygon([cq.Vector(*x) for x in pts6[:3]] + [cq.Vector(*pts6[0])])
    n = cq.Vector(*np_cross(pts6[1] - pts6[0], pts6[2] - pts6[0]))
    n = n.normalized()
    ctr = (pts6[0] + pts6[1] + pts6[2]) / 3
    if n.dot(cq.Vector(*ctr)) < 0:
        n = -n
    return cq.Solid.extrudeLinear(w, [], n * t)


def np_cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def build_parts(p: fc.Params) -> dict:
    L = fc.layout(p)
    v = L["v"]
    parts = {}
    # screen struts + vertex nodes
    struts = [cyl_between(v[i], v[j], p.strut_d) for i, j in L["edges"]]
    parts["screen_struts"] = struts
    parts["screen_nodes"] = [sphere(q, p.port_pod_d * 1.15) for q in v]
    parts["panels"] = [panel_plate(v, tri, p.panel_thickness) for tri in L["faces"]]
    # port pods: inward-facing capsules behind each vertex
    pods = []
    for q in v:
        u = -q / (sum(float(x) ** 2 for x in q) ** 0.5)
        pods.append(cyl_between(q, q + u * (p.port_protrusion + p.port_pod_len), p.port_pod_d))
    parts["port_pods"] = pods
    # work-volume ghost object (the written object): small torus at centre
    parts["written_object"] = [torus((0, 0, -0.04), 0.09, 0.028, normal=(1, 0, 0))]
    # plinth body with bin drawer pocket
    ph, pr = p.plinth_height, p.plinth_radius
    base_z = -p.screen_radius - 0.030
    plinth = cq.Solid.makeCylinder(pr, ph, cq.Vector(0, 0, base_z - ph))
    drawer = cq.Solid.makeBox(p.bin_drawer[0], p.bin_drawer[1], p.bin_drawer[2],
                              cq.Vector(pr - p.bin_drawer[0] - 0.025, -p.bin_drawer[1] / 2, base_z - ph + 0.09))
    parts["plinth"] = [plinth.cut(drawer)]
    # thermal dump annulus
    dump = cq.Solid.makeCylinder(p.dump_annulus_r[1], p.dump_annulus_h, cq.Vector(0, 0, base_z - ph + 0.04)) \
        .cut(cq.Solid.makeCylinder(p.dump_annulus_r[0], p.dump_annulus_h + 0.002, cq.Vector(0, 0, base_z - ph + 0.039)))
    parts["thermal_dump"] = [dump]
    # portal rings 1:3 (DOOR callout)
    parts["portal_rings"] = [torus((0, 0, base_z - ph + 0.26), p.portal_r_in, 0.006),
                             torus((0, 0, base_z - ph + 0.30), p.portal_r_in * p.portal_ratio, 0.006)]
    # keeper rack slabs
    parts["keeper"] = [cq.Solid.makeBox(0.10, 0.05, 0.15, cq.Vector(-0.28, -0.12 + 0.07 * k, base_z - ph + 0.06))
                       for k in range(4)]
    # loop bus torus
    parts["loop_bus"] = [torus((0, 0, base_z - 0.06), pr * 0.72, 0.010)]
    # balance feet
    parts["balance_feet"] = [cq.Solid.makeCylinder(0.030, 0.030, cq.Vector((pr - 0.04) * math.cos(math.radians(a)),
                             (pr - 0.04) * math.sin(math.radians(a)), base_z - ph - 0.03)) for a in (0, 120, 240)]
    # support struts from lower ring to plinth top
    parts["supports"] = [cyl_between(q, (q[0], q[1], base_z), p.strut_d) for q in v[6:11]]
    return parts


def main() -> None:
    p = fc.Params()
    rep = fc.checks(p)
    assert rep["all_pass"], "geometry checks must pass before B-rep export"
    parts = build_parts(p)
    shapes = []
    counts = {}
    for name, lst in parts.items():
        counts[name] = len(lst)
        shapes.extend(lst)
    comp = cq.Compound.makeCompound(shapes)
    step_path = HERE / "final_chamber.step"
    stl_path = HERE / "final_chamber.stl"
    cq.exporters.export(cq.Workplane(obj=comp), str(step_path))
    cq.exporters.export(cq.Workplane(obj=comp), str(stl_path), tolerance=0.5e-3, angularTolerance=0.3)
    out = dict(parts=counts, n_solids=len(shapes), step=str(step_path), stl=str(stl_path),
               step_bytes=step_path.stat().st_size, stl_bytes=stl_path.stat().st_size,
               geometry_checks="12/12 pass (final_chamber.py)")
    (HERE / "final_chamber_step_report.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
