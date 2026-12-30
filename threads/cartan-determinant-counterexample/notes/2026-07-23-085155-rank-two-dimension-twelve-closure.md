# Rank-two dimension-twelve arbitrary-field closure

Date: 2026-07-23T08:51:55+09:00
Agent: codex
Status: proved/agent (arbitrary-field exclusion);
verified-computationally (exact finite census and integral identities)

> **Correction (2026-07-23T10:11:03+09:00).** The later opposite-side audit
> shows that claim 15 should have listed only `(2,2)` at dimension 12.  The
> certificate's extra `(1,2)` and `(2,1)` checks found zero languages and are
> redundant; the closure result and every `(2,2)` count remain unchanged.
> See the
> [superseding correction](2026-07-23-101103-rank-two-opposite-side-correction.md).

## Exact frontier

Claim 15 reduces every split-basic two-simple dimension-12 candidate, up to
opposite algebra and vertex interchange, to

```text
C = [[2,3],[3,4]]
```

with opposite arrow multiplicities `(2,2)`. The certificate redundantly
enumerates the formerly listed `(1,2)` and `(2,1)` orientations and finds zero
languages; the live `(2,2)` quiver has 60 fixed-label languages. These form 15
orbits under `S_2 x S_2` parallel-arrow permutations and 10 after genuine
opposite algebra. The previous nine-seed list had also imposed a long-tip
filter and omitted the tenth, path-length-homogeneous orbit. Nothing in this
closure uses that filtered list.

The exhaustive all-length cutoff follows directly from factoriality. A
normal word of length `L` has normal contiguous factors in lengths
`2,...,L`, so `L-1` cannot exceed the exact number of required higher normal
paths.

Across the 60 languages there are 13,768 Boolean coefficient supports:

```text
 2,196 positive integral arrow weight
   444 recursive Saorin guard only
10,463 unit-monomial overlap impossible
   404 unit-monomial J^5 impossible
   261 residual syzygy supports
------
13,768
```

Every arbitrary-field coefficient assignment has exactly one of these
supports. The first class is excluded at finite global dimension by Wilson's
graded determinant theorem, and the second by the recursive-guard version of
Saorin's aperiodic-monoid criterion in claim 26. The next two classes have an
overlap or required radical-fifth equation that specializes over `Z` to a
unit-coefficient monomial on the support torus. Such an equation has no
solution over any field.

## Residual syzygy proof

Fix one of the 261 residual supports and a coefficient solution over an
arbitrary field. Put `A=kQ/I`, write `r` for the arrow ideal of `kQ`, and let
`S` be the right simple at the vertex with diagonal Cartan entry four. There
are exactly two monic minimal self-relations at that vertex, with tips of
lengths two and four.

Here minimality is essential. Admissibility gives `I ⊂ r^2`, hence
`rI+Ir ⊂ r^3`. The quadratic relation has its nonnormal quadratic tip
with coefficient one. The quartic relation has active quadratic normal tails;
their number has distribution

```text
one tail:    55 supports
two tails:  152 supports
three tails: 54 supports.
```

Thus both relation classes are nonzero and their degree-two parts are
independent in `I/(rI+Ir)`: the nonnormal quadratic tip of the first cannot
occur among the normal quadratic tails of the second. These classes give two
independent top generators of `Omega^2_A(S)`.

Form the annihilation matrix whose two columns record right multiplication of
those generators by the two outgoing arrows. In 103 supports all `2 x 2`
minors vanish identically. The other 158 supports have 548 nonzero symbolic
minors. For every such minor the certificate gives a denominator-free
integral identity in the specialized overlap and radical-fifth ideal.
Independent Singular and SymPy reconstructions checked all identities; the
denominator-prime set is empty. Therefore every minor vanishes at every
coefficient solution in every characteristic.

The annihilation matrix has rank at most one, so some nonzero combination
`z` of the two generators is killed by the arrow ideal. Independence in the
top ensures `z` remains nonzero modulo `Omega^2(S)J(A)`. Hence `zA` is a copy
of `S`, and a suitable projection from the semisimple top splits the
inclusion. Therefore `S` is a direct summand of `Omega^2(S)`. If `S` had
finite projective dimension, this would give

```text
pd(S) <= pd(Omega^2(S)) = pd(S)-2,
```

a contradiction. Thus `A` has infinite right global dimension, and hence
infinite left global dimension as well.

## Artifacts and audit

The maintained artifacts are:

- `rank-two-dimension12-arbitrary-field-closure.json`;
- its standalone [`generator`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension12-arbitrary-field-closure.py);
- the independent [`verifier`](../../../experiments/cartan-determinant-counterexample/verify-rank-two-dimension12-arbitrary-field-closure.py).

Their SHA-256 hashes at this checkpoint are

```text
01688a3befffa5d11a1582761367970ead2553971b503f8424b7e7bdda870621  generator
0ad6da848f3b1c726baa3009c379a8ef943a64d45b8bee47cb205ba057da6e2b  verifier
5b9ddcfe2c95f7683d4eac60aad9fb3cbbba3dbff3818f4b199b16c9343b2257  certificate
```

The exact commands are

```text
uv run python experiments/cartan-determinant-counterexample/rank-two-dimension12-arbitrary-field-closure.py --output data/cartan-determinant-counterexample/rank-two-dimension12-arbitrary-field-closure.json

uv run python experiments/cartan-determinant-counterexample/verify-rank-two-dimension12-arbitrary-field-closure.py --input data/cartan-determinant-counterexample/rank-two-dimension12-arbitrary-field-closure.json
```

The generator used Python 3.12.11, SymPy 1.14.0, and Singular 4.2.1. The
certificate fixes left-to-right path products, Cartan rows as targets and
columns as sources, and the arrow order `a0<a1<b0<b1`.

Two independent agents reconstructed the finite census and integral lifts.
A third read-only audit rechecked completeness, symmetry, the degree-two
minimality argument, all 548 identities, and the empty bad-prime set. No
mathematical blocker was found. Existing Wilson and Saorin source records
were sufficient; the owner's Benson archive remains the immediate fallback
for any further literature gap.

## Canonical implications

- No split-basic two-simple dimension-12 determinant-`-1` algebra over any
  field has finite global dimension.
- A split-basic two-simple counterexample has dimension at least 13.
- By claim 33, no split-basic exactly-three-simple dimension-13
  counterexample exists; such a counterexample has dimension at least 14.
- The next structural rank-two target is dimension 13, with Cartan matrix
  `[[3,2],[5,3]]` and opposite arrow pairs `(1,2)`, `(1,3)`, or `(1,4)`.
