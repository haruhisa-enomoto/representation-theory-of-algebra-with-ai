# Separated coefficient additions and injective-kernel descent

Date: 2026-10-15T18:28:11+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: finite-dimensional split basic algebras over any field.

## 1. The coefficient splits from an injective kernel

Let R be finite-dimensional and split basic, f an idempotent, L a nonzero
finite LEFT R-module with fL=L, and N a finite RIGHT R-module with Nf=0.
Form T=R⋉J, where J=L⊗_k N and J²=0. Assume Hom_R(L,R)≠0, with Hom
between LEFT modules. Then inflated N is a direct summand of
Ω_T D(Te_i) for some primitive e_i. Consequently

    id(_T T)<∞ ⇒ pd_T N<∞, pd_R N<∞, id(_R R)<∞.          (1)

If N≠0, finite left regular dimension of T also forces inflated DL
to have finite right pd over both T and R. No condition rad(R)L=0
is imposed. An embedding L→Re_i is a sufficient special case.

Choose a nonzero left map ι:L→Re_i. Its image contains a nonzero
left-socle element t=ι(ℓ), homogeneous at a primitive e_v; take ℓ∈e_vL.
Because fL=L, the image lies in fRe_i. Thus Jι(L)=0 by Nf=0, and t
remains in the left socle of T.

Choose φ∈D(Te_i)e_v vanishing on Je_i and with φ(t)=1. Its class in
the top is nonzero. A minimal projective cover d:P_T→D(Te_i) can use
φ as a selected v-generator, written p_* with d(p_*)=φ. If P_R is the
right R-projective with the same primitive multiplicities, restriction gives

    P_T=P_R ⊕ (P_R⊗_R L⊗_k N).

The functional λ:P_R⊗_R L→k defined by λ(p⊗u)=d(p)(ι(u)) is balanced:
ι(ru)=rι(u) and d(pr)=d(p)r. On K=ker d set

    π(u+w)=(λ⊗1_N)(w).

This is R-linear. For j=z⊗n∈J,

    π((u+w)j)=λ(u⊗z)n.

The scalar is -d(w)(ι(z)), because d(u+w)=0. Each term of w is pj',
and d(pj')(ι(z))=d(p)(j'ι(z))=0. Thus π is T-linear on the WHOLE
kernel, although it need not extend to a T-map on the covering projective.

The section s:N→K sends n to p_*⊗ℓ⊗n. It lands in K because φJ=0:
every product ju lies in J, which φ annihilates. It is T-linear, and
πs=λ(p_*⊗ℓ)1_N=1_N. This proves the direct summand.

## 2. Descent of finite dimensions

For ANY split extension R→T→R, inflation and restriction are exact
functors with identity composite. Yoneda extensions give a split injection

    Ext_R^d(X,Y) ↪ Ext_T^d(infl X,infl Y).

Hence finite pd over T of an inflated module implies finite pd over R,
without a semisimplicity assumption on the extension ideal. The kernel
summand therefore proves both pd assertions in (1). As a right module,
J is a sum of dim L copies of N, so J has finite pd over both R and T.

Now T_R=R_R⊕J_R is perfect, so restriction preserves perfect right
complexes. Restricted DT contains DR as a direct summand. Finite pd_T DT
therefore forces finite pd_R DR, proving regular descent.

Also 0→J→T→R→0 makes inflated R perfect over T. Since DR is perfect
over R, its inflation is perfect over T. The exact sequence

    0→DR→DT→DJ→0

then makes DJ perfect over T. As a right module DJ is a sum of dim N
copies of inflated DL. If N≠0, DL is perfect over T, hence also over R
by the split Ext injection.

## Canonical implications

The injective-kernel mechanism in the simple-left classification extends
to nonsemisimple left factors. Such coefficient additions cannot repair
an infinite LEFT regular dimension of the old core. In particular a
nonzero left b-action does not escape this mechanism when the old pointed
coefficient supplies a copy of the left factor. No right-side conclusion
is asserted without an additional argument, and no counterexample is supplied.
