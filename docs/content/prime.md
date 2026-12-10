# Prime: the model this project trains on Cadence

<div class="lead">Cadence is a research library for networks that settle to an answer, written by Bernhard Mueller. Prime is the model this project trains on top of it, to decide what the Replicator's sound plates should do. This page is the whole architecture in one place: what Prime takes from Cadence, how it is trained, what the Apple GPU work looks like, what has failed, and what is still open.</div>

<div class="callout note"><strong>Status.</strong> Everything here was run in simulation on one workstation. No Prime result has been checked against a real Replicator, because none is built. Labels used: Derived (calculation), Simulated (a project model), Documented (reported by others), Design decision, Open. Numbers come from the task receipts named in each table.</div>

## The names, in one table

| Name | What it is | State |
|---|---|---|
| **Cadence** | The upstream library, `cadence-net`, MIT licence. It gives settling networks a contraction certificate, tied two-way links and centred equilibrium detuning (training by a nudge in both directions). [Source `H050`](research.html) | Used as released: version 0.11.0 |
| **Prime** | The family of models, symbolic libraries and single-process runtimes this project trains for the machine | Four software layers tested in simulation; optical core is a plan |
| **Prime-Edge** | The small member. A pattern network of 8-bit weights that fits in the machine's controller (under 60 kB) and runs the gap and timing lock | Frozen; host-tested ([details](cadence-memory.html#in-the-desktop-replicator)) |
| **Prime-Core** | The spatial member. About 25 million weights on the workstation's graphics chip (`8³` cells). It imagines shapes and drives, and it is the part meant for a future optical core | Trained in simulation; see the scoreboard below |
| **Prime-Physics** | A fast guess head inside Prime-Core (under a millisecond). It screens candidates. It never decides | Trained; not trusted for decisions |
| **Inner Eye** | Prime-Core's silent, non-verbal picture of a shape in the chamber | Part of Prime-Core |
| **Prime-Workspace** | A residual-adapter bridge from Prime's settled state into a frozen language model, so Prime can explain itself in words | Built; clean `#138` retest **Passed** (`80.8 %` vs. `50.0 %` shuffled null; `92.5 %` in `Bicameral v3`, below) |
| **PrimeOS (`v0.4`)** | Typed content-addressed symbolic, Boolean and dimensional-law engine (`Stitch`, `Szalinski`, `egglog`, `Z3`, SymPy Buckingham-Π, and M5 batched `PW v1` SDF gradients) | Built and cross-vendor audited (`65` primitives; `55` exact, `9` approximate, below) |
| **Waldorf-RSI Mind (`v3` / `v4.1`)** | Zero-KV-cache **Bicameral OPH Mind** (two certified `3×256` Metal `float4` hemispheres + Corpus Callosum + Hopf–Tonnetz Heart + self-referential fast weights `SRWM`) | `5`-hour M5 GPU overnight run (`64,800` steps) + `5`-domain `v4.1` **Passed**; wired live into `PrimeShell` |
| **PrimeShell** | Single-address-space runtime (`< 5,000` lines of code) uniting executable `DolDoc` guides, hash-chained `Score`, `≤ 3 KB` `Chord`, `PW v1` Playground, and the `410`-part WebGL2 chamber twin | Built and running locally (`holo/prime_shell.py`, `holo/prime_web.py`) |

## What Prime takes from Cadence, and what it adds

| Idea | Where it comes from | How Prime uses it | Evidence |
|---|---|---|---|
| **A settling network with a certificate** | Cadence (`certificate`) | The core is built so every row of its coupling has total weight at most 0.50. Each block is rescaled inside the forward pass, so training cannot leave the certified set. The certificate is run on the real weights | Derived. On a one-column Cadence copy of the core (62,208 units, 2.48 million links) the row mass is 0.4836, against 8,126 for the first design that failed. The certified rate is 0.588 |
| **Tied, symmetric links** | Cadence (`ep_structure`) | One matrix carries a link up one layer and, transposed, back down. A 3×3×3 stencil with one weight per channel for faces, edges and corners keeps the whole operator symmetric, so an energy exists | Derived. Free asymmetry 0.0; compatible with Cadence's structure check |
| **Error bound and abstention** | Cadence (movement over one minus the rate) | After the last settling tick, a sample whose bound stays above a tolerance is flagged instead of answered | Derived |
| **Layered tied wiring** | The earlier Cadence–Prime merge | Layers joined by tied pairs, not one bare monolith. Bare degree-3 lattices stalled at about two stored associations. Layered wiring with centred ±β seams trained every hidden seam | Documented in the programme's notes; run on the workstation (2.975 bits per character in 15 minutes, against 3.534 for a bigram) |
| **Sleep and sprout** | Added by this project (from its brain-principles probes) | A two-signal homeostat (surprise, write strain). Persistent strain after sleep grows a 5-unit and 7-unit rank pair, starting at zero so it changes nothing until trained, and never erases weights | Simulated *(note: `AUDIT-2`, 29 November 2026, flagged nine legacy standalone brain-principles scripts for weak or confounded controls in both directions; those standalone numbers are withheld from evidence until rerun under the cross-vendor gate, while `Prime-Core`'s own zero-start sprouting runs under the full scoreboard)* |
| **A determinism and separation gate** | Added by this project | `BNC_TUBE_GATE`: before epoch 1, the same input must settle to the identical state, and different worlds must stay apart | Derived. Passed at initialisation |

**What Prime does not use yet.** Cadence's local, nudge-both-ways learning rule is the plan for the small and the optical versions. Prime-Core's workstation runs use ordinary gradient descent (AdamW) through a few settling ticks. Whether the centred nudge works on the certified core is Open.

## The architecture

<div class="diagram">
<svg viewBox="0 0 900 480" role="img" aria-labelledby="pa-t pa-d" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">
<title id="pa-t">Prime-Core: three input codecs, a certified core, and a fast guess head checked by an exact verifier</title>
<desc id="pa-d">Three codecs on the left, for text, 3D shape and drive, write into one shared latent, an 8 by 8 by 8 grid of cells. The certified core settles it. On the right, a fast Prime-Physics head screens candidates and an exact verifier on the GPU checks the best ones. Passing results go back into a replay set. A frozen language model reads the state through a bridge.</desc>
<rect width="900" height="480" fill="#fffefa"/>
<g font-size="14" fill="#173630">
<rect x="20" y="40" width="210" height="84" rx="9" fill="#eef3e9" stroke="#186b60" stroke-width="1.6"/>
<text x="125" y="66" text-anchor="middle" font-weight="700">Text codec</text><text x="125" y="88" text-anchor="middle" font-size="13">frozen Qwen3-0.6B, 4-bit</text><text x="125" y="107" text-anchor="middle" font-size="13">+ 2 cross-attention blocks</text>
<rect x="20" y="148" width="210" height="84" rx="9" fill="#eef3e9" stroke="#186b60" stroke-width="1.6"/>
<text x="125" y="174" text-anchor="middle" font-weight="700">Shape codec</text><text x="125" y="196" text-anchor="middle" font-size="13">32³ signed distance + material</text><text x="125" y="215" text-anchor="middle" font-size="13">≤ 300-byte program</text>
<rect x="20" y="256" width="210" height="84" rx="9" fill="#eef3e9" stroke="#186b60" stroke-width="1.6"/>
<text x="125" y="282" text-anchor="middle" font-weight="700">Drive codec</text><text x="125" y="304" text-anchor="middle" font-size="13">36 sound ports, 6 cure masks,</text><text x="125" y="323" text-anchor="middle" font-size="13">listening rows, medium</text>
<rect x="290" y="70" width="320" height="230" rx="12" fill="#e2ede5" stroke="#186b60" stroke-width="2.2"/>
<text x="450" y="100" text-anchor="middle" font-weight="700" font-size="16">Certified core</text>
<text x="450" y="126" text-anchor="middle" font-size="13">8×8×8 cells · 384 channels · 6 layers</text>
<text x="450" y="148" text-anchor="middle" font-size="13">W = Wᵀ · row mass ≤ 0.50 · tanh neuron</text>
<text x="450" y="170" text-anchor="middle" font-size="13">tied layer pairs · achiral 3×3×3 stencil</text>
<text x="450" y="192" text-anchor="middle" font-size="13">complex SSM carries state between strokes</text>
<text x="450" y="226" text-anchor="middle" font-size="13" fill="#2f5aa0">sleep and sprout: zero-start rank units</text>
<text x="450" y="250" text-anchor="middle" font-size="13" fill="#2f5aa0">phase torus Tⁿ keeps values bounded</text>
<text x="450" y="280" text-anchor="middle" font-size="12.5" fill="#68736b">one shared latent (INS-39 law 4)</text>
<rect x="670" y="40" width="210" height="84" rx="9" fill="#f3ecd5" stroke="#8f6d10" stroke-width="1.6"/>
<text x="775" y="66" text-anchor="middle" font-weight="700">Prime-Physics head</text><text x="775" y="88" text-anchor="middle" font-size="13">guesses pressure, glass stress,</text><text x="775" y="107" text-anchor="middle" font-size="13">hold margin in under 1 ms</text>
<rect x="670" y="170" width="210" height="100" rx="9" fill="#f5e1e1" stroke="#a83f3f" stroke-width="1.8"/>
<text x="775" y="196" text-anchor="middle" font-weight="700">Exact verifier (MLX)</text><text x="775" y="218" text-anchor="middle" font-size="13">the Feynman Gate: only exact</text><text x="775" y="237" text-anchor="middle" font-size="13">scores enter the replay set</text><text x="775" y="256" text-anchor="middle" font-size="13">and the scoreboard</text>
<rect x="670" y="300" width="210" height="64" rx="9" fill="#eee6f4" stroke="#7a4f9a" stroke-width="1.6"/>
<text x="775" y="326" text-anchor="middle" font-weight="700">Prime-Workspace</text><text x="775" y="347" text-anchor="middle" font-size="13">bridge to words (#138 80.8 %, v3 92.5 %)</text>
</g>
<g stroke="#173630" stroke-width="1.6" fill="none"><path d="M230 82 H290"/><path d="M230 190 H290"/><path d="M230 298 H290"/><path d="M610 85 H670"/><path d="M775 124 V170"/><path d="M670 230 H640 V300 H610" stroke-dasharray="5 4"/><path d="M670 332 H610" stroke-dasharray="5 4"/></g>
<rect x="20" y="394" width="860" height="70" rx="9" fill="#f7f7f2" stroke="#dce1d7"/>
<text x="450" y="418" text-anchor="middle" font-size="14" fill="#33443f">Prime-Edge is a separate, frozen member: 8-bit weights in under 60 kB on the controller. It does not share weights with Prime-Core.</text>
<text x="450" y="438" text-anchor="middle" font-size="13" fill="#68736b">About 23.1 million trainable weights at first build (core 2.9 M, shape 9.0 M, text 4.3 M, drive 4.4 M, physics 2.3 M),</text><text x="450" y="455" text-anchor="middle" font-size="13" fill="#68736b">and about 25.4 million after a second physics head was added.</text>
</svg>
<p>The core is the only part meant to move to a future optical medium, so it stays small and non-verbal. Solid arrows show data flow. Dashed arrows show checking and the bridge to words.</p>
</div>

**Sizes and speed (Derived, first build).** Training with the optimiser takes 157 ms a batch of four at one settling tick and 340 ms at eight ticks. The peak GPU memory was 3.15 GB, under the 6 GB limit the project sets for itself. The fast guess head screens 256 candidates in about 0.3 ms.

## How it is trained: the flywheel

One checkpoint line grows, and nothing is allowed to rewrite its history.

1. **Propose.** Prime-Core proposes a drive for an object, and 64 candidates are screened by the fast head.
2. **Verify exactly.** The best few, and Prime's own proposal, go to the exact verifier. This is the **Feynman Gate**: only exact scores count, never the fast head's guess.
3. **Learn from the difference.** Verified results join a replay buffer. Residual errors raise a surprise signal. Persistent strain after sleep grows the sprouted rank units.
4. **Commit only on merit.** A new checkpoint is kept only if the held-out score strictly rises, no single metric falls by more than 0.02, and the contraction certificate is run again.

| What keeps the record honest | How |
|---|---|
| One checkpoint line | `latest` plus numbered best snapshots, never overwritten |
| An append-only scoreboard | Every row carries the hash of the row before it. A `verify` command re-checks the chain and every checkpoint hash. The longest chain so far has 2,241 rows |
| A score that cannot be gamed | The commit gate reads only a validation set of seen families. Unseen families and a +0.3 K drift copy are scored and reported but never used to choose |
| Four held-out benchmarks | Guess-head error against the exact verifier, text to 3D shape overlap, volumetric field overlap, and shape rebuilt from listening at +0.3 K. The composite J is the mean of the three overlaps and 1/(1 + guess error) |
| A guard against bad steps | Gradient clipping at 1.0. If any step goes non-finite, the trainer rolls back to the last commit, resets the optimiser and halves the learning rate |

**What it has done (Simulated).**

| Run | Result |
|---|---|
| 5-minute smoke test | J rose from 0.148 to 0.280. That run's best scores were selection-biased, because commits were chosen on the same set that was reported. The gate was changed to read only the validation set |
| Long run | Best validation J **0.36318**, at step 4,843. About 9,900 more steps over 330 cycles gave no numerical failure and no gain. Every cycle used its limit of four new sprout groups, so the limit, not the training time, is the ceiling |
| Same checkpoint, test set | J 0.334 |
| Optical-hardware twin, zero shot | Validation J 0.226 against 0.363 (5-bit weights, 0.05 rad phase jitter, 10,000 photons, about 68 % zero weights) |
| Optical-hardware twin, 20 minutes of fine-tuning | Validation J **0.334**. That closes 78 % of the gap. Text-to-shape overlap 0.066 → 0.308 (ideal 0.350). Still improving when stopped |

## What the Apple GPU work looks like (MLX)

The first physics scripts ran on a single CPU core for 10 to 30 minutes each, the laptop throttled, and the 26.8 GB graphics memory sat idle. The rules that followed:

- **No multi-minute CPU physics.** Everything moves to MLX on the GPU, with pure `mlx` and `numpy` (no SciPy). Slow finite-element solvers run once, offline, and their results are cached.
- **A 60-second, 6 GB dry run first.** No sustained job starts until shapes, gradients, parity, the contraction certificate and the determinism gate pass in under a minute and under 6 GB.
- **One GPU job at a time, with pauses.** A sleep between batches and a live scoreboard keep the laptop cool (GPU duty about 0.78 to 0.88).

| Technique | What it bought |
|---|---|
| **The verifier on the GPU** (duct-mode propagator, Gor'kov force, glass stress, sag, 3D overlap, 6-panel cure) | 20.9 to 22.3 times faster end to end than the CPU version. The matrix-multiply stage alone is 7 to 10 times faster. Parity with 64-bit NumPy is 2.3 × 10⁻⁶ (target 10⁻⁵). Peak 3.75 GB |
| **A precision split** | Phases up to about 170 rad, the cavity denominators and the Bessel tables are built once in 64-bit. The contractions run in 32-bit. Both backends then agree |
| **Choosing the reduction order** | A 32-bit GPU matrix product of shape (B, 1728) × (1728, 2) came out 3.5 × 10⁻⁴ off the 64-bit answer. A broadcast multiply and sum gave 5 × 10⁻⁸. Parity checks caught this |
| **Metal kernels** (`mx.fast.metal_kernel`) | Force density, a 26-neighbour steepest-descent sink and the walk to it, and `@mx.compile` on the hot loops |
| **Autograd on the drive** | Adam on the complex drive of a soft equal-volume overlap, with a stress penalty and a second pass at ten times the penalty. This is what makes data generation self-improving (below) |
| **A lazy-evaluation memory leak** | The optical twin peaked at 8.65 GB at batch 4 and at batch 8. The cause was not batch size. Each forward pass appended an unevaluated sparsity number that kept its whole activation alive. Evaluating that number when frozen cut twin evaluation from 8.51 GB to 2.74 GB |
| **Measuring streamed, not synced** | Throughput is timed over 100 batches per host sync, and single-call sync latency is reported separately |
| **A fused kernel, from the earlier merge work** | All 1,020 settling ticks in one threadgroup kernel (32 KB): 35.9 billion node-ticks a second, 9 to 29 times the launch-bound MLX version, 28 µs a settle. A different asynchronous settle matches it to 3.9 × 10⁻¹² |

The verifier's speed is what changed the plan. It labels 576 object-and-drive pairs in about 0.6 s, and about 860 labels a second when refinement is included.

## The loop: imagine, refine exactly, amortise, speak

<div class="diagram">
<svg viewBox="0 0 900 250" role="img" aria-labelledby="pl-t pl-d" xmlns="http://www.w3.org/2000/svg" font-family="system-ui,sans-serif">
<title id="pl-t">The four-part Prime loop</title>
<desc id="pl-d">Four boxes in a row joined by arrows: imagine with Prime-Core, refine exactly with the verifier and a small residual, amortise and grow into an immutable dataset, and speak through a frozen language model. A return arrow runs from the third box back to the first.</desc>
<rect width="900" height="250" fill="#fffefa"/>
<defs><marker id="pl-a" markerWidth="9" markerHeight="9" refX="8" refY="4.5" orient="auto"><path d="M0 0 L9 4.5 L0 9 Z" fill="#173630"/></marker></defs>
<g font-size="14" fill="#173630" text-anchor="middle">
<rect x="14" y="40" width="200" height="120" rx="10" fill="#e2ede5" stroke="#186b60" stroke-width="1.8"/><text x="114" y="68" font-weight="700" font-size="15">1 Imagine</text><text x="114" y="92" font-size="13">Prime-Core proposes</text><text x="114" y="111" font-size="13">a shape and a drive</text><text x="114" y="136" font-size="12.5" fill="#68736b">certified · under 1 ms</text>
<rect x="244" y="40" width="200" height="120" rx="10" fill="#f5e1e1" stroke="#a83f3f" stroke-width="1.8"/><text x="344" y="68" font-weight="700" font-size="15">2 Refine exactly</text><text x="344" y="92" font-size="13">exact physics, with a</text><text x="344" y="111" font-size="13">small learned residual</text><text x="344" y="136" font-size="12.5" fill="#68736b">gradient steps on the drive</text>
<rect x="474" y="40" width="200" height="120" rx="10" fill="#f3ecd5" stroke="#8f6d10" stroke-width="1.8"/><text x="574" y="68" font-weight="700" font-size="15">3 Amortise and grow</text><text x="574" y="92" font-size="13">verified wins join an</text><text x="574" y="111" font-size="13">immutable dataset</text><text x="574" y="136" font-size="12.5" fill="#68736b">sprout · optical twin</text>
<rect x="704" y="40" width="182" height="120" rx="10" fill="#eee6f4" stroke="#7a4f9a" stroke-width="1.8"/><text x="795" y="68" font-weight="700" font-size="15">4 Speak</text><text x="795" y="92" font-size="13">frozen language model,</text><text x="795" y="111" font-size="13">retrieval first</text><text x="795" y="136" font-size="12.5" fill="#68736b">epistemic tags kept</text>
</g>
<g stroke="#173630" stroke-width="2" fill="none"><path d="M214 100 H242" marker-end="url(#pl-a)"/><path d="M444 100 H472" marker-end="url(#pl-a)"/><path d="M674 100 H702" marker-end="url(#pl-a)"/><path d="M574 160 V210 H114 V162" marker-end="url(#pl-a)"/></g>
<text x="344" y="232" text-anchor="middle" font-size="13" fill="#68736b">what was learned goes back into step 1</text>
</svg>
<p>Invariants for every step: the core keeps its symmetry and row-mass budget, committed history is never edited, one GPU job runs at a time, the language model stays frozen, and Cadence stays pinned at 0.11.0.</p>
</div>

The loop is fixed by a one-page spec that states goals, invariants and the null each step must beat, and leaves every tuning knob to experiment. **A tie fails.** Results so far:

| Step | Pre-registered test | Result (Simulated) |
|---|---|---|
| **Data engine** | Refined drives must beat random search with the same number of exact evaluations | **Passed.** 57,600 exact labels from 2,400 new objects in 67 s, balanced across the 10 MPa glass limit, with 4,800 pairs that straddle it. Refined best score 0.182 against 0.081 for random search at equal calls; refinement wins on 97 % of objects. Gradient refinement, not more sampling, is the self-improving tier |
| **Operator-free fast screen** | On unseen shape families, log10 stress R² above 0.85 and counterfactual-pair R² above 0.8 | **Failed.** A pooled conv-and-MLP null scored 0.970 and 0.721. A physics-structured learned operator scored 0.934 and 0.631. Rule that follows: any decision near the glass limit uses the exact path whenever the operator exists |
| **Small learned residual from 20 real-style samples** | Cut held-out error against the exact path alone | **Failed with 113-param MLP (`0.166` vs. `0.092`); re-examined (`holo/prime_heart_mind_reexam.py`):** a `5`-param Ridge residual beats exact simulation in `19/20` draws (`0.0669`), while a `1`-param global offset (`0.0637`, `19/20`) and physical parameter-ID (`20/20`) edge it out on a pure loss shift. Calibration hierarchy confirmed: physical parameter-ID first, then global offset, then low-rank Ridge only if slopes beat a shuffled null |
| **Optical twin conversion** | Fine-tune within 6 GB | **Passed** (above), once the memory leak was found |
| **Uncap the sprouts** | Validation J strictly above 0.36318 on the unchanged gate | Running |
| **Language grounding (`#138`)** | Beat vanilla, random and shuffled nulls on both stress error and balanced pass/fail | **Passed on clean retest (`holo/runs/prime_workspace_receipt.json`, 50/50 cliff-balanced, zero prompt leak):** `arm2` hits `0.217` log10-stress MAE and `80.8 %` pass/fail vs. `0.329` / `50.0 %` shuffled null (`+30.8` pts) and `0.367` / `50.0 %` vanilla, with `cd.certificate` invariant (`row_mass 0.4860 ≤ 0.50`) |

### Design-Oracle basin refinement and out-of-distribution validation

In [Wave 14](insights.html), Prime's role in synthesis was sharpened into a **three-stage Design Oracle** (`--refine-diverse-starts`, Simulated):

1. **Propose diverse basins:** combine the policy head's initial guess, the incumbent best verified drive, a one-step phase-conjugate `K†` adjoint seed, and near-threshold annealed noise samples (`PrimeCore.propose_thermodynamic`, scored rapidly by the fast screen).
2. **Refine every basin fairly:** rather than comparing unrefined single-shot proposals against gradient-refined solutions (where single-shot guesses start at a disadvantage), refine all active basin starts in parallel under the `10 MPa` glass cap and log per-origin win shares.
3. **Verify and diagnose bulk geometry:** only drives cleared by the exact MLX verifier (`Feynman Gate`) enter replay or trigger commits. During evaluation, zero-parameter diagnostics track the `8×8×8` cell participation ratio (`spatial_pr`), octant finite-difference mismatch syndromes, 3D vector curl RMS, and `Tⁿ` Kuramoto phase order (`r1`/`r2`) alongside the five-check cross-vendor anti-sabotage gate (`INS-48`).

To test shape and listening generalization outside procedural programs, a small manifest-filtered subset (`30–50` rigid everyday tools and containers within a `200 MB` disk budget) from `nvidia/simready-assets` (`CC-BY-4.0`) is queued as an external out-of-distribution 3D benchmark (without mirroring the full `518 GB` repository).

### Embodied pacemaker, oracle-free Banach halting, and Sim-to-Real factorization (`INS-51`, Simulated)

Two follow-up Apple M5 MLX studies grounded in the 27,241-patch solid finite-element acoustic ensemble (`holo/ltx_physical_ai_validation.py` and `holo/heart_mind_toroidal_bench.py`, passing the five-check anti-sabotage gate `INS-48`) test how Prime's core generalizes across physical drift, sensor blackouts, and adaptive depth:

- **Boundary–bulk factorization and `ω/c` recovery:** Under a `+1.0 K` thermal shift, a boundary-only autoregressive predictor degrades `4.3×` (`NRMSE 0.127 → 0.551`) and both boundary-only models collapse on an unseen `+0.5 %` detuned wafer (`R² < −3.8`). Scaling drive frequency with sound speed (`ω/c` lock, zero retraining) restores the boundary model (`0.128`), while factoring the calibrated boundary operator `M` holds `R² = 0.999` (`NRMSE 0.014–0.028`) across every regime. Properly regularized VICReg-JEPA (EMA target + unbounded projector) avoids collapse (`PR 25.8 / 64`, `min_std 0.895`).
- **Oracle-free Banach halting and cross-modal sync:** On 400 fixed-norm queries (`‖b‖₂ = 1.50`), stopping solely via `‖h_t − h_{t−1}‖_∞ / (1 − r) ≤ 10⁻³` produces **0 / 400 bound violations** across `r ∈ {0.486, 0.720, 0.880}`, `AUROC 1.000` separating fast-damped from slow-coupled modes, and `1.11 × 10⁻¹⁶` asynchronous Chazan–Miranker order-independence. Sharing continuous harmonic-torus phase coordinates removes `38.0 ms` of 10-second `8×` cross-rate phase drift (`4.27 × 10⁻¹⁷ rad`).
- **Coupled Heart + Mind ablation (`T = 48`, 22.9 % blackouts):** Grounding a persistent `T¹⁶` toroidal pacemaker with afferent load/strain interoception (`Full Heart + Mind`, 43,777 weights) achieves the lowest 3D error overall (`0.195`) and during blackouts (`0.258` vs. `0.278` disembodied cortex) plus `0.956` early-cliff AUROC — whereas an ungrounded torus without interoception degrades tracking (`0.282`), Heart-Only fails 3D control (`1.000`), and Mind-Only misses physical cliffs (`AUROC 0.463`). Because the pre-cliff ramps were injected directly into current internal sensors, that AUROC establishes **afferent precursor observability** rather than action-conditioned anticipation; anticipating future constraint failures from candidate actions is tested next (`INS-52`, below). Details live in [Ideas from biology](biology.html#whole-body-patterns-global-pacemaker-multi-field-gating-and-stress-sensing-ins-51).

## Prime as an embodied dynamical system (`INS-52`, Design decision / Open)

Adding a global oscillator or extra sensor scalars to a world model is not enough to build an embodied intelligence. A deeper mathematical tension already sits inside Prime: **Cadence's contractive settling is designed to erase initial conditions and converge to one fixed point**, which is ideal for solving constraints, whereas **persistent working context, timing and self-calibration require states that survive across cycles without collapsing**.

`INS-52` reorganises Prime's research roadmap around the controlled interaction of **three distinct dynamical systems** while keeping Cadence's symmetric contractive core (`W = Wᵀ`, row mass ≤ 0.50, `cd.certificate`) intact at the centre:

| Subsystem | Role in Prime | Dynamical form & stability rule | Primary anchor |
|---|---|---|---|
| **1 · Living state (`m`)** | Persistent multiscale temporal context across cycles and blackouts | Bank of damped-rotational complex modes `m_{t+1} = D R(ω Δt) m_t + B e_t` with explicit amplitude capping (phase coordinates on a torus bound phase only, never amplitude or energy). Stability uses **transverse contraction** or coupled small-gain bounds rather than collapsing every orbit to one point | [Manchester &amp; Slotine, 2014](https://doi.org/10.1016/j.sysconle.2013.10.005) (`R268`), [Gu, Goel &amp; Ré, 2022](https://arxiv.org/abs/2111.00396) (`R269`) |
| **2 · Thinking state (`z`)** | Fast conditional constraint resolution and imagination | Certified contractive settling conditioned on `(m, b, g, y, u)` without forcing `m` or `b` into the same equilibrium. Certifying `‖W‖ ≤ 1` on `z` alone does not certify the coupled loop; the full nonlinear coupled stability condition must be derived and checked | Cadence (`H050`), `INS-52` |
| **3 · Regulating state (`b, s`)** | Persistent **body schema** (`y_t = h(x_t, u_t, b_t) + ε_t`), predictive **allostasis**, and safety filtering | Separates shared world physics from machine-specific calibration and slow condition drift (`b_t`, updated physical-parameters-first per `#136`, with five-way mismatch attribution: world, body, sensor, execution, disturbance). Anticipates future thermal, stress and trap margins from proposed actions before committing, filtered by **Control Barrier Functions (CBF)** strictly above inviolable `RP2350B` hardware interlocks | [Barrett &amp; Simmons, 2015](https://doi.org/10.1038/nrn3950) (`R270`), [Ames et al., 2017](https://doi.org/10.1109/TAC.2016.2638961) (`R271`) |

### Four distinctions kept strictly separate

1. **Four clocks, not one pacemaker.** Hardware timing (`150 MHz` `XIN`/`SYNC` and `ω/c` ring lock), physical field reference phase (live calibrated `M`), adaptive cognitive sensing/action rhythm (dependent on uncertainty, ring-down and trap persistence), and multiscale persistent memory (`m_t`) are four different mechanisms. Synchronization by itself does not produce intelligence or eliminate long-horizon drift.
2. **Synchronization (`r_K`) is not contraction (`q`).** The Kuramoto phase order parameter `r_K = |mean(e^{iθ})|` measures global alignment only; a complex 3D acoustic hologram intentionally requires diverse phases, so maximizing `r_K` is not a general goal, and `r_K` must **never** be plugged into a Banach convergence bound in place of the certified contraction factor `q` (`‖z_t − z_{t−1}‖ / (1 − q)`).
3. **Three meanings of energy.** Physical energy (Joules/Watts drawn, glass strain energy, thermal load), computational energy (the Lyapunov objective minimised while Cadence settles), and statistical free energy (variational inference objective) are mathematically distinct. Lowering a network's settling objective does not automatically lower electrical power or glass stress.
4. **Structured interoceptive signals allocate compute, not subjective feeling.** Seven machine-readable signals — predictive uncertainty, surprise, physical stability margin, resource cost, progress, expected information gain, and model confidence — decide whether to recall cheaply, request an informative `LISTEN` probe, or invoke deeper exact simulation, while learned safety estimates stay strictly advisory.

### Experimental priority order (Open, `INS-48` cross-vendor gated)

Rather than enlarging Prime-Core first, work proceeds through small, pre-registered simulation benchmarks on the solid-FEM chamber (starting with three starter tests: Experiments B, A and C):

| Priority | Experiment / Track | Why it comes in this order |
|---:|---|---|
| **1** | **Observability audit &amp; active perception** (`#150`, Exp B) | The sparse estimator struggles on the reverberant plate (`0.24–0.39`). Before adding weights, measure the forward Jacobian `∂h/∂x`, singular values and Fisher information against `AD7380` noise, compare regularized inverse / Bayesian filtering against compact residuals, and let Prime choose informative `LISTEN` probes `u* = argmax I(X; Y | u) − λ C(u)` ([Rainforth et al., 2024](https://doi.org/10.1214/23-STS915), `R272`) |
| **2** | **Persistent multiscale state vs. contraction** (`#151`, Exp A) | Separate multiscale complex memory `m_t` (with spatial readout replacing `ssm_step` mean-pooling and explicit amplitude bounds) from conditional contractive settling `z`, benchmarked against EMA, GRU, S4 and ungrounded-torus nulls at matched state size |
| **3** | **Persistent body schema (`b_t`)** (`#152`, Exp C-1) | Freeze shared physics while updating compact chamber calibration + slow condition state on held-out detuned wafers, cutting retraining cost and catastrophic forgetting |
| **4** | **Action-conditioned predictive allostasis &amp; CBF** (`#152`, Exp C-2) | Predict future glass stress, trap stability and calibration validity from proposed actions *before* precursors hit sensors, comparing reactive homeostasis against anticipatory allostasis + CBF projection at matched compute/probe budgets |
| **5** | **Gauge-relative phase representations** (`#153`) | Test pairwise phase correlations `z_i z̄_j`, coherence matrices and reference-normalized amplitudes under global clock/phase/gain shifts vs. spatially varying thermal detune (which is not a pure gauge shift) |
| **6** | **Adaptive cognitive rhythm** (`#153`) | Compare continuous sensing, fixed transmit/listen duty cycles and uncertainty-adaptive schedules including realistic ring-down and particle motion during quiet windows |
| **7** | **Embodied experience ↔ PrimeOS abstraction loop** (`#153`) | Feed recurring verified physical episodes into the `PrimeOS` symbolic/dimensional-law layer (`primeos_unified_primitive_v1`) so discovered equations and failure boundaries accelerate planning without ever letting simulated conjectures silently become measured facts |

### Language grounding: first failure and clean `#138` retest PASS

In the first `#127` run (26 Nov 2026), Prime-Workspace tied the shuffled-pairs null on pass/fail (`0.812` vs. `0.812`) because `"Drive: <kind>"` leaked class priors into the prompt, mean-pooling collapsed spatial rank (`PR 4.9 / 384`), `gamma = 0` starved the adapter, `SIGReg` drowned `NTP` gradients, and unparseable outputs fell back to the majority prior.

After fixing all five defects (`K = 8` spatial octant tokens, `gamma = 0.1`, stripped prompt labels, balanced step-0 gradient norms, `50/50` cliff-balanced evaluation, and worst-case `0.0` scoring on parse failures), the clean **`#138` retest** (`holo/runs/prime_workspace_receipt.json`, `5.07 GB` peak Metal RAM, `539 s`, `Prime-Core` SHA-256 hash untouched, `cd.certificate` `row_mass = 0.4860 ≤ 0.50`) **PASSED**:

| Arm (`#138` 50/50 cliff-balanced unseen-family exam) | Parse rate | Stress error (log10 MAE) | Pass/fail accuracy | IoU MAE |
|---|---:|---:|---:|---:|
| Vanilla Qwen3 (`arm0`) | 1.00 | 0.367 | 0.500 | 0.158 |
| Direct residual overwrite (`arm1` &amp; `arm3a` random R) | 0.00 | 4.173 | 0.000 | 0.934 |
| Shuffled-pairs null (`arm3b`, zero prompt leak) | 1.00 | 0.329 | 0.500 | 0.066 |
| **Plato's Key + LLM-JEPA residual adapter (`arm2`)** | **1.00** | **0.217** | **0.808** | **0.064** |

Direct residual overwrite (`arm1`) still breaks decoding (`parse 0.00`), confirming a residual adapter (`arm2`) is required, and the slow `H-JEPA` head on the frozen core still trails its copy baseline (`0.271` vs. `0.108`).

### Re-examining earlier negatives and Heart + Mind inside certified `ContractiveCore` (`holo/prime_heart_mind_reexam.py`, Simulated)

Running four 5-check-gated Apple M5 MLX studies directly on the `57,600`-label `prime_loop` dataset and real `cadence-net 0.11.0`-certified `ContractiveCore` weights (`holo/runs/prime_heart_mind_reexam_receipt.json`, `221 s`) separated genuine limits from earlier experimental bugs:

- **Counterfactual residual-reuse (`Exp R1`):** Replacing mean-pooled geometry (`PR 1.02`) and raw `softplus` MPa with `K = 8` spatial octants (`PR 3.08`) and `log10` stress on cliff-balanced data flips full-range counterfactual residual-reuse on unseen families from **`R² = −1.624`** (old raw-MPa surrogate) to **`R² = +0.8985`** (`85.8 %` pass/fail) while nearly doubling volumetric IoU `R²` (`+0.369 → +0.654`) and lifting factual stress `R²` to `+0.9646` (`93.0 %` pass/fail).
- **Real certified `ContractiveCore` + Grounded Heart + Mind (`Exp R3`):** Across 4-stroke unseen-family sequences with `25 %` geometry blackouts (`cd.certificate` verified before and after training on all three arms): legacy mean-pooled `ssm_step` stays incoherent (`kuramoto r₁ = 0.100`, `spatial_PR = 2.35`, blackout `R² = 0.9368`); ungrounded `K = 8` octant SSM without interoception worsens blackout tracking (`r₁ = 0.131`, blackout `R² = 0.9315`); grounding `T⁶⁴` with afferent interoception and bounded Larkum apical drive (`heart_mind`, `row_mass = 0.4296 ≤ 0.50`) locks into the healthy Kuramoto band (`r₁ = 0.429`), raises `spatial_PR` to **`4.03`** (`+71 %`), and achieves the best overall (`0.9411`) and blackout (`0.9450`, `MAE 0.0562`) stress `R²`.
- **Continual `5/7` rank sprouting vs. proper `30 %` erasure (`Exp R4`):** Adapting a certified core from 4 shape families to 4 unseen families, zero-start `5/7` sprouting (`core.sprout_pair`, `cd.certificate` invariant before and after at `row_mass = 0.4408`) with consolidated base coupling edges out both vanilla fine-tuning and proper `30 %` coupling erasure on Task A retention (`0.0659`), Task B mastery (`0.0627`), and mean A/B MAE (`0.0643` vs. `0.0661` / `0.0654`).

## Unified personal-and-machine architecture (`INS-53`, Design decision / Open)

`INS-53` unifies Prime's chamber world model with the project's broader settling-learner, host-telemetry and voice research architecture under one modular blueprint grounded in [Yann LeCun's autonomous machine intelligence architecture](https://openreview.net/forum?id=BZ5a1r-kVsf) (`R273`), somatic interoceptive self-modelling ([Seth &amp; Tsakiris, 2018](https://doi.org/10.1016/j.tics.2018.08.008), `R274`), predictive allostasis (`R270`), and the open streaming **Kyutai `Mimi`** audio codec ([Défossez et al., 2024](https://arxiv.org/abs/2410.00037), `R275`).

### Three-object storage split: `Medium`, `Score`, and `Chord`

To keep long-lived identity portable across hardware upgrades and model swaps without retraining from scratch, Prime separates three strictly distinct objects (`#155`):

| Object | Role &amp; size | Persistence rule |
|---|---|---|
| **Medium** | Frozen, swappable pretrained foundation codecs (`Qwen3-0.6B-4bit` verified in `#138`; frozen `Mimi` for audio) | Weights stay frozen; swapping the Medium upgrades language or audio fidelity without touching stored truth |
| **Score** | Append-only, hash-chained ledger of verified chamber receipts, telemetry, and feedback | **Sole source of truth.** Cross-machine sharing replays verified Scores and chamber-independent `.holo` / `PrimeOS` laws rather than averaging neural weights |
| **Chord (`key · chord · tone`)** | Compact `~3 KB` summary factored across three timescales: slow dispositions (**key**, weeks), task/session context (**chord**, hours), and live working phase (**tone**, seconds) | Tagged with the active Medium and wafer hash; replacing a Medium or glass wafer invalidates the Chord and re-derives it cleanly from the Score during offline sleep |

### Four organs, operational computational feeling, and grounded sleep

Mapping LeCun's six-module cognitive blueprint (`R273`) onto Prime's contractive dynamical core yields four cooperating organs running across four strict latency tempi (see [Compute, sensing and control](compute-control.html#one-contract-files-verbs-and-the-machine-interface)):

1. **Head (world model &amp; perception):** maps boundary measurements and bulk 3D structure through the certified symmetric core (`W = Wᵀ`, row mass ≤ 0.50), enforcing overlap consistency across patches and modalities.
2. **Heart (trainable critic, regulatory state &amp; budget governor):** combines predictive allostasis (`R270`, `R274`) with LeCun's operational view of computational emotion (`R273`) — **the critic's anticipated outcome cost before an action is taken** — paired with a **three-field settling readout** `[settled state s*, settling velocity |s_t − s_{t−1}|, equilibrium strain ‖∂E/∂s‖]`. A lightweight **"dozing-cat" activation-budget governor** stays near-idle when surprise is low and wakes deeper settling, active `LISTEN` probing, or exact MLX verification only when reducible surprise or risk rises, balancing four operational drives: **Curiosity** (reducible surprise), **Care** (physical safety and operator intent), **Competence** (calibration accuracy), and **Restraint** (hard stress, power, and autonomy limits).
3. **Limbs (unified nerve descriptor):** connects Replicator `MachineBackend`, workstation host telemetry, and audio streams through one declarative contract (`afferent`, `efferent`, `reflexes`, `tempo`, `scope`), keeping sub-millisecond hardware interlocks inviolable below all neural layers.
4. **Grounded sleep:** offline consolidation replays verified **Score** records and grows zero-start `5/7` rank pairs (`Exp R4`) only under persistent write strain, preferring grounded replay over ungrounded synthetic dreaming.

### Developmental faculty staging and four-grade graduated autonomy

- **Staged faculty growth (`#156`, Open):** rather than training every capability in an undifferentiated pool, Prime orders training by functional dependency: **Stage 1** block-concentrated sensorimotor reception and certified contractive foundations → **Stage 2** spatial/multiscale latents, field separation, and reducible-surprise active routing → **Stage 3** inverse counterfactual planning, self-study of verified `PrimeOS` laws, and graduation judging through the Feynman Gate. Because simple commutative writes are order-independent, staging is benchmarked specifically on path-dependent consolidating learners (`#156`) against shuffled and all-at-once controls.
- **Four-grade graduated autonomy (Design decision):** every embodied actuator climbs an explicit trust ladder — **Grade 1 Listen** (passive sensing and logging) → **Grade 2 Predict** (shadow proposals scored offline) → **Grade 3 Act with Consent** (operator approves bounded actions) → **Grade 4 Delegated** (bounded autonomous runs inside hardware interlocks and CBF filters) — with automatic demotion on any serious safety or prediction violation.

### Audio-native voice research line (`Open`, `#157`)

Alongside the text bridge (`#138`), Prime's pre-registered voice research line pairs a frozen `12.5 Hz` **Kyutai `Mimi`** split semantic/acoustic neural audio codec (`R275`) with the sparse certified settling backbone to test two falsifiable hypotheses without brittle hand-authored emotion tags:

- **`H1` (context-conditioned expressiveness, Open):** clamping conversation history and Heart regulatory state predicts held-out `Mimi` audio tokens strictly better than context-blind (shuffled/blank) and untrained-backbone controls.
- **`H2` (sparse-chord compute efficiency, Open):** sparse-chord activation matches a parameter-matched dense transformer on identical `Mimi` tokens within a pre-registered margin at measurably lower active compute per token on Apple M5 MLX.

No measured audio receipts exist yet; both hypotheses stay **Open** until cleared under the `INS-48` five-check cross-vendor gate.

### Nested Hopf-torus &amp; Tonnetz Heart geometry and executable Prime Shell (`INS-54`, Design decision / Open)

Two mathematical constructions refine the Heart's persistent state beyond a flat phase-only torus (`INS-52`), paired with a compact single-process runtime:

- **Nested Clifford tori via the Hopf fibration (`S³ → S²`, [Urbantke, 2003](https://doi.org/10.1016/S0393-0440(02)00121-3), `R301`):** grouping coupled Heart oscillators into energy-normalized complex doublets `(z₁, z₂) ∈ S³` (`|z₁|² + |z₂|² = 1`) automatically bounds amplitude and energy while foliating `S³` into concentric nested tori `T²(η)` indexed by energy-partition latitude `η = arctan(|z₂| / |z₁|)` (**key**). The Hopf map `π(z₁, z₂) = (2 Re(z₁ z̄₂), 2 Im(z₁ z̄₂), |z₁|² − |z₂|²) ∈ S²` is strictly invariant under global carrier-phase shifts `(z₁, z₂) ↦ e^{iγ}(z₁, z₂)` (separating relative **chord** geometry on `S²` from fast carrier fiber phase `γ` **tone**).
- **Toroidal Tonnetz simplicial coupling (`T²`, [Tymoczko, 2006](https://doi.org/10.1126/science.1126287), `R299`; [Cohn, 1997](https://doi.org/10.2307/843761), `R300`):** mapping 12 Heart modes onto Euler's toroidal Tonnetz (`12` nodes, `36` edges, `24` triangular 2-simplices, Euler characteristic `χ = 0`) provides a gauge-invariant **triadic frustration / consonance** diagnostic complementing equilibrium strain `‖∂E/∂s‖`, together with single-edge minimal-motion (`P / L / R`) transitions across operating postures. **Status: Open** — both Hopf nested tori and Tonnetz simplicial coupling must beat flat `Tⁿ`, unstructured 3-regular, and GRU/S4 nulls at matched parameter count (`#151`, `#153`).
- **Executable documentation, multimodal Playground &amp; Bicameral Internal Dialogue (`#155`, `#159`, `#156`):** following bare-metal single-address-space OS principles, `holo/doldoc_index.py` ingests all Replicator and Observer Patch Holography (`OPH`) Markdown guides as **executable** grounded cards verified live against `system_constants.json`, `insights.json`, and `PrimeOS v0.4` primitives; `holo/prime_playground.py` provides a `50–300 B` `PW v1` 3D forge with overlapping OPH patch games; and `holo/waldorf_overnight.py` tests a **zero-KV-cache, GPU-SRAM-resident Bicameral Mind** (two independent `cadence-net 0.11.0`-certified hemispheres conferring across a Corpus Callosum OPH collar with sleep-gated `5/7` auto-growing and Feynman-gated dormant synapse pruning) alongside a local web console (`holo/prime_web.py` / `prime_web.html`).

## `PrimeOS v0.4`: learning the mathematical language above `PW v1` (`#144`, `#145`, Derived / Simulated)

Before `PrimeOS`, refining a procedural `PW v1` shape optimized continuous parameters inside the fixed bytecode family from which it was retrieved, without discovering reusable structural macros or dimensionless physical laws. Keeping the deterministic `PW v1` bytecode VM (`holo/procedural_worlds.py`) strictly untouched, `PrimeOS v0.4` adds four independently audited layers (`holo/runs/primeos_v4_integrated_receipt.json`, `holo/runs/math_discovery_v2_receipt.json`, `holo/runs/pw_l3_laws_receipt.json`, `holo/runs/mlx_chaotic_gpu_receipt.json`):

| Layer | Mechanism | Audited result (Derived / Simulated) |
|---|---|---|
| **1 · Typed macro contracts &amp; e-graph saturation** (`holo/pw_library.py`, `holo/pw_symbolic_engines.py`) | Content-addressed `AbstractionContract` library combining `stitch-core` corpus compression, `Szalinski` loop recovery (`POLAR(8)` compressed `23 → 2` AST nodes), `Ruler` characteristic-vector rule synthesis (`26` verified rules, `14` counterexample-rejected), and `egglog` equality saturation with a hard type wall between exact algebraic identity and bounded physical tolerance (`approx_phys_equiv`) | `840` randomized fuzz cases with **0** unsound rewrites; counterexample regression bank blocks over-generalizations automatically |
| **2 · Minimal Boolean axiom basis &amp; canonical representations** (`holo/math_discovery_v2.py`) | Compresses `25,532` discovered Boolean identities (`4,103` canonical pairs) into a Z3-proved **`26`-axiom bounded-saturation covering basis** (`22` strictly irredundant + `4` needed within `6` `egglog` iterations), paired with reduced ordered BDDs (`ROBDD`), Möbius algebraic normal form (`ANF`), and structure-blind GF(2) parity detection | **`982×` basis compression** (`26/26` Z3-proved, `25,532/25,532` covered); exact parity across all `65,536` four-variable Boolean functions; `1,200` random CNF fuzz checks with `0` solver mismatches (`0.125 ms` vs. `228 ms` `Cadical153` on Tseitin parity UNSAT; `+1 ms` ceiling on random 3-SAT where parity blocks are absent) |
| **3 · Buckingham-Π dimensionless physical laws** (`holo/pw_l3_laws.py`) | Exact `sympy.Matrix.nullspace()` dimensional-homogeneity validator and `egglog` `DimExpr` canonicalizer across three chamber solvers (`stiffness_log10`, multi-`c` First-Born scattering, and `ExactVerifier` stress design gates) | On disjoint slender-beam extrapolation (`OOD_Slender` `t/L`), dimensionless `Π` regression reaches **`0.0412` MAE** vs. **`0.2459`** for dimensional Ridge (`5.97×` lower OOD error, tracking the `0.0352` Euler–Bernoulli analytic bound) |
| **4 · Unified verified library &amp; chaotic M5 SDF gradients** (`holo/kimi_contract_bridge.py`, `holo/mlx_pw_chaotic.py`) | Merges symbolic and geometric discoveries into `primeos_unified_library_v2.json` under a leak-free unseen-target description-length check, paired with vectorized Apple M5 Metal `PW v1` SDF evaluation and fused `mx.value_and_grad` continuous macro optimization | **`65` primitives** (`55` exact, `9` `approx_phys_equiv`, `1` unverified rejected); **`156,500` geometries/s** at batch `256` (`4.0 × 10⁻⁹ m` parity vs. 64-bit reference across `360` programs; `2.22 × 10⁻⁸` relative gradient error) |

## Bicameral OPH Mind (`v3`) and Self-Referential `Waldorf-RSI` (`v4` / `v4.1`, Simulated)

### Fixing multi-task collapse from `v2` to `Bicameral v3`

The initial `v2` bicameral pre-flight (`holo/runs/waldorf_preflight_receipt.json`) exposed four subtle multi-task failure modes: unweighted `stress` + `IoU` mean-squared error drowned `IoU` gradients by `~200×` (leaving `IoU` worse than an untrained network), passing `u_left = 0` starved the Left Auditor during physical inference, an unnormalized Euclidean Callosum penalty allowed projection weights to shrink toward zero (collapsing OPH text Top-1 retrieval from `0.375` to `0.125`), and pruning read the unseen-family split directly.

Rebuilding the trainer as **`BicameralOPHStudent v3`** (`holo/waldorf_overnight.py`, `holo/runs/waldorf_v3_preflight_receipt.json`, `2.93M` weights vs. `2.91M` monolithic control) eliminated all four defects:

- **Zero-leakage three-way split &amp; real `768`-unit Metal SRAM kernel:** strict `train` (`2,048`) / `val_tune` (`384`) / untouched `test_unseen_family` (`384`, evaluated once) separation, running on a custom `3 × 256` `float4` threadgroup-SRAM Metal kernel (`3,072 B` per context inside M5's `32 KB` SRAM limit, **`0 B` KV-cache**, `3.91×` forward speedup) with a custom `.vjp` adjoint verified to `2.54 × 10⁻⁶` against MLX autodiff.
- **Buckingham-Π Left Auditor, unit-normalized Callosum &amp; trajectory readout:** `H_L` receives non-leaking dimensionless geometry and Buckingham-Π invariants (`PrimeOS`), `K = 8` `OctantProj` preserves spatial rank (`PR 12.25`), and depthwise settling-loop readout ([Mixture-of-Loops Attention](https://arxiv.org/abs/2611.34923), `R264`) plus three-colour observables feed the physics head. Across three Corpus Callosum debate rounds on unseen families, error drops monotonically from Round 1 (`0.06064`) to Round 3 (`0.05869`), OPH text Top-1 rises to **`0.7361`**, `IoU` MAE drops to **`0.02756`** (vs. `0.05663` untrained), self-critic accuracy reaches **`98.2 %`**, and Feynman-gated sleep pruning reaches **`36.15 %` symmetric sparsity** (`cd.certificate` `row_mass = 0.406 / 0.369 ≤ 0.50`).
- **Live `Qwen3` Layer-16 residual steering (`arm2`):** injecting `z_plato` into frozen `Qwen3-0.6B-4bit` Layer 16 on `80` unseen-family cliff items hits **`92.5 %` pass/fail (`0.0957` log10-stress MAE, `0.0380` IoU MAE)** against `50.0 %` (`0.298`) for vanilla `Qwen3` and `52.5 %` (`0.310`) for shuffled pairs. *(Strict gate note: `v3` preflight held `preflight_pass: false` solely because at `36.15 %` sparsity its raw `90.62 %` cliff accuracy trailed the dense `1,200`-unit `1.12M`-synapse monolithic control's `90.89 %` by a single test item.)*

### Self-Referential Weight Matrices (`SRWM`), Piecewise Novikov renewal &amp; the 5-hour M5 run (`Waldorf-RSI v4` / `v4.1`)

To let Prime adapt its own fast inference rules online without growing a KV-cache or unfreezing slow certified weights, **`WaldorfRSIMind v4` and `v4.1`** (`4.16M–4.68M` weights; `holo/runs/WALDORF_RSI_MORNING_REPORT.md`, `holo/runs/waldorf_rsi_v4_1_receipt.json`) embed a **differentiable 2-Pass Kaczmarz / Delta-Rule Self-Referential Weight Matrix (`SRWM`)** grounded in Schmidhuber, Schlag and Irie's fast-weight programme ([Schmidhuber, 1992](https://doi.org/10.1162/neco.1992.4.1.131), `R302`; `R303`; [Schlag, Irie &amp; Schmidhuber, 2021](https://arxiv.org/abs/2102.11174), `R304`; [Irie et al., 2022](https://arxiv.org/abs/2202.05780), `R305`) together with three verified mathematical stability laws (`coordination/DOOB_LEVY_PATH_INTEGRAL_RSI_SPEC.md`):

1. **Piecewise Novikov Wake–Sleep Compositional Stability (`Derived` / `Simulated`):** an unconstrained `SRWM` blows up over `1,000` regime-flipping steps (`max ‖W‖₂ = 647.3`, error `1.480`), while forcing strict single-step contraction (`≤ 0.48`) at every online fast-weight write cripples adaptation (`error 1.974`). Applying **piecewise Novikov renewal** — bounded step increments during finite `Wake` windows (`‖W‖₂` allowed up to `~7.4`) followed by spectral renewal and rollback gating at `Sleep` boundaries — keeps `max ‖W‖₂ = 7.01` globally bounded across `1,000` steps and cuts settled regime error **`2.1×–3.1×` (`0.635`)**.
2. **Doob `h`-transform log-Bellman guidance (`Derived` / `Simulated`):** framing future constraint feasibility via Doob's harmonic `h`-transform (`P_h(t, x, y) = P(x, y) h(t+1, y) / h(t, x)`, mathematically a probabilistic conditioning / optimal-control drift `b + σσᵀ ∇ log h`, never physical retrocausality) and training `SRWM` online in log-space cuts expected search steps **`15.9×`** (`320.8` vs. `5,096.5` ordinary stochastic on `15` unseen `N = 24` graphs) and halves the empirical exponential slope (`0.400 → 0.232`), while honestly confirming that approximate `h`-guidance alone remains exponential without exact structural contraction.
3. **Tempered Lévy–Itô jump-diffusion vs. Gaussian or pure Cauchy (`Simulated`):** Kolmogorov–Smirnov testing across `919` real Apple M5 discovery steps rejects both pure Brownian noise (`p < 0.01`) and pure infinite-variance `α = 1` Cauchy jumps (`p = 0.0000`, reconciling `R307`), measuring a finite-variance heavy tail (**Hill exponent `α̂ = 2.601`**, `79 %` signed drift cancellation). Conditioning escape scale on `(cancellation_ratio, unsigned_strain, stagnation)` cuts deceptive-basin evaluations **`3.35×`** over Brownian search.

Running **`Waldorf-RSI v4` for `282.8` minutes (`64,800` GPU steps, `360` Wake–Sleep cycles, `0.31 GB` peak Metal RAM, `56.1 %` sparsity, `0.0 %` hash-mining compute)** discovered **`1,281` verified coherent operators** across `4,320` closed-loop frontier experiments (`3,679` verified wins vs. `2,712` uniform random). Warm-starting **`v4.1`** across five strictly unseen domains (`holo/runs/waldorf_rsi_v4_1_receipt.json`, `all_ins48_gates_pass: true`, now wired live into `PrimeShell` at `holo/prime_shell.py`) beat every non-circular control:

| `Waldorf-RSI v4.1` 5-domain unseen exam | 5-domain composite | Unseen 3D stress MAE (`pass/fail`) | Unseen 6-way regime / trap acc | Unseen `Szalinski` verified exec | **Unfamiliar meta-rules (`0` train exposure) MAE / cliff acc** | Unseen Lippmann–Schwinger wave fidelity |
|---|---:|---:|---:|---:|---:|---:|
| Untrained null | 0.241 | 0.275 (`50.0 %`) | `16.7 %` / `7.5 %` | `0.0 %` | 0.779 / `56.6 %` | −0.476 |
| Monolithic (no `SRWM`) | 0.602 | 0.109 (`85.9 %`) | `97.9 %` / `98.9 %` | `21.9 %` | 0.784 / `50.0 %` | +0.596 |
| Bicameral Waldorf (no `SRWM`) | 0.610 | 0.073 (`89.1 %`) | `98.4 %` / `98.9 %` | `25.0 %` | 0.843 / `48.8 %` | +0.589 |
| **`Waldorf-RSI v4.1` (Bicameral + `SRWM`)** | **0.664** | **0.073 (`89.6 %`)** | **`98.4 %` / `98.9 %`** | **`24.2 %`** | **0.603 / `72.9 %`** (`v4` zero-shot: **0.505 / `77.3 %`**) | **+0.593** |

## Audiovisual-to-physical world modelling: `LTX-2` × `WaveWorld` benchmarks (Simulated)

To test whether open-weight audiovisual foundation models ([Lightricks `LTX-2`](https://huggingface.co/Lightricks/LTX-2), `H053`) can be grounded in a controllable wave-matter chamber — and reciprocally, whether Prime's physics verifiers can supervise video–audio rollouts — three leak-audited Apple M5 MLX studies were executed (`holo/ltx_rigor_ablations.py`, `holo/waveworld_ltx2_integration.py`, `holo/best_of_everything_ltx_bench.py`; full write-ups in `papers/ltx_replicator_executive_note.html` and `papers/ltx_replicator_research_brief.html`):

1. **Equal-information observer factorization (`holo/runs/ltx_rigor_ablations_receipt.json`):** predicting nonlinear interior 3D acoustic intensity `|p_bulk|²` purely from passive boundary echoes (zero test-time drive leakage) across the 5-wafer `27,241`-patch solid-FEM ensemble. Given the **exact same `16` noisy (`20 dB` SNR) boundary probes** on an unseen detuned wafer (`Wafer 4`), observer-factorized calibration achieves **`0.339 / 0.396` NRMSE** against **`1.093 / 1.016`** for a 16-shot fine-tuned domain-randomized autoregressive model and **`1.269 / 1.191`** for direct real Ridge (**`2.6×–3.7×` lower error**). Under 4-dead-sensor dropout with **zero** interior probes, factorization holds **`0.242`** vs. `0.766` (`3.2×` lower) — matching the bounded operator-correction principle independently demonstrated in molecular spectroscopy by `SHINE` ([Castro-Miyashiro et al., 2026](https://arxiv.org/abs/2611.38322), `R309`).
2. **Five-seed blackout memory &amp; anticipatory drop warning:** across `25 %` contiguous exteroceptive blackouts with LayerNorm and skip-connection parity, a damped `Complex LRU` (`|λ| ≤ 1`, `49.2k` weights) beats a parameter-matched `GRU + Interoception` baseline (`59.6k` weights) on blackout tracking (**`0.108` vs. `0.128` NRMSE**, `p = 0.0037`, `4.1×` lower than a static MLP), while afferent interoception lifts pre-drop warning on still-trapped frames (`κ ≥ 0.28`) from `9.3 %` (Mind-Only GRU) to **`96.0 %` Recall at `5 %` false-positive rate**.
3. **Official frozen `Lightricks/LTX-2` Audio VAE (`21.3M` weights, `4.17 ms/clip`) + non-oracle rollout verifier (`holo/runs/waveworld_ltx2_receipt.json`):** mapping `160 kHz` bead-scatter Doppler and piezo load explicitly into derived `32×64×2` baseband spectrograms (`60`-epoch parity, action-only leak AUROC `0.526` near chance), frozen pretrained `LTX-2` Audio VAE latents beat an identical random-init architecture by **`15.1–18.6 %`** across in-distribution, blackout, and audiovisual OOD splits (`+0.18–0.23 R²` on action-matched perturbations), while scoring candidate continuations with a non-oracle reverse dynamics verifier cuts trajectory rollout error by **`78.7 %` (`0.70 mm` vs. `3.30 mm`)**.
   - *Candid trade-offs kept visible:* at small sample counts (`N = 48–192`), a `332k`-weight domain scratch AV-CNN still outperforms unadapted frozen `LTX-2` Audio VAE latents, and audio-only OOD slightly regresses (`0.504` vs. `0.446`), directly motivating joint `LTX-2` Video+Audio VAE (`94` encoder tensors already schema-verified in pure MLX) + `ICLoraPipeline` action-conditioned LoRA fine-tuning.

## Coherent combinatorial settling &amp; lessons from the finite-lattice `P vs. NP` programme (Derived, Simulated, and Open)

Alongside continuous 3D field synthesis, a companion research track asks how far **symmetric local constraint settling and wave–algebraic hybrids** can go on discrete combinatorial inversion (`1-in-3 SAT`, `3-SAT`, `Dense MQ`, `3-Colouring`, and toroidal Boolean circuits), backed by a `141`-theorem (`zero sorry`) Lean 4 formalization (`FiniteLatticeDR.lean`) and machine-verified Replicator syntheses (`coordination/COHERENT_COMPUTATION_BRIDGE.md`, `coordination/TOROIDAL_BOOLEAN_OPTICAL_SYNTHESIS.md`, `coordination/ELEMENTARY_KNOT_LAWS_SYNTHESIS.md`, `coordination/GRAM_SDP_EXPANSION_COLLAPSE_LAWS.md`, `coordination/FRACTAL_RELATIONAL_COLLAPSE_LAWS.md`).

<div class="callout note"><strong>Strict scientific boundary.</strong> This programme does <strong>not</strong> claim to have proved <code>P = NP</code> or to break cryptographic functions by analog waves. Every theorem, simulated regime win, refutation counterexample, and remaining exponential barrier is separated explicitly below so Prime inherits only verified mathematical laws.</div>

### 1. What is unconditionally proved (`Derived`, machine-checked)

- **Soundness of finite degree-3 lattice settling (`Lemmas L1–L3, L5–L6`):** any Boolean circuit `C` compiles in `O(|C|)` into a degree-3 edge-vertex lattice with symmetric 3-port scatterer `S = 2 P_consensus − I` (`S² = I`, eigenvalues `{+1, −1, −1}`). Lifted port-space Douglas–Rachford (`T_DR`) admits **zero spurious fixed points**, and deterministic `O(|C|)` readout yields **zero false positives**; all complexity concentrates cleanly on convergence time (`Lemma L4`).
- **Algebraic syzygy contraction (`Lean Theorems 7.22–7.24, 7.27`):** lifting without algebraic contraction fails on dense parity/polynomial cores (`coset flat pinhole`). Degree-2/3 coset-invariant syzygies (`WaveI` / `WaveK2_128bit`) collapse `DenseMQ` search spaces by **`22,654×–103,557×`** (`n = 28` solved `100 %` in `278 ms`, crossing over compiled `FES` by `7×–25×` for `n ≥ 28`), while bidirectional `Contraction ↔ Wave ↔ Reuse-Gated Expansion` (`Theorem 7.27`) reaches **`91.7 %`** vs. `41.7 %` one-shot sequential contraction at equal `50 ms` budget.
- **Approximate-rank Boolean readout &amp; quantitative `TailMin` progress (`Theorems 1 & 2`, `FRACTAL_RELATIONAL_COLLAPSE_LAWS.md`):** on the nullspace Gram spectrahedron `S_SDP = {G = N₀ Q N₀ᵀ ⪰ 0 : diag(G) = 1}` (`A_full G = 0` to machine precision), defining excess dimensional strain `T(G) = ∑_{k≥3} λ_k(G)` proves that **exact rank-2 is unnecessary**: whenever `T(G) ≤ 1 / (16 m²)` (inside `T*(m) ≈ π² / (2 m²)`), unit-circle normalization satisfies `max_c |r̂_c| ≤ T / (1 + √(1 − T))` (`0 / 245` empirical violations) and deterministic `O(N log N + N m)` all-semicircle decoding recovers an exact `1-in-3 SAT` witness **`100 %` (`94 / 94` below `T*(m)`)**. Furthermore, every concave `TailMin` step decomposes to `8.9 × 10⁻¹⁶` precision into a nonnegative Frank–Wolfe gap plus an eigenspace-rotation bonus `κ_t ≥ (λ₂ − λ₃) ‖sin Θ‖_F² ≥ 0` (`45 / 45` steps).

### 2. Five architectural laws transferred directly into Prime and wave hardware (`Simulated` / `Derived`)

| Law | Verified finding &amp; counterexamples caught | How Prime &amp; Replicator use it |
|---|---|---|
| **1 · Coherence ≠ Truth (`r = −0.531`)** | Across `504` trajectories, raw phase-lock correlates **negatively** with verified solutions (`false attractors` lock at `~0.95`); soft-amplitude ODEs cheat `UNSAT` by radial shrinkage (`|z_i| = 0.37`), undamped `S²` cheats via 3D regular tetrahedra (`r_c = 0`), passive reciprocal `I − S_eff` (`S = Sᵀ ≠ S†`) fails `0 / 24` from reactive curl until projected to `I − Re(S_eff)` (`87.5 %` with damped `S² → S¹`), and bare 3-wave lasers trap at `θ = π/3` unless tangential Miri 3PDC sits in `d/6 < κ₃ < d` | High internal coherence or laser lock **never** certifies an answer; every output passes the external `Feynman Gate`, and high lock + residual mismatch triggers **targeted strained-cluster escape kicks** (`A15`: `98.2 %` on `220` critical 3-SAT instances; `A08`: `20/20` at `n = 200` in `46.5 ms` using bit-exact CSR `O(deg)` 2-body memory, `3.2×–4.3×` faster than dense `O(n²)`) |
| **2 · Geometric collar width vs. algebraic rank (`OPH` + `R306` + `REV-1`)** | Multi-observer exact boundary exchange solves `100 %` of SAT and certifies `100 %` of UNSAT in **`O(N · 2^w)`** when OPH collar width `w ≤ 12` (`≤ 512 B` messages), while OpenAI's Lean-4-formalized Euclidean tensor spectrum ([OpenAI, 2026](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf), `R306`) proves sharing a bit across sites `S` costs the convex-hull **mean width `W(S)`** (half-perimeter on 3-site triangles). Crucially (`REV-1`), when `OPH12` hit `0 %` (`collar = 14`) on `N = 36..48` 3-regular locked expanders, lifting from local truth tables to global linear nullspace `ker(A_full)` (`GramSDP`) solved **`100 %` in `13.3–15.3 ms`**, and quotient `RelMP_Affine` solved `W = 100` (`2¹⁰⁰`-state) parity seams in **`0.40 ms`** — whereas bent inner-product cuts carry full `2^k` singular rank | Separates geometric cut width from algebraic rank across `M01`/`M05` boundary patches and `Prime`'s Corpus Callosum: factor global linear wave/parity constraints in nullspace first instead of brute-forcing boundary wires |
| **3 · Concave rank squeezing, Farkas UNSAT duals &amp; `SRWM` relational discovery** | Smooth `TailMin` collapses rank `16.4–18.3 → 2` (`100 %` at `N = 48` positive 1-in-3 SAT vs. `0 %` naive Top-2). Plain `S_SDP` emits `O(d³)` Farkas UNSAT certificates on `218 / 233` `N = 12..18` UNSAT instances, and 3-site fractal triangle cuts (`G_ij ± G_jk ± G_ki ≥ −1`, matching `R306`'s triangle price) refute the remaining **`15 / 15` (`100 %`)**. On high-nullity compiled critical 3-SAT (`N = 106..144`, `nullity 31..42`), selective Level-2 pair-product moment matrices (`|P| ≤ 32`) solve `100 %` of `n = 6, 8` SAT and emit machine-checked SoS Farkas UNSAT proofs (`6 / 6` where `SDP1` got `0 / 6`), with `Waldorf-RSI v4.1`'s online `SRWM` discovering high-leverage pairs at **`76.6 %` vs. `48.8 %` `SRWM OFF`** and closing **`4 / 4`** unseen instances end to end | Gives `Prime` both verifiable `UNSAT`/infeasibility certificates (never only heuristic timeouts) and a general mechanism — birthing selective collective pair observables when first-order strain stalls — without changing neural weights |
| **4 · Optical–symbolic division of labour (`Toroidal Boolean` + `HeavyHash` `256`b)** | On Keccak's `ℤ₅ × ℤ₅ × ℤ_w` torus, linear `π ∘ ρ ∘ θ` has spectral participation ratio **`2.21`** vs. `24.3` random (`11×` cleaner), row-aligned OPH collars beat column-transverse **`100 %` (`90.6×` work gain) vs. `31.2 %`**, and eliminating deterministic Tseitin wires jumps `D = 2..6` settling from `2–8 %` to `100 %`. In a simulated `64–256`-bit `HeavyHash` optical–digital loop (`holo/rsi_prime/runs/heavyhash_optical_lab_receipt.json`), `FullCoop` (`Unitary MZI MVM + Symbolic χ⁻¹ + Dither + Winding + Heart`) lifts **`3`-bit photonic ADC** success from `0 %` (`Opt+Sym`) to **`69.4 %`**, recovers `6×` `M#` hologram noise (`58.3 %`), and reaches **`80.6 %` at `256` bits** | Defines the exact Rung 3–4 hardware split ([Cadence, memory and wave compute](cadence-memory.html)): optical/wave cavities execute well-conditioned linear/toroidal projections (`κ(M) ≈ 1–2`), digital/symbolic logic executes exact `𝔽₂` parity and local syzygies, and Winding + Heart govern the `3–4`-bit analog–digital seam |
| **5 · Two-clock chamber photon–phonon feedback (Design analysis, Open on bench)** | Inside the Rev S chamber, threshold `650 nm` `SMI` diodes (`ns–µs`, unit-modulus phase-native) and reverberant `40–160 kHz` `PZT-8` plate modes + `HAPTIC` back-EMF (`10 µs–ms`) mirror the fast-phase / slow-persistent-memory + escape-kick split (`A08` / `A15`) | Useful for zero-roundtrip analog drift tracking (`~51°/K`) and structured wave-manifold control; strictly governed by `Coherence ≠ Truth` and never budgeted as free digital compute |

### 3. Explicit counterexamples and the two open lemmas (`Open`)

Every shortcut that failed under adversarial testing is recorded to prevent false confidence:

- **No golden-ratio (`φ`) magic in hierarchy schedules:** comparing `Golden (φ)`, `Dyadic (2^k)`, and `Adaptive` pair-expansion schedules on compiled critical 3-SAT showed **no privileged constant** (`Adaptive` won `n = 8` at `6/6`, `Golden` won `n = 10` at `2/4`, all three tied at `100 %` on `n = 6` SAT/UNSAT; likewise `φ` and `√2` tied to `z = 0.00` in `220`-instance `Gen 7` ablations).
- **Fixed degree-2 moment expansion is not universal (`Petersen_Tseitin_UNSAT`, `N = 175`, girth `5`):** every proper `< 10`-equation subset is satisfiable, so bounded Level-2 pair-product expansion stalls at `T = 65.3` without an UNSAT certificate — matching Grigoriev–Schoenebeck lower bounds and pointing to degree-`3+` / multiplicative `𝔽₂` cycle summaries.
- **Deep nonlinear mixing (`D ≥ 3`), ARX ripple carries &amp; Kempe domain walls:** a single `5`-bit modular addition jumps immediately to full algebraic degree `5`; `3+` rounds of `χ ∘ θ` (`Mix_TorChi3R`) or `SHA-256d` create flat pinholes (`0 %` optical–symbolic advantage); and in realistic semiconductor-laser 3-wave-mixing (`Henry α_H` chirp + lasing-edge amplitude tunneling + sweet-spot Miri 3PDC, `Gen 13`), `S¹` vortices dissolve cleanly at `n = 15` (`6/6` in `496` stiff-BDF steps vs. `0/6` and `> 1.2 × 10⁶×` gain blow-up on pure phase), **yet** critical 3-colourable expanders (`n = 48..75`) still exhibit exponential chaotic-transient scaling across `1–2` global Kempe-domain boundary edges.
- **The two sharply posed open problems at the asymptotic `P vs. NP` frontier:** (1) **`L_adapt` (input-adaptive deformation vs. matrix rigidity):** whether an `O(n)`-dimensional instance-adaptive deformation can bypass universal table-rank / matrix-rigidity lower bounds on high-rank expanders; and (2) **`L_3col` (uniform 3-colourability obstruction):** whether a uniform polynomial-time certificate separates 4-critical non-3-colourable graphs beyond degree-jumping Nullstellensatz certificates (`Open`).

## Generative co-design: functional blocks (`B01`–`B09`), holographic voxels (`holo-eq/0.4-fb`) and spin-rung training (`Simulated` / `Derived`)

To compile an operator prompt ("design a pocket communicator, volumetric wave-therapy array, or self-upgrade module") into a buildable object rather than an unconstrained mesh, `Prime` combines three layers (`holo/functional_blocks.py` and `holo/spin_skyrmion_fields.py`):

1. **Monotone Co-Design over Nine Functional Organs (`B01`–`B09`, `R322`–`R323`):** Generalising the Replicator's `M01`–`M08` modules plus untethered power (`B09`), each subsystem is a typed monotone Design Problem ([Censi, 2017](https://doi.org/10.1109/LRA.2016.2633624), `R323`) relating capabilities provided to mass, power, cooling, feedstock and technology rung (`R1`..`R3`). Objects larger than the `Ø240 × 240 mm` build zone partition automatically into **MIT-CBA reversible digital cellular tiles** ([Cheung and Gershenfeld, 2013](https://doi.org/10.1126/science.1240889), `R322`) with blind-mate optical and mechanical ports (`Style II`), alongside discrete serviceable cartridges (`Style I`) and monolithic zero-harness wave organs (`Style III`). Exploratory metric/vacuum test coupons live in a quarantined `R4` sandbox (`B10`) that contributes exact `0.0` capability to every `R1`–`R3` closure.
2. **Functional Voxels as Self-Upgrading Holographic Equations (`holo-eq/0.4-fb`):** Each functional seed voxel carries four objects on its bounding sphere `S²`—periodic-table + Zernike-simplex composition, spherical-Helmholtz write goals `c_nlm`, echo/`CPA` transition matrix `T_n`, and a `2 × 2` Redheffer boundary port scattering matrix `S_func` (`S_A ⋆ S_B`). Because spatial translation in Herglotz screen space is pointwise phase multiplication, a `100 × 100 × 100` (`10⁶`-cell) cellular lattice serialises in **`< 900 bytes`**, and a `1,346,269`-layer (`g = 30`) Fibonacci quasicrystal evaluates to machine unitarity in **`30` Redheffer star-product steps (`< 0.1 ms`)**. Low-pass projecting `l ≤ L_chamber` lets one `.holo` file build a coarse `T0` prototype (`L = 6`) today and resolve finer metamaterial detail on `T8/T9` chambers without redesigning the file (`Simulated`).
3. **Typed Spin-Rung Curriculum &amp; `LeanNCD` Multi-Precision Lowering (`R321`):** `Prime` trains on typed spin-0/½/1/2 channels ([Quantum fields, spin, spinors and skyrmions](light-matter.html)), distinguishing `N = +1` EM skyrmions, `N = −½` acoustic merons and `Q_H = +1` 3D spinor hopfions (`≥ 96 %` held-out), `FIELD` vs. linked-loop `POTENTIAL` drives (`≥ 95 %`), and `Inward × Outward` cooperative processes (`≥ 92 %`). Lowering the canonical network across `M03` `Card 1` (`RP2350B Q15`) → `Card 2A` (`FPGA MXFP8`) → `Card 2B/3/4` (`RF / Sb₂S₃ / Diamond`) adopts MIT LIDS Heterogeneous Taped Category (`HTC`) congruence templates and `Amazon Ergo` norm-preserving gated residuals `√(1 − g²) r + g f(r)` ([Abbott and Zardini, 2026](https://github.com/mit-zardini-lab/leanncd), `R321`).

## Open engineering to-dos for Prime

| Priority | Section to-do | Target file / gate |
|---|---|---|
| **P1** | Independent cross-vendor `INS-48` Gate 5 sign-off on `Waldorf-RSI v4 / v4.1` and `PrimeSATMorphoNet v1` | `tools/hub.py review` (`R1-04`) |
| **P1** | Wire `B01`–`B09` co-design solver, `holo-eq/0.4-fb` inspector and interactive `TSNCD`-style typed circuit viewer (`Card 1..4` precision toggle) into `PrimeShell` (`:8765`) | `holo/prime_web.py`, `holo/functional_blocks.py` |
| **P1** | Ablate `Amazon Ergo` norm-preserving gated residual (`√(1 − g²) r + g f(r)`) and unitary graph-bundle link transport (`U_uv ∈ SU(2) × U(1)`) on quasicrystal/cellular meshes | `holo/waldorf_rsi/`, `holo/spin_skyrmion_fields.py` (`INS-48` 5-check gate) |
| **P1** | Observability Jacobian, `AD7380`/`SMI` Fisher CRLB, D-optimal `LISTEN` active perception (`R2-01`) and `Kyutai Mimi` streaming audio codec benchmark (`R2-02`) | `holo/observability_audit.py`, `holo/sophia_mimi_bench.py` |
| **P2** | Persistent `body-response/0.2` transfer calibration across unseen physical plates and Tier-2 `CBF-QP` allostatic safety filter (`R2-03`, `R2-04`) | `holo/body_schema_bench.py`, `holo/allostasis_cbf.py` |

## What was dropped

| Dropped | Why |
|---|---|
| The first 66,401-weight 12³ CNN eye | Its unconstrained recurrence failed the certificate (row mass 8,126) and it had no text |
| A raw MLP surrogate on linear stress | R² of −0.21 on new drives (fixed by `log10` stress + `K = 8` spatial octants: `+0.965` factual, `+0.899` counterfactual) |
| Unweighted `stress` + `IoU` MSE &amp; unnormalized Callosum MSE (`v2`) | `~200×` variance mismatch drowned `IoU` below untrained null (`0.071` vs. `0.052`) and Callosum norm shrinkage collapsed text OPH Top-1 (`0.375 → 0.125`); fixed in `v3` (`IoU 0.0276`, text Top-1 `0.7361`) |
| Overparameterized 113-param `DeltaP` MLP on 20 samples | Overfit `n = 20` (`0.166` vs. `0.092`); replaced by `Param-ID → 1-param offset (0.0637) → 5-param Ridge (0.0669)` |
| The slow-goal planner (H-JEPA) on frozen core | Still trails copy baseline (`0.271` vs. `0.108` in `#138`) |
| Direct residual overwrite into the language model | Parse rate `0.00` (residual adapter `arm2` passes at `80.8 %` in `#138` and `92.5 %` in `Bicameral v3`) |
| Mean pooling into any head | Participation ratio `1.02–4.9` of 384 (replaced by `K = 8` spatial octants) |
| Bare lattice monoliths &amp; raw coherence as a truth proxy | Bare lattices hit wiring walls, and raw Kuramoto/laser phase-lock correlates negatively with logical truth (`r = −0.531`); external `Feynman Gate` verification is mandatory |
| Unconstrained `SRWM` fast weights &amp; rigid per-step `≤ 0.48` fast-weight caps | Unconstrained `SRWM` exploded (`‖W‖₂ = 647.3`) while per-step contraction crippled online adaptation (`1.974`); replaced by **Piecewise Novikov Wake–Sleep renewal** (`‖W‖₂ ≤ 7.01`, error `0.635`) |
| Pure Gaussian or infinite-variance `α = 1` Cauchy escape assumptions | KS-rejected on `919` real M5 RSI trajectories (`p < 0.01` and `p = 0.0000`); real disagreement steps follow finite-variance **tempered jump-diffusion (`α̂ = 2.601`)** (`R307` kept only as an ablation arm, and `R308` barred from Tier-3 safety interlocks) |
| Nine legacy standalone brain-principles scripts | Withheld after `AUDIT-2` (29 Nov 2026) found confounded controls; superseded by `INS-48` five-check-gated Replicator receipts (`#138`, `Exp R1–R4`, `Waldorf-RSI v4.1`) |
| Golden-ratio (`φ` / KAM) timescale or hierarchy privilege &amp; unconditional activity caps | Multi-seed tests in both continuous clocks and critical 3-SAT moment hierarchies (`z = 0.00` vs. `√2` / `Adaptive`) showed spectral/strain coverage drives performance, while over-tight activity caps suppressed cross-modal readout |
| Blanket "zero backprop anywhere" &amp; stale M5 `bf16` limits | Offline slow weights and adapters use exact gradients/adjoints while local settling targets `Prime-Edge` and optical media; MLX `≥ 0.32.2` accelerates TF32/`bf16` on Apple M5 |

## Questions for Cadence's author

These are open. None is a claim.

1. **Certifying a grid.** The certificate is run on one interior cell column, on the argument that every row of an interior cell is then present. Is that the right way to certify a 3D grid with an achiral stencil and a boundary?
2. **Centred nudging on the core.** The core is trained with gradient descent. What would it take for the centred ±β update to train a symmetric core with a row-mass budget of 0.5, and how should β be set?
3. **Sleep, sprout, and piecewise Novikov fast weights.** Zero-start `5/7` rank growth and Wake–Sleep spectrally renewed fast weights (`SRWM`) now sit around the certified symmetric core. How cleanly can those live beside Cadence's native temporal memory without weakening `certificate`?
4. **The optical target.** Cadence's local repair maps onto a medium where light going back meets the same links mirrored, while `3–4`-bit optical ADC quantization needed dither + Winding + Heart governance in simulation. Which parts of the library should stay strictly digital across that seam?
5. **Version and licence.** This project pins release 0.11.0, which is MIT, and refuses other versions. How should that be settled with the author?

## Where to look next

- [PRIME Engineering Handbook 2.0](prime-engineering-handbook.html): the unified 32-object architecture, Chronos VII `604`-shot live POT (`N=24` blinded &amp; EML `#420`), compositional widely-linear algebra, matrix-free projectors, `$18.00` Tier-1 build package, and typed PRIME ISA (`v2.0.1`).
- [Cadence, memory and wave compute](cadence-memory.html): the small network, chord memory and the substrate ladder.
- [Observer Patch Holography](oph.html): twelve-port carriers, boundary agreement, and where wave consensus differs from discrete search.
- [Thought before words](cadence-memory.html#how-prime-borrows-from-the-human-brain-silent-imagination-first-words-second): why the language model is kept separate.
- [Digital twin](digital-twin.html): the exact solver the verifier follows, and the plate-response file.
- [Compute, sensing and control](compute-control.html): the controller that runs Prime-Edge.
- [Upgrade loop](upgrades.html#m03): where the compute module goes next (M03).
- [Current state](status.html): what is simulated, failing or open across the whole machine.
- [Research library](research.html): `H050` (Cadence), `H051` (MLX), `H052` (Qwen3), `H053` (`LTX-2`), brain and ML sources `R199`–`R230` &amp; `R264`, embodied control, active sensing, modular world-model and audio-codec sources `R268`–`R275`, chord-orbifold / Tonnetz / Hopf-fibration sources `R299`–`R301`, fast-weight / self-referential matrix sources `R302`–`R305`, tensor-spectrum / bounded-Hamiltonian / wave-matching sources `R306`–`R310`, and categorical dataflow / cellular co-design / finite-cavity positivity sources `R321`–`R323` &amp; `R328`.

The code lives in the project repository under `holo/`: the spatial core is `prime_core.py`, the workspace bridge `prime_workspace.py`, the generative co-design &amp; `holo-eq/0.4-fb` library `functional_blocks.py`, the spinor/skyrmion/five-organ curriculum engine `spin_skyrmion_fields.py`, the symbolic/dimensional stack `pw_library.py`, `pw_symbolic_engines.py`, `math_discovery_v2.py`, `pw_l3_laws.py`, and `mlx_pw_chaotic.py`, the single-process runtime `prime_shell.py` + `prime_web.py`, the bicameral and self-referential trainers `waldorf_overnight.py` and `waldorf_rsi/`, the audiovisual validation suite `ltx_rigor_ablations.py` and `waveworld_ltx2_integration.py`, and the GPU verifier `mlx_physics.py`. A dry run needs no training: `python -m holo.prime_core dryrun`.
