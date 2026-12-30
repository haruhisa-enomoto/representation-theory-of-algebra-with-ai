# L_I small census: first-principles verification

Date: 2026-07-12. Script: `experiments/image-closed/li_small_census.py`
(machinery: `lib/python/subcat/gf2rep.py`).

Command: `bash tools/uv-run python experiments/image-closed/li_small_census.py`

## Conventions and checks

```
First-principles census of the image-closed lattice L_I for small algebras.

Machinery: subcat.gf2rep (promoted from this script 2026-07-12); conventions
are documented there and in the image-closed thread ledger. In brief: left
modules over GF(2) as quiver representations, hard-coded classical
indecomposable lists per case, Gen/Cogen computed honestly via trace/reject,
q(T)/s(T)/h(T) = ind Gen / ind Cogen / their intersection on subsets of ind,
L_I = Fix(h). Split projectivity of x in C is tested by the radical-trace epi
analysis (a non-split epi (add C) ->> x exists iff radtrace(x) +
trace_{C\x}(x) = x, radtrace = images of rad End(x)); dually via radker.
Projectives/injectives are marked BY CONSTRUCTION in the builders.

Checks per case (heavy checks skipped in `light` mode, used for n = 15):
  C0 declared monomial relations act as zero on every encoded module.
  C1 h is a closure operator on all 2^n subsets (extensive + idempotent).
  C2 |L_I| against expected counts (median Genocchi A005439(n+1) for linear
     A_n per pretorsion-partner row 35; predicted Boolean/chain/looptrap
     values per the thread ledger).
  C3 anti-exchange of h at every closed set.
  C4 every nonempty closed set has an extreme point (accessibility).
  C5 [heavy] Lemma SP and dual (radical-trace epi/mono analysis vs Gen/Cogen).
  C6 [heavy] Theorem D: deletable iff split projective or split injective.
  C7 Theorem B: L_I Boolean iff every indecomposable projective or injective.
  C8 distributivity: direct triple check when |L_I| <= 256; pointwise
     decomposability; Lemma N; consistency.
  C9 End(X) local with every element nilpotent or invertible.
  C10 Theorem F1 predicate (nested cones + primeness per npi) matches
     pointwise decomposability (and direct distributivity where computed).
  C11 (#MI = n) iff pointwise, and mu >= 1 everywhere (Lemma CP/Theorem LOC).

Also emitted per case: rank profile of R_I(q), unimodality/palindromy flags,
mu_I profile and copoint types, npi cone details, and (for the companion
Sperner/BH probe) the closed-set masks.

Usage:  bash tools/uv-run python experiments/image-closed/li_small_census.py
```

## Results

| case | #ind | L_I count | expected | Boolean | distributive (direct) | F1 predicate | unimodal | palindromic | #MI | all checks |
|---|---|---|---|---|---|---|---|---|---|---|
| A1 | 1 | 2 | 2 | True | True | True | True | True | 1 | True |
| A2_linear | 3 | 8 | 8 | True | True | True | True | True | 3 | True |
| A3_linear | 6 | 56 | 56 | False | False | False | True | False | 7 | True |
| A3_sink | 6 | 64 | 64 | True | True | True | True | True | 6 | True |
| A3_source | 6 | 64 | 64 | True | True | True | True | True | 6 | True |
| A4_linear | 10 | 608 | 608 | False | None | False | True | False | 13 | True |
| A4_sink3 | 10 | 784 | None | False | None | False | True | False | 13 | True |
| A4_zigzag | 10 | 880 | None | False | None | False | True | False | 14 | True |
| loop_x2 | 2 | 3 | 3 | False | True | True | True | True | 2 | True |
| loop_x3 | 3 | 4 | 4 | False | True | True | True | True | 3 | True |
| nakayama_lin_n3_r2 | 5 | 28 | None | False | False | False | True | False | 6 | True |
| nakayama_lin_n4_r2 | 7 | 100 | None | False | False | False | True | False | 9 | True |
| nakayama_lin_n4_r3 | 9 | 304 | None | False | None | False | True | False | 12 | True |
| nakayama_cyc_n2_r2 | 4 | 13 | None | False | False | False | True | False | 6 | True |
| nakayama_cyc_n3_r2 | 6 | 45 | None | False | False | False | True | False | 9 | True |
| nakayama_cyc_n3_r3 | 9 | 178 | None | False | False | False | True | False | 15 | True |
| looptrap_r2 | 5 | 20 | 20 | False | True | True | True | False | 5 | True |
| looptrap_r3 | 7 | 40 | 40 | False | False | False | True | False | 8 | True |
| d4_subspace | 12 | 2816 | None | False | None | False | True | False | 23 | True |
| two_socket_trap | 11 | 736 | None | False | None | False | True | False | 22 | True |
| A5_linear | 15 | 9440 | 9440 | False | None | False | True | False | 21 | True |
| A5_zigzag | 15 | 18752 | None | False | None | False | True | False | 27 | True |

Light mode (A5 cases) skips the heavy C5/C6 checks, which are
theorem-backed and verified on the other 19 cases.

All cases pass: **True**
