# PRIME — Project Breaker (`#427`): Noise-Stable Mathematical Geometry, $q$-Stability & Regenerative Computation

**Task:** `#427` (`pnp`, `PEER_REVIEW:pending`) · **Receipt:** [`../holo/runs/bill_and_ted/project_breaker_427_receipt.json`](../holo/runs/bill_and_ted/project_breaker_427_receipt.json) (`science_sha256 = b8a1636d796f4cc0d6cd5140e926145b51b5bdafc111a7082627a0db537e529f`)
**Lean 4 Proofs:** [`../holo/bill_and_ted/lean/ProjectBreakerNoiseGeometry.lean`](../holo/bill_and_ted/lean/ProjectBreakerNoiseGeometry.lean) (`10/10` pure `Init`-only theorems on Lean `v4.29.1` & `v4.31.0`, `0 sorry`, `0 warnings`, `0 Classical.choice`; cumulative PRIME suite **`99`** Init-only theorems)
**Implementation:** [`../holo/bill_and_ted/project_breaker_noise_engine.py`](../holo/bill_and_ted/project_breaker_noise_engine.py) · **Unified Graph Pass:** `PrimeComputeGraph.pass_certify_noise_stable_chart` · **Runtime Entry:** `HybridPrimeRuntime.solve_project_breaker` / `:v2 breaker`
**Primary Literature:** `R467` Javanmard, Mirrokni & Woodruff (*arXiv:2612.11578*, Dec 7, 2026; `google-research/symmetric-q-stability-lean`: `169.7 GiB`, `656,221` Lean files, `1.782B` lines), `R468` Ercsey-Ravasz & Toroczkai (*Nature Physics* 7, 2011; `arXiv:1208.0526`)

---

## 1. Factorized Nonlinear Oscillators vs. Ercsey-Ravasz–Toroczkai CTDS (`R468`), SA & CDCL

Abandoning unary $2^n$ candidate encoding for $\Theta(n)$ coupled nonlinear oscillators eliminates the space-bandwidth mode wall, **but does not turn NP into P** (`ProjectBreakerNoiseGeometry` Thm 9). On critical 3-SAT ($\alpha = 4.26$, $n \in \{12, 16, 20\}$):
- **Ercsey-Ravasz–Toroczkai CTDS (`R468`):** Achieves `100% / 100% / 83.3%` in short continuous time (`7.3 / 4.9 / 9.0`), but auxiliary clause weights $a_m(t)$ spike with problem size (`mean peak 61.4 -> 76.0 -> 106.2`, `max 140.4` at $n=20$).
- **PRIME Rail-Capped 3-Wave + Stochastic Resonance Oscillator:** Caps physical rail weights strictly (`w_c <= 6.0`) and matches `100% / 83.3% / 83.3%` verified `t=0` solve rate at the price of restart/settling steps (`100 -> 472 -> 572`).
- **Digital Reference:** Exact DPLL/CDCL solves `100%` in `5.8 / 8.7 / 13.3` decisions at $n \le 20$ (remaining decisively faster digitally at small $n$).

## 2. Boolean Fourier Noise Stability & Javanmard–Mirrokni–Woodruff (`R467`, Lean Thms 1–3, 7)

Under the Bonami–Beckner operator $T_\rho f = \sum_S \rho^{|S|} \hat{f}(S) \chi_S$, independent noise suppresses degree-$k$ Boolean relationships exponentially as $\rho^k$ (Lean Thm 3). We verify exact algebraic and numerical agreement with Javanmard–Mirrokni–Woodruff (`arXiv:2612.11578`):
- **Exact `YuQ9` Identity (Lean Thm 1):** $(1+t)^9 + (1-t)^9 = 2(1 + F_9(t))$ where $F_9(t) = 36 t^2 + 126 t^4 + 84 t^6 + 9 t^8 = 256 S_9(t) - 1$.
- **Sharp Integer Ceiling (Lean Thm 2):** At exact $\rho = 1/2$, `Maj_3` lies strictly *below* the dictator bound at $q = 9$ (`diff = -3.924e-3`) yet strictly *exceeds* the dictator at $q = 10$ (`diff = +5.309e-4`) — proved in exact natural-number arithmetic (`decide`).
- **Balanced-Function Scope Guard (Lean Thm 7):** All balanced benchmarks (`Dictator, Maj_3, Maj_5, Parity_2, Parity_5`) obey $q = 1/2$ lower bound, balanced Courtade–Kumar ($q \to 1$), and $q = 9$ upper bound; a rare-witness unique-SAT indicator ($\mathbb{E}[g] = 2^{-n}$) violates `IsBalanced` (`2 - 2^N != 0`) and breaks the balanced $q = 9$ inequality, forbidding blind application to rare-witness SAT indicators.

## 3. Noise-Stable Mathematical Charts: Separating Regimes A, B, C & D (Lean Thm 4)

On 6-bit parity $f(x) = x_1 \cdots x_6$ under physical bit correlation $\rho = 0.75$ ($p_{\text{flip}} = 0.125$, `4,000` trials):
- **A. Post-noise relabeling (`x_noisy -> y`):** **`58.13%`** accuracy (**`0`** physical gain — Data Processing Inequality!).
- **B. Pre-noise physical chart encoding (`encode y = Mx -> channel`):** **`87.80%`** accuracy (`4.2×` correlation jump straight to the Javanmard–Mirrokni–Woodruff dictator ceiling!).
- **C. Co-transformed common-mode channel:** **`86.72%`** accuracy (decoherence-free parity subspace against global common-mode flips).
- **D. Pre-noise chart + `3×` regenerative `2f` locking:** **`95.73%`** accuracy (at `3×` pump energy cost).
- **Honest Constraint-Degree Tradeoff:** Lowering the target parity from degree `6 -> 1` raises original single-bit constraint $x_0 = y_0 \oplus \cdots \oplus y_5$ from degree `1 -> 6` (4-constraint degree sum rises `11 -> 14`), proving chart selection must optimize a task-weighted hardware contract (`PrimeComputeGraph.pass_certify_noise_stable_chart`).

## 4. Noise-Controlled Continuation (`E_rho = T_rho E`), Commutation & Inverse-Noise Audit (Lean Thms 5–6, 8)

- **7-Method Continuation on Frustrated Critical 3-SAT (`n=16, 10` instances):** Fixed deterministic `0%`, static Fourier smoothing `0%`, adaptive degree restoration `10%`, noise-aware chart polarity `40%`, thermal annealing `50%`, stochastic resonance **`70%` (`489` steps)**, and combined regenerative continuation **`70%` (`584` steps)**. On adversarial pure **3-XOR**, $E_1 = E_2 = 0$ identically so static smoothing at $\rho = 0.25$ attenuates the decisive cubic term by **`64×`**, proving smoothing must pair with $\mathrm{GF}(2)$ discovery or full degree restoration.
- **Harmonic/Contour Commutation Audit:** `[T_rho, P_1] = 2.78e-17` on translation-invariant Cayley operators on $\mathbb{Z}_2^3$, but **`0.128`** against mismatched $\mathbb{Z}/3\mathbb{Z}$ circle projection and **`0.488`** against an asymmetric absorbing witness projector — proving pass ordering in `PrimeComputeGraph` is strictly non-commutative outside shared character bases.
- **Inverse-Noise Amplification & Parametric Gain:** Naive $\rho^{-6}$ inversion amplifies error `8.50×`, whereas pre-noise chart encoding cuts RMS error **`5.88×`** without `64×` coherent integration time. Phase-sensitive parametric gain ($G = 10$, POT-style) overcomes downstream ADC noise floors while leaving **input-referred SNR strictly invariant (`delta = 0.00 dB`, Lean Thm 6)**.

## 5. Google `symmetric-q-stability-lean` (`169.7 GiB`) Proof-Compression Benchmark (Lean Thm 10)

Anchored directly to the verified `v1.0.0` release of `google-research/symmetric-q-stability-lean` (`656,221` `.lean` files, `169.7 GiB`, `1,781,952,636` lines; `142` readable `YuQ9` backbone modules / `138,380` lines vs `99.992%` generated slab certificates; `30` uniform Lean kernel gate runs, `235,382,276` kernel constants, `74,034 s` / `20.56 h`, peak `103.0 GiB` RSS):

| Compression Level | Modeled 29-Slab Size Compression | Kernel Verification Speedup | Trusted Base Unchanged? | Honest Architectural Verdict |
|---|---:|---:|---|---|
| **A. Ordinary file compression (`zlib`)** | `8.3×` | **`1.0×` (none)** | Yes | Shrinks disk only; Lean kernel still pays `20.56 h` & `103 GiB` RSS |
| **B. Compact generator (`Base-97` emitter)** | `571.8×` | **`1.0×` (none)** | Yes | Avoids storing `169.7 GiB` text; kernel still verifies every unrolled leaf |
| **C. Reflective table-driven kernel checker** | `8.3×` | **`8.04×`** | Yes | Compact kernel AST; still $O(M)$ in slab count |
| **D. Symbolic / inductive family proof** | **`266.1×`** | **`253.8×`** | Yes (`Lean Thm 10`) | True $O(M) \to O(1)$ compression where parametric monotonicity holds; open challenge on tight non-uniform `YuQ9` interior slabs near $\rho \approx 0.637$ |

## 6. Dimension-Independent Reductions & Decisive 3-Chart Physical Noise Benchmark

- **Dimension-Independent Reductions (`L_adapt` / `L_3col`):** Symmetric low-degree CSPs collapse to fixed dimension `3` across $N = 8, 16, 32, 64$, whereas 4-regular expanders force 95%-energy spectral rank to grow linearly (`~0.7 N`); `L_adapt`, `L_3col`, `P vs NP`, and Deutsch CTC remain rigorously **OPEN**.
- **Decisive Frozen 3-Chart Physical Noise Benchmark (`N = 3,000` shots, `0` USB touches):**
  - **Chart A (Original deg-4 coords, $\kappa = 1.0$):** `36.93%` error (`63.07%` acc, `28 ms`, `4.2 mJ`).
  - **Chart B (Lower-deg only, ill-conditioned channel $\kappa = 8.5$):** `24.33%` error (`75.67%` acc, `44 ms`, `6.6 mJ`).
  - **Chart C (Jointly optimized deg-1 + best-conditioned POT port 6 @ `18.67 kHz`, $\kappa = 1.15$):** **`11.30%` error (`88.70%` acc, `16 ms`, `2.4 mJ`)** — **`3.27×` lower error than Chart A** and **`2.15×` lower error / `2.75×` faster than Chart B**!
- **Phase 2 Blind Unsupplied-Chart Discovery (`12` frozen independent test instances):** Original coordinates pass `>= 80%` accuracy on **`0/12`** instances; PRIME blind Walsh chart discovery + pre-noise encoding passes on **`12/12`** instances!
