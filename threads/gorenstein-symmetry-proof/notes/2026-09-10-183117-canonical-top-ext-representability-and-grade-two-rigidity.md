# The canonical top represents every second-syzygy defect

Date: 2026-09-10T18:31:17+09:00
Agent: /root and /root/fresh_gsc_route
Status: proved/agent; independent full proof and action audit by /root/fresh_arc_route
Scope: finite-dimensional algebras over any field, id(_A A)=2

Let T=DA, so pd(T_A)=2. Put

    U=RHom_right-A(T,A), V=H²U=Ext_right-A²(T,A),
    Q=V⊗_A T.

These have their actual canonical bimodule actions. In particular
the left action on V comes from the target A, and the right action
comes from the left action on the source T. For a finite LEFT
module H define

    F(H)=Hom_right-A(Ext_left-A²(H,A),A).

This is a LEFT module via the target A in its outer regular dual.

## 1. The universal natural identity

For every finite left H there are natural identifications

    Tor₂^A(T,H) ≅ Hom_left-A(V,H),                         (1)
    F(H) ≅ Hom_left-A(Q,H).                               (2)

The left action on the last module is induced by the RIGHT action
on Q: (a·f)(q)=f(q a). If H also has a commuting right B action,
(2) retains that action by postcomposition as well.

Choose a finite RIGHT projective resolution

    0→P₂ --d₂--> P₁→P₀→T→0.

For finite right projective P there is a natural isomorphism

    P⊗_A H → Hom_left-A(P*,H),
    p⊗h ↦ [f↦f(p)h],
    P*=Hom_right-A(P,A).

Consequently the kernel defining Tor₂(T,H) is

    ker[Hom_left-A(P₂*,H)→Hom_left-A(P₁*,H)]
       =Hom_left-A(coker d₂*,H)=Hom_left-A(V,H),

which proves (1) naturally in H.

This resolution need not carry a strict left A action. For a∈A,
the right-module endomorphism L_a:T→T lifts to a chain map of
the chosen projective resolution, uniquely up to chain homotopy.
Naturality of the preceding finite-projective isomorphisms identifies
its induced Tor action with precomposition by the induced right
action on V. Homotopic lifts induce the same maps. Products also
agree because lifts of L_aL_b and L_(ab) are homotopic. Thus (1)
retains the actual outside A action without assuming a finite
strict bimodule projective resolution.

The usual tensor/field-dual identity gives

    Ext_left-A²(H,A) ≅ D Tor₂^A(T,H)
                    ≅ D Hom_left-A(V,H).

For a finite left module X, ordinary k-duality gives

    Hom_right-A(DX,A) ≅ Hom_left-A(T,X).

Apply this with X=Hom_left-A(V,H), using its left action from
the right action on V, and then ordinary tensor–Hom adjunction:

    F(H) ≅ Hom_left-A(T,Hom_left-A(V,H))
         ≅ Hom_left-A(V⊗_A T,H).

Explicitly the last adjunction sends g to
(v⊗t↦g(t)(v)). Balancedness follows from
g(a t)(v)=g(t)(v a), with the indicated left action on the inner
Hom. This proves (2).

Finally, the left action on F(H) comes from postcomposition with
L_a on the target A. Under k-duality it becomes precomposition
with D(L_a), which is RIGHT multiplication by a on T. The last
adjunction therefore gives exactly f(q)↦f(q a). This checks
the claimed output-left action, not just the vector-space identity.

The proof of (1) and (2) works similarly in any finite degree n
with pd(T_A)=n, replacing V by Ext_right-A^n(T,A), Q by V⊗T,
and Ext² by Ext^n. The following consequences use n=2.

## 2. Second syzygies and square-zero composition of the functor

For every finite left H, the module F(H) is a regular dual of a
finite right module. Every such dual is a second left syzygy:
dualize a finite right projective presentation of its source.
Therefore F(H) is torsionless and

    Ext_left-A^i(F(H),A)=0 for all i>0                     (3)

under id(_A A)=2. Applying the defining formula for F gives

    F(F(H))=0 for every finite H.                         (4)

In particular F is a left exact covariant endofunctor of finite
left modules, represented by the actual bimodule Q, and its
composite with itself is zero. Tensor–Hom adjunction and (2)
also give

    F²(H) ≅ Hom_left-A(Q⊗_A Q,H).

Taking H=Q⊗Q in (4) recovers Q⊗_A Q=0. This conclusion uses
the universal identity, not a reversed annihilation R⊗T=0.

The relation to the existing second-syzygy formula is exact.
For X=Ω²H, choose

    0→X --j--> P₁ --d--> P₀→H→0.

Dualizing the final right-exact regular-dual presentation gives
ker(j**)=F(H). Also d j**=0, so j** lands in X=ker d and
retracts evaluation by naturality. Hence

    0→F(H)→X**→X→0

is split with the ordinary evaluation e_X:X→X** as its section.
Thus the represented functor in (2) is exactly the cokernel of
evaluation on every second syzygy. The syzygy presentation can
be chosen individually; no functorial choice of a minimal
projective resolution is being asserted.

## 3. The actual evaluation is a split bimodule epimorphism

Take H=Q in (2). Then F(Q)=Hom_left-A(Q,Q), with its left
A action by precomposition with right multiplication on Q and
its right A action by postcomposition with that multiplication.
The ordinary adjunction counit is

    ε_Q:Q⊗_A F(Q)→Q,    q⊗f↦f(q).

It has the A-bimodule section

    σ:Q→Q⊗_A F(Q),     q↦q⊗id_Q.                        (5)

Left linearity is immediate. For right linearity, write R_a for
right multiplication by a on Q. Then

    σ(q a)=(q a)⊗id_Q=q⊗(a·id_Q)=q⊗R_a
           =(q⊗id_Q)·a,

since both the source-side and target-side actions send id_Q
to R_a. Evaluation composed with σ is the identity. Thus Q is
an actual A-bimodule direct summand of Q⊗_A F(Q).

Although F(Q) is torsionless and semi-Gorenstein-projective on
the LEFT by (3), no preservation of that property by the tensor
functor Q⊗_A− has been proved. Equation (5) consequently does
not place Q in that class. The vanishing Q⊗Q=0 concerns a
different second factor from F(Q).

## 4. The canonical tops are orthogonal in degrees zero and one to all semi-GP targets

Let G be any finite LEFT semi-Gorenstein-projective module.
Perfect evaluation, k-duality and the same action identifications
as in section 1 give

    RHom_left-A(U,G)
       ≅ D RHom_right-A(T,DG)
       ≅ D RHom_left-A(G,A)
       ≅ D(G*),                                          (6)

concentrated in degree zero. Tensor–Hom adjunction gives

    RHom_left-A(K,G)
       ≅ RHom_left-A(T,RHom_left-A(U,G))
       ≅ RHom_left-A(T,D(G*)) ∈ D≥0,
    K=U⊗_A^L T.                                         (7)

The last degree bound uses that T and D(G*) are ordinary left
modules; it does not require T to be perfect on the left.
All residual actions in (6)–(7) are inherited from the displayed
actual bimodules.

For B=U or K, let W=H²B (respectively V or Q) and B'=τ≤1B.
The truncation triangle gives

    RHom_left-A(W,G)[2] → RHom_left-A(B,G)
       → RHom_left-A(B',G) → RHom_left-A(W,G)[3].         (8)

The middle term lies in D≥0 by (6)–(7), and the next term
lies in D≥−1 because B'≤1 and G is ordinary. The cohomology
sequence in degrees −2 and −1 therefore proves

    Hom_left-A(V,G)=Ext_left-A¹(V,G)=0,
    Hom_left-A(Q,G)=Ext_left-A¹(Q,G)=0.                   (9)

No full regular-Hom vanishing for G is assumed. In particular,
since every F(H) is semi-GP, one has Ext_left-A¹(Q,F(H))=0
as well as the already proved F²(H)=Hom_left-A(Q,F(H))=0.

For any finite n≥2, the same proof works with V=H^nU and
Q=H^nK. In (8) replace [2],[3] by [n],[n+1] and use
RHom(B',G)≥1−n. The two groups of interest lie in degrees
−n and 1−n, both negative, and their preceding tail terms
vanish. This extension does not assert Ext¹ target vanishing
at n=1, where the second group would lie in degree zero.

## 5. V is projective in the grade-two exact category and is rigid

Let G₂ be the full subcategory of finite left modules N satisfying

    Hom_left-A(N,A)=Ext_left-A¹(N,A)=0.

It is closed under extensions, with the exact structure inherited
from ordinary short exact sequences of A-modules. Taking G=A in
(9) shows that V belongs to G₂.

On any short exact sequence 0→N'→N→N''→0 in G₂, the regular
Ext long exact sequence and id(_A A)=2 give

    0→Ext_A²(N'',A)→Ext_A²(N,A)→Ext_A²(N',A)→0.

Dualizing and using (1) shows that Hom_left-A(V,−) is exact on
this short exact sequence. Therefore V is a projective object
of G₂. In ordinary module terms this proves

    Ext_left-A¹(V,N)=0 for every N∈G₂,                    (10)

since the middle term of any extension of V by N remains in G₂,
and the identity of V lifts across its epimorphism. In particular

    Ext_left-A¹(V,V)=0.                                  (11)

Thus the actual V=Ext_right-A²(DA,A) is rigid, without any
concentration hypothesis on U. Applying (1) to H=V also gives

    D Ext_left-A²(V,A) ≅ End_left-A(V),                   (12)

with the outside actions supplied by the right action on V.

There is a precise remaining self-Ext term. Put U'=τ≤1U and
U₁=H¹U. Since V∈G₂, the same perfect-duality calculation as
in (6), now with target V, gives

    RHom_left-A(U,V)
       ≅ D RHom_left-A(V,A)
       ≅ End_left-A(V)[2].                               (13)

Apply RHom_left-A(−,V) to U'→U→V[-2]. The top edge

    Hom_left-A(V,V)→H⁻² RHom_left-A(U,V)

is the identity under (1): on a finite right projective resolution
of T it is simply precomposition with the cokernel map
P₂*→V. The cohomology sequence then gives

    Ext_left-A²(V,V) ≅ Hom_left-A(U₁,V).                  (14)

Indeed H⁻¹RHom_left-A(U',V)=Hom_left-A(H¹U,V), since U'≤1.
More generally it gives

    Ext_left-A^(i+3)(V,V) ≅ H^i RHom_left-A(U',V)
    for every i≥0.                                      (15)

The maps in (12)–(15) are induced by the actual duality and
truncation maps; they retain the source-right and target-right
outside actions. No independent bimodule action is assigned to
a choice of projective resolution.

The identities (1)–(15) are proved. No vanishing of Q, no finite
left projective dimension of V or F(Q), and no preservation of
semi-Gorenstein-projectivity by Q⊗_A− is asserted. The split
evaluation in section 3 alone does not supply that preservation.
Likewise (11) is rigidity, not full self-orthogonality: (14) is
not proved zero. No GSC resolution follows here.

## Canonical implications

This strengthens claim 112 from fully regular-orthogonal targets to
all semi-Gorenstein-projective targets in finite degree at least two.
At degree two it represents every second-syzygy evaluation defect
and identifies the projectivity and rigidity of the actual top V.
The higher self-Ext in (14)–(15) remains uncontrolled.
The ordinary evaluation-defect formula is already present in claim 63;
the proof here records its splitting and the universal representative.

The lead proposed the identities and grade-category argument and
checked this complete proof. The GSC agent supplied the written proof
and action check. The ARC agent independently audited all five sections
at 2026-09-10T18:27:45+09:00 without requesting a correction.
