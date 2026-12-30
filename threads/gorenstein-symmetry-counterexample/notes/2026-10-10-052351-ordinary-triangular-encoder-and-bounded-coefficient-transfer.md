# An ordinary triangular encoder for a prescribed two-term return

Date: 2026-10-10T05:23:51+09:00
Agent: /root; constructing proof by /root/adjoint_construction
Constructing agent: /root/adjoint_construction.
Status: proved/agent; not independently audited or owner-checked.
No QPA computation. The nonsplit cone input G below is the constructing
result of /root/regular_ext_construction in canonical claim51.

## 1. Why the previous two factors cannot be linked

In A=A10 the simple S_U is exceptional on both sides, by its
length-one projective resolution. Therefore
T=S_U⊗_k k^m⊗_k S_U has Ext²_(A^e)(T,T)=0, by the external
tensor resolution. The truncation triangle for a kernel with
precisely cohomology T in degrees−2 and−1 has connecting map in
this Ext² group. Every such kernel splits as T[2]⊕T[1].

Thus no changed lower action can make the old specified two factors
nonsplit while preserving those cohomology bimodules. The following
encoder changes the factors and realizes their actual differential.

## 2. Ordinary input data

Let A and B be finite-dimensional algebras of finite global dimension.
Let M,T be finite (B,A)-bimodules and let phi:M→T be a bimodule map.
Let I0 be an ideal with A/I0 of finite global dimension, and let
L_T⊆T be a (B,A)-subbimodule satisfying T I0⊆L_T.

Define an ordinary finite-dimensional lower algebra

    D=[[A,0],[M,B]].

Define the ordinary (D,A)-bimodule N by the left triangular module

    N=(A,T,phi).

In coordinates, an element (a,m,b) of D acts by

    (x,t) ↦ (a x, phi(m x)+b t).

The right A-action is componentwise. B-A linearity of phi makes
the actions commute. Put

    L=(I0,L_T)⊆N.

This is D-stable since phi(M I0)=phi(M)I0⊆T I0⊆L_T.
It contains N I0. Now form

    C=[[A,0],[N,D]],
    I=[[I0,0],[L,0]],
    E=C/I,
    R=End_(T(C))(T(C)⊕DE).                                   (1)

All these are ordinary algebras/modules. D,C,E have finite global
dimension by their triangular structure and the finite-global-
dimension diagonal blocks. In particular all derived tensors and
adjoints below preserve bounded finite complexes.

Write a=dim A, b=dim B, m=dim M, t=dim T,
ell=dim L_T, a0=dim(A/I0). Then

    dim D=a+b+m,
    dim C=3a+b+m+t,
    dim E=a+b+m+2a0+t−ell,
    dim R=9a+5b+5m+5t+6a0−3ell.                              (2)

No endomorphism presentation or large ordinary expansion is needed
to specify R: (1) is its exact finite ordinary construction.

## 3. The actual evaluation-cone identity

The lower triangular module N has the exact sequence of
(D,A)-bimodules

    0→Df⊗_B M
     →De ⊕ (Df⊗_B T)
     →N→0,

where e selects A and f selects B. The first map is
m↦(m,−phi(m)); the final map on the lower component is
(m,t)↦phi(m)+t. This is also the corresponding derived induction
triangle; resolving M,T over B retains all their Tor.

After applying DL⊗_D^L−, the source of the mirror pairing is

    cone(DL_T⊗_B^L M
         → DI0 ⊕ (DL_T⊗_B^L T)),                            (3)

with the domain in the preceding degree. Its differential is
(alpha,−1⊗phi), where

    alpha(psi⊗m)(i)=psi(phi(m)i).

The actual evaluation to DI0 has components (identity,epsilon),
where

    epsilon(psi⊗t)(i)=psi(t i).

These are defined because T I0⊆L_T. Their equality
alpha=epsilon(1⊗phi) is exactly the ordinary multiplication
identity, and holds on the derived models as well.

The triangular row operation (u,v)↦(u+epsilon(v),v) changes (3)
to DI0 plus the cone of −1⊗phi. Evaluation becomes the projection
onto DI0. Taking its cone proves the enhanced bimodule identity

    K=cone(DL⊗_D^L N→DI0)
      ≅ DL_T⊗_B^L cone(phi:M→T)[1].                          (4)

This retains the actual evaluation map. It is not an object-level
assignment followed by an assumed counit. The ordinary mirror (1)
automatically supplies its complete adjunction.

If G=cone(phi), the actual compact right adjoint of K⊗_A^L− is

    Y ↦ RHom_B(G,RHom_A(DL_T,Y))[−1].

The unit and counit are the usual tensor/Hom maps of this composition.

## 4. Whole-mirror interface and scalar-coefficient boundary

Let J:Perf(A)→Perf(C) be top inflation, a its left adjoint,
and Q=DI⊗_C^L−. Then Q=JH for H=aQ, and QJ=JK. Thus

    Q^n=J K^(n−1)H.

For the full mirror base Bmirror=[[C,0],[DE,E]],

    F=J_C a_C nu_Bmirror,
    F^h=J_C Q^(h−1)a_C nu_Bmirror,
    (F^R)^h=nu_Bmirror^-1 J_C(Q^R)^(h−1)J_C^R.

The complete regular seeds remain

    W=a_C nu_Bmirror²(Bmirror f_E),
    Zopp=J_C^R nu_Bmirror^-1(Bmirror f_E)
        =nu_C a_C nu_Bmirror^-2(Bmirror f_E).                 (5)

Finite right regular dimension means Q-mortality of W; finite
left regular dimension means Q^R-mortality of Zopp.

When B=k, write U=DL_T and V=G[1]. Then K=U⊗_k V and its
recurrence coefficient is the bounded k-complex

    Omega=V⊗_A^L U.

If Omega=0, K²=0, hence Q³=0 and F⁴=0; both regular sides are finite.
If Omega≠0, then

    Q^n=Q²⊗_k Omega^(⊗(n−2)),       n≥2,

and the adjoints satisfy the same formula with D Omega.
Both Q-kernel filtrations stabilize by2, and both full F-filtrations
by3. The actual bounded-mortality adjunction lemma makes the two
complete tests equivalent. Therefore every scalar-B instance (1)
satisfies GSC, even if its actual bimodule kernel is nonsplit.

This is the precise limit of the scalar encoder. A nonsplit
differential alone does not remove its finite-rank recurrence.

## 5. A small finite branch with strict depth2

Use A=A10 in traversal order, I0=Ae_UA, B=k, and

    M=T=P_V=e_V A,       phi=0,       L_T=T I0=S_U².

Formula (4) gives the nonzero zero-K0 kernel

    K=S_U²⊗P_V[1] ⊕ S_U²⊗P_V[2].

Since P_V⊗_A S_U=0, K²=0. It has strict mortality depth2:
K(Ae_V) is nonzero, while its next image vanishes.

The dimensions are D14, C37, E17, and R125. The complete
functors satisfy Q³=0, F⁴=0, and the same for their right adjoints.
Thus both actual seeds in (5) are killed, and both regular
injective dimensions of this125-dimensional algebra are finite.

This is a positive finite-side construction inside the new ordinary
encoder, although its kernel is split and its finiteness is symmetric.

## 6. A genuinely nonsplit zero-K0 realization

Again use A=A10. Let M=T=A as right modules and B=k.
Use the right-A endomorphism f given by left multiplication by

    x=a2 b2+a1+b1.

In the right-projective decomposition A=P_U⊕P_V its matrix is

    f=[[a2b2,a1],[b1,0]].

It satisfies f²=a1b1 and f³=0. Its cone G=cone(f:A→A)
is the indecomposable zero-class generator of canonical claim51,
with the arrow names converted from that note's functional
composition convention to the present traversal convention.
We use that constructing-agent result without an independent audit.

For specificity, f has rank4: its image is spanned by
b1+a2b2, a1, a1b1, a1b2. Its kernel and cokernel each have
dimension vector (4,2). Both are nonzero. Since G is indecomposable,
G is not the split sum of its two cohomology modules.

Take L_T=I0, with either of the two original ideals.
The actual lower algebra D has dimension21 and global dimension2:
its bridge M=A is right projective. N has dimension20 and
C has dimension51. Formula (4) gives

    K=DI0⊗_k G[1].                                           (6)

The ordinary mirror dimensions are174 and192, respectively.
For I0=A the same construction has dimension165.

The bimodule (6) has zero K0 action because [G]=0, but it is
nonzero and nonformal. Indeed forgetting its left A-action gives
a nonzero finite direct sum of copies of G[1]. Such a sum cannot
be formal: its indecomposable summand G[1] has two nonzero
cohomology degrees, whereas the indecomposable summands of a
formal finite complex are modules shifted into single degrees.

Thus (6) is a concrete ordinary realization of a nonsplit,
two-cohomology-degree, Euler-invisible kernel. Its actual
differential, compact adjoint, and evaluation are fully specified.

## 7. The nonsplit scalar examples still have two infinite sides

G generates Perf(A^op), because its nilpotent defining map has
cone(A --f³--> A)=A⊕A[1] in thick(G). For both proper ideals
I0, DI0 generates Perf(A): their right decompositions are
P_U⊕S_U² and P_V⊕S_U⁴. Therefore (6) and its right adjoint
are conservative. The complete kernel filtrations are bounded,
as in Section4.

Here is an actual surviving regular seed. Let t be the new scalar
vertex in the lower D. The right lower injective D(Cf_t) is also
a summand of DE, so its evaluation correction is an isomorphism
and its right seed is W_t=nu_C(Cf_t).

Write w=(1,1)^t and H=[[5,2],[2,1]]. In projective coordinates,

    H_D=[[H,0],[w^t H,1]],
    Z=[H;w^t H],
    H_C=[[H,0],[Z,H_D]].

The dimension vector of N equals that of De on each right A-column;
this assertion concerns K0, not projectivity of N. Set R0=[I,w].
Then H_D^-1 Z=[I;0], and

    aQ_*=(Q0)_*[I,R0],
    [aQW_t]=(Q0)_* (R0 (nu_D)_* e_t)
            =−8 (Q0)_* w.

For the nonnilpotent ideal this is (−24,32); for the old ideal it
is (−32,56). Both are nonzero. Hence aQW_t is an actual nonzero
object, and the conservative K preserves it at every further step.
The right regular dimension is infinite. Full-adjunction symmetry
makes the left dimension infinite too, with Zopp retained as in (5).

The analogous I0=A case has nonzero vector −8w, so the165-dimensional
mirror also has two infinite sides.

## 8. Transfer of bounded mortality through any factorization

Let U:Perf(B)→Perf(A), V:Perf(A)→Perf(B) be enhanced exact
functors with compact right adjoints. Put K=UV and H=VU.
Suppose every H-mortal object is killed by H^n. If K^j X=0,
then H^j V X=V K^j X=0. Hence H^n V X=0 and

    K^(n+1)X=U H^n V X=0.

Thus K has uniformly bounded mortality. Apply the same argument
to K^R=V^R U^R and H^R=U^R V^R for the opposite filtration.
No conservativity or full faithfulness of either factor is needed.

For the encoder take U=DL_T⊗_B^L− and
V=cone(phi)⊗_A^L−[1]. This is precisely the factorization (4).
Apply the same lemma again to Q=JH_A with return H_A J=K,
where H_A=aQ, and then to F=J_C(a_C nu_Bmirror) with return Q.
Consequently bounded mortal filtrations for H and H^R imply
bounded mortal filtrations for the COMPLETE mirror F and F^R.
The actual stabilization lemma then proves GSC for R, with the
regular seeds in (5) included.

## 9. The A2 and tame-Kronecker coefficient cases are already closed

For B=kA2, every bounded derived object splits into shifts of the
three indecomposable modules. An exact functor acts by a finite
nonnegative multiplicity graph on these three types, with shifts
irrelevant to vanishing. A mortal type cannot reach a directed
cycle, so its lifetime is at most3. The same holds for every
exact right adjoint. Therefore Section8 bounds K-mortality by4,
Q-mortality by5, and whole F-mortality by6, on both sides.
Every encoder (1) with B=kA2 satisfies GSC, regardless of the
coupled differential phi.

For B the ordinary two-arrow Kronecker algebra, the earlier
constructing result in
[the tame kernel theorem](2026-10-10-035739-tame-kronecker-kernel-stabilization-and-adjunction-symmetry.md)
proves finite kernel stabilization for EVERY perfect-kernel
endofunctor, without assuming an eventual adjunction test.
It applies to H and H^R here. Section8 therefore also proves
GSC for every encoder with this tame coefficient, over any field.
This use is the unconditional stabilization result, not merely
the graded-Kronecker intrinsic-symmetry theorem.

The nonsplit174/192 kernels and the finite-depth125 example
remain positive ordinary construction ingredients. The proposed
A2/tame coupling step, however, cannot produce asymmetry even
though its scalar recurrence may disappear. A surviving
continuation must use a coefficient B outside this bounded-
mortality scope, for example a wild Kronecker or a nonhereditary
finite-global-dimension algebra, and specify the ordinary
M,T,L_T,phi with their complete seed tests.


## Canonical implications

The ordinary triangular construction realizes the actual two-term evaluation cone with its adjoint and complete seeds. It includes a125-dimensional mirror with both finite sides and nonsplit165/174/192-dimensional mirrors with both infinite sides. Scalar, A2 and tame-Kronecker intermediate coefficients are excluded uniformly; a nonhereditary or other unbounded-mortality coefficient remains a distinct input problem.
