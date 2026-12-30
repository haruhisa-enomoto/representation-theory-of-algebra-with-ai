# Splitting off one lattice generator exponentiates a two-form

Date: 2026-12-16T20:08:34+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let E be an exterior algebra on finitely many letters over any commutative ring, x one further letter, and a=a₀+x b an exterior cubic, so a₀∈E³ and b∈E². Use the [two coordinates on lattice actions](2026-12-16-185832-the-tensor-product-of-rank-one-lattice-actions-explains-the-insertion-powers.md), in the periodic exterior multiplication convention. Suppress the even parameter u, or include u in a₀ and b. Write F=A(a₀), and on E take differential F∧−.

## 1. The whole crossing

With respect to E⊕xE, the complex with differential A(a)∧− is a cone. The differential on the two sides is F and −F, and the crossing E→xE induces on side homology, after dropping the x, exactly multiplication by

    1 − σ_b,             σ_b = exp(−b) = Σ_{j≥0} (−1)ʲ γ_j(b).             (1)

Indeed the complex is filtered isomorphic to multiplication by F+x(1−σ_b) via a triangular change of basis. Here the filtration is exterior degree. Write A(a)=F+x W, with W even in E. Process the monomials x b_J of x b one by one by the [single monomial tensor law](2026-12-16-185832-the-tensor-product-of-rank-one-lattice-actions-explains-the-insertion-powers.md#3-tensoring-by-one-monomial). The coefficient of x is updated by

    W ↦ W + (1−W) b_J ∏_{i∈J}(1−∂ᵢ F).

Here b_J includes its coefficient, J is its pair of letters, and ∂ᵢ is the corresponding exterior derivative. All terms from derivatives of x W at letters other than x are killed by the new x. Initially W=0. Consequently

    1−W = ∏_J (1− b_J ∏_{i∈J}(1−∂ᵢ F)).

Multiplication by ∂ᵢ F is homotopic to zero on the side complex, since it is the graded commutator of ∂ᵢ with multiplication by F. The other factors are chain maps of even parity. Omitting every derivative thus gives the homotopic map ∏_J(1−b_J)=σ_b. In detail W−(1−σ_b) is a sum of terms hᵢ ∂ᵢ F, where each hᵢ is even of exterior degree at least two. Put K=Σ hᵢ ∂ᵢ. The triangular map v+x w↦v+x(w+K v) from the cone using 1−σ_b to the one using W is a chain isomorphism since F K+K F=W−(1−σ_b). Its off-diagonal term raises exterior degree by at least two.

In particular the two-form b acts by multiplicative monodromy, with σ_{b+b′}=σ_b σ_{b′}. The operation on side homology is defined simultaneously for all b in this model. It records the entire crossing between the two sides, even if the cone has a collapsing exterior spectral sequence. It comes from the normalized lattice complex, without any choice of a surgery presentation. There is also a literal group action interpretation. For the classifying lattice with last generator dual to x, first take group cochains for the other generators on the rank-one system. Taking cochains in the last direction is a two-term cone with crossing given by the last generator minus the identity. We spell out the comparison next.

## 2. The generator on partial cochains

In the [Koszul model](2026-12-16-190818-the-periodic-lattice-normal-form-identifies-the-universal-coefficient-filtration.md) use g for this last generator. After taking derived invariants in the other directions one obtains, up to a shift, the complex

    E[g,g⁻¹] ⊕ x E[g,g⁻¹],           differential F + x(g−1+W).

Here is a direct justification. The resolution of the trivial module in the other variables is self-dual up to shift by the exterior volume pairing, so derived invariants can be calculated by derived coinvariants with that shift. The full module P has a finite cell filtration over the other group variables and the coefficient ring, with Laurent powers of g free. Thus one may set those other variables to 1 directly. Write the remaining exterior basis using contractions on the top word, as in the proof of the tensor law. This gives the displayed multiplier. All actions are by the commuting group variables. Alternatively the same result follows by the Koszul resolution of the other augmentation and contraction of its linear pairs.

In this cone multiplication by g−1+W is injective, and its cokernel is evaluation at g=1−W since the latter is a unit with scalar term one. The quotient on the second summand is a quasi-isomorphism up to shift onto the side complex with g acting by 1−W. In fact the kernel is the cone of an isomorphism after identifying the principal image with the source. Thus on its cohomology g acts by σ_b. There may be inversion if the last direction is read backwards. This also proves (1) for the actual restricted lattice action of the torus model.

## 3. Joint information that is invisible in separate cones

Use the [alternating square](2026-12-16-200719-the-first-higher-differential-counts-one-dimensional-bands-on-an-even-cycle.md#4-minimality-in-the-trace-example) with n=2p−1. Take x to be one of its edge letters. Then b=Σ_{i=1}^n q_i r_i for the n pairs at that edge, using their natural order. Split the indices into nonempty parts I,J and write b=b_I+b_J by this partition.

Over 𝔽_p the two side homologies H(E,F) and H(E,a₀) have the same total dimension, since deleting the whole edge yields a path. Compare on these spaces the families of endomorphisms

    1−σ_{b_S}   on H(E,F),               b_S∧−   on H(E,a₀),

for subsets S. The rank agrees for **every proper subset S**, including I and J. It is strictly larger on the left for the full set. Indeed the dimension of the cone homology over a field is twice the side dimension minus twice the rank of its crossing on homology. The rank comparison is exactly the deletion theorem and the nonzero higher differential at the full support.

For p=2 the σ's are commuting involutions by the exponential law. Then

    rank(1−σ_{b_I} σ_{b_J}⁻¹)
      = rank((1−σ_{b_I}) + (1−σ_{b_J}))
      > rank(b_I∧− + b_J∧−)

on the indicated side homologies. The equality follows by multiplying by σ_{b_J}. The rank increase is eight by the [incidence calculation](../../../results/auslander-reiten-counterexample/matrix_trace_cup_f2.md), whose cone dimensions differ by sixteen. Thus even on these actual extended cup complexes and their lattice monodromies there are no simultaneous linear identifications of the two sides carrying both individual full crossings to their leading counterparts. The separate collapses include collapse of the cone for **each proper subsum**.

This isolates the issue in [the two filtrations](2026-12-16-185301-the-two-filtrations-and-the-mod-two-cup-comparison.md) inside the exterior calculation itself. The conclusion about these monodromies does not assume a chain-level identification of a particular surgery hypercube with the lattice resolution.
