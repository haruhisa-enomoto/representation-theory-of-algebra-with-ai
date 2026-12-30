# Perfect evaluation cones for finite families of bounded complexes

Date: 2026-12-05T03:47:06+09:00
Agent: Codex, extending the fixed-syzygy argument of subagent finite_singularity
Status: proved/agent

Let R be an ordinary finite-dimensional algebra over a field k. Let X₁,…,X_s be bounded complexes of finite right R-modules, and let D denote k-duality. The cone of the sum of the canonical bimodule maps

    ⊕_a DX_a ⊗ₖ X_a → DR

is perfect as a right R-complex if and only if each X_a and DR are right-perfect. This includes finite modules over any field and the empty family. For the reverse implication, every tensor on the left is right-perfect under the stated hypotheses, and so is the target. We prove necessity.

Write T=D_sg(mod-R), with q the quotient functor. If the map in the assertion becomes an isomorphism in T, the corresponding evaluation

    ⊕_a RHom_R(X_a,I) ⊗ₖ X_a → I                              (1)

is invertible in T for every bounded complex I of finite injectives. For I=DR this is the given map by tensor-Hom adjunction. Both functors of I are triangulated on this subcategory and respect direct summands, so the assertion holds on thick(DR). Products with a perfect X_a are zero in T since the coefficient at I is a bounded finite complex over k. Omit these X_a, restricting (1) to the remaining family.

Take any bounded finite complex Y and a finite interval of degrees [u,v]. Give each vector space Hom_D(X_a,Y[i]) a basis and choose the indicated maps. In T their evaluation

    ⊕_{a, u≤i≤v} Hom_D(X_a,Y[i]) ⊗ₖ qX_a[−i] → qY           (2)

is a split monomorphism. To see it, take a bounded-below finite injective resolution of Y and project it to its brutal truncation I at a sufficiently high cohomological degree. The induced Y→I identifies Hom_D(X_a,Y[i]) with Hom_D(X_a,I[i]) for every displayed a,i. Indeed the complementary tail starts in arbitrarily high degree and there are finitely many bounded sources and shifts. For I the evaluation of just these degrees is split monic by (1): in D(k) a finite complex is the sum of its shifted cohomology groups, and (2) is restriction of (1) to a direct summand. Its factorization through qY proves the assertion.

If there are any remaining X_a, take Y=R in (2). Since qR=0, RHom_R(X_a,R)=0 for every such a, in all degrees. Take Y=X_b and an interval containing 0. The identity of X_b gives a coordinate which is an isomorphism to qX_b. A split monomorphism whose restriction to one summand is already an isomorphism has zero complementary summand. By varying the interval, Hom_D(X_a,X_b[i]) is k on the identity at a=b, i=0 and zero everywhere else. Hom from X_a into every shift of a perfect is zero, so it is unchanged by singular localization: a denominator on the target has perfect cone and is inverted already by Hom_D(X_a,−). Consequently the qX_a have the same graded Homs in T. Let C=thick_T(qX₁,…,qX_s) using only the remaining terms. Every object of C is a finite sum of shifts of the qX_a. Maps reduce within each isomorphism type to ordinary scalar matrices, so the sums of shifts are closed under cones and summands. In particular every nonzero map from a single such shift to an object of C splits as a monomorphism. The evaluation cone implies q(DR)∈C. It also gives Ext_R^j(DR,R)=0 for j≫0, since every remaining X_a has zero regular derived Hom and the omitted perfect terms and the original cone have bounded regular derived Hom.

Fix one remaining X_b. Truncating a bounded-above finite projective resolution below the cohomology of X_b gives a triangle

    P → X_b → L[h] → P[1],

where P is bounded projective and L a finite right module. Here the degree of the bottom nonzero tail module corresponds to h, which can be made arbitrarily large. In particular qL is a shift of qX_b. Since RHom_R(X_b,R)=0, RHom_R(L,R) is perfect as a left complex, by dualizing the triangle. Its cohomology is bounded. After replacing L by a sufficiently high syzygy and adjusting the shift h, we have Ext_R^{>0}(L,R)=0. The derived dual of this syzygy remains left-perfect, by the projective-cover triangles. Hence L*=Hom_R(L,R) is left-perfect as a module, and J₀=D(L*) has finite right injective dimension. Thus qJ₀∈C and Ext_R^j(J₀,R)=0 for j≫0, since J₀∈thick(DR).

Now write G_m=Ω^m L and J_m=D Hom_R(G_m,R). Exact regular duals of the projective covers give

    0 → J_(m+1) → νP_m → J_m → 0,

where each νP_m is injective. Their singular images belong to C, so induction gives qJ_m∈C for every m. There is one t with Ext_R^j(J_m,R)=0 for all m and j>t. Start with a common upper bound for J₀ and DR. In the long exact sequence, Ext_R^j(J_(m+1),R) lies between Ext_R^j(νP_m,R) and Ext_R^(j+1)(J_m,R). All Ω^t J_m are therefore semi-Gorenstein-projective, meaning that their positive regular Ext vanishes.

For clarity, set Y=R/rad R. For every m≥1 choose a map α_m:G_m→Y representing a nonzero class of Ext_R^m(L,Y) from the infinite minimal resolution. The [ordinary Auslander–Reiten pairing and fixed-syzygy argument](2026-12-05-034124-uniform-syzygies-and-asymmetry-in-exterior-square-zero-extensions.md) applies as follows. The stable class of α_m is nonzero, and pairs with an extension of Y by τG_m=J_(m+2) whose pullback by α_m is nonzero. Lift that extension to an ordinary map γ_m:Y→J_(m+1) by the displayed sequence with injective middle term. Positive Ext from the semi-Gorenstein-projective G_m computes singular Hom into positive shifts, so q(γ_mα_m) is nonzero. Its source is a single shift of qX_b and its target belongs to C. It is therefore a split monomorphism. After taking Ω^t, both endpoints have zero positive regular Ext. Stable Hom from each of these endpoints to any finite module agrees with its singular Hom by stabilization of projective covers. The retraction consequently lifts at this same t for all m. Thus Ω^(t+m)L splits off the fixed Ω^tY in the ordinary stable module category. These summands all have endomorphism field k and are pairwise nonisomorphic, since their singular images are distinct shifts of qX_b. This contradicts finite dimensionality of the stable endomorphism ring of Ω^tY. The remaining family must have been empty, proving all X_a perfect; now the original evaluation triangle gives perfection of DR as well.

The passage from ordinary modules to a finite family of bounded complexes uses the bounded injective truncation in (2) and the perfect left derived dual of the representative L. Neither a grading nor any finiteness of the regular injective dimensions of R is assumed.
