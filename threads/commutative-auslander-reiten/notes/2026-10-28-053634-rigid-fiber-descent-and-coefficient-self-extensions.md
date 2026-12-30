# A rigid fiber forces descent to the coefficient ring

Date: 2026-10-28T05:36:34+09:00
Agent: /root
Status: `proved/agent`, not independently audited or owner-checked.
No novelty claim is made. No computation or data output was produced
for this proof.

## 1. The tensor decomposition theorem

Let (B,m,k) be a complete commutative Noetherian local ring with a
specified coefficient field k. Let N be a finite faithful B-module.
Assume that

    E=End_B(N) is local,       E/J≅k,       J=rad E,

with the displayed residue isomorphism compatible with k. Endomorphism
multiplication is ordinary composition; modules in this note are left
modules. Let R be a unital associative algebra, finite free over B,
with B central in R. Commutativity of R is not needed.

Suppose an R-module M has B-restriction N^r, r≥1. A choice of that
identification expresses its action as

    ρ:R → M_r(E).

Reduction modulo J gives an r-dimensional module Q over

    G=R/mR.

Changing the identification of M_B with N^r changes Q by an
isomorphism. We call Q the multiplicity module. It is generally not
M/mM: the latter has dimension r·dim_k(N/mN), whereas Q has
dimension r.

**Theorem.** If Ext_G¹(Q,Q)=0, there is an R-module U, free of rank
r over B, with U/mU≅Q, and an R-isomorphism

    M≅U⊗_B N.                                             (1)

Consequently there is an injective homomorphism of graded Yoneda
algebras

    Ext_B^*(N,N) → Ext_R^*(M,M).                            (2)

Neither Ext_G²(Q,Q)=0 nor a pre-existing B-free lift of Q is assumed.
The given action on N^r supplies the lift after descent. The result
applies to finite-dimensional split local coefficient algebras as a
special case, but it also allows positive-dimensional complete B.

## 2. The coefficient filtration

Faithfulness embeds B in the center of E. Since N is finite and B is
Noetherian, E is finite over B. Put

    B_i=B∩J^i,       i≥1.

These are ideals of B, B₁=m, and there are injections of k-vector
spaces

    B_i/B_(i+1) → J^i/J^(i+1).                             (3)

Indeed mE⊂J, so m annihilates the left-hand quotient. It also
annihilates the right-hand quotient. The kernel of the displayed
map is exactly B∩J^(i+1).

Both filtrations are complete and separated. To see the required
cofinality, the finite-dimensional local algebra E/mE has nilpotent
radical, so J^d⊂mE for some d. Hence

    m^n E ⊂ J^n,        J^(dn) ⊂ m^n E.

Artin–Rees applied to the finite B-submodule B⊂E gives a constant c
such that B∩m^nE⊂m^(n−c)B for n≥c. Therefore

    m^n ⊂ B_n,        B_(dn) ⊂ m^(n−c).

Thus the B_i-adic and m-adic topologies on B agree, and the J-adic
and m-adic topologies on E agree. In the Artinian case the
filtrations simply terminate. Notice that E need not be flat over B.

## 3. Descent of the matrices one layer at a time

We construct compatible representations

    λ_i:R → M_r(B/B_i)

and conjugate the given ρ so that its reduction modulo J^i equals
the image of λ_i. At i=1 use the given multiplicity representation
Q over k=B/m.

Assume this has been done at level i. Choose a B-basis of R containing
1, and lift the matrices of λ_i arbitrarily to B/B_(i+1), keeping
the matrix of 1 equal to the identity. Extend B-linearly to a map
λ̃. Its multiplication error is

    e(a,b)=λ̃(ab)−λ̃(a)λ̃(b)
          ∈ M_r(B_i/B_(i+1)).                             (4)

Via the injection B/B_(i+1)→E/J^(i+1), compare λ̃ with the given
representation, already conjugated at the preceding stage. Their
difference is a normalized k-linear map

    z:G → M_r(J^i/J^(i+1)).

The error and difference factor through G because m annihilates
their coefficient layers. Products of two differences vanish:
J^(2i)⊂J^(i+1). Multiplicativity of the original action therefore
says that the image of (4) is

    e(a,b)=Q(a)z(b)−z(ab)+z(a)Q(b).                        (5)

Choose a k-linear retraction π of (3), and apply it entrywise.
The matrices Q(a) have entries in k, so π commutes with the
differential in (5). Consequently

    λ_(i+1)=λ̃+πz

is a genuine representation over B/B_(i+1). This produces the
coefficient-ring lift without assuming any Ext² vanishing.

The difference between its image and the given action is now a
one-cocycle

    ζ:G → End_k(Q)⊗_k(J^i/J^(i+1)).

The quotient of these one-cocycles by inner cocycles is
Ext_G¹(Q,Q)⊗_k(J^i/J^(i+1)). This identification is elementary:
write a self-extension in a k-vector-space splitting as block
matrices, and a change of splitting is an inner cocycle. Rigidity
therefore makes ζ inner. Conjugation by a matrix in
1+M_r(J^i) removes it modulo J^(i+1).

This proves the induction. In the Artinian case it ends after
finitely many steps. In general the conjugating matrices form a
convergent product in GL_r(E), and the λ_i converge to

    λ:R → M_r(B).

Completeness from Section 2 supplies both limits; separation makes
the multiplication identities and the final conjugacy exact.
Let U be B^r with this R-action. The conjugacy identifies its action
on U⊗_B N with ρ, proving (1).

The induced filtration is important. An element of m may lie deep
inside J, so using the ordinary powers m^i in place of B∩J^i would
not justify the layer injection (3). The argument allows this
ramification of the coefficient inclusion.

## 4. Self-extensions survive in every degree

Since U is B-free, the functor

    U⊗_B− : finite B-modules → finite R-modules

is exact. Applying it to Yoneda extensions gives the graded-algebra
map in (2). On restriction to B and after choosing a B-basis of U,
it sends an extension of N to the diagonal sum of r copies of that
extension. Pullback from one summand and pushout to that summand
recovers the original class. Thus the map is injective in every
degree, including degree zero, and it preserves Yoneda products.

In particular, if N has a nonzero first self-extension, no action
on N^r with rigid multiplicity module Q can be rigid over R.
No regular-target Ext assumption is needed for this exclusion.

When R is a finite flat commutative B-algebra with Gorenstein closed
fiber, the usual relative Frobenius comparison also gives

    Ext_R^i(M,R)≅Ext_B^i(N^r,B).

So a regular-orthogonal coefficient N still supplies all the
regular-target vanishings, but rigidity of Q cannot help remove
its self-extensions. The two requirements remain distinct.

## 5. Application to the positive-gap inputs

The positive-gap input has an embedded free submodule Bf, so it is
faithful. It is absolutely indecomposable with residue endomorphism
field equal to its coefficient field. Thus the theorem applies both
to the [transcendental input](2026-10-27-203124-positive-initial-betti-gap.md)
and to the [rational input N(1/6859)](2026-10-28-051808-rational-positive-gap-inputs.md).

For the latter the existing [native certificate](../../../results/commutative-auslander-reiten/initial-gap-rational-specialization.md)
has dim_Q Ext_B¹(N,N)=19. Hence every finite free coefficient
coupling with rigid multiplicity module satisfies

    dim_Q Ext_R¹(M,M)≥19.                                 (6)

The same lower bound holds for the recorded transcendental input.
There is no bound on r, on the size of R, or on the number of its
generators. Nonsplit multiplication and parameter-dependent rings
are allowed. This obstruction does not use the field derivation
from claim 80.

In particular, replacing a free fiber by a large rigid nonfree
fiber does not evade the tensor decomposition. The recorded
Bohmler–Marczinzik rigid seed, and the rigid seed with nonzero second
self-Ext produced by its [universal-extension construction](2026-10-27-112403-nonsplit-thickenings-and-universal-extensions.md),
cannot serve as rigid multiplicity modules in this particular
faithful-coefficient architecture. Their earlier proofs and
provenance are retained; they are not independently audited here.
The theorem does not exclude other uses of those seeds, changed
coefficient restrictions, or intermediate derived constructions.

A candidate action on the pure powers considered here must instead
have Ext_G¹(Q,Q)≠0. Those nonzero classes are precisely where the
descent argument can stop: the residual difference ζ need not be
removable by conjugation. This identifies an actual source of
coupling parameters, rather than asserting that any such parameter
will produce rigidity. Its action relations and all higher Ext
groups still need to be controlled.

## Canonical implications

Claim 81 records the tensor decomposition and all-degree injection
for complete coefficient rings. Both positive-gap models remain
available, but rigid multiplicity modules are excluded for every
finite free coefficient coupling on their pure powers. The next
coupling must use a nonrigid multiplicity module or change the
coefficient restriction. The full commutative Noetherian local ARC
target remains unresolved.
