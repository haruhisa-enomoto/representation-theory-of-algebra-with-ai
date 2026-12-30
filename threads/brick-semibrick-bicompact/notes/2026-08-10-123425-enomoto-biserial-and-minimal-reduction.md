# Enomoto's conjecture for biserial algebras and a minimal-counterexample reduction

Date: 2026-08-10T12:34:25+09:00
Agent: codex

## Result

Let `A` be a finite-dimensional algebra over an algebraically closed field.

1. If there is a King weight `theta` and infinitely many pairwise
   nonisomorphic `theta`-stable `A`-modules, then `mod A` contains an infinite
   semibrick.
2. The literature proves Enomoto's infinite-semibrick conjecture when `A`
   is biserial, or when its Auslander--Reiten quiver has a generalized
   standard component, as a consequence of stronger fixed-dimension
   theorems.
3. If Enomoto's conjecture fails, then it has a minimal brick-infinite
   counterexample `B` which is brick-discrete and E-finite, is not strictly
   wild, and has only finitely many tau-rigid bricks and only finitely many
   unfaithful bricks.

The second assertion is `proved/literature`: Mousavand--Paquette prove both
the fixed-dimension semibrick theorem and the second brick-Brauer--Thrall
conjecture for biserial algebras. The third is a synthesis of their reduction
theorems with Asai's construction of an infinite semibrick from a non-rigid
integral g-vector. The unrestricted conjecture remains open.

## Stable modules form a semibrick

Fix the convention that a nonzero module `M` is `theta`-stable when

```text
theta(M)=0,
theta(L)<0 for every nonzero proper submodule L of M.
```

Let `M,N` be nonisomorphic `theta`-stable modules and suppose that
`f:M -> N` is nonzero. Its image `I` is a nonzero quotient of `M` and a
nonzero submodule of `N`. If `I` is proper in both, stability gives

```text
theta(I)>0       (as a proper quotient of M),
theta(I)<0       (as a proper submodule of N),
```

a contradiction. If `I=N`, then `theta(ker f)=0`; stability of `M` forces
`ker f=0`, so `f` is an isomorphism. The case `I=M` is dual. Thus every
nonzero map between stable modules of weight zero is an isomorphism, and

```text
Hom_A(M,N)=0
```

for nonisomorphic stable modules. Any infinite family of pairwise
nonisomorphic modules stable for one weight is therefore an infinite
semibrick.

## The biserial case

Mousavand--Paquette, *Hom-orthogonal modules and brick-Brauer-Thrall
conjectures*, arXiv:2407.20877v2, Proposition
`2nd bBT gives an infinite family of orthogonal bricks` (source lines
577--594), prove the stronger statement

```text
infinitely many bricks of one dimension
    ==> an infinite semibrick of bricks of that same dimension.
```

Their Remark `on semibrick conjecture` at source lines 599--607 records that
the second brick-Brauer--Thrall conjecture therefore implies Enomoto's
conjecture. At source lines 610--624 they also record the reduction through
minimal brick-infinite quotients and the biserial application.

Mousavand--Paquette, *Biserial algebras and generic bricks*,
arXiv:2209.05696v2, work over an algebraically closed field (source line
244). Their Corollary `all equivalences for brick-inf biserial algs`, source
lines 1028--1048, proves for a biserial algebra `A` that the following are
equivalent:

```text
A is brick-infinite;
there is a weight theta with infinitely many nonisomorphic theta-stable
A-modules.
```

Their fixed-dimension theorem, or directly the preceding stable-module
lemma, proves that a brick-infinite biserial algebra has an infinite
semibrick. Conversely, an infinite semibrick is of course an infinite family
of bricks. Hence, for
finite-dimensional biserial algebras over an algebraically closed field,

```text
A is brick-infinite  <=>  mod A contains an infinite semibrick.
```

One may also see the family concretely from their proof. A minimal
brick-infinite biserial quotient is either hereditary of affine type
`A-tilde` or a generalized barbell algebra (source lines 294--303), and it
has a brick band whose homogeneous specializations are stable for one
weight (source lines 960--982 and 1043--1048). Inflation along the quotient
preserves both bricks and Hom-orthogonality.

Thus Enomoto's conjecture for biserial algebras is already
`proved/literature`, and includes string, gentle, and special biserial
algebras. The algebraically closed hypothesis is inherited from
Mousavand--Paquette; their classification does not by itself certify the
same implication over an arbitrary field.

The same paper proves a second broad representation-theoretic case.
Corollary `all bBT conjectures for gen. stan. comp.`, source lines
800--809, says that if the Auslander--Reiten quiver of `A` has a generalized
standard component, then brick-infiniteness is equivalent to the existence
of an infinite semibrick (and also to an infinite fixed-dimension stable
family). Thus the conjecture also holds for every algebra in this class. In
particular, a counterexample can have no preprojective component and no
generalized standard stable tube.

## What a minimal counterexample must look like

Suppose that `A` is a counterexample to Enomoto's conjecture over an
algebraically closed field. Choose a quotient `B=A/J` of minimal dimension
among the brick-infinite quotients. Then `B` is minimal brick-infinite. Any
infinite semibrick in `mod B` remains one after inflation to `mod A`, so `B`
is itself a counterexample.

First, `B` cannot be strictly wild. A representation embedding from the
three-arrow Kronecker algebra carries the pairwise Hom-orthogonal family of
dimension-vector `(1,1)` bricks to an infinite semibrick in `mod B`.
Mousavand--Paquette state this explicitly in *Brick infinite algebras admit
infinitely many non-tau-rigid bricks*, arXiv:2606.27063v1, source lines
350--358.

Second, `B` can have only finitely many tau-rigid bricks. If it had
infinitely many, Mousavand--Paquette's Proposition `nonrigid-g` gives a
non-rigid integral g-vector (source lines 364--382). Asai's Theorem 5.4,
quoted at source lines 246--260 of the same paper, then produces an infinite
semibrick. This again contradicts the choice of `B`.

Third, `B` must be brick-discrete: it cannot have infinitely many bricks of
one dimension. Otherwise arXiv:2407.20877v2, source lines 577--607, directly
produces an infinite semibrick. Thus a counterexample to Enomoto is
automatically a counterexample to the second brick-Brauer--Thrall
conjecture.

Fourth, `B` must be E-finite, meaning that every integral g-vector is rigid.
Otherwise Asai's Theorem 5.4 again produces an infinite semibrick. Thus it is
also a counterexample to Demonet's lattice-point conjecture: its tau-tilting
fan contains every rational point while missing an irrational direction.

Finally, only finitely many bricks of `B` can be unfaithful.
Mousavand--Paquette prove that a minimal brick-infinite algebra with
infinitely many unfaithful bricks has an infinite fixed-dimension semibrick;
see arXiv:2407.20877v2, source lines 610--624.

The same source gives three further restrictions which make the residual
case more concrete.

First, Proposition `1-side vanishing Hom of two modules`, source lines
652--683, says that if one irreducible component `Z` of a module variety
contains nonisomorphic modules `X,Y` with

```text
Hom_B(X,Y)=0,
```

then `B` has an infinite fixed-dimension semibrick. Consequently, in a
counterexample every ordered pair of nonisomorphic modules in the same
irreducible component has nonzero Hom. Applying this also to the reversed
ordered pair gives

```text
Hom_B(X,Y) != 0 and Hom_B(Y,X) != 0.
```

Second, brick-discreteness implies that every brick component contains just
one brick orbit, and that orbit is dense (source lines 346--374). Thus every
brick in the residual counterexample is an isolated brick orbit in its
component; the infinitely many bricks must escape through unbounded
dimensions rather than move in a positive-dimensional family.

Third, Proposition `bricks with pd=1`, source lines 380--388, says that a
brick of projective dimension at most one is either tau-rigid or belongs to
an infinite family of bricks of the same dimension. Since `B` is
brick-discrete and has only finitely many tau-rigid bricks, only finitely
many bricks of `B` have projective dimension at most one. The conjecture and
all the preceding properties are invariant under passage to the opposite
algebra via vector-space duality. Applying the same argument to `B^op`
shows that only finitely many bricks of `B` have injective dimension at most
one.

Finally, Corollary `all bBT conjectures for gen. stan. comp.`, source lines
800--809, proves the conjecture for any algebra whose Auslander--Reiten
quiver has a generalized standard component. Hence the Auslander--Reiten
quiver of `B` has no generalized standard component at all.

Thus the unresolved core of Enomoto's conjecture can be restricted to

```text
minimal brick-infinite,
not strictly wild,
brick-discrete and E-finite,
only finitely many tau-rigid bricks,
only finitely many unfaithful bricks,
only finitely many bricks of projective or injective dimension at most one,
no generalized standard Auslander--Reiten component,
two-way Hom-nonvanishing inside every irreducible module-variety component.
```

The 2026 Mousavand--Paquette theorem shows that every brick-infinite algebra
has infinitely many non-tau-rigid bricks; in the remaining minimal regime,
almost all bricks may therefore be non-tau-rigid. This explains why the
tau-convergence route does not automatically finish the conjecture: its
input is an infinite family of tau-rigid bricks.

## Canonical implications

- Enomoto's infinite-semibrick conjecture holds for finite-dimensional
  biserial algebras and for algebras with a generalized standard
  Auslander--Reiten component, over an algebraically closed field
  (`proved/literature`).
- A minimal counterexample over an algebraically closed field must be
  non-strictly-wild, brick-discrete, and E-finite, with only finitely many
  tau-rigid bricks, only finitely many unfaithful bricks, and only finitely
  many bricks of projective or injective dimension at most one. It has no
  generalized standard Auslander--Reiten component, and no irreducible
  module-variety component contains a one-way Hom-vanishing pair.
- The remaining Enomoto campaign should study non-tau-rigid brick families,
  higher-homological isolated brick orbits, irrational accumulation in the
  tau-tilting fan, and faithful brick components, rather than seek another
  consequence of tau-convergence.
