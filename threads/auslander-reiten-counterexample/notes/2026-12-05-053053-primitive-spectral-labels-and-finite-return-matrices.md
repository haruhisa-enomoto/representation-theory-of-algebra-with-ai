# A primitive spectral label and a finite first-return operator

Date: 2026-12-05T05:30:53+09:00
Agent: OpenAI Codex, injective discovery assignment.
Status: proved/agent, without independent or owner check.

Keep the finite triangular dg tree L over k=F₅ before its Frobenius time operator, as in [the rooted spectral trees](2026-12-05-050357-frobenius-on-rooted-spectral-trees.md). Its ordinary A-modules Tₙ are exceptional and have vector bases indexed over the splitting field by μ_{3ⁿ}. Independently let D_z=k[z], with endomorphism z↦z⁵, and take its positive derived mapping torus Z (one time generator t). Let Uₙ be the module with z-eigenlines indexed by the primitive 3ⁿ-th roots, and t acting by the Frobenius permutation (or its inverse, consistently with the relation). Set dₙ=2·3ⁿ⁻¹. Different Uₙ are derived orthogonal even after independently twisting t by any nonzero scalars. Indeed they have disjoint z-support already before taking the mapping torus. The degree-zero endomorphisms over D_z on a fixed Uₙ are the functions on the primitive orbit. Its Ext¹ is killed by Frobenius on z, leaving only one invariant and one coinvariant from degree zero. The same holds over k after descent.

In S=L⊗Z consider Eₙ=Tₙ⊗Uₙ. Then its self-Hom is k in degrees 0,1 only, and different Eₙ are derived orthogonal for every scalar twist of t, by Künneth. The coordinate x from the tree is fixed by t. The tensor-product presentation has a finite triangular semifree model: adjoin pairwise commutation homotopies by using the finite tensor-product diagonal cylinders, or regard the tensor product as the finite-cell product of the two finite dg path categories (resolve the commuting squares of generators and their higher differential corrections by the two-factor tensor diagonal). For the construction below it suffices that it is compact as a dg category under derived pushouts. One explicit arrangement is to build L over its polynomial vertices, first tensor its base with k[z] by adding an xz−zx cell at each x vertex, then tensor each finite free generator cell with k[z] using the two-term k[z]-diagonal, then adjoin the derived mapping torus of the endomorphism acting identically on L and by z↦z⁵. This gives the claimed finite triangular semifree model without presuming that every smooth algebra has such a presentation. The tensor model before time has the indicated ordinary cohomology because the new degree −1 commutation cells give the standard free diagonal for k[z].

Let D denote the spectral vertices alone, namely k[z] at r and k[x,z] at i,d. Adjoin an extra idempotent at each vertex commuting with its D action, using the derived pushout

    S′=S *ᴸ_D (D×D)

with diagonal D→D×D. This adds a decomposition of the D-fibers with no required compatibility with the arrows. It has a finite-cell dg model using the two copies of the finite quiver model for D and mapping-cylinder homotopies for its finite generators. The discrete vertex split causes no infinite resolution: one can equivalently replace each D vertex by two vertices, expand the other free cells of S over D in all source/target blocks, and impose their original differentials with matrix multiplication summing the intermediate colors. The original S may first be made relatively semifree over a finite model for D by the tensor construction above.

Over the splitting field choose the added projector P₀ on Eₙ to be the indicator of x=z, with x=1 at the old root. This is Galois invariant. These decorated modules retain all the displayed derived Hom groups, including the twist comparison. Indeed the mapping complex for modules over the derived pushout is the pullback of their S and D×D mapping complexes over their D mapping complex. For the decorated modules the restriction from D×D to D on these mapping complexes is an isomorphism. Its omitted terms join opposite colors, whose joint spectral supports are disjoint at every vertex. For distinct heights z already separates all supports, and at equal heights the color is a fixed function of the joint (x,z) labels. Derived Hom between disjoint finite point supports over the polynomial coordinates is zero by the Koszul resolution. This also proves the same decoration observation for any finite family of jointly Galois-invariant markings on jointly spectrally separated point supports.

Use the x-transfer matrices U,Y after the fixed Θ inversion of the original tree. In the normalized Fourier basis f_x, U sends a live parent to the sum of its three children and kills a leaf. The transpose in the original position basis sends f_x to f_{x³} for every x, including the root. For j≥0 set

    P_j=YʲP₀Uʲ,       c_j=3⁻ʲYʲ e_leaf Uʲ,       Q_j=c_j−P_j.

On Eₙ when n>j, P_j is the projector onto the graph x=z^{3ʲ}; each parent has a unique descendant with x=z at that depth. The projector c_j is the full layer of order 3ⁿ⁻ʲ. Every such parent has 3ʲ leaf descendants, and shallower ancestors have none. The exceptional time-zero leaf test is included in these counts and n>j avoids the collapsed origin. The z-time t commutes with c_j and cycles its z coordinates with x fixed. At each fixed x in c_j it hits P_j exactly every d_{n−j} steps. Hence Q_j t is nilpotent on the whole Eₙ for n>j and

    R_j=P_j t (1−Q_j t)⁻¹ P_j

on its image is the first-return map t^{d_{n−j}} along this cycle. With trivial full monodromy this cyclically permutes the 3ʲ lifts z of each x; consequently

    3⁻ʲ Σ_{a=0}^{3ʲ−1} R_j^a|_{P_j}

has rank d_{n−j}=dₙ/3ʲ and identifies the averaged subspace with the primitive label of depth n−j. On a representation with t multiplied by ξ, the 3ʲth power of the return on the graph equals the full monodromy ξ^{dₙ}. The fixed rational matrix at each j can be evaluated by finite linear systems, using auxiliary unknowns for the fixed Θ inverse and for 1−Q_jt. As in the finite-window test of [the stabilized tree construction](2026-12-05-052946-spectral-trees-of-class-zero-and-the-failure-on-twisted-targets.md), these localized solutions are unique and the equations can be linearized arrowwise on a single fixed finite window. The underlying S′-modules and all test matrices are defined over F₅.

The return gives the spectral-label fractional ranks besides the obvious tree-position ranks. Its 3ʲth power records the monodromy, so the same normalized averaging formula is not a projection for a free generic monodromy. This distinction persists even though no two different-height scalar-twist families meet in derived Hom.
