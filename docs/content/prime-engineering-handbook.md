# PRIME Engineering Handbook 2.0 — The Recursive Consistency Computer

<div class="callout note"><strong>Release &amp; Epistemic Scope (v2.0.0, 2026-12-10).</strong> Consolidates the unified <strong>PRIME + EML Gen XV–XIX + Project Bill &amp; Ted I–VI + POT Chronos IV–VI / BATS / ZER</strong> architecture across all 32 first-class objects, typed 10-primitive PRIME ISA, and 16-capability registry. Missing lemmas <code>L_adapt</code> and <code>L_3col</code>, unconditional P vs NP, general PSPACE/Deutsch-CTC hardware equivalence, conjugation as a general inverse, and physical retrocausality remain <strong>explicitly Open / Unclaimed</strong>. External cross-vendor review (<code>INS-48</code>) is pending on <code>#412/#415/#417/#418/#420/#421/#422</code>.</div>

PRIME is a **verifier-gated, hardware-aware Recursive Consistency Computer**. Rather than training a single neural model or forcing an ill-suited analog medium to brute-force arbitrary search, PRIME operates on one geometric principle:

> **The Geometry of Computation (`Gen XVIII–XIX`):** An intelligent observer discovers the *smallest mathematically sufficient representation (chart)* in which a computational question becomes compact, compiles that operator onto the physical or digital substrate whose natural dynamics match it, adds minimal state-dependent nonlinearity only where affine composition cannot reach, and certifies every candidate answer through an immutable external `t = 0` verifier.

---

## 1. Six-Stage Unified Lifecycle &amp; Seven-Layer Model

<figure>
<svg viewBox="0 0 980 230" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="PRIME 6-stage recursive lifecycle diagram" style="width:100%;height:auto;background:#0e1b18;border:1px solid #28453d;border-radius:10px;">
  <defs>
    <marker id="arrow-h" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#7be0c8"/>
    </marker>
  </defs>
  <rect x="18" y="28" width="142" height="84" rx="8" fill="#142924" stroke="#45b39d"/>
  <text x="89" y="54" text-anchor="middle" fill="#e6f7f2" font-size="12" font-weight="700">1. FORMULATE</text>
  <text x="89" y="74" text-anchor="middle" fill="#9ccbc0" font-size="10">Problem #1, Patch #3</text>
  <text x="89" y="90" text-anchor="middle" fill="#9ccbc0" font-size="10">Observable #13 (Layer A)</text>

  <line x1="160" y1="70" x2="184" y2="70" stroke="#7be0c8" stroke-width="2" marker-end="url(#arrow-h)"/>

  <rect x="186" y="28" width="152" height="84" rx="8" fill="#142924" stroke="#45b39d"/>
  <text x="262" y="54" text-anchor="middle" fill="#e6f7f2" font-size="12" font-weight="700">2. DISCOVER</text>
  <text x="262" y="74" text-anchor="middle" fill="#9ccbc0" font-size="10">Chart #2, Intertwiner #6</text>
  <text x="262" y="90" text-anchor="middle" fill="#9ccbc0" font-size="10">MinReal #14, Arnoldi #31</text>

  <line x1="338" y1="70" x2="362" y2="70" stroke="#7be0c8" stroke-width="2" marker-end="url(#arrow-h)"/>

  <rect x="364" y="28" width="152" height="84" rx="8" fill="#142924" stroke="#45b39d"/>
  <text x="440" y="54" text-anchor="middle" fill="#e6f7f2" font-size="12" font-weight="700">3. COMPILE &amp; ISA</text>
  <text x="440" y="74" text-anchor="middle" fill="#9ccbc0" font-size="10">PhysicalChart #21, WL #29</text>
  <text x="440" y="90" text-anchor="middle" fill="#9ccbc0" font-size="10">6C-3 Audit #30, Hybrid #32</text>

  <line x1="516" y1="70" x2="540" y2="70" stroke="#7be0c8" stroke-width="2" marker-end="url(#arrow-h)"/>

  <rect x="542" y="28" width="144" height="84" rx="8" fill="#142924" stroke="#45b39d"/>
  <text x="614" y="54" text-anchor="middle" fill="#e6f7f2" font-size="12" font-weight="700">4. EXECUTE</text>
  <text x="614" y="74" text-anchor="middle" fill="#9ccbc0" font-size="10">CPU / M5 GPU / M5 ANE</text>
  <text x="614" y="90" text-anchor="middle" fill="#9ccbc0" font-size="10">Blinded POT / BATS / ZER</text>

  <line x1="686" y1="70" x2="710" y2="70" stroke="#7be0c8" stroke-width="2" marker-end="url(#arrow-h)"/>

  <rect x="712" y="28" width="132" height="84" rx="8" fill="#19332c" stroke="#7be0c8"/>
  <text x="778" y="54" text-anchor="middle" fill="#ffffff" font-size="12" font-weight="700">5. VERIFY t=0</text>
  <text x="778" y="74" text-anchor="middle" fill="#9ccbc0" font-size="10">Witness Lift #11/#16</text>
  <text x="778" y="90" text-anchor="middle" fill="#9ccbc0" font-size="10">External Verifier #12</text>

  <line x1="844" y1="70" x2="866" y2="70" stroke="#7be0c8" stroke-width="2" marker-end="url(#arrow-h)"/>

  <rect x="868" y="28" width="96" height="84" rx="8" fill="#142924" stroke="#45b39d"/>
  <text x="916" y="54" text-anchor="middle" fill="#e6f7f2" font-size="11" font-weight="700">6. LEARN</text>
  <text x="916" y="74" text-anchor="middle" fill="#9ccbc0" font-size="10">G0–G5 / L0–L5</text>
  <text x="916" y="90" text-anchor="middle" fill="#9ccbc0" font-size="10">D8 Guarded</text>

  <path d="M 778 112 L 778 176 L 262 176 L 262 115" fill="none" stroke="#f0b27a" stroke-width="1.8" stroke-dasharray="5,4" marker-end="url(#arrow-h)"/>
  <text x="520" y="166" text-anchor="middle" fill="#f5cba7" font-size="11">Orbit-to-Cut Feedback &amp; Stall-Driven Chart Switch (coherence is diagnostic only; never truth)</text>
  <text x="520" y="206" text-anchor="middle" fill="#7fa89e" font-size="11">Five Strict Invariants: Conj != Inverse | Settling != CTC | Compression != P=NP | Witness != Physical Attribution != Speedup</text>
</svg>
<figcaption>Unified 6-stage lifecycle across Layers A–G, uniting observer-state separation (<code>Medium + Score + Chord</code>) with external <code>t = 0</code> verification and blinded hardware execution.</figcaption>
</figure>

### Five Non-Negotiable Epistemic Rules

1. **Native phase conjugation is not general time reversal or matrix inversion:** On lossy mechanical hardware (`POT`), `‖H* − H†‖ / ‖H†‖ = 0.692` and `conjugation_is_general_inverse = False`.
2. **Physical fixed-point settling is not a Closed Timelike Curve or retrocausality:** Every live hardware measurement obeys strictly causal `t &gt; t_pump` arrival; the delayed-choice SHA-256 test confidence interval `[−0.0099, +0.1139]` spans zero.
3. **Structured compression is not a complexity-class collapse:** Both `L_adapt` and `L_3col` remain **Open**; dense expanders (`256/256`), single-observable delay lines (`rank = N`), arbitrary `S_N` relabelings, Mycielski/Chvátal 4-chromatic graphs, and inner-product QBFs (`rank = 64/64` at `k = 6`) hit exact lower bounds.
4. **Verified witnesses ≠ physical attribution ≠ air-gapped blinding:** SHA-256 pre-commitments establish post-hoc timestamp integrity; physical attribution requires counterfactual disruption across Sham/Bypass/Wrong-Phase arms (`Gap &gt;= 0.50`).
5. **Physical attribution ≠ wall-clock speedup:** Live blinded `POT #419` achieves `4/4` verified witnesses (`Gap = 0.50`), yet Apple M5 CPU solves `r = 4` more than `39,000×` faster (`0.029 ms / 0.0005 mJ` vs. `5,475 ms / 821 mJ` on POT).

---

## 2. Historical Evolution from KARMA to PRIME (April–December 2026)

| Era | Dates | Key Innovations That Survived | Falsified Ideas Permanently Retired (`Superseded`) |
|---|---|---|---|
| **Wave 1: KARMA &amp; ±1 Wave Logic** | Apr 2026 | Exact ±1 phase-product XOR algebra; Observer Patch Holography (`OPH`) boundary cuts | Broadband nonce self-selection oracle; 8-dim tiny body; shape = safety without external checker |
| **Wave 2: EML, TargetCup &amp; Spring V3** | May 2026 | `TargetCup` pullback `C_t = F_t⁻¹(C_{t+1})`; gauge-orbit split `M = M_decode + M_gauge` (`99.96%` gauge) | `56,175`-frame unresolved amplitude-as-bit-0 decode (`0/56,175` pass); unverified diode `eml(x,y)` gate claim |
| **Wave 3: Michael, Cadence, M5 &amp; M6** | Jul–Dec 2026 | `Medium + Score + ~3 KB Chord` (`INS-53`); bit-exact M5 ANE `Q15.16` (`1020/1020`); `M6` settling | Char-level JEPA (`4.34` vs `1.90` bpc); fixed reservoirs; single-chiral gyroid; M5 GPU timing reservoir (`MC = 0.0103` NULL) |
| **Wave 4: Bill &amp; Ted I–VI, EML XV–XIX &amp; Chronos IV–VI** | Dec 2026 | Intertwining `RT = QR + Δ`; Ho–Kalman (`256 → 1/4/6`); matrix-free Arnoldi projectors (`N = 1024 → deg 5`); compositional widely-linear `y = Ax + Bx*`; live blinded `#419` (`4/4`) &amp; `6C-3` (`17.43×`); 5-tier hybrids &amp; `G0–G5` learning | Detuned `Arch C1` (`12.47×` red-teamed); naive `Hᵀ` gradient on real `L₂` loss (`A†r + Bᵀr*` required); uncompensated NIC RHP instability (`N = −2`) |

---

## 3. Core Mathematical Engine: Widely-Linear Algebra, Equal-Resource Conjugation, Projectors &amp; Hybrids

### 3.1 Compositional Widely-Linear Algebra (`y = A x + B x*`)

When physical parametric pumping (`2f₀`, `2f₂`, `f₀ + f₂`) mixes a signal with its phase conjugate `x*`, two successive transformations `L₂` and `L₁` compose associatively as:

- `A₂₁ = A₂A₁ + B₂B₁*`, &nbsp;&nbsp;`B₂₁ = A₂B₁ + B₂A₁*`
- Exact `R^{2n}` stacked `[Re; Im]` real-augmented isomorphism `W(A, B)ᵀ = W(A†, Bᵀ)` and Wirtinger adjoint `L#(r) = A†r + Bᵀr*` (contravariance error `0.0`, Girardian Schur complement error `8.33e-17`)
- Associative `O(log T)` parallel prefix depth reduction on Apple M5 Metal GPU (`T = 1,024` compressed to depth `10`, `102.4×` depth drop, `mlx` `f32` vs `f64` matrix relative error `9.04e-7`; fixed time-varying sequences stay strictly real-affine and **cannot realize Boolean AND**, `min L∞ = 0.25`)

### 3.2 Equal-Resource Audit of Native Conjugation (`Chronos VI 6C-3`)

Why did `POT Chronos VI`'s `2`-mode widely-linear (`WL`) operator (`mean_g_abs_err = 0.0127`) outperform both `4`-mode scalar encoding (`0.10683`, `8.41×`) and `2`-mode complex-linear without conjugation (`B = 0`, `0.2213`, **`17.43×`**)? Because `C² ≅ R⁴` already holds `4` real quadratures:
- A pure complex-linear map (`B = 0`) across `2` complex resonances only controls **`8` real matrix degrees of freedom** (`Cauchy-Riemann` constrained).
- Turning on native pump conjugation (`B ≠ 0`) unlocks all **`16` real DOF** of `End_R(R⁴)` (`exact reconstruction error 7.34e-17`) inside the **two highest-SNR acoustic modes (`M0, M2`)**, avoiding four-mode cross-talk while cutting per-loop firmware execution (`1.711 us` vs `2.733 us`).
- Crucially, the compiler routes operators automatically: when `‖B‖_F &lt; 10⁻¹⁰` it disables pumping (`2MODE_COMPLEX_LINEAR_B0`, saving `0.35 mJ/shot`), and when latency is below `1 ms` on small `r = 4` problems it keeps execution on `CPU_FP64` (`0.029 ms / 0.0005 mJ` vs `5,475 ms / 821 mJ` on POT).

### 3.3 Matrix-Free Krylov Projectors &amp; 5-Tier Nonlinear Hybrid Composition

- **Matrix-Free Arnoldi Projectors (`N = 256, 1024`):** Discovers degree-`5` annihilating polynomials `P = q(T)/q(1)` in `17` matrix-vector calls without building `N×N` matrices (`stationary_res_l1 &lt;= 1.27e-15`, `idempotency_err_l1 &lt;= 2.41e-15`), rejects defective `2×2` Jordan blocks (`stationary_res_l1 = 1.0`), verifies Lipschitz perturbation bounds (`0.00663 &lt;= 665.9`), and reconciles `Chronos VI 6D`'s live **`13.48×`** improvement over `ε = 0.15` Abel projection (`0.01665` vs `0.22443` in `996` FLOPs).
- **Five-Tier Linear + Nonlinear Hybrid Architecture:** Across `8` planted `3-XOR + deceptive 1-in-3 3-SAT` instances, external time-varying widely-linear modulation (`Tier 0`) stays purely affine (`0/8 = 0.0`), greedy thresholding (`Tier 1`) reaches `5/8 = 0.625`, while bilinear 3-wave mixing (`Tier 2`), positive-domain EML (`Tier 3`), and CDCL-verified hybrid execution (`Tier 4`) solve `8/8 = 1.0`.

---

## 4. Answer-Relevant Minimal Realization, Hardware Substrates &amp; Blinded Live Execution

Every experiment in PRIME adheres to a `10`-field cross-substrate contract across M5 silicon and three external RP2350 hardware laboratories (accessed read-only by PRIME):

| Substrate | Evidence Status | Measured / Proved Capabilities | Explicit Limits &amp; Honesty Boundaries |
|---|---|---|---|
| **Apple M5 CPU (`4S+6E`)** | `Measured` (`Sovereign Verifier`) | Exact DPLL/CDCL, `GF(2)` RREF, Lean `4.29.1` (`19` KARMA modules, `432` public / `836` total thms, `0` sorry), `0.029 ms / 0.0005 mJ` (`r=4`) | Sequential on long unbatched trajectories; permanent `t = 0` truth authority |
| **Apple M5 Metal GPU (`mlx`)** | `Measured` | Associative prefix scan (`1M → depth 20`, `49 ms`), batched WL (`1024 → depth 10`, `9.04e-7` err) | `fp32` rounding; Layer-C timing reservoir is a confirmed **NULL** (`MC = 0.0103`) |
| **Apple M5 Neural Engine (`ANE`)** | `Measured` | Bit-exact `Q15.16` dot products (`1020/1020`), JEPA premise critic (`78.6%` Top-1, `&lt; 6 W`) | Static shapes; exact integer horizon `\|y\| &lt;= 2,048` |
| **`POT` (`Ø275×0.5 mm` 304SS, `RP2350`)** | `Live measured` (`Chronos IV–VI v2.7`) | **First live `#419` blinded execution (`4/4` `t = 0`, `Gap = +0.50`)**; `2×2` `(A, B, c)` native conjugation (`218.9×` zero-TX ringdown); `6C-3` `256→4→2` WL `0.0127` (`17.43×` vs `B=0`); `6D` Arnoldi `13.48×`; `8/8` Peierls (`2.87×`) | Passive `|v|/|u| ≈ 0.07–0.08`; `51.5%` gauge CV at large square-wave shifts; `job_eml18` `39.93 mV` contrast is a **calibrated twin prediction (not measured)**; `TMUX1108` (`$14.50`) recommended before any unbuilt `OPA2192` NIC |
| **`BATS` (Speakers + MEMS Mic, `RP2350`)** | `Live measured` (`Gen I–II`) | `67.46 dB` stereo TR, `302` tail SVD dims (`2856 bits`), `4.02%` closed-loop resolvent | `16.0 ms` causal loop latency; `#419` blinded return awaited (`DISPATCHED`) |
| **`ZER` (`v2.1` Optical Chamber, `RP2350`)** | `Live measured` (`Gen I–II`) | `49.992 evals/s`, `64` nonlinear ops/shot (`r = 0.964–0.989`) | `1.98 ENOB / 13.7 dB` SNR rejected for precision minreal (`δ &lt;= 0.03`) |
| **RF Torus (`5.8 GHz`) &amp; CVD Diamond** | `Proposed / Unbuilt` | Genus-1 toroidal persistent phase + geodesic nodes (double-gyroid required; single-chiral retired) | Zero built hardware receipts; excluded from all live ISA schedules |

---

## 5. Cumulative Recursive Learning &amp; Remaining Complexity Barriers (`Open`)

Evaluated **once** with frozen policies on strictly unseen out-of-distribution suites (`UNTOUCHED_FINAL_TEST`), PRIME separates authentic cumulative mathematical discovery from prompt leakage:
- **`G0 → G5` (`30` untouched instances: `20` structured + `10` OOD):** Frozen speedup climbs `1.00× → 3.25× → 3.85× → 7.58× → 86.46×` at `G4` (`20/20` structured hits, **`431,891` net ops saved** after deducting all `20,500` discovery + `6,300` proof-checking ops). Adding an unpruned 5th meta-guard in `G5` honestly regresses slightly (`82.18×`, `426,471` net ops), while all generations preserve honest `0.61%–3.04%` OOD overhead across `10/10` OOD instances (`0` false positives). On the combined `L0 → L5` stack, peak structured speedup reaches `99.08×` (`33.17×` net, `1.093×` OOD control).
- **Escalated Barriers Kept Explicitly Open (`ladapt_closed = False`, `l3col_closed = False`):**
  - *Triangle-free 4-chromatic ladder:* `M(C₅)` Grötzsch (`11v/20e`), `Chvátal` 4-regular (`12v/24e`), `M(C₇)` (`15v/28e`), `M(C₉)` (`19v/36e`) all appear locally 3-colorable at radius `1` and resist adaptive core extraction (`0` UNSAT false positives).
  - *Dense 4-regular 3-COL expanders (`n = 24, 32, 40`):* Hard sat/broken-unsat boundaries stay exponential for local width summaries.
  - *QBF temporal collars vs Inner-Product rank walls:* Structured QBF collars compress `127,100×` at `n = 24` variables, whereas `k = 4, 5, 6`-bit inner-product QBFs saturate full Hankel SVD rank (`16/16`, `32/32`, `64/64`).

---

## 6. First-Class Objects (`#1–#32`), Typed ISA &amp; Reproduction

- **Canonical 32 Architectural Objects:** `#1–#12` (`Problem` through `IndependentVerifier`), `#13–#20` (`AnswerRelevantObservable` through `ReusableMathTransform`), `#21–#28` (`PhysicalChart` through `RecursiveDiscoveryPolicy`), and `#29–#32` (`WidelyLinearComposition`, `EqualResourceConjugationAudit`, `MatrixFreeProjector`, `HybridNonlinearBlock`).
- **Typed 10-Primitive PRIME ISA (`:v2 isa`):** `COMPLEX_LINEAR`, `CONJUGATE_LINEAR`, `WIDELY_LINEAR`, `AFFINE`, `BOUNDARY_COMPOSE`, `OBSERVABLE_PROJECT`, `CONSISTENCY_PROJECT`, `WITNESS_DECIMATE`, `NONLINEAR_PROJECT`, `OPERATOR_ADAPT`.
- **Related Handbook Guides:** [Prime, built on Cadence](prime.html) · [Optical compute core and Prime](optical-core.html) · [Observer Patch Holography](oph.html) · [Cadence, memory and wave compute](cadence-memory.html) · [Insights register](insights.html) · [Current state](status.html).
- **Source &amp; Repro Paths:** Canonical specification lives at `coordination/PRIME_ENGINEERING_HANDBOOK.md` alongside `coordination/COMPOSITIONAL_PHYSICAL_COMPUTATION_SPEC.md`, `coordination/PRIME_BILL_TED_VI_SPEC.md`, `coordination/PRIME_CAPABILITY_REGISTRY.json`, and `holo/rsi_prime/v5_coherent_settling/compositional_physical_lab.py`.
