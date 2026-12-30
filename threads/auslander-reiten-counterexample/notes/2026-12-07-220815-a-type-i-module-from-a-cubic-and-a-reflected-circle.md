# A Type I module from a cubic and a reflected circle

Date: 2026-12-07T22:08:15+09:00
Agent: Codex
Status: proved/agent. Independent audit and owner check are outstanding.

Here “Type I” refers to the singular endomorphism pattern. The [fixed-vertex calculation](2026-12-07-222027-two-singular-endomorphism-algebras-on-the-reflected-circle-example.md) also gives a Type II module on the same algebra and excludes the ambient grading required in the older Type I convention.

The two moving points used to model the join of two circles already supply the input for a direct construction of a Type I Auslander–Reiten witness. At the join the marked object still has a nonzero cubic self-extension. Doubling the algebra by its linear dual at this stage gives the ensuing path-space construction a singular class of degree −2. Reflection on an ordinary circle supplies a class of degree 1 with the same sign character. Their product gives the degree −1 self-map of the witness.

## The construction

Let k be a field of characteristic zero and D the k-linear dual. For a bounded complex X of finite left modules over a finite-dimensional ordinary algebra R, write U = RHom_R(X,R), O_R(X) = RHom_R(X,X), and F_R(X) = U ⊗ᴸ_R X. Write S_R(X) for derived self-Hom in the bounded derived category modulo perfect complexes. It fits into the evaluation triangle F_R(X) → O_R(X) → S_R(X) → F_R(X)[1]. We use Hⁱ(C[j]) = Hⁱ⁺ʲ(C).

**Theorem.** Suppose U is bounded, F_R(X) = 0, and H*O_R(X) consists of the identity and a scalar class c in odd degree d ≥ 3. Suppose c is the value on X of η ∈ HHᵈ(R,R). These data give a finite-dimensional ordinary algebra A and a nonprojective finite A-module M satisfying

    Extⁱ_A(M, M ⊕ A) = 0 for i > 0,
    H* S_A(M) = k · 1 ⊕ k · ε,     |ε| = −1,   ε² = 0.

For d = 3 one may take A = (L ⊗ K) ⋊ C₂, where K is the four-dimensional Kronecker algebra and L is the one-extra-vertex realization of a cubic over R ⋉ DR. Thus dim A = 8(2 dim R + 1)². The 93-dimensional join algebra and its 13-dimensional module satisfy the hypotheses before deformation. For this input M can be taken to be the second syzygy of the bounded complex specified below.

### The dual in the trivial extension

Put E = R ⋉ DR and let h act by h(a,λ) = (a,−λ). Give Y = E ⊗ᴸ_R X the induced h-action, with X fixed. As R-complexes, Y ≃ X ⊕ DU. Indeed DR ⊗ᴸ_R X ≃ D RHom_R(X,R) by a finite-type projective resolution. In particular Y is bounded. Adjunction, including the action of h, gives

    O_E(Y) ≃ O_R(X) ⊕ D F_R(X).

The first summand is fixed and h negates the second. By hypothesis only the first has cohomology. On the other hand the symmetric trace on E is (a,λ) ↦ λ(1), which changes sign under h. Composing with the trace gives an equivariant isomorphism of right E-complexes

    RHom_E(Y,E) ≃ DY ⊗ sgn,

where sgn denotes the sign representation of C₂. The trace is an isomorphism here even for a nonperfect Y because it identifies E with DE as a bimodule, with the indicated character.

There is an h-invariant lift of η to HHᵈ(E,E) that acts on Y by the induced class c. For an explicit lift, start with a normalized cocycle f representing η. Use the symmetric pairing on E to encode an E-valued d-cochain by a scalar (d+1)-linear form. Give this form the value λ(f(a₁,…,a_d)) on (λ,a₁,…,a_d), extend by cyclic rotation with sign (−1)ᵈ, and give it value zero if the number of dual entries differs from one. For the resulting E-valued cochain the output on R-entries is f, one dual entry gives dual output, and two or more give zero. This proves h-invariance. The Hochschild coboundary of a cyclic scalar form is cyclic. Rotating the unique dual to the front then evaluates the coboundary as λ((δf)(a₁,…,a_{d+1})), which vanishes. The other components are zero by (DR)² = 0. To see the characteristic value, compare the bar resolutions for R and E by including R bar entries into E bar entries. As maps of E–R bimodules the restriction of the lifted class on E and E ⊗ᴸ_R η agree, since the cochains agree on all-R inputs. Tensoring with X gives the assertion. This cocycle lift also appears in the trivial-extension cohomology calculation of Cibils, Marcos, Redondo and Solotar. [Version 5, §5, proof of the direct-summand theorem](https://arxiv.org/abs/math/0102194v5) · Local TeX, lines 689–721

### The path of the odd class

Let Γ be the two-stage path algebra of the lifted class. Its underlying minimal A∞ algebra is E ⊕ Eθ with |θ| = 2−d, θ² = 0. Its additional operation on d entries of E is the lifted cocycle times θ. The involution fixes θ. Inflate Y along Γ → E. Before the path differential its marked bar cohomology consists of k[u] and c k[u], with |u| = d−1. The differential sends uʲ to j c uʲ⁻¹. This leaves O_Γ(Y) ≃ k with trivial action. The bar filtration converges for bounded Y. The regular-dual formula for the same extension identifies RHom_Γ(Y,Γ) equivariantly with RHom_E(Y,E)[d−2] inflated on the right. Its shift comes from the θ summand, whose generator is fixed. [Odd transgression and the regular-dual calculation](2026-12-06-101500-differentiation-and-singular-maps-after-an-odd-hochschild-transgression.md)

Consequently

    F_Γ(Y) ≃ (DY ⊗ᴸ_Γ Y)[d−2] ⊗ sgn
           ≃ D O_Γ(Y)[d−2] ⊗ sgn ≃ k[d−2] ⊗ sgn.

The evaluation into k is zero by degree. The identity survives and the other singular class α lies in degree 1−d, with sign character. In particular the cubic path on this doubled algebra has a nonzero singular class of degree −2 at once.

### The reflected sphere

Choose a finite category with classifying space Sᵈ⁻² and an involution acting by reflection, for example the face poset of the boundary of a (d−1)-simplex with two vertices interchanged. Let K be its category algebra and P the constant module k. The chains of composable nonidentity arrows give a finite projective resolution of P. Its self-Hom computes ordinary cochains on the sphere, with the natural involution. In the cubic case take just two objects with two parallel arrows. The nerve has two edges with the same endpoints, so it is a circle. Here P is k at each vertex and both arrows are the identity. Exchanging the arrows negates the orientation class z.

For a perfect P, external product identifies S on Y ⊗ P over Γ ⊗ K with S_Γ(Y) ⊗ O_K(P), compatibly with the two involutions and products on cohomology. Indeed both the ordinary self-Hom comparison and its finite-support term factor with O_K(P), and evaluation on the perfect factor is an isomorphism. In the skew group algebra for the diagonal involution, singular self-Hom of the equivariant object is the invariant part. One can see this on an equivariant projective resolution, or by separable induction and restriction: the two functors preserve perfects, and the averaging projector on the induced restriction splits off the given equivariant object. The resulting four lines have the following degrees and signs.

| Class | Degree | Sign |
|---|---:|:---:|
| 1 | 0 | + |
| α | 1−d | − |
| z | d−2 | − |
| αz | −1 | + |

Thus the invariants have just the two lines asserted in the theorem. Their multiplication is determined by the unit and the absence of a degree −2 invariant. The regular dual stays bounded: tensor the two bounded regular duals, then use the Frobenius extension from the tensor product to its skew group algebra (projection to the identity coefficient). Ordinary self-Hom is also scalar on taking invariants.

For general d, strictify the C₂-action and the algebra together by the functorial bar–cobar model of Γ, taking nonpositive truncation. The tensor product with K followed by the skew group construction is proper and connective. Scalar-vertex shortening embeds its bounded finite objects fully faithfully on both ordinary and singular Hom and preserves bounded regular duals. Take any syzygy of the embedded object sufficiently far to the left of its cohomology and beyond its regular Ext bound. Dimension shifting gives zero positive regular Ext. The evaluation triangle then identifies its positive self-Ext with its positive singular self-maps, which vanish. Its singular identity proves nonprojectivity. [Shortening and the syzygy argument](2026-12-06-185116-bivariant-homological-calculus-higher-path-fibrations-and-toy-model-derivations.md#21-scalar-vertex-shortening-preserves-bounded-regular-duals)

## Taking the reflection before the path

There is a one-step test. Suppose a bounded finite object Z over an ordinary finite algebra B has only the identity and a Hochschild value in odd degree d ≥ 3 as ordinary self-extensions. If RHom_B(Z,B) ≃ DZ[2−d] as right B-complexes, then a single path transgression already gives singular self-maps k in degrees 0 and −1. Indeed the ordinary calculation gives k, the regular-dual formula gives DZ, and thus the finite-support self-Hom is D O_Γ(Z) ≃ k. Its evaluation into k is zero. For a direct way to see this, restriction to the subalgebra k[θ]/(θ²) takes Γ to a free module, so it preserves perfects. The inflated nonzero Z restricts to a sum of shifts of the augmentation module. This module is nonperfect by its infinite free resolution with maps given by θ. Hence the identity of Z survives localization. A nonzero map k → k in the evaluation triangle would kill that identity. The remaining scalar line occurs in degree −1.

In the cubic construction one may form B = (E ⊗ K) ⋊ C₂ and Z = Y ⊗ P while c is still present. The Kronecker resolution of P has the projective at the sink, with sign character, mapping by the difference of the two arrows into the projective at the source. Dualizing gives RHom_K(P,K) ≃ DP[−1] ⊗ sgn: in the cokernel the two arrows become equal and the sink generator has sign character. The two sign twists in the regular duals of Y and P cancel. Projection to the identity coefficient identifies the skew-group regular dual with the tensor-product regular dual with its natural equivariance. Thus RHom_B(Z,B) ≃ DZ[−1]. On ordinary self-maps, taking invariants removes the circle orientation and keeps 1 and c. The lifted Hochschild cocycle on E extends to E ⊗ K by multiplying its K entries. An invariant cocycle g on this tensor product extends to the skew group by sending (b₁s₁,b₂s₂,b₃s₃) to g(b₁,s₁(b₂),(s₁s₂)(b₃))s₁s₂s₃. Restriction recovers its nonzero value on the mark. The test therefore applies directly to this ordinary cubic input.

## An ordinary module in the cubic case

One can perform the [ordinary one-vertex construction](2026-12-05-205146-removing-a-cubic-from-ordinary-and-singular-self-extensions.md#a-scalar-auxiliary-vertex-suffices-for-existence) over E before tensoring with the reflected circle. Concretely, embed E by left multiplication in I = Endₖ(E), put J = I/E, and lift the invariant cubic f̃ by the two-cochain β(a,b)(z) = −f̃(a,b,z). Its coboundary is left multiplication by f̃. Reducing β modulo E gives the ordinary square-zero extension E′ of E by J. Set

    L = [ E′   E  ]
        [ DE   k  ].

The upper crossing product sends a rank-one operator to its class in J and the reverse crossing product is zero. The corner actions factor through E. The involution on E acts on I by conjugation and on DE by duality, so the formulas give an action on L. The derived quotient at the scalar vertex has model Γ, with θ fixed since the kernel E of I → J has its original h-action. Restricting the inflated Y to L preserves ordinary and singular self-maps equivariantly. Thus one can use the ordinary algebra A = (L ⊗ K) ⋊ C₂ throughout the last step. Give Z = Y ⊗ P the diagonal action and inflate via L → E.

For the 93-dimensional input the known RHom_R(X,R) has cohomology only in degree one. Thus Y has cohomology in degrees −1 and 0, and RHom_E(Y,E) has upper bound 1. In the one-vertex construction, with q the scalar idempotent, RHom_L(Y,Lq) ≃ RHom_E(Y,E) and RHom_L(Y,Γ) ≃ RHom_E(Y,E)[1]. The triangle Lq ⊗ₖ qL → L → Γ consequently gives regular upper bound 1 over L. Tensoring with the Kronecker module of projective dimension one gives upper bound 2 over A. For a bounded-above finite-projective resolution P• → Z over A take

    M = coker(P⁻³ → P⁻²).

The resolution is acyclic in degrees ≤−2. Thus M[2] and Z agree in the singularity category and Extⁱ_A(M,A) = Hⁱ⁺² RHom_A(Z,A) = 0 for i > 0. This proves the asserted syzygy bound. Removing projective summands gives an indecomposable witness because the degree-zero singular endomorphism ring is k and positive regular Ext vanishes. The universal presentation here has dimension 279,752. The proof gives M by a projective resolution and does not compute its dimension.

## Canonical implications

An odd sphere class with bounded regular dual and vanishing finite-support self-maps suffices as input for an ordinary ARC module with the minimal Type I singular endomorphism algebra. The reflection supplies a construction from the positive-degree join itself, independent of the existence of a Type II witness. The [two-opposite-arrows construction](2026-12-07-203014-a-negative-circle-from-two-opposite-arrows.md) uses an ARC module as input and applies over any field admitting that input.
