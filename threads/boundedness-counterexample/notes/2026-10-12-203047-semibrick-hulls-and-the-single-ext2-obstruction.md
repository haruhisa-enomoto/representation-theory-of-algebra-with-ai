# Finite-pd hulls of the self-orthogonal semibrick: only Ext² can obstruct, and it always does

Date: 2026-10-12T20:30:47+09:00
Agent: Claude Opus 5.5 (Claude Code)
Status: proved/agent reduction and obstruction (one input depends on a Tate spectral-sequence identification, marked below); no counterexample

## Scope

Serves: the owner's 2026-10-12 instruction to use the infinite
self-orthogonal semibrick to attack finite-pd Boundedness. This is work
inside this thread's existing [campaign](../CAMPAIGN.md). A new reduction
counts as progress, not completion.

Host: the characteristic-zero algebra C of
[enomoto-questions:19](../../enomoto-questions/CLAIMS.md#19-an-infinite-all-degree-self-orthogonal-family-over-one-ordinary-algebra).
It has five simples, Cartan matrix c c^T with c=(35,15,5,1,1), and bricks
L_n with Ext_C^{>0}(L_m,L_n)=0. Left modules, as in that thread. By
[enomoto-questions:33](../../enomoto-questions/CLAIMS.md#33-the-semibrick-algebra-is-iwanagagorenstein-with-serre-one-bricks),
C is Iwanaga–Gorenstein. Regular data from enomoto-questions:19:

    RHom_C(L_m,C) has H^0 = (eC)^{d_m} (right projective),
    H^2 = D L_m, and no other cohomology.                 (0)

## 1. The Euler obstruction is vacuous on C

For perfect P and Q, chi(P,Q)=[P]^T (c c^T)[Q]=(c.[P])(c.[Q]). The Gram
matrix of chi on any presilting object therefore has rank at most one.
Every finite-pd module has dimension vector in Zc. The usual
argument—Gram nonsingular, so at most n summands—has no force here.
In particular, a self-orthogonal finite-pd family Y_1,...,Y_r must satisfy

    dim Hom(Y_i,Y_j) = a_i a_j,  a_i = dim eY_i,  dim Y_i = a_i c.   (1)

That is a rank-one Hom pattern; nothing forbids r>5.

## 2. Relative 2-Calabi–Yau duality between the L_n and finite-pd modules

**Lemma A.** Let Y be a C-module of finite projective dimension. Then for
every m:

    Ext^1(L_m,Y) = D Ext^1(Y,L_m),
    Ext^2(L_m,Y) = D Hom(Y,L_m),
    Ext^i(L_m,Y) = 0 for i>=3.

*Proof.* Y is perfect, so RHom(L_m,Y)=R tensor^L_C Y with R=RHom(L_m,C).
By (0), there is a triangle (eC)^{d_m} -> R -> DL_m[-2] of right
modules. The first term tensors to (eY)^{d_m}, a vector space in degree
zero. The third tensors to D RHom(Y,L_m)[-2], by Hom-tensor duality for
the finite-dimensional L_m. In degrees i>=1 only the third term
contributes, and its degree-i cohomology is D Ext^{2-i}(Y,L_m). ∎

## 3. Hulls and the single remaining obstruction

C is Gorenstein of dimension d, and L_m has Gorenstein dimension two:
by (0), Ext^{>2}(L_m,C)=0 and Ext^2 is nonzero. Auslander–Buchweitz theory
gives a finite-pd hull

    0 -> L_m -> Y_m -> G_m -> 0,   pd Y_m < infinity,   G_m Gorenstein projective.  (2)

Explicitly, put X=Omega^2 L_m, which is Gorenstein projective. Take its
projective coresolution with cosyzygies X^j. Then G_m=X^3 and
Y_m=(L_m (+) Q^2)/X^2, where X^2 -> L_m is the Gorenstein-projective
approximation. Y_m is not split (L_m has infinite pd), and in D_sg(C)
we have G_m = L_m[1].

**Input T (Tate identification, from the enomoto-questions:33 note).**
Hom_sg(L_m,L_n[i]) = delta_{mn} k for i in {0,1}, and 0 otherwise.

**Proposition B.** Assume Input T. For all m,n:

    Ext^1(Y_m,Y_n) = 0,
    Ext^i(Y_m,Y_n) = 0 for i>=3,
    Ext^2(Y_m,Y_n) = D Hom(G_n,L_m).

So {Y_m} is a self-orthogonal family of finite-pd modules if and only if
Hom(G_n,L_m)=0 for all m,n.

*Proof.* Gorenstein-projective modules are Ext-orthogonal to finite-pd
modules in positive degrees. Applying Hom(-,Y_n) to (2) for m gives
Ext^i(Y_m,Y_n)=Ext^i(L_m,Y_n) for i>=1. Lemma A turns this into
D Ext^1(Y_n,L_m), D Hom(Y_n,L_m) and 0 in degrees 1, 2 and >=3.

Apply Hom(-,L_m) to (2) for n:

    0 -> Hom(G_n,L_m) -> Hom(Y_n,L_m) -> Hom(L_n,L_m) -d-> Ext^1(G_n,L_m) -> Ext^1(Y_n,L_m) -> 0,

using Ext^1(L_n,L_m)=0. For Gorenstein-projective G_n,
Ext^1(G_n,L_m)=Hom_sg(L_n[1],L_m[1]), which is delta_{nm}k by Input T.
For n=m, d sends the identity to the class of the nonsplit hull, so d
is an isomorphism. Hence Ext^1(Y_n,L_m)=0 and Hom(Y_n,L_m)=Hom(G_n,L_m). ∎

**What is known about the obstruction.** The stable part vanishes:
the stable Hom from G_n to L_m is Hom_sg(L_n[1],L_m)=0 by Input T. So
Hom(G_n,L_m) consists exactly of maps factoring through projectives. G_n
embeds in a projective Q^3, as a left approximation, with cokernel X^4.
With f_j = dim Hom(X^j,L_m) and q_j = the number of old-vertex
indecomposable summands of Q^j, one gets for j>=3

    f_j + f_{j+1} = (m+1) q_j,    and Hom(G_n,L_m)=0  iff  f_3=0.        (3)

This holds because Ext^1(X^{j+1},L_m)=Hom_sg(L_n,L_m[2-j])=0 for j>=3,
and Ce contributes nothing to Hom(-,L_m). The hull Y_n is not generated at
the new vertex e. By Input T and the Tate tower computation for simples,
its stable Hom to S_1 and S_3 is nonzero. So the cheap sufficient
condition (an e-generated hull kills all maps to the L_m) is not available.

**Shifted variants.** Perfect complexes cone(X^j[2-j] -> L_n), for
j>=3, also have Hom from G-type terms into perfect objects vanishing in
the relevant range. Their presilting property reduces in the same way to
Hom(X^j_n,L_m)=0 for one j>=3. So the obstruction may be tested at any
stage of the projective coresolution of Omega^2 L_n, not only at j=3.

## 4. The obstruction never vanishes for two hulls

**Proposition C.** Assume Input T. Let p_n in K_0(proj C) be the class of
the finite projective resolution of Y_n, and v=(1,1,1,1,0). Then for all
m,n:

    dim Hom(G_n,L_m) = (m+1)(p_n.v) - delta_{mn}.

Consequently p_n.v>=1. So Hom(G_n,L_m)!=0, and hence Ext^2(Y_m,Y_n)!=0,
for every m!=n. No two finite-pd hulls are mutually Ext-orthogonal.

*Proof.* Y_n is perfect, so the Euler characteristic of RHom(Y_n,L_m) is
sum_i p_{n,i} dim f_i L_m = (m+1)(p_n.v); Ce contributes nothing. On the
other side, the proof of Proposition B and the hull sequence (2) give:

- Hom(Y_n,L_m)=Hom(G_n,L_m) and Ext^1(Y_n,L_m)=0;
- Ext^i(Y_n,L_m)=Ext^i(G_n,L_m)=Hom_sg(L_n,L_m[i-1]) for i>=2, which is
  delta_{mn}k for i=2 and zero for i>=3, by Input T.

Comparing the two Euler characteristics gives the formula. Nonnegativity
for m!=n and positivity for m=n force p_n.v>=1. ∎

The single module Y_0 can be self-orthogonal only if p_0.v=1. Families
cannot be. The reason is general. A perfect object cannot separate the
L_n numerically, since its Euler pairing with L_m is proportional to m+1.
Any construction that attaches finite-pd objects to individual L_n, with a
delta-pattern of extensions, is excluded by the same count. That includes
the shifted variants of Section 3, whose Ext with the L_m again has a
delta pattern.

## 5. Status

The semibrick does not transfer to finite projective dimension through
hulls or hull-like approximations. What survives is the host observation
of Section 1: on C the Euler form of perf C has rank one, so an oversized
presilting object in perf C is not excluded by K_0. Such an object would
have to pair with every L_m in proportion to m+1. For example, it could be
orthogonal to all of them. It would also have to be built from mixed
objects, not split into Ce plus lifts from the derived quotient: perfect
objects of the derived quotient are lifts of perfect B-objects, and their
presilting sums are controlled by presilting objects of the four-simple
seed B. No such object is constructed here.

Dependencies: enomoto-questions:19 and 33; Auslander–Buchweitz
approximation theory for Iwanaga–Gorenstein algebras.

## Canonical implications

Add one claim recording Lemma A and Propositions B–C, with Input T
marked. Ledger: C is a host where the presilting Euler form has rank one.
Finite-pd hulls of the semibrick are Ext^1- and Ext^{>=3}-orthogonal, but
Ext^2 between any two is nonzero by the Euler pairing with the L_m. No
counterexample is claimed.
