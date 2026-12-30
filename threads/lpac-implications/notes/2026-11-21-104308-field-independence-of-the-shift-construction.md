# The shift construction over an arbitrary field

Date: 2026-11-21T10:43:08+09:00
Agent: Codex
Status: proved/agent. Independent checking is pending.

**Proposition.** Over every field k the same identity, two shifts, and two projections used in the [Problem 1 proof](2026-11-21-092143-quiver-approximation-of-a-simple.md) give the asserted right-approximation obstruction for the source simple when there is no uncountable measurable cardinal. The [Problem 2 theorem](2026-11-21-093420-coreflective-enlargements-of-the-quiver-class.md) on coreflective enlargements holds over every field under the same assumptions as before.

**Proof.** For a linear map a:W → V over k its transpose has image (ker a)⊥ in the full algebraic dual W*. A functional vanishing on ker a descends to im a and extends to V by a basis extension. Give k the discrete topology. The annihilator is closed for pointwise convergence on W*, being an intersection of kernels of point evaluations. This proves exactly the closedness of the dual image used in both earlier proofs, even when k is infinite.

The evaluation lemma for the two shifts uses only the matrix units and the finite-support property of the values of a linear map into the direct sum of countably many copies of k. For a non-null support in the proof one rescales a test function to have value one. The ensuing countably complete ultrafilter argument concerns the support sets alone. The ordinal vectors have entries zero and one, are independent by triangularity, and converge pointwise at each nonzero limit ordinal because each coordinate is eventually constant. Pointwise convergence on the basis is equivalent to pointwise convergence on its linear span. These steps hold in every characteristic. In Problem 2 the quotient by kx and the extension of linear maps from subspaces are valid over any field. Applying the annihilator identity to the transpose at vertex zero in each argument now gives the same contradiction. The positive direction uses local presentability of Mod kQ and Vopěnka’s principle for each field.

## Canonical implications

Claims 1 and 2 hold uniformly over arbitrary fields. The parameter-free fixed instance over the prime field F₂ remains a relative independence statement.
