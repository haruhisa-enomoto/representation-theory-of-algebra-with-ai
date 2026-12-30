# Ringel factorial question: reduction and search boundary

Date: 2026-08-13T00:08:38+09:00
Agent: Codex (GPT-5)

## Exact target

Ringel asks whether a module `M` of composition length `m` can have more than
`m!` brick-chain filtrations in *Brick chain filtrations*,
arXiv:2411.18427v4, TeX lines 613--618.  The question is stated for modules
over Artin algebras.  No proof or counterexample was found in targeted exact-
phrase and citation searches current to the date above.

This note records a structural reduction and a bounded counterexample screen.
It does **not** resolve the question.

## Filtration terms are torsion radicals

Let

```text
0 = M_0 < M_1 < ... < M_r = M
```

be a brick-chain filtration of type `(B_1,...,B_r)`, and put
`T_i=T(B_1,...,B_i)`.  Then

```text
M_i = t_{T_i}(M),
```

the `T_i`-torsion submodule of `M`.

Indeed, `M_i` is filtered by objects in `E(B_1),...,E(B_i)`, so
`M_i` belongs to `T_i`.  The quotient `M/M_i` is filtered by objects in
`E(B_j)` with `j>i`.  The brick-chain condition gives
`Hom(B_h,B_j)=0` for `h<=i<j`; closure under factors and extensions therefore
gives `Hom(T_i,M/M_i)=0`.  The defining uniqueness in the torsion pair proves
the assertion.

Consequently, an ordered brick-type sequence determines at most one
brick-chain filtration.  This also follows from the torsion-radical argument
used by Ringel in Proposition 10.4(a), TeX lines 1559--1566.

## Foundation-brick recursion

Call a brick `B` a foundation brick of `M` when it is the first type in some
brick-chain filtration.  For such `B`, put

```text
X_B = t_{T(B)}(M).
```

The preceding argument shows that `X_B` is the first nonzero filtration term;
in particular it is homogeneous of type `B`.  Removing that term gives a
brick-chain filtration of `M/X_B`.  Hence, if `f(M)` denotes the number of
brick-chain filtrations,

```text
f(M) <= sum_B f(M/X_B),
```

where the sum runs over the foundation bricks of `M`.  Equality need not be
asserted: a filtration of the quotient extends only when all its brick types
are right-Hom-orthogonal to `B`.

Induction on composition length would therefore prove Ringel's proposed bound
from the following weighted foundation inequality:

```text
sum_B (m-length(X_B))! <= m! .                 (W)
```

For simple foundation bricks, Ringel's trace lemma shows why the semisimple
case is sharp.  For a non-simple foundation brick, his Corollary 3.2 in
*The brick chain complexity of an artin algebra*, arXiv:2606.27879v1, TeX
lines 290--302, imposes a strong socle/top exclusion.  Neither that exclusion
nor the available monobrick theory currently yields `(W)`.  Establishing
`(W)` appears to contain the unresolved counting difficulty rather than being
a routine final lemma.

## Exact finite-field diagnostics

The disposable QPA probe
`.research-scratch/paper-conjecture-resolutions/ringel_factorial_probe.py`
uses QPA's complete finite-field submodule census.  It recursively recognizes
homogeneous factors, checks bricks by enumerating the finite endomorphism
ring, and counts actual submodule chains grouped by ordered brick type.

No module exceeding the factorial bound was found in these complete module
censuses:

- all `168` modules of length at most `6` over linearly oriented `A_3` over
  `GF(2)` (maximum counts by length `1,...,6`: `1,2,6,6,7,9`);
- all `443` modules of length at most `6` over linearly oriented `A_4` over
  `GF(2)` (maxima `1,2,6,24,24,32`);
- all `595` modules of length at most `6` over the outward-oriented `D_4`
  quiver over `GF(2)` (maxima `1,2,6,24,31,32`);
- all `369` modules of length at most `6` over the cyclic Nakayama algebra
  with Kupisch series `(4,4,4)` over `GF(2)` (maxima
  `1,2,6,6,7,11`);
- all `197` modules of length at most `6` over the Kronecker algebra over
  `GF(2)` (maxima `1,2,2,3,3,7`);
- all `126` modules of length at most `5` over the Kronecker algebra over
  `GF(3)` (maxima `1,2,2,3,3`);
- all `221` modules of length at most `4` over the three-arrow Kronecker
  algebra over `GF(2)` (maxima `1,2,2,3`).

The probe also checked all `4096` matrix presentations of dimension vector
`(2,2)` for the three-arrow Kronecker quiver over `GF(2)`; the maximum was
`3` filtrations, versus `4!=24`.  A bounded diagnostic checked the first
`20001` such presentations for four arrows, again with maximum `3`; this last
scope is explicitly incomplete.

For the weighted reduction itself, `(W)` held in the complete outward-`D_4`
census through length `5` and the complete `GF(2)` Kronecker census through
length `6`.  A useful stress case is the `D_4` module of dimension vector
`(2,1,1,1)`: it has eight terminal brick types but only four foundation
bricks, all with `length(X_B)=1`; its weighted sum is `4*4!=96<5!=120`, and
it has `31` brick-chain filtrations.  Thus a naive induction using at most
`m` terminal bricks is false even though the factorial bound survives.

All these computations are exploratory bounded evidence, not a proof of
Ringel's statement and not a canonical finite classification.

## Handoff boundary

The strongest reusable point is the foundation recursion and the sufficient
weighted inequality `(W)`.  A future attack should either prove `(W)` (or a
sharper recursion exploiting the right-orthogonality restriction), or search
families designed to make the weighted foundation sum large.  Repeating the
small hereditary and Nakayama censuses above has low expected value.

## Canonical implications

- Retain Ringel's factorial question as open.
- Record the torsion-radical/foundation reduction and exact diagnostic scopes
  as the current attack boundary; do not add a claim-catalog entry.
