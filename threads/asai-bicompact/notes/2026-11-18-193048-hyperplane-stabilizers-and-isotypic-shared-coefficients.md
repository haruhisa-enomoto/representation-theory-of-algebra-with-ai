# Hyperplane stabilizers and isotypic shared coefficients

Date: 2026-11-18T19:30:48+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

**Theorem.** In the two scalar Hom tests, let B be the coefficient span of the incoming attachment kernel, T the coefficient quotient seen by the outgoing evaluation, and I the image of B in T. If I becomes a direct sum of copies of one simple module over the algebraic closure, finite detection holds over the starting field. This allows arbitrary multiplicity, Loewy lengths and representation types of the two coefficient actions. Together with the [two distinct simples theorem](2026-11-18-190546-injective-evaluation-on-a-semisimple-shared-coefficient.md#two-simple-summands-and-the-remaining-isotypic-indices), it gives finite detection for every geometrically semisimple shared image of length at most two.

Here finite detection means that the existence of a nonzero configuration of any source dimension annihilated by both Hom tests implies the existence of one of finite source dimension. The [scalar criterion](../CLAIMS.md#59-two-orthogonal-submodules-of-tensor-powers-test-full-asai) identifies this assertion for all coefficient pairs with the every-field conjecture. We prove the theorem by studying a single canonical upper label. The argument at this label also gives a restriction for shared images with several simple types.

## Proper quotients of an upper label

Work over an algebraically closed field. Suppose a cross-orthogonal scalar pair has no finite witness. Its finite-dimensional modules form a torsion pair with the given canonical lower and upper tests. Fix one positive-source canonical upper label C. Write N for its source, Λ for the action on T, and q:T⊗N↠Z for its old evaluation, with kernel Q. On the original coefficient E its kernel is the full inverse image under E⊗N↠T⊗N. Put

    Q_I = Q ∩ (I⊗N),      D = (I⊗N)/Q_I ⊂ Z,
    W = image of Q in (T/I)⊗N.

The central upper Y has source N and evaluation I⊗N↠D. Denote by A the algebra of endomorphisms of N preserving both Q_I and W after tensoring by the identity on the indicated coefficients. It acts on W and D by Λ-linear maps. For a∈A define

    δ(a)(w) = q((1⊗a)v),   where v∈Q lifts w∈W.

The result belongs to D since aw∈W, and is independent of v because a preserves Q_I. The kernel of δ consists of the source endomorphisms preserving Q, hence is k·1 by brickness of C. Moreover δ maps onto Hom_Λ(W,D). Indeed the Λ-submodules with intersection Q_I and projection W form an affine space of splittings under Hom_Λ(W,D). Its isomorphism class through Q is the orbit of A×, the units of A, with scalar stabilizer. The open orbit of C on the reduced representation variety pulls back to an open set of this affine family by taking local frames of the constant-dimensional quotients. Dimension therefore gives dim A−1=dim Hom_Λ(W,D), which proves surjectivity of the displayed linear map in every characteristic. [The affine family of lifts](2026-11-18-191600-the-affine-space-of-kernel-lifts-and-the-size-of-the-outgoing-action.md#an-affine-family-with-fixed-intersection-and-projection)

Suppose a∈A is nonzero and singular on N, and set N′=aN. The configuration on N′ with kernel (1⊗a)Q⊂T⊗N′ is a proper nonzero quotient of C. On E this follows by taking the full inverse image of its kernel, since a is onto N′. If the intersection of this projected kernel with I⊗N′ were contained in Q_I, the quotient would admit no map from an incoming test. Indeed its incoming maps are tested on the image of the incoming kernel in I tensored with the incoming source. Inclusion N′↪N would make any nonzero such map one to Y, contrary to the original cross orthogonality. The quotient would then be torsion-free. Every proper quotient of C is torsion by [relative simplicity of the canonical upper](2026-11-18-123026-sections-of-subspace-tests-and-multiplicity-one.md#relative-simples-and-ordinary-sections). Consequently there exists v∈Q with (1⊗a)v∈I⊗N′ outside Q_I. Its image w∈W satisfies

    aw=0,       0 ≠ δ(a)(w) ∈ aD.

For the last inclusion use q(I⊗N′)=aD. This conclusion uses neither semisimplicity of D nor a restriction on the number of old simple types.

## The largest multiplicity in the top of the projected kernel

Suppose W≠0. Every simple A-module occurs as a composition factor of the left A-module W. Otherwise a primitive idempotent e for a missing type annihilates W, by exactness of applying e. It is nonzero on N because A⊂End(N), and e≠1 since W≠0. Then 1−e is nonzero and singular on N but acts as the identity on W. This contradicts the proper quotient conclusion.

Write the old top W/(rad Λ)W as a sum of S_j⊗M_j, where the S_j are pairwise nonisomorphic simples and m_j=dim M_j (zero for absent types). Since A commutes with Λ, each M_j is an A-module. Every A-composition factor of W occurs in one of them. Indeed multiplication maps a direct sum of copies of the top onto each old radical layer, as A-modules, by using a vector-space basis for the corresponding radical power modulo its successor. Thus every simple left or right A-module has dimension at most m=max_j m_j. For right modules use vector-space duality with simple left modules.

Assume D is semisimple as a Λ-module. Write it as a sum of S_i⊗D_i, with A acting on the multiplicity spaces. At any i with D_i≠0 choose a simple right A-submodule of the dual D_i*, a nonzero functional ℓ in it, and d∈D_i with ℓ(d)=1. Put L=S_i⊗kd⊂D and s=dim(ℓA). The subalgebra A_ℓ={a∈A : ℓa∈kℓ} has codimension s−1. If a∈A_ℓ and δ(a) takes values in L, let λ satisfy ℓa=λℓ and put a′=a−λ1. Then δ(a′)=δ(a). The image a′D is disjoint from L since its type-i component lies in S_i⊗ker ℓ. Also a′ cannot be invertible on N. Its induced map on D_i is singular, whereas an inverse on N would be a polynomial in a′ and would induce an inverse on D_i. If a′≠0 the proper quotient conclusion gives a nonzero vector in δ(a′)(W)∩a′D. Hence a′=0. This proves

    δ(A_ℓ) ∩ Hom_Λ(W,L) = 0.

As ker δ=k·1⊂A_ℓ and δ is onto, the left-hand space δ(A_ℓ) has codimension s−1 in Hom_Λ(W,D). But dim Hom_Λ(W,L)=m_i. In particular

    m_i + 1 ≤ s ≤ max_j m_j       whenever D_i ≠ 0 and W ≠ 0.

Thus none of the types of largest multiplicity in the top of W occurs in D. If D contains all types of the top of W, then W=0. In that case Q=Q_I and every source endomorphism of Y preserves Q, so Y is itself a brick.

## Application to an isotypic shared image

For I=Sʳ, r≥2, suppose finite detection fails. We may use canonical tests and the common primitive corner on the geometric field. The [Kronecker restriction](2026-11-18-184844-consecutive-kronecker-modules-on-an-isotypic-shared-coefficient.md#restriction-to-the-shared-coefficient) gives one index for all labels. The incoming and outgoing central representations are sums of consecutive preprojectives P_t,P_(t−1) with t≥2, or of consecutive preinjectives I_t,I_(t+1) with t≥0. The corner has only one old simple type. Its true scalar labels may be chosen as whole restricted canonical summands, with the same central representations. [Canonical summands on the common corner](2026-11-18-191116-radical-operators-and-injective-outgoing-coefficients-at-a-kronecker-pair.md#canonical-labels-after-restriction)

On the preprojective branch each positive-source upper has a nonzero central sink D. The largest-multiplicity conclusion forces W=0 at each such label. Its entire attachment kernel on T is therefore Q_I. The central upper is a single P_(t−1) since it is a brick. Its source-generated subrepresentations have finitely many isomorphism classes. In fact all subrepresentations are sums of P₀,…,P_(t−1), with multiplicities bounded by the fixed dimension. The section on a source subspace N₀ of the original label has kernel on T exactly Q_I∩(I⊗N₀), lifted by full inverse image along E↠T. Thus isomorphic central sections give isomorphic sections of the original scalar label. Every positive-source upper has finitely many scalar section classes, which implies finite detection. [The preprojective subrepresentation list](2026-11-18-184844-consecutive-kronecker-modules-on-an-isotypic-shared-coefficient.md#the-loss-on-an-earlier-preprojective-summand) [Finite sections in the scalar tests](../CLAIMS.md#60-finite-section-classes-on-one-side-give-finite-witnesses-in-the-subspace-test)

Transposing the two scalar tests sends the preinjective pair I_t,I_(t+1) to the preprojective pair P_(t+2),P_(t+1). The same argument applies on that side. Initial tests may be arbitrary: passing to the canonical tests replaces I by a subquotient, still isotypic or zero. Zero and simple shared images already give finite detection. The assertion over the original field follows by [algebraic scalar extension and descent](../CLAIMS.md#5-algebraic-scalar-extension-preserves-bicompact-pairs-and-reflects-functorial-finiteness). The hypothesis concerns the shared module after extension to the algebraic closure.
