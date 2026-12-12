import Mathlib

open scoped BigOperators

namespace AC02Frege.Theorem4_1

abbrev BoolAlg (α : Type*) := Finset α → ZMod 2

/-!
### 1. Single-Block Majority Basis Theory
-/

section SingleBlock

variable {α : Type*} [Fintype α] [DecidableEq α]

def mono (A : Finset α) : BoolAlg α :=
  fun S => if A ⊆ S then 1 else 0

@[simp]
theorem mono_empty : mono (∅ : Finset α) = (1 : BoolAlg α) := by
  funext S
  simp [mono]

lemma finset_prod_apply {ι : Type*} (s : Finset ι) (F : ι → BoolAlg α) (S : Finset α) :
    (∏ i ∈ s, F i) S = ∏ i ∈ s, F i S := by
  classical
  induction s using Finset.induction_on with
  | empty => rfl
  | @insert a t ha ih =>
      rw [Finset.prod_insert ha, Pi.mul_apply, ih, Finset.prod_insert ha]

lemma finset_sum_apply {ι : Type*} (s : Finset ι) (F : ι → BoolAlg α) (S : Finset α) :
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

def lmulMap (h : BoolAlg α) : BoolAlg α →ₗ[ZMod 2] BoolAlg α where
  toFun u := h * u
  map_add' u v := mul_add h u v
  map_smul' c u := by
    simp only [RingHom.id_apply]
    exact mul_smul_comm c h u

@[simp]
lemma lmulMap_apply (h u : BoolAlg α) : lmulMap h u = h * u := rfl

def mulSubspace (h : BoolAlg α) (U : Submodule (ZMod 2) (BoolAlg α)) :
    Submodule (ZMod 2) (BoolAlg α) :=
  U.map (lmulMap h)

def majBool (k : Nat) (S : Finset (Fin (2 * k + 1))) : Bool :=
  decide (k + 1 ≤ S.card)

def majPoly (k : Nat) : BoolAlg (Fin (2 * k + 1)) :=
  fun S => if majBool k S = true then 1 else 0

def lightSets (k : Nat) : Finset (Finset (Fin (2 * k + 1))) :=
  Finset.univ.filter (fun A => A.card ≤ k)

lemma empty_mem_lightSets (k : Nat) : (∅ : Finset (Fin (2 * k + 1))) ∈ lightSets k := by
  simp [lightSets]

theorem card_lightSets (k : Nat) : (lightSets k).card = 2 ^ (2 * k) := by
  set L := lightSets k
  set H := (Finset.univ : Finset (Finset (Fin (2 * k + 1)))).filter (fun A => ¬ A.card ≤ k)
  have hPart : L.card + H.card = 2 ^ (2 * k + 1) := by
    have h := Finset.card_filter_add_card_filter_not
      (s := (Finset.univ : Finset (Finset (Fin (2 * k + 1)))))
      (p := fun A : Finset (Fin (2 * k + 1)) => A.card ≤ k)
    rw [Finset.card_univ, Fintype.card_finset, Fintype.card_fin] at h
    exact h
  have hBij : L.card = H.card := by
    refine Finset.card_bij (fun A _ => Finset.univ \ A) ?_ ?_ ?_
    · intro A hA
      simp only [L, lightSets, H, Finset.mem_filter, Finset.mem_univ, true_and] at hA ⊢
      rw [Finset.card_sdiff_of_subset (Finset.subset_univ A), Finset.card_univ, Fintype.card_fin]
      omega
    · intro A1 _ A2 _ hEq
      have := congrArg (fun S => Finset.univ \ S) hEq
      rwa [Finset.sdiff_sdiff_eq_self (Finset.subset_univ A1),
        Finset.sdiff_sdiff_eq_self (Finset.subset_univ A2)] at this
    · intro B hB
      refine ⟨Finset.univ \ B, ?_, Finset.sdiff_sdiff_eq_self (Finset.subset_univ B)⟩
      simp only [L, lightSets, H, Finset.mem_filter, Finset.mem_univ, true_and] at hB ⊢
      have hle : B.card ≤ 2 * k + 1 := by
        simpa [Fintype.card_fin] using Finset.card_le_univ B
      rw [Finset.card_sdiff_of_subset (Finset.subset_univ B), Finset.card_univ, Fintype.card_fin]
      omega
  rw [pow_succ] at hPart
  omega

lemma lightSets_gram_entry (k : Nat) (B C : {x // x ∈ lightSets k}) :
    (∑ A : {x // x ∈ lightSets k},
      (if A.1 ⊆ B.1 then (1 : ZMod 2) else 0) *
      (if A.1 ⊆ C.1 then (1 : ZMod 2) else 0)) =
    (if B.1 ∩ C.1 = ∅ then (1 : ZMod 2) else 0) := by
  have hsum :
      (∑ A : {x // x ∈ lightSets k},
        (if A.1 ⊆ B.1 then (1 : ZMod 2) else 0) *
        (if A.1 ⊆ C.1 then (1 : ZMod 2) else 0)) =
      ∑ A ∈ lightSets k, (if A ⊆ B.1 ∧ A ⊆ C.1 then (1 : ZMod 2) else 0) := by
    rw [← Finset.sum_attach (lightSets k)
      (fun A => (if A ⊆ B.1 ∧ A ⊆ C.1 then (1 : ZMod 2) else 0))]
    refine Finset.sum_congr rfl fun A _ => ?_
    by_cases h1 : A.1 ⊆ B.1 <;> by_cases h2 : A.1 ⊆ C.1 <;> simp [h1, h2]
  have hFilt : (lightSets k).filter (fun A => A ⊆ B.1 ∧ A ⊆ C.1) = (B.1 ∩ C.1).powerset := by
    ext A
    simp only [lightSets, Finset.mem_filter, Finset.mem_univ, true_and,
      Finset.mem_powerset, Finset.subset_inter_iff]
    refine ⟨fun ⟨_, h1, h2⟩ => ⟨h1, h2⟩, fun ⟨h1, h2⟩ => ⟨?_, h1, h2⟩⟩
    have hBle : B.1.card ≤ k := (Finset.mem_filter.mp B.2).2
    exact le_trans (Finset.card_le_card h1) hBle
  rw [hsum, ← Finset.sum_filter, hFilt]
  simp only [Finset.sum_const, nsmul_eq_mul, mul_one]
  exact powerset_card_zmod2 (B.1 ∩ C.1)

theorem lightSets_subset_eval_injective (k : Nat)
    (v : {B // B ∈ lightSets k} → ZMod 2)
    (hv : ∀ C : {B // B ∈ lightSets k},
      ∑ A : {B // B ∈ lightSets k}, v A * mono A.1 C.1 = 0) :
    v = 0 := by
  funext A
  suffices hInd : ∀ n : Nat, ∀ D : {B // B ∈ lightSets k}, D.1.card = n → v D = 0 from
    hInd A.1.card A rfl
  intro n
  refine Nat.strong_induction_on n ?_
  intro n ih D hCard
  have hEq := hv D
  rw [← Finset.add_sum_erase Finset.univ _ (Finset.mem_univ D)] at hEq
  have hSelf : mono D.1 D.1 = 1 := by simp [mono]
  rw [hSelf, mul_one] at hEq
  have hRest : ∑ x ∈ Finset.univ.erase D, v x * mono x.1 D.1 = 0 := by
    refine Finset.sum_eq_zero fun x hx => ?_
    rw [Finset.mem_erase] at hx
    by_cases hSub : x.1 ⊆ D.1
    · have hne : x.1 ≠ D.1 := fun h => hx.1 (Subtype.ext h)
      have hlt : x.1.card < n := hCard ▸ Finset.card_lt_card (lt_of_le_of_ne hSub hne)
      rw [ih x.1.card hlt x rfl, zero_mul]
    · have h0 : mono x.1 D.1 = 0 := by simp [mono, hSub]
      rw [h0, mul_zero]
  rw [hRest, add_zero] at hEq
  exact hEq

theorem lightSets_superset_eval_injective (k : Nat)
    (v : {B // B ∈ lightSets k} → ZMod 2)
    (hv : ∀ A : {B // B ∈ lightSets k},
      ∑ B : {B // B ∈ lightSets k}, (if A.1 ⊆ B.1 then (1 : ZMod 2) else 0) * v B = 0) :
    v = 0 := by
  funext A
  suffices hInd : ∀ m : Nat, ∀ D : {B // B ∈ lightSets k}, k - D.1.card = m → v D = 0 from
    hInd (k - A.1.card) A rfl
  intro m
  refine Nat.strong_induction_on m ?_
  intro m ih D hCo
  have hEq := hv D
  rw [← Finset.add_sum_erase Finset.univ _ (Finset.mem_univ D)] at hEq
  simp only [Finset.Subset.refl, ↓reduceIte, one_mul] at hEq
  have hRest : ∑ x ∈ Finset.univ.erase D,
      (if D.1 ⊆ x.1 then (1 : ZMod 2) else 0) * v x = 0 := by
    refine Finset.sum_eq_zero fun x hx => ?_
    rw [Finset.mem_erase] at hx
    by_cases hSub : D.1 ⊆ x.1
    · have hne : D.1 ≠ x.1 := fun h => hx.1 (Subtype.ext h.symm)
      have hlt : D.1.card < x.1.card := Finset.card_lt_card (lt_of_le_of_ne hSub hne)
      have hxle : x.1.card ≤ k := (Finset.mem_filter.mp x.2).2
      have hCoLt : k - x.1.card < m := by omega
      rw [ih (k - x.1.card) hCoLt x rfl, mul_zero]
    · rw [if_neg hSub, zero_mul]
  rw [hRest, add_zero] at hEq
  exact hEq

theorem lightSets_disjoint_eval_injective (k : Nat)
    (v : {B // B ∈ lightSets k} → ZMod 2)
    (hv : ∀ C : {B // B ∈ lightSets k},
      ∑ B : {B // B ∈ lightSets k}, v B * mono B.1 (Finset.univ \ C.1) = 0) :
    v = 0 := by
  have hDisjZero : ∀ C : {B // B ∈ lightSets k},
      ∑ B : {B // B ∈ lightSets k}, v B * (if B.1 ∩ C.1 = ∅ then (1 : ZMod 2) else 0) = 0 := by
    intro C
    have hCongr :
        (∑ B : {B // B ∈ lightSets k}, v B * (if B.1 ∩ C.1 = ∅ then (1 : ZMod 2) else 0)) =
        ∑ B : {B // B ∈ lightSets k}, v B * mono B.1 (Finset.univ \ C.1) := by
      refine Finset.sum_congr rfl fun B _ => ?_
      congr 1
      have hDisj : (B.1 ⊆ Finset.univ \ C.1) ↔ B.1 ∩ C.1 = ∅ := by
        rw [Finset.subset_sdiff, and_iff_right (Finset.subset_univ B.1),
          Finset.disjoint_iff_inter_eq_empty]
      by_cases h : B.1 ⊆ Finset.univ \ C.1
      · rw [mono, if_pos h, if_pos (hDisj.mp h)]
      · rw [mono, if_neg h, if_neg (mt hDisj.mpr h)]
    rw [hCongr, hv C]
  let w : {B // B ∈ lightSets k} → ZMod 2 := fun A =>
    ∑ B : {B // B ∈ lightSets k}, (if A.1 ⊆ B.1 then (1 : ZMod 2) else 0) * v B
  have hwZero : w = 0 := by
    refine lightSets_subset_eval_injective k w fun C => ?_
    have hC := hDisjZero C
    have hRewrite :
        (∑ A : {B // B ∈ lightSets k}, w A * mono A.1 C.1) =
        ∑ B : {B // B ∈ lightSets k}, v B * (if B.1 ∩ C.1 = ∅ then (1 : ZMod 2) else 0) := by
      dsimp only [w, mono]
      simp only [Finset.sum_mul]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun B _ => ?_
      rw [← lightSets_gram_entry k B C, Finset.mul_sum]
      refine Finset.sum_congr rfl fun A _ => by ring
    rw [hRewrite, hC]
  exact lightSets_superset_eval_injective k v fun A => congrFun hwZero A

def majSynthMap (k : Nat) :
    (Bool × {A // A ∈ lightSets k} → ZMod 2) →ₗ[ZMod 2] BoolAlg (Fin (2 * k + 1)) where
  toFun c := ∑ p : Bool × {A // A ∈ lightSets k},
    c p • (if p.1 then majPoly k * mono p.2.1 else mono p.2.1)
  map_add' c₁ c₂ := by
    simp only [Pi.add_apply, add_smul, Finset.sum_add_distrib]
  map_smul' a c := by
    simp only [RingHom.id_apply, Pi.smul_apply, smul_eq_mul, Finset.smul_sum]
    refine Finset.sum_congr rfl fun p _ => mul_smul a (c p) _

@[simp]
lemma majSynthMap_apply (k : Nat) (c : Bool × {A // A ∈ lightSets k} → ZMod 2) :
    majSynthMap k c =
      ∑ p : Bool × {A // A ∈ lightSets k},
        c p • (if p.1 then majPoly k * mono p.2.1 else mono p.2.1) := rfl

lemma majSynthMap_eval (k : Nat) (c : Bool × {A // A ∈ lightSets k} → ZMod 2)
    (S : Finset (Fin (2 * k + 1))) :
    majSynthMap k c S =
      (∑ A : {A // A ∈ lightSets k}, c (true, A) * (majPoly k S * mono A.1 S)) +
      (∑ A : {A // A ∈ lightSets k}, c (false, A) * mono A.1 S) := by
  rw [majSynthMap_apply, finset_sum_apply]
  rw [Fintype.sum_prod_type, Fintype.sum_bool]
  congr 1 <;> refine Finset.sum_congr rfl fun A _ => rfl

theorem majSynthMap_injective (k : Nat) : Function.Injective (majSynthMap k) := by
  rw [← LinearMap.ker_eq_bot, Submodule.eq_bot_iff]
  intro c hc
  rw [LinearMap.mem_ker] at hc
  have hFalse : (fun A : {A // A ∈ lightSets k} => c (false, A)) = 0 := by
    refine lightSets_subset_eval_injective k _ fun C => ?_
    have hEval : majSynthMap k c C.1 = 0 := by rw [hc]; rfl
    rw [majSynthMap_eval] at hEval
    have hle : C.1.card ≤ k := (Finset.mem_filter.mp C.2).2
    have hMaj0 : majPoly k C.1 = 0 := by
      have hB : majBool k C.1 = false := by
        rw [majBool]
        exact decide_eq_false (by omega)
      simp [majPoly, hB]
    have hLeft0 : (∑ A : {A // A ∈ lightSets k}, c (true, A) * (majPoly k C.1 * mono A.1 C.1)) = 0 := by
      refine Finset.sum_eq_zero fun A _ => by rw [hMaj0, zero_mul, mul_zero]
    rw [hLeft0, zero_add] at hEval
    exact hEval
  have hTrue : (fun A : {A // A ∈ lightSets k} => c (true, A)) = 0 := by
    refine lightSets_disjoint_eval_injective k _ fun C => ?_
    have hEval : majSynthMap k c (Finset.univ \ C.1) = 0 := by rw [hc]; rfl
    rw [majSynthMap_eval] at hEval
    have hle : C.1.card ≤ k := (Finset.mem_filter.mp C.2).2
    have hCardCompl : (Finset.univ \ C.1).card = 2 * k + 1 - C.1.card := by
      rw [Finset.card_sdiff_of_subset (Finset.subset_univ C.1), Finset.card_univ, Fintype.card_fin]
    have hMaj1 : majPoly k (Finset.univ \ C.1) = 1 := by
      have hB : majBool k (Finset.univ \ C.1) = true := by
        rw [majBool]
        exact decide_eq_true (by omega)
      simp [majPoly, hB]
    have hRight0 : (∑ A : {A // A ∈ lightSets k},
        c (false, A) * mono A.1 (Finset.univ \ C.1)) = 0 := by
      refine Finset.sum_eq_zero fun A _ => by simp [Pi.zero_apply, congrFun hFalse A]
    rw [hRight0, add_zero] at hEval
    have hLeftSimp :
        (∑ A : {A // A ∈ lightSets k},
          c (true, A) * (majPoly k (Finset.univ \ C.1) * mono A.1 (Finset.univ \ C.1))) =
        ∑ A : {A // A ∈ lightSets k}, c (true, A) * mono A.1 (Finset.univ \ C.1) := by
      refine Finset.sum_congr rfl fun A _ => by rw [hMaj1, one_mul]
    rw [← hLeftSimp]
    exact hEval
  funext ⟨b, A⟩
  cases b
  · exact congrFun hFalse A
  · exact congrFun hTrue A

theorem majSynthMap_bijective (k : Nat) : Function.Bijective (majSynthMap k) := by
  have hInj := majSynthMap_injective k
  have hCardEq : Fintype.card (Bool × {A // A ∈ lightSets k} → ZMod 2) =
      Fintype.card (BoolAlg (Fin (2 * k + 1))) := by
    simp only [BoolAlg, Fintype.card_pi, Finset.prod_const, Finset.card_univ,
      ZMod.card, Fintype.card_prod, Fintype.card_bool, Fintype.card_coe,
      card_lightSets, Fintype.card_finset, Fintype.card_fin]
    rw [pow_succ, Nat.mul_comm (2 ^ (2 * k)) 2]
  exact ⟨hInj, (Fintype.bijective_iff_injective_and_card (majSynthMap k)).mpr ⟨hInj, hCardEq⟩ |>.2⟩

noncomputable def majSynthEquiv (k : Nat) :
    (Bool × {A // A ∈ lightSets k} → ZMod 2) ≃ₗ[ZMod 2] BoolAlg (Fin (2 * k + 1)) :=
  LinearEquiv.ofBijective (majSynthMap k) (majSynthMap_bijective k)

end SingleBlock

/-!
### 2. Full Two-Stage Iterated Tensor Light Basis `U_iter` (Theorem 4.1(1)–(2))
-/

section IteratedBasis

abbrev BlockVar (k₁ k₂ : Nat) := Fin (2 * k₁ + 1) × Fin (2 * k₂ + 1)

def subSlice {k₁ k₂ : Nat} (S : Finset (BlockVar k₁ k₂)) (a : Fin (2 * k₁ + 1)) :
    Finset (Fin (2 * k₂ + 1)) :=
  Finset.univ.filter (fun b => (a, b) ∈ S)

def innerMaj (k₁ k₂ : Nat) (a : Fin (2 * k₁ + 1)) : BoolAlg (BlockVar k₁ k₂) :=
  fun S => majPoly k₂ (subSlice S a)

def twoStageMaj (k₁ k₂ : Nat) : BoolAlg (BlockVar k₁ k₂) :=
  fun S => majPoly k₁ (Finset.univ.filter (fun a => majBool k₂ (subSlice S a) = true))

def liftSubBlock {k₁ k₂ : Nat} (a : Fin (2 * k₁ + 1)) (g : BoolAlg (Fin (2 * k₂ + 1))) :
    BoolAlg (BlockVar k₁ k₂) :=
  fun S => g (subSlice S a)

abbrev UiterIdx (k₁ k₂ : Nat) :=
  {T // T ∈ lightSets k₁} × (Fin (2 * k₁ + 1) → {B // B ∈ lightSets k₂})

def uIterVec {k₁ k₂ : Nat} (idx : UiterIdx k₁ k₂) : BoolAlg (BlockVar k₁ k₂) :=
  (∏ a ∈ idx.1.1, innerMaj k₁ k₂ a) *
    (∏ a : Fin (2 * k₁ + 1), liftSubBlock a (mono (idx.2 a).1))

/-- **Definition (4.1):** The Iterated Tensor Light Basis `U_iter ⊆ ℬ_{m₁ m₂}`. -/
def U_iter (k₁ k₂ : Nat) : Submodule (ZMod 2) (BoolAlg (BlockVar k₁ k₂)) :=
  Submodule.span (ZMod 2) (Set.range (uIterVec (k₁ := k₁) (k₂ := k₂)))

def fullIterVec {k₁ k₂ : Nat} (p : Bool × UiterIdx k₁ k₂) : BoolAlg (BlockVar k₁ k₂) :=
  if p.1 then twoStageMaj k₁ k₂ * uIterVec p.2 else uIterVec p.2

def assembleSlices {k₁ k₂ : Nat}
    (F : Fin (2 * k₁ + 1) → Finset (Fin (2 * k₂ + 1))) : Finset (BlockVar k₁ k₂) :=
  Finset.univ.filter (fun q => q.2 ∈ F q.1)

@[simp]
lemma subSlice_assembleSlices {k₁ k₂ : Nat}
    (F : Fin (2 * k₁ + 1) → Finset (Fin (2 * k₂ + 1))) (a : Fin (2 * k₁ + 1)) :
    subSlice (assembleSlices F) a = F a := by
  ext b
  simp [subSlice, assembleSlices]

lemma card_UiterIdx (k₁ k₂ : Nat) :
    Fintype.card (UiterIdx k₁ k₂) = 2 ^ ((2 * k₁ + 1) * (2 * k₂ + 1) - 1) := by
  rw [Fintype.card_prod, Fintype.card_pi, Fintype.card_coe, card_lightSets]
  simp only [Fintype.card_coe, card_lightSets, Finset.prod_const, Finset.card_univ,
    Fintype.card_fin]
  rw [← pow_mul, ← pow_add]
  have hExp : 2 * k₁ + 2 * k₂ * (2 * k₁ + 1) = (2 * k₁ + 1) * (2 * k₂ + 1) - 1 := by
    apply Nat.eq_sub_of_add_eq
    ring
  rw [hExp]

lemma fullIterVec_eval_factor {k₁ k₂ : Nat} (p : Bool × UiterIdx k₁ k₂)
    (S : Finset (BlockVar k₁ k₂)) :
    let T_act : Finset (Fin (2 * k₁ + 1)) :=
      Finset.univ.filter (fun a => majBool k₂ (subSlice S a) = true)
    fullIterVec p S =
      ((if p.1 then majPoly k₁ * mono p.2.1.1 else mono p.2.1.1) T_act) *
      (∏ a : Fin (2 * k₁ + 1), mono (p.2.2 a).1 (subSlice S a)) := by
  intro T_act
  have hInnerProd : (∏ a ∈ p.2.1.1, innerMaj k₁ k₂ a) S = mono p.2.1.1 T_act := by
    rw [finset_prod_apply]
    by_cases hSub : p.2.1.1 ⊆ T_act
    · rw [mono, if_pos hSub]
      refine Finset.prod_eq_one fun a ha => ?_
      have haAct := hSub ha
      simp only [T_act, Finset.mem_filter, Finset.mem_univ, true_and] at haAct
      simp [innerMaj, majPoly, haAct]
    · rw [mono, if_neg hSub]
      obtain ⟨a₀, ha₀In, ha₀Not⟩ := Finset.not_subset.mp hSub
      refine Finset.prod_eq_zero ha₀In ?_
      simp only [T_act, Finset.mem_filter, Finset.mem_univ, true_and,
        Bool.not_eq_true] at ha₀Not
      simp [innerMaj, majPoly, ha₀Not]
  have hOuterProd :
      (∏ a : Fin (2 * k₁ + 1), liftSubBlock a (mono (p.2.2 a).1)) S =
        ∏ a : Fin (2 * k₁ + 1), mono (p.2.2 a).1 (subSlice S a) := by
    rw [finset_prod_apply]
    rfl
  have hTwo : twoStageMaj k₁ k₂ S = majPoly k₁ T_act := rfl
  cases hb : p.1
  · dsimp only [fullIterVec]
    rw [if_neg (by simp [hb])]
    dsimp only [uIterVec]
    rw [Pi.mul_apply, hInnerProd, hOuterProd]
    rfl
  · dsimp only [fullIterVec]
    rw [if_pos hb]
    dsimp only [uIterVec]
    rw [Pi.mul_apply, Pi.mul_apply, hTwo, hInnerProd, hOuterProd]
    simp only [↓reduceIte, Pi.mul_apply]
    ring

lemma tensor_product_injective {m k₂ : Nat}
    (M : Fin m → {B // B ∈ lightSets k₂} → {B // B ∈ lightSets k₂} → ZMod 2)
    (hMinj : ∀ (a : Fin m) (v : {B // B ∈ lightSets k₂} → ZMod 2),
      (∀ C, ∑ A, v A * M a A C = 0) → v = 0)
    (W : (Fin m → {B // B ∈ lightSets k₂}) → ZMod 2)
    (hW : ∀ C_tup : Fin m → {B // B ∈ lightSets k₂},
      ∑ A_tup : Fin m → {B // B ∈ lightSets k₂},
        W A_tup * (∏ a : Fin m, M a (A_tup a) (C_tup a)) = 0) :
    W = 0 := by
  let kernelAt (r : Nat) (A_tup C_tup : Fin m → {B // B ∈ lightSets k₂}) : ZMod 2 :=
    ∏ a : Fin m, if a.1 < r then M a (A_tup a) (C_tup a) else if A_tup a = C_tup a then 1 else 0
  have hStep : ∀ r ≤ m, ∀ C_tup, ∑ A_tup, W A_tup * kernelAt (m - r) A_tup C_tup = 0 := by
    intro r
    induction r with
    | zero =>
        intro _ C_tup
        rw [Nat.sub_zero, ← hW C_tup]
        refine Finset.sum_congr rfl fun A_tup _ => ?_
        congr 1
        refine Finset.prod_congr rfl fun a _ => if_pos a.2
    | succ r ih =>
        intro hr C_tup
        have hr_lt : m - (r + 1) < m := by omega
        let a₀ : Fin m := ⟨m - (r + 1), hr_lt⟩
        have hPrev : ∀ C₀ : {B // B ∈ lightSets k₂},
            ∑ A_tup, W A_tup * kernelAt (m - r) A_tup (Function.update C_tup a₀ C₀) = 0 :=
          fun C₀ => ih (by omega) (Function.update C_tup a₀ C₀)
        let tailProd (A_tup : Fin m → {B // B ∈ lightSets k₂}) : ZMod 2 :=
          ∏ a ∈ Finset.univ.erase a₀,
            if a.1 < m - (r + 1) then M a (A_tup a) (C_tup a)
            else if A_tup a = C_tup a then 1 else 0
        let v_a₀ (A₀ : {B // B ∈ lightSets k₂}) : ZMod 2 :=
          ∑ A_tup ∈ Finset.univ.filter (fun f => f a₀ = A₀), W A_tup * tailProd A_tup
        have hKernelSplit : ∀ (A_tup : Fin m → {B // B ∈ lightSets k₂})
            (C₀ : {B // B ∈ lightSets k₂}),
            kernelAt (m - r) A_tup (Function.update C_tup a₀ C₀) =
              tailProd A_tup * M a₀ (A_tup a₀) C₀ := by
          intro A_tup C₀
          dsimp only [kernelAt, tailProd]
          rw [← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ a₀), mul_comm]
          congr 1
          · refine Finset.prod_congr rfl fun a ha => ?_
            have hne : a ≠ a₀ := (Finset.mem_erase.mp ha).1
            have hiff : (a.1 < m - r) ↔ (a.1 < m - (r + 1)) := by
              have hneVal : a.1 ≠ m - (r + 1) := fun h => hne (Fin.ext h)
              omega
            rw [Function.update_of_ne hne]
            by_cases hlt_a : a.1 < m - (r + 1)
            · rw [if_pos (hiff.mpr hlt_a), if_pos hlt_a]
            · rw [if_neg (mt hiff.mp hlt_a), if_neg hlt_a]
          · have ha₀_lt : a₀.1 < m - r := by dsimp [a₀]; omega
            rw [if_pos ha₀_lt, Function.update_self]
        have hRewrite : ∀ C₀,
            (∑ A₀, v_a₀ A₀ * M a₀ A₀ C₀) =
            ∑ A_tup, W A_tup * kernelAt (m - r) A_tup (Function.update C_tup a₀ C₀) := by
          intro C₀
          have hSumFib := Finset.sum_fiberwise_of_maps_to
            (s := (Finset.univ : Finset (Fin m → {B // B ∈ lightSets k₂})))
            (t := (Finset.univ : Finset {B // B ∈ lightSets k₂}))
            (g := fun A_tup => A_tup a₀)
            (f := fun A_tup => (W A_tup * tailProd A_tup) * M a₀ (A_tup a₀) C₀)
            (fun _ _ => Finset.mem_univ _)
          calc
            (∑ A₀, v_a₀ A₀ * M a₀ A₀ C₀)
                = ∑ A₀ ∈ Finset.univ,
                    ∑ A_tup ∈ Finset.univ.filter (fun f => f a₀ = A₀),
                      (W A_tup * tailProd A_tup) * M a₀ (A_tup a₀) C₀ := by
                  refine Finset.sum_congr rfl fun A₀ _ => ?_
                  dsimp only [v_a₀]
                  rw [Finset.sum_mul]
                  refine Finset.sum_congr rfl fun A_tup hAf => ?_
                  have hEqA : A_tup a₀ = A₀ := (Finset.mem_filter.mp hAf).2
                  rw [hEqA]
            _ = ∑ A_tup ∈ Finset.univ, (W A_tup * tailProd A_tup) * M a₀ (A_tup a₀) C₀ := hSumFib
            _ = ∑ A_tup, W A_tup * kernelAt (m - r) A_tup (Function.update C_tup a₀ C₀) := by
                  refine Finset.sum_congr rfl fun A_tup _ => ?_
                  rw [mul_assoc, hKernelSplit A_tup C₀]
        have hvZero : v_a₀ = 0 := hMinj a₀ v_a₀ fun C₀ => (hRewrite C₀).trans (hPrev C₀)
        have hvAt : v_a₀ (C_tup a₀) = 0 := congrFun hvZero (C_tup a₀)
        rw [← hvAt]
        dsimp only [v_a₀]
        rw [← Finset.sum_subset (Finset.subset_univ
          (Finset.univ.filter (fun f : Fin m → _ => f a₀ = C_tup a₀)))]
        · refine Finset.sum_congr rfl fun A_tup hAf => ?_
          have hEqA : A_tup a₀ = C_tup a₀ := (Finset.mem_filter.mp hAf).2
          congr 1
          dsimp only [kernelAt, tailProd]
          rw [← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ a₀)]
          have ha₀_nlt : ¬ (a₀.1 < m - (r + 1)) := Nat.lt_irrefl _
          rw [if_neg ha₀_nlt, if_pos hEqA, one_mul]
        · intro A_tup _ hNot
          have hNeA : A_tup a₀ ≠ C_tup a₀ := by
            intro hEq
            exact hNot (Finset.mem_filter.mpr ⟨Finset.mem_univ _, hEq⟩)
          have hK0 : kernelAt (m - (r + 1)) A_tup C_tup = 0 := by
            dsimp only [kernelAt]
            refine Finset.prod_eq_zero (Finset.mem_univ a₀) ?_
            have ha₀_nlt : ¬ (a₀.1 < m - (r + 1)) := Nat.lt_irrefl _
            rw [if_neg ha₀_nlt, if_neg hNeA]
          rw [hK0, mul_zero]
  funext C_tup
  have hAtZero := hStep m (le_refl m) C_tup
  rw [Nat.sub_self, ← Finset.add_sum_erase Finset.univ _ (Finset.mem_univ C_tup)] at hAtZero
  have hSelf : kernelAt 0 C_tup C_tup = 1 := Finset.prod_eq_one fun a _ => by simp
  have hOther : ∑ A_tup ∈ Finset.univ.erase C_tup, W A_tup * kernelAt 0 A_tup C_tup = 0 := by
    refine Finset.sum_eq_zero fun A_tup hA => ?_
    rw [Finset.mem_erase] at hA
    obtain ⟨a₁, ha₁⟩ : ∃ a, A_tup a ≠ C_tup a := Function.ne_iff.mp hA.1
    have hK0 : kernelAt 0 A_tup C_tup = 0 :=
      Finset.prod_eq_zero (Finset.mem_univ a₁) (by simp [ha₁])
    rw [hK0, mul_zero]
  rw [hSelf, mul_one, hOther, add_zero] at hAtZero
  exact hAtZero

def fullIterSynthMap (k₁ k₂ : Nat) :
    (Bool × UiterIdx k₁ k₂ → ZMod 2) →ₗ[ZMod 2] BoolAlg (BlockVar k₁ k₂) where
  toFun c := ∑ p : Bool × UiterIdx k₁ k₂, c p • fullIterVec p
  map_add' c₁ c₂ := by
    simp only [Pi.add_apply, add_smul, Finset.sum_add_distrib]
  map_smul' a c := by
    simp only [RingHom.id_apply, Pi.smul_apply, smul_eq_mul, Finset.smul_sum]
    refine Finset.sum_congr rfl fun p _ => mul_smul a (c p) _

@[simp]
lemma fullIterSynthMap_apply (k₁ k₂ : Nat) (c : Bool × UiterIdx k₁ k₂ → ZMod 2) :
    fullIterSynthMap k₁ k₂ c = ∑ p : Bool × UiterIdx k₁ k₂, c p • fullIterVec p := rfl

theorem fullIterSynthMap_injective (k₁ k₂ : Nat) :
    Function.Injective (fullIterSynthMap k₁ k₂) := by
  rw [← LinearMap.ker_eq_bot, Submodule.eq_bot_iff]
  intro c hc
  rw [LinearMap.mem_ker] at hc
  have hFixedOuter : ∀ (T_act : Finset (Fin (2 * k₁ + 1)))
      (A_tup : Fin (2 * k₁ + 1) → {B // B ∈ lightSets k₂}),
      (∑ q : Bool × {T // T ∈ lightSets k₁},
        c (q.1, (q.2, A_tup)) *
          ((if q.1 then majPoly k₁ * mono q.2.1 else mono q.2.1) T_act)) = 0 := by
    intro T_act
    let M (a : Fin (2 * k₁ + 1)) (A C : {B // B ∈ lightSets k₂}) : ZMod 2 :=
      mono A.1 (if a ∈ T_act then Finset.univ \ C.1 else C.1)
    have hMinj : ∀ (a : Fin (2 * k₁ + 1)) (v : {B // B ∈ lightSets k₂} → ZMod 2),
        (∀ C, ∑ A, v A * M a A C = 0) → v = 0 := by
      intro a v hv
      by_cases ha : a ∈ T_act
      · refine lightSets_disjoint_eval_injective k₂ v fun C => ?_
        simpa [M, ha] using hv C
      · refine lightSets_subset_eval_injective k₂ v fun C => ?_
        simpa [M, ha] using hv C
    let W (A_tup : Fin (2 * k₁ + 1) → {B // B ∈ lightSets k₂}) : ZMod 2 :=
      ∑ q : Bool × {T // T ∈ lightSets k₁},
        c (q.1, (q.2, A_tup)) *
          ((if q.1 then majPoly k₁ * mono q.2.1 else mono q.2.1) T_act)
    have hWZero : W = 0 := by
      refine tensor_product_injective M hMinj W fun C_tup => ?_
      let F : Fin (2 * k₁ + 1) → Finset (Fin (2 * k₂ + 1)) :=
        fun a => if a ∈ T_act then Finset.univ \ (C_tup a).1 else (C_tup a).1
      let S := assembleSlices F
      have hActEq : Finset.univ.filter (fun a => majBool k₂ (subSlice S a) = true) = T_act := by
        ext a
        simp only [Finset.mem_filter, Finset.mem_univ, true_and, subSlice_assembleSlices]
        have hCle : (C_tup a).1.card ≤ k₂ := (Finset.mem_filter.mp (C_tup a).2).2
        by_cases ha : a ∈ T_act
        · have hSliceEq : subSlice S a = Finset.univ \ (C_tup a).1 := by
            dsimp [S, F]
            rw [subSlice_assembleSlices, if_pos ha]
          have hCard : (subSlice S a).card = 2 * k₂ + 1 - (C_tup a).1.card := by
            rw [hSliceEq, Finset.card_sdiff_of_subset (Finset.subset_univ _),
              Finset.card_univ, Fintype.card_fin]
          have hTrue : majBool k₂ (subSlice S a) = true := by
            rw [majBool]
            exact decide_eq_true (by omega)
          simp [ha, hTrue]
        · have hSliceEq : subSlice S a = (C_tup a).1 := by
            dsimp [S, F]
            rw [subSlice_assembleSlices, if_neg ha]
          have hFalse : majBool k₂ (subSlice S a) = false := by
            rw [majBool, hSliceEq]
            exact decide_eq_false (by omega)
          simp [ha, hFalse]
      have hEval : fullIterSynthMap k₁ k₂ c S = 0 := by rw [hc]; rfl
      rw [fullIterSynthMap_apply, finset_sum_apply] at hEval
      have hEvalMul : (∑ p : Bool × UiterIdx k₁ k₂, c p * fullIterVec p S) = 0 := hEval
      rw [← hEvalMul]
      calc
        ∑ A_tup, W A_tup * ∏ a, M a (A_tup a) (C_tup a)
            = ∑ A_tup, ∑ q : Bool × {T // T ∈ lightSets k₁},
                c (q.1, (q.2, A_tup)) *
                (((if q.1 then majPoly k₁ * mono q.2.1 else mono q.2.1) T_act) *
                  ∏ a, mono (A_tup a).1 (subSlice S a)) := by
              refine Finset.sum_congr rfl fun A_tup _ => ?_
              dsimp only [W]
              rw [Finset.sum_mul]
              refine Finset.sum_congr rfl fun q _ => ?_
              rw [mul_assoc]
              congr 2
              refine Finset.prod_congr rfl fun a _ => ?_
              simp [M, S, F]
        _ = ∑ p : Bool × UiterIdx k₁ k₂, c p * fullIterVec p S := by
              have hLhsSplit :
                  (∑ A_tup : (Fin (2 * k₁ + 1) → {B // B ∈ lightSets k₂}),
                    ∑ q : Bool × {T // T ∈ lightSets k₁},
                      c (q.1, (q.2, A_tup)) *
                      (((if q.1 then majPoly k₁ * mono q.2.1 else mono q.2.1) T_act) *
                        ∏ a, mono (A_tup a).1 (subSlice S a))) =
                  ∑ A_tup, ∑ b : Bool, ∑ T : {T // T ∈ lightSets k₁},
                    c (b, (T, A_tup)) *
                    (((if b then majPoly k₁ * mono T.1 else mono T.1) T_act) *
                      ∏ a, mono (A_tup a).1 (subSlice S a)) :=
                Finset.sum_congr rfl fun A_tup _ =>
                  Fintype.sum_prod_type (fun q : Bool × {T // T ∈ lightSets k₁} =>
                    c (q.1, (q.2, A_tup)) *
                      (((if q.1 then majPoly k₁ * mono q.2.1 else mono q.2.1) T_act) *
                        ∏ a, mono (A_tup a).1 (subSlice S a)))
              have hRhsSplit1 :
                  (∑ p : Bool × UiterIdx k₁ k₂, c p * fullIterVec p S) =
                  ∑ b : Bool, ∑ idx : UiterIdx k₁ k₂, c (b, idx) * fullIterVec (b, idx) S :=
                Fintype.sum_prod_type (fun p : Bool × UiterIdx k₁ k₂ => c p * fullIterVec p S)
              have hRhsSplit2 :
                  (∑ b : Bool, ∑ idx : UiterIdx k₁ k₂, c (b, idx) * fullIterVec (b, idx) S) =
                  ∑ b : Bool, ∑ T : {T // T ∈ lightSets k₁},
                    ∑ A_tup : (Fin (2 * k₁ + 1) → {B // B ∈ lightSets k₂}),
                      c (b, (T, A_tup)) * fullIterVec (b, (T, A_tup)) S :=
                Finset.sum_congr rfl fun b _ =>
                  Fintype.sum_prod_type (fun idx : UiterIdx k₁ k₂ =>
                    c (b, idx) * fullIterVec (b, idx) S)
              rw [hLhsSplit, hRhsSplit1, hRhsSplit2, Finset.sum_comm]
              refine Finset.sum_congr rfl fun b _ => ?_
              rw [Finset.sum_comm]
              refine Finset.sum_congr rfl fun T _ => ?_
              refine Finset.sum_congr rfl fun A_tup _ => ?_
              have hFac := fullIterVec_eval_factor (b, (T, A_tup)) S
              dsimp only at hFac
              rw [hActEq] at hFac
              rw [hFac]
    exact congrFun hWZero
  funext ⟨b, ⟨T, A_tup⟩⟩
  let c_slice : Bool × {T // T ∈ lightSets k₁} → ZMod 2 := fun q => c (q.1, (q.2, A_tup))
  have hSliceMapZero : majSynthMap k₁ c_slice = 0 := by
    funext T_act
    rw [majSynthMap_apply, finset_sum_apply]
    exact hFixedOuter T_act A_tup
  have hcSlice0 : c_slice = 0 :=
    majSynthMap_injective k₁ (by rw [hSliceMapZero, map_zero])
  exact congrFun hcSlice0 (b, T)

theorem fullIterSynthMap_bijective (k₁ k₂ : Nat) :
    Function.Bijective (fullIterSynthMap k₁ k₂) := by
  have hInj := fullIterSynthMap_injective k₁ k₂
  have hCardDom : Fintype.card (Bool × UiterIdx k₁ k₂ → ZMod 2) =
      2 ^ (2 * 2 ^ ((2 * k₁ + 1) * (2 * k₂ + 1) - 1)) := by
    rw [Fintype.card_pi, Finset.prod_const, Finset.card_univ, ZMod.card,
      Fintype.card_prod, Fintype.card_bool, card_UiterIdx]
  have hCardCod : Fintype.card (BoolAlg (BlockVar k₁ k₂)) =
      2 ^ (2 ^ ((2 * k₁ + 1) * (2 * k₂ + 1))) := by
    change Fintype.card (Finset (BlockVar k₁ k₂) → ZMod 2) =
      2 ^ (2 ^ ((2 * k₁ + 1) * (2 * k₂ + 1)))
    rw [Fintype.card_pi, Finset.prod_const, Finset.card_univ, ZMod.card,
      Fintype.card_finset, Fintype.card_prod, Fintype.card_fin, Fintype.card_fin]
  have hInnerExp :
      2 * 2 ^ ((2 * k₁ + 1) * (2 * k₂ + 1) - 1) = 2 ^ ((2 * k₁ + 1) * (2 * k₂ + 1)) := by
    have hPos : 1 ≤ (2 * k₁ + 1) * (2 * k₂ + 1) := Nat.mul_pos (by omega) (by omega)
    calc
      2 * 2 ^ ((2 * k₁ + 1) * (2 * k₂ + 1) - 1)
          = 2 ^ ((2 * k₁ + 1) * (2 * k₂ + 1) - 1) * 2 := Nat.mul_comm _ _
      _ = 2 ^ (((2 * k₁ + 1) * (2 * k₂ + 1) - 1) + 1) := (pow_succ _ _).symm
      _ = 2 ^ ((2 * k₁ + 1) * (2 * k₂ + 1)) := by rw [Nat.sub_add_cancel hPos]
  have hCardEq : Fintype.card (Bool × UiterIdx k₁ k₂ → ZMod 2) =
      Fintype.card (BoolAlg (BlockVar k₁ k₂)) := by
    rw [hCardDom, hCardCod, hInnerExp]
  exact ⟨hInj, (Fintype.bijective_iff_injective_and_card (fullIterSynthMap k₁ k₂)).mpr
    ⟨hInj, hCardEq⟩ |>.2⟩

def uIterMap (k₁ k₂ : Nat) :
    (UiterIdx k₁ k₂ → ZMod 2) →ₗ[ZMod 2] U_iter k₁ k₂ where
  toFun c := ⟨∑ idx : UiterIdx k₁ k₂, c idx • uIterVec idx,
    Submodule.sum_mem _ fun idx _ => Submodule.smul_mem _ _ (Submodule.subset_span ⟨idx, rfl⟩)⟩
  map_add' c₁ c₂ := Subtype.ext <| by
    simp only [Submodule.coe_add, Pi.add_apply, add_smul, Finset.sum_add_distrib]
  map_smul' a c := Subtype.ext <| by
    simp only [RingHom.id_apply, SetLike.val_smul, Pi.smul_apply, smul_eq_mul, Finset.smul_sum]
    refine Finset.sum_congr rfl fun idx _ => mul_smul a (c idx) _

@[simp]
lemma uIterMap_coe_apply (k₁ k₂ : Nat) (c : UiterIdx k₁ k₂ → ZMod 2) :
    ((uIterMap k₁ k₂ c : U_iter k₁ k₂) : BoolAlg (BlockVar k₁ k₂)) =
      ∑ idx : UiterIdx k₁ k₂, c idx • uIterVec idx := rfl

theorem uIterMap_bijective (k₁ k₂ : Nat) : Function.Bijective (uIterMap k₁ k₂) := by
  have hfInj : Function.Injective (uIterMap k₁ k₂) := by
    rw [← LinearMap.ker_eq_bot, Submodule.eq_bot_iff]
    intro c hc
    rw [LinearMap.mem_ker] at hc
    have hcVal : ∑ idx : UiterIdx k₁ k₂, c idx • uIterVec idx = 0 :=
      congrArg Subtype.val hc
    let cFull : Bool × UiterIdx k₁ k₂ → ZMod 2 := fun p => if p.1 then 0 else c p.2
    have hFullZero : fullIterSynthMap k₁ k₂ cFull = 0 := by
      rw [fullIterSynthMap_apply, Fintype.sum_prod_type, Fintype.sum_bool]
      simp only [cFull, ↓reduceIte, Bool.false_eq_true, zero_smul, Finset.sum_const_zero,
        zero_add, fullIterVec]
      exact hcVal
    have hcFullZero : cFull = 0 :=
      fullIterSynthMap_injective k₁ k₂ (by rw [hFullZero, map_zero])
    funext idx
    exact congrFun hcFullZero (false, idx)
  have hfSurj : Function.Surjective (uIterMap k₁ k₂) := by
    rintro ⟨g, hg⟩
    have hRangeEq :
        (LinearMap.range ((U_iter k₁ k₂).subtype.comp (uIterMap k₁ k₂)) :
          Submodule (ZMod 2) (BoolAlg (BlockVar k₁ k₂))) = U_iter k₁ k₂ := by
      apply le_antisymm
      · rintro _ ⟨c, rfl⟩
        exact (uIterMap k₁ k₂ c).2
      · unfold U_iter
        rw [Submodule.span_le]
        rintro _ ⟨idx₀, rfl⟩
        refine ⟨fun idx => if idx = idx₀ then 1 else 0, ?_⟩
        change ∑ idx : UiterIdx k₁ k₂, (if idx = idx₀ then (1 : ZMod 2) else 0) • uIterVec idx =
          uIterVec idx₀
        rw [← Finset.add_sum_erase Finset.univ _ (Finset.mem_univ idx₀)]
        simp only [↓reduceIte, one_smul]
        have hRest : ∑ x ∈ Finset.univ.erase idx₀,
            (if x = idx₀ then (1 : ZMod 2) else 0) • uIterVec x = 0 :=
          Finset.sum_eq_zero fun x hx => by simp [(Finset.mem_erase.mp hx).1]
        rw [hRest, add_zero]
    have hgIn : g ∈ LinearMap.range ((U_iter k₁ k₂).subtype.comp (uIterMap k₁ k₂)) := by
      rw [hRangeEq]
      exact hg
    rcases hgIn with ⟨c, hcEq⟩
    exact ⟨c, Subtype.ext hcEq⟩
  exact ⟨hfInj, hfSurj⟩

noncomputable def uIterEquiv (k₁ k₂ : Nat) :
    (UiterIdx k₁ k₂ → ZMod 2) ≃ₗ[ZMod 2] U_iter k₁ k₂ :=
  LinearEquiv.ofBijective (uIterMap k₁ k₂) (uIterMap_bijective k₁ k₂)

lemma uIterEquiv_symm_sum {k₁ k₂ : Nat} {w : BoolAlg (BlockVar k₁ k₂)}
    (hw : w ∈ U_iter k₁ k₂) :
    (∑ idx : UiterIdx k₁ k₂, (uIterEquiv k₁ k₂).symm ⟨w, hw⟩ idx • uIterVec idx) = w := by
  have h1 : uIterEquiv k₁ k₂ ((uIterEquiv k₁ k₂).symm ⟨w, hw⟩) = ⟨w, hw⟩ :=
    (uIterEquiv k₁ k₂).apply_symm_apply ⟨w, hw⟩
  have h2 : (uIterMap k₁ k₂ ((uIterEquiv k₁ k₂).symm ⟨w, hw⟩)).1 = w :=
    congrArg Subtype.val h1
  exact h2

/-- **Theorem 4.1(1) [Full Strength]:**
    For all `k₁, k₂ : Nat`, `1 ∈ U_iter k₁ k₂`,
    `dim_{𝔽₂}(U_iter k₁ k₂) = 2^{(2k₁+1)(2k₂+1) - 1}`, and
    `BoolAlg (BlockVar k₁ k₂) = U_iter k₁ k₂ ⊕ (twoStageMaj k₁ k₂ • U_iter k₁ k₂)`. -/
theorem theorem_4_1_1_iterated_tensor_h_basis (k₁ k₂ : Nat) :
    let h_l := twoStageMaj k₁ k₂
    let U := U_iter k₁ k₂
    (1 : BoolAlg (BlockVar k₁ k₂)) ∈ U ∧
    Module.finrank (ZMod 2) U = 2 ^ ((2 * k₁ + 1) * (2 * k₂ + 1) - 1) ∧
    IsCompl U (mulSubspace h_l U) := by
  intro h_l U
  have hOne : (1 : BoolAlg (BlockVar k₁ k₂)) ∈ U := by
    let idx0 : UiterIdx k₁ k₂ :=
      (⟨∅, empty_mem_lightSets k₁⟩, fun _ => ⟨∅, empty_mem_lightSets k₂⟩)
    have hVec1 : uIterVec idx0 = 1 := by
      funext S
      rw [uIterVec, Pi.mul_apply, finset_prod_apply, finset_prod_apply]
      simp [idx0, liftSubBlock, mono]
    rw [← hVec1]
    exact Submodule.subset_span ⟨idx0, rfl⟩
  have hRankU : Module.finrank (ZMod 2) U = 2 ^ ((2 * k₁ + 1) * (2 * k₂ + 1) - 1) := by
    rw [← LinearEquiv.finrank_eq (uIterEquiv k₁ k₂), Module.finrank_pi, card_UiterIdx]
  have hCompl : IsCompl U (mulSubspace h_l U) := by
    refine ⟨?_, ?_⟩
    · rw [Submodule.disjoint_def]
      intro f hfU hfhU
      rw [mulSubspace, Submodule.mem_map] at hfhU
      rcases hfhU with ⟨v, hvU, rfl⟩
      have hProdMem : h_l * v ∈ U_iter k₁ k₂ := hfU
      let c₀ : UiterIdx k₁ k₂ → ZMod 2 := (uIterEquiv k₁ k₂).symm ⟨h_l * v, hProdMem⟩
      let c₁ : UiterIdx k₁ k₂ → ZMod 2 := (uIterEquiv k₁ k₂).symm ⟨v, hvU⟩
      have hc₀Eq : (∑ idx : UiterIdx k₁ k₂, c₀ idx • uIterVec idx) = h_l * v :=
        uIterEquiv_symm_sum hProdMem
      have hc₁Eq : (∑ idx : UiterIdx k₁ k₂, c₁ idx • uIterVec idx) = v :=
        uIterEquiv_symm_sum hvU
      let cFull : Bool × UiterIdx k₁ k₂ → ZMod 2 := fun p => if p.1 then c₁ p.2 else c₀ p.2
      have hFullZero : fullIterSynthMap k₁ k₂ cFull = 0 := by
        rw [fullIterSynthMap_apply, Fintype.sum_prod_type, Fintype.sum_bool]
        simp only [cFull, ↓reduceIte, Bool.false_eq_true, fullIterVec]
        have hMulSum : (∑ x : UiterIdx k₁ k₂, c₁ x • (twoStageMaj k₁ k₂ * uIterVec x)) = h_l * v := by
          change (∑ x : UiterIdx k₁ k₂, c₁ x • (h_l * uIterVec x)) = h_l * v
          rw [← hc₁Eq, Finset.mul_sum]
          refine Finset.sum_congr rfl fun x _ => (mul_smul_comm (c₁ x) h_l (uIterVec x)).symm
        rw [hMulSum, hc₀Eq]
        funext S
        change (h_l * v) S + (h_l * v) S = 0
        generalize hVal : (h_l * v) S = z
        fin_cases z <;> rfl
      have hcFull0 : cFull = 0 :=
        fullIterSynthMap_injective k₁ k₂ (by rw [hFullZero, map_zero])
      have hc₀Zero : ∀ idx, c₀ idx = 0 := fun idx => congrFun hcFull0 (false, idx)
      change h_l * v = 0
      rw [← hc₀Eq]
      simp [hc₀Zero]
    · rw [codisjoint_iff_le_sup]
      intro g _
      rcases (fullIterSynthMap_bijective k₁ k₂).2 g with ⟨c, rfl⟩
      rw [fullIterSynthMap_apply]
      refine Submodule.sum_mem _ fun p _ => Submodule.smul_mem _ _ ?_
      cases hb : p.1
      · simp only [fullIterVec, hb, Bool.false_eq_true, ↓reduceIte]
        exact Submodule.mem_sup_left (Submodule.subset_span ⟨p.2, rfl⟩)
      · simp only [fullIterVec, hb, ↓reduceIte]
        refine Submodule.mem_sup_right ?_
        rw [mulSubspace, Submodule.mem_map]
        exact ⟨uIterVec p.2, Submodule.subset_span ⟨p.2, rfl⟩, rfl⟩
  exact ⟨hOne, hRankU, hCompl⟩

/-- **Theorem 4.1(2) [Full Strength]:**
    Every coordinate monomial `z^S` having at most `k₁` heavy sub-blocks belongs to `U_iter k₁ k₂`. -/
theorem theorem_4_1_2_subblock_majority_containment (k₁ k₂ : Nat)
    (S : Finset (BlockVar k₁ k₂))
    (hLight : (Finset.univ.filter (fun a : Fin (2 * k₁ + 1) =>
        k₂ + 1 ≤ (subSlice S a).card)).card ≤ k₁) :
    mono S ∈ U_iter k₁ k₂ := by
  have hMonoFactor : mono S = ∏ a : Fin (2 * k₁ + 1), liftSubBlock a (mono (subSlice S a)) := by
    funext X
    rw [finset_prod_apply]
    simp only [mono, liftSubBlock]
    have hiff : S ⊆ X ↔ ∀ a : Fin (2 * k₁ + 1), subSlice S a ⊆ subSlice X a := by
      constructor
      · intro hSX a b hb
        simp only [subSlice, Finset.mem_filter, Finset.mem_univ, true_and] at hb ⊢
        exact hSX hb
      · intro hAll ⟨a, b⟩ hab
        have hb : b ∈ subSlice S a := by simp [subSlice, hab]
        have hbX := hAll a hb
        simpa [subSlice] using hbX
    by_cases hSX : S ⊆ X
    · rw [if_pos hSX]
      exact (Finset.prod_eq_one fun a _ => if_pos (hiff.mp hSX a)).symm
    · rw [if_neg hSX]
      have hNotAll : ¬ ∀ a, subSlice S a ⊆ subSlice X a := mt hiff.mpr hSX
      have ⟨a₀, ha₀⟩ : ∃ a, ¬ subSlice S a ⊆ subSlice X a := Classical.not_forall.mp hNotAll
      exact (Finset.prod_eq_zero (Finset.mem_univ a₀) (if_neg ha₀)).symm
  rw [hMonoFactor]
  let T_heavy : Finset (Fin (2 * k₁ + 1)) :=
    Finset.univ.filter (fun a => k₂ + 1 ≤ (subSlice S a).card)
  let e₂ := majSynthEquiv k₂
  let coeff (a : Fin (2 * k₁ + 1)) (q : Bool × {x // x ∈ lightSets k₂}) : ZMod 2 :=
    if q.1 then
      if a ∈ T_heavy then e₂.symm (mono (subSlice S a)) (true, q.2) else 0
    else
      if a ∈ T_heavy then e₂.symm (mono (subSlice S a)) (false, q.2)
      else if q.2.1 = subSlice S a then 1 else 0
  have hFactorExpand : ∀ a : Fin (2 * k₁ + 1),
      liftSubBlock a (mono (subSlice S a)) =
        ∑ q : Bool × {x // x ∈ lightSets k₂},
          coeff a q • ((if q.1 then innerMaj k₁ k₂ a else 1) * liftSubBlock a (mono q.2.1)) := by
    intro a
    by_cases ha : a ∈ T_heavy
    · funext X
      have hRep : majSynthMap k₂ (e₂.symm (mono (subSlice S a))) = mono (subSlice S a) :=
        e₂.apply_symm_apply (mono (subSlice S a))
      have hLhs : liftSubBlock a (mono (subSlice S a)) X =
          majSynthMap k₂ (e₂.symm (mono (subSlice S a))) (subSlice X a) := by
        dsimp only [liftSubBlock]
        rw [hRep]
      rw [hLhs, majSynthMap_apply, finset_sum_apply, finset_sum_apply]
      refine Finset.sum_congr rfl fun q _ => ?_
      rcases q with ⟨b, B⟩
      cases b
      · simp [coeff, ha, liftSubBlock]
      · simp [coeff, ha, innerMaj, liftSubBlock]
    · have hInLight : subSlice S a ∈ lightSets k₂ := by
        simp only [T_heavy, Finset.mem_filter, Finset.mem_univ, true_and] at ha
        simp only [lightSets, Finset.mem_filter, Finset.mem_univ, true_and]
        omega
      let B₀ : {x // x ∈ lightSets k₂} := ⟨subSlice S a, hInLight⟩
      rw [Fintype.sum_prod_type, Fintype.sum_bool]
      simp only [coeff, ha, ↓reduceIte, Bool.false_eq_true, zero_smul,
        Finset.sum_const_zero, zero_add, one_mul]
      rw [← Finset.add_sum_erase Finset.univ _ (Finset.mem_univ B₀)]
      have hB₀ : B₀.1 = subSlice S a := rfl
      simp only [hB₀, ↓reduceIte, one_smul]
      have hRest : ∑ x ∈ Finset.univ.erase B₀,
          (if x.1 = subSlice S a then (1 : ZMod 2) else 0) • liftSubBlock a (mono x.1) = 0 := by
        refine Finset.sum_eq_zero fun x hx => ?_
        have hne : x.1 ≠ subSlice S a := fun h => (Finset.mem_erase.mp hx).1 (Subtype.ext h)
        simp [hne]
      rw [hRest, add_zero]
  have hProdEq : (∏ a : Fin (2 * k₁ + 1), liftSubBlock a (mono (subSlice S a))) =
      ∏ a : Fin (2 * k₁ + 1),
        ∑ q : Bool × {x // x ∈ lightSets k₂},
          coeff a q • ((if q.1 then innerMaj k₁ k₂ a else 1) * liftSubBlock a (mono q.2.1)) :=
    Finset.prod_congr rfl fun a _ => hFactorExpand a
  rw [hProdEq, Fintype.prod_sum]
  refine Submodule.sum_mem _ fun choice _ => ?_
  let T_sel : Finset (Fin (2 * k₁ + 1)) := Finset.univ.filter (fun a => (choice a).1 = true)
  by_cases hSubHeavy : T_sel ⊆ T_heavy
  · have hTinLight : T_sel ∈ lightSets k₁ := by
      simp only [lightSets, Finset.mem_filter, Finset.mem_univ, true_and]
      exact le_trans (Finset.card_le_card hSubHeavy) hLight
    let idx : UiterIdx k₁ k₂ := (⟨T_sel, hTinLight⟩, fun a => (choice a).2)
    have hProdVec : (∏ a : Fin (2 * k₁ + 1),
        coeff a (choice a) •
          ((if (choice a).1 then innerMaj k₁ k₂ a else 1) * liftSubBlock a (mono (choice a).2.1))) =
        (∏ a : Fin (2 * k₁ + 1), coeff a (choice a)) • uIterVec idx := by
      have hSmulPull : ∀ (s : Finset (Fin (2 * k₁ + 1))),
          (∏ a ∈ s, coeff a (choice a) •
            ((if (choice a).1 then innerMaj k₁ k₂ a else 1) * liftSubBlock a (mono (choice a).2.1))) =
          (∏ a ∈ s, coeff a (choice a)) •
            (∏ a ∈ s, ((if (choice a).1 then innerMaj k₁ k₂ a else 1) *
              liftSubBlock a (mono (choice a).2.1))) := by
        intro s
        induction s using Finset.induction_on with
        | empty => simp
        | @insert b t hb ih =>
            rw [Finset.prod_insert hb, ih, Finset.prod_insert hb, Finset.prod_insert hb]
            rw [smul_mul_assoc, mul_smul_comm, smul_smul]
      rw [hSmulPull Finset.univ, Finset.prod_mul_distrib]
      congr 1
      dsimp only [uIterVec, idx]
      congr 1
      rw [← Finset.prod_filter_mul_prod_filter_not Finset.univ (fun a => (choice a).1 = true)]
      have h1 : Finset.univ.filter (fun a => (choice a).1 = true) = T_sel := rfl
      rw [h1]
      have hP1 : (∏ a ∈ T_sel, if (choice a).1 then innerMaj k₁ k₂ a else 1) =
          ∏ a ∈ T_sel, innerMaj k₁ k₂ a :=
        Finset.prod_congr rfl fun a ha => if_pos (Finset.mem_filter.mp ha).2
      have hP2 : (∏ a ∈ Finset.univ.filter (fun a => ¬(choice a).1 = true),
          if (choice a).1 then innerMaj k₁ k₂ a else 1) = 1 :=
        Finset.prod_eq_one fun a ha => if_neg (Finset.mem_filter.mp ha).2
      rw [hP1, hP2, mul_one]
    rw [hProdVec]
    exact Submodule.smul_mem _ _ (Submodule.subset_span ⟨idx, rfl⟩)
  · obtain ⟨a₀, ha₀Sel, ha₀NotHeavy⟩ := Finset.not_subset.mp hSubHeavy
    have hFlagTrue : (choice a₀).1 = true := (Finset.mem_filter.mp ha₀Sel).2
    have hCoeffZero : coeff a₀ (choice a₀) = 0 := by
      simp [coeff, hFlagTrue, ha₀NotHeavy]
    have hTermZero : (∏ a : Fin (2 * k₁ + 1),
        coeff a (choice a) •
          ((if (choice a).1 then innerMaj k₁ k₂ a else 1) * liftSubBlock a (mono (choice a).2.1))) = 0 :=
      Finset.prod_eq_zero (Finset.mem_univ a₀) (by rw [hCoeffZero, zero_smul])
    rw [hTermZero]
    exact Submodule.zero_mem _

end IteratedBasis

end AC02Frege.Theorem4_1