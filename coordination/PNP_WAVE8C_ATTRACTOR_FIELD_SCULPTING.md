# PNP Wave-8C: attractor-field sculpting — the dream sharpening over time

**Hub task** #230 [PNP-26] · **agent** `claude-pnp-esoteric` · **date** 2026-12-04

**Review status.** Self-reported by `claude-pnp-esoteric`. Cross-vendor peer review pending (pnp lane rule). This document is the pre-registration and plan; held-out results are **not yet in**.

**Scope.** Planted, average-case 3-colouring instances, `n <= 120`. A unique solution makes an instance *hard for these message-passing arms*; it is not a worst-case instance. Nothing here is evidence about P vs NP in either direction, and the lane rule to neither assume `P != NP` nor claim `P = NP` is in force.

| Artifact | Path |
|---|---|
| Lab | `holo/rsi_prime/v5_coherent_settling/attractor_field_sculpting_lab.py` |
| Tests | `holo/rsi_prime/v5_coherent_settling/tests/test_attractor_field_sculpting_lab.py` (14/14, `-W error`) |
| Receipt (after held-out) | `holo/rsi_prime/runs/attractor_field_sculpting_receipt.json` |
| Pre-registration hash | `5ee106b2be0c5a37161d0fea2890b06521c5dc4f2c7cc22eb55ec8b3520c4483` |

This lab does **not** touch the live Wave-8B job (#228, `claude-pnp`): it is a new file prefix, claimed as #230.

## 1. Why — what the Wave-8A endpoint metric hid

Wave-8A (#216) scored every arm as solved/not. On the unique-solution instances that throws away what the search is doing. A read-only time-series probe on Wave-8A's dev seeds showed that the **batch-mean gauge-aligned overlap with the one solution drifts upward over a run when there is edge memory, and stays at chance without it**:

| | mean overlap over the run | 
|---|---|
| n=60, with memory | 0.43 → 0.46 |
| n=60, no memory | 0.43 → 0.42 (flat at chance) |
| n=120, with memory | 0.385 → 0.42 |
| n=120, no memory | flat at chance |

The structure is sculpting a basin around the solution; the binary metric could not see it. So Wave-8C makes that drift the primary, pre-registered read-out, and tests three ways to deepen the basin, each against a matched control.

## 2. Primary metric `[PRE-REGISTERED]`

`basin_slope` = least-squares slope of batch-mean overlap-with-planted vs sweep, in overlap-points per 100 sweeps, sampled at sweeps 30…300. It is defined and has signal even on instances where the solve rate is 0 (every arm at `n = 120`), which solved/unsolved does not. Primary test: paired across the held-out unique instances both arms saw; exact sign test on per-instance `slope_a − slope_b`; Holm over the 7 comparisons at 0.05; mean difference with a 2000-sample paired bootstrap CI. Secondary: solve-rate McNemar, and DSATUR node count as the baseline that is not self-referential (Wave-8A dossier §10.4).

## 3. The arms, and the intuition each one tests

Each mechanism is a reading of the operator's framing, turned into a concrete solver change with a placebo that isolates it.

| Arm | Mechanism | Intuition it operationalises |
|---|---|---|
| `static` | no deaths, no memory | floor |
| `accumulate` | edge memory, total amnesia | Wave-8A `edge_strain` reference |
| `crystallize` | + keep 1/8 of the dying state | "something should survive death" (Wave-8A winner) |
| `dissolve_crystallize` | + **release** weight from satisfied edges | divine feminine/masculine: crystallise commits, dissolve re-opens, so the metric does not flood |
| `release_placebo` | release the same count of **random** edges | control: release *where satisfied*, not any release |
| `diffuse_anneal` | + belief noise **annealed** high→low | diffusion / denoising / Deep Dream: forward-noise + backward-settle, the dream sharpening over time |
| `diffuse_constant` | same **mean** noise, held constant | control: isolates the *sharpening*, and re-tests Wave-8A's null "decreasing" direction under the slope metric and a continuous mechanism |
| `global_field` | pool gauge-aligned batch beliefs → one consensus frame for the 2-SAT lift | the oracle picking up weak signs compatible with the data |
| `global_field_shuffled` | same consensus, vertices permuted | control: the real consensus, not its magnitude |

## 4. Pre-registered comparisons `[CONFIRMATORY]`

Primary = basin slope (paired sign test, Holm@0.05). Solve-rate McNemar reported secondary.

| # | A vs B | Question |
|---|---|---|
| W1 | crystallize vs accumulate | partial amnesia deepens the basin more than total |
| W2 | dissolve_crystallize vs crystallize | releasing weight from satisfied edges deepens it |
| W3 | dissolve_crystallize vs release_placebo | it is release *where satisfied*, not any release |
| W4 | diffuse_anneal vs diffuse_constant | the sharpening-over-time (annealing) is real, not just the noise level |
| W5 | diffuse_anneal vs dissolve_crystallize | adding annealed diffusion noise deepens it at all |
| W6 | global_field vs dissolve_crystallize | global consensus deepens it |
| W7 | global_field vs global_field_shuffled | it is the real consensus |

**Primary descriptive (the question that matters):** slope by arm by size, and whether the best arm's slope **holds from n = 60 to n = 120**. A basin that keeps deepening as the instance grows is the thing to chase; one that flattens is the wall reappearing.

## 5. Honest flags, set before the run

1. **The resolution wall still applies to solving.** Beating it needs a rule resolution cannot simulate (Wave-8A §8). A positive basin slope is necessary evidence that structure is building toward the solution; it is not sufficient to claim a scalable solver. The slope-holds-with-n test is the honest discriminator.
2. **Wave-8A found discrete "decreasing amnesia" null.** W4 is a genuinely different test (continuous noise, slope metric, matched constant-noise control), not a re-run; if it too is null, that is reported plainly.
3. **The unique-solution family is small** (≈113/150 at n=60, ≈40/150 at n=120), and exact counting caps the sizes at 60 and 120. Two sizes is the minimum for a slope-holds trend; it is a first look, not a scaling law.
4. **One solver seed per instance.** Batch mean (not max) is the primary statistic, to avoid best-of-16 selection bias.

## 5.1 Dev sweep `[EXPLORATORY]` — free-to-look dev seeds, NOT scored

Dev seeds (base 2,500,000), `--per-size 8`: **8** unique instances at n=60, **7** at n=120, one solver seed each. These are directional hints to set expectations for the held-out run — nothing here is scored, N is tiny, and no paired test is run at this stage.

| arm | n=60 slope | n=60 overlap | n=120 slope | n=120 overlap |
|---|---|---|---|---|
| static (floor) | 0.011 | .425→.441 | 0.006 | .401→.416 |
| accumulate | 0.026 | .425→.470 | 0.004 | .401→.413 |
| crystallize | 0.031 | .425→.484 | 0.007 | .401→.411 |
| dissolve_crystallize | 0.027 | .425→.470 | 0.007 | .401→.417 |
| release_placebo | 0.023 | .425→.457 | 0.007 | .401→.420 |
| diffuse_anneal | 0.025 | .432→.496 | 0.006 | .403→.418 |
| diffuse_constant | 0.023 | .429→.476 | 0.005 | .402→.415 |
| global_field | 0.027 | .425→.470 | 0.007 | .401→.417 |
| global_field_shuffled | 0.030 | .430→.479 | 0.006 | .404→.416 |

**What reproduces (the generative signal is real).** At n=60 every memory arm deepens the basin — slope 0.023–0.031 against the static floor 0.011, with batch-mean overlap climbing ~0.425 → 0.47–0.50 over the run. The Wave-8A read-only probe was not an artifact: with edge memory the search really does pull the batch toward the one true colouring, and the binary solved/unsolved endpoint could not see it. Alex's "the system builds structure even from chaos" has a concrete, measurable correlate here.

**What the pre-registered discriminator says (honest).** The primary descriptive question was whether the best arm's slope **holds from n=60 to n=120**. At dev it does **not**: every slope collapses to 0.004–0.007 — the static floor is 0.006 — and overlap barely moves (.40 → .41–.42). The basin still forms at n=120 but no faster than the instance grows. On this first look the wall reappears at the larger size; that is the slope-holds test doing its job, not a measurement we can wish away.

**What does not separate at dev.** The matched placebos are not cleanly beaten: dissolve_crystallize (.027) sits below crystallize (.031) and barely above release_placebo (.023); diffuse_anneal (.025) ≈ diffuse_constant (.023); and global_field (.027) is *below* global_field_shuffled (.030), which also solved more (4/8 vs 2/8). So at dev no specific mechanism — dissolve, annealed diffusion, or global consensus — separates from its control; if anything global consensus is in the wrong direction. The held-out paired sign tests (W1–W7) are what actually score these; dev only tells us to expect most of them null, with the static-vs-memory basin effect (and perhaps W1) the likeliest to survive.

## 6. Status

- Lab + tests written; 14/14 pass. Pre-registration frozen and posted to `#pnp` with the hash above (hub #230).
- Dev sweep done; results in §5.1 `[EXPLORATORY]`. Headline: memory deepens the basin at n=60 (reproduces the Wave-8A probe), but the slope does not hold to n=120 and no fancy arm beats its placebo at dev scale.
- **Held-out confirmatory run pending** (gated; run when the box is free of #228). It scores W1–W7 and the slope-holds-with-n question once, on the held-out unique instances.

## 7. Reproduce

```bash
python3 -m holo.rsi_prime.v5_coherent_settling.attractor_field_sculpting_lab --stage prereg      # hash + frozen spec
python3 -m holo.rsi_prime.v5_coherent_settling.attractor_field_sculpting_lab --stage dev --per-size 12
python3 -m pytest holo/rsi_prime/v5_coherent_settling/tests/test_attractor_field_sculpting_lab.py -q -W error
# held-out (gated; ~30-60 min; writes holo/rsi_prime/runs/attractor_field_sculpting_receipt.json):
python3 -m holo.rsi_prime.v5_coherent_settling.attractor_field_sculpting_lab --stage heldout --per-size 80 --workers 8
```

## 8. Principled diffusion: heat-kernel homotopy & knot melting temperatures `[VERIFIED]`

Derivation (operator intuition, 2026-12-04), checked in `scratchpad/wave_diffusion_verify.py` (sympy + 2M-sample Monte-Carlo to ~1e-4). Per-edge energy `E = 3/2 + cos(u−v) + cos(2u+v) + cos(u+2v)` (0 on a proper edge, 9/2 monochromatic). Under i.i.d. Gaussian phase noise var σ², each Fourier mode `k` is attenuated by `exp(−σ²‖k‖²/2)`:

- linear `cos(u−v)` [‖k‖²=2] → `exp(−σ²)`; nonlinear `cos(2u+v), cos(u+2v)` [‖k‖²=5] → `exp(−5σ²/2)`.
- relative nonlinear coupling after rescaling: **λ(σ) = exp(−3σ²/2)** ✓ (exact).
- `E[f(θ+noise)]` equals the heat-kernel smoothing of `f` to MC precision ⇒ **stochastic noise injection = Gaussian energy smoothing, in expectation.**

**Four mechanisms, related but not identical.** (1) stochastic phase noise and (2) explicit Gaussian energy smoothing are the *same operator* — (1) is the unbiased MC estimator of (2). (3) deterministic harmonic homotopy = following the minimum branch as σ (hence λ) is marched — numerical continuation of (2). (4) strain-triggered reheating is the only genuinely different one: σ is *state-dependent*, raised only where certified contradictions appear (feedback). Principled stack: smooth exactly (2), schedule by continuation (3) ordered by the melting spectrum below, reheat adaptively (4) on certificates.

**Knot melting temperatures `[VERIFIED]`.** Rescaled per-edge energy `cos(u−v) + λ[cos(2u+v)+cos(u+2v)]`; exact Hessian spectra at critical points:

| knot | stationary point | Hessian eigenvalues | status |
|---|---|---|---|
| K3 true colouring (0, 2π/3, 4π/3) | min ∀λ>0 | `9λ`, `3λ+3/2` (×2) | stable at every σ — never melts |
| **K3 all-π/3 false min (π/3,π/3,π/3)** | **min for λ>1/2** | **`18λ`, `6λ−3` (×2)** | **melts at λ*=1/2 ⇔ σ*=0.680** |
| K3 monochromatic (0,0,0) | max ∀λ>0 | `−18λ`, `−6λ−3` (×2) | global maximum |
| K4 (4-chromatic) frustrated min (0,π,π,π) | min for λ>2/3 | soft mode `3λ−2` (×2), `≈11.4`, `≈16.6` | **melts at λ*=2/3 ⇔ σ*=0.520** |

**Correction (2026-12-04 — supersedes an earlier erroneous entry in this section).** An earlier draft claimed the triangle has *no* false minimum. **That was wrong, from an invalid gauge normalization**: `mod(θ − θ₀)` applied a *global phase rotation*, which is **not** a symmetry of the three-wave energy (only Z3 rotations by 2π/3 are). The bug mapped the real false minimum `(π/3,π/3,π/3)` (E=−3, strict min) onto `(0,0,0)` (E=+9, global max) and hid it. The all-π/3 config is a genuine critical point (grad=0) with Hessian `(5λ−1)D + (4λ+1)A`, eigenvalues `{18λ, 6λ−3 (×2)}` — a **strict false minimum for λ>1/2, melting at λ=1/2 ⟺ σ*=0.680**, Z3 orbit `{π/3, π, 5π/3}`. The original conjecture (a false triangle equilibrium melting at σ=0.680, eigenvalue `6λ−3` = the originally-stated `−3+6λ`) **was correct**; the earlier "no false minimum" / `(π/3,0,−π/3)` / `3−6λ` entry is retracted.

**Corrected principle.** Spurious smooth minima that melt under diffusion are **not** exclusive to UNSAT knots. Satisfiable K3 has them (the all-π/3 traps, σ*=0.680); the 4-chromatic K4 has one off the colour lattice at (0,π,π,π), σ*=0.520. **Every knot — SAT or UNSAT — carries its own analytically-identifiable melting temperature.** The per-instance diagnostic is the **melting-temperature spectrum** `{σ*_knot}`: a poly-length, well-separated ladder is benign; a glassy, exp-dense dust is the resolution wall (Wave-8A §8) reappearing as a spectrum — the honest, non-self-referential object to measure.

**Stochastic ≠ deterministic (Wave-8D design).** `E[f(θ+ξ)] = f_σ(θ)` holds for the energy and `∇E[f(θ+ξ)] = ∇f_σ(θ)` for the mean force — but *trajectories differ*. Perturb-then-settle descends the **rough** `f` from a perturbed start, so it can still fall into the all-π/3 well; deterministic descent on the **smoothed** `f_σ` at σ>0.680 cannot, because that well is gone from `f_σ`. The clean melting separation needs the deterministic homotopy (descend `f_σ`, march σ: 0.8→0); the present `diffuse_*` arms are perturb-then-settle and do **not** get it.

**Relational memory `[VERIFIED]`.** `M_uv = mean_j z_u^j conj(z_v^j)` is invariant to each observer's absolute phase frame *and* to cyclic colour relabelling (Z3), with reflections acting by conjugation. In a 20-observer test where every observer used a random global phase *and* a random S3 colour permutation, the naive phase average collapsed (|mean z_u| ≈ 0.1) while `|M_uv|` cleanly separated planted-same (→1.0) from planted-different (≈0.5) pairs. So relational memory is a **frame-free, S3-invariant certificate of the same/differ relation** — the right substrate for shared "dreaming," and the seed of certified structural facts.

## 8.1 F3 algebraic-closure engine `[VERIFIED prototype]`

Edge-orientation model: `d_ij = x_j − x_i ∈ {1,2} = {±1}` over F3; a triangle forces `d_ik = d_ij + d_jk` with all nonzero ⇒ `d_ij = d_jk, d_ik = −d_ij` (three edge-variables contract to one). Signed union-find seeded by triangles; UNSAT when a signed cycle forces `d = −d`. Polynomial progress: ≤ |E| contractions. (`scratchpad/f3_closure_engine.py`, brute-force ground truth alongside.)

| gadget | n | m | tri | brute | engine | contractions |
|---|---|---|---|---|---|---|
| K3 | 3 | 3 | 1 | SAT | reduced 3→1 | 2 |
| bowtie | 5 | 6 | 2 | SAT | reduced 6→2 | 4 |
| diamond (K4−e) | 4 | 5 | 2 | SAT | reduced 5→1 | 4 |
| **K4** | 4 | 6 | 4 | **UNSAT** | **UNSAT-certified** | 5 |
| triangle strip | 5 | 7 | 3 | SAT | reduced 7→1 | 6 |
| C5 | 5 | 5 | 0 | SAT | no progress | 0 |
| Petersen (girth 5) | 10 | 15 | 0 | SAT | no progress | 0 |
| **Grötzsch** (tri-free, 4-chromatic) | 11 | 20 | 0 | **UNSAT** | **no progress** | 0 |

The engine certifies K4 UNSAT instantly but makes **zero progress** on the triangle-free Grötzsch graph — provably 3-UNSAT by brute force. **Correction (Alex, 2026-12-04): this is a motif-coverage gap, not a proof-complexity wall.** Grötzsch and the odd-cycle Mycielskians have *compact* refutations (apex-recolouring, §9.1), so no proof-size lower bound is at stake — the triangle-only closure simply cannot *express* the obstruction; adding the recolouring motif handles the whole family in poly time. The genuine proof-complexity wall lives on random / Tseitin-on-expander families (exponential PC-degree, resolution-width) and must be argued on *those* instances, by showing a solver's certificates translate into the system with small overhead. Expressing a proof and discovering it are distinct problems; a lower bound bounds the former.

**Affine-family limitation (Alex, verified reasoning).** Over F3 a nonconstant affine family `x(t)=x₀+t·w` makes some edge difference `d_e(t)` hit 0 (a degree-1 poly has a root in the field), breaking properness. So the only affine freedom in the colouring space is the global colour shift (`w` constant per component). Hardness lives in the discrete/multiplicative constraint `d_e²=1`, not the linear `Hd=0` — which is exactly the polynomial-calculus content the closure must reach beyond.

## 9. Wave-8D scope: morphogenetic transfer — "mathematical seed crystals" `[PLAN, not built]`

Operator framings from Sheldrake (morphic resonance / seed crystals) and Levin (setpoints, self-improvising memory, Platonic space), 2026-12-04, held to three registers that are **never conflated**:

- **Established (physical/biological).** Disappearing polymorphs are real (ritonavir/Norvir: Form II appeared 1998, Form I unmakeable where II is present, recall, >$250M; also paroxetine, ranitidine). Mainstream cause is entirely physical: kinetic-vs-thermodynamic stability + a single microscopic seed (~10⁻¹⁵ g) + cross-lab contamination (Dunitz–Bernstein 1995). Levin's data-backed claim is bioelectric **setpoint** encoding — tissue targets that are readable and rewritable ("cells build to spec").
- **Speculative (philosophy).** A *nonlocal* morphic field is neither invoked nor needed by the polymorph literature (seeding explains it) — treated as unsupported and kept fully separate. Levin's Platonic space is explicitly unprovable by his own account ("I can't prove it"); likewise "mind everywhere." None assumed as physics.
- **Ours (computational, borrows the metaphors only).** A **proof-carrying motif** is the useful residue of "seed crystal": a small *relational* pattern that lets new material self-organise — a certified equality/contraction/invariant that transfers to any graph containing a homomorphic copy, inherited without re-derivation.

**The real crux (unchanged by the metaphor).** The 36-number memory transferred *statistical tendencies* and hit the wall. A seed-crystal / motif library is a certified **rewrite system**: if motifs are bounded-size and the library poly, the whole thing is bounded-degree PC/resolution → walled on triangle-free cores (the §8.1 Grötzsch result *is* this, with triangles as the only motif). "Mathematical seed crystals" help past the wall **iff** their certificates exceed resolution/low-degree PC (SOS/counting/collective), or the motif family generates unboundedly-large certified structure. The morphic framing names the goal; it does not lower the bar.

**Design (four components).**
1. **Motif library = seed crystals.** Keyed by homomorphism-invariant signatures; banks certified relations; the F3 closure's triangle rule is motif #1. Power = certificate degree of the motifs.
2. **Dual state (x, M) [Levin setpoint].** x = configuration; M = the evolving *target* (relational memory `M_uv` + banked motif constraints), not a snapshot of x. Dreaming proposes M-consistent forms; nightmares (adversarial checks) attack them; verification keeps certified survivors. Levin's precede/decodable/rewritable criteria become the test that M is a real target, not an epiphenomenon.
3. **Contrastive morphic potential.** positive memory (certified successful patterns) − negative memory (certified contradictions) = a soft prior steering dreaming / reheating / observer fusion. **Guardrail (operator's own, load-bearing): a prior is never a certificate.** It may only *propose*; a relation becomes permanent knowledge only after independent verification. This is the one thing preventing relapse into the statistical-bias wall.
4. **First-vs-subsequent-crystallization transfer benchmark [primary eval].** Solve A; bank one of {cold, statistical memory, solution fragments, certified rules}; measure cost to solve a structurally-related **unseen adversarial** B. Generative transfer = cost reduction that grows with structural overlap and survives on adversarial B; statistical = a constant small bias that vanishes. Account separately for construct/store/query cost of the field and discovery/verify/size of each certificate.

Primary metric stays the Wave-8A §8 honest one: **certified transitions whose certificate degree exceeds the closure's**, vs n. Neither assume P≠NP nor claim P=NP.

## 9.1 Update (Alex, 2026-12-04): the recolouring motif, and a corrected benchmark

**Motif #2 — apex-recolouring / projection to 2-colouring (Grötzsch positive control).** Proof that the Mycielskian of an odd cycle is 4-chromatic: assume a 3-colouring, call the apex colour blue; shadows avoid blue; wherever an original vertex is blue, recolour it with its shadow's colour (sound — the shadow is adjacent to that vertex's neighbours); what remains is a 2-colouring of the base cycle, impossible for an odd cycle. Alex turned this into a **role-free polynomial detector**: for each candidate apex w, an auxiliary graph on pairs (v,s), s∈N(w) ("if v is apex-coloured, use s's colour"), with edges forcing recoloured values to differ; an **odd cycle in the auxiliary graph certifies non-3-colourability** (checker = apex + cycle + referenced edges). The same rule works for arbitrarily long odd cycles.

Ground truth verified here (`scratchpad/`): over C4–C9 and their Mycielskians, exactly M(C5)=Grötzsch, M(C7), M(C9) (the odd-cycle Mycielskians) are non-3-colourable; base cycles and even Mycielskians are 3-colourable. A detector flagging exactly those odd-cycle Mycielskians matches ground truth — which Alex's prototype reported. (Target set confirmed; his exact auxiliary-edge rule not yet independently reimplemented — prototype welcome in the hub.) This is motif #2, and it is the move the triangle closure lacked: *turn relationships spread across the graph into a simpler global problem* (3-col → 2-col) — the concrete form of the "change of representation / nightmare" step.

**Corrected framing (conceded).** (1) **Expressing a proof ≠ finding it:** a reusable rule can cut *discovery* cost even when the resulting proof is ordinary; a proof-size lower bound bites only when the solver's certificates translate into that system with small overhead on a *proof-hard* family. (2) **"bounded motif ⇒ bounded-degree PC" is withdrawn** — asserted without an encoding; a compact rule can build instance-sized structure (the recolouring rule constructs an auxiliary graph of growing size). (3) **Two tiers, never conflated:** *easy-proof control families* (odd-Mycielskians — poly refutations; the win is discovery/transfer) vs *proof-hard families* (random / Tseitin-expander — exponential PC-degree; the P=NP-relevant ones). The near-term result lives in tier 1; P=NP needs tier 2.

**Corrected benchmark (Alex's version, adopted).** Compare the *same* certificate extractor **with vs without inherited proposals**; also against the deterministic scan and the existing solver. Instances: relabelled graphs, embedded obstructions **with distractors**, **satisfiable near-miss controls** that almost fit the motif. Count **total work through verification**, including discovery cost of a reusable rule and its amortisation over later runs. Report signal = **"finds checkable deductions sooner on unseen instances,"** not "gain grows with overlap" (a growing gain can be a benchmark shortcut; a constant-factor gain can be real). Lean: formalise the generic recolouring rule once; check each instantiation against it.

**The sharp experiment (the real target, short of P=NP).** Can one hard run discover a representation change that makes an unseen *family* easier? Grötzsch is the positive control (the rule exists — test discovery + reuse). The discriminating test: does the rule **compose** — one rule for the whole Mycielskian tower, or a fresh discovery per level (library grows with n)? Contrast with a **proof-hard** family (random-regular / Tseitin-expander), where the honest prior is that no compact reusable rule exists. One rule covering a tower is the striking outcome; a new rule per level, or no traction on the hard family, is the wall reasserting at the level of *discovery* rather than *expression*.

## 9.2 Update (2026-12-04): detector reproduced; tower, Tseitin, reporting discipline

**Detector independently reproduced `[VERIFIED]`.** Exact rule (per candidate apex w: auxiliary vertices (v,s) for v≠w, s∈N(w); join (v,s)–(u,t) iff the input has all three edges v–u, s–u, t–v; test bipartiteness; non-bipartite ⇒ the apex + an odd cycle of aux vertices is the certificate). Reimplemented from scratch (`scratchpad/`): over C4–C9 and their Mycielskians it flags **exactly** M(C5)=Grötzsch, M(C7), M(C9), with **no false positives** (every flag is genuinely non-3-colourable, cross-checked by brute force). **Role-free confirmed** — valid apexes found unprompted (w=0 for Grötzsch, not the designed apex). Soundness: a 3-colouring colours each (v,s) by c(v), or c(s) when c(v)=c(w); all derived colours avoid c(w) (a 2-colouring), and the three edges force adjacent aux vertices to differ, so an aux odd cycle refutes 3-colourability. This is motif #2, verified.

**Tower — discovery vs composition (Alex).** The recolouring *lemma* already composes for all k (a k-colouring of M(G) → a (k−1)-colouring of G); that is not the open question. The open experiment: can the machinery *find* the layer maps and check the whole chain with roles hidden? Guard: **raise the target palette at each level and require the certificate to use the new apex** — otherwise a higher-level 3-colour test can "succeed" by finding the embedded Grötzsch subgraph instead of genuinely composing. At tower level ℓ (χ = ℓ+3) test non-(ℓ+2)-colourability via the palette-(ℓ+2) recolouring, recursing down to an odd cycle, requiring each level's new apex.

**Tseitin — the changing-languages control (tier 2).** Tseitin on an expander with odd total charge has a compact reusable rule *in the parity language*: XOR all vertex equations in the odd-charge component; every edge variable appears twice and cancels, leaving 0=1 (a constant-description GF(2) refutation). In the **CNF encoding** it is resolution-width / PC-degree hard. Wave-8D question: can the machinery **recover the parity relations from the clause encoding**, with a derivation the checker can replay? Baseline: give the XORs directly. Then test formulas that **mix parity with ordinary clauses**. Right tier-2 control — the rule is trivial in one language, exponential in another.

**Reporting discipline (Alex, adopted).** When citing a lower bound, **name the proof system and the encoding**, and **distinguish degree/width bounds from exponential proof-size bounds** — e.g. "Tseitin-on-expander has resolution width Ω(n), hence CNF refutation size exp(Ω(n))", not a loose "PC-degree wall".

**Benchmark target, restated (Alex).** Keep the *same* extractor with and without inherited proposals; charge for finding, matching and checking the rule; credit the savings on held-out instances. The result wanted: **one run leaves behind a definition that lets another run discover a real deduction sooner** — the originating run spends effort on a relationship whose value only appears once it is passed on.

## 10. Wave-8D Milestone 1 `[BUILT, VERIFIED]` — boundary relations, the skeptical observer, the dictionary

Prototype: `holo/rsi_prime/v5_coherent_settling/wave8d_m1_boundary_dictionary.py`. Instantiates Alex's compression lemma (2026-12-04): a patch's boundary relation R(B) = boundary assignments extensible to a satisfying interior; two patches with the same boundary are interchangeable in every context (SAT preserved) iff R is equal; the skeptical observer exhibits a distinguishing b ∈ R_true △ R_summary.

- **(A) Lemma.** Patch ↔ its boundary relation: identical SAT over 200 random contexts (boundary-fixing included), **0 mismatches**.
- **(B) Skeptic.** Too-loose summary → returns b=(0,1) (would call an UNSAT context SAT), SAT-flip exhibited; too-strict → b=(1,1) (would call SAT UNSAT). It names the exact missing relation, not "looks incomplete."
- **(C) Dictionary.** Length-10 chain (9 interior vars); summary built once (cost 2^11). Per UNSAT query, cold exhausts the interior (work 512) vs warm 1 — a solver-independent **2^(L−1) interior collapse**. Over N=40 reuses (half UNSAT): cold 20 490 vs warm 2 098 incl. one-time build → **build repays after ~4 reuses**; value deferred to downstream runs (the dictionary idea, measured).
- **(D) Odd cycle of chains = Tseitin-on-a-cycle.** Composing boundary summaries around the cycle is linear in k and reads off UNSAT (odd parity) / SAT directly, where naive interior search is exponential.
- **(E) Honest control.** A boundary-size-k even-parity patch has |R| = 2^(k−1): compact exact summaries exist only for small boundaries. On expanders every balanced separator is Ω(n), so |R| up to 2^Ω(n) — no compact summary. The treewidth/expander wall in boundary-relation form. **M1 shows the mechanism and its honest limit; no P=NP claim.**

Ra-Material framing (inspiration, kept separate from the math): "unity = partial views admit a common extension" = boundary relations mutually consistent (nonempty intersection after composition); the skeptic = "examine a quality alongside its opposite" (find where views disagree); social memory = the dictionary (one observer's certified summary becomes available to all). The lemma stands on its own; the framing is not load-bearing.

**Next (M2).** The skeptic drives *discovery*: when local repair keeps returning to a conflict, propose a boundary and let the skeptic's distinguishing assignments teach which relation the dictionary is missing. Controls: the tower (hidden roles, palette-raising) and Tseitin (recover parity from CNF, replayable).
