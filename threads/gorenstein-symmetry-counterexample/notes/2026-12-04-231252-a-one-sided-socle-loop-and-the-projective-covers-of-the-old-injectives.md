# Finite projective dimensions in the presence of a one-sided socle loop

Date: 2026-12-04T23:12:52+09:00
Agent: Codex subagent cubic_rows
Status: proved/agent

Let B be split basic, f primitive, e=1−f, D=fBf=k[σ,β]/(σ,β)², X=fBe and Y=eBf. Assume XY=kσ and βX=0. Let J_B be the radical of B and J_e the radical of eBe. The right simple S_f has infinite projective dimension. Indeed, kβ represents a direct summand of rad(fB) of type S_f, and projection onto it fixes β and kills σ and cannot extend to fB. Thus Extⁿ_(right B)(S_f,fB)≠0 in every positive degree.

## A test on all finite-projective-dimension modules

For a finite right module M of finite projective dimension multiplication induces an isomorphism

    (M/MJ_B) f → Mβ/(MJ_B)β.

It always induces a surjection. If a nonzero vector in the f-top maps to zero, take a projective cover P→M and lift the vector to p∈Pf. Subtract an element of PJ_B f so that pβ belongs to its kernel K. The element pβ is annihilated by J_B since βJ_B=0. In at least one fB summand of P its kβ coordinate is nonzero and is detected by the projection rad(fB)→kβ. As K⊆PJ_B, this projection splits k(pβ) off K. This gives infinite projective dimension, a contradiction.

In particular, for an old j the right injective I_j=D_k(Be_j) satisfies I_jβ=0, by βX=0. If it has finite projective dimension, its projective cover uses only old summands. Dually the left f-socle in Be_j is zero. If the right action of rad D on Y is faithful, the same conclusion about its left f-socle holds in Bf: a socle element at f would be a nonzero d∈rad D with Yd=0. Under the dimension-two terminal support hypotheses this forces the Euler entries χ_B(S_f,Be_j) to be nonpositive for every j, since Ext²_B(S_f,B)=0 there.

There is a stronger necessary condition. Put

    Y°={u∈Y : uβ∈J_e Y+Yσ}.

For every old i with pd(I_i)<∞, the action of Y° detects X_i: if x∈X_i and Y°x=0, then x=0. This applies to any retained corner, independently of the size of the finite regular dimension.

Take the old projective cover P=⊕(e_jB)^(m_j)→I_i and let K be its kernel. Every element of Pβ belongs to K and is annihilated by the radical. Such an element outside KJ_B would split off a copy of S_f: a nonzero component in the semisimple top gives a retraction onto its simple line. Thus Pβ⊆KJ_B. At f this gives

    Pβ ⊆ (Ke)Y+(Kf)σ+(Kf)β.

Given p∈Pf, choose u∈Kf such that (p−u)β∈(Ke)Y+(Kf)σ. In each old projective component, Ke lies in e_j J_B e=e_j J_e, since K⊆PJ_B. Thus each component of p−u belongs to Y°. It follows that ⊕(e_jY°)^(m_j) maps onto I_i f=D_k X_i. Each map e_jB→I_i is determined by a functional λ∈D_k(e_jBe_i); on the fibre f it sends y to the functional x↦λ(yx). If Y°x=0, every functional in the indicated image kills x. Surjectivity proves x=0.

This proof also gives the actual stronger test for a chosen projective cover: the restrictions of its own socle-coordinate functionals to the products (e_jY°)X_i must span D_k X_i. The annihilator criterion is independent of these coordinate choices.

## An algebra on which no radical image splits off any matrix kernel

The following 49-dimensional algebra satisfies the signed primitive and unimodular tests and the full ordinary y-balance. All its vector-valued radical images have preprojective core, and none splits off a kernel of a rectangular radical matrix. Its ordinary Cartan determinant is one. Nevertheless the preceding test proves that every retained primitive right injective has infinite projective dimension. This distinguishes that obstruction from the split recurrence for the left cyclic module Bβ in [the 57-dimensional example](2026-12-04-230346-radical-lines-at-a-non-frobenius-vertex-and-a-fifty-seven-dimensional-algebra.md).

Take the seven-dimensional C with x,y:s→q, z:q→t and zy=0. Use the left D, right C module X from [the previous construction](2026-12-04-230346-radical-lines-at-a-non-frobenius-vertex-and-a-fifty-seven-dimensional-algebra.md), with η renamed β:

    X_s=Ap,   X_q=Au⊕kv,   X_t=Aw⊕kv₁⊕kv₂,   A=k[σ]/σ².
    Right x sends v↦σp, right y sends u↦p, and right z sends w↦v.

The maps are A-linear and all unlisted generator images are zero. Set Y_s=kh₁'⊕kh₂', Y_q=bD, and write h₁=bσ,h₂=bβ. Set Y_t=gD⊕kh⊕kh'. All k-summands have zero D-radical action. The left arrow y sends hᵢ' to hᵢ. The other two old arrows act by zero. In the pairing X⊗_C Y→kσ only b and g pair, by the top coordinates u* and w* respectively, with their D-radical multiples in the kernel. The right z image lies in kv, so this pairing is balanced. It has ranks (0,1,1).

Use the same associative block construction with N₀=Y⊗_D X as in [the first example](2026-12-04-230346-radical-lines-at-a-non-frobenius-vertex-and-a-fifty-seven-dimensional-algebra.md). In old row s kill all of N₀. In row q, identified with X via b⊗−, kill ker(σ:X→X). In row t retain g⊗X in full. In one of the two copies h⊗(X/σX), kill the submodule spanned by p at s, u at q, and v₁,v₂ at t, all modulo σX. Retain the other copy from h' in full. These form a two-sided ideal. Indeed the left y-image from row s lands in σX in row q and the right x,y,z preserve the stated kernels. For row q the pairing functionals vanish on ker σ, so the elements killed there act trivially on Y; they act trivially on X by definition. The s-row acts trivially on both crossing modules since X_sY_s=0 and Y_sσ=0. The extra t-relation acts trivially on both, since h has zero pairing and hσ=0. Its right-C closure follows from uy=p mod σX and v₁z=v₂z=0. Here an expression such as uy denotes right multiplication in X. The old ideal is again nilpotent, so the four labels are primitive.

The old trace rows have dimensions 0,3,17. In row t the dimension vector is

    c+2(c−a)−(1,1,2)=(3,6,8),   c=(2,3,4),   a=(1,1,1).

Thus dim B=7+20+9+10+3=49. The action of X on old C modulo trace corrections is as before: the correction spaces are 0,ku*⊗σX,kw*⊗σX at s,q,t. Exactly zx vanishes in this representation, with actual t-socle lift zx−g⊗p. Hence J=kzx. In the old columns L_s=L_q=0 since N_s is zero and X acts injectively on the correction row N_q. At f these fibres are Y_s and the span of h₁,h₂, mapped isomorphically by y, while z is zero. Thus the ordinary map y:L_s→L_q is an isomorphism in every column. The signed data are

    v=(−1,0,1),  ρ=1, n=(3,6,8),   det[n,a,c]=−1,
    vᵗM'⁻¹(n,a,c)=(5,1,3)=(dim Y_t,1,dim D).

The full ordinary Cartan and its determinant are

    P = ((1,0,0,2), (3,2,1,3), (4,7,9,5), (2,3,4,3)),    det P=1.

Every old Xe_i is faithfully detected by the full Y, since g⊗Xe_i survives unquotiented. The free right D-summands also give faithful Y, so no left regular column contains the f-socle simple.

Consider any rectangular matrix of radical coefficients, defining F:(Bf)^d→(Bf)^m. For any n and nonzero subspace T⊂(rad D)^n put U_T=BT⊂(Bf)^n. Its s fibre is zero and its q fibre is nonzero since bD is free and bT≠0. Every map U_T→ker F sends T into soc_D(D^d)=(rad D)^d and therefore sends the q fibre into ⟨h₁,h₂⟩^d. Conversely (ker F)_s contains all of Y_s^d, mapping onto ⟨h₁,h₂⟩^d by y. Any map ker F→U_T therefore kills that subspace. Thus no such kernel has any direct summand isomorphic to U_T. For every such T its core is a sum of copies of the projective Kronecker simple at q, so the earlier preprojectivity conditions hold for all sizes, including when T meets (kσ)^n.

To apply the stronger test, fix any old i and choose 0≠x∈σX_i. Then Y_s x=0 because row s was killed, and Y_q x=0 since row q multiplication is b⊗ξ↦σξ. At t the building blocks of J_eY are old positive-length arrows acting on Y and products (YX)Y⊂Yσ. The paths reaching t contain z, which acts by zero, so (J_eY)_t⊆Y_tσ. In particular gβ is independent of (J_eY)_t+Y_tσ. Thus e_tY° has zero g top coefficient and is spanned by gσ,gβ,h,h'. All these kill x. Consequently Y°x=0 although gx≠0. The test proves pd I_i=∞ for each old i. Hence the left regular injective dimension is infinite, while the right regular injective dimension is infinite by the recurrent right simple.

The open case for this argument requires, at minimum, the left multiplication by the β-ineffective subspace Y° to detect every X_i and the corresponding socle-coordinate spans to be full. Rectangular radical-image splittings by themselves do not force left infinitude, even in examples where it is independently provable.
