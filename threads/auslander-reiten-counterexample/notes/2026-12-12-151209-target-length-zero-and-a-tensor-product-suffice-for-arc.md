# The target of length zero suffices and the square can be a tensor product

Date: 2026-12-12T15:12:09+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

There is a route to the finite-field ARC counterexample with **no puncture, cubic self-extension or face calculation**. In the derivation of the sign it uses the tensor product of two diagrams, one path s of degree zero and a four-term complex. The price is one extra matrix equation on the second diagram. It gives exactly the direction of vanishing needed in the proof.

The essential simplification in computing the maps is independent of this choice. Prove first that insertion cancels the extra coordinates in the ordinary derivative on pairs of inserted modules. **This also deletes any common initial segment in the calculation on the marks.** Only one variable length is left. We give this argument also for the [original commutator](2026-12-12-111932-one-commutator-compares-the-lengths-over-every-field.md), so it applies to the [single punctured square](2026-12-12-141425-a-signed-orbit-inside-one-square.md) as well.

Write X_x → X_y for maps with source length x and target length y. In the square-zero argument for ARC one needs vanishing for x > y only. This condition does not require a left adjoint to kill X₀. The counit on the successive images is still needed.

## 1. A modification of the comparison

Use the matrices of the [commutator comparison](2026-12-12-111932-one-commutator-compares-the-lengths-over-every-field.md#the-presentation) with j = 1 ⊕ J. We recall the notation. There are vertices E,B and a matrix W = (r,b;c,d) on E ⊕ B with inverse entries denoted by bars. On E ⊕ B ⊕ B use root inclusion p and projection p*, state inclusions i₁,i₂ and projections π₁,π₂. Put C = W₂ W₁ where each copy acts on E and the indicated B. The extra letters are Z:E → B, m:B → E and P:B → B. Set

    dP − P d = Z b − c m,      V = Z r + P c,       w = r m + b P,
    R(e,u,v) = (r(e+m u) + b v − w u, c(e+m u) + d v, u),
    D = C + C p m π₁ C + i₁ V p*,
    K = 1 + m c,               γ = K(1 + b̄ V) − m V.

In the first line only the first equality is imposed, with d the state entry of W. The old comparison is j R = D j. For the new one adjoin an endomorphism s of E, an endomorphism L of B and one matrix equation

    L − d̄ L d = c̄ s b.                                                   (1)

Use the following expressions.

    N = r̄ s r + b̄ L c,          a = r̄ s b + b̄ L d,
    n = (1−N)⁻¹ a,             h = γ⁻¹ K (1−N),
    R₁ = R (1 + p n π₂),      D₁ = D (1 + p(h−1)p*).

Take W,J,K,γ,1−s,1−N invertible. The one remaining equation is

    j R₁ = D₁ j.                                                          (2)

The marks are the old ones with s,L zero. At length x the root is a line, W is a cycle of length x+1 through the root and the x states, and Z,m,P are zero. The comparison j is the permutation from the alternating reading of the two state lists to the consecutive one, fixing the root.

Use free degree −1 letters for the equations, with (2) in the form R₁⁻¹ j⁻¹ D₁ j − 1. The inverse of R is

    R⁻¹(e,u,v) = (r̄(e+w v) + b̄ u − m v, v, c̄(e+w v) + d̄ u),

and the added factor of R₁ inverts by changing the plus to minus. Throughout, a matrix inverse uses the [four free blocks](2026-12-12-133009-a-finite-field-arc-construction-using-only-words-derivatives-and-finite-cones.md#1-free-letters-for-the-length-calculation). The resulting dg presentation will be denoted by V₁. The letter s is closed and is an actual arrow at the root, with value zero on the marks.

## 2. Deletion and the derivative

First use strict inverses. The point of the factors in (2) is that both root equations factor on the same side. In fact

    a c̄ = r̄ s − N r̄

by the two entries b c̄ = 1−r r̄ and d c̄ = −c r̄. Hence p* R₁⁻¹ p = (1−N)⁻¹ r̄ (1−s). The old root row p* D⁻¹ = γ⁻¹(K p* C⁻¹ − m π₁) gives p* D₁⁻¹ p = (1−N)⁻¹ r̄². Here D is invertible by the Schur complement γ of C⁻¹D. Thus (2) gives

    r (1−r K h) = 0,                  r̄ (1−s−r̄) = 0.                    (3)

For insertion use the [old formulas](2026-12-12-111932-one-commutator-compares-the-lengths-over-every-field.md#adding-a-delay) at g = 1. With B′ = B ⊕ E let i,τ be the inclusions and π,ρ the projections. The extra formulas are just

    s′ = s,                      L′ = i L π + τ s ρ.                    (4)

Indeed with U₊ = (d,b)ᵗ, U₋ = (d̄,c̄), c₊ = (c,r)ᵗ and c₋ = (b̄,r̄) the new blocks are

    W′ = (0,ρ;c₊,U₊π),             W′⁻¹ = (0,c₋;τ,i U₋).

The residual in (1) becomes i times the old residual times π. Also N′ = N, a′ = a π, n′ = n π and h′ = h. The old change of coordinates T_R fixes the root and the old second state projection, and T_C fixes the root and its projection. Consequently they take R₁′ and D₁′ to the old R₁ and D₁ with two final delays appended. In particular the normalized residual of (2) again transforms by the old block inclusion and conjugation. This works before imposing either matrix equation in the state variables.

Conversely invert the two factors in parentheses in (3). On inserted modules they are 1 and 1−s. On the resulting ordinary presentation we have r = r̄ = 0. Write such a module with primes. Split off the image of c̄′ using b′. This is the displayed form of W′ with old state ker b′. Equation (1) now forces (4) and the old equation. For the other state letters the [frame calculation](2026-12-12-111932-one-commutator-compares-the-lengths-over-every-field.md#deleting-a-delay-on-arbitrary-ordinary-full-modules) gives the old letters and two remaining errors

    α = m′τ,                        β = w′c′.

The entries at the root of powers 2 and −2 of R′ are −β and −α respectively, and those of D′ are zero. These assertions still hold with the subscript 1. For the square of R₁′ its root row and column are unchanged since r′ = 0. For the inverse square the first inverse column is unchanged since n′τ = 0. The extra term on applying the inverse a second time vanishes because the second state of R′⁻²p is τ w′τ. For D₁′ and D₁′⁻¹ the extra factors just scale the input or the output at the root of the second power, since the first root entries vanish. Thus (2) gives α = β = 0. All six initial inverses descend. In the retimed frames j′ then fixes both delays and their covectors by the first two inverse columns and forward rows at the root. This recovers precisely the original comparison (2).

For use on arbitrary ordinary endpoint pairs, the relative derivative has the same [disk reduction](2026-12-12-111932-one-commutator-compares-the-lengths-over-every-field.md#the-same-four-root-entries-split-the-relative-complex). First match the s entries. At fixed W′ the new L′ entries outside i(−)π pair by identity, since the feedback d̄′ L′ d′ belongs to that block. Match the old L entries there. Use the old gauge and state eliminations. The first two root rows now have pivots, up to signs,

    δr′,               (1−N_Y)⁻¹ δr̄′ (1−s_X),

where Y,X index the two endpoints. This follows by differentiating (3) with r′ = r̄′ = 0, retaining the left multiplier from the inverse row. With these variations zero the next two rows pivot on β,α by the second-power calculation. These computations hold for rectangular variations by using triangular matrices for each varying entry. The bulk pivot is unchanged, since the only fact about the gates used there is that the retimed gates have two appended delays. Its correction drops every surviving delay index toward the old block. The root-row basis changes in the normalized comparison likewise use only the two appended delays. These are elementary and single-side operations on the formal ordinary pair.

All these operations give the ordinary identities and the ordinary derivative test for the dg substitution. To make it on the free letters first extend (4) and the old formulas to the inverse entries. For each relation symbol use the displayed inclusion of the residual and add primitives of the inverse identities used in the calculation. Use the [free inverse substitution rule](2026-12-12-133009-a-finite-field-arc-construction-using-only-words-derivatives-and-finite-cones.md#2-the-two-ordinary-calculations-for-insertion) for the other blocks and the added inverses of (3). The primitive corrections vanish on eliminating the inverse rows in the derivative calculation. The ordinary reconstruction used only identities on the indicated summands, so also applies to vertex projectives with idempotents split.
## 3. Only target length zero

Compute derived maps by the vertex and letter resolution. By §2, for x,y positive the map complex at x,y is equivalent to that at x−1,y−1. Indeed restricting the two ordinary modules uses exactly the cochain comparison just reduced by disks. This comparison preserves the s component. We only need the following two cases.

* At x = y = 0 the comparison reduces to r = r²(1−s) at r = 1, s = 0. Its derivative is a unit on δr. There is the scalar identity in degree zero and one degree-one class detected by δs.
* Let x > 0, y = 0. Use z for the delay variable. Modulo state basis changes a variation of W is an arbitrary polynomial t of degrees 0 through x, since only its root row remains. The comparison likewise reads the positions of a root row as powers from 0 through 2x. At the target there are no state rows of J, Z, P or L to vary. The W part gives

      t(z²) − (1+zˣ)t(z).

  This follows by differentiating resampling minus concatenation of the transfer series, or just by reading the root row against the ordered states. For m the alternating root correction cancels since w = m on these variations. In the cascade m reads the just-updated first state. Thus its x entries give degrees 0 through x−1. Finally δN = 0, δh = 0 and δn = δs b_X. The added term in R₁ reads the last position of the second alternating register, giving exactly z^(2x). All signs on whole columns are immaterial.

  After removing the m rows, t = zʲ for 0 ≤ j < x has highest remaining degree x+j with coefficient −1. The column for j = x duplicates j = 0. The sole remaining row is 2x, filled by δs. The duplicated columns give exactly the nonzero root gauge, so the cohomology vanishes.

We have proved that V₁ gives circles with no maps in any degree from a longer mark to a shorter one. No vanishing in the other direction is being used. In fact the s direction by itself gives a degree-one class at source zero and positive target. In that case δn = δN = 0, and s vanishes on both marks so its variation cannot come from gauge.

**The same shortcut for the original full diagram.** Denote it by A, keeping the root relation η with differential g−1. Eliminate g against this relation. The original four pivots allow the same simultaneous deletion. In the second case above just omit the s column. The cokernel in degree two is detected by the missing row 2x. With source zero and target y > 0 there is only δZ besides the gate. The cascade insertion i₁ δZ at the first register positions gives degrees y+1 through 2y. Now t = zʲ for 0 < j ≤ y has lowest degree j with coefficient −1 in t(z²) − (1+zʸ)t(z), and the endpoints duplicate. The missing row is 0. At unequal indices the variation of g in the common version gives ±(z^(2x)−z^(2y)), filling the missing row in either direction. Equivalently, after restoring g and η the inclusion of the η slot gives the whole degree-two cohomology. This persists under insertion since η is fixed and no other image uses it. At equality only the identity survives. This proves the full table without the general rectangular calculations.

## 4. The tensor product and the sign

Take the product A ⊗ V₁, using the [free interchange presentation](2026-12-12-133009-a-finite-field-arc-construction-using-only-words-derivatives-and-finite-cones.md#3-the-punctured-square-and-its-derivative) with **all** mixed letters. At the common length i take the exterior product Yᵢ of the two marks. On longer to shorter marks its cochains are acyclic, and on equal marks they have just degrees 0 and 1. At the joint root the derivative of the arrow s detects degree one.

Use the horizontal A diagram at the vertical root. For its inputs X,Y write

    H = RHom_A(X,Y),     Hᵛ = D RHom_A(Y,X),     U = Homₖ(X_E,Y_E).

Here D on complexes is linear duality and E is the horizontal root. Use the vertex and symbol cochains, the projection e:H → U to the root and the inclusion b:U → H of the η slot, of degree two. The reversed transposes are eᵛ,bᵛ using the trace pairing. Raising degrees by j is denoted by ⟨j⟩. Use only

    T = Hᵛ⟨1⟩  →  H⟨−2⟩  →  Hᵛ⟨−1⟩  →  U⟨−2⟩,                           (5)
           b bᵛ          eᵛ e           bᵛ

with the indicated successive maps of total degree one. Consecutive products vanish since e b = 0. At inequality the first and last arrows are isomorphisms on the cohomology of their terms. At equality the middle arrow is an isomorphism and only degrees 1 and −2 survive. The root inclusion eᵛ into the first term detects degree one.

Add the generators of the bimodule representing (5) as free letters at this horizontal copy. Use the finite diagonal for H and its exchanged perfect bimodule dual for Hᵛ. Equivalently transpose the displayed cochain matrices with the Hom signs. Use the linear differential, except that on the degree −1 generator z for the indicated root slot add the summand

    ∂z = ∂_linear z + s.

The inclusion just used is a subcomplex, so no linear differential uses z. This proves ∂² = 0. On all marks take the new letters zero. By [differentiating the extra term](2026-12-12-141425-a-signed-orbit-inside-one-square.md#2-one-change-to-a-differential), the cochains are the fiber of the map from the product cochains to (5) given by the derivative of s into eᵛ. Thus the marks Uᵢ of the enlarged presentation satisfy

    RHom(U_x,U_y) ≃ 0 for x > y,         H* RHom(U_x,U_x) = k in degrees 0,−1.

These degrees and all preceding pivots apply also in characteristic two.

## 5. From this presentation to an ordinary ARC example

Apply insertion in each coordinate of the product. On the old part use the pure formulas and lift the mixed letters by interchange as for the free product model above. Its ordinary derivative is the tensor of the two ordinary diagonal comparisons. For (5) use the [filtered comparison on the horizontal symbols](2026-12-12-141425-a-signed-orbit-inside-one-square.md#3-the-two-substitutions). In H use the derivative, in the reversed dual use the transpose of a filtered homotopy inverse, and in U use identity. The two extreme root slots are preserved strictly. In detail the horizontal diagonal has the root vertex subcomplex, then all slots except η, then the whole diagonal. Both extreme comparisons are identities. The comparison on the middle quotient has contractible cone by removal of those two disks, first over the ordinary rings and then over the nonpositive dg coefficients by the finite triangular contraction. Triangular splitting of the three cone pieces gives the filtered inverse with identity extreme components. This makes the comparison of (5) commute with eᵛ, and s is fixed under vertical insertion. The transposed comparison is therefore a substitution on the added letters with the displayed differential. The deletion inverses are adjoined on the input side of the substitution after this step.

For clarity one can work entirely with these four vertex types before making a finite window. Give the added letters count one and the old letters count zero. After discarding the s correction and shifting count one down by a sufficiently large even number the ordinary ring is just the product of the two ordinary rings. Invert the two deletion matrices in each coordinate at all opposite vertices. The full comparison and §2 give the ordinary inverse after splitting off the indicated roots. On count zero the ordinary derivative passes the disk test by tensoring the two comparisons. On count one it does so by filtering (5) by its four terms, using the horizontal test, its reversed transpose and identities. Mixed derivatives in the coefficients of the linear formulas have a positive count coefficient and disappear on ordinary reduction. This verifies exactly the [two-count polynomial factorization](2026-12-12-142737-factoring-the-entire-length-substitution-by-changes-of-free-generators.md#5-a-relative-version-for-additional-arrows), which restores the s correction. For the vertex splits one may shift one coordinate at a time. In each step the splitting pairs are disjoint, the other factor is unchanged, and (5) uses just the horizontal comparison or identity.

Now take [weighted windows and the finite adjoint pair](2026-12-12-130944-cutting-words-gives-finite-adjoints-for-changing-generators-and-splitting-vertices.md) for the changes of generators, vertex splits and inverses in that factorization. In a window the repeated marks have the same map cochains, by applying the two-column resolution at the last layer with all links acting as identities. Thus the finite directed signed diagram has a successor with returning adjoint, and the longer-to-shorter vanishing proved above. The [square-zero argument](2026-12-12-123127-a-direct-finite-field-refutation-by-comparing-two-shifts.md#1-why-an-orbit-gives-the-ordinary-module) uses only maps from positive iterates to the first object, besides its self-maps and the counit. It gives an ordinary ARC refutation with a one-dimensional simple over each field. Alternatively, with the following shift adjustment, the [one-line realization](2026-12-12-113513-one-line-realizes-both-a-dg-algebra-and-its-successor.md) gives a single integral pair working on every field fiber. Here are details of the adjustment, since the statement for the line assumed two-sided orthogonality. Choose the shift [c] of the successor sufficiently far left for that construction, and also take c greater than the largest degree of any symbol cochain on the unshifted marks. This is a finite bound independent of length because the marks are ordinary and the list of symbols is fixed. The line embedding is fully faithful. Hence the terms computing nonnegative singular self-maps in degree t in the [square-zero formula, Proposition 3.2](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md) are ordinary derived maps between the original marks of indices i,j in degree

    t + (c+1)(j−i).

For i > j these vanish by §4. For i < j they vanish by the choice of c. For i = j the degree-zero identity survives under the successor, and the positive groups vanish. This suffices for the syzygy argument. Its regular-target calculation uses only the counit, so is unchanged. This argument makes no claim that negative singular maps from the other direction vanish.

All comparisons use finite words, inverse identities and unit pivots. Neither the four types here nor the four terms of (5) bound the final ordinary dimension.

This is a second option for the sign. It avoids the cubic calculation by exploiting the direction of the Ext test. For an argument needing orthogonality in both directions, the punctured square still supplies that stronger input.
