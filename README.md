# The Admission Calculus — An Orthogonal Attempt at P vs NP

This repository is a legitimate, community-driven attempt to resolve P vs NP
from a direction the mainstream does not take. It approaches the question
through a semantics-first theory of **standing** — when a system is entitled to
issue a verdict at all — and carries that theory into constant-depth circuits,
finite-field proof systems, torus/Fourier duality, and tensor border-rank
geometry. The route is documented end-to-end in
[`0.map/mapv4.md`](0.map/mapv4.md).

The program has a verified core and an open target. The core is what the
community inherits; the target is what the community is being asked to attack.

---

## Breakthroughs from this route

Each item below is reproducible from the repository; the live status is in
[`LEAN.md`](LEAN.md) and [`THEOREMS_IINVENTORY.md`](THEOREMS_IINVENTORY.md).

**A reduction of P vs NP to three concrete, testable conjectures.**
Papers 1–10 build the Admission Calculus, identify promise-free permission
(`PERM`) as a DP-complete core, and prove that separating polynomial time from
`PERM` is necessary and sufficient for P ≠ NP. The framework then compresses the
frontier into three sharp conjectures, each with a stated proof architecture
([`0.map/mapv2.md`](0.map/mapv2.md) §5).

**Unconditional lower bounds in settings where the usual toolkit stalls.**
Without assuming P ≠ NP, the program proves, among others:

- `AC⁰[p]` bounds for **all primes simultaneously** on the `F₂ × F₃` chimera,
  and `exp(N^{Ω(1/d)})` `AC⁰[2]` on single-mask targets (Papers 6–7).
- `2^{Ω(N)}` `SYM ∘ MOD_m`, `2^{Ω̃(N^{1/O(h)})}` symmetric communication, and
  unfooled sparsity (`2^{N^{o(1)}}`) — constructions immune to natural proofs
  (Papers 5–7).
- `2^{Ω(n)}` LP / SoS / extension-complexity lower bounds (Paper 6).
- Branching-program and streaming floors: unrestricted Nečiporuk bounds
  `BP ≥ N²/log³N`, `NBP/⊕-BP ≥ N^{1.5}/log^{1.5}N`, 1-pass streaming and
  `DTISP` time–space bounds (Paper 8).
- Proof-complexity transfer to `PREFIX-PERM`: Resolution, `PCR_{F₂}`,
  Sherali–Adams, SoS, `AC⁰`-Frege, with quantified cliff amplification (Paper 10).
- An unconditional all-*n* constant-depth non-multilinear `F₂` `IPS_LIN` lower
  bound via symmetric block-embeddings and Smolensky hardness, plus general
  bounded-occurrence depth-3/4 `IPS` bounds over `F₂`/`F₃` (Paper 46).

**Exact algebra and finite-field rigidity.**
Border rank and apolarity certificates: `rk(Perm₅) ≥ 12`, `rk(⟨3,3,3⟩) ≥ 17`,
`B₃³`/`B₄³` fixed-border classifications, complete degree-5 and `324/324`
zero-multi-sector rigidity, square-zero local-algebra classifications and
generic-Grassmannian rigidity at `r = 17/28` (Papers 40–46); rank splits,
minrank, and quotient-carry laws across `F_p` (Papers 19–33); `Ω(2^{n/8})`
general `roABP`-`IPS` and `2^{Ω(√n)}` non-multilinear depth-3 bounds (Paper 45).

**Formal verification, not prose.**
A zero-`sorry` Lean 4 corpus (`leanprover/lean4:v4.36.0`) spanning
`LeanMathlib.Foundation.Complexity` and the `Papers 30–46` asset registries
(35 assets in the current ledger), with exact-arithmetic Python replication for
every certified quantity.

**A public record of dead ends.**
Nine families of eliminated mirages and no-go results are logged
([`0.map/mapv2.md`](0.map/mapv2.md) §4B) so the same roads are not walked twice:
naturalization, relativization, naive magnification padding, half-cube gaps,
cross-prime modular guards, and more.

**The tooling to keep it honest.**
A one-command paper pipeline (`paper.md → .tex → .pdf`), per-paper replication
suites, and theorem/asset ledgers that define what "verified" means.

---

## What it would take

Crossing the `μ₂ → μ₁` threshold chasm — from `s = N^{1−o(1)}` down to
`s = (log N)^d` or `N^β` — in any one of three directions:

| Target | Conjecture | What a proof requires |
| --- | --- | --- |
| Uniform `P ≠ NP` | Exact 1-pass streaming lower bound on `PREFIX-PERM-K^t[(log N)^d]` | Non-relativizing (clears `TQBF`), non-constructive (clears the constructive-adversary barrier), unified with near-linear `EF` automation |
| `NP ⊄ coNP/poly`, `NP ⊄ ACC⁰` | `PREFIX-PERM[(log N)^d] ∉ NSIZE[N^{1+ε}]` (resp. `PERM₁★[2^{βk}] ∉ ACC⁰-WIRES`) | Anti-local bound on global bipolar DAG wire-sharing, or asymmetric `F₂ × F₃` torus duals |
| Circuit record-breaker | `PERM₃CNF` needs strictly oblivious catalytic BPs ≥ `2^{n^{1/2+ε}}` | Multi-pass oblivious bound past `L = Θ(n log n)`, beyond `L/poly` and `SL₂(F_p)` shears |

Each is a full research program with a precise target, a required architecture,
and a verification burden: a rigorous non-relativizing proof, a Lean
formalization, an independent replication suite, and integration into the next
manuscript revision.

---

## Why a community is needed

- **Three faces, one lab.** The three targets are independent attacks on the
  same chasm. Running them in parallel — with a shared verified ledger — is more
  than a single investigator can sustain.
- **Verification is labor.** Formalizing a proof in Lean and independently
  replicating its numerical claims is the bottleneck, not the idea generation.
  Distributed reviewers and formalizers turn a claim into a durable asset.
- **Adversarial checking is the point.** P vs NP claims only survive if
  independent parties can falsify them. The repository is built for that: exact
  artifacts, pinned toolchains, and a refuted/mirage ledger.
- **Credit is structural, not incidental.** Contributions are measured on proven
  theorems and recognised in manuscripts by name, permanently
  ([`BYLAWS.md`](BYLAWS.md)). That is what makes it rational to contribute to an
  open, unproven program.

The entry cost is low: exact Python and a Lean 4 toolchain reproduce the
verified core; the orthogonal route is specified down to the lemma level.

---

## Repository at a glance

**50 numbered manuscripts** (49 compiled PDFs; Paper 2 is Markdown-only), the
methods paper 0, **10 `verify_*.py` scripts**, **over 100 fragment scripts** and
**5 standalone suites**, a Lean 4 spine (`3.complexity_avg_case/lean_mathlib`)
with 11 `Foundation.Complexity` modules, and **61 zero-`sorry` assets** in the
current ledger.

| Start with | Where |
| --- | --- |
| The whole program in one file | [`0.map/mapv4.md`](0.map/mapv4.md) — map + full 1→46 trace |
| Notation, errata, proven ground vs. cleared mirages | [`0.map/mapv2.md`](0.map/mapv2.md) |
| The three targets | `0.map/mapv2.md` §5, restated in Paper 10 |
| Theory spine | Papers 1–10 (`1.admissibility_calculus/` … `10.prefix_cliff/`) |
| Current experimental front | Papers 40–46 |
| Verified status | [`LEAN.md`](LEAN.md), [`THEOREMS_IINVENTORY.md`](THEOREMS_IINVENTORY.md), [`zenodo.md`](zenodo.md) |

Each paper is self-contained: `paper.md`, built `.tex`/`.pdf`, a replication
suite, and where formalized, `Lean/` or `code/` with `L4_*` assets.

**Verification contract.** A claim is *verified* only if its suite passes and
any Lean part compiles with zero `sorry` under the pinned toolchain; it is then
recorded in the theorem ledger. Failed claims move to the refuted ledger.

---

## Contributing

Contributions are measured on **proven theorems**. A Contributor who supplies a
Verified Theorem is credited by name at the theorem statement in the next
manuscript revision and in the Contributors appendix — whether or not they are a
co-author — and recorded permanently in the theorem ledger.

Workflow: propose → freeze the statement → supply proof and artifact → CI →
two independent reviews → ledger → manuscript revision. Co-authorship
thresholds, AI-assistance disclosure, and amendment rules are in
[`BYLAWS.md`](BYLAWS.md).

The three targets above are the highest-value contributions the program can
receive.

---

## License

Manuscripts, figures, and documentation: **CC BY 4.0** ([`LICENSE`](LICENSE)).
Any use must cite *The Admission Calculus*. Code and Lean sources currently
follow the same terms; a permissive software license with a patent grant will be
recorded in `LICENSE-CODE` before external code contributions are accepted.

## Citation

> E. P. Denadai, *The Admission Calculus* (research repository), 2026.
> Manuscript N: `<title>`, `N.<slug>/`.

Corrections, refutations, and missed prior art are as valuable as new theorems.
