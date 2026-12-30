# Complementary arithmetic levels on one finite interval

Date: 2026-12-08T03:36:48+09:00
Agent: OpenAI Codex, isotropic-orbit discovery assignment.
Status: proved/agent for the stated results and conditional implications, without independent or owner review.

For concrete coprime branches take k=F₁₃. Use a binary tower from a primitive fourth root and a ternary tower from a primitive cubic root, with 13th-power Frobenius in each. Write C_a,C_b for the two copies of k[Z[1/13]⋊Z], K_a,K_b for the two finite-index inductions by the spatial powers 2,3. Put A_j=K_a^j A₀ and B_i=K_b^i B₀. Each initial module is a one-dimensional primitive-root module with time 1. The primitive polynomials x^(2^j)−λ_a and y^(3^i)−λ_b are irreducible. These are the standard scalar arithmetic circles, with disjoint spectra at different levels and one exterior time direction in self-Hom. Use the two independent times. Exterior product makes C=C_a⊗C_b.

The boundary functors J_L,J_R insert the fixed initial spatial coordinate, on the A side at the left, on the B side at the right. At an unpinned endpoint its root time still varies as an independent Laurent-module coordinate. At a pinned endpoint set its root time to 1. The other coordinate retains its whole arithmetic ring. Consider the finite enhanced graph of L,V,R and an isomorphism

    θ: K_a(J_L L⊕V) ≅ K_b(V⊕J_R R).

All displayed mapping formulas use this graph as a homotopy limit of module categories, equivalently its derived chart. The transfer functors commute. The mark H_n has left endpoint A₀⊠B_n, right endpoint A_n⊠B₀, and interior direct sum of A_j⊠B_(n−j) for 1≤j<n. Its edges match the identical modules A_(j+1)⊠B_(n−j) for 0≤j<n. The forward shift uses

    L′=K_b L,    V′=K_a(J_L L⊕V),    R′=K_a R.

After reordering, θ′ is the identity on K_b K_a J_L L and K_a θ on the other block. This sends H_n to H_(n+1), preserves each endpoint pin that was chosen, and has an alternate symmetric description using θ to write V′=K_b(V⊕J_R R).

At different heights every vertex mapping test vanishes by spatial disjointness of ordered level pairs, as does the edge comparison (its total level is n+1). This remains true under arbitrary independent scalar time twists before pinning. At one height the interior and edge tests are U=Λ(α,β), with α,β in degree one, the two clock classes. On a common level the edge actions are isomorphisms on self-Hom: the two scalar time deformations provide the generators on source and output, and independence gives the exterior product. Cancelling along the interior of the interval leaves the fiber of

    U_L ⊕ U_R → U,

with the difference of endpoint inclusions. At an unpinned endpoint U_L or U_R is U. At a pinned left endpoint U_L=Λβ and at a pinned right endpoint U_R=Λα. Thus the unpinned self-Hom is U; the right-pin-only self-Hom is Λα; the two-pin self-Hom is scalar exactly in degrees zero and three. The degree-three generator is the connecting image of αβ at any individual edge. For two endpoint pins the new family consists of 3-spherelike rigid objects; the sole positive degree prevents immediate use as presilting objects.

The common scalar twist on both unpinned clocks, applied to all components, never has nontrivial incidence between different scalars even at the same height: a nonzero map at a vertex or edge would require its ratio to be simultaneously of 2-power and 3-power order. This argument uses the two independent clocks and the restriction to that one-parameter family. It does not rule out incidences in the full two-parameter formal germ.

On the unpinned right endpoint A_n⊠B₀, add a projection p commuting with the two clocks by the derived splitting over the two-time Laurent ring. On H_n take normalized projection to the t_A-fixed line of A_n. The split makes no change to marked Hom: opposite p-colors have disjoint t_A spectra, even across heights, because the complementary finite 2-primary time representation has no eigenvalue 1. At the further shifted mark, the projection is p on the identity coset of K_a R and vanishes on the other one. This is the matrix formula p′=diag(p,0), giving an enhanced successor on the split charts via the graph description. Its rank-one evaluation pR with both clocks detects the entire Λ(α,β) self-Hom by scalar twists. The two-clock Koszul complex on this compact representable gives the uniform probe in the [uniform-probe construction](2026-12-08-033648-presilting-points-from-an-orthogonal-family-and-a-uniform-probe.md). All added scalar tests can therefore be concentrated at this right rank-one evaluation; one need not pin an entire arithmetic block.

For comparison, after first pinning the whole right B-root time and then pinning t_A only on pR, the same boundary computation gives exceptional diagonal and off-diagonal scalar degree two. Indeed on pR the remaining tangent α is detected by the right endpoint restriction; the derived root pin is its ordinary degree-one fiber. A further independent central Laurent parameter tensors these calculations with its scalar circle. A pin on both clocks at pR alone, keeping both full endpoint clocks, gives exceptional diagonal and off-diagonal H^{>0}[−1] for H=Λ(α,β). These are local proper-pair computations.

An additional finite regular comparison is indispensable. At moving interior levels with both coordinates unbounded, the full raw source and target cochains have a double wrong Mackey summand after one leaf extension. Root-only edits leave the corresponding rectangle untouched. The [interior calculation](2026-12-08-033648-a-moving-interior-block-obstructs-the-finite-adjoint.md) gives an outgoing cochain there in a rank quotient by approximating the two twists on their amenable monomial models. Thus none of the endpoint-only choices, nor the finite forward formula, establishes the opposite finite row for the raw prescribed transfer. New constraints should alter the genuine interior comparison.
