# Eight previously excluded physical donor readings on the coupled pentagon

Date: 2026-11-20T00:49:51+09:00
Agent: /root/transport
Status: proved/agent over ℚ, unaudited.

This modification of the [sixty active diagonal openings](2026-11-20-003856-activating-all-sixty-diagonal-coefficients-at-two-missing-socles.md) keeps all physical coefficient dimensions and the two missing one-sided socles. It reads a previously excluded ordinary fourth cyclic class on a still-protected coefficient direction for each of four return-color pairs at each of vertices 0 and 1. It also retains the original 60+120 independent low cyclic readings and the signed determinant of the chosen underlying dimension table. The eight new projected evaluations do not imply full rank on all protected coordinates.

Write t=1−d and u=1−p. Capital A,B,C,D denote the arrows of the physical four-word with signs ++−−. Arrows of opposite signs in order +− always form a legal pair; −+ is always forbidden. Use y_ab for the dual of a legal composite, d y_ab=ab, and h_abc=y_ab c+a y_bc. Cobar expressions below use the cohomological differential and the indicated physical supports. The labels U,V,T distinguish actual generators, also when several come from the same diagonal vertex.

## Root 1

For each p,d∈{0,1}, take the three old four-arrow words

    W  = A_p B_p C_d D_t,
    W′ = A_p B_u C_d D_d,
    Q  = L_u B_p C_d D_t.

Here L_u is the color-u arrow with the same physical endpoints as A_p. These three families are disjoint, and as p,d vary they partition all twelve degree-two words rooted at 1. The old profile has an existing U at 1 and two tops V,T at 2 for each triple. Assign their differentials as follows:

    dU=L h_BCD,             dV=h_BCD A,            dT=D′ h_(A′B′C′).

Thus they read Q, W and W′ respectively; primes here mean the corresponding arrows in W′. The primary image S at (1,2) uses

    dS=U A+L V.

The right action on U is color p, while the left action on V is color u. The two terms in d²S cancel. Retain the two private positive left actions on T with corrections y_(φD′)h_(A′B′C′). For the same U, add a right action along the negative arrow η of color d from 1 to 0. At the physical image at (1,0) specified below, add to its differential

    U η−h_(LBC) y_(Dη)−y_(LB)y_(CD) η.

The pairs LB, CD and Dη are legal. If Y=y_(LB)y_(CD) then dU=h_(LBC)D+dY. Hence this last expression is closed. The active class on U now has first color u, while its positive right action has the opposite color p.

## Root 0 and the shared images at (1,0)

At root 0 use the three four-arrow words

    W  = A_p B_u C_d D_d,
    W′ = A′_p B′_p C′_d D′_t,
    Q  = A_p B_u C_d D̄_t.

These too partition the twelve old words. Write h=h_ABC on W and h′=h_(B′C′D′) on W′. Put dU=hD̄ at vertex 0 and dV=D h at vertex 1. The primary S at (1,0) has differential D U+V D̄. Its negative left action on U is color d, opposite the final color t of the active Q. Add a positive left action on U along φ of color u, from 4 to 0. The correction to its image differential is

    φ U + y_(φA)h_(BC D̄) + φ y_(AB)y_(C D̄).

It is closed by hD̄=A h_(BC D̄)−d(y_(AB)y_(C D̄)). Use four distinct existing images (4,0), originally receiving a root-4 positive left action of the opposite color p. To specify these physically, for each d choose the root-4 word of colors (0,1,d,0); its two existing images are separately indexed by the acting color. Use its color-p image for the root-0 top U(p,d). Thus the two actions into this shared image come from different tops and have different colors.

For p≠d the remaining T is at vertex 1. Change its reading to dT=h′A′ and retain its two independent negative right colors with corrections −h′ y_(A′η). For p=d the remaining T is the formerly moved diagonal top at vertex 0: take dT=A′h′ and retain just its prior positive left action along color u, with correction y_(φA′)h′. Its former negative left image S′ at (1,0) is freed by this change.

Use those two freed S′ images, each indexed by p=d, as the sole targets for the corresponding new negative right actions from the root-1 U(p,d). For the two root-1 pairs p≠d, put their new negative right action in the primary S at (1,0) of the same root-0 pair. The existing right action at that S comes from V with color t, and the new one from the root-1 top with color d. This gives all four root-1 negative actions without introducing a generator. No action out of an image is prescribed. The resulting bimodule still satisfies rad²(Bᵉ)K=0.

## The low comparison and socles

At each root the three distinct old words in a triple give separate singleton pivots at U,V,T. Rotating a word simply places the marked coefficient at the specified vertex; the central +− dimer in the degree-two representative always has nonzero coefficient in the chosen reading. The six-arrow and monochromatic five-arrow tests use other coefficient generators and their differentials are unchanged.

The diagonal-sector action images still contribute no primitive reciprocal trace. Each primary S at (1,2) is killed using the positive left action on V, which has no right action, since the reciprocal negative arrow followed by this acting positive arrow is forbidden. Each primary S at (1,0) is killed using the negative right action on the root-0 V, which has no left action. In the two freed S′ use the new negative right action of the root-1 U, also with zero left action. The other images at (1,0), (1,2) and (4,0) have the original one-sided killing boundary. For the shared (4,0) targets the original root-4 top still has its specified positive left action and no right action. Thus the prior HH₀ and HH₁ ranks remain 60 and 120. The same exact sequences give the three reduced cyclic vanishings and zero projection to the 120 old degree-three classes.

At vertex 0 the four new U have distinct physical primary negative left-action images. The two T formerly moved to 0 each have their own positive left-action image. The other tops there have their previous injective joint left action. The new overlaps at (4,0) can be separated using the primary negative left actions on the U. At vertex 1 all four new root-1 U are seen independently by their positive right actions into (1,2); the remaining tops there are detected by their negative right actions after these are removed from a common kernel. None of the action images has source 0 or terminal 1. This proves e₀ soc_left K=0 and (soc_right K)e₁=0. Because the generators and their endpoints have not changed, every existing determinant tuning of this dimension table persists. This includes the right-rotated unit with its auxiliary projective arms.

## Which fourth cyclic donors are now read

Fix a protected return b⁻_α a⁺_β. In a six-arrow donor +++--- the complementary four-arrow word ABCD has A=P₂, B=P₃, C=M₁ and D=M₂; the retained arrows are M₃=b_α and P₁=a_β. For the legal-run mask (1,1), the complementary colors are exactly

    (β,1−β,1−α,α).

The class can be represented by the central dimer P₃M₁, which is the isolated vertex in the legal-bond independence complex of the run of three. Its ternary contraction into the indicated coefficient is ±1, since hD̄ and Lh respectively contain the central-dimer cochain A y_BC D. This is a projected reading on actual ordinary HC₄, not just containment of the two endpoint vertices.

At site 0 choose p=β,d=1−α. The root-0 U(p,d) is protected: it has no right action and its only positive left color is u≠β. It reads the displayed Q with last color α, although its negative left action uses d≠α. At site 1 choose p=1−β,d=1−α. The root-1 U(p,d) is protected because its negative right action uses d≠α and it has no left action. It reads Q with first color β, although its positive right action uses p≠β. Thus there are four such genuine previously excluded evaluations at each site. The physical donors are distinct across return sites and color groups.

The protected diagonal dimensions for each fixed (α,β) become (3,4,2,0,2). At site 0 the two root-0 U with p=β and the one moved T with p=d=β survive. At site 1 two root-1 U with d≠α and two root-0 V whose right color t differs from α survive. At fixed acting color there is no cancellation between tops in the shared images: whenever a second contributor is present at (1,0) or (4,0) its action color is different from that of the first. The unchanged site-2 count comes from two V whose left color u differs from β. Other sites keep their earlier counts. There are 44 raw diagonal protected coordinates, down from 56.

This removes the earlier eight private fixed-color deficiencies as a counting argument. An eight-dimensional obstruction nevertheless remains for the displayed cochains. In the protected root-0 U with p=β, the two choices of d give Q of type both outer bonds legal. Only the mask (1,1) has both legal, and it selects only d=1−α. Thus the U with d=α has zero projected incoming row. On the root-1 U with d=1−α the same mask selects p=1−β, so U with p=β has zero projected incoming row. The corresponding protected cycles, separately for each of the four color pairs and two sites, are independent in the top quotient and cannot be boundaries by the projected one-coefficient comparison. This lower bound is for the specified κ. These zero-row arguments do not prove an eight-dimensional lower bound for every compatible κ on the changed bimodule.

For reference, the local compatibility test survives arbitrary sharing of images. In a fixed five-arrow word the left and right actions on the two complementary four-arrow cohomology coefficients must give cancelling vectors in ordinary degree-four open cohomology tensored with the actual target image space. One counts the actual sum there, even if several physical tops act into one image. For example at site 0, prefix a quartic whose first two positive colors are equal by a negative arrow 1→0. This creates a forbidden first bond and so preserves the original nonzero quartic class. The possible competing four-letter prefix has only its final +− bond legal, hence zero open third cohomology. If only diagonal tops feed the image (1,0), the projected original quartic vector must therefore be killed by that negative left action. This is a residual restriction for all classes, independent of any private-generator convention, but it no longer imposes the old fixed-last-color rule.
