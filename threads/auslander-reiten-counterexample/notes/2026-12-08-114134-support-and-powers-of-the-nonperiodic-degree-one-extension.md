# The positive self-extension test on the thick category of the symmetric simple

Date: 2026-12-08T11:41:34+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent, without independent or owner check.

Let E be the fixed symmetric order of the [rank-two construction](2026-12-08-105133-a-central-socle-extension-and-a-two-dimensional-symmetric-counterexample.md) after extension to any field. Denote its scalar simple by S, its nonsplit self-extension by X and the class of the extension by x. We determine which objects built from S have only finitely many positive self-extensions, and which have none. Throughout a thick subcategory is closed under shifts, cones, finite sums and summands. All morphisms are stable unless a different category is indicated.

For any P in thick(S) the following are equivalent:

1. Hom(P,P[n]) vanishes for all sufficiently large n.
2. Some positive power of the central degree-two operation x² acts by zero on P.
3. P belongs to thick(X).

Outside this subcategory there is a nonzero self-map in every positive even degree. Inside it set H=k[δ]/δ²⊗Λ(u), |u|=−1, so that P is a perfect H-module. For nonzero P write its derived reduction modulo (δ,u) as a finite-dimensional graded vector space. Then the largest degree of a nonzero stable self-map is exactly the highest degree of this reduction minus its lowest. In particular the nonzero indecomposable self-orthogonal objects in thick(S) are precisely the shifts of the single two-dimensional module X.

## Support and the largest degree

By the [principal-parts theorem](2026-12-08-112025-laurent-principal-parts-and-the-periodic-quotient-of-the-symmetric-example.md), thick(S)=per(G), with G=k[x]⋉(k[x,x⁻¹]/k[x]). Inverting t=x² gives L=k[x,x⁻¹] and the perfect kernel of this functor is exactly thick(X). The even central element t acts naturally on every perfect P. Its image in the localized category is an isomorphism. If the image of P there is nonzero then none of the maps t^j_P:P→P[2j] for j≥1 is zero. Conversely on a compact killed by localization, some finite t-power acts by zero, by the telescope argument in the cited note. Finally the full kernel is equivalent to per(H) for a finite-dimensional dg algebra H supported in degrees 0 and −1. Thus all of its individual derived mapping complexes have finite-dimensional total cohomology. These facts prove all equivalences.

For the precise bound inside the kernel, H is graded-commutative and nonpositive, H⁰ is local and its augmentation ideal is nilpotent. For any nonzero perfect H-module W one has sup(W)=sup(W⊗ᴸ_H k). Indeed derived reduction is right t-exact, and for a nonzero top cohomology group the top edge of reduction is the ordinary quotient of that group by the degree-zero radical. This quotient is nonzero by Nakayama. Apply this to the perfect H-module W=RHom_H(P,P). Perfect base change to k identifies its reduction with the endomorphisms of P⊗ᴸ_H k. Over a field the last degree with nonzero self-maps is exactly the difference of the top and bottom degrees of a nonzero complex. If this difference is zero, P is a finite direct sum of copies of H in the same shift. For example choose a minimal semifree model over the augmented local dg algebra by splitting scalar contractible pairs. Its generators are exactly those of the derived reduction. When they lie in one degree, the nonpositive coefficient algebra allows no degree-one attaching term between them. This yields the claimed classification.

## Cones of the powers

Write K_n=cone(x^n:S→S[n])[−n] for n≥1. The n-fold splice of 0→S→R→S→0 over the quotient R=k[δ]/δ² represents x^n. Its middle part gives, up to the harmless choice of the cohomological indexing origin, n consecutive free copies of R joined by multiplication by δ. Inflation is derived fully faithful and identifies the spliced extension with x^n over E. Thus K_n in thick(X) is represented by the same finite complex of copies of X. Under per(H) this is the n-term complex of free H-modules with differential δ, in which the adjacent generators lie one degree apart. In particular its reduction to k has width n−1. It follows at once that its highest nonzero stable self-extension occurs in degree n−1, and there is no positive self-extension precisely when n=1.

These objects are indecomposable. Over R the degree-zero chain maps have coefficients a_i∈R on each term with equal scalar residues, since they commute with δ. Maps with zero scalar act nilpotently under composition. All nullhomotopic maps have zero scalar. The endomorphism ring over R is therefore local. Extending that finite free complex to H gives its dg endomorphisms over R tensored with Λ(u), since extension commutes with the finite matrix complex and its product. Projection back to the R endomorphism ring has square-zero kernel, so the degree-zero stable endomorphism ring over H is local as well. Each K_n is consequently represented by an indecomposable nonprojective ordinary module up to projective summands and suspension. The same E exhibits every finite highest self-extension degree. For n≥2 the top stable group has dimension one: over R the last endomorphism from one endpoint to the other can be any element of R and the boundaries are exactly (δ); multiplication by u lowers degree. For n=1 the top is End_st(X)=R.
