# Project Bill & Ted VII (`#423`) — From a Research Architecture to a Compositional Computer

**Task:** `#423` (`pnp`, `PEER_REVIEW:pending`) · **Receipt:** [`../holo/runs/bill_and_ted/bill_and_ted_vii_423_receipt.json`](../holo/runs/bill_and_ted/bill_and_ted_vii_423_receipt.json) (`science_sha256 = a958e8740aca9371e80d9ed7a64c8675a084281a2ed7f96e23d3ac7684464e73`)
**Lean 4 Proofs:** [`../holo/bill_and_ted/lean/BillAndTedVII.lean`](../holo/bill_and_ted/lean/BillAndTedVII.lean) (`10/10` Init-only theorems, `0 sorry`, `0 warnings`, `0 Classical.choice`, verified on Lean `v4.29.1` & `v4.31.0`)
**Core Implementation:** [`../holo/bill_and_ted/compositional_computer.py`](../holo/bill_and_ted/compositional_computer.py) · **Runtime Entry:** `HybridPrimeRuntime.solve_bill_ted_vii` / `:v2 graph`
**Single-Source Evidence Registry:** [`PRIME_CAPABILITY_REGISTRY.json`](PRIME_CAPABILITY_REGISTRY.json) (`16` domains × `8` independent axes, `registry_sha256 = 13e2b6b4fc11092312d7b977d715069b7eed05993a7fca1cb5ab92f2deac86bf`)

---

## 1. Synchronized 8-Axis Capability & Evidence Registry (`v2.1`)

Every capability in [`PRIME_CAPABILITY_REGISTRY.json`](PRIME_CAPABILITY_REGISTRY.json) now carries **8 strictly independent classification axes** consumed simultaneously by Handbook 2.0, Architecture Explorer v2, `HardwareAwareCompilerScheduler`, `PrimeComputeGraph`, and all future research sessions:

1. `mathematical_correctness` (`PROVED_LEAN4` / `ANALYTIC_DERIVED` / `REFUTED_EMPIRICALLY`)
2. `software_implementation` (`CANONICAL_RUNTIME` / `LAB_ENGINE` / `SIBLING_HARDWARE_LAB` / `DESIGN_AND_SPICE_SIM`)
3. `numerical_validation` (`VERIFIED_DUAL_RUN` / `VERIFIED_SINGLE_RUN` / `VERIFIED_MONTE_CARLO` / `FALSIFIED`)
4. `physical_implementation` (`LIVE_HARDWARE_MEASURED` / `DIGITAL_ONLY` / `PROPOSED_UNBUILT`)
5. `live_integration` (`LIVE_END_TO_END_BLINDED` / `LIVE_COMPONENT_ONLY` / `DISPATCHED_AWAITING_RETURN` / `NOT_INTEGRATED`)
6. `independent_reproduction` (`SAME_LAB_REPLICATED_N24` / `INTERNAL_PILOT_ONLY` / `NOT_REPRODUCED`)
7. `resource_advantage` (`DEMONSTRATED_VS_BASELINE` / `CONDITIONAL_AMORTIZED` / `NO_ADVANTAGE_CPU_FASTER` / `PROJECTED_UNVERIFIED`)
8. `generalization` (`OOD_HELD_OUT_VERIFIED` / `STRUCTURED_FAMILY_ONLY` / `FIXED_BENCHMARK_ONLY` / `UNPROVEN`)

Lean Theorem 6 (`BillAndTedVII.eight_axis_evidence_registry_non_implication`) formally proves that mathematical proof $\not\Rightarrow$ physical implementation, verified live witness $\not\Rightarrow$ resource advantage, and numerical/verifier validation $\not\Rightarrow$ external hardware reproduction.

---

## 2. Minimal Mathematical Instruction Algebra (`5` Core Axioms + `5` Macros)

Auditing `#422`'s 10-primitive ISA establishes **5 irreducible foundational axioms**:
1. `CORE_LINEAR_MAP` (complex/real linear propagation $y = Ax$, subsuming affine shifts via homogeneous coordinates)
2. `CORE_CONJUGATE_MAP` (antilinear $x \mapsto x^*$; proved unreachable from $\mathbb{C}$-linear maps in `BillAndTedVII` Thm 1)
3. `CORE_NONLINEAR_GATE` (state-dependent threshold/bilinear/chiral gate; proved unreachable from WL+affine in `BillAndTedVI` Thm 2 & EML `E3`)
4. `CORE_BOUNDARY_CONTRACT` (Schur complement / Girard GoI interior elimination $F = A + B(I-D)^{-1}C$)
5. `CORE_ADAPT_SWITCH` (observer-level chart, precision, or Orbit-to-Cut control transition on verifier feedback)

All 5 remaining ISA v2.0 ops (`WIDELY_LINEAR`, `AFFINE`, `OBSERVABLE_PROJECT`, `CONSISTENCY_PROJECT`, `WITNESS_DECIMATE`) lower onto the 5 core axioms to `< 1e-14` (`WIDELY_LINEAR` and `CONSISTENCY_PROJECT` are retained as fused compiler fast-paths because POT natively executes 2-mode `(A, B)` maps with `17.43×` accuracy gain). Comparing against historical KARMA `EML(x, y) = exp(x) - ln(y)` (`#378`, `#384`) proves **mathematical universality $\neq$ computational efficiency**: pure EML incurs `4.143×` cell overhead on a $4\times 4$ real matvec (`116` EML cells vs `28` native ops) and hits exponential dynamic-range overflow (`exp(exp(3)) = 5.28e8`) at depth 2.

---

## 3. 10-Component Physical Latency Decomposition & Hardware Crossover Model

Anchored directly to live `POT #419` (`390.675 ms/inst`, `4` inst), `Chronos VII 7A-2` (`318.249 ms/inst`, `24` inst), and `Chronos VII 7E` (`205.51 ms/rhs`, `0` MCU ops vs NumPy `5.502 µs`):

| Component | Per-Instance Time (`#419`) | Category | Disappears Under Continuous In-Medium Multi-Op? |
|---|---:|---|---|
| `1. Physical propagation` | `0.017 ms` | Unavoidable physics (`c_steel`) | No (irreducible causal speed limit) |
| `2. Mechanical settling` | `161.600 ms` | Unavoidable physics ($Q=658$ @ `10.4 kHz`) | Only by raising carrier frequency ($f_0 \to \mathrm{GHz}/\mathrm{THz}$) |
| `3. ADC acquisition` | `65.536 ms` | Digital/IO overhead | Intermediate conversions eliminated; paid once at readout |
| `4. Digital feedback` | `24.847 ms` | Digital/IO overhead | Replaced by passive/parametric in-medium coupling |
| `5. MCU computation` | `8.000 ms` | Digital/IO overhead | Eliminated (`0` MCU ops proved in Chronos VII `7E`) |
| `6. USB communication` | `64.200 ms` | Digital/IO overhead | Eliminated during interior evolution |
| `7. Host orchestration` | `28.400 ms` | Digital/IO overhead | Amortized to 1 dispatch per $K$ unseen queries |
| `8. Calibration (amortized)` | `24.500 ms` | Setup overhead | Drops `6×` from `n=4` (`24.5 ms`) to `n=24` (`4.1 ms`) |
| `9. Encoding / decoding` | `13.555 ms` | Interface overhead | Reduced via native modal/optical readout |
| `10. Exact t=0 verification` | `0.020 ms` | Sovereign safety check | Never removed (mandatory external verifier) |

**Key Negative Proof (`BillAndTedVII` Thm 5):** Stripping USB and host orchestration completely (`t_usb = t_host = 0`) still leaves `298.075 ms/inst` — **`> 29,800×` slower than M5 CPU** on `r = 4` because kHz mechanical settling (`161.6 ms`) dominates. Hardware crossover against M5 CPU (`25 GFLOP/s`) and M5 GPU (`4 TFLOP/s`) requires continuous zero-ADC multi-mode cavities at RF/photonic frequencies (e.g., `5.8 GHz` SIW torus, $3\tau \approx 27.4\text{ ns}$: M5 CPU crossover at $M \approx 64$, M5 GPU at $M \approx 256\text{–}512$ with SNR $\ge 50\text{ dB}$).

---

## 4. Native Physical Operator Fusion Roadmap (5-Way `A–E`) & Honest `64×` Audit

Auditing `#422`'s `64×` Rung-C stage-count collapse (`BillAndTedVII` Thm 4):
- For **homogeneous powers** $L^{64}$, repeated squaring costs `6` matmuls (`672` FLOPs) $\implies$ genuine `2.56×` total work speedup even at $K = 1$.
- For **heterogeneous chains** $L_{64}\cdots L_1$, fusing costs `63` matmuls (`7,056` FLOPs) vs `1,792` FLOPs sequential $\implies$ **strict net loss at $K = 1$ (`0.253×` work)**; breaks even only when amortized across **$K \ge 4$ unseen inputs** (`3.70×` net work gain at $K = 16$).
- Live Chronos VII `7C` closed-loop depth `1..4` error accumulates `0.733 -> 0.957`, motivating single-shot physical fusion (`Method D`, `0` MCU ops in `7E`) over multi-hop ADC feedback, while `Method E` (continuous GHz/THz cavity) remains strictly `PROPOSED / UNBUILT`.

---

## 5. Task-Specific Margin-Aware Error Contracts & Recalibrated `POT v2.7` Defect

- **Zero Silent Threshold Relaxation (`BillAndTedVII` Thm 9):** Historical `v2.4` bound (`0.068655`) and bridge continuous spec (`0.030`) remain **explicitly FAILED** on `#419` (`max L1 = 0.069639`) and Chronos VII `N=24` (`max L1 = 0.459389`).
- **Recalibrated `POT v2.7` Defect:** `0.0127` (`6C-3` pure-steel 2-mode WL), `0.0344` (`6B-1`), `0.0793` (`7E` autonomous zero-MCU 12-RHS), `0.023213` effective defect (`#419` pilot), `0.0596` mean / `0.1531` max (`7A-2` multi-op `N=24`).
- **Margin-Aware Preservation (`BillAndTedVII` Thms 2–3):** Whenever $\|y - x\|_1 < \text{margin}$, decoded argmax is mathematically guaranteed exact (`1,000/1,000 = 100%` MC verified at `0.84 * margin`). Scheduling against Chronos VII `7E`'s measured transient settling curve (`8 ms -> 0.339`, `16 ms -> 0.240`, `28 ms -> 0.087`, `44 ms -> 0.070`) achieves **`5.50×` faster settle on `#419`'s large-margin stage (`0.405`)** and **`1.65×` aggregate settle/energy savings** across physical stages while automatically routing tight-margin (`0.015`) and rare-event (`1e-4`) stages to exact `CPU_M5` `fp64`.

---

## 6. 4-Tier Autonomy Ladder, Chronos VII Ingestion & `N=16` Frozen-Config Job

- **Ingested Live Chronos VII Returns:** `7A-2` `24/24` blinded replication (`4e763472...`, `Gap = 0.9167`), `7B` EML `#420` live chart-conjugate return (`62b130dd...`, `-60.0°` rotation, `1.9235×` WL OOS), `7E` autonomous zero-MCU steel ODE (`0` MCU loop ops, `12` unseen RHS, `0.0793` rel err).
- **Dispatched Tier-3 Frozen-Config Multi-Input Job:** [`physical_jobs/job_bt7_frozen_config_multi_input_v1.json`](physical_jobs/job_bt7_frozen_config_multi_input_v1.json) freezes ONE 2-mode widely-linear configuration (`|B|/|A| = 0.105`) and tests `16` unseen excitations spanning all 4 output classes (`0` answer keys leaked; constant-stub ceiling `25%`, Lean Thm 8; separate sealed private verifier excluded from git).

---

## 7. Hardware-Independent `PrimeComputeGraph` IR & Deutsch Shortcut Scaling

- **`PrimeComputeGraph` (`:v2 graph`):** Executes Ho–Kalman compression (`256 -> r=4`), certified affine fusion (`3 -> 2` nodes, `< 1e-14`, Lean Thm 7), Schur interior elimination (`6 -> 2`, `< 1e-14`), registry-driven scheduling, and failure-driven precision escalation. Isolates PRIME's genuine differentiators over XLA/MLIR/TVM/PyTorch FX/CasADi: semantic-tier proof contracts, physical consimilarity chart discovery, counterfactual attribution, immutable `t=0` verification, and D8-guarded family theorem reuse.
- **Deutsch Shortcut Criterion (`BillAndTedVII` Thm 10):** Net advantage requires $C_{\text{disc}} + C_{\text{compile}} + C_{\text{exec}} + C_{\text{verify}} < C_{\text{full}}$ — achieved on succinct parity quotients (`227×`), rank-4 non-lumpable Ho–Kalman (`27.7×`), Arnoldi semisimple projectors (`10.0×`), `G0->G5` cumulative discovery (`#421`), amortized fusion ($K \ge 4$), and bounded QBF collars (`22.8×`); provably **absent** on dense expanders, $N$-state delay lines, arbitrary $S_N$ relabeling, inner-product QBF, and the open $\mathcal{L}_{\mathrm{adapt}}$ / $\mathcal{L}_{\mathrm{3col}}$ triangle-free 4-chromatic frontier.
