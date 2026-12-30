# The top regular Ext after deletion of a projective simple

Date: 2026-12-04T21:58:58+09:00
Agent: Codex
Status: proved/agent

Let H be a finite-dimensional basic algebra over a field, let f be a primitive idempotent, and suppose either Hf is simple on the left or fH is simple on the right. Put e=1−f, A=eHe, with e≠0. The corresponding projection H→A is an algebra map since one of eHf,fHe is zero. Its kernel is HfH. Write i for inflation of modules on either side. Let n=pd(DH_H)<∞. For each retained primitive e_j write I_j^H=D(He_j), I_j^A=D(Ae_j), both right modules, and set

    V_j^H=Extⁿ_(right H)(I_j^H,H),    V_j^A=Extⁿ_(right A)(I_j^A,A).

Then pd(DA_A)≤n, and there is a natural epimorphism of left A-modules

    A⊗_H V_j^H → V_j^A.

It is an isomorphism if fH is simple. In particular the left support of the top regular Ext of A in the same degree n is contained in the retained part of the corresponding support for H.

Indeed fHf is a division algebra Δ. As an H-bimodule, HfH is Hf⊗_Δ fH, by multiplication: the simple hypothesis makes one of the two factors just Δ at the new vertex. It is projective on each side. Tensoring 0→HfH→H→A→0 with A kills the ideal term. Thus A⊗ᴸ_H A=A and for right and left A-modules U,Z derived associativity gives iU⊗ᴸ_H iZ=U⊗ᴸ_A Z.

If fH is simple then fHe=0, so I_j^H=iI_j^A. The exact restriction M↦Me of right modules takes right H-projectives to right A-projectives or zero. Its application to the I_j^H bounds their dimensions over A by n. The derived tensor identity gives equal n-th Tor functors on all Z.

If Hf is simple then eHf=0. The right simple at f is also right injective, being D(Hf), a simple module for the division algebra there. Each old primitive right injective has an exact sequence

    0 → iI_j^A → I_j^H → J_j → 0

with J_j a sum of copies of this right injective simple. Here the old component is a right submodule because eHf=0. Consequently pd_H(iI_j^A)≤n. Old right projectives stay projective on inflation, and their minimal projective resolutions stay minimal, so pd_A(I_j^A)≤n. Since pd_H J_j≤n, the long Tor sequence gives an injection Tor_n^A(I_j^A,Z)→Tor_n^H(I_j^H,iZ), functorial in Z.

For any right U with pd U≤n, finite projective duality identifies Tor_n(U,Z) with Hom(Extⁿ(U,H),Z) on the left: apply Hom(−,Z) to the cokernel of the last dual differential. This includes n=0 by projectivity. Apply this identity to the comparison above and use ordinary adjunction for H→A. Yoneda gives the stated epimorphism, since precomposition is injective on every finite target Z. In the first case the two functors agree.

## Dimension two and the ends of a terminal support

If H is asymmetric with finite side n, A is also asymmetric. This direction follows from [one-vertex descent](2026-12-04-171123-one-vertex-descent-of-the-full-regular-perpendicular.md): the adjacent module on the missing side is zero. In dimension two, pd(DA_A) is then exactly two by symmetry in dimensions zero and one. Repeatedly deleting projective simples on either side therefore retains any failure in dimension two and can only delete labels from the support of the top regular Ext. At each step the support quotient is a vertex quotient of the preceding support quotient. Indeed adding the ideals of the old missing and subsequently missing labels commutes with passage to these vertex quotients.

In particular let the original vertex support quotient C have left arrows x,y:s→q and z:q→t, with sole relation zy=0. Write g for the sum of the original deleted labels, distinct from the single f in the comparison. Any failure requires

    g H e_t ≠ 0,                 e_s H g ≠ 0.

If gHe_t=0 then the column He_t is C e_t, a simple left projective, because the kernel HgHe_t vanishes. If e_sHg=0 then e_sH=e_sC is a simple right projective. After the relevant deletion the new support quotient is a vertex quotient of the hereditary algebra on s⇉q or q→t, respectively. Both give symmetry by the [hereditary-support theorem](2026-12-04-205914-the-support-algebra-of-the-top-regular-ext-at-dimension-two.md). In general any vertex quotient R/I of a hereditary algebra R is hereditary: for an R/I-module Z the idempotence of I gives I⊗_R Z=(I/I²)⊗_(R/I) Z=0. Thus a projective resolution over R of length at most one remains exact on tensoring down. The same deletion argument applies whenever the remaining support quotient is hereditary or has radical square zero.

## The ordinary bidual at an added scalar source

Let H have blocks (k,M;0,A), where M is a finite right A-module of projective dimension at most one. Write f for the scalar source, and * for the ordinary dual into the appropriate regular module. For every finite right A-module X there is a natural exact sequence of right H-modules

    0 → D stableHom_A(X,M) ⊗_k fH → (iX)** → i(X**) → 0.

Here stable Hom means the quotient by maps factoring through finite projectives, and D denotes the vector-space dual. The projection carries evaluation to evaluation. In particular bidual evaluation on iX splits over H exactly when evaluation on X splits over A.

To see this, (iX)* has old component X* and new component Hom_A(X,M). Its structure map c:M⊗_A X*→Hom_A(X,M) sends m⊗u to the map x↦m u(x). Its image consists of the maps factoring through projectives. To see injectivity, choose a finite projective presentation P₁→P₀→X→0. In 0→X*→P₀*→K→0 the last module embeds in P₁*. Hence Tor₁^A(M,K)=0 by pd_A M≤1. Tensoring with M now embeds M⊗X* in M⊗P₀*=Hom(P₀,M). This is also the composite of c with restriction along P₀→X.

At the new vertex (iX)** consists of linear forms on Hom(X,M) vanishing on im c. At the old vertices an element is a pair (α,β) with α:X*→A left A-linear and β:Hom(X,M)→M k-linear satisfying βc(m⊗u)=mα(u). Any α extends to such a pair since c is injective. The kernel of projection to α consists of Hom_k(coker c,M) at the old vertices and D(coker c) at the new one. Right multiplication by the row M identifies it naturally with D(coker c)⊗_k fH. Evaluating x gives α(u)=u(x). Every retraction to iX kills this kernel since Hom_H(fH,iX)=0. It therefore descends to a retraction over A, and any retraction over A lifts by composition with the displayed projection.
