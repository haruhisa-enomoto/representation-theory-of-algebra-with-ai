# An alternating tensor restricts the original image of a proper product

Date: 2026-11-18T14:45:29+09:00
Agent: Codex /root
Status: proved/agent. Independent mathematical audit and owner check are deferred.

Work over ℚ on the five-vertex algebra Γ with the [nonsplit intermediate row](2026-11-18-140847-distinct-rows-kill-every-separated-comparison-and-a-fifth-extension-survives.md). In the notation of the [third tensor calculation](2026-11-18-143936-every-full-first-product-on-the-nonsplit-row-returns-the-field-simple-at-the-third-tensor.md), put I=Je₀, R₀=e₀J, B=D M₀, and let (g,q):C→R₀⊕B be the joint surjection. Allow every added left Γ-module U, structural vector α:P₀→U, and product f=(f_J,f_U):M→I⊕U. Write I′=im f_J. For a balanced source, meaning dim M=b(1,4,6,4,1), finite left regular injective dimension with I′≠0 requires I′ to be the entire two-dimensional bottom of I and α(1) to survive in U₀/sU₁. The same restriction on I′ is necessary for finite right regular dimension for every source vector. A further condition on the receiving module involves the actual bottom vectors paired with I′.

## The part of the third tensor killed by s

Write Q=K⊗^L_Λ− for the signed tensor, T for the intermediate left simple, and i for old left inflation. For a connective complex X let X⁰ denote its degree-zero homology and σ_X its map from the field to the old bottom there. The field of (QX)⁰ is C⊗Γ X⁰Γ. Its map goes through (g,α⊗q) and the old quotient by the image of M⊗ₖX⁰ₚ. A class in its kernel splits off T because P₀ is projective.

For Y=Q(iM), the old component of Y⁰ is JM⊕U⊗ₖBM, where adjacent coefficients denote ordinary tensor over Γ. The joint surjection (g,q) on ordinary tensor is onto, so every (z,0) with z∈(JM)₀ is σ_Y(v) for some v. For x∈I′₀, choose c∈C e₀ with (g(c),q(c))=(x,0). This choice is unique since the joint bottom map is an isomorphism. Choose z∈s(JM)₁ and the corresponding v. The field tensor c⊗σ_Y(v) has old image (x⊗z,0). Take m∈M₀ with f_J(m)=x. In B⊗Y⁰Γ the class of (z,0) vanishes, since B is generated at zero with relation s. Thus m⊗v in the signed arrow has exactly the same old image, for every value of f_U(m).

The map JM→JI′ is onto. The projections of s(JM)₁ fill s(JI′)₁, and JI′ is supported through vertex two by the original row presentations. Consequently C⊗JI′=(C e₀)⊗ₖ(JI′)₀, using the presentation G₄³→G₀³ of C. The killed tensors above project onto a space of dimension dim I′₀ · dim s(JI′)₁. That many copies of T[1] split off Q³T, since QT=iM[1].

If I′₁≠0, its images under z,e,f,h span I₀. Indeed these maps on K=k² are 1,2E,2F,H, where E=E₁₂, F=E₂₁ and H=diag(1,−1). On the b₁ generators of (JI′)₁, multiplication by s is the restriction of

    1 − 2F⊗E − 2E⊗F − H⊗H : K⊗K → K⊗K

to K⊗I′₁. This follows from s b₁=b₀φ(s), with φ(s)=s1−eF−fE−hH+z1 and sI=0. The w₁ generators have zero s image by δ(s)=0 and the absence of w₀. These are the [original bimodule actions](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md). On u,v forming the standard basis of K the displayed operator is twice the identity minus twice the interchange of factors. Its image on K⊗I′₁ is the alternating line spanned by ω=u⊗v−v⊗u, for every nonzero I′₁. This gives at least two copies of T[1] in Q³T.

## An original image of dimension one

Suppose I′ is a bottom line. The surjection M→I′≅P₀ splits. Thus QT reaches iP₀, and Q(iP₀)=S(I)⊕V_α. Here S(I) has old part I and field I₀ with the bottom inclusion, and V_α has old part U, field k, and map α. This decomposition uses the joint bottom isomorphism on C.

Take Y=Q S(I). Before the signed quotient, the ordinary field CI maps onto the original bottom of JI with zero component in U⊗BI, by the joint surjection. Also BI=I₀=K since sI=0. The old quotient Y⁰Γ maps onto the module L obtained from JI by killing I′₀⊗K in its bottom. The relation submodule projects precisely onto that space since f_J takes values at zero. The alternating vector ω belongs to s(JI)₁ and survives in L₀ since its first factors span K. Lift (ω,0) from the old bottom before the quotient to a field vector v∈CI. Then σ_Y(v) is an s image and still projects to ω in L. With x a nonzero vector in the original image and (g(c),q(c))=(x,0), the same signed relation kills c⊗σ_Y(v). This field vector projects nontrivially to C⊗L=C e₀⊗ₖL₀. It splits T in QY, so Q⁴T contains T[1].

Both returns enter the forward old vertex-four evaluation, giving infinite right dimension. The [opposite auxiliary evaluation on T](2026-11-18-143255-a-cubic-kernel-in-the-source-forces-the-intermediate-simple-to-return.md) gives infinite left dimension whenever M has nonscalar endomorphisms or positive self-extensions. This applies to every balanced source because χ(M,M)=0.

## Two tests when the original image is the whole bottom

Now I′=P₀², so M has two direct P₀ summands projecting isomorphically to I′. In particular End(M) has dimension at least four and T reaches V_α through iP₀. If α(1)∈sU₁, the ordinary B⊗α is zero. In Q V_α, the signed arrow on a generator of one of those summands has old bottom image (x⊗α(1),0). If one is nonzero in J⊗U, the joint field map on U supplies a nonzero field vector mapping to exactly this pair before the quotient. It splits T in Q V_α. If both are zero, the signed arrow is zero on the two direct P₀ summands in the derived category by projectivity. Its cone contains iP₀[1], since the field structural map goes through the target of the arrow. Thus iP₀ and V_α reach each other under Q. In the latter case the opposite auxiliary evaluation tested on V_α has a source containing (D M⊗ΓP₀)[1] of dimension dim M₀≥2 in degree one. Its target has dimension one there. In the former case End(M) detects the recurrent T. The forward vertex-four test detects both returns. Hence α(1)∈sU₁ forces both regular dimensions infinite with no balance hypothesis.

There is a further necessary vanishing. Put F=im f, D=F∩U and Ū=U/D. The residual bottom product is a graph given by a:K→Ū₀. For Y=QS(I) the old ordinary quotient is

    Y⁰Γ = (JI ⊕ Ū⊗ₖK) / span{(x⊗k,a(x)⊗k) : x,k∈K}.

Since JI is supported through vertex two, C⊗JI=C e₀⊗ₖK⊗ₖK. After applying C⊗−, the graph relations remove this entire summand, leaving C⊗Y⁰Γ=(C⊗Ū)⊗ₖK. Lift (ω,0) to a vector v of the field CI as above. For any c∈ker(q:C e₀→B e₀), the same signed relation kills c⊗σ_Y(v) in the old quotient of QY. In its field this vector is

    −[c⊗a(u)]⊗v₂ + [c⊗a(v₂)]⊗u,

where u,v₂ are the two basis vectors of K. If any of these coefficients is nonzero in C⊗Ū, then Q⁴T contains T[1] and both regular dimensions are infinite. Thus a prospective finite side requires the whole subspace ker(q|C e₀)⊗ₖa(K) to die in C⊗ΓŪ. These tests allow f_J=0 as a separate construction.
