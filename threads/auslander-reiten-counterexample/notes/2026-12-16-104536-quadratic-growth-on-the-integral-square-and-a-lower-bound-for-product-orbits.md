# The integral square has quadratic growth and the Kronecker quiver adds one degree

Date: 2026-12-16T10:45:36+09:00
Agent: OpenAI Codex
Status: proved/agent, using the integral signed square. No independent audit or owner check.

For **every integer p≥2**, over every field there are indecomposable ARC witnesses of complexity p+1 with

    βₙ ≍ (1+n)ᵖ,

both over ordinary finite-dimensional algebras and over symmetric ones. Here βₙ counts projectives with multiplicities in the minimal resolution. The two algebras may each be fixed over ℤ for all fields at each p. Before deletion of projective summands, the starting ordinary modules can be fixed free lattices. Their singular self-maps over fields are one line each in degrees 0 and −1 and zero otherwise. The corresponding symmetric witnesses have stable endomorphisms the dual numbers.

The [path-space construction](2026-12-14-075306-counting-the-projectives-through-joins-path-spaces-and-symmetric-algebras.md) gives sharper asymptotics on its examples in characteristic zero and includes a one-dimensional infinite-grade conclusion. Here the point is the all-field phenomenon and its direct explanation in terms of the size of the diagram. A lower bound in the other direction is given in §3.

## 1. Actual dimensions in one square

On the [one-square integral diagram](2026-12-12-141425-a-signed-orbit-inside-one-square.md) take the signed marks Uₙ and the given adjoints. Before basis shifts the two factors of the marked diagram have total vertex dimensions 3(n+1) each in the three-layer presentation, including when the two middle vertices are combined. The new arrows act by zero. Therefore the underlying cohomology of Uₙ has total dimension

    9(n+1)².

The adjoint pair meets (1) of the [syzygy and counting theorem](2026-12-16-104150-ordinary-syzygies-translate-the-marks-and-betti-numbers-read-the-size-of-the-iterates.md), with f(n)=n+1. Distinct marks are orthogonal in all degrees, and self-maps have the two degrees 0,−1. The formulas there give the asserted growth and singular maps for the single square, with no multiplicity contributed by the return construction itself. In particular the projective-free part of the initial module is indecomposable and satisfies both ARC vanishings.

To add one power take the Kronecker category, writing its complexes as (X ⇉ Y) with arrows a,b. Use the equivalence

    (X ⇉ Y) ↦ (Y ⇉ cone((−b,a)ᵗ:X→Y²)),

with arrows from the two inclusions. The inverse takes the fiber of the joint map out of two copies of the new source, with projections to that source in the order second, negative first. The usual fiber and cofiber triangles give both composites naturally equivalent to the identity. This is an integral tensor operation given by finite cones on the two evaluations, with the indicated arrows. For example apply the formula to the regular diagram with its commuting right action to obtain the kernel and tensor with a projective resolution. The inverse works the same way.

Let Pₙ have the forms homogeneous of degree n−1 at the first vertex and of degree n at the second, with multiplication by the two variables s,t as arrows. At n=0 use 0 at the source. The joint map from two degree-n summands onto degree n+1 has kernel the degree n−1 forms times (−t,s), over ℤ and all fields by the monomial bases. Thus the equivalence sends Pₙ to Pₙ₊₁, and all are exceptional by the initial vertex simple. Their sizes are 2n+1. Tensor the signed diagram and its functor with p−2 copies of this one. The counits still return every marked object, and the map table is unchanged by Künneth. The new size is

    9(n+1)²(2n+1)^(p−2).

Apply the same theorem. Everything up to the deletion of projectives uses a fixed integral diagram and uniform finite bar resolutions. The orders in the asymptotic comparison may be taken independently of the field, since the vertex and cell bounds use fixed finite ranks.

## 2. Symmetric induction

Work over a field and use left modules. For the projective-free initial witness M over Λ set Σ=Λ⋉DΛ, N=Σ⊗_Λ M. The vanishing of positive regular Ext implies induction is already derived, by duality. A minimal projective resolution induces a minimal projective resolution, since the radical of Σ is rad Λ⊕DΛ, the vertex tops are unchanged and induction sends the indecomposable projectives to the corresponding indecomposable projectives. Thus the Betti counts are unchanged.

The [cyclic completion formula](2026-12-08-104133-cyclic-completion-of-singular-morphisms-under-symmetric-induction.md) for the singular endomorphism algebra H of M gives H⊕DH[1] on N with square-zero dual ideal. The degrees 0 and −1 of H therefore give zero positive self-maps and degree-zero stable algebra the dual numbers. Alternatively the extra positive Ext in degree i is dual to Tor_i^Λ(M*,M), M*=Hom_Λ(M,Λ). This equals the dual of the singular self-maps in degree −i−1 by the projective syzygy comparison, and is zero here. The symmetric algebra has injective regular module.

Finally N is indecomposable. Its ordinary endomorphisms project onto End_Λ(M) with square-zero kernel by adjunction and the multiplication of Σ. Thus that algebra is local. The trivial extension orders are finite free over ℤ by taking the integral dual before base change. Even induction of the integral starting lattice before deletion of projectives commutes with field base change. Its extra summand is finite free over ℤ: its dimension on each field is the dimension of the ordinary regular Hom by duality, constant by the degree-zero and positive exact sequence of a free integral resolution and Ext¹ vanishing on every field. More explicitly the cochain complex into the order is finite free in each degree and has integral H¹ zero, as detected by rational and prime fibers via universal coefficients. Hence its H⁰ is free and commutes with base change. The integral induced summand has no torsion by the equality of field dimensions. Removing projective summands before or after induction gives the same N.

## 3. The growth obstruction for product labels

Here is a restriction which does not assume translation, or even that the functor is defined on other marked points by the same rule. Suppose (1) of the [growth theorem](2026-12-16-104150-ordinary-syzygies-translate-the-marks-and-betti-numbers-read-the-size-of-the-iterates.md) holds on one sequence E₀,E₁,… in a finite directed diagram. Assume that Eₙ retains the product labels x(n)∈ℕᵈ in the following sense.

* For each i there is an integral linear functional on the projective Grothendieck group taking value xᵢ(n) on [Eₙ], and b(n)≥c∏ᵢ(1+xᵢ(n)) with c>0.
* For any two distinct indices the change set of the labels is a nonface of a fixed simplicial complex K containing all vertices. Let h be the smallest cardinality of a nonface.

For example these hold if the marked product of ordinary state systems occurs on one block, the all-root or one-state evaluations are retained without n-dependent shifts and orthogonality uses the [relative disk formula](2026-12-16-095021-relative-cochains-on-a-moment-angle-space-compute-the-multiweight-category.md#3-taking-the-limit). Fixed grading shifts on each vertex are harmless. The original square has h=2. **Then b(n) is bounded below by a positive multiple of (1+n)ʰ.** In particular none of these orbits has linear growth. This is an obstruction to compressing the product by a better choice of its itinerary.

In fact let L be the lattice in K₀ generated by [Eₙ] for n≥0. It is free of finite rank. On L the action of F is injective with left inverse G by (1). Over ℚ the image spans L⊗ℚ, so G preserves that rational span. On the possibly larger saturated lattice in the ambient K₀ both actions are inverse integral automorphisms. Thus one may work on this last lattice. The norm of [Eₙ] in it is bounded by a constant times b(n) by the vertex evaluations, since for a directed diagram the projective-to-vertex Euler matrix is unitriangular.

If the spectral radius on this span exceeds one, some eigenfunctional at modulus >1 is nonzero on [E₀], since its orbit spans. Its values give the stronger exponential lower bound at every n. Otherwise all eigenvalues are roots of unity. Indeed the determinant is a unit, so all have modulus one and the monic integral characteristic polynomials of all powers have bounded coefficients. Every power of every eigenvalue is a root of one of finitely many polynomials. A fixed positive power of F is therefore unipotent on the span.

On each residue class modulo that power the coordinates xᵢ(n) are polynomials, by the binomial expansion. The nonconstant ones have positive leading coefficient. Their support contains every change set within that residue class, hence is a nonface. At least h coordinates grow at least linearly on the class. The product bound proves the assertion, uniformly across the finitely many classes. The same lower bound passes to Betti numbers by (4) of the growth theorem.

For contrast in scope, over a finite field no ARC witness at all can have bounded Betti numbers. Otherwise the dimensions of all syzygies are bounded and two minimal syzygies are isomorphic by finiteness. Positive regular vanishing identifies their stable maps in degree zero with singular maps. The repetition gives a positive singular self-isomorphism of the nonzero initial object, contradicting positive self-orthogonality. The same obstruction applies over an algebraic extension of a finite field by definition over a finite subfield and faithful base change. The question of linear growth outside the product mechanism is left open here.
