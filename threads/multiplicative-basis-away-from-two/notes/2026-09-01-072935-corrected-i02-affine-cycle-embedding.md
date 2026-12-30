# The corrected `I02` construction embeds the affine four-cycle

Date: 2026-09-01T07:29:35+09:00
Agent: Codex
Status: proved/agent

## Provenance

This note audits the correction preserved at
an external ChatGPT response.
It supersedes only the failed `I02` subsection of the preceding inbound
response.  The correction was checked directly rather than accepted from the
correspondence.

## Statement

Let `H` be the bipartite orientation of the affine four-cycle with vertices
`C,D,P,Q` and arrows

```text
C -> P,  C -> Q,  D -> P,  D -> Q.
```

There is an exact fully faithful functor

```text
rep H -> rep I02.
```

Consequently `I02` is representation-infinite over every infinite field and
in every characteristic.

## Construction and relation check

For an `H`-representation with arrow maps `a,b,c,d`, put

```text
Omega = C + D + P + Q,    H0 = C + D + P,    E = P + Q.
```

The nine `I02` vertex spaces are

```text
C, Omega, H0, Omega, E, P, C, P, C+D.
```

All arrows except `9 -> 4` are the coordinate inclusions, projections, and
the identity specified in the inbound response.  The last arrow is

```text
Gamma = [ 1  0 ]
        [ 0  1 ]
        [ a  c ]
        [ b  d ] : C+D -> C+D+P+Q.
```

The commutative diamond has both sides equal to the inclusion of `C` into
`Omega`.  The path from `E` through `Omega` to `C` and the path from `C`
through `H0` to `P` are coordinate inclusion followed by projection to a
different summand, so both zero relations hold.

## Fullness audit

A morphism at the two copies of `Omega` is one map `X`, because their
connecting arrow is the identity.  The fixed arrows make `X` preserve the
two flags

```text
C < C+D < C+D+P,
Q < P+Q < D+P+Q.
```

Their intersections recover the four summands:

```text
C,
(C+D) intersect (D+P+Q) = D,
(C+D+P) intersect (P+Q) = P,
Q.
```

Hence

```text
X = f_C + f_D + f_P + f_Q.
```

This is the precise repair of the previous proof: both formerly free
lower-left blocks are eliminated by the complete transverse flags.
All other components are then forced by coordinate arrows.  Naturality for
`Gamma` first identifies the component at vertex `9` with `f_C+f_D` and then
gives

```text
f_P a = a' f_C,    f_Q b = b' f_C,
f_P c = c' f_D,    f_Q d = d' f_D.
```

These are exactly the four equations for a morphism of `H`-representations.
The inverse construction takes the indicated direct sums, proving full
faithfulness.  Exactness is vertexwise.

## Infinite family and relation to the earlier proof

Putting `k` at all four source vertices and arrow scalars `(1,1,1,lambda)`
gives pairwise nonisomorphic bricks.  Thus no classification of Euclidean
quivers is needed for this particular source.

The correction is also a restriction of the previously verified
`Dtilde4 -> I02` embedding.  In that construction take the central space to
be `C+D`; take the first two maps to be its coordinate projections to `C`
and `D`; and take the remaining two maps to be `(a,c)` and `(b,d)`.  Therefore
the corrected proof is not a new mechanism, but it identifies the smaller
hereditary affine source `Atilde3` inside the same transverse-flag argument.

## Canonical implications

The shortest verified hereditary-source package for the five bound
categories is now

```text
kDtilde5 -> A4,
kDtilde6 -> A27 ~= A28,
kDtilde4 -> I01,
kAtilde3 -> I02,
```

with all arrows denoting exact fully faithful functors on finite-dimensional
representation categories.  Every proof is characteristic-independent.
