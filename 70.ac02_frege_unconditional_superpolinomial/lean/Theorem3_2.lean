import Mathlib

open scoped BigOperators
open Polynomial

namespace AC02Frege.Theorem3_2

abbrev BoolAlg (α : Type*) := Finset α → ZMod 2

/-!
### 1. Core Monomial Subspaces and Self-Dual Hilbert Palindrome (Theorem 3.2(2))
-/

section HilbertPalindrome

variable {α : Type*} [Fintype α] [DecidableEq α]

def mono (A : Finset α) : BoolAlg α :=
  fun S => if A ⊆ S then 1 else 0

@[simp]
theorem mono_empty : mono (∅ : Finset α) = (1 : BoolAlg α) := by
  funext S
  simp [mono]

theorem powerset_card_zmod2 {β : Type*} [DecidableEq β] (S : Finset β) :
    ((S.powerset.card : Nat) : ZMod 2) = if S = ∅ then 1 else 0 := by
  rw [Finset.card_powerset]
  by_cases h : S = ∅
  · subst h
    simp
  · have hpos : 0 < S.card := Finset.card_pos.mpr (Finset.nonempty_iff_ne_empty.mpr h)
    rcases Nat.exists_eq_succ_of_ne_zero (Nat.ne_of_gt hpos) with ⟨k, hk⟩
    rw [if_neg h, hk, pow_succ, Nat.cast_mul]
    have h2 : ((2 : Nat) : ZMod 2) = 0 := rfl
    rw [h2, mul_zero]

lemma card_interval_eq_powerset_sdiff {S D : Finset α} (hDS : D ⊆ S) :
    (S.powerset.filter (fun A => D ⊆ A)).card = (S \ D).powerset.card := by
  refine Finset.card_bij (fun A _ => A \ D) ?_ ?_ ?_
  · intro A hA
    simp only [Finset.mem_filter, Finset.mem_powerset] at hA ⊢
    intro x hx
    rw [Finset.mem_sdiff] at hx ⊢
    exact ⟨hA.1 hx.1, hx.2⟩
  · intro A1 hA1 A2 hA2 hEq
    simp only [Finset.mem_filter, Finset.mem_powerset] at hA1 hA2
    ext x
    by_cases hxD : x ∈ D
    · exact ⟨fun _ => hA2.2 hxD, fun _ => hA1.2 hxD⟩
    · have h1 : x ∈ A1 ↔ x ∈ A1 \ D := by simp [Finset.mem_sdiff, hxD]
      have h2 : x ∈ A2 ↔ x ∈ A2 \ D := by simp [Finset.mem_sdiff, hxD]
      rw [h1, h2, hEq]
  · intro E hE
    rw [Finset.mem_powerset] at hE
    refine ⟨E ∪ D, ?_, ?_⟩
    · simp only [Finset.mem_filter, Finset.mem_powerset]
      refine ⟨?_, Finset.subset_union_right⟩
      intro x hx
      rcases Finset.mem_union.mp hx with hxE | hxD
      · exact (Finset.mem_sdiff.mp (hE hxE)).1
      · exact hDS hxD
    · ext x
      simp only [Finset.mem_sdiff, Finset.mem_union]
      constructor
      · rintro ⟨hxED, hxNotD⟩
        rcases hxED with hxE | hxD
        · exact hxE
        · exact False.elim (hxNotD hxD)
      · intro hxE
        exact ⟨Or.inl hxE, (Finset.mem_sdiff.mp (hE hxE)).2⟩

def anfCoeff (f : BoolAlg α) (A : Finset α) : ZMod 2 :=
  ∑ D ∈ A.powerset, f D

@[simp]
lemma anfCoeff_zero (A : Finset α) : anfCoeff (0 : BoolAlg α) A = 0 := by
  simp [anfCoeff]

lemma anfCoeff_add (f g : BoolAlg α) (A : Finset α) :
    anfCoeff (f + g) A = anfCoeff f A + anfCoeff g A := by
  simp [anfCoeff, Finset.sum_add_distrib]

lemma anfCoeff_smul (c : ZMod 2) (f : BoolAlg α) (A : Finset α) :
    anfCoeff (c • f) A = c * anfCoeff f A := by
  simp [anfCoeff, Finset.mul_sum]

lemma anfCoeff_sum {ι : Type*} (s : Finset ι) (F : ι → BoolAlg α) (A : Finset α) :
    anfCoeff (∑ i ∈ s, F i) A = ∑ i ∈ s, anfCoeff (F i) A := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a t ha ih =>
      rw [Finset.sum_insert ha, anfCoeff_add, ih, Finset.sum_insert ha]

theorem anfCoeff_mono (B A : Finset α) :
    anfCoeff (mono B) A = if B = A then 1 else 0 := by
  unfold anfCoeff mono
  rw [← Finset.sum_filter]
  by_cases hBA : B ⊆ A
  · rw [Finset.sum_const, nsmul_eq_mul, mul_one,
      card_interval_eq_powerset_sdiff hBA, powerset_card_zmod2 (A \ B)]
    have hEmpty : A \ B = ∅ ↔ B = A := by
      rw [Finset.sdiff_eq_empty_iff_subset]
      exact ⟨fun hAB => Finset.Subset.antisymm hBA hAB,
        fun hEq => hEq ▸ Finset.Subset.refl B⟩
    by_cases hEq : B = A
    · rw [if_pos (hEmpty.mpr hEq), if_pos hEq]
    · rw [if_neg (mt hEmpty.mp hEq), if_neg hEq]
  · have hEmptyFilt : A.powerset.filter (fun D => B ⊆ D) = ∅ := by
      rw [Finset.filter_eq_empty_iff]
      intro D hD hBD
      exact hBA (Finset.Subset.trans hBD (Finset.mem_powerset.mp hD))
    have hNe : B ≠ A := fun h => hBA (h ▸ Finset.Subset.refl B)
    rw [hEmptyFilt, Finset.sum_empty, if_neg hNe]

theorem anf_expansion (f : BoolAlg α) :
    f = ∑ A : Finset α, (anfCoeff f A) • mono A := by
  funext S
  simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, mono]
  have hFilter : (∑ A : Finset α, anfCoeff f A * (if A ⊆ S then (1 : ZMod 2) else 0)) =
      ∑ A ∈ S.powerset, anfCoeff f A := by
    have h1 : (∑ A : Finset α, anfCoeff f A * (if A ⊆ S then (1 : ZMod 2) else 0)) =
        ∑ A ∈ (Finset.univ : Finset (Finset α)), (if A ⊆ S then anfCoeff f A else 0) := by
      refine Finset.sum_congr rfl fun A _ => ?_
      by_cases h : A ⊆ S <;> simp [h]
    rw [h1, ← Finset.sum_filter]
    refine Finset.sum_congr ?_ fun _ _ => rfl
    ext A
    simp [Finset.mem_powerset]
  rw [hFilter]
  unfold anfCoeff
  have hSwap : (∑ A ∈ S.powerset, ∑ D ∈ A.powerset, f D) =
      ∑ D ∈ S.powerset, ∑ A ∈ S.powerset.filter (fun A => D ⊆ A), f D := by
    have hInner : ∀ A ∈ S.powerset,
        (∑ D ∈ A.powerset, f D) = ∑ D ∈ S.powerset, (if D ⊆ A then f D else 0) := by
      intro A hA
      rw [← Finset.sum_filter]
      refine Finset.sum_congr ?_ fun _ _ => rfl
      ext D
      simp only [Finset.mem_powerset, Finset.mem_filter]
      exact ⟨fun hDA => ⟨Finset.Subset.trans hDA (Finset.mem_powerset.mp hA), hDA⟩,
        fun h => h.2⟩
    rw [Finset.sum_congr rfl hInner, Finset.sum_comm]
    refine Finset.sum_congr rfl fun D _ => ?_
    rw [← Finset.sum_filter]
  rw [hSwap]
  have hTerm : ∀ D ∈ S.powerset,
      (∑ A ∈ S.powerset.filter (fun A => D ⊆ A), f D) = if D = S then f S else 0 := by
    intro D hD
    rw [Finset.mem_powerset] at hD
    rw [Finset.sum_const, nsmul_eq_mul, card_interval_eq_powerset_sdiff hD,
      powerset_card_zmod2 (S \ D)]
    have hEmpty : S \ D = ∅ ↔ D = S := by
      rw [Finset.sdiff_eq_empty_iff_subset]
      exact ⟨fun hSD => Finset.Subset.antisymm hD hSD,
        fun hEq => hEq ▸ Finset.Subset.refl S⟩
    by_cases hDS : D = S
    · subst hDS
      simp [hEmpty]
    · have hne : ¬ (S \ D = ∅) := mt hEmpty.mp hDS
      simp [hne, hDS]
  rw [Finset.sum_congr rfl hTerm]
  have hSin : S ∈ S.powerset := Finset.mem_powerset.mpr (Finset.Subset.refl S)
  rw [← Finset.add_sum_erase S.powerset _ hSin]
  simp only [↓reduceIte]
  have hRest : ∑ x ∈ S.powerset.erase S, (if x = S then f S else 0) = 0 :=
    Finset.sum_eq_zero fun x hx => if_neg (Finset.mem_erase.mp hx).1
  rw [hRest, add_zero]

def monoSpan (𝒮 : Finset (Finset α)) : Submodule (ZMod 2) (BoolAlg α) :=
  Submodule.span (ZMod 2) ((mono : Finset α → BoolAlg α) '' (𝒮 : Set (Finset α)))

theorem mono_mem_monoSpan {𝒮 : Finset (Finset α)} {A : Finset α} (hA : A ∈ 𝒮) :
    mono A ∈ monoSpan 𝒮 :=
  Submodule.subset_span ⟨A, hA, rfl⟩

def anfSupportSubmodule (𝒮 : Finset (Finset α)) : Submodule (ZMod 2) (BoolAlg α) where
  carrier := {f | ∀ C ∉ 𝒮, anfCoeff f C = 0}
  add_mem' := fun {f g} hf hg C hC => by rw [anfCoeff_add, hf C hC, hg C hC, add_zero]
  zero_mem' := fun C _ => anfCoeff_zero C
  smul_mem' := fun a {f} hf C hC => by rw [anfCoeff_smul, hf C hC, mul_zero]

theorem monoSpan_eq_anfSupportSubmodule (𝒮 : Finset (Finset α)) :
    monoSpan 𝒮 = anfSupportSubmodule 𝒮 := by
  apply le_antisymm
  · rw [monoSpan, Submodule.span_le]
    rintro _ ⟨B, hB, rfl⟩ C hC
    have hne : B ≠ C := fun h => hC (h ▸ hB)
    change anfCoeff (mono B) C = 0
    rw [anfCoeff_mono, if_neg hne]
  · intro f hf
    rw [anf_expansion f]
    have hSplit : (∑ A : Finset α, anfCoeff f A • mono A) =
        ∑ A ∈ 𝒮, anfCoeff f A • mono A := by
      refine (Finset.sum_subset (Finset.subset_univ 𝒮) ?_).symm
      intro A _ hA
      rw [hf A hA, zero_smul]
    rw [hSplit]
    exact Submodule.sum_mem _ fun A hA => Submodule.smul_mem _ _ (mono_mem_monoSpan hA)

theorem mem_monoSpan_iff (𝒮 : Finset (Finset α)) (f : BoolAlg α) :
    f ∈ monoSpan 𝒮 ↔ ∀ C ∉ 𝒮, anfCoeff f C = 0 := by
  rw [monoSpan_eq_anfSupportSubmodule]
  rfl

def monoSpanEquiv (𝒮 : Finset (Finset α)) :
    ({x // x ∈ 𝒮} → ZMod 2) ≃ₗ[ZMod 2] monoSpan 𝒮 where
  toFun c :=
    ⟨∑ B : {x // x ∈ 𝒮}, c B • mono B.1,
      Submodule.sum_mem _ fun B _ => Submodule.smul_mem _ _ (mono_mem_monoSpan B.2)⟩
  map_add' c₁ c₂ := by
    ext S
    simp [add_smul, Finset.sum_add_distrib]
  map_smul' a c := by
    ext S
    simp [Finset.smul_sum, Pi.smul_apply, smul_assoc, mul_assoc]
  invFun f := fun B => anfCoeff f.1 B.1
  left_inv c := by
    funext A
    simp only [anfCoeff_sum, anfCoeff_smul, anfCoeff_mono]
    rw [← Finset.add_sum_erase Finset.univ _ (Finset.mem_univ A)]
    simp only [↓reduceIte, mul_one]
    have hRest : ∑ B ∈ Finset.univ.erase A,
        c B * (if B.1 = A.1 then (1 : ZMod 2) else 0) = 0 := by
      refine Finset.sum_eq_zero fun B hB => ?_
      have hne : B.1 ≠ A.1 := fun h => (Finset.mem_erase.mp hB).1 (Subtype.ext h)
      rw [if_neg hne, mul_zero]
    rw [hRest, add_zero]
  right_inv f := by
    apply Subtype.ext
    have hf := (mem_monoSpan_iff 𝒮 f.1).mp f.2
    conv_rhs => rw [anf_expansion f.1]
    dsimp only
    rw [Finset.sum_coe_sort 𝒮 (fun B => anfCoeff f.1 B • mono B)]
    refine Finset.sum_subset (Finset.subset_univ 𝒮) fun A _ hA => ?_
    rw [hf A hA, zero_smul]

theorem finrank_monoSpan (𝒮 : Finset (Finset α)) :
    Module.finrank (ZMod 2) (monoSpan 𝒮) = 𝒮.card := by
  rw [← LinearEquiv.finrank_eq (monoSpanEquiv 𝒮), Module.finrank_pi, Fintype.card_coe]

/-- Explicit coefficient-of-sum lemma over `ℤ[X]` avoiding deprecated `Polynomial.finset_sum_coeff`. -/
lemma coeff_finset_sum {β : Type*} (s : Finset β) (F : β → ℤ[X]) (d : Nat) :
    (∑ b ∈ s, F b).coeff d = ∑ b ∈ s, (F b).coeff d := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a t ha ih =>
      rw [Finset.sum_insert ha, Polynomial.coeff_add, ih, Finset.sum_insert ha]

def SelfDualBool (f : Finset α → Bool) : Prop :=
  ∀ A : Finset α, f (Finset.univ \ A) = !(f A)

def zeroComplex (f : Finset α → Bool) : Finset (Finset α) :=
  Finset.univ.filter (fun A => f A = false)

/-- **Theorem 3.2(2) [Full Strength]:**
    For any self-dual Boolean function `f : {0,1}^α → {0,1}`, the Hilbert degree-generating
    polynomials `P_U(X) = ∑_{B ∈ I'} X^|B|` and `P_H(X) = ∑_{C ∉ I'} X^|C|` in `ℤ[X]` satisfy:
    1. Exact reversal: `P_H = ∑_{B ∈ I'} X^{|α| - |B|}`,
    2. Coefficient palindrome: `P_H.coeff d = P_U.coeff (|α| - d)` for all `d ≤ |α|`, and
    3. Cube partition identity: `P_U + P_H = (1 + X) ^ |α|`. -/
theorem theorem_3_2_2_hilbert_palindrome_and_partition
    (f : Finset α → Bool) (hsd : SelfDualBool f) :
    let I' := zeroComplex f
    let P_U : ℤ[X] := ∑ B ∈ I', X ^ B.card
    let P_H : ℤ[X] := ∑ C ∈ Finset.univ \ I', X ^ C.card
    (P_H = ∑ B ∈ I', X ^ (Fintype.card α - B.card)) ∧
    (∀ d ≤ Fintype.card α, P_H.coeff d = P_U.coeff (Fintype.card α - d)) ∧
    (P_U + P_H = (1 + X) ^ Fintype.card α) := by
  intro I' P_U P_H
  have hRev : P_H = ∑ B ∈ I', X ^ (Fintype.card α - B.card) := by
    dsimp only [P_H]
    refine Finset.sum_bij (fun C _ => Finset.univ \ C) ?_ ?_ ?_ ?_
    · intro C hC
      simp only [Finset.mem_sdiff, Finset.mem_univ, true_and, I', zeroComplex,
        Finset.mem_filter] at hC ⊢
      have hCt : f C = true := by cases h : f C <;> simp_all
      have := hsd C
      rw [hCt] at this
      simpa using this
    · intro C1 _ C2 _ hEq
      have := congrArg (fun S => Finset.univ \ S) hEq
      rwa [Finset.sdiff_sdiff_eq_self (Finset.subset_univ C1),
        Finset.sdiff_sdiff_eq_self (Finset.subset_univ C2)] at this
    · intro B hB
      refine ⟨Finset.univ \ B, ?_, Finset.sdiff_sdiff_eq_self (Finset.subset_univ B)⟩
      simp only [Finset.mem_sdiff, Finset.mem_univ, true_and, I', zeroComplex,
        Finset.mem_filter] at hB ⊢
      have := hsd (Finset.univ \ B)
      rw [Finset.sdiff_sdiff_eq_self (Finset.subset_univ B), hB] at this
      intro hFalse
      rw [hFalse] at this
      exact Bool.noConfusion this
    · intro C _
      rw [Finset.card_sdiff_of_subset (Finset.subset_univ C), Finset.card_univ]
      rw [Nat.sub_sub_self (Finset.card_le_univ C)]
  have hCoeff : ∀ d ≤ Fintype.card α, P_H.coeff d = P_U.coeff (Fintype.card α - d) := by
    intro d hd
    rw [hRev]
    dsimp only [P_U]
    rw [coeff_finset_sum, coeff_finset_sum]
    refine Finset.sum_congr rfl fun B _ => ?_
    rw [Polynomial.coeff_X_pow, Polynomial.coeff_X_pow]
    have hle : B.card ≤ Fintype.card α := Finset.card_le_univ B
    by_cases h : Fintype.card α - B.card = d
    · have h2 : Fintype.card α - d = B.card := by omega
      simp [h, h2]
    · have h2 : Fintype.card α - d ≠ B.card := by omega
      have h' : d ≠ Fintype.card α - B.card := fun heq => h heq.symm
      rw [if_neg h', if_neg h2]
  have hSum : P_U + P_H = (1 + X) ^ Fintype.card α := by
    have hUnion : P_U + P_H = ∑ S ∈ (Finset.univ : Finset (Finset α)), (X : ℤ[X]) ^ S.card := by
      dsimp only [P_U, P_H]
      rw [← Finset.sum_union Finset.disjoint_sdiff,
        Finset.union_sdiff_of_subset (Finset.subset_univ I')]
    rw [hUnion, add_comm (1 : ℤ[X]) X, add_pow]
    rw [← Finset.sum_fiberwise_of_maps_to (g := Finset.card)
      (t := Finset.range (Fintype.card α + 1))
      (fun S _ => Finset.mem_range.mpr (Nat.lt_succ_of_le (Finset.card_le_univ S)))]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [Finset.sum_congr rfl (fun i hi => by rw [(Finset.mem_filter.mp hi).2])]
    simp only [Finset.sum_const, nsmul_eq_mul]
    have hPowersetLen : (Finset.univ.filter (fun S : Finset α => S.card = k)) =
        (Finset.univ : Finset α).powersetCard k := by
      ext S
      simp [Finset.mem_powersetCard]
    rw [hPowersetLen, Finset.card_powersetCard, Finset.card_univ]
    ring
  exact ⟨hRev, hCoeff, hSum⟩

end HilbertPalindrome

/-!
### 2. Multi-Graded Block Tensor Decomposition & Hilbert Quotient Bound (Theorem 3.2(3))
-/

section MultiGradedQuotient

variable {ι μ : Type*} [Fintype ι] [DecidableEq ι] [Fintype μ] [DecidableEq μ]

def blockSlice (S : Finset (ι × μ)) (i : ι) : Finset μ :=
  (Finset.univ : Finset μ).filter (fun j => (i, j) ∈ S)

def heavyBlocks (I' : Finset (Finset μ)) (S : Finset (ι × μ)) : Finset ι :=
  (Finset.univ : Finset ι).filter (fun i => blockSlice S i ∉ I')

def fiberMonomials (I' : Finset (Finset μ)) (J : Finset ι) (K : Nat) :
    Finset (Finset (ι × μ)) :=
  (Finset.univ : Finset (Finset (ι × μ))).filter (fun S => heavyBlocks I' S = J ∧ S.card ≤ K)

def boundedBetaMonomials (I' : Finset (Finset μ)) (K Q : Nat) :
    Finset (Finset (ι × μ)) :=
  (Finset.univ : Finset (Finset (ι × μ))).filter
    (fun S => S.card ≤ K ∧ (heavyBlocks I' S).card ≤ Q)

def stdMultiSubspace (I' : Finset (Finset μ)) (J_std : Finset (Finset ι)) (K : Nat) :
    Submodule (ZMod 2) (BoolAlg (ι × μ)) :=
  monoSpan ((Finset.univ : Finset (Finset (ι × μ))).filter
    (fun S => heavyBlocks I' S ∈ J_std ∧ S.card ≤ K))

lemma card_eq_sum_blockSlice (S : Finset (ι × μ)) :
    S.card = ∑ i : ι, (blockSlice S i).card := by
  have hBij : S.card = ((Finset.univ : Finset ι).sigma (fun i => blockSlice S i)).card := by
    refine Finset.card_bij (fun p _ => ⟨p.1, p.2⟩) ?_ ?_ ?_
    · rintro ⟨i, j⟩ hp
      simp [Finset.mem_sigma, blockSlice, hp]
    · rintro ⟨i1, j1⟩ _ ⟨i2, j2⟩ _ hEq
      cases hEq
      rfl
    · rintro ⟨i, j⟩ hp
      simp only [Finset.mem_sigma, Finset.mem_univ, true_and, blockSlice, Finset.mem_filter] at hp
      exact ⟨(i, j), hp, rfl⟩
  rw [hBij, Finset.card_sigma]

lemma prod_X_pow_eq_X_pow_sum {γ : Type*} (s : Finset γ) (g : γ → Nat) :
    (∏ i ∈ s, (X : ℤ[X]) ^ g i) = (X : ℤ[X]) ^ (∑ i ∈ s, g i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a t ha ih =>
      rw [Finset.prod_insert ha, Finset.sum_insert ha, pow_add, ih]

theorem card_fiber_exact_degree_eq_coeff
    (I' : Finset (Finset μ)) (J : Finset ι) (k : Nat) :
    let P_U : ℤ[X] := ∑ B ∈ I', X ^ B.card
    let P_H : ℤ[X] := ∑ C ∈ Finset.univ \ I', X ^ C.card
    ((((Finset.univ : Finset (Finset (ι × μ))).filter
        (fun S => heavyBlocks I' S = J ∧ S.card = k)).card : ℤ)) =
      (P_U ^ (Fintype.card ι - J.card) * P_H ^ J.card).coeff k := by
  intro P_U P_H
  have hProd : P_U ^ (Fintype.card ι - J.card) * P_H ^ J.card =
      ∏ i : ι, (if i ∈ J then P_H else P_U) := by
    rw [← Finset.prod_filter_mul_prod_filter_not Finset.univ (fun i : ι => i ∈ J)]
    have hIn : ∏ i ∈ Finset.univ.filter (fun i => i ∈ J), (if i ∈ J then P_H else P_U) =
        P_H ^ J.card := by
      have h1 : Finset.univ.filter (fun i => i ∈ J) = J := by ext i; simp
      rw [h1]
      calc
        ∏ i ∈ J, (if i ∈ J then P_H else P_U) = ∏ _i ∈ J, P_H :=
          Finset.prod_congr rfl fun i hi => if_pos hi
        _ = P_H ^ J.card := Finset.prod_const P_H
    have hOut : ∏ i ∈ Finset.univ.filter (fun i => i ∉ J), (if i ∈ J then P_H else P_U) =
        P_U ^ (Fintype.card ι - J.card) := by
      have h2 : (Finset.univ.filter (fun i => i ∉ J)).card = Fintype.card ι - J.card := by
        have hsd := Finset.card_sdiff_of_subset (Finset.subset_univ J)
        rw [Finset.card_univ] at hsd
        have hEqSet : Finset.univ.filter (fun i => i ∉ J) = Finset.univ \ J := by
          ext i; simp
        rw [hEqSet, hsd]
      calc
        ∏ i ∈ Finset.univ.filter (fun i => i ∉ J), (if i ∈ J then P_H else P_U)
            = ∏ _i ∈ Finset.univ.filter (fun i => i ∉ J), P_U :=
              Finset.prod_congr rfl fun i hi => if_neg (Finset.mem_filter.mp hi).2
        _ = P_U ^ (Fintype.card ι - J.card) := by rw [Finset.prod_const, h2]
    rw [hIn, hOut, mul_comm]
  rw [hProd]
  let factorSet : ι → Finset (Finset μ) := fun i => if i ∈ J then Finset.univ \ I' else I'
  have hFactorPoly : ∀ i : ι,
      (if i ∈ J then P_H else P_U) = ∑ B ∈ factorSet i, (X : ℤ[X]) ^ B.card := by
    intro i
    by_cases hi : i ∈ J <;> simp [factorSet, hi, P_H, P_U]
  have hProdExpand : (∏ i ∈ (Finset.univ : Finset ι), (if i ∈ J then P_H else P_U)) =
      ∑ tup ∈ Fintype.piFinset factorSet, (X : ℤ[X]) ^ (∑ i : ι, (tup i).card) := by
    have hRw : (∏ i ∈ (Finset.univ : Finset ι), (if i ∈ J then P_H else P_U)) =
        ∏ i ∈ (Finset.univ : Finset ι), ∑ B ∈ factorSet i, (X : ℤ[X]) ^ B.card :=
      Finset.prod_congr rfl fun i _ => hFactorPoly i
    rw [hRw, Finset.prod_sum]
    have hPiEq : (Finset.univ : Finset ι).pi (fun a => factorSet a) =
        (Fintype.piFinset factorSet).attach.image
          (fun f => fun a (_ : a ∈ (Finset.univ : Finset ι)) => f.1 a) := by
      ext g
      simp only [Finset.mem_pi, Finset.mem_univ, forall_true_left, Finset.mem_image,
        Finset.mem_attach, true_and, Subtype.exists, Fintype.mem_piFinset]
      refine ⟨fun hg => ⟨fun a => g a (Finset.mem_univ a), hg, rfl⟩, ?_⟩
      rintro ⟨f, hf, rfl⟩ a
      exact hf a
    rw [hPiEq, Finset.sum_image]
    · have hprodAttach : ∀ x : {x // x ∈ Fintype.piFinset factorSet},
          (∏ i ∈ (Finset.univ : Finset ι).attach, (X : ℤ[X]) ^ (x.1 i).card) =
          ∏ i : ι, (X : ℤ[X]) ^ (x.1 i).card := by
        intro x
        exact Finset.prod_attach (Finset.univ : Finset ι) (fun i => (X : ℤ[X]) ^ (x.1 i).card)
      simp only [hprodAttach]
      have hsumAttach : ∀ x : {x // x ∈ Fintype.piFinset factorSet},
          (∑ i ∈ (Finset.univ : Finset ι).attach, (x.1 i).card) = ∑ i : ι, (x.1 i).card := by
        intro x
        exact Finset.sum_attach (Finset.univ : Finset ι) (fun i => (x.1 i).card)
      simp only [prod_X_pow_eq_X_pow_sum]
      simpa only [hsumAttach] using
        (Finset.sum_attach (Fintype.piFinset factorSet)
          (fun f => (X : ℤ[X]) ^ (∑ a, (f a).card)))
    · intro x _ y _ hxy
      apply Subtype.ext
      funext a
      exact congrFun (congrFun hxy a) (Finset.mem_univ a)
  rw [hProdExpand, coeff_finset_sum]
  have hCoeffEach :
      (∑ b ∈ Fintype.piFinset factorSet, ((X : ℤ[X]) ^ (∑ i : ι, (b i).card)).coeff k) =
      ∑ b ∈ Fintype.piFinset factorSet, (if (∑ i : ι, (b i).card) = k then (1 : ℤ) else 0) :=
    Finset.sum_congr rfl fun b _ => by
      rw [Polynomial.coeff_X_pow]
      by_cases h : (∑ i, (b i).card) = k
      · simp [h]
      · simp [h, Ne.symm h]
  rw [hCoeffEach, ← Finset.sum_filter]
  simp only [Finset.sum_const, nsmul_eq_mul, mul_one]
  congr 1
  refine Finset.card_bij (fun S _ => blockSlice S) ?_ ?_ ?_
  · intro S hS
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Fintype.mem_piFinset] at hS ⊢
    refine ⟨fun i => ?_, ?_⟩
    · have hJi : i ∈ heavyBlocks I' S ↔ i ∈ J := by rw [hS.1]
      simp only [heavyBlocks, Finset.mem_filter, Finset.mem_univ, true_and] at hJi
      by_cases hi : i ∈ J
      · simp [factorSet, hi, hJi.mpr hi]
      · have hInI : blockSlice S i ∈ I' := by
          by_contra hNot
          exact hi (hJi.mp hNot)
        simp [factorSet, hi, hInI]
    · rw [← card_eq_sum_blockSlice S, hS.2]
  · intro S1 _ S2 _ hEq
    ext ⟨i, j⟩
    have hSlice := congrFun hEq i
    have : j ∈ blockSlice S1 i ↔ j ∈ blockSlice S2 i := by rw [hSlice]
    simpa [blockSlice] using this
  · intro tup htup
    simp only [Finset.mem_filter, Fintype.mem_piFinset] at htup
    let S : Finset (ι × μ) :=
      (Finset.univ : Finset (ι × μ)).filter (fun p => p.2 ∈ tup p.1)
    have hSliceEq : blockSlice S = tup := by
      funext i
      ext j
      simp [blockSlice, S]
    refine ⟨S, ?_, hSliceEq⟩
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
    refine ⟨?_, ?_⟩
    · ext i
      simp only [heavyBlocks, Finset.mem_filter, Finset.mem_univ, true_and, hSliceEq]
      have hiMem := htup.1 i
      by_cases hi : i ∈ J
      · simp only [factorSet, hi, ↓reduceIte, Finset.mem_sdiff, Finset.mem_univ, true_and] at hiMem
        exact ⟨fun _ => hi, fun _ => hiMem⟩
      · simp only [factorSet, hi, ↓reduceIte] at hiMem
        exact ⟨fun hNot => False.elim (hNot hiMem), fun hIn => False.elim (hi hIn)⟩
    · rw [card_eq_sum_blockSlice S, hSliceEq, htup.2]

/-- **Theorem 3.2(3) [Full Strength]:**
    Exact multi-graded Hilbert quotient dimension lower bound on `W_{K, Q} ⧸ (Ĉ_D ⊓ W_{K, Q})`. -/
theorem theorem_3_2_3_multigraded_hilbert_quotient_bound
    (I' : Finset (Finset μ))
    (K Q : Nat)
    (J_std : Finset (Finset ι))
    (hJ_le : ∀ J ∈ J_std, J.card ≤ Q)
    (C_hat : Submodule (ZMod 2) (BoolAlg (ι × μ)))
    (hDisjoint : Disjoint (stdMultiSubspace I' J_std K) C_hat) :
    let P_U : ℤ[X] := ∑ B ∈ I', X ^ B.card
    let P_H : ℤ[X] := ∑ C ∈ Finset.univ \ I', X ^ C.card
    let W_KQ := monoSpan (boundedBetaMonomials I' K Q)
    let C_in_W : Submodule (ZMod 2) W_KQ := C_hat.comap W_KQ.subtype
    ((Module.finrank (ZMod 2) (W_KQ ⧸ C_in_W) : ℤ)) ≥
      ∑ J ∈ J_std, ∑ k ∈ Finset.range (K + 1),
        (P_U ^ (Fintype.card ι - J.card) * P_H ^ J.card).coeff k := by
  intro P_U P_H W_KQ C_in_W
  set S_std := stdMultiSubspace I' J_std K
  have hSubW : S_std ≤ W_KQ := by
    refine Submodule.span_mono ?_
    rintro _ ⟨S, hS, rfl⟩
    simp only [Finset.mem_coe, Finset.mem_filter, Finset.mem_univ, true_and] at hS
    exact ⟨S, Finset.mem_coe.mpr (Finset.mem_filter.mpr
      ⟨Finset.mem_univ S, hS.2, hJ_le _ hS.1⟩), rfl⟩
  let incl : S_std →ₗ[ZMod 2] W_KQ := Submodule.inclusion hSubW
  let proj : S_std →ₗ[ZMod 2] (W_KQ ⧸ C_in_W) := C_in_W.mkQ.comp incl
  have hProjInj : Function.Injective proj := by
    rw [← LinearMap.ker_eq_bot, Submodule.eq_bot_iff]
    intro x hx
    rw [LinearMap.mem_ker] at hx
    change Submodule.Quotient.mk (incl x) = 0 at hx
    rw [Submodule.Quotient.mk_eq_zero] at hx
    have hxC : (x : BoolAlg (ι × μ)) ∈ C_hat := hx
    have hxS : (x : BoolAlg (ι × μ)) ∈ S_std := x.2
    have hZero : (x : BoolAlg (ι × μ)) = 0 :=
      Submodule.disjoint_def.mp hDisjoint _ hxS hxC
    exact Subtype.ext hZero
  have hRankLe : Module.finrank (ZMod 2) S_std ≤ Module.finrank (ZMod 2) (W_KQ ⧸ C_in_W) :=
    LinearMap.finrank_le_finrank_of_injective hProjInj
  have hRankStd : (Module.finrank (ZMod 2) S_std : ℤ) =
      ∑ J ∈ J_std, ∑ k ∈ Finset.range (K + 1),
        (P_U ^ (Fintype.card ι - J.card) * P_H ^ J.card).coeff k := by
    change (Module.finrank (ZMod 2)
      (monoSpan ((Finset.univ : Finset (Finset (ι × μ))).filter
        (fun S => heavyBlocks I' S ∈ J_std ∧ S.card ≤ K))) : ℤ) = _
    rw [finrank_monoSpan]
    have hPartJ : ((Finset.univ : Finset (Finset (ι × μ))).filter
          (fun S => heavyBlocks I' S ∈ J_std ∧ S.card ≤ K)).card =
        ∑ J ∈ J_std, (fiberMonomials I' J K).card := by
      rw [← Finset.card_biUnion]
      · congr 1
        ext S
        simp [fiberMonomials]
      · intro J1 _ J2 _ hne
        apply Finset.disjoint_left.mpr
        intro S h1 h2
        simp only [fiberMonomials, Finset.mem_filter] at h1 h2
        exact hne (h1.2.1.symm.trans h2.2.1)
    rw [hPartJ, Nat.cast_sum]
    refine Finset.sum_congr rfl fun J _ => ?_
    have hPartK : (fiberMonomials I' J K).card =
        ∑ k ∈ Finset.range (K + 1),
          ((Finset.univ : Finset (Finset (ι × μ))).filter
            (fun S => heavyBlocks I' S = J ∧ S.card = k)).card := by
      rw [← Finset.card_biUnion]
      · congr 1
        ext S
        simp only [fiberMonomials, Finset.mem_filter, Finset.mem_univ, true_and,
          Finset.mem_biUnion, Finset.mem_range, Nat.lt_succ_iff]
        exact ⟨fun ⟨hJ, hK⟩ => ⟨S.card, hK, hJ, rfl⟩,
          fun ⟨k, hk, hJ, hEq⟩ => ⟨hJ, hEq ▸ hk⟩⟩
      · intro k1 _ k2 _ hne
        apply Finset.disjoint_left.mpr
        intro S h1 h2
        simp only [Finset.mem_filter] at h1 h2
        exact hne (h1.2.2.symm.trans h2.2.2)
    rw [hPartK, Nat.cast_sum]
    refine Finset.sum_congr rfl fun k _ => ?_
    exact card_fiber_exact_degree_eq_coeff I' J k
  have hRankLeZ : (Module.finrank (ZMod 2) S_std : ℤ) ≤
      (Module.finrank (ZMod 2) (W_KQ ⧸ C_in_W) : ℤ) := Int.ofNat_le.mpr hRankLe
  linarith

end MultiGradedQuotient

end AC02Frege.Theorem3_2

