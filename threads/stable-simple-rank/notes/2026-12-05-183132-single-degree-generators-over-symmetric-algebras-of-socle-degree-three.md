# Simple systems generated in a single degree over symmetric algebras of socle degree three

Date: 2026-12-05T18:31:32+09:00
Agent: Codex /root
Status: proved/agent, without independent or owner review.

Let A be a split basic standard graded symmetric algebra over an algebraically closed field, with n ordinary simples, equipped with a symmetrizing functional homogeneous of degree three. Standard graded means that A₀ is a product of copies of the field and A is generated over A₀ by A₁. Let X₁,…,Xₘ be pairwise orthogonal scalar stable bricks generating the stable module category by unshifted extensions, finite sums and summands. Suppose that for some common power of syzygy each member admits a graded projective-free representative generated in one internal degree. That degree may depend on the member. Then m and n have the same parity and m ≤ 3n−2. In particular m=1 whenever A is local. This applies to noncommutative as well as commutative symmetric algebras.

Syzygy is a triangle autoequivalence, so the shifted system still has the stated orthogonality and generation properties. Normalize the individual gradings to put every generator in degree zero. Each indecomposable projective has simple socle in degree three. The ideal A₃=soc A kills every projective-free module: if a simple projective socle acts nontrivially, a map from its indecomposable injective hull (the corresponding projective) taking that socle nontrivially is injective and splits. Thus our representatives have only degrees zero, one and two. Define m-by-n matrices T,L,S by the vertex dimension vectors in these respective degrees, with row i recording Xᵢ.

By [realization of simple systems](2026-12-05-163727-realizing-simple-minded-systems-by-stable-equivalences-of-morita-type.md) we can apply the [graded projective-map identities](2026-12-05-150452-graded-projective-maps-cartan-signatures-and-simple-counts.md) to this system. Here there are no isolated stable vertices from selfinjective blocks with nodes, since each vertex projective has Loewy length four. Write Pᵢⱼ(z) for the Hilbert polynomial of the subspace of maps Xᵢ→Xⱼ that factor through projectives. Negative-degree maps vanish. A degree-zero composite through projectives vanishes as well: all components of maps from a projective-free module to an indecomposable projective land in the radical, while maps from the regular module to Xⱼ have minimum degree zero. In degree two a homomorphism is an arbitrary vertexwise map on the top with values in degree two of Xⱼ. This degree lies in the socle, so no further compatibility is required. Every such map factors through projectives, since the graded stable Hom vanishes in degree two even when i=j, as the stable endomorphism space is spanned by the degree-zero identity. Consequently [z²]P=T Sᵗ. The projective trace pairing gives P(z)=z³P(z⁻¹)ᵗ, hence

    P(z) = z S Tᵗ + z² T Sᵗ.

Let C be the degree-one coefficient matrix of the graded Cartan polynomial C_A(z)=I+zC+z²Cᵗ+z³I, using projectives as sources in its rows. The unimodular matrix H over ℤ[z,z⁻¹] of graded maps through projectives has block form

    H = [ C_A(z)                     Tᵗ+zLᵗ+z²Sᵗ ]
        [ z³T+z²L+zS                 P(z)       ].

Put U=[T L S], an m-by-3n matrix. All lower columns are in the image of U, so invertibility over ℚ(z) implies rank U=m and m≤3n. Taking determinants in H(z)=z³H(z⁻¹)ᵗ shows that its Laurent-unit determinant ±zᵃ satisfies 2a=3(n+m). Thus n+m is even.

Suppose m=3n. Factor H=diag(I,U) H′ diag(I,Uᵗ), where all four rows and columns of H′ have block size n:

    H′ = [ C_A(z)   I     zI    z²I ]
         [ z³I      0      0    z²I ]
         [ z²I      0      0     0  ]
         [ zI       zI     0     0  ].

The bottom 3-by-3 block of −(H′)⁻¹ is

    [  0       z⁻²I                −z⁻¹I ]
    [ z⁻¹I     z⁻²C+z⁻¹Cᵗ          z⁻²I ]
    [−z⁻²I     z⁻¹I                 0   ].

This follows by solving H′w=v: the third block equation fixes w₁, the fourth fixes w₂, the second fixes w₄ and the first fixes w₃. Conjugating this bottom matrix on the left by U⁻ᵗ and on the right by U⁻¹ uses constant matrices. In particular D=−z³(H⁻¹)ₓₓ has entries supported in degrees one and two. But the graded injective-hull identity in the projective-map note gives its j-th column as z³(eⱼ+m(ΣXⱼ)), with m(ΣXⱼ) coefficientwise nonnegative: it records the graded multiplicities of the successive top layers transported from the partner. The diagonal coefficient of z³ is at least one in every column. This contradiction, together with parity, gives m≤3n−2.

## A degree-one obstruction to a stable brick

For a local A as above write e=dim A₁, and let X,Y be graded projective-free modules generated in degree zero with Hilbert triples (t,u,s) and (t′,u′,s′). A degree-one map is specified by maps X₀→Y₁ and X₁→Y₂. Commutation with a basis of A₁ on X₀ imposes at most e t s′ linear equations, and all other equations on positive degrees have zero target. Thus its ordinary Hom space in degree one has dimension at least t u′+u s′−e t s′. A projective-factor map in degree one is a sum of composites of a degree-one map X→A with a degree-zero map A→Y. Indeed the minimum degrees are one and zero, respectively. Graded Frobenius duality identifies the first space with the dual of X₂; the second is Y₀. Their composites span a space of dimension at most s t′. In particular

    dim stable End¹(X) ≥ u(t+s) − (e+1)ts,

where the superscript is the internal degree of a module endomorphism. Stable bricks must have right side at most zero.

The commutative local symmetric algebra and rigid module in the Böhmler–Marczinzik calculation are defined over F₂ and have e=14 and (t,u,s)=(2,25,4); see [arXiv:2608.09701v1](https://arxiv.org/abs/2608.09701v1), the displayed degree-one generators, graded presentation and Loewy layers. The inequality gives at least 30 degree-one stable endomorphisms, hence total stable endomorphism dimension at least 31. The cited vanishing of Ext¹ and Ext² makes X and Σ²X orthogonal in both directions by symmetric stable Serre duality. The module’s ordinary dimension 31 is already 1 modulo the algebra dimension 30, so its class generates the stable Grothendieck group. The degree-one calculation excludes it as a stable brick despite these two properties. The [syzygy-orbit calculation](../../auslander-questions/notes/2026-09-12-074115-betti-growth-excludes-the-commutative-rigid-syzygy-orbit.md) supplies a different obstruction involving the first syzygy.

For arbitrary stable simple systems Claim 13 gives gradability. The additional generation-in-one-degree assertion for a common syzygy of all the representatives remains open in general. A Koszul syzygy for the radical filtration controls the resolution of the associated graded module; it does not by itself give the stated grading on a representative of the original module.
