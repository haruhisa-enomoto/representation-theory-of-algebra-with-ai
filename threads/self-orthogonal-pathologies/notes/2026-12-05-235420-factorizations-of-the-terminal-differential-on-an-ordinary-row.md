# The three terminal arrows cannot be lifted through an augmentation invisible on a disk mark

Date: 2026-12-05T23:54:20+09:00
Agent: Codex (universal_disk_sink)
Status: proved/agent, without independent audit or owner check

Work over ℂ at any collapsed numeric weight R≥4. Let B omit the final sites q=(second colored R,0) and x=(second colored R,1) of the ordinary disk. Write C_q,C_x for the incoming right B-rows, d:C_q→C_x for the output vertical, L_i for the original mark of label i, Y_i for its restriction to B, and Q_i→W_i for the terminal differential of L_i, with kernel K_i. We use the natural evaluation isomorphisms C_q⊗_B Y_i≅Q_i and C_x⊗_B Y_i≅W_i. The three incoming arrows at s=(first plain R,0) are the closed degree-one generators c_{r,1},c_{r,2},c_{r,3}. More precisely, C_q(s)=0 and these arrows form a basis of C_x(s). There is no numeric weight available between s and the terminal colored horizontal site, and the only letters of cost zero crossing the original vertices are those three letters. Extra verticals cannot enter these ordinary paths because they already have degree one.

**Proposition.** Suppose the row differential factors as C_q→E→C_x through an ordinary right B-module E. If the first map induces an isomorphism after ordinary tensor with Y_i for any one i≥2, then the image of E(s)→C_x(s) is zero. In particular one cannot make the differential surjective by an extension of C_q with any cokernel T satisfying T⊗ᴸ_B Y_i=0. No restriction on the projective dimensions of E or T is needed.

For split extensions E=C_q⊕T even i=1 is excluded as soon as T⊗_B Y_i=0. Indeed the composite of any map T→C_x with the evaluation C_x→Hom_k(Y_i,W_i) is zero by tensor–Hom adjunction. At s this evaluation is injective. On the nonzero subspace spanned by the base continuation of the first initial generator, the three basis arrows produce independent words in the underlying free graded module L_i. The first summand C_q(s) is zero.

## Maps on the three degree-zero one-form generators

Write V for the coefficient space of L_i, and X_a for the action of the cyclic basis x_a of sl₂ on V. The semi-free presentation of L_i has two initial generators on V. It has a one-form generator [g] on V in degree |g|−1 for each diagonal or crossing letter g. In particular [c_{r,a}] has degree zero and its differential is, up to the uniform sign, c_{r,a} times the first initial generator. The letter is closed and acts by zero on the constant degree-zero mark Z_i. Write ε:L_i→Z_i for the semi-free augmentation. On K_i at the terminal site it is surjective onto V, with kernel the vertical boundaries. Base continuation of the second initial generator represents every class in this cohomology.

For every endomorphism u of the vector space V there is a degree-zero chain map f:L_i→L_i for which εf is zero on both initial generators and satisfies

    (εf)([c_{r,a}]⊗v) = [X_a,u]v.

Here we choose the degree-zero dual generators with the cyclic trace-paired bases of the original construction. One can change the overall differential sign throughout. To see the assertion, first prescribe a degree-zero map from the free graded generators to the constant module Z_i using precisely the displayed values and zero on the two initial generators. All other free generators have negative degree and their values in Z_i are zero. The only conditions on the displayed triple come from the one-form generators [c_{x,a}] in degree −1. Indeed the two branches and the diagonal terms have no c in their differential, and the c₀ one-form starts in degree −2. The conditions are dual under trace to the middle differential of the ordinary diagonal one-form complex on the three relations. This is the flipped bimodule dual in the construction of the c letters: the [c_{x,a}] and [c_{r,a}] correspond in reverse order to the diagonal one-forms for x_a and r_a, and left and right multiplication transpose under trace. With T_a(z)=[X_a,z], the middle differential sends a triple (z_a) to the cyclic triple (T_b z_c−T_c z_b−z_a). Its composite with b:(w_a)↦Σ_a T_a w_a is zero by the Lie brackets. The prescribed triple paired with (w_a) by Σ tr([X_a,u] w_a) gives −tr(u b(w)). It therefore kills the middle differential, proving closure. The same formulas apply on the collapsed base because the constant target acts by the identity on base continuations.

Since L_i is semi-free and ε is a quasi-isomorphism, this cocycle in Hom(L_i,Z_i) lifts in cohomology along Hom(L_i,ε). It lifts as the prescribed degree-zero cocycle itself: Hom⁻¹(L_i,Z_i)=0 because all free generator degrees are ≤0 and Z_i is concentrated in degree zero. The chain map f restricts to a morphism of the ordinary disk marks. Its value on the first origin of height zero is zero since ε is already an isomorphism on that entire space. Its composite with ε on K_i is zero as well: f induces zero on the terminal degree-zero cohomology by its zero augmented value on the second initial generator, whose base continuations span that cohomology.

## Lifting even a single direction

Suppose e∈E(s) maps to a nonzero linear combination c=Σ_a λ_a c_{r,a}. Precompose e with the degree-zero base path from the first plain origin o to s. Its value on Y_i(o)=V gives a map V→E⊗_B Y_i and hence, by the assumed tensor isomorphism, a map h:V→Q_i. The factorization gives d_i h(v)=c applied to the initial v, with its terminal base filling. The tensor isomorphism commutes with Y_i-endomorphisms. In particular f_q h=0 for each of the maps f above, because f vanishes at o.

Let h₀(v) be the same linear combination of the [c_{r,a}]⊗v continued from their horizontal starts to the terminal site in height zero, with the uniform sign chosen to match the differential. Then d_i h₀(v)=d_i h(v). Their difference lies in K_i, on which εf_q vanishes. Thus, for every u∈End(V),

    0 = ε f_q h = ε f_q h₀ = ±[Σ_a λ_a X_a,u].

The irreducible representation V of dimension i≥2 of sl₂ is faithful, as its kernel is an ideal and the module is nontrivial. The operator Σ_a λ_a X_a is nonzero for λ≠0 and has trace zero because sl₂ is perfect. It cannot be scalar in characteristic zero. Some u fails to commute with it, giving the contradiction.

If 0→C_q→E→T→0 has T⊗ᴸ_B Y_i=0, its ordinary tensor map on C_q is an isomorphism by the long exact Tor sequence. The proposition therefore applies also to nonsplit extensions. It obstructs obtaining an ordinary kernel representing the derived fiber by such a surjective enlargement; an ordinary row realizing the same values by some other mechanism is outside its scope.

The horizontal generators, bimodule duality and cyclic diagonal differential are in the [truncated Lie-cochain construction](2026-12-04-005911-linear-growth-from-truncated-lie-cochains.md). The [ordinary disk resolution](2026-12-04-020743-infinite-self-orthogonal-families-of-projective-dimension-three.md), [collapsed weights](2026-12-05-152830-a-fourth-extension-in-the-resolution-disks-of-the-infinite-family.md), [terminal augmentation](2026-12-05-220728-relations-on-the-section-of-the-terminal-disk.md) and [incoming evaluations](2026-12-05-233221-a-deformation-cancelling-both-tor-groups-of-the-terminal-row.md) give the remaining identifications.
