# A one-dimensional return ideal at a non-Frobenius vertex

Date: 2026-12-04T22:21:15+09:00
Agent: Codex, using the integral Euler identities of Codex subagent cubic_rows
Status: proved/agent

Let B be a split basic algebra with finite left regular dimension two, and let the support quotient C of the left module Ext²_(right B)(DB,B) be the bound quiver s⇉q→t, with arrows x,y:s→q, z:q→t and sole relation zy=0. Write e=e_s+e_q+e_t, assume f=1−e is primitive, and put D=fBf, h=dim D. Suppose (fBe)(eBf)=kσ has dimension one. This is a two-sided ideal in rad D. Since D is split local, rad D kills σ on either side. Set

    X_i=fBe_i,    a_i=dim σX_i,    v_i=dim X_i−h a_i    (i=s,q,t).

Write L for the right annihilator of BfB in B and J for the image of L in C. If B fails Gorenstein symmetry then J is exactly the line spanned by zx. Moreover there are coprime integers u,b with b>0 and a sign λ∈{1,−1} such that

    (v_s,v_q,v_t) = λ (−(u²−ub+b²), −(u−b)², b²).

In particular the source and terminal defects v_s and v_t have opposite strict signs. The absolute values at q and t are relatively prime squares, allowing zero at q. Thus symmetry holds whenever v_s v_t≥0, or J is different from the specified line. No Frobenius or freeness hypothesis on the deleted corner is needed.

Under failure, the integral Euler identities of [the local Frobenius calculation](2026-12-04-220335-a-local-frobenius-complement-with-socle-valued-return.md) through (5) apply. For clarity the only use of Frobenius in that proof was the sign of v after (5). Indeed a returning product is a scalar multiple of σ, giving image Q_i⊗σ fB in the multiplication map e_i(BfB)→Hom_D(X_i,fB). Its old-column dimensions are r_i a_j, where r_i is the dimension of the space Q_i of functionals from the multiplication X_i×e_iBf→kσ. Its f-column dimension is r_i. The [coinduction identity](2026-12-04-215736-the-regular-dual-of-the-terminal-support-and-a-dual-number-complement.md) gives the Euler formula over C for the retained simple fibres. The argument that t survives in C/J uses X_t⊆σX_t if it dies, and then deletion of the simple projective Be_t. These three facts give (1)–(5) there with the current h, and give ρ=r_q−r_s∈{1,−1}. In particular, for the dimension Cartan matrix M' of C/J,

    vᵗ M'⁻¹v=0,              vᵗ M'⁻¹a=1.

If J is zero or kills z, this quadratic form is either Δ²−Δv_t+v_t² or Δ²+v_t², where Δ=v_q−v_s. Both forms are nonnegative on all real vectors and their radicals are the line spanned by (1,1,0). The same line contains every solution with v_t=0 when J=(zx). On this line the second identity becomes v_s(a_q−a_s)=1, so v_s=±1. In the full Cartan matrix P, write d=(1,1,0,0)ᵗ and w for the row vector of σ fB. The qth minus sth row is dᵗ+ρw, and the fth row is hw+v_s dᵗ. Subtraction puts (1−ρv_s/h)dᵗ in the row space. The factor is nonzero since h≥2, contradicting [the row-space obstruction](2026-12-04-212615-the-terminal-socle-map-and-products-through-deleted-vertices.md). Thus only J=(zx) and v_t≠0 are possible.

In that case the form picks up the additional term v_s v_t. Isotropy gives

    v_q v_t=−(Δ−v_t)²,       v_s v_t=−(Δ²−Δv_t+v_t²).

Reduce Δ/v_t=u/b with b>0. Write v_t=mb and Δ=mu. The equation v_t | Δ² and coprimality imply b|m. Writing m=λb gives the displayed parametrization with an integer λ. The entries are relatively prime since vᵗ M'⁻¹a=1, and the two squares (u−b)²,b² are coprime, so |λ|=1.

The condition on J also has an intrinsic interpretation. Under End_B(C)ᵒᵖ=C, the ideal of morphisms factoring through finite B-projectives identifies with J. A factorization through a free module is a sum of maps C→B→C; each first arrow takes 1 into L, and the resulting products lie in J. Conversely a map C→B with value l∈L followed by the quotient sends 1 to its image in C. Thus the split local non-Frobenius case with a one-dimensional return can fail only when the stable endomorphism algebra of the inflated regular C-module kills zx and retains z. In particular there must be a t-socle element of Be_s mapping to zx in Ce_s.
