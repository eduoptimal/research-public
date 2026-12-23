# 0e Capability–Standing Gap — Stage 0 results

- Proposal: `capability_standing_gap.md`
- Claims: `CLAIMS.md`
- Mandate: `mandate.md`

Stage 0 (zero API):
- `exp/c0e1_capability_phase_map/` → `res/c0e1_capability_phase_map/`
  (C0e1–C0e4 synthetic reduced-form phase synthesis):
  - Four-channel capability vector: `(C_gen, C_pers, C_ver, C_evade)`;
    no scalar capability cause.
  - 10×10 homogeneous grid (`C_pers=.50,C_evade=.20`): `W2 Gilded=70`,
    `W4 Full Inversion=20`, `W5 Chartered Abundance=10`.
  - Scalar-mean `.50` pairs: `(C_gen=.90,C_ver=.10)` → Full Inversion;
    `(C_gen=.10,C_ver=.90)` → Chartered Abundance;
    `(C_gen=.50,C_ver=.50)` → Gilded Insolvency.
  - Core–periphery slice (`C_ver,C=.90,ω=.20`): `W3 Bifurcated=90`, `W5=10`;
    World 1 Miracle structurally unavailable (`Ω/Acq=0`).
  - Raising `C_ver` at fixed `C_gen=.20,.50,.80` traverses Gilded/Full →
    Chartered; `verification_counterforce_ok=true`.
- `exp/c0e3_capability_network_sweep/` → `res/c0e3_capability_network_sweep/`
  (C0e7 directed-network capability phase direction):
  - N=60, T=30, 60 seeds, x0=.45, 5×5 grid `C_gen×C_ver`;
    W2=11, W4=5, W5=9; `verification_counterforce_ok=true`.
  - `(C_gen=.90,C_ver=.10)`: W4, `xT=.9997`, `p_audit=.074`.
  - `(C_gen=.10,C_ver=.90)`: W5, `xT=.0000`, `p_audit=.506`.
- `exp/c0e4_capability_bifurcation/` → `res/c0e4_capability_bifurcation/`
  (C0e8 two-region core–periphery bifurcation):
  - N_REG=30 per region, T=30, 60 seeds, C_gen=.90; W3=6, W4=3, W5=11.
  - Strong Core `C_ver=.90` + weak Periphery `.10`, ω=.20 → W3
    (`core xT=.0039`, `periph xT=1.000`).
  - Marginal Core `.70`: ω=.05 → W3 (`core xT=.1194`); ω=.80 → W4
    (`core xT=.7894`, `periph xT=.9989`).
- `exp/c0e2_capability_ladder/preregistration.md`: gated Stage 1 human audit,
  ECI capability-tier sweep, and networked capability sweep; not run. The
  zero-API network sweep (C0e7) is complete; human/LLM arms remain gated.

Verdicts: C0e1–C0e4 synthetic reduced-form PASS (not empirical); C0e7–C0e8
directed-network synthetic PASS; C0e2 also
inherits analytic low-capability capture; C0e5 gated; C0e6 architecture `[A]`.
No real institution or deployment is classified as a world.
