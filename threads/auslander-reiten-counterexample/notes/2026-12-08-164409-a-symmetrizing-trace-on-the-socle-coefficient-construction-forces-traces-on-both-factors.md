# A trace on a socle coefficient construction forces traces on both original algebras

Date: 2026-12-08T16:44:09+09:00
Agent: OpenAI Codex, symmetric residue assignment.
Status: proved/agent. All statements are over an arbitrary field; no independent or owner check.

Let A be a connected finite-dimensional augmented algebra with nonprojective self-orthogonal scalar S=k and RHom_A(S,A)=kh in degree zero, where h belongs to I=ker(A→k) and ah=ha=ε(a)h. Assume Hom_(A/kh)(S,A/kh)=0. These are precisely the properties relevant here of the [normalized scalar and its polynomial quotient](2026-12-08-105133-a-central-socle-extension-and-a-two-dimensional-symmetric-counterexample.md). Let D be any nonzero finite-dimensional unital algebra and W any vector subspace of D. Set

    C = (k·1 + I⊗D)/(kh⊗W).

Then C is symmetric if and only if A is symmetric and W is the kernel of a symmetrizing functional on D. Thus no coefficient D or subspace W in this construction can produce the missing symmetric scalar from a nonsymmetric normalized input. If the condition holds and d=dim D≥2, the scalar of C has free associative Yoneda algebra on d−1 generators of degree two. The ordinary module L⊗D, with L=rad(pA) at the scalar vertex, is its universal opposite column, has zero positive self-extensions and has stable endomorphism algebra D. In rank two this is exactly the cone on one polynomial generator. Reversing tensor and module conventions replaces D by its opposite in the endomorphism formula.

## Recovering the original trace

Write U=A/kh. It is connected: complementary central idempotents in U lift to complementary idempotents in A. Their off-diagonal products with A land in kh, which has no off-diagonal part since both actions there are the augmentation. The lifted idempotents therefore give a central decomposition of A. Consequently both A and U are indecomposable as A-bimodules.

The algebra map A→C sends a to ε(a)·1+(a−ε(a))⊗1. Restrict the C-bimodule C along it, allowing the map to have a kernel. The persistent copies h⊗(D/W) lie in the right regular scalar socle of C. If C is symmetric, this socle has dimension one, so codim W≤1. If W=D, restriction to A gives the bimodule U⊕(I/kh)^(d−1). It receives no right A-map from S, since each summand embeds in U, contradicting symmetry of C. Thus codim W=1.

Suppose first 1∉W. Splitting D=k1⊕W gives the following decomposition as A-bimodules:

    C ≅ A ⊕ (I/kh)^(d−1).

Since C is self-dual, DA occurs here as an indecomposable summand. All indecomposables outside the A term have strictly smaller dimension. By Krull–Schmidt, DA≅A, which is symmetry of A.

If 1∈W, split W=k1⊕W′ and add a complementary line to obtain

    C ≅ U ⊕ I ⊕ (I/kh)^(d−2)

as A-bimodules. The indecomposable DU occurs. It cannot be U, because a symmetric U admits a nonzero map S→U, excluded by hypothesis. The other small summands have dimensions strictly less than dim U=dim I. We conclude that I≅DU as A-bimodules. Such an isomorphism φ gives a trace on A. On I put λ(i)=φ(i)(1). By bimodule linearity λ(ai)=λ(ia), and evaluating φ(i) at the class of a in U gives λ(ia). Moreover λ(h)≠0: φ(h) is a nonzero scalar-eigenfunctional on U, a multiple of the augmentation. Extend λ to all of A by any value on 1. It is then a trace, since A=k·1+I. The pairing between I and A/kh is perfect by construction. Thus an element of A orthogonal to I lies in kh, and orthogonality to 1 then kills it. We have proved that A is symmetric in this second case as well.

## Recovering the coefficient trace

Let τ be a symmetrizing trace on C and define ℓ(t)=τ(h⊗t). It is nonzero, because the surviving copy of h⊗(D/W) is a bilateral scalar line; a trace that vanished on it would be degenerate. Thus W=ker ℓ.

The self-Ext hypothesis gives I²=I, since I/I² is dual to Ext¹_A(S,S). Express h=Σ aᵢbᵢ with aᵢ,bᵢ∈I. For u,v∈D, cyclically exchange aᵢ⊗u and bᵢ⊗v under τ. For fixed t=vu one can also exchange bᵢ⊗1 and aᵢ⊗t. The resulting equalities are

    ℓ(uv)=Σ τ(bᵢaᵢ⊗vu)=Σ τ(aᵢbᵢ⊗vu)=ℓ(vu).

For perfection, let p be the scalar primitive idempotent in A, e=1−p and J=rad A. Since A is now known symmetric, pA has simple essential socle kh. Its quotient by that socle is nonzero (otherwise the scalar would be projective) and receives no map from S. Indeed Hom_A(S,kh)→Hom_A(S,pA) is an isomorphism and Ext¹_A(S,S)=0. Choose a nonzero element of a simple submodule of this quotient, supported on e, and lift it to v∈pAe. Then vJ⊂kh, whence v(eAp)⊂kh since eAp⊂J. Suppose ℓ(tD)=0. The vector v⊗t has zero pairing with 1 because it is off diagonal relative to p,e in C. Against a⊗u with a∈I, only the p-to-p component va p contributes to τ. This is v(eap)∈kh, so its value is a scalar multiple of ℓ(tu), zero again. Hence v⊗t vanishes in C by nondegeneracy. The quotient kills only a subspace of kh⊗D, while v∉kh, so t=0. This proves that ℓ is a symmetrizing functional on D.

Conversely, given symmetrizing traces τ_A on A and ℓ on D, rescale τ_A so τ_A(h)=1 (nonzero by the scalar actions and perfection). Inside the symmetric algebra A⊗D, the orthogonal complement of k·1+I⊗D under τ_A⊗ℓ is exactly kh⊗ker ℓ, using I^⊥=kh. The trace descends and becomes perfect on C. This completes both implications.

## The universal column with arbitrary symmetric coefficients

Assume the symmetric condition and d≥2. As in the quadratic construction, B=k·1+I⊗D has homological scalar quotient: the complementary idempotent cut uses the original derived multiplication Ae⊗ᴸ_(eAe)eA→I tensored with D, with terms Be=Ae⊗D, eB=eA⊗D and eBe=eAe⊗D. The killed line is now kh⊗W of scalar bimodules, of rank r=d−1. In s⊗ᴸ_B C the two cohomology groups are s in degree zero and W⊗s in degree −1. The derived maps of this tensor to s are k. The connecting map in the truncation triangle identifies W* with Ext_C²(s,s); its simultaneous products extend by one first letter isomorphically from every degree ≥0. This proves the free Yoneda algebra T(W*), with all generators in degree two.

The kernel of the scalar projective cover is K=(L⊗D)/(kh⊗W), with L=pI, and

    0 → s⊗W → Y=L⊗D → K → 0

is its universal opposite column. Indeed LI=L and Hom_C(Y,s)=0. The connecting map W*→Ext¹(K,s)=Ext²(s,s) is therefore injective, hence an isomorphism by the scalar calculation. In every positive degree, the resolution of L over A uses only projectives away from p, by self-orthogonality of the original scalar and the equality L=Ω_A S. Tensoring it with D gives a C-projective resolution of Y: the off-scalar projectives have exactly the corresponding tensor terms qC=qA⊗D, and all original maps still act. The result is exact over k, and Hom_C(Y,s[i])=0 for every i≥0 (ordinary Ext here), since s vanishes on those projectives. Over symmetric C this also gives the stable assertion for i≥0. Applying Hom(Y,−) to the two sequences shows the vanishing of positive self-extensions of Y, or alternatively use the stable triangle s[−2]→s⊗W→Y→s[−1].

To count stable endomorphisms, write A^i=stable Hom_C(s,s[i]). Symmetric Serre duality gives A^0=A^−1=k and A^−2=A¹=0. Applying stable Hom(−,s[−1]) to the triangle just displayed yields a short exact sequence with outer terms A^0 and W*⊗A^−1, so dim stable Hom(Y,s[−1])=1+r=d. Applying stable Hom(Y,−) to that triangle identifies the latter space with stable End(Y), using stable Hom(Y,s)=stable Hom(Y,s[1])=0. Left multiplication by D on its tensor coordinate acts faithfully on kh⊗D even modulo projective factors: only the scalar projective has socle s, and its socle, the image of kh⊗D in C, acts by zero on Y. The map D→stable End(Y) is therefore an algebra isomorphism. The field-conditional scalar source and the explicit dimension-818 specialization are given in the companion quadratic coefficient construction.
