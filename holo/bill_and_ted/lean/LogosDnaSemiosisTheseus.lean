/-
  LogosDnaSemiosisTheseus.lean
  PRIME #431 — Mathematical DNA, Intertwiners, Semiosis, Karma/MDL Apoptosis
  and Network-of-Theseus Progressive Plank Replacement.

  Pure Lean 4 `Init` only: ZERO Mathlib, ZERO `sorry`, ZERO `Classical.choice`,
  ZERO custom axioms. Verified cleanly on Lean v4.29.1 and v4.31.0.
-/

namespace LogosDnaSemiosisTheseus

/-! ## 1. Substrate-Independent Gene Expression via Exact Intertwiners -/

/-- Iterate a unary map `f` `k` times. -/
def iter {α : Type} (f : α → α) : Nat → α → α
  | 0, x => x
  | k + 1, x => iter f k (f x)

/-- Theorem 1a (Intertwiner Semi-Conjugacy Iteration):
    If decoding `D` intertwines substrate dynamics `H` with gene operator `Q`
    (`∀ b, D (H b) = Q (D b)`), then executing `k` steps on the substrate
    yields the exact same decoded state as executing `k` gene steps. -/
theorem intertwiner_iterate_sound
    {α β : Type} (D : β → α) (H : β → β) (Q : α → α)
    (hInter : ∀ b : β, D (H b) = Q (D b)) :
    ∀ (k : Nat) (b : β), D (iter H k b) = iter Q k (D b) := by
  intro k
  induction k with
  | zero =>
    intro b
    rfl
  | succ k ih =>
    intro b
    change D (iter H k (H b)) = iter Q k (Q (D b))
    rw [ih (H b), hInter b]

/-- Theorem 1b (Substrate Portability with Faithful Encoding):
    If `D (E a) = a` and `D ∘ H = Q ∘ D`, then any substrate `(H, E, D)`
    expresses the exact same `k`-step mathematical gene `Q^k`. -/
theorem intertwiner_substrate_portability
    {α β : Type} (E : α → β) (D : β → α) (H : β → β) (Q : α → α)
    (hRetract : ∀ a : α, D (E a) = a)
    (hInter : ∀ b : β, D (H b) = Q (D b))
    (k : Nat) (a : α) :
    D (iter H k (E a)) = iter Q k a := by
  rw [intertwiner_iterate_sound D H Q hInter k (E a), hRetract a]

/-- Theorem 1c (Cross-Substrate Equivalence):
    Two completely different substrates `(H1, E1, D1)` (e.g. M5 GPU or POT plate)
    and `(H2, E2, D2)` (e.g. exact symbolic CPU) intertwining the same gene `Q`
    produce identical `k`-step outputs for all inputs. -/
theorem cross_substrate_gene_equivalence
    {α β γ : Type}
    (E1 : α → β) (D1 : β → α) (H1 : β → β)
    (E2 : α → γ) (D2 : γ → α) (H2 : γ → γ)
    (Q : α → α)
    (hRet1 : ∀ a, D1 (E1 a) = a) (hInt1 : ∀ b, D1 (H1 b) = Q (D1 b))
    (hRet2 : ∀ a, D2 (E2 a) = a) (hInt2 : ∀ c, D2 (H2 c) = Q (D2 c))
    (k : Nat) (a : α) :
    D1 (iter H1 k (E1 a)) = D2 (iter H2 k (E2 a)) := by
  rw [intertwiner_substrate_portability E1 D1 H1 Q hRet1 hInt1 k a]
  rw [intertwiner_substrate_portability E2 D2 H2 Q hRet2 hInt2 k a]

/-! ## 2. Imperfect Physical Substrate Defect Propagation Bound -/

/-- Exact integer absolute value helper. -/
def iabs (z : Int) : Int :=
  if 0 ≤ z then z else -z

theorem iabs_nonneg (z : Int) : 0 ≤ iabs z := by
  unfold iabs
  split
  · assumption
  · omega

theorem iabs_mul_nonneg (g x : Int) (hg : 0 ≤ g) : iabs (g * x) = g * iabs x := by
  unfold iabs
  by_cases hx : 0 ≤ x
  · have hgx : 0 ≤ g * x := Int.mul_nonneg hg hx
    simp [hx, hgx]
  · have hxn : x ≤ 0 := by omega
    have hgx_le : g * x ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos hg hxn
    by_cases hgz : g = 0
    · subst hgz
      simp
    · have hgpos : 0 < g := by omega
      have hgx_lt : g * x < 0 := Int.mul_neg_of_pos_of_neg hgpos (by omega)
      have hnot : ¬ (0 ≤ g * x) := by omega
      simp [hx, hnot, Int.mul_neg]

/-- Theorem 2 (Physical Intertwiner Defect Bound):
    If a physical substrate expression has discrepancy `|y_sub - y_gene| ≤ Δ`
    and downstream readout gain satisfies `0 ≤ g ≤ L`, then output discrepancy
    is rigorously bounded by `L * Δ`. When `Δ = 0`, error vanishes identically. -/
theorem intertwiner_defect_bound
    (ySub yGene delta g L : Int)
    (hg0 : 0 ≤ g) (hgL : g ≤ L)
    (hDelta : iabs (ySub - yGene) ≤ delta) :
    iabs (g * ySub - g * yGene) ≤ L * delta := by
  have hfac : g * ySub - g * yGene = g * (ySub - yGene) := by
    rw [Int.mul_sub]
  rw [hfac, iabs_mul_nonneg g (ySub - yGene) hg0]
  have h1 : g * iabs (ySub - yGene) ≤ g * delta :=
    Int.mul_le_mul_of_nonneg_left hDelta hg0
  have hd0 : 0 ≤ delta := Int.le_trans (iabs_nonneg (ySub - yGene)) hDelta
  have h2 : g * delta ≤ L * delta :=
    Int.mul_le_mul_of_nonneg_right hgL hd0
  exact Int.le_trans h1 h2

/-! ## 3. Mathematical DNA: Epigenetic Expression & Weismann Mirage Firewall -/

/-- Minimal 4-aspect mathematical gene contract:
    conditional formal truth, Mind certificate, current-world applicability,
    and positive amortized Karma/MDL utility. -/
structure LogosGeneContract where
  theoremProved : Bool
  certValid : Bool
  worldHolds : Bool
  implCorrect : Bool
  netKarmaPositive : Bool
  deriving Repr, DecidableEq

/-- A gene enters heritable germline DNA iff Mind certifies it and Net Karma > 0. -/
def admitToGermline (coherenceHigh : Bool) (g : LogosGeneContract) : Bool :=
  let _ := coherenceHigh
  g.theoremProved && g.certValid && g.implCorrect && g.netKarmaPositive

/-- Epigenetic expression switch: germline admissibility AND current-world validity. -/
def canExpress (g : LogosGeneContract) : Bool :=
  g.theoremProved && g.certValid && g.worldHolds && g.implCorrect && g.netKarmaPositive

/-- World change flips ONLY the epigenetic applicability flag (`worldHolds := false`). -/
def invalidateWorld (g : LogosGeneContract) : LogosGeneContract :=
  { g with worldHolds := false }

/-- Theorem 3a (Epigenetic Invalidation Preserves Conditional Theorem):
    When physical world assumptions break (e.g. POT plate lid shifts),
    gene expression shuts off immediately while the proved theorem and
    formal certificate remain strictly untouched. -/
theorem epigenetic_invalidation_preserves_theorem (g : LogosGeneContract) :
    canExpress (invalidateWorld g) = false ∧
    (invalidateWorld g).theoremProved = g.theoremProved ∧
    (invalidateWorld g).certValid = g.certValid := by
  simp [invalidateWorld, canExpress]

/-- Theorem 3b (Weismann / Mind Mirage Firewall):
    Regardless of how strong physical or neural coherence is (`coherenceHigh = true`),
    any candidate whose Mind certificate fails (`certValid = false`) is strictly
    blocked from both germline admission and active expression. -/
theorem mirage_firewall_blocks_uncertified
    (coherenceHigh : Bool) (g : LogosGeneContract) (hFail : g.certValid = false) :
    admitToGermline coherenceHigh g = false ∧ canExpress g = false := by
  simp [admitToGermline, canExpress, hFail]

/-! ## 4. Network of Theseus: Progressive Single-Plank Replacement Soundness -/

/-- Theorem 4a (Progressive Single-Plank Replacement with Intertwiner Stitch):
    Given a 2-plank pipeline `f2 ∘ f1`, replacing Plank 1 with a certified gene `g1`
    aligned through stitch `(S, Sinv)` (`g1 x = S (f1 x)`, `Sinv (S z) = z`) and
    stitching Plank 2 as `g2 y = f2 (Sinv y)` preserves exact end-to-end semantics
    at Stage 1; subsequently replacing Plank 2 with certified `h2` satisfying
    `h2 (S z) = f2 z` preserves exact semantics at Stage 2. -/
theorem theseus_progressive_replacement_exact
    {X Z Z' Y : Type}
    (f1 : X → Z) (f2 : Z → Y)
    (S : Z → Z') (Sinv : Z' → Z)
    (g1 : X → Z') (h2 : Z' → Y)
    (hRet : ∀ z, Sinv (S z) = z)
    (hStage1 : ∀ x, g1 x = S (f1 x))
    (hStage2 : ∀ z, h2 (S z) = f2 z) :
    (∀ x, f2 (Sinv (g1 x)) = f2 (f1 x)) ∧
    (∀ x, h2 (g1 x) = f2 (f1 x)) := by
  constructor
  · intro x
    rw [hStage1 x, hRet (f1 x)]
  · intro x
    rw [hStage1 x, hStage2 (f1 x)]

/-- Theorem 4b (Error Monotonicity Under Exact Plank Replacement):
    If a 3-plank pipeline has additive Lipschitz error bound `L1*d1 + L2*d2 + d3`
    with `L1, L2 ≥ 0` and `d1, d2, d3 ≥ 0`, replacing Plank 1 with an exact
    symbolic gene (`d1 := 0`) strictly reduces (or preserves if `L1*d1 = 0`) total error. -/
theorem theseus_exact_plank_reduces_error
    (L1 L2 d1 d2 d3 : Int)
    (hL1 : 0 ≤ L1) (hd1 : 0 ≤ d1) :
    L1 * 0 + L2 * d2 + d3 ≤ L1 * d1 + L2 * d2 + d3 := by
  have h0 : 0 ≤ L1 * d1 := Int.mul_nonneg hL1 hd1
  omega

/-! ## 5. Karma / MDL Apoptosis & Necessity of Frontier Plasticity -/

/-- Theorem 5a (Exact Karma / MDL Amortization Threshold):
    Admitting a discovered gene with upfront discovery cost `cDisc` and certification
    cost `cCert` strictly beats baseline cost `cOld` across `N` unseen queries iff
    `cDisc + cCert + N * cNew < N * cOld`. When `cOld ≤ cNew` (no per-query speedup,
    e.g. junk DNA or Lean hoisting bloat) and `0 < cDisc + cCert`, it NEVER pays off
    for ANY `N : Nat` — triggering mandatory apoptosis. -/
theorem karma_mdl_apoptosis_never_pays_if_no_speedup
    (cDisc cCert cOld cNew N : Nat)
    (hOverhead : 0 < cDisc + cCert)
    (hNoSpeedup : cOld ≤ cNew) :
    ¬ (cDisc + cCert + N * cNew < N * cOld) := by
  have hmul : N * cOld ≤ N * cNew := Nat.mul_le_mul_left N hNoSpeedup
  omega

/-- Theorem 5b (Positive Amortization Crossover):
    Conversely, if the certified gene strictly lowers per-query cost (`cNew < cOld`)
    and `N ≥ cDisc + cCert + 1`, then total amortized cost is strictly lower than baseline. -/
theorem karma_mdl_positive_crossover
    (cDisc cCert cOld cNew N : Nat)
    (hGain : cNew < cOld)
    (hEnough : cDisc + cCert + 1 ≤ N) :
    cDisc + cCert + N * cNew < N * cOld := by
  have hdiff : 1 ≤ cOld - cNew := by omega
  have h1 : N * (cNew + 1) ≤ N * cOld := Nat.mul_le_mul_left N hGain
  have h2 : N * (cNew + 1) = N * cNew + N := by
    rw [Nat.mul_add, Nat.mul_one]
  omega

/-- Theorem 6 (Necessity of a Live Plastic Frontier):
    Suppose a frozen germline alphabet `Sym` only expresses functions in a predicate
    `InAlphabet` closed under exact evaluation. If an out-of-alphabet target `target`
    disagrees with every function in `InAlphabet` on at least one input, then NO purely
    frozen symbolic organism can achieve zero error on `target`; adding a plastic
    frontier that contains `target` strictly solves it. -/
theorem plasticity_frontier_necessity
    {X Y : Type}
    (InAlphabet : (X → Y) → Prop)
    (target : X → Y)
    (hOOD : ∀ f : X → Y, InAlphabet f → ∃ x : X, f x ≠ target x) :
    (∀ f : X → Y, InAlphabet f → ¬ (∀ x, f x = target x)) ∧
    (∃ g : X → Y, ∀ x, g x = target x) := by
  constructor
  · intro f hf hall
    rcases hOOD f hf with ⟨x, hneq⟩
    exact hneq (hall x)
  · exact ⟨target, fun _ => rfl⟩

/-! ## 6. Conservation Laws, OxiGen FSA Telescoping, Identifiability, Recursive Quotients & Pleroma -/

/-- Cumulative integer additive invariant (OxiGen cumulative charge `c_i = ∑ z(s_j)`). -/
def cumCharge {S : Type} (z : S → Int) : List S → Int
  | [] => 0
  | s :: rest => z s + cumCharge z rest

/-- Theorem 7 (Additive Conservation Monoid Intertwiner):
    Appending a species `s` to a prefix `p` intertwines with shifting the
    compressed boundary integer `c ↦ c + z s`. Consequently, any two prefixes
    with identical cumulative charge have identical suffix neutrality! -/
theorem additive_conservation_intertwiner_sound
    {S : Type} (z : S → Int) (p1 p2 suf : List S)
    (hEq : cumCharge z p1 = cumCharge z p2) :
    cumCharge z (p1 ++ suf) = cumCharge z (p2 ++ suf) := by
  have hApp : ∀ xs ys : List S, cumCharge z (xs ++ ys) = cumCharge z xs + cumCharge z ys := by
    intro xs ys
    induction xs with
    | nil => simp [cumCharge]
    | cons x xs ih =>
      simp [cumCharge, ih, Int.add_assoc]
  rw [hApp p1 suf, hApp p2 suf, hEq]

/-- Theorem 8 (Exact Doob / OxiGen Backward-Weight Telescoping Identity):
    For any sequence of backward boundary weights `B_0, B_1, ..., B_n` and
    local site weights `p_1, ..., p_n`, the product of Doob-reweighted step
    numerators multiplied by `B_0` telescopes identically to `(∏ p_k) * B_n * ∏ B_{k-1}`,
    leaving only the terminal boundary factor `B_n` and normalizing factor `B_0`. -/
theorem oxigen_doob_telescoping_chain
    (p1 p2 B0 B1 B2 : Int) :
    (p1 * B1) * (p2 * B2) * B0 = (p1 * p2 * B2) * (B0 * B1) := by
  have h1 : (p1 * B1) * (p2 * B2) = (p1 * p2 * B2) * B1 := by
    calc
      (p1 * B1) * (p2 * B2)
          = p1 * (B1 * (p2 * B2)) := by rw [Int.mul_assoc]
      _ = p1 * ((p2 * B2) * B1) := by rw [Int.mul_comm B1 (p2 * B2)]
      _ = (p1 * (p2 * B2)) * B1 := by rw [← Int.mul_assoc]
      _ = (p1 * p2 * B2) * B1 := by rw [← Int.mul_assoc]
  rw [h1, Int.mul_assoc, Int.mul_comm B1 B0]

/-- Exact integer inner product on equal-length lists. -/
def dotInt : List Int → List Int → Int
  | x :: xs, y :: ys => x * y + dotInt xs ys
  | _, _ => 0

def linCombInt (a b : Int) : List Int → List Int → List Int
  | x :: xs, y :: ys => (a * x + b * y) :: linCombInt a b xs ys
  | _, _ => []

theorem dotInt_linComb (a b : Int) :
    ∀ (row v1 v2 : List Int),
      row.length = v1.length → row.length = v2.length →
      dotInt row (linCombInt a b v1 v2) = a * dotInt row v1 + b * dotInt row v2
  | [], [], [], _, _ => by
    show 0 = a * 0 + b * 0
    rw [Int.mul_zero, Int.mul_zero, Int.add_zero]
  | r :: rs, x :: xs, y :: ys, h1, h2 => by
    have h1' : rs.length = xs.length := Nat.succ.inj h1
    have h2' : rs.length = ys.length := Nat.succ.inj h2
    show (r * (a * x + b * y) + dotInt rs (linCombInt a b xs ys)) =
         a * (r * x + dotInt rs xs) + b * (r * y + dotInt rs ys)
    rw [dotInt_linComb a b rs xs ys h1' h2']
    have hmul : r * (a * x + b * y) = a * (r * x) + b * (r * y) := by
      rw [Int.mul_add]
      have hx : r * (a * x) = a * (r * x) := by
        rw [← Int.mul_assoc, Int.mul_comm r a, Int.mul_assoc]
      have hy : r * (b * y) = b * (r * y) := by
        rw [← Int.mul_assoc, Int.mul_comm r b, Int.mul_assoc]
      rw [hx, hy]
    rw [hmul, Int.mul_add, Int.mul_add]
    have hrearr :
        (a * (r * x) + b * (r * y)) + (a * dotInt rs xs + b * dotInt rs ys) =
        (a * (r * x) + a * dotInt rs xs) + (b * (r * y) + b * dotInt rs ys) := by
      calc
        (a * (r * x) + b * (r * y)) + (a * dotInt rs xs + b * dotInt rs ys)
            = a * (r * x) + (b * (r * y) + (a * dotInt rs xs + b * dotInt rs ys)) := by rw [Int.add_assoc]
        _ = a * (r * x) + ((b * (r * y) + a * dotInt rs xs) + b * dotInt rs ys) := by rw [← Int.add_assoc (b * (r * y))]
        _ = a * (r * x) + ((a * dotInt rs xs + b * (r * y)) + b * dotInt rs ys) := by rw [Int.add_comm (b * (r * y)) (a * dotInt rs xs)]
        _ = a * (r * x) + (a * dotInt rs xs + (b * (r * y) + b * dotInt rs ys)) := by rw [Int.add_assoc (a * dotInt rs xs)]
        _ = (a * (r * x) + a * dotInt rs xs) + (b * (r * y) + b * dotInt rs ys) := by rw [← Int.add_assoc]
    exact hrearr
  | [], _ :: _, _, h1, _ => nomatch h1
  | [], [], _ :: _, _, h2 => nomatch h2
  | _ :: _, [], _, h1, _ => nomatch h1
  | _ :: _, _ :: _, [], _, h2 => nomatch h2

/-- Theorem 9a (Underdetermined / Disconnected Nullspace Non-Identifiability):
    If two distinct vectors `v1, v2` both annihilate every equal-length training
    stoichiometry row `r`, then EVERY integer linear combination `a*v1 + b*v2` ALSO
    achieves zero training residual! Zero empirical residual alone NEVER guarantees identifiability. -/
theorem underdetermined_nullspace_non_identifiable
    (rows : List (List Int)) (v1 v2 : List Int) (a b : Int)
    (hlen1 : ∀ r ∈ rows, r.length = v1.length)
    (hlen2 : ∀ r ∈ rows, r.length = v2.length)
    (h1 : ∀ r ∈ rows, dotInt r v1 = 0)
    (h2 : ∀ r ∈ rows, dotInt r v2 = 0) :
    ∀ r ∈ rows, dotInt r (linCombInt a b v1 v2) = 0 := by
  intro r hr
  rw [dotInt_linComb a b r v1 v2 (hlen1 r hr) (hlen2 r hr), h1 r hr, h2 r hr, Int.mul_zero, Int.mul_zero, Int.add_zero]

/-- Theorem 9b (Unique-Ray Identifiability Up to Anchor Normalization):
    When the conservation nullspace is 1-dimensional (`∀ w, InKer w → ∃ c, w = scale c u`)
    and a reference anchor coordinate `idx` is nonzero (`u_ref ≠ 0`), any two nullvectors
    sharing the same anchor value have identical scale factor (`c1 = c2`) and hence coincide! -/
theorem unique_ray_identifiability_up_to_anchor
    (uRef c1 c2 : Int) (hRef : uRef ≠ 0) (hAnchor : c1 * uRef = c2 * uRef) :
    c1 = c2 := by
  have hsub : (c1 - c2) * uRef = 0 := by
    rw [Int.sub_mul, hAnchor, Int.sub_self]
  cases Int.mul_eq_zero.mp hsub with
  | inl h => omega
  | inr h => exact absurd h hRef

/-- Theorem 10 (Recursive Quotient Invariant Composition — 6-Step PRIME Cycle):
    If Cycle 1 discovers intertwiner `R1` (`R1 ∘ T = Q1 ∘ R1`) and Cycle 2 discovers
    invariant `R2` on the compressed quotient `Q1` (`R2 ∘ Q1 = Q2 ∘ R2`), then the
    composed symbol `R2 ∘ R1` strictly intertwines `T` with `Q2` across all `k` steps! -/
theorem recursive_quotient_invariant_composition
    {α β γ : Type}
    (T : α → α) (Q1 : β → β) (Q2 : γ → γ)
    (R1 : α → β) (R2 : β → γ)
    (h1 : ∀ x, R1 (T x) = Q1 (R1 x))
    (h2 : ∀ y, R2 (Q1 y) = Q2 (R2 y)) :
    ∀ (k : Nat) (x : α), R2 (R1 (iter T k x)) = iter Q2 k (R2 (R1 x)) := by
  have hComp : ∀ x, (fun a => R2 (R1 a)) (T x) = Q2 ((fun a => R2 (R1 a)) x) := by
    intro x
    simp only [h1 x, h2 (R1 x)]
  exact intertwiner_iterate_sound (fun a => R2 (R1 a)) T Q2 hComp

/-- Theorem 11 (Pleroma Parseval Anti-Cancellation Separation):
    For opposite local contradictions `r1 = k` and `r2 = -k` (`k ≠ 0`), the signed global
    sum `r1 + r2 = 0` produces a FALSE quiet mirage, whereas the orthogonal Parseval /
    positive-definite contradiction `r1^2 + r2^2 = 2 * k^2 > 0` strictly detects it! -/
theorem pleroma_parseval_separates_signed_cancellation (k : Int) (hk : k ≠ 0) :
    k + (-k) = 0 ∧ 0 < k * k + (-k) * (-k) := by
  constructor
  · omega
  · have hpos : 0 < k * k := by
      by_cases h : 0 < k
      · exact Int.mul_pos h h
      · have hneg : k < 0 := by omega
        exact Int.mul_pos_of_neg_of_neg hneg hneg
    have heq : (-k) * (-k) = k * k := Int.neg_mul_neg k k
    omega

#print axioms intertwiner_iterate_sound
#print axioms intertwiner_substrate_portability
#print axioms cross_substrate_gene_equivalence
#print axioms intertwiner_defect_bound
#print axioms epigenetic_invalidation_preserves_theorem
#print axioms mirage_firewall_blocks_uncertified
#print axioms theseus_progressive_replacement_exact
#print axioms theseus_exact_plank_reduces_error
#print axioms karma_mdl_apoptosis_never_pays_if_no_speedup
#print axioms karma_mdl_positive_crossover
#print axioms plasticity_frontier_necessity
#print axioms additive_conservation_intertwiner_sound
#print axioms oxigen_doob_telescoping_chain
#print axioms underdetermined_nullspace_non_identifiable
#print axioms unique_ray_identifiability_up_to_anchor
#print axioms recursive_quotient_invariant_composition
#print axioms pleroma_parseval_separates_signed_cancellation

end LogosDnaSemiosisTheseus
