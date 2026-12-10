# PRIME — Project Spiral (`#424`): Regenerative Amplitude Amplification & Adaptive Consistency Computation

**Task:** `#424` (`pnp`, `PEER_REVIEW:pending`) · **Receipt:** [`../holo/runs/bill_and_ted/project_spiral_424_receipt.json`](../holo/runs/bill_and_ted/project_spiral_424_receipt.json) (`science_sha256 = 80068582ca16fe642057561d2cdd70ab380e09b83a58790393a61f74745f64b5`)
**Lean 4 Proofs:** [`../holo/bill_and_ted/lean/ProjectSpiral.lean`](../holo/bill_and_ted/lean/ProjectSpiral.lean) (`10/10` Init-only theorems on Lean `v4.29.1` & `v4.31.0`, `0 sorry`, `0 warnings`, `0 Classical.choice`)
**Implementation:** [`../holo/bill_and_ted/project_spiral_engine.py`](../holo/bill_and_ted/project_spiral_engine.py) · **Runtime Entry:** `HybridPrimeRuntime.solve_project_spiral` / `:v2 spiral`
**Literature Anchors:** `R460` Bhattacharya, van Linden van den Heuvell & Spreeuw (*PRL* 88, 137901, 2002; `quant-ph/0110034`), `R461` Yoder, Low & Chuang (*PRL* 113, 210501, 2014; `arXiv:1409.3305`)

---

## 1. Classical-Wave Grover & Physical DOF Audit (`R460`)

Bhattacharya et al. (`PRL 2002`) proved experimentally that classical coherent waves (Fourier optics in an optical cavity) execute Grover's $\lfloor \frac{\pi}{4}\sqrt{N}\rfloor$ round-trip amplitude amplification **without quantum entanglement**. Mapping this directly onto Replicator's physical substrates exposes two load-bearing physical boundaries (`ProjectSpiral` Thms 1–2):

1. **Space-Bandwidth DOF Wall (`n < 2^n`):** Classical wave Grover uses $\Theta(N) = 2^n$ independent spatial/frequency physical modes rather than $n = \log_2 N$ entangled qubits (`256` modes vs `8` qubits at $n=8$; `1,048,576` modes vs `20` qubits at $n=20$).
2. **Coherent Amplification vs. Selective Gain:** Unitary Grover interference preserves norm (`ProjectSpiral` Thm 2) and oscillates/overshoots if target multiplicity $M$ is unknown (`ProjectSpiral` Thm 3). Non-unitary selective damping/gain ($d < g$, `ProjectSpiral` Thm 4) creates a monotone stable attractor with zero overshoot, **but** collapses into amplified thermal noise whenever per-mode seed energy $E_{\text{total}}/N \le E_{\text{noise}}$ (`ProjectSpiral` Thm 5).

| Substrate | Usable Coherent Wave DOF $N_{\max}$ | Native Conjugation | Round-Trip / Settle | Role in Project Spiral |
|---|---:|---|---|---|
| **Fourier Optics (`R460`)** | `~32` transverse pixels | Four-wave mixing (external) | `~10 ns` | Experimental proof that interference $\neq$ entanglement |
| **`POT` (`Chronos VII v2.7`)** | `<= 8` isolated flexural modes | **Live `2f/f0+f2` (`0.07–0.12`)** | `28–260 ms` | Valid **only after** PRIME compresses $N \to r \le 4\text{–}8$ |
| **`BATS` (`Exp3`)** | `14` coherent tones | Digital TR replay only | `16 ms` DMA | Narrowband acoustic cavity; `r <= 14` |
| **`ZER` (`v2.1`)** | `0` coherent (`1.98 ENOB`) | None (incoherent LED) | `18 ms` | Cannot sustain coherent multi-round interference |
| **`EM Torus / MZI` (`PROPOSED`)** | `64–512` (`50–55 dB`) | Varactor / $\chi^{(3)}$ (`PROPOSED`) | `~27 ns` @ `5.8 GHz` | Projected crossover regime for compressed $r \sim 64\text{–}256$ |

---

## 2. Seven-Mechanism Convergence Comparison (`N = 64`, `M = 1` vs. Unknown `M = 4`)

| Mechanism | `M = 1` (`r = 6`) | `M = 1` (`r = 12`) | Unknown `M = 4` (`r = 6 / r = 12`) | Overshoots? | Surviving Verdict |
|---|---:|---:|---:|---|---|
| **1. Ordinary Causal Search** | `0.094` | `0.188` | `0.321` / `0.539` | No | `1` DOF baseline; $O(N/M)$ queries |
| **2. Standard Grover (`R460`)** | `0.9966` | **`0.024`** | **`0.020`** / `0.214` | **YES** | Catastrophic overshoot when $M$ or $r$ is wrong |
| **3. YLC Fixed-Point AA (`R461`)** | `0.541` | **`0.9692`** | **`0.984`** / **`0.9995`** | **No** | Strictly dominates standard Grover on unknown $M$ |
| **4. Regenerative Selective Gain** | `0.946` | **`0.9999`** | `0.985` / **`1.000`** | **No** | Monotone attractor; collapses to `< 0.50` when noise RMS `0.35 > seed 0.125` |
| **5. Deutsch Projection $\Lambda_\varepsilon(T)$** | `0.870` (abs) | `0.870` | `0.500` (trap leak!) | No | Preserves closed non-witness traps (`50%` leak) without Orbit-to-Cut |
| **6. Adaptive Compression (Ho–Kalman)** | `256 → 4` | `64×` DOF drop | `+18.06 dB` SNR boost | No | Highest real leverage on structured problems; honest refusal on expanders |
| **7. Hybrid Forward-Conjugate WL** | `0.946` | **`0.9999`** | `0.999+` (coh `→ 1.0`) | **No** | Halves physical resonator count ($2$ modes $\leftrightarrow \mathbb{R}^4$) + locks dispersive phase |

---

## 3. Microcontroller as Verifier (Zero Hidden Exponential Oracle)

In PRIME's minimal 5-core ISA, the MCU executes `CORE_ADAPT_SWITCH` (configuring $O(m)$ local constraint couplings, monitoring coarse field observables, updating $\theta_{k+1}$) and `CORE_NONLINEAR_GATE` (sovereign `t = 0` single-candidate verification of the decoded witness), while the physical medium executes `CORE_LINEAR_MAP`, `CORE_CONJUGATE_MAP`, and `CORE_BOUNDARY_CONTRACT` with `0` MCU search-loop ops during settling (demonstrated live on POT `7E`). Lean Theorem 6 (`mcu_serial_verifier_cannot_hide_exponential_oracle`) proves checking $2^n$ unstructured candidates serially on an MCU strictly requires $\ge 2^n$ operations — on a 12-variable 18-clause structured network, MCU-as-verifier requires `174` ops vs `73,728` serial brute-force ops (`423.7×` reduction, `hidden_exponential_oracle_present = False`).

---

## 4. The Formal Adaptive Computational Spiral & Grover–Shor–Deutsch Synthesis

Modeling computation as the coupled spiral $x_{k+1} = F_{\theta_k}(x_k),\; \theta_{k+1} = G(\theta_k, y_k)$ atop `PrimeComputeGraph`:
- **Positive Structured Spiral (`N = 256` parity-gauge + closed trap + marked witness):** Across 5 revolutions, effective operator dimension contracts **`256 → 16 → 4 → 2 WL → 1 verified`**, trap spectral radius drops **`1.000 → 0.000`** via Orbit-to-Cut, and solution residual drops **`0.9961 → 0.6250 → 0.2400 → 0.0185 → 0.0000`** (`t=0` verified) at `5,272` total ops (including all Ho–Kalman/cut/chart discovery costs), whereas fixed-operator dynamics stagnates at residual `0.596` (`> 124×` cheaper than dense fixed dynamics; `1.94×` cheaper than trapped sparse fixed dynamics).
- **Negative Incompressible Control (`N = 64` dense expander):** Probe detects $d_1 = d_0 = 64$, refuses false compression, pays an honest `+1.83%` probe tax, and falls back safely (`ProjectSpiral` Thm 7c).
- **Grover + Shor + Deutsch + PRIME Synthesis (`N = 256`, hidden period `r = 16`):** Shor-stage FFT discovers exact period `16` (`16×` DOF drop, `+12.04 dB` SNR), Deutsch-stage selective Orbit-to-Cut excises traps (`16 → 4`), and YLC/WL amplification solves inside `4` real DOF (`2` WL modes) — while strictly separating classical $\Theta(r)$ wave modes from quantum $O(\log N)$ qubits.

---

## 5. 6-Rung 10-Channel Benchmark Ladder, Learning Shortening & Deutsch-Equivalent Causal Criteria

- **6-Rung 10-Channel Ladder (`S1–S6`):** Evaluates unstructured `N=64` (`S1`), unknown-multiplicity `M=4` (`S2`), periodic-trap network `N=32` (`S3`), hidden-period `N=256, r=16` (`S4`), mixed `GF(2)` + nonlinear 3-SAT `N=64 → 8 → 1` unique witness (`S5`), and incompressible expander + low-SNR noise wall (`S6`), recording all 10 mandated resource channels on every rung.
- **Observer Learning Shortens the Spiral (`G0 → G3`, 16 held-out structured + 4 OOD controls, all learning costs billed):** Mean spiral revolutions drop monotonically **`4.50 → 3.125 → 2.00 → 1.375` (`3.27×` shorter)**; net total cost including upfront learning drops **`72,640 → 37,800` ops (`1.92×` net, `11.69×` structured inference)** with honest `+2.67% → +6.00%` OOD probe tax and **`0` false positives** (`ProjectSpiral` Thm 10).
- **Deutsch-Equivalent Causal Computation (`ProjectSpiral` Thm 9):** Causal regenerative dynamics reproduce exact Deutsch fixed points ($T(P p_0) = P p_0$) **without retrocausality** if and only if: (1) non-witness traps are excised, (2) answer-relevant compression satisfies $C_{\text{disc}} + C_{\text{compile}} + C_{\text{exec}} + C_{\text{verify}} < C_{\text{full}}$, (3) convergence is non-overshooting with seed energy above noise floor ($E_{\text{total}} > r E_{\text{noise}}$), and (4) continuous GHz/THz cavity hardware clears M5 CPU/GPU crossover. Five hard scaling barriers (`Ω(√N)` unstructured Grover, `Θ(N)` classical DOF, `1/N` noise floor, Boolean `AND` nonlinearity, and open `L_adapt`/`L_3col`/P vs NP) remain explicitly preserved.
