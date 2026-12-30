# Dimension-two symmetry from a graded Cartan matrix

Date: 2026-12-04T18:19:43+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

Let A be finite-dimensional basic over any field k. Use complete primitive idempotents e₁,…,eₛ. For a grading by a group H assume the idempotents have degree one (the identity in multiplicative notation), the Jacobson radical is homogeneous and the semisimple quotient is supported at the identity. In additive notation the identity is zero. Put

    Cᵢⱼ = Σ_h dimₖ(eᵢ A_h eⱼ) h  ∈ ℤH.

The use of vector-space dimensions permits arbitrary residue division algebras. Suppose id(_A A)<∞. Let G₀ be the integral matrix whose ith row records the class of the right injective D(Aeᵢ) in the indecomposable right projective basis [eⱼA].

**Theorem.** The following hypotheses each make G₀ nonsingular over ℚ.

1. The grading is by ℤʳ and the determinant of C is a nonzero Laurent polynomial. In this case G₀ is unimodular.
2. For some prime p there is a homomorphism H→P to a finite p-group and a finite-dimensional nonzero complex representation ρ of P such that the block matrix C(ρ) obtained by evaluating all entries is nonsingular. In this case det G₀ is prime to p. Here p can be chosen independently of the characteristic of k.

In either case a nonzero regular localization has highest cohomological degree at least two. In particular id(_A A)=2 implies id(A_A)=2. Every nonnegatively graded algebra whose degree-zero Cartan matrix is nonsingular satisfies the first condition. This includes all finite-dimensional algebras with semisimple degree-zero part, taken up to graded basic Morita equivalence. The Cartan matrix of the ungraded algebra can be singular.

**The resolution over the group ring.** Each right injective has a graded resolution by finitely many shifted primitive projectives. Indeed DA has its natural dual grading, and taking a homogeneous basis of each projective top over the corresponding degree-identity division algebra constructs graded covers which remain minimal on forgetting the grading. Since the ungraded projective dimensions are finite, the graded resolutions terminate. Record their alternating multiplicities, with the degree of each generator, in a matrix G over ℤH. Write * for transposing and replacing each h by h⁻¹. The Hilbert rows of a degree-h shift of eⱼA are obtained by multiplication by h on the left. Taking Hilbert rows of the resolutions gives

    G C = C*,          G(1)=G₀,

where the evaluation at 1 sends every group element to 1. This identity only uses exactness of the actual injective resolutions.

For ℤʳ let d=det C, g=det G, and let a bar denote inversion of the Laurent variables. Then gd=bar(d). Applying the bar and multiplying gives g bar(g)=1 by cancellation with the nonzero d. In particular g(1)²=1, without any need to cancel d(1). This proves the integral conclusion. For a nonnegative grading C(0) is the degree-zero Cartan matrix in raw vertex dimensions, so its nonsingularity suffices. In particular if A₀ is semisimple the constant matrix in basic form is diagonal with nonzero entries. The same argument applies with A₀ basic and nonsemisimple because rad A=(rad A₀)⊕A_{>0}.

For the second assertion replace the grading by its pushforward to P. In a unitary basis of ρ, C*(ρ) is the conjugate transpose of C(ρ). Thus the complex number z=det G(ρ) satisfies z times its complex conjugate equal to 1. Realize ρ over a number field: every complex representation of a finite group descends to the algebraic numbers by the decomposition of its regular representation in characteristic zero, and only finitely many matrix entries are needed. At every finite prime there is an invariant lattice, obtained by summing the finitely many group translates of a fixed lattice over the local discrete valuation ring. Consequently z is an algebraic integer. Its conjugate is also an algebraic integer, so z is a unit. These determinant statements are independent of the chosen basis.

Reduce an invariant lattice modulo any prime above p. The resulting representation of P has a filtration with trivial one-dimensional composition factors. For example, a central element of order p fixes a nonzero vector in every nonzero module in characteristic p; its fixed space is P-stable, so induction on |P| shows that every simple module is trivial. On the induced filtration of s copies of that lattice modulo the prime, G(ρ) acts on each successive s-dimensional quotient by G₀ reduced modulo p. Its determinant is nonzero because z is a unit. Hence det G₀ is nonzero modulo p. For a cyclic p-power grading one may use simply the scalar specialization at a root of unity of p-power order.

Finally the nonsingularity of G₀ puts the class of a projective generator in the rational span of the right injective classes. The [projective-generator criterion](2026-12-04-151440-gorenstein-symmetry-at-excess-one-and-nonsingular-cartan-matrix.md) excludes highest localization degree one over any field. When the left regular dimension is two, a nonzero localization can have only that degree, so symmetry follows. Passing to the opposite treats a finite right side.

The determinant conclusion transfers through a derived equivalence of finite-dimensional algebras since on perfect objects the derived tensor with the dual regular bimodule represents the intrinsic Serre pairing. With the finite left side this is an endofunctor on perfect objects, and its matrix on their Grothendieck group is G₀ up to transposing the row convention. A derived equivalence therefore preserves det G₀ and nonsingularity. The dimension-two conclusion also holds when the algebra acquires such a derived model after field extension. Regular injective dimensions do not change under field extension: a minimality-free proof uses pd of the dual regular module, scalar extension of a finite projective resolution in one direction, and faithful base change on Ext from that finite module to arbitrary finite targets in the other.

## The radical filtration

If the associated graded algebra for the radical filtration of A has either regular injective dimension at most two, then A also has two finite regular dimensions at most two. In fact the graded algebra has semisimple degree-zero part, and the preceding theorem gives both bounds there (at dimensions zero and one use the known symmetry in those dimensions). Both bounds pass to a filtered deformation. One way to see this is to filter each simple trivially and build a filtered projective resolution by lifting homogeneous generators of each associated graded syzygy. The lifts give strict filtered epimorphisms since the filtrations on finite modules are finite. The associated graded resolution is then projective. Filtering its Hom complex into A gives, in each degree, a finite filtration whose associated graded computes the graded Hom complex into gr A. For a cocycle, vanishing of all internal degrees of the corresponding Ext lets one remove its leading component by a boundary, and the finite filtration terminates. This proves the Ext bound for the original simples. It applies separately on both sides.

Thus in a dimension-two counterexample with finite left side, gr A has infinite right dimension, and its left dimension is at least three or infinite. On A itself every admissible ℤʳ-graded Cartan determinant must vanish identically, and every specialization in part 2 must be singular. None of these gradings is assumed to exist with a nonsingular specialization for a general algebra.
