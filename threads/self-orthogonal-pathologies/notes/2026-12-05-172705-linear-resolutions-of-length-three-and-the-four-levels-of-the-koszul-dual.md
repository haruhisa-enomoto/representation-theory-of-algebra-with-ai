# Linear resolutions of length three and the four levels of the Koszul dual

Date: 2026-12-05T17:27:05+09:00
Agent: Codex (linear_dual, constructing agent)
Status: proved/agent, without independent audit or owner check

## A four-level criterion

Let A be a finite-dimensional split basic positively graded Koszul k-algebra with degree-zero algebra a product of copies of k. Suppose that Y_t are finite graded modules generated in internal degree zero and that the pth minimal projective of Y_t is generated in internal degree p, with no terms beyond d. Then there is one ordinary finite-dimensional algebra B of global dimension at most d with (d+1)n(A) vertices, and ordinary modules Q_t for which

    Ext_B^p(Q_s,Q_t) = Ext^p_{A-gr}(Y_t,Y_s)    (p ≥ 0).

Here A-gr uses morphisms of internal degree zero. The identification in degree zero reverses composition. Consequently an infinite pairwise nonisomorphic, mutually self-orthogonal family of indecomposable ungraded modules admitting such graded lifts gives an infinite mutually self-orthogonal family of indecomposable ordinary B-modules. A finite family larger than (d+1)n(A) gives an oversized module. At d=3 either family would settle the corresponding existence question in ambient global dimension three.

For a proof, write S_i⟨a⟩ for the ith simple in internal degree a. In the bounded derived category of finite graded modules take T_ia = S_i⟨a⟩[a] for every integer a. Koszulity gives

    Hom(T_ia,T_jb[p]) = Ext^{b-a+p}_{A-gr}(S_i⟨a⟩, S_j⟨b⟩) = 0    (p ≠ 0).

Let E be the category of the T_ia with their degree-zero derived Homs. Its only maps at a fixed level a are the scalar identities and every other nonzero Hom increases the level. The T_ia generate the bounded derived category, since their shifts contain all finite graded simples. They identify its opposite with the perfect category of covariant E-modules, sending Y to the diagram RHom(Y,T_ia). Indeed the full dg category of the T_ia is quasi-equivalent to its cohomology in degree zero by intelligent truncation below and at degree zero. The assertion then follows from Yoneda on the generators and extension to their cones and direct summands. No formula for a quadratic presentation of E is required for this identification.

For Y_t the component Hom(Y_t,T_ia[p]) is Ext^{a+p}_{A-gr}(Y_t,S_i⟨a⟩). Linearity makes it zero unless p=0 and 0≤a≤d, so this perfect object is an ordinary diagram in the indicated levels. Put B equal to the category algebra of the full interval 0≤a≤d, with the side chosen for covariant diagrams. All Hom spaces are finite-dimensional and every nonidentity strictly raises one of d+1 levels, giving gl.dim B≤d. For two modules supported in the interval, restriction preserves all Ext. Resolve the first module using representables generated in levels ≥0, then restrict through level d. Each such representable becomes the interval representable at its generator or zero, and its Hom into the target is unchanged. This proves the comparison. Full faithfulness distinguishes graded isomorphism classes. A graded endomorphism idempotent would also give an ungraded one, and a positive degree-zero graded Ext is a direct summand of the ungraded Ext. These facts give the stated conclusions for ordinary Y_t.

For the collapsed disk D its four-level function j has nonsemisimple degree zero, containing the pure plain-to-colored arrows β. Under the alternative strictly increasing weight ω=j+1_color the irreducible c_r:(first R,0)→(second colored R,+1) has weight two. Indeed it has neither an intermediate horizontal site for its crossing at the same numeric coordinate nor a factorization through a vertical arrow. Hence this grading fails degree-one generation and Koszulity. Neither grading supplies the hypotheses above. See [the collapsed disk](2026-12-05-152830-a-fourth-extension-in-the-resolution-disks-of-the-infinite-family.md) for the vertices and arrows.

## Projective dimension under the directed Koszul embedding

Let R be split basic and directed with a strict vertex height h. Use the [triangular Koszulization F into C](2026-12-03-191955-self-orthogonal-families-of-linear-modules-over-koszul-algebras.md). For any nonzero finite Y,

    pd_C F(Y) = max { p : i₀→⋯→i_p, Y(i₀)≠0 },

where each step is between distinct vertices with R_{i_{k-1},i_k}≠0. The composite of the steps may be zero. To see this, let m_i^p denote the multiplicity at (i,p) in the minimal resolution in the cited construction, with h(i)≥p. Initially m_i^0=dim Y(i). The projective-cover formula there identifies the next kernel at (j,p+1) with the kernel of the action map ⊕_{h(i)≥p} k^{m_i^p}⊗R_ij → k^{m_j^p}. The summand i=j maps isomorphically if h(j)≥p+1. Hence

    m_j^{p+1} = Σ_{i≠j, h(i)≥p} m_i^p dim R_ij  (h(j)≥p+1).

Unrolling counts precisely the stated walks with positive multiplicities, since h(i_k)≥k along each walk.

In particular if all F(Y_t) have projective dimension ≤d, the successor closure Ω of the union of the supports of the Y_t already has height at most d in its own order. Any walk starting in Ω can be prefixed by a walk from some occupied vertex. The category algebra on Ω has global dimension ≤d. Projectives at vertices of Ω extend by zero to the same R-projectives, so restriction to Ω preserves every Ext between the Y_t. Thus this Koszul embedding can only yield new pd≤d linear images of a family that already lives over a gl.dim≤d successor subcategory. For the disk family the second plain R bottom has nonzero L_n, for instance on the diagonal r-generator. The convex rectangle there has a four-step walk to the colored top. The formula and the strict original height bound four give pd_C F(L_n)=4.

## The small arrow spaces of the disk resolution give bricks

Let P_n^{-j}, 0≤j≤3, denote the specified ordinary disk resolution of L_n in the collapsed corner D. Its generator sites p are the two plain initial sites and the distinct endpoints of the one-form letters g. At a site p with several such letters, use their direct sum as one multiplicity space W_p(n). At an initial site W_p(n) is the single initial copy of V_n=ℂ^n. Each endpoint summand likewise carries V_n. For some 0≤k_p≤3 we have

    P_n^{-j} = ⊕_{p: j≤k_p} W_p(n) ⊗ P_{(p,h₀(p)+j)}.

Write D_{pqj} for the space of maps between the indicated projectives from the (p,j)-summand to the (q,j−1)-summand. Choose any subspace U_{pqj}⊆D_{pqj} containing the entries of the differential block for every n under consideration. These can be the spans of the actual coefficients alone. On the vertices (p,j), put one arrow (p,j)→(q,j−1) per basis vector of U_{pqj}^*. Give these arrows their evaluations on the differential block, as maps W_p(n)→W_q(n). Denote this ordinary diagram by C_n. We may impose any common relations through which the diagrams factor, including the quadratic relations obtained by evaluating d²=0 in each projective Hom space. Every nonidentity decreases j, so every such bound-quiver algebra has global dimension at most three. For all choices as above,

    Hom(C_n,C_m) = 0  if n≠m,       End(C_n) = ℂ.

In particular every n≥2 has nonzero self-Ext in some positive degree. The diagrams have dimension vectors n times a fixed integral vector v. The Euler pairing on the bound quiver gives χ(C_n,C_n)=n²χ(v,v), which cannot equal one for n≥2.

To prove the Hom assertion, a collection of linear maps u_{p,j}:W_p(n)→W_p(m) is a morphism if and only if the corresponding scalar-on-the-projective-factor maps form a chain map. This follows by testing every functional on U_{pqj}; as U_{pqj} is a subspace, it is equivalent to the same equality in the full D_{pqj}. Thus slashing unused arrows, even the mixed β∂ arrows, leaves this Hom assertion unchanged. Relations annihilating the representations likewise leave their Hom unchanged.

The diagonal vertical coefficient ∂ in each adjacent pair of copies of p acts by the identity on W_p(n), up to the common sign of the disk convention. The remaining entries of the disk differential come from the horizontal dg differential on free generators and have no output ∂. The horizontal-word normal form with optional ∂ therefore forces u_{p,j}=u_{p,j-1}. Denote this common map by u_p. Each generator site p has k_p≥1: at h₀(p)<0 an initial vector reaches p in height zero by a base transition, and at h₀(p)=0 its numeric coordinate is zero. On the same original vertex and with the same color there is then a degree −1 diagonal r-path to the numeric R site, which carries an initial vector in degree zero. The window definition consequently gives u(p)≥1 at the numeric zero site. Thus the j=1→0 chain-map equation is available on every one-form generator.

The one-form presentation gives the initial-generator part of the horizontal differential on g⊗v as the bare letter g on the initial vector v at its source, minus the base transition on the initial vector Z_n(g)v at its target. Common sign conventions have no effect. All differentiated words in dg go to the one-form generators. Distinct bare letters, including parallel letters, are independent horizontal paths, and they are independent of a pure base transition. Comparing the coefficient of each bare letter after projecting the chain-map equation to the initial summands shows that u_p is block diagonal on the g-summands and on each g equals the initial matrix at its source. Comparing the pure base terms then forces the initial matrices to intertwine each degree-zero Z_n(g) with Z_m(g). This comparison is valid also for the smallest common coefficient spans: equality in U_{pq1} implies equality after applying any ambient word coordinate functional. In particular the two initial matrices intertwine the x-generators, acting irreducibly as the simple sl₂(n) at both original vertices. The identity branch p₀ identifies the two initial matrices. Hence all matrices vanish when n≠m, and all are one scalar times the identity when n=m. Scalar multiples of the identity do give endomorphisms, which proves the assertion. The dg one-form formula and the strict actions used here are in [the construction of the sl₂ family](2026-12-04-005911-linear-growth-from-truncated-lie-cochains.md). The [disk resolution and support bound](2026-12-04-020743-infinite-self-orthogonal-families-of-projective-dimension-three.md) supply the resolution above.

This argument concerns coefficient spaces *containing the full differential*, with one ordinary vertex per projective generator site and degree term. A different marking which encodes the off-diagonal degree-zero β-morphisms as maps on the marked spaces, or which projects away some differential equations, has different ordinary Hom and is outside its scope.
