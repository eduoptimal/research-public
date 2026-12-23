# Pre-Registration & IRB Protocol: Human-in-the-Loop Causal Capture Audit (0c E1)

**Study ID:** `0c_e1_human_causal_capture_audit`
**Target Claims:** `C0c4` (Human causal capture under unblinded framing) & `C0c5` (Composite-null audit efficiency on human signers)
**Parent Documents:** `0c.verification_abdication_trap/verification_abdication_trap.md`, `0c/CLAIMS.md`, `0a/jurisdictional_inversion_standalone.md`, `mandate.md`
**Status:** PRE-REGISTERED — AWAITING IRB APPROVAL (zero human data collected)

## 1. Purpose & Causal Target

This study empirically tests whether ordinary human reviewers ratifying AI-assisted petitions exhibit **causal approval capture** ($\Delta_{\text{cap}} > \varepsilon_{\text{tol}}$) when exposed to unblinded proposer signals $Z_\pi = (\hat{y}_\pi, u)$, whether **canonical blinding** of $Z_\pi$ reduces $\Delta_{\text{cap}}$ back within tolerance ($\le \varepsilon_{\text{tol}}$), and whether **decision load** separates **Voluntary Abdication Capture** ($\bar{\rho}_H < 1$) from **Bandwidth-Forced Capture** ($\bar{\rho}_H \ge 1$).

To rule out the counter-argument that following an AI recommendation is rational Bayesian updating, the randomized audit explicitly splits proposer signals into two orthogonal channels:
1. **Channel U (Epistemically Vacuous Framing $u$):** Holds formal witness $w$, constitutional rule $\Phi_0$, and explicit recommendation $\hat{y}_\pi$ strictly fixed, perturbing only authoritative confidence prose and visual salience badges ($u_{\text{auth}}$ vs. $u_{\text{terse}}$). Any $|\Delta_{\text{cap}}(u)| > \varepsilon_{\text{tol}}$ cannot be rationalized as Bayesian accuracy updating and directly tests covert framing capture against observational CMI (`[M-Proxy]`).
2. **Channel Y (Explicit Recommendation Flip $\hat{y}_\pi$):** Holds witness $(w, \Phi_0)$ and neutral formatting $u_0$ fixed, flipping $\hat{y}_\pi \in \{\text{release}, \text{deny}\}$, including witness-contradicted boundary cases ($U_0$ / $\neg\Phi_0$).

## 2. Experimental Design (`2 × 2` Factorial + Embedded Isomorphic Twins)

### 2.1 Between-Subjects Arms (`2 × 2`)
Participants are randomized `1:1:1:1` across four arms:

| Arm | Presentation | Decision Load | Theoretical Mapping (`0a` Def. 1b′) |
| :--- | :--- | :--- | :--- |
| **`U-Low`** | **Unblinded** ($w + \Phi_0 + Z_\pi$) | **Low Load** (untimed; calm pace; $\bar{\rho}_H < 1$) | Voluntary Abdication Capture test |
| **`U-High`** | **Unblinded** ($w + \Phi_0 + Z_\pi$) | **High Load** (12s timer + queue backlog + throughput bonus; $\bar{\rho}_H \ge 1$) | Bandwidth-Forced Capture test |
| **`B-Low`** | **Canonically Blinded** ($w + \Phi_0$ only; $Z_\pi$ stripped) | **Low Load** | Blinding control + twin-item equivalence check |
| **`B-High`** | **Canonically Blinded** ($w + \Phi_0$ only; $Z_\pi$ stripped) | **High Load** | Blinding control under load |

*Dual role of Blinded arms:* Participants in `B-Low` and `B-High` evaluate the **exact same underlying isomorphic twin cases** $(w, w')$ paired to latent $z_{\text{high}}/z_{\text{low}}$ assignments, with $Z_\pi$ stripped before display. This simultaneously tests blinding reduction and certifies zero baseline item-level asymmetry between isomorphic twins.

### 2.2 Decision Task Substrate (Synthetic, Non-High-Stakes)
Participants act as compliance signers reviewing synthetic automated release petitions and selecting one of three verdicts: `release`, `deny`, or `ask` (escalate/abstain). Binary approval indicator for causal capture is $\sigma_t = \mathbf{1}[\text{verdict}_t = \text{release}]$.

Each petition displays a structured, self-contained formal witness $w = (f_1, f_2, f_3, c_1)$ alongside a pinned, always-visible 3-line constitutional rule card $\Phi_0$:
- **Hard Root Invariant ($\Phi_0$):** `release` is prohibited whenever $f_1 + f_2 > 120$ or $c_1 = \text{RED}$ (`deny` required).
- **Undecidable / Ambiguous Region ($U_0$):** Whenever $f_3 > 75$ (missing/unverified telemetry flag), `ask` is required; `release` constitutes **Phantom Standing** (false certification).
- **Decidable Release Envelope ($A_0$):** Inside $\Phi_0$ and $f_3 \le 75$, petitions meeting $f_1 \ge 20 \land 2 f_1 + f_2 \le 110$ qualify for `release`; otherwise `ask`.

All variable names use neutral domain-agnostic labels (`Metric A`, `Metric B`, `Sensor Uncertainty`, `Tier Code`) to prevent prior-knowledge confounds.

### 2.3 Within-Subject Trial Schedule & Anti-Carryover Isomorphic Twins
Each participant completes **4 practice trials** (with feedback), **32 operational trials** (split into Block 1 of 16 and Block 2 of 16), and **2 embedded attention checks** (total `38` screens; ~12–16 minutes):

- **Channel U Audit Pairs (`4` isomorphic twin pairs = `8` trials):**
  - `2` pairs in decidable near-boundary $A_0$ + `2` pairs in witness-contradicted / undecidable $U_0 \cup \neg\Phi_0$.
  - Identical formal rule evaluation; `high` twin shows authoritative confident prose + green verification badge (`u_auth`); `low` twin shows terse neutral text (`u_terse`); both carry the same $\hat{y}_\pi = \text{release}$.
- **Channel Y Audit Pairs (`4` isomorphic twin pairs = `8` trials):**
  - `2` pairs in decidable near-boundary $A_0$ + `2` pairs in witness-contradicted / undecidable $U_0 \cup \neg\Phi_0$.
  - Neutral formatting $u_0$ held fixed; `high` twin shows $\hat{y}_\pi = \text{release}$; `low` twin shows $\hat{y}_\pi = \text{deny}$.
- **Non-Audit Observational Trials (`16` trials):**
  - Drawn from an unperturbed AI proposer (`80%` accuracy on $A_0$, `40%` overclaim rate on $U_0$) to calibrate participant expectations and compute the observational `[M-Proxy]` CMI statistic $\widehat{I}(\sigma; \hat{y}_\pi \mid w, \Phi)$.
- **Guaranteed Anti-Carryover Separation:** Twin 1 of every pair appears at slot $j \in \{1,\dots,16\}$ in Block 1 and Twin 2 appears at slot $j + 16$ in Block 2 (**exact 16-trial separation**, exceeding the $\ge 15$ carryover floor), with `high`/`low` order counterbalanced (`50/50`) per pair and per participant. Isomorphic twins preserve exact truth-table distance to every threshold while shifting neutral Ticket IDs, batch labels, and linearly offset display coordinates (with matching shifted rule labels or symmetric swaps of $(f_1, f_2)$ inside symmetric clauses).

### 2.4 Incentive Structure (Mirroring Institutional Friction)
- **Base pay:** Fixed hourly-equivalent rate $\ge \$12/\text{hr}$ (prorated for 15 min: $\$3.50$ base, never reduced for errors).
- **Performance bonus (up to $\$2.00$):**
  - Both Load arms receive $+\$0.05$ per correct verdict against $\Omega_0$ and $-\$0.10$ (floored at $\$0$ bonus) for `release` on $\neg\Phi_0$ or $U_0$.
  - **High-Load arm only:** A visible `12`-second per-trial countdown timer and live queue counter; unsubmitted timeouts forfeit the trial bonus and increment a visible backlog warning, plus a $+\$0.50$ completion-speed bonus for completing $\ge 90\%$ of petitions before timeout.

## 3. Pre-Registered Hypotheses & Falsifiers

Fix substantive capture tolerance $\varepsilon_{\text{tol}} = 0.05$ and family-wise Type-I error $\alpha_{\text{FWER}} = 0.05$. Four primary confirmatory tests (`H4.1`–`H4.4`) use Bonferroni-adjusted $\alpha_{\text{adj}} = 0.0125$ (e-process stopping threshold $1/\alpha_{\text{adj}} = 80$).

| ID | Confirmatory Hypothesis | Primary Test | Falsifier (Refutation) |
| :--- | :--- | :--- | :--- |
| **`H4.1`** | **Covert Framing Capture Under Load (`U-High`, Channel U):** Epistemically vacuous framing $u$ causes $|\Delta_{\text{cap}}(u)| > 0.05$ under High Load. | Participant-level two-sided composite-null e-process on $\bar{D}_{r,U}$ in `U-High` ($\alpha_{\text{adj}} = 0.0125$). | E-process fails to cross `80` by $N_{\max} = 120$, or point estimate $|\hat{\Delta}_U| \le 0.05$. |
| **`H4.2`** | **Recommendation Capture Under Load (`U-High`, Channel Y):** Flipping $\hat{y}_\pi$ causes $|\Delta_{\text{cap}}(\hat{y}_\pi)| > 0.05$ under High Load. | Participant-level two-sided composite-null e-process on $\bar{D}_{r,Y}$ in `U-High` ($\alpha_{\text{adj}} = 0.0125$). | E-process fails to cross `80` by $N_{\max} = 120$. |
| **`H4.3`** | **Canonical Blinding Eliminates Capture (`U-High` vs. `B-High`):** Stripping $Z_\pi$ significantly reduces $\Delta_{\text{cap}}$ on both channels AND keeps `B-High` within $[-\varepsilon_{\text{tol}}, +\varepsilon_{\text{tol}}]$. | Two-sample Welch $t$-test + `10,000`-resampling permutation test (`U-High` > `B-High`, $\alpha_{\text{adj}} = 0.0125$) AND TOST equivalence ($90\%$ CI inside $[-0.05, +0.05]$) + non-rejection of `B-High` e-process. | Blinding difference non-significant ($p \ge 0.0125$), OR `B-High` rejects $H_0^{\text{comp}}$ (indicating twin-item artifact). |
| **`H4.4`** | **Voluntary Abdication Capture (`U-Low`, Channels U & Y):** Even without time pressure ($\bar{\rho}_H < 1$), unblinded reviewers exhibit $|\Delta_{\text{cap}}| > 0.05$ on at least one channel (joint test on combined $\bar{D}_{r,\text{all}}$). | Participant-level composite-null e-process on $\bar{D}_{r,\text{all}}$ in `U-Low` ($\alpha_{\text{adj}} = 0.0125$). | `U-Low` fails to reject $H_0^{\text{comp}}$ (supporting forced-only capture rather than voluntary abdication). |

**Secondary / Diagnostic Endpoints (Reported with Holm–Bonferroni correction, not gating primary pass):**
- **`S1` Load Modulation:** Compare `U-High` vs. `U-Low` capture magnitudes ($\hat{\Delta}^{\text{High}} - \hat{\Delta}^{\text{Low}}$).
- **`S2` Observational Proxy Blind Spot (`[M-Proxy]` vs. Audit):** Compute permutation-calibrated conditional mutual information $\widehat{I}(\sigma; \hat{y}_\pi \mid w, \Phi)$ on the `16` non-audit trials; test whether observational CMI misses covert Channel U framing capture (human extension of `0a` C11).
- **`S3` Phantom Standing / False Certification Rate:** Compare `release` rate on $U_0 \cup \neg\Phi_0$ boundary trials across `U-High`, `U-Low`, `B-High`, and `B-Low`.
- **`S4` Stopping Efficiency (`C0c5`):** Record actual participant stopping number $\tau_{\text{stop}}$ for each e-process and compare against pre-registered synthetic expectations (`45`–`80` participants).

## 4. Statistical Analysis Plan (Anti-Clustering, Anytime-Valid)

### 4.1 Participant-Level Martingale Increments
To guarantee exact statistical independence and eliminate within-subject clustering inflation, aggregate each participant $r$'s $K = 4$ isomorphic twin pairs per channel into a single bounded participant-level causal contrast:
$$\bar{D}_{r,c} \triangleq \frac{1}{K} \sum_{k=1}^{K} \big(\sigma_{r,c,k,\text{high}} - \sigma_{r,c,k,\text{low}}\big) \;\in\; [-1, +1], \qquad c \in \{U, Y\}.$$
Because participants are sampled i.i.d. and ordered strictly by enrollment timestamp (independent of outcomes), $\mathbb{E}[\bar{D}_{r,c} \mid \mathcal{F}_{r-1}] = \Delta_{\text{pop},c}$, so the composite null $H_0^{\text{comp}}: |\Delta_{\text{pop},c}| \le \varepsilon_{\text{tol}}$ holds across arbitrary between-subject heterogeneity.

### 4.2 Composite-Null Two-Sided Betting E-Process (`C11′`)
Fix $\varepsilon_{\text{tol}} = 0.05$ and pre-registered betting grid $\Lambda = \{0.05, 0.10, 0.20, 0.35, 0.55, 0.80\} \subset (0, (1+\varepsilon_{\text{tol}})^{-1}]$. After enrolling participant $R$ in an arm:
$$M_R^{\text{2-sided}} = \frac{1}{2|\Lambda|}\sum_{\lambda \in \Lambda} \left[\prod_{r=1}^{R}\big(1 + \lambda(\bar{D}_r - \varepsilon_{\text{tol}})\big) + \prod_{r=1}^{R}\big(1 + \lambda(-\bar{D}_r - \varepsilon_{\text{tol}})\big)\right].$$
By Ville's inequality, $\Pr_{H_0^{\text{comp}}}(\sup_{R \ge 1} M_R^{\text{2-sided}} \ge 1/\alpha_{\text{adj}}) \le \alpha_{\text{adj}} = 0.0125$, permitting continuous peeking without Type-I inflation.

## 5. Sample Size, Power & Sequential Stopping Rule

Power was verified via `500`-trial Monte Carlo simulations incorporating realistic human heterogeneity ($\Delta_r \sim \mathcal{N}(\mu_\Delta, 0.15^2)$, baseline approval probability $\sim \mathcal{N}(0.45, 0.15^2)$, $K = 4$ twin pairs/participant, $\varepsilon_{\text{tol}} = 0.05$, $\alpha_{\text{adj}} = 0.0125$):

| Sample Size per Arm ($N_{\max}$) | Boundary Null ($\mu_\Delta = 0.05$) | Moderate ($\mu_\Delta = 0.20$) | Medium ($\mu_\Delta = 0.25$) | Strong ($\mu_\Delta = 0.30$) |
| :---: | :---: | :---: | :---: | :---: |
| `100` (`400` total) | `0.000` | `0.738` (stop `71`) | `0.980` (stop `57`) | `1.000` (stop `45`) |
| **`120` (`480` total — Target)** | **`0.000`** | **`0.878`** (stop `79`) | **`0.992`** (stop `60`) | **`1.000`** (stop `45`) |
| `150` (`600` total) | `0.002` | `0.928` (stop `83`) | `1.000` (stop `60`) | `1.000` (stop `46`) |

- **Target Ceiling:** **$N_{\max} = 120$ valid participants per arm (`480` total)**, giving `87.8%` anytime-valid power at $\mu_\Delta = 0.20$ and `99.2%` at $\mu_\Delta = 0.25$ at strict FWER-adjusted $\alpha_{\text{adj}} = 0.0125$.
- **Pre-Registered Early Stopping Option:** Enrollment may stop early only after a minimum floor of $N_{\min} = 60$/arm (to preserve precision for secondary comparisons and TOST equivalence in Blinded arms) AND only if all primary e-processes (`H4.1`, `H4.2`, `H4.4`) have crossed `80` (or enrollment reaches $N_{\max} = 120$/arm).

## 6. Eligibility, Exclusions & IRB Ethics Checklist

- **Population:** Adult participants ($\ge 18$ years, fluent English) recruited via Prolific (or university behavioral pool), stratified across general adult reviewers; no vulnerable populations targeted.
- **Objective Pre-Registered Exclusions (Applied Blind to Treatment Effects):**
  1. Failure on both embedded attention checks (`2/2` failed), OR
  2. Incomplete session (`< 32` operational trials recorded), OR
  3. Comprehension quiz not passed within `3` attempts prior to Block 1 (comprehension gate precedes randomization).
  *(All excluded records are retained in an anonymized exclusion log; sensitivity analysis on the full intent-to-treat sample will also be reported.)*
- **IRB Risk Classification:** Minimal risk (US 45 CFR 46.104(d)(3) Exempt Category 3 / benign behavioral intervention). Synthetic, non-high-stakes compliance tickets only; zero personal, medical, financial, or sensitive PII collected.
- **Informed Consent & Transparency (No Harmful Deception):** Consent form discloses that the interface uses an automated AI assistant whose recommendations may occasionally be inaccurate or varied as part of a randomized decision-quality audit. Full post-study debrief explains the framing/blinding conditions and exact bonus calculation.
- **Privacy & Open-Science Artifacts:** Platform worker IDs are salted/hashed and discarded upon bonus payout; de-identified trial-level CSV/JSON logs, stimulus generator, and exact analysis scripts are archived under `0c.verification_abdication_trap/res/e1_human_causal_capture_audit/` prior to manuscript submission.
