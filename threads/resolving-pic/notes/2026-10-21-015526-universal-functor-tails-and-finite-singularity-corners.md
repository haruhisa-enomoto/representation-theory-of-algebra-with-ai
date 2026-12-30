# Universal functor tails and finite singularity corners

Date: 2026-10-21T01:55:26+09:00
Agent: /root
Constructing agent: `/root/ar_boundary`; proof preserved without independent audit.

Status: `proved/agent`; not independently audited or owner-checked.
No projective--injective counting theorem follows.

## Scope and inputs

Let R be commutative artinian, with its usual finite-module duality D.
Let E be an R-linear Hom-finite Krull--Schmidt exact category whose
additive category is a dualizing R-variety. Assume a finite exact
projective generator P and finite exact injective cogenerator I.
Put

    M = mod E,
    H_X = Hom_E(-,X),
    S_X = H_X/rad_E(-,X).

The boundary sink/source theorem and the exact defect equivalence in
the canonical October 20 notes are inputs, not independently audited.
The new argument below uses AR conflations directly to extend the
boundary-tail statement to every finitely presented functor.

## Every finitely presented functor has a finite-boundary tail

**Theorem.** For any F in M:

1. Every term in degree n>=3 of its minimal projective resolution
   belongs to add H_I.
2. Every term in degree n>=3 of its minimal injective resolution
   belongs to add D Hom_E(P,-).

For a projective-boundary simple S_Q, the previously established
stronger projective-tail bound starts in degree two. Dually, for an
injective-boundary simple S_J, the injective-tail bound starts in
degree two.

**Proof.** If X is an indecomposable noninjective object of E, an AR
conflation starting at X gives the covariant simple

    Hom_E(X,-)/rad_E(X,-)

a projective resolution of length two in mod E^op. Pointwise duality
turns it into an injective resolution of S_X of length two in M.
Hence

    id_M S_X <= 2       whenever X is not injective in E.        (1)

Choose a minimal projective resolution of F in M. Such resolutions
exist: representables form a Krull--Schmidt category, and finite
projective presentations admit minimal projective covers at each
step. Applying Hom_M(-,S_X) to this resolution gives zero
differentials, because every differential is radical and maps into
a simple functor annihilate radical maps between representables.
Consequently the occurrence of H_X as a summand in degree n is
detected by Ext_M^n(F,S_X).

For n>=3, this Ext group vanishes by (1). Thus no noninjective
indecomposable X can occur, proving assertion 1.

Dually, an AR conflation ending at a nonprojective X gives
pd_M S_X<=2. Apply Hom_M(S_X,-) to a minimal injective resolution:
its degree-n indecomposable injective summands are detected by
these Ext groups. Only labels belonging to add P remain in
degrees n>=3, proving assertion 2. QED.

Thus all potentially unbounded projective tails of the entire
functor category, not just its finite-length subcategory, lie in
one finite additive category. The statement has the full Artin
scope specified above.

### A concrete construction in the resolving realization

There is also a direct module construction of the projective tail.
Take the resolving realization C in mod A and its complete
hereditary pair (C,V), whose core is add I. Present F as

    H_X -> H_Y -> F -> 0,

and let K be the ambient kernel of X -> Y. Choose a special
C-precover

    0 -> V_1 -> C_K -> K -> 0.

Its kernel belongs to V. The induced functor sequence is exact
because Ext_A^1(C,V_1)=0. Next resolve V_1 by special C-precovers.
Their domains belong to C intersect V=add I, and their successive
kernels remain in V. Splicing gives

    ... -> H_{I_1} -> H_{I_0} -> H_{C_K}
        -> H_X -> H_Y -> F -> 0.

The displayed I terms start in degree three. This construction
explains the tail without relying on an alternating sum or
termination assertion.

## A fully faithful realization in a finite singularity category

Put

    B=End_E(I)^op.

Write

    D_sg(M)=D^b(M)/K^b(proj M),
    D_sg(B)=D^b(mod B)/K^b(proj B).

**Theorem.** There is a fully faithful exact functor

    D_sg(M) -> D_sg(B).                                       (2)

It is obtained from the eventual H_I-projective tails, not by
applying evaluation at I to arbitrary objects of D^b(M).
Ordinary evaluation need not send all projectives of M to
finite-projective-dimension B-modules.

Here is a detailed construction. Let Z be the full subcategory of
M consisting of objects admitting projective resolutions entirely
in add H_I, including degree zero. By the universal tail theorem,
every third syzygy in M belongs to Z.

Evaluation at I has left adjoint

    L(N)=H_I tensor_B N.

The unit N -> L(N)(I) is an isomorphism, so L is fully faithful.
For F in Z, evaluating its projective resolution and then applying
L recovers that resolution; in particular

    F = L(F(I)).

The image W of Z under evaluation is precisely

    W = { N in mod B :
          Tor_j^B(H_I(X),N)=0 for every X in E and every j>0 }.  (3)

Indeed a projective B-resolution induces an exact resolution by
H_I exactly when the stated pointwise Tor groups vanish.
The equivalence Z -> W is exact. Both categories are closed under
the respective syzygies computed using H_I-projectives and
B-projectives, and evaluation identifies those syzygies.

It also identifies the required stable morphism spaces:

    stable Hom_M(F,F') = stable Hom_B(F(I),F'(I))
       for F,F' in Z.                                        (4)

To justify the possible difference in projective classes in (4),
consider a map F -> Q -> F' through an arbitrary projective Q of
M. Choose an H_I-projective epimorphism H_{I_0} -> F'. Since Q is
projective, Q -> F' lifts through it. Thus the original map
already factors through add H_I. Conversely such a factorization
is projective in M. Full faithfulness of L now gives (4).

For clarity, the passage from (4) to (2) uses the usual
projective-tail description of a singularity category. For objects
U,V of an abelian category with enough projectives, its morphisms
between the corresponding singularity objects are

    colim_r stable Hom(Omega^r U, Omega^r V).

One obtains this description by representing bounded complexes
with bounded-above projective resolutions and quotienting by
bounded complexes of projectives. Truncation discards any finite
initial portion; a map between the remaining tails is a stable
map of syzygies, and further truncation gives the transition
maps. The same description, with an offset between syzygy
degrees, gives morphisms involving arbitrary shifts.

Every object of D_sg(M) is a shift of an object in Z, because one
can first truncate a bounded complex to a module and then take
three further syzygies. For objects in Z, (4) identifies all
terms of the two stable-Hom colimits, including their transition
maps. This proves full faithfulness.

The construction is exact: it identifies projective-resolution
tails degree by degree, commutes with their shifts, and preserves
mapping cones after discarding a finite initial portion. These
are precisely the triangle operations in the above projective-tail
model. This proves (2).

Equivalently, for an individual F in M its image can be written

    (Omega_M^3 F)(I)[3]

in D_sg(B). Changing projective resolutions or taking further
syzygies gives the same object in that category.

## The dual construction and the finite-length contribution

Put A_P=End_E(P)^op, and define

    D_cosg(M)=D^b(M)/K^b(inj M).

Apply the preceding construction to E^op and use D. It gives a
fully faithful exact functor

    D_cosg(M) -> D_cosg(mod A_P).                              (5)

No equivalence between the singularity and cosingularity
categories is being assumed.

Inside D_sg(M), the triangulated subcategory generated by the
images of finite-length functors is generated by the finitely
many projective-boundary simples S_Q, Q an indecomposable
summand of P. Indeed every other simple has projective dimension
at most two, and a finite-length functor is built by finitely
many extensions of its simple factors.

Under (2), these finitely many generators have the concrete
representatives

    N_Q[2],       N_Q=(Omega_M^2 S_Q)(I).

The degree-two tail bound for S_Q guarantees that Omega_M^2 S_Q
belongs to Z. Dually, the finite-length contribution to the
cosingularity category is generated by the injective-boundary
simples, with analogous degree-two representatives.

This is finite generation of a triangulated contribution, not a
count of independent generators: these objects may be zero or
satisfy relations.

## Two limitations witnessed by actual exact categories

### Both embeddings can fail density at once

Take E=mod A for any Artin algebra A. Actual kernels of maps in E
show that every finitely presented contravariant functor has
projective dimension at most two. Applying the same argument to
E^op and dualizing gives injective dimension at most two as well.
Hence

    D_sg(mod E)=0,       D_cosg(mod E)=0.

Choose A=k[epsilon]/(epsilon^2). Here P=I=A, and both finite
corner algebras in (2) and (5) are A. Their singularity and
cosingularity categories are nonzero: the simple A-module has
infinite projective and injective dimensions.

Thus having both boundary-tail structures does not force either
embedding to be dense. In particular, the target singularity
categories cannot automatically be identified through M.

### Finite Loewy length does not terminate the tails

Now take E=proj A with its split exact structure, for the same
dual-numbers algebra. Then P=I=A and mod E is equivalent to
mod A. The simple functor has the minimal projective resolution

    ... --epsilon--> A --epsilon--> A --epsilon--> A -> k -> 0.

Its dual injective resolution is also infinite. Every tail term
belongs to the required finite boundary class, although
rad End_E(P direct-sum I) is nilpotent of index two.

Nilpotence of products of radical maps does not make a complex
of radical differentials terminate: consecutive differentials
already compose to zero. Thus finite Loewy length of the boundary
endomorphism algebra gives no convergence or finite Euler sum.

Both examples satisfy the original exact-category hypotheses and
have equal projective and injective counts. They demonstrate the
limitations of the proposed deductions, not counterexamples to
counting.

## Remaining count obstruction

The universal tail theorem supplies additional AR information, and
(2)--(5) place its unbounded homological part inside finite Artin
algebras. They do not make the embeddings dense, nor do they
establish independence of the finite list of boundary-simple
images. Even the simultaneous projective and injective tail
conditions allow both source singularity categories to vanish.

Consequently this route has not extracted |P|=|I|. A further
argument would have to retain the finite regular boundary data
lost by singularity quotients, or establish a new relation between
the two specific images. No such relation is asserted here.

## Canonical implications

Claim 19 now applies to every finitely presented functor over the full
Artin base, with a degree-three bound, and includes the two fully faithful
tail realizations. The stronger degree-two bounds for boundary simples
are retained. These results use AR conflations but do not resolve counting.
