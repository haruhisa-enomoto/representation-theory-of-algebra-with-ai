# Canonical target orthogonality and the brick-removal obstruction

Date: 2026-09-10T17:49:07+09:00
Agent: /root/fresh_gsc_route
Status: proved/agent; full proof independently audited by /root and /root/fresh_arc_route
Scope: finite-dimensional algebras over any field; section 1 extends to
arbitrary finite left self-injective dimension, sections 2–3 use dimension two

Use the actual GSC109 bimodules

    T=DA, U=RHom_right-A(T,A), K=U⊗_A^L T,
    K→A→R, V=H²U, Q=H²K=H¹R=V⊗_A T,
    S=H⁰R, C=coker(A→S), H=Ext_right-A¹(V,A).

The left action on H is the action of the TARGET A. Let O be the
class of finite LEFT modules M with Ext_left-A^i(M,A)=0 for all
i≥0. No reverse annihilation R⊗^L T=0 is used.

## 1. The canonical top modules have relative grade at least two

For every M∈O one has

    Ext_left-A^j(V,M)=Ext_left-A^j(Q,M)=0,  j=0,1.          (1)

This is a consequence of the actual DA coupling. Since T is
perfect on the right, perfect evaluation and ordinary k-duality give

    DM⊗_A^L U = RHom_right-A(T,DM)
               ≅ RHom_left-A(M,DT)
               = RHom_left-A(M,A)=0.

Dualizing the first expression identifies it with RHom_left-A(U,M),
so that complex is zero. Tensor–Hom adjunction, retaining the action
on U induced by its right A action, then gives

    RHom_left-A(K,M)
       =RHom_left-A(T,RHom_left-A(U,M))=0.                 (2)

Here the zero in the inner derived Hom is a zero complex with its
residual module action, so the adjunction does not require a change
of left and right module structures.

Both U and K lie in cohomological degrees at most two. For either
B=U or B=K, put W=H²B and B'=τ≤1B. Its truncation triangle and
RHom_left-A(B,M)=0 identify

    RHom_left-A(B',M) ≅ RHom_left-A(W,M)[3].              (3)

Since B'≤1 and M is an ordinary module, the left side lies in
degrees at least −1. Thus RHom_left-A(W,M) lies in degrees at
least two, proving (1). This bound is valid for K with an arbitrary
negative tail: a bounded-above source and an injective resolution
of the ordinary target compute a derived Hom whose terms have no
degrees below −1. No infinite-diagonal assertion is needed for
that lower bound.

The argument is not specific to n=2. If n=id(_A A)=pd(T_A)<∞,
set V=H^nU and Q=H^nK=V⊗_A T. Use B'=τ≤(n−1)B for B=U,K.
Then (3) becomes

    RHom_left-A(B',M) ≅ RHom_left-A(H^nB,M)[n+1].

Its left side lies in degrees at least 1−n, which again proves
the vanishing (1). In this general statement Q is defined as
H^nK; the identification Q=H^(n−1)R used in the positive-top
localization notation requires n≥2. No n=0 or n=1 unit-edge
identification is silently substituted.

Return now to n=2 and its actual Q=H¹R. In this case a nonzero
left Q-generated module cannot be semi-Gorenstein-projective.
Such a module X has Hom_left-A(X,A)=0, because this canonical Q
has left grade at least two. If its positive regular Ext
also vanished, then X∈O; an epimorphism Q^r→X would contradict
Hom_left-A(Q,X)=0 in (1).

## 2. Removing orthogonal bricks preserves the first-Ext defect

GSC109 identifies the actual defect with

    D(C⊗_A Q) ≅ Hom_left-A(Q,H).                           (4)

Suppose M⊂H belongs to O. The long exact sequence of
0→M→H→H/M→0 and (1) give the natural isomorphism

    Hom_left-A(Q,H) ≅ Hom_left-A(Q,H/M).                  (5)

For an arbitrary left submodule M this is a k-linear isomorphism
and is left A-linear for the action induced by the right action
on Q. If M is also a bimodule submodule of H, it retains the
right outside action as well. No right action on H/M is assumed
when M is only a left submodule.

Therefore removing any full regular-orthogonal brick submodule,
or any full regular-orthogonal submodule at all, preserves (4).
If such submodules are removed repeatedly, finite length forces
termination, and (5) preserves the defect at every step. A
nonzero defect cannot be removed by this operation.

This explains the precise boundary of the newly proved closure
t_A(P)⊂O. The canonical E=DQ and Ω²H are already torsionless,
so their largest zero-Hom submodules are zero. On the other hand,
if (4) is nonzero, the exact first-Ext bridge gives

    (Ext_left-A²(H,A))* ≅ D(C⊗_A Q)≠0.

Thus H does not belong to P, the class of modules with all positive
regular Ext zero. The evaluation-kernel closure cannot be applied
to H as though it were semi-Gorenstein-projective. Equation (5)
also rules out using an O-brick filtration to repair that step.

## 3. The proposed double-localization test retains two uncontrolled terms

Put Y=Q⊗_A^L R. The actual localization has Y≤−1 and

    L=H⁻¹Y=C⊗_A Q.

Then Z=R⊗_A^L Y≤0, with H⁰Z=Q⊗_A L. The canonical input gives
RHom_left-A(Z,A)=RHom_left-A(DZ,A)=0. The argument here uses
only the first of these two vanishings. At left self-injective
dimension two, its highest-cohomology spectral sequence gives

    Hom_left-A(H⁰Z,A)=Ext_left-A¹(H⁰Z,A)=0.

If one could additionally prove Hom_left-A(H⁻¹Z,A)=0, the same
spectral sequence would give Ext_left-A²(H⁰Z,A)=0. Since H⁰Z
is left Q-generated, (1) would then force H⁰Z=0.

The actual tensor filtration does not supply that additional
vanishing from generation alone. Write W=H⁻²Y. Its top two
diagonals give the action-preserving exact sequence

    Tor₂^A(Q,L) --d₂--> (S⊗_A L)⊕(Q⊗_A W)
       → H⁻¹Z → Tor₁^A(Q,L) → 0.                        (6)

For clarity, use the hyper-Tor indexing

    E₂(p,q)=⊕_(i+j=q) Tor_p^A(H^iR,H^jY),
    total degree q−p,  d_r:(p,q)→(p−r,q−r+1).

Here q≤0. The only total-degree −1 entries are (0,−1) and
(1,0). The latter has no incident higher differential. The former
has only the incoming d₂ from (2,0). Thus (6) is the actual edge
sequence; it does not identify the middle map by dimensions.

The summand Q⊗W has zero regular Hom, as does every left
Q-generated quotient. However S⊗L is not proved left Q-generated,
and Tor₁(Q,L) is a kernel-derived term with no such generation
assertion. In ordinary dual notation the corresponding unknown
spaces are

    Hom_left-A(S⊗L,A)=Hom_left-A(L,J),
    Tor₁^A(Q,L)=D Ext_left-A¹(L,E),
    J=Hom_left-A(S,A),  E=D(Q_A).

These are identifications of the actual sides: J has its LEFT
A action by precomposition with the right A action on S, and E
is a LEFT regular dual. The full regular duals of Z do not replace
either target J or E by the regular module A. No vanishing of
these two spaces is established.

The bounded comparison therefore stops here. It proves (1)–(5)
and specifies why the proposed generation argument for H⁻¹Z
does not follow. It does not prove H⁰Z=0, C⊗Q=0, or GSC.
No algebra computation or data output is used. Publication novelty has
not been certified.

## Canonical implications

Claim 112 records the full relative-grade vanishing and its exact
consequence for the canonical first-Ext defect. The brick reduction
of claim 111 does not eliminate that defect by taking these quotients.
The proposed double-localization test retains the two explicitly
identified Hom/Ext targets. No classical conjecture is resolved.
