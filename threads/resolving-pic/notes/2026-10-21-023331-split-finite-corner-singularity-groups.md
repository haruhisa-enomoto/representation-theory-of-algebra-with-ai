# Split finite-corner singularity groups and boundary generation

Date: 2026-10-21T02:33:31+09:00
Agent: /root
Constructing agent: `/root/ar_boundary`; proof preserved without independent audit.
Status: `proved/agent`; not independently audited or owner-checked.
Resolving PIC and the unmatched-boundary count remain open.

The universal functor-tail theorem and the finite-corner defect statements
are inputs from this agent's preceding constructions, now recorded in
claim 19. The exact Grothendieck rank theorem and the Cartan-kernel
identities used in the last section are inputs from
`/root/tensor_goodness`; they are not audited here.

## Setting and input

Let E be a Hom-finite Krull--Schmidt exact dualizing R-variety over a
commutative artinian ring, with finite exact projective generator P and
injective cogenerator I. Put

    M=mod E,                H_X=Hom_E(-,X),
    J_X=D Hom_E(X,-).

Choose G basic with add G=add(P direct-sum I), and write

    Gamma=End_E(G)^op,      r:M -> mod Gamma,     rF=F(G).

The exact evaluation functor has fully faithful left and right sections

    L(N)=H_G tensor_Gamma N,
    R(N)(X)=Hom_Gamma(H_X(G),N),
    rL=id=rR.

Let K=ker r. The following previously established facts are the input.

1. K is a Serre subcategory of M, and r induces the abelian quotient
   M/K equivalent to mod Gamma.
2. Every object of K has projective and injective dimension at most two
   in M.
3. Every F in M has a projective resolution whose terms from degree
   three belong to add H_I, and an injective resolution whose terms from
   degree three belong to add J_P.
4. Every indecomposable X has a finitely presented simple functor S_X.
   If X is nonprojective then pd S_X<=2; if X is noninjective then
   id S_X<=2.

Write

    D_sg(M)=D^b(M)/K^b(proj M),
    D_cosg(M)=D^b(M)/K^b(inj M),

and use the analogous notation for Gamma. No idempotent completion is
silently inserted.

The tail construction gives fully faithful exact functors

    J_sg:D_sg(M) -> D_sg(Gamma),
    J_co:D_cosg(M) -> D_cosg(Gamma).                         (1)

The earlier tail note used End(I)^op for the first target and End(P)^op
for the second. The identical construction works with Gamma: all
eventual projective terms lie in add H_G, and all eventual injective
terms lie in add J_G.

For clarity, let Z consist of the F admitting an entire projective
resolution in add H_G, including degree zero. Evaluation identifies Z
with its full image in mod Gamma, and LrF=F for F in Z. Every third
syzygy belongs to Z. Stable morphisms between objects of Z are unchanged
by evaluation: a factorization through an arbitrary projective of M
already factors through add H_G, by lifting its map into the target
through an H_G-projective epimorphism. Passing to the direct limits of
stable syzygy morphisms gives J_sg. This recalls its construction, and
will also identify the retraction below on morphisms. The dual
description applies to J_co.

## Exact retractions

**Theorem.** There are exact functors

    Q_sg:D_sg(Gamma) -> D_sg(M),
    Q_co:D_cosg(Gamma) -> D_cosg(M)

and natural isomorphisms

    Q_sg J_sg = id,          Q_co J_co = id.                  (2)

The first functor is induced by applying ordinary L termwise to bounded
complexes; the second is induced by ordinary R termwise. No exactness
of L or R before the quotient is asserted.

**Proof.** An additive functor induces an exact functor between homotopy
categories of bounded complexes. Let C be an acyclic bounded complex
of Gamma-modules. Applying L termwise and then r recovers C. Exactness
of r therefore gives

    H^n(L C) in K

in every degree. A bounded complex whose cohomology objects all have
finite projective dimension is perfect: its finite sequence of standard
truncation triangles builds it from shifts of those cohomology objects,
each of which is represented by a bounded projective resolution.
Consequently L C is zero in D_sg(M).

Thus the composite

    K^b(mod Gamma) --L--> K^b(M) -> D_sg(M)

kills bounded acyclic complexes and factors through D^b(mod Gamma).
It also kills bounded complexes of projective Gamma-modules, since L
sends those projectives into add H_G. This gives Q_sg.

For F in Z, the counit identifies LrF with F. Hence

    Q_sg(rF)=F

in D_sg(M), compatibly with morphisms and with taking H_G-syzygies.
Every object of D_sg(M) is a shift of an object in Z. The stable-tail
description of J_sg then makes these identifications a natural
isomorphism Q_sg J_sg=id.

For the dual argument, applying R to a bounded acyclic complex again
gives cohomology in K. Its cohomology has finite injective dimension,
so the resulting bounded complex is zero in D_cosg(M). Since r is
exact and R is its right adjoint, R sends injective Gamma-modules to
injective objects of M. This gives Q_co, and the injective-tail
description gives Q_co J_co=id. QED.

There is also a useful compatibility before taking the source
singularity quotient. For every bounded complex F in M, the counit

    LrF -> F

becomes an isomorphism after applying r. Its cone therefore has
cohomology in K and is perfect. Thus, if q denotes the quotient from
D^b(M) to D_sg(M), then

    Q_sg (D^b r) = q                                         (3)

naturally. The unit F->RrF gives the corresponding dual formula.

This proof constructs exact retractions, not adjunctions. It does not
identify either J in (1) as a left or right adjoint, and it does not
assert that either image is the entire target singularity category.

## The whole singularity category has finite boundary generators

For a summand X of G, evaluation takes S_X to the corresponding
simple Gamma-module L_X. The counit

    L(L_X)=LrS_X -> S_X

has kernel and cokernel in K. They are perfect, so

    Q_sg(L_X)=S_X in D_sg(M).                                (4)

Dually Q_co(L_X)=S_X in D_cosg(M).

Every bounded complex of finite Gamma-modules is built by finitely many
triangles from the finite list of simple Gamma-modules: use truncations
and composition series. The same statement holds after either
singularity quotient. By (2), Q_sg and Q_co are essentially surjective.
It follows from (4) and the projective/injective dimensions of the
nonboundary simples that

    D_sg(M) is generated by {S_Q : Q indecomposable in add P},
    D_cosg(M) is generated by {S_J : J indecomposable in add I}. (5)

Here generated means as a triangulated category; no independence of
these generators is claimed. This strengthens the earlier conclusion
about the contribution of finite-length functors: (5) concerns the
whole singularity and cosingularity categories.

Finite Loewy length provides a uniform refinement. Put

    ell=min{n>=1 : rad(Gamma)^n=0},
    S_P=direct-sum_{Q in ind add P} S_Q,
    S_I=direct-sum_{J in ind add I} S_J.

For a triangulated category, let <S>_1 be finite sums, summands and
shifts of S, and let <S>_n be the closure under summands of objects
built from n such layers, using at most n-1 successive extensions.
Then

    D_sg(M)=<S_P>_ell,
    D_cosg(M)=<S_I>_ell.                                    (6)

Indeed, every object of a singularity category of an Artin algebra is
a shift of a finite module: truncate a bounded projective resolution
past the original bounded complex. The injective truncation proves
the cosingularity analogue. Each finite Gamma-module has a radical
filtration with at most ell semisimple layers. Applying Q_sg or Q_co
to the resulting triangles proves (6), because the images of the
simple modules are the boundary simples or zero. In the usual
dimension convention this gives a dimension bound of ell-1 whenever
the category is nonzero.

The bound concerns generation by triangles. It neither bounds
projective resolution length nor makes an infinite minimal tail
terminate. The earlier dual-numbers split-exact example remains
consistent with (6).

## Integral groups as split quotients of Cartan cokernels

Let G_0(Gamma) be the free abelian group on the simple Gamma-modules.
Define subgroups

    A_E = < [Hom_E(G,X)] : X in E >,
    B_E = < [D Hom_E(X,G)] : X in E >                         (7)

of G_0(Gamma). Let C_pr and C_in be the subgroups generated by the
classes of finite projective and finite injective Gamma-modules,
respectively. These are the images of the projective and injective
Cartan maps, with the appropriate division-ring conventions.

Since G belongs to E,

    C_pr contained in A_E,       C_in contained in B_E.

**Proposition.** There are natural isomorphisms

    K_0(D_sg(M))   = G_0(Gamma)/A_E,
    K_0(D_cosg(M)) = G_0(Gamma)/B_E.                          (8)

Moreover the following sequences of abelian groups split:

    0 -> A_E/C_pr -> G_0(Gamma)/C_pr
                       -> G_0(Gamma)/A_E -> 0,

    0 -> B_E/C_in -> G_0(Gamma)/C_in
                       -> G_0(Gamma)/B_E -> 0.              (9)

Thus both groups in (8) are finitely generated direct summands of
cokernels of the finite Cartan matrices. The assertion retains integral
torsion, not just rational rank.

**Proof.** Abelian Serre localization gives an exact sequence

    K_0(K) -> K_0(M) --r--> G_0(Gamma) -> 0.

Every class in the image of K_0(K) is a finite alternating sum of
projective classes of M, since its representing object has projective
dimension at most two. The Grothendieck group of the Verdier
singularity quotient is K_0(M) modulo the image of the perfect
complexes, equivalently modulo the subgroup generated by all H_X.
Passing through the displayed Serre sequence gives exactly the first
formula in (8). The injective argument gives the second.

Likewise K_0(D_sg(Gamma))=G_0(Gamma)/C_pr, and the cosingularity
version uses C_in. Compatibility (3) shows that K_0(Q_sg) is the
displayed natural quotient in (9), since the image of every rF agrees
with the image of F. The maps rF generate G_0(Gamma); in fact rL=id.
Its section is K_0(J_sg) by (2). The dual reasoning gives the second
split sequence. QED.

In particular K_0(D_sg(M)) is generated by at most |P| classes and
K_0(D_cosg(M)) by at most |I| classes, by (5). The relevant classes
may vanish and need not be linearly independent.

## What the one-sided boundary inclusion gives

Here use the complete hereditary pair realization explicitly, so the
scope is every Artin algebra A. Let E=C be the resolving member of a
finite complete hereditary pair (C,V), with basic core T, and suppose

    add A contained in add T.

The exact projectives of C are proj A, so p=s(A), i=|T|, and i>=p.
Now G=T, Gamma=End_A(T)^op. Because T is relatively injective in C,
the functor D Hom_A(-,T) is exact on C. Hence the second subgroup in
(7) is the image of the homomorphism

    u:K_0(C) -> G_0(Gamma),
    [X] |-> [D Hom_A(X,T)].

The established perfect-Hom theorem gives

    rank K_0(C)=(p+i)/2.

Consequently (8) gives

    rank K_0(D_cosg(mod C))
       = i-rank image(u)
       >= (i-p)/2.                                         (10)

If the Cartan matrix of A is nonsingular over Q, the earlier
Cartan-kernel theorem identifies u as rationally injective. Thus

    rank K_0(D_cosg(mod C))=(i-p)/2.                         (11)

Here its map u was written [DT tensor_A X]; the finite tensor-Hom
duality identifies this with [D Hom_A(X,T)], so it is the same map.

Equations (10)--(11) locate any positive counting defect in the free
part of a specific singularity Grothendieck group, which is an
integral direct summand of the injective Cartan cokernel of Gamma.
Their rank content overlaps the previously established Cartan
factorization bounds. The new information in this note is the exact
categorical retraction, the resulting integral splitting, and the
finite generation statement (6), rather than a new count inequality.

For example, a nonsingular Cartan matrix for Gamma forces equality of
the counts under the one-sided inclusion, since (10) then has zero on
the left. This sufficient condition is already implied by the old
rank bounds. Nonsingularity is not shown to follow from the
one-sided disappearance of the regular-Ext correction modules.

## Exact remaining gap

The two finite unmatched AR boundary sets from the regular-Ext note
remain

    U_P={Q in P\I : tau^{-1}Q notin I},
    U_I={J in I\P : tau J notin P}.

Their simple-count difference is |P|-|I|. The present construction
does not give an equivalence or a faithful exact comparison between
the two error-module categories supported on those sets.

Even when P is contained in I and all projective-side regular-Ext
corrections vanish, no argument here makes the remaining
cosingularity Grothendieck group zero. A nonzero direct summand of a
Cartan cokernel is consistent with the finite-algebra conclusions.
Neither a faithfulness assertion nor a Nakayama argument forcing
vanishing has been established.

All constructions used bounded complexes and finite filtrations.
There is no infinite Euler sum, density assertion for the tail
embeddings, termination claim for derived sections, or assumption
that the boundary-simple generators are independent.

No data outputs or QPA computations were produced.

## Canonical implications

Claim 19 is strengthened from the finite-length contribution to the whole
singularity category: its boundary simples strongly generate with the
finite-corner Loewy bound. Both finite-corner embeddings have exact
retractions, giving integral split Cartan-cokernel quotients on K_0.
Density, independence of boundary classes, and counting remain unproved.
