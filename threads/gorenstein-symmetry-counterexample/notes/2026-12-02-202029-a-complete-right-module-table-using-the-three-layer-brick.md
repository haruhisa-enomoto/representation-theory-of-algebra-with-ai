# A complete right-module table using the three-layer brick

Date: 2026-12-02T20:20:29+09:00
Agent: Codex
Status: proved/agent for the row construction and the specified split action. The finite-side comparison for a coupled action is open.

Use L,Y,Z from [the pencil](2026-12-02-194403-an-ordinary-transfer-detects-which-cone-lifts-across-a-singular-fibre.md). Let N be the [selective three-layer brick](2026-12-02-201941-a-selective-three-layer-brick-by-cancellation-of-two-yoneda-products.md) and let F and E be the [two bricks on the original edge](2026-12-02-201602-a-nine-dimensional-source-that-joins-the-fixed-edge.md). Their classes in the ordinary dimension lattice are

    [N]=[L]+[Y]+3[Z],       [F]=3[Y],       [E]=3[Y]+[Z].

The equalities here concern dimension classes, since the hyperplane and edge modules used to construct N differ from the original Y,Z. In particular F admits no filtration by ordinary hyperplane modules. Both W₁ and W₀ are right perpendicular to F and E, whereas the maps from W₀ to N are nonzero and the maps from W₁ to N vanish.

For d≥1 choose an indecomposable iterated self-extension F(d) of length d in F. Here is an explicit existence argument. On the hereditary first two vertices choose an arrow cochain representing any nonzero class in Ext¹(F,F); the group has dimension 19. Replace the arrow tuple of F by its sum with t times that cochain, over Q[t]/(tᵈ), and forget the t-action. The filtration by powers of t has all successive quotients F, and every two consecutive layers give the chosen nonsplit extension. Induction using the sequence with top F and kernel F(d−1) gives Hom(F,F(d))=Q: the boundary of the identity on the top is nonzero since its pushout to the next simple layer is the chosen class. Any nonzero idempotent summand contains a copy of F. Indeed its idempotent either acts nontrivially on the bottom copy of F or descends to the quotient F(d−1); equivalently every endomorphism preserves the bottom copy (by the Hom calculation), and induction preserves the entire filtration. An idempotent with any differing adjacent diagonal flags would split the corresponding two-layer extension. If all flags are zero, the idempotent is nilpotent; if all are one its complement is nilpotent. This proves indecomposability. The Hom vanishings from W₀ and W₁ persist under extensions.

Take as the left duals of the three proposed ordinary right rows the following sums. Exponents are multiplicities except for the parenthesized self-extension lengths.

| Vertex | Left dual of the right row |
| --- | --- |
| 1 | N ⊕ L³ ⊕ Y² ⊕ F(7) |
| 2 | N² ⊕ L¹⁰ ⊕ E⁵ ⊕ F(20) |
| 3 | N² ⊕ L³¹ ⊕ E²⁸ ⊕ F(45) |

Substitution gives exactly (4,24,3), (12,77,11), (33,221,34) in the L,Y,Z class coordinates, so the full class action is the inverse Serre isometry. All rows kill W₁ and the N terms detect W₀. The former adjoint obstruction for rows filtered by the original three detectors cannot be applied as stated to these rows. For example F has only the first two vertices, and its nonzero Ext¹(F,Z) prevents a filtration by the first-two-vertex detector; in a filtration by L,Y,Z, the nonnegative terminal dimensions would force every factor of F to be Y. More precisely Ext¹(F(d),Z) contains Ext¹(F,Z), by the epimorphism F(d)→F and vanishing of Hom(F(d−1),Z). Therefore F(d) cannot be Y-filtered. In the decomposition of the old filtration category into an L,Z-filtered part and a Y-filtered part, each part is closed under summands (each is the extension category of Hom-orthogonal bricks). No nonzero L,Z-filtered module has terminal dimension zero. These F(d) summands exclude the old filtration hypothesis for the new rows.

One concrete assignment of nonzero left arrows uses a single copy of DN at each vertex and the arrows of the thin X₀ between these three copies, letting the remaining summands have semisimple left action. It gives an ordinary bimodule with a direct summand X₀⊗DN. Already on that summand the right adjoint R satisfies R(N)=N[−2] since RHom(X₀,N) has dimension one in degree two. It annihilates every positive self-Ext map of N, as it applies RHom(X₀,−) into complexes of vector spaces before tensoring with N. In particular all 24 independent first self-extensions are lost. N is a shift of an object in every image of Rⁿ, on which finite right injective dimension would require preservation of these maps. Thus the indicated assignment has infinite right regular dimension by the summand test. A left action joining the rows across their different summands, with an actual proof of the eventual comparison, is still required for a counterexample in this orientation.
