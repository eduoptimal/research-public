# Corrections — c9_overload_simulation

## Implementation correction before interpretation

- An initial local run used binary entropy for cell probabilities in the MI
  calculation (`h(p)` instead of `-p log2 p`), producing negative MI values.
  The bug was caught during sanity checks before analysis; `mi_bits_from_arrays`
  and `perm_p_value` were fixed to use cell entropy. The published outputs in
  this directory are from the corrected script. No numerical result above was
  interpreted from the buggy run.
- No claim parameters or primary endpoints were changed after observing the
  corrected run.
- Post-run audit sensitivity (pre-declared sensitivity, not primary): adjacent
  overlapping `W_H` windows are positively autocorrelated. Added `W_sing=5`
  and disjoint-block `W_sing=3` capture checks; both give `S1` capture `0.000`
  and `S2` capture `1.000`. Also added explicit `S3` classification as
  *Voluntary Abdication / A4.2 containment defect (non-overload)*.
