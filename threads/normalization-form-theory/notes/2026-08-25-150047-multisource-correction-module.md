# Separated multisource corrections form a distributive module

Date: 2026-08-25T15:00:47+09:00
Agent: codex

## Purpose

Proposition 79 shows that all simultaneous corrections from one admissible
source block form a short chain. A global collision may have several distinct
sources meeting one target. This note places all of those sources into one
constrained graph family.

When the source objects are pairwise nonisomorphic and the target is not one
of them, the stabilizer is a basic algebra with one simple for each source.
Finite constrainedness forces the resulting correction module to have a
finite submodule lattice. Over the infinite ground field that lattice is
automatically distributive, and every semisimple subquotient is square-free.

Thus separated source blocks cannot support an arbitrary subspace
configuration. They form a finite poset of short radical coordinates. The
only case not covered by this argument is precisely the diagonal or repeated
object case, where residue matrices can mix the marked source and target and
where a fold may occur.

## Multisource setup

Retain the relative radical-trivial layer

`0→T→N→Q→0`                                       `(80.1)`

and ultimate quotient `Q→K` from Claim 22. Choose pairwise nonisomorphic
indecomposables `X₁,…,X_r`, nonzero subspaces

`U_i⊂Q(X_i)`

which inject into `K(X_i)`, and an indecomposable `Y` not isomorphic to any
`X_i`. Put

`X=⊕_{i=1}^rX_i`,  `U=⊕_{i=1}^rU_i⊂Q(X)`.

Choose a lift `s:U→N(X)`. Define

`A_U={a∈End_𝒞(X) | Q(a)U⊂U}`,                      `(80.2)`

`D_{U,Y}={c∈𝒞(X,Y) | Q(c)U=0}`,

and

`C_{U,Y}=Hom_k(U,T(Y))/{N(c)s | c∈D_{U,Y}}`.       `(80.3)`

As in `(79.6)`, precomposition makes `(80.3)` a right `A_U`-module.

The block idempotents of `X` preserve `U`, so they belong to `A_U`.
All off-diagonal blocks between the nonisomorphic `X_i` are radical.
Consequently

`A_U/rad A_U≅k^r`.                                 `(80.4)`

In particular, `A_U` is a basic finite-dimensional algebra with exactly
`r` one-dimensional simple modules.

### Proposition 80 — Separated multisource correction theorem

The module `C_{U,Y}` has a finite distributive submodule lattice. Every
semisimple subquotient is square-free. If `d=dim U`, then

`C_{U,Y}(rad A_U)^d=0`

and

`dim C_{U,Y}≤rd≤3r²`.                               `(80.5)`

#### Proof

For `h∈Hom_k(U,T(Y))`, form the admissible graph lift

`F_h=(U,(s,h),X⊕Y)`.

Exactly as in Proposition 79, an isomorphism `F_h≅F_{h′}` gives

`τ(c)+μh=h′ρ(a)`                                   `(80.6)`

for a unit `a∈A_U`, a scalar `μ∈k×`, and `c∈D_{U,Y}`. Hence one isomorphism
class maps into one `A_U×`-orbit on `C_{U,Y}`. Finite constrainedness and
Krull–Schmidt imply that the fixed graph family has finitely many isomorphism
classes, so `A_U×` has finitely many orbits on `C_{U,Y}`.

We first show that unit orbits on a finite module over a finite-dimensional
algebra are exactly its cyclic submodules. Only one direction requires an
argument. Suppose `xA=yA` and `y=xa`. Then `x=xab` for some `b`, so

`i=1-ab∈ann_r(x)`.

Thus `aA+iA=A`. Reduce modulo `rad A`. In the present basic algebra
`A/rad A=k^r`. Choose `t` coordinatewise so that the image of `a+it` has no
zero coordinate: where the coordinate of `a` is already nonzero take that
of `t` to be zero, and where it is zero the equation `ab+i=1` makes the
coordinate of `i` equal to one. Then `a+it` is invertible modulo `rad A`,
hence is a unit of `A`. Since `it∈ann_r(x)`, it sends `x` to `y`. This proves
the assertion.

Therefore `C_{U,Y}` has only finitely many cyclic submodules. Every submodule
is a finite sum of cyclic submodules, so its entire submodule lattice is
finite.

A module with finite submodule lattice over the infinite field `k` has a
distributive submodule lattice. Indeed, a nondistributive interval in a
modular lattice contains a diamond. After quotienting its bottom, write the
top as a direct sum `P⊕Q` of two middle terms. A third middle term
complementary to both is the graph of an isomorphism between `P` and `Q`.
The graphs of all nonzero scalar multiples of that isomorphism are infinitely
many submodules, a contradiction.

Likewise, no semisimple subquotient can contain two copies of one simple
module: the infinitely many lines in `S⊕S` would lift to infinitely many
submodules. This proves square-freeness.

Let `J=rad A_U`. The `d`-dimensional module `U` satisfies `ρ(J^d)U=0`, so
precomposition gives `C_{U,Y}J^d=0`. Each radical layer

`C_{U,Y}J^n/C_{U,Y}J^{n+1}`

is semisimple and square-free. By `(80.4)` it therefore has dimension at
most `r`. There are at most `d` nonzero layers, proving
`dim C_{U,Y}≤rd`. Finally

`d=∑_i dim U_i≤∑_i dim K(X_i)≤3r`

by Claim 2, which proves `(80.5)`. ∎

## Structural interpretation

The submodule lattice of `C_{U,Y}` is a finite distributive lattice, hence is
the lattice of lower sets of its poset of join-irreducible submodules. This
poset is an intrinsic carrier for separated terminal corrections.

Each radical layer is square-free: a source label occurs at most once in a
given semisimple layer. Along one source label, Proposition 79 gives a chain
of length at most three. Off-diagonal source maps can only add order relations
between these short chains. Therefore:

- incomparable coordinates are genuinely separated and are subject to the
  hyperplane carrier of Claim 17;
- comparable coordinates contract along radical transport; and
- a support-minimal failure not removed by these operations must close after
  finitely many transports, producing the gain-cycle target of Claim 24.

The last bullet is a reduction target, not yet a theorem: one must still
prove that every support-minimal correction dependence in the distributive
module yields the required admissible carrier and that extra stabilizers only
contract its poset.

The hypothesis `Y≄X_i` is informative rather than cosmetic. If the target is
one of the source summands, the semisimple quotient of `End(X⊕Y)` contains a
matrix block which mixes the marked source with the trivial target. Equation
`(80.6)` then need not preserve the correction module by a basic-unit action.
That diagonal mixing is the only configuration left outside the distributive
multisource theorem, and is the natural location for the loop-square fold.

## Canonical implications

- All simultaneous corrections from distinct sources to a new target form a
  finite distributive module.
- Every semisimple correction layer is square-free, and each source-local
  chain has length at most three.
- Arbitrary subspace arrangements and higher matroid branching are excluded
  away from repeated/diagonal objects.
- The global nonfolded obstruction is reduced to order transport in a finite
  poset of short chains; the diagonal repeated-object case is isolated for
  separate fold analysis.
