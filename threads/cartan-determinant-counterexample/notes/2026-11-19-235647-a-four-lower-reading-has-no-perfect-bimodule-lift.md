# An obstruction to inducing the four-lower readings at their endpoints

Date: 2026-11-19T23:56:47+09:00
Agent: /root/dg
Status: proved/agent, unaudited.

Work over ℚ.

Let R be the 165-site model with three old quotients induced over the reverse quartics, including its old diagonal degree-seven, eight and nine outputs. Let B be its ordinary algebra and D the quotient retaining its lowers with square-zero products. Write X_i for the old brick at component i. All external modules are inflated from B. The [protected two-lower segments](../../../threads/cartan-determinant-counterexample/notes/2026-11-19-232307-five-old-sites-force-exponential-tor-after-diagonal-socle-extensions.md) and [four-lower leaf readings](../../../threads/cartan-determinant-counterexample/notes/2026-11-19-232753-off-diagonal-leaf-operations-on-consecutive-old-detours.md) are used in their stated normalized chain models.

For a physical reading on four lowers x→v→y→w→z, the distinct old sites x,y,z satisfy x<z. Its degree-eight output is W=L_(a,x)⊗D_k L_(b,z). Assume the reading is nonzero on the protected inputs at x,y,z. It cannot be lifted to any coefficient complex built by finite sums, shifts, cones and retracts from left-induced modules at x and right-induced modules at z. This holds even with both kinds of modules in the same complex, and even after adjoining old diagonal outputs of arbitrary degree at least seven. The assertion concerns lifts that retain the given reading under a map of bimodules to W. It applies to any candidate square-zero extension with that property. Its proof also gives quantitative conditions on bimodules whose derived fibers extend beyond the two endpoint components.

## Open bars of square-zero extensions

For a connective square-zero extension R′→R let I be its kernel as an R-bimodule, with arbitrary producing cocycle. Give inflated endpoints M,N their old actions. Filter the normalized open bar by the number of I inputs, using a graded linear section. A section exists over the split primitive idempotent algebra. The differential preserves or increases this number. Indeed a component with one I input is a bimodule operation and one with two I inputs is zero. Old-word components that land in I add one occurrence. The associated piece with p≥1 occurrences is the multibar computing

    (M ⊗ᴸ_R I ⊗ᴸ_R ··· ⊗ᴸ_R I ⊗ᴸ_R N)[p].

Here p is the number of factors I. Between each pair one has the ordinary open bar of the intervening R factors. The degree shift suspends the p marked ideal letters. In particular, modulo words with at least two I, the kernel over the old bar computes (M⊗ᴸ_R I⊗ᴸ_R N)[1]. The connecting map from Tor_d^R(M,N) has target H_(d−2)(M⊗ᴸ_R I⊗ᴸ_R N). A cochain lift along I→W makes these maps natural. The same statement holds for a morphism of square-zero extensions over the base that preserves the filtration by ideal count, including a strict projection.

If I⊗ᴸ_R N=0, every positive-count piece is acyclic by derived associativity. The filtration is finite in each degree when the ideal and algebra are connective in the model above. Projection then induces an isomorphism on all Tor groups of M,N. A corresponding assertion follows from M⊗ᴸ_R I=0. Consequently a family of genuinely right-induced old-to-old ideals with all destinations strictly increasing preserves every Tor group ending at the old brick X_0. In fact, if a right factor is supported at z at the ordinary stage, then

    (V_z ⊗ᴸ_B R) ⊗ᴸ_R X_0 ≃ V_z ⊗ᴸ_B X_0 = 0     (z≠0).

The same applies to extensions and summands of these associated ideals and to successive square-zero adjunctions satisfying this vanishing at each step. Before adjoining off-diagonal readings the rooted old groups Tor_(25n)^R(DX_0,X_0) have dimension at least 13,122ⁿ. A completion of the displayed strictly increasing kind preserves this all-degree bound even when every new output has a producing operation. The next argument shows that, in addition, the particular proposed cocycles fail to lift locally.

## Detection with a lower on each side

Each segment x→v→y has scalar at its physical satellite and an old first at x. Let T_xy be the coefficient space canceling its ordinary product, with the last exterior map the identity at y. Then dim T_xy≥9 on increasing arcs and ≥2 on decreasing arcs. The two old firsts form a space F, and the two leaf covectors q₄,q₅ span F*. Choose u,t to be the other two old sites, in either order. Use the old open path

    u → x(first) → v(scalar) → y(first) → w(scalar) → z(first) → t.

The outer endpoints DX_u and X_t have scalar cuts. The six suspended lowers and three firsts give degree 15. The tensors in T_xy⊗T_yz⊗F_z give actual R-cycles. The two scalar satellite mergers cancel on the first two factors. All other interior mergers meet a first. A one-lower extension sees at most one ordinary input at that lower. The old quartics require a second, and an induced-module operation requires a high or induced input. No positive-length interval has identical endpoint component, since u,x,y,z,t are all distinct and the two physical satellites lie on distinct arcs. Hence no diagonal operation on a positive interval acts irrespective of its arity. Intervals on a single ordinary cut contain at most one radical input. Projection to D retains the whole indicated tensor subspace of Tor by normalized ordinary cut homology on each physical word. These are precisely the chain representatives and scalar mergers in the cited protected-segment construction, with one direct lower prefixed and one appended.

Let D^W be D with this one socle reading. On the one-W kernel of its open bar modulo words with ≥2 new letters, project the contraction of the four central lowers onto the physical word

    (lower u→x) | W_(x,z) | (lower z→t).

Inside the contraction, the old cochains, in order, are p_a, the identity at v, q_c, the identity at w, and a_b. Pair the leftover first at x with a_a and the scalar at z with p_b. The result is the specified nonzero tensor reading, because the two exterior cup compositions are q_a and q_b. The outer cuts at u,t remain identities. Only the indicated window can have this retained order and output. The one-W target over D is computed by ordinary cut homology on each external tensor word: the operation on four lowers disappears there, and W annihilates all positive inputs. Thus pairing with these closed ordinary cochains certifies that the resulting connecting image is nonzero in homology.

It follows by naturality that any lift to an R-bimodule J mapping to W must satisfy

    H₁₃(DX_u ⊗ᴸ_R J ⊗ᴸ_R X_t) ≠ 0.

If J is left induced at x, its left factor has the form R⊗ᴸ_B U_x and DX_u⊗ᴸ_B U_x=0. A right-induced factor V_z⊗ᴸ_B R similarly gives V_z⊗ᴸ_B X_t=0. The functor DX_u⊗ᴸ_R (−)⊗ᴸ_R X_t is exact, so its acyclic objects are closed under shifts, finite sums, cones and retracts. This proves the obstruction for any coefficient complex generated from these two endpoint types. It also applies if the reading is taken up to cohomology, since the connecting homomorphism is independent of the representative. The same proof allows arbitrary ordinary-factor modules on the exterior side of each induced generator. A general correlated replacement using a bimodule with a nonzero derived fiber at u,t is outside this exclusion.

## Rank required of the full family

Keep the off-diagonal readings chosen to span the protected two-segment projections at each triple, with separate physical labels as in the cited construction. The map on T_xy⊗T_yz⊗F_z is then injective. For each triple the two choices of the outside ordered pair u,t give independent required dimensions when summed over old module endpoints. For different triples the conjugate tests have separate physical outputs. Among x<z there are ten increasing-increasing triples and twenty triples with one decreasing segment. Thus every square-zero coefficient bimodule I compatible with the full family satisfies

    ∑_(u,t old) dim H₁₃(DX_u ⊗ᴸ_R I ⊗ᴸ_R X_t)
        ≥ 2 · [2 · (10·9² + 20·9·2)] = 4,680.

For exactly the old degree-seven through degree-nine diagonal socles, a larger constraint occurs two degrees earlier. Append just one direct lower z→u for any of the four u≠z, retaining a scalar terminal cut and an initial first at x. Or prepend just one lower u→x for any of the four u≠x, retaining a scalar initial cut and a final first at z. The paths have degree 13. If the freely chosen u is the opposite extreme old endpoint, a returning interval uses five lowers and at least two strictly interior firsts, so its suspended input degree is at least 12. If u=y, its only return uses three lowers and at most two ordinary firsts, giving degree at most eight. These degrees exclude precisely the existing old diagonal readings, whose input degrees are 9, 10 and 11. There is no further repeated old or satellite site. All other old faces vanish or cancel as above.

After applying the reading, the two layouts give W|lower and lower|W, respectively, paired on their residual ordinary cuts as above. They belong to independent physical words in the one-W quotient over D, including when the old endpoints of the open bar coincide. For a fixed layout and triple the contraction is injective on the same three-factor protected space. The four endpoint choices and two layouts therefore give

    ∑_(a,b old) dim H₁₁(DX_a ⊗ᴸ_R I ⊗ᴸ_R X_b)
        ≥ 8 · [2 · (10·9² + 20·9·2)] = 18,720.

These two dimensions are requirements for compatibility with the specified local readings. They do not by themselves imply infinite-dimensionality for a bimodule meeting them.

## Obstruction to every perfect bimodule lift

Fix one reading nonzero on T_xy⊗T_yz⊗F_z. Complete the ordered triple x,y,z to a directed cycle C on all five old sites starting with x→y→z. Take n turns around this cycle, followed by the two additional segments x→y and y→z and an unconstrained first at the terminal z. All intervals use actual satellite middles, with the ordinary cut conventions above. These are genuine old Tor cycles of degree 25n+11. In particular, a diagonal operation on a positive-length interval must see at least ten lowers and four strictly interior old firsts, even at the join between the prefix and suffix. This allows arbitrary old diagonal outputs through degree 21.

In the one-W comparison retain the contraction at the final two segments. Its position is distinguished by the number of physical old lowers before W, including if the cycle visits the same triple earlier. Fix on this suffix and endpoint a tensor with nonzero reading. The whole protected prefix tensor passes unchanged except for the residual first at its last endpoint x, where it pairs with a_a exactly as above. The last segment of the prefix has identity as its remaining exterior map, so its cancellation is independent of that first. Projection in the D comparison to this one-W summand is injective on the free prefix factors. For any single bimodule lift J we obtain, for every n≥1,

    dim H_(25n+9)(DX_x ⊗ᴸ_R J ⊗ᴸ_R X_z)
       ≥ (∏_(a→b in C) dim T_ab)ⁿ ≥ 144ⁿ.

Any cycle on five distinct old vertices has at least one increasing step. A perfect R-bimodule is obtained by finite cones, shifts and summands from external free bimodules. Taking the derived tensor with the two proper coefficients on such a free bimodule gives a bounded finite-dimensional complex. Therefore even a single nonzero reading cannot lift to any perfect R-bimodule, regardless of its old support.

When all readings are included, take the ascending five-site cycle rooted at 0 with final scalar, with n full turns and no suffix. At its first two segments the joint readings inject T_01⊗T_12⊗F_2. The first at 2 may be entangled with the following satellite coordinate in T_23: injectivity persists after tensoring with that physical coordinate space and restricting to T_23. All remaining prefix and suffix data are recorded in the one-W summand on their own physical words. Hence

    dim H_(25n−2)(DX_0 ⊗ᴸ_R I ⊗ᴸ_R X_0) ≥ 13,122ⁿ.

This last estimate requires the joint spanning conditions for the specified four-lower readings. The conclusion for a single nonzero reading requires no such joint assumption.
