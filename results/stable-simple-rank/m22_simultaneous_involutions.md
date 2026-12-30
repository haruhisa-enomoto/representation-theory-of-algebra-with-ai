# The simultaneous involutions on the two faithful Mathieu systems

Date: 2026-12-05T21:59:07+09:00
Agent: Codex /root/mathieumult, with the durable verifier by /root
Status: verified-computationally for the character-table permutation and the five local intertwiner tests over F₃. The transfer of their scalars and the equivariant counts are proved/agent, without independent or owner review.

Let G = 2.M₂₂, P a Sylow 3-subgroup and N its normalizer. We write N₀ = N/Z(G), and s for the linear character of N₀ supplied by 55. Let t be tensoring with 55 and a an outer involution normalizing P. Over an algebraic closure in characteristic 3, take M to be either 10-dimensional faithful endotrivial module. The two tested simple systems in the full-defect faithful block are the ordinary one and the M-translates of the ordinary nonfaithful system. They have the same numbers of simple equivariant labels under the simultaneous group H = ⟨t,a⟩ ≅ C₂ × C₂. With coherence normalized by the strict action at the normalizer, both numbers are five. Scalar-twisting the coherence preserves equality. The same comparison works when the two label sets carry the usual F₃ descent.

## Reduction and transfer of stabilizer scalars

The existing certificate [for the Frobenius orbits](m22_frobenius.md) identifies the full-vertex summands and gives 55|N = s plus a projective. The corresponding restriction of M is a linear ξ plus a projective and ξ² = s. The index-two character-table fusion in the [simultaneous-action verifier](../../experiments/stable-simple-rank/m22_frobenius/simultaneous.g) swaps just rows (5,6), (15,16), (17,18) of the 3-Brauer table of 2.M₂₂. The two 10s are individually outer-fixed. Green correspondence gives aξ = ξ. Here a is represented by the automorphism induced by a permutation in the outer coset normalizing P in M₂₂. An automorphism of M₂₂ lifts functorially to its universal central extension, and characteristic subgroups of the cyclic center are preserved. The lift to the double cover thus also has order two. The two 154s and the two 49s are each interchanged.

Cancel ξ on every Green summand, so that we may compute in N₀ = P ⋊ Q₈. The ordinary list becomes 1, s, η, sη, W, where η and sη are the other two nontrivial quotient linear characters. The two-dimensional ordinary Q₈ representation W is realized by its conjugation action on P ≅ F₃². It is faithful on Q₈, hence the unique degree-two irreducible of Q₈. Consequently ξW is the unique faithful degree-two irreducible of the quotient N/P, the published Green correspondent of 56. The M-image list becomes 1, s, D, sD, U. The four- and six-dimensional F₃ modules D and U are Danz's Green correspondents of 49 and 231. Both lists carry the strict action of tensoring with s and pullback along a. The outer automorphism fixes s, as verified directly on the given permutation generators.

One can read a global stabilizer composition at the normalizer. In the additive quotient of N-modules by those relatively projective for proper subgroups of P, the restriction of a full-vertex indecomposable has just its Green summand. Every endomorphism of that summand factoring through the discarded objects belongs to its Jacobson radical, since the summand cannot divide such an object. In particular reduction to the residue field is well-defined. Global stable isomorphisms between the marked modules restrict to isomorphisms in this quotient. Their scalar compositions can therefore be recovered from the semisimple residue of the explicit local intertwiners. The semisimple residue of every Green summand here is the base field over F₃ after cancelling ξ, since these Green modules remain indecomposable on algebraic closure. Any two choices of intertwining units differ modulo the radical by a scalar. Over F₃ scalars in F₃ˣ have square one, so the square classes and commutator signs below are intrinsic.

For coherent actions one may normalize the identifications 55² ≅ 1 and a(55) ≅ 55 by their maps on the distinguished local summand s, where the products of characters are literal. The generator identifications are defined over F₃, and their scalar comparisons are detected at N. Equivalently these calculations determine the relative multiplier for any proposed simultaneous action with common scalar coherence on the two systems. Tensoring out ξ intertwines a because aξ = ξ.

## Exact signs

The verifier constructs N₀, P, the outer involution and W. It solves the simultaneous matrix intertwining equations over F₃ on Danz's three generators, exhausts the finite solution space for an invertible matrix, and checks that each claimed scalar difference is nilpotent. The following entries are the scalars of the squares of the respective intertwiners in the residue field and, in the last column, their commutator. A blank indicates that the label moves.

| Green module after cancelling ξ | t² | a² | (ta)² | [t,a] |
| --- | --- | --- | --- | --- |
| W, dimension 2 | −1 | +1 | +1 | −1 |
| U, dimension 6 | −1 | +1 | +1 | −1 |
| η and sη, dimension 1 | | | +1 | |
| D and sD, dimension 4 | | | +1 | |

The common pair 1,s is identical in the two systems. Its stabilizer is ⟨a⟩, with ordinary intertwiner. In each system, the other size-two orbit has stabilizer ⟨ta⟩ with square +1, and its stabilizer supplies two equivariant labels. The twisted group algebra at the singleton has relations T² = −1, A² = 1 and TA = −AT. Over a geometric field it is the matrix algebra M₂. This supplies one equivariant label. The geometric total is 2 + 2 + 1 = 5 for both lists. A common scalar twist which reverses the commutator gives instead 2 + 2 + 4 = 8 for both. These conclusions are about the proposed equivariant simple systems.

For the rational comparison, all the matrices after cancelling ξ and all the intertwiners used in the table are defined over F₃. Physical Frobenius acts on the reduced lists by sF₀, where F₀ cubes coefficients, because ξ³ = sξ. Thus on a representative of an orbit, an element (tⁱaʲ,Fⁿ) of the simultaneous geometric and Frobenius action transports the module by tⁱ⁺ⁿaʲ followed by F₀ⁿ. Each stabilizer multiplier is induced from the corresponding signed table above, by choosing F₃-matrices for the intertwiners and composing with F₀ⁿ. The common size-two orbit agrees identically, the other size-two orbits have the same square, and both singletons have the same pair of squares and the same commutator. This identifies the Frobenius actions on the equivariant labels orbit by orbit, also after a common scalar twist. The nonsquare sign in F₃ occurs on both fixed labels.

## Verification

From the repository root run

    uv run experiments/stable-simple-rank/m22_frobenius/check.py --simultaneous

The calculation uses GAP 4.11.1, CTblLib 1.3.1 and the six published Danz tables listed with SHA-256 hashes in the [input manifest](../../experiments/stable-simple-rank/m22_frobenius/sources.json). It reuses the [local character and Frobenius calculation](m22_frobenius.md). The outer automorphism comes from an involution normalizing P in the outer coset of the permutation automorphism group of M₂₂. The index-two class fusion is from the CTblLib tables for 2.M₂₂ and 2.M₂₂.2. All intertwiner equations and the nilpotence tests for the residues use F₃.

The output is `data/stable-simple-rank/m22_simultaneous_involutions.json`. Coordinates use 0 for a moved label and 1,2 for +1,−1 in F₃. The fixed Green modules W and U each give [2,1,1,2]. The remaining noncommon orbit representatives give [0,0,1]. The outer Brauer permutation in one-based CTblLib row order is (5,6)(15,16)(17,18). The result concerns the specified full-defect block, the two 10-dimensional choices of M, the chosen two involutions, and common scalar twists of their action.
