# The identity component and the trace of the regular adjoint

Date: 2026-12-01T17:32:30+09:00
Agent: Codex
Status: proved/agent. The indicated finite matrix calculations are verified-computationally. Independent audit and owner check are pending.

Let B have finite global dimension over k. Use a triangular retraction with split semisimple new diagonal, given by ordinary epimorphisms qᵢ:Zᵢ→Kᵢ with kernels Hᵢ as in [claim 26](../CLAIMS.md). Discard zero quotients when indexing the terms in the coevaluation. Finite left regular injective dimension imposes the following restrictions:

1. Each Kᵢ has endomorphism algebra k, and distinct indexed quotients have zero Hom between them.
2. RHom(Zᵢ,Kᵢ)=k in degree zero. For j≠i, precomposition Extʳ(Kⱼ,Kᵢ)→Extʳ(Zⱼ,Kᵢ) is zero in every degree.
3. The quotients can be ordered so that the integral matrix (χ(Zᵢ,Kⱼ)) is triangular with diagonal entries one. In particular their classes are linearly independent, and span a direct summand on the integral Grothendieck lattice.

These are conditions for the whole left resolution to terminate. In particular the comparison to a quotient can be surjective in every degree and still force that quotient to return.

## Removing one component of the coevaluation

The established [adjoint formula](2026-12-01-121133-a-nonsplit-section-with-nilpotent-euler-action-and-a-killed-object.md) expresses GY as the fiber of

    ν⁻¹Y → ⊕ⱼ Kⱼ ⊗ RHom(Zⱼ,Y).

For finite left dimension a common power of G must kill all sources, quotients and kernels, by eventual orthogonality to DN and the exact coefficient sequences. A shifted copy of K in GK therefore forces infinite left dimension. The right side is already infinite for this twist.

Set Y=Kᵢ=K and A=End(K). Choose splittings of the vector complexes into their cohomology. A functional on Extʳ(Zⱼ,K) selects a component g:ν⁻¹K→Kⱼ[−r]. Under Serre duality this component is the functional on Extʳ(Kⱼ,K) obtained by precomposition with qⱼ followed by the chosen functional. In particular if h:Kⱼ[−r]→K has nonzero image under precomposition, the functional can be chosen so the composite h g corresponds in DA to a functional nonzero at the identity of K. This follows from naturality of the Serre pairing. If one component of a map is a composite of another component, an elementary automorphism of the target makes the former zero, and its shifted target splits off the fiber.

Since qᵢ is epic, A embeds in Hom(Zᵢ,K) by precomposition. We may therefore choose degree-zero components of the coevaluation giving any basis of DA, completed by zero components. If dimₖA>1, choose e∈A whose action by postcomposition on DA is nonscalar. Such an element exists since this action is dual to regular multiplication and is faithful. A nonscalar linear map sends some vector λ outside its line. Choose the basis to contain both λ and eλ. The component eλ then factors through the component λ by the endomorphism e of K. Removing it gives K[−1] as a summand of GK. This argument includes decomposable K and division endomorphism rings larger than k.

It remains to consider A=k. The unique component belonging to the identity of K is nonzero in the one-dimensional space Hom(ν⁻¹K,K). Any nonzero extra component in degree zero of the same row is removable, since precomposition there has rank one. If a class survives precomposition for some (j,r)≠(i,0), the composite h g above is a nonzero scalar multiple of the identity component, so the latter is removable. In both cases K[−1] splits off GK. If instead Extʳ(Zᵢ,K) is nonzero for r>0 and the comparison there is zero, the [cokernel summand](2026-12-01-142549-cycles-of-quotient-modules-in-the-regular-resolution.md) gives K[−r−1]. This proves the first two restrictions, since precomposition on ordinary Hom with any epic qⱼ is injective.

For distinct rows, any nonzero Extʳ(Zⱼ,Kᵢ) now places a shifted Kⱼ in GKᵢ. A directed cycle would survive indefinitely. Ordering the resulting finite acyclic graph gives the asserted triangular pairing matrix. Its inverse is integral. The functionals χ(Zᵢ,−), followed by that inverse, thus split the map taking the standard basis vectors to the quotient classes.

## A trace test

Write kᵢ=[Kᵢ] and fᵢ=χ(Zᵢ,−). On classes G=ν⁻¹−Σ kᵢfᵢ. On any rational invariant subspace U containing all the quotient classes and killed by a power of G, nilpotence forces

    tr(ν⁻¹ | U) = Σ fᵢ(kᵢ) = number of nonzero indexed quotients.

Indeed a rank-one operator kᵢfᵢ on U has trace fᵢ(kᵢ). The count lies between zero and dim U by independence. The same argument can start from a previously corrected matrix G₀, counting just the additional nonzero rows. Take U to be the joint orbit span of the new quotients and the previously required classes under G₀ when those classes must still terminate. This span agrees with the span for the new matrix because their difference has image in the added quotient span.

For the [332-dimensional rational quartic product](2026-12-01-153205-a-quartic-base-and-a-growing-regular-resolution.md), keep the original two rows and add an arbitrary finite list of ordinary epimorphisms. The classes h,l,w of the two added simples and of the original nonsplit kernel must terminate. Their G₀-orbit span is exactly the eight-dimensional kernel of the defect projection π. Its restricted trace is zero. The induced matrix on the three-dimensional quotient has characteristic polynomial (t+1)(t²+9t+1). These statements follow from the [integral block calculation](2026-12-01-153344-the-number-of-coefficients-needed-on-the-quartic-product.md) and are checked in the [verifier](../../../results/gorenstein-symmetry-counterexample/quartic-transfer.md). On a rational invariant subspace of that quotient the trace is 0, −1, −9 or −10, since the two relatively prime irreducible factors each occur once. Thus on every possible U the unmodified trace is nonpositive. It cannot equal the number of additional nonzero quotients if that number is positive. With no such quotients the original orbit of L already has nonzero classes indefinitely.

Consequently both regular dimensions are infinite for every such finite extension of the fixed quartic construction, with no restrictions on the sizes, supports, module structures, or surjections of the additional rows. The conclusion concerns a split semisimple coefficient diagonal. A coefficient algebra with arrows uses a derived Hom over that algebra, in which the two components need no longer be independent direct summands.

## Canonical implications

For the split semisimple construction, termination requires a family of pairwise Hom-orthogonal k-bricks, a unit triangular Euler pairing, and the stated trace equality. The quartic product with its original rows admits no repair by adding further independent coefficient rows. The earlier numerical and finite-step examples illustrate how the necessary trace can fail even when an integral matrix is nilpotent.
