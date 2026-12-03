#!/usr/bin/env python3
"""Convert the Replicator CAD suite (Rev S prototype + M01-M08 upgrades + Ultimate Barrel) into compact web models.

    python3 tools/build_cad_model.py [--from PATH_TO_ENGINEERING_CHECKOUT]

Reads from the engineering checkout:
  - cad/desktop-replicator/desktop_replicator.obj + .mtl + module_manifest.json
  - cad/timeline/upgrades.obj + .mtl + upgrades_manifest.json + timeline_spec.json
  - cad/ultimate-replicator/final_chamber_barrel.obj + .mtl + final_chamber_barrel_manifest.json

Writes to docs/assets/cad/:
  - desktop.json + desktop.bin                   (Rev S Rung 1 prototype + tagged keep-outs)
  - upgrades.json + upgrades.bin                 (M01-M08 Rung 1.5 / Rung 2 / Rung 3 B-rep upgrades)
  - ultimate_barrel.json + ultimate_barrel.bin   (Stage T9 Ø920 mm Ultimate Barrel M01-M08 B-rep)
  - timeline.json                                (Canonical T0-T9 evolution schema)
  - module_manifest.json                         (Engineering #132 M01-M08 manifest)

The Three.js timeline viewer in docs/assets/cad-viewer.js loads desktop immediately and streams
upgrades / ultimate_barrel on demand (or preloads quietly).
"""
import argparse
import collections
import json
import os
import re
import shutil
from pathlib import Path

import numpy as np

import canon

ROOT = canon.ROOT
OUT = ROOT / 'docs/assets/cad'
DEFAULT = Path(os.environ.get('REPLICATOR_CANON', ROOT.parent.parent / 'replicator'))

DS = {
    'S01': ('subsystems.html#s01-chamber-and-stack-topology', 'S01 Chamber and stack'),
    'S02': ('subsystems.html#s02-storage-and-release-plinth', 'S02 Storage and release'),
    'S03': ('subsystems.html#s03-mid-plane-interface', 'S03 Mid-plane interface'),
    'S04': ('subsystems.html#s04-acoustic-array', 'S04 Acoustic array'),
    'S05': ('subsystems.html#s05-gap-actuator-and-resonance-lock', 'S05 Gap lock'),
    'S06': ('subsystems.html#s06-optical-tomography', 'S06 Optical ring'),
    'S08': ('subsystems.html#s08-control-and-firmware', 'S08 Control and firmware'),
    'S11': ('subsystems.html#s11-thermal-and-safety', 'S11 Thermal and safety'),
}
GUIDE = {
    'acoustics': ('acoustics.html', 'Acoustic bodies'),
    'optics': ('optics.html', 'Optics'),
    'compute': ('compute-control.html', 'Compute, sensing and control'),
    'matter': ('matter-loop.html', 'Scan, recover and matter stores'),
    'desktop': ('desktop-replicator.html#the-enclosure', 'The enclosure'),
    'heat': ('desktop-replicator.html#heat', 'Heat'),
    'upgrades': ('upgrades.html', 'Upgrade loop'),
    'crystals': ('crystals.html', 'Crystals'),
    'ultimate': ('ultimate-replicator.html', 'The long-term machine'),
}

MOD_LINKS = {
    'M01': ('S04', 'acoustics'),
    'M02': ('S08', 'upgrades'),
    'M03': ('S08', 'compute'),
    'M04': ('S08', 'crystals'),
    'M05': ('S06', 'optics'),
    'M06': ('S02', 'matter'),
    'M07': ('S01', 'desktop'),
    'M08': ('S05', 'desktop'),
}

# id: (title, plain summary, datasheet, guide, explode dx, dz in mm)
ASSEMBLIES = {
    'base': ('Base and plinth foot', 'The rounded-square CNC aluminium foot and white PA12 skin that hold the power supply, circuit boards, and lower plate.', 'S11', 'desktop', (-120, 430)),
    'electronics': ('Boards and power', 'The backplane, plug-in M.2 compute card, shared 12 MHz clock and 18 V power supply.', 'S08', 'compute', (0, -170)),
    'head-lower': ('Lower acoustic plate (Stack 1)', 'Undrilled Ø200 mm Borofloat wafer with six PZT-8 discs in a waterproof bore plug at the storage bucket floor.', 'S04', 'acoustics', (0, -95)),
    'bucket': ('Storage bucket', 'Fixed stock DURAN Ø250 × 5 mm glass cylinder straight under the build chamber for feedstock storage.', 'S02', 'matter', (0, 60)),
    'midplane': ('Mid-plane slot', 'Machined rim ring and three kinematic balls supporting the drop-in M1 cassette between the bucket and build chamber.', 'S03', 'matter', (0, 175)),
    'cassette': ('Mid-plane cassette (Stack 2 / M1)', 'Hand-removable sealed tray with an undrilled wafer, hard flat reflector annulus and Ø12 mm rim transfer port.', 'S03', 'matter', (0, 260)),
    'chamber': ('Chamber seal', 'Extra-soft closed-cell foam gasket where the lifting glass cylinder lands under the head weight.', 'S01', 'desktop', (0, 335)),
    'lift': ('Lifting glass tube and rear panels', 'Stock DURAN Ø250 × 5 mm build cylinder, carrier ring, moving centre spine and six flat internal rear panels.', 'S01', 'desktop', (0, 430)),
    'optics': ('Laser ring (optional SMI)', 'Optional clear-window self-mixing laser strips.', 'S06', 'optics', (-95, 235)),
    'tower': ('Rear tower and lift drive', 'Fixed corner pieces holding two SFU1210 ball screws, MGN12H carriages, brake-free brushless servo and belts.', 'S01', 'desktop', (-240, 90)),
    'head-upper': ('Upper acoustic plate (Stack 3)', 'Matching undrilled Ø200 mm wafer and PZT-8 bore plug suspended inside the top of the lifting cylinder.', 'S04', 'acoustics', (0, 570)),
    'head': ('Head', 'Lifting upper deck, white PA12 shell, top cap and exhaust louvres resting on two 240.00 mm hard stops during jobs.', 'S05', 'desktop', (0, 670)),
    'console': ('Touchscreen wedge', 'White printed PA12 45° front console wedge carrying the 7-inch touchscreen, status LED and USB-C service port.', 'S08', 'desktop', (170, -30)),
    'keepout': ('Reserved Rung 2–3 bays', 'Massless keep-out volumes (HDR140–HDR160) verified clear of every Rung 1 solid for photonic compute, K-1 memory and fiber routing.', 'S01', 'upgrades', (0, 0)),
}

PART_RULES = [
    (r'rear-panel|bucket-panel', 'S06', 'optics', 'One of six flat internal panels round the rear 180° inside the glass. Carries sensors and passive Pinna baffles in Rung 1; swaps for fiber-fed volumetric hologram projectors in Rung 2.'),
    (r'bore-plug|plug-o-ring', 'S03', 'matter', 'Waterproof sandwich bore plug whose twin radial O-rings seal smoothly against the DURAN glass bore with zero end-edge point load.'),
    (r'lift-plug', 'S03', 'matter', 'Finger grip point for lifting the M1 mid-plane cassette out by hand when the head is raised.'),
    (r'ball-screw|screw-(top|bottom)-bearing', 'S01', 'desktop', 'Catalogue SFU1210 Ø12 mm ball screw (10 mm lead) and BK10/BF10 bearings inside a fixed corner piece.'),
    (r'ball-nut|nut-arm', 'S01', 'desktop', 'Preloaded ball nut and CNC aluminium nut arm coupling the screw to the moving centre spine through a brush-sealed slot.'),
    (r'brushless-servo|servo-', 'S05', 'acoustics', 'Brake-free integrated brushless lift servo. Switches off once seated on the 240.00 mm hard stops (0 W hold); shorted windings give a ~55 mm/s safe sink on power loss.'),
    (r'sync-belt|drive-belt|-pulley', 'S01', 'desktop', 'HTD-3M 9 mm timing belt and pulleys in the base synchronising both ball screws.'),
    (r'head-down-stop|home|limit-sensor', 'S05', 'desktop', 'Hardened stainless stop on the deck setting the 240.00 mm build gap passively under head weight (0 W hold).'),
    (r'corner-piece|centre-spine|slot-brush', 'S01', 'desktop', 'Lift structure: printed PA12 corner skins over CNC Al frame plates, laser-bent 2.5 mm Al centre spine, and nylon strip brushes.'),
    (r'^head-down-interlock|^interlock-plunger', 'S11', 'desktop', 'Direct-opening safety switch pressed by the spine foot; opening it cuts bridge-enable and laser power in hardware.'),
    (r'^pzt-patch|^m1-pzt-patch', 'S04', 'acoustics', 'Ø16 × 0.4 mm silvered PZT-8 piezo disc bonded behind the Borofloat wafer — both drives sound and listens to echoes.'),
    (r'c0-reference-piezo', 'S04', 'acoustics', 'Uncoupled reference PZT-8 disc tracking ceramic temperature drift (~0.3 %/°C) for real-time bridge cancellation.'),
    (r'radiating-plate|^m1-wafer', 'S04', 'acoustics', 'Undrilled Ø200 × 1.0 mm Schott Borofloat 33 wafer (2 mm option for liquid builds), clamped softly at its rim.'),
    (r'^spring-contact|^pogo|^rim-pogo', 'S04', 'compute', 'Phosphor-bronze spring pogo contacts carrying power and SpinalBus across removable cartridges without soldered cables.'),
    (r'bridge-driver|series-inductor|tap-network|ad7380', 'S08', 'compute', 'IXDD604 tri-state H-bridge, damped 2 × 33 µH series inductors, matched differential tap network and 16-bit AD7380 SAR ADC.'),
    (r'rp2350b|compute-card|compute-slot|swappable-compute', 'S08', 'compute', 'Collocated RP2350B Prime-Edge MCU (< 60 kB static SRAM) or plug-in M.2 Prime-Core compute card.'),
    (r'master-xin|backplane|ui-controller|haptic-lamina-pcb', 'S08', 'compute', '4-layer FR-4 field PCB: base backplane with shared 12 MHz XIN+SYNC clock star, or collocated HAPTIC lamina PCB.'),
    (r'usb-c|dc-inlet|dc-power|rear-io', 'S08', 'compute', '18 V DC power entry, USB-C host/service interface and rear I/O bulkhead.'),
    (r'thermal|heatsink|louvre|baffle-radiation|air-sensor|humidity', 'S11', 'heat', 'Thermal routing and climate telemetry keeping the ceiling wafer warmer than the floor wafer against chamber convection.'),
    (r'bleed|ground-clip', 'S11', 'desktop', 'Beryllium-copper / phosphor-bronze static-bleed contact draining triboelectric glass charge (q <= 0.2 pC, INS-31).'),
    (r'^chamber-glass-cylinder', 'S01', 'desktop', 'Stock SCHOTT DURAN Ø250 × 5 mm borosilicate cylinder that rises 265 mm with the head for 360° chamber access.'),
    (r'^storage-bucket-glass', 'S02', 'matter', 'Fixed waterproof SCHOTT DURAN Ø250 × 5 mm glass storage cylinder coaxial under the build chamber.'),
    (r'^bucket-', 'S02', 'matter', 'Storage bucket hardware: bayonet mount ring, upper gasket, inspection LED ring and bucket view camera.'),
    (r'^m1-reflector-annulus', 'S03', 'acoustics', 'CNC-machined hard flat aluminium ring around the M1 wafer maintaining >= 0.85 acoustic end reflection.'),
    (r'^m1-transfer-gate|^m1-gate|^m1-transfer-port|^m1-port', 'S03', 'matter', 'Ø12 mm flush rim transfer port (0.25 % of end area) passing feedstock between the lower bucket and build chamber.'),
    (r'^m1-|^cassette|^mid-plane|^rim-|^latch-strike', 'S03', 'matter', 'Mid-plane cassette and kinematic three-ball rim slot allowing tool-less hand lift-out.'),
    (r'^lift-|spring|^descent|^carriage|^counterbalance|^umbilical', 'S01', 'desktop', 'Linear guide rail, carriage, or rolling copper FFC service loop inside the right corner piece.'),
]

MODULE_NAME_RULES = [
    (r'sensor|interlock|plunger|camera|c0-reference', 'M08'),
    (r'umbilical|spring-contact|pogo|bus-block', 'M02'),
    (r'rear-panel|rear-pinna', 'M05'),
    (r'stack-1-(dry-break|filldrain)|bucket', 'M06'),
]
MODULE_ASSEMBLY_DEFAULT = {
    'head-lower': 'M01', 'cassette': 'M01', 'midplane': 'M01', 'head-upper': 'M01', 'electronics': 'M03', 'optics': 'M05',
    'bucket': 'M06', 'base': 'M07', 'tower': 'M07', 'head': 'M07', 'lift': 'M07', 'console': 'M07', 'chamber': 'M07',
    'keepout': 'M02',
}
MODULE_TAG = re.compile(r'^(M0[1-8])__(.+)$')

RENAME = {'pzt': 'PZT', 'pcb': 'PCB', 'usb': 'USB', 'c': 'C', 'dc': 'DC', 'io': 'I/O', 'led': 'LED', 'ui': 'UI', 'smi': 'SMI',
          'mcu': 'MCU', 'ad7380': 'AD7380', 'rp2350b': 'RP2350B', 'xin': 'XIN', 'm1': 'M1', 'm2': 'M2', 'c0': 'C0',
          'l': 'left', 'r': 'right', 'o': 'O', 'sync': 'sync', 'psu': 'PSU', 'ref': 'reference', 'k': 'K', '1': '1'}

MATERIAL_LABEL = {
    'anodized': 'anodised aluminium', 'plateMetal': 'dark metal', 'columnMetal': 'rail steel', 'ceramic': 'ceramic', 'copper': 'copper',
    'bronze': 'phosphor bronze', 'pzt': 'PZT-8 ceramic', 'glass': 'DURAN borosilicate glass', 'borofloat': 'Borofloat 33 wafer',
    'photonic': 'optical film', 'former': 'PEEK former', 'slaResin': 'SLA photopolymer', 'fr4': '4-layer FR-4 PCB',
    'polymer': 'POM polymer', 'emissive': 'LED / emissive', 'placeholder': 'reserved keep-out envelope',
    'transmitter': 'transducer housing', 'enclosure': 'bead-blasted Al', 'display': '7-inch touchscreen glass',
    'matteBlack': 'matte black SLA / anodized Al', 'silicone': 'silicone elastomer', 'absorber': 'SLA micro-perforated absorber',
    'icPackage': 'electronic IC', 'connector': 'connector', 'cable': 'copper FFC harness', 'steel': 'hardened steel',
    'ferrite': 'ferrite', 'insulation': 'melamine foam', 'foil': 'Al radiation foil', 'ptfe': 'PTFE',
    'printedWhite': 'SLS/MJF PA12 white skin', 'uiNavy': 'touchscreen UI', 'uiGrey': 'touchscreen UI',
    'uiWhite': 'touchscreen UI', 'uiCyan': 'touchscreen UI', 'uiAmber': 'touchscreen UI',
    'uiGreen': 'touchscreen UI', 'uiRed': 'touchscreen UI',
}


def title(slug):
    words = [RENAME.get(w, w) for w in slug.split('-')]
    t = ' '.join(words)
    return t[:1].upper() + t[1:] if t else slug


def classify_r1_process(slug: str, mat: str) -> str:
    """Map every Rev S Rung 1 part onto its exact normal-manufacturing route (matching MANUFACTURING.md)."""
    s = slug.lower()
    if mat == 'placeholder':
        return 'fiber_optics'
    if mat == 'printedWhite':
        return 'polymer_3dp'
    if mat in ('slaResin', 'absorber') or 'rear-pinna' in s or ('rear-panel' in s):
        return 'sla_resin'
    if 'centre-spine' in s or mat in ('insulation', 'ptfe', 'foil') or 'gasket' in s or 'wiper-lip' in s:
        return 'sheet_metal'
    if mat in ('glass', 'borofloat'):
        return 'cots_glass'
    if (mat in ('fr4', 'icPackage', 'connector', 'cable', 'pzt', 'display', 'emissive')
            or mat.startswith('ui')):
        return 'pcb_elec'
    if (any(k in s for k in ('ball-screw', 'ball-nut', 'bearing', 'lift-rail', 'lift-carriage',
                             'servo', 'belt', 'pulley', 'brush-seal', 'o-ring', 'gap-pad',
                             'foot', 'stop', 'screw-', 'plate-screw', 'kinematic-ball',
                             'interlock', 'plunger', 'dry-break'))
            or mat in ('silicone', 'steel')):
        return 'cots_mech'
    return 'cnc_al'


def parse_obj(obj_path: Path):
    verts, parts, cur = [], collections.OrderedDict(), None
    for line in obj_path.read_text().splitlines():
        if line.startswith('v '):
            verts.append([float(x) for x in line.split()[1:4]])
        elif line.startswith('o '):
            cur = line[2:].strip()
            parts[cur] = {'material': None, 'faces': []}
        elif line.startswith('usemtl ') and cur is not None:
            parts[cur]['material'] = line.split()[1]
        elif line.startswith('f ') and cur is not None:
            idx = [int(tok.split('/')[0]) - 1 for tok in line.split()[1:]]
            for k in range(1, len(idx) - 1):
                parts[cur]['faces'].append((idx[0], idx[k], idx[k + 1]))
    return np.array(verts, dtype=np.float64), parts


def parse_mtl(mtl_path: Path) -> dict:
    out, name = {}, None
    for line in mtl_path.read_text().splitlines():
        t = line.split()
        if not t:
            continue
        if t[0] == 'newmtl':
            name = t[1]
            out[name] = {'color': [0.5, 0.5, 0.5], 'opacity': 1.0, 'emissive': 0.0}
        elif t[0] == 'Kd' and name:
            out[name]['color'] = [round(float(x), 3) for x in t[1:4]]
        elif t[0] == 'd' and name:
            out[name]['opacity'] = round(float(t[1]), 3)
        elif t[0] == 'Ke' and name:
            vals = [float(x) for x in t[1:4]]
            out[name]['emissive'] = round(max(vals), 3)
    return out


def pack_mesh_bundle(verts: np.ndarray, parts_dict: dict, build_record):
    positions, indices, out_parts = [], [], []
    vbase = 0
    tri_offset = 0
    for key, p in parts_dict.items():
        if not p['faces']:
            continue
        faces = np.array(p['faces'], dtype=np.int64)
        used = np.unique(faces)
        remap = np.zeros(len(verts), dtype=np.int64)
        remap[used] = np.arange(len(used))
        pv = verts[used]
        lo, hi = pv.min(0), pv.max(0)
        positions.append(pv.astype(np.float32))
        indices.append((remap[faces] + vbase).astype(np.uint32))
        rec = build_record(key, p, lo, hi, vbase, len(used), tri_offset, len(faces))
        out_parts.append(rec)
        vbase += len(used)
        tri_offset += len(faces)
    pos = np.concatenate(positions)
    idx = np.concatenate(indices).ravel()
    return pos, idx, out_parts


def build_desktop(src_root: Path):
    cad = src_root / 'cad/desktop-replicator'
    verts, parts = parse_obj(cad / 'desktop_replicator.obj')
    mats = parse_mtl(cad / 'desktop_replicator.mtl')
    header = (cad / 'desktop_replicator.obj').read_text().splitlines()[0].lstrip('# ').strip()

    manifest_path = cad / 'module_manifest.json'
    man_by_group = {}
    if manifest_path.exists():
        mm = json.loads(manifest_path.read_text())
        for g in mm.get('groups', []):
            man_by_group[g['group']] = g
        shutil.copyfile(manifest_path, OUT / 'module_manifest.json')
        print('  copied module_manifest.json')

    def rec(raw_key, p, lo, hi, vbase, nv, toff, nt):
        tag = MODULE_TAG.match(raw_key)
        tagged = tag.group(1) if tag else None
        key = tag.group(2) if tag else raw_key
        asm, slug = key.split('__', 1)
        if asm not in ASSEMBLIES:
            raise SystemExit(f'unknown assembly {asm!r}: add it to ASSEMBLIES')
        ds, guide, text = ASSEMBLIES[asm][2], ASSEMBLIES[asm][3], None
        for pattern, d, g, t in PART_RULES:
            if re.search(pattern, slug):
                ds, guide, text = d, g, t
                break
        mg = man_by_group.get(raw_key, {})
        module = mg.get('module') or tagged or MODULE_ASSEMBLY_DEFAULT[asm]
        msrc = 'engineering-manifest' if mg else ('obj-tag' if tagged else 'handbook-rules')
        if msrc == 'handbook-rules':
            for pattern, mid in MODULE_NAME_RULES:
                if re.search(pattern, slug):
                    module = mid
                    break
        is_ko = (asm == 'keepout')
        return {
            'id': raw_key,
            'shortId': key,
            'assembly': asm,
            'module': module,
            'moduleSource': msrc,
            'rung': mg.get('rung', 'Rung 1'),
            'name': mg.get('title', title(slug)),
            'material': MATERIAL_LABEL.get(p['material'], p['material']),
            'matKey': p['material'],
            'process': classify_r1_process(slug, p['material']),
            'register': mg.get('register', 'derived'),
            'moving': bool(mg.get('moving', asm in ('head', 'head-upper', 'lift'))),
            'keepout': is_ko,
            'explode': mg.get('explode', [0, 0, 0]),
            'massKg': mg.get('mass_kg', 0),
            'bbox': [round(float(v), 1) for v in (*lo, *hi)],
            'vert': [vbase, nv],
            'tri': [toff, nt],
            'subsystem': DS[ds][0],
            'subsystemLabel': DS[ds][1],
            'guide': GUIDE[guide][0],
            'guideLabel': GUIDE[guide][1],
            'text': mg.get('note') or text,
        }

    pos, idx, out_parts = pack_mesh_bundle(verts, parts, rec)
    (OUT / 'desktop.bin').write_bytes(pos.tobytes() + idx.tobytes())
    lo, hi = pos.min(0), pos.max(0)
    model = {
        'schema': 'etherworks-cad/2',
        'name': 'Desktop Replicator',
        'revision': 'Rev S (17.08 kg brake-free prototype, M01-M08)',
        'source': 'fieldc desktop export (#132)',
        'exportHeader': header,
        'units': 'mm',
        'frame': 'z up, floor at z = 0, front at +x',
        'counts': {'vertices': int(len(pos)), 'indices': int(len(idx)), 'parts': len(out_parts)},
        'bounds': [round(float(v), 1) for v in (*lo, *hi)],
        'assemblies': [
            {'id': k, 'title': v[0], 'summary': v[1], 'subsystem': DS[v[2]][0], 'subsystemLabel': DS[v[2]][1],
             'guide': GUIDE[v[3]][0], 'guideLabel': GUIDE[v[3]][1], 'explode': list(v[4])}
            for k, v in ASSEMBLIES.items()
        ],
        'materials': mats,
        'modules': [
            {'id': mid,
             'parts': sum(1 for q in out_parts if q['module'] == mid and not q['keepout']),
             'keepouts': sum(1 for q in out_parts if q['module'] == mid and q['keepout']),
             'source': sorted({q['moduleSource'] for q in out_parts if q['module'] == mid})}
            for mid in [f'M0{i}' for i in range(1, 9)]
        ],
        'parts': out_parts,
    }
    (OUT / 'desktop.json').write_text(json.dumps(model, separators=(',', ':'), ensure_ascii=False) + '\n')
    print(f"  desktop: {len(out_parts)} parts, {len(idx)//3:,} tris, {(OUT/'desktop.bin').stat().st_size//1024} kB bin")


def build_upgrades(src_root: Path):
    tl = src_root / 'cad/timeline'
    if not (tl / 'upgrades.obj').exists():
        print('  [skip] cad/timeline/upgrades.obj not found')
        return
    shutil.copyfile(tl / 'timeline_spec.json', OUT / 'timeline.json')
    print('  copied timeline.json')

    verts, parts = parse_obj(tl / 'upgrades.obj')
    uman = json.loads((tl / 'upgrades_manifest.json').read_text())
    by_id = {p['id']: p for p in uman['parts']}

    def rec(raw_key, p, lo, hi, vbase, nv, toff, nt):
        meta = by_id[raw_key]
        mod = meta['module']
        ds, guide = MOD_LINKS[mod]
        return {
            'id': raw_key,
            'module': mod,
            'rung': meta['rung'],
            'assembly': f"{mod.lower()}-{meta['rung'].lower()}",
            'name': meta['title'],
            'material': meta['material_label'],
            'matKey': meta['material'],
            'process': meta['process'],
            'register': meta['register'],
            'moving': bool(meta['moving']),
            'explode': meta['explode'],
            'massKg': meta['mass_kg'],
            'volumeCm3': meta['volume_cm3'],
            'bbox': [round(float(v), 1) for v in (*lo, *hi)],
            'vert': [vbase, nv],
            'tri': [toff, nt],
            'subsystem': DS[ds][0],
            'subsystemLabel': DS[ds][1],
            'guide': GUIDE[guide][0],
            'guideLabel': GUIDE[guide][1],
            'text': meta['note'],
        }

    pos, idx, out_parts = pack_mesh_bundle(verts, parts, rec)
    (OUT / 'upgrades.bin').write_bytes(pos.tobytes() + idx.tobytes())
    lo, hi = pos.min(0), pos.max(0)
    bundle = {
        'schema': 'etherworks-cad-upgrades/1',
        'source': 'cad/timeline/build_upgrade_modules.py (OpenCascade B-rep)',
        'units': 'mm',
        'counts': {'vertices': int(len(pos)), 'indices': int(len(idx)), 'parts': len(out_parts)},
        'bounds': [round(float(v), 1) for v in (*lo, *hi)],
        'materials': uman['materials'],
        'parts': out_parts,
    }
    (OUT / 'upgrades.json').write_text(json.dumps(bundle, separators=(',', ':'), ensure_ascii=False) + '\n')
    print(f"  upgrades: {len(out_parts)} parts, {len(idx)//3:,} tris, {(OUT/'upgrades.bin').stat().st_size//1024} kB bin")


def build_ultimate_barrel(src_root: Path):
    ult = src_root / 'cad/ultimate-replicator'
    if not (ult / 'final_chamber_barrel.obj').exists():
        print('  [skip] cad/ultimate-replicator/final_chamber_barrel.obj not found')
        return
    verts, parts = parse_obj(ult / 'final_chamber_barrel.obj')
    bman = json.loads((ult / 'final_chamber_barrel_manifest.json').read_text())
    by_id = {p['id']: p for p in bman['parts']}

    def rec(raw_key, p, lo, hi, vbase, nv, toff, nt):
        meta = by_id[raw_key]
        mod = meta['module']
        ds, _ = MOD_LINKS[mod]
        return {
            'id': raw_key,
            'module': mod,
            'rung': 'R3-Barrel',
            'assembly': mod.lower(),
            'name': meta['title'],
            'material': meta['material_label'],
            'matKey': meta['material'],
            'process': meta['process'],
            'register': meta['register'],
            'moving': bool(meta['moving']),
            'explode': meta['explode'],
            'massKg': meta['mass_kg'],
            'volumeCm3': meta['volume_cm3'],
            'bbox': [round(float(v), 1) for v in (*lo, *hi)],
            'vert': [vbase, nv],
            'tri': [toff, nt],
            'subsystem': DS[ds][0],
            'subsystemLabel': DS[ds][1],
            'guide': GUIDE['ultimate'][0],
            'guideLabel': GUIDE['ultimate'][1],
            'text': meta['note'],
        }

    pos, idx, out_parts = pack_mesh_bundle(verts, parts, rec)
    (OUT / 'ultimate_barrel.bin').write_bytes(pos.tobytes() + idx.tobytes())
    lo, hi = pos.min(0), pos.max(0)
    bundle = {
        'schema': 'etherworks-cad-barrel/1',
        'name': 'Ultimate Barrel (Ø920 mm)',
        'source': 'cad/ultimate-replicator/build_ultimate_barrel_cad.py (OpenCascade B-rep)',
        'units': 'mm',
        'counts': {'vertices': int(len(pos)), 'indices': int(len(idx)), 'parts': len(out_parts)},
        'bounds': [round(float(v), 1) for v in (*lo, *hi)],
        'materials': bman['materials'],
        'parts': out_parts,
    }
    (OUT / 'ultimate_barrel.json').write_text(json.dumps(bundle, separators=(',', ':'), ensure_ascii=False) + '\n')
    print(f"  ultimate_barrel: {len(out_parts)} parts, {len(idx)//3:,} tris, {(OUT/'ultimate_barrel.bin').stat().st_size//1024} kB bin")


def compute_complexity_metrics():
    """Compute exact subtractive complexity metrics (discrete parts, moving parts, wired joints)
    for every timeline stage T0-T9 and every module M01-M08 across rungs, writing them into timeline.json."""
    tl_path = OUT / 'timeline.json'
    desk = json.loads((OUT / 'desktop.json').read_text())
    upg = json.loads((OUT / 'upgrades.json').read_text())
    bar = json.loads((OUT / 'ultimate_barrel.json').read_text())
    tl = json.loads(tl_path.read_text())
    rep = tl['replace_rules']

    def active_desktop(mod_states, mod_filter=None):
        out = []
        for p in desk['parts']:
            if p.get('keepout'):
                continue
            m = p['module']
            if mod_filter and m != mod_filter:
                continue
            cur = mod_states.get(m, 'R1')
            if any(pref in p['id'] for pref in rep.get(m, {}).get(cur, [])):
                continue
            out.append(p)
        for p in upg['parts']:
            m = p['module']
            if mod_filter and m != mod_filter:
                continue
            cur = mod_states.get(m, 'R1')
            if p['rung'] == cur or (p['rung'] == 'R2_feet' and cur == 'R2'):
                out.append(p)
        return out

    def summarize(plist):
        # Exclude purely decorative touchscreen UI graphic tiles from mechanical/electrical part counts
        mech = [p for p in plist if 'screen-ui-' not in p['id']]
        n_total = len(mech)
        n_moving = sum(1 for p in mech if p.get('moving'))
        n_wired = sum(1 for p in mech if p.get('process') == 'pcb_elec' or any(k in p['id'] for k in ('umbilical', 'spring-contact', 'pogo', 'bus-block', 'rim-contact', 'wire')))
        return {'parts': n_total, 'moving': n_moving, 'wired': n_wired}

    stage_stats = {}
    for st in tl['stages']:
        if st.get('model') == 'ultimate_barrel':
            plist = bar['parts']
        else:
            plist = active_desktop(st['module_states'])
        stage_stats[st['id']] = summarize(plist)

    mod_stats = {}
    for mod in [f'M0{i}' for i in range(1, 9)]:
        rungs = {}
        for r in ('R1', 'R1.5', 'R2', 'R3'):
            rungs[r] = summarize(active_desktop({mod: r}, mod_filter=mod))
        rungs['T9'] = summarize([p for p in bar['parts'] if p['module'] == mod])
        mod_stats[mod] = rungs

    tl['complexity'] = {'stages': stage_stats, 'modules': mod_stats}
    tl_path.write_text(json.dumps(tl, indent=2, ensure_ascii=False) + '\n')
    print('  complexity reduction (parts / moving / wired):')
    for sid, st in stage_stats.items():
        print(f'    {sid}: {st["parts"]:3d} parts | {st["moving"]:3d} moving | {st["wired"]:3d} wired/elec')
    print('  per-module R1 -> R3 -> T9:')
    for mod, rm in mod_stats.items():
        print(f'    {mod}: R1={rm["R1"]["parts"]} ({rm["R1"]["moving"]} mov) -> R2={rm["R2"]["parts"]} -> R3={rm["R3"]["parts"]} ({rm["R3"]["moving"]} mov) -> T9={rm["T9"]["parts"]} ({rm["T9"]["moving"]} mov)')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--from', dest='source', type=Path, default=DEFAULT)
    args = ap.parse_args()
    src = args.source.resolve()
    OUT.mkdir(parents=True, exist_ok=True)
    build_desktop(src)
    build_upgrades(src)
    build_ultimate_barrel(src)
    compute_complexity_metrics()


if __name__ == '__main__':
    main()
