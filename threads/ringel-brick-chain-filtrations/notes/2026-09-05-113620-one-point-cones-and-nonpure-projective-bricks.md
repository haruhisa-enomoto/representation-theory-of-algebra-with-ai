# One-point cones and nonpure refinement complexes of projective bricks

Date: 2026-09-05T11:36:20+09:00
Agent: Codex (GPT-6)

Status: proved/agent over algebraically closed fields, with a separate finite
QPA certificate. No claim of literature novelty is made.

## Main results

The purity and exchange conclusions for indecomposable Nakayama modules do
not extend to all indecomposables, even to rigid projective bricks over
algebras of global dimension two.

The general construction is the following. For a nonzero right A-module M,
form the finite-dimensional triangular algebra

    Lambda = [[k, M], [0, A]],
    P = e_0 Lambda,                                  (1)

where multiplication on the off-diagonal entry uses the right A-action
and scalar multiplication by k. Then P is an indecomposable projective
brick, rad(P)=M as a module on the old vertices, and

    K_Lambda(P) = {M} * K_A(M).                      (2)

Thus every module compatibility complex occurs as the link of a vertex
in the compatibility complex of an indecomposable projective brick.
Equation (2) asserts a simplicial isomorphism, not just a homotopy
equivalence.

In particular there is an eight-dimensional algebra of global dimension
two and a five-dimensional projective brick with maximal brick chain
filtrations of lengths three and four. More generally such length gaps
are unbounded among projective bricks over algebras of global dimension
two. These statements refute universal purity and universal connectivity
of maximal filtrations by single-cut replacements. They do not concern
the unresolved factorial bound.

## 1. Proof of the cone construction

An element of P is a pair (lambda,m), with lambda in k and m in M.
Any submodule containing an element with lambda nonzero contains e_0,
by multiplication with e_0, and hence contains all of P. Thus every
proper submodule of P lies in M, and the proper submodules of P are
exactly the A-submodules of M.

For U,V<=M there is a natural equality

    Hom_Lambda(U,P/V)=Hom_A(U,M/V).                  (3)

The component of a homomorphism at the new vertex must be zero, so
its image lies in the old part M/V. Conversely any A-map to that part
is a Lambda-map; the off-diagonal action vanishes on old-vertex source
modules. This proves (3).

It follows that the proper nonzero solid submodules of P are exactly
the nonzero members of Sol(M), including M. The compatibility conditions
among its proper submodules are the same as those in M, and M is
compatible with every one of them because Hom(U,P/M)=0. Apply the
cross-Hom characterization of compatible flags, claim 41, to obtain (2).

Every endomorphism of P is determined by its value on e_0, whose vertex
component is one-dimensional. Thus End(P)=k. The same argument shows
that every nonzero quotient P/U is a brick: it is still generated at
the new vertex, whose component remains one-dimensional. Projectivity
gives Ext^1(P,P)=0, so its intrinsic rank-one wide category E(P)=add(P)
is semisimple despite the possible complexity of its ambient refinements.

Every facet of the cone contains its apex M. Consequently the maximal
brick chain filtrations of P are precisely the maximal filtrations of
M with the last step M<P appended. Their lengths all increase by one.
The facet exchange graph is unchanged by this operation.

This construction transports existing module complexes; it does not
claim that every abstract simplicial complex is a module complex.
Although K(P) is contractible, its vertex links can carry all the
topology already present in module compatibility complexes.

## 2. The explicit eight-dimensional example

Start with A=k(1 --a--> 2). Write B for the length-two brick with top
S_1 and socle S_2, and put M=S_1 direct-sum S_2 direct-sum B.
The triangular algebra (1) has the quiver

    p,q:0->1,   r:0->2,   a:1->2,
    relation p a=0.                                 (4)

The paths e_0,e_1,e_2,p,q,r,a,qa form a basis, so dim Lambda=8.
The new projective P has dimension vector (1,2,2). With bases ordered
by the S_1 and B components at vertex 1 and the S_2 and B components
at vertex 2, its matrices are

    p=[1 0],  q=[0 1],  r=[1 0],  a=[[0,0],[0,1]].   (5)

Its radical is exactly M. The simple modules at old vertices have
projective dimensions one and zero. Since M contains the nonprojective
S_1 and the old algebra is hereditary, pd_Lambda(M)=1. The exact
sequence 0->M->P->S_0->0 gives pd(S_0)=2. Hence gldim Lambda=2.

Here is an explicit field-independent determination of Sol(M). A solid
submodule is invariant under every endomorphism of M, since its map
to M/U after an endomorphism is zero. It therefore splits over the
three displayed summands. On B its component is 0, soc(B), or B.

- If that component is 0, the S_2 summand cannot be included because
  Hom(S_2,B) is nonzero. This gives 0 or the S_1 summand.
- If it is soc(B), the S_2 summand must be included and the S_1
  summand must be excluded, by the maps between identical simples
  in the complementary factors.
- If it is B, the S_1 summand must be included because Hom(B,S_1)
  is nonzero; the S_2 summand may be included or excluded.

Thus Sol(M) consists of 0, M, and

    A_1=S_1,              dimension vector (0,1,0),
    A_2=S_1 direct-sum B, dimension vector (0,2,1),
    C=S_2 direct-sum soc(B), dimension vector (0,0,2).

The coordinates include the zero new-vertex component. The only
compatible pair among these three proper terms is A_1<A_2. Therefore
K(M) is an edge disjoint from a vertex. By (2), K(P) has facets

    {A_1,A_2,M},   {C,M}.                            (6)

It is a triangle with an edge attached at one vertex. In particular
it is not pure and is not a triangulated ball or sphere. The two
maximal filtrations have types

    (S_1,B,S_2,S_0),    (S_2,S_1,S_0),

of lengths four and three respectively. No sequence of single-cut
replacements connects them: each replacement preserves the number
of terms, and these are the only two maximal filtrations.

The two are instead related by replacing the initial type (S_2,S_1)
with (S_1,B,S_2) while keeping the terminal S_0 step. This is the
two-chain replacement in the pentagon torsion lattice of k(1->2).
It is a concrete comparison move that changes the number of rank-one
wide factors; no general connectivity theorem for such moves is claimed.

For reference, P has six brick chain filtrations in total, with
length counts 1,2,2,1 in lengths 1,2,3,4. All nonzero quotients P/U
are bricks. Among compatible proper flags the ones with homogeneous
successive factors in M are precisely

    empty, (A_1), (C), (A_1,A_2), (C,M), (A_1,A_2,M).

For example A_2 and M are not homogeneous, and M/A_1=S_2 direct-sum B
is not homogeneous. This checks that the six displayed possibilities
are exhaustive. The count is well below 5!, so there is no factorial
counterexample here.

## 3. Arbitrarily large gaps in global dimension two

Let A_n=k(1->2->...->n), n>=2. Its indecomposables are the interval
bricks B_[a,b], 1<=a<=b<=n. Let G_n be their direct sum and apply
(1) with M=G_n, obtaining Lambda_n and P_n.

There are complete brick chains of lengths n and N=n(n+1)/2.
For length n use (S_n,...,S_1). A nonsimple interval B_[a,b] could
be inserted only after S_a and before S_b, since Hom(B_[a,b],S_a)
and Hom(S_b,B_[a,b]) are nonzero. The displayed simple order makes
this impossible, so the chain is complete.

For length N, order all interval bricks first by increasing a and
then by increasing b. The elementary interval Hom formula is

    Hom(B_[a,b],B_[c,d])!=0 iff c<=a<=d<=b.

For an earlier pair in the proposed order this condition fails,
so the order is a brick chain. It contains every brick and is complete.

By Ringel's complete-chain theorem, the universal module G_n has
these complete chains as filtration types, with every label present.
They are maximal refinements: this is the universal-module statement
in claim 45. Applying the cone construction gives maximal filtrations
of the projective brick P_n of lengths

    n+1 and n(n+1)/2+1.                              (7)

Their difference is n(n-1)/2. As before, the old simples have projective
dimension at most one, while G_n has projective dimension exactly one,
so gldim Lambda_n=2. This proves the unbounded-gap assertion.

The interval-module description is the elementary type-A classification.
The Hom formula follows by specifying the image of a top generator;
the image must be a terminal segment of the target no longer than the
source. The complete-chain literature input is Ringel, *Brick chain
filtrations*, arXiv:2411.18427v4, source bricks5.tex lines 1607--1624;
the exact universal-module argument is in the
[earlier note](2026-09-05-104926-universal-brick-module-and-spherical-complex.md).

The dimensions of the construction are explicit:

    dim P_n=1+n(n+1)(n+2)/6,
    dim Lambda_n=1+n(n+1)/2+n(n+1)(n+2)/6.

No bounded computation is used to establish this family.

## Verification and canonical implications

The field-independent quiver, relation and module matrices of the small
counterexample are in the tracked
[certificate](../../../results/paper-conjecture-resolutions/nonpure-projective-brick-certificate.json).
The QPA
[verifier](../../../experiments/paper-conjecture-resolutions/verify_nonpure_projective_brick.py)
checks the algebra dimension, projectivity, End dimension, all simple
projective dimensions, the complete solid-cut set, both facets and all
six filtrations over GF(2) and GF(3). The
[verification record](../../../results/paper-conjecture-resolutions/nonpure-projective-brick.md)
states the scope and output path. The proof above establishes the
algebraically closed statement independently of these finite checks.

Record the cone construction and the unbounded failure of maximal
refinement-length invariance. Universal purity, a universal triangulated
ball-or-sphere description, and universal single-cut exchange connectivity for maximal
filtrations are refuted even for projective bricks in global dimension two.
The positive Nakayama theorems remain unchanged. The construction leaves
the general factorial conjecture open. It does not refute a possible
homotopy sphere-or-contractible statement: its complexes are cones.
