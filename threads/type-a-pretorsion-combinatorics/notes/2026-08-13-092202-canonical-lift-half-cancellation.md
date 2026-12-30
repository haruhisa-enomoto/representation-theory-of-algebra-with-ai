# Canonical-lift half-cancellation

Date: 2026-08-13T09:22:02+09:00
Agent: codex
Type: conjecture and computational boundary
Strand: QNEG

## Summary

The right-covered terrain graphs do more than supply the Genocchi value of
the signed terrain sum.  Their canonical sparse lifts appear to form the
entire unmatched core of a rank-compatible one-edge matching on even terrain
graphs.

Precisely, set

```text
K_r={L(H):H in RCT_r} subset TLbar_(2r).
```

The proposed canonical-lift half-cancellation is

> The flip graph induced by `TLbar_(2r)\K_r`, with an edge for toggling one
> nonpath edge, has a perfect matching for every `r>=1`.

This is open.  It is verified exactly by exhaustive matching for `r<=4`.
Its coefficientwise consequence is verified by exact q-Gandhi recurrences
for `r<=8`.

## 1. Why this is the right Genocchi core

Claim 4 gives an injective canonical lift

```text
L:RCT_r -> TLbar_(2r)
```

with

```text
|E(L(H))|=2|E(H)|-(r-1).
```

Therefore its rank polynomial is

```text
C_r(q)=sum_(H in RCT_r)q^(2|E(H)|-(r-1))
      =q^(r-1)B_(r-1)(1,q^2).                       (1)
```

In particular `#K_r=G_(2r)`.  Also every lift has edge-rank parity `r-1`,
so `C_r(-1)=(-1)^(r-1)G_(2r)`, the signed value of the whole terrain class.
Thus divisibility of `P_(2r)(q)-C_r(q)` by `1+q` is already forced.  The new
content is positivity and an object-level pairing.

## 2. Conjectural strengthening

Write

```text
P_(2r)(q)=sum_(G in TLbar_(2r))q^|E(G)|.
```

A perfect one-edge matching of the complement would imply

```text
P_(2r)(q)-q^(r-1)B_(r-1)(1,q^2)=(1+q)A_r(q),        (2)
```

where `A_r(q)` is the rank generating polynomial of the lower members of the
matched pairs and hence belongs to `N[q]`.

The point of (2) is not another evaluation of a q-Gandhi polynomial.  It
would decompose the second-kind terrain model into an explicit first-kind
Genocchi skeleton and a rank-compatible Boolean remainder.  This directly
links the image-closed and pretorsion enumerators at object level.

## 3. Exact boundary

Exhaustive terrain enumeration and maximum matching give perfect complement
matchings for `r=1,2,3,4`.  The nontrivial rows are

```text
 r   complement size   matching pairs
 2                 6                3
 3               292              146
 4             42254            21127.
```

The matching is allowed to choose any legal one-edge flip; it is not yet a
uniform local rule.  Simple fixed lexicographic and reverse-lexicographic
greedy orders already fail in the small cases, so a proof must capture more
structure than a single global coordinate priority.

Independently, exact first- and second-kind q-Gandhi recurrences verify that
the quotient `A_r(q)` in (2) is coefficientwise nonnegative for `1<=r<=8`.
The corresponding terrain/core/half-complement counts are

```text
(1,1,0),
(7,1,3),
(295,3,146),
(42271,17,21127),
(15366679,155,7683262),
(11860602415,2073,5930300171),
(17233254330343,38227,8616627146058),
(43212125903877439,929569,21606062951473935).
```

Status: `verified-computationally` in the stated finite ranges; the all-rank
statements are `open`.

## 4. Relation to the failed decimation formula

Claim 23 shows that the even-vertex decimation fibers do not independently
collapse onto the right-covered class.  The first extra fibers cancel only
after a secondary rematching which exposes a projection-defect edge first.

The present conjecture keeps the desired global conclusion but no longer
prescribes the wrong fiberwise mechanism.  It asks for one matching on the
whole complement of the canonical Genocchi core.  The perfect matchings
through `r=4` show that the first decimation corrections can indeed be
absorbed globally without changing the core.

## 5. Evidence

- `experiments/type-a-pretorsion-combinatorics/terrain_canonical_half_cancellation.py`;
- `data/type-a-pretorsion-combinatorics/terrain_canonical_half_cancellation_v1.json`;
- `results/type-a-pretorsion-combinatorics/terrain_canonical_half_cancellation_v1.md`.

The verifier records the complete quotient coefficients through `r=8` and
the exact maximum-matching statistics through `r=4`.

## Canonical implications

1. Make canonical-lift half-cancellation, rather than fiberwise decimation,
   the central Genocchi-combinatorial target.
2. Retain the exact boundaries `r<=4` for object matchings and `r<=8` for
   coefficientwise positivity.
3. Seek a structural matching or positive path decomposition leaving exactly
   `K_r` unmatched.

