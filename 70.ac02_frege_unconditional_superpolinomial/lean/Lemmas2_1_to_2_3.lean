import Mathlib

set_option maxHeartbeats 10000000

open scoped BigOperators

namespace AC02Frege.Lemmas2_1_to_2_3

abbrev BoolAlg (α : Type*) := Finset α → ZMod 2

/-!
### 1. Multilinear Boolean Ring Operations, Exact ANF, and Degree Filtration
-/

section BoolAlgCore

variable {α : Type*} [Fintype α] [DecidableEq α]

lemma zmod2_eq_zero_or_one (x : ZMod 2) : x = 0 ∨ x = 1 := by
  fin_cases x
  · exact Or.inl rfl
  · exact Or.inr rfl

theorem boolAlg_mul_self (f : BoolAlg α) : f * f = f := by
  funext S
  change f S * f S = f S
  generalize hx : f S = x
  fin_cases x <;> rfl

theorem boolAlg_add_self (f : BoolAlg α) : f + f = 0 := by
  funext S
  change f S + f S = 0
  generalize hx : f S = x
  fin_cases x <;> rfl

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

lemma finset_prod_apply {γ : Type*} (s : Finset γ) (F : γ → BoolAlg α) (S : Finset α) :
    (∏ i ∈ s, F i) S = ∏ i ∈ s, F i S := by
  classical
  induction s using Finset.induction_on with
  | empty => rfl
  | @insert a t ha ih =>
      rw [Finset.prod_insert ha, Pi.mul_apply, ih, Finset.prod_insert ha]

lemma finset_sum_apply {γ : Type*} (s : Finset γ) (F : γ → BoolAlg α) (S : Finset α) :
    (∑ i ∈ s, F i) S = ∑ i ∈ s, F i S := by
  classical
  induction s using Finset.induction_on with
  | empty => rfl
  | @insert a t ha ih =>
      rw [Finset.sum_insert ha, Pi.add_apply, ih, Finset.sum_insert ha]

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
  rw [finset_sum_apply]
  have hFilter : (∑ A : Finset α, (anfCoeff f A • mono A) S) =
      ∑ A ∈ S.powerset, anfCoeff f A := by
    have h1 : (∑ A : Finset α, (anfCoeff f A • mono A) S) =
        ∑ A ∈ (Finset.univ : Finset (Finset α)), (if A ⊆ S then anfCoeff f A else 0) := by
      refine Finset.sum_congr rfl fun A _ => ?_
      change anfCoeff f A * mono A S = _
      unfold mono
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

def degSets (d : Nat) : Finset (Finset α) :=
  Finset.univ.filter (fun A : Finset α => A.card ≤ d)

def degSubspace (d : Nat) : Submodule (ZMod 2) (BoolAlg α) :=
  monoSpan (degSets d)

lemma mono_mem_degSubspace {d : Nat} {A : Finset α} (hA : A.card ≤ d) :
    mono A ∈ degSubspace d :=
  mono_mem_monoSpan (Finset.mem_filter.mpr ⟨Finset.mem_univ A, hA⟩)

theorem mem_degSubspace_iff (d : Nat) (f : BoolAlg α) :
    f ∈ degSubspace d ↔ ∀ A : Finset α, d < A.card → anfCoeff f A = 0 := by
  rw [degSubspace, mem_monoSpan_iff]
  constructor
  · intro h A hlt
    apply h A
    simp only [degSets, Finset.mem_filter, Finset.mem_univ, true_and, not_le]
    exact hlt
  · intro h A hNot
    simp only [degSets, Finset.mem_filter, Finset.mem_univ, true_and, not_le] at hNot
    exact h A hNot

theorem degSubspace_mono {d₁ d₂ : Nat} (hle : d₁ ≤ d₂) :
    degSubspace (α := α) d₁ ≤ degSubspace (α := α) d₂ := by
  intro f hf
  rw [mem_degSubspace_iff] at hf ⊢
  intro A hlt
  exact hf A (lt_of_le_of_lt hle hlt)

theorem mul_mem_degSubspace {d₁ d₂ : Nat} {f g : BoolAlg α}
    (hf : f ∈ degSubspace d₁) (hg : g ∈ degSubspace d₂) :
    f * g ∈ degSubspace (d₁ + d₂) := by
  have hfExp : f = ∑ A ∈ degSets d₁, anfCoeff f A • mono A := by
    conv_lhs => rw [anf_expansion f]
    refine (Finset.sum_subset (Finset.subset_univ (degSets d₁)) fun A _ hNot => ?_).symm
    rw [(mem_monoSpan_iff (degSets d₁) f).mp hf A hNot, zero_smul]
  have hgExp : g = ∑ B ∈ degSets d₂, anfCoeff g B • mono B := by
    conv_lhs => rw [anf_expansion g]
    refine (Finset.sum_subset (Finset.subset_univ (degSets d₂)) fun B _ hNot => ?_).symm
    rw [(mem_monoSpan_iff (degSets d₂) g).mp hg B hNot, zero_smul]
  rw [hfExp, hgExp, Finset.sum_mul]
  refine Submodule.sum_mem _ fun A hA => ?_
  rw [Finset.mul_sum]
  refine Submodule.sum_mem _ fun B hB => ?_
  have hTerm : (anfCoeff f A • mono A) * (anfCoeff g B • mono B) =
      (anfCoeff f A * anfCoeff g B) • mono (A ∪ B) := by
    rw [smul_mul_assoc, mul_smul_comm, smul_smul, mono_mul_mono]
  rw [hTerm]
  have hAcard : A.card ≤ d₁ := (Finset.mem_filter.mp hA).2
  have hBcard : B.card ≤ d₂ := (Finset.mem_filter.mp hB).2
  exact Submodule.smul_mem _ _
    (mono_mem_degSubspace (le_trans (Finset.card_union_le A B) (Nat.add_le_add hAcard hBcard)))

/-- Polynomial degree `deg_x(f)` in `BoolAlg α` (`0` on `f = 0`). -/
def polyDeg (f : BoolAlg α) : Nat :=
  ((Finset.univ : Finset (Finset α)).filter (fun A => anfCoeff f A ≠ 0)).sup Finset.card

theorem polyDeg_le_iff (f : BoolAlg α) (d : Nat) :
    polyDeg f ≤ d ↔ f ∈ degSubspace d := by
  rw [mem_degSubspace_iff]
  constructor
  · intro hd A hlt
    by_contra hne
    have hle : A.card ≤ polyDeg f :=
      Finset.le_sup (f := Finset.card) (Finset.mem_filter.mpr ⟨Finset.mem_univ A, hne⟩)
    omega
  · intro hZero
    unfold polyDeg
    refine Finset.sup_le fun A hA => ?_
    have hne : anfCoeff f A ≠ 0 := (Finset.mem_filter.mp hA).2
    by_contra hgt
    exact hne (hZero A (by omega))

end BoolAlgCore

/-!
### 2. Full-Strength Proof of Lemma 2.1 (1)–(3) (Tensor `h`-Basis, `β`-Degree, Lifted PC Closure)
-/

section Lemma2_1

variable {ι μ κ : Type*}
  [Fintype ι] [DecidableEq ι]
  [Fintype μ] [DecidableEq μ]
  [Fintype κ] [DecidableEq κ]

def blockSlice (S : Finset (ι × μ)) (i : ι) : Finset μ :=
  Finset.univ.filter (fun j => (i, j) ∈ S)

def assembleBlocks (F : ι → Finset μ) : Finset (ι × μ) :=
  Finset.univ.filter (fun p => p.2 ∈ F p.1)

@[simp]
lemma blockSlice_assembleBlocks (F : ι → Finset μ) (i : ι) :
    blockSlice (assembleBlocks F) i = F i := by
  ext j
  simp [blockSlice, assembleBlocks]

def liftBlock (i : ι) (g : BoolAlg μ) : BoolAlg (ι × μ) :=
  fun S => g (blockSlice S i)

/-- Single-block `h`-basis vector `b_blk(p) = if p.1 then h * u p.2 else u p.2`. -/
def blkVec (h : BoolAlg μ) (u : κ → BoolAlg μ) (p : Bool × κ) : BoolAlg μ :=
  if p.1 then h * u p.2 else u p.2

/-- Single-block synthesis linear map representing `ℬ_μ = U ⊕ (h • U)` (Equation 2.1). -/
def blkSynthMap (h : BoolAlg μ) (u : κ → BoolAlg μ) :
    (Bool × κ → ZMod 2) →ₗ[ZMod 2] BoolAlg μ where
  toFun c := ∑ p : Bool × κ, c p • blkVec h u p
  map_add' c₁ c₂ := by
    simp only [Pi.add_apply, add_smul, Finset.sum_add_distrib]
  map_smul' a c := by
    simp only [RingHom.id_apply, Pi.smul_apply, smul_eq_mul, Finset.smul_sum]
    refine Finset.sum_congr rfl fun p _ => mul_smul a (c p) _

@[simp]
lemma blkSynthMap_apply (h : BoolAlg μ) (u : κ → BoolAlg μ) (c : Bool × κ → ZMod 2) :
    blkSynthMap h u c = ∑ p : Bool × κ, c p • blkVec h u p := rfl

/-- `n`-fold tensor basis vector indexed by `(α_tup, J) : (ι → κ) × Finset ι`. -/
def tensorVec (h : BoolAlg μ) (u : κ → BoolAlg μ)
    (idx : (ι → κ) × Finset ι) : BoolAlg (ι × μ) :=
  (∏ i ∈ idx.2, liftBlock i h) * (∏ i : ι, liftBlock i (u (idx.1 i)))

lemma tensorVec_eq_prod_block (h : BoolAlg μ) (u : κ → BoolAlg μ)
    (α_tup : ι → κ) (J : Finset ι) (S : Finset (ι × μ)) :
    tensorVec h u (α_tup, J) S =
      ∏ i : ι, (blkVec h u (decide (i ∈ J), α_tup i) (blockSlice S i)) := by
  unfold tensorVec
  rw [Pi.mul_apply, finset_prod_apply, finset_prod_apply]
  have hFiltEq : Finset.univ.filter (fun i : ι => i ∈ J) = J := by
    ext i
    simp
  have hSplitH : (∏ i ∈ J, liftBlock i h S) =
      ∏ i ∈ Finset.univ.filter (fun i : ι => i ∈ J), h (blockSlice S i) := by
    rw [hFiltEq]
    rfl
  have hSplitU : (∏ i : ι, liftBlock i (u (α_tup i)) S) =
      (∏ i ∈ Finset.univ.filter (fun i : ι => i ∈ J), u (α_tup i) (blockSlice S i)) *
      (∏ i ∈ Finset.univ.filter (fun i : ι => i ∉ J), u (α_tup i) (blockSlice S i)) := by
    change (∏ i ∈ (Finset.univ : Finset ι), u (α_tup i) (blockSlice S i)) = _
    exact (Finset.prod_filter_mul_prod_filter_not (Finset.univ : Finset ι)
      (fun i : ι => i ∈ J) (fun i => u (α_tup i) (blockSlice S i))).symm
  rw [hSplitH, hSplitU, ← mul_assoc]
  have hLeft :
      (∏ i ∈ Finset.univ.filter (fun i : ι => i ∈ J), h (blockSlice S i)) *
      (∏ i ∈ Finset.univ.filter (fun i : ι => i ∈ J), u (α_tup i) (blockSlice S i)) =
      ∏ i ∈ Finset.univ.filter (fun i : ι => i ∈ J),
        blkVec h u (decide (i ∈ J), α_tup i) (blockSlice S i) := by
    rw [← Finset.prod_mul_distrib]
    refine Finset.prod_congr rfl fun i hi => ?_
    have hiJ : i ∈ J := (Finset.mem_filter.mp hi).2
    simp [blkVec, hiJ, Pi.mul_apply]
  have hRight :
      (∏ i ∈ Finset.univ.filter (fun i : ι => i ∉ J), u (α_tup i) (blockSlice S i)) =
      ∏ i ∈ Finset.univ.filter (fun i : ι => i ∉ J),
        blkVec h u (decide (i ∈ J), α_tup i) (blockSlice S i) := by
    refine Finset.prod_congr rfl fun i hi => ?_
    have hiNotJ : i ∉ J := (Finset.mem_filter.mp hi).2
    simp [blkVec, hiNotJ]
  rw [hLeft, hRight, Finset.prod_filter_mul_prod_filter_not]

/-- `n`-fold tensor synthesis linear map representing `ℬ_N ≅ U^{⊗ n} ⊗ ℬ_n(y)` (Equation 2.2). -/
def tensorSynthMap (h : BoolAlg μ) (u : κ → BoolAlg μ) :
    ((ι → κ) × Finset ι → ZMod 2) →ₗ[ZMod 2] BoolAlg (ι × μ) where
  toFun c := ∑ idx : (ι → κ) × Finset ι, c idx • tensorVec h u idx
  map_add' c₁ c₂ := by
    simp only [Pi.add_apply, add_smul, Finset.sum_add_distrib]
  map_smul' a c := by
    simp only [RingHom.id_apply, Pi.smul_apply, smul_eq_mul, Finset.smul_sum]
    refine Finset.sum_congr rfl fun idx _ => mul_smul a (c idx) _

@[simp]
lemma tensorSynthMap_apply (h : BoolAlg μ) (u : κ → BoolAlg μ)
    (c : (ι → κ) × Finset ι → ZMod 2) :
    tensorSynthMap h u c = ∑ idx : (ι → κ) × Finset ι, c idx • tensorVec h u idx := rfl

/-- Injectivity of the `n`-fold tensor synthesis map by coordinate peeling via
    `Finset.sum_fiberwise_of_maps_to`. -/
theorem tensorSynthMap_injective (h : BoolAlg μ) (u : κ → BoolAlg μ)
    (hBlkInj : Function.Injective (blkSynthMap h u)) :
    Function.Injective (tensorSynthMap (ι := ι) h u) := by
  rw [← LinearMap.ker_eq_bot, Submodule.eq_bot_iff]
  intro c hc
  rw [LinearMap.mem_ker] at hc
  let toIdx (τ : ι → Bool × κ) : (ι → κ) × Finset ι :=
    (fun i => (τ i).2, Finset.univ.filter fun i => (τ i).1 = true)
  let fromIdx (idx : (ι → κ) × Finset ι) : ι → Bool × κ :=
    fun i => (decide (i ∈ idx.2), idx.1 i)
  have hLeftInv : ∀ τ, fromIdx (toIdx τ) = τ := by
    intro τ
    funext i
    rcases hτ : τ i with ⟨b, a⟩
    cases b <;> simp [fromIdx, toIdx, hτ]
  have hRightInv : ∀ idx, toIdx (fromIdx idx) = idx := by
    rintro ⟨α_tup, J⟩
    apply Prod.ext
    · rfl
    · ext i
      simp [toIdx, fromIdx]
  let eIdx : (ι → Bool × κ) ≃ ((ι → κ) × Finset ι) :=
    ⟨toIdx, fromIdx, hLeftInv, hRightInv⟩
  let c' (τ : ι → Bool × κ) : ZMod 2 := c (eIdx τ)
  have hEvalAll : ∀ F : ι → Finset μ,
      ∑ τ : ι → Bool × κ, c' τ * (∏ i : ι, blkVec h u (τ i) (F i)) = 0 := by
    intro F
    have hAtS : tensorSynthMap h u c (assembleBlocks F) = 0 := by rw [hc]; rfl
    rw [tensorSynthMap_apply, finset_sum_apply] at hAtS
    have hReindex :
        (∑ idx : (ι → κ) × Finset ι, (c idx • tensorVec h u idx) (assembleBlocks F)) =
        ∑ τ : ι → Bool × κ, c' τ * (∏ i : ι, blkVec h u (τ i) (F i)) := by
      rw [← Equiv.sum_comp eIdx]
      refine Finset.sum_congr rfl fun τ _ => ?_
      change c (eIdx τ) * tensorVec h u (eIdx τ) (assembleBlocks F) = _
      dsimp only [c']
      congr 1
      rw [tensorVec_eq_prod_block]
      refine Finset.prod_congr rfl fun i _ => ?_
      rw [blockSlice_assembleBlocks]
      have hPair : (decide (i ∈ (eIdx τ).2), (eIdx τ).1 i) = τ i := by
        have := congrFun (hLeftInv τ) i
        exact this
      rw [hPair]
    rw [← hReindex]
    exact hAtS
  have hBlkEvalInj : ∀ v : Bool × κ → ZMod 2,
      (∀ S : Finset μ, ∑ p : Bool × κ, v p * blkVec h u p S = 0) → v = 0 := by
    intro v hv
    have hZero : blkSynthMap h u v = 0 := by
      funext S
      rw [blkSynthMap_apply, finset_sum_apply]
      exact hv S
    exact hBlkInj (by rw [hZero, map_zero])
  let m := Fintype.card ι
  let eFin : Fin m ≃ ι := (Fintype.equivFin ι).symm
  let kerAt (r : Nat) (τ : ι → Bool × κ) (F : ι → Finset μ) (σ : ι → Bool × κ) : ZMod 2 :=
    ∏ k : Fin m,
      if k.1 < r then blkVec h u (τ (eFin k)) (F (eFin k))
      else if τ (eFin k) = σ (eFin k) then 1 else 0
  have hPeel : ∀ r ≤ m, ∀ (F : ι → Finset μ) (σ : ι → Bool × κ),
      ∑ τ : ι → Bool × κ, c' τ * kerAt (m - r) τ F σ = 0 := by
    intro r
    induction r with
    | zero =>
        intro _ F σ
        rw [Nat.sub_zero, ← hEvalAll F]
        refine Finset.sum_congr rfl fun τ _ => ?_
        congr 1
        dsimp only [kerAt]
        rw [← Equiv.prod_comp eFin]
        refine Finset.prod_congr rfl fun k _ => if_pos k.2
    | succ r ih =>
        intro hr F σ
        have hlt : m - (r + 1) < m := by omega
        let k₀ : Fin m := ⟨m - (r + 1), hlt⟩
        let i₀ : ι := eFin k₀
        let tailProd (τ : ι → Bool × κ) : ZMod 2 :=
          ∏ k ∈ Finset.univ.erase k₀,
            if k.1 < m - (r + 1) then blkVec h u (τ (eFin k)) (F (eFin k))
            else if τ (eFin k) = σ (eFin k) then 1 else 0
        let v_i₀ (p₀ : Bool × κ) : ZMod 2 :=
          ∑ τ ∈ Finset.univ.filter (fun τ : ι → Bool × κ => τ i₀ = p₀),
            c' τ * tailProd τ
        have hKernelSplit : ∀ (τ : ι → Bool × κ) (S₀ : Finset μ),
            kerAt (m - r) τ (Function.update F i₀ S₀) σ =
              tailProd τ * blkVec h u (τ i₀) S₀ := by
          intro τ S₀
          dsimp only [kerAt, tailProd]
          rw [← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ k₀), mul_comm]
          congr 1
          · refine Finset.prod_congr rfl fun k hk => ?_
            have hkne : k ≠ k₀ := (Finset.mem_erase.mp hk).1
            have hine : eFin k ≠ i₀ := fun hEq => hkne (eFin.injective hEq)
            have hiff : (k.1 < m - r) ↔ (k.1 < m - (r + 1)) := by
              have hneVal : k.1 ≠ m - (r + 1) := fun hEq => hkne (Fin.ext hEq)
              omega
            rw [Function.update_of_ne hine]
            by_cases hlt_k : k.1 < m - (r + 1)
            · rw [if_pos (hiff.mpr hlt_k), if_pos hlt_k]
            · rw [if_neg (mt hiff.mp hlt_k), if_neg hlt_k]
          · have hk₀_lt : k₀.1 < m - r := by dsimp [k₀]; omega
            rw [if_pos hk₀_lt]
            change blkVec h u (τ i₀) (Function.update F i₀ S₀ i₀) = blkVec h u (τ i₀) S₀
            rw [Function.update_self]
        have hRewrite : ∀ S₀ : Finset μ,
            (∑ p₀ : Bool × κ, v_i₀ p₀ * blkVec h u p₀ S₀) =
            ∑ τ : ι → Bool × κ, c' τ * kerAt (m - r) τ (Function.update F i₀ S₀) σ := by
          intro S₀
          have hSumFib := Finset.sum_fiberwise_of_maps_to
            (s := (Finset.univ : Finset (ι → Bool × κ)))
            (t := (Finset.univ : Finset (Bool × κ)))
            (g := fun τ => τ i₀)
            (f := fun τ => (c' τ * tailProd τ) * blkVec h u (τ i₀) S₀)
            (fun _ _ => Finset.mem_univ _)
          calc
            (∑ p₀ : Bool × κ, v_i₀ p₀ * blkVec h u p₀ S₀)
                = ∑ p₀ ∈ Finset.univ,
                    ∑ τ ∈ Finset.univ.filter (fun τ : ι → Bool × κ => τ i₀ = p₀),
                      (c' τ * tailProd τ) * blkVec h u (τ i₀) S₀ := by
                  refine Finset.sum_congr rfl fun p₀ _ => ?_
                  dsimp only [v_i₀]
                  rw [Finset.sum_mul]
                  refine Finset.sum_congr rfl fun τ hτ => ?_
                  have hEqτ : τ i₀ = p₀ := (Finset.mem_filter.mp hτ).2
                  rw [hEqτ]
            _ = ∑ τ ∈ Finset.univ, (c' τ * tailProd τ) * blkVec h u (τ i₀) S₀ := hSumFib
            _ = ∑ τ : ι → Bool × κ, c' τ * kerAt (m - r) τ (Function.update F i₀ S₀) σ := by
                  refine Finset.sum_congr rfl fun τ _ => ?_
                  rw [mul_assoc, hKernelSplit τ S₀]
        have hvZero : v_i₀ = 0 :=
          hBlkEvalInj v_i₀ fun S₀ => (hRewrite S₀).trans (ih (by omega) (Function.update F i₀ S₀) σ)
        have hvAt : v_i₀ (σ i₀) = 0 := congrFun hvZero (σ i₀)
        rw [← hvAt]
        dsimp only [v_i₀]
        rw [← Finset.sum_subset (Finset.subset_univ
          (Finset.univ.filter (fun τ : ι → Bool × κ => τ i₀ = σ i₀)))]
        · refine Finset.sum_congr rfl fun τ hτ => ?_
          have hEqτ : τ i₀ = σ i₀ := (Finset.mem_filter.mp hτ).2
          congr 1
          dsimp only [kerAt, tailProd]
          rw [← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ k₀)]
          have hk₀_nlt : ¬ (k₀.1 < m - (r + 1)) := Nat.lt_irrefl _
          rw [if_neg hk₀_nlt]
          have hEqEfin : τ (eFin k₀) = σ (eFin k₀) := hEqτ
          rw [if_pos hEqEfin, one_mul]
        · intro τ _ hNot
          have hNeτ : τ (eFin k₀) ≠ σ (eFin k₀) := by
            intro hEq
            exact hNot (Finset.mem_filter.mpr ⟨Finset.mem_univ _, hEq⟩)
          have hK0 : kerAt (m - (r + 1)) τ F σ = 0 := by
            dsimp only [kerAt]
            refine Finset.prod_eq_zero (Finset.mem_univ k₀) ?_
            have hk₀_nlt : ¬ (k₀.1 < m - (r + 1)) := Nat.lt_irrefl _
            rw [if_neg hk₀_nlt, if_neg hNeτ]
          rw [hK0, mul_zero]
  funext idx
  let σ := eIdx.symm idx
  have hEnd := hPeel m (le_refl m) (fun _ => ∅) σ
  rw [Nat.sub_self, ← Finset.add_sum_erase Finset.univ _ (Finset.mem_univ σ)] at hEnd
  have hSelf : kerAt 0 σ (fun _ => ∅) σ = 1 := Finset.prod_eq_one fun k _ => by simp
  have hOther : ∑ τ ∈ Finset.univ.erase σ, c' τ * kerAt 0 τ (fun _ => ∅) σ = 0 := by
    refine Finset.sum_eq_zero fun τ hτ => ?_
    rw [Finset.mem_erase] at hτ
    obtain ⟨i₁, hi₁⟩ : ∃ i, τ i ≠ σ i := Function.ne_iff.mp hτ.1
    let k₁ := eFin.symm i₁
    have hk₁ : τ (eFin k₁) ≠ σ (eFin k₁) := by simpa [k₁] using hi₁
    have hZeroProd : kerAt 0 τ (fun _ => ∅) σ = 0 :=
      Finset.prod_eq_zero (Finset.mem_univ k₁) (by simp [hk₁])
    rw [hZeroProd, mul_zero]
  rw [hSelf, mul_one, hOther, add_zero] at hEnd
  dsimp only [c', σ] at hEnd
  rwa [Equiv.apply_symm_apply] at hEnd

theorem tensorSynthMap_bijective (h : BoolAlg μ) (u : κ → BoolAlg μ)
    (hBlkBij : Function.Bijective (blkSynthMap h u)) :
    Function.Bijective (tensorSynthMap (ι := ι) h u) := by
  have hInj := tensorSynthMap_injective (ι := ι) h u hBlkBij.1
  have hCardBlk : 2 * Fintype.card κ = 2 ^ Fintype.card μ := by
    have hBijCard := Fintype.card_of_bijective hBlkBij
    rw [Fintype.card_pi, Finset.prod_const, Finset.card_univ, ZMod.card,
      Fintype.card_prod, Fintype.card_bool] at hBijCard
    dsimp only [BoolAlg] at hBijCard
    rw [Fintype.card_pi, Finset.prod_const, Finset.card_univ, ZMod.card,
      Fintype.card_finset] at hBijCard
    exact Nat.pow_right_injective (by norm_num : 1 < 2) hBijCard
  have hCardTot : Fintype.card ((ι → κ) × Finset ι → ZMod 2) =
      Fintype.card (BoolAlg (ι × μ)) := by
    rw [Fintype.card_pi, Finset.prod_const, Finset.card_univ, ZMod.card]
    dsimp only [BoolAlg]
    rw [Fintype.card_pi, Finset.prod_const, Finset.card_univ, ZMod.card]
    congr 1
    rw [Fintype.card_prod, Fintype.card_pi, Finset.prod_const, Finset.card_univ,
      Fintype.card_finset, Fintype.card_finset, Fintype.card_prod]
    calc
      Fintype.card κ ^ Fintype.card ι * 2 ^ Fintype.card ι
          = (2 * Fintype.card κ) ^ Fintype.card ι := by rw [mul_comm, mul_pow]
      _ = (2 ^ Fintype.card μ) ^ Fintype.card ι := by rw [hCardBlk]
      _ = 2 ^ (Fintype.card ι * Fintype.card μ) := by rw [← pow_mul, mul_comm]
  exact ⟨hInj, (Fintype.bijective_iff_injective_and_card (tensorSynthMap h u)).mpr
    ⟨hInj, hCardTot⟩ |>.2⟩

noncomputable def blkSynthEquiv (h : BoolAlg μ) (u : κ → BoolAlg μ)
    (hBlkBij : Function.Bijective (blkSynthMap h u)) :
    (Bool × κ → ZMod 2) ≃ₗ[ZMod 2] BoolAlg μ :=
  LinearEquiv.ofBijective (blkSynthMap h u) hBlkBij

noncomputable def tensorSynthEquiv (h : BoolAlg μ) (u : κ → BoolAlg μ)
    (hBlkBij : Function.Bijective (blkSynthMap h u)) :
    ((ι → κ) × Finset ι → ZMod 2) ≃ₗ[ZMod 2] BoolAlg (ι × μ) :=
  LinearEquiv.ofBijective (tensorSynthMap (ι := ι) h u)
    (tensorSynthMap_bijective (ι := ι) h u hBlkBij)

/-- Extract the unique `y`-polynomial coefficient `f_α(y) ∈ BoolAlg ι` at tuple `α_tup : ι → κ`. -/
noncomputable def yCoeffPoly (h : BoolAlg μ) (u : κ → BoolAlg μ)
    (hBlkBij : Function.Bijective (blkSynthMap h u))
    (f : BoolAlg (ι × μ)) (α_tup : ι → κ) : BoolAlg ι :=
  ∑ J : Finset ι, (tensorSynthEquiv (ι := ι) h u hBlkBij).symm f (α_tup, J) • mono J

lemma yCoeffPoly_zero (h : BoolAlg μ) (u : κ → BoolAlg μ)
    (hBlkBij : Function.Bijective (blkSynthMap h u)) (α_tup : ι → κ) :
    yCoeffPoly h u hBlkBij 0 α_tup = 0 := by
  unfold yCoeffPoly
  rw [map_zero]
  simp

lemma yCoeffPoly_add (h : BoolAlg μ) (u : κ → BoolAlg μ)
    (hBlkBij : Function.Bijective (blkSynthMap h u))
    (f₁ f₂ : BoolAlg (ι × μ)) (α_tup : ι → κ) :
    yCoeffPoly h u hBlkBij (f₁ + f₂) α_tup =
      yCoeffPoly h u hBlkBij f₁ α_tup + yCoeffPoly h u hBlkBij f₂ α_tup := by
  unfold yCoeffPoly
  rw [map_add]
  simp only [Pi.add_apply, add_smul, Finset.sum_add_distrib]

lemma yCoeffPoly_smul (h : BoolAlg μ) (u : κ → BoolAlg μ)
    (hBlkBij : Function.Bijective (blkSynthMap h u))
    (c : ZMod 2) (f : BoolAlg (ι × μ)) (α_tup : ι → κ) :
    yCoeffPoly h u hBlkBij (c • f) α_tup = c • yCoeffPoly h u hBlkBij f α_tup := by
  unfold yCoeffPoly
  rw [map_smul, Finset.smul_sum]
  refine Finset.sum_congr rfl fun J _ => ?_
  simp only [Pi.smul_apply, smul_eq_mul, mul_smul]

lemma yCoeffPoly_sum {γ : Type*} (h : BoolAlg μ) (u : κ → BoolAlg μ)
    (hBlkBij : Function.Bijective (blkSynthMap h u))
    (s : Finset γ) (F : γ → BoolAlg (ι × μ)) (α_tup : ι → κ) :
    yCoeffPoly h u hBlkBij (∑ g ∈ s, F g) α_tup =
      ∑ g ∈ s, yCoeffPoly h u hBlkBij (F g) α_tup := by
  classical
  induction s using Finset.induction_on with
  | empty =>
      rw [Finset.sum_empty, Finset.sum_empty, yCoeffPoly_zero]
  | @insert a t ha ih =>
      rw [Finset.sum_insert ha, yCoeffPoly_add, ih, Finset.sum_insert ha]

lemma tensorSynthEquiv_symm_tensorVec (h : BoolAlg μ) (u : κ → BoolAlg μ)
    (hBlkBij : Function.Bijective (blkSynthMap h u))
    (idx₀ : (ι → κ) × Finset ι) :
    (tensorSynthEquiv (ι := ι) h u hBlkBij).symm (tensorVec h u idx₀) =
      fun idx => if idx = idx₀ then 1 else 0 := by
  apply (tensorSynthEquiv (ι := ι) h u hBlkBij).injective
  rw [LinearEquiv.apply_symm_apply]
  change tensorVec h u idx₀ = ∑ idx : (ι → κ) × Finset ι,
    (if idx = idx₀ then (1 : ZMod 2) else 0) • tensorVec h u idx
  rw [← Finset.add_sum_erase Finset.univ _ (Finset.mem_univ idx₀)]
  simp only [↓reduceIte, one_smul]
  have hRest : ∑ idx ∈ Finset.univ.erase idx₀,
      (if idx = idx₀ then (1 : ZMod 2) else 0) • tensorVec h u idx = 0 :=
    Finset.sum_eq_zero fun idx hidx => by rw [if_neg (Finset.mem_erase.mp hidx).1, zero_smul]
  rw [hRest, add_zero]

lemma yCoeffPoly_tensorVec (h : BoolAlg μ) (u : κ → BoolAlg μ)
    (hBlkBij : Function.Bijective (blkSynthMap h u))
    (β_tup : ι → κ) (J₀ : Finset ι) (γ_tup : ι → κ) :
    yCoeffPoly h u hBlkBij (tensorVec h u (β_tup, J₀)) γ_tup =
      if γ_tup = β_tup then mono J₀ else 0 := by
  unfold yCoeffPoly
  rw [tensorSynthEquiv_symm_tensorVec]
  dsimp only
  by_cases hEq : γ_tup = β_tup
  · subst hEq
    rw [if_pos rfl, ← Finset.add_sum_erase Finset.univ _ (Finset.mem_univ J₀)]
    simp only [↓reduceIte, one_smul]
    have hRest : ∑ J ∈ Finset.univ.erase J₀,
        (if (γ_tup, J) = (γ_tup, J₀) then (1 : ZMod 2) else 0) • mono J = 0 := by
      refine Finset.sum_eq_zero fun J hJ => ?_
      have hne : (γ_tup, J) ≠ (γ_tup, J₀) := fun hP =>
        (Finset.mem_erase.mp hJ).1 (Prod.mk.inj hP).2
      rw [if_neg hne, zero_smul]
    rw [hRest, add_zero]
  · rw [if_neg hEq]
    refine Finset.sum_eq_zero fun J _ => ?_
    have hne : (γ_tup, J) ≠ (β_tup, J₀) := fun hP => hEq (Prod.mk.inj hP).1
    rw [if_neg hne, zero_smul]

/-- The `β`-degree `β(f) := max_{α} deg_y(f_α(y))`. -/
noncomputable def betaDeg (h : BoolAlg μ) (u : κ → BoolAlg μ)
    (hBlkBij : Function.Bijective (blkSynthMap h u))
    (f : BoolAlg (ι × μ)) : Nat :=
  (Finset.univ : Finset (ι → κ)).sup (fun α_tup => polyDeg (yCoeffPoly h u hBlkBij f α_tup))

lemma betaDeg_le_iff (h : BoolAlg μ) (u : κ → BoolAlg μ)
    (hBlkBij : Function.Bijective (blkSynthMap h u))
    (f : BoolAlg (ι × μ)) (q : Nat) :
    betaDeg h u hBlkBij f ≤ q ↔
      ∀ α_tup : ι → κ, yCoeffPoly h u hBlkBij f α_tup ∈ degSubspace q := by
  unfold betaDeg
  rw [Finset.sup_le_iff]
  exact ⟨fun hAll α => (polyDeg_le_iff _ q).mp (hAll α (Finset.mem_univ α)),
    fun hAll α _ => (polyDeg_le_iff _ q).mpr (hAll α)⟩

/-- Degree-`D` Polynomial Calculus consequence closure predicate on `C_D ≤ BoolAlg ι`. -/
def IsPCClosedUpTo (D : Nat) (C_D : Submodule (ZMod 2) (BoolAlg ι)) : Prop :=
  C_D ≤ degSubspace D ∧
  ∀ g ∈ C_D, ∀ i : ι, polyDeg g + 1 ≤ D → mono {i} * g ∈ C_D

/-- Lifted consequence subspace `Ĉ_D = U^{⊗ n} ⊗ C_D`. -/
def liftedConseq (h : BoolAlg μ) (u : κ → BoolAlg μ)
    (hBlkBij : Function.Bijective (blkSynthMap h u))
    (C_D : Submodule (ZMod 2) (BoolAlg ι)) :
    Submodule (ZMod 2) (BoolAlg (ι × μ)) where
  carrier := {f | ∀ α_tup : ι → κ, yCoeffPoly h u hBlkBij f α_tup ∈ C_D}
  add_mem' := fun {f₁ f₂} hf₁ hf₂ α_tup => by
    rw [yCoeffPoly_add]
    exact Submodule.add_mem C_D (hf₁ α_tup) (hf₂ α_tup)
  zero_mem' := fun α_tup => by
    rw [yCoeffPoly_zero]
    exact Submodule.zero_mem C_D
  smul_mem' := fun c {f} hf α_tup => by
    rw [yCoeffPoly_smul]
    exact Submodule.smul_mem C_D c (hf α_tup)

/-- **Lemma 2.1(1) [Full Strength]:** If `1 ∈ U` (`u k₀ = 1`) and `1 ∉ C_D`, then `1 ∉ Ĉ_D`. -/
theorem lemma_2_1_1_one_not_mem_lifted
    (h : BoolAlg μ) (u : κ → BoolAlg μ)
    (hBlkBij : Function.Bijective (blkSynthMap h u))
    (k₀ : κ) (hk₀ : u k₀ = 1)
    (C_D : Submodule (ZMod 2) (BoolAlg ι))
    (hOneNot : (1 : BoolAlg ι) ∉ C_D) :
    (1 : BoolAlg (ι × μ)) ∉ liftedConseq h u hBlkBij C_D := by
  intro hMem
  let α₀ : ι → κ := fun _ => k₀
  have hAtα₀ : yCoeffPoly h u hBlkBij 1 α₀ ∈ C_D := hMem α₀
  have hOneEq : (1 : BoolAlg (ι × μ)) = tensorVec h u (α₀, ∅) := by
    funext S
    rw [tensorVec, Pi.mul_apply, finset_prod_apply, finset_prod_apply]
    simp [α₀, hk₀, liftBlock]
  rw [hOneEq, yCoeffPoly_tensorVec, if_pos rfl, mono_empty] at hAtα₀
  exact hOneNot hAtα₀

/-- Substitution map `p(y) ↦ p(h(x^(1)), ..., h(x^(n)))` into `BoolAlg (ι × μ)`. -/
def substGadget (h : BoolAlg μ) (p : BoolAlg ι) : BoolAlg (ι × μ) :=
  fun S => p (Finset.univ.filter fun i => h (blockSlice S i) = 1)

lemma substGadget_mono (h : BoolAlg μ) (J : Finset ι) :
    substGadget h (mono J) = ∏ i ∈ J, liftBlock i h := by
  funext S
  unfold substGadget mono
  rw [finset_prod_apply]
  by_cases hSub : J ⊆ Finset.univ.filter (fun i => h (blockSlice S i) = 1)
  · rw [if_pos hSub]
    exact (Finset.prod_eq_one fun i hi => (Finset.mem_filter.mp (hSub hi)).2).symm
  · rw [if_neg hSub]
    symm
    obtain ⟨i₀, hi₀In, hi₀Not⟩ := Finset.not_subset.mp hSub
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hi₀Not
    refine Finset.prod_eq_zero hi₀In ?_
    rcases zmod2_eq_zero_or_one (h (blockSlice S i₀)) with h0 | h1
    · exact h0
    · exact False.elim (hi₀Not h1)

lemma substGadget_sum {γ : Type*} (h : BoolAlg μ) (s : Finset γ) (F : γ → BoolAlg ι) :
    substGadget h (∑ g ∈ s, F g) = ∑ g ∈ s, substGadget h (F g) := by
  funext S
  rw [finset_sum_apply]
  unfold substGadget
  rw [finset_sum_apply]

lemma substGadget_smul (h : BoolAlg μ) (c : ZMod 2) (p : BoolAlg ι) :
    substGadget h (c • p) = c • substGadget h p := by funext S; rfl

lemma substGadget_add (h : BoolAlg μ) (p q : BoolAlg ι) :
    substGadget h (p + q) = substGadget h p + substGadget h q := by funext S; rfl

lemma substGadget_mul (h : BoolAlg μ) (p q : BoolAlg ι) :
    substGadget h (p * q) = substGadget h p * substGadget h q := by funext S; rfl

lemma expansion_in_yCoeffPoly
    (h : BoolAlg μ) (u : κ → BoolAlg μ)
    (hBlkBij : Function.Bijective (blkSynthMap h u))
    (f : BoolAlg (ι × μ)) :
    f = ∑ α_tup : ι → κ,
      (∏ i : ι, liftBlock i (u (α_tup i))) *
        substGadget h (yCoeffPoly h u hBlkBij f α_tup) := by
  have hRep : tensorSynthMap h u ((tensorSynthEquiv (ι := ι) h u hBlkBij).symm f) = f :=
    (tensorSynthEquiv (ι := ι) h u hBlkBij).apply_symm_apply f
  have hStep :
      (∑ α_tup : ι → κ,
        (∏ i : ι, liftBlock i (u (α_tup i))) *
          substGadget h (yCoeffPoly h u hBlkBij f α_tup)) =
      ∑ α_tup : ι → κ, ∑ J : Finset ι,
        (tensorSynthEquiv (ι := ι) h u hBlkBij).symm f (α_tup, J) •
          tensorVec h u (α_tup, J) := by
    refine Finset.sum_congr rfl fun α_tup _ => ?_
    rw [yCoeffPoly, substGadget_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun J _ => ?_
    rw [substGadget_smul, substGadget_mono, mul_smul_comm]
    congr 1
    rw [tensorVec, mul_comm]
  have hProd :
      (∑ α_tup : ι → κ, ∑ J : Finset ι,
        (tensorSynthEquiv (ι := ι) h u hBlkBij).symm f (α_tup, J) •
          tensorVec h u (α_tup, J)) =
      tensorSynthMap h u ((tensorSynthEquiv (ι := ι) h u hBlkBij).symm f) := by
    rw [tensorSynthMap_apply, Fintype.sum_prod_type]
  exact (hStep.trans (hProd.trans hRep)).symm

lemma yCoeffPoly_prod_substGadget
    (h : BoolAlg μ) (u : κ → BoolAlg μ)
    (hBlkBij : Function.Bijective (blkSynthMap h u))
    (β_tup : ι → κ) (P : BoolAlg ι) (γ_tup : ι → κ) :
    yCoeffPoly h u hBlkBij ((∏ i : ι, liftBlock i (u (β_tup i))) * substGadget h P) γ_tup =
      if γ_tup = β_tup then P else 0 := by
  have hRewrite : (∏ i : ι, liftBlock i (u (β_tup i))) * substGadget h P =
      ∑ J : Finset ι, anfCoeff P J • tensorVec h u (β_tup, J) := by
    calc
      (∏ i : ι, liftBlock i (u (β_tup i))) * substGadget h P
          = (∏ i : ι, liftBlock i (u (β_tup i))) *
              substGadget h (∑ J : Finset ι, anfCoeff P J • mono J) := by
            rw [← anf_expansion P]
      _ = ∑ J : Finset ι,
            (∏ i : ι, liftBlock i (u (β_tup i))) * substGadget h (anfCoeff P J • mono J) := by
            rw [substGadget_sum, Finset.mul_sum]
      _ = ∑ J : Finset ι, anfCoeff P J • tensorVec h u (β_tup, J) := by
            refine Finset.sum_congr rfl fun J _ => ?_
            rw [substGadget_smul, substGadget_mono, mul_smul_comm, tensorVec, mul_comm]
  rw [hRewrite, yCoeffPoly_sum]
  by_cases hEq : γ_tup = β_tup
  · subst hEq
    rw [if_pos rfl]
    calc
      ∑ J : Finset ι, yCoeffPoly h u hBlkBij (anfCoeff P J • tensorVec h u (γ_tup, J)) γ_tup
          = ∑ J : Finset ι, anfCoeff P J • mono J := by
            refine Finset.sum_congr rfl fun J _ => ?_
            rw [yCoeffPoly_smul, yCoeffPoly_tensorVec, if_pos rfl]
      _ = P := (anf_expansion P).symm
  · rw [if_neg hEq]
    refine Finset.sum_eq_zero fun J _ => ?_
    rw [yCoeffPoly_smul, yCoeffPoly_tensorVec, if_neg hEq, smul_zero]

lemma mul_single_block_step
    (h : BoolAlg μ) (u : κ → BoolAlg μ)
    (hBlkBij : Function.Bijective (blkSynthMap h u))
    (i₀ : ι) (g : BoolAlg μ) (f : BoolAlg (ι × μ)) :
    betaDeg h u hBlkBij (liftBlock i₀ g * f) ≤ betaDeg h u hBlkBij f + 1 ∧
    (∀ (D : Nat) (C_D : Submodule (ZMod 2) (BoolAlg ι)),
      IsPCClosedUpTo D C_D →
      f ∈ liftedConseq h u hBlkBij C_D →
      betaDeg h u hBlkBij f + 1 ≤ D →
      liftBlock i₀ g * f ∈ liftedConseq h u hBlkBij C_D) := by
  let e_blk := blkSynthEquiv h u hBlkBij
  let c₀ (a a' : κ) : ZMod 2 := e_blk.symm (g * u a) (false, a')
  let c₁ (a a' : κ) : ZMod 2 := e_blk.symm (g * u a) (true, a')
  have hBlkDecomp : ∀ a : κ,
      liftBlock (ι := ι) i₀ (g * u a) =
        (∑ a' : κ, c₀ a a' • liftBlock i₀ (u a')) +
        liftBlock i₀ h * (∑ a' : κ, c₁ a a' • liftBlock i₀ (u a')) := by
    intro a
    funext S
    have hRep : blkSynthMap h u (e_blk.symm (g * u a)) = g * u a :=
      e_blk.apply_symm_apply (g * u a)
    have hRhs :
        ((∑ a' : κ, c₀ a a' • liftBlock i₀ (u a')) +
          liftBlock i₀ h * (∑ a' : κ, c₁ a a' • liftBlock i₀ (u a'))) S =
        (∑ a' : κ, c₀ a a' * u a' (blockSlice S i₀)) +
        h (blockSlice S i₀) * (∑ a' : κ, c₁ a a' * u a' (blockSlice S i₀)) := by
      rw [Pi.add_apply, Pi.mul_apply, finset_sum_apply, finset_sum_apply]
      rfl
    have hLhs :
        liftBlock (ι := ι) i₀ (g * u a) S =
        (∑ a' : κ, c₁ a a' * (h (blockSlice S i₀) * u a' (blockSlice S i₀))) +
        (∑ a' : κ, c₀ a a' * u a' (blockSlice S i₀)) := by
      change (g * u a) (blockSlice S i₀) = _
      rw [← hRep, blkSynthMap_apply, finset_sum_apply, Fintype.sum_prod_type, Fintype.sum_bool]
      rfl
    rw [hLhs, hRhs, add_comm, Finset.mul_sum]
    have hTrueSum :
        (∑ a' : κ, c₁ a a' * (h (blockSlice S i₀) * u a' (blockSlice S i₀))) =
        ∑ a' : κ, h (blockSlice S i₀) * (c₁ a a' * u a' (blockSlice S i₀)) :=
      Finset.sum_congr rfl fun a' _ => by ring
    rw [hTrueSum]
  have hLiftH : liftBlock (ι := ι) i₀ h = substGadget h (mono {i₀}) := by
    have := substGadget_mono h ({i₀} : Finset ι)
    simpa using this.symm
  have hFullFormula : ∀ γ_tup : ι → κ,
      yCoeffPoly h u hBlkBij (liftBlock i₀ g * f) γ_tup =
        ∑ a : κ,
          (c₀ a (γ_tup i₀) • yCoeffPoly h u hBlkBij f (Function.update γ_tup i₀ a) +
           c₁ a (γ_tup i₀) • (mono {i₀} * yCoeffPoly h u hBlkBij f (Function.update γ_tup i₀ a))) := by
    intro γ_tup
    have hfExp := expansion_in_yCoeffPoly h u hBlkBij f
    have hMul : liftBlock i₀ g * f =
        ∑ α_tup : ι → κ, ∑ a' : κ,
          ((∏ i : ι, liftBlock i (u (Function.update α_tup i₀ a' i))) *
            substGadget h (c₀ (α_tup i₀) a' • yCoeffPoly h u hBlkBij f α_tup +
              c₁ (α_tup i₀) a' • (mono {i₀} * yCoeffPoly h u hBlkBij f α_tup))) := by
      conv_lhs => rw [hfExp]
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun α_tup _ => ?_
      rw [← mul_assoc]
      have hProdSplit : liftBlock i₀ g * (∏ i : ι, liftBlock i (u (α_tup i))) =
          liftBlock i₀ (g * u (α_tup i₀)) *
            (∏ i ∈ Finset.univ.erase i₀, liftBlock i (u (α_tup i))) := by
        rw [← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ i₀), ← mul_assoc]
        rfl
      rw [hProdSplit, hBlkDecomp (α_tup i₀), add_mul, add_mul, hLiftH]
      have hDist1 : (∑ a' : κ, c₀ (α_tup i₀) a' • liftBlock i₀ (u a')) *
          (∏ i ∈ Finset.univ.erase i₀, liftBlock i (u (α_tup i))) *
          substGadget h (yCoeffPoly h u hBlkBij f α_tup) =
          ∑ a' : κ, ((c₀ (α_tup i₀) a' • liftBlock i₀ (u a')) *
            (∏ i ∈ Finset.univ.erase i₀, liftBlock i (u (α_tup i))) *
            substGadget h (yCoeffPoly h u hBlkBij f α_tup)) := by
        rw [Finset.sum_mul, Finset.sum_mul]
      have hDist2 : substGadget h (mono {i₀}) *
          (∑ a' : κ, c₁ (α_tup i₀) a' • liftBlock i₀ (u a')) *
          (∏ i ∈ Finset.univ.erase i₀, liftBlock i (u (α_tup i))) *
          substGadget h (yCoeffPoly h u hBlkBij f α_tup) =
          ∑ a' : κ, (substGadget h (mono {i₀}) * (c₁ (α_tup i₀) a' • liftBlock i₀ (u a')) *
            (∏ i ∈ Finset.univ.erase i₀, liftBlock i (u (α_tup i))) *
            substGadget h (yCoeffPoly h u hBlkBij f α_tup)) := by
        rw [Finset.mul_sum, Finset.sum_mul, Finset.sum_mul]
      rw [hDist1, hDist2, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun a' _ => ?_
      have hUpdProd : ∀ a'' : κ,
          liftBlock i₀ (u a'') * (∏ i ∈ Finset.univ.erase i₀, liftBlock i (u (α_tup i))) =
          ∏ i : ι, liftBlock i (u (Function.update α_tup i₀ a'' i)) := by
        intro a''
        rw [← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ i₀)]
        congr 1
        · simp
        · refine Finset.prod_congr rfl fun i hi => by simp [(Finset.mem_erase.mp hi).1]
      have h1 : (c₀ (α_tup i₀) a' • liftBlock i₀ (u a')) *
          (∏ i ∈ Finset.univ.erase i₀, liftBlock i (u (α_tup i))) *
          substGadget h (yCoeffPoly h u hBlkBij f α_tup) =
          (∏ i : ι, liftBlock i (u (Function.update α_tup i₀ a' i))) *
            substGadget h (c₀ (α_tup i₀) a' • yCoeffPoly h u hBlkBij f α_tup) := by
        rw [smul_mul_assoc, hUpdProd, smul_mul_assoc, ← mul_smul_comm, ← substGadget_smul]
      have h2 : substGadget h (mono {i₀}) * (c₁ (α_tup i₀) a' • liftBlock i₀ (u a')) *
          (∏ i ∈ Finset.univ.erase i₀, liftBlock i (u (α_tup i))) *
          substGadget h (yCoeffPoly h u hBlkBij f α_tup) =
          (∏ i : ι, liftBlock i (u (Function.update α_tup i₀ a' i))) *
            substGadget h (c₁ (α_tup i₀) a' • (mono {i₀} * yCoeffPoly h u hBlkBij f α_tup)) := by
        have hComm : substGadget h (mono {i₀}) * (c₁ (α_tup i₀) a' • liftBlock i₀ (u a')) =
            c₁ (α_tup i₀) a' • (liftBlock i₀ (u a') * substGadget h (mono {i₀})) := by
          rw [mul_smul_comm, mul_comm]
        rw [hComm, smul_mul_assoc, smul_mul_assoc]
        have hAssoc : liftBlock i₀ (u a') * substGadget h (mono {i₀}) *
            (∏ i ∈ Finset.univ.erase i₀, liftBlock i (u (α_tup i))) *
            substGadget h (yCoeffPoly h u hBlkBij f α_tup) =
            (liftBlock i₀ (u a') * (∏ i ∈ Finset.univ.erase i₀, liftBlock i (u (α_tup i)))) *
              (substGadget h (mono {i₀}) * substGadget h (yCoeffPoly h u hBlkBij f α_tup)) := by
          ring
        rw [hAssoc, hUpdProd, ← mul_smul_comm, ← substGadget_mul, ← substGadget_smul]
      rw [h1, h2, ← mul_add, ← substGadget_add]
    rw [hMul, yCoeffPoly_sum]
    have hInnerSum :
        (∑ α_tup : ι → κ, yCoeffPoly h u hBlkBij
          (∑ a' : κ,
            (∏ i : ι, liftBlock i (u (Function.update α_tup i₀ a' i))) *
              substGadget h (c₀ (α_tup i₀) a' • yCoeffPoly h u hBlkBij f α_tup +
                c₁ (α_tup i₀) a' • (mono {i₀} * yCoeffPoly h u hBlkBij f α_tup))) γ_tup) =
        ∑ α_tup : ι → κ, ∑ a' : κ,
          if γ_tup = Function.update α_tup i₀ a' then
            c₀ (α_tup i₀) a' • yCoeffPoly h u hBlkBij f α_tup +
            c₁ (α_tup i₀) a' • (mono {i₀} * yCoeffPoly h u hBlkBij f α_tup)
          else 0 := by
      refine Finset.sum_congr rfl fun α_tup _ => ?_
      rw [yCoeffPoly_sum]
      refine Finset.sum_congr rfl fun a' _ => ?_
      exact yCoeffPoly_prod_substGadget h u hBlkBij (Function.update α_tup i₀ a') _ γ_tup
    rw [hInnerSum, Finset.sum_comm, ← Finset.add_sum_erase Finset.univ _ (Finset.mem_univ (γ_tup i₀))]
    have hOtherA' : ∑ a' ∈ Finset.univ.erase (γ_tup i₀),
        ∑ α_tup : ι → κ,
          (if γ_tup = Function.update α_tup i₀ a' then
            c₀ (α_tup i₀) a' • yCoeffPoly h u hBlkBij f α_tup +
            c₁ (α_tup i₀) a' • (mono {i₀} * yCoeffPoly h u hBlkBij f α_tup)
          else 0) = 0 := by
      refine Finset.sum_eq_zero fun a' ha' => Finset.sum_eq_zero fun α_tup _ => ?_
      have hne : a' ≠ γ_tup i₀ := (Finset.mem_erase.mp ha').1
      have hNotEq : γ_tup ≠ Function.update α_tup i₀ a' := by
        intro hEq
        have := congrFun hEq i₀
        simp only [Function.update_self] at this
        exact hne this.symm
      rw [if_neg hNotEq]
    rw [hOtherA', add_zero]
    let imgSet : Finset (ι → κ) :=
      (Finset.univ : Finset κ).image (fun a => Function.update γ_tup i₀ a)
    rw [← Finset.sum_subset (Finset.subset_univ imgSet)]
    · rw [Finset.sum_image]
      · refine Finset.sum_congr rfl fun a _ => ?_
        have hUpdEq : γ_tup = Function.update (Function.update γ_tup i₀ a) i₀ (γ_tup i₀) := by
          funext i
          by_cases hi : i = i₀
          · subst hi; simp
          · simp [hi]
        rw [if_pos hUpdEq]
        simp
      · intro a1 _ a2 _ hEq
        have := congrFun hEq i₀
        simpa using this
    · intro α_tup _ hNotImg
      have hNotEq : γ_tup ≠ Function.update α_tup i₀ (γ_tup i₀) := by
        intro hEq
        apply hNotImg
        rw [Finset.mem_image]
        refine ⟨α_tup i₀, Finset.mem_univ _, ?_⟩
        funext i
        by_cases hi : i = i₀
        · subst hi; simp
        · have := congrFun hEq i
          simpa [hi] using this
      rw [if_neg hNotEq]
  refine ⟨?_, ?_⟩
  · rw [betaDeg_le_iff]
    intro γ_tup
    rw [hFullFormula γ_tup]
    refine Submodule.sum_mem _ fun a _ => ?_
    have hBase : yCoeffPoly h u hBlkBij f (Function.update γ_tup i₀ a) ∈
        degSubspace (betaDeg h u hBlkBij f) :=
      (betaDeg_le_iff h u hBlkBij f _).mp (le_refl _) _
    have hBasePlus1 : yCoeffPoly h u hBlkBij f (Function.update γ_tup i₀ a) ∈
        degSubspace (betaDeg h u hBlkBij f + 1) :=
      degSubspace_mono (Nat.le_succ _) hBase
    have hMono1 : mono ({i₀} : Finset ι) ∈ degSubspace 1 := mono_mem_degSubspace (by simp)
    have hMul1 : mono {i₀} * yCoeffPoly h u hBlkBij f (Function.update γ_tup i₀ a) ∈
        degSubspace (betaDeg h u hBlkBij f + 1) := by
      rw [add_comm _ 1]
      exact mul_mem_degSubspace hMono1 hBase
    exact Submodule.add_mem _
      (Submodule.smul_mem _ _ hBasePlus1)
      (Submodule.smul_mem _ _ hMul1)
  · intro D C_D hPC hfC hDegD γ_tup
    rw [hFullFormula γ_tup]
    refine Submodule.sum_mem C_D fun a _ => ?_
    have hP_in : yCoeffPoly h u hBlkBij f (Function.update γ_tup i₀ a) ∈ C_D :=
      hfC (Function.update γ_tup i₀ a)
    have hP_deg : polyDeg (yCoeffPoly h u hBlkBij f (Function.update γ_tup i₀ a)) ≤
        betaDeg h u hBlkBij f :=
      Finset.le_sup (f := fun α => polyDeg (yCoeffPoly h u hBlkBij f α)) (Finset.mem_univ _)
    have hYiP_in : mono {i₀} * yCoeffPoly h u hBlkBij f (Function.update γ_tup i₀ a) ∈ C_D :=
      hPC.2 _ hP_in i₀ (by omega)
    exact Submodule.add_mem C_D
      (Submodule.smul_mem C_D _ hP_in)
      (Submodule.smul_mem C_D _ hYiP_in)

lemma mul_mono_step
    (h : BoolAlg μ) (u : κ → BoolAlg μ)
    (hBlkBij : Function.Bijective (blkSynthMap h u))
    (B : Finset (ι × μ)) :
    ∀ f : BoolAlg (ι × μ),
      betaDeg h u hBlkBij (mono B * f) ≤ betaDeg h u hBlkBij f + B.card ∧
      (∀ (D : Nat) (C_D : Submodule (ZMod 2) (BoolAlg ι)),
        IsPCClosedUpTo D C_D →
        f ∈ liftedConseq h u hBlkBij C_D →
        betaDeg h u hBlkBij f + B.card ≤ D →
        mono B * f ∈ liftedConseq h u hBlkBij C_D) := by
  induction B using Finset.induction_on with
  | empty =>
      intro f
      rw [mono_empty, one_mul, Finset.card_empty, add_zero]
      exact ⟨le_refl _, fun _ _ _ hfC _ => hfC⟩
  | @insert p s hp ih =>
      intro f
      have hSplitMono : mono (insert p s) = liftBlock p.1 (mono {p.2}) * mono s := by
        funext X
        simp only [mono, Pi.mul_apply, liftBlock, blockSlice, Finset.insert_subset_iff,
          Finset.singleton_subset_iff, Finset.mem_filter, Finset.mem_univ, true_and]
        by_cases h1 : p ∈ X <;> by_cases h2 : s ⊆ X <;> simp [h1, h2]
      rw [hSplitMono, mul_assoc, Finset.card_insert_of_notMem hp]
      have hIH := ih f
      have hStep := mul_single_block_step h u hBlkBij p.1 (mono {p.2}) (mono s * f)
      refine ⟨by omega, ?_⟩
      intro D C_D hPC hfC hDegD
      have hS_in : mono s * f ∈ liftedConseq h u hBlkBij C_D :=
        hIH.2 D C_D hPC hfC (by omega)
      exact hStep.2 D C_D hPC hS_in (by omega)

/-- **Lemma 2.1(2) & (3) [Full Strength]:**
    For every `f, v ∈ BoolAlg (ι × μ)`:
    (2) `betaDeg (v * f) ≤ betaDeg f + polyDeg v`, and
    (3) If `C_D` is PC-closed up to `D`, `f ∈ Ĉ_D`, and `betaDeg f + polyDeg v ≤ D`,
        then `v * f ∈ Ĉ_D`. -/
lemma beta_and_lifted_closure_of_mem_degSubspace
    (h : BoolAlg μ) (u : κ → BoolAlg μ)
    (hBlkBij : Function.Bijective (blkSynthMap h u))
    (d : Nat) (f v : BoolAlg (ι × μ))
    (hvMem : v ∈ degSubspace d) :
    betaDeg h u hBlkBij (v * f) ≤ betaDeg h u hBlkBij f + d ∧
    (∀ (D : Nat) (C_D : Submodule (ZMod 2) (BoolAlg ι)),
      IsPCClosedUpTo D C_D →
      f ∈ liftedConseq h u hBlkBij C_D →
      betaDeg h u hBlkBij f + d ≤ D →
      v * f ∈ liftedConseq h u hBlkBij C_D) := by
  have hvExp : v = ∑ B ∈ degSets d, anfCoeff v B • mono B := by
    calc
      v = ∑ B : Finset (ι × μ), anfCoeff v B • mono B := anf_expansion v
      _ = ∑ B ∈ degSets d, anfCoeff v B • mono B := by
            refine (Finset.sum_subset (Finset.subset_univ (degSets d)) fun B _ hNot => ?_).symm
            rw [(mem_monoSpan_iff (degSets d) v).mp hvMem B hNot, zero_smul]
  refine ⟨?_, ?_⟩
  · rw [betaDeg_le_iff]
    intro γ_tup
    rw [hvExp, Finset.sum_mul, yCoeffPoly_sum]
    refine Submodule.sum_mem (degSubspace (betaDeg h u hBlkBij f + d)) fun B hB => ?_
    rw [smul_mul_assoc, yCoeffPoly_smul]
    refine Submodule.smul_mem (degSubspace (betaDeg h u hBlkBij f + d)) (anfCoeff v B) ?_
    have hBle : B.card ≤ d := (Finset.mem_filter.mp hB).2
    have hMonoBeta := (mul_mono_step h u hBlkBij B f).1
    have hInSub := (betaDeg_le_iff h u hBlkBij (mono B * f) _).mp hMonoBeta γ_tup
    exact degSubspace_mono (Nat.add_le_add_left hBle (betaDeg h u hBlkBij f)) hInSub
  · intro D C_D hPC hfC hDegD
    rw [hvExp, Finset.sum_mul]
    refine Submodule.sum_mem (liftedConseq h u hBlkBij C_D) fun B hB => ?_
    rw [smul_mul_assoc]
    refine Submodule.smul_mem (liftedConseq h u hBlkBij C_D) (anfCoeff v B) ?_
    have hBle : B.card ≤ d := (Finset.mem_filter.mp hB).2
    exact (mul_mono_step h u hBlkBij B f).2 D C_D hPC hfC
      (le_trans (Nat.add_le_add_left hBle (betaDeg h u hBlkBij f)) hDegD)

theorem lemma_2_1_2_and_3_beta_and_lifted_closure
    (h : BoolAlg μ) (u : κ → BoolAlg μ)
    (hBlkBij : Function.Bijective (blkSynthMap h u))
    (f v : BoolAlg (ι × μ)) :
    betaDeg h u hBlkBij (v * f) ≤ betaDeg h u hBlkBij f + polyDeg v ∧
    (∀ (D : Nat) (C_D : Submodule (ZMod 2) (BoolAlg ι)),
      IsPCClosedUpTo D C_D →
      f ∈ liftedConseq h u hBlkBij C_D →
      betaDeg h u hBlkBij f + polyDeg v ≤ D →
      v * f ∈ liftedConseq h u hBlkBij C_D) :=
  beta_and_lifted_closure_of_mem_degSubspace h u hBlkBij (polyDeg v) f v
    ((polyDeg_le_iff v (polyDeg v)).mp (le_refl _))

end Lemma2_1

/-!
### 3. Full-Strength Proof of Lemma 2.2 (Exact Zero-Error Propositional Rules in `ℬ_α`)
-/

section Lemma2_2

variable {α : Type*} [Fintype α] [DecidableEq α]

/-- **Lemma 2.2 [Full Strength]:**
    Exact zero-error Boolean ring identities for negation, unbounded parity degree preservation,
    Modus Ponens (`δ_B = δ_B * δ_A + (1 + δ_A) * δ_B`), and `⋁`-Elimination. -/
theorem lemma_2_2_zero_error_rules
    (d : Nat) (δA δB : BoolAlg α)
    {γ : Type*} (I : Finset γ) (δG : γ → BoolAlg α)
    (hDegG : ∀ j ∈ I, δG j ∈ degSubspace d) :
    (1 + (1 + δA) = δA) ∧
    (((1 : BoolAlg α) + (I.card : BoolAlg α) + ∑ j ∈ I, δG j) ∈ degSubspace d) ∧
    (δB = δB * δA + (1 + δA) * δB) ∧
    ((1 + δA) * (δA * δB) = 0) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · calc
      1 + (1 + δA) = (1 + 1) + δA := by ring
      _ = 0 + δA := by rw [boolAlg_add_self 1]
      _ = δA := zero_add δA
  · have hOne : (1 : BoolAlg α) ∈ degSubspace d := by
      rw [← mono_empty]
      exact mono_mem_degSubspace (Nat.zero_le d)
    have hNat : ((I.card : Nat) : BoolAlg α) ∈ degSubspace d := by
      have : ((I.card : Nat) : BoolAlg α) = (I.card : ZMod 2) • (1 : BoolAlg α) := by
        funext S
        simp
      rw [this]
      exact Submodule.smul_mem _ _ hOne
    exact Submodule.add_mem _ (Submodule.add_mem _ hOne hNat)
      (Submodule.sum_mem _ fun j hj => hDegG j hj)
  · calc
      δB = (δA + (1 + δA)) * δB := by
        have h1 : δA + (1 + δA) = 1 := by
          calc
            δA + (1 + δA) = 1 + (δA + δA) := by ring
            _ = 1 + 0 := by rw [boolAlg_add_self δA]
            _ = 1 := add_zero 1
        rw [h1, one_mul]
      _ = δB * δA + (1 + δA) * δB := by ring
  · calc
      (1 + δA) * (δA * δB) = (δA + δA * δA) * δB := by ring
      _ = (δA + δA) * δB := by rw [boolAlg_mul_self δA]
      _ = 0 * δB := by rw [boolAlg_add_self δA]
      _ = 0 := zero_mul δB

end Lemma2_2

/-!
### 4. Full-Strength Proof of Lemma 2.3 (Idempotent Kernel Separation in `ℬ_N / Ĉ_D`)
-/

section Lemma2_3

lemma kernel_separation_rank_nullity {U V : Type*}
    [AddCommGroup U] [Module (ZMod 2) U] [Module.Finite (ZMod 2) U]
    [AddCommGroup V] [Module (ZMod 2) V] [Module.Finite (ZMod 2) V]
    (Φ₀ Φ₁ : U →ₗ[ZMod 2] V)
    (hDisj : Disjoint (LinearMap.range Φ₀) (LinearMap.range Φ₁)) :
    Module.finrank (ZMod 2) V +
      Module.finrank (ZMod 2) (LinearMap.ker Φ₀) +
      Module.finrank (ZMod 2) (LinearMap.ker Φ₁) ≥
      2 * Module.finrank (ZMod 2) U := by
  have hRN0 := LinearMap.finrank_range_add_finrank_ker Φ₀
  have hRN1 := LinearMap.finrank_range_add_finrank_ker Φ₁
  have hGrass := Submodule.finrank_sup_add_finrank_inf_eq (LinearMap.range Φ₀) (LinearMap.range Φ₁)
  let eBot : (Empty → ZMod 2) ≃ₗ[ZMod 2] (⊥ : Submodule (ZMod 2) V) :=
    { toFun := fun _ => 0
      map_add' := fun _ _ => (add_zero 0).symm
      map_smul' := fun _ _ => (smul_zero _).symm
      invFun := fun _ e => e.elim
      left_inv := fun f => funext fun e => e.elim
      right_inv := fun x => Subtype.ext ((Submodule.mem_bot (ZMod 2)).mp x.2).symm }
  have hBotZero : Module.finrank (ZMod 2) (⊥ : Submodule (ZMod 2) V) = 0 := by
    rw [← LinearEquiv.finrank_eq eBot, Module.finrank_pi, Fintype.card_empty]
  rw [hDisj.eq_bot, hBotZero, add_zero] at hGrass
  have hSupLe : Module.finrank (ZMod 2)
      (LinearMap.range Φ₀ ⊔ LinearMap.range Φ₁ : Submodule (ZMod 2) V) ≤
      Module.finrank (ZMod 2) V :=
    Submodule.finrank_le _
  omega

variable {N_var : Type*} [Fintype N_var] [DecidableEq N_var]

theorem lemma_2_3_idempotent_direct_sum_and_kernel_bound
    (W_low W_high C_hat : Submodule (ZMod 2) (BoolAlg N_var))
    (q : BoolAlg N_var)
    (hqW : ∀ u ∈ W_low, q * u ∈ W_high ∧ (1 + q) * u ∈ W_high)
    (hqC_low : ∀ u ∈ W_low, u ∈ C_hat → q * u ∈ C_hat ∧ (1 + q) * u ∈ C_hat)
    (hqC_high : ∀ w ∈ W_high, w ∈ C_hat → q * w ∈ C_hat) :
    let C_low : Submodule (ZMod 2) W_low := C_hat.comap W_low.subtype
    let C_high : Submodule (ZMod 2) W_high := C_hat.comap W_high.subtype
    let map0_raw : W_low →ₗ[ZMod 2] W_high :=
      { toFun := fun u => ⟨(1 + q) * u.1, (hqW u.1 u.2).2⟩
        map_add' := fun u v => Subtype.ext (mul_add (1 + q) u.1 v.1)
        map_smul' := fun c u => Subtype.ext (mul_smul_comm c (1 + q) u.1) }
    let map1_raw : W_low →ₗ[ZMod 2] W_high :=
      { toFun := fun u => ⟨q * u.1, (hqW u.1 u.2).1⟩
        map_add' := fun u v => Subtype.ext (mul_add q u.1 v.1)
        map_smul' := fun c u => Subtype.ext (mul_smul_comm c q u.1) }
    let Φ₀ : (W_low ⧸ C_low) →ₗ[ZMod 2] (W_high ⧸ C_high) :=
      Submodule.mapQ C_low C_high map0_raw (fun u hu => (hqC_low u.1 u.2 hu).2)
    let Φ₁ : (W_low ⧸ C_low) →ₗ[ZMod 2] (W_high ⧸ C_high) :=
      Submodule.mapQ C_low C_high map1_raw (fun u hu => (hqC_low u.1 u.2 hu).1)
    Disjoint (LinearMap.range Φ₀) (LinearMap.range Φ₁) ∧
    (LinearMap.ker Φ₀ ⊓ LinearMap.ker Φ₁ = ⊥) ∧
    (Module.finrank (ZMod 2) (W_high ⧸ C_high) +
      Module.finrank (ZMod 2) (LinearMap.ker Φ₀) +
      Module.finrank (ZMod 2) (LinearMap.ker Φ₁) ≥
      2 * Module.finrank (ZMod 2) (W_low ⧸ C_low)) := by
  intro C_low C_high map0_raw map1_raw Φ₀ Φ₁
  have hqIdem : q * q = q := boolAlg_mul_self q
  have hqOrth : q * (1 + q) = 0 := by
    rw [mul_add, mul_one, hqIdem, boolAlg_add_self q]
  have hDisjRange : Disjoint (LinearMap.range Φ₀) (LinearMap.range Φ₁) := by
    rw [Submodule.disjoint_def]
    intro y hy0 hy1
    rcases hy0 with ⟨x0, rfl⟩
    rcases Quotient.exists_rep x0 with ⟨u0, rfl⟩
    rcases hy1 with ⟨x1, hx1⟩
    rcases Quotient.exists_rep x1 with ⟨u1, rfl⟩
    change Submodule.Quotient.mk (map1_raw u1) = Submodule.Quotient.mk (map0_raw u0) at hx1
    rw [Submodule.Quotient.eq] at hx1
    have hDiffC : q * u1.1 - (1 + q) * u0.1 ∈ C_hat := hx1
    have hDiffW : q * u1.1 - (1 + q) * u0.1 ∈ W_high :=
      Submodule.sub_mem W_high (hqW u1.1 u1.2).1 (hqW u0.1 u0.2).2
    have hMulQ : q * (q * u1.1 - (1 + q) * u0.1) ∈ C_hat :=
      hqC_high _ hDiffW hDiffC
    have hSimpQ : q * (q * u1.1 - (1 + q) * u0.1) = q * u1.1 := by
      rw [mul_sub, ← mul_assoc, hqIdem, ← mul_assoc, hqOrth, zero_mul, sub_zero]
    rw [hSimpQ] at hMulQ
    have hU0Eq : (1 + q) * u0.1 = q * u1.1 - (q * u1.1 - (1 + q) * u0.1) :=
      (sub_sub_cancel (q * u1.1) ((1 + q) * u0.1)).symm
    have hU0C : (1 + q) * u0.1 ∈ C_hat := by
      rw [hU0Eq]
      exact Submodule.sub_mem C_hat hMulQ hDiffC
    change Submodule.Quotient.mk (map0_raw u0) = (0 : W_high ⧸ C_high)
    rw [Submodule.Quotient.mk_eq_zero]
    exact hU0C
  have hKerBot : LinearMap.ker Φ₀ ⊓ LinearMap.ker Φ₁ = ⊥ := by
    rw [Submodule.eq_bot_iff]
    intro x hx
    rcases Quotient.exists_rep x with ⟨u, rfl⟩
    have h0 : Submodule.Quotient.mk u ∈ LinearMap.ker Φ₀ := hx.1
    have h1 : Submodule.Quotient.mk u ∈ LinearMap.ker Φ₁ := hx.2
    rw [LinearMap.mem_ker] at h0 h1
    change Submodule.Quotient.mk (map0_raw u) = (0 : W_high ⧸ C_high) at h0
    change Submodule.Quotient.mk (map1_raw u) = (0 : W_high ⧸ C_high) at h1
    rw [Submodule.Quotient.mk_eq_zero] at h0 h1
    have h0' : (1 + q) * u.1 ∈ C_hat := h0
    have h1' : q * u.1 ∈ C_hat := h1
    have hSum : (1 + q) * u.1 + q * u.1 ∈ C_hat := Submodule.add_mem C_hat h0' h1'
    have hEqU : (1 + q) * u.1 + q * u.1 = u.1 := by
      rw [← add_mul, add_assoc, boolAlg_add_self q, add_zero, one_mul]
    rw [hEqU] at hSum
    change Submodule.Quotient.mk u = (0 : W_low ⧸ C_low)
    rw [Submodule.Quotient.mk_eq_zero]
    exact hSum

  exact ⟨hDisjRange, hKerBot, kernel_separation_rank_nullity Φ₀ Φ₁ hDisjRange⟩

end Lemma2_3


end AC02Frege.Lemmas2_1_to_2_3

