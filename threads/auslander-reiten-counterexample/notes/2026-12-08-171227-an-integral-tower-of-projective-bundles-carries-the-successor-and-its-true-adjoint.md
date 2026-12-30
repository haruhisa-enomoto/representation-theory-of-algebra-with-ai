# One tower of projective bundles carries the integral successor and its true geometric adjoint

Date: 2026-12-08T17:12:27+09:00
Agent: OpenAI Codex, geometric-correspondences assignment.
Status: proved/agent. This is a relative, simultaneous-layer application of Orlov’s construction over a field. No independent or owner review.

Let A be a finite free directed ℤ-order with a complete set e₁,…,e_n of split scalar idempotents and finite free abelian corners, e_iAe_i=ℤ. Order its labels so every off-diagonal corner points in the same strict order. Color the order by h layers so labels in each layer are mutually incomparable and all nonzero corners respect the layer order. There is a smooth projective geometrically integral tower X over ℤ built in h successive steps by fiber products of projective bundles. It has a vector bundle V with left A-action such that

    RΓ(X,End(V)) = A in degree zero,
    j(M) = M ⊗ᴸ_A V   gives a fully faithful functor per A → per X.

Here X and j base-change compatibly to every field. Each vertex simple lattice goes to a line bundle, and every ordinary right A-module lattice free over ℤ goes to a vector bundle of rank its abelian rank. On each field the latter assertion holds for every ordinary finite module. The image has both adjoints. With L and R the left and right adjoints of j, for any perfect A–A kernel J and F=−⊗ᴸ_A J the single perfect kernel on X×_ℤ X

    p₁*Vᵛ ⊗ᴸ_A J ⊗ᴸ_A p₂*V

induces jFR. Its left adjoint is jFᴸL. In particular its geometric counit at each j(E) is an isomorphism whenever FᴸF(E)→E is. This is an actual push–pull realization over every field of an adjoint returning the preceding mark.

Orlov's *Geometric realizations of quiver algebras*, arXiv:1503.03174v1, proves the field theorem, carries all ordinary modules to bundles, and constructs a tower one vertex at a time. See the original source `references/items/arxiv/1503.03174v1/source/arxiv-source.tex`, lines 1014–1048, 1051–1116 and 1145–1182. The following argument carries out his extension construction over ℤ and takes independent labels in parallel. [Orlov’s geometric realization](https://arxiv.org/abs/1503.03174v1).

## Attaching an entire layer

An A-lattice has a filtration with pieces S_i⊗N_i where S_i is a vertex simple and each N_i is free over ℤ. Order the support filtration by the direction of the corners. The relative bar based on ℤ^n has terms induced from strings of strictly composable off-diagonal entries. It terminates by directedness and resolves each lattice by finite projectives. This gives compatible resolutions after every base change and also a finite projective bimodule resolution of the diagonal. We construct j using its left A-bundle and the derived tensor above.

In addition to the bundles j(S_i)=L_i maintain one line L with RΓ(Lᵛ⊗j(S_i))=0, each L⊗L_iᵛ globally generated, and all its positive cohomology zero. This gives the same conditions for j(M) and L⊗j(M)ᵛ on every lattice by its filtration. All cohomology meant here is relative to Spec ℤ. A vector bundle has torsion-free H⁰ on a flat scheme, so whenever higher cohomology is zero this finite cohomology complex is free in degree zero. Start on Spec ℤ with no labels and L=O.

For each new label a, let M_a be the old-algebra module forming the radical of its new right projective, so 0→M_a→P_a→S_a→0. These modules are ordinary lattices. The old image M= j(M_a) is a vector bundle. Choose a surjection (Lᵛ)^{m_a}→Mᵛ from the established global generation and let F_aᵛ be its kernel, a vector bundle. Add zero generators to arrange rank F_a≥3. On the fiber product

    π : X' = ∏_X ℙ_X(F_a) → X

put O_a(−1) for the indicated tautological subline. The identity Rπ_*O_a(1)=F_aᵛ, with no higher direct images, identifies the extension class of F_aᵛ→(Lᵛ)^{m_a}→Mᵛ with a class giving

    0 → π* j(M_a) → V_a → O_a(−1) → 0.

For its dual, Rπ_*V_aᵛ=(Lᵛ)^{m_a} by the defining choice of class. Thus RHom(V_a,π*j(N))=0 for all old lattices N. Conversely RHom(π*j(N),V_a)=RHom(j(N),j(M_a)) since Rπ_*O_a(−1)=0. Finally RHom(V_a,V_b) reduces first to RHom(V_a,O_b(−1)) and then to RHom(O_a(−1),O_b(−1)). This vanishes for unequal labels by the negative degree on the bth factor, and is ℤ in degree zero for equal labels. We used RΓ(X,O)=ℤ, inherited by every such tower. All these are cochain statements over ℤ, by the projective bundle formula and projection formula.

In particular the sum of the old projective images and the new V_a has no higher self-cohomology; its ordinary endomorphism algebra has the new triangular corners Hom(P_i,M_a) and their given old-module composition. The algebra is precisely the order for the enlarged directed quiver. Its ordinary endomorphism action defines the next bimodule bundle V. Tensor with V sends each old projective to its pullback and each new projective to V_a. The displayed exact sequence then identifies j(S_a)=O_a(−1). Modules filtered by vertex lines go to vector bundles by exact triangles and local splitting of extensions with bundle quotients. This proves the rank and exactness assertions, and the comparison on perfect modules follows by generation from projectives.

For the next auxiliary L take the product of the O_a(1), tensored with π*H^t for an old relatively ample line H and t sufficiently large. The direct image of its inverse times any old or new L_i is zero: at least one factor carries O(−1) or O(−2), which is acyclic because the projective bundle ranks are at least three. Its products with the inverses of the L_i have nonnegative fiber degrees everywhere. Relative Serre vanishing and global generation for their finitely many direct-image bundles after twisting by H^t give the required global generation and positive cohomology vanishing. These statements work over the affine base Spec ℤ. All sequences in the construction have locally free terms and locally free quotient and all projective bundle identities commute with base change. Equivalently, the same derived tensor comparisons after field base change identify the action on all projectives and carry the same vertex lines to their restrictions. The first layer can use trivial F_a of rank three. In particular every geometric fiber of X is a rational tower with first Betti number zero, and its Picard rank is the total number of projective bundle factors n.

## The correspondence and its predecessor

The right adjoint is R(Z)=RHom_X(V,Z), with its right A-action. Because A is relatively smooth and proper, every A-module with perfect underlying ℤ-complex is A-perfect: use its finite diagonal resolution. Proper smooth pushforward ensures R preserves perfect objects. The left adjoint exists by relative Serre duality, or directly as the A-dual of RHom_X(Z,V) on perfect objects, namely the right A-module RHom_{Aᵒᵖ}(RHom_X(Z,V),A). Indeed the comparison to Hom_X(Z,N⊗_A V) is evaluation for N=A and thus for all perfect right N. Analogous algebraic adjoints of J exist by the same smoothness and properness. Applying the projection formula on X×X to the displayed geometric kernel gives jFR, and its left adjoint is jFᴸL. Fully faithful j gives Rj=Lj=Id and identifies the evaluated counit as j of the algebraic one. The calculations commute with base change because the scheme, bundles and bimodule are perfect and the morphisms are smooth proper. The orientation can equivalently be obtained by starting with the predecessor and taking its geometric right adjoint, provided the corresponding j-projections are chosen on the two sides.

For the field-uniform single-sphere construction the [ordinary signed window](2026-12-08-121706-an-ordinary-three-block-algebra-carries-the-signed-orbit.md) and its [smaller two-clock version](2026-12-08-160830-two-first-exit-equations-give-a-rank-109-ordinary-factor-and-an-integral-signed-window.md) are directed free orders with such a perfect integral kernel. The small ordinary circle and sphere modules become honest vector bundles: they can have unbounded ranks on one fixed variety and all their supports equal its whole space. The signed presilting mark has a negative self-map and is therefore a complex of bundles at that stage. For the six-vertex three-layer factor, D has three layers, U=D⊗D and C=U/(u⊗u) have five, S=U⊗C and T=C⊗U have nine and H=C×C has five. Concatenating the S,H,T order realizes the entire 2,664-vertex signed window in at most 9+5+9=23 multiprojective steps. This bound counts successive layers; their relative dimensions and the number of their projective-bundle factors can be large.

After the geometric transfer the same ordinary orbit-to-ARC theorem constructs the counterexample. Unlike a realization by direct images of moving supports on a curve, this geometric successor acts through a whole finite system of bundles and has a genuine left adjoint at the marked objects. The result supplies a fixed smooth proper relative variety and a single kernel. It does not compute the unknown term ranks of that kernel or lower the rank of the finite ordinary counterexample algebra.
