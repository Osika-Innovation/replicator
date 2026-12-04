"""Ultimate Replicator parametric bounds model (task #31, Temporal Pincer backcast).

First-principles floors for every rung from Desktop Rev F/G to the materialisation
chamber: energy, information, force, bandwidth, and time. Pure stdlib + numpy,
deterministic, self-tested. Run: python3 cad/ultimate-replicator/bounds_model.py

Epistemic tags: DERIVED (one-line arithmetic from stated constants, units checked),
DOCUMENTED (measured physics values cited inline), CLAIM excluded by construction
(no unmediated coupling; intent enters only through a decoder).

Operator directive 2026-11-22: nothing human-gated. Every rung in the deletion
table carries its residual human minutes AND the automation path that removes them.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

# --- DOCUMENTED constants -----------------------------------------------------
C_LIGHT = 2.998e8          # m/s
HBAR = 1.0546e-34          # J s
K_B = 1.381e-23            # J/K
E_V = 1.602e-19            # J
L_P = 1.616e-35            # m, Planck length
N_A = 6.022e23
M_E = 9.109e-31            # kg electron
EPS0 = 8.854e-12
T_ROOM = 293.15            # K

# Reference object: 250 g iron mug (the final_replicator.html canonical object)
M_REF_KG = 0.250
FE_MOLAR = 55.85e-3        # kg/mol
ATOMS_FE = (M_REF_KG / FE_MOLAR) * N_A               # ~2.70e24
FE_COHESION_EV = 4.3       # DOCUMENTED cohesive energy
FE_ION1_EV = 7.9           # DOCUMENTED first ionization
FE_CP = 450.0              # J/(kg K)
FE_LATENT = 300e3          # J/kg fusion


def energy_floors() -> dict:
    """Per-atom operation tiers for one 250 g iron object (DERIVED from DOCUMENTED values)."""
    n = ATOMS_FE
    e_chem = FE_COHESION_EV * E_V * n                     # bond rearrangement only
    e_ion = (FE_COHESION_EV + FE_ION1_EV) * E_V * n       # release-to-plasma tier
    e_mc2 = M_REF_KG * C_LIGHT**2                          # make-from-energy tier
    kt_ln2 = K_B * T_ROOM * math.log(2)
    landauer_atom_exact = n * 100 * kt_ln2                 # erase 100 bits/atom (~756 kJ)
    n_vox = (M_REF_KG / 7874.0) / (10e-6) ** 3
    landauer_mesoscale = n_vox * 20 * kt_ln2               # erase 6.35e11 mesoscale bits (~1.78 nJ)
    # separation entropy floor for unmixing the bin into species (10 common species,
    # worst-case equimolar): kT ln(S) per atom
    e_unmix = n * K_B * T_ROOM * math.log(10)
    return dict(
        atoms=n,
        chem_bond_j=e_chem, ionize_j=e_ion, mc2_j=e_mc2,
        chem_mj=e_chem / 1e6, ionize_mj=e_ion / 1e6,
        mc2_megaton_tnt=e_mc2 / 4.184e15,
        landauer_j=landauer_atom_exact,
        landauer_atom_exact_j=landauer_atom_exact,
        landauer_mesoscale_j=landauer_mesoscale,
        unmix_entropy_j=e_unmix,
        unmix_entropy_kj=e_unmix / 1e3,
        note="L2 loop cost = losses only; mesoscale Landauer erasure is 1.78 nJ (negligible), "
             "whereas atom-exact Landauer erasure is 756 kJ (41% of 1.86 MJ chemical bond energy) "
             "and 10-species equimolar unmixing is 25.1 kJ (1.35% of bond energy) — reinforcing "
             "mesoscale tiering",
    )


def information_floors() -> dict:
    """Object equation sizes and the boundary/keeper/link budgets (DERIVED)."""
    atom_exact_bits = ATOMS_FE * 100                      # 100 bits/atom (species+place)
    # mesoscale: 10 um voxels, ~20 bits (species phase tag), 250 g Fe ~ 31.8 cm3
    v_voxel = (10e-6) ** 3
    n_vox = (M_REF_KG / 7874.0) / v_voxel
    meso_bits = n_vox * 20
    # holographic boundary bound on a 1 m diameter screen sphere (r = 0.5 m)
    area = 4 * math.pi * 0.5**2
    holographic_bits = area / (4 * L_P**2 * math.log(2))
    keeper_bits = 1e12                                    # Fe:LiNbO3 per cm3 (DOCUMENTED order)
    link_pbps = 1e15                                      # reference 1 Pbit/s
    return dict(
        atom_exact_bits=atom_exact_bits,
        mesoscale_voxel_bits=meso_bits,
        ordered_parametric_bits="1e4-1e7 (KB-MB; grain list + boundaries)",
        holographic_bound_bits=holographic_bits,
        keeper_fe_linbo3_bits_per_cm3=keeper_bits,
        keeper_fits_mesoscale=meso_bits < keeper_bits,
        keeper_fits_atom_exact=atom_exact_bits < keeper_bits,
        stream_time_atom_exact_yr=atom_exact_bits / link_pbps / (365.25 * 86400),
        stream_time_mesoscale_s=meso_bits / link_pbps,
        note="mesoscale (10 um voxel) equations fit ONE cm3 keeper and stream in ~0.6 ms at "
             "1 Pbit/s; atom-exact never fits anything and must travel as matter (T-A) or "
             "be re-derived by scan-streaming at the same cost as the write itself",
    )


def force_and_field_floors() -> dict:
    """Mechanical/field limits per actuation tier (DERIVED/DOCUMENTED)."""
    # air acoustics: strong-nonlinear ceiling ~ 1 kPa focal pressure in practice
    p_air_max = 1.0e3
    # gravity compensation for 250 g over a 0.05 m diameter footprint
    a_obj = math.pi * 0.025**2
    fgrav = M_REF_KG * 9.81
    p_needed = fgrav / a_obj
    # Child-Langmuir at 1 eV, 1 um gap (brick-slab anchor): ~7 nA per channel
    j_cl_na = 7.0
    return dict(
        air_acoustic_practical_ceiling_pa=p_air_max,
        levitate_250g_pressure_pa=p_needed,
        air_can_levitate_250g=p_needed < p_air_max,
        child_langmuir_na_per_channel=j_cl_na,
        note="air acoustics carries macroscopic objects (1.25 kPa needed vs ~1 kPa practical: "
             "marginal, so macroscopic assembly wants reduced gravity sag share or object-"
             "support rings); ion channels stay at nA/channel forcing two-scale brick assembly",
    )


def thermal_loop_floors() -> dict:
    """L2 recapture: outside supply vs recapture fraction for a 250 g Fe write (DERIVED)."""
    e_loop = (FE_COHESION_EV + FE_ION1_EV) * E_V * ATOMS_FE
    rows = {}
    for eta in (0.9, 0.99, 0.9999):
        e_loss = (1 - eta) * e_loop
        rows[f"eta_{eta}"] = dict(loss_j=e_loss,
                                  seconds_at_2kw=e_loss / 2000.0,
                                  adiabatic_k_if_failed=e_loop / (M_REF_KG * FE_CP + 0) if eta == 0.9 else None)
    return dict(loop_j=e_loop, rows=rows,
                fault_containment_note="if recapture fails mid-write, 5.3 MJ thermalizes in the "
                                       "work volume (~1.3 kg TNT); the chamber must dump it into "
                                       "the loop bus or a sacrificial thermal mass, never the room")


def intent_bandwidth_budget() -> dict:
    """Physical intent-to-field information budget (DERIVED; unmediated coupling excluded)."""
    bci_bits_s = (5.0, 30.0)     # DOCUMENTED order for non-invasive EEG decode of choices
    eq_ordered = 1e6             # bits, parametric ordered object
    eq_meso = information_floors()["mesoscale_voxel_bits"]
    return dict(
        noninvasive_bci_decode_bits_s=bci_bits_s,
        time_to_specify_ordered_min=[eq_ordered / b / 60 for b in bci_bits_s],
        time_to_specify_mesoscale_yr=[eq_meso / b / (365.25 * 86400) for b in bci_bits_s],
        conclusion="raw intent bandwidth (5-30 bit/s) matches ONLY parametric object graphs "
                   "(KB-MB: menu/CAD-class choices, ~ minutes); mesoscale and atom-exact "
                   "equations must be synthesized by the decoder+compiler from a small intent "
                   "seed. The interface is a compiler, not a cable. No unmediated "
                   "consciousness-to-field coupling is asserted (CLAIM, out of scope).",
    )


def appearance_time_floors() -> dict:
    """What bounds the write time of a 250 g object (DERIVED)."""
    info = information_floors()
    en = energy_floors()
    field_set_s = 0.4 / C_LIGHT                    # light crosses 0.4 m volume
    field_set_hyp_s = 0.4 / 1.0                    # St. Clair c_h = 1 m/s branch (DRAWN there)
    return dict(
        field_set_ns=field_set_s * 1e9,
        field_set_hyperspace_s=field_set_hyp_s,
        energy_delivery_s_at_10kw=en["ionize_mj"] * 1e6 / 1e4,
        info_stream_s_mesoscale=info["stream_time_mesoscale_s"],
        binding="appearance time = max(field set, energy delivery, equation stream); "
                "at 10 kW supply and mesoscale equations the energy delivery dominates: "
                "~8.8 min per 250 g iron object at 99% recapture pre-paid — the 'instant "
                "replicator' requires either a stored-energy loop bus or eta >> 99%",
    )


RUNGS = [
    dict(rung="R1", name="Desktop Rev S acoustic + liquid volumetric (was Rev F acoustic, grains, mm)",
         status="CAD Rev S (17.08 kg nominal, brake-free 240.00 mm stops, #128); S-UNI1/S-VOL1/#119/#124 "
                "SIMULATED; nothing built",
         doors=["D3@grain"], human_min=45, modules=["M01", "M06", "M07", "M08"],
         human_acts=["build/align Rev S", "load feedstock"],
         automation="pre-kitted BOM + auto-generated assembly guide + machine-vision self-check; "
                    "K-INCHAMBER-CAL is already fully agentic (cavity sweep + sphere ramp + TMP117)"),
    dict(rung="R1.5", name="Rev F2 stock DURAN tube",
         status="CAD #37 done; #41 sim re-anchor done; carried into Rev S unchanged (stock DURAN O250x5)",
         doors=["D3@grain"], human_min=20, modules=["M07"], human_acts=["assemble stock tube"],
         automation="same as R1; stock tube removes custom-glass procurement act"),
    dict(rung="R2", name="12-port optical+acoustic chamber (um particles)", status="design",
         doors=["D3 3D multi-particle"], human_min=90, modules=["M01", "M05"],
         human_acts=["build second chamber", "optical alignment"],
         automation="OPH-T1/T2 protocols are pre-registered and agent-runnable; alignment via "
                    "SMI self-calibration loop; residual human act is one supervised build session"),
    dict(rung="R3", name="Brick slab (grown crystal bricks, cold weld)", status="draft 0.7 archived",
         doors=["cold joining"], human_min=120, modules=["M06"],
         human_acts=["brick feedstock prep", "weld QA"],
         automation="DELETABLE if R4 pattern-seeded growth lands first; brick prep automatable "
                    "as a powder-cartridge line (no bespoke handling)"),
    dict(rung="R4", name="Atom-array chamber (nanocrystal seeding)", status="concept",
         doors=["D2", "D3@atomic"], human_min=240, modules=["M01", "M05"],
         human_acts=["vacuum/cold-atom apparatus build"],
         automation="commercial cold-atom stack; agentic control is standard; ONE supervised "
                    "integration session is the floor"),
    dict(rung="R5", name="Materialisation chamber (whole objects)", status="door register",
         doors=["D2", "D3"], human_min=None, modules=["M01", "M02", "M03", "M04", "M05", "M06", "M07", "M08"],
         human_acts=["—"], automation="assembly-by-itself (self-copy, Sheet G) once R4 holds"),
]

DELETIONS = [
    dict(node="M-REV-G-36PORT", delete_if="OPH-T1 PASS (12-port Gor'kov uniqueness+lift, measured)",
         keep_if="OPH-T1 authority or uniqueness fail", human_saved_min=90,
         status="gated on bench", module="M01"),
    dict(node="M-A2 bench risk", delete_if="already SIMULATED closed (#33 docking 0.013-0.093 mm, "
         "#45 scan gates)", keep_if="OPH-T2 clone step fails on bench", human_saved_min=45,
         status="sim-closed, bench-confirm pending", module="M06"),
    dict(node="R3 brick slab", delete_if="R4 pattern-seeded nanocrystal write works at um scale",
         keep_if="D3 narrow door closes (fields cannot seed lattices)", human_saved_min=120,
         status="open", module="M06"),
    dict(node="U4 spiral toroidal / U5 toroid collar",
         delete_if="chamber operates exclusively on single-species feedstock or in a liquid host "
                   "(Arm E 81.4% acoustic solid ID) AND toroidal pulse shows no debond gain over "
                   "CPA drain (INS-11)",
         keep_if="air-chamber multi-element blind unmixing required (INS-33 / OPH-T3: air acoustics "
                 "are material-blind at 9.25% on solids while U4 eddy+Mie reaches 99.75%) OR "
                 "athermal electroplastic debond needed for dense feedstock",
         human_saved_min=None,
         status="conditional on air multi-element scan (INS-33) & debond delta", module="M03"),
    dict(node="U6 intent compiler (full BCI)", delete_if="menu/CAD parametric interface suffices "
         "for all Rung 1-3 products (it does: intent budget proves raw BCI cannot stream more)",
         keep_if="operator requires thought-driven specification", human_saved_min=None,
         status="deletable to a decoder-seeded compiler", module="M03"),
    # ---- #133 (INS-47): retirements and kills on the M01-M08 ladder
    dict(node="Lift brake + holding current", module="M07",
         delete_if="head rests on hard stops during jobs and gap/c drift is tracked in drive frequency (#119)",
         keep_if="ring-length lock range cannot cover +-3 K plus seat tolerance at a given H",
         human_saved_min=None,
         status="DELETED in Rev S (#128): 0 W hold, 0.14 kg brake and ~4.3 W holding heat removed; bench OPEN"),
    dict(node="UCL-05 +-1 mm / 0.02 mm gap actuator", module="M07",
         delete_if="#119 ring-length lock (18,750 ticks, 107 ppm = 0.063 K/word, +-136 range) + #128 hard stops",
         keep_if="bench seat tolerance exceeds +-0.5 mm or the lock misses the 80 % lift band",
         human_saved_min=None, status="RETIRED in #133 (SIMULATED + DERIVED + host-tested firmware #129)"),
    dict(node="UCL-04 RH-1 O12 axial bore through the lower stack", module="M06",
         delete_if="#90 S-UNI1 sealed M1 cassette with O12 rim transfer port (2.37x / 1.93x) and #124 "
                   "permeable-floor kill (p05 |r| 0.05-0.47)",
         keep_if="none: undrilled wafers at every stack", human_saved_min=None,
         status="RETIRED in #133 (SIMULATED)"),
    dict(node="UCL-09 RH-1 three contrawound plinth toroids", module="M03",
         delete_if="INS-09/INS-25: a toroid acts only on matter linking its core; plinth tori cannot reach "
                   "the build zone",
         keep_if="none as a plinth module; toroidal compute continues in M03 (HOLO P_M twin, #123)",
         human_saved_min=None, status="RETIRED in #133 (DERIVED + SIMULATED twin)"),
    dict(node="RG-1 radiation grating (CRYSTAL-1)", module="M01",
         delete_if="#124 screen below 1.3x Pa/V at 32-96 kHz",
         keep_if="a non-axisymmetric lattice beats the bare 2 mm wafer in a new pre-registered screen",
         human_saved_min=None,
         status="KILLED (#124 SIMULATED: ~1.08x; bare 2 mm wafer 3.6-3.8x at 32-64 kHz)"),
    dict(node="Optical phase-page relay through fibre bundles across the moving joint", module="M02",
         delete_if="phase drift 43.8 rad/K over 1 m (module_ladder.py) exceeds pi within a 0.1 K job drift",
         keep_if="none for a moving joint; pages cross as data and each M05 panel re-creates its field on "
                 "its own SLM",
         human_saved_min=None, status="DELETED by design in #133 (DERIVED)"),
]


def self_checks(e, i, f, t) -> dict:
    ok1 = abs(e["ionize_mj"] - 5.3) / 5.3 < 0.05            # matches final_replicator Sheet F
    ok2 = abs(e["mc2_megaton_tnt"] - 5.4) / 5.4 < 0.05
    ok3 = i["keeper_fits_mesoscale"] and not i["keeper_fits_atom_exact"]
    ok4 = abs(t["energy_delivery_s_at_10kw"] - 530) / 530 < 0.05
    ok5 = 1e68 < i["holographic_bound_bits"] < 1e70
    ok6 = e["landauer_mesoscale_j"] < 1e-6 and e["landauer_atom_exact_j"] > 5e5
    return dict(energy_loop_5p3MJ=ok1, mc2_5p4Mt=ok2, keeper_tiering=ok3,
                write_time_530s=ok4, holographic_bound=ok5, landauer_tiering=ok6,
                all_ok=all([ok1, ok2, ok3, ok4, ok5, ok6]))


def main() -> None:
    e, i, f, t = energy_floors(), information_floors(), force_and_field_floors(), appearance_time_floors()
    intent = intent_bandwidth_budget()
    checks = self_checks(e, i, f, t)
    receipt = dict(
        study="Ultimate Replicator parametric bounds (task #31, Temporal Pincer backcast)",
        register="DERIVED from DOCUMENTED constants; CLAIM excluded; bench N/A (bounds, not device)",
        date="2026-11-22", agent="kimi-matter", task=31,
        reference_object="250 g iron mug (final_replicator.html canonical)",
        energy_floors=e, information_floors=i, force_and_field_floors=f,
        thermal_loop=thermal_loop_floors(), intent_bandwidth=intent,
        appearance_time=t, self_checks=self_checks(e, i, f, t),
        rungs=RUNGS, deletion_table=DELETIONS,
        directive_2026_11_22="nothing human-gated: every residual human act above carries an "
                             "automation path; procurement stays operator-authorized by repo rule "
                             "(policy gate, not physics gate) and is reduced to one-click PO approval",
    )
    out = Path(__file__).parent
    (out / "bounds_receipt.json").write_text(json.dumps(receipt, indent=1))
    # v2 schema (#133, INS-47): every rung and deletion carries its M01-M08 bay
    from module_ladder import MODULES
    (out / "RUNG_DELETION_TABLE.json").write_text(json.dumps(
        {"version": 2, "date": "2026-11-26", "agent": "claude-ultimate", "task": 133,
         "register": "bookkeeping over SIMULATED / DERIVED receipts; nothing MEASURED",
         "history": [{"date": "2026-11-22", "agent": "kimi-matter", "task": 31,
                      "note": "v1 rungs and deletions kept verbatim except the R1/R1.5 rename to Rev S "
                              "and the added module tags"}],
         "modules": {m[0]: m[1] for m in MODULES},
         "module_rungs": [dict(id=m[0], rung1=m[2], rung1_status=m[3], rung2=m[4], rung2_status=m[5],
                               rung3=m[6], rung3_status=m[7]) for m in MODULES],
         "rungs": RUNGS, "deletions": DELETIONS}, indent=1, ensure_ascii=False))
    print(json.dumps({"self_checks": checks, "receipt": str(out / "bounds_receipt.json")}, indent=1))
    if not checks["all_ok"]:
        raise SystemExit("bounds self-checks failed")


if __name__ == "__main__":
    main()
