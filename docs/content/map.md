# System mind map

<div class="lead">The Replicator from first principles: one prototype-agnostic skeleton centered on <strong>THE REPLICATOR</strong>, unifying actuation and sensing by reciprocity across five timeless domains. Click any node to open its <strong>Temporal Pincer</strong> card bridging bench reality to physical limits.</div>

<div class="mm-app" id="mindmap-app" data-catalog="../catalog.json" data-mindmap="../mindmap.json">
<noscript>
<div class="callout note"><strong>Interactive view needs JavaScript.</strong> Without scripts, browse the five-domain atlas table below for every guide in the handbook.</div>
</noscript>
</div>
<script id="mm-canon" type="application/json">{
  "desktop": {
    "gap_mm": "{{c:desktop_geometry.gap_mm}}",
    "envelope_mm": "{{c:desktop_geometry.envelope_mm|x}}",
    "nominal_mass_kg": "{{c:desktop_geometry.nominal_mass_kg}}",
    "lift_moving_mass_kg": "{{c:desktop_geometry.lift_moving_mass_kg}}",
    "lift_stroke_mm": "{{c:desktop_geometry.lift_stroke_mm}}",
    "wafer_material": "{{c:desktop_geometry.wafer_material}}",
    "wafer_diameter_mm": "{{c:desktop_geometry.wafer_diameter_mm}}",
    "wafer_thickness_mm": "{{c:desktop_geometry.wafer_thickness_mm}}",
    "ports_per_plate": "{{c:desktop_geometry.ports_per_plate}}",
    "pzt_diameter_mm": "{{c:desktop_geometry.pzt_diameter_mm}}",
    "pzt_thickness_mm": "{{c:desktop_geometry.pzt_thickness_mm}}",
    "comb_tones_hz": "{{c:desktop_geometry.comb_tones_hz|khz}}",
    "golomb_band_khz": "{{c:desktop_geometry.golomb_band_khz|range}}",
    "plate_bending_stress_limit_mpa": "{{c:desktop_geometry.plate_bending_stress_limit_mpa}}",
    "glass_cylinder_id_od_mm": "{{c:desktop_geometry.glass_cylinder_id_od_mm|x}}",
    "air_temp_tolerance_k": "{{c:desktop_geometry.air_temp_tolerance_k}}",
    "calibration_phase_tol_deg": "{{c:desktop_geometry.calibration_phase_tol_deg}}",
    "calibration_gain_tol_pct": "{{c:desktop_geometry.calibration_gain_tol_pct}}"
  },
  "haptic": {
    "bridge_rail_v": "{{c:haptic_pzt.bridge_rail_v}}",
    "adc_fallback_mpn": "{{c:haptic_pzt.adc_fallback_mpn}}",
    "hbridge_driver_mpn": "{{c:haptic_pzt.hbridge_driver_mpn}}",
    "sfdr_gate_min_db": "{{c:haptic_pzt.sfdr_gate_min_db}}",
    "sfdr_simulated_dbc": "{{c:haptic_pzt.sfdr_simulated_dbc}}",
    "c0_nominal_pf": "{{c:haptic_pzt.c0_nominal_pf}}",
    "max_trace_cap_pf": "{{c:haptic_pzt.max_trace_cap_pf}}",
    "first_particle": "{{c:haptic_pzt.first_particle}}"
  },
  "smi": {
    "total_ommatidia": "{{c:mosquito_smi.total_ommatidia}}",
    "laser_wavelength_nm": "{{c:mosquito_smi.laser_wavelength_nm}}",
    "comparator_mpn": "{{c:mosquito_smi.comparator_mpn}}",
    "lightread_coef_rad_per_pa_m": "{{c:mosquito_smi.lightread_coef_rad_per_pa_m}}",
    "emitter_cap_mw": "{{c:mosquito_smi.emitter_cap_mw}}",
    "class1_limit_mw": "{{c:mosquito_smi.class1_limit_mw}}"
  },
  "clock": {
    "xin_hz": "{{c:clock_and_bus.xin_hz|mhz}}",
    "sys_clk_hz": "{{c:clock_and_bus.sys_clk_hz|mhz}}",
    "pio_tick_ns": "{{c:clock_and_bus.pio_tick_ns}}",
    "pio_tick_phase_deg_at_160khz": "{{c:clock_and_bus.pio_tick_phase_deg_at_160khz}}",
    "sync_skew_max_ns": "{{c:clock_and_bus.sync_skew_max_ns}}",
    "spinal_bus_mbps_range": "{{c:clock_and_bus.spinal_bus_mbps_range|range}}",
    "pcb_count": "{{c:clock_and_bus.pcb_count}}",
    "mcu_count_full_machine": "{{c:clock_and_bus.mcu_count_full_machine}}",
    "ring_lock_n_ref_ticks": "{{c:clock_and_bus.ring_lock_n_ref_ticks}}",
    "ring_lock_range_ticks": "{{c:clock_and_bus.ring_lock_range_ticks}}"
  },
  "cadence": {
    "cadence_sparse_max_kb": "{{c:cadence_brain.cadence_sparse_max_kb}}",
    "rp2350_sram_total_kb": "{{c:cadence_brain.rp2350_sram_total_kb}}",
    "rp2350_settle_target_ms_range": "{{c:cadence_brain.rp2350_settle_target_ms_range|range}}",
    "spectral_norm_max": "{{c:cadence_brain.spectral_norm_max}}"
  },
  "em": {
    "max_bead_charge_pc": "{{c:electrostatics_and_matter_loop.max_bead_charge_pc}}",
    "chamber_ambient_rh_pct_range": "{{c:electrostatics_and_matter_loop.chamber_ambient_rh_pct_range|range}}",
    "eps_r0p5mm_image_clamp_1g_pc": "{{c:electrostatics_and_matter_loop.eps_r0p5mm_image_clamp_1g_pc}}"
  },
  "toroidal": {
    "compact_toroid_collar_id_mm_range": "{{c:dissolve_and_toroidal.compact_toroid_collar_id_mm_range|range}}",
    "electroplastic_energy_reduction_vs_melt_x": "{{c:dissolve_and_toroidal.electroplastic_energy_reduction_vs_melt_x|range}}",
    "borofloat_chiral_spiral_trace_thickness_um": "{{c:dissolve_and_toroidal.borofloat_chiral_spiral_trace_thickness_um}}"
  }
}</script>
<script src="../assets/mindmap.js" defer></script>

## How to read the Temporal Pincer map

Every part of the machine is viewed from both ends of time simultaneously:

1. **Left (`<- From Today`):** the current benchtop design and simulation numbers pulled directly from the shared engineering constants (`canon.json`) and catalog, always carrying their honest evidence labels ([Current state](status.html#evidence-labels)).
2. **Center (`Active Frontier`):** the modular swap or physical gate currently bridging today's platform to the next capability rung ([Upgrade loop](upgrades.html)).
3. **Right (`From the Limit ->`):** the thermodynamic, information, and laboratory floors that hold regardless of today's scaffolding ([The long-term machine](ultimate-replicator.html), [Physics overview](physics.html), [Proven in the lab](evidence.html)).

## Five-domain handbook atlas

Every guide in the handbook maps cleanly into one of the five timeless domains around **THE REPLICATOR**.

| Domain | Core principle | Mapped handbook guides |
|---|---|---|
| **1 · Bidirectional Boundary** | Actuation equals sensing by physical reciprocity across acoustic, optical, electromagnetic, and structured surfaces | [Acoustics](acoustics.html), [Optics and metamaterials](optics.html), [Electromagnetic control](electromagnetics.html), [Crystals](crystals.html), [Materials and modes](materials.html), [Light, fields and matter](light-matter.html), [Proven in the lab](evidence.html) |
| **2 · The Matter Loop** | Neutral stock enters, moves without contact, consolidates, and returns cleanly through verified recovery | [Manufacturing](manufacturing.html), [Scan, recover and matter stores](matter-loop.html), [Periodic table and tones](periodic-table.html), [From atoms to hardware](physics-to-hardware.html) |
| **3 · The Mind** | Contractive world models, portable field equations, self-calibration, and silent physics before grounded words | [Digital twin](digital-twin.html), [Cadence, memory and wave compute](cadence-memory.html), [Prime, built on Cadence](prime.html), [Ideas from biology](biology.html), [Physics overview](physics.html), [Observer Patch Holography](oph.html), [Research library](research.html), [Glossary](glossary.html) |
| **4 · Routing & Coherence** | Shared phase timing, wavefront signal paths from copper to cable-free waveguides, and thermal stability | [Compute, sensing and control](compute-control.html), [Subsystems and interfaces](subsystems.html) |
| **5 · Vessel & Recursion** | Coaxial chamber datums, fixed-seat modular evolution, and the self-building constructor loop | [Home](../index.html), [Start here](start.html), [Architecture](architecture.html), [Desktop Replicator](desktop-replicator.html), [The machine in 3D](cad-3d.html), [Upgrade loop](upgrades.html), [The long-term machine](ultimate-replicator.html), [Current state](status.html), [Insight register](insights.html), [For agents](agents.html) |
