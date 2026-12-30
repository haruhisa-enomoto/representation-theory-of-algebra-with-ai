# Algebraic automorphism orbits in the regular tensor comparison

Date: 2026-12-02T00:12:47+09:00
Agent: Codex
Status: proved/agent. Independent audit and owner check pending.

Let R be a finite-dimensional algebra of finite global dimension over k. Work in its category D of perfect left complexes. Let F be a standard perfect tensor endofunctor, let L be its left adjoint, and put Cₙ=thick(FⁿR). Suppose that for some N, F induces isomorphisms on all graded maps from P to T whenever P∈C_N and T∈D. If the subsequent categories have the form

    C_(N+i) = gⁱ C_N      for all i≥0,

where g is induced by an element of an algebraic group acting algebraically on R by automorphisms, then C_N=C_(N+1). Thus a square-zero counterexample with finite left dimension cannot obtain its required strict sequence by repeatedly rescaling the coefficients of a finite list of perfect complexes, even if that finite list should generate a proper forward-invariant subcategory. Simultaneous shifts of generator complexes do not affect the statement. The argument works for any algebraic action by equivalences for which translating a fixed generator gives an algebraic family of perfect complexes with algebraic adjunction maps.

## The unit detects an object in an earlier category

Adjunction identifies the comparison on sources with invertibility of the counit LFP→P on C_N. Iteration gives LᵃFᵃP≅P there, via the iterated counit. The triangle identity for the adjunction Lᵃ⊣Fᵃ then makes its unit

    η_Z : Z → FᵃLᵃZ

an isomorphism at Z=FᵃP. Since the unit is natural and exact, the same holds on C_(N+a). Conversely, any Z at which the unit is invertible belongs to C_a, because Fᵃ of any object belongs there. Choose a positive a≥N. In particular all such Z belong to C_N.

Take a generator Y of C_N. For the family hY, h in the algebraic group, the locus where η_(hY) is invertible is Zariski open. Indeed use a fixed bounded complex of projectives for Y, twist its differential and module structure algebraically, and tensor with the fixed complexes representing Lᵃ and Fᵃ. The cone of the unit varies as a bounded complex of finite locally free k-spaces over the parameter scheme. Fiberwise acyclicity is open by the ranks of its finitely many differentials. For the twisting action this construction can alternatively use a projective bimodule model of the adjunction unit and tensor its cone with the family. It suffices that the derived tensors in question are perfect relative to the parameter, which follows by twisting the projective terms and by the fixed functors preserving perfect modules.

The open locus contains gⁱ for all i≥a, since then gⁱY belongs to C_(N+i)⊂C_(N+a). The negative powers of g are dense in the same Zariski closure as any tail of its positive powers. To see this, the descending closures of the positive tails stabilize by Noetherianity. Translation by g preserves the stabilized closed set with equality. Thus this set contains all the integral powers, and is the closure of those powers. The same argument applies to the negative tails. Consequently the open locus contains g⁻ᵐ for at least one m≥1, and g⁻ᵐY belongs to C_N by the unit test. Translating back gives Y∈gᵐC_N=C_(N+m). The intervening categories were decreasing and Y generates C_N, proving equality.

For an ordinary square-zero extension the [regular comparison and counit criterion](2026-12-01-231905-periodic-words-in-a-split-square-zero-coefficient.md#the-comparison-to-test) now also imply finite right regular dimension. On the [15-dimensional quantum Beilinson algebra](2026-12-02-001201-a-derived-quantum-weight-orbit-with-proper-forward-image.md) the subcategory on the weights 1,2,4,… does carry a fully faithful shift with strict image, but it has no classical generator. The unit argument additionally excludes every finitely generated replacement whose successive categories would still be translates under that scaling action.
