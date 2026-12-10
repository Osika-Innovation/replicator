# PRIME — Project Spiral II & Project Breaker (`#426`): The Arithmetic Circle, Contour-FEAST Computer & Five-Barrier Assumption-Breaking Lab

**Task:** `#426` (`pnp`, `PEER_REVIEW:pending`) · **Receipt:** [`../holo/runs/bill_and_ted/spiral_ii_426_receipt.json`](../holo/runs/bill_and_ted/spiral_ii_426_receipt.json) (`science_sha256 = b902570e9f5f4a0886eaa18b8440c947b27a905c95b2b076bf94ae63726ae86b`)
**Lean 4 Proofs:** [`../holo/bill_and_ted/lean/SpiralIICircularContour.lean`](../holo/bill_and_ted/lean/SpiralIICircularContour.lean) (`12/12` pure `Init`-only theorems on Lean `v4.29.1` & `v4.31.0`, `0 sorry`, `0 warnings`, `0 Classical.choice`; cumulative PRIME suite **`89`** Init-only theorems)
**Implementation:** [`../holo/bill_and_ted/spiral_ii_contour_engine.py`](../holo/bill_and_ted/spiral_ii_contour_engine.py) · **Unified Graph Passes:** [`../holo/bill_and_ted/compositional_computer.py`](../holo/bill_and_ted/compositional_computer.py) (`PrimeComputeGraph`) · **Runtime Entry:** `HybridPrimeRuntime.solve_spiral_ii` / `:v2 spiral2`
**Literature Anchors:** `R462` Montgomery–Vaughan (*Mathematika* 20, 1973; Selberg majorant, Bombieri–Vinogradov, Vaughan identity), `R463` Selberg–Delange (1954/1971; Hankel contour of $\zeta(s)^z$), `R464` Hardy–Littlewood–Vinogradov Circle Method (1923/1937), `R465` Polizzi FEAST (*PRB* 79, 2009; `arXiv:0901.2665`), `R466` Baydoun–Voigt–Jelich–Marburg Vibroacoustic FEAST (*IJNME* 2021; `doi:10.1002/nme.6701`)

---

## 1. Arithmetic Large Sieve as an Observer Principle (`R462`)

For $(Ta)_r = \sum_{n=0}^{M-1} a_n e^{2\pi i n x_r}$ with minimum torus spacing $\delta$, the sharp Montgomery–Vaughan bound $\|T\|_2^2 \le M - 1 + \delta^{-1}$ and Hilbert-space duality ($\|T\|_2^2 = \|T^*\|_2^2$, error `< 1e-13`) are verified alongside the Selberg extremal majorant (majorizes $\mathbf{1}_{[0, M-1]}$ everywhere) and quadratic Gauss sums ($|\tau(\chi)| = \sqrt{q}$ exact to `< 1e-13` for $q \in \{5, 7, 11, 13\}$).

- **Critical Observer Warning (Upper Bound $\neq$ Readout Independence):** Farey fractions $\mathcal{F}_6$ achieve healthy lower frame bound and full rank `16/16`, and measured **POT 4-mode** (`18.67–37.82 kHz`, with measured `3.15%` crosstalk) achieves $\kappa = 3.313$ while **BATS 4-mode** (`2.5–8.75 kHz`) achieves $\kappa = 2.043$. Conversely, clustered near-degenerate channels still satisfy the Montgomery–Vaughan upper bound yet collapse in lower frame bound ($\kappa > 100$, rank collapse).

## 2. Vaughan Factorization Before Physical Execution (`R462`)

- **Exact Vaughan Identity (`N = 256, U = V = 16`):** Reconstructs $\Lambda(n)$ from Type I + Type II bilinear sums to **`1.33e-15`** pointwise error, exposing strong minor-arc cancellation at $\alpha = \sqrt{2} - 1$.
- **PRIME Operator Schmidt Compiler (`PrimeComputeGraph.pass_vaughan_bilinear_factorize`):** On structured `64×64` rank-2 bilinear operators, discovers exact Schmidt rank `2` (`16×` fewer physical couplings: `4,096 → 256`) and delivers net speedup including discovery cost across batched queries; on an adversarial Haar-random dense control, honestly refuses factorization and reports probe overhead.

## 3. Harmonic Constraint-Projection Compiler (`R464`, Lean Thms 1–3)

Exact character identity $\mathbf{1}[r(x)=0] = \frac{1}{|G|} \sum_{\chi \in \hat{G}} \chi(r(x))$ verified with **`6/6` exact count matches** and verified witnesses across: (1) Subset Sum ($n=16, T=37$: generating function avoids $2^{16}$ enumeration; dynamic range `16` bits honestly tracked vs DP), (2) $\mathbb{Z}/7\mathbb{Z}$ modular linear system, (3) $\mathrm{GF}(2)^6$ Walsh parity system, (4) finite-field polynomial $x^2 + y^2 \equiv 1 \pmod 7$ via 1D Gauss sums, (5) mixed arithmetic + Boolean product group $\mathbb{Z}_{64} \times \mathbb{Z}_2$, and (6) 10-variable $\mathbb{Z}/3\mathbb{Z}$ 3-COL chain/cycle via Fourier transfer diagonalization (`30` ops vs $3^{10} = 59,049$).

## 4. Major & Minor Arcs + Adversarial Decisive Minor-Arc Spike (`R464`, Lean Thm 4)

- **Vinogradov Three-Primes ($N = 101$):** Exact discrete circle recovers `r_3(101) = 210` identically, with low-denominator Farey Major Arcs ($q \le 6$) carrying the dominant coherent structure and Parseval $L^\infty \cdot L^2$ certifying minor-arc error.
- **Adversarial Counterexample:** Injecting a narrow hidden prime resonance ($q = 37$) on minor arcs flips the true winner (`c0` on major arcs `10.0 vs 9.0` $\to$ `c1` exact `12.5 vs 10.0`). Naive amplitude truncation picks the **wrong answer**, whereas PRIME's Lean-certified contract (`margin > 2 * eps_minor`, `PrimeComputeGraph.pass_certify_major_minor_truncation`) catches the uncertified minor-arc energy and refuses unsafe truncation.

## 5. Riesz / FEAST Complex-Contour Deutsch Consistency (`R465`, `R466`, `R463`, Lean Thms 5–8)

Evaluating $P_1 = \frac{1}{2\pi i} \oint_{\Gamma} (zI - T)^{-1}\,dz$ via trapezoidal circle quadrature with **2× conjugate-symmetric halving** (Lean Thm 8):
- **Ergodic Markov chain (`gap = 0.55`):** Matches exact stationary projector to **`2.48e-12`** in `10` conjugate-halved solves (beating Abel $\Lambda_{10^{-4}}$ error `1.28e-4` and Cesàro `K=40` error `3.21e-2`).
- **Period-6 oscillating operator:** Raw $T^{100}$ never converges (`err = 0.8333`), while Riesz contour around $z = 1$ excludes $\lambda = e^{\pm i\pi/3}, -1$ to `< 1e-11` in `10` conjugate-halved solves.
- **Compressed Answer-Relevant Contour ($N = 256 \to r = 3$ via Ho–Kalman):** Matches full 256-state contour $g(z) = c^\top (zI - Q)^{-1} b$ to **`3.65e-14`** (`621,378×` linear-solve flop reduction, Lean Thm 5).
- **Selberg–Delange Hankel Contour (`R463`):** Talbot contour recovers $1/\Gamma(1/2) = 1/\sqrt{\pi}$ to **`4.77e-15`**.

## 6. Adaptive Contour Spiral, Hidden Complexity & POT/BATS Complex-Shift Stability

- **Adaptive Contour Spiral (`Rev 0 → 3`):** Shrinks contour $\Gamma_k$ radius `0.35 → 0.10 → 0.08 → 0.05`, compresses `64 → 4`, excises the closed $\lambda = 1$ non-witness trap via Orbit-to-Cut (`trap leak 0.40 → 0.00`), and reaches witness mass **`0.999999992`** (`425.6×` cheaper than ambient 64-state contour; zero retrocausality).
- **7-Pathology Adversarial Torture Suite:** Exposes tiny-gap $\kappa = O(1/\delta)$, dense spectra, **non-normal pseudospectral blowup** (eigenvalue gap `0.5`, yet resolvent norm explodes $> 10^9$ so `1e-6` hardware noise ruins contour accuracy!), ill-conditioned eigenvectors ($\kappa(V) = 10^5$), multiple $\lambda = 1$ recurrent classes (proving Orbit-to-Cut is indispensable), $10^{-6}$ rare-event ADC floor (`>= 23` bits), and incompressible `N = 32` expanders.
- **POT / BATS Complex-Shift Physical Discovery:** Using measured POT (`return_bt7_pot_live_24_v1.json`) and BATS (`job_bt5_bats_blinded_v1.json`) parameters (`0` USB touches), conjugate-symmetric halving fits an 8-node contour onto **4 parallel hardware channels** (`2×` reduction, argmax witness preserved on both POT & BATS). Crucially, naive single-loop feedback $W_j = Q/z_j$ is **provably unstable** on inner-arc shifts $\operatorname{Re}(z) < 1$ because $0$ lies inside the convex hull of $\{z - \lambda_k\}$; pairing forward propagation $(zI - Q)$ with **native phase-conjugate adjoint** $(zI - Q)^H$ yields a Hermitian positive-definite operator $H_z > 0$ that is **unconditionally passive/stable across all complex shifts**!

## 7. Project Breaker — Systematic Assault on All Five `#424` Barriers & `L_adapt` / `L_3col`

Rather than accepting `#424`'s five scaling barriers as permanent walls, Project Breaker exposes the hidden assumption behind each barrier and tests its legal escape hatch:

| Challenged `#424` Barrier | Hidden Assumption Broken | Escape Hatch & Experimental Result (`#426`) | Where the Real Frontier Moves |
|---|---|---|---|
| **1. Unstructured Grover $\Omega(\sqrt{N})$** | Black-box oracle + unitary norm conservation | White-box non-unitary 3-wave bifurcation solves critical 3-SAT (`α=4.26`): **`6/6` (`n=12`), `5/6` (`n=16`), `4/6` (`n=20`)** verified `t=0` | Glassy saddle proliferation & restart scaling past $n \approx 30\text{–}50$ |
| **2. Classical $\Theta(2^n)$ Wave DOF** | Unary one-hot mode encoding | Factorized $\Theta(n)$ phase oscillators on $\mathbb{T}^n$ (**Lean Thm 11**): `20` oscillators encode $2^{20} = 1,048,576$ states (**`52,428.8×` DOF cut**) | Multi-body coupling precision & non-convex frustration |
| **3. Thermal $1/N$ Seed Noise Wall** | Uniform $1/2^n$ energy smear + destructive linear gain | $\Theta(1/n)$ variable energy + **Stochastic Resonance** on critical 3-SAT (`n=16`): noiseless `σ=0` solves **`40%` (`4/10`)** $\to$ optimal noise `σ=1.20` solves **`100%` (`10/10`)**! | Over-noisy regime (`σ >= 2.2`) melts phase-locked basin (`100% -> 80%`) |
| **4. Linear/WL Boolean `AND` Wall** | Restricting wave cavities to linear superposition | Native degree-2 $|a+b|^2$ `AND` & 3-wave cubic clause energy (**Lean Thm 12**) + **`3f` Potts oscillators**: **`6/6` (`100%`)** on frustrated 24-vertex critical 3-COL (breaking `#400`'s **`0/12`** linear-wave failure!) | Fabricating low-crosstalk programmable 3-wave mixers in hardware |
| **5. Open `L_adapt` / `L_3col` / P vs NP** | Treating linear charts as exhaustive | **Petersen–Tseitin 3-XOR UNSAT:** machine-verified exact Farkas/GF(2) proof (`y^T B=0, y^T rhs=1`); **2-QBF:** exact nested harmonic projection; **Mycielski $M_3$ (`11v, χ=4`) & $M_4$ (`23v, χ=5`, `0` triangles):** exposes global topological frustration (`0` FP) | Triangle-free Mycielski obstructions, high-treewidth CSPs, and unconditional `P vs NP` / Deutsch CTC remain rigorously OPEN |
