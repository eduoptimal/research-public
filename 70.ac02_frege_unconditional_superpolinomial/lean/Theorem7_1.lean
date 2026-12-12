import Mathlib

open scoped BigOperators

namespace AC02Frege.Theorem7_1

abbrev BoolAlg (α : Type*) := Finset α → ZMod 2

/-!
### 1. Multilinear Boolean Ring Core, Degree Filtration, and OR-Hankel Gram Identity (7.1)
-/

section ORHankelAndBasis

variable {α : Type*} [Fintype α] [DecidableEq α]

def mono (A : Finset α) : BoolAlg α :=
  fun S => if A ⊆ S then 1 else 0

@[simp]
theorem mono_empty : mono (∅ : Finset α) = (1 : BoolAlg α) := by
  funext S
  simp [mono]

theorem mono_mul_mono (A B : Finset α) : mono A * mono B = mono (A ∪ B) := by
  funext S
  simp only [Pi.mul_apply, mono, Finset.union_subset_iff]
  by_cases hA : A ⊆ S <;> by_cases hB : B ⊆ S <;> simp [hA, hB]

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

lemma anfCoeff_sum {γ : Type*} (s : Finset γ) (F : γ → BoolAlg α) (A : Finset α) :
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

def degSets (d : Nat) : Finset (Finset α) :=
  Finset.univ.filter (fun A : Finset α => A.card ≤ d)

def degSubspace (d : Nat) : Submodule (ZMod 2) (BoolAlg α) :=
  monoSpan (degSets d)

lemma empty_mem_degSets (d : Nat) : (∅ : Finset α) ∈ degSets d := by
  simp [degSets]

lemma mul_mem_degSubspace {d₁ d₂ : Nat} {f g : BoolAlg α}
    (hf : f ∈ degSubspace d₁) (hg : g ∈ degSubspace d₂) :
    f * g ∈ degSubspace (d₁ + d₂) := by
  have hfExp : f = ∑ A ∈ degSets d₁, anfCoeff f A • mono A := by
    calc
      f = ∑ A : Finset α, anfCoeff f A • mono A := anf_expansion f
      _ = ∑ A ∈ degSets d₁, anfCoeff f A • mono A := by
            refine (Finset.sum_subset (Finset.subset_univ (degSets d₁)) fun A _ hNot => ?_).symm
            rw [(mem_monoSpan_iff (degSets d₁) f).mp hf A hNot, zero_smul]
  have hgExp : g = ∑ B ∈ degSets d₂, anfCoeff g B • mono B := by
    calc
      g = ∑ B : Finset α, anfCoeff g B • mono B := anf_expansion g
      _ = ∑ B ∈ degSets d₂, anfCoeff g B • mono B := by
            refine (Finset.sum_subset (Finset.subset_univ (degSets d₂)) fun B _ hNot => ?_).symm
            rw [(mem_monoSpan_iff (degSets d₂) g).mp hg B hNot, zero_smul]
  rw [hfExp, hgExp, Finset.sum_mul]
  refine Submodule.sum_mem (degSubspace (d₁ + d₂)) fun A hA => ?_
  rw [Finset.mul_sum]
  refine Submodule.sum_mem (degSubspace (d₁ + d₂)) fun B hB => ?_
  have hTerm : (anfCoeff f A • mono A) * (anfCoeff g B • mono B) =
      (anfCoeff f A * anfCoeff g B) • mono (A ∪ B) := by
    rw [smul_mul_assoc, mul_smul_comm, smul_smul, mono_mul_mono]
  rw [hTerm]
  have hAcard : A.card ≤ d₁ := (Finset.mem_filter.mp hA).2
  have hBcard : B.card ≤ d₂ := (Finset.mem_filter.mp hB).2
  have hUcard : (A ∪ B).card ≤ d₁ + d₂ :=
    le_trans (Finset.card_union_le A B) (Nat.add_le_add hAcard hBcard)
  exact Submodule.smul_mem (degSubspace (d₁ + d₂)) _
    (mono_mem_monoSpan (Finset.mem_filter.mpr ⟨Finset.mem_univ (A ∪ B), hUcard⟩))

/-- **Equation (7.1) [Full Strength]:**
    OR-Hankel Gram factorization `H_g = V_S * V_Sᵀ`, symmetry `H_gᵀ = H_g`, and diagonal identity
    `H_g A A = H_g ∅ A`. -/
theorem eq_7_1_or_hankel_gram (g : Finset α → Bool) (d : Nat) :
    let S_supp : Finset (Finset α) := Finset.univ.filter (fun z => g z = true)
    let gFn : BoolAlg α := fun z => if g z = true then 1 else 0
    let H_g : Matrix {A // A ∈ degSets (α := α) d} {B // B ∈ degSets (α := α) d} (ZMod 2) :=
      fun A B => ∑ z : Finset α, gFn z * mono (A.1 ∪ B.1) z
    let V_S : Matrix {A // A ∈ degSets (α := α) d} {z // z ∈ S_supp} (ZMod 2) :=
      fun A z => mono A.1 z.1
    H_g = V_S * V_S.transpose ∧
    H_g.transpose = H_g ∧
    (∀ A : {A // A ∈ degSets (α := α) d},
      H_g A A = H_g ⟨∅, empty_mem_degSets d⟩ A) := by
  intro S_supp gFn H_g V_S
  refine ⟨?_, ?_, ?_⟩
  · ext A B
    rw [Matrix.mul_apply]
    simp only [Matrix.transpose_apply]
    change (∑ z : Finset α, gFn z * mono (A.1 ∪ B.1) z) =
      ∑ z : {z // z ∈ S_supp}, mono A.1 z.1 * mono B.1 z.1
    calc
      (∑ z : Finset α, gFn z * mono (A.1 ∪ B.1) z)
          = ∑ z ∈ (Finset.univ : Finset (Finset α)),
              if g z = true then mono (A.1 ∪ B.1) z else 0 := by
            refine Finset.sum_congr rfl fun z _ => ?_
            dsimp only [gFn]
            cases hgz : g z <;> simp
      _ = ∑ z ∈ S_supp, mono (A.1 ∪ B.1) z := by
            dsimp only [S_supp]
            exact (Finset.sum_filter (s := (Finset.univ : Finset (Finset α)))
              (p := fun z => g z = true) (f := fun z => mono (A.1 ∪ B.1) z)).symm
      _ = ∑ z : {z // z ∈ S_supp}, mono (A.1 ∪ B.1) z.1 :=
            (Finset.sum_attach S_supp (fun z => mono (A.1 ∪ B.1) z)).symm
      _ = ∑ z : {z // z ∈ S_supp}, mono A.1 z.1 * mono B.1 z.1 := by
            refine Finset.sum_congr rfl fun z _ => ?_
            exact (congrFun (mono_mul_mono A.1 B.1) z.1).symm
  · ext A B
    rw [Matrix.transpose_apply]
    dsimp only [H_g]
    rw [Finset.union_comm B.1 A.1]
  · intro A
    simp only [H_g, Finset.union_idempotent, Finset.empty_union]

end ORHankelAndBasis

/-!
### 2. Full-Strength Proof of Theorem 7.1(2) (Co-Affine Cover Algebraic Immunity Ceiling)
-/

section AffineCoverCeiling

variable {α : Type*} [Fintype α] [DecidableEq α]

def parityPoly (w : Finset α) (c : ZMod 2) : BoolAlg α :=
  (fun _ => c) + ∑ i ∈ w, mono {i}

theorem parityPoly_mem_degOne (w : Finset α) (c : ZMod 2) :
    parityPoly w c ∈ degSubspace 1 := by
  unfold parityPoly
  have hConst : (fun _ : Finset α => c) ∈ degSubspace (α := α) 1 := by
    have : (fun _ : Finset α => c) = c • mono (∅ : Finset α) := by
      funext S
      simp [mono]
    rw [this]
    exact Submodule.smul_mem _ _ (mono_mem_monoSpan (empty_mem_degSets 1))
  refine Submodule.add_mem _ hConst (Submodule.sum_mem _ fun i _ => ?_)
  exact mono_mem_monoSpan (Finset.mem_filter.mpr ⟨Finset.mem_univ {i}, by simp⟩)

theorem parityPoly_zero_or_one (w : Finset α) (c : ZMod 2) (S : Finset α) :
    parityPoly w c S = 0 ∨ parityPoly w c S = 1 := by
  generalize hx : parityPoly w c S = x
  fin_cases x
  · exact Or.inl rfl
  · exact Or.inr rfl

abbrev AffineSpec (α : Type*) := List (Finset α × ZMod 2)

def affineIndPoly (eqs : AffineSpec α) : BoolAlg α :=
  (eqs.map fun wc => parityPoly wc.1 wc.2).prod

def affinePts (eqs : AffineSpec α) : Finset (Finset α) :=
  Finset.univ.filter (fun S => affineIndPoly eqs S = 1)

theorem affineIndPoly_eval (eqs : AffineSpec α) (S : Finset α) :
    affineIndPoly eqs S = if S ∈ affinePts eqs then 1 else 0 := by
  have h01 : ∀ L : AffineSpec α, affineIndPoly L S = 0 ∨ affineIndPoly L S = 1 := by
    intro L
    induction L with
    | nil =>
        right
        rfl
    | cons wc rest ih =>
        have hProd : affineIndPoly (wc :: rest) S =
            parityPoly wc.1 wc.2 S * affineIndPoly rest S := by
          simp [affineIndPoly]
        rw [hProd]
        rcases parityPoly_zero_or_one wc.1 wc.2 S with h0 | h1
        · left
          rw [h0, zero_mul]
        · rw [h1, one_mul]
          exact ih
  simp only [affinePts, Finset.mem_filter, Finset.mem_univ, true_and]
  rcases h01 eqs with h0 | h1
  · rw [h0, if_neg (by decide)]
  · rw [h1, if_pos rfl]

theorem affineIndPoly_mem_degSubspace (eqs : AffineSpec α) :
    affineIndPoly eqs ∈ degSubspace eqs.length := by
  induction eqs with
  | nil =>
      simp only [affineIndPoly, List.map_nil, List.prod_nil, List.length_nil]
      rw [← mono_empty]
      exact mono_mem_monoSpan (empty_mem_degSets 0)
  | cons wc rest ih =>
      have hProd : affineIndPoly (wc :: rest) = parityPoly wc.1 wc.2 * affineIndPoly rest := by
        simp [affineIndPoly]
      rw [hProd, List.length_cons, Nat.add_comm _ 1]
      exact mul_mem_degSubspace (parityPoly_mem_degOne wc.1 wc.2) ih

/-- **Theorem 7.1(2) [Full Strength]:**
    Co-Affine Cover Algebraic Immunity Ceiling: any cover of `≥ 2^{|α| - 1}` points of `{0,1}^α`
    by `M` affine subspaces produces an explicit non-zero annihilator `1_{U_{a₀}}` of degree
    `r_{a₀}` satisfying `2^{r_{a₀}} ≤ 2 * M` and `1_{U_{a₀}} * (1 + h) = 0`. -/
theorem theorem_7_1_2_affine_cover_ai_ceiling [Nonempty α]
    {M : Nat} (hM_pos : 0 < M)
    (h_fn : Finset α → Bool)
    (specs : Fin M → AffineSpec α)
    (hCoverSub : ∀ a : Fin M, ∀ S ∈ affinePts (specs a), h_fn S = true)
    (hCoverHalf : 2 ^ (Fintype.card α - 1) ≤
      ((Finset.univ : Finset (Fin M)).biUnion (fun a => affinePts (specs a))).card)
    (hCodimCard : ∀ a : Fin M,
      (affinePts (specs a)).card * 2 ^ (specs a).length ≤ 2 ^ Fintype.card α) :
    let hPoly : BoolAlg α := fun S => if h_fn S = true then 1 else 0
    ∃ a₀ : Fin M,
      2 ^ (specs a₀).length ≤ 2 * M ∧
      affineIndPoly (specs a₀) ≠ 0 ∧
      affineIndPoly (specs a₀) ∈ degSubspace (specs a₀).length ∧
      affineIndPoly (specs a₀) * (1 + hPoly) = 0 := by
  intro hPoly
  have hSumGe : 2 ^ (Fintype.card α - 1) ≤ ∑ a : Fin M, (affinePts (specs a)).card :=
    le_trans hCoverHalf Finset.card_biUnion_le
  haveI : Nonempty (Fin M) := Fin.pos_iff_nonempty.mp hM_pos
  obtain ⟨a₀, _, ha₀_max⟩ :=
    Finset.exists_max_image Finset.univ (fun a : Fin M => (affinePts (specs a)).card)
      Finset.univ_nonempty
  have hSumLe : (∑ a : Fin M, (affinePts (specs a)).card) ≤
      M * (affinePts (specs a₀)).card := by
    calc
      (∑ a : Fin M, (affinePts (specs a)).card)
          ≤ ∑ _a : Fin M, (affinePts (specs a₀)).card :=
            Finset.sum_le_sum fun a ha => ha₀_max a ha
      _ = M * (affinePts (specs a₀)).card := by simp
  have ha₀ : 2 ^ (Fintype.card α - 1) ≤ M * (affinePts (specs a₀)).card :=
    le_trans hSumGe hSumLe
  have hPowPos : 0 < 2 ^ (Fintype.card α - 1) := Nat.pow_pos (by norm_num : 0 < 2)
  have hCardPos : 0 < (affinePts (specs a₀)).card := by
    by_contra hNotPos
    have hZero : (affinePts (specs a₀)).card = 0 := by omega
    rw [hZero, mul_zero] at ha₀
    omega
  have hPowSplit : 2 * 2 ^ (Fintype.card α - 1) = 2 ^ Fintype.card α := by
    have hm1 : 1 ≤ Fintype.card α := Fintype.card_pos
    calc
      2 * 2 ^ (Fintype.card α - 1)
          = 2 ^ (Fintype.card α - 1) * 2 := Nat.mul_comm _ _
      _ = 2 ^ ((Fintype.card α - 1) + 1) := (pow_succ _ _).symm
      _ = 2 ^ Fintype.card α := by rw [Nat.sub_add_cancel hm1]
  have hCodimBound : 2 ^ (specs a₀).length ≤ 2 * M := by
    have h1 : (2 ^ (Fintype.card α - 1)) * 2 ^ (specs a₀).length ≤
        (M * (affinePts (specs a₀)).card) * 2 ^ (specs a₀).length :=
      Nat.mul_le_mul_right _ ha₀
    have h2 : (M * (affinePts (specs a₀)).card) * 2 ^ (specs a₀).length ≤
        M * 2 ^ Fintype.card α := by
      rw [mul_assoc]
      exact Nat.mul_le_mul_left M (hCodimCard a₀)
    have h3 : (2 ^ (Fintype.card α - 1)) * 2 ^ (specs a₀).length ≤
        (2 ^ (Fintype.card α - 1)) * (2 * M) := by
      calc
        (2 ^ (Fintype.card α - 1)) * 2 ^ (specs a₀).length ≤ M * 2 ^ Fintype.card α :=
          le_trans h1 h2
        _ = M * (2 * 2 ^ (Fintype.card α - 1)) := by rw [hPowSplit]
        _ = (2 ^ (Fintype.card α - 1)) * (2 * M) := by ring
    exact Nat.le_of_mul_le_mul_left h3 hPowPos
  have hNonZero : affineIndPoly (specs a₀) ≠ 0 := by
    rcases Finset.card_pos.mp hCardPos with ⟨S₀, hS₀⟩
    intro hZeroFn
    have hEval0 : affineIndPoly (specs a₀) S₀ = 0 := by rw [hZeroFn]; rfl
    have hEval1 : affineIndPoly (specs a₀) S₀ = 1 := (Finset.mem_filter.mp hS₀).2
    rw [hEval1] at hEval0
    exact one_ne_zero hEval0
  have hAnn : affineIndPoly (specs a₀) * (1 + hPoly) = 0 := by
    funext S
    change affineIndPoly (specs a₀) S * (1 + hPoly S) = 0
    rw [affineIndPoly_eval]
    by_cases hS : S ∈ affinePts (specs a₀)
    · have hTrue := hCoverSub a₀ S hS
      have h11 : (1 : ZMod 2) + 1 = 0 := rfl
      rw [if_pos hS]
      dsimp only [hPoly]
      rw [if_pos hTrue, h11, mul_zero]
    · rw [if_neg hS, zero_mul]
  exact ⟨a₀, hCodimBound, hNonZero, affineIndPoly_mem_degSubspace (specs a₀), hAnn⟩

end AffineCoverCeiling

/-!
### 3. Full-Strength Proof of Theorem 7.1(3) (Exact Single-Monomial Rank Formula (7.2) & (7.3))
-/

section SingleMonomialRank

variable {α : Type*} [Fintype α] [DecidableEq α]

def lmulMap (g : BoolAlg α) : BoolAlg α →ₗ[ZMod 2] BoolAlg α where
  toFun u := g * u
  map_add' u v := mul_add g u v
  map_smul' c u := by
    simp only [RingHom.id_apply]
    exact mul_smul_comm c g u

@[simp]
lemma lmulMap_apply (g u : BoolAlg α) : lmulMap g u = g * u := rfl

/-- The multiplication operator `L_g : V_{k-1}(ℬ_α) →ₗ[ZMod 2] (ℬ_α ⧸ V_k(ℬ_α))`. -/
def hankelMultOp (k : Nat) (g : BoolAlg α) :
    degSubspace (α := α) (k - 1) →ₗ[ZMod 2] (BoolAlg α ⧸ degSubspace (α := α) k) :=
  (degSubspace k).mkQ.comp ((lmulMap g).comp (degSubspace (k - 1)).subtype)

/-- **Equation (7.2) — Exact Single-Monomial Multiplication Rank Formula [Full Strength]:**
    For any subset `C ⊆ α` and `k ≥ 1`,
    `rank_{𝔽₂}(L_{z^C}) = ∑_{j ∈ Icc (k + 1 - |C|) (k - 1)} Nat.choose (|α| - |C|) j`. -/
theorem theorem_7_1_3_single_monomial_rank_formula (k : Nat) (hk : 1 ≤ k) (C : Finset α) :
    Module.finrank (ZMod 2) (LinearMap.range (hankelMultOp k (mono C))) =
      ∑ j ∈ Finset.Icc (k + 1 - C.card) (k - 1),
        Nat.choose (Fintype.card α - C.card) j := by
  let validOutside : Finset (Finset α) :=
    (Finset.univ \ C).powerset.filter (fun E => k + 1 - C.card ≤ E.card ∧ E.card ≤ k - 1)
  let buildInput : ({E // E ∈ validOutside} → ZMod 2) →ₗ[ZMod 2] degSubspace (α := α) (k - 1) :=
    { toFun := fun c =>
        ⟨∑ E : {E // E ∈ validOutside}, c E • mono E.1,
          Submodule.sum_mem (degSubspace (k - 1)) fun E _ =>
            Submodule.smul_mem (degSubspace (k - 1)) (c E)
              (mono_mem_monoSpan (Finset.mem_filter.mpr
                ⟨Finset.mem_univ E.1, (Finset.mem_filter.mp E.2).2.2⟩))⟩
      map_add' := fun c₁ c₂ => Subtype.ext (by
        change (∑ E : {E // E ∈ validOutside}, (c₁ E + c₂ E) • mono E.1) =
          (∑ E : {E // E ∈ validOutside}, c₁ E • mono E.1) +
          (∑ E : {E // E ∈ validOutside}, c₂ E • mono E.1)
        rw [Finset.sum_congr rfl fun E _ => add_smul (c₁ E) (c₂ E) (mono E.1),
          Finset.sum_add_distrib])
      map_smul' := fun a c => Subtype.ext (by
        change (∑ E : {E // E ∈ validOutside}, (a * c E) • mono E.1) =
          a • (∑ E : {E // E ∈ validOutside}, c E • mono E.1)
        rw [Finset.smul_sum]
        refine Finset.sum_congr rfl fun E _ => mul_smul a (c E) (mono E.1)) }
  let φ : ({E // E ∈ validOutside} → ZMod 2) →ₗ[ZMod 2]
      LinearMap.range (hankelMultOp k (mono C)) :=
    { toFun := fun c => ⟨hankelMultOp k (mono C) (buildInput c), ⟨buildInput c, rfl⟩⟩
      map_add' := fun c₁ c₂ => Subtype.ext (by
        calc
          hankelMultOp k (mono C) (buildInput (c₁ + c₂))
              = hankelMultOp k (mono C) (buildInput c₁ + buildInput c₂) := by rw [map_add]
          _ = hankelMultOp k (mono C) (buildInput c₁) +
                hankelMultOp k (mono C) (buildInput c₂) := map_add _ _ _)
      map_smul' := fun a c => Subtype.ext (by
        calc
          hankelMultOp k (mono C) (buildInput (a • c))
              = hankelMultOp k (mono C) (a • buildInput c) := by rw [map_smul]
          _ = a • hankelMultOp k (mono C) (buildInput c) := map_smul _ _ _) }
  -- Step 1: Injectivity of `φ` via ANF coefficient extraction (zero `Finsupp` / `Basis`)
  have hφ_inj : Function.Injective φ := by
    rw [← LinearMap.ker_eq_bot, Submodule.eq_bot_iff]
    intro c hc
    rw [LinearMap.mem_ker] at hc
    have hQuotZero : (degSubspace k).mkQ (mono C * (buildInput c).1) = 0 :=
      congrArg Subtype.val hc
    rw [Submodule.mkQ_apply, Submodule.Quotient.mk_eq_zero] at hQuotZero
    have hMulExpand : mono C * (buildInput c).1 =
        ∑ E : {E // E ∈ validOutside}, c E • mono (C ∪ E.1) := by
      change mono C * (∑ E : {E // E ∈ validOutside}, c E • mono E.1) = _
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun E _ => ?_
      rw [mul_smul_comm, mono_mul_mono]
    rw [hMulExpand, degSubspace, mem_monoSpan_iff] at hQuotZero
    funext E₀
    have hE₀_props := Finset.mem_filter.mp E₀.2
    have hE₀_sub : E₀.1 ⊆ Finset.univ \ C := Finset.mem_powerset.mp hE₀_props.1
    have hDisj₀ : Disjoint C E₀.1 := Disjoint.mono_right hE₀_sub disjoint_sdiff_self_right
    have hNotDegK : (C ∪ E₀.1) ∉ degSets k := by
      simp only [degSets, Finset.mem_filter, Finset.mem_univ, true_and,
        Finset.card_union_of_disjoint hDisj₀]
      have hLo : k + 1 - C.card ≤ E₀.1.card := hE₀_props.2.1
      omega
    have hAnfZero := hQuotZero (C ∪ E₀.1) hNotDegK
    rw [anfCoeff_sum] at hAnfZero
    have hEach : ∀ E : {E // E ∈ validOutside},
        anfCoeff (c E • mono (C ∪ E.1)) (C ∪ E₀.1) = if E = E₀ then c E₀ else 0 := by
      intro E
      rw [anfCoeff_smul, anfCoeff_mono]
      by_cases hEq : E = E₀
      · subst hEq
        rw [if_pos rfl, if_pos rfl, mul_one]
      · have hE_sub : E.1 ⊆ Finset.univ \ C :=
          Finset.mem_powerset.mp (Finset.mem_filter.mp E.2).1
        have hDisjE : Disjoint C E.1 := Disjoint.mono_right hE_sub disjoint_sdiff_self_right
        have hUnionNe : C ∪ E.1 ≠ C ∪ E₀.1 := by
          intro hUnionEq
          apply hEq
          apply Subtype.ext
          have hSdiff : (C ∪ E.1) \ C = (C ∪ E₀.1) \ C := congrArg (· \ C) hUnionEq
          rwa [Finset.union_sdiff_cancel_left hDisjE,
            Finset.union_sdiff_cancel_left hDisj₀] at hSdiff
        rw [if_neg hUnionNe, if_neg hEq, mul_zero]
    rw [Finset.sum_congr rfl fun E _ => hEach E] at hAnfZero
    rw [← Finset.add_sum_erase Finset.univ _ (Finset.mem_univ E₀)] at hAnfZero
    simp only [↓reduceIte] at hAnfZero
    have hRest : ∑ E ∈ Finset.univ.erase E₀, (if E = E₀ then c E₀ else 0) = 0 :=
      Finset.sum_eq_zero fun E hE => if_neg (Finset.mem_erase.mp hE).1
    rw [hRest, add_zero] at hAnfZero
    exact hAnfZero
  -- Step 2: Surjectivity of `φ` by grouping surviving ANF terms by `E := A \ C ∈ validOutside`
  have hφ_surj : Function.Surjective φ := by
    rintro ⟨y, ⟨⟨w, hw⟩, rfl⟩⟩
    let c : {E // E ∈ validOutside} → ZMod 2 := fun E =>
      ∑ A ∈ (degSets (k - 1)).filter (fun A => A \ C = E.1), anfCoeff w A
    refine ⟨c, Subtype.ext ?_⟩
    change (degSubspace k).mkQ (mono C * (buildInput c).1) = (degSubspace k).mkQ (mono C * w)
    have hwExp : w = ∑ A ∈ degSets (k - 1), anfCoeff w A • mono A := by
      calc
        w = ∑ A : Finset α, anfCoeff w A • mono A := anf_expansion w
        _ = ∑ A ∈ degSets (k - 1), anfCoeff w A • mono A := by
              refine (Finset.sum_subset (Finset.subset_univ (degSets (k - 1))) fun A _ hNot => ?_).symm
              rw [(mem_monoSpan_iff (degSets (k - 1)) w).mp hw A hNot, zero_smul]
    have hRhs1 : (degSubspace k).mkQ (mono C * w) =
        ∑ A ∈ degSets (k - 1), anfCoeff w A • (degSubspace k).mkQ (mono (C ∪ A)) := by
      conv_lhs => rw [hwExp]
      rw [Finset.mul_sum, map_sum]
      refine Finset.sum_congr rfl fun A _ => ?_
      rw [mul_smul_comm, mono_mul_mono, map_smul]
    let S_good : Finset (Finset α) :=
      (degSets (k - 1)).filter (fun A => A \ C ∈ validOutside)
    have hRhs2 :
        (∑ A ∈ degSets (k - 1), anfCoeff w A • (degSubspace k).mkQ (mono (C ∪ A))) =
        ∑ A ∈ S_good, anfCoeff w A • (degSubspace k).mkQ (mono (C ∪ (A \ C))) := by
      symm
      rw [Finset.sum_subset (Finset.filter_subset _ _)]
      · refine Finset.sum_congr rfl fun A _ => ?_
        have hUEq : C ∪ (A \ C) = C ∪ A := by ext x; simp [Finset.mem_union, Finset.mem_sdiff]
        rw [hUEq]
      · intro A hA hNotGood
        have hNotVal : A \ C ∉ validOutside := by
          intro hIn
          exact hNotGood (Finset.mem_filter.mpr ⟨hA, hIn⟩)
        have hAle : A.card ≤ k - 1 := (Finset.mem_filter.mp hA).2
        have hSubCompl : A \ C ⊆ Finset.univ \ C := by
          intro x hx
          rw [Finset.mem_sdiff] at hx ⊢
          exact ⟨Finset.mem_univ x, hx.2⟩
        have hEle : (A \ C).card ≤ k - 1 := le_trans (Finset.card_le_card Finset.sdiff_subset) hAle
        have hLtLo : (A \ C).card < k + 1 - C.card := by
          by_contra hGe
          apply hNotVal
          exact Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr hSubCompl, by omega, hEle⟩
        have hDisjAC : Disjoint C (A \ C) := disjoint_sdiff_self_right
        have hUEq : C ∪ (A \ C) = C ∪ A := by ext x; simp [Finset.mem_union, Finset.mem_sdiff]
        have hCardLeK : (C ∪ A).card ≤ k := by
          rw [← hUEq, Finset.card_union_of_disjoint hDisjAC]
          omega
        have hInK : mono (C ∪ A) ∈ degSubspace k :=
          mono_mem_monoSpan (Finset.mem_filter.mpr ⟨Finset.mem_univ (C ∪ A), hCardLeK⟩)
        have hQ0 : (degSubspace k).mkQ (mono (C ∪ A)) = 0 :=
          (Submodule.Quotient.mk_eq_zero (degSubspace k)).mpr hInK
        simp [hQ0]
    have hFib := Finset.sum_fiberwise_of_maps_to
      (s := S_good) (t := validOutside) (g := fun A => A \ C)
      (f := fun A => anfCoeff w A • (degSubspace k).mkQ (mono (C ∪ (A \ C))))
      (fun A hA => (Finset.mem_filter.mp hA).2)
    have hLhs : (degSubspace k).mkQ (mono C * (buildInput c).1) =
        ∑ E ∈ validOutside,
          (∑ A ∈ S_good.filter (fun A => A \ C = E),
            anfCoeff w A • (degSubspace k).mkQ (mono (C ∪ (A \ C)))) := by
      change (degSubspace k).mkQ (mono C * ∑ E : {E // E ∈ validOutside}, c E • mono E.1) = _
      rw [Finset.mul_sum, map_sum]
      rw [← Finset.sum_attach validOutside (fun E =>
        ∑ A ∈ S_good.filter (fun A => A \ C = E),
          anfCoeff w A • (degSubspace k).mkQ (mono (C ∪ (A \ C))))]
      refine Finset.sum_congr rfl fun E _ => ?_
      rw [mul_smul_comm, mono_mul_mono, map_smul]
      dsimp only [c]
      rw [Finset.sum_smul]
      have hFiltEq : S_good.filter (fun A => A \ C = E.1) =
          (degSets (k - 1)).filter (fun A => A \ C = E.1) := by
        ext A
        simp only [S_good, Finset.mem_filter]
        exact ⟨fun ⟨⟨h1, _⟩, h2⟩ => ⟨h1, h2⟩, fun ⟨h1, h2⟩ => ⟨⟨h1, h2 ▸ E.2⟩, h2⟩⟩
      rw [hFiltEq]
      refine Finset.sum_congr rfl fun A hA => ?_
      have hEqE : A \ C = E.1 := (Finset.mem_filter.mp hA).2
      rw [hEqE]
    rw [hLhs, hFib, ← hRhs2, ← hRhs1]
  -- Step 3: Transport `finrank` via `LinearEquiv.ofBijective φ` and partition `validOutside` by cardinality
  let eRange : ({E // E ∈ validOutside} → ZMod 2) ≃ₗ[ZMod 2]
      LinearMap.range (hankelMultOp k (mono C)) :=
    LinearEquiv.ofBijective φ ⟨hφ_inj, hφ_surj⟩
  rw [← LinearEquiv.finrank_eq eRange, Module.finrank_pi, Fintype.card_coe]
  have hBiUnionEq :
      validOutside = (Finset.Icc (k + 1 - C.card) (k - 1)).biUnion
        (fun j => (Finset.univ \ C).powersetCard j) := by
    ext E
    simp only [validOutside, Finset.mem_filter, Finset.mem_powerset, Finset.mem_biUnion,
      Finset.mem_Icc, Finset.mem_powersetCard]
    exact ⟨fun ⟨hSub, hLo, hHi⟩ => ⟨E.card, ⟨hLo, hHi⟩, hSub, rfl⟩,
      fun ⟨j, ⟨hjLo, hjHi⟩, hSub, hEq⟩ => ⟨hSub, hEq ▸ hjLo, hEq ▸ hjHi⟩⟩
  rw [hBiUnionEq, Finset.card_biUnion]
  · refine Finset.sum_congr rfl fun j _ => ?_
    rw [Finset.card_powersetCard, Finset.card_sdiff_of_subset (Finset.subset_univ C),
      Finset.card_univ]
  · intro j1 _ j2 _ hne
    rw [Function.onFun, Finset.disjoint_left]
    intro E h1 h2
    rw [Finset.mem_powersetCard] at h1 h2
    exact hne (h1.2.symm.trans h2.2)

/-- Homogeneous slice `E_α^(r) = span {z^A : |A| = r}` of degree `r`. -/
def homSlice (r : Nat) : Submodule (ZMod 2) (BoolAlg α) :=
  monoSpan (Finset.univ.filter fun A : Finset α => A.card = r)

/-- **Equation (7.3) — Rank Subadditivity Lower Bound on Top Fan-In `T` [Full Strength]:**
    If `L_{∑ g_i}` is injective on `V_{k-1}` and each summand `g_i` has rank `≤ B_max` on
    the homogeneous slice `E_α^(r)` (`r ≤ k - 1`), then `Nat.choose |α| r ≤ T * B_max`. -/
theorem theorem_7_1_3_top_fanin_subadditivity_bound
    (k r B_max T : Nat) (hr : r ≤ k - 1)
    (g_terms : Fin T → BoolAlg α)
    (hOptAI : Function.Injective (hankelMultOp k (∑ i : Fin T, g_terms i)))
    (hTermRank : ∀ i : Fin T,
      Module.finrank (ZMod 2)
        (LinearMap.range ((hankelMultOp k (g_terms i)).comp
          (Submodule.inclusion (show homSlice (α := α) r ≤ degSubspace (k - 1) from by
            intro f hf
            rw [degSubspace, mem_monoSpan_iff]
            intro A hA
            rw [homSlice, mem_monoSpan_iff] at hf
            apply hf A
            simp only [degSets, Finset.mem_filter, Finset.mem_univ, true_and, not_le] at hA
            simp only [Finset.mem_filter, Finset.mem_univ, true_and]
            omega)))) ≤ B_max) :
    Nat.choose (Fintype.card α) r ≤ T * B_max := by
  have hSub : homSlice (α := α) r ≤ degSubspace (k - 1) := by
    intro f hf
    rw [degSubspace, mem_monoSpan_iff]
    intro A hA
    rw [homSlice, mem_monoSpan_iff] at hf
    apply hf A
    simp only [degSets, Finset.mem_filter, Finset.mem_univ, true_and, not_le] at hA
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
    omega
  let incl := Submodule.inclusion hSub
  let L_tot := (hankelMultOp k (∑ i : Fin T, g_terms i)).comp incl
  let L_term (i : Fin T) := (hankelMultOp k (g_terms i)).comp incl
  have hInjSlice : Function.Injective L_tot :=
    hOptAI.comp (Submodule.inclusion_injective hSub)
  have hRankSlice : Module.finrank (ZMod 2) (homSlice (α := α) r) =
      Nat.choose (Fintype.card α) r := by
    unfold homSlice
    rw [finrank_monoSpan]
    have hPowCard : (Finset.univ.filter fun A : Finset α => A.card = r) =
        (Finset.univ : Finset α).powersetCard r := by
      ext A
      simp [Finset.mem_powersetCard]
    rw [hPowCard, Finset.card_powersetCard, Finset.card_univ]
  have hRankRangeTot : Module.finrank (ZMod 2) (LinearMap.range L_tot) =
      Nat.choose (Fintype.card α) r := by
    rw [LinearMap.finrank_range_of_inj hInjSlice, hRankSlice]
  have hSumOp : L_tot = ∑ i : Fin T, L_term i := by
    ext x
    simp only [L_tot, L_term, hankelMultOp, LinearMap.sum_apply, LinearMap.comp_apply,
      Submodule.subtype_apply, lmulMap_apply]
    rw [Finset.sum_mul, map_sum]
  let supRange (S : Finset (Fin T)) :
      Submodule (ZMod 2) (BoolAlg α ⧸ degSubspace (α := α) k) :=
    S.sup (fun i => LinearMap.range (L_term i))
  have hRangeLeSup : LinearMap.range L_tot ≤ supRange Finset.univ := by
    rw [hSumOp]
    rintro _ ⟨x, rfl⟩
    rw [LinearMap.sum_apply]
    refine Submodule.sum_mem (supRange Finset.univ) fun i _ => ?_
    exact Finset.le_sup (f := fun j => LinearMap.range (L_term j)) (Finset.mem_univ i) ⟨x, rfl⟩
  let eBot : (Empty → ZMod 2) ≃ₗ[ZMod 2]
      (⊥ : Submodule (ZMod 2) (BoolAlg α ⧸ degSubspace (α := α) k)) :=
    { toFun := fun _ => 0
      map_add' := fun _ _ => (add_zero 0).symm
      map_smul' := fun _ _ => (smul_zero _).symm
      invFun := fun _ e => e.elim
      left_inv := fun f => funext fun e => e.elim
      right_inv := fun x => Subtype.ext ((Submodule.mem_bot (ZMod 2)).mp x.2).symm }
  have hBotZero : Module.finrank (ZMod 2)
      (⊥ : Submodule (ZMod 2) (BoolAlg α ⧸ degSubspace (α := α) k)) = 0 := by
    rw [← LinearEquiv.finrank_eq eBot, Module.finrank_pi, Fintype.card_empty]
  have hFinrankSup : ∀ S : Finset (Fin T),
      Module.finrank (ZMod 2) (supRange S) ≤
        ∑ i ∈ S, Module.finrank (ZMod 2) (LinearMap.range (L_term i)) := by
    intro S
    induction S using Finset.induction_on with
    | empty =>
        have hEqBot : supRange ∅ = ⊥ := Finset.sup_empty
        rw [hEqBot, Finset.sum_empty, hBotZero]
    | @insert a s ha ih =>
        have hEqSup : supRange (insert a s) = LinearMap.range (L_term a) ⊔ supRange s :=
          Finset.sup_insert
        rw [hEqSup, Finset.sum_insert ha]
        have hGrass := Submodule.finrank_sup_add_finrank_inf_eq
          (LinearMap.range (L_term a)) (supRange s)
        omega
  calc
    Nat.choose (Fintype.card α) r
        = Module.finrank (ZMod 2) (LinearMap.range L_tot) := hRankRangeTot.symm
    _ ≤ Module.finrank (ZMod 2) (supRange Finset.univ) :=
        Submodule.finrank_mono hRangeLeSup
    _ ≤ ∑ i ∈ (Finset.univ : Finset (Fin T)),
          Module.finrank (ZMod 2) (LinearMap.range (L_term i)) :=
        hFinrankSup Finset.univ
    _ ≤ ∑ _i ∈ (Finset.univ : Finset (Fin T)), B_max :=
        Finset.sum_le_sum fun i _ => hTermRank i
    _ = T * B_max := by simp

end SingleMonomialRank

end AC02Frege.Theorem7_1

