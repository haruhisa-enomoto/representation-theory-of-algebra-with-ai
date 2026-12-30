# Twisting the dual bimodule forces one infinite regular side

Date: 2026-12-01T11:19:22+09:00
Agent: Codex
Status: proved/agent, with exact finite Cartan calculations over ℚ. The arguments have not been independently audited or owner-checked.

Let R be a finite-dimensional algebra over a field k and σ a unital k-algebra endomorphism. Give E=R its usual left action and the right action x·r=xσ(r). Put Y=DE, where D is k-duality, and let A=R⋉Y be the ordinary square-zero extension. On Y the right action is usual and the left action is twisted by σ. This construction prescribes the right regular injective dimension of A. It also identifies the complexes which can terminate the resolution on the left.

## The regular dimensions

**Proposition.** The right regular injective dimension of A is infinite for every nonautomorphism σ. If σ is an automorphism, A is Frobenius. If R is split basic and σ kills none of a complete set of primitive orthogonal idempotents, finite left regular injective dimension also forces σ to be an automorphism.

For the proof put F(X)=Y⊗ᴸ_R X on left modules and Q(X)=X⊗ᴸ_R Y on right modules. Use the internal grading of A supported in degrees zero and one. In the shifted dual DA these degrees contain E and DR respectively. The two evaluation cones are

    Cₗ = cone(Y⊗ᴸ_R E → DR),       Cᵣ = cone(E⊗ᴸ_R Y → DR).

The [projective-dimension formula of Minamoto and Yamaura](https://arxiv.org/abs/1710.01469) applied to the left module DA says that id(A_A) is finite precisely when the left module E and every FʲCₗ are perfect over R and the latter objects are zero for j large. Applied to the right module DA, it gives the same test for id(_A A) with E a right module and QʲCᵣ in place of FʲCₗ. Here perfect means represented by a bounded complex of finitely generated projectives. The formula allows an arbitrary finite-dimensional base R. [The two evaluation maps](2026-10-07-094556-square-zero-dual-regular-test.md#an-exact-test-for-the-raw-square-zero-algebra)

For a perfect left complex P, field duality identifies DF(P) with RHom_R(P,E). As an underlying left module E is R, so projective biduality gives F(P)=0 only for P=0. Under the finite right dimension hypothesis, apply this observation backwards from a zero term of the perfect orbit. It gives Cₗ=0. As E is free on the left there is no higher Tor in Y⊗ᴸ_R E. The linear isomorphism Y⊗_R E→DR sends y⊗x to the functional z↦y(xz). Evaluation at r sends y⊗x to y(xσ(r)). In these coordinates the evaluation is exactly Dσ. Consequently Cₗ=0 implies σ is bijective. Conversely, if σ is bijective the functional (r,f)↦f(1) on A pairs (r,f) with (s,g) by g(σ(r))+f(s). This is nondegenerate, so A is Frobenius.

For the left dimension, fix primitive idempotents eᵢ of a split basic R. If P is a perfect right complex, represent it by a bounded minimal projective complex. In DQ(P)=RHom_{Rᵒᵖ}(P,E), a summand eᵢR becomes the left projective Rσ(eᵢ). All matrices still have radical entries. Indeed σ maps rad R into rad R, since every radical element is nilpotent and R/rad R is a product of fields. A nonzero bounded minimal complex of projectives cannot be acyclic. We have proved the precise termination test

    Q(P)=0  ⇔  every projective in the minimal complex of P
               is supported on idempotents killed by σ.

If no vertex is killed, finite left dimension now gives Cᵣ=0 by the same backwards argument. The dual of the right evaluation is the homothety map R→RHom_{Rᵒᵖ}(E,E) given by left multiplication. Thus it is an isomorphism in all degrees, and E is perfect on the right. Restriction along σ on right modules is the derived functor −⊗ᴸ_R E, since E is free on the left. It preserves perfect complexes and induces the homothety map on graded endomorphisms of the generator R. By closing under shifts, triangles and summands in both variables, it is fully faithful on perfect complexes. The same holds for each of its powers.

Choose m so large that S=im σᵐ=im σᵐ⁺¹. Restriction of σᵐ to S is an automorphism and p=(σᵐ|_S)⁻¹σᵐ is a unital retraction onto S. This p is a right endomorphism of the restricted regular module R with action through σᵐ, since p(xs)=p(x)s for s∈S. Full faithfulness says that p is left multiplication by p(1)=1. Thus S=R, giving the proposition.

For any nonautomorphism, a counterexample in this family is now equivalent to right perfection of E together with a finite list Cᵣ,QCᵣ,…,QᵃCᵣ of perfect complexes, the last of which has a minimal model using only killed vertices. Over a split basic base of finite global dimension, the perfection conditions hold automatically. The finite list then consists entirely of calculations over the base.

## Which vertex maps can pass the graded Euler test?

Write Cᵢⱼ=dim eᵢReⱼ, and put Pᵢⱼ=1 if the image of σ(eⱼ) in R/rad R contains eᵢ, with all other entries zero. P has one 1 per row. In computing corner dimensions we may conjugate the entire family σ(eⱼ) to the indicated sums of eᵢ. In fact for two complete orthogonal families fⱼ,gⱼ congruent modulo rad R, the element ∑ fⱼgⱼ is a unit intertwining them. The corner matrices of E and Y are therefore CP and L=PᵗCᵗ.

The Hilbert matrix of the graded algebra A is C+tL. That of its shifted dual is Lᵗ+tCᵗ=CP+tCᵗ. For any finite minimal graded projective resolution, signed sums of its graded projectives give polynomial entries for the associated multiplicity matrix. Minimal graded covers remain minimal on forgetting the grading. When C is invertible this gives the following necessary conditions:

    finite id(_A A)  ⇒  (CP+tCᵗ)(C+tL)⁻¹ is polynomial,
    finite id(A_A)  ⇒  (C+tL)⁻¹(CP+tCᵗ) is polynomial.

Set X=C⁻¹L and n=rank C. Expand (1+tX)⁻¹ in powers of t. Since the image of X stabilizes by the nth power, the first polynomial condition is equivalent to (Cᵗ−CPX)Xⁿ=0. The second is equivalent to Xⁿ(C⁻¹Cᵗ−XP)=0, using stabilization of the kernels. Thus all vertex maps can be tested without classifying their possible arrow actions.

Over ℚ only the identity vertex map passes either test on Tang's 387-dimensional algebra, among 7⁷ maps, and on the 336-dimensional finitistic-dimension algebra, among 5⁵ maps. For the identity vertex map each primitive survives, so the proposition deals with all remaining arrow actions. In either family the two dimensions are precisely (0,0) for automorphisms and (∞,∞) otherwise. This classification concerns the doubled algebras of dimensions 774 and 672. Tang's original algebra has regular dimensions (10,10). [Exhaustive finite certificate](../../../results/gorenstein-symmetry-counterexample/endomorphism-twist-euler-tests.md) · [The original dimensions](2026-12-01-091753-regular-dimensions-under-a-normal-truncated-polynomial-parameter.md)

## Cancellation of classes over a hereditary base

Let R be hereditary and split basic. On bounded complexes of left modules F is the composite of the Serre functor DR⊗ᴸ_R− and restriction along σ, so it sends every nonzero object to a nonzero object. Its action on the Grothendieck group in the basis of the simples is L C⁻¹. Suppose this matrix has a zero power, say its hth. Every indecomposable in the bounded derived category of a hereditary algebra is a shift of an ordinary indecomposable. Its Grothendieck class is nonzero. Hence Fʰ of any nonzero indecomposable has at least two indecomposable summands. Iterating gives at least 2ᵐ summands after mh applications. The degree-zero endomorphism dimension grows without bound because distinct summand projections are linearly independent.

If id(_A A) were finite, the [regular comparison on long tensor powers](2026-11-18-113308-ordinary-quotients-of-long-tensor-powers-and-the-right-regular-resolution.md) applied to the opposite algebra would give Hom(FⁿW,V)≅Hom(Fⁿ⁺¹W,FV) for all V once n is sufficiently large, uniformly in W. Taking V=FⁿW makes those endomorphism dimensions eventually constant. This proves id(_A A)=∞ whenever L C⁻¹ is nilpotent in this hereditary case.

For instance, take the rational path algebra with one arrow a from 0 to 1, two arrows b,c from 1 to 2, and two arrows d,e from 0 to 2, with products written in traversal order. It has dimension ten. Send e₀,e₁,e₂ to e₀+e₁,e₂,0 respectively, send a to b and send the other arrows to zero. This defines a unital endomorphism, and the extension has dimension twenty. The left and right Euler matrices are both polynomial for this vertex map. On simple classes the matrix of F is

    (2  −1   −6)
    (4  −2  −11)
    (0   0    0).

Its first three powers have ranks 2,1,0. After three steps the Euler characteristic has cancelled, while each nonzero indecomposable has produced at least two summands. Thus both regular injective dimensions are infinite for every choice of compatible arrow images. [Exact matrices and replay](../../../results/gorenstein-symmetry-counterexample/endomorphism-twist-euler-tests.md)

## Canonical implications

A nonautomorphism supplies the infinite regular side independently of its action on arrows. Over a different split basic base one can design the finite side by forcing the right evaluation cone to reach projectives at killed vertices. Both characteristic-zero source algebras above exclude this entire construction.
