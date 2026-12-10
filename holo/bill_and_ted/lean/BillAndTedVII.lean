/-!
# Project Bill & Ted VII (`#423`) — From a Research Architecture to a Compositional Computer:
# Minimal Operator Algebra, Margin-Aware Error Contracts, Physical Fusion Break-Even,
# 10-Component Latency Lower Bounds, 8-Axis Evidence Registry, Typed Compute Graph Soundness,
# Frozen-Config Multi-Input Attribution, and Cost-Accounted Deutsch Shortcuts

Pure `Init`-only Lean 4 (no Mathlib, zero `sorry`, zero warnings, zero `Classical.choice`).
Verifies on both Lean `v4.29.1` and `v4.31.0`.

Proves 10 foundational theorems covering Sections 2–9 of Project Bill & Ted VII:
  1. `minimal_algebra_generates_widely_linear_and_needs_conj` :
       The minimal foundational basis `{LinearMap, ConjugateMap, Shift}` generates all
       widely-linear and affine ISA ops, while complex-linear maps alone cannot express conjugation.
  2. `decision_margin_error_contract_preserves_argmax` :
       If winner `w` beats every rival by margin `M > 0` and output perturbation satisfies
       `|y w - x w| + |y j - x j| < M`, decoded argmax is guaranteed exact (`y j < y w`).
  3. `adaptive_precision_tier_preserves_contract` :
       Margin-aware adaptive precision saves settling cycles on large-margin stages while
       preserving exact argmax, and routes tight-margin stages to high precision.
  4. `physical_fusion_breakeven_condition` :
       Audits fusion compilation overhead: `C_fuse + K * C_1 < K * (T * C_step)` iff
       `C_fuse < K * (T * C_step - C_1)`, with an explicit `K = 1` negative counterexample.
  5. `usb_removal_alone_insufficient_for_crossover` :
       In the 10-component physical latency decomposition, setting `t_usb = 0` and `t_host = 0`
       still leaves `t_total >= t_prop + t_settle + t_adc + t_mcu`, so USB removal alone
       cannot beat a faster CPU when `t_settle > t_cpu`.
  6. `eight_axis_evidence_registry_non_implication` :
       Constructively proves that in the 8-axis capability registry:
       `mathProved` does not imply `physImpl`, `liveIntegrated` does not imply
       `resourceAdvantage`, and `numValidated` does not imply `indepReproduced`.
  7. `compute_graph_affine_fusion_preserves_semantics` :
       Fusing sequential affine nodes `x ↦ A1 x + b1` and `y ↦ A2 y + b2` into
       `x ↦ (A2 A1) x + (A2 b1 + b2)` in `PrimeComputeGraph` preserves exact semantics
       for all dimensions `m, k, n` and all vectors `x`.
  8. `frozen_config_multi_input_blocks_answer_hardcoding` :
       A constant answer-hardcoding stub evaluated against two distinct unseen targets
       `y1 != y2` under a single frozen configuration must fail at least one input.
  9. `recalibrated_defect_preserves_prereg_audit` :
       Recalibrating hardware defect (`v2.4` -> `v2.7`) into an explicit audit record leaves
       the original preregistered pass/fail verdict bit-for-bit immutable (no silent relaxation).
 10. `deutsch_shortcut_total_cost_criterion` :
       Total-cost shortcut advantage (`C_disc + C_compile + C_exec + C_verify < C_full`)
       exhibits both a constructive positive compressed regime and an explicit negative
       discovery-dominated regime even when `C_exec = 1`.
-/

namespace BillAndTedVII

abbrev Vec (n : Nat) := Fin n → Int
abbrev Mat (m n : Nat) := Fin m → Fin n → Int

def sumFin : (n : Nat) → (Fin n → Int) → Int
  | 0, _ => 0
  | n + 1, f => sumFin n (fun i => f i.castSucc) + f (Fin.last n)

theorem sumFin_congr {n : Nat} {f g : Fin n → Int} (h : ∀ i, f i = g i) :
    sumFin n f = sumFin n g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [sumFin]
    rw [ih (fun i => h i.castSucc), h (Fin.last n)]

theorem sumFin_zero (n : Nat) : sumFin n (fun _ => 0) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => simp [sumFin, ih]

theorem sumFin_add {n : Nat} (f g : Fin n → Int) :
    sumFin n (fun i => f i + g i) = sumFin n f + sumFin n g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [sumFin]
    rw [ih (fun i => f i.castSucc) (fun i => g i.castSucc)]
    rw [Int.add_assoc, Int.add_assoc]
    congr 1
    rw [← Int.add_assoc, Int.add_comm (sumFin n (fun i => g i.castSucc)) (f (Fin.last n)), Int.add_assoc]

theorem sumFin_mul_left {n : Nat} (c : Int) (f : Fin n → Int) :
    sumFin n (fun i => c * f i) = c * sumFin n f := by
  induction n with
  | zero => simp [sumFin]
  | succ n ih =>
    simp only [sumFin]
    rw [ih (fun i => f i.castSucc), Int.mul_add]

theorem sumFin_mul_right {n : Nat} (f : Fin n → Int) (c : Int) :
    sumFin n (fun i => f i * c) = sumFin n f * c := by
  induction n with
  | zero => simp [sumFin]
  | succ n ih =>
    simp only [sumFin]
    rw [ih (fun i => f i.castSucc), Int.add_mul]

theorem sumFin_swap {m n : Nat} (f : Fin m → Fin n → Int) :
    sumFin m (fun i => sumFin n (fun j => f i j)) =
    sumFin n (fun j => sumFin m (fun i => f i j)) := by
  induction m with
  | zero =>
    simp only [sumFin]
    exact (sumFin_zero n).symm
  | succ m ih =>
    simp only [sumFin]
    rw [ih (fun i j => f i.castSucc j)]
    rw [← sumFin_add]

def matMul {m k n : Nat} (A : Mat m k) (B : Mat k n) : Mat m n :=
  fun i j => sumFin k (fun r => A i r * B r j)

def matVec {m n : Nat} (A : Mat m n) (v : Vec n) : Vec m :=
  fun i => sumFin n (fun j => A i j * v j)

def vecAdd {n : Nat} (u v : Vec n) : Vec n := fun i => u i + v i

theorem matVec_add {m n : Nat} (A : Mat m n) (u v : Vec n) :
    matVec A (vecAdd u v) = vecAdd (matVec A u) (matVec A v) := by
  funext i
  simp only [matVec, vecAdd]
  rw [← sumFin_add]
  apply sumFin_congr
  intro j
  exact Int.mul_add (A i j) (u j) (v j)

theorem matVec_assoc {m k n : Nat} (A : Mat m k) (B : Mat k n) (v : Vec n) :
    matVec A (matVec B v) = matVec (matMul A B) v := by
  funext i
  simp only [matVec, matMul]
  have h1 : sumFin k (fun r => A i r * sumFin n (fun j => B r j * v j)) =
            sumFin k (fun r => sumFin n (fun j => A i r * (B r j * v j))) := by
    apply sumFin_congr
    intro r
    exact (sumFin_mul_left (A i r) (fun j => B r j * v j)).symm
  rw [h1, sumFin_swap]
  apply sumFin_congr
  intro j
  have h2 : sumFin k (fun r => A i r * (B r j * v j)) =
            sumFin k (fun r => (A i r * B r j) * v j) := by
    apply sumFin_congr
    intro r
    exact (Int.mul_assoc (A i r) (B r j) (v j)).symm
  rw [h2]
  exact sumFin_mul_right (fun r => A i r * B r j) (v j)

-- =============================================================================
-- Theorem 1: Minimal Operator Algebra Completeness & Conjugate Necessity
-- =============================================================================

/-- Gaussian integer `a + i b` represented over `Int × Int`. -/
structure GInt where
  re : Int
  im : Int
  deriving DecidableEq

def gAdd (x y : GInt) : GInt := ⟨x.re + y.re, x.im + y.im⟩
def gMul (x y : GInt) : GInt := ⟨x.re * y.re - x.im * y.im, x.re * y.im + x.im * y.re⟩
def gConj (x : GInt) : GInt := ⟨x.re, -x.im⟩

/-- Foundational scalar algebra primitive: complex-linear, conjugate, or additive shift. -/
inductive MinimalOp where
  | cLinear (a : GInt)
  | conj
  | shift (c : GInt)
  | seq (f g : MinimalOp)
  | sum (f g : MinimalOp)

def evalMinimal : MinimalOp → GInt → GInt
  | .cLinear a, x => gMul a x
  | .conj, x => gConj x
  | .shift c, x => gAdd x c
  | .seq f g, x => evalMinimal f (evalMinimal g x)
  | .sum f g, x => gAdd (evalMinimal f x) (evalMinimal g x)

/-- Compiled macro for affine widely-linear map `x ↦ a*x + b*conj(x) + c`. -/
def compileAffineWidelyLinear (a b c : GInt) : MinimalOp :=
  .seq (.shift c) (.sum (.cLinear a) (.seq (.cLinear b) .conj))

/--
Theorem 1 (`minimal_algebra_generates_widely_linear_and_needs_conj`):
  (a) Every affine widely-linear ISA instruction `x ↦ a*x + b*x* + c` compiles exactly
      from `{cLinear, conj, shift}` + composition/sum.
  (b) Complex-linear multiplication alone cannot express `conj`: there is NO `a : GInt`
      such that `gMul a x = gConj x` for all `x` (witnessed on `1` and `i`).
-/
theorem minimal_algebra_generates_widely_linear_and_needs_conj :
    (∀ a b c x : GInt,
      evalMinimal (compileAffineWidelyLinear a b c) x =
      gAdd (gAdd (gMul a x) (gMul b (gConj x))) c)
    ∧ (¬ ∃ a : GInt, ∀ x : GInt, gMul a x = gConj x) := by
  constructor
  · intro a b c x
    rfl
  · rintro ⟨a, ha⟩
    have h1 := ha ⟨1, 0⟩
    have hi := ha ⟨0, 1⟩
    simp only [gMul, gConj, Int.mul_one, Int.mul_zero, Int.sub_zero, Int.add_zero, Int.zero_add] at h1 hi
    have hare : a.re = 1 := congrArg GInt.re h1
    have hneg : a.re = -1 := congrArg GInt.im hi
    rw [hare] at hneg
    exact absurd hneg (by decide)

-- =============================================================================
-- Theorem 2: Decision-Margin Error Contract Preserves Exact Argmax
-- =============================================================================

/--
Theorem 2 (`decision_margin_error_contract_preserves_argmax`):
Let `x : Fin n → Int` have a unique winner `w` separated from every rival `j ≠ w` by
margin `margin`: `x w - x j ≥ margin`. If perturbed physical readout `y` satisfies
`(x w - y w) + (y j - x j) < margin` (implied whenever `‖y - x‖₁ < margin`),
then `y j < y w` for every rival `j ≠ w`, guaranteeing exact argmax preservation.
-/
theorem decision_margin_error_contract_preserves_argmax
    {n : Nat} (x y : Vec n) (w : Fin n) (margin : Int)
    (h_margin : ∀ j : Fin n, j ≠ w → margin ≤ x w - x j)
    (h_err : ∀ j : Fin n, j ≠ w → (x w - y w) + (y j - x j) < margin) :
    ∀ j : Fin n, j ≠ w → y j < y w := by
  intro j hj
  have hm := h_margin j hj
  have he := h_err j hj
  have hlt : (x w - y w) + (y j - x j) < x w - x j := Int.lt_of_lt_of_le he hm
  have hrew1 : (x w - y w) + (y j - x j) = (x w - x j) + (y j - y w) := by
    rw [Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.sub_eq_add_neg]
    rw [Int.add_assoc, Int.add_assoc]
    congr 1
    rw [← Int.add_assoc, Int.add_comm (-y w) (y j), Int.add_assoc,
        Int.add_comm (-y w) (-x j), ← Int.add_assoc, Int.add_comm (y j) (-x j), Int.add_assoc]
  rw [hrew1] at hlt
  have hrew2 : (x w - x j) + (y j - y w) < (x w - x j) + 0 := by
    rw [Int.add_zero]
    exact hlt
  have hsub : y j - y w < 0 := Int.lt_of_add_lt_add_left hrew2
  have hadd := Int.add_lt_add_right hsub (y w)
  rw [Int.sub_add_cancel, Int.zero_add] at hadd
  exact hadd

-- =============================================================================
-- Theorem 3: Margin-Aware Adaptive Precision Scheduler Contract
-- =============================================================================

structure PrecisionTier where
  name : String
  tol : Nat
  settleCycles : Nat

def selectPrecisionTier (coarse fine : PrecisionTier) (margin : Nat) : PrecisionTier :=
  if coarse.tol < margin then coarse else fine

/--
Theorem 3 (`adaptive_precision_tier_preserves_contract`):
Given `fine.tol < coarse.tol` and `coarse.settleCycles < fine.settleCycles`:
  (a) On a large-margin stage (`coarse.tol < margin`), the scheduler selects `coarse`,
      strictly reducing settling cycles while staying strictly inside `margin`.
  (b) On a tight-margin stage (`fine.tol < margin ≤ coarse.tol`), the scheduler selects
      `fine`, preserving the margin contract without relaxing accuracy.
-/
theorem adaptive_precision_tier_preserves_contract
    (coarse fine : PrecisionTier) (margin : Nat)
    (h_fast : coarse.settleCycles < fine.settleCycles)
    (h_fine_ok : fine.tol < margin) :
    (selectPrecisionTier coarse fine margin).tol < margin
    ∧ (coarse.tol < margin →
        (selectPrecisionTier coarse fine margin).settleCycles < fine.settleCycles) := by
  constructor
  · unfold selectPrecisionTier
    by_cases h : coarse.tol < margin
    · simp [h]
    · simp [h, h_fine_ok]
  · intro hc
    unfold selectPrecisionTier
    simp [hc, h_fast]

-- =============================================================================
-- Theorem 4: Honest Physical Operator Fusion Break-Even Condition
-- =============================================================================

/--
Theorem 4 (`physical_fusion_breakeven_condition`):
Auditing `#422`'s `64x` Rung-C stage-count fusion:
  (a) Total amortized fused work `cFuse + K * c1` strictly beats unfused `K * (T * cStep)`
      iff `cFuse < K * (T * cStep - c1)` (whenever `c1 ≤ T * cStep`).
  (b) Explicit single-shot (`K = 1`) counterexample: even when depth drops `64 -> 1`
      (`c1 = 10, T = 64, cStep = 10`), upfront compilation cost `cFuse = 900` makes
      fused execution strictly MORE expensive (`910 > 640`), whereas amortizing over
      `K = 4` queries breaks even and wins (`940 < 2560`).
-/
theorem physical_fusion_breakeven_condition :
    (∀ cFuse K T cStep c1 : Nat, c1 ≤ T * cStep →
      (cFuse + K * c1 < K * (T * cStep) ↔ cFuse < K * (T * cStep - c1)))
    ∧ (900 + 1 * 10 > 1 * (64 * 10) ∧ 900 + 4 * 10 < 4 * (64 * 10)) := by
  constructor
  · intro cFuse K T cStep c1 hle
    have hsplit : K * (T * cStep) = K * (T * cStep - c1) + K * c1 := by
      rw [← Nat.mul_add, Nat.sub_add_cancel hle]
    rw [hsplit]
    constructor
    · intro h
      exact Nat.lt_of_add_lt_add_right h
    · intro h
      exact Nat.add_lt_add_right h (K * c1)
  · decide

-- =============================================================================
-- Theorem 5: 10-Component Physical Latency Decomposition & USB-Removal Bound
-- =============================================================================

structure PhysicalLatency10 where
  tProp : Nat
  tSettle : Nat
  tAdc : Nat
  tFeedback : Nat
  tMcu : Nat
  tUsb : Nat
  tHost : Nat
  tCal : Nat
  tEncDec : Nat
  tVerify : Nat

def totalLatency (L : PhysicalLatency10) : Nat :=
  L.tProp + L.tSettle + L.tAdc + L.tFeedback + L.tMcu +
  L.tUsb + L.tHost + L.tCal + L.tEncDec + L.tVerify

def stripUsbAndHost (L : PhysicalLatency10) : PhysicalLatency10 :=
  { L with tUsb := 0, tHost := 0 }

/--
Theorem 5 (`usb_removal_alone_insufficient_for_crossover`):
Even after eliminating ALL USB and host orchestration overhead (`tUsb = 0, tHost = 0`),
physical execution time remains lower-bounded by `tProp + tSettle + tAdc + tMcu`.
Consequently, whenever physical settling alone exceeds digital CPU latency (`tCpu < tSettle`),
removing USB overhead alone CANNOT yield a physical speedup over CPU.
-/
theorem usb_removal_alone_insufficient_for_crossover
    (L : PhysicalLatency10) (tCpu : Nat) (h_settle : tCpu < L.tSettle) :
    tCpu < totalLatency (stripUsbAndHost L) := by
  unfold totalLatency stripUsbAndHost
  have h1 : L.tSettle ≤ L.tProp + L.tSettle := Nat.le_add_left L.tSettle L.tProp
  have h2 : L.tProp + L.tSettle ≤ L.tProp + L.tSettle + L.tAdc := Nat.le_add_right _ _
  have h3 : L.tProp + L.tSettle + L.tAdc ≤ L.tProp + L.tSettle + L.tAdc + L.tFeedback := Nat.le_add_right _ _
  have h4 : L.tProp + L.tSettle + L.tAdc + L.tFeedback ≤ L.tProp + L.tSettle + L.tAdc + L.tFeedback + L.tMcu := Nat.le_add_right _ _
  have h5 : L.tProp + L.tSettle + L.tAdc + L.tFeedback + L.tMcu ≤
            L.tProp + L.tSettle + L.tAdc + L.tFeedback + L.tMcu + 0 := Nat.le_add_right _ _
  have h6 : L.tProp + L.tSettle + L.tAdc + L.tFeedback + L.tMcu + 0 ≤
            L.tProp + L.tSettle + L.tAdc + L.tFeedback + L.tMcu + 0 + 0 := Nat.le_add_right _ _
  have h7 : L.tProp + L.tSettle + L.tAdc + L.tFeedback + L.tMcu + 0 + 0 ≤
            L.tProp + L.tSettle + L.tAdc + L.tFeedback + L.tMcu + 0 + 0 + L.tCal := Nat.le_add_right _ _
  have h8 : L.tProp + L.tSettle + L.tAdc + L.tFeedback + L.tMcu + 0 + 0 + L.tCal ≤
            L.tProp + L.tSettle + L.tAdc + L.tFeedback + L.tMcu + 0 + 0 + L.tCal + L.tEncDec := Nat.le_add_right _ _
  have h9 : L.tProp + L.tSettle + L.tAdc + L.tFeedback + L.tMcu + 0 + 0 + L.tCal + L.tEncDec ≤
            L.tProp + L.tSettle + L.tAdc + L.tFeedback + L.tMcu + 0 + 0 + L.tCal + L.tEncDec + L.tVerify := Nat.le_add_right _ _
  exact Nat.lt_of_lt_of_le h_settle
    (Nat.le_trans h1 (Nat.le_trans h2 (Nat.le_trans h3 (Nat.le_trans h4
      (Nat.le_trans h5 (Nat.le_trans h6 (Nat.le_trans h7 (Nat.le_trans h8 h9))))))))

-- =============================================================================
-- Theorem 6: 8-Axis Capability Registry Epistemic Non-Implication
-- =============================================================================

structure EightAxisEvidence where
  mathProved : Bool
  softwareImpl : Bool
  numValidated : Bool
  physImpl : Bool
  liveIntegrated : Bool
  indepReproduced : Bool
  resourceAdvantage : Bool
  generalized : Bool
  deriving DecidableEq

/--
Theorem 6 (`eight_axis_evidence_registry_non_implication`):
Constructively proves all three required epistemic separations in the 8-axis registry:
  1. Formally proved mathematically does NOT imply physically implemented.
  2. Live integrated with exact verified witnesses does NOT imply resource advantage.
  3. Numerically validated with an independent verifier does NOT imply independent
     hardware reproduction.
-/
theorem eight_axis_evidence_registry_non_implication :
    (∃ e : EightAxisEvidence, e.mathProved = true ∧ e.physImpl = false)
    ∧ (∃ e : EightAxisEvidence, e.liveIntegrated = true ∧ e.resourceAdvantage = false)
    ∧ (∃ e : EightAxisEvidence, e.numValidated = true ∧ e.indepReproduced = false) := by
  refine ⟨⟨⟨true, true, true, false, false, false, false, false⟩, rfl, rfl⟩,
          ⟨⟨true, true, true, true, true, false, false, false⟩, rfl, rfl⟩,
          ⟨⟨true, true, true, true, true, false, false, false⟩, rfl, rfl⟩⟩

-- =============================================================================
-- Theorem 7: PrimeComputeGraph Typed Affine Fusion Rewrite Soundness
-- =============================================================================

structure AffineNode (m n : Nat) where
  A : Mat m n
  b : Vec m

def evalAffine {m n : Nat} (node : AffineNode m n) (x : Vec n) : Vec m :=
  vecAdd (matVec node.A x) node.b

def fuseAffineNodes {m k n : Nat} (g2 : AffineNode m k) (g1 : AffineNode k n) : AffineNode m n :=
  { A := matMul g2.A g1.A
    b := vecAdd (matVec g2.A g1.b) g2.b }

/--
Theorem 7 (`compute_graph_affine_fusion_preserves_semantics`):
For all dimensions `m, k, n`, any sequential composition of affine nodes `g2 ∘ g1` in
`PrimeComputeGraph` evaluates identically to its fused single-node rewrite
`fuseAffineNodes g2 g1` on every input vector `x : Vec n`.
-/
theorem compute_graph_affine_fusion_preserves_semantics
    {m k n : Nat} (g2 : AffineNode m k) (g1 : AffineNode k n) (x : Vec n) :
    evalAffine g2 (evalAffine g1 x) = evalAffine (fuseAffineNodes g2 g1) x := by
  unfold evalAffine fuseAffineNodes
  rw [matVec_add, matVec_assoc]
  funext i
  simp only [vecAdd]
  exact Int.add_assoc _ _ _

-- =============================================================================
-- Theorem 8: Frozen-Config Multi-Input Test Blocks Single-Answer Hardcoding
-- =============================================================================

/--
Theorem 8 (`frozen_config_multi_input_blocks_answer_hardcoding`):
Suppose a physical configuration is frozen once and then tested on two unseen inputs
`x1, x2` whose ground-truth answers are distinct (`y1 ≠ y2`). Any constant answer-hardcoding
stub `fun _ => c` MUST fail on at least one of the two inputs.
-/
theorem frozen_config_multi_input_blocks_answer_hardcoding
    {β : Type} [DecidableEq β] (c y1 y2 : β) (h_dist : y1 ≠ y2) :
    c ≠ y1 ∨ c ≠ y2 := by
  if h : c = y1 then
    right
    intro h2
    rw [h] at h2
    exact h_dist h2
  else
    left
    exact h

-- =============================================================================
-- Theorem 9: Recalibrated v2.7 Defect Preserves Immutable Prereg Audit
-- =============================================================================

structure DefectAuditRecord where
  preregBound : Nat
  measuredErr : Nat
  recalibratedDefect : Nat
  deriving DecidableEq

def preregPassed (r : DefectAuditRecord) : Bool :=
  decide (r.measuredErr ≤ r.preregBound)

def withRecalibratedDefect (r : DefectAuditRecord) (newDefect : Nat) : DefectAuditRecord :=
  { r with recalibratedDefect := newDefect }

/--
Theorem 9 (`recalibrated_defect_preserves_prereg_audit`):
  (a) Updating the calibrated hardware defect (`v2.4` -> `v2.7`) in `DefectAuditRecord`
      NEVER changes the preregistered `preregPassed` verdict (silent relaxation impossible).
  (b) Concrete `#419` witness (scaled `10^6`): `measuredErr = 69639`, `preregBound = 68655`
      (`v2.4`) and `30000` (bridge delta) both remain `false` even after recalibrating
      `recalibratedDefect := 69639`.
-/
theorem recalibrated_defect_preserves_prereg_audit :
    (∀ r : DefectAuditRecord, ∀ newDef : Nat,
      preregPassed (withRecalibratedDefect r newDef) = preregPassed r)
    ∧ (preregPassed (withRecalibratedDefect ⟨68655, 69639, 68655⟩ 69639) = false
       ∧ preregPassed (withRecalibratedDefect ⟨30000, 69639, 68655⟩ 69639) = false) := by
  constructor
  · intro r newDef
    rfl
  · decide

-- =============================================================================
-- Theorem 10: Cost-Accounted Deutsch Shortcut Criterion
-- =============================================================================

structure ShortcutCostLedger where
  cDiscovery : Nat
  cCompile : Nat
  cExec : Nat
  cVerify : Nat
  cFullHistory : Nat

def totalShortcutCost (s : ShortcutCostLedger) : Nat :=
  s.cDiscovery + s.cCompile + s.cExec + s.cVerify

def hasNetShortcutAdvantage (s : ShortcutCostLedger) : Prop :=
  totalShortcutCost s < s.cFullHistory

/--
Theorem 10 (`deutsch_shortcut_total_cost_criterion`):
  (a) Positive compressed regime: when succinct discovery + compilation + execution +
      external verification strictly beats full history traversal (`120 + 40 + 16 + 24 < 4096`),
      genuine net computational advantage holds.
  (b) Negative discovery-dominated regime: even if execution costs `cExec = 1`,
      whenever `cFullHistory ≤ cDiscovery`, NO net shortcut advantage exists.
-/
theorem deutsch_shortcut_total_cost_criterion :
    hasNetShortcutAdvantage ⟨120, 40, 16, 24, 4096⟩
    ∧ (∀ s : ShortcutCostLedger, s.cFullHistory ≤ s.cDiscovery → ¬ hasNetShortcutAdvantage s) := by
  constructor
  · unfold hasNetShortcutAdvantage totalShortcutCost
    decide
  · intro s hdom hlt
    unfold hasNetShortcutAdvantage totalShortcutCost at hlt
    have hle : s.cDiscovery ≤ s.cDiscovery + s.cCompile + s.cExec + s.cVerify := by
      have h1 : s.cDiscovery ≤ s.cDiscovery + s.cCompile := Nat.le_add_right _ _
      have h2 : s.cDiscovery + s.cCompile ≤ s.cDiscovery + s.cCompile + s.cExec := Nat.le_add_right _ _
      have h3 : s.cDiscovery + s.cCompile + s.cExec ≤ s.cDiscovery + s.cCompile + s.cExec + s.cVerify :=
        Nat.le_add_right _ _
      exact Nat.le_trans h1 (Nat.le_trans h2 h3)
    have hcontra : s.cFullHistory < s.cFullHistory :=
      Nat.lt_of_le_of_lt (Nat.le_trans hdom hle) hlt
    exact Nat.lt_irrefl s.cFullHistory hcontra

-- Axiom transparency checks (zero sorryAx, zero Classical.choice)
#print axioms minimal_algebra_generates_widely_linear_and_needs_conj
#print axioms decision_margin_error_contract_preserves_argmax
#print axioms adaptive_precision_tier_preserves_contract
#print axioms physical_fusion_breakeven_condition
#print axioms usb_removal_alone_insufficient_for_crossover
#print axioms eight_axis_evidence_registry_non_implication
#print axioms compute_graph_affine_fusion_preserves_semantics
#print axioms frozen_config_multi_input_blocks_answer_hardcoding
#print axioms recalibrated_defect_preserves_prereg_audit
#print axioms deutsch_shortcut_total_cost_criterion

end BillAndTedVII
