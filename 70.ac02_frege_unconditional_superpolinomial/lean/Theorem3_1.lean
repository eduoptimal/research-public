import Mathlib

open scoped BigOperators

namespace AC02Frege.Theorem3_1

abbrev BoolAlg (α : Type*) := Finset α → ZMod 2

section Core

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

/-- Interval cardinality in the Boolean lattice: `{A ⊆ S | D ⊆ A}` has size `|(S \ D).powerset|`. -/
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

/-- Exact ANF coefficient of a coordinate monomial `mono B` at `A`: `1` iff `B = A`. -/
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

/-- Exact ANF reconstruction `f = ∑_{A ⊆ α} anfCoeff f A • mono A`. -/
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

/-- Subspace spanned by coordinate monomials `{mono B : B ∈ 𝒮}`. -/
def monoSpan (𝒮 : Finset (Finset α)) : Submodule (ZMod 2) (BoolAlg α) :=
  Submodule.span (ZMod 2) ((mono : Finset α → BoolAlg α) '' (𝒮 : Set (Finset α)))

theorem mono_mem_monoSpan {𝒮 : Finset (Finset α)} {A : Finset α} (hA : A ∈ 𝒮) :
    mono A ∈ monoSpan 𝒮 :=
  Submodule.subset_span ⟨A, hA, rfl⟩

/-- Auxiliary submodule `{f | ∀ C ∉ 𝒮, anfCoeff f C = 0}` used to characterize `monoSpan 𝒮`
    without `Basis.repr` or `Submodule.span_induction`. -/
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

/-- Explicit linear equivalence `({x // x ∈ 𝒮} → ZMod 2) ≃ₗ[ZMod 2] monoSpan 𝒮`. -/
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

theorem isCompl_monoSpan_of_compl (𝒮 : Finset (Finset α)) :
    IsCompl (monoSpan 𝒮) (monoSpan (Finset.univ \ 𝒮)) := by
  refine ⟨?_, ?_⟩
  · rw [Submodule.disjoint_def]
    intro f hf1 hf2
    rw [mem_monoSpan_iff] at hf1 hf2
    rw [anf_expansion f]
    refine Finset.sum_eq_zero fun A _ => ?_
    by_cases hA : A ∈ 𝒮
    · have hNot : A ∉ Finset.univ \ 𝒮 := by simp [hA]
      rw [hf2 A hNot, zero_smul]
    · rw [hf1 A hA, zero_smul]
  · rw [codisjoint_iff_le_sup]
    intro f _
    rw [anf_expansion f]
    refine Submodule.sum_mem _ fun A _ => ?_
    by_cases hA : A ∈ 𝒮
    · exact Submodule.mem_sup_left (Submodule.smul_mem _ _ (mono_mem_monoSpan hA))
    · have hIn : A ∈ Finset.univ \ 𝒮 := by simp [hA]
      exact Submodule.mem_sup_right (Submodule.smul_mem _ _ (mono_mem_monoSpan hIn))

/-- Left multiplication as a `ZMod 2`-linear map on `BoolAlg α`. -/
def lmulMap (h : BoolAlg α) : BoolAlg α →ₗ[ZMod 2] BoolAlg α where
  toFun u := h * u
  map_add' u v := mul_add h u v
  map_smul' c u := by
    simp only [RingHom.id_apply]
    exact mul_smul_comm c h u

def mulSubspace (h : BoolAlg α) (U : Submodule (ZMod 2) (BoolAlg α)) :
    Submodule (ZMod 2) (BoolAlg α) :=
  U.map (lmulMap h)

/-!
### 2. Self-Dual Simplicial Complex Structure and Disjointness Gram Factorization
-/

def IsDownwardClosed {β : Type*} [DecidableEq β] (I' : Finset (Finset β)) : Prop :=
  ∀ ⦃A B : Finset β⦄, A ⊆ B → B ∈ I' → A ∈ I'

def MonotoneBool (f : Finset α → Bool) : Prop :=
  ∀ ⦃A B : Finset α⦄, A ⊆ B → f A = true → f B = true

def SelfDualBool (f : Finset α → Bool) : Prop :=
  ∀ A : Finset α, f (Finset.univ \ A) = !(f A)

def zeroComplex (f : Finset α → Bool) : Finset (Finset α) :=
  Finset.univ.filter (fun A => f A = false)

def indicatorFn (f : Finset α → Bool) : BoolAlg α :=
  fun S => if f S = true then 1 else 0

theorem empty_mem_zeroComplex {f : Finset α → Bool}
    (hmono : MonotoneBool f) (hsd : SelfDualBool f) : ∅ ∈ zeroComplex f := by
  rw [zeroComplex, Finset.mem_filter]
  refine ⟨Finset.mem_univ _, ?_⟩
  by_cases hval : f ∅ = false
  · exact hval
  · have h1 : f ∅ = true := by cases h : f ∅ <;> simp_all
    have h2 : f Finset.univ = true := hmono (Finset.empty_subset _) h1
    have h3 := hsd ∅
    rw [Finset.sdiff_empty, h2] at h3
    have h3' : (true : Bool) = false := by simpa [h1] using h3
    exact Bool.noConfusion h3'

theorem zeroComplex_downward {f : Finset α → Bool} (hmono : MonotoneBool f) :
    IsDownwardClosed (zeroComplex f) := by
  intro A B hAB hB
  rw [zeroComplex, Finset.mem_filter] at hB ⊢
  refine ⟨Finset.mem_univ _, ?_⟩
  by_cases hA : f A = false
  · exact hA
  · have h1 : f A = true := by cases h : f A <;> simp_all
    have := hmono hAB h1
    rw [this] at hB
    exact Bool.noConfusion hB.2

theorem card_zeroComplex {f : Finset α → Bool}
    (hsd : SelfDualBool f) [Nonempty α] :
    (zeroComplex f).card = 2 ^ (Fintype.card α - 1) := by
  classical
  set Z := zeroComplex f with hZ
  set O := Finset.univ.filter (fun A : Finset α => f A = true) with hO
  have hZeq : Z = Finset.univ.filter (fun A : Finset α => ¬ f A = true) := by
    rw [hZ, zeroComplex]
    refine Finset.filter_congr fun A _ => ?_
    rw [Bool.eq_false_eq_not_eq_true]
  have hpart : Z.card + O.card = 2 ^ Fintype.card α := by
    have h := Finset.card_filter_add_card_filter_not
      (s := (Finset.univ : Finset (Finset α))) (p := fun A : Finset α => f A = true)
    rw [Finset.card_univ, Fintype.card_finset] at h
    rw [hO, hZeq]
    omega
  have hbij : Z.card = O.card := by
    refine Finset.card_bij (fun A _ => Finset.univ \ A) ?_ ?_ ?_
    · intro A hA
      rw [hZ, zeroComplex, Finset.mem_filter] at hA
      rw [hO, Finset.mem_filter]
      refine ⟨Finset.mem_univ _, ?_⟩
      have := hsd A
      rw [hA.2] at this
      simpa using this
    · intro A1 _ A2 _ heq
      have := congrArg (fun S => Finset.univ \ S) heq
      rwa [Finset.sdiff_sdiff_eq_self (Finset.subset_univ A1),
        Finset.sdiff_sdiff_eq_self (Finset.subset_univ A2)] at this
    · intro B hB
      refine ⟨Finset.univ \ B, ?_, ?_⟩
      · rw [hZ, zeroComplex, Finset.mem_filter]
        refine ⟨Finset.mem_univ _, ?_⟩
        rw [hO, Finset.mem_filter] at hB
        have := hsd (Finset.univ \ B)
        rw [Finset.sdiff_sdiff_eq_self (Finset.subset_univ B), hB.2] at this
        simpa using this
      · rw [Finset.sdiff_sdiff_eq_self (Finset.subset_univ B)]
  have hm1 : 1 ≤ Fintype.card α := Fintype.card_pos
  have h2Z : 2 * Z.card = 2 ^ Fintype.card α := by omega
  have hpow : 2 ^ Fintype.card α = 2 * 2 ^ (Fintype.card α - 1) := by
    rw [← Nat.sub_add_cancel hm1, pow_succ]
    exact Nat.mul_comm _ _
  rw [hpow] at h2Z
  exact Nat.eq_of_mul_eq_mul_left (by norm_num : 0 < 2) h2Z

lemma filter_subsets_eq_inter_powerset
    {I' : Finset (Finset α)} (hDC : IsDownwardClosed I')
    {B : Finset α} (hB : B ∈ I') (C : Finset α) :
    I'.filter (fun A => A ⊆ B ∧ A ⊆ C) = (B ∩ C).powerset := by
  ext A
  simp only [Finset.mem_filter, Finset.mem_powerset, Finset.subset_inter_iff]
  exact ⟨fun ⟨_, hAB, hAC⟩ => ⟨hAB, hAC⟩, fun ⟨hAB, hAC⟩ => ⟨hDC hAB hB, hAB, hAC⟩⟩

/-- Entrywise characteristic-2 Gram factorization `(Eᵀ * E)(B, C) = D(B, C)`. -/
theorem disjointness_gram_entry
    (I' : Finset (Finset α)) (hDC : IsDownwardClosed I')
    (B C : {x // x ∈ I'}) :
    (∑ A : {x // x ∈ I'},
      (if A.1 ⊆ B.1 then (1 : ZMod 2) else 0) *
      (if A.1 ⊆ C.1 then (1 : ZMod 2) else 0))
    = (if B.1 ∩ C.1 = ∅ then (1 : ZMod 2) else 0) := by
  have hsum :
      (∑ A : {x // x ∈ I'},
        (if A.1 ⊆ B.1 then (1 : ZMod 2) else 0) *
        (if A.1 ⊆ C.1 then (1 : ZMod 2) else 0))
      = ∑ A ∈ I', (if A ⊆ B.1 ∧ A ⊆ C.1 then (1 : ZMod 2) else 0) := by
    rw [← Finset.sum_attach I' (fun A => (if A ⊆ B.1 ∧ A ⊆ C.1 then (1 : ZMod 2) else 0))]
    refine Finset.sum_congr rfl fun A _ => ?_
    by_cases h1 : A.1 ⊆ B.1 <;> by_cases h2 : A.1 ⊆ C.1 <;> simp [h1, h2]
  rw [hsum, ← Finset.sum_filter, filter_subsets_eq_inter_powerset hDC B.2 C.1]
  simp only [Finset.sum_const, nsmul_eq_mul, mul_one]
  exact powerset_card_zmod2 (B.1 ∩ C.1)

/-- Matrix form of the characteristic-2 Gram factorization `D = Eᵀ * E` and `det D = (det E)^2`. -/
theorem disjointness_gram_matrix
    (I' : Finset (Finset α)) (hDC : IsDownwardClosed I') :
    let E : Matrix {x // x ∈ I'} {x // x ∈ I'} (ZMod 2) :=
      fun A B => if A.1 ⊆ B.1 then 1 else 0
    let D : Matrix {x // x ∈ I'} {x // x ∈ I'} (ZMod 2) :=
      fun B C => if B.1 ∩ C.1 = ∅ then 1 else 0
    D = E.transpose * E ∧ D.det = E.det * E.det := by
  intro E D
  have hEq : D = E.transpose * E := by
    ext B C
    simp only [D, E, Matrix.mul_apply, Matrix.transpose_apply]
    exact (disjointness_gram_entry I' hDC B C).symm
  refine ⟨hEq, ?_⟩
  rw [hEq, Matrix.det_mul, Matrix.det_transpose]

/-- Forward unitriangular injectivity (`Eᵀ * w = 0 ⟹ w = 0`). -/
theorem incidence_transpose_injective
    (I' : Finset (Finset α))
    (w : {x // x ∈ I'} → ZMod 2)
    (hZero : ∀ C : {x // x ∈ I'},
      ∑ A : {x // x ∈ I'}, (if A.1 ⊆ C.1 then (1 : ZMod 2) else 0) * w A = 0) :
    w = 0 := by
  funext B
  suffices hInd : ∀ n : Nat, ∀ D : {x // x ∈ I'}, D.1.card = n → w D = 0 from
    hInd B.1.card B rfl
  intro n
  refine Nat.strong_induction_on n ?_
  intro n ih D hCard
  have hEq := hZero D
  rw [← Finset.add_sum_erase Finset.univ
    (fun A : {x // x ∈ I'} => (if A.1 ⊆ D.1 then (1 : ZMod 2) else 0) * w A)
    (Finset.mem_univ D)] at hEq
  simp only [Finset.Subset.refl, ↓reduceIte, one_mul] at hEq
  have hRest : ∑ A ∈ Finset.univ.erase D,
      (if A.1 ⊆ D.1 then (1 : ZMod 2) else 0) * w A = 0 := by
    refine Finset.sum_eq_zero fun A hA => ?_
    rw [Finset.mem_erase] at hA
    by_cases hSub : A.1 ⊆ D.1
    · have hne : A.1 ≠ D.1 := fun h => hA.1 (Subtype.ext h)
      have hlt : A.1.card < n := hCard ▸ Finset.card_lt_card (lt_of_le_of_ne hSub hne)
      rw [ih A.1.card hlt A rfl, mul_zero]
    · simp [hSub]
  rw [hRest, add_zero] at hEq
  exact hEq

/-- Backward unitriangular injectivity (`E * c = 0 ⟹ c = 0`). -/
theorem incidence_injective
    (I' : Finset (Finset α))
    (c : {x // x ∈ I'} → ZMod 2)
    (hZero : ∀ A : {x // x ∈ I'},
      ∑ B : {x // x ∈ I'}, (if A.1 ⊆ B.1 then (1 : ZMod 2) else 0) * c B = 0) :
    c = 0 := by
  funext A
  suffices hInd : ∀ k : Nat, ∀ D : {x // x ∈ I'}, Fintype.card α - D.1.card = k → c D = 0 from
    hInd (Fintype.card α - A.1.card) A rfl
  intro k
  refine Nat.strong_induction_on k ?_
  intro k ih D hCoCard
  have hEq := hZero D
  rw [← Finset.add_sum_erase Finset.univ
    (fun B : {x // x ∈ I'} => (if D.1 ⊆ B.1 then (1 : ZMod 2) else 0) * c B)
    (Finset.mem_univ D)] at hEq
  simp only [Finset.Subset.refl, ↓reduceIte, one_mul] at hEq
  have hRest : ∑ B ∈ Finset.univ.erase D,
      (if D.1 ⊆ B.1 then (1 : ZMod 2) else 0) * c B = 0 := by
    refine Finset.sum_eq_zero fun B hB => ?_
    rw [Finset.mem_erase] at hB
    by_cases hSub : D.1 ⊆ B.1
    · have hne : D.1 ≠ B.1 := fun h => hB.1 (Subtype.ext h.symm)
      have hltCard : D.1.card < B.1.card := Finset.card_lt_card (lt_of_le_of_ne hSub hne)
      have hleUniv : B.1.card ≤ Fintype.card α := Finset.card_le_univ B.1
      have hltCo : Fintype.card α - B.1.card < k := by omega
      rw [ih (Fintype.card α - B.1.card) hltCo B rfl, mul_zero]
    · simp [hSub]
  rw [hRest, add_zero] at hEq
  exact hEq

/-- Disjointness system injectivity (`∀ C ∈ I', ∑_{B ∈ I'} c(B) * 1[B ∩ C = ∅] = 0 ⟹ c = 0`). -/
theorem disjointness_system_injective
    (I' : Finset (Finset α)) (hDC : IsDownwardClosed I')
    (c : {x // x ∈ I'} → ZMod 2)
    (hZero : ∀ C : {x // x ∈ I'},
      ∑ B : {x // x ∈ I'}, c B * (if B.1 ∩ C.1 = ∅ then (1 : ZMod 2) else 0) = 0) :
    c = 0 := by
  let w : {x // x ∈ I'} → ZMod 2 := fun A =>
    ∑ B : {x // x ∈ I'}, (if A.1 ⊆ B.1 then (1 : ZMod 2) else 0) * c B
  have hwZero : w = 0 := by
    refine incidence_transpose_injective I' w fun C => ?_
    have hC := hZero C
    have hRewrite :
        (∑ A : {x // x ∈ I'}, (if A.1 ⊆ C.1 then (1 : ZMod 2) else 0) * w A) =
        ∑ B : {x // x ∈ I'}, c B * (if B.1 ∩ C.1 = ∅ then (1 : ZMod 2) else 0) := by
      dsimp only [w]
      simp only [Finset.mul_sum]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun B _ => ?_
      rw [← disjointness_gram_entry I' hDC B C, Finset.mul_sum]
      refine Finset.sum_congr rfl fun A _ => by ring
    rw [hRewrite, hC]
  refine incidence_injective I' c fun A => ?_
  exact congrFun hwZero A

/-!
### 3. Full-Strength Proofs of Theorem 3.2(1) and Theorem 3.1
-/

/-- **Theorem 3.2(1) [Full Strength]:**
    `f_sd • V_{I'} = span_{𝔽₂} {z^C : C ∉ I'}` as an exact equality of submodules of `BoolAlg α`. -/
theorem theorem_3_2_1_anf_support_complement
    (f : Finset α → Bool) (hmono : MonotoneBool f) (hsd : SelfDualBool f) :
    let I' := zeroComplex f
    let V_I := monoSpan I'
    mulSubspace (indicatorFn f) V_I = monoSpan (Finset.univ \ I') := by
  intro I' V_I
  have hDC : IsDownwardClosed I' := zeroComplex_downward hmono
  -- Helper: for ANY `u : BoolAlg α`, `indicatorFn f * u ∈ monoSpan (Finset.univ \ I')`.
  have hMulInCompl : ∀ u : BoolAlg α,
      indicatorFn f * u ∈ monoSpan (Finset.univ \ I') := by
    intro u
    rw [mem_monoSpan_iff]
    intro B hBnot
    have hBin : B ∈ I' := by
      simp only [Finset.mem_sdiff, Finset.mem_univ, true_and, not_not] at hBnot
      exact hBnot
    unfold anfCoeff
    refine Finset.sum_eq_zero fun D hD => ?_
    have hDin : D ∈ I' := hDC (Finset.mem_powerset.mp hD) hBin
    have hDf : f D = false := by simpa [I', zeroComplex] using hDin
    simp [indicatorFn, hDf]
  have hLe : mulSubspace (indicatorFn f) V_I ≤ monoSpan (Finset.univ \ I') := by
    intro w hw
    rw [mulSubspace, Submodule.mem_map] at hw
    rcases hw with ⟨v, _, rfl⟩
    exact hMulInCompl v
  -- Define endomorphism `Φ` on the finite type `{x // x ∈ I'} → ZMod 2`
  let vecOf (c : {x // x ∈ I'} → ZMod 2) : BoolAlg α :=
    ∑ B : {x // x ∈ I'}, c B • mono B.1
  let Φ (c : {x // x ∈ I'} → ZMod 2) : {x // x ∈ I'} → ZMod 2 :=
    fun C => anfCoeff (indicatorFn f * vecOf c) (Finset.univ \ C.1)
  have hΦ_inj : Function.Injective Φ := by
    intro c₁ c₂ hEq
    let diff : {x // x ∈ I'} → ZMod 2 := fun B => c₁ B - c₂ B
    have hVecDiff : vecOf diff = vecOf c₁ - vecOf c₂ := by
      funext S
      simp only [vecOf, diff, Pi.sub_apply, Finset.sum_apply, Pi.smul_apply, smul_eq_mul,
        sub_eq_add_neg, add_mul, Finset.sum_add_distrib, Finset.sum_neg_distrib, neg_mul]
    have hAnfDiffZero : ∀ D : Finset α, anfCoeff (indicatorFn f * vecOf diff) D = 0 := by
      intro D
      by_cases hDin : D ∈ I'
      · have hNotCompl : D ∉ Finset.univ \ I' := by simp [hDin]
        exact (mem_monoSpan_iff (Finset.univ \ I') _).mp (hMulInCompl (vecOf diff)) D hNotCompl
      · have hComplIn : Finset.univ \ D ∈ I' := by
          simp only [I', zeroComplex, Finset.mem_filter, Finset.mem_univ, true_and] at hDin ⊢
          have hDt : f D = true := by cases h : f D <;> simp_all
          have := hsd D
          rw [hDt] at this
          simpa using this
        let C_D : {x // x ∈ I'} := ⟨Finset.univ \ D, hComplIn⟩
        have hD_eq : D = Finset.univ \ C_D.1 :=
          (Finset.sdiff_sdiff_eq_self (Finset.subset_univ D)).symm
        rw [hD_eq, hVecDiff, mul_sub]
        have hSubAnf : anfCoeff (indicatorFn f * vecOf c₁ - indicatorFn f * vecOf c₂)
            (Finset.univ \ C_D.1) = Φ c₁ C_D - Φ c₂ C_D := by
          dsimp only [Φ, anfCoeff]
          simp [Pi.sub_apply, Finset.sum_sub_distrib]
        rw [hSubAnf, hEq, sub_self]
    have hProdZero : indicatorFn f * vecOf diff = 0 := by
      rw [anf_expansion (indicatorFn f * vecOf diff)]
      simp [hAnfDiffZero]
    have hDiffDisj : ∀ C : {x // x ∈ I'},
        ∑ B : {x // x ∈ I'}, diff B * (if B.1 ∩ C.1 = ∅ then (1 : ZMod 2) else 0) = 0 := by
      intro C
      have hEval := congrFun hProdZero (Finset.univ \ C.1)
      have hf1 : f (Finset.univ \ C.1) = true := by
        have hC0 : f C.1 = false := (Finset.mem_filter.mp C.2).2
        have := hsd C.1
        rw [hC0] at this
        simpa using this
      simp only [Pi.mul_apply, Pi.zero_apply, indicatorFn, hf1, ↓reduceIte, one_mul,
        vecOf, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, mono] at hEval
      have hEval' : (∑ B : {x // x ∈ I'},
          diff B * (if B.1 ⊆ Finset.univ \ C.1 then (1 : ZMod 2) else 0)) = 0 := by
        simpa using hEval
      calc
        (∑ B : {x // x ∈ I'},
            diff B * (if B.1 ∩ C.1 = ∅ then (1 : ZMod 2) else 0))
            = ∑ B : {x // x ∈ I'},
                diff B * (if B.1 ⊆ Finset.univ \ C.1 then (1 : ZMod 2) else 0) := by
                refine Finset.sum_congr rfl fun B _ => ?_
                have hDisj : (B.1 ⊆ Finset.univ \ C.1) ↔ B.1 ∩ C.1 = ∅ := by
                  rw [Finset.subset_sdiff, and_iff_right (Finset.subset_univ B.1),
                    Finset.disjoint_iff_inter_eq_empty]
                rw [if_congr hDisj.symm rfl rfl]
          _ = 0 := hEval'
    have hDiffZero : diff = 0 := disjointness_system_injective I' hDC diff hDiffDisj
    funext B
    exact sub_eq_zero.mp (congrFun hDiffZero B)
  have hΦ_surj : Function.Surjective Φ :=
    Finite.injective_iff_surjective.mp hΦ_inj
  -- Prove reverse inclusion `monoSpan (Finset.univ \ I') ≤ mulSubspace (indicatorFn f) V_I`
  have hGe : monoSpan (Finset.univ \ I') ≤ mulSubspace (indicatorFn f) V_I := by
    intro w hw
    let target : {x // x ∈ I'} → ZMod 2 := fun C => anfCoeff w (Finset.univ \ C.1)
    rcases hΦ_surj target with ⟨c, hc⟩
    rw [mulSubspace, Submodule.mem_map]
    refine ⟨vecOf c, ?_, ?_⟩
    · exact Submodule.sum_mem _ fun B _ => Submodule.smul_mem _ _ (mono_mem_monoSpan B.2)
    · change indicatorFn f * vecOf c = w
      rw [anf_expansion (indicatorFn f * vecOf c), anf_expansion w]
      refine Finset.sum_congr rfl fun D _ => ?_
      congr 1
      by_cases hDin : D ∈ I'
      · have hNotCompl : D ∉ Finset.univ \ I' := by simp [hDin]
        have h1 := (mem_monoSpan_iff (Finset.univ \ I') _).mp (hMulInCompl (vecOf c)) D hNotCompl
        have h2 := (mem_monoSpan_iff (Finset.univ \ I') w).mp hw D hNotCompl
        rw [h1, h2]
      · have hComplIn : Finset.univ \ D ∈ I' := by
          simp only [I', zeroComplex, Finset.mem_filter, Finset.mem_univ, true_and] at hDin ⊢
          have hDt : f D = true := by cases h : f D <;> simp_all
          have := hsd D
          rw [hDt] at this
          simpa using this
        let C_D : {x // x ∈ I'} := ⟨Finset.univ \ D, hComplIn⟩
        have hD_eq : D = Finset.univ \ C_D.1 :=
          (Finset.sdiff_sdiff_eq_self (Finset.subset_univ D)).symm
        rw [hD_eq]
        exact congrFun hc C_D
  exact le_antisymm hLe hGe

/-- **Theorem 3.1 [Full Strength]:**
    For every self-dual monotone Boolean function `f : {0,1}^α → {0,1}` (`|α| ≥ 1`),
    `∅ ∈ I'`, `1 ∈ V_{I'}`, `dim_{𝔽₂}(V_{I'}) = 2^{|α| - 1}`, and
    `BoolAlg α = V_{I'} ⊕ (f • V_{I'})` (`IsCompl V_{I'} (f • V_{I'})`). -/
theorem theorem_3_1_full [Nonempty α]
    (f : Finset α → Bool) (hmono : MonotoneBool f) (hsd : SelfDualBool f) :
    let I' := zeroComplex f
    let V_I := monoSpan I'
    ∅ ∈ I' ∧
    (1 : BoolAlg α) ∈ V_I ∧
    Module.finrank (ZMod 2) V_I = 2 ^ (Fintype.card α - 1) ∧
    IsCompl V_I (mulSubspace (indicatorFn f) V_I) := by
  intro I' V_I
  refine ⟨empty_mem_zeroComplex hmono hsd, ?_, ?_, ?_⟩
  · rw [← mono_empty]
    exact mono_mem_monoSpan (empty_mem_zeroComplex hmono hsd)
  · rw [finrank_monoSpan, card_zeroComplex hsd]
  · rw [theorem_3_2_1_anf_support_complement f hmono hsd]
    exact isCompl_monoSpan_of_compl I'

end Core

end AC02Frege.Theorem3_1

