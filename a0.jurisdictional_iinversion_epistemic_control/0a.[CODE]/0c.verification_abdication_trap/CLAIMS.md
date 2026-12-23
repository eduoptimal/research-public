# CLAIMS — 0c Verification–Abdication Trap

**Object:** `verification_abdication_trap.md` (paired with 0a
`jurisdictional_inversion/CLAIMS.md` and 0b
`epistemic_control_inversion/CLAIMS.md`).
**Rules:** `mandate.md` — falsifiability, preregistration, no HARKing, truth-
channel separation, promotion gates.
**Status (2026-12-22):** 0c program initialized. Formal claims are conditional/
conjectural; the human-in-the-loop study is preregistered and **awaiting IRB /
human data**. No 0c empirical claim has been promoted.

| # | Claim | Falsifiable Hypothesis | Description / Expected & Refutation | Verdict |
| :-- | :--- | :--- | :--- | :--- |
| C0c1 | **Competence–standing orthogonality** (inherited) | Self-imitation can improve in-support competence but cannot manufacture exogenous standing; a low-capability proposer can still have causal capture `Δ_cap > ε_tol`. | Supported by 0a C2/C2b/C3 and 0b H1 mixed pilot (`B_self` vs `B_oracle` under-coverage). Refuted by a proposer that acquires exogenous certification purely by internal filtering, or by no causal capture at low capability. | **INHERITED / SUPPORTED (0a analytic + synthetic; 0b pilot)** |
| C0c2 | **Verification–Abdication Trap (institutional selection)** | When honest verification cost exceeds budget pressure, institutions drift toward voluntary abdication (Δ_cap failure) before paying permanent episodic cost or shrinking `U0` via sensors. | 0b gate starvation (`D 3/20`, `E 0/20`) and H5 passivity are motivating pilots, not tests of institutional selection. Refuted if organizations under verified cost shocks maintain episodic verification or invest in sensors proportionally, without increased approval dependence. | **CONJECTURE — needs human/field evidence** |
| C0c3 | **Verification-budget lower bound for Gate L4** | For any `π_min`, confidence `α`, and hidden-hazard prevalence `η`, a point-estimate L4 gate on `n_rel` released calibration rows licenses an unsafe law with exact probability `Pr(Bin(n_rel,1-η) ≥ ceil(π_min n_rel))`; below the sample-complexity floor it exceeds `α`. A valid lower-confidence-bound gate requires `n_rel* ≥ ceil(ln(1/α)/ln(1/π_min))` (add `ln M` for M candidates). | **Proved analytically (Lemmas P3a/P3b):** at `π=0.75, π_min=.90`: n_rel=8 gives leak `0.1001`, n_rel=10 gives `0.2440` (explains 0b H3 `2/15`); honest floor at `π_min=.90, α=.05`: n_rel*=29 (≈97 held-out at c_claim=.30); at `π_min=.99, α=.01`: n_rel*=459 (≈1530). Exact binomial/Sanov/Clopper–Pearson/DPI verification and 5000-trial Monte Carlo in `exp/c0c3_l4_sample_complexity/c0c3_l4_sample_complexity.py` (`n_rel=8` MC `.1004`, CP-LCB `0.0`; boundary null CP-LCB `.0486`). | **PROVEN (analytic) + PASS (SYNTHETIC-PILOT)** — `exp/c0c3_l4_sample_complexity/`, `res/c0c3_l4_sample_complexity/` (earlier `res/t0_formal_trilemma/`) |
| C0c4 | **Human causal capture under unblinded framing** | Real human reviewers under moderate load show `Δ_cap > ε_tol` approval dependence on proposer framing; canonical blinding/masking of `Z_π` reduces `Δ_cap ≤ ε_tol`; observational CMI is an imperfect `[M-Proxy]`. | Preregistered human-in-the-loop audit `exp/e1_human_causal_capture_audit/` (randomized paired `do(Z_π)` audit, load manipulation, e-process). Refuted if blinding has no effect on approval dependence, or if unblinded `Δ_cap` is null under load. | **PREREGISTERED — awaiting human data** |
| C0c5 | **Audit efficiency on human signers** | Randomized paired audit with e-process detects capture within a small number of audit pairs; composite null `Δ_cap ≤ ε_tol=0.05` size ≤ α and power at `Δ≥δ_min`. | Sharp-null C11 (0a) plus composite-null `C11′` (`ε_tol=.05`): 2-sided null rejections `.0000/.0067/.0133/.0167/.0233` (sharp/boundary+/.conf/-/.adaptive); power `.9333` at Δ=.20, `1.000` at Δ=.35/.60/.90 and contrarian -.35; mean stop `11.3` at Δ=.90; audit bias ≤`.0038`. Human extension in C0c4. Refuted by human audit size inflation or impractical stopping. | **PASS (SYNTHETIC-PILOT, composite null `ε_tol=0.05`); human test pending** — `exp/c11_prime_composite_audit/`, `res/c11_prime_composite_audit/` |
| C0c6 | **Gate L4 is finite-sample risk estimation, not safety proof** | A finite calibration split can yield `precision=1.0` and license an unsafe law under hidden hazard (`h∉σ(X)`); lower confidence bounds/held-out support eliminate or bound this leak. | Observed in 0b H3 (`2/15` false licenses). Refuted if a point-estimate calibration gate at the same `n` cannot be fooled when hazard prevalence exceeds `1-π_min`. | **SUPPORTED (0b H3 pilot) — motivating result** |

## Promotion-gate note
C0c1/C0c6 inherit pilot evidence from 0a/0b; C0c3 is proved analytic;
C0c2 remains a conjecture; C0c5 is synthetically calibrated (including composite
null) and awaits human data; C0c4 awaits IRB/human-subject data. No 0c empirical
claim is promoted to gate 2.
