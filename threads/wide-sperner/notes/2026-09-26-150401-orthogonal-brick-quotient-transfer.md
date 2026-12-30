# Quotients affecting a semibrick admit a centered partition

Date: 2026-09-26T15:04:01+09:00
Agent: codex
Status: proved/agent

Let `A` be representation-finite over any field, let `I subset rad A`,
and let `N` be the set of isomorphism classes of bricks not annihilated
by `I`. Suppose that `N` is a semibrick: distinct members have no Hom
in either direction. Write `n=#simples A` and `m=|N|`.

For every subset `E of N`, the wides whose simple-object semibrick meets
`N` in exactly `E` form an induced copy of `wide(B_E)`, with ranks
shifted by `|E|`. Here `B_E` is representation-finite over the same field,
has `n-2|E|` simple objects, and `B_empty=A/I`. Consequently

    m <= floor(n/2),
    w_A(t) = sum_(E subset N) t^|E| w_(B_E)(t).          (1)

All the pieces have ambient rank center `n/2`. Strong Sperner, symmetric
chain decomposition, and symmetric Boolean decomposition therefore
transfer from the pieces. This extends the one-brick quotient transfer;
it does not assume that any affected brick is projective-injective.

The argument handles overlaps between the stars of the affected bricks
by partitioning according to the entire affected simple set. It does not
give a transfer when the affected bricks have nonzero Hom between them.

## 1. Every affected brick has a wide orthogonal category

Fix `S in N`, and let `X` be a brick Hom-orthogonal to `S`. A nonsplit
extension of these two bricks has a brick middle term `M`: the proof
by restriction of endomorphisms to the subobject and quotient works over
arbitrary division endomorphism rings, as in
[`2026-09-26-143045-maximal-brick-orthogonals.md`](2026-09-26-143045-maximal-brick-orthogonals.md),
Section 2.

Such an `M` would be affected, since `S` is its subobject or quotient.
It is distinct from `S` by length. But the injection or projection gives
a nonzero Hom between `M` and `S`, contradicting the hypothesis that
all affected bricks form a semibrick. Thus

    Ext^1_A(S,X)=0=Ext^1_A(X,S).                         (2)

No maximal-length assumption is needed here. The brick-filtration
criterion in Section 1 of the same note now gives a wide category

    D_S = {M : Hom_A(S,M)=Hom_A(M,S)=0}.                 (3)

Every object in it satisfies the two Ext vanishings. Put
`F_S=Filt_A(S)`. Ext and Hom vanishing extend along filtrations, so

    E_S = F_S direct-sum D_S                            (4)

is wide. The same proof identifies all wides having `S` simple with
`wide(D_S)`, shifted up one rank, by `V |-> F_S direct-sum V`.
In particular (4) is their unique maximum.

Every wide here is a representation-finite finite-dimensional module
category, by the realization and reduction already used in claim 40.
The category (4) is proper: otherwise its simple object `S` would be
ambient simple, although `I subset rad A` acts nontrivially on it.
At this stage we have only `rk D_S<=n-2`.

## 2. The coatom count forces equality and separates the stars at the top

Call a wide old if all its simple objects are annihilated by `I`.
The quotient lift

    wide(A/I) -> wide(A),    V |-> Filt_A S(V)           (5)

is a rank-preserving isomorphism onto the induced old subposet. This
is the arbitrary-quotient lifting result in
[`2026-09-26-132006-projective-injective-rejection.md`](2026-09-26-132006-projective-injective-rejection.md),
Section 1. Rank symmetry for both algebras shows that there are exactly
`m` new coatoms, since there are exactly `m` new atoms.

Any new coatom `W` has some `S in N` among its simple objects. By
Section 1, `W subset E_S`. Both are proper, so the rank of the coatom
forces `W=E_S`. For a fixed `S` there is at most one such coatom.
There are `m` possible bricks and exactly `m` new coatoms. Hence all
of the `E_S` are coatoms and are pairwise distinct. In particular,

    rk D_S=n-2.                                        (6)

Moreover, no `T in N minus {S}` is simple in `D_S`. Otherwise it would
be simple in `E_S`, giving `E_T=E_S`, contrary to distinctness. Every
such `T` is nevertheless an object of `D_S`, by Hom orthogonality.
Thus all simple objects of `D_S` are annihilated by `I`.

This last assertion is essential. It will make the induced ideal
radical after restriction to the smaller module category.

## 3. Restricting the quotient to a wide module category

We need a finite-dimensional algebra model that retains the action of
`I`. The following construction supplies one, without assuming that
the wide category is a Serre subcategory.

**Lemma.** Suppose a nonzero wide subcategory `D of mod A` is equivalent
to `mod R` for a finite-dimensional algebra `R`. There are a
finite-dimensional algebra `C`, Morita equivalent to `R`, and a unital
algebra map `phi:A -> C` such that restriction along `phi` is a fully
faithful exact functor with essential image `D`.

To prove it, choose a projective generator `P` of `D` and take
`R=End_A(P)`. The inclusion, after the equivalence with `mod R`, is
the functor

    - tensor_R P : mod R -> mod A.

This follows by comparing finite presentations of right `R`-modules.
Since the functor is exact, the finite left `R`-module `P` is
projective. Since it is faithful, `P` contains every indecomposable
left projective as a summand, up to isomorphism: omitting one would
annihilate its corresponding right simple under tensor. Thus `P` is
a left progenerator.

Set `C=End_R(P)^op`. The right `A`-action on `P` defines `phi:A -> C`.
Morita equivalence identifies `- tensor_R P` with restriction from
`mod C` along this map. It is fully faithful because the original
inclusion is. In particular `phi` is a ring epimorphism, although it
need not be surjective. This proves the lemma. The zero category is
handled separately by the zero algebra.

For any such realization put

    J=C phi(I) C.

A right `C`-module is annihilated by `J` if and only if its restricted
`A`-module is annihilated by `I`. Indeed, `MI=0` implies
`M C phi(I) C=0`, since every `mc` is again an element of `M`; the
converse is immediate. If `I` kills the simple objects of `D`, then
`J` kills every simple `C`-module and therefore

    J subset rad C.                                    (7)

Apply this to `D_S`. Its affected bricks are exactly
`N minus {S}`, and they remain pairwise Hom-orthogonal. The preceding
section ensures (7). Thus the same argument can be repeated inside
`D_S`, with the same field and a radical ideal.

## 4. Intersections lower the rank by two per affected brick

For `E subset N` define

    D_E = {M : Hom_A(S,M)=Hom_A(M,S)=0 for all S in E},
    D_empty=mod A.

Iterating Sections 1--3 gives the following assertions:

1. `D_E` is wide and is a representation-finite module category.
2. Its rank is `n-2|E|`.
3. Every member of `N minus E` is an object of `D_E` but is not
   simple there. All the simple objects of `D_E` are annihilated by `I`.
4. In an algebra realization `A -> C_E` from Section 3, the ideal
   `J_E=C_E phi_E(I) C_E` is radical, and its affected bricks are
   precisely `N minus E`.

For the induction step, choose `S in N minus E` and apply the one-step
argument to `C_E,J_E`. Hom spaces agree with the ambient ones, so the
next orthogonal category is exactly `D_(E union {S})`. Its rank drops
by two, and the other assertions are preserved by (7). This also
shows that the category is independent of the order of the steps.
The chosen algebra model need only be specified up to the indicated
equivalence. At `E=N`, nonnegativity of the rank proves `2m<=n`.

Put

    B_E=C_E/J_E,
    C_empty=A,       J_empty=I.                         (8)

Because `J_E` is radical, `B_E` has the same number `n-2|E|` of simple
objects as `C_E`. It is representation-finite: all its modules inflate
to modules of the representation-finite algebra `C_E`. In rank zero
we use the zero algebra, with a one-element wide poset.

## 5. Partition by the entire affected simple set

Let `P_E` consist of the wides `W` satisfying `S(W) intersect N=E`.
All the other simple objects of `W` lie in `D_E`, and are annihilated
by `I`. Equation (2) separates their filtration category from the
members of `E`. Thus `W` has the unique form

    W = (direct-sum_(S in E) Filt_A(S)) direct-sum V,   (9)

where `V` is a wide of `D_E` whose simple objects are all annihilated
by `I`. Conversely each such expression has affected simple set
exactly `E`.

Inside `D_E`, apply the quotient lift (5) to `C_E -> B_E`. Its old
wides are exactly these `V`. The lift is an induced order isomorphism,
and so is adjoining the fixed direct factor in (9). Consequently

    P_E is isomorphic to wide(B_E),
    rk_A W=|E|+rk_(B_E) V.                             (10)

Uniqueness and order reflection can also be read directly from the
product: a wide subcategory contains the images of all idempotent
projections, so intersection with `D_E` recovers its variable factor.
The `P_E` are disjoint and cover `wide(A)`. This proves (1).

The quotient lift concerns the simple objects of `V`, not all its
member modules. Some members of a lifted old wide can still have
nonzero `I`-action. Replacing the lift by the full subcategory of
annihilated modules would not prove (9)--(10).

## 6. Transfer and the restriction on a minimal counterexample

Suppose every `wide(B_E)` is strongly Sperner. Its symmetric unimodal
rank sequence, shifted by `|E|`, has center

    |E| + (n-2|E|)/2 = n/2.

An `r`-family in `wide(A)` intersects each induced piece `P_E` in
an `r`-family. Apply strong Sperner in every piece and add. The same
`r` central ambient ranks realize all these largest-rank sums,
padding each piece by zero ranks outside its support. By (1), the
result is exactly the sum of the `r` largest rank sizes of `wide(A)`.
The union of these ambient ranks attains the bound. This proves
strong Sperner for `wide(A)`.

Symmetric chain or Boolean decompositions likewise combine across
the disjoint induced pieces, since all centers agree. No compatibility
of separately chosen matchings on overlapping stars is asserted or
needed: (9) has already made the pieces disjoint.

For `I` nonzero, the empty piece is the smaller-dimensional quotient
`A/I`, and all nonempty pieces have fewer ambient simple objects.
Thus the lexicographic induction on

    (#simples, dimension of a basic algebra)

is valid. If `N` is empty, quotient lifting alone preserves the whole
wide poset. We obtain the strengthened necessary condition:

**Corollary.** In a counterexample minimal in this lexicographic
order over a fixed field, every nonzero radical ideal affects two
distinct bricks with a nonzero Hom in at least one direction.

The condition is stronger than merely requiring at least two affected
bricks. It does not exclude ideals with such interacting bricks, and
does not settle the campaign conjecture.

## 7. A connected example with two affected bricks

Consider the algebra, over any field, with arrows

    a:1->3,  b:2->3,  c:3->4,  d:3->5,
    ad=bc=0.

The projectives `P=e_1 A` and `Q=e_2 A` are the thin path modules on
`1->3->4` and `2->3->5`. They are also the injectives at 4 and 5,
respectively, as inspection of the path bases of `Ae_4` and `Ae_5`
shows. Both are bricks, and `Hom(P,Q)=Hom(Q,P)=0`.

Take `I=span_k{ac,bd}`. These are the two socle ideals. The
projective-injective deletion argument in claim 45 shows that `I`
affects exactly the indecomposables `P,Q`. That deletion argument
does not require representation-finiteness: a nonzero socle action
on an indecomposable splits off the corresponding projective-injective.
The quotient `B=A/I` is radical-square-zero. Its modules split into
representations of the incoming and outgoing three-vertex forks and
simples, by decomposing the central space into the incoming image,
a complement in the common outgoing kernel, and a complement to that
kernel. Thus `B` is representation-finite, and deletion also proves
that `A` is representation-finite.

Here `n=5`, and the four pieces in (10) are given by

| Affected simple set | Algebra `B_E` | Rank shift |
|---|---|---|
| empty | `A/I` | 0 |
| `{P}` | `k(2->3->5)/(length-two path)` | 1 |
| `{Q}` | `k(1->3->4)/(length-two path)` | 1 |
| `{P,Q}` | `k` at vertex 3 | 2 |

Indeed, orthogonality to a projective-injective with top `S_i` and
socle `S_j` means vanishing at vertices `i,j`. Therefore
`D_P=mod k(2->3->5)`, `D_Q=mod k(1->3->4)`, and
`D_{P,Q}=add S_3`. Restricting the ideal kills the remaining length-two
path in each single-brick reduction. This example is connected; the
two affected modules even share the central vertex. All assertions
here follow from the path bases and the deletion argument, without
a finite-field enumeration.

This also gives an explicit positive application. The indecomposables
of `B` are its five simples, the four arrow modules, and the two
three-vertex fork modules; all are thin bricks. Its rank-two semibricks
number

    10 + 4*3 + 2*2 + 2 = 28.

The terms count pairs of ambient simples, pairs of an arrow module
with a compatible ambient simple, pairs of a fork module with such
a simple, and pairs of nonsimple bricks. In the last group only the
two incoming arrow modules and the two outgoing arrow modules give
Hom-orthogonal pairs. Thus rank symmetry gives

    w_B(t)=1+11t+28t^2+28t^3+11t^4+t^5.

The bounds in claim 40 apply: `11<=2H(5,1)=12` and
`28=2H(5,2)`. Hence `wide(B)` is strongly Sperner. Each single-brick
piece has a symmetric Boolean decomposition by claim 44, since its
only nonsimple bricks are arrow modules. The last piece is `wide(k)`.
The transfer therefore proves strong Sperner for `A` over every field,
with rank vector `(1,13,39,39,13,1)`.

## 8. Orthogonal reductions for components of the affected-brick Hom graph

Drop the semibrick hypothesis on `N`. Form the undirected graph on `N`
in which distinct bricks are adjacent when either Hom space is nonzero.
Let `K` be a union of connected components, and define `D_K` by simultaneous
two-sided Hom orthogonality, as in Section 4.

For a brick `X in D_K` and `S in K`, a nonsplit extension between `S,X`
would have a brick middle term `M`. It is affected and has a nonzero Hom
with `S`, so it lies in the same component as `S` and hence in `K`.
But it also has a nonzero Hom with `X`, contradicting `X in D_K`.
Thus all `Ext^1(S,X)` and `Ext^1(X,S)` vanish. Apply the general
brick-filtration criterion to the single module `direct-sum_(S in K) S`.
It proves that `D_K` is wide, with both Ext vanishings on all its objects.

There is also a sharper choice of individual brick in claim 48. Choose
`S` of maximal length within one connected component of this graph.
For any Hom-orthogonal brick `X`, a nonsplit extension between `S,X`
would again give an affected brick `M` in the same component as `S`.
Its greater length is impossible. Thus the whole proof of claim 48,
including `rk D_S<=n-2` and its conditional downward-Hall assertion,
applies with this componentwise maximality hypothesis. Global maximality
among all affected bricks is unnecessary.

For nonempty `K`, choose such an `S` in one of its components.
Then `D_K subset D_S`, so `rk D_K<=n-2`. The other affected components
remain as objects of `D_K`, and are exactly its affected bricks.
They need not be known to avoid its simple objects. The coatom-count
argument of Section 2 established that avoidance under the semibrick
hypothesis; we have not established it for interacting components.
Therefore these wider orthogonal reductions do not supply the centered
partition of Section 5 for a general ideal.

## Canonical implications

Strengthen claim 46's one-brick transfer to the semibrick hypothesis
and retain its separate Boolean-neighborhood theorem for arbitrary
radical quotients. The maximal-brick theorem of claim 48 still has
independent scope when the full affected set is not Hom-orthogonal.
Section 8 strengthens its maximality hypothesis to one connected
component of the affected-brick Hom graph and also supplies orthogonal
categories for unions of components.

The new restriction on a minimal counterexample is the corollary in
Section 6. General quotient transfer and the full conjecture remain
open. In particular, this theorem does not assert that having an
orthogonal category of rank `n-2` alone makes a brick removable by
an algebra quotient.
