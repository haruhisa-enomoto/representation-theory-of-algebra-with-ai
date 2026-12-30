# Corner trichotomy and a new verified GBC stratum

Date: 2026-08-07T21:43:05+09:00
Agent: claude

Setting: `A` finite-dimensional with `domdim A >= 2`, `e` the QF-3
idempotent, `B = eAe`, `M = eA` the Mueller generator-cogenerator with
`A ≅ End_B(M)`.

## Theorem (new verified stratum; proved/agent)

If `0 < pd_B D(B) < infinity`, then `GBC(A)` holds vacuously: `(H1)` is
impossible over such a corner.

Proof.  By corner descent, `(H1)` gives `Ext_B^{>=1}(D(B), B) = 0`.  But
for `d := pd_B D(B)` with `0 < d < infinity`, the minimal projective
resolution argument (ARS VI.5.5) gives `Ext_B^d(D(B), B) != 0`.
Contradiction, so no algebra with this corner satisfies the GBC
hypothesis.  ∎

This stratum is not contained in the known cases (Iwanaga--Gorenstein,
weakly Gorenstein, finite finitistic dimension, gendo-symmetric) as a
condition on `A`: it constrains only the corner.

## Trichotomy

The corner invariant `pd_B D(B)` splits `GBC_all` exactly:

1. `pd_B D(B) = 0` (`B` self-injective; `A` a Morita algebra): the
   remaining content is: for self-injective `B` and a
   generator-cogenerator `M` with `Ext_B^{>=1}(M, M) = 0` and the
   ν-twisted `(H2)` condition on `End_B(M)`, `M ∈ add B`.  For symmetric
   `B` the twist is trivial and `(H2)` is automatic — full symmetric
   TC2 (wall 1, hardest).  For non-symmetric self-injective `B` the
   Nakayama-twisted `(H2)` is a genuine extra hypothesis; this sub-wall
   may be strictly easier than TC2 and is unexplored.
2. `0 < pd_B D(B) < infinity`: settled above (vacuous).
3. `pd_B D(B) = infinity`: wall 2 — show `(H1)+(H2)` impossible; the
   quantitative form is Yamagata-relative.

So the campaign's remaining mathematical content is exactly strata 1 and
3, and inside stratum 1 the ν-twisted non-symmetric sub-case is the one
place where `(H2)` gives leverage that no prior literature appears to
have used.

## Canonical implications

- Ledger updated with the trichotomy; stratum 2 recorded as settled.
