import Mathlib

open scoped BigOperators

namespace AC02Frege.Lemma6_2

abbrev BoolAlg (α : Type*) := Finset α → ZMod 2

section FullCanonicalDT

variable {α : Type*} [Fintype α] [DecidableEq α]

/-!
### 1. Degree Filtration `V_d(ℬ_α)` via Direct Finite-Sum Carrier (Zero `Submodule.span`)
-/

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

def degSets (d : Nat) : Finset (Finset α) :=
  Finset.univ.filter (fun A : Finset α => A.card ≤ d)

lemma mem_degSets_iff {d : Nat} {A : Finset α} : A ∈ degSets d ↔ A.card ≤ d := by
  simp [degSets]

def degSubspace (d : Nat) : Submodule (ZMod 2) (BoolAlg α) where
  carrier := {f | ∃ c : Finset α → ZMod 2, f = ∑ A ∈ degSets d, c A • mono A}
  add_mem' := by
    rintro f1 f2 ⟨c1, rfl⟩ ⟨c2, rfl⟩
    refine ⟨fun A => c1 A + c2 A, ?_⟩
    simp only [add_smul, Finset.sum_add_distrib]
  zero_mem' := ⟨fun _ => 0, by simp⟩
  smul_mem' := by
    rintro a f1 ⟨c1, rfl⟩
    refine ⟨fun A => a * c1 A, ?_⟩
    rw [Finset.smul_sum]
    refine Finset.sum_congr rfl fun A _ => ?_
    rw [mul_smul]

lemma mono_mem_degSubspace {d : Nat} {A : Finset α} (hA : A.card ≤ d) :
    mono A ∈ degSubspace d := by
  have hMem : A ∈ degSets d := mem_degSets_iff.mpr hA
  refine ⟨fun B => if B = A then 1 else 0, ?_⟩
  rw [← Finset.add_sum_erase (degSets d) _ hMem]
  simp only [↓reduceIte, one_smul]
  have hRest : ∑ B ∈ (degSets d).erase A,
      (if B = A then (1 : ZMod 2) else 0) • mono B = 0 := by
    refine Finset.sum_eq_zero fun B hB => ?_
    have hne : B ≠ A := (Finset.mem_erase.mp hB).1
    rw [if_neg hne, zero_smul]
  rw [hRest, add_zero]

theorem one_mem_degSubspace (d : Nat) : (1 : BoolAlg α) ∈ degSubspace (α := α) d := by
  rw [← mono_empty]
  exact mono_mem_degSubspace (Nat.zero_le d)

theorem degSubspace_mono {d₁ d₂ : Nat} (hle : d₁ ≤ d₂) :
    degSubspace (α := α) d₁ ≤ degSubspace (α := α) d₂ := by
  rintro f ⟨c, rfl⟩
  exact Submodule.sum_mem (degSubspace d₂) fun A hA =>
    Submodule.smul_mem (degSubspace d₂) (c A)
      (mono_mem_degSubspace (le_trans (mem_degSets_iff.mp hA) hle))

theorem mul_mem_degSubspace {d₁ d₂ : Nat} {f g : BoolAlg α}
    (hf : f ∈ degSubspace d₁) (hg : g ∈ degSubspace d₂) :
    f * g ∈ degSubspace (d₁ + d₂) := by
  rcases hf with ⟨cf, rfl⟩
  rcases hg with ⟨cg, rfl⟩
  rw [Finset.sum_mul]
  refine Submodule.sum_mem (degSubspace (d₁ + d₂)) fun A hA => ?_
  rw [Finset.mul_sum]
  refine Submodule.sum_mem (degSubspace (d₁ + d₂)) fun B hB => ?_
  have hTerm : (cf A • mono A) * (cg B • mono B) = (cf A * cg B) • mono (A ∪ B) := by
    rw [smul_mul_assoc, mul_smul_comm, smul_smul, mono_mul_mono]
  rw [hTerm]
  have hCardA : A.card ≤ d₁ := mem_degSets_iff.mp hA
  have hCardB : B.card ≤ d₂ := mem_degSets_iff.mp hB
  have hCardU : (A ∪ B).card ≤ d₁ + d₂ :=
    le_trans (Finset.card_union_le A B) (Nat.add_le_add hCardA hCardB)
  exact Submodule.smul_mem (degSubspace (d₁ + d₂)) _ (mono_mem_degSubspace hCardU)

theorem var_mem_degSubspace_one (v : α) :
    (fun S : Finset α => if v ∈ S then (1 : ZMod 2) else 0) ∈ degSubspace 1 := by
  have hEq : (fun S : Finset α => if v ∈ S then (1 : ZMod 2) else 0) = mono {v} := by
    funext S
    simp [mono]
  rw [hEq]
  exact mono_mem_degSubspace (by simp)

theorem prod_mem_degSubspace {ι : Type*} (I : Finset ι) (d : Nat)
    (F : ι → BoolAlg α) (hF : ∀ i ∈ I, F i ∈ degSubspace d) :
    (∏ i ∈ I, F i) ∈ degSubspace (I.card * d) := by
  classical
  induction I using Finset.induction_on with
  | empty =>
      simp only [Finset.prod_empty, Finset.card_empty, zero_mul]
      exact one_mem_degSubspace 0
  | @insert a s ha ih =>
      rw [Finset.prod_insert ha, Finset.card_insert_of_notMem ha, Nat.succ_mul, add_comm]
      exact mul_mem_degSubspace
        (hF a (Finset.mem_insert_self a s))
        (ih fun i hi => hF i (Finset.mem_insert_of_mem hi))

/-!
### 2. Propositional Clauses, CNFs, and Falsity Polynomials
-/

abbrev Literal (α : Type*) := α × Bool
abbrev Clause (α : Type*) := List (Literal α)

def evalLit (l : Literal α) (S : Finset α) : Bool :=
  decide (l.1 ∈ S) == l.2

def evalClause (D : Clause α) (S : Finset α) : Bool :=
  D.any (fun l => evalLit l S)

def evalIndexedCNF {M : Nat} (clauses : Fin M → Clause α) (S : Finset α) : Bool :=
  (List.finRange M).all (fun i => evalClause (clauses i) S)

def litTruePoly (l : Literal α) : BoolAlg α :=
  if l.2 = true then (fun S => if l.1 ∈ S then 1 else 0)
  else 1 + (fun S => if l.1 ∈ S then 1 else 0)

theorem litTruePoly_eval (l : Literal α) (S : Finset α) :
    litTruePoly l S = if evalLit l S = true then 1 else 0 := by
  unfold litTruePoly evalLit
  have h11 : (1 : ZMod 2) + 1 = 0 := rfl
  cases hpol : l.2
  · by_cases hv : l.1 ∈ S
    · have hDec : decide (l.1 ∈ S) = true := decide_eq_true hv
      simp [hpol, hv, hDec, h11]
    · have hDec : decide (l.1 ∈ S) = false := decide_eq_false hv
      simp [hpol, hv, hDec]
  · by_cases hv : l.1 ∈ S
    · have hDec : decide (l.1 ∈ S) = true := decide_eq_true hv
      simp [hpol, hv, hDec]
    · have hDec : decide (l.1 ∈ S) = false := decide_eq_false hv
      simp [hpol, hv, hDec]

theorem litTruePoly_mem_degOne (l : Literal α) : litTruePoly l ∈ degSubspace 1 := by
  unfold litTruePoly
  by_cases hpol : l.2 = true
  · rw [if_pos hpol]
    exact var_mem_degSubspace_one l.1
  · rw [if_neg hpol]
    exact Submodule.add_mem _ (one_mem_degSubspace 1) (var_mem_degSubspace_one l.1)

def clauseFalsityPoly (D : Clause α) : BoolAlg α :=
  fun S => if evalClause D S = true then 0 else 1

def cnfFalsityPoly {M : Nat} (clauses : Fin M → Clause α) : BoolAlg α :=
  fun S => if evalIndexedCNF clauses S = true then 0 else 1

/-!
### 3. Canonical Decision Tree Type and Zero-Leaf Compilation `P_T(z')`
-/

inductive CanonicalDT (α : Type*) (M : Nat) where
  | leafTrue : CanonicalDT α M
  | leafFalse (witness : Fin M) : CanonicalDT α M
  | branch (v : α) (low high : CanonicalDT α M) : CanonicalDT α M

def CanonicalDT.depth {M : Nat} : CanonicalDT α M → Nat
  | .leafTrue => 0
  | .leafFalse _ => 0
  | .branch _ low high => 1 + max low.depth high.depth

def CanonicalDT.eval {M : Nat} (T : CanonicalDT α M) (S : Finset α) : Bool :=
  match T with
  | .leafTrue => true
  | .leafFalse _ => false
  | .branch v low high => if v ∈ S then high.eval S else low.eval S

def CanonicalDT.zeroLeaves {M : Nat} : CanonicalDT α M → List (List (Literal α) × Fin M)
  | .leafTrue => []
  | .leafFalse w => [([], w)]
  | .branch v low high =>
      (low.zeroLeaves.map fun pw => ((v, false) :: pw.1, pw.2)) ++
      (high.zeroLeaves.map fun pw => ((v, true) :: pw.1, pw.2))

def pathPoly (path : List (Literal α)) : BoolAlg α :=
  (path.map litTruePoly).prod

@[simp]
lemma pathPoly_nil : pathPoly ([] : List (Literal α)) = 1 := rfl

@[simp]
lemma pathPoly_cons (l : Literal α) (ls : List (Literal α)) :
    pathPoly (l :: ls) = litTruePoly l * pathPoly ls := rfl

theorem pathPoly_eval_eq_ite (path : List (Literal α)) (S : Finset α) :
    pathPoly path S = if path.all (fun l => evalLit l S) = true then 1 else 0 := by
  induction path with
  | nil => rfl
  | cons l ls ih =>
      rw [pathPoly_cons, Pi.mul_apply, litTruePoly_eval, ih, List.all_cons]
      cases h1 : evalLit l S <;> cases h2 : ls.all (fun l' => evalLit l' S) <;> simp

theorem pathPoly_mem_degSubspace (path : List (Literal α)) :
    pathPoly path ∈ degSubspace path.length := by
  induction path with
  | nil =>
      rw [pathPoly_nil, List.length_nil]
      exact one_mem_degSubspace 0
  | cons l ls ih =>
      rw [pathPoly_cons, List.length_cons, Nat.add_comm _ 1]
      exact mul_mem_degSubspace (litTruePoly_mem_degOne l) ih

def compiledFalsityPoly {M : Nat} (T : CanonicalDT α M) : BoolAlg α :=
  (T.zeroLeaves.map fun lw => pathPoly lw.1).sum

lemma list_sum_mul_left (a : BoolAlg α) (L : List (BoolAlg α)) :
    (L.map fun g => a * g).sum = a * L.sum := by
  induction L with
  | nil => simp
  | cons g gs ih =>
      rw [List.map_cons, List.sum_cons, List.sum_cons, mul_add, ih]

lemma map_pathPoly_prepend {M : Nat} (lit : Literal α)
    (L : List (List (Literal α) × Fin M)) :
    (L.map fun pw => (lit :: pw.1, pw.2)).map (fun lw => pathPoly lw.1) =
      (L.map fun pw => pathPoly pw.1).map (fun g => litTruePoly lit * g) := by
  induction L with
  | nil => rfl
  | cons pw rest ih =>
      simp only [List.map_cons, pathPoly_cons, ih]

theorem compiledFalsityPoly_branch {M : Nat} (x₀ : α) (low high : CanonicalDT α M) :
    compiledFalsityPoly (.branch x₀ low high) =
      litTruePoly (x₀, false) * compiledFalsityPoly low +
      litTruePoly (x₀, true) * compiledFalsityPoly high := by
  simp only [compiledFalsityPoly, CanonicalDT.zeroLeaves, List.map_append, List.sum_append,
    map_pathPoly_prepend, list_sum_mul_left]

theorem compiledFalsityPoly_eq_eval_not {M : Nat} (T : CanonicalDT α M) :
    compiledFalsityPoly T = fun S => if T.eval S = true then 0 else 1 := by
  induction T with
  | leafTrue =>
      funext S
      rfl
  | leafFalse w =>
      funext S
      change (pathPoly ([] : List (Literal α)) + 0) S = (1 : ZMod 2)
      simp [pathPoly]
  | branch x₀ low high ihLow ihHigh =>
      funext S
      rw [compiledFalsityPoly_branch]
      simp only [Pi.add_apply, Pi.mul_apply, ihLow, ihHigh, litTruePoly_eval]
      by_cases hx : x₀ ∈ S
      · have hEv : (CanonicalDT.branch x₀ low high).eval S = high.eval S := by
          simp [CanonicalDT.eval, hx]
        have hF : evalLit (x₀, false) S = false := by
          simp [evalLit, hx]
        have hT : evalLit (x₀, true) S = true := by
          simp [evalLit, hx]
        rw [hEv, hF, hT]
        simp
      · have hEv : (CanonicalDT.branch x₀ low high).eval S = low.eval S := by
          simp [CanonicalDT.eval, hx]
        have hF : evalLit (x₀, false) S = true := by
          simp [evalLit, hx]
        have hT : evalLit (x₀, true) S = false := by
          simp [evalLit, hx]
        rw [hEv, hF, hT]
        simp

theorem zeroLeaves_length_le_depth {M : Nat} (T : CanonicalDT α M) :
    ∀ lw ∈ T.zeroLeaves, lw.1.length ≤ T.depth := by
  induction T with
  | leafTrue =>
      intro lw hlw
      cases hlw
  | leafFalse w =>
      intro lw hlw
      have hEq : lw = ([], w) := List.mem_singleton.mp hlw
      rw [hEq]
      simp [CanonicalDT.depth]
  | branch x₀ low high ihLow ihHigh =>
      intro lw hlw
      simp only [CanonicalDT.zeroLeaves, List.mem_append, List.mem_map] at hlw
      rcases hlw with ⟨pw, hp, rfl⟩ | ⟨pw, hp, rfl⟩
      · simp only [List.length_cons, CanonicalDT.depth]
        have h1 : pw.1.length ≤ low.depth := ihLow pw hp
        have h2 : low.depth ≤ max low.depth high.depth := Nat.le_max_left _ _
        omega
      · simp only [List.length_cons, CanonicalDT.depth]
        have h1 : pw.1.length ≤ high.depth := ihHigh pw hp
        have h2 : high.depth ≤ max low.depth high.depth := Nat.le_max_right _ _
        omega

lemma list_sum_mem_degSubspace (d : Nat) (L : List (BoolAlg α))
    (hAll : ∀ g ∈ L, g ∈ degSubspace d) :
    L.sum ∈ degSubspace d := by
  induction L with
  | nil =>
      rw [List.sum_nil]
      exact Submodule.zero_mem (degSubspace d)
  | cons g gs ih =>
      rw [List.sum_cons]
      have hg : g ∈ degSubspace d := hAll g (List.mem_cons.mpr (Or.inl rfl))
      have hgs : gs.sum ∈ degSubspace d :=
        ih (fun h hh => hAll h (List.mem_cons.mpr (Or.inr hh)))
      exact Submodule.add_mem (degSubspace d) hg hgs

theorem compiledFalsityPoly_mem_degSubspace {M : Nat} (T : CanonicalDT α M) :
    compiledFalsityPoly T ∈ degSubspace T.depth := by
  refine list_sum_mem_degSubspace T.depth _ ?_
  intro g hg
  rcases List.mem_map.mp hg with ⟨lw, hlw, rfl⟩
  exact degSubspace_mono (zeroLeaves_length_le_depth T lw hlw) (pathPoly_mem_degSubspace lw.1)

/-!
### 4. Constructive Håstad Canonical Decision Tree Builder and Exactness Proof
-/

def clauseSatPartial (D : Clause α) (Q T_set : Finset α) : Bool :=
  D.any (fun l => decide (l.1 ∈ Q) && (decide (l.1 ∈ T_set) == l.2))

def unqueriedClauseVars (D : Clause α) (Q : Finset α) : List α :=
  (D.map (fun l => l.1)).filter (fun u => !decide (u ∈ Q))

def branchOnVars {M : Nat} (vs : List α) (Q T_set : Finset α)
    (cont : Finset α → Finset α → CanonicalDT α M) : CanonicalDT α M :=
  List.recOn vs
    (fun Q₀ T₀ => cont Q₀ T₀)
    (fun u _ ihFn Q₀ T₀ =>
      if u ∈ Q₀ then
        ihFn Q₀ T₀
      else
        CanonicalDT.branch u
          (ihFn (insert u Q₀) T₀)
          (ihFn (insert u Q₀) (insert u T₀)))
    Q T_set

@[simp]
lemma branchOnVars_nil {M : Nat} (Q T_set : Finset α)
    (cont : Finset α → Finset α → CanonicalDT α M) :
    branchOnVars [] Q T_set cont = cont Q T_set := rfl

@[simp]
lemma branchOnVars_cons {M : Nat} (u : α) (rest : List α) (Q T_set : Finset α)
    (cont : Finset α → Finset α → CanonicalDT α M) :
    branchOnVars (u :: rest) Q T_set cont =
      if u ∈ Q then
        branchOnVars rest Q T_set cont
      else
        CanonicalDT.branch u
          (branchOnVars rest (insert u Q) T_set cont)
          (branchOnVars rest (insert u Q) (insert u T_set) cont) := rfl

def buildCanonicalAux {M : Nat} (clauses : Fin M → Clause α) (fuel : Nat) :
    Finset α → Finset α → CanonicalDT α M :=
  Nat.recOn fuel
    (fun Q T_set =>
      match List.find? (fun i : Fin M => !clauseSatPartial (clauses i) Q T_set) (List.finRange M) with
      | none => CanonicalDT.leafTrue
      | some idx => CanonicalDT.leafFalse idx)
    (fun _ recFn Q T_set =>
      match List.find? (fun i : Fin M => !clauseSatPartial (clauses i) Q T_set) (List.finRange M) with
      | none => CanonicalDT.leafTrue
      | some idx =>
          match unqueriedClauseVars (clauses idx) Q with
          | [] => CanonicalDT.leafFalse idx
          | u :: us => branchOnVars (u :: us) Q T_set recFn)

def canonicalDT {M : Nat} (clauses : Fin M → Clause α) : CanonicalDT α M :=
  buildCanonicalAux clauses (Fintype.card α) ∅ ∅

def SubtreeValid {M : Nat} (clauses : Fin M → Clause α)
    (Q T_set : Finset α) (T : CanonicalDT α M) : Prop :=
  (∀ S : Finset α, S ∩ Q = T_set → T.eval S = evalIndexedCNF clauses S) ∧
  (∀ lw ∈ T.zeroLeaves, ∀ S : Finset α,
    S ∩ Q = T_set → lw.1.all (fun l => evalLit l S) = true →
      evalClause (clauses lw.2) S = false)

lemma branchOnVars_valid {M : Nat} (clauses : Fin M → Clause α)
    (cont : Finset α → Finset α → CanonicalDT α M) :
    ∀ (vs : List α) (Q T_set : Finset α), T_set ⊆ Q →
      (∀ Q' T', T' ⊆ Q' → Q ⊆ Q' → (∀ w ∈ vs, w ∈ Q') →
        SubtreeValid clauses Q' T' (cont Q' T')) →
      SubtreeValid clauses Q T_set (branchOnVars vs Q T_set cont) := by
  intro vs
  induction vs with
  | nil =>
      intro Q T_set hTQ hCont
      rw [branchOnVars_nil]
      exact hCont Q T_set hTQ (Finset.Subset.refl Q)
        (fun _ h => False.elim (List.not_mem_nil h))
  | cons u rest ih =>
      intro Q T_set hTQ hCont
      rw [branchOnVars_cons]
      by_cases huQ : u ∈ Q
      · rw [if_pos huQ]
        refine ih Q T_set hTQ fun Q' T' hT'Q' hQQ' hMem =>
          hCont Q' T' hT'Q' hQQ' fun w hw => ?_
        rcases List.mem_cons.mp hw with rfl | hRest
        · exact hQQ' huQ
        · exact hMem w hRest
      · rw [if_neg huQ]
        have huNotT : u ∉ T_set := fun h => huQ (hTQ h)
        have hLowValid : SubtreeValid clauses (insert u Q) T_set
            (branchOnVars rest (insert u Q) T_set cont) := by
          refine ih (insert u Q) T_set (Finset.Subset.trans hTQ (Finset.subset_insert u Q))
            fun Q' T' hT'Q' hSub hMem =>
              hCont Q' T' hT'Q' (Finset.Subset.trans (Finset.subset_insert u Q) hSub) fun w hw => ?_
          rcases List.mem_cons.mp hw with hEq | hRest
          · subst w
            exact hSub (Finset.mem_insert_self u Q)
          · exact hMem w hRest
        have hHighValid : SubtreeValid clauses (insert u Q) (insert u T_set)
            (branchOnVars rest (insert u Q) (insert u T_set) cont) := by
          refine ih (insert u Q) (insert u T_set) (Finset.insert_subset_insert u hTQ)
            fun Q' T' hT'Q' hSub hMem =>
              hCont Q' T' hT'Q' (Finset.Subset.trans (Finset.subset_insert u Q) hSub) fun w hw => ?_
          rcases List.mem_cons.mp hw with hEq | hRest
          · subst w
            exact hSub (Finset.mem_insert_self u Q)
          · exact hMem w hRest
        have hInterLow : ∀ S : Finset α, S ∩ Q = T_set → u ∉ S → S ∩ insert u Q = T_set := by
          intro S hSQ huS
          ext x
          simp only [Finset.mem_inter, Finset.mem_insert]
          by_cases hxu : x = u
          · subst hxu
            simp [huS, huNotT]
          · have hxEq := Finset.ext_iff.mp hSQ x
            simp only [Finset.mem_inter] at hxEq
            tauto
        have hInterHigh : ∀ S : Finset α, S ∩ Q = T_set → u ∈ S →
            S ∩ insert u Q = insert u T_set := by
          intro S hSQ huS
          ext x
          simp only [Finset.mem_inter, Finset.mem_insert]
          by_cases hxu : x = u
          · subst hxu
            simp [huS]
          · have hxEq := Finset.ext_iff.mp hSQ x
            simp only [Finset.mem_inter] at hxEq
            tauto
        refine ⟨?_, ?_⟩
        · intro S hSQ
          simp only [CanonicalDT.eval]
          by_cases huS : u ∈ S
          · rw [if_pos huS]
            exact hHighValid.1 S (hInterHigh S hSQ huS)
          · rw [if_neg huS]
            exact hLowValid.1 S (hInterLow S hSQ huS)
        · intro lw hlw S hSQ hAll
          simp only [CanonicalDT.zeroLeaves, List.mem_append, List.mem_map] at hlw
          rcases hlw with ⟨pw, hp, rfl⟩ | ⟨pw, hp, rfl⟩
          · rw [List.all_cons, Bool.and_eq_true] at hAll
            have huS : u ∉ S := by
              intro hIn
              have hEv : evalLit (u, false) S = false := by simp [evalLit, hIn]
              rw [hEv] at hAll
              exact Bool.noConfusion hAll.1
            exact hLowValid.2 pw hp S (hInterLow S hSQ huS) hAll.2
          · rw [List.all_cons, Bool.and_eq_true] at hAll
            have huS : u ∈ S := by
              by_contra hNotIn
              have hEv : evalLit (u, true) S = false := by simp [evalLit, hNotIn]
              rw [hEv] at hAll
              exact Bool.noConfusion hAll.1
            exact hHighValid.2 pw hp S (hInterHigh S hSQ huS) hAll.2

lemma subtreeValid_of_find_none {M : Nat} (clauses : Fin M → Clause α)
    (Q T_set : Finset α)
    (hFind : List.find? (fun i : Fin M => !clauseSatPartial (clauses i) Q T_set)
      (List.finRange M) = none) :
    SubtreeValid clauses Q T_set CanonicalDT.leafTrue := by
  refine ⟨?_, ?_⟩
  · intro S hSQ
    change true = evalIndexedCNF clauses S
    symm
    unfold evalIndexedCNF
    rw [List.all_eq_true]
    intro i hi
    have hNotPred := List.find?_eq_none.mp hFind i hi
    have hSat : clauseSatPartial (clauses i) Q T_set = true := by
      cases h : clauseSatPartial (clauses i) Q T_set
      · exfalso
        apply hNotPred
        rw [h]
        rfl
      · rfl
    unfold clauseSatPartial at hSat
    rcases List.any_eq_true.mp hSat with ⟨l, hlIn, hlSat⟩
    rw [Bool.and_eq_true, decide_eq_true_eq] at hlSat
    unfold evalClause
    refine List.any_eq_true.mpr ⟨l, hlIn, ?_⟩
    have hMemEq : (l.1 ∈ S) ↔ (l.1 ∈ T_set) := by
      rw [← hSQ]
      simp [hlSat.1]
    unfold evalLit
    have hDecEq : decide (l.1 ∈ S) = decide (l.1 ∈ T_set) := by
      by_cases h1 : l.1 ∈ T_set
      · rw [decide_eq_true (hMemEq.mpr h1), decide_eq_true h1]
      · rw [decide_eq_false (mt hMemEq.mp h1), decide_eq_false h1]
    rw [hDecEq]
    exact hlSat.2
  · intro lw hlw
    cases hlw

lemma subtreeValid_of_unqueried_nil {M : Nat} (clauses : Fin M → Clause α)
    (idx : Fin M) (Q T_set : Finset α)
    (hNotSat : clauseSatPartial (clauses idx) Q T_set = false)
    (hUnq : unqueriedClauseVars (clauses idx) Q = []) :
    SubtreeValid clauses Q T_set (CanonicalDT.leafFalse idx) := by
  have hClauseFalse : ∀ S : Finset α, S ∩ Q = T_set → evalClause (clauses idx) S = false := by
    intro S hSQ
    unfold evalClause
    rw [List.any_eq_false]
    intro l hl
    have hvQ : l.1 ∈ Q := by
      by_contra hvNotQ
      have hvMap : l.1 ∈ (clauses idx).map (fun x => x.1) := List.mem_map.mpr ⟨l, hl, rfl⟩
      have hvIn : l.1 ∈ unqueriedClauseVars (clauses idx) Q := by
        unfold unqueriedClauseVars
        rw [List.mem_filter]
        refine ⟨hvMap, ?_⟩
        rw [decide_eq_false hvNotQ]
        rfl
      rw [hUnq] at hvIn
      cases hvIn
    have hlFalse : (decide (l.1 ∈ Q) && (decide (l.1 ∈ T_set) == l.2)) = false := by
      by_contra hNotF
      have hEqTrue : (decide (l.1 ∈ Q) && (decide (l.1 ∈ T_set) == l.2)) = true := by
        cases h : (decide (l.1 ∈ Q) && (decide (l.1 ∈ T_set) == l.2))
        · exfalso; exact hNotF h
        · rfl
      have hAnyTrue : clauseSatPartial (clauses idx) Q T_set = true :=
        List.any_eq_true.mpr ⟨l, hl, hEqTrue⟩
      rw [hAnyTrue] at hNotSat
      exact Bool.noConfusion hNotSat
    rw [decide_eq_true hvQ, Bool.true_and] at hlFalse
    have hMemEq : (l.1 ∈ S) ↔ (l.1 ∈ T_set) := by
      rw [← hSQ]
      simp [hvQ]
    have hDecEq : decide (l.1 ∈ S) = decide (l.1 ∈ T_set) := by
      by_cases h1 : l.1 ∈ T_set
      · rw [decide_eq_true (hMemEq.mpr h1), decide_eq_true h1]
      · rw [decide_eq_false (mt hMemEq.mp h1), decide_eq_false h1]
    unfold evalLit
    intro hLitTrue
    rw [hDecEq, hlFalse] at hLitTrue
    exact Bool.noConfusion hLitTrue
  refine ⟨?_, ?_⟩
  · intro S hSQ
    change false = evalIndexedCNF clauses S
    symm
    cases hCNF : evalIndexedCNF clauses S
    · rfl
    · exfalso
      have hIdxTrue := List.all_eq_true.mp hCNF idx (List.mem_finRange idx)
      rw [hClauseFalse S hSQ] at hIdxTrue
      exact Bool.noConfusion hIdxTrue
  · intro lw hlw S hSQ _
    have hEq : lw = ([], idx) := List.mem_singleton.mp hlw
    rw [hEq]
    exact hClauseFalse S hSQ

lemma buildCanonicalAux_valid {M : Nat} (clauses : Fin M → Clause α) :
    ∀ (fuel : Nat) (Q T_set : Finset α),
      T_set ⊆ Q → Fintype.card α - Q.card ≤ fuel →
      SubtreeValid clauses Q T_set (buildCanonicalAux clauses fuel Q T_set) := by
  intro fuel
  induction fuel with
  | zero =>
      intro Q T_set hTQ hFuel
      have hCardEq : Q.card = Fintype.card α := by
        have hle : Q.card ≤ Fintype.card α := Finset.card_le_univ Q
        omega
      have hQUniv : Q = Finset.univ :=
        Finset.eq_of_subset_of_card_le (Finset.subset_univ Q) (by rw [Finset.card_univ, hCardEq])
      change SubtreeValid clauses Q T_set
        (match List.find? (fun i : Fin M => !clauseSatPartial (clauses i) Q T_set)
            (List.finRange M) with
         | none => CanonicalDT.leafTrue
         | some idx => CanonicalDT.leafFalse idx)
      cases hFind : List.find? (fun i : Fin M => !clauseSatPartial (clauses i) Q T_set)
          (List.finRange M) with
      | none =>
          exact subtreeValid_of_find_none clauses Q T_set hFind
      | some idx =>
          have hNotSat : clauseSatPartial (clauses idx) Q T_set = false := by
            have hSome := List.find?_some hFind
            cases h : clauseSatPartial (clauses idx) Q T_set
            · rfl
            · rw [h] at hSome; exact Bool.noConfusion hSome
          have hUnqNil : unqueriedClauseVars (clauses idx) Q = [] := by
            unfold unqueriedClauseVars
            rw [List.filter_eq_nil_iff]
            intro u _
            rw [hQUniv, decide_eq_true (Finset.mem_univ u)]
            decide
          dsimp only
          exact subtreeValid_of_unqueried_nil clauses idx Q T_set hNotSat hUnqNil
  | succ fuel' ih =>
      intro Q T_set hTQ hFuel
      change SubtreeValid clauses Q T_set
        (match List.find? (fun i : Fin M => !clauseSatPartial (clauses i) Q T_set)
            (List.finRange M) with
         | none => CanonicalDT.leafTrue
         | some idx =>
             match unqueriedClauseVars (clauses idx) Q with
             | [] => CanonicalDT.leafFalse idx
             | u :: us => branchOnVars (u :: us) Q T_set (buildCanonicalAux clauses fuel'))
      cases hFind : List.find? (fun i : Fin M => !clauseSatPartial (clauses i) Q T_set)
          (List.finRange M) with
      | none =>
          exact subtreeValid_of_find_none clauses Q T_set hFind
      | some idx =>
          have hNotSat : clauseSatPartial (clauses idx) Q T_set = false := by
            have hSome := List.find?_some hFind
            cases h : clauseSatPartial (clauses idx) Q T_set
            · rfl
            · rw [h] at hSome; exact Bool.noConfusion hSome
          change SubtreeValid clauses Q T_set
            (match unqueriedClauseVars (clauses idx) Q with
             | [] => CanonicalDT.leafFalse idx
             | u :: us => branchOnVars (u :: us) Q T_set (buildCanonicalAux clauses fuel'))
          cases hUnq : unqueriedClauseVars (clauses idx) Q with
          | nil =>
              exact subtreeValid_of_unqueried_nil clauses idx Q T_set hNotSat hUnq
          | cons u us =>
              have huIn : u ∈ unqueriedClauseVars (clauses idx) Q := by
                rw [hUnq]
                exact List.mem_cons.mpr (Or.inl rfl)
              unfold unqueriedClauseVars at huIn
              rw [List.mem_filter] at huIn
              have huNotQ : u ∉ Q := by
                intro hInQ
                have h2 := huIn.2
                rw [decide_eq_true hInQ] at h2
                exact Bool.noConfusion h2
              refine branchOnVars_valid clauses (buildCanonicalAux clauses fuel')
                (u :: us) Q T_set hTQ ?_
              intro Q' T' hT'Q' hQQ' hMem
              have huQ' : u ∈ Q' := hMem u (List.mem_cons.mpr (Or.inl rfl))
              have hStrict : Q.card < Q'.card :=
                Finset.card_lt_card ⟨hQQ', fun hQ'Q => huNotQ (hQ'Q huQ')⟩
              exact ih Q' T' hT'Q' (by omega)

theorem canonicalDT_valid {M : Nat} (clauses : Fin M → Clause α) :
    SubtreeValid clauses ∅ ∅ (canonicalDT clauses) :=
  buildCanonicalAux_valid clauses (Fintype.card α) ∅ ∅ (Finset.Subset.refl ∅) (by simp)


/-!
### 5. Full-Strength Statements of Lemma 6.2 (1), (2), and (3)
-/

/-- **Lemma 6.2(1) [Full Strength]:**
    Exact Boolean-ring compilation `P_T = δ_CNF` in `V_t(ℬ_α)` and zero-error `⋀`-Elimination. -/
theorem lemma_6_2_1_canonical_dt_compilation_and_elim {M : Nat}
    (clauses : Fin M → Clause α) (t : Nat)
    (hDepth : (canonicalDT clauses).depth ≤ t) :
    let T := canonicalDT clauses
    let P_T := compiledFalsityPoly T
    P_T ∈ degSubspace t ∧
    P_T = cnfFalsityPoly clauses ∧
    (∀ a : Fin M, (1 + P_T) * clauseFalsityPoly (clauses a) = 0) := by
  intro T P_T
  have hVal := canonicalDT_valid clauses
  have hEq : P_T = cnfFalsityPoly clauses := by
    funext S
    change compiledFalsityPoly (canonicalDT clauses) S = cnfFalsityPoly clauses S
    rw [compiledFalsityPoly_eq_eval_not]
    dsimp only [cnfFalsityPoly]
    rw [hVal.1 S (Finset.inter_empty S)]
  refine ⟨degSubspace_mono hDepth (compiledFalsityPoly_mem_degSubspace T), hEq, ?_⟩
  intro a
  rw [hEq]
  funext S
  simp only [Pi.mul_apply, Pi.add_apply, Pi.one_apply, Pi.zero_apply,
    cnfFalsityPoly, clauseFalsityPoly]
  cases hCNF : evalIndexedCNF clauses S
  · have h11 : (1 : ZMod 2) + 1 = 0 := rfl
    simp [h11]
  · have hClauseTrue : evalClause (clauses a) S = true :=
      List.all_eq_true.mp hCNF a (List.mem_finRange a)
    simp [hClauseTrue]

/-- **Lemma 6.2(2) [Full Strength]:**
    Zero-leaf witness absorption `Path_λ * δ_{D_{a(λ)}} = Path_λ` and zero-error `⋀`-Introduction
    closure `f_star * P_T ∈ C_hat`. -/
theorem lemma_6_2_2_canonical_dt_witness_and_intro {M : Nat}
    (clauses : Fin M → Clause α) (t : Nat)
    (hDepth : (canonicalDT clauses).depth ≤ t) :
    let T := canonicalDT clauses
    let P_T := compiledFalsityPoly T
    (∀ lw ∈ T.zeroLeaves, pathPoly lw.1 * clauseFalsityPoly (clauses lw.2) = pathPoly lw.1) ∧
    (∀ (f_star : BoolAlg α) (C_hat : Submodule (ZMod 2) (BoolAlg α)),
      (∀ p ∈ degSubspace t, ∀ g ∈ C_hat, p * g ∈ C_hat) →
      (∀ a : Fin M, f_star * clauseFalsityPoly (clauses a) ∈ C_hat) →
      f_star * P_T ∈ C_hat) := by
  intro T P_T
  have hVal := canonicalDT_valid clauses
  have hAbsorb : ∀ lw ∈ T.zeroLeaves,
      pathPoly lw.1 * clauseFalsityPoly (clauses lw.2) = pathPoly lw.1 := by
    intro lw hlw
    funext S
    simp only [Pi.mul_apply, pathPoly_eval_eq_ite, clauseFalsityPoly]
    by_cases hPath : lw.1.all (fun l => evalLit l S) = true
    · have hFalse := hVal.2 lw hlw S (Finset.inter_empty S) hPath
      simp [hPath, hFalse]
    · simp [hPath]
  refine ⟨hAbsorb, ?_⟩
  intro f_star C_hat hClosed hPremises
  change f_star * ((canonicalDT clauses).zeroLeaves.map fun lw => pathPoly lw.1).sum ∈ C_hat
  have hEach : ∀ lw ∈ (canonicalDT clauses).zeroLeaves, f_star * pathPoly lw.1 ∈ C_hat := by
    intro lw hlw
    have hId : f_star * pathPoly lw.1 =
        pathPoly lw.1 * (f_star * clauseFalsityPoly (clauses lw.2)) := by
      calc
        f_star * pathPoly lw.1
            = f_star * (pathPoly lw.1 * clauseFalsityPoly (clauses lw.2)) := by
              rw [hAbsorb lw hlw]
        _ = pathPoly lw.1 * (f_star * clauseFalsityPoly (clauses lw.2)) := by ring
    rw [hId]
    have hDegPath : pathPoly lw.1 ∈ degSubspace t :=
      degSubspace_mono (le_trans (zeroLeaves_length_le_depth T lw hlw) hDepth)
        (pathPoly_mem_degSubspace lw.1)
    exact hClosed _ hDegPath _ (hPremises lw.2)
  have hList : ∀ L : List (List (Literal α) × Fin M),
      (∀ lw ∈ L, f_star * pathPoly lw.1 ∈ C_hat) →
      f_star * (L.map fun lw => pathPoly lw.1).sum ∈ C_hat := by
    intro L
    induction L with
    | nil => intro _; simp
    | cons lw lws ih =>
        intro hL
        simp only [List.map_cons, List.sum_cons, mul_add]
        exact Submodule.add_mem C_hat
          (hL lw (by simp))
          (ih fun x hx => hL x (by simp [hx]))
  exact hList (canonicalDT clauses).zeroLeaves hEach

/-- **Lemma 6.2(3) [Full Strength]:**
    Mixed Layer-2 factored compilation degree bound `≤ t + R₁`. -/
theorem lemma_6_2_3_mixed_layer2_degree {M B_cnt : Nat}
    (clauses : Fin M → Clause α) (t R₁ : Nat)
    (hDepth : (canonicalDT clauses).depth ≤ t)
    (parityDelta : Fin B_cnt → BoolAlg α)
    (hParityDeg : ∀ b : Fin B_cnt, parityDelta b ∈ degSubspace 1)
    (r_coins : Fin R₁ → Fin B_cnt → ZMod 2) :
    let P_T := compiledFalsityPoly (canonicalDT clauses)
    let smolenskyProd : BoolAlg α :=
      ∏ ν : Fin R₁, (1 + ∑ b : Fin B_cnt, r_coins ν b • parityDelta b)
    let tildeDeltaG2 : BoolAlg α := 1 + (1 + P_T) * smolenskyProd
    tildeDeltaG2 ∈ degSubspace (t + R₁) := by
  intro P_T smolenskyProd tildeDeltaG2
  have hPT : P_T ∈ degSubspace t :=
    degSubspace_mono hDepth (compiledFalsityPoly_mem_degSubspace (canonicalDT clauses))
  have hOnePlusPT : 1 + P_T ∈ degSubspace t :=
    Submodule.add_mem _ (one_mem_degSubspace t) hPT
  have hSmolFactor : ∀ ν ∈ (Finset.univ : Finset (Fin R₁)),
      (1 + ∑ b : Fin B_cnt, r_coins ν b • parityDelta b) ∈ degSubspace 1 := by
    intro ν _
    refine Submodule.add_mem _ (one_mem_degSubspace 1) ?_
    exact Submodule.sum_mem _ fun b _ => Submodule.smul_mem _ _ (hParityDeg b)
  have hSmol : smolenskyProd ∈ degSubspace R₁ := by
    have h1 := prod_mem_degSubspace (Finset.univ : Finset (Fin R₁)) 1
      (fun ν => 1 + ∑ b : Fin B_cnt, r_coins ν b • parityDelta b) hSmolFactor
    simpa using h1
  have hProd : (1 + P_T) * smolenskyProd ∈ degSubspace (t + R₁) :=
    mul_mem_degSubspace hOnePlusPT hSmol
  exact Submodule.add_mem _ (one_mem_degSubspace (t + R₁)) hProd

end FullCanonicalDT

end AC02Frege.Lemma6_2