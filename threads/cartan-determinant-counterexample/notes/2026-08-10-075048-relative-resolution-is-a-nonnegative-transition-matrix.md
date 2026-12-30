# Relative resolution is a nonnegative transition matrix

Date: 2026-08-10T07:50:48+09:00

Agent: codex

## Status

Proved/agent.  This is an exact finite-type reformulation of the remaining
homological gate in Claim 77; it is not a resolution of the Cartan
determinant conjecture.

## 1. Setup

Let `A` be a representation-finite selfinjective algebra and let

```text
N=A direct_sum T,
B=End_A(N)^op,
```

where `T` is a basic sum of selected nonprojective indecomposables.  List the
omitted nonprojective indecomposables as

```text
X_1,...,X_r.
```

For any `A`-module `X`, let

```text
p_X:N_X -> X
```

be its minimal right `add(N)`-approximation and put
`Omega_N(X)=ker p_X`.  Because `A` is a summand of `N`, a projective cover of
`X` factors through `p_X`; hence `p_X` is an epimorphism.

Decompose each first relative kernel as

```text
Omega_N(X_j)
  = N'_j direct_sum direct_sum_i X_i^(f_ij),
N'_j in add(N),
```

and define the nonnegative integral transition matrix

```text
F_T=(f_ij) in Mat_(r x r)(Z_>=0).
```

## 2. Exact transition theorem

Minimal right approximations and their kernels commute with finite direct
sums in a Krull--Schmidt category.  The minimal approximation of an object
of `add(N)` is its identity and has zero kernel.  Therefore, if `v(X)` is the
multiplicity vector of the omitted summands of `X`, then

```text
v(Omega_N(X))=F_T v(X),
v(Omega_N^d(X))=F_T^d v(X).                          (1)
```

It follows immediately that the following are equivalent:

1. every `A`-module has finite `add(N)`-resolution dimension;
2. those dimensions are uniformly bounded;
3. `F_T` is nilpotent;
4. the directed support graph of `F_T` is acyclic.

For `(1)=>(2)`, use representation-finiteness: only finitely many
indecomposable starting modules occur.  The equivalence with `(3)` follows
from (1) applied to the basis vectors.  A nonnegative matrix is nilpotent
exactly when its support graph is acyclic: an acyclic graph admits a
topological ordering making the matrix strictly triangular, while a directed
cycle gives a positive diagonal entry in a power.

Standard relative Auslander theory now gives the equivalent endomorphism
statement

```text
gldim B < infinity  <=>  F_T is nilpotent.           (2)
```

For completeness, `Hom_A(N,-)` identifies `add(N)` with the projective
`B`-modules.  Applied to an approximation sequence it identifies successive
relative kernels with projective syzygies.  Conversely, since `A` is a
summand of `N`, exactness after `Hom_A(N,-)` detects exactness of the lifted
module sequence, and projectivity of `Hom_A(N,X)` forces `X` into `add(N)`.
Thus finite projective dimension of all the modules `Hom_A(N,X)` is
equivalent to finite relative resolution of all `X`; arbitrary `B`-modules
require only the usual two initial presentation steps.

## 3. The counterexample compiler in two matrices

Let `M` be the stable mesh matrix and `J={X_1,...,X_r}` the omitted set.
Claim 77 and (2) give the exact criterion

```text
B is a Cartan counterexample
  <=> det M[J,J] != 1 and F_T is nilpotent.           (3)
```

Finite global dimension already makes a Cartan matrix unimodular, so
`det M[J,J]` must be `+1` or `-1` whenever `F_T` is nilpotent.  Consequently
the live sign target is precisely

```text
det M[J,J]=-1 and the graph of F_T is acyclic.        (4)
```

Negative minors of magnitude greater than one are useful obstruction data
but cannot themselves pass the finite-global-dimension gate.  Future
screens should prioritize determinant `-1`.

The direct-summand recurrences in Claims 79--80 are concrete directed cycles
of `F_T`, possibly seen after several iterations.  Their growing dimension
vectors are secondary; the cycle itself is the decisive certificate.

## 4. The theory-first problem

The restricted sign-growth statement suggested by the computations is now
precise:

```text
det M[J,J]<0  =>  the support graph of F_T has a directed cycle.   (5)
```

A proof of (5) for standard and nonstandard RFS categories would close the
entire partial-generator compiler in that class.  A counterexample to (5)
with determinant `-1` would immediately give a Cartan counterexample through
Claim 77.

This formulation also isolates what a pathological triangulated category
must accomplish.  The translation quiver supplies a negative principal
minor, while the altered cone structure must remove every cycle from the
nonnegative approximation transition graph.  That is a categorical
construction problem, not a blind quiver-and-relations search.

## Canonical implications

- In a representation-finite selfinjective host, the full relative-resolution
  gate is exactly nilpotence of a finite nonnegative integral matrix `F_T`.
- Nontermination is exactly a directed-cycle obstruction, explaining the
  recurring-summand certificates in Claims 79--80.
- The only live negative determinant is `-1`; negative minors of larger
  magnitude are automatically incompatible with finite global dimension.
- The theory-first target is to prove or break the sign-to-cycle implication
  `(5)` without any rank restriction.
