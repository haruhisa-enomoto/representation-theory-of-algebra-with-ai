# Killing the boundary infinite radical obstructs an exact quotient

Date: 2026-10-21T01:55:26+09:00
Agent: /root
Constructing agent: `/root/tensor_goodness`; proof preserved without independent audit.

Status: proved/agent; not independently audited or owner-checked.
The boundary-radical criterion and its source-almost-split version are
taken from
[the boundary-radical and defect note](2026-10-20-232959-boundary-radical-and-defects.md),
constructed by `/root/ar_boundary`. No independent audit is performed.
The Kronecker witness below is a direct hand construction over any field.

## Setting

Let E be an R-linear, Hom-finite, idempotent-complete Krull--Schmidt
exact category over a commutative artinian ring. Assume E is dualizing,
has a finite exact projective generator P and a finite exact injective
cogenerator I, and has infinitely many indecomposable isomorphism
classes.

Write

    J=infinite radical of E,
    B=J(P,I) contained in Hom_E(P,I).

The module B has finite R-length. By the boundary-radical theorem,
B is nonzero. Moreover, for some integer N,

    rad_E^N(P,I)=B.                                             (1)

Indeed the descending radical powers inside the finite-length module
Hom_E(P,I) stabilize at their intersection.

The proposed construction was to kill B by an ideal quotient while
retaining the finite exact projective and injective generators.
The result below excludes this construction for radical ideal
quotients, even if one is allowed to choose a new exact structure
on the quotient.

## Radical ideal quotients retain the objects and source morphisms

Let K be any two-sided ideal of E with K contained in rad_E, and
write Q:E->F=E/K for the additive quotient.

First, Q preserves and reflects isomorphisms between objects. If
Q(f) is invertible, lift a two-sided inverse to g. Then gf-1 and
fg-1 lie in radical ideals of their endomorphism rings, so gf and
fg are invertible. Hence f is invertible.

Every indecomposable object remains nonzero and indecomposable:
its local artinian endomorphism ring is replaced by a quotient by
an ideal in its Jacobson radical. Original finite direct-sum
decompositions therefore show that F is again Krull--Schmidt
and has exactly the same indecomposable isomorphism classes.
There are no missing idempotent splittings: an idempotent in an
endomorphism-ring quotient lifts modulo its nilpotent radical
ideal, and the lift splits in E.

The categorical radical and its powers satisfy

    rad_F=Q(rad_E),
    rad_F^n=Q(rad_E^n).                                        (2)

This follows on indecomposable pairs from the local endomorphism
description and the preservation of isomorphism classes, and
then on all pairs by their finite decompositions. Products lift
through Q, giving the second equality.

Finally, every left almost-split morphism in E descends to a left
almost-split morphism in F. Let a:X->B_X be such a morphism.
If Q(a) were a section, a lifted left inverse would give
ga-1_X in K(X,X), hence ga invertible and a a section, a
contradiction. Any nonsection Q(f):X->Y lifts to a nonsection f,
since a section upstairs would remain a section downstairs.
The factorization of f through a descends through Q(a).

Dualizingness of E supplies these source morphisms at every
indecomposable, including injectives. Consequently F has the
finite source morphisms needed in the source-only version of
the boundary-radical criterion. Dualizingness of F itself need
not be assumed.

## No exact structure can retain both boundary generators

Suppose, in addition, that

    B contained in K(P,I).                                     (3)

Then F admits no exact structure for which Q(P) is a finite
exact projective generator and Q(I) a finite exact injective
cogenerator.

In fact the contradiction uses only the existence of deflations
from finite sums of Q(P) onto every object and inflations from
every object into finite sums of Q(I); projectivity and
injectivity are stronger than needed.

To prove this, equations (1)--(3) give

    rad_F^N(Q(P),Q(I))=0.                                      (4)

Assume such an exact structure exists. For a radical-power map
f:X->Y in rad_F^N, choose a deflation p:Q(P)^a->X and an
inflation j:Y->Q(I)^b. Equation (4) implies jfp=0.
Inflations are monomorphisms and deflations epimorphisms, so
f=0. Thus rad_F^N=0 on the whole category.

For completeness, this gives finite representation type using
the descended source morphisms. Form the finitely branching
graph of their indecomposable target summands. Every nonzero
indecomposable receives a nonzero map from a summand of Q(P),
because it has a deflation from a finite sum of Q(P). Repeated
factorization through source morphisms shows that it must be
reachable from a summand of Q(P) in fewer than N steps:
otherwise that nonzero map is a sum of composites containing
N radical factors and is zero. Only finitely many vertices are
reachable in bounded depth.

But F has the same infinitely many indecomposable classes as E.
This contradiction proves the assertion.

This is stronger than saying that images of the original
conflations fail. There is no replacement exact structure on
this additive quotient with these same two boundary generators.
It does not exclude unrelated exact structures with different
generating objects unless their boundary radical is also killed.

For the full quotient E/J one can say more. Equation (2) and
finite-length stabilization on each Hom space imply

    rad_F^infinity(X,Y)=0 for all X,Y.

Any finite candidate pair of exact generators in F therefore
has a vanishing boundary radical. The same argument excludes
every exact structure on E/J having both a finite projective
generator and a finite injective cogenerator.

## The ideal generated by the finite boundary is itself nilpotent

The obstruction applies to the most concrete proposed ideal.
Let K_B be the ideal generated by the finite R-module B:

    K_B(X,Y) consists of finite sums of b xi a,
    a:X->P,   xi in B,   b:I->Y.                                (5)

Then

    K_B contained in J contained in rad_E,
    K_B(P,I)=B.

The inclusion holds because J is an ideal, and the reverse
inclusion at (P,I) uses the identity maps of P and I.

Moreover K_B is nilpotent as an ideal of the entire category.
Put G=P direct-sum I. View each xi as an off-diagonal
endomorphism of G, and let H be the ideal these maps generate
in End_E(G). It lies in the Jacobson radical of this artinian
ring. Choose m with H^m=0.

A composite of m maps of the form (5) has m xi-factors,
separated by maps I->P. Its middle part is a product of m
elements of H, with the separating maps regarded as matrix
endomorphisms of G. Thus it is zero. Finite sums give

    K_B^m=0.

Accordingly this is a finite-boundary, nilpotent quotient
construction, and it preserves the primitive idempotent counts
in End_E(P) and End_E(I). Nevertheless, the preceding theorem
shows why that preservation cannot be promoted to an exact
category with the two desired generators.

## Explicit failure of the kernel condition: the Kronecker algebra

Let k be any field and E the category of finite-dimensional
representations of the quiver with two arrows alpha,beta:1->2.
This is the module category of the Kronecker algebra. Use its
usual abelian exact structure, and let P and I be the sums of
its indecomposable projectives and injectives.

The simple

    S_2=(0,k)

is the projective P_2. Its indecomposable injective envelope is

    I_2=(k^2,k; alpha=(1,0), beta=(0,1)).

Let j:S_2->I_2 be zero at vertex 1 and the identity at vertex 2.
It is a monomorphism, hence an inflation.

For m>=1 let J_m be the nilpotent Jordan block defined by

    J_m e_1=0,          J_m e_t=e_{t-1} for t>1,

and form

    R_m=(k^m,k^m; alpha=1, beta=J_m).

The endomorphism ring of R_m is the centralizer of J_m,
namely k[J_m]~=k[t]/(t^m). Thus every R_m is indecomposable,
and the distinct dimensions give infinitely many
nonisomorphic indecomposables.

The first-m-coordinate embeddings define morphisms

    R_m -> R_{m+1}.

There is a morphism S_2->R_1 given by the identity at vertex 2.
For each n, choose ell:k^n->k with ell(e_1)=1, and define
R_n->I_2 by

    vertex 2: ell,
    vertex 1: x |-> (ell(x),ell(J_n x)).

The two arrow equations verify that this is a morphism.
The composite

    S_2 -> R_1 -> R_2 -> ... -> R_n -> I_2

is j. All n+1 factors are nonisomorphisms between
indecomposables, hence radical. It follows that

    j belongs to rad_E^{n+1}(S_2,I_2) for every n,
    j belongs to J(S_2,I_2).

Since S_2 is a summand of P and I_2 a summand of I, every
boundary-killing quotient considered above makes Q(j)=0.
The object Q(S_2) remains nonzero, because the quotient ideal
is radical. Therefore Q(j) is not a monomorphism:

    Q(j) 1_{Q(S_2)}=Q(j) 0,
    1_{Q(S_2)} is not zero.

This identifies a specific failure before any pushout axiom
is considered. A conflation must be a kernel--cokernel pair,
so its inflation must be a categorical monomorphism. The
image of this injective-envelope conflation does not satisfy
that requirement.

## Scope

The argument rules out killing the boundary infinite radical
by a radical additive quotient while retaining P and I as the
finite exact generators. It also rules out obtaining the
desired category simply by quotienting their finite
endomorphism algebra and assuming that the original
presentations descend.

It does not rule out a deformation or a replacement category
that changes the indecomposable objects and reconstructs
exactness by a different mechanism. No such construction is
supplied here. Resolving PIC remains open.

## Canonical implications

Claim 20 retains its representation-finiteness criterion and adds the
obstruction to a radical quotient preserving finite exact generators.
The Kronecker construction locates the failure at the monomorphism
requirement for an inflation. It is a hand proof over every field, not
a computational census or a counterexample to resolving PIC.
