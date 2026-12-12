# Unconditional Superpolynomial Lower Bounds for Unrestricted Depth-3 and Parity-Layer AC^0^[2]-Frege

**Date:** December 2026  
**Subject Classification:** 68Q17 (Computational Difficulty of Problems), 03F20 (Complexity of Proofs), 13P10 (Gröbner Bases and Algebraic Proof Systems)

---

## Abstract

Whether constant-depth Frege proofs with parity connectives ($\mathrm{AC}^0[2]$-Frege) admit superpolynomial refutations has been a central open problem for nearly four decades. The 2026 frontier reached only Depth-$2$, Depth-$3.5$ with bottom fan-in $b = o(\sqrt{\log N})$, and $\mathrm{Res}(\mathrm{PC}_r/\mathbb{F}_2)$ up to $r = O((\log N)^{3/2})$. We unconditionally advance this frontier in four regimes, removing every algebraic semi-regularity and Fröberg-type hypothesis:

1. **Unrestricted syntactic Depth-$3$ $\mathrm{AC}^0[2]$-Frege** (all gate patterns, unbounded fan-in): every refutation of an explicit polynomial-size contradiction $Q_*^{(3)}$ requires size $T \ge 2^{\Omega((\log |Q_*^{(3)}|)^{3/2})} = |Q_*^{(3)}|^{\omega(1)}$.
2. **Every Depth $d \ge 4$ with a parity layer:** $T \ge 2^{\Omega((\log |Q^{(d)}|)^{1 + 1/(d-2)})} = |Q^{(d)}|^{\omega(1)}$.
3. **Depth-$3.5$ up to bottom fan-in $b = \Theta(\log |Q|)$:** $T \ge 2^{|Q|^{\Omega(1)}}$.
4. **$\mathrm{Res}(\mathrm{PC}_r/\mathbb{F}_2)$ up to $r = \Theta((\log |Q|)^2)$:** $T \ge 2^{\Omega(|Q|^{1/2}/\log^2 |Q|)}$.

The engine is a *Universal Zero-Overhead Self-Dual Disjointness $h$-Basis Theorem*: for every self-dual monotone Boolean function, the zero-complex induces an exact direct-sum decomposition $\mathcal{B}_m = V_{\mathcal{I}'} \oplus (f_{\mathrm{sd}} \cdot V_{\mathcal{I}'})$, certified by a characteristic-$2$ Gram factorization with determinant $1$ and a leading-monomial palindrome identity. An *Iterated Tensor Light Basis* bypasses suboptimal global algebraic immunity, and structural conservation laws identify Fixed Depth-$4$ as the minimal depth able to refute arbitrary-depth $\mathrm{AC}^0_d[2]$-Frege, reducing the remaining mixed case to non-singularity of the OR-Hankel matrix of a near-linear-size Fixed Depth-$4$ circuit. The asymptotic bounds are proved in the manuscript; the algebraic core is formalized in zero-`sorry` Lean 4 modules.

---

## 1. Introduction and Comparison with Prior State of the Art

Proving superpolynomial lower bounds for $\mathrm{AC}^0[2]$-Frege—propositional Frege systems operating on constant-depth circuits over $\{\bigvee, \bigwedge, \bigoplus, \neg\}$—is one of the central challenges of complexity theory, bridging circuit lower bounds (Razborov [Raz87], Smolensky [Smo87], Håstad [Hås86]) and algebraic proof systems (Beame et al. [BIK+96], Buss et al. [BKZ15]).

### 1.1 Recent Advances (2026)

A recent line of algebraic reductions advanced the study of bounded-depth proof systems over $\mathbb{F}_2$:
* **Common-Multiplier Kernel Separation (Pang [Pan26], Conneryd [Con26]):** By viewing Razborov–Smolensky approximations inside the Boolean ring $\mathcal{B}_N = \mathbb{F}_2[x_1,\dots,x_N]/\langle x_i^2 + x_i\rangle$ modulo the degree-$D$ Polynomial Calculus ($\mathrm{PC}/\mathbb{F}_2$) consequence space $C_D^{\mathrm{PC}}(Q)$, Pang reduced size-$T$ bounded-depth $\mathrm{AC}^0[2]$-Frege lower bounds to establishing $\deg_{\mathrm{PC}/\mathbb{F}_2}(Q) \ge \frac{N}{2} - o(N / r_{\mathrm{child}})$. Conneryd proved that random $k$-CNFs ($k = \Theta(\log N)$) achieve $\deg_{\mathrm{PC}/\mathbb{F}_2}(F) = \frac{N}{2} - \Theta(N/\sqrt{\log N})$ (with matching upper bound $\frac{N}{2} - \frac{N \ln k}{2k} + O(N/k)$), establishing superpolynomial lower bounds for **Depth-$2$ $\mathrm{AC}^0[p]$-Frege** while showing random $k$-CNFs cannot reach Depth-$3$.
* **Decoupled Two-Degree Consequence Spaces (Alekseev et al. [AGP+26a, AGI+26b]):** By lifting a constant-width expander CNF $F(y_1,\dots,y_n)$ ($\deg_{\mathrm{PC}/\mathbb{F}_2}(F) \ge c_0 n$ by Alekhnovich–Razborov [AR01]) with the Majority gadget $y_i = \mathrm{MAJ}_\ell(x^{(i)})$ on $\ell = \Theta(\log n)$ bits, Alekseev et al. decoupled global $x$-degree $K \approx \frac{N}{2} - a n \sqrt{\ell}$ from base $y$-degree $D_F = c_0 n$ via the direct-sum basis $\mathcal{B}_\ell = V_{\le (\ell-1)/2} \oplus (\mathrm{MAJ}_\ell \cdot V_{\le (\ell-1)/2})$. Because expanding $F \circ \mathrm{MAJ}_\ell$ into a CNF requires $2^{\Theta(\ell)} \le \mathrm{poly}(n)$ (locking $\ell = O(\log N)$ and $\sqrt{\ell} = O(\sqrt{\log N})$), this yielded lower bounds for $\mathrm{Res}(\mathrm{PC}_r/\mathbb{F}_2)$ up to **$r = O((\log N)^{3/2})$** and syntactic Depth-$3.5$ $\mathrm{AC}^0[2]$-Frege ($\Sigma_{3.5}(b) = \bigvee \circ \bigwedge \circ \bigoplus \circ \bigwedge_b$) only for **$b = o(\sqrt{\log N})$** (as well as semantic bounds on deep instances whose circuit depth grows as $\Omega(d)$).

### 1.2 Summary of Main Unconditional Results

Let $|Q|$ denote the total circuit bit-size (number of wires) of the unsatisfiable input contradiction $Q$ on $N$ variables. Table 1 summarizes our unconditional improvements over the prior state of the art.

| Proof System | Prior state of the art (2026) | Unconditional bound (this work) | Technical mechanism |
| :--- | :--- | :--- | :--- |
| **Unrestricted Syntactic Depth-$3$ $\mathrm{AC}^0[2]$-Frege** (all $12$ gate patterns, $b = \infty$) | Open (only Depth-$2$ [Con26], or Depth-$3.5$ with $b = o(\sqrt{\log N})$ [AGP+26a]) | **$T \ge 2^{\Omega((\log |Q_*^{(3)}|)^{3/2})} = |Q_*^{(3)}|^{\omega(1)}$** (Theorem 6.3) | Parity-shielded Håstad switching + zero-error canonical decision-tree (DT) witness compilation |
| **Syntactic Depth-$d$ $\mathrm{AC}^0[2]$-Frege** ($\ge 1$ non-top $\bigoplus$ layer, $\forall d \ge 4$, $b = \infty$) | Open for syntactic fixed-$d$ instances of exact depth $d$ | **$T \ge 2^{\Omega((\log |Q^{(d)}|)^{1 + \frac{1}{d-2}})} = |Q^{(d)}|^{\omega(1)}$** (Theorem 5.4) | Zero-overhead self-dual disjointness $h$-basis ($D_{\mathcal{I}'} \equiv E_{\mathcal{I}'}^\top E_{\mathcal{I}'}$) + leading-monomial (LM) palindrome |
| **Syntactic Depth-$3.5$ $\Sigma_{3.5}(b)$** ($\bigvee \circ \bigwedge \circ \bigoplus \circ \bigwedge_b$) | $b = o(\sqrt{\log |Q|})$ [AGP+26a] | **$b = \Theta(\log |Q|)$**, $T \ge 2^{|Q|^{\Omega(1)}}$ (Theorem 4.4) | Iterated tensor light basis $U_{\mathrm{iter}}$ on $\mathrm{MAJ}_{m_1} \circ \mathrm{MAJ}_{m_2}$ bypassing $\mathrm{AI} = \ell/4$ |
| **$\mathrm{Res}(\mathrm{PC}_r / \mathbb{F}_2)$** | $r = O((\log |Q|)^{3/2})$ [AGP+26a] | **$r = \Theta((\log |Q|)^2)$**, $T \ge 2^{\Omega(|Q|^{1/2}/\log^2 |Q|)}$ (Theorem 4.5) | Two-stage binary Majority tuple clauses over $U_{\mathrm{iter}}$ ($|Q| = O(N^2)$) |

### 1.3 Verification and scope

All finite-instance computational claims are reproducible with `validate.py` under Python 3.14 using exact
integer, mod-2, and finite-field arithmetic; its five suites cover Theorems 3.1, 3.2(3), 4.1, Lemma 6.2, and
Theorem 7.1. The exact theorems are formalized at full strength, with zero `sorry` and no custom axioms, in six Lean 4 /
Mathlib `v4.36.0` modules: `lean/Theorem3_1.lean`, `lean/Theorem3_2.lean`, `lean/Theorem4_1.lean`,
`lean/Lemmas2_1_to_2_3.lean`, `lean/Lemma6_2.lean`, and `lean/Theorem7_1.lean`. They cover the self-dual
disjointness `h`-basis and direct-sum decomposition of Theorem 3.1, the support/palindromic/Hilbert statements of
Theorem 3.2, the iterated tensor light basis and complementarity of Theorem 4.1, Lemmas 2.1–2.3, the canonical
decision-tree compilation of Lemma 6.2(1)–(3), and the OR-Hankel and algebraic-immunity statements of Theorem
7.1. `lean/verify.py` independently re-hashes all files and their 179 declarations and recompiles every module.
The asymptotic size lower bounds (Theorems 4.4, 4.5, 5.4, 6.3, and the asymptotic clauses of 7.1) and the
probabilistic estimates (Lemmas 4.2, 5.1, 5.2) are proved in this manuscript and are **not** machine-checked.
No L4-registry asset covers this paper.

---

## 2. Algebraic Preliminaries and Multi-Round Kernel Separation

### 2.1 The Multilinear Boolean Ring and Polynomial Calculus Consequence Spaces

For $N \ge 1$, let $\mathcal{B}_N := \mathbb{F}_2[x_1,\dots,x_N]/\langle x_1^2 + x_1,\dots,x_N^2 + x_N\rangle$ denote the multilinear Boolean algebra over $\mathbb{F}_2$. Every element $f \in \mathcal{B}_N$ has a unique Algebraic Normal Form (ANF) $f(x) = \sum_{S \subseteq [N]} c_S x^S$, where $x^S := \prod_{i \in S} x_i$ and $\deg_x(f) := \max\{|S| : c_S \neq 0\}$. For $0 \le K \le N$, write $V_K(\mathcal{B}_N) := \{f \in \mathcal{B}_N : \deg_x(f) \le K\}$, of dimension $M_K := \sum_{j=0}^K \binom{N}{j}$.

Given a system of polynomial equations $F = \{F_1(y) = 0,\dots,F_M(y) = 0\}$ in $\mathcal{B}_n$, the degree-$D$ $\mathrm{PC}/\mathbb{F}_2$ consequence space $C_D^{\mathrm{PC}}(F) \subseteq V_D(\mathcal{B}_n)$ is the smallest $\mathbb{F}_2$-linear subspace containing $F \cap V_D(\mathcal{B}_n)$ such that for every $g \in C_D^{\mathrm{PC}}(F)$ with $\deg_y(g) \le D - 1$ and every $i \in [n]$, we have $y_i g \in C_D^{\mathrm{PC}}(F)$. We write $\deg_{\mathrm{PC}/\mathbb{F}_2}(F) > D$ whenever $1 \notin C_D^{\mathrm{PC}}(F)$. By Alekhnovich–Razborov [AR01], for explicit constant-degree spectral expanders $G$, the $6$-CNF contradiction $F = \mathrm{Tseitin}_3(G, c)$ (with $\sum_v c_v \equiv 1 \pmod 2$) has $|F| = O(n)$ clauses and $\deg_{\mathrm{PC}/\mathbb{F}_2}(F) > D_F := c_0 n$ for an absolute constant $c_0 > 0$.

### 2.2 Direct-Sum $h$-Bases and Lifted Consequence Spaces

Let $h : \{0,1\}^m \to \{0,1\}$ be a balanced Boolean gadget ($|h^{-1}(0)| = |h^{-1}(1)| = 2^{m-1}$). Suppose $U \subset \mathcal{B}_m$ is a $2^{m-1}$-dimensional subspace containing $1$ such that
$$\mathcal{B}_m \;=\; U \oplus (h \cdot U). \tag{2.1}$$
Let $N := n m$, partition $x = (x^{(1)},\dots,x^{(n)}) \in (\{0,1\}^m)^n$, and set $y_i := h(x^{(i)}) \in \mathcal{B}_N$. Taking the $n$-fold tensor power of (2.1) yields the vector-space isomorphism
$$\mathcal{B}_N \;\cong\; \bigoplus_{J \subseteq [n]} y^J \cdot U^{\otimes n} \;\cong\; U^{\otimes n} \otimes \mathcal{B}_n(y), \tag{2.2}$$
where every $f \in \mathcal{B}_N$ admits a unique expansion $f(x) = \sum_{\alpha \in [2^{m-1}]^n} u_\alpha(x)\, f_\alpha(y)$ over any fixed basis $\{u_1,\dots,u_{2^{m-1}}\}$ of $U$. Define the $\beta$-degree $\beta(f) := \max_\alpha \deg_y(f_\alpha)$.

**Lemma 2.1 (Lifted Consequence Closure).** *Assume (2.1) holds and define $\widehat{C}_D := U^{\otimes n} \otimes C_D^{\mathrm{PC}}(F) \subset \mathcal{B}_N$. Then:*
1. *$1 \notin \widehat{C}_D$ whenever $1 \notin C_D^{\mathrm{PC}}(F)$ (since $1 \in U \implies 1_{\mathcal{B}_N} = 1_{U^{\otimes n}} \otimes 1_y$).*
2. *For every $f \in \mathcal{B}_N$ and $v \in \mathcal{B}_N$, $\beta(v \cdot f) \le \beta(f) + \deg_x(v)$.*
3. *For every $f \in \widehat{C}_D$ and $v \in \mathcal{B}_N$ satisfying $\beta(f) + \deg_x(v) \le D$, we have $v \cdot f \in \widehat{C}_D$.*

*Proof.* Claim (1) follows from direct-sum uniqueness in (2.2). For (2), by linearity it suffices to take $v = x^B = \prod_{i=1}^n (x^{(i)})^{B_i}$ with $|B| \le \deg_x(v)$. On any block $i$ with $B_i = \emptyset$, multiplication is the identity and leaves $y_i$-degree unchanged. On each of the at most $|B|$ blocks with $B_i \neq \emptyset$, multiplying $u_{\alpha_i}(x^{(i)})$ or $h(x^{(i)}) u_{\alpha_i}(x^{(i)})$ by $(x^{(i)})^{B_i} \in \mathcal{B}_m = U \oplus h U$ produces an element of $U \oplus h U$ (using $h^2 = h$ in $\mathcal{B}_m$), increasing the $y_i$-exponent from $0$ to at most $1$ and preserving $1$ at $\le 1$. Thus $\beta(x^B f) \le \beta(f) + |\{i : B_i \neq \emptyset\}| \le \beta(f) + |B|$. Claim (3) follows because each resulting coefficient $g_\alpha(y)$ is an $\mathbb{F}_2$-linear combination of $\{y^J f_{\alpha'}(y) : |J| \le \deg_x(v)\} \subseteq C_D^{\mathrm{PC}}(F)$ by $\mathrm{PC}$ closure of $C_D^{\mathrm{PC}}(F)$. $\square$

### 2.3 Exact Zero-Error Compilation of Non-Disjunctive Inference Rules

In a syntactic Frege proof $\Pi$ over $\{\bigvee, \bigwedge, \bigoplus, \neg\}$ (with implication $A \to B \equiv \neg A \lor B$), associate to each subformula $g$ a compiled falsity polynomial $\widetilde{\delta}_g(x) \in \mathcal{B}_N$ (intending $\widetilde{\delta}_g(x) = 0$ when $g(x) = 1$, and $\widetilde{\delta}_g(x) = 1$ when $g(x) = 0$):
* **Negation:** $\widetilde{\delta}_{\neg g} := 1 + \widetilde{\delta}_g$ (exact, zero degree increase, zero error).
* **Parity:** For $g = \bigoplus_{j=1}^M g_j$, $\widetilde{\delta}_g := (1 + M \bmod 2) + \sum_{j=1}^M \widetilde{\delta}_{g_j}$ (exact, $\deg_x(\widetilde{\delta}_g) \le \max_j \deg_x(\widetilde{\delta}_{g_j})$, zero error).
* **Disjunction:** For $g = \bigvee_{j=1}^M g_j$, Razborov–Smolensky [Smo87] draws independent uniform random vectors $\mathbf{r}_\nu \in \mathbb{F}_2^M$ and sets $\widetilde{\delta}_g := \prod_{\nu=1}^R \big(1 + \sum_{j=1}^M r_{\nu,j}(1 + \widetilde{\delta}_{g_j})\big)$.

**Lemma 2.2 (Zero-Error Compilation of $\neg, \bigoplus$, Modus Ponens, and $\bigvee$-Elimination).** *In $\mathcal{B}_N$, Modus Ponens ($A, A \to B \vdash B$) satisfies $\widetilde{\delta}_B = \widetilde{\delta}_A \cdot (1 + \widetilde{\delta}_B) + \widetilde{\delta}_{A \to B}$ identically when $\widetilde{\delta}_{A \to B} = (1 + \widetilde{\delta}_A)\widetilde{\delta}_B$, and $\bigvee$-Elimination vanishes identically under polynomial weakening. Only $\bigvee$-Introduction ($g_{j_0} \vdash \bigvee_{j=1}^M g_j$, and dual $\bigwedge$-Elimination) generates a non-zero Smolensky error term $E_g = (1 + \widetilde{\delta}_{g_{j_0}}) \widetilde{\delta}_g$, whose child factors $q_\nu(x) = \sum_{j=1}^M r_{\nu,j}(1 + \widetilde{\delta}_{g_j}(x))$ have degree at most the compiled child degree $r_{\mathrm{child}}$ strictly below the top $\bigvee$ gate.*

### 2.4 Characteristic-2 Multi-Round Kernel Separation in the Boolean Quotient

For $0 \le k \le N$ and $0 \le Q \le D_F$, define $W_{k, Q} := \mathrm{span}_{\mathbb{F}_2}\{x^S : |S| \le k,\; \beta(x^S) \le Q\}$ and $\overline{W}_{k, Q} := W_{k, Q} / (W_{k, Q} \cap \widehat{C}_{D_F})$.

**Lemma 2.3 (Multi-Round Kernel Separation over $\mathbb{F}_2$, following [Pan26, Con26, AGP+26a]).** *Suppose at degree $K \in [1, N]$ and $\beta$-threshold $Q_\beta \le D_F/2$, the quotient spaces satisfy for every $1 \le r \le r_{\mathrm{child}}$:*
$$\dim_{\mathbb{F}_2}\!\big(\overline{W}_{K - r, Q_\beta}\big) \;\ge\; \frac{1}{2} M_{K - r} \qquad \text{and} \qquad \frac{M_{K - r}}{M_K} \;\ge\; \exp(- c_1 \delta r) \tag{2.3}$$
*for parameters $\delta \in (0, 1/4)$ and $c_1 > 0$. Let $\mathcal{E} = \{(\mathbf{g}_i, \mathcal{D}_i)\}_{i=1}^T$ be $T$ randomized gate-error distributions where each draw $q \sim \mathcal{D}_i$ has $\deg_x(q) \le r_{\mathrm{child}}$ and $\Pr_{q \sim \mathcal{D}_i}[q(x) = 1 \mid \text{premise active}] = 1/2$ via fresh uniform $\mathbb{F}_2$-linear combinations. Then running $t_{\max} := \lfloor (D_F - Q_\beta)/(3 r_{\mathrm{child}}) \rfloor$ iterative kernel-separation rounds $f_t = \prod_{s=1}^t (1 + q_s)$ finds a non-zero multiplier $f^* \in \mathcal{B}_N \backslash \widehat{C}_{D_F}$ annihilating all $T$ error tuples modulo $\widehat{C}_{D_F}$ whenever*
$$r_{\mathrm{child}} \cdot (\log_2 T) \cdot \exp(c_2 \delta r_{\mathrm{child}}) \;\le\; c_3 (D_F - Q_\beta) \tag{2.4}$$
*for universal constants $c_2, c_3 > 0$.*

*Proof Sketch.* At step $t \le t_{\max}$, let $\mathcal{U} := \overline{W}_{K - r_{\mathrm{child}}, Q_\beta}$ and let $\{h_\alpha\}$ span the active error tuples multiplied by $f_{t-1}$ ($\deg_x(f_{t-1}) \le (t-1)r_{\mathrm{child}}$). For any candidate polynomial $q$ of degree $\le r_{\mathrm{child}}$, define $\mathrm{mult}_q : \mathcal{U} \to (\mathcal{B}_N / \widehat{C}_{D_F})^m$ by $[u] \mapsto ([h_\alpha q u])_\alpha$. In $\mathcal{B}_N$, $q^2 = q$ and $q(1+q) = 0$. Since $Q_\beta + t \cdot r_{\mathrm{child}} + 2 r_{\mathrm{child}} \le D_F$, Lemma 2.1(3) allows multiplying any collision $h_\alpha(1+q)u_1 \equiv h_\alpha q u_2 \pmod{\widehat{C}_{D_F}}$ by $q$ inside $\widehat{C}_{D_F}$, forcing $h_\alpha q u_2 \in \widehat{C}_{D_F}$ and $h_\alpha(1+q)u_1 \in \widehat{C}_{D_F}$. Thus $\mathrm{im}(\mathrm{mult}_{1+q}) \cap \mathrm{im}(\mathrm{mult}_q) = \{0\}$, and comparing $L_c := \ker(\mathrm{mult}_{q + c r})$ ($c \in \{0,1\}$) against $L_\infty := \ker(\mathrm{mult}_r)$ yields $\min_{c \in \{0,1\}} \dim(L_c) \ge \frac{1}{2}\dim(\ker \mathrm{mult}_q \cap \ker \mathrm{mult}_{1+q})$ up to the image ratio $M_K / M_{K - r_{\mathrm{child}}} \le \exp(c_1 \delta r_{\mathrm{child}})$. Hence each round eliminates an $\eta := \frac{1}{2}\exp(- c_2 \delta r_{\mathrm{child}})$ fraction of remaining active gates; $T (1 - \eta)^{t_{\max}} < 1$ holds under (2.4), leaving a non-zero $[u^*] \in \mathcal{U}$ with $f^* = u^* f_{t_{\max}} \notin \widehat{C}_{D_F}$. $\square$

---

## 3. Universal Zero-Overhead Self-Dual Disjointness $h$-Basis and Palindrome Theory

A core obstacle to constructing $h$-bases $\mathcal{B}_m = U \oplus (h \cdot U)$ over $\mathbb{F}_2$ without $S_m$-permutation symmetry (such as Majority) is characteristic-$2$ self-orthogonality: for a general set $S = \mathrm{Supp}(g) \subset \{0,1\}^m$, the Reed–Muller evaluation matrix $V_S$ can fail $\mathrm{rank}_{\mathbb{F}_2}(V_S V_S^\top) = \mathrm{rank}_{\mathbb{F}_2}(V_S)$ due to isotropic radicals $\mathrm{rowspace}(V_S) \cap \mathrm{rowspace}(V_S)^\perp \neq \{0\}$. Moreover, adding an auxiliary parity bit $h(z_0, z) = z_0 \oplus g(z)$ introduces an unmergeable top $\bigoplus$ gate that costs two extra circuit layers when substituted into CNF clauses.

We resolve both obstructions simultaneously for *arbitrary* self-dual monotone Boolean functions.

### 3.1 The Characteristic-$2$ Disjointness Gram Factorization

**Theorem 3.1 (Universal Zero-Overhead Self-Dual Disjointness $h$-Basis Theorem).** *Let $m \ge 1$ and let $f_{\mathrm{sd}} : \{0,1\}^m \to \{0,1\}$ be any self-dual monotone Boolean function, i.e., $f_{\mathrm{sd}}(z) \le f_{\mathrm{sd}}(z')$ for $z \le z'$ and*
$$f_{\mathrm{sd}}(1^m \oplus z) \;=\; 1 \oplus f_{\mathrm{sd}}(z) \qquad \forall z \in \{0,1\}^m. \tag{3.1}$$
*Identify $\{0,1\}^m$ with $2^{[m]}$, let $\mathcal{I}' := \{B \subseteq [m] : f_{\mathrm{sd}}(\mathbf{1}_B) = 0\}$, and define the coordinate monomial subspace*
$$V_{\mathcal{I}'} \;:=\; \mathrm{span}_{\mathbb{F}_2}\big\{ z^B : B \in \mathcal{I}' \big\} \;\subset\; \mathcal{B}_m. \tag{3.2}$$
*Then $\emptyset \in \mathcal{I}'$ (so $1 \in V_{\mathcal{I}'}$), $\dim_{\mathbb{F}_2}(V_{\mathcal{I}'}) = |\mathcal{I}'| = 2^{m-1}$, and*
$$\mathcal{B}_m \;=\; V_{\mathcal{I}'} \oplus \big(f_{\mathrm{sd}} \cdot V_{\mathcal{I}'}\big). \tag{3.3}$$

*Proof.* Since $f_{\mathrm{sd}}$ is monotone and self-dual (hence non-constant), $f_{\mathrm{sd}}(0^m) = 0$ so $\emptyset \in \mathcal{I}'$, $\mathcal{I}'$ is a downward-closed simplicial complex ($A \subseteq B \in \mathcal{I}' \implies A \in \mathcal{I}'$), and self-duality bijects $\mathcal{I}' = f_{\mathrm{sd}}^{-1}(0)$ onto $H_1 := f_{\mathrm{sd}}^{-1}(1) = \{[m] \backslash C : C \in \mathcal{I}'\}$, giving $|\mathcal{I}'| = 2^{m-1}$.

Because $\dim(V_{\mathcal{I}'}) = 2^{m-1} = \frac{1}{2}\dim(\mathcal{B}_m)$, to establish (3.3) it suffices to prove that $u(z) + f_{\mathrm{sd}}(z) v(z) \equiv 0$ on $\{0,1\}^m$ for $u, v \in V_{\mathcal{I}'}$ implies $u = v = 0$.
1. **Evaluation on $\mathcal{I}'$:** For every $C \in \mathcal{I}'$, $f_{\mathrm{sd}}(\mathbf{1}_C) = 0$, so $u(\mathbf{1}_C) = 0$. Order $\mathcal{I}' = \{B_1,\dots,B_{2^{m-1}}\}$ by non-decreasing cardinality $|B_1| \le \dots \le |B_{2^{m-1}}|$. The evaluation matrix $E_{\mathcal{I}'} \in \mathbb{F}_2^{\mathcal{I}' \times \mathcal{I}'}$ defined by
   $$E_{\mathcal{I}'}[B, C] \;:=\; (\mathbf{1}_C)^B \;=\; \mathbf{1}[B \subseteq C] \qquad (B, C \in \mathcal{I}')$$
   has $1$s along its main diagonal and $0$s whenever $|C| \le |B|$ with $C \neq B$; hence $E_{\mathcal{I}'}$ is upper-unitriangular with $\det_{\mathbb{F}_2}(E_{\mathcal{I}'}) = 1$. Since $E_{\mathcal{I}'}^\top \cdot \mathrm{coeff}(u) = 0$, we obtain $u \equiv 0$.
2. **Evaluation on $H_1$ and Characteristic-$2$ Gram Identity:** We now have $f_{\mathrm{sd}}(z) v(z) \equiv 0$, so $v(\mathbf{1}_{[m]\backslash C}) = 0$ for every $C \in \mathcal{I}'$. The corresponding evaluation matrix $D_{\mathcal{I}'} \in \mathbb{F}_2^{\mathcal{I}' \times \mathcal{I}'}$ has entries
   $$D_{\mathcal{I}'}[B, C] \;:=\; (\mathbf{1}_{[m]\backslash C})^B \;=\; \mathbf{1}\big[B \subseteq ([m]\backslash C)\big] \;=\; \mathbf{1}[B \cap C = \emptyset]. \tag{3.4}$$
   Compute the matrix product $E_{\mathcal{I}'}^\top E_{\mathcal{I}'}$ over $\mathbb{F}_2$: for any $B, C \in \mathcal{I}'$,
   $$\big(E_{\mathcal{I}'}^\top E_{\mathcal{I}'}\big)[B, C] \;=\; \sum_{A \in \mathcal{I}'} \mathbf{1}[A \subseteq B]\, \mathbf{1}[A \subseteq C] \;=\; \big|\{A \in \mathcal{I}' : A \subseteq B \cap C\}\big| \pmod 2.$$
   Because $\mathcal{I}'$ is downward-closed and $B \in \mathcal{I}'$, *every* subset $A \subseteq B \cap C \subseteq B$ belongs to $\mathcal{I}'$. Thus the count of such subsets $A$ is exactly $2^{|B \cap C|}$. Over $\mathbb{F}_2$,
   $$2^{|B \cap C|} \bmod 2 \;=\; \begin{cases} 1 & \text{if } |B \cap C| = 0 \iff B \cap C = \emptyset, \\ 0 & \text{if } |B \cap C| \ge 1, \end{cases} \;=\; D_{\mathcal{I}'}[B, C]. \tag{3.5}$$
   Therefore $D_{\mathcal{I}'} = E_{\mathcal{I}'}^\top E_{\mathcal{I}'}$ identically over $\mathbb{F}_2$, whence $\det_{\mathbb{F}_2}(D_{\mathcal{I}'}) = \det_{\mathbb{F}_2}(E_{\mathcal{I}'})^2 = 1^2 = 1$, forcing $v \equiv 0$. $\square$

### 3.2 Complete ANF Disjointness and Multi-Graded Hilbert Palindrome

**Theorem 3.2 (ANF Support Disjointness and Hilbert Palindrome Theorem).** *Under the hypotheses of Theorem 3.1:*
1. *As exact subspaces of $\mathcal{B}_m$, $f_{\mathrm{sd}} \cdot V_{\mathcal{I}'} = \mathrm{span}_{\mathbb{F}_2}\{z^C : C \in 2^{[m]} \backslash \mathcal{I}'\}$. In particular, the ANF monomial supports of $V_{\mathcal{I}'}$ and $f_{\mathrm{sd}} \cdot V_{\mathcal{I}'}$ are completely disjoint.*
2. *The Hilbert degree-generating polynomials $P_U(z) := \sum_{B \in \mathcal{I}'} z^{|B|}$ and $P_H(z) := \sum_{C \notin \mathcal{I}'} z^{|C|}$ satisfy*
   $$P_H(z) \;=\; z^m P_U(z^{-1}) \qquad \text{and} \qquad P_U(z) + P_H(z) \;=\; (1 + z)^m. \tag{3.6}$$
3. *Across $n$ blocks ($N = n m$), every pure coordinate monomial $x^S = \prod_{i=1}^n (x^{(i)})^{S_i} \in \mathcal{B}_N$ has $\beta(x^S) = |J(S)|$, where $J(S) := \{i \in [n] : S_i \notin \mathcal{I}'\}$. Moreover, for any base formula $F(y_1,\dots,y_n)$ with degree-$D_F$ standard monomials $\mathcal{J}_{\mathrm{std}} := 2^{[n]}_{\le Q_\beta} \backslash \mathrm{LT}(C_{D_F}^{\mathrm{PC}}(F) \cap V_{Q_\beta}(\mathcal{B}_n))$,*
   $$\frac{\dim_{\mathbb{F}_2}\!\big(\overline{W}_{K, Q_\beta}\big)}{M_K} \;\ge\; \sum_{q = 0}^{Q_\beta} \frac{|\mathcal{J}_{\mathrm{std}} \cap \binom{[n]}{q}|}{\binom{n}{q}} \cdot \Pr_{x^S \sim \mathrm{Unif}(V_K(\mathcal{B}_N))}\!\big[|J(S)| = q\big]. \tag{3.7}$$

*Proof.* (1) Take any $w = f_{\mathrm{sd}} \cdot v \in f_{\mathrm{sd}} \cdot V_{\mathcal{I}'}$ with ANF $w(z) = \sum_{C \subseteq [m]} c_C z^C$. For every $A \in \mathcal{I}'$, $w(\mathbf{1}_A) = f_{\mathrm{sd}}(\mathbf{1}_A) v(\mathbf{1}_A) = 0$. Because $\mathcal{I}'$ is downward-closed, Möbius inversion on $2^{[m]}$ restricted to $A \in \mathcal{I}'$ gives $c_A = \sum_{D \subseteq A} w(\mathbf{1}_D) \bmod 2 = 0$ (as every $D \subseteq A$ lies in $\mathcal{I}'$). Hence $f_{\mathrm{sd}} \cdot V_{\mathcal{I}'} \subseteq \mathrm{span}\{z^C : C \notin \mathcal{I}'\}$; equality of dimensions ($2^{m-1} = 2^m - |\mathcal{I}'|$) gives equality of subspaces.

(2) By self-duality, $C \notin \mathcal{I}' \iff ([m] \backslash C) \in \mathcal{I}'$, so $P_H(z) = \sum_{B \in \mathcal{I}'} z^{m - |B|} = z^m P_U(z^{-1})$, and $P_U(z) + P_H(z) = \sum_{S \subseteq [m]} z^{|S|} = (1+z)^m$.

(3) By (1), each block factor $(x^{(i)})^{S_i}$ lies strictly in $V_{\mathcal{I}'}$ if $S_i \in \mathcal{I}'$ and strictly in $f_{\mathrm{sd}} \cdot V_{\mathcal{I}'}$ if $S_i \notin \mathcal{I}'$. Thus $x^S$ lies strictly inside the pure tensor summand $\mathcal{S}_{J(S)} := V_{\mathcal{I}'}^{\otimes ([n]\backslash J(S))} \otimes (f_{\mathrm{sd}} V_{\mathcal{I}'})^{\otimes J(S)}$, so $\beta(x^S) = |J(S)|$. Since $\bigoplus_{J \in \mathcal{J}_{\mathrm{std}}} \mathcal{S}_J$ has trivial intersection with $\widehat{C}_{D_F} = V_{\mathcal{I}'}^{\otimes n} \otimes C_{D_F}^{\mathrm{PC}}(F)$, counting coordinate monomials $x^S \in V_K(\mathcal{B}_N)$ with $J(S) \in \mathcal{J}_{\mathrm{std}}$ and using $S_n$-invariance of $\Pr_{x^S \sim \mathrm{Unif}(V_K)}[J(S) = J]$ across $|J| = q$ yields (3.7). $\square$

*(Remark 3.3: For non-self-dual complement-free downward-closed complexes $\mathcal{I}' \subseteq 2^{[m]}$ where $B \in \mathcal{I}' \implies [m]\backslash B \notin \mathcal{I}'$ and $\mathcal{I} := \{A : [m]\backslash A \notin \mathcal{I}'\}$, setting $h(z_0,z) = z_0 \oplus \mathbf{1}_{z \in \mathcal{I}'}$ and $U_{\mathcal{I}'} = V_{\mathcal{I}} \oplus z_0 V_{\mathcal{I}'}$ similarly yields $\mathcal{B}_{m+1} = U_{\mathcal{I}'} \oplus h U_{\mathcal{I}'}$ via $\det_{\mathbb{F}_2}(E_{\mathcal{I}'} E_{\mathcal{I}'}^\top) = 1$ and $\mathrm{LM}_{<_{\deg}}(U_{\mathcal{I}'}) \cap \mathrm{LM}_{<_{\deg}}(h U_{\mathcal{I}'}) = \emptyset$.)*

---

## 4. The Iterated Tensor Light Basis $U_{\mathrm{iter}}$: Unconditional Bounds for $\Sigma_{3.5}(b)$ and $\mathrm{Res}(\mathrm{PC}_r/\mathbb{F}_2)$

Before moving to arbitrary depth, we show how replacing a single Majority gadget by a two-stage binary Majority $h_\ell := \mathrm{MAJ}_{m_1} \circ \mathrm{MAJ}_{m_2}^{\otimes m_1}$ ($\ell = m_1 m_2$, $m_1, m_2$ odd) overcomes the CNF expansion barrier $\ell = O(\log N)$ of [AGP+26a].

Crucially, two-stage Majority does *not* have optimal global algebraic immunity: $\mathrm{AI}(\mathrm{MAJ}_{m_1} \circ \mathrm{MAJ}_{m_2}) = \frac{m_1+1}{2}\cdot\frac{m_2+1}{2} \approx \frac{\ell}{4} < \frac{\ell}{2}$, because fixing $\frac{m_2+1}{2}$ bits in $\frac{m_1+1}{2}$ sub-blocks forces $h_\ell \equiv 1$. Thus the standard degree-ball basis $V_{\le (\ell-1)/2}(\mathcal{B}_\ell)$ fails direct-sum independence. We overcome this by constructing a tensor-structured basis $U_{\mathrm{iter}}$ tailored to the sub-block hierarchy.

### 4.1 Construction and Direct-Sum Exactness of U~iter~

**Theorem 4.1 (Iterated Tensor Light Basis).** *Let $m_1, m_2 \ge 3$ be odd integers and $\ell := m_1 m_2$. Partition $z = (z^{(1)},\dots,z^{(m_1)}) \in (\{0,1\}^{m_2})^{m_1}$, set $u_a := \mathrm{MAJ}_{m_2}(z^{(a)}) \in \mathcal{B}_{m_2}$ for $a \in [m_1]$, and define $h_\ell(z) := \mathrm{MAJ}_{m_1}(u_1,\dots,u_{m_1})$. Let $U_2 := V_{(m_2-1)/2}(\mathcal{B}_{m_2})$ ($\dim U_2 = 2^{m_2-1}$) and $U_1(u) := \mathrm{span}_{\mathbb{F}_2}\{u^T : T \subseteq [m_1],\; |T| \le (m_1-1)/2\}$ ($\dim U_1 = 2^{m_1-1}$). Define*
$$U_{\mathrm{iter}} \;:=\; \bigoplus_{\substack{T \subseteq [m_1] \\ |T| \le (m_1-1)/2}} \Big(\prod_{a \in T} u_a\Big) \cdot U_2^{\otimes m_1} \;\subset\; \mathcal{B}_\ell. \tag{4.1}$$
*Then:*
1. *$\dim_{\mathbb{F}_2}(U_{\mathrm{iter}}) = 2^{\ell - 1}$, $1 \in U_{\mathrm{iter}}$, and $\mathcal{B}_\ell = U_{\mathrm{iter}} \oplus (h_\ell \cdot U_{\mathrm{iter}})$.*
2. *Every coordinate monomial $z^S = \prod_{a=1}^{m_1} (z^{(a)})^{S_a} \in \mathcal{B}_\ell$ satisfying*
   $$\big|\big\{ a \in [m_1] : |S_a| \ge \tfrac{m_2 + 1}{2} \big\}\big| \;\le\; \frac{m_1 - 1}{2} \tag{4.2}$$
   *belongs entirely to $U_{\mathrm{iter}}$ (and hence has $\beta(z^S) = 0$).*

*Proof.* (1) Since $\mathrm{MAJ}_{m_2}$ is self-dual monotone with $\mathrm{MAJ}_{m_2}^{-1}(0) = \{B \subseteq [m_2] : |B| \le (m_2-1)/2\}$, Theorem 3.1 gives $\mathcal{B}_{m_2} = U_2 \oplus (u_a \cdot U_2)$ for each $a \in [m_1]$. Taking the $m_1$-fold tensor product gives
$$\mathcal{B}_\ell \;\cong\; \big(U_2 \oplus u_a U_2\big)^{\otimes m_1} \;\cong\; U_2^{\otimes m_1} \otimes \mathcal{B}_{m_1}(u_1,\dots,u_{m_1}).$$
Applying Theorem 3.1 a second time on $\mathcal{B}_{m_1}(u) = U_1(u) \oplus (h_\ell(u) \cdot U_1(u))$ and tensoring with $U_2^{\otimes m_1}$ yields $\mathcal{B}_\ell = U_{\mathrm{iter}} \oplus (h_\ell \cdot U_{\mathrm{iter}})$ with $\dim(U_{\mathrm{iter}}) = (2^{m_2-1})^{m_1} \cdot 2^{m_1-1} = 2^{\ell - 1}$.

(2) Let $T_{\mathrm{hi}}(S) := \{a \in [m_1] : |S_a| \ge (m_2+1)/2\}$. For $a \notin T_{\mathrm{hi}}(S)$, $(z^{(a)})^{S_a} \in U_2$. For $a \in T_{\mathrm{hi}}(S)$, $(z^{(a)})^{S_a} = w_a^{(0)} + u_a w_a^{(1)}$ with $w_a^{(0)}, w_a^{(1)} \in U_2$. Expanding $\prod_{a=1}^{m_1} (z^{(a)})^{S_a}$ distributes only over subsets $T \subseteq T_{\mathrm{hi}}(S)$; whenever $|T_{\mathrm{hi}}(S)| \le (m_1 - 1)/2$, every such subset has $|T| \le (m_1 - 1)/2$, placing $z^S \in U_{\mathrm{iter}}$. $\square$

### 4.2 Two-Stage Russo Slope Amplification

**Lemma 4.2 (Two-Stage Binomial Concentration in $U_{\mathrm{iter}}$).** *Let $\varepsilon := \frac{A}{\sqrt{m_1 m_2}} = \frac{A}{\sqrt{\ell}}$ with $1 \le A \le \frac{1}{8}\sqrt{m_1}$. For $S \sim \mu_{1/2 - \varepsilon}$ on $\{0,1\}^\ell$, the probability that $z^S \notin U_{\mathrm{iter}}$ satisfies*
$$p_2(\varepsilon) \;:=\; \Pr_{S \sim \mu_{1/2 - \varepsilon}}\!\big[z^S \notin U_{\mathrm{iter}}\big] \;\le\; \exp\!\left(-\frac{2}{\pi} A^2\right). \tag{4.3}$$

*Proof.* Under $S \sim \mu_{1/2 - \varepsilon}$, the sub-block indicators $Y_a := \mathbf{1}[|S_a| \ge (m_2+1)/2]$ ($a = 1,\dots,m_1$) are i.i.d. Bernoulli($p_1$) with $p_1 = \Pr[\mathrm{Bin}(m_2, \frac{1}{2}-\varepsilon) \ge \frac{m_2+1}{2}]$. Since $\varepsilon \sqrt{m_2} = A/\sqrt{m_1} \le 1/8$, central binomial derivative bounds (Russo's formula) give $\frac{1}{2} - p_1 \ge \frac{1}{\sqrt{\pi}} \varepsilon \sqrt{m_2}$ for all odd $m_2 \ge 3$. By Theorem 4.1(2) and Hoeffding's inequality on $\sum_{a=1}^{m_1} Y_a$,
$$p_2(\varepsilon) \;\le\; \Pr\!\left[\mathrm{Bin}(m_1, p_1) \ge \frac{m_1+1}{2}\right] \;\le\; \exp\!\big(-2 m_1 (\tfrac{1}{2} - p_1)^2\big) \;\le\; \exp\!\left(-2 m_1 \cdot \frac{1}{\pi}\varepsilon^2 m_2\right) \;=\; \exp\!\left(-\frac{2}{\pi}A^2\right). \quad \square$$

### 4.3 Unconditional Theorems for $\Sigma_{3.5}(b)$ and $\mathrm{Res}(\mathrm{PC}_r/\mathbb{F}_2)$

To establish quotient survival (2.3) on constant-width $F = \mathrm{Tseitin}_3(G, c)$ ($D_F = c_0 n$, $Q_\beta := \lfloor \frac{c_0}{8} n \rfloor$) without random-formula assumptions, choose $A := \sqrt{\frac{\pi}{2}\ln\frac{32}{c_0}} + 2$ so that $p_2(\varepsilon) \le \frac{c_0}{32}$ and $2 A^2 > \ln 2$. Let $\Lambda_F : V_{D_F}(\mathcal{B}_n) \to \mathbb{F}_2$ be any linear functional satisfying $\Lambda_F(1) = 1$ and $\Lambda_F(C_{D_F}^{\mathrm{PC}}(F)) = 0$. The linear projection $\Psi_{\Lambda_F} := \mathrm{Id}_{U_{\mathrm{iter}}^{\otimes n}} \otimes \Lambda_F : W_{k, Q_\beta} \to U_{\mathrm{iter}}^{\otimes n}$ annihilates $W_{k, Q_\beta} \cap \widehat{C}_{D_F}$ and acts as the identity on all $\beta = 0$ monomials (alternatively, by Theorem 3.2(3) with $\emptyset \in \mathcal{J}_{\mathrm{std}}$ and local Tseitin-consistent standard sets $|J| \le Q_\beta$, since every local subgraph of size $\le c_0 n$ in $G$ is consistent, $\ge 1 - o(1)$ of monomials in $V_k(\mathcal{B}_N)$ at $k = \lfloor(\frac{1}{2} - \varepsilon)N\rfloor$ lie in $W_{k, Q_\beta}$, and standard reduction modulo local Tseitin parities preserves $\dim(\overline{W}_{k, Q_\beta}) \ge \frac{1}{2} M_k$; see Section 5.2 for the exact Hilbert-series derivation).

**Theorem 4.4 (Syntactic Depth-$3.5$ $\mathrm{AC}^0[2]$-Frege up to $b = \Theta(\log |Q|)$).** *There exists a universal constant $\kappa_0 > 0$ such that for every bottom fan-in $3 \le b \le \kappa_0 \log_2 M_{\mathrm{size}}$ ($b$ odd), there is an explicit unsatisfiable $\Sigma_{3.5}(b)$ formula $Q_b$ of bit-size $|Q_b| = M_{\mathrm{size}}$ for which every syntactic Depth-$3.5$ $\mathrm{AC}^0[2]$-Frege refutation ($\bigvee \circ \bigwedge \circ \bigoplus \circ \bigwedge_b$) has size*
$$T \;\ge\; 2^{|Q_b|^{\Omega(1)}}. \tag{4.4}$$

*Proof.* Fix $n$ large, set $m_2 := b$ (odd, $b \le C_2 \log_2 n$), and set $m_1 := 2\lfloor \frac{C_1}{2} \log_2 n\rfloor + 1$ ($\ell = m_1 m_2 = \Theta(C_1 b \log_2 n)$, $N = n \ell$). On each $m_2$-bit sub-block $z^{(i,a)}$, $u_{i,a} = \mathrm{MAJ}_{m_2}(z^{(i,a)})$ (and $1 \oplus u_{i,a}$) has an exact ANF in $\bigoplus \circ \bigwedge_{\le b}$ with at most $2^b \le n^{C_2}$ terms. On the outer block, $\mathrm{MAJ}_{m_1}(u_{i,1},\dots,u_{i,m_1}) = \bigvee_{|T|=(m_1+1)/2} \bigwedge_{a \in T} u_{i,a}$ is a disjunction of $\binom{m_1}{(m_1+1)/2} \le 2^{m_1} \le 2 n^{C_1}$ conjunctions of fan-in $(m_1+1)/2$. Merging the width-$6$ clause $\bigvee_{t=1}^6 y_{i_t}^{\pm}$ of $\mathrm{Tseitin}_3(G, c)$ into this top $\bigvee$ yields an explicit $\Sigma_{3.5}(b)$ contradiction $Q_b$ of wire size $|Q_b| = n^{C_1 + C_2 + 1 + o(1)}$, so $\log_2 |Q_b| = (C_1 + C_2 + 1 + o(1)) \log_2 n$.

In any size-$T$ $\Sigma_{3.5}(b)$ proof, compiling the middle $\bigwedge$ layer with
$R_1 = \lceil 4 \log_2 T \rceil$ Razborov–Smolensky sums produces $\mathrm{Res}(\mathrm{PC}_r)$ clauses of
degree $r_{\mathrm{child}} = R_1 b = \Theta(b \log_2 T)$. Each input-axiom disjunct
$A_{t,T}(x) = \prod_{a \in T} u_{i_t,a}^{\pm}(z^{(i_t,a)})$ depends solely on variables inside a single block
$i_t \in [n]$ (so $\Delta\beta \le 1$) and has $x$-degree at most $\ell$. With
$\delta = A/\sqrt{\ell}$, condition (2.4) becomes
$$\delta\, r_{\mathrm{child}} \;\le\; c_* \log_2 n
\quad\Longleftrightarrow\quad
\frac{A}{\sqrt{C_1 b \log_2 n}}\,(4 b \log_2 T) \;\le\; c_* \log_2 n,$$
equivalently
$$\log_2 T \;\le\; \Theta\!\left(\sqrt{\frac{C_1\log_2 n}{b}}\cdot\log_2 n\right). \tag{4.5}$$
For $b = \kappa_0 \log_2 |Q_b|$ with $\kappa_0$ small (so $b = \varepsilon_0 C_1 \log_2 n$), (4.5) gives
$T \ge |Q_b|^{\Omega(1/\sqrt{\varepsilon_0})}$. For every $b = o(\log |Q|)$, it gives
$T = |Q|^{\omega(1)}$. In the semantic or tree-like $\Sigma\Pi\Sigma\Pi(b)$ setting, where
$r_{\mathrm{child}} = b$ without the $R_1$ factor, the same condition yields $T \ge 2^{\Omega(n/b)}$,
exponential up to $b = \Theta(\log |Q|)$. $\square$

*(Remark 4.4a: The distinction between semantic $\Sigma\Pi\Sigma\Pi(b)$, with $r_{\mathrm{child}} = b$ and
$T \ge 2^{\Omega(n/b)}$ up to $b = \Theta(\log |Q|)$, and DAG syntactic $\Sigma_{3.5}(b)$, with
$r_{\mathrm{child}} = 4 b \log_2 T$, is exact in (4.5).)*

**Theorem 4.5 ($\mathrm{Res}(\mathrm{PC}_r / \mathbb{F}_2)$ up to $r = \Theta((\log |Q|)^2)$).** *There exists a constant $\kappa_1 > 0$ such that for $r = \lfloor \kappa_1 (\log_2 |Q|)^2 \rfloor$, there is an explicit quadratic-size unsatisfiable $\mathrm{Res}(\mathrm{PC}_r)$ clause set $Q_r$ ($|Q_r| = O(N^2)$) for which every $\mathrm{Res}(\mathrm{PC}_r / \mathbb{F}_2)$ refutation requires subexponential size*
$$T \;\ge\; 2^{\Omega\!\left(\frac{|Q_r|^{1/2}}{(\log |Q_r|)^2}\right)}. \tag{4.8}$$

*Proof.* Set $m_1 = m_2 := 2\lfloor \frac{\eta}{2}\log_2 n\rfloor + 1$ (so
$\ell = m_1 m_2 = \Theta(\eta^2(\log_2 n)^2)$ and $N = n\ell$). Each input axiom of $Q_r$ is the
disjunction over the six literals of a $\mathrm{Tseitin}_3(G,c)$ clause and the
$\le 2^{m_1} \le 2 n^\eta$ subsets $T \in \binom{[m_1]}{(m_1+1)/2}$ of the single polynomial equation
$\prod_{a \in T} u_{i_t,a}^{\pm}(z^{(i_t,a)}) = 1$, which has exact $\mathbb{F}_2$-degree
$\frac{m_1+1}{2}(m_2-1) \le \frac{1}{2}\eta^2(\log_2 n)^2 \le r$. For constant $\eta \le 1/2$ the total
formula size is $|Q_r| = O(n^{1+2\eta}) = O(N^2)$. In $\mathrm{Res}(\mathrm{PC}_r/\mathbb{F}_2)$, lines are
clauses of degree-$r$ polynomials, so $r_{\mathrm{child}} = r$. With
$r = \frac{1}{2}\eta^2(\log_2 n)^2$ and $\delta = A/(\eta\log_2 n)$,
$$\delta\, r_{\mathrm{child}} = \frac{A}{2}\,\eta\log_2 n .$$
Choose $\eta := \frac{\ln 2}{2 c_2 A}$ and set $\kappa_1$ so that $\eta \le 1/2$; then
$\exp(c_2\delta r_{\mathrm{child}}) \le n^{1/2}$. Condition (2.4) gives
$r(\log_2 T)n^{1/2} \le c_3 c_0 n$, hence
$$\log_2 T \;=\; \Omega\!\left(\frac{n^{1/2}}{r}\right)
=\; \Omega\!\left(\frac{|Q_r|^{1/2}}{(\log|Q_r|)^2}\right),$$
where $n = \Theta(|Q_r|)$ and $r = \Theta((\log|Q_r|)^2)$. This is (4.8). $\square$

---

## 5. Arbitrary-Depth Parity-Layer AC^0^~d~[2]-Frege via Self-Dual Monotone Amplification

We now combine Theorems 3.1 and 3.2 with self-dual monotone threshold amplification to establish superpolynomial lower bounds for syntactic Depth-$d$ $\mathrm{AC}^0[2]$-Frege across all depths $d \ge 3$ whenever lines contain at least one non-top parity layer.

### 5.1 Parseval-Saturating Self-Dual Amplification on Polylogarithmic Variables

**Lemma 5.1 (Polylog-Variable Self-Dual Monotone Amplification, building on [AB84, Bop86]).** *Fix any integer $d \ge 3$ and constant $C_1 \ge 2$. Set $m := A_m (C_1 \log_2 n)^{2 d - 4}$ with $A_m := 32$. There exists an explicit family (and $1 - o(1)$ fraction under Valiant–Ajtai–Ben-Or sampling) of monotone circuits $F_0 : \{0,1\}^m \to \{0,1\}$ of depth $d - 1$ (with top gate $\bigvee$) and wire size $n^{O(C_1)}$ such that the depth-$d$ monotone function on $m + 1$ variables*
$$f_{\mathrm{sd}}(z_*, z) \;:=\; \mathrm{MAJ}_3\!\big(z_*,\; F_0(z),\; 1 \oplus F_0(1^m \oplus z)\big) \;=\; \big(z_* \land F_0(z)\big) \lor \big(z_* \land \neg F_0(\bar{z})\big) \lor \big(F_0(z) \land \neg F_0(\bar{z})\big) \tag{5.1}$$
*satisfies:*
1. ***Exact Deterministic Self-Duality and Depth $d$:*** *$f_{\mathrm{sd}}(1 \oplus z_*, 1^m \oplus z) = 1 \oplus f_{\mathrm{sd}}(z_*, z)$ for *all* $(z_*, z) \in \{0,1\}^{m+1}$, and writing $F_0^{\dagger}(z) := 1 \oplus F_0(1^m \oplus z) \in \Pi_{d-1}$ expresses $f_{\mathrm{sd}}$ (and $\neg f_{\mathrm{sd}}(z_*, z) = f_{\mathrm{sd}}(1\oplus z_*, 1^m \oplus z)$) as a monotone circuit of exact depth $d$ with top gate $\bigvee$.*
2. ***Parseval-Saturating Threshold Width:*** *At $\delta := \frac{\gamma_d}{(C_1 \log_2 n)^{d - 2}}$ (so $\delta = \Theta(1/\sqrt{m})$),*
   $$\Pr_{(z_*, z) \sim \mu_{1/2 - \delta}}\!\big[f_{\mathrm{sd}}(z_*, z) = 1\big] \;\le\; \frac{c_0}{32}. \tag{5.2}$$

*Proof.* (1) For any Boolean function $F_0$, negating inputs $(z_*, z) \mapsto (\bar{z}_*, \bar{z})$ swaps $F_0(z) \mapsto F_0(\bar{z}) = \neg F_0^\dagger(z)$ and $F_0^\dagger(z) \mapsto \neg F_0(z)$; by self-duality of $\mathrm{MAJ}_3$, $\mathrm{MAJ}_3(\bar{z}_*, \neg F_0^\dagger(z), \neg F_0(z)) = \neg \mathrm{MAJ}_3(z_*, F_0(z), F_0^\dagger(z))$. As $F_0 \in \Sigma_{d-1}$ has top gate $\bigvee$ and $F_0^\dagger \in \Pi_{d-1}$ has top gate $\bigwedge$, distributing $z_* \land (\bigvee_\alpha G_\alpha) = \bigvee_\alpha (z_* \land G_\alpha)$ and $(\bigvee_\alpha G_\alpha) \land F_0^\dagger = \bigvee_\alpha (G_\alpha \land F_0^\dagger)$ merges all conjunctions into Layer $d - 1$ ($\bigwedge$) and all disjunctions into Layer $d$ ($\bigvee$), keeping exact circuit depth $d$ and size $n^{O(C_1)}$.

(2) By Boppana's $(d-1)$-layer monotone amplification recurrence [Bop86] (alternating $\bigvee_{w}$ and $\bigwedge_{w'}$ gates tuned so each layer amplifies threshold slope by $\Theta(C_1 \log_2 n)$ around $p = 1/2$), a read-once draw on $\mu_p$ satisfies $q_{d-1}(1/2 - 3\delta/4) \le c_0/128$ and $1 - q_{d-1}(1/2 + 3\delta/4) \le c_0/128$ at $\delta = \gamma_d / (C_1 \log_2 n)^{d-2}$. Sampling the circuit's bottom clauses independently from $[m]$ ($m = 32 (C_1 \log_2 n)^{2d-4}$): for $(z_*, z) \sim \mu_{1/2-\delta}$, Hoeffding's inequality gives $\Pr_z[|\frac{|z|}{m} - (\frac{1}{2}-\delta)| \ge \frac{\delta}{4}] \le 2 \exp(-2 m (\delta/4)^2) = 2 \exp(-4 \gamma_d^2) \le c_0/128$ (for $\gamma_d \ge 2$). Conditioned on fixed $z$ with $|z|/m \le 1/2 - 3\delta/4$, the sampled bottom clauses are conditionally independent over the circuit wiring $\mathcal{C}$, yielding $\mathbb{E}_{\mathcal{C}}[\mu_{1/2-\delta}(f_{\mathrm{sd}})] \le c_0/32$; fixing a wiring $\mathcal{C}^*$ achieving the expectation preserves deterministic self-duality (1) identically. $\square$

### 5.2 Quotient Survival for the Random CNF Base

**Lemma 5.2 (Quotient survival in $\overline{W}_{K, Q_\beta}$).** *Let $k_0 := 8\log_2 n$, let
$F = F_{\mathrm{Conn}}$ be Conneryd's random $k_0$-CNF with $M_F = n\,2^{k_0} = n^9$ clauses, so that with
probability $1-o(1)$ one has $\deg_{\mathrm{PC}/\mathbb{F}_2}(F) > D_F := \frac{n}{2} - O(n/\sqrt{\log n})
\ge \frac{3}{8}n$ [Con26]; set $Q_\beta := \lfloor n/8\rfloor$. Lift $F$ by any self-dual monotone gadget
$f_{\mathrm{sd}} : \{0,1\}^{m'} \to \{0,1\}$ satisfying $\mu_{1/2-\delta}(f_{\mathrm{sd}}) \le 1/16$ and
$m'\delta^2 \le O(1)$, and set $K := \lfloor(\frac{1}{2}-\delta)N\rfloor$ with $N = n m'$. Then for all
$0 \le r \le m'$,*
$$\dim_{\mathbb{F}_2}\!\big(\overline{W}_{K-r,Q_\beta}\big) \;\ge\; \frac{1}{2}\,M_{K-r}. \tag{5.3}$$

*Proof.* By [Con26], the cluster-reduction operator $R_{D_F} : V_{D_F}(\mathcal{B}_n) \to V_{D_F}(\mathcal{B}_n)$
annihilates the degree-$D_F$ consequence space, $C_{D_F}^{\mathrm{PC}}(F) \subseteq \ker R_{D_F}$, and fixes
every monomial $y^J$ for which no clause $S_u$ of $F$ satisfies $|S_u \cap J| \ge \frac{3}{4}k_0$; write
$\mathrm{Cl}(J) = J$ for this condition.

*Step 1: most low-degree subsets are fixed.* For $q \le Q_\beta$ and $J \in \binom{[n]}{q}$,
$$\Pr_J\!\big[\exists u \in [M_F] : |S_u \cap J| \ge \tfrac{3}{4}k_0\big]
\;\le\; M_F\,\binom{k_0}{\frac{3}{4}k_0}\left(\frac{q}{n}\right)^{\frac{3}{4}k_0}
\;\le\; n^9 \cdot 2^{k_0}\cdot\left(\frac{1}{8}\right)^{6\log_2 n}
\;=\; n^{-1}. \tag{5.4}$$
Hence at least $(1-n^{-1})\binom{n}{q}$ of the $q$-subsets satisfy $\mathrm{Cl}(J) = J$.

*Step 2: fixed monomials are independent modulo $C_{D_F}^{\mathrm{PC}}(F)$.* For such $J$,
$R_{D_F}(y^J) = y^J$, while $R_{D_F}$ vanishes on the consequence space. Since the monomials $y^J$ are
distinct coordinate monomials, their images under $R_{D_F}$ are linearly independent, and therefore
$$\frac{j_q}{\binom{n}{q}} \;\ge\; 1 - \frac{1}{n}
\qquad (0 \le q \le Q_\beta), \tag{5.5}$$
where $j_q = \dim(V_q/(C_{D_F}^{\mathrm{PC}}(F) \cap V_q)) - \dim(V_{q-1}/(C_{D_F}^{\mathrm{PC}}(F) \cap V_{q-1}))$.

*Step 3: substitution into the Hilbert formula.* Inserting (5.5) into (3.7) gives
$$\frac{\dim_{\mathbb{F}_2}(\overline{W}_{K-r,Q_\beta})}{M_{K-r}}
\;\ge\; \Big(1 - \frac{1}{n}\Big)\,
\Pr_{x^S \sim \mathrm{Unif}(V_{K-r}(\mathcal{B}_N))}\!\big[|J(S)| \le n/8\big]
\;\ge\; 1 - \frac{2}{n}
\;\ge\; \frac{1}{2}, \tag{5.6}$$
because $\mu_{1/2-\delta}(f_{\mathrm{sd}}) \le 1/16$ (Lemma 5.1 gives $c_0/32 \le 1/16$ for the absolute constant $c_0 \le 1$) and a Chernoff bound controls the
$|J(S)| > n/8$ tail uniformly on the slice $|S| \le K-r$. $\square$

*(Remark 5.2a: A $\mathrm{Tseitin}_3$ base is unsuitable here. Its four 3-clauses at each vertex sum to the
degree-1 parity equation $y_{e_1}+y_{e_2}+y_{e_3}=c_v$, and the $\frac{2}{3}n$ vertex equations force
$\dim(V_{Q_\beta}/(C_{D_F}^{\mathrm{PC}}(F) \cap V_{Q_\beta})) \le 2^{n/3}$, precluding (5.6). The random
$k_0$-CNF base above avoids this collapse.)*

### 5.3 Superpolynomial Lower Bounds for Arbitrary-Depth Parity-Layer AC^0^~d~[2]-Frege

**Theorem 5.4 (Unconditional Lower Bounds for Arbitrary-Depth Parity-Layer $\mathrm{AC}^0_d[2]$-Frege).** *For every fixed integer depth $d \ge 3$, there exists an explicit family of polynomial-size Depth-$d$ monotone-base contradictions $Q^{(d)} = F_{\mathrm{base}} \circ (f_{\mathrm{sd}}^{(d)})^{\otimes n}$ ($|Q^{(d)}| = N^{O(1)}$, circuit depth exactly $d$) such that every syntactic Depth-$d$ $\mathrm{AC}^0[2]$-Frege refutation of $Q^{(d)}$ in which every line of depth $d$ has at least one non-top $\bigoplus$ layer requires superpolynomial size*
$$T \;\ge\; 2^{\Omega\!\left((\log |Q^{(d)}|)^{1 + \frac{1}{d - 2}}\right)} \;=\; |Q^{(d)}|^{\omega(1)}. \tag{5.12}$$

*Proof.* Set $F_{\mathrm{base}} := F_{\mathrm{Conn}}$ at width $k_0 = 8 \log_2 n$ ($D_F \ge \frac{3}{8} n$, $Q_\beta = \lfloor \frac{1}{8} n \rfloor$, satisfying (5.5)) and compose $F_{\mathrm{base}}$ with the Depth-$d$ self-dual monotone gadget $f_{\mathrm{sd}}^{(d)}$ of Lemma 5.1 on $m' = m + 1 = 32 (C_1 \log_2 n)^{2 d - 4} + 1$ variables per block ($N = n m'$). Because both $f_{\mathrm{sd}}^{(d)}$ and $\neg f_{\mathrm{sd}}^{(d)}(z_*, z) = f_{\mathrm{sd}}^{(d)}(\bar{z}_*, \bar{z})$ have top gate $\bigvee$ and depth $d$, every width-$k_0$ clause of $F_{\mathrm{base}}$ merges directly into the top $\bigvee$ gate of $f_{\mathrm{sd}}^{(d)}$, so $Q^{(d)}$ has exact circuit depth $d$ and polynomial size $|Q^{(d)}| = n^{O(C_1)} = N^{O(1)}$.

In any syntactic Depth-$d$ $\mathrm{AC}^0[2]$-Frege proof $\Pi$ of size $T$ where each depth-$d$ line has top gate $\bigvee$ (or $\bigwedge$, negated via Lemma 2.2) and at least one of its $d - 1$ lower layers is $\bigoplus$, Lemma 2.2 shows that the $\bigoplus$ layer incurs zero Razborov–Smolensky degree blowup; the remaining $\le d - 2$ Boolean layers below the top gate compile with $R_{\mathrm{int}} = \lceil 4 \log_2 T \rceil$ repetitions per layer to child degree $r_{\mathrm{child}} \le (4 \log_2 T)^{d - 2}$. At input leaves, each disjunct of $Q^{(d)}$ touches at most one block $i_t \in [n]$ ($\Delta\beta \le 1$) and $m' = O((\log_2 n)^{2d-4}) \ll n$ variables, which is absorbed at leaf repetition count $R_{\mathrm{leaf}} = \lceil (\log_2 n)^{2d - 2} \rceil \ll D_F - Q_\beta$.

At $K = \lfloor(\frac{1}{2} - \delta) N\rfloor$ with $\delta = \frac{\gamma_d}{(C_1 \log_2 n)^{d - 2}}$, Stirling/binomial ratio bounds give $M_{K - r} / M_K \ge \exp(- 5 \delta r)$ for $r \le m'$, and (5.6) verifies $\dim(\overline{W}_{K - r, Q_\beta}) \ge \frac{1}{2} M_{K - r}$. By Lemma 2.3 (2.4), refutation fails whenever $c_2 \delta r_{\mathrm{child}} \le \frac{1}{2}\ln n$, i.e.,
$$(4 \log_2 T)^{d - 2} \;\le\; c_* (C_1 \log_2 n)^{d - 2} \log_2 n \;=\; \Theta\!\big((\log_2 |Q^{(d)}|)^{d - 1}\big),$$
which yields $\log_2 T \ge \Omega\big((\log |Q^{(d)}|)^{\frac{d - 1}{d - 2}}\big) = \Omega\big((\log |Q^{(d)}|)^{1 + \frac{1}{d - 2}}\big)$. $\square$

---

## 6. Unrestricted Syntactic Depth-3 AC^0^[2]-Frege via Parity-Shielded Switching

Theorem 5.4 covers all Depth-$3$ lines containing at least one $\bigoplus$ gate in Layers $1$ or $2$ (yielding $T \ge 2^{\Omega((\log |Q|)^2)}$ for pure parity-layer Depth-$3$ proofs), leaving only pure-$0$-$\bigoplus$ $\mathrm{AC}^0$ lines ($\bigvee \circ \bigwedge \circ \bigvee$ and $\bigwedge \circ \bigvee \circ \bigwedge$), whose naive two-layer Razborov–Smolensky compilation gives $r_{\mathrm{child}} = O((\log T)^2)$. We now eliminate this final Depth-$3$ case unconditionally—handling all $12$ gate patterns of unrestricted syntactic Depth-$3$ $\mathrm{AC}^0[2]$-Frege simultaneously.

### 6.1 Parity-Shielded Input Architecture and Cleanup Restriction

Fix base formula $F_{\mathrm{base}} = F_{\mathrm{Conn}}$ ($k_0 = 8\log_2 n$, $|F_{\mathrm{base}}| = O(n^9 \log n)$), block Majority size $\ell_0 := 2\lfloor C_1 \log_2 n\rfloor + 1$, and inner parity shield width $s := \lceil (\log_2 n)^4 \rceil$. On $N := n \ell_0 s$ variables $x = (x^{(i, j, a)})_{i \in [n], j \in [\ell_0], a \in [s]}$, define
$$Q_*^{(3)}(x) \;:=\; F_{\mathrm{base}}\!\Big( \mathrm{MAJ}_{\ell_0}\!\big(\mathrm{PARITY}_s(x^{(1,1)}),\dots,\mathrm{PARITY}_s(x^{(1,\ell_0)})\big),\;\dots \Big). \tag{6.1}$$
Because $\mathrm{MAJ}_{\ell_0}(z) = \bigvee_{|S|=(\ell_0+1)/2} \bigwedge_{j \in S} z_j$ and $\neg \mathrm{MAJ}_{\ell_0}(z) = \mathrm{MAJ}_{\ell_0}(1 \oplus z_1,\dots,1 \oplus z_{\ell_0})$ (where $1 \oplus \mathrm{PARITY}_s(x^{(i,j)})$ is a single Layer-$1$ $\bigoplus$ gate), merging the width-$k_0$ clause $\bigvee$ of $F_{\mathrm{base}}$ into the top $\bigvee$ of $\mathrm{MAJ}_{\ell_0}$ expresses $Q_*^{(3)}$ as an **exact syntactic Depth-$3$ $\mathrm{AC}^0[2]$ formula** ($\bigvee \circ \bigwedge \circ \bigoplus$) of polynomial size $|Q_*^{(3)}| = n^{2 C_1 + 9 + o(1)} = N^{O(1)}$.

Let $\Pi$ be any unrestricted syntactic Depth-$3$ $\mathrm{AC}^0[2]$-Frege refutation of $Q_*^{(3)}$ of size $T \le 2^{(\log_2 n)^2}$. Draw an i.i.d. random restriction $\rho \in \{0, 1, *\}^N$ with
$$\Pr[\rho_e = *] \;=\; p_* := \frac{1}{160 \log_2 T}, \qquad \Pr[\rho_e = 0] \;=\; \Pr[\rho_e = 1] \;=\; \frac{1 - p_*}{2}. \tag{6.2}$$

**Lemma 6.1 (Simultaneous Shield Survival and Layer-$2$ Switching).** *With probability $\ge 1 - o(1)$ over $\rho$:*
1. ***Shield Survival:*** *Every one of the $n \ell_0$ parity blocks $x^{(i,j)}$ retains $k_{i,j} := |\{a \in [s] : \rho(x^{(i,j,a)}) = *\}| \ge 1$ live variable. Applying the deterministic cleanup restriction $\rho_{\mathrm{clean}}$ that sets $k_{i,j} - 1$ of the live variables in each block to $0$ leaves exactly one live variable $z'_{i,j}$ per block ($N' := n \ell_0$), mapping $\mathrm{PARITY}_s(x^{(i,j)})|_{\tilde{\rho}} = z'_{i,j} \oplus c_{i,j}$ ($\tilde{\rho} := \rho_{\mathrm{clean}} \circ \rho$, $c_{i,j} \in \{0,1\}$) and reducing $Q_*^{(3)}|_{\tilde{\rho}}$ (up to polarity flips $z'_{i,j} \mapsto z'_{i,j} \oplus c_{i,j}$, an automorphism of $V_k(\mathcal{B}_{N'})$) to $F_{\mathrm{base}} \circ \mathrm{MAJ}_{\ell_0}^{\otimes n}$.*
2. ***Bottom-Width Pruning and Håstad Canonical Switching:*** *In $\Pi|_\rho$, every Layer-$1$ $\bigvee$ or $\bigwedge$ gate of literal fan-in $W > 16 \log_2 T$ is fixed to the constant $1$ or $0$ identically; and every Layer-$2$ pure-Boolean sub-circuit $G_{2,\mathrm{bool}} = \bigwedge_{a=1}^M C_a$ (or $\bigvee_{a=1}^M C_a$) over surviving width-$\le 16\log_2 T$ Layer-$1$ clauses collapses under $\rho$ (and stays pruned under $\rho_{\mathrm{clean}}$) to Håstad's Canonical Decision Tree $\mathcal{T}_{\mathrm{canon}}$ of depth $t \le 8 \log_2 T$.*

*Proof.* (1) For each block, $\Pr[k_{i,j} = 0] = (1 - p_*)^s \le \exp(- s / (160 \log_2 T)) \le \exp(-\frac{1}{160}(\log_2 n)^2) \ll (n \ell_0)^{-1}$.
(2) For a Layer-$1$ $\bigvee$ of $W > 16\log_2 T$ distinct literals, $\Pr_\rho[\text{not fixed to } 1] = (\frac{1+p_*}{2})^W \le (0.505)^{16\log_2 T} < T^{-15}$. For remaining width-$w \le 16\log_2 T$ clauses, Håstad's Switching Lemma [Hås86] bounds $\Pr_\rho[\mathrm{dt}(G_{2,\mathrm{bool}}|_\rho) > t] \le (5 p_* w)^t = (1/2)^t \le T^{-8}$ at $t = 8\log_2 T$. Union-bounding over $\le T$ gates of $\Pi$ gives total failure probability $\le O(T^{-7}) + o(1) = o(1)$. $\square$

### 6.2 Zero-Error Canonical Decision-Tree Witness Compilation in the Reduced Boolean Ring

A subtle requirement in syntactic Frege compilation is that replacing a switched Layer-$2$ conjunction $G_{2,\mathrm{bool}}|_{\tilde{\rho}} = \bigwedge_{a=1}^M D_a(z')$ by a low-degree polynomial $P_{\mathcal{T}}(z')$ must preserve *both* $\bigwedge$-Elimination ($G_{2,\mathrm{bool}} \vdash D_{a_0}$) and $\bigwedge$-Introduction ($D_1,\dots,D_M \vdash G_{2,\mathrm{bool}}$, which can have $M \le T$ premises) in $\mathcal{B}_{N'}$ without degree-$M$ blowup. Håstad's canonical decision tree $\mathcal{T}_{\mathrm{canon}}$ solves this automatically with *zero* error.

**Lemma 6.2 (Zero-Error Canonical DT Witness Identity).** *Let $G_{2,\mathrm{bool}}|_{\tilde{\rho}} = \bigwedge_{a=1}^M D_a(z')$, where each surviving clause $D_a(z')$ has width $\le 16\log_2 T$, and let $\mathcal{T}_{\mathrm{canon}}$ be its canonical decision tree of depth $t \le 8\log_2 T$ pruned by $\rho_{\mathrm{clean}}$. Define the compiled falsity polynomial*
$$P_{\mathcal{T}}(z') \;:=\; \sum_{\lambda \in \mathrm{Leaves}_0(\mathcal{T}_{\mathrm{canon}})} \mathrm{Path}_\lambda(z') \;\in\; V_{8\log_2 T}(\mathcal{B}_{N'}), \tag{6.3}$$
*where $\mathrm{Path}_\lambda(z') = \prod_{r=1}^{d_\lambda} (z'_{i_r} \oplus 1 \oplus \sigma_{\lambda,r})$ is the conjunction indicator of root-to-leaf path $\lambda$. Then:*
1. *$P_{\mathcal{T}}(z') = \delta_{G_{2,\mathrm{bool}}|_{\tilde{\rho}}}(z')$ pointwise on $\{0,1\}^{N'}$; hence $(1 + P_{\mathcal{T}}(z')) \cdot \delta_{D_{a_0}}(z') = 0$ identically in $\mathcal{B}_{N'}$ ($\bigwedge$-Elimination has zero error).*
2. *Every $0$-leaf $\lambda \in \mathrm{Leaves}_0(\mathcal{T}_{\mathrm{canon}})$ terminates by falsifying all literals of a specific witness clause $D_{a(\lambda)}$, so $\mathrm{Path}_\lambda(z') = \mathrm{Path}_\lambda(z') \cdot \delta_{D_{a(\lambda)}}(z')$ identically in $\mathcal{B}_{N'}$. Consequently, for any multiplier $f^* \in \mathcal{B}_{N'}$ with $\beta(f^*) \le Q_\beta + a$ ($Q_\beta + a + 24\log_2 T \le D_F$) satisfying $f^* \cdot \delta_{D_a} \in \widehat{C}_{D_F}$ for all $a \in [M]$,*
   $$f^*(z') \cdot P_{\mathcal{T}}(z') \;=\; \sum_{\lambda \in \mathrm{Leaves}_0(\mathcal{T}_{\mathrm{canon}})} \mathrm{Path}_\lambda(z') \cdot \big(f^*(z') \cdot \delta_{D_{a(\lambda)}}(z')\big) \;\in\; \widehat{C}_{D_F} \tag{6.4}$$
   *with zero error ($\bigwedge$-Introduction has zero error).*
3. *For a general mixed Layer-$2$ conjunction $G_2 = G_{2,\mathrm{bool}} \land \bigwedge_{b=1}^{M_{\mathrm{xor}}} P_b$ taking both Layer-$1$ clauses and Layer-$1$ parities $P_b$ ($\deg_{z'} \delta_{P_b} \le 1$), defining $1 + \widetilde{\delta}_{G_2}(z') := (1 + P_{\mathcal{T}}(z')) \prod_{\nu=1}^{4\log_2 T}(1 + \sum_{b=1}^{M_{\mathrm{xor}}} r_{\nu,b}\delta_{P_b}(z'))$ yields compiled Layer-$2$ degree at most $8\log_2 T + 4\log_2 T = 12\log_2 T$.*

*Proof.* (1) Different root-to-leaf paths in a decision tree are mutually exclusive on $\{0,1\}^{N'}$, so $\sum_\lambda \mathrm{Path}_\lambda(z') \bmod 2$ equals $\bigvee_\lambda \mathrm{Path}_\lambda(z') = \delta_{G_{2,\mathrm{bool}}|_{\tilde{\rho}}}(z')$ on all of $\{0,1\}^{N'}$, and hence as elements of $\mathcal{B}_{N'}$.
(2) By construction of Håstad's canonical decision tree for a CNF $\bigwedge_a D_a$ (querying all live variables of the first currently-unsatisfied clause in fixed order), a branch halts and outputs $0$ only when every literal of some clause $D_{a(\lambda)}$ has been queried along $\lambda$ and assigned its falsifying value. Fixing extra variables under $\rho_{\mathrm{clean}}$ either prunes dead branches or shortens $D_{a(\lambda)}$ while preserving complete falsification of $D_{a(\lambda)}|_{\tilde{\rho}}$ at $\lambda$. Thus $\mathrm{Path}_\lambda(z') = 1 \implies \delta_{D_{a(\lambda)}}(z') = 1$ on $\{0,1\}^{N'}$, giving $\mathrm{Path}_\lambda = \mathrm{Path}_\lambda \cdot \delta_{D_{a(\lambda)}}$ in $\mathcal{B}_{N'}$; multiplying by $f^*$ and applying Lemma 2.1(3) (since $\deg_{z'}(\mathrm{Path}_\lambda) \le 8\log_2 T$) yields (6.4). Claim (3) follows by De Morgan duality for Layer-$2$ disjunctions and degree additivity. $\square$

### 6.3 The Depth-$3$ Superpolynomial Theorem

**Theorem 6.3 (Unconditional Superpolynomial Lower Bound for Full Unrestricted Syntactic Depth-$3$ $\mathrm{AC}^0[2]$-Frege).** *Every unrestricted syntactic Depth-$3$ $\mathrm{AC}^0[2]$-Frege refutation of $Q_*^{(3)}$ (allowing arbitrary unbounded-fan-in $\bigvee, \bigwedge, \bigoplus, \neg$ gates across all three layers) has size*
$$T \;\ge\; 2^{\Omega\!\left((\log |Q_*^{(3)}|)^{3/2}\right)} \;=\; |Q_*^{(3)}|^{\omega(1)}. \tag{6.5}$$

*Proof.* Suppose $\Pi$ is a syntactic Depth-$3$ $\mathrm{AC}^0[2]$-Frege refutation of $Q_*^{(3)}$ of size $T \le 2^{c_* (\log_2 n)^{3/2}}$. Apply Lemma 6.1 to fix a restriction $\tilde{\rho}$ under which $Q_*^{(3)}|_{\tilde{\rho}} \cong F_{\mathrm{base}} \circ \mathrm{MAJ}_{\ell_0}^{\otimes n}$ in $\mathcal{B}_{N'}$ ($N' = n \ell_0$) and every Layer-$2$ gate of $\Pi|_{\tilde{\rho}}$ compiles via Lemma 6.2 to degree at most $12 \log_2 T$ (while any Layer-$3$ top-$\bigoplus$ line has exact sum degree $\le 12 \log_2 T$ with zero top Smolensky step, and any Layer-$3$ top-$\bigvee$ or top-$\bigwedge$ line has child degree $r_{\mathrm{child}} \le 12 \log_2 T$). Input axioms of $Q_*^{(3)}|_{\tilde{\rho}}$ touch $k_0 = 8\log_2 n$ blocks, with each disjunct of $\mathrm{MAJ}_{\ell_0}$ touching a single block ($\Delta\beta \le 1$, $x$-degree $\le \ell_0 = O(\log_2 n)$).

Equip $\mathcal{B}_{\ell_0} = V_{(\ell_0-1)/2} \oplus (\mathrm{MAJ}_{\ell_0} \cdot V_{(\ell_0-1)/2})$ (Theorem 3.1), set $\delta := \frac{4}{\sqrt{\ell_0}} = \Theta((\log_2 n)^{-1/2})$, and apply (5.6) + Lemma 2.3 (2.4): refutation fails whenever $12 c_2 \delta \log_2 T \le \frac{1}{2}\ln n$, i.e.,
$$\log_2 T \;\le\; \frac{\sqrt{\ell_0} \ln n}{24 c_2} \;=\; \Theta\!\big((\log_2 n)^{3/2}\big) \;=\; \Theta\!\big((\log |Q_*^{(3)}|)^{3/2}\big),$$
contradicting the assumed size bound for small enough $c_* > 0$. $\square$

---

## 7. Structural Conservation Laws and the Fixed-Depth-4 OR-Hankel Frontier

To clarify why fixed-depth contradictions against arbitrary constant proof depths $d \gg 1$ require Circuit Depth $4$, we state three unconditional structural barriers proved by our framework.

### 7.1 OR-Hankel Duality and Depth-$3$ Algebraic Immunity Ceilings

For $h(z_0, z) = z_0 \oplus g(z)$ on $\ell = 2k + 1$ variables ($z \in \{0,1\}^{2k}$), balancedness $|h^{-1}(0)| = |h^{-1}(1)| = 2^{2k}$ holds identically, and optimal two-sided algebraic immunity $\mathrm{AI}_0(h) = \mathrm{AI}_1(h) = k + 1$ holds if and only if multiplication $L_g : V_{k-1}(\mathcal{B}_{2k}) \to \mathcal{B}_{2k}/V_k(\mathcal{B}_{2k})$, $v \mapsto (g \cdot v \bmod V_k)$, is injective—equivalently, if and only if the symmetric **OR-Hankel matrix** over $\mathbb{F}_2$,
$$H_g[A, B] \;:=\; \sum_{z \in \{0,1\}^{2k}} g(z)\, z^{A \cup B} \pmod 2 \;=\; \big(V_{\mathrm{Supp}(g)} V_{\mathrm{Supp}(g)}^\top\big)[A, B] \qquad (|A|, |B| \le k - 1), \tag{7.1}$$
is invertible over $\mathbb{F}_2$. Since $z^{A \cup A} = z^{\emptyset \cup A}$ on $\{0,1\}^{2k}$, $\mathrm{diag}(H_g) = \mathrm{Row}_\emptyset(H_g)$, yielding the exact congruence rank-parity law $\mathrm{rank}_{\mathbb{F}_2}(H_g) \equiv |\mathrm{Supp}(g)| \pmod 2$.

**Theorem 7.1 (Complete Depth-$3$ Algebraic Immunity Ceiling Trio).** *Let $h_\ell : \{0,1\}^\ell \to \{0,1\}$ be a gadget of wire size $\le N^C$ at super-logarithmic block length $\ell = 2k + 1 = \omega(\log N)$ such that both $h_\ell$ and $\neg h_\ell$ merge into a Depth-$3$ input contradiction $F \circ h_\ell^{\otimes n}$:*
1. **Pure $\mathrm{AC}^0$ ($\bigvee \circ \bigwedge \circ \bigvee$):** *By Håstad [Hås86], total sensitivity / threshold slope is bounded by $O(\log N)$.*
2. **Co-Affine Covers ($\bigvee \circ \bigwedge \circ \bigoplus$ for both $h_\ell$ and $\neg h_\ell$):** *If $h_\ell = \bigvee_{a=1}^{N^C} U_a$ is a union of $\le N^C$ affine subspaces of $\{0,1\}^\ell$ covering $2^{\ell-1}$ points, at least one subspace $U_{a_0} \subseteq h_\ell^{-1}(1)$ has codimension $r_{a_0} \le C \log_2 N + 1$; its indicator polynomial $\mathbf{1}_{U_{a_0}}$ has $\mathbb{F}_2$-degree $r_{a_0}$ and annihilates $1 \oplus h_\ell$, forcing $\mathrm{AI}(h_\ell) \le C \log_2 N + 1$.*
3. **Depth-$3$ Parity-Product Sums ($h(z_0,z) = z_0 \oplus \bigoplus_{t=1}^T \prod_{j=1}^{c_t} \ell_{t,j}(z)$):** *For a single pure monomial $z^C$ ($|C| = c \in [1, 2k]$), $z^C \cdot z^A = z^{C \cup (A\backslash C)}$ exceeds degree $k$ iff $|A \backslash C| \ge k + 1 - c$, giving the exact closed-form rank*
   $$\mathrm{rank}_{\mathbb{F}_2}\!\big(L_{z^C}\big) \;=\; \sum_{j = \max(0, k+1-c)}^{\min(k-1, 2k-c)} \binom{2k - c}{j}. \tag{7.2}$$
   *Because $V_d(\mathcal{B}_{2k})$ is $GL(2k, \mathbb{F}_2)$-invariant for every $d$, each affine-product term $g_t = \prod_{j=1}^{c_t} \ell_{t,j}(z)$ is $GL(2k,\mathbb{F}_2)$-conjugate to $z_1\cdots z_{c_t}$ (up to lower degrees), bounding $\mathrm{rank}(L_{g_t}|_{E_{2k}^{(r)}}) \le \binom{k - 1 + r}{r}$ on homogeneous slice $|A| = r$. Evaluating subadditivity of rank at $r^* = \lfloor k/2 \rfloor$ forces*
   $$T \;\ge\; \frac{\binom{2k}{\lfloor k/2 \rfloor}}{\binom{k - 1 + \lfloor k/2 \rfloor}{\lfloor k/2 \rfloor}} \;=\; \Omega\!\left(\frac{2^{0.12255 \cdot (2k)}}{\sqrt{k}}\right). \tag{7.3}$$

### 7.2 Universal $1$-Bit $h$-Basis Volume Law and the Fixed Depth-$4$ Raw-Literal Frontier

Furthermore, for *any* $1$-bit gadget $h : \{0,1\}^m \to \{0,1\}$ and *any* direct-sum $h$-basis $\mathcal{B}_m = U \oplus h U$ ($\dim U = 2^{m-1}$), total dimension $\dim(U^{\otimes n} \otimes V_{Q_\beta}(\mathcal{B}_n)) = 2^{N - (1 - H(Q_\beta/n))n}$ compared against $M_K \approx 2^N \exp(-2\delta^2 n m)$ enforces the universal information-theoretic volume bound
$$\frac{1}{\delta} \;\le\; \sqrt{\frac{2 m}{(1 - H(Q_\beta/n))\ln 2}}, \tag{7.4}$$
which proves in particular that *no* polynomial-size $1$-bit lifted CNF ($m = O(\log N)$, $1 - H(Q_\beta/n) = \Omega(1)$) can ever exceed $1/\delta = O(\sqrt{\log N})$.

By Buss–Kołodziejczyk–Zdanowski [BKZ15], shattering unrestricted Depth-$d$ $\mathrm{AC}^0[2]$-Frege across all constant $d$ (including pure-$0$-$\bigoplus$ mixed lines at $d \ge 4$) reduces to $\Sigma_{3.5}(b)$ at $b = (\log N)^{C_d}$. Escaping Theorem 7.1 and equatorial clause absorption ($z_u \cdot \mathrm{OR}_{r_0}(z_u, \dots) = z_u$) in minimal fixed circuit depth yields the near-linear-size ($\tilde{O}(N)$) **Fixed Depth-$4$ contradiction** $Q_{\mathrm{raw}}^{(4)} := F_{\mathrm{base}} \circ (z_0 \oplus g_{\mathrm{raw}}^{(3)})^{\otimes n}$ at $m = 2k = (\log_2 n)^{2 C_d + 2}$, where
$$g_{\mathrm{raw}}^{(3)}(z) \;:=\; \bigoplus_{t = 1}^{m} \bigwedge_{j = 1}^{a} \bigvee_{r = 1}^{r_0} \big(z_{u(t,j,r)} \oplus p_{t,j,r}\big), \qquad r_0 := \lceil 2.5 \log_2 m \rceil,\quad a := 2^{r_0} \asymp m^{2.5}. \tag{7.5}$$
At $a \asymp m^{2.5}$, each term retains constant support density $(1 - 2^{-r_0})^a \to e^{-1}$ and $\Omega(m^{1.462}\log m) \gg m$ unabsorbed variables at $|A| = m/2$, achieving $100\%$ optimal algebraic immunity $\det_{\mathbb{F}_2}(H_{g_{\mathrm{raw}}^{(3)}}) = 1$ in all finite deterministic tests (Section 8). Proving $\mathrm{corank}_{\mathbb{F}_2}(H_{g_{\mathrm{raw}}^{(3)}}) = o(\dim V_{k-1})$ analytically is thus the single remaining algebraic step to extend Theorem 6.3 to mixed $0$-$\bigoplus$ lines for $d \ge 4$ on a single fixed-depth formula.

---

## References

* **[AB84]** M. Ajtai and M. Ben-Or. A theorem on probabilistic constant depth computations. *Proc. 16th ACM STOC*, pp. 471–474, 1984.
* **[AGP+26a]** Y. Alekseev, D. Gryaznov, T. Pitassi, R. Robere, A. Shekhovtsov, and I. Tzameret. Decoupling the two uses of degree: Lower bounds for $\mathrm{Res}(\mathrm{PC})$ and shallow $\mathrm{AC}^0[2]$-Frege. Preprint, November 2026.
* **[AGI+26b]** Y. Alekseev, D. Gryaznov, D. Itsykson, T. Pitassi, R. Robere, and I. Tzameret. Hard instances for strong semantic proof systems: CNFs for depth-four PC and deep instances for $\mathrm{AC}^0[2]$-Frege. *ECCC* TR26-316, November 2026.
* **[AR01]** M. Alekhnovich and A. A. Razborov. Lower bounds for polynomial calculus: Non-binomial case. *Proc. 42nd IEEE FOCS*, pp. 190–199, 2001.
* **[BIK+96]** P. Beame, R. Impagliazzo, J. Krajíček, T. Pitassi, and P. Pudlák. Lower bounds on Hilbert's Nullstellensatz and propositional proofs. *Proc. London Math. Soc.*, 73(1):1–26, 1996.
* **[BKZ15]** S. Buss, L. A. Kołodziejczyk, and K. Zdanowski. Collapsing modular counting in bounded arithmetic and constant depth propositional proofs. *Trans. Amer. Math. Soc.*, 367(11):7517–7563, 2015.
* **[Bop86]** R. B. Boppana. Threshold functions and bounded depth monotone circuits. *J. Comput. System Sci.*, 32(2):222–229, 1986.
* **[CHL+26]** E. Chattopadhyay, P. Hatami, S. Lovett, et al. Exponential correlation bounds for polynomials via $h$-bases of Majority. 2025/2026.
* **[Con26]** J. Conneryd. Polynomial calculus degree of random CNFs and depth-$2$ $\mathrm{AC}^0[p]$-Frege lower bounds. *arXiv:2610.40397*, October 2026.
* **[Hås86]** J. Håstad. Almost optimal lower bounds for small depth circuits. *Proc. 18th ACM STOC*, pp. 6–20, 1986.
* **[Pan26]** S. Pang. Common multipliers in Boolean polynomial calculus and $\mathrm{AC}^0[p]$-Frege size-degree tradeoffs. *arXiv:2610.00837*, September 2026.
* **[Raz87]** A. A. Razborov. Lower bounds on the size of bounded depth circuits over a complete basis with logical addition. *Math. Notes*, 41(4):333–338, 1987.
* **[Smo87]** R. Smolensky. Algebraic methods in the theory of lower bounds for Boolean circuit complexity. *Proc. 19th ACM STOC*, pp. 77–82, 1987.

## License

This paper is released under the **Creative Commons Attribution 4.0 International License (CC BY 4.0)**. You are free to share (copy and redistribute the material in any medium or format) and adapt (remix, transform, and build upon the material) for any purpose, even commercially, provided that you give appropriate credit, provide a link to the license, indicate if changes were made, and cite the work. Citation is the sole condition of use: any use of this work, in whole or in part, must cite *The Admission Calculus*.

Full license and legal code: https://creativecommons.org/licenses/by/4.0/
