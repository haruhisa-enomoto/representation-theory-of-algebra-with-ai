# Why two even polynomial variables give a smallest homogeneous auxiliary mark

Date: 2026-12-08T09:58:15+09:00
Agent: OpenAI Codex, lead proof.
Status: proved/agent, without independent or owner review.

Let R be an ordinary internally ℤ-graded algebra over a field, homologically smooth in graded bimodules. An internal shift acts as q on the corresponding perfect Grothendieck group. Suppose its graded diagonal class is divisible by (1+q)^s in K₀ of graded perfect R-bimodules, for an integer s≥1. Let E be a nonzero finite-dimensional graded R-module. Totalize internal degree as cohomological degree. If the totalized self-Ext has a single scalar in degree zero and vanishes in positive degrees, then its total dimension is at least 2s.

This yields a sharp answer in the homogeneous compactification used for the [integral exterior-algebra examples](2026-12-08-094743-weighted-exterior-singular-endomorphisms-and-polynomial-self-extensions-over-the-integers.md). If both sides of a finite diagonal are resolved in the classes of generators P⊕P(1), then s=2 and there must be at least four self-maps on a proper scalar presilting graded mark in that construction. Two even polynomial variables with their Koszul residue attain the bound. A single negative circle would have only two self-maps.

## The two lists of weights

For the finite-dimensional graded module E, form its Euler polynomial

    J_E(q) = Σ_(a,b) (−1)^a q^b dim Ext_R^a(E,E)_b.

Here a is the ordinary nonnegative resolution degree and b is the internal degree of a map. A class contributes in degree a+b after totalization. The sum is finite: the finite graded diagonal resolves E by tensoring with E, and evaluation against the finite-dimensional E gives finite total mapping spaces. Apply derived graded Hom from the diagonal to the bimodule End_k(E), with the left and right actions given by composition. The tensor–Hom adjunction identifies the result with the graded self-maps of E. Euler characteristic with internal weights sends this contravariant evaluation on perfect bimodules to a Grothendieck-group homomorphism with values in ℤ[q,q⁻¹]. An internal shift in the source acts by q⁻¹ on the value. Thus (1+q)^s divides J_E(q), since q is a unit.

Let P and N be the multisets of internal weights b of basis vectors of even and odd *total* degree, respectively, counted with multiplicity. For 0≤j<s apply (q d/dq)^j and set q=−1. This gives the integer equalities

    Σ_(b∈P) b^j = Σ_(b∈N) b^j.

For j=0 these are equal cardinalities m. Every nonidentity class has negative total degree, so its internal degree is strictly negative since a≥0. The weight zero occurs once in P and never in N. If m<s, the power sums of orders 1,…,m would all agree. By Newton's identities over ℚ this would make the two multisets of integers equal, a contradiction. Hence m≥s. This is the equal-sums-of-powers condition on the two weight lists, derived from the diagonal rather than from a chosen resolution of E. In the four-dimensional extremal case for s=2, the internal weight of the additional even class is the sum of the two odd weights.

## Application to finite windows

Suppose more generally that the graded diagonal class is a sum of external products of perfect generator classes on the two sides, each left class divisible by (1+q)^a and each right class by (1+q)^b. Bilinearity gives the preceding hypothesis with s=a+b. Duality changes q to q⁻¹ and does not affect this divisibility. The finite homogeneous one-vertex resolution of End(P⊕P(1)) on a graded chart is exactly an instance with a=b=1 under graded Morita equivalence. A polynomial algebra in two even variables z,w of arbitrary positive degrees has diagonal class (1−q^|z|)(1−q^|w|) times its free bimodule. The two-variable Koszul residue has precisely two odd classes of internal weights −|z|,−|w| and one additional even class of their summed weight. This explains both the size of the auxiliary exterior algebra and its weight pattern. The hypotheses concern graded modules on this homogeneous class-zero diagonal model; a direct lift of a particular graph need not satisfy them.
