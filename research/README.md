# Replicator research register

Papers and patents worth retaining for the modular, progressively self-upgrading machine. This is an engineering intake and decision tool, not a list of adopted technologies.

Edit [register.json](register.json), then run `python3 research/render_register.py` from the repository root to regenerate this view. IDs remain stable when titles or review status change.

## Intake and review rules

- Capture each incoming lead immediately, including screenshots whose exact source is unresolved.
- Deduplicate by DOI, patent publication number or versioned repository ID; preserve discovery provenance.
- Separate source access/review depth from evidence strength. An abstract reporting an experiment is not a full methods audit or our bench result.
- Record the mechanism, possible bottleneck removed, limitations, fabrication/precision dependencies and the cheapest next discriminating check.
- Unknown authors, dates, dimensions and DOI stay unknown. Never fill an unresolved record with a similarly titled paper.
- Promote to a twin study or hardware change only for a named task; record the model/receipt and decision. Retain parked and rejected leads with reasons.
- Keep supplied screenshots and summaries in `intake/`; they are leads, not primary evidence. Do not copy this private intake into the public site automatically.
- Review priority means reading/modeling priority, not procurement approval or P0 critical-path placement.

## Current queue

| ID | Source | Review depth | Next triage | Task |
|---|---|---|---|---|
| [R001](#r001) | Multi-resonant THz modulation with thin-film lithium niobate | primary_indexed_abstract | review_next | THZ-01 |
| [R002](#r002) | High-Q Flat-band Resonances Enabled by Brillouin Zone Folding in Terahertz Metamaterial | screenshot_only | lookup | META-01 |
| [R003](#r003) | Hybrid plasmonic–optomechanical multilayer for frequency-encoded molecular sensing | screenshot_only | lookup | META-01 |
| [R004](#r004) | Sub-Micron Resolution, Large-Scale Magnetic Printing of Orthorhombic Photonic Crystals | primary_indexed_results_excerpt | review_next | META-01 |
| [R005](#r005) | Directional Control of Chiral Polymer Emission Dissymmetry by Plasmonic Metasurfaces | primary_abstract | background | META-01 |
| [R006](#r006) | An all-dielectric metasurface for the conversion of circularly polarized light to quasi-perfect optical vortices and focusing | screenshot_only | lookup | META-01 |
| [R007](#r007) | Spatial mode selection in the terahertz range using chirped and temporally delayed optical pulses | primary_lab_listing_only | review_next | THZ-01 |
| [R008](#r008) | Terahertz generation from chirped and delayed laser pulses in a periodically poled lithium niobate waveguide | primary_abstract_and_author_preprint_excerpt | background | THZ-01 |
| [R009](#r009) | Atomic lithography of two dimensional nanostructures | primary_claims_and_description | review_next | ATOM-01 |
| [R010](#r010) | Pattern formation method and apparatus using atomic beam holography technology | primary_description | background | ATOM-01 |
| [R011](#r011) | Particle beam device | primary_abstract_and_description | background | ATOM-01 |
| [R012](#r012) | Laser Focused Atomic Deposition | primary_publication_abstract | review_next | ATOM-01 |
| [R013](#r013) | Direct printing of metasurfaces using formulated optical materials | primary_abstract_and_key_points | review_next | META-01 |
| [R014](#r014) | Holograms for acoustics | primary_indexed_abstract | background | SYS-01 |
| [R015](#r015) | Two-Dimensional Manipulation in Mid-Air Using a Single Transducer Acoustic Levitator | primary_abstract_methods_and_results | review_next | AC-03 |
| [R016](#r016) | Systematic Design and Experimental Demonstration of Transmission-Type Multiplexed Acoustic Metaholograms | primary_abstract | review_next | AC-03 |
| [R017](#r017) | Power Ultrasonic Transducers — Langevin transducer brochure | primary_manufacturer_brochure | review_next | AC-03 |
| [R018](#r018) | Langevin Transducers Incorporating TPMS Lattice Front Masses | primary_conference_abstract | review_next | AC-03a |
| [R019](#r019) | Parametric Study of Bolt Clamping Effect on Resonance Characteristics of Langevin Transducers with Lumped Circuit Models | primary_abstract_methods_and_results | review_next | AC-03a |
| [R020](#r020) | Power ultrasonic transducers with extensive radiators for industrial processing | primary_abstract_only | review_next | AC-03a |
| [R021](#r021) | Holographic acoustic elements for manipulation of levitated objects | primary_full_text | background | AC-03a |
| [R022](#r022) | TinyLev: A multi-emitter single-axis acoustic levitator | primary_full_text_third_party_mirror | background | AC-03a |
| [R023](#r023) | Review of Progress in Acoustic Levitation | primary_metadata_only | background | AC-03a |
| [R024](#r024) | Acoustofluidics 7: The acoustic radiation force on small particles | primary_metadata_only | background | AC-03a |
| [R025](#r025) | Finite element analysis and optimization of a single-axis acoustic levitator | primary_abstract_only | review_next | AC-03a |
| [R026](#r026) | Ultrasonic transducer catalogue: bolt-clamped Langevin transducers HEC-45402 / HEC-45282 | primary_manufacturer_catalogue | review_next | AC-03a |
| [R027](#r027) | Bolt-clamped Langevin transducer 40 kHz SMBLTD45F40H (product page) | primary_product_page_via_summariser | review_next | AC-03a |
| [R028](#r028) | Fatigue Performance of Laser Additive Manufactured Ti–6Al–4V in Very High Cycle Fatigue Regime up to 10^9 Cycles | primary_full_text_via_summariser | background | AC-03a |
| [R029](#r029) | BAM reference dataset: temperature-dependent elastic modulus of Ti-6Al-4V variants (Rehmer et al., Sci. Data 10, 474; exact title not recorded) | primary_dataset_spreadsheet | background | AC-03a |
| [R030](#r030) | Direct metal laser sintering design guide | primary_manufacturer_guide | background | AC-03a |
| [R031](#r031) | Magnetohydrodynamic propulsion apparatus | primary_full_text_via_summariser | background | EM-CTL |
| [R032](#r032) | Electrode structure for magnetohydrodynamic device | primary_full_text_via_summariser | background | EM-CTL |
| [R033](#r033) | Electrode design for lift augmentation and power generation of atmospheric entry vehicles | primary_full_text_via_summariser | lookup | EM-CTL |
| [R034](#r034) | Craft using an inertial mass reduction device | primary_full_text_via_summariser | background | EM-CTL |
| [R035](#r035) | Plasma compression fusion device | primary_full_text_via_summariser | background | EM-CTL |
| [R036](#r036) | Electromagnetic field generator and method; High frequency gravitational wave generator; Piezoelectricity-induced room temperature superconductor (group record) | primary_full_text_via_summariser | background | EM-CTL |
| [R037](#r037) | The Navy Finally Speaks Up About Its Bizarre 'UFO Patent' Experiments (with three related reports) | primary_full_text_via_summariser | background | EM-CTL |
| [R038](#r038) | 一种重力发生方法及装置 (Gravity generation method and device) | primary_full_text_via_summariser | lookup | EM-CTL |
| [R039](#r039) | Turbulent Gravitational Field Theory (湍动引力场理论, TGFT), Zhao Shanhu (赵山虎) — Zenodo preprints | primary_text_read | parked | EM-CTL |
| [R040](#r040) | Gravitational field generation and control technology | primary_full_text_via_summariser | background | EM-CTL |
| [R041](#r041) | First-person article on the 2016 gravity-generation application (aggregator copy) | primary_full_text_via_summariser | background | EM-CTL |
| [R042](#r042) | Levitation melting, cold-crucible and induction-pump primary literature — gap record | screenshot_only | review_next | EM-CTL |
| [R043](#r043) | 赵山虎反重力理论：阿列克谢反重力装置反重力物理机制 (Bilibili video BV1zV96B5EWn) | metadata_and_frames_read | parked | EM-CTL |
| [R044](#r044) | Liquid-metal jetting by pulsed magnetic field (Vader Systems 'MagnetoJet'; later Xerox ElemX) — candidate for 'the MHD patents', identity unconfirmed | not_read | parked | EM-CTL |
| [R045](#r045) | Electromagnetic acoustic transducers (EMAT) for non-contact excitation and resonance measurement of metal plates — literature check pending | not_read | lookup | EM-CTL |
| [R046](#r046) | Observation of toroidal pulses of light | primary_abstract_and_methods | review_next | OPTICS |
| [R047](#r047) | Single-antenna super-resolution positioning with nonseparable toroidal pulses | primary_abstract_and_methods | lookup | EM-CTL |
| [R048](#r048) | Spatial light modulator via optically addressed metasurface | primary_abstract_and_methods | review_next | OPTICS |
| [R049](#r049) | State Tomography of Toroidal Light Pulses | primary_preprint_methods | review_next | OPTICS |
| [R050](#r050) | Material Science Laboratory Electromagnetic Levitator (MSL-EML) | primary_facility_description | lookup | EM-CTL |
| [R051](#r051) | Magnetic vortex wormhole generator | primary_claims_and_description | review_next | EM-EXPLORATORY |
| [R052](#r052) | Water energy generator | primary_claims_and_description | review_next | EM-EXPLORATORY |
| [R053](#r053) | Full body teleportation system | primary_claims_and_description | lookup | EM-EXPLORATORY |
| [R054](#r054) | Graviflyer Replication Experiments | organizer_hosted_experiment_summary | lookup | EM-EXPLORATORY |
| [R055](#r055) | Deep Learning-Based Framework for Fast and Accurate Acoustic Hologram Generation | primary_indexed_abstract_and_repo_summary | review_next | AC-03a |
| [R056](#r056) | Deep learning-based super-resolution acoustic holography for phased transducer array | primary_indexed_abstract | review_next | AC-03a |
| [R057](#r057) | Compressive 3D ultrasound imaging using a single sensor | primary_indexed_abstract | review_next | AC-03a |
| [R058](#r058) | Compact holographic sound fields enable rapid one-step assembly of matter in 3D | primary_indexed_abstract | review_next | AC-03a |
| [R059](#r059) | SLA-printed pinecone-shaped chaotic scatterer with central bore on a single transducer and neural-network field processing (attributed to Max Planck Institute) | operator_recollection_unresolved | lookup | AC-03a |
| [R060](#r060) | A Self-Sensing Piezoelectric Actuator for Collocated Control | primary_indexed_abstract | review_next | AC-03a |
| [R061](#r061) | Levitation of Iridium and Liquid Mercury by Ultrasound | primary_indexed_abstract | review_next | AC-03a |
| [R062](#r062) | Vortex-based mathematics 1-2-4-8-7-5 and 3-6-9 helical number grid on a torus (Marko Rodin diagram) | screenshot_only | review_next | AC-03a |
| [R063](#r063) | Six-level nested bidirectional closure from wave substrate to trajectory attractor (@mathemetica diagram) | screenshot_only | review_next | AC-03a |
| [R064](#r064) | 3D standing-wave cavity interference memory projected from 2D sensory inputs (@CankayKoryak post) | screenshot_only | review_next | SYS-01 |
| [R065](#r065) | Imaging of acoustic fields using optical feedback interferometry | primary_indexed_abstract | review_next | AC-03a |
| [R066](#r066) | Equilibrium Propagation: Bridging the Gap between Energy-Based Models and Backpropagation | primary_indexed_abstract | review_next | META-01 |
| [R067](#r067) | Laser diode self-mixing technique for sensing applications | primary_indexed_abstract | review_next | AC-03a |
| [R068](#r068) | Coherent Perfect Absorbers: Time-Reversed Lasers | primary_metadata_and_author_preprint_abstract | review_next | INS-11 |
| [R069](#r069) | Time-Reversed Lasing and Interferometric Control of Absorption | primary_metadata_only | review_next | INS-11 |
| [R070](#r070) | Time reversal of ultrasonic fields. I. Basic principles | primary_metadata_only | review_next | INS-12 |
| [R071](#r071) | Nonradiating anapole modes in dielectric nanoparticles | primary_indexed_abstract | review_next | INS-13 |
| [R072](#r072) | Electroplasticity in metals and ceramics | primary_metadata_only | review_next | INS-13 |
| [R073](#r073) | On the forces acting on a small particle in an acoustical field in an ideal fluid | primary_metadata_only | review_next | INS-21 |
| [R074](#r074) | Hydrodynamic and Hydromagnetic Stability | not_read_secondary_citation_only | review_next | INS-15 |
| [R075](#r075) | Technical details of BOROFLOAT (SCHOTT product page) | primary_product_page_via_summariser | review_next | INS-05 |
| [R076](#r076) | RP2350 Datasheet: A microcontroller by Raspberry Pi | primary_manufacturer_datasheet | review_next | INS-03 |
| [R077](#r077) | OPAx320x Precision, 20-MHz, 0.9-pA, Low-Noise, RRIO, CMOS Operational Amplifier With Shutdown | primary_manufacturer_datasheet | review_next | INS-01/INS-02/INS-17 |
| [R078](#r078) | TLV350x 4.5-ns, Rail-to-Rail, High-Speed Comparator in Microsize Packages | primary_manufacturer_datasheet | review_next | INS-01/INS-02/INS-17 |
| [R079](#r079) | TC4426A/TC4427A/TC4428A 1.5A Dual High-Speed Power MOSFET Drivers | primary_full_text_third_party_mirror | review_next | INS-01/INS-02/INS-17 |
| [R080](#r080) | Systems and methods for generating coherent matterwave beams | primary_abstract | review_next | ULT-AB-01 |
| [R081](#r081) | Aharonov-Bohm sensor | primary_abstract | background | ULT-AB-01 |
| [R082](#r082) | Realization of fractional Fermi seas | primary_abstract | background | ULT-AB-01 |
| [R083](#r083) | Sub-second volumetric 3D printing by synthesis of holographic light fields | primary_abstract_and_article_front_matter | review_next | ULT-MFG-DISH |
| [R084](#r084) | All-optical programmable liquid crystal photonic circuits | primary_publication_abstract | review_next | ULT-APERTURE-LC |
| [R085](#r085) | Asymmetric multi-channel holography by cascaded plasmonic Janus metasurfaces | primary_publication_abstract | review_next | ULT-HOLO-JANUS |
| [R086](#r086) | Acousto-optic modulation using high-order optical modes in hybrid thin-film lithium niobate straight waveguides | primary_publication_abstract | review_next | THZ-AOM-01 |
| [R087](#r087) | Gigahertz quantum spin Hall effect in nanoelectromechanical phononic crystals | primary_metadata_and_journal_landing_summary | review_next | ULT-PHONON-QSHE |
| [R088](#r088) | Bidirectional terahertz frequency conversion via structural resonances at a plasma time boundary | primary_publication_abstract | background | ULT-TVM-THz |
| [R089](#r089) | Acoustoplasmonic Metasurfaces: Bridging Light and Sound for Acoustic Wavefront Shaping | primary_publication_abstract | background |  |
| [R090](#r090) | Self-Enhancing Sono-Inks Enable Deep-Penetrating Acoustic Volumetric Printing | primary_indexed_abstract | review_next | M-A2 |
| [R091](#r091) | Direct sound printing | primary_indexed_abstract | background | M-A2 |
| [R092](#r092) | One-Channel Time Reversal of Elastic Waves in a Chaotic 2D-Silicon Cavity | primary_indexed_abstract | background | INS-12 |
| [R093](#r093) | Sound field reconstruction using acousto-optic tomography | primary_indexed_abstract | background | INS-02 |
| [R094](#r094) | Random anti-lasing through coherent perfect absorption in a disordered medium | primary_indexed_abstract | background | INS-11 |
| [R095](#r095) | Massively degenerate coherent perfect absorber for arbitrary wavefronts | primary_indexed_abstract | background | INS-11 |
| [R096](#r096) | Deep physical neural networks trained with backpropagation | primary_indexed_abstract | background | U3-WAVE-BRAIN |
| [R097](#r097) | Experimentally realized in situ backpropagation for deep learning in photonic neural networks | primary_indexed_abstract | background | U3-WAVE-BRAIN |
| [R098](#r098) | Machine learning without a processor: Emergent learning in a nonlinear analog network | primary_indexed_abstract | background | INS-04 |
| [R099](#r099) | A New Family of Ultralow Loss Reversible Phase-Change Materials for Photonic Integrated Circuits: Sb2S3 and Sb2Se3 | primary_indexed_abstract | background | U3-WAVE-BRAIN |
| [R100](#r100) | Volume holographic storage and retrieval of digital data | primary_indexed_abstract | background | ULT-KEEPER |
| [R101](#r101) | A tweezer array with 6,100 highly coherent atomic qubits | primary_indexed_abstract | background | ULT-ATOM-01 |
| [R102](#r102) | Continuous operation of a coherent 3,000-qubit system | primary_indexed_abstract | background | ULT-ATOM-01 |
| [R103](#r103) | Cold welding of ultrathin gold nanowires | primary_indexed_abstract | background | U7-BRICK-WELD |
| [R104](#r104) | Decomposition of the time reversal operator: Detection and selective focusing on two scatterers | primary_indexed_abstract | background | INS-23 |
| [R105](#r105) | On the Absolute Pressure Calibration of Condenser Microphones by the Reciprocity Method | primary_indexed_abstract | background | INS-35 |
| [R106](#r106) | Broadband coherent perfect absorption by cavity-less waveguide mode engineering | primary_metadata_and_crossref | background | INS-11 |
| [R107](#r107) | Acoustophoretic contactless transport and handling of matter in air | primary_indexed_abstract | background | INS-24 |
| [R108](#r108) | Holographic Imaging without the Wavelength Resolution Limit | primary_metadata_and_crossref | background | INS-06 |
| [R109](#r109) | Language Models Can Rewrite Their Own Weights | primary_arxiv_abstract_and_metadata | adopt_architecture_pattern | INS-38 |
| [R110](#r110) | Midair Single-Sided Acoustic Levitation in High-Pressure Regions of Zero-Order Bessel Beams | primary_indexed_abstract | review_next | SYS-01 |
| [R111](#r111) | Electrostatics overcome acoustic collapse to assemble, adapt, and activate levitated matter | primary_indexed_abstract | review_next | AC-03 |
| [R112](#r112) | Imaging-guided deep tissue in vivo sound printing | primary_indexed_abstract | review_next | M-A2 |
| [R113](#r113) | Sonicated inks and focused-ultrasound writing enable deep-penetration acoustic volumetric printing | primary_indexed_abstract | background | M-A2 |
| [R114](#r114) | The road ahead in materials and technologies for volumetric 3D printing | primary_review_article | background | M-A2 |
| [R115](#r115) | Large-scale airborne holographic acoustic tweezers for synthesizing acoustic fields and particle manipulation | primary_indexed_abstract | review_next | AC-03 |
| [R116](#r116) | Temporal acoustic point holography | primary_indexed_abstract | background | SYS-01 |
| [R117](#r117) | Omnidirectional and Multi-Material In Situ 3D Printing Using Acoustic Levitation | primary_indexed_abstract | review_next | M-A2 |
| [R118](#r118) | Wave-momentum shaping for moving objects in heterogeneous and dynamic media | primary_indexed_abstract | review_next | SYS-01 |
| [R119](#r119) | Scattering matrices of two-dimensional complex acoustic media | primary_indexed_abstract | review_next | SYS-01 |
| [R120](#r120) | Self-Mixing Interferometer for Acoustic Measurements through Vibrometric Calibration | primary_indexed_abstract | review_next | LM-1 |
| [R121](#r121) | Observation of coherent perfect acoustic absorption at an exceptional point | primary_indexed_abstract | review_next | DISSOLVE |
| [R122](#r122) | Optical coherent perfect absorption and amplification in a time-varying medium | primary_indexed_abstract | background | DISSOLVE |
| [R123](#r123) | Coherent Perfect Absorption of Arbitrary Wavefronts at an Exceptional Point | primary_indexed_abstract | background | DISSOLVE |
| [R125](#r125) | Nondiffracting supertoroidal pulses and optical Karman vortex streets | primary_indexed_abstract | background | INS-33 |
| [R126](#r126) | Toroidal helical pulses | primary_indexed_abstract | background | INS-33 |
| [R127](#r127) | Non-radiating anapole state in dielectric nanostructures and metamaterials | primary_review_article | background | INS-33 |
| [R128](#r128) | Training of physical neural networks | primary_review_article | review_next | U3 |
| [R129](#r129) | Integrated photonic neural network with on-chip backpropagation training | primary_indexed_abstract | review_next | U3 |
| [R130](#r130) | Single-chip photonic deep neural network with forward-only training | primary_indexed_abstract | background | U3 |
| [R131](#r131) | Training all-mechanical neural networks for task learning through in situ backpropagation | primary_indexed_abstract | review_next | U3 |
| [R132](#r132) | 120 GOPS photonic tensor core in thin-film lithium niobate for inference and in situ training | primary_indexed_abstract | background | U3 |
| [R133](#r133) | Photonic neuromorphic learning via generalized in situ physical gradient descent | primary_indexed_abstract | background | U3 |
| [R134](#r134) | Deterministic quasi-continuous tuning of phase-change material integrated on a high-volume 300-mm silicon photonics platform | primary_indexed_abstract | review_next | U3 |
| [R135](#r135) | Spatially-Controlled Planar Guided Crystallization of Low-Loss Phase Change Materials for Programmable Photonics | primary_indexed_abstract | background | U3 |
| [R136](#r136) | Electrically Reconfigurable Plasmonic Metasurfaces Based on Phase-Change Materials Sb2S3 | primary_indexed_abstract | background | U3 |
| [R137](#r137) | Physical Foundation Models: Fixed hardware implementations of large-scale neural networks | primary_arxiv_abstract_and_metadata | background | U3 |
| [R138](#r138) | A 3D nanoscale optical disk memory with petabit capacity | primary_indexed_abstract | review_next | INS-36 |
| [R139](#r139) | 3D ultra-broadband optically dispersive microregions in lithium niobate | primary_indexed_abstract | review_next | INS-36 |
| [R140](#r140) | Holographic Storage for the Cloud: advances and challenges | primary_review_article | background | INS-36 |
| [R141](#r141) | Trapping of single atoms in metasurface optical tweezer arrays | primary_indexed_abstract | review_next | R4 |
| [R142](#r142) | AI-Enabled Parallel Assembly of Thousands of Defect-Free Neutral Atom Arrays | primary_indexed_abstract | background | R4 |
| [R143](#r143) | On the mechanistic origin of nanoscale cold welding | primary_indexed_abstract | review_next | U7 |
| [R144](#r144) | Nanoscale cold welding of glass | primary_indexed_abstract | review_next | U7 |
| [R145](#r145) | Facet-Dependent Cold Welding of Au Nanorods Revealed by Liquid Cell Transmission Electron Microscopy | primary_indexed_abstract | background | U7 |
| [R146](#r146) | Structural reconfiguration of interacting multi-particle systems through parametric pumping | primary_indexed_abstract | review_next | AC-03 |
| [R147](#r147) | Reconfigurable dynamic acoustic holography with acoustically transparent and programmable metamaterial | primary_indexed_abstract | review_next | SYS-01 |
| [R148](#r148) | Acoustic holographic assembly of cell-dense tissue constructs | primary_indexed_abstract | background | M-A2 |
| [R149](#r149) | Acoustics in additive manufacturing: A path toward contactless, scalable, and high-precision manufacturing | primary_review_article | background | SYS-01 |
| [R150](#r150) | Shaping Matter with Acoustic Waves: From Particles to Functional Structures | primary_indexed_abstract | review_next | M-A2 |
| [R151](#r151) | Single-exposure holographic 3D printing via inverse-designed phase masks | primary_indexed_abstract | review_next | M-A2 |
| [R152](#r152) | Single-View Holographic Volumetric 3D Printing with Coupled Differentiable Wave-Optical and Photochemical Optimization | primary_arxiv_abstract_and_metadata | background | M-A2 |
| [R153](#r153) | Comparing acoustic and optical forces for biomedical research | primary_review_article | review_next | SYS-01 |
| [R154](#r154) | Quantification of Acoustic Radiation Forces on Solid Objects in Fluid | primary_indexed_abstract | background | SYS-01 |
| [R155](#r155) | Precise position feedback control of acoustically levitating objects by event-based vision | primary_indexed_abstract | review_next | LM-1 |
| [R156](#r156) | Contactless continuous guidance of matter in its main states using curved elongated Bessel-like acoustic fields | primary_indexed_abstract | review_next | SYS-01 |
| [R157](#r157) | Electric plasma guided with ultrasonic fields | primary_indexed_abstract | background | DISSOLVE |
| [R158](#r158) | Inhibited Spontaneous Emission in Solid-State Physics and Electronics | primary_metadata_only | background | CRYSTAL-1 |
| [R159](#r159) | Strong localization of photons in certain disordered dielectric superlattices | primary_metadata_only | background | CRYSTAL-1 |
| [R160](#r160) | Acoustic band structure of periodic elastic composites | primary_metadata_only | background | CRYSTAL-1 |
| [R161](#r161) | Sound attenuation by sculpture | primary_metadata_only | background | CRYSTAL-1 |
| [R162](#r162) | Locally Resonant Sonic Materials | primary_indexed_abstract | background | CRYSTAL-1 |
| [R163](#r163) | Controlling sound with acoustic metamaterials | primary_metadata_only | background | CRYSTAL-1 |
| [R164](#r164) | Systematic design of phononic band–gap materials and structures by topology optimization | primary_metadata_only | background | CRYSTAL-1 |
| [R165](#r165) | Gradient-index phononic crystals | primary_metadata_only | background | CRYSTAL-1 |
| [R166](#r166) | 3D underwater acoustic Luneburg lens based on gradient face-centered-cubic phononic crystals | primary_indexed_abstract | review_next | CRYSTAL-1 |
| [R167](#r167) | Underwater double vortex generation using 3D printed acoustic lens and field multiplexing | primary_indexed_abstract | background | CRYSTAL-1 |
| [R168](#r168) | Design of multi-frequency acoustic kinoforms | primary_indexed_abstract | review_next | CRYSTAL-1 |
| [R169](#r169) | Metamaterial bricks and quantization of meta-surfaces | primary_indexed_abstract | background | CRYSTAL-1 |
| [R170](#r170) | Multi-frequency acoustic hologram generation with a physics-enhanced deep neural network | primary_metadata_only | lookup | CRYSTAL-1 |
| [R171](#r171) | Acoustic topological insulator and robust one-way sound transport | primary_metadata_only | background | CRYSTAL-1 |
| [R172](#r172) | Observation of topological valley transport of sound in sonic crystals | primary_metadata_only | background | CRYSTAL-1 |
| [R173](#r173) | On-chip topological phononic crystal acoustic waveguide based on lithium niobate thin films | primary_indexed_abstract | background | CRYSTAL-1 |
| [R174](#r174) | A novel 3D-printed magnesium alloy phononic crystal with broadband bandgap | primary_indexed_abstract | review_next | CRYSTAL-1 |
| [R175](#r175) | 3D-printed phononic crystal filters for second harmonics separation in nonlinear ultrasonic non-destructive testing | primary_metadata_only | lookup | CRYSTAL-1 |
| [R176](#r176) | Response of Ribbed Panels to Reverberant Acoustic Fields | primary_indexed_abstract | review_next | CRYSTAL-1 |
| [R177](#r177) | On the control of the first Bragg band gap in periodic continuously corrugated beam for flexural vibration | primary_metadata_only | lookup | CRYSTAL-1 |
| [R178](#r178) | Ultracoherent nanomechanical resonators via soft clamping and dissipation dilution | primary_metadata_only | background | CRYSTAL-1 |
| [R179](#r179) | Highly parallel acoustic assembly of microparticles into well-ordered colloidal crystallites | primary_indexed_abstract | review_next | CRYSTAL-1 |
| [R180](#r180) | Regulating two-dimensional colloidal crystal assembly through contactless acoustic annealing | primary_indexed_abstract | review_next | CRYSTAL-1 |
| [R181](#r181) | Large-scale ordering of nanoparticles using viscoelastic shear processing | primary_indexed_abstract | background | CRYSTAL-1 |
| [R182](#r182) | Photonic crystals with rainbow colors by centrifugation-assisted assembly of colloidal lignin nanoparticles | primary_indexed_abstract | background | CRYSTAL-1 |
| [R183](#r183) | Large-scale synthesis of a silicon photonic crystal with a complete three-dimensional bandgap near 1.5 micrometres | primary_metadata_only | background | CRYSTAL-1 |
| [R184](#r184) | Fabrication of photonic crystals for the visible spectrum by holographic lithography | primary_metadata_only | background | CRYSTAL-1 |
| [R185](#r185) | Design and fabrication of photonic crystal structures by single pulse laser interference lithography | primary_metadata_only | lookup | CRYSTAL-1 |
| [R186](#r186) | Imprint Lithography with 25-Nanometer Resolution | primary_indexed_abstract | background | CRYSTAL-1 |
| [R187](#r187) | Large-area silicon photonic crystal supporting bound states in the continuum and optical sensing formed by nanoimprint lithography | primary_indexed_abstract | review_next | CRYSTAL-1 |
| [R188](#r188) | Optomechanical crystals | primary_metadata_only | background | CRYSTAL-1 |
| [R189](#r189) | Simultaneous localization of photons and phonons in two-dimensional periodic structures | primary_indexed_abstract | background | CRYSTAL-1 |
| [R190](#r190) | Two-Dimensional Phononic-Photonic Band Gap Optomechanical Crystal Cavity | primary_metadata_only | background | CRYSTAL-1 |
| [R191](#r191) | Two-dimensional optomechanical crystal cavity with high quantum cooperativity | primary_indexed_abstract | background | CRYSTAL-1 |
| [R192](#r192) | Lithium niobate piezo-optomechanical crystals | primary_metadata_only | background | CRYSTAL-1 |
| [R193](#r193) | Design of a release-free piezo-optomechanical quantum transducer | primary_indexed_abstract | background | CRYSTAL-1 |
| [R194](#r194) | Coexisting dual phononic and photonic band gaps in inverse opal phoxonic crystals | primary_metadata_only | lookup | CRYSTAL-1 |
| [R195](#r195) | Angle-multiplexed storage of 5000 holograms in lithium niobate | primary_metadata_only | anchor | CRYSTAL-1b |
| [R196](#r196) | System metric for holographic memory systems | primary_metadata_only | anchor | CRYSTAL-1b |
| [R197](#r197) | Coupled Wave Theory for Thick Hologram Gratings | primary_metadata_only | anchor | CRYSTAL-1b |
| [R198](#r198) | Non-volatile holographic storage in doubly doped lithium niobate crystals | primary_metadata_only | anchor | CRYSTAL-1b |

## Source notes

### R001

**Multi-resonant THz modulation with thin-film lithium niobate**

Source: [10.1063/5.0351575](https://doi.org/10.1063/5.0351575)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: TFLN with three QBIC resonances converts small optical-pump perturbations into THz transmission changes.

Boundary: Reported maximum modulation is about 0.8% under 532 nm CW pumping; future electrical tuning is not the demonstrated result.

Next check: Read methods and quantify required pump, response speed, losses and drift before modeling a module.

### R002

**High-Q Flat-band Resonances Enabled by Brillouin Zone Folding in Terahertz Metamaterial**

Source: exact primary record unresolved; retained screenshot is the intake source.

Evidence: unverified source lead. Review: screenshot_only.

Possible insight: Possible angle-robust resonant coupling; hypothesis based on the title.

Boundary: Exact IEEE record, authors, DOI and experimental versus numerical status unresolved. Do not substitute a similarly titled paper.

Next check: Resolve exact title/IEEE record from retained screenshot, then extract loaded Q, angular range and fabrication evidence.

### R003

**Hybrid plasmonic–optomechanical multilayer for frequency-encoded molecular sensing**

Source: exact primary record unresolved; retained screenshot is the intake source.

Evidence: unverified source lead. Review: screenshot_only.

Possible insight: Possible optical/mechanical transduction for inspection; inferred from title and illustrated stack.

Boundary: Exact RSC article and evidence status unresolved; related optomechanics papers found are not confirmed matches.

Next check: Identify exact RSC DOI/PDF; distinguish simulated spectra from measured sensitivity and establish the actual sensing observable.

### R004

**Sub-Micron Resolution, Large-Scale Magnetic Printing of Orthorhombic Photonic Crystals**

Source: [10.1002/smll.76626](https://doi.org/10.1002/smll.76626)

Evidence: published experimental report. Review: primary_indexed_results_excerpt.

Possible insight: Magnetic alignment at a drying front assembles photonic structures from nanorods; candidate bottom-up upgrade process.

Boundary: The 750 nm minimum reported domain width uses lithographically patterned channels and a 0.3 T field; it is not arbitrary 750 nm placement.

Next check: Extract process from methods/SI; compare externally seeded templates with machine-made fixtures and automated drying/field control.

### R005

**Directional Control of Chiral Polymer Emission Dissymmetry by Plasmonic Metasurfaces**

Source: [arXiv:2611.06400v1](https://arxiv.org/abs/2611.06400v1)

Evidence: preprint reports experiment. Review: primary_abstract.

Possible insight: Combines chiral polymer films and planar plasmonic structures to control emission direction and handedness.

Boundary: Emission polarimetry, not matter manipulation or general holographic actuation; peer-reviewed status not checked.

Next check: Assess whether directional polarization control removes a real optical component; compare with simpler polarization optics.

### R006

**An all-dielectric metasurface for the conversion of circularly polarized light to quasi-perfect optical vortices and focusing**

Source: exact primary record unresolved; retained screenshot is the intake source.

Evidence: unverified source lead. Review: screenshot_only.

Possible insight: Potential integration of beam shaping and focusing into one passive plate; title-based hypothesis.

Boundary: Exact IOP record/DOI and evidence status unresolved; no fabrication or force claim established.

Next check: Resolve exact IOP paper; extract conversion efficiency, usable aperture and fabrication requirements.

### R007

**Spatial mode selection in the terahertz range using chirped and temporally delayed optical pulses**

Source: [HAL:hal-05854746v1](https://hal.science/hal-05854746v1)

Evidence: bibliographic record confirmed; results unread. Review: primary_lab_listing_only.

Possible insight: Test whether temporal/spectral drive plus fixed geometry reduces actuation hardware.

Boundary: Conference full text not obtained; no demonstrated mode count, purity or tuning range verified.

Next check: Obtain exact conference text before reproducing a mode-selection result. Related source generation is R008.

### R008

**Terahertz generation from chirped and delayed laser pulses in a periodically poled lithium niobate waveguide**

Source: [10.1007/s00340-025-08616-7](https://doi.org/10.1007/s00340-025-08616-7)

Evidence: published experimental report. Review: primary_abstract_and_author_preprint_excerpt.

Possible insight: Optically pumped waveguide source demonstrates generation around 488 GHz; precedent for a compact conversion module.

Boundary: Source generation is distinct from R007 spatial-mode selection and arbitrary field control.

Next check: Reproduce frequency/phase-matching calculation; quantify full-system efficiency and effort only for a named sensing need.

### R009

**Atomic lithography of two dimensional nanostructures**

Source: [US6787759B1](https://patents.google.com/patent/US6787759B1/en)

Evidence: patent proposal with numerical examples. Review: primary_claims_and_description.

Possible insight: SLM interference fields steer an incoming atomic beam onto substrate locations electronically.

Boundary: Example region about 3 × 3 µm; serial writing and multi-spot crosstalk discussed. Patent is not evidence of a built general printer.

Next check: Reproduce a source example and compare captured mass rate, area and feature quality against conventional deposition.

### R010

**Pattern formation method and apparatus using atomic beam holography technology**

Source: [US6329105B1](https://patents.google.com/patent/US6329105B1/en)

Evidence: patent proposal. Review: primary_description.

Possible insight: Holographic diffraction/reflection of a coherent atomic matter wave.

Boundary: Not optical-force steering of a thermal atom beam; patent example uses about 50 µK atoms.

Next check: Assess source/coherence burden before considering integration; keep separate from dipole-force trajectory model.

### R011

**Particle beam device**

Source: [US6912238B2](https://patents.google.com/patent/US6912238B2/en)

Evidence: patent proposal. Review: primary_abstract_and_description.

Possible insight: Periodic static fields acting on a moving beam offer a beam-state-conditioning analogy.

Boundary: Purpose is generating radiation from high-energy particles, not deposition; no manufacturing capability established.

Next check: Retain as background; require a specific lower-energy manufacturing benefit before further work.

### R012

**Laser Focused Atomic Deposition**

Source: [NIST:620438](https://www.nist.gov/publications/laser-focused-atomic-deposition)

Evidence: documented experiment. Review: primary_publication_abstract.

Possible insight: Laser standing waves focus chromium during deposition on silicon.

Boundary: Reported lines 65 nm wide, 34 nm high over 0.4 mm × 1 mm in about ten minutes; not arbitrary 3D fabrication.

Next check: Use as a benchmark for optical-force/deposition calculations, with process parameters from full paper.

### R013

**Direct printing of metasurfaces using formulated optical materials**

Source: [10.1038/s41596-026-01407-0](https://doi.org/10.1038/s41596-026-01407-0)

Evidence: published fabrication protocol. Review: primary_abstract_and_key_points.

Possible insight: TiO2 nanoparticle-resin replication is a candidate bridge from a purchased seed master to working optical plates.

Boundary: Replication still needs master/molds, material preparation and qualification; not an active transducer demonstration.

Next check: Extract complete recipe/access requirements and compare outsourced master plus replication against direct fabrication.

### R014

**Holograms for acoustics**

Source: [10.1038/nature19755](https://doi.org/10.1038/nature19755)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Printed polymer phase plates shape an incident acoustic field; candidate passive replacement for some control hardware.

Boundary: A fixed transform does not supply arbitrary dynamic control; medium and task must match the precedent.

Next check: Compare passive insert with direct drive on the same task, power and field-quality criteria.

### R015

**Two-Dimensional Manipulation in Mid-Air Using a Single Transducer Acoustic Levitator**

Source: [10.3390/mi10040257](https://doi.org/10.3390/mi10040257)

Evidence: published experimental report. Review: primary_abstract_methods_and_results.

Possible insight: Vibrating plate plus reflector uses frequency switching to move a levitated cluster along predefined 2D trajectories.

Boundary: Demonstrates restricted trajectories, not arbitrary 3D multi-trap fields or our six-actuator geometry.

Next check: Extract coupled response and switching dynamics; benchmark the minimal-drive model on a comparable task.

### R016

**Systematic Design and Experimental Demonstration of Transmission-Type Multiplexed Acoustic Metaholograms**

Source: [10.1002/adfm.202101947](https://doi.org/10.1002/adfm.202101947)

Evidence: published experimental report. Review: primary_abstract.

Possible insight: Passive unit cells encode different acoustic patterns at different frequencies.

Boundary: Frequency-selected predefined patterns do not establish arbitrary per-pixel programmability or stable particle handling.

Next check: Compare frequency-dependent passive aperture patterns with the pressure and force patterns required by AC-03.

### R017

**Power Ultrasonic Transducers — Langevin transducer brochure**

Source: [PI-Ceramic:BRO81E](https://www.piceramic.de/fileadmin/user_upload/pi_ceramic/files/brochure_BRO/PI-Ceramic-BRO81E-Langevin-Transducer-Power-Ultrasonic-Piezoelectrics.pdf)

Evidence: manufacturer specifications; not project measurement. Review: primary_manufacturer_brochure.

Possible insight: Power piezo source option with application-specific design and drive electronics.

Boundary: Mechanical quality factor is not the mounted plate bandwidth; electrical update rate does not establish acoustic modulation bandwidth.

Next check: Select a concrete source model and calculate loaded frequency response, force, thermal load and ring-down before choosing Langevin.

### R018

**Langevin Transducers Incorporating TPMS Lattice Front Masses**

Source: [UFFC2024:7161](https://epapers2.org/uffc2024/ESR/paper_details.php?paper_id=7161)

Evidence: conference abstract reports fabricated and characterized devices. Review: primary_conference_abstract.

Possible insight: Powder-bed-fused lattice front masses co-designed with Langevin stacks; modal FEA checked using impedance and vibrometry.

Boundary: Around-20-kHz power-transducer work; not arbitrary multiport airborne trapping. Conference abstract is not a full methods audit.

Next check: Obtain full methods, material/process details and measured response before using as a quantitative benchmark.

### R019

**Parametric Study of Bolt Clamping Effect on Resonance Characteristics of Langevin Transducers with Lumped Circuit Models**

Source: [10.3390/s20071952](https://doi.org/10.3390/s20071952)

Evidence: published model with experimental comparison. Review: primary_abstract_methods_and_results.

Possible insight: Preload and masses influence impedance and resonance; use a coupled transducer model for a replacement printed body.

Boundary: Source-specific geometry and torque; do not transfer its preload values directly to another stack.

Next check: Use modeling approach to bound preload/contact sensitivity of the chosen cartridge or custom front-mass assembly.

### R020

**Power ultrasonic transducers with extensive radiators for industrial processing**

Source: [10.1016/j.ultsonch.2009.11.006](https://doi.org/10.1016/j.ultsonch.2009.11.006)

Evidence: published review of built transducers; numbers not read. Review: primary_abstract_only.

Possible insight: Langevin-driven stepped and grooved flexural plates radiate coherently into air: the documented route past a cartridge's own face area.

Boundary: Abstract claims high power capacity, efficiency and pattern control without numbers. Efficiency near 80 % and 67 % appear only in search snippets of other papers by the group, not opened. Industrial plates are far larger than a Ø60 petal.

Next check: Obtain full text; extract plate size, frequency, efficiency and stress limits. The twin's stepped petal gains 12 % over a plain tip in thin-plate theory (acbody-compare receipt): check against a measured case before printing one.

### R021

**Holographic acoustic elements for manipulation of levitated objects**

Source: [10.1038/ncomms9661](https://doi.org/10.1038/ncomms9661)

Evidence: published experimental report. Review: primary_full_text.

Possible insight: Drive optimisation on the Gor'kov potential: maximise its Laplacian and minimise pressure at the target. Same force model as the twin; the AC-03a inner problem constrains rest position and the weakest trap frequency instead.

Boundary: Phased arrays of 10 mm 40 kHz transmitters at 16 V p-p moving 0.6–3.1 mm polystyrene; many independent channels, not few strong ports.

Next check: Benchmark the inner solver against a published trap shape if a case with full geometry is found.

### R022

**TinyLev: A multi-emitter single-axis acoustic levitator**

Source: [10.1063/1.4989995](https://doi.org/10.1063/1.4989995)

Evidence: published experimental report. Review: primary_full_text_third_party_mirror.

Possible insight: 72 small transmitters on two aimed caps trap above 2.2 g/cm3 at about 10 W input: aim and total source strength, not channel count, carry dense payloads.

Boundary: Single-axis: all emitters share one signal per side. No lateral steering. Pressure not stated.

Next check: Use as the dense-bead sanity case for the twin's aimed-source bound (volume velocity per port).

### R023

**Review of Progress in Acoustic Levitation**

Source: [10.1007/s13538-017-0552-6](https://doi.org/10.1007/s13538-017-0552-6)

Evidence: review; not read. Review: primary_metadata_only.

Possible insight: Survey of levitator types including Langevin-horn and reflector designs.

Boundary: Not read beyond the record.

Next check: Read the Langevin and near-field sections for measured amplitudes and stability limits.

### R024

**Acoustofluidics 7: The acoustic radiation force on small particles**

Source: [10.1039/C2LC21068A](https://doi.org/10.1039/C2LC21068A)

Evidence: published derivation; not re-read. Review: primary_metadata_only.

Possible insight: Standard derivation of the small-particle radiation force used in the twin and in AC-03a.

Boundary: Inviscid small-sphere limit; no streaming.

Next check: None; retained as the force-law reference.

### R025

**Finite element analysis and optimization of a single-axis acoustic levitator**

Source: [10.1109/TUFFC.2010.1427](https://doi.org/10.1109/TUFFC.2010.1427)

Evidence: published model with experiment. Review: primary_abstract_only.

Possible insight: A Langevin with a concave face and a curved reflector levitated 2.5 mm steel spheres at 0.9 W: a shaped face and a tuned gap multiply the force of one cartridge.

Boundary: Axis-only trapping in a resonant gap; force gain quoted against a plane/plane levitator. Frequency and amplitude not read.

Next check: Model a concave tip and a tuned gap in the twin before the dense-bead upgrade: AC-03a ignores reflections between bodies (conservative).

### R026

**Ultrasonic transducer catalogue: bolt-clamped Langevin transducers HEC-45402 / HEC-45282**

Source: [Honda-Electronics:ULTRASONIC_TRANSDUCER_ver5_250228](https://cn.honda-el.co.jp/hubfs/ULTRASONIC_TRANSDUCER_ver5_250228-1.pdf)

Evidence: manufacturer specifications; not project measurement. Review: primary_manufacturer_catalogue.

Possible insight: Source parameters for AC-03a: 40 kHz, 3300 pF, at most 35 ohm, 50 W, Ø45 x 54 mm, 225 g, M10 x 1.0 (28 kHz: Ø45 x 80, 395 g).

Boundary: Record title is descriptive, not the document's own. No resonance tolerance, mechanical Q, coupling or amplitude listed. Measured at 1 V rms.

Next check: K-PORT: measure resonance scatter, Q, coupling and temperature coefficient on a bought unit.

### R027

**Bolt-clamped Langevin transducer 40 kHz SMBLTD45F40H (product page)**

Source: [Steminc:SMBLTD45F40H](https://www.steminc.com/PZT/fr/bolt-clamped-langevin-tranducer-40-khz)

Evidence: manufacturer specifications; not project measurement. Review: primary_product_page_via_summariser.

Possible insight: States what the Honda catalogue omits: 40 ± 1 kHz, 4000 pF, at most 50 ohm, mechanical Q 1000, maximum velocity 40 cm/s. KEMET NBL45402H-A lists Q 500 and 50 cm/s.

Boundary: Record title is descriptive, not the document's own. ±1 kHz is 2.5 %: at Q 500 that is 25 linewidths between units. Price and stock as read on the day ($47.49, 35 in stock) are not a quotation.

Next check: The allowable face velocity (0.40–0.50 m/s) times face area is the source bound used in AC-03a: confirm on the bench.

### R028

**Fatigue Performance of Laser Additive Manufactured Ti–6Al–4V in Very High Cycle Fatigue Regime up to 10^9 Cycles**

Source: [10.3389/fmats.2015.00072](https://doi.org/10.3389/fmats.2015.00072)

Evidence: published experimental report. Review: primary_full_text_via_summariser.

Possible insight: Powder-bed Ti-6Al-4V, HIP, machined and polished: 483 ± 16 MPa at 1e9 cycles, R = -1, 20 kHz.

Boundary: Title entered from memory; DOI, authors, journal and the quoted numbers were verified. No as-built surface tested. AlSi10Mg values not verified (related abstracts only: 10.3390/app9152954, 10.1111/ffe.12830).

Next check: Use 300 MPa with a stress concentration of 2 until an as-built or as-machined value for the chosen bureau is in hand.

### R029

**BAM reference dataset: temperature-dependent elastic modulus of Ti-6Al-4V variants (Rehmer et al., Sci. Data 10, 474; exact title not recorded)**

Source: [10.5281/zenodo.14617243](https://doi.org/10.5281/zenodo.14617243)

Evidence: published reference dataset. Review: primary_dataset_spreadsheet.

Possible insight: Ti-6Al-4V: E 115–116 GPa at 24 C, 111 at 100 C; flexural resonance 1588 → 1557 Hz. Inferred frequency coefficient about -260 ppm/K.

Boundary: Additive variant is laser DED, not powder-bed. Coefficient is inferred from two temperatures. Al 6061 about -270 ppm/K is inferred from a NIST cryogenic fit valid below 295 K.

Next check: No measured loss factor at 20–60 kHz was found for printed or wrought Ti or Al: K-PORT coupon.

### R030

**Direct metal laser sintering design guide**

Source: [Protolabs:DMLS-design-guide](https://www.protolabs.com/media/bn1dvyuy/pl_3dp_dmls_design_guide_en.pdf)

Evidence: service-bureau design rules; not a quotation. Review: primary_manufacturer_guide.

Possible insight: Walls under 1 mm risk defects; ±0.076 mm plus 0.1 %; Ra 5–10 µm as built; post-machined ±0.025 mm.

Boundary: Record title is descriptive, not the document's own. One bureau's general rules; material- and machine-specific limits differ.

Next check: Compare a machined 7075 body with a printed and finish-machined one by quote and human minutes (needs operator instruction to contact suppliers).

### R031

**Magnetohydrodynamic propulsion apparatus**

Source: [US3322374A](https://patents.google.com/patent/US3322374A/en)

Evidence: patent claim only; no calculation, no demonstration. Review: primary_full_text_via_summariser.

Possible insight: Polyphase travelling-field coil stack inducing eddy currents in a conducting medium: the induction-pump and stirrer principle, applied to a seeded gas.

Boundary: No field, current, frequency, thrust or dimension. Says nothing about liquid metal or powder. OCR partly garbled.

Next check: Replace with a quantitative induction-pump or electromagnetic-stirring primary source (R042).

### R032

**Electrode structure for magnetohydrodynamic device**

Source: [US3149253A](https://patents.google.com/patent/US3149253A/en)

Evidence: patent claim plus one fabricated sample described qualitatively; no test data. Review: primary_full_text_via_summariser.

Possible insight: Filament-reinforced thermionic cermet electrode, hot-pressed with induction heating (about 1500 °C, 2500 psi).

Boundary: Plasma-generator electrodes, not coil handling of metal. The example uses thoria, which is radioactive.

Next check: None unless a hot-electrode module is specified.

### R033

**Electrode design for lift augmentation and power generation of atmospheric entry vehicles**

Source: [US12283418B2](https://patents.google.com/patent/US12283418B2/en)

Evidence: patent claim with simulated calculations (flowfield plus MHD codes); no demonstration. Review: primary_full_text_via_summariser.

Possible insight: Published simulated J×B force densities of about 2–8 × 10⁵ N/m² at 1 T with conductivity 1–3 kS/m, from surface electrodes and a magnet.

Boundary: Hypersonic entry plasma, not metal. Simulation only. Sibling US12125636B2 (2024-10-22). Neither cites a St. Clair application: the in-repo 'reported 2025 NASA MHD patent citing St. Clair' stays unconfirmed, and this record is a candidate identity, not a resolved one.

Next check: Forward-citation lookup on each St. Clair application number. 2026-11-13: parked as a research dependency by the operator; candidates R031–R037 and R044 retained without choosing.

### R034

**Craft using an inertial mass reduction device**

Source: [US10144532B2](https://patents.google.com/patent/US10144532B2/en)

Evidence: patent claim with calculations from an unreachable input; no demonstration; lapsed for fees. Review: primary_full_text_via_summariser.

Possible insight: None for the machine. The stated surface charge of 50,000 C/m² implies about 5.6 × 10¹⁵ V/m (our arithmetic), nine orders above air breakdown.

Boundary: The text does not contain 'MHD' or 'magnetohydrodynamic'. Examiner history known only through press reporting (R037).

Next check: None.

### R035

**Plasma compression fusion device**

Source: [US20190295733A1](https://patents.google.com/patent/US20190295733A1/en)

Evidence: patent application, abandoned; claim with calculations; no demonstration. Review: primary_full_text_via_summariser.

Possible insight: None for the machine. It is the Pais filing nearest the 'fusion MHD engine' attribution reported from Forbes, and contains no MHD.

Boundary: Never granted. No liquid metal, no conductor handling.

Next check: None.

### R036

**Electromagnetic field generator and method; High frequency gravitational wave generator; Piezoelectricity-induced room temperature superconductor (group record)**

Source: [US10135366B2; US10322827B2; US20190058105A1](https://patents.google.com/patent/US10135366B2/en)

Evidence: two lapsed grants and one abandoned application; claims with calculations; no demonstration. Review: primary_full_text_via_summariser.

Possible insight: None.

Boundary: No MHD, no conductor handling. Further URLs: patents.google.com/patent/US10322827B2/en and /US20190058105A1/en.

Next check: None.

### R037

**The Navy Finally Speaks Up About Its Bizarre 'UFO Patent' Experiments (with three related reports)**

Source: [primary record](https://www.twz.com/39012/the-navy-finally-speaks-up-about-its-bizarre-ufo-patent-experiments)

Evidence: journalism on FOIA-released documents: a test programme, October 2016 to September 2019, about US$508k, reported no effect. Review: primary_full_text_via_summariser.

Possible insight: A worked example of reporting a null: the rig did not reach the claimed regime, so the result is 'not observed', not 'disproved'.

Boundary: Secondary source; the FOIA documents were not opened. Related reports dated 2021-01-26, 2019-06-28 and 2019-08-02 on the same site.

Next check: Obtain the FOIA documents before citing this anywhere public.

### R038

**一种重力发生方法及装置 (Gravity generation method and device)**

Source: [CN105679634A](https://patents.google.com/patent/CN105679634A/zh)

Evidence: patent application rejected after publication (2019-04-05); claim only; no equations, no calculation, no demonstration. Review: primary_full_text_via_summariser.

Possible insight: None for the machine. It documents what the 'Zhao Shanhu' lead is in the patent record: a mercury-arc tank with two mechanically counter-rotated turbines and a beam aimed at the eddy between them.

Boundary: Not shown to be the 'Turbulent Gravitational Field Theory' (R039). No coils, no applied magnetic field, no MHD, no variable, unit or energy account. About ninety other patent records belong to unrelated people of the same name. A heated mercury-vapour vessel with a 25 kV arc is a hazard, not a thing to replicate. 2026-11-13: Google Patents lists the inventor as 赵山虎, the same characters as the author of R039, and the device family (counter-rotating mercury / inert-gas plasma) matches his Zenodo papers; no text of his cites the patent. Identity probable, not proven. The patent contains no TGFT equation and is not to be taken as the requested framework.

Next check: Ask where the name came from; search Chinese-index engines for the inventor with 重力发生, 涡流团, 布洛赫畴壁.

### R039

**Turbulent Gravitational Field Theory (湍动引力场理论, TGFT), Zhao Shanhu (赵山虎) — Zenodo preprints**

Source: [doi:10.5281/zenodo.17706529 (fullest of 17 Zenodo records by the same creator, Oct–Nov 2025)](https://zenodo.org/records/17706529)

Evidence: source CLAIM: one field equation with three coupling coefficients (κ, η, ξ) given dimensions and no values; no quantitative prediction and no measurement. Evidence offered is a self-reported 2022 rotating spherical plasma with no published data; weight reduction is labelled pending verification by the author. Review: primary_text_read.

Possible insight: None for the baseline. The ordinary content is the Poynting theorem, magnetic pressure and the ponderomotive / radiation force (the author calls his force formally identical to the acoustic radiation force), which the twin's model already carries as F = αV∇B²/4μ0.

Boundary: Intake 2026-11-12 was the operator's brief with the name written Zhao Shanhu and no text; the given name is 山虎, not 善虎. Equation: ∇²Φ_T − v_p⁻² ∂²Φ_T/∂t² = κ∇·(E×B) + η∇²|B|² + ξ∂|E|²/∂t, F = −∇Φ_T. Without values for κ, η, ξ, γ0, τ0 it predicts no magnitude for any coil of ours. Proposed operating ranges only: 0.1–50 MHz, 0–1 T, plasma 1e14–1e18 m⁻³, 0.05–0.5 m. Narration of the videos was not transcribed; slide formulas were read at 360p.

Next check: Research dependency, parked: does not block the EM lane. If pursued: a null-payload control (a glass bead beside a metal one in the same field gradient) bounds any force proportional to ∇(energy density) at no extra hardware; see twin/Design/em_sources.md.

### R040

**Gravitational field generation and control technology**

Source: [CN105584644A](https://patents.google.com/patent/CN105584644A/en)

Evidence: patent application deemed withdrawn (2018-07-10); claim only; hovering and gas separation asserted without data. Review: primary_full_text_via_summariser.

Possible insight: The ordinary part: two three-phase stator windings driving a rotating field in a low-pressure plasma (induction current drive; centrifugal species separation).

Boundary: A different inventor from R038: do not attribute to Zhao. No numbers beyond a vacuum level and a gas ratio.

Next check: None; register refereed rotating-field and plasma-centrifuge sources if that function is ever wanted.

### R041

**First-person article on the 2016 gravity-generation application (aggregator copy)**

Source: [primary record](https://daydaynews.cc/en/science/540643.html)

Evidence: self-report on an aggregator site; no data. Review: primary_full_text_via_summariser.

Possible insight: Confirms the filing month and the rejection of R038; gives a studio name, 虎哥航空研究室, found nowhere else.

Boundary: Machine-translated copy; original and author unknown; names no theory.

Next check: Locate the Chinese original.

### R042

**Levitation melting, cold-crucible and induction-pump primary literature — gap record**

Source: exact primary record unresolved; retained screenshot is the intake source.

Evidence: missing source: nothing found or read yet. Review: screenshot_only.

Possible insight: This source class, not any patent above, bears on moving and heating conductive particles and melts with coils. The twin's own figures (EM-CTL): a Ø1 mm aluminium ball held by eddy currents absorbs 140–250 mW.

Boundary: The force table and 'MHD melt module' in karma-is-all-you-need/papers/TELEPORTATION_AND_MATTER_COHERENCE_INTAKE_2026-09-28.md carry no citation. Not a screenshot: the review_status marks an unresolved record.

Next check: Register refereed or handbook sources with measured force densities, heating and efficiency.

### R043

**赵山虎反重力理论：阿列克谢反重力装置反重力物理机制 (Bilibili video BV1zV96B5EWn)**

Source: [BV1zV96B5EWn](https://www.bilibili.com/video/BV1zV96B5EWn/)

Evidence: source CLAIM: 135 s, a cabled disc ('Alexey device' replica) apparently off the floor above slides on capacitor charge distribution and a spherical space-charge standing wave. No measurement shown. Review: metadata_and_frames_read.

Possible insight: Discovery lead only: it led to the author's Zenodo texts (R039).

Boundary: Operator-supplied lead 2026-11-13. No subtitles; narration not transcribed; channel listing endpoints refused (412), so the 820-video list is incomplete. Thirteen related videos with ids are in the session's source notes.

Next check: None unless the narration is wanted: needs a transcript.

### R044

**Liquid-metal jetting by pulsed magnetic field (Vader Systems 'MagnetoJet'; later Xerox ElemX) — candidate for 'the MHD patents', identity unconfirmed**

Source: exact primary record unresolved; retained screenshot is the intake source.

Evidence: unverified recollection by the EM-CTL session; no page was read. Review: not_read.

Possible insight: The one MHD patent family that is a manufacturing process: a coil round a nozzle pulses molten aluminium out as droplets. It is the enclosed geometry the EM-CTL comparison finds efficient (melt fills the coil), and the opposite of a field acting across a chamber.

Boundary: Added as a further candidate beside R031–R037; the operator has not said which patents were meant. Do not treat as the intended source.

Next check: Research dependency, parked: verify number and claims on Google Patents if a metal feed is selected.

### R045

**Electromagnetic acoustic transducers (EMAT) for non-contact excitation and resonance measurement of metal plates — literature check pending**

Source: exact primary record unresolved; retained screenshot is the intake source.

Evidence: established published art in general terms; no source read this session. Review: not_read.

Possible insight: A coil and a magnet drive and sense a metal body's resonances without touching it (electromagnetic acoustic resonance). Candidate tool X-EM for K-PORT+: the blank disc's modes and Q before any cartridge or stud is attached.

Boundary: The twin's exciter numbers are its own reduced model (twin/Design/em_integration.md), not taken from this source.

Next check: Read the resonance-measurement chapters; compare published transduction efficiencies with the model's 0.13–0.21 N/A.

### R046

**Observation of toroidal pulses of light**

Source: [10.1038/s41566-022-01028-5](https://doi.org/10.1038/s41566-022-01028-5)

Evidence: published experimental report. Review: primary_abstract_and_methods.

Possible insight: Optical and THz toroidal-pulse synthesis supplies structured space-time illumination.

Boundary: Pulse generation is not gravitational coupling, teleportation or an integrated optical position servo.

Next check: Extract required source, surface response and measured field before selecting a pulse for a material task.

### R047

**Single-antenna super-resolution positioning with nonseparable toroidal pulses**

Source: [10.1038/s42005-024-01850-z](https://doi.org/10.1038/s42005-024-01850-z)

Evidence: published experimental report. Review: primary_abstract_and_methods.

Possible insight: Space-time structured microwave pulses provide position-dependent measured signatures.

Boundary: Microwave positioning results do not specify optical positioning precision or complete control-loop latency.

Next check: Compare latency and observability with simpler calibrated sensing on the same task.

### R048

**Spatial light modulator via optically addressed metasurface**

Source: [10.1038/s41565-026-02128-x](https://doi.org/10.1038/s41565-026-02128-x)

Evidence: published experimental report. Review: primary_abstract_and_methods.

Possible insight: Programmable optical boundaries demonstrated through visible complex-amplitude holography, focusing and steering.

Boundary: 756 nm supercell pitch is not workpiece resolution; addressing, power and fabrication remain part of the system.

Next check: Compare a purchased SLM baseline and a programmable metasurface against one exposure/readout task.

### R049

**State Tomography of Toroidal Light Pulses**

Source: [arXiv:2509.10924v1](https://arxiv.org/abs/2509.10924v1)

Evidence: reported experiment in preprint. Review: primary_preprint_methods.

Possible insight: Few-cycle optical pulse synthesis and tomography provide a simpler structured-pulse baseline.

Boundary: Projection-based tomography is not automatically real-time machine feedback.

Next check: Budget acquisition and reconstruction latency for the proposed observable.

### R050

**Material Science Laboratory Electromagnetic Levitator (MSL-EML)**

Source: [ESA MSL-EML facility](https://www.esa.int/Science_Exploration/Human_and_Robotic_Exploration/International_Space_Station/Material_Science_Laboratory_Electromagnetic_Levitator_MSL-EML)

Evidence: operating facility description. Review: primary_facility_description.

Possible insight: Coil fields position and heat conductive samples for containerless materials processing.

Boundary: Microgravity operation has a different force requirement from ground levitation; no anomalous gravitational effect is established.

Next check: Define target material, net force, thermal history and ground-environment requirements for any derived module.

### R051

**Magnetic vortex wormhole generator**

Source: [US20030197093A1](https://patents.google.com/patent/US20030197093A1/en)

Evidence: patent application claims. Review: primary_claims_and_description.

Possible insight: Claims include lift/mass effects and crystal joining through a proposed vortex mechanism.

Boundary: Reviewed patent text does not provide calibrated force or material-property data establishing the proposed effects.

Next check: Extract a quantitative force or material prediction and controls distinguishing ordinary EM/mechanical/thermal responses. | 2026-11-24 (operator): bench programme adopted as an internal test plan — research/ST_CLAIR_BENCH_PROGRAMME_2026-11-24.md (SC-SOFT-1/2, SC-LIFT-1/2; pre-register each; no procurement without authorisation).

### R052

**Water energy generator**

Source: [US20060180473A1](https://patents.google.com/patent/US20060180473A1/en)

Evidence: patent application claims. Review: primary_claims_and_description.

Possible insight: Description connects a separately named rotating magnetic vortex generator to material-softening claims.

Boundary: The separate device identity remains unresolved; the text supplies no calibrated softening measurement.

Next check: Resolve the referenced rotating-vortex source and compare yield/flow changes at matched temperature. | 2026-11-24 (operator): bench programme adopted as an internal test plan — research/ST_CLAIR_BENCH_PROGRAMME_2026-11-24.md (SC-SOFT-1/2, SC-LIFT-1/2; pre-register each; no procurement without authorisation).

### R053

**Full body teleportation system**

Source: [US20060071122A1](https://patents.google.com/patent/US20060071122A1/en)

Evidence: patent application claims. Review: primary_claims_and_description.

Possible insight: Related vortex and toroidal-waveguide concepts retained for source traceability.

Boundary: Patent publication does not establish a working teleporter or validate the proposed gravitational mechanism.

Next check: Request independently assessable apparatus and outcome records before evaluating a claimed implementation. | 2026-11-24 (operator): bench programme adopted as an internal test plan — research/ST_CLAIR_BENCH_PROGRAMME_2026-11-24.md (SC-SOFT-1/2, SC-LIFT-1/2; pre-register each; no procurement without authorisation).

### R054

**Graviflyer Replication Experiments**

Source: [AltSci / Jarod Yates presentation summary / 2024-05-27](https://www.altsci.net/graviflyer-replication-experiments/)

Evidence: attributed replication account. Review: organizer_hosted_experiment_summary.

Possible insight: A replica combines rotating structures, electric/magnetic excitation and acoustics; report motivates coupled-force and measurement analysis.

Boundary: This account reports horizontal deflection and RF interference while sustained vertical lift was not achieved; no raw calibrated dataset reviewed.

Next check: Identify the specific successful replication being cited and obtain force records with electromagnetic, airflow, vibration and cable-force controls.

### R055

**Deep Learning-Based Framework for Fast and Accurate Acoustic Hologram Generation**

Source: [10.1109/TUFFC.2022.3219401](https://doi.org/10.1109/TUFFC.2022.3219401)

Evidence: published experimental and simulation report; accompanying GitHub repo HUnet. Review: primary_indexed_abstract_and_repo_summary.

Possible insight: Unsupervised physics-guided autoencoder (HU-Net) pairs a U-Net encoder with an Angular Spectrum Method physical constraint decoder to generate 3D-printed lens and 2D array acoustic holograms hundreds of times faster than Diff-PAT / IASA.

Boundary: Free-space monochromatic Angular Spectrum physics layer does not model closed high-Q chamber multipath, multi-tone quadratic Gor'kov force superposition, or sparse 3+3 transducer excitation; repository license requires verification before any code reuse.

Next check: Verify repository license on https://github.com/Moon-Hwan/HUnet and test swapping the ASM decoder for a measured closed-cavity H(f_n) + Gor'kov loss as a sub-millisecond neural warm-start.

### R056

**Deep learning-based super-resolution acoustic holography for phased transducer array**

Source: [10.1063/5.0223530](https://doi.org/10.1063/5.0223530)

Evidence: published simulation and water-tank experimental report. Review: primary_indexed_abstract.

Possible insight: Physics-integrated U-Net/GAN (SRAH) embeds linear acoustic wave propagation inside training to drive a lower-SBP phased transducer array toward the acoustic wave diffraction limit.

Boundary: Tested on a 50 x 50 (2,500-element) PZT-5A matrix at 2.32 MHz in water (800 µm elements, 1 mm pitch); overcomes coarse array pitch aliasing up to the classical wave diffraction limit, does not surpass λ/2 wave diffraction or demonstrate 3+3 airborne ports.

Next check: Obtain full methods and test whether an SRAH-style physics-constrained generator can co-optimize sparse 3+3 multi-tone drives + passive chaotic body geometry against sidelobe gate G9d.

### R057

**Compressive 3D ultrasound imaging using a single sensor**

Source: [10.1126/sciadv.1701423](https://doi.org/10.1126/sciadv.1701423)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: A single ultrasound transducer fitted with a 3D-printed aberrant plastic coding mask encodes 3D spatial scatterers into distinct broadband echo signatures for single-sensor compressive 3D reconstruction.

Boundary: Water/phantom imaging precedent using broadband RX pulses and calibrated impulse responses; does not demonstrate multi-trap airborne radiation-force manipulation from a single channel.

Next check: Extract SNR, bandwidth, mask thickness profile, and dual-sided opposed-mask multiplexing gain for HA-0 3+3 TX/RX tomography.

### R058

**Compact holographic sound fields enable rapid one-step assembly of matter in 3D**

Source: [10.1126/sciadv.adf6182](https://doi.org/10.1126/sciadv.adf6182)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Differentiably optimized 3D-printed acoustic holograms simultaneously pattern floating particles, hydrogel beads, and cells in 3D inside liquid in a single step without scanning or opposing transducers.

Boundary: Liquid-bath assembly with passive fixed phase plates; single static shape per hologram rather than reprogrammable closed-loop trajectory control in air.

Next check: Review multi-hologram superposition vs. broadband tone-multiplexed chaotic bodies in air.

### R059

**SLA-printed pinecone-shaped chaotic scatterer with central bore on a single transducer and neural-network field processing (attributed to Max Planck Institute)**

Source: exact primary record unresolved; retained screenshot is the intake source.

Evidence: unverified source lead. Review: operator_recollection_unresolved.

Possible insight: Unresolved MPI-attributed experiment using an SLA-printed pinecone-geometry chaotic scatterer (with central hole) bonded to a transducer plus neural network decoding to shape or sense complex 3D acoustic fields with minimal channels.

Boundary: Exact authors, DOI, publication year, transducer bandwidth, medium (air vs. water), and transmit vs. receive mode are unresolved; do not merge with Kruizinga R057 or Melde R058 without primary confirmation.

Next check: Locate the exact MPI / Heidelberg / Tübingen publication or video showing the pinecone-shaped perforated scatterer + NN decoder and verify broadband airborne performance.

### R060

**A Self-Sensing Piezoelectric Actuator for Collocated Control**

Source: [10.1177/1045389X9200300109](https://doi.org/10.1177/1045389X9200300109)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Two-terminal reference-capacitor bridge subtracts dielectric slewing current C0 dV/dt across a driven piezoelectric crystal to recover motional strain x(t) and velocity dx/dt simultaneously during actuation without TX/RX switching dead time.

Boundary: Analog bridge balance drifts as piezo clamped capacitance C0 shifts with temperature and drive level (~0.3%/C, -50 dB) unless tracked digitally; a 2 mm airborne droplet echo is -60 to -80 dB, which captures a bare zero-crossing comparator (< 0.2 ns shift, and 2 crossings/period cannot invert 5 simultaneous comb tones = 10 I/Q unknowns).

Next check: Simulate the 75 MSa/s 1-bit sigma-delta + XOR lock-in front-end under 0.3%/C C0 drift and -70 dB droplet echoes in holo/, then run 1-afternoon bench coupon K-HAPTIC-PZT (1x RP2350B + tri-state H-bridge + comparator RC sigma-delta + PZT-8 patch + C0 reference patch).

### R061

**Levitation of Iridium and Liquid Mercury by Ultrasound**

Source: [10.1103/PhysRevLett.89.104304](https://doi.org/10.1103/PhysRevLett.89.104304)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Single-axis airborne ultrasonic cavity resonance levitates the densest solid and liquid metals (iridium 22.6 g/cm3, mercury 13.6 g/cm3, steel ~7.8 g/cm3) by storing standing-wave energy reactively in the coupled transducer-reflector-sample air cavity.

Boundary: Single-axis resonant gap driven by a high-power horn source; extending dense-metal holding to 3D multi-tone chord-locking on thin dispersive plates remains open.

Next check: Model coupled chamber-plus-sphere eigenmode shift and Q_cav holding power P_hold = omega E_stored / Q_cav for a 2-3 mm steel ball in the twin.

### R062

**Vortex-based mathematics 1-2-4-8-7-5 and 3-6-9 helical number grid on a torus (Marko Rodin diagram)**

Source: exact primary record unresolved; retained screenshot is the intake source.

Evidence: mathematical/geometric diagram; no acoustic measurement. Review: screenshot_only.

Possible insight: Maps multiplicative doubling mod 9 (1-2-4-8-7-5 period-6 antipodal cycle) and the 3-6-9 3-fold coset onto chiral (p, q) toroidal helices around a central bore; suggests a testable thin modulo-2pi toroidal-helical acoustic kinoform combining orbital angular momentum (l*theta) with radial bore focusing for 6-PZT (two interleaved 3-phase triads) annular heads.

Boundary: Base-10 digital-root arithmetic is not a physical acoustic law; exact 3-fold or 9-fold rotational phase symmetry restricts single-tone scattering to m + 3n azimuthal harmonics (Bloch selection rule), leaving two-thirds of azimuthal modes uncoupled unless broken by coprime/golden-angle radial twist or asymmetric piezo placement.

Next check: Benchmark four 6-PZT apertures head-to-head in twin AC-03a SVD(H(f)) and Gor'kov bottle metrics: (1) bare asymmetric borosilicate/Al plate, (2) exact 3-6-9 toroidal-helical kinoform, (3) coprime/aperiodic contrawound toroidal kinoform, and (4) NOWS-optimized phase relief.

### R063

**Six-level nested bidirectional closure from wave substrate to trajectory attractor (@mathemetica diagram)**

Source: exact primary record unresolved; retained screenshot is the intake source.

Evidence: conceptual systems diagram; no physical or biological measurement in screenshot. Review: screenshot_only.

Possible insight: Depicts six nested layers coupled by simultaneous upward sensory/state constraints and downward boundary/attractor constraints (1: wave substrate, 2: waveguide lattice, 3: unit voltage state, 4: gap-junction spatial potential sheet, 5: multi-frequency recurrent neural ensemble, 6: phase-space spiral attractor). Suggests closing the intra-settle seam in Cadence EqProp via nested per-layer timescales (dt_out > dt_upper > dt_core) and symmetric cavity-impedance self-coupling W_oo = -lambda * (Psi*Phi)^H (Psi*Phi) so neural relaxation and chamber port admittance settle as one Lyapunov function.

Boundary: Social-media diagram mixes experimentally established bioelectric tissue patterning (Levels 3-4) with unverified coherent microtubule wave claims (Levels 1-2); useful strictly as a multi-timescale control/EqProp architecture lens, not evidence of biological wave compute.

Next check: Benchmark 5%-10% block-sparse complex Hermitian wave-somas (< 60 kB int8), symmetric W_oo port-impedance coupling, and 3-timescale nested dt inside CadenceHoloDrawer across hardware tiers (ideal_fp32, rp2350_ganglia_q8, fpga_int8_sparse, optical_pcm_analog).

### R064

**3D standing-wave cavity interference memory projected from 2D sensory inputs (@CankayKoryak post)**

Source: exact primary record unresolved; retained screenshot is the intake source.

Evidence: unverified biological claim; mathematical analogy to engineered high-Q holographic cavities. Review: screenshot_only.

Possible insight: Frames memory as 3D standing-wave eigenmodes in dielectric-bounded cavities addressed by 2D sensory projections rather than point-neuron weights. In our engineered stack, directly motivates coupling AssociativeChordBank (complex Modern-Hopfield chord attractor over 346 B .fcd1 / .pattern chords) into Cadence's live v_o settle loop so point-neuron weights only map 2D/HAPTIC cues to a probe chord while cavity mode recall supplies non-forgetting 3D shape precision.

Boundary: Wet 310 K biological microtubules/myelin experience strong picosecond Debye water damping and k_B*T thermal noise; coherent cavity storage applies to our engineered high-Q Borofloat acoustic (Q_cav ~ 180) and optical/PCM cavities, where mode energy >> k_B*T and capacity obeys the (M#/M)^2 SNR bound.

Next check: Prototype live Hopfield chord-bank coupling on Cadence v_o and measure 1-settle recall IoU across 25+ ingested P0/HA-0 STL parts vs pure point-neuron distillation.

### R065

**Imaging of acoustic fields using optical feedback interferometry**

Source: [10.1364/OE.22.030346](https://doi.org/10.1364/OE.22.030346)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Self-mixing / optical feedback interferometry (OFI) inside a laser diode cavity measures airborne ultrasonic pressure fields via acousto-optic refractive-index modulation without external photodiodes, beam splitters, or Mach-Zehnder reference arms; pairs with passive diffractive facets, AC gain, and RP2350B PIO 1-bit sigma-delta ('Optical Mosquito Eye') to sense both DC matter occlusion and coherent 24-200 kHz LightRead wave phase.

Boundary: Published OFI ultrasound imaging uses analog amplification; across 50 mm air off a retro-facet, weak/moderate feedback modulates diode terminal voltage by only ~50 uV - 1 mV per 2pi fringe (~5-100 uV at 0.1 rad, < 0.1 ps RC slew shift vs 6.67 ns PIO tick and ~200 mV Schmitt GPIO hysteresis; R067), so bare Schmitt GPIOs cannot read air-path SMI directly. Line-of-sight rays remain blocked by opaque solids/powder.

Next check: Simulate 0.1 rad LightRead phase recovery in holo/ 1-bit sigma-delta front-end, then run 1-afternoon bench coupon K-MOSQUITO-SMI (3-pin laser diode + SOT-23 x200 AC stage + comparator + RP2350B PIO across a 40 kHz beam) for simultaneous Ø1 mm bead shadow (DC) and 40 kHz LightRead phase SNR.

### R066

**Equilibrium Propagation: Bridging the Gap between Energy-Based Models and Backpropagation**

Source: [10.3389/fncom.2017.00024](https://doi.org/10.3389/fncom.2017.00024)

Evidence: published theoretical and numerical formulation. Review: primary_indexed_abstract.

Possible insight: Computes exact gradients of energy-based recurrent networks via two physical settles (free and weakly nudged) and a purely local outer-product weight update without a backpropagation activation tape. On 5%-10% block-sparse complex Hermitian wave-neurons (W_fb = W_fwd^H, ||W||_2 <= 1; < 60 kB int8 SRAM), supports ~8-15 ms on-chip SRAM settling/adaptation on RP2350B (vs ~220-300 ms / ~45M MACs dense 372 kB), < 5 us FPGA BRAM settling, and candidate in-situ optical plasticity where Helmholtz reciprocity supplies W^H and 2-beam interference forms the contrastive outer product.

Boundary: Exact gradient guarantee requires symmetric/Hermitian reciprocal coupling and contractive fixed-point settling; physical optical/PCM endurance, 4-6 bit quantization, and thermal phase drift remain unmeasured on our bench.

Next check: Add 5%-10% block-sparse complex phasor wave-somas (< 60 kB int8) and four hardware precision tiers (ideal_fp32, rp2350_ganglia_q8, fpga_int8_sparse, optical_pcm_analog) to holo/ simulation benchmarks before claiming in-situ optical training.

### R067

**Laser diode self-mixing technique for sensing applications**

Source: [10.1088/1464-4258/4/6/371](https://doi.org/10.1088/1464-4258/4/6/371)

Evidence: published review and experimental characterization. Review: primary_indexed_abstract.

Possible insight: Establishes quantitative laser-diode self-mixing interferometry (SMI) equations and signal magnitudes across weak and moderate optical feedback regimes: back-reflected target phase modulates both intracavity optical power (detected via the built-in Rear Monitor Photodiode) and junction terminal voltage (~50 uV to ~1 mV per 2pi fringe) without external beam splitters or reference arms.

Boundary: Microvolt-to-millivolt terminal/photocurrent fringe signals across air cannot trigger 200 mV-hysteresis microcontroller Schmitt GPIOs directly (~0.1 ps RC timing shift vs 6.67 ns PIO tick at 150 MHz); requires a ~$0.20 SOT-23 AC gain stage (~200x) + 1-bit sigma-delta comparator.

Next check: Verify 40 kHz LightRead ultrasonic phase (~0.1 rad) and DC bead shadow SNR in holo/ 1-bit sigma-delta simulation and on bench coupon K-MOSQUITO-SMI.

### R068

**Coherent Perfect Absorbers: Time-Reversed Lasers**

Source: [10.1103/PhysRevLett.105.053901](https://doi.org/10.1103/PhysRevLett.105.053901)

Evidence: published theory with a calculated silicon-slab example; results section not read. Review: primary_metadata_and_author_preprint_abstract.

Possible insight: Establishes coherent perfect absorption (CPA): a body with the right amount of dissipation absorbs all incident energy at discrete frequencies when illuminated with a specific coherent monochromatic input pattern; the condition is a zero of the scattering matrix on the real frequency axis, i.e. the time reverse of lasing at threshold. General linear-wave argument for matching a drive pattern to a lossy resonator so that nothing is reflected. Phys. Rev. Lett. 105, 053901 (Crossref metadata; abstract read from the author preprint arXiv:1003.4968).

Boundary: Optical theory illustrated in a simple Si slab at 500-900 nm. Not acoustic, not an air-filled chamber, not a multi-transducer array; says nothing about bandwidth, tolerance to detuning, or power handling in this machine. Perfect absorption holds only at discrete frequencies and for one specific input amplitude/phase pattern.

Next check: Before INS-11 relies on CPA, compute the S-matrix zeros of the twin chamber model and state the amplitude/phase tolerance needed to keep reflected power below a named threshold.

### R069

**Time-Reversed Lasing and Interferometric Control of Absorption**

Source: [10.1126/science.1200735](https://doi.org/10.1126/science.1200735)

Evidence: published experimental report; only the one-sentence indexed summary was read. Review: primary_metadata_only.

Possible insight: Experimental companion to R068. Science 331(6019), 889-892. The indexed summary states that tuning the amplitude and phase of incident light can enhance the optical absorption process, i.e. absorption is controlled interferometrically by the input fields.

Boundary: Optical experiment; sample, wavelength, achieved absorption contrast and bandwidth were NOT read this session and are not recorded. Not an acoustic or airborne demonstration; does not establish CPA in this machine's chamber.

Next check: Read the full text for the measured absorption modulation depth and the phase/amplitude tolerance before quoting any number.

### R070

**Time reversal of ultrasonic fields. I. Basic principles**

Source: [10.1109/58.156174](https://doi.org/10.1109/58.156174)

Evidence: bibliographic record confirmed; results unread. Review: primary_metadata_only.

Possible insight: Foundational reference for acoustic time reversal with transducer arrays (time-reversal mirrors): IEEE Trans. Ultrason. Ferroelectr. Freq. Control 39(5), 555-566. Supports the general principle that a recorded ultrasonic field re-emitted time-reversed refocuses on its source; the paper's own statements were not read this session.

Boundary: Only Crossref metadata was confirmed; no abstract or text read. Medium, frequencies, array sizes and focusing quality in the paper are not recorded. Does not establish refocusing quality in a lossy, air-filled, few-channel chamber.

Next check: Read the paper (and parts II-III of the series if relevant) and record the stated conditions for time-reversal invariance and the effect of dissipation before INS-12 cites a quantitative claim.

### R071

**Nonradiating anapole modes in dielectric nanoparticles**

Source: [10.1038/ncomms9069](https://doi.org/10.1038/ncomms9069)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Experimental demonstration that dielectric nanoparticles support a radiationless anapole mode in the visible: electric and toroidal dipole moments with similar far-field patterns interfere destructively, giving a pronounced dip in far-field scattering together with a characteristic near-field distribution; spectral overlap of the two modes is reached by tuning geometry. Nature Communications 6, 8069.

Boundary: Electromagnetic (optical) scattering from dielectric nanoparticles. Not acoustic, not a driven macroscopic chamber, and not evidence that an anapole-like excitation deposits energy or does mechanical work in a workpiece. Particle material and dimensions were not read (abstract only).

Next check: If INS-13 needs a non-radiating source configuration, state the acoustic or EM analogue explicitly and model its far-field cancellation in the twin; do not cite this paper for anything beyond optical anapole existence.

### R072

**Electroplasticity in metals and ceramics**

Source: [10.1016/S0921-5093(00)00786-3](https://doi.org/10.1016/S0921-5093(00)00786-3)

Evidence: review; bibliographic record confirmed; not read. Review: primary_metadata_only.

Possible insight: Review-level anchor for the electroplastic effect (influence of electric current/field on plastic flow) in metals and ceramics: Materials Science and Engineering: A 287(2), 276-287. Identity confirmed by Crossref; content not read.

Boundary: No abstract or text read, so current densities, field strengths, pulse durations, materials and effect sizes are NOT recorded. The title covers metals and ceramics under applied current/field; it does not establish any effect from induced or acoustic-frequency fields in this machine's materials, and thermal (Joule) contributions are not separated here.

Next check: Read the review and record the current-density/field thresholds and effect sizes per material class before INS-13 states any magnitude.

### R073

**On the forces acting on a small particle in an acoustical field in an ideal fluid**

Source: [Sov. Phys. Dokl. 6, 773 (1962); Russian original Dokl. Akad. Nauk SSSR 140(1), 88-91 (1961); no DOI found](https://www.mathnet.ru/eng/dan25473)

Evidence: published derivation; not read; citation confirmed via Math-Net.Ru record and the reference list of R024. Review: primary_metadata_only.

Possible insight: Original source of the Gor'kov potential for the time-averaged acoustic radiation force on a small particle in an inviscid fluid, the result re-derived in R024 (Bruus, Acoustofluidics 7) and used for small-sphere trapping estimates. Russian original confirmed on Math-Net.Ru (Dokl. Akad. Nauk SSSR 140:1, 1961, 88-91, presented by L. D. Landau, received 1961-04-22; listed there as 'Forces acting on a small particle in an acoustic field within an ideal fluid'). English translation confirmed as Soviet Physics - Doklady vol. 6, first page 773, 1962 from the Crossref reference list of R024.

Boundary: Paper itself not read; no full text located online. The English-translation title wording and end page (773-775) come from secondary citations only. As described by secondary sources the theory is for a particle small compared with the wavelength in an ideal (inviscid) fluid: no viscosity or thermal boundary-layer corrections, no streaming, no large or non-spherical bodies, no inter-particle forces.

Next check: Keep citing R024 for the working formula; state the particle-size-to-wavelength ratio wherever INS-21 uses the Gor'kov force and flag cases outside the small-particle limit.

### R074

**Hydrodynamic and Hydromagnetic Stability**

Source: exact primary record unresolved; retained screenshot is the intake source.

Evidence: standard monograph; value confirmed only through a secondary citation. Review: not_read_secondary_citation_only.

Possible insight: Standard reference for the onset of Rayleigh-Benard convection. A secondary source (N. Straumann, arXiv:hep-ph/9810302, eq. 4.2) gives the critical Rayleigh number for two rigid boundaries as Rc = 1707.762 and attributes the detailed derivation to Chap. II of this book; other indexed papers quote 1707.76 for the laterally infinite rigid-rigid layer. Supports using Ra_c of about 1708 as the conduction-to-convection threshold for a horizontal fluid layer heated from below between rigid plates.

Boundary: Book not opened; page/table number and the critical wavenumber are not recorded. Whether Pellew & Southwell (Proc. R. Soc. A 176, 312-343, 1940, doi:10.1098/rspa.1940.0092; metadata and abstract confirmed, treats three boundary-condition cases) prints the same figure was NOT confirmed. The value is linear theory for an infinite horizontal layer with rigid, perfectly conducting top and bottom under the Boussinesq approximation; it does not cover finite-aspect-ratio or side-walled chambers, acoustic streaming, forced flow, or non-uniform heating.

Next check: Open the book (Chap. II) and record the table/page stating 1707.762 and the critical wavenumber; then compute Ra for the actual chamber gas layer and note the finite-geometry correction.

### R075

**Technical details of BOROFLOAT (SCHOTT product page)**

Source: [SCHOTT:BOROFLOAT-technical-details](https://www.schott.com/en-gb/products/borofloat/technical-details)

Evidence: manufacturer specifications; not project measurement. Review: primary_product_page_via_summariser.

Possible insight: Manufacturer page states: density (25 C) 2.23 g/cm3 (= 2230 kg/m3); Young's modulus E (DIN 13316) 64 kN/mm2 (= 64 GPa); Poisson's ratio (DIN 13316) 0.2; Knoop hardness HK0.1/20 (DIN ISO 9385) 480; thermal conductivity (90 C) 1.2 W/(m K); specific heat capacity (20-100 C) 0.83 kJ/(kg K). Fixes the elastic and density inputs for borosilicate plate models.

Boundary: Read through a fetch summariser, not the PDF datasheet. The page covers the BOROFLOAT family and names BOROFLOAT 33 in several sections; the mechanical table is not explicitly labelled '33' on the page. Nominal catalogue values, no tolerances, no temperature or frequency dependence, no acoustic loss/Q, no thickness-specific data; the page's 'reference values, not guaranteed' note is attached to the optical data. Not a measurement of our plates.

Next check: Use E = 64 GPa, rho = 2230 kg/m3, nu = 0.2 as nominal twin inputs with an explicit uncertainty; measure one plate's first flexural resonance to check E/rho before relying on predicted mode frequencies.

### R076

**RP2350 Datasheet: A microcontroller by Raspberry Pi**

Source: [Raspberry-Pi:RP-008373-DS (RP2350 datasheet, release 8, build 80d627281ed5)](https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf)

Evidence: manufacturer specifications; not project measurement. Review: primary_manufacturer_datasheet.

Possible insight: Text read from the manufacturer PDF (1371 pages; overview and clock/PIO chapters searched): 'Dual Cortex-M33 or Hazard3 processors at 150 MHz'; '520 kB on-chip SRAM, in 10 independent banks', addressed as a single 520 kB region with single-cycle access; 8 kB OTP; '12 x PIO state machines' in '3 identical PIO blocks', each with four state machines; two PLLs give a fixed 48 MHz USB/ADC clock and 'a flexible system clock up to 150 MHz', described as 'the maximum supported on RP2350'.

Boundary: Only the listed statements were read. PIO timing resolution in practice, GPIO input thresholds/hysteresis, ADC performance, jitter and errata (the datasheet has an errata appendix) were not reviewed. 150 MHz is the datasheet's stated maximum system clock; nothing here supports overclocked figures. Datasheet release 8 (build date 01/10/2026); the canonical URL serves the latest release and may change.

Next check: For INS-03, derive PIO tick (1/150 MHz = 6.67 ns) dependent budgets from this record and read the GPIO electrical and errata sections before fixing any timing or threshold claim.

### R077

**OPAx320x Precision, 20-MHz, 0.9-pA, Low-Noise, RRIO, CMOS Operational Amplifier With Shutdown**

Source: [TI:SBOS513F](https://www.ti.com/lit/ds/symlink/opa320.pdf)

Evidence: manufacturer specifications; not project measurement. Review: primary_manufacturer_datasheet.

Possible insight: Datasheet SBOS513F (August 2010, revised December 2016), first pages and electrical characteristics read: gain-bandwidth product 20 MHz (unity gain); slew rate 10 V/us (G = +1); input voltage noise 7 nV/rtHz at 10 kHz and 2.8 uVpp (0.1-10 Hz); offset 150 uV maximum; single-supply range 1.8 V to 5.5 V; rail-to-rail I/O; quiescent current 1.45 mA; unity-gain stable. Shutdown pin exists only on the OPA320S / OPA2320S variants.

Boundary: Typical/headline values; test conditions, temperature limits and min/max columns were not transcribed. A 20 MHz GBP gives roughly 100 kHz closed-loop bandwidth at 200x gain in a single stage (derived, not a datasheet statement); phase shift, input capacitance, overload recovery and behaviour with the actual sensor impedance are not established.

Next check: Check the gain/bandwidth/phase budget of each amplifier stage in INS-01/INS-02/INS-17 against GBP = 20 MHz at the highest signal frequency used.

### R078

**TLV350x 4.5-ns, Rail-to-Rail, High-Speed Comparator in Microsize Packages**

Source: [TI:SBOS321E](https://www.ti.com/lit/ds/symlink/tlv3501.pdf)

Evidence: manufacturer specifications; not project measurement. Review: primary_manufacturer_datasheet.

Possible insight: Datasheet SBOS321E (March 2005, revised April 2016), first pages and switching characteristics read: propagation delay with dVIN = 100 mV and 20 mV overdrive is 4.5 ns typical, 6.4 ns maximum at 25 C, 7 ns maximum over -40 to +125 C; with 5 mV overdrive 7.5 ns typical, 10 ns maximum at 25 C, 12 ns maximum over temperature; propagation delay skew 0.5 ns typical; rise and fall time 1.5 ns; maximum toggle frequency 80 MHz (50 mV overdrive, VS = 5 V); supply 2.7 V to 5.5 V; rail-to-rail I/O, push-pull CMOS output; shutdown pin on TLV3501 only.

Boundary: Delay is overdrive dependent and 'not production tested' / ensured by characterization at 100 mV overdrive per the datasheet notes; delay at microvolt-to-millivolt overdrives is longer and not specified. Input offset, hysteresis (none read) and delay dispersion with slow or noisy inputs were not transcribed.

Next check: Use 4.5 ns typ / 7 ns max (20 mV overdrive) in timing budgets and state the actual overdrive at the comparator input wherever INS-01/INS-02/INS-17 quote a delay.

### R079

**TC4426A/TC4427A/TC4428A 1.5A Dual High-Speed Power MOSFET Drivers**

Source: [Microchip:DS20001423H](https://ww1.microchip.com/downloads/en/DeviceDoc/21422D.pdf)

Evidence: manufacturer specifications; not project measurement. Review: primary_full_text_third_party_mirror.

Possible insight: Microchip datasheet DS20001423H (Revision H, September 2013), read from a distributor-hosted copy: 'Wide Input Supply Voltage Operating Range: 4.5V to 18V'; absolute maximum supply voltage +22 V; peak output current 1.5 A (typical, VDD = 18 V); TC4427A is the dual non-inverting part. Pin function table (PDIP/MSOP/SOIC): 1 NC, 2 IN A, 3 GND, 4 IN B, 5 OUT B, 6 VDD, 7 OUT A, 8 NC (DFN adds an exposed pad). There is no enable, shutdown or tri-state pin and those words do not occur in the document; outputs are always driven.

Boundary: Microchip's own site refused automated fetches (HTTP 403), so the canonical_url given here was NOT itself opened and may not serve this document; the text was read from https://cdn.soselectronic.com/productdata/c2/f0/f85089a1/tc4426acoa.pdf (DS20001423H) and cross-checked against an older DS21423D (2003) copy with the same supply, peak-current and pinout statements. A later revision (DS20001423K, announced by a 2022 Microchip change notice as adding automotive qualification and package-drawing updates) was not read. Rise/fall times, output resistance, delay and power dissipation when driving a piezo/capacitive load at ultrasonic frequency were not transcribed.

Next check: Operator to open the current Microchip datasheet in a browser and correct canonical_url/revision; because there is no enable pin, any design needing a high-impedance (listen) state on the transducer must provide it outside the driver.

### R080

**Systems and methods for generating coherent matterwave beams**

Source: [US9502202B2](https://patents.google.com/patent/US9502202B2/en)

Evidence: patent proposal assigned to Lockheed Martin Corp. (filing 2011-12-28, pre-grant US20130169157A1 2013-07-04); not project measurement. Review: primary_abstract.

Possible insight: Charged-particle arrays (electrons/ions) can be phase-synchronized without changing kinetic energy (delta E_k = 0, delta lambda_dB = 0) using Aharonov-Bohm vector-potential (A) phase shifts in B = 0 regions (toroidal / superconducting enclosed-flux rings) combined with Kuramoto-type mutual-inductance oscillator locking for sub-nanometer patterning and additive atomic assembly.

Boundary: Applies strictly to charged particles (q != 0) threading topologically non-simply-connected flux enclosures; zero AB phase shift for neutral atoms (q = 0) or open-air simply-connected external spaces. Indexed abstract and technical overview reviewed; full granted claim text and flux-noise budgets not yet audited.

Next check: Pull full US9502202B2 granted specification to verify exact channel geometry, Kuramoto coupling hardware, and thermal/flux jitter tolerances.

### R081

**Aharonov-Bohm sensor**

Source: [US8389948B2](https://patents.google.com/patent/US8389948B2/en)

Evidence: patent proposal assigned to Lockheed Martin Corp.; not project measurement. Review: primary_abstract.

Possible insight: Split electron wave passing through a toroidal / field-free cage (B = 0, A != 0) converts external vector-potential perturbations into an interferometric phase readout without direct classical Lorentz force coupling.

Boundary: Charged interferometric matter wave in an evacuated field-free enclosure; indexed abstract reviewed only (no lab sensitivity or decoherence measurements verified).

Next check: Review full US8389948B2 specification alongside US9502202B2 to compare magnetic shielding / field-free cage construction.

### R082

**Realization of fractional Fermi seas**

Source: [arXiv:2602.17657](https://arxiv.org/abs/2602.17657)

Evidence: published third-party cold-atom experiment (1D caesium tubes, nK); not project measurement. Review: primary_abstract.

Possible insight: Integrable 1D gases in a tube array hold non-thermal states for seconds, and strongly interacting 1D atoms are single-file: a channel in that regime could emit atoms evenly with sub-shot-noise dosing (counted ink) and a designed flat-top momentum spread.

Boundary: About 7e4 atoms at a few nK; no beam or flux claim in the paper. Does not address electron-gas thermalisation in metals despite the shared 'Fermi sea' name. arXiv HTML read to about 40%; PRL full text not read; author list beyond first and senior authors unverified.

Next check: Read the full arXiv text; estimate the flux ceiling of single-file emission from a solid-state 1D guide (test T7 in the final-form paper).

### R083

**Sub-second volumetric 3D printing by synthesis of holographic light fields**

Source: [10.1038/s41586-026-10114-5](https://doi.org/10.1038/s41586-026-10114-5)

Evidence: published experimental report. Review: primary_abstract_and_article_front_matter.

Possible insight: DISH holographic volumetric printing holds 19 um resolution across 1 cm depth and prints millimetre-scale objects in 0.6 s, including in a fluid channel.

Boundary: Acrylate (and stated viscosity range) photopolymer demonstration; not a Replicator bench result and not a Gor'kov or wafer-drive result. Full methods/results beyond the abstract and front matter were not exhaustively re-read.

Next check: If Ultimate manufacturing is being written, compare DISH build volume, material set, and 19 um floor to the 10 um mesoscale keeper voxel in cad/ultimate-replicator/BOUNDS.md — under a #22/#65 lease, not in this task.

### R084

**All-optical programmable liquid crystal photonic circuits**

Source: [10.1117/1.AP.9.1.016006](https://doi.org/10.1117/1.AP.9.1.016006)

Evidence: published experimental report; Crossref author list may be incomplete. Review: primary_publication_abstract.

Possible insight: Focused-IR writing of nematic-isotropic domains in an LC cell yields a fabrication-free, ~100 ms redrawable library of waveguides, lenses, splitters, gratings, and all-optical logic gates.

Boundary: Crossref currently lists only Peter Ropač; a same-day Humar lab announcement describes the same Advanced Photonics paper, but additional coauthors were not confirmed from Crossref. Planar LC optics, not an acoustic/PZT substitute.

Next check: Confirm the full author list from the publisher PDF; do not fold into Ultimate CAD while #22/#65 hold the lease.

### R085

**Asymmetric multi-channel holography by cascaded plasmonic Janus metasurfaces**

Source: [10.1117/1.ap.8.5.056006](https://doi.org/10.1117/1.ap.8.5.056006)

Evidence: published experimental report. Review: primary_publication_abstract.

Possible insight: A fabricated triple-layer plasmonic Janus metasurface experimentally multiplexes propagation direction, phase, polarization, and wavelength for bidirectional NIR holographic encryption.

Boundary: Near-infrared plasmonic cascade, not a visible or acoustic chamber hologram. Abstract read; full methods not read.

Next check: Keep as an existence proof for multi-channel boundary holograms; do not import NIR plasmonic losses into Desktop optical budgets.

### R086

**Acousto-optic modulation using high-order optical modes in hybrid thin-film lithium niobate straight waveguides**

Source: [10.1364/ol.608786](https://doi.org/10.1364/ol.608786)

Evidence: published experimental report. Review: primary_publication_abstract.

Possible insight: Chalcogenide-loaded TFLN straight-waveguide AOMs were measured for TE00/TE10/TE20; TE00 reaches Vpi L = 0.93 V·cm at 15 dBm RF.

Boundary: Integrated on-chip AOM, not the 18 V PZT wafer ports. Abstract read; packing, insertion loss, and bandwidth not extracted from the full text.

Next check: Cross-check against existing TFLN lead R001 before any module model; do not retune Desktop piezo budgets from this number.

### R087

**Gigahertz quantum spin Hall effect in nanoelectromechanical phononic crystals**

Source: [10.1103/3gpm-mkyh](https://doi.org/10.1103/3gpm-mkyh)

Evidence: journal landing-page summary reports a realized GHz NEMS phononic QSHE device; full text not read this session (publisher 403). Review: primary_metadata_and_journal_landing_summary.

Possible insight: A chip-scale phononic crystal can host GHz quantum-spin-Hall-like helical edge transport, a possible later-rung on-chip mechanical-wave interconnect.

Boundary: Full paper not read (APS 403). Public secondary summaries mention AlN and microwave impedance microscopy near 1 GHz; those details are not treated as extracted from the paper itself. Not a 32-160 kHz chamber-drive result and does not retire M-REV-G-36PORT.

Next check: Read the PR Applied full text when accessible; do not enter 1 GHz or AlN into constants until that read.

### R088

**Bidirectional terahertz frequency conversion via structural resonances at a plasma time boundary**

Source: [10.1126/sciadv.aed2916](https://doi.org/10.1126/sciadv.aed2916)

Evidence: published experimental report. Review: primary_publication_abstract.

Possible insight: A laser-induced plasma can act as a Lorentzian time boundary that experimentally converts THz frequencies bidirectionally, not only as a unidirectional Drude shift.

Boundary: Ultrafast THz / laser-plasma experiment. Not a chamber acoustic drive law and not an 'antigravity plasma' result.

Next check: Pair with time-varying-photonics reviews if Ultimate documentation discusses time boundaries; do not alter Gor'kov or lift budgets.

### R089

**Acoustoplasmonic Metasurfaces: Bridging Light and Sound for Acoustic Wavefront Shaping**

Source: [10.1021/acsnano.5c20889](https://doi.org/10.1021/acsnano.5c20889)

Evidence: published perspective / outlook; not a device demonstration. Review: primary_publication_abstract.

Possible insight: A conceptual framework for transducer metasurfaces that convert electromagnetic energy into mechanical energy and for drawing parallels between EM and acoustic wavefront-shaping metasurfaces.

Boundary: The abstract explicitly calls the article a perspective and an outlook. It is not a measured light-to-sound wavefront-shaping module and must not be cited as lab-proven hardware.

Next check: Keep as background vocabulary only; do not enter into BOM or Ultimate cell CAD as a component.

### R090

**Self-Enhancing Sono-Inks Enable Deep-Penetrating Acoustic Volumetric Printing**

Source: [10.1126/science.adi1563](https://doi.org/10.1126/science.adi1563)

Evidence: published experimental report (Science 2023). Review: primary_indexed_abstract.

Possible insight: Demonstrates Deep-Penetrating Acoustic Volumetric Printing (DAVP): focused ultrasound triggers selective sonothermal polymerization in sono-inks inside optically opaque volumes and centimeter-deep barriers.

Boundary: Uses formulated viscoelastic sono-ink feedstock at MHz FUS frequencies rather than airborne solid bead docking in Desktop Rev F.

Next check: Evaluate sonothermal gel/ink threshold scaling relative to M-A2 in-chamber consolidation.

### R091

**Direct sound printing**

Source: [10.1038/s41467-022-29395-1](https://doi.org/10.1038/s41467-022-29395-1)

Evidence: published experimental report (Nature Communications 2022). Review: primary_indexed_abstract.

Possible insight: Demonstrates focused-ultrasound cavitation-driven sonochemical polymerization of thermoset resins and ceramics without light line-of-sight inside opaque chambers.

Boundary: Liquid resin + acoustic cavitation micro-reactors (MHz focused bowl), distinct from airborne 32-160 kHz Gor'kov assembly.

Next check: Track alongside R090 as experimental validation of field-addressed volumetric joining.

### R092

**One-Channel Time Reversal of Elastic Waves in a Chaotic 2D-Silicon Cavity**

Source: [10.1103/PhysRevLett.79.407](https://doi.org/10.1103/PhysRevLett.79.407)

Evidence: published experimental report (Physical Review Letters 1997). Review: primary_indexed_abstract.

Possible insight: Classic experimental proof that a chaotic silicon wafer cavity converts a single edge transducer into high-contrast diffraction-limited spatial-temporal focusing via reverberation and reciprocity.

Boundary: Pulsed broad-bandwidth transient focusing rather than low-parasitic CW steady-state trapping (cf. S-CC1 / INS-21).

Next check: Already used as theoretical precedent behind INS-05/INS-21 reverberant Borofloat plates and pulse_shocklet.c.

### R093

**Sound field reconstruction using acousto-optic tomography**

Source: [10.1121/1.3695394](https://doi.org/10.1121/1.3695394)

Evidence: published experimental report (JASA 2012). Review: primary_indexed_abstract.

Possible insight: Demonstrates non-invasive Radon reconstruction of airborne acoustic pressure fields from integrated refractive-index laser interferometry beams without inserting a microphone.

Boundary: Uses scanning LDV over many angles rather than fixed 24-ray SMI ring (where LM-1 tests sparse ray inversion).

Next check: Cross-check against LM-1 (#51) AC LightRead M_n estimation receipt.

### R094

**Random anti-lasing through coherent perfect absorption in a disordered medium**

Source: [10.1038/s41586-019-0971-3](https://doi.org/10.1038/s41586-019-0971-3)

Evidence: published experimental report (Nature 2019). Review: primary_indexed_abstract.

Possible insight: Demonstrates ~99.8% coherent perfect absorption inside a multi-scattering disordered microwave cavity by injecting the measured S-matrix zero-eigenmode wavefront.

Boundary: RF/microwave waveguide chamber onto an absorptive antenna target; proves disordered-cavity CPA principle used in INS-11 REMOVE law, not airborne bead debonding.

Next check: Cite in handbook matter-loop and README as experimental wave-physics basis for INS-11 S-matrix CPA drain.

### R095

**Massively degenerate coherent perfect absorber for arbitrary wavefronts**

Source: [10.1126/science.abq8103](https://doi.org/10.1126/science.abq8103)

Evidence: published experimental report (Science 2022). Review: primary_indexed_abstract.

Possible insight: Extends single-mode anti-lasing (R069/R094) to thousands of degenerate spatial modes inside a self-imaging cavity, enabling complete interferometric energy trapping of arbitrary dynamic fields.

Boundary: Optical cavity with thin absorber; establishes broad-mode CPA feasibility for horizon optical cavities.

Next check: Cite alongside R069/R094 for broad-mode interferometric energy sink physics.

### R096

**Deep physical neural networks trained with backpropagation**

Source: [10.1038/s41586-021-04223-6](https://doi.org/10.1038/s41586-021-04223-6)

Evidence: published experimental report (Nature 2022). Review: primary_indexed_abstract.

Possible insight: Demonstrates Physics-Aware Training across three physical wave/oscillating substrates—mechanical oscillating plate, optical SHG waveguide, and analog electronics—computing neural transformations directly in physics.

Boundary: Uses hybrid digital-twin gradient backward pass; confirms real titanium/mechanical plates and optical media can execute learned inverse maps.

Next check: Cite as primary lab validation bridging Cadence neural inverse solving to physical optical/mechanical substrates (U3).

### R097

**Experimentally realized in situ backpropagation for deep learning in photonic neural networks**

Source: [10.1126/science.ade8450](https://doi.org/10.1126/science.ade8450)

Evidence: published experimental report (Science 2023). Review: primary_indexed_abstract.

Possible insight: Implements reciprocal time-reversed / adjoint wave backpropagation physically inside an integrated silicon-photonic MZI mesh—the exact Hermitian-transpose adjoint physics used by Cadence.

Boundary: Integrated MZI chip rather than free-space Sb2S3 holographic core; proves physical reciprocity computes gradients via light.

Next check: Cite as experimental proof of physical reciprocal adjoint gradient computation.

### R098

**Machine learning without a processor: Emergent learning in a nonlinear analog network**

Source: [10.1073/pnas.2319718121](https://doi.org/10.1073/pnas.2319718121)

Evidence: published experimental report (PNAS 2024). Review: primary_indexed_abstract.

Possible insight: Experimental twin-network coupled-learning / Equilibrium Propagation hardware achieving supervised learning entirely through local analog physics with zero microprocessor.

Boundary: Nonlinear transistor/resistor twin network for classification; validates processor-free equilibrium learning assumed for U3 Card 3.

Next check: Pair with R066 (Scellier & Bengio theory) as the direct experimental hardware companion.

### R099

**A New Family of Ultralow Loss Reversible Phase-Change Materials for Photonic Integrated Circuits: Sb2S3 and Sb2Se3**

Source: [10.1002/adfm.202002447](https://doi.org/10.1002/adfm.202002447)

Evidence: published experimental report (Advanced Functional Materials 2020). Review: primary_indexed_abstract.

Possible insight: Demonstrates reversible non-volatile optical phase switching in Sb2S3 and Sb2Se3 with ultra-low absorption (<0.02 dB/um in telecom/NIR bands) and large index contrast (Delta n ~ 0.6-0.8).

Boundary: Silicon photonic waveguides and planar films; motivates non-volatile reciprocal optical weight storage in U3-WAVE-BRAIN Card 3.

Next check: Cite in U3 Card 3 optical PCM architecture row in evidence guide.

### R100

**Volume holographic storage and retrieval of digital data**

Source: [10.1126/science.265.5173.749](https://doi.org/10.1126/science.265.5173.749)

Evidence: published experimental report (Science 1994). Review: primary_indexed_abstract.

Possible insight: Demonstrates end-to-end digital volume holographic storage and fast optical page retrieval inside iron-doped lithium niobate (Fe:LiNbO3) crystals.

Boundary: Demonstrates 3D crystal holographic storage; commercial density up to 10^12 bits/cm3 cited in BOUNDS.md requires multiplexing scaling.

Next check: Cite in evidence guide & INS-36 as experimental backing for the Fe:LiNbO3 mesoscale equation keeper.

### R101

**A tweezer array with 6,100 highly coherent atomic qubits**

Source: [10.1038/s41586-025-09641-4](https://doi.org/10.1038/s41586-025-09641-4)

Evidence: published experimental report (Nature 2025). Review: primary_indexed_abstract.

Possible insight: Traps and maintains 6,100 individual neutral cesium atoms simultaneously using holographically sculpted ~12,000-site optical tweezer arrays in vacuum with long coherence and survival.

Boundary: Ultracold neutral-atom optical trapping in UHV; demonstrates massively parallel neutral-atom optical addressing (Rung R4 concept ceiling), not macroscopic solids or STP assembly.

Next check: Link in handbook evidence guide for Ultimate R4 optical atom-array trapping capacity.

### R102

**Continuous operation of a coherent 3,000-qubit system**

Source: [10.1038/s41586-025-09596-6](https://doi.org/10.1038/s41586-025-09596-6)

Evidence: published experimental report (Nature 2025; leading authors verified, full author list abbreviated). Review: primary_indexed_abstract.

Possible insight: Demonstrates continuous reloading and optical conveyor-belt replenishment of a >3,000 neutral-atom tweezer array without stopping operation.

Boundary: Neutral rubidium qubits in UHV optical conveyor; establishes continuous neutral-matter feedstock replenishment in optical traps (Ultimate R4).

Next check: Link alongside R101 in handbook evidence guide for continuous optical feedstock feeding.

### R103

**Cold welding of ultrathin gold nanowires**

Source: [10.1038/nnano.2010.4](https://doi.org/10.1038/nnano.2010.4)

Evidence: published experimental report (Nature Nanotechnology 2010). Review: primary_indexed_abstract.

Possible insight: Demonstrates room-temperature cold welding of single-crystalline gold nanowires under low mechanical contact pressure alone, forming nearly defect-free crystal lattice joints without heating.

Boundary: Clean-surface gold nanowires in vacuum TEM; motivates two-scale prefabricated crystalline brick + cold-seam joining (Rung R3 / U7).

Next check: Cite in handbook evidence guide for R3/U7 room-temperature lattice-seam joining.

### R104

**Decomposition of the time reversal operator: Detection and selective focusing on two scatterers**

Source: [10.1121/1.415393](https://doi.org/10.1121/1.415393)

Evidence: published experimental report (JASA 1996). Review: primary_indexed_abstract.

Possible insight: DORT method: diagonalizing a measured acoustic transfer/time-reversal operator produces eigenvectors that selectively focus onto individual scatterers even through inhomogeneous media.

Boundary: Selective linear array focusing onto resolved scatterers in water/inhomogeneous media; inverse Gor'kov lift on air-coupled plates stays SIMULATED/OPEN.

Next check: Cite alongside INS-32/INS-35 as the foundational experimental precedent for measuring M and selective focusing.

### R105

**On the Absolute Pressure Calibration of Condenser Microphones by the Reciprocity Method**

Source: [10.1121/1.1916371](https://doi.org/10.1121/1.1916371)

Evidence: published experimental report (JASA 1946). Review: primary_indexed_abstract.

Possible insight: Cross-laboratory reciprocity calibration (Bell Labs / NBS / Harvard) demonstrates absolute transducer calibration without a pre-calibrated reference probe.

Boundary: Free-field / coupler microphone calibration; Desktop extends reciprocity S=S^T to closed-chamber M_n = D_rx S D_tx self-calibration and convection fault alarm (INS-35).

Next check: Anchor INS-35 ||S - S^T|| calibration gate on OPH-T1.

### R106

**Broadband coherent perfect absorption by cavity-less waveguide mode engineering**

Source: [10.1038/srep43574](https://doi.org/10.1038/srep43574)

Evidence: published experimental report (Scientific Reports 2017). Review: primary_metadata_and_crossref.

Possible insight: Demonstrates acoustic Coherent Perfect Absorption (CPA) in an experimental airborne waveguide duct by interfering counter-propagating sound waves.

Boundary: Confirmed in an acoustic waveguide resonator rather than debonding dry solid joints; airborne bead debond kinetics stay OPEN.

Next check: Cite in INS-11 REMOVE documentation alongside R069/R094 optical CPA.

### R107

**Acoustophoretic contactless transport and handling of matter in air**

Source: [10.1073/pnas.1301860110](https://doi.org/10.1073/pnas.1301860110)

Evidence: published experimental report (PNAS 2013). Review: primary_indexed_abstract.

Possible insight: Demonstrates continuous contactless airborne acoustophoretic transport, planar transfer, droplet mixing, and reaction handling without touching containers.

Boundary: Planar stepped resonator/reflector geometry rather than a 240 mm closed borosilicate cylinder.

Next check: Reference in airborne transport/handling row of evidence guide.

### R108

**Holographic Imaging without the Wavelength Resolution Limit**

Source: [10.1103/PhysRevLett.45.554](https://doi.org/10.1103/PhysRevLett.45.554)

Evidence: published experimental report (Physical Review Letters 1980). Review: primary_metadata_and_crossref.

Possible insight: Experimental introduction of Nearfield Acoustic Holography (NAH), reconstructing sub-wavelength 3D acoustic sources and fields directly from boundary pressure measurements.

Boundary: Scanning microphone plane in nearfield; establishes standard boundary-to-bulk acoustic holography physics distinct from unverified OPH claims.

Next check: Cite in boundary-holography row of evidence guide.

### R109

**Language Models Can Rewrite Their Own Weights**

Source: [arXiv:2611.21885v2](https://arxiv.org/abs/2611.21885)

Evidence: preprint reporting computational experiments (arXiv:2611.21885v2, Nov 2026; not peer-reviewed). Review: primary_arxiv_abstract_and_metadata.

Possible insight: Demonstrates gradient-free weight self-rewriting where an open 27B VLM/LLM inspects graded practice-problem failures and edits its own parameters in a Python execution loop (+6.6 percentage points on unseen math across 8 sessions; >80% self-repair of severely corrupted weights without seeing the undamaged copy).

Boundary: Explicit scale threshold reported by the authors: self-rewriting emerges around ~27B parameters, whereas smaller 2B, 4B, and 9B models fail to propose useful edits or degrade/break themselves, and every accepted update requires an executable ground-truth practice verifier. Consequently, compact <60 kB MCU control images or ~10M-param Cadence/Prime world models cannot self-rewrite via tiny-net introspection alone and instead pair an external 27B+/frontier Architect surgeon with deterministic cached-FEM/physics verifier collars (INS-38).

Next check: Ground holo/weight_surgeon.py two-speed verifier-gated weight surgery architecture (INS-38) with monotonic ratchet against cached FEM and procedural 3D benchmarks.

### R110

**Midair Single-Sided Acoustic Levitation in High-Pressure Regions of Zero-Order Bessel Beams**

Source: [10.1103/pfkh-4x7j](https://doi.org/10.1103/pfkh-4x7j)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: First experimental 3D mid-air levitation inside the high-pressure core of a zero-order Bessel beam from a single-sided 16x16 phased array; working distance extended from 67 mm (7.9 lambda) to 397 mm (46.6 lambda, ~6x), with multi-particle, non-spherical-object and through-obstruction trapping.

Boundary: Single-sided open-beam geometry, not a closed reverberant chamber; demonstrated with EPS/aerogel-class light particles at 40 kHz.

Next check: Compare Bessel-core trap stiffness against our standing-wave wafer trap in the closed DURAN cylinder geometry.

### R111

**Electrostatics overcome acoustic collapse to assemble, adapt, and activate levitated matter**

Source: [10.1073/pnas.2516865122](https://doi.org/10.1073/pnas.2516865122)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Controlled electrostatic charging of levitated conductive particles overcomes acoustic collapse (scattering-driven clumping), producing tunable separated/collapsed/hybrid many-particle structures with in-situ charge switching; observes non-reciprocal chasing/rotating pairs.

Boundary: Requires conductive particles and charge control; opposite sign of our INS-31 static-bleed policy (q <= 0.2 pC) which treats charge as a hazard to be drained rather than a control knob.

Next check: Evaluate whether deliberate charge control could stabilize multi-bead spacing during M-A2 consolidation instead of only bleeding charge.

### R112

**Imaging-guided deep tissue in vivo sound printing**

Source: [10.1126/science.adt0293](https://doi.org/10.1126/science.adt0293)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Ultrasound imaging integrated with focused-ultrasound sound printing prints structures deep inside tissue in vivo with closed-loop imaging guidance; extends deep-penetration acoustic volumetric printing to live biological contexts.

Boundary: Bio-medical inks and MHz focused ultrasound; geometries and materials differ from air-bead chamber consolidation.

Next check: Track as the current flagship of sound-based volumetric fabrication (supersedes Kuang 2023 as most-cited demonstration context).

### R113

**Sonicated inks and focused-ultrasound writing enable deep-penetration acoustic volumetric printing**

Source: [10.1038/s41596-025-01258-1](https://doi.org/10.1038/s41596-025-01258-1)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Step-by-step peer-reviewed protocol for deep-penetrating acoustic volumetric printing (DAVP): ink formulation, FUS printer build, and printing procedures, from the original Science 2023 team.

Boundary: Protocol assumes optical-grade sono-inks and FUS hardware, not air-bead assembly.

Next check: Use as the reference protocol if/when a sono-printing validation rig is scoped for the chamber.

### R114

**The road ahead in materials and technologies for volumetric 3D printing**

Source: [10.1038/s41578-025-00785-3](https://doi.org/10.1038/s41578-025-00785-3)

Evidence: peer-reviewed review article. Review: primary_review_article.

Possible insight: Authoritative Nature Reviews Materials roadmap of volumetric 3D printing covering light-based and sound-based (direct sound printing, DAVP) modalities, with materials and scaling analysis.

Boundary: Review, not an experiment; acoustic methods are one chapter.

Next check: Cite as the current review anchor for the volumetric-printing cornerstone row.

### R115

**Large-scale airborne holographic acoustic tweezers for synthesizing acoustic fields and particle manipulation**

Source: [10.1016/j.ultras.2025.107810](https://doi.org/10.1016/j.ultras.2025.107810)

Evidence: published experimental report (abstract indexed). Review: primary_indexed_abstract.

Possible insight: Large-scale airborne holographic acoustic tweezer system synthesizing complex acoustic fields for multi-particle manipulation, explicitly benchmarking against 256-element planar-array systems.

Boundary: Journal (Ultrasonics, Elsevier) tier below Nat. Commun.; DOI unresolved this turn.

Next check: Resolve DOI; compare synthesized field complexity vs array element count against our 6+6 port wafer approach.

### R116

**Temporal acoustic point holography**

Source: [10.1145/3641519.3657443](https://doi.org/10.1145/3641519.3657443)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Time-division multiplexed acoustic holography (SIGGRAPH 2024) enabling high-speed updating of levitated-particle content; extends holographic acoustic tweezers into the temporal domain for mid-air displays and manipulation.

Boundary: Display-oriented; particle payloads remain light foam-class.

Next check: Note for Cadence update-rate budgets: temporal multiplexing as an alternative to spatial channel count.

### R117

**Omnidirectional and Multi-Material In Situ 3D Printing Using Acoustic Levitation**

Source: [10.1002/admt.202570049](https://doi.org/10.1002/admt.202570049)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Acoustic-levitation-based in-situ 3D printing that handles multiple materials omnidirectionally, combining trapping, transport and deposition in one field-addressed platform.

Boundary: Materials deposited are curable resins/pastes; resolution and throughput below ultimate-machine needs.

Next check: Review for assembly-sequence ideas for the M-A2 bead consolidation path.

### R118

**Wave-momentum shaping for moving objects in heterogeneous and dynamic media**

Source: [10.1038/s41567-024-02538-5](https://doi.org/10.1038/s41567-024-02538-5)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Measured scattering matrix used to control translation and rotation of a moving object inside a complex dynamic scattering medium (microwave experiment, Rotter group); modern experimental successor to DORT-style selective focusing, extended to moving targets.

Boundary: Microwave frequency regime; object control demonstrated in a disordered metallic cavity, not airborne acoustics in a glass cylinder.

Next check: Cite as the current experimental state of the art for S-matrix object control; compare protocol against our live ||S - S^T|| calibration (INS-35).

### R119

**Scattering matrices of two-dimensional complex acoustic media**

Source: [10.1038/s44384-025-00020-x](https://doi.org/10.1038/s44384-025-00020-x)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Systematic experimental/theoretical characterization of scattering matrices for 2D complex acoustic media; current acoustic-domain S-matrix reference relevant to boundary-to-interior focusing and CPA ports.

Boundary: 2D acoustic cavities at audible/ultrasonic frequencies; characterization methodology rather than a new focusing record.

Next check: Use as methodological reference when designing Rev F M(omega) measurement campaign.

### R120

**Self-Mixing Interferometer for Acoustic Measurements through Vibrometric Calibration**

Source: [10.3390/s24061777](https://doi.org/10.3390/s24061777)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Calibrated self-mixing interferometer measuring sound pressure levels in acoustic waveguides; quantitative, vibrometrically calibrated SMI acoustics updating the Bertling 2014 proof-of-principle.

Boundary: Waveguide SPL measurements rather than free-field 3D tomography; MDPI Sensors tier.

Next check: Cite alongside Bertling P030 as the quantitative-calibration precedent for LightRead.

### R121

**Observation of coherent perfect acoustic absorption at an exceptional point**

Source: [10.1103/slhy-f76q](https://doi.org/10.1103/slhy-f76q)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Experimental observation of coherent perfect acoustic absorption at an exceptional point (PRL 2025); airborne acoustics CPA with non-Hermitian exceptional-point physics, directly extending Meng 2017.

Boundary: Exceptional-point CPA is narrowband by construction; duct/waveguide geometry rather than a closed levitation chamber.

Next check: Cite as the current flagship acoustic-CPA experiment for the REMOVE/Dissolve row.

### R122

**Optical coherent perfect absorption and amplification in a time-varying medium**

Source: [10.1038/s41566-025-01833-8](https://doi.org/10.1038/s41566-025-01833-8)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Nature Photonics demonstration of coherent perfect absorption and amplification in a time-varying medium; links CPA to temporal photonic boundaries (gain/loss control via probe illumination protocol).

Boundary: Optical time-varying platform; not airborne acoustics.

Next check: Cite as bridge between CPA cornerstone and time-boundary cornerstone (R088); theoretical inspiration for time-modulated chamber boundaries.

### R123

**Coherent Perfect Absorption of Arbitrary Wavefronts at an Exceptional Point**

Source: [10.1103/PhysRevLett.133.173801](https://doi.org/10.1103/PhysRevLett.133.173801)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Extends massively degenerate CPA (Slobodkin Science 2022) to exceptional-point operation, absorbing arbitrary wavefronts with the EP-CPA eigenspectrum.

Boundary: Optical degenerate cavity; long-term horizon only.

Next check: Track as the successor record to R095 for arbitrary-wavefront absorption.

### R125

**Nondiffracting supertoroidal pulses and optical Karman vortex streets**

Source: [10.1038/s41467-024-48927-5](https://doi.org/10.1038/s41467-024-48927-5)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Generation of nondiffracting supertoroidal light pulses exhibiting Karman-vortex-street skyrmion dynamics; extends flying-doughnut physics to propagation-invariant, topologically richer pulses.

Boundary: Optical free-space pulses; coupling to matter inside a chamber unproven.

Next check: Track for toroidal spectroscopy design space (INS-33).

### R126

**Toroidal helical pulses**

Source: [10.1038/s42005-026-02699-0](https://doi.org/10.1038/s42005-026-02699-0)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: New family of toroidal helical pulses adding helicity to space-time nonseparable toroidal pulses; enlarges the structured-pulse library for toroidal/anapole coupling.

Boundary: Communications Physics tier; coupling-efficiency measurements in matter still open.

Next check: Background for broadband toroidal spectroscopy design.

### R127

**Non-radiating anapole state in dielectric nanostructures and metamaterials**

Source: [10.1088/1361-6463/adb590](https://doi.org/10.1088/1361-6463/adb590)

Evidence: peer-reviewed review article. Review: primary_review_article.

Possible insight: Current review of anapole dark states in dielectric metamaterials including experimental realizations and applications; refreshes the Miroshnichenko 2015 cornerstone with a decade of progress.

Boundary: Review article; no single new record experiment.

Next check: Cite as review anchor beside Miroshnichenko 2015 in the anapole row.

### R128

**Training of physical neural networks**

Source: [10.1038/s41586-025-09384-2](https://doi.org/10.1038/s41586-025-09384-2)

Evidence: peer-reviewed review/analysis article. Review: primary_review_article.

Possible insight: Nature review/analysis unifying physics-aware training, equilibrium propagation and in-situ backpropagation for training physical neural networks across optics, mechanics and analog electronics; the field-defining reference post-Wright-2022.

Boundary: Review/analysis tier; not a new hardware record.

Next check: Cite as the umbrella reference for the Cadence -> Card 3 physical-compute roadmap.

### R129

**Integrated photonic neural network with on-chip backpropagation training**

Source: [10.1038/s41586-026-10262-8](https://doi.org/10.1038/s41586-026-10262-8)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Fully integrated photonic deep neural network trained end-to-end with on-chip backpropagation (Nature 2026); direct successor to Pai Science 2023 with complete integration.

Boundary: Silicon photonics inference/training chip; wave-physics generality to acoustics remains our derivation.

Next check: Cite as the current flagship in-situ photonic backprop hardware.

### R130

**Single-chip photonic deep neural network with forward-only training**

Source: [10.1038/s41566-024-01567-z](https://doi.org/10.1038/s41566-024-01567-z)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Backpropagation-free forward-only in-situ training on a single photonic chip (92.5% accuracy demonstration); alternative training protocol when backward-wave injection is unavailable.

Boundary: Forward-only training trades gradient exactness for hardware simplicity.

Next check: Evaluate forward-only protocols as fallback for Card 3 if adjoint injection proves lossy.

### R131

**Training all-mechanical neural networks for task learning through in situ backpropagation**

Source: [10.1038/s41467-024-54849-z](https://doi.org/10.1038/s41467-024-54849-z)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Experimental in-situ backpropagation training of all-mechanical neural networks; extends the Wright 2022 mechanical-plate result into a systematic trainable-mechanics platform.

Boundary: Macroscale mechanical networks at audio frequencies; not our ultrasonic plate directly.

Next check: Cite as the mechanical-arm flagship for physical-wave computing.

### R132

**120 GOPS photonic tensor core in thin-film lithium niobate for inference and in situ training**

Source: [10.1038/s41467-024-53261-x](https://doi.org/10.1038/s41467-024-53261-x)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Thin-film lithium niobate photonic tensor core demonstrating 120 GOPS inference with in-situ training; links the TFLN modulator, keeper-memory material and compute cornerstones in one device family.

Boundary: Digital/tensor workload orientation; our use is field-synthesis rather than neural inference.

Next check: Cite as TFLN compute precedent bridging sections 2, 6 and 7.

### R133

**Photonic neuromorphic learning via generalized in situ physical gradient descent**

Source: [10.1038/s43588-026-01057-y](https://doi.org/10.1038/s43588-026-01057-y)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Generalized in-situ physical gradient descent (INSPIRE) demonstrated through scattering media and on meta-photonic circuits; training physical systems without full digital twins.

Boundary: Photonic platform; acoustic transfer unverified.

Next check: Read for training-protocol design space for Card 3.

### R134

**Deterministic quasi-continuous tuning of phase-change material integrated on a high-volume 300-mm silicon photonics platform**

Source: [10.1038/s44310-024-00009-6](https://doi.org/10.1038/s44310-024-00009-6)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Sb2S3 phase-change photonics demonstrated on a high-volume 300-mm silicon photonics platform with deterministic quasi-continuous (multilevel) tuning; manufacturability milestone beyond Delaney 2020.

Boundary: Platform demo; our analog-weight endurance/retention requirements still need validation.

Next check: Cite as the manufacturability upgrade for the Sb2S3 cornerstone row.

### R135

**Spatially-Controlled Planar Guided Crystallization of Low-Loss Phase Change Materials for Programmable Photonics**

Source: [10.1002/adma.202506609](https://doi.org/10.1002/adma.202506609)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Spatially controlled planar guided crystallization of Sb2S3 programming MZI phase arms; a write-technique milestone for low-loss programmable photonics.

Boundary: Device-level demonstration.

Next check: Track for U3 write-strategy options.

### R136

**Electrically Reconfigurable Plasmonic Metasurfaces Based on Phase-Change Materials Sb2S3**

Source: [10.1021/acs.nanolett.5c00929](https://doi.org/10.1021/acs.nanolett.5c00929)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Electrically reconfigurable plasmonic metasurfaces using Sb2S3; merges the phase-change-memory and reprogrammable-boundary cornerstones in a nonvolatile electrically addressed platform.

Boundary: Plasmonic (lossy) rather than all-dielectric metasurface.

Next check: Cite as PCM-metasurface convergence evidence for the U2/U3 boundary plate.

### R137

**Physical Foundation Models: Fixed hardware implementations of large-scale neural networks**

Source: [arXiv:2604.27911](https://arxiv.org/abs/2604.27911)

Evidence: preprint (arXiv:2604.27911; not peer-reviewed). Review: primary_arxiv_abstract_and_metadata.

Possible insight: arXiv proposal for physical foundation models: large-scale neural networks fixed directly in physical hardware; frames the long-term Replicator compute substrate ambition.

Boundary: Preprint, not peer-reviewed; architectural proposal rather than experiment.

Next check: Track as horizon framing from the McMahon/Wright group.

### R138

**A 3D nanoscale optical disk memory with petabit capacity**

Source: [10.1038/s41586-023-06980-y](https://doi.org/10.1038/s41586-023-06980-y)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Nature demonstration of petabit-capacity 3D nanoscale optical storage: 100-layer super-resolution recording with 54 nm spots and 70 nm track pitch, DVD-scale disc holding ~10,000 Blu-rays.

Boundary: Multilayer disk rather than a single photorefractive volume; write/read hardware is femtosecond-laser based.

Next check: Cite as the modern volumetric-storage density record beside Heanue 1994; supports INS-36 capacity scaling credibility.

### R139

**3D ultra-broadband optically dispersive microregions in lithium niobate**

Source: [10.1038/s41467-025-61317-9](https://doi.org/10.1038/s41467-025-61317-9)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Laser-written 3D optically dispersive microregions inside lithium niobate (Nature Communications 2025); modern LiNbO3 volume-photonics writing relevant to keeper-storage and TFLN boundary narratives.

Boundary: Dispersive microstructures rather than holographic page storage.

Next check: Cite as modern LiNbO3 volume-writing precedent in the keeper row.

### R140

**Holographic Storage for the Cloud: advances and challenges**

Source: [10.1145/3708993](https://doi.org/10.1145/3708993)

Evidence: peer-reviewed systems survey. Review: primary_review_article.

Possible insight: ACM Transactions on Storage account of Microsoft Research's holographic storage programme: highest-density rewritable holographic storage prototypes and systems analysis for cloud archival.

Boundary: Systems/engineering survey; photopolymer media rather than Fe:LiNbO3 crystals.

Next check: Cite to show holographic volume storage is an active, funded technology area in 2025.

### R141

**Trapping of single atoms in metasurface optical tweezer arrays**

Source: [10.1038/s41586-025-09961-5](https://doi.org/10.1038/s41586-025-09961-5)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Nature demonstration of single-atom trapping in metasurface-generated tweezer arrays with ~360,000 optical traps; metasurface optics replaces bulk objectives for atom-array generation.

Boundary: Ultrahigh vacuum, laser-cooled atoms; not ambient feedstock handling.

Next check: Cite as the metasurface-tweezer convergence record (links section 5 metasurfaces to section 8 atom arrays).

### R142

**AI-Enabled Parallel Assembly of Thousands of Defect-Free Neutral Atom Arrays**

Source: [10.1103/2ym8-vs82](https://doi.org/10.1103/2ym8-vs82)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: AI-driven parallel rearrangement producing defect-free atom arrays up to 2024 atoms in 3D; closes the assembly-defect bottleneck for large tweezer arrays.

Boundary: Quantum-computing context; defect-free assembly of atoms, not macroscopic bricks.

Next check: Cite as the assembly-quality record complementing Manetsch R101 scaling.

### R143

**On the mechanistic origin of nanoscale cold welding**

Source: [10.1016/j.mattod.2024.09.013](https://doi.org/10.1016/j.mattod.2024.09.013)

Evidence: published analysis (abstract indexed). Review: primary_indexed_abstract.

Possible insight: Materials Today analysis of the mechanistic origins of nanoscale cold welding; consolidates when and why room-temperature welding works, updating the Lu 2010 observation with mechanism-level understanding.

Boundary: Mechanistic review/analysis; DOI unresolved this turn.

Next check: Resolve DOI; cite as the mechanism reference for the cold-welding row.

### R144

**Nanoscale cold welding of glass**

Source: [10.1016/j.matt.2024.09.004](https://doi.org/10.1016/j.matt.2024.09.004)

Evidence: published experimental report (abstract indexed). Review: primary_indexed_abstract.

Possible insight: Room-temperature cold welding of amorphous silica nanospheres within seconds at nanoscale (sub-10 nm) resolution (Matter 2024); extends cold welding from metals to glass, matching our borosilicate/silica materials base.

Boundary: Silica nanospheres, not bulk structural seams; load-bearing capacity open.

Next check: Resolve DOI; evaluate glass cold welding as seam mechanism for glass-brick assembly variants.

### R145

**Facet-Dependent Cold Welding of Au Nanorods Revealed by Liquid Cell Transmission Electron Microscopy**

Source: [10.1002/advs.202412779](https://doi.org/10.1002/advs.202412779)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: In-situ liquid-cell TEM observation of facet-dependent cold welding of gold nanorods at room temperature; crystallographic-orientation control of weld quality.

Boundary: Gold nanorods in liquid cell; dry in-air seam welding remains our variant.

Next check: Cite for crystallographic-orientation requirements on the seam-joining specification.

### R146

**Structural reconfiguration of interacting multi-particle systems through parametric pumping**

Source: [10.1038/s41467-025-59631-3](https://doi.org/10.1038/s41467-025-59631-3)

Evidence: published experimental report (citation indexed). Review: primary_indexed_abstract.

Possible insight: Parametric pumping of acoustically levitated multi-particle systems drives controlled structural reconfiguration (Nature Communications 16, 4637); a field-driven reconfiguration mechanism complementary to electrostatics (R111).

Boundary: DOI unverified this turn (URL slug unresolved); levitated millimetre particles.

Next check: Resolve DOI; evaluate parametric pumping as a bead-lattice reconfiguration tool for M-A2.

### R147

**Reconfigurable dynamic acoustic holography with acoustically transparent and programmable metamaterial**

Source: [10.1038/s41467-025-64154-y](https://doi.org/10.1038/s41467-025-64154-y)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Programmable metamaterial enables reconfigurable DYNAMIC acoustic holography through an acoustically transparent panel (Nature Communications 2025); moves acoustic holograms from fixed printed plates (Melde 2016) toward electronically rewritable field plates.

Boundary: Metamaterial panel bandwidth and efficiency vs direct phased-array drive unquantified for our geometry.

Next check: Evaluate as a possible dynamic-boundary shortcut between fixed Melde plates and full phased arrays.

### R148

**Acoustic holographic assembly of cell-dense tissue constructs**

Source: [10.1088/1758-5090/add49e](https://doi.org/10.1088/1758-5090/add49e)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Melde-group follow-up to the 2023 Science Advances one-step assembly paper: acoustic holographic assembly (AHA) of cell-dense volumetric tissue constructs in culture media.

Boundary: Biofabrication context (hydrogels, cells); forces and media differ from dry bead consolidation.

Next check: Cite as the continuation record showing one-step volumetric acoustic assembly is an active, extending line.

### R149

**Acoustics in additive manufacturing: A path toward contactless, scalable, and high-precision manufacturing**

Source: [10.1063/5.0271688](https://doi.org/10.1063/5.0271688)

Evidence: peer-reviewed review article. Review: primary_review_article.

Possible insight: Applied Physics Reviews 2025 roadmap of acoustics in additive manufacturing: contactless patterning, holographic assembly, and scaling analysis toward true 3D volumetric acoustic manufacturing.

Boundary: Review tier.

Next check: Cite as the current review anchor for the acoustic-AM claim on deck slide 4.

### R150

**Shaping Matter with Acoustic Waves: From Particles to Functional Structures**

Source: [10.1002/adfm.76673](https://doi.org/10.1002/adfm.76673)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Acoustically assisted volumetric 3D printer directing stainless-steel microspheres into functional structures (Advanced Functional Materials 2026); dense-metal particle shaping, not just foam/cells.

Boundary: Wiley short-DOI form verified via doi.org resolution; final citation coordinates should be re-checked against the published version.

Next check: Cite as dense-particle acoustic shaping precedent bridging TinyLev/Xie and assembly.

### R151

**Single-exposure holographic 3D printing via inverse-designed phase masks**

Source: [10.1126/sciadv.aec3536](https://doi.org/10.1126/sciadv.aec3536)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Single-exposure holographic volumetric 3D printing: an inverse-designed phase mask delivers the entire 3D optical dose in one step, millimetre-scale parts (Science Advances 2026); complements DISH (R083) as a static-mask single-shot route.

Boundary: Static mask = one geometry per mask; DISH rotates views dynamically.

Next check: Cite beside R083 in the lock-with-light row.

### R152

**Single-View Holographic Volumetric 3D Printing with Coupled Differentiable Wave-Optical and Photochemical Optimization**

Source: [arXiv:2601.16330](https://arxiv.org/abs/2601.16330)

Evidence: preprint (arXiv:2601.16330; not peer-reviewed). Review: primary_arxiv_abstract_and_metadata.

Possible insight: Single-view (static, no rotation) holographic volumetric printing optimized by coupled differentiable wave-optics + photochemistry; directly aligned with our holo-eq differentiable compiler approach.

Boundary: arXiv preprint, not peer-reviewed.

Next check: Track; if published, cite as the differentiable-compiler-aligned volumetric printing method.

### R153

**Comparing acoustic and optical forces for biomedical research**

Source: [10.1038/s42254-020-0215-3](https://doi.org/10.1038/s42254-020-0215-3)

Evidence: peer-reviewed technical review. Review: primary_review_article.

Possible insight: The canonical force-per-watt comparison (Nature Reviews Physics 2, 480-491): force scales as P/c, so in principle acoustics beats optics by the c_light/c_sound ratio ~10^5, BUT with an explicit caveat that focal-volume mismatch reduces the practical advantage.

Boundary: Deck claim '~10^5-10^6x stronger force per watt' should be stated as 'up to ~10^5x in principle (momentum = power/phase velocity), less in practice due to focal-volume mismatch' to stay citation-honest.

Next check: Use as THE citation for the deck slide 4 force claim; adjust wording to the honest 'up to ~10^5 in principle' form.

### R154

**Quantification of Acoustic Radiation Forces on Solid Objects in Fluid**

Source: [10.1103/PhysRevApplied.12.044076](https://doi.org/10.1103/PhysRevApplied.12.044076)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Experimental quantification of acoustic radiation forces on solid objects; states acoustic radiation forces are orders of magnitude larger than optical counterparts.

Boundary: Fluid-immersed solid spheres; not mid-air assembly.

Next check: Supporting experimental citation for the acoustic-force advantage.

### R155

**Precise position feedback control of acoustically levitating objects by event-based vision**

Source: [10.1016/j.jsv.2026.120040](https://doi.org/10.1016/j.jsv.2026.120040)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Closed-loop position feedback control of acoustically levitated objects using event-based vision (Journal of Sound and Vibration 2026); demonstrates precise stabilized levitation control with quantified vibration reduction.

Boundary: Vision-based feedback, not our optical SMI readout; control-loop architecture transferable.

Next check: Cite as the closed-loop-levitation control precedent for the deck 'close the loop' claim and LM-1.

### R156

**Contactless continuous guidance of matter in its main states using curved elongated Bessel-like acoustic fields**

Source: [10.1073/pnas.2614959123](https://doi.org/10.1073/pnas.2614959123)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: PNAS 2026: elongated Bessel-like acoustic fields (EBAFs) form reconfigurable mid-air conduits ('tubes without walls') that CONTINUOUSLY transport solids, liquids, aerosols, gases and even electrical discharge along programmable 3D trajectories (256 transducers, 40 kHz, ~50 W per 8 cm module). Co-authored by Marzo. Solves the bulk/streamed-matter transport limitation of particle-by-particle holograms.

Boundary: 8 cm single module demonstrated; scaling, field uniformity and in-chamber integration open; transport guide rather than a trap.

Next check: Cite as the feedstock-streaming cornerstone for the deck 'suspended/streamed matter' narrative and the chamber feed/reclaim path; evaluate EBAF modules for Desktop feedstock injection.

### R157

**Electric plasma guided with ultrasonic fields**

Source: [10.1126/sciadv.adp0686](https://doi.org/10.1126/sciadv.adp0686)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Science Advances 2025: ultrasonic fields guide electric plasma discharges along controlled routes; extends acoustic guidance to ionized matter/energy delivery.

Boundary: Plasma guidance niche; not a materials-assembly mechanism per se.

Next check: Background for energy-delivery and REMOVE-adjacent discussions.

### R158

**Inhibited Spontaneous Emission in Solid-State Physics and Electronics**

Source: [10.1103/physrevlett.58.2059](https://doi.org/10.1103/physrevlett.58.2059)

Evidence: bibliographic record confirmed; abstract not indexed, content summarised from prior literature knowledge, not re-read in this pass. Review: primary_metadata_only.

Possible insight: Founding proposal of the photonic band gap: a periodic dielectric can forbid light in a frequency band and so suppress spontaneous emission. Origin of the crystal-design vocabulary (lattice constant, index contrast, band gap) reused for sound.

Boundary: Theory paper; no fabrication route for our scale.

Next check: Cite as provenance in the handbook crystals guide only.

### R159

**Strong localization of photons in certain disordered dielectric superlattices**

Source: [10.1103/physrevlett.58.2486](https://doi.org/10.1103/physrevlett.58.2486)

Evidence: bibliographic record confirmed; abstract not indexed, content summarised from prior literature knowledge, not re-read in this pass. Review: primary_metadata_only.

Possible insight: Companion founding paper: disorder plus periodicity localises light. Basis for the defect-tolerance column of the crystal trade matrix (disorder closes or smears gaps).

Boundary: Theory.

Next check: Handbook provenance only.

### R160

**Acoustic band structure of periodic elastic composites**

Source: [10.1103/physrevlett.71.2022](https://doi.org/10.1103/physrevlett.71.2022)

Evidence: bibliographic record confirmed; abstract not indexed, content summarised from prior literature knowledge, not re-read in this pass. Review: primary_metadata_only.

Possible insight: First full acoustic band-structure calculation for periodic elastic composites (phononic crystals). Establishes that elastic/acoustic stop bands follow from impedance contrast and lattice constant a ~ lambda/2.

Boundary: Theory; solid-solid composites.

Next check: Handbook provenance for the phononic-crystal definition; fills the acoustics guide "source not yet registered" gap.

### R161

**Sound attenuation by sculpture**

Source: [10.1038/378241a0](https://doi.org/10.1038/378241a0)

Evidence: bibliographic record confirmed; abstract not indexed, content summarised from prior literature knowledge, not re-read in this pass. Review: primary_metadata_only.

Possible insight: First acoustic measurement of a sonic-crystal stop band (a lattice of steel cylinders in air, a sculpture). Shows the Bragg gap sits where the lattice constant is about half the wavelength, and that a finite few-row slab already attenuates.

Boundary: Audio frequencies in air; centimetre lattice.

Next check: Use as the documented anchor for "a regular lattice is a filter" (acoustics guide).

### R162

**Locally Resonant Sonic Materials**

Source: [10.1126/science.289.5485.1734](https://doi.org/10.1126/science.289.5485.1734)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Locally resonant sonic crystals open gaps with a lattice constant two orders of magnitude below the wavelength (coated heavy cores). The only phononic route to sub-wavelength isolation at 32 kHz in water (lambda 46 mm), but each gap is narrow, which conflicts with a five-tone comb (Bode-Fano).

Boundary: Low-kHz audio; narrow resonant gaps; soft coatings are lossy and creep.

Next check: Keep as the reference for why CRYSTAL-1 rejects resonant isolators in multi-tone paths.

### R163

**Controlling sound with acoustic metamaterials**

Source: [10.1038/natrevmats.2016.1](https://doi.org/10.1038/natrevmats.2016.1)

Evidence: peer-reviewed review article. Review: primary_metadata_only.

Possible insight: Review of acoustic metamaterials: negative/zero index, lenses, holograms, absorbers, topological sound. Map of the design space the CRYSTAL-1 matrix ranks.

Boundary: Review; no new data.

Next check: Handbook further-reading link.

### R164

**Systematic design of phononic band–gap materials and structures by topology optimization**

Source: [10.1098/rsta.2003.1177](https://doi.org/10.1098/rsta.2003.1177)

Evidence: bibliographic record confirmed; abstract not indexed, content summarised from prior literature knowledge, not re-read in this pass. Review: primary_metadata_only.

Possible insight: Topology optimisation as a systematic route to phononic band-gap materials and structures. Method reference for any future inverse-designed printable plate (RG-1 follow-on, PX-1 cell).

Boundary: Numerical design method.

Next check: Method citation if SIM inverse-designs a cell.

### R165

**Gradient-index phononic crystals**

Source: [10.1103/physrevb.79.094302](https://doi.org/10.1103/physrevb.79.094302)

Evidence: bibliographic record confirmed; abstract not indexed, content summarised from prior literature knowledge, not re-read in this pass. Review: primary_metadata_only.

Possible insight: Gradient-index phononic crystal: grading fill fraction across the lattice gives a refractive-index profile that focuses sound below the first gap. The GRIN option in the CRYSTAL-1 matrix.

Boundary: Solid-state / MHz design; effective index contrast is modest.

Next check: Background for the GRIN-plate verdict (weak phase at 32 kHz in a 240 mm water cavity).

### R166

**3D underwater acoustic Luneburg lens based on gradient face-centered-cubic phononic crystals**

Source: [10.1063/5.0145179](https://doi.org/10.1063/5.0145179)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: 3D underwater acoustic Luneburg lens built from gradient face-centred-cubic phononic crystals, 3D printed in photosensitive resin; omnidirectional underwater imaging measured from 30 to 38 kHz. Proves a resin-printed 3D phononic GRIN lens works in water at our lowest comb tone.

Boundary: Free-field lens, narrow 30-38 kHz band; not a closed resonant cavity; lens size large relative to our 240 mm chamber.

Next check: If a GRIN element is ever revisited, start from this lattice and check band coverage to 160 kHz (it will not cover it).

### R167

**Underwater double vortex generation using 3D printed acoustic lens and field multiplexing**

Source: [10.1063/5.0201781](https://doi.org/10.1063/5.0201781)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: A single 3D-printed lens in water generates a double acoustic vortex with selectable focusing, checked by FEM and underwater measurement. Evidence that printed passive elements shape underwater fields without arrays.

Boundary: Single design field per lens; free field, not a resonant cavity.

Next check: Background for printed field shaping; note #100 retired axisymmetric inserts in our cavity.

### R168

**Design of multi-frequency acoustic kinoforms**

Source: [10.1063/1.5004040](https://doi.org/10.1063/1.5004040)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Multi-frequency acoustic kinoforms: one printed plate encodes different fields at different drive frequencies (designed by random downhill binary search; measured). Matches our harmonic comb: one passive plate, five tone-addressed fields.

Boundary: Single-element source, free field, single target plane per tone.

Next check: Only revisit after #100: needs a non-axisymmetric design space and a cavity-aware model.

### R169

**Metamaterial bricks and quantization of meta-surfaces**

Source: [10.1038/ncomms14608](https://doi.org/10.1038/ncomms14608)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Metamaterial bricks: pre-manufactured 3D units each encoding a quantised phase delay assemble into meta-surfaces for focusing, steering and single-sided airborne levitation (3-4 bit phase). A lattice-quantised phase surface; the reusable-brick idea suits a self-upgrading machine.

Boundary: Airborne 40 kHz class; static once assembled.

Next check: Background; if passive surfaces return, use bricks on a pitch below lambda/2 of the top tone.

### R170

**Multi-frequency acoustic hologram generation with a physics-enhanced deep neural network**

Source: [10.1016/j.ultras.2023.106970](https://doi.org/10.1016/j.ultras.2023.106970)

Evidence: bibliographic record confirmed; results unread. Review: primary_metadata_only.

Possible insight: Physics-enhanced deep network generates multi-frequency acoustic holograms. Possible fast designer if multi-tone passive plates are revisited.

Boundary: Design method; results unread.

Next check: Read only if B-1 kinoform work restarts.

### R171

**Acoustic topological insulator and robust one-way sound transport**

Source: [10.1038/nphys3867](https://doi.org/10.1038/nphys3867)

Evidence: bibliographic record confirmed; abstract not indexed, content summarised from prior literature knowledge, not re-read in this pass. Review: primary_metadata_only.

Possible insight: Acoustic topological insulator with robust one-way edge transport around defects and corners. Route for defect-tolerant sound routing inside future boundary tiles.

Boundary: Airborne kHz sonic crystal; needs many cells (large) and narrow band.

Next check: Rung-2+ background (Ultimate aperture routing).

### R172

**Observation of topological valley transport of sound in sonic crystals**

Source: [10.1038/nphys3999](https://doi.org/10.1038/nphys3999)

Evidence: bibliographic record confirmed; abstract not indexed, content summarised from prior literature knowledge, not re-read in this pass. Review: primary_metadata_only.

Possible insight: Valley-Hall topological transport of sound in sonic crystals: robust edge channels from simple broken-symmetry rod lattices, no active parts.

Boundary: Narrow band; many cells.

Next check: Rung-2+ background.

### R173

**On-chip topological phononic crystal acoustic waveguide based on lithium niobate thin films**

Source: [10.1063/5.0190058](https://doi.org/10.1063/5.0190058)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: On-chip topological phononic-crystal waveguide in thin-film lithium niobate (C3v symmetry breaking) above 430 MHz with an SH0 transceiver; fabricated and measured. Shows topological phononics is now a foundry-chip technology.

Boundary: 430 MHz, cleanroom thin-film LN.

Next check: Rung-3 background: buy, do not make.

### R174

**A novel 3D-printed magnesium alloy phononic crystal with broadband bandgap**

Source: [10.1063/5.0135770](https://doi.org/10.1063/5.0135770)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: 3D-printed magnesium-alloy phononic crystal with embedded high-density resonators; band gaps tuned by resonator mass and geometry; experimentally verified. Evidence that metal additive manufacturing makes working phononic isolators.

Boundary: Local-resonance gaps (narrow); frequency range not read.

Next check: PX-1 alternative build route if machined steel is not used.

### R175

**3D-printed phononic crystal filters for second harmonics separation in nonlinear ultrasonic non-destructive testing**

Source: [10.1016/j.ultras.2025.107720](https://doi.org/10.1016/j.ultras.2025.107720)

Evidence: bibliographic record confirmed; results unread. Review: primary_metadata_only.

Possible insight: 3D-printed phononic crystal filters separating second harmonics in nonlinear ultrasonic testing. Printed phononic filters are in use in ultrasonic instrumentation.

Boundary: Results unread; NDT frequencies.

Next check: Read if HAPTIC ever needs a passive harmonic filter (our comb tones are themselves harmonics, so likely not).

### R176

**Response of Ribbed Panels to Reverberant Acoustic Fields**

Source: [10.1121/1.1918200](https://doi.org/10.1121/1.1918200)

Evidence: published experimental report (statistical analysis with measurement context). Review: primary_indexed_abstract.

Possible insight: Ribs on a panel raise its acoustic radiation resistance: periodic stiffeners scatter subsonic bending waves into radiating wavenumbers. Documented basis for RG-1, the back-face scatterer lattice that could lift the 1 mm wafer radiation efficiency in water (all comb tones are below its 221 kHz coincidence).

Boundary: Air-loaded panels, reverberant excitation; our case is a water-loaded, point-driven plate in a resonant duct.

Next check: SIM screen RG-1 (periodic vs random dots vs 2 mm wafer) before any bonding.

### R177

**On the control of the first Bragg band gap in periodic continuously corrugated beam for flexural vibration**

Source: [10.1016/j.jsv.2019.01.029](https://doi.org/10.1016/j.jsv.2019.01.029)

Evidence: bibliographic record confirmed; results unread. Review: primary_metadata_only.

Possible insight: Control of the first Bragg band gap for flexural waves in periodically corrugated beams. Used for the RG-1 caution: a scatterer lattice on the wafer must not open a flexural gap at a comb tone.

Boundary: Beams, not plates; results unread.

Next check: Check RG-1 dot lattice band structure in SIM.

### R178

**Ultracoherent nanomechanical resonators via soft clamping and dissipation dilution**

Source: [10.1038/nnano.2017.101](https://doi.org/10.1038/nnano.2017.101)

Evidence: bibliographic record confirmed; abstract not indexed, content summarised from prior literature knowledge, not re-read in this pass. Review: primary_metadata_only.

Possible insight: Soft clamping: a phononic-crystal frame isolates a membrane mode from its rigid support and raises Q by orders of magnitude. The statically-rigid, dynamically-isolating principle behind PX-1.

Boundary: Nanomechanical membranes, MHz.

Next check: Cite as the principle for PX-1; our FEM already shows the O-ring gland acts as a free edge (field corr 0.9998), so wafer soft clamping is not needed.

### R179

**Highly parallel acoustic assembly of microparticles into well-ordered colloidal crystallites**

Source: [10.1039/c5sm02348c](https://doi.org/10.1039/c5sm02348c)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Acoustic standing waves assemble microparticles into well-ordered crystallites in parallel, with quantitative simulation of the emergent structure. Evidence that sound can produce local crystalline order, not only concentration.

Boundary: Microparticles at MHz in microfluidics, not sub-micron photonic spheres at 32-160 kHz.

Next check: Rung-2 background for acoustic + colloid ordering.

### R180

**Regulating two-dimensional colloidal crystal assembly through contactless acoustic annealing**

Source: [10.1063/5.0185692](https://doi.org/10.1063/5.0185692)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Acoustic waves excited from the air side anneal polystyrene-nanosphere 2D colloidal crystals at an interface: larger domains, fewer defects; frequency, amplitude and waveform studied. The most direct lab route for the Replicator to improve a photonic colloidal crystal using sound alone.

Boundary: Monolayer at an air-water interface; mechanism is surface agitation, not radiation-force placement; our frequencies not yet matched to theirs.

Next check: Rung-2 gate experiment design: read full text for frequency/amplitude window.

### R181

**Large-scale ordering of nanoparticles using viscoelastic shear processing**

Source: [10.1038/ncomms11661](https://doi.org/10.1038/ncomms11661)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Bending-induced oscillatory shear orders sub-micron polymer nanoparticle stacks roll-to-roll into large-area elastomeric photonic crystals. Scalable non-fab opal route.

Boundary: Polymer core-shell particles; roll-to-roll line.

Next check: Rung-2 alternative to acoustic annealing.

### R182

**Photonic crystals with rainbow colors by centrifugation-assisted assembly of colloidal lignin nanoparticles**

Source: [10.1038/s41467-023-38819-5](https://doi.org/10.1038/s41467-023-38819-5)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Centrifugation-assisted assembly makes photonic crystals with rainbow structural colour from colloidal lignin nanoparticles. A low-cost, bio-sourced colloid route.

Boundary: Specific particle chemistry.

Next check: Rung-2 background.

### R183

**Large-scale synthesis of a silicon photonic crystal with a complete three-dimensional bandgap near 1.5 micrometres**

Source: [10.1038/35013024](https://doi.org/10.1038/35013024)

Evidence: bibliographic record confirmed; abstract not indexed, content summarised from prior literature knowledge, not re-read in this pass. Review: primary_metadata_only.

Possible insight: Silicon inverse opal with a complete 3D photonic band gap near 1.5 micrometres, made by infiltrating a silica colloidal template with silicon. Shows a complete 3D gap needs very high index contrast; titania/polymer opals give only stop bands.

Boundary: Near-IR; CVD silicon infiltration.

Next check: Use for the "complete gap needs high index" row; Replicator Rung 2 targets stop bands only.

### R184

**Fabrication of photonic crystals for the visible spectrum by holographic lithography**

Source: [10.1038/35003523](https://doi.org/10.1038/35003523)

Evidence: bibliographic record confirmed; abstract not indexed, content summarised from prior literature knowledge, not re-read in this pass. Review: primary_metadata_only.

Possible insight: Holographic (multi-beam interference) lithography writes 3D photonic crystals for the visible in photoresist. The holographic route in the matrix.

Boundary: Needs a coherent high-power laser (Class 3B/4) and photoresist processing.

Next check: Rung 2+: incompatible with the Class-1-by-construction rule until an enclosed optical module exists.

### R185

**Design and fabrication of photonic crystal structures by single pulse laser interference lithography**

Source: [10.1016/j.optlastec.2024.111951](https://doi.org/10.1016/j.optlastec.2024.111951)

Evidence: bibliographic record confirmed; results unread. Review: primary_metadata_only.

Possible insight: Single-pulse laser interference lithography designs and fabricates photonic crystal structures. Recent evidence that interference lithography is a one-shot patterning step.

Boundary: Results unread; pulsed laser.

Next check: Read if a holographic photonic module is scoped.

### R186

**Imprint Lithography with 25-Nanometer Resolution**

Source: [10.1126/science.272.5258.85](https://doi.org/10.1126/science.272.5258.85)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Nanoimprint lithography: compression moulding of a resist with 25 nm features and 70 nm period. Basis of the bought-master + imprint route for photonic layers.

Boundary: Needs a master and pattern transfer.

Next check: Rung-2 route for 2D photonic slabs and gratings (bought master).

### R187

**Large-area silicon photonic crystal supporting bound states in the continuum and optical sensing formed by nanoimprint lithography**

Source: [10.1039/d3na00001j](https://doi.org/10.1039/d3na00001j)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: Large-area silicon photonic-crystal slabs made by nanoimprint support quasi-bound states in the continuum; measured Q 136 and sensitivity 1703 nm/RIU. Large-area photonic crystals from imprint, not e-beam.

Boundary: Silicon etch after imprint.

Next check: Rung-2 evidence for imprint-made photonic sensors.

### R188

**Optomechanical crystals**

Source: [10.1038/nature08524](https://doi.org/10.1038/nature08524)

Evidence: bibliographic record confirmed; abstract not indexed, content summarised from prior literature knowledge, not re-read in this pass. Review: primary_metadata_only.

Possible insight: Optomechanical crystals: one patterned silicon nanobeam confines a 1.5 micrometre optical mode and a few-GHz mechanical mode in the same defect, coupling light and sound. Foundational phoxonic device.

Boundary: GHz phonons, cleanroom silicon.

Next check: Rung-3 background.

### R189

**Simultaneous localization of photons and phonons in two-dimensional periodic structures**

Source: [10.1063/1.2216885](https://doi.org/10.1063/1.2216885)

Evidence: published theoretical/design analysis (no experiment). Review: primary_indexed_abstract.

Possible insight: Simultaneous photonic and phononic band gaps and co-localised defect modes in one 2D periodic structure (theory). Defines a phoxonic crystal: one lattice constant serves both waves only when both wavelengths are similar, which puts the phonons at GHz.

Boundary: Theory.

Next check: Use for the scale argument: no phoxonic crystal exists at 32-160 kHz.

### R190

**Two-Dimensional Phononic-Photonic Band Gap Optomechanical Crystal Cavity**

Source: [10.1103/physrevlett.112.153603](https://doi.org/10.1103/physrevlett.112.153603)

Evidence: bibliographic record confirmed; abstract not indexed, content summarised from prior literature knowledge, not re-read in this pass. Review: primary_metadata_only.

Possible insight: 2D optomechanical crystal cavity with simultaneous phononic and photonic band gaps. Planar phoxonic slab precedent.

Boundary: GHz, cleanroom silicon.

Next check: Rung-3 background.

### R191

**Two-dimensional optomechanical crystal cavity with high quantum cooperativity**

Source: [10.1038/s41467-020-17182-9](https://doi.org/10.1038/s41467-020-17182-9)

Evidence: published experimental report. Review: primary_indexed_abstract.

Possible insight: 2D optomechanical crystal with a phononic band-gap shield reaches quantum cooperativity above 1 under continuous optical driving, removing heat through modes outside the gap. The phononic shield trades isolation against thermal anchoring.

Boundary: Millikelvin, GHz.

Next check: Rung-3 background.

### R192

**Lithium niobate piezo-optomechanical crystals**

Source: [10.1364/optica.6.000845](https://doi.org/10.1364/optica.6.000845)

Evidence: bibliographic record confirmed; abstract not indexed, content summarised from prior literature knowledge, not re-read in this pass. Review: primary_metadata_only.

Possible insight: Lithium-niobate piezo-optomechanical crystals couple microwave, mechanical and optical modes on one chip. Piezoelectric phoxonic platform.

Boundary: GHz, cleanroom LN.

Next check: Rung-3 background: buy-in only.

### R193

**Design of a release-free piezo-optomechanical quantum transducer**

Source: [10.1063/5.0246075](https://doi.org/10.1063/5.0246075)

Evidence: published theoretical/design analysis (no experiment). Review: primary_indexed_abstract.

Possible insight: Design of a release-free (non-suspended) piezo-optomechanical transducer: LN electromechanical crystals plus silicon optomechanical crystals on sapphire, using high-wavevector surface-confined mechanical modes. A non-suspended design eases fabrication and thermal anchoring.

Boundary: Design and simulation only; quantum transduction target.

Next check: Watch for a measured follow-up before citing as experiment.

### R194

**Coexisting dual phononic and photonic band gaps in inverse opal phoxonic crystals**

Source: [10.1016/j.physleta.2025.131225](https://doi.org/10.1016/j.physleta.2025.131225)

Evidence: bibliographic record confirmed; results unread (likely numerical). Review: primary_metadata_only.

Possible insight: Inverse-opal phoxonic crystals with coexisting phononic and photonic gaps. Possible colloid-templated phoxonic route if a measured paper follows.

Boundary: Results unread; probably computational.

Next check: Lookup only.

### R195

**Angle-multiplexed storage of 5000 holograms in lithium niobate**

Source: [10.1364/OL.18.000915](https://doi.org/10.1364/OL.18.000915)

Evidence: bibliographic record confirmed; measured demonstration (standard result, not re-read). Review: primary_metadata_only.

Possible insight: Angle multiplexing in Fe:LiNbO3: one reference-beam angle per page, thousands of pages in one crystal. Capacity anchor for a crystal drive-pattern store (Rung-2 keeper).

Boundary: 1993 bench optics; page count trades against diffraction efficiency.

Next check: Use as the capacity anchor in the keeper build plan; re-read before quoting numbers.

### R196

**System metric for holographic memory systems**

Source: [10.1364/OL.21.000896](https://doi.org/10.1364/OL.21.000896)

Evidence: bibliographic record confirmed; defines the M# metric (standard result, not re-read). Review: primary_metadata_only.

Possible insight: M# sets pages vs per-page diffraction efficiency (efficiency ~ (M#/N)^2). Basis of the 500-1,600 pages/cm^3 keeper estimate.

Boundary: Metric, not a device.

Next check: Measure M# on the first keeper crystal (pass/fail metric).

### R197

**Coupled Wave Theory for Thick Hologram Gratings**

Source: [10.1002/j.1538-7305.1969.tb01198.x](https://doi.org/10.1002/j.1538-7305.1969.tb01198.x)

Evidence: bibliographic record confirmed; foundational theory (standard result, not re-read). Review: primary_metadata_only.

Possible insight: A thick volume hologram is a weak 1D Bragg grating: a light-written photonic crystal with angle and wavelength selectivity. Puts the keeper on the photonic-crystal ladder.

Boundary: Theory; weak-modulation coupled-wave approximation.

Next check: Use for keeper angular-selectivity and crosstalk estimates.

### R198

**Non-volatile holographic storage in doubly doped lithium niobate crystals**

Source: [10.1038/31429](https://doi.org/10.1038/31429)

Evidence: bibliographic record confirmed; measured non-destructive readout (standard result, not re-read). Review: primary_metadata_only.

Possible insight: Two-centre (e.g. Fe+Mn) LiNbO3 with UV-gated recording allows readout without erasure; answers the Fe:LiNbO3 read-erase problem for a keeper that is read every build.

Boundary: Lower sensitivity than single-doped; doubly doped crystals are a specialty purchase.

Next check: Fall-back medium if the T1 read-erase rate fails; or thermal fixing.

## Record fields

`register.json` also keeps authors, publication/check dates, fabrication and precision requirements, related IDs, discovery attachment paths and the adoption decision. Null metadata means unresolved. Attachment hashes and original local paths are stored in `intake_sources`.

First triage: R004 for a possible bottom-up fabrication route, R013 for seed-master replication, R001 for a measured modulation precedent. R002, R003 and R006 need exact-source identification. These are engineering priorities, not findings about which technology will work best.
