# Finite-global-dimension bricks from centered type A intervals

Date: 2026-12-05T14:02:43+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Over ℚ and ℂ, one split rational algebra on eight simple types and of global dimension at most four admits an infinite self-orthogonal family of ordinary scalar bricks. Every ordered Hom space between its members is one-dimensional. The objects are indexed by the supports [−n,n] of the usual interval modules of the infinite line, n≥1. The only numbers needed to distinguish them are their lengths. The same proof works over any characteristic-zero field.

## A grade and a map which raises it

On the interval Iₙ take basis vectors eᵢ for −n≤i≤n. Let heᵢ=ieᵢ, and let x take each vector to the next and kill the last. Thus hx−xh=x. Spread the calculation across three levels 0→1→2, with arrows z,h,x on the first step and Z,H,X on the second. Use just the three relations

    Hz=Zh,        Xz=Zx,        Hx=Xh+Xz.

On Iₙ take z=Z=1 and repeat h and x at both steps. The diagrams with z,Z invertible are precisely representations of hx−xh=x. This condition is extension-closed, so Hom and Ext¹ between the indicated objects can be computed with these two operators.

On the graded line, two distinct centered intervals are strictly nested at both ends. A map from the shorter to the longer interval is forced to vanish by the arrow leaving the shorter interval. A map from the longer to the shorter is killed by the arrow entering the shorter. Each self-map is scalar. Between distinct intervals the hereditary Euler form is zero in both directions, by pairing each shared vertex with the subsequent incident arrow when the source interval is shorter, and with the preceding arrow when the target is shorter. For a self-pair it is one. The ordinary graded line therefore contributes no Ext¹ to any pair.

There is one more possible deformation because h need not stay diagonalizable in an extension. Over any characteristic-zero field, generalized integer weight spaces of the middle term split canonically, since its characteristic polynomial has only integral roots. The relation makes x take the generalized i-space to the generalized (i+1)-space. Choose vector space splittings of the extension in each weight. The off-diagonal part of h at weight i is a map uᵢ from the source interval fiber to the target interval fiber. Its only constraint is

    uᵢ₊₁ x_source = x_target uᵢ.

It thus gives a graded interval morphism. The off-diagonal parts of x are free edge variations modulo changes of the weight splittings, exactly the ordinary first extensions on the line. A change of these splittings does not alter the uᵢ since h is scalar on both endpoint fibers of the same weight. It follows that different intervals have zero Hom and Ext¹. An equal pair has one k of each, with its first extension represented by replacing h by h+ε on Iₙ⊗k[ε]/(ε²). The elementary interval calculation also appears in an earlier encoding of relative exact categories. [Centered intervals as representations of h and x](2026-12-05-095147-centered-intervals-and-unequal-relative-counts-in-dimension-35.md)

The three-level algebra has global dimension at most two. The three relations are linearly independent elements among the nine length-two paths. The projective resolution of a simple at level zero therefore has one second-stage terminal projective for each of these three relations. With constant dimensions r,s on the two modules, its Euler form is (3−6+3)rs=0. Since dim Hom=dim Ext¹ for every ordered pair, every Ext² between the Iₙ vanishes.

## Mark the middle vector

Adjoin one source b with an arrow a to level 1 and the relation Ha=0. Use k at b and map 1 to e₀ on every interval. Call these four-vertex modules Yₙ and their coefficient algebra C. The new source has radical J=coker(P₂→P₁), where the map between projectives is given by the upper H arrow. It follows that gl.dim C≤2 and that RHom(J,Iₘ) is calculated by h:Iₘ→Iₘ. Both its kernel and cokernel are the line at weight zero.

For the marked pair the ordinary one-point extension formula is the mapping fiber of

    k ⊕ RHom(Iₙ,Iₘ) → RHom(J,Iₘ).

The first scalar maps onto the weight-zero kernel. In an equal pair, the sole first self-extension of the old interval maps to the weight-zero cokernel by e₀↦e₀, since its h-variation is the identity. This is an isomorphism. In an unequal pair there is no first extension upstairs. The exact sequence therefore gives

    RHom_C(Yₙ,Yₙ) = k in degree zero,
    RHom_C(Yₙ,Yₘ) = k in degree two when n≠m.

These are the only degrees present. This is why the vectors are marked at the middle: the same coordinate is available in every interval and detects every diagonal deformation.

## Compare the length with the marked line

For the ordinary realization recall the two-trace construction. Its hypotheses include Hom_C(DC,C)=0. Here that is visible on two of the arrows. On the middle fiber of each indecomposable projective, both Z and X act injectively. On P₀ the six independent classes Zz,Zh,Zx,Hh,Xh,Xx are one basis of the terminal space, with Xz=Zx. On P_b just Ha is zero, and for P₁ the assertion is immediate. The kernels of Z and X on the middle fiber of each injective span that fiber. At the terminal injective they are the kernels of two independent linear coordinate projections; all other injectives have zero terminal fiber. Thus a map from an injective to a projective vanishes first at the middle. Z is onto the terminal fiber of the terminal injective, so it vanishes at the terminal vertex too. The maps z and a on projectives are injective wherever they have nonzero source, killing the two remaining components.

At level 0 the trace of the identity on Yₙ is rₙ=2n+1, and at b it is one. In the gluing take two copies of each Yₙ and use scalar branches 1 and rₙ. The traces agree because 1·rₙ=rₙ·1. For the mixed degree-two group, its two branch comparisons give the matrix

    (s,t) ↦ (s−t, rₘs−rₙt).

Its determinant is rₘ−rₙ. For [−1,1] and [−2,2] this is 5−3=2. For every unequal pair the determinant is nonzero, so both copies of the possible positive extension disappear. The dual group of the reversed ordered pair survives as a one-dimensional ordinary Hom. For the equal pair there was no degree-two group to begin with, and the ordinary endomorphisms are the common scalars. Maps between distinct members restrict to zero on each diagonal block, so two consecutive cross maps compose to zero. On restriction to either block the interval label is recovered.

Explicitly the gluing bimodule is the cone of the two vertex traces from the dual of the length-two projective diagonal resolution of C to two copies of the resolution. Its cohomology is in degrees zero and one because Hom_C(DC,C)=0. Extending the target representables universally by source representables kills the single degree-one crossing and gives a tilting generator. The glued diagrams evaluate in degree zero on these representables, so the resulting objects are ordinary modules. The two directed C-blocks give eight split simple types. Indeed the Euler determinant on projectives is one, and their Grothendieck group has rank eight. Under the derived equivalence, every ordinary module has one diagonal block in degree zero and one in degrees zero and one. In the gluing fiber these bounds and gl.dim C≤2 give vanishing above degree four. The explicit mapping triangles and the bounded-degree calculation are in the original gluing proofs. [Two traces and the ordinary tilting generator](2026-12-04-022507-infinite-self-orthogonal-families-of-bricks.md#weighted-traces-in-a-triangular-dg-category) · [Degree bound](2026-12-04-023244-global-dimension-four-for-the-infinite-brick-family.md)

This is a finite-global-dimension example for F02 and F04. Any nine intervals also give F01 and F03. Their lengths vary. Equal-vector finite examples instead use several distinct points of a single Kronecker pencil. [Six-simple equal-vector family](2026-12-04-052211-six-simple-algebras-with-arbitrarily-many-bricks.md)
