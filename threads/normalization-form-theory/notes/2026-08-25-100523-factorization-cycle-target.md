# The topological scalar obstruction and factorization cycles

Date: 2026-08-25T10:05:23+09:00
Agent: codex

## Purpose

The universal contour group turns scalar normalization into injectivity of
`∂`. This note identifies that condition with ordinary integral
two-dimensional homology and extracts an elementary finite combinatorial
skeleton from every obstruction.

The result does not yet prove vanishing. It replaces the former vague
cohomology gate by one exact bridge: a reduced closed factorization walk must
be converted into a Jans–Roiter closed chain or another bounded
representation-infinite witness.

## The nonzero nerve

Let `X_P` be the normalized nonzero nerve of a finite ray category `P`. Its
nondegenerate `n`-simplices are sequences

`(μ_n,…,μ_1)`

of nonidentity composable morphisms whose total product is nonzero. The face
maps compose adjacent morphisms or delete an endpoint. Radical nilpotence
bounds `n`, so `X_P` is finite.

The cohomology called `H²(P;G)` in Proposition 14 is exactly the simplicial
cohomology `H²(X_P;G)`.

### Proposition 16

For a finite ray category `P`, the following are equivalent:

1. the contour boundary `∂:C(P)→ℤ^{Q₁}` is injective;
2. `H₂(X_P;ℤ)=0`.

**Status:** `proved/agent`.

### Proof

Use the coefficient group `D=ℂ×`. It is divisible, and it detects every
nonzero finitely generated abelian group: a free generator can be sent to an
element of infinite order, while a nonzero element of finite order can be
detected by a suitable root of unity.

By Corollary 15,

`H²(X_P;D)≅Hom(ker ∂,D)`.

The universal coefficient theorem gives

`H²(X_P;D)≅Hom(H₂(X_P;ℤ),D)`,

because `Ext(H₁(X_P;ℤ),D)=0` for a divisible coefficient group. Both
`ker ∂` and `H₂(X_P;ℤ)` are finitely generated. Hence the first displayed
group vanishes exactly when `ker ∂=0`, and the second vanishes exactly when
`H₂(X_P;ℤ)=0`.

No canonical isomorphism `ker ∂≅H₂` is asserted or needed.

## Boundary cancellation as a finite graph

A nondegenerate `2`-simplex is a nonzero composable pair `(ν,μ)`, with
boundary

`d(ν,μ)=[μ]-[νμ]+[ν]`

up to the fixed global sign convention.

### Proposition 17

Every nonzero integral `2`-cycle in `X_P` contains a closed factorization
walk: a cyclic sequence of signed occurrences of composable pairs in which
successive occurrences share a `1`-simplex with opposite boundary signs.

**Status:** `proved/agent`.

### Proof

Write a cycle as `z=Σ_s c_s s`. Replace a term of coefficient `c_s` by
`|c_s|` formal copies of the oriented simplex `s`, reversing the orientation
when `c_s<0`. Mark the three boundary occurrences on every copy, retaining
their signs and their `1`-simplex labels.

For each `1`-simplex `μ`, the equation `dz=0` says that its positive and
negative marked occurrences have equal cardinality. Pair them arbitrarily.
Make one graph vertex for every oriented simplex copy and one graph edge for
every paired pair of occurrences. Every vertex has degree three, counting
multiplicity. A nonempty finite graph of minimum degree at least two contains
a cycle. Reading its vertices and shared labels gives the required closed
factorization walk.

If two of the three faces of one simplex have the same label, they have the
same sign in the normalized ray-category situation unless one factor is an
identity; identities have been excluded. Thus the pairing does not consume a
positive and negative occurrence inside a single simplex. Allowing such a
pair would in any event only create a length-one closed walk, so it would not
affect existence.

## Associativity walks and the remaining bridge

A nondegenerate `3`-simplex `(ω,ν,μ)` has four composable-pair faces. Its
boundary is the elementary closed factorization walk expressing
associativity. Adding such a boundary changes the representative of a
homology class and performs a local surgery on the cancellation graph.

Call a factorization walk reduced if no sequence of these elementary
associativity surgeries shortens it or removes a backtrack. Proposition 17
and finiteness show that every nonzero `H₂` class has a representative with a
reduced closed factorization walk in its cancellation graph.

The next desired lemma is:

> **Reduced-walk lemma.** In a distributive ray category with at most three
> arrows entering or leaving a point, every reduced closed factorization walk
> determines a Jans–Roiter closed chain.

This statement is not yet proved. It is the precise point at which the order
geometry of the slices `x/P` must enter. If it holds, representation-finiteness
excludes the closed chain, Proposition 16 gives `ker ∂=0`, and Claim 15 gives
scalar normalization over every algebraically closed field.

The prospective proof is finite and local along the walk. At a shared
morphism, the two adjacent factorizations either complete to a commutative
triangle or they do not. A completion is an associativity reduction; after
all such reductions, the successive noncompletable spans are exactly the
local pieces in the definition of a chain. The unresolved task is to verify
that this correspondence survives repeated morphisms, endpoint loops, and
the three-way branching allowed at a point.

