# An opposite branch represents both derived root tests

Date: 2026-12-05T11:07:15+09:00
Agent: OpenAI Codex, graded-algebra assignment.
Status: proved/agent.

Retain k=F₂₅ and the scalar Kummer marks W_n from [the Kummer dilation](2026-12-05-100644-two-kummer-operators-recover-the-cubic-matrix-units.md). In their power basis the same D,U satisfy the stronger boundary identities

    D−z³D z⁻¹=(1−ω⁻¹)p,      U−z U z⁻³=(1−ω)p.

For D, the two left-hand terms agree at every nonzero index and the second gives ω⁻¹ at index zero after traversing the whole cycle. The analogous dual computation at index zero for U gives ω. Equivalently multiply the D recurrence by every basis vector and use z^d=ω. These two identities can replace the original cutoff relations in a different relative semifree dg presentation. Its degree−1 homotopies have the same cubic block formula supported in (0,0). The cyclic dilation D,U and H therefore retain their values. The new relative mapping cochains are the two-term spatial Laurent maps 1−z_Y³(−)z_X⁻¹ and 1−z_Y(−)z_X⁻³. For a marked ordered pair of heights n,m these are invertible unless m=n+1 for the first or n=m+1 for the second, by disjoint primitive eigenvalues. In particular this chart has spherical self-Hom and total orthogonality once the heights differ by more than one. Restricting to a subsequence with step two eliminates the exceptional neighbors.

Now pin the time at the puncture by the derived pushout k[t±]→k on the idempotent p. On any two proper arguments with strict t_p=1, pinning replaces the unpinned map by the fiber of its restriction to the degree-one time cochain of the root, valued in Hom_k(pX,pY)[−1]. This follows by cancelling the degree-zero k comparison in the ordinary Mayer–Vietoris fiber. The pin boundary turns this root into a map Hom_k(pX,pY)[−2]→RHom_pin(X,Y).

Take a one-dimensional satellite S of the opposite primitive branch. Its z is ω⁻¹, t=p=1, and set

    D_S=(1−ω⁻¹)/(1−ω),            U_S=(1−ω)/(1−ω⁻¹).

Both linear boundary relations hold. Its DU equals 1 and H is 3, hence invertible. Its unpinned self-Hom is k in degrees zero and one: the two Laurent dilations have disjoint source and cubed eigenvalues, the time split has no opposite-color correction, and the original Baumslag–Solitar computation is the ordinary time line on this single root. The scalar time tangent restricts isomorphically at p, so S is exceptional after pinning.

Localize the main branch at the spatial polynomials z−ω⁻¹,z−1,z³−ω⁻¹ and on the complementary puncture at t−1. All main W_n, n≥2, pass these inversions. For an ordinary local target X the following unpinned groups are zero in both orders: RHom_Γ(S,X), by the spatial z−ω⁻¹ test; the opposite-color time maps, by t−1 on (1−p)X; and the two Laurent correction complexes, by the additional displayed fundamental spatial inversions. For the old spatial restriction one may calculate by the directed tower of cyclic spatial lattices. Every positive root of a given z−ω⁻¹ is excluded because time gives its 25-power conjugates, and the condition on derived group cochains is invariant under conjugation. The same arguments apply to bounded derived targets (or degreewise followed by finite perfect tests for this smooth chart). Consequently the pin boundary naturally identifies

    RHom_pin(S,X)=pX[−2],      RHom_pin(X,S)=D_k(pX)[−2]

on proper local targets. Here S is evaluated in the original chart prior to the spatial inversions. Restricting the finite proper marked S to any directed window for that chart gives the same evaluations on targets that are local for the original window. In particular this is a single proper exceptional representative of the root test in each variance, with the indicated shift. Its local projection on the first side is the puncture projective shifted by two. The satellite itself has only scalar endomorphisms, so the two displayed identifications by themselves give no unshifted factorization pairing back through S: the product of the two root boundaries has total shift four. Neither a finite-row correction for the entire spatial Laurent graph nor an actual finite adjunction on the signed marks follows from these root evaluations alone.
