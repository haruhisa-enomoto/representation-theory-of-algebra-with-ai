# Hom and Ext traces over a hereditary tail

Date: 2026-09-23T09:21:14+09:00
Agent: /root
Status: proved/agent

## The additional restriction

Retain the source-brick and complete-model setup of
[Claim 130](../CLAIMS.md#130-regular-complete-models-obstruct-source-brick-boundary-labels).
Thus A is finite-dimensional and basic over an algebraically closed field k,
vertex 1 is a loopless source, B=P_1/K is a brick with dim B_1=1,
V=rad B, and Filt(B) has an exact k-linear complete local model Lambda
with residue k and finite radical quotients. Suppose that the algebra C
obtained by deleting vertex 1 is hereditary.

Let U be an open brick with Hom_A(B,U)=Ext_A^1(B,U)=0, and decompose
its tail as L=direct-sum L_i into indecomposables. Assume that Lambda
has no nonzero nilpotent elements. If, for every i, at least one of

    dim Hom_C(V,L_i)<=1,      dim Ext_C^1(V,L_i)<=1          (1)

holds, then every composite K->V->L is zero. Hence, if some K->V is
epic and U receives a nonzero map from V, some single indecomposable
summand L_i must satisfy both

    dim Hom_C(V,L_i)>=2,      dim Ext_C^1(V,L_i)>=2.        (2)

There is also an assertion without the nilpotent-free hypothesis:
Ext_C^1(V,L)=0 forces the same composite vanishing. In particular, if
K->V is epic, a receiving upper candidate cannot have injective
dimension at most one over A.

For the new [singular elliptic encodings](2026-09-23-090422-singular-elliptic-inputs-and-primitive-tail-corners.md),
C is the six-arrow Kronecker algebra and Lambda is a domain. Thus (2)
is necessary in any bicompact completion retaining B as a lower label.
This is a restriction on the remaining construction problem, not a
proof that no such completion exists.

## The two natural actions

Write F(N)=(Phi N)|_C for the tail of the exact equivalence from finite
continuous Lambda-modules to Filt(B). The source calculation in the
[complete-model proof](2026-09-23-083202-regular-completions-exclude-localized-augmentation-labels.md)
gives a natural isomorphism

    Hom_C(F(N),L) = Hom_k(N,W),       W=Hom_C(V,L).         (3)

In particular its dimension is (dim N)w, where w=dim W. Postcomposition
by E=End_C(L) gives an algebra homomorphism

    beta:E -> Mat_w(Lambda).                              (4)

We prove that there is a second natural free action

    gamma:E -> Mat_z(Lambda),       Z=Ext_C^1(V,L), z=dim Z, (5)

on Ext_C^1(F(N),L), with constant term the usual E-action on Z. Moreover,

    trace beta(a)-trace gamma(a) has zero linear part       (6)

for every a in E. Linear part means the image of the nonconstant part
in rad Lambda/(rad Lambda)^2. Neither this construction nor (6) requires
noetherianity, finite global dimension of Lambda, or absence of nilpotents.

## Formal reduction of the hereditary Hom complex

Since C is finite-dimensional, basic and hereditary over k, it is the
path algebra of a finite acyclic quiver. The usual two-term complex
computing Hom and Ext between quiver representations is

    D_0(N)=direct-sum_i Hom_k(F(N)_i,L_i^v)
       --> D_1(N)=direct-sum_(alpha:i->j) Hom_k(F(N)_i,L_j^v), (7)

where L_i^v denotes the vector space at vertex i; it is unrelated to
the indecomposable-summand index in (1). Its kernel is Hom_C(F(N),L)
and its cokernel is Ext_C^1(F(N),L). For a family (f_i), its alpha
component is L_alpha f_i-f_j F(N)_alpha, using column-map notation.

Every vertex functor N->F(N)_i is exact and takes k to V_i. On each
finite quotient Lambda/m^n it is tensoring with a free module of rank
v_i=dim V_i. Compatible bases lift through the finite local quotients,
as in the source-fibre argument for Claim 130. Therefore (7) is a
matrix over Lambda between free dual-fibre functors of ranks

    a_0=sum_i v_i dim L_i^v,
    a_1=sum_(alpha:i->j) v_i dim L_j^v.

At N=k its differential has rank r=a_0-w. Choose constant bases
displaying an invertible r-by-r minor. It stays invertible over Lambda
because its determinant-free matrix inverse lifts through the radical
filtration. Ordinary block elimination over the ring reduces (7) to

    diag(I_r,T),             T:Lambda^w -> Lambda^z,
    z=a_1-r,                 T has all entries in m.       (8)

Here the matrix notation encodes natural operations on the dual-fibre
functors; it does not assume that Lambda is commutative.

By (3), on every finite continuous N the kernel in (8) has dimension
w dim N. This is the entire dimension of the residual domain. Thus
T acts as zero on every such N. Taking the finite regular quotients
Lambda/m^n shows that every entry of T is zero modulo every m^n.
Separatedness gives T=0. Consequently the cokernel functor in (7)
is Hom_k(N,Z), after a choice of compatible formal bases. At N=k it
identifies with Ext_C^1(V,L), proving (5).

This argument establishes freeness of the cokernel functor. Constancy
of its dimension just at N=k would not suffice.

## Euler trace identity

The E-action on each term of (7) is constant: it acts by the component
endomorphisms a_i on L_i^v. It commutes with the differential. After
the change of bases in (8), the action preserves the kernel, image
and cokernel. The identity block gives equal endomorphisms on its
source quotient and target image. Taking their matrix traces cancels
those two blocks, yielding

    trace beta(a)-trace gamma(a)
       = sum_i v_i trace(a_i)
         -sum_(alpha:i->j) v_i trace(a_j)
         modulo [Lambda,Lambda].                          (9)

Matrix trace is invariant under a change of basis modulo the additive
commutator span, also over a noncommutative ring. The right side of (9)
is a scalar in k. Every commutator in Lambda has zero linear part
because Lambda/m=k. This proves (6). Changes in either identification
of a free fibre functor conjugate its action and do not affect (6).

For the six-Kronecker tail, with V of dimension (1,1), (9) becomes

    trace beta(a)-trace gamma(a)
       = trace(a_2)-5 trace(a_3) modulo [Lambda,Lambda].

If an indecomposable summand has dimension (b_i,c_i), and its Hom
dimension is w_i, its Ext dimension is therefore

    z_i=w_i-b_i+5c_i.                                     (10)

Equation (10) is just the hereditary Euler formula; it is not an
additional numerical sufficient condition for a completion.

## Primitive corners and the section derivative

Let p_i in E project onto an indecomposable summand L_i. Its constant
ranks under beta and gamma are respectively w_i=dim Hom(V,L_i) and
z_i=dim Ext^1(V,L_i). The finite-dimensional algebra p_i E p_i is
local with residue field k.

For any finite-dimensional local algebra D acting on a free module
over a complete local algebra Lambda, a corner of constant rank zero
has zero image. A corner of rank one is isomorphic to Lambda after
conjugating its idempotent to a constant projection. If Lambda has
no nonzero nilpotents, the radical of D then has zero image, since
its elements are nilpotent. The scalar part has zero linear trace.
This is exactly the primitive-corner argument of the preceding note.

If w_i<=1 it applies to beta on p_i E p_i. If z_i<=1 it applies to
gamma there; identity (6) then gives the same conclusion for beta.
Each off-diagonal p_i a p_j is a commutator. Hence (1) makes the
linear trace of beta(a) zero for every a in E.

For q:K->V, the section derivative delta:E->Hom_k(H,W),
H=Hom_C(K,L), has trace

    lambda_q(a)=trace(delta(a)i_q),
    i_q:W->H, f |-> f q.

The complete-model proof identifies this with the linear coefficient
of trace beta(a) along the corresponding self-extension direction of B.
At an open brick, delta is surjective. The trace pairing between
Hom(H,W) and Hom(W,H) is nondegenerate in every characteristic, so
lambda_q can vanish identically only if i_q=0. This proves the
composite vanishing and (2).

If Z=0, gamma is zero and (6) gives the same argument without any
restriction on nilpotents in Lambda. Finally, the exact sequence
0->V->B->S_1->0 and Ext_A^1(B,U)=0 give an injection

    Ext_C^1(V,L)=Ext_A^1(V,U) -> Ext_A^2(S_1,U).

The equality on the left holds because C is the full algebra after
deleting a source: modules supported on C have the same projective
resolutions and Hom into U after restriction. Thus injective dimension
at most one makes Z zero, giving the stated consequence.

## Construction diagnostics

The initial finite probe on A^+ checked B and the ordinary simple,
projective and injective modules. None supplies an upper candidate
with Hom(B,U)=Ext^1(B,U)=0 and Hom(V,U)!=0. An attempted tau translate
of B stopped with QPA's `a minimal generator has no vertex support`
error; no translate assertion is based on it. The direct projective
matrix converter also failed on the proposed nontrivial map, so the
subsequent maps were built using QPA's projective maps from module
elements and direct-sum maps.

Let f:P_2^2->P_1^2 be the map with the rows (-t_1,s_1),(-v_1,u_1).
Exact QPA over Q returned the following four specified modules:

| Module | Dimension | Hom(B,-) | Ext^1(B,-) | Hom(V,-) | End dimension |
|---|---|---:|---:|---:|---:|
| coker f | (2,10,34) | 0 | 0 | 0 | 1 |
| image f | (0,2,10) | 0 | 0 | 0 | 1 |
| coker(f+e_1 I) | (2,10,32) | 0 | 2 | 0 | 1 |
| image(f+e_1 I) | (0,2,12) | 0 | 0 | 0 | 4 |

These are exploratory exclusions only. They supply no unrestricted
classification or promoted computational claim. The probe and logs
remain in `.research-scratch/brick-semibrick-bicompact/2026-09-23-singular-elliptic/`.
No additional data certificate is needed for the theorem above, whose
proof does not depend on these calculations. No computation remains
running.

## Canonical implications

Claim 130 gains the hereditary-tail strengthening (1), including the
injective-dimension restriction. For Claim 131's singular input the
remaining receiving summand must satisfy both inequalities in (2).
The nilpotent matrix itself has not produced a compatible open upper
label. The bicompact completion and all eight full campaign nodes
remain open.
