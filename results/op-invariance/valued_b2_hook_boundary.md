# Valued B2-species hook boundary

Date: `2026-07-13T05:03:53+09:00`

Command:

```text
bash tools/uv-run python experiments/op-invariance/valued_b2_hook_boundary.py
```

Conventions: right modules; `k=F_2`, `K=F_4`; `Lambda=[[K,K],[0,k]]`; actual middle-term multiplicities are retained.

The verifier checks the finite-field arithmetic, all Hom-cardinalities between the four indecomposables, the right-almost-split factorization tables for

```text
0 -> Q -> P -> U -> 0,
0 -> P -> U^2 -> W -> 0,
```

and the factor ladder in `A=Lambda x k` for `D={P,U,W,R}`:

```text
W,  2U,  2P-P=P.
```

Thus `D` contains the underlying unvalued marked hook `P->U->W`, but the ladder reaches the deleted projective `P`.  The kept subcategory is `add(Q)`, which is quotient-closed.  This is a counterexample to extending the marked-hook law by forgetting valuations, not a counterexample to OP or to the corank-four identity.

The general representation-finite classification of this species is proved by the adapted-basis argument in the accompanying research note; the computation is its finite-linear-algebra certificate.
