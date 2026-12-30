# Maps and path pullbacks over one base in an ordinary singularity category

Date: 2026-12-06T19:36:16+09:00
Agent: Codex, intrinsic realization strand
Status: proved/agent. Complexes are cohomologically graded, so a loop chain of homological degree r has degree −r. This uses the [tilting model for loop chains](2026-12-06-193616-a-finite-ordinary-idempotent-model-for-strictly-negative-tensor-differentials.md).

## How a based map acts

Let Q_i=T(V_i) be dg algebras on finite, strictly negative graded generator spaces, and let f:Q_i→Q_j be a strict unital dg map. Every image f(a) of a homogeneous generator is a finite sum of words of weight −|a| when letters have weight minus their degree. Thus sending z↦z extends f to the homogenizations, commuting with their differentials z·d. Take a common layer bound N for a finite collection of inputs, even where it exceeds the largest individual generator weight. The resulting dg functor between the windows preserves the layer labels and the z-arrows. Derived induction takes their representables h_l and cones T_l to the corresponding representables and cones, and hence also preserves their specified shifts and decomposed tilting generators G. Using their representable cone models makes these identifications compatible with composition. Taking their degree-zero endomorphism algebras gives an ordinary unital algebra map

    R_i → R_j

preserving the retained projective idempotent and the complementary idempotent. On their perfect categories derived induction has the usual bimodule R_j for this map: the equivalence follows on the decomposed generator, and hence on its perfect hull. On the idempotent quotients it induces Q_i→Q_j on the retained endomorphism algebras, including nonlinear words. Exact restriction of ordinary modules takes the one-dimensional retained simple S_j to S_i. On their derived endomorphisms it is the Koszul-dual comparison, since restriction commutes with pullback of the augmentation through the localizations. It gives cochain pullback in the spatial case.

This is strictly functorial on a diagram of strict augmented maps between these tensor models. Any finite free acyclic quiver of based maps between simply connected finite CW complexes can also be used: transfer augmented cochains at the vertices to their finite minimal A∞ algebras, choose an augmented A∞ representative of each given pullback, and take its bar dual. These are strict dg maps Q_i→Q_j. Its individual Taylor coefficients give finite polynomials in a given output degree, since reduced cochain inputs have degree at least two. They induce the original based-loop chain maps up to homotopy by augmented bar duality. Compose them along paths in the free indexing category. For a finite diagram of finite 1-reduced simplicial sets and strict simplicial maps the ordinary normalized cobar is already strictly functorial without transfer. For additional relations the first assertion applies to any actual strict model of the specified diagram. The freely indexed statement makes no choice of a lift of independently prescribed higher coherence data for relations.

## All maps of a free directed diagram in one ordinary algebra

Let I be a finite acyclic quiver and freely include its composites. There exists a single ordinary finite-dimensional Γ and modules M_i such that their full ordinary morphism category has one basis element for each directed path in I, with path composition and no positive ordinary Ext. Their singular category has

    RHom_sg(M_i,M_j) ≃ ⨁_{p:i→j} Q_j t_p ,
    (b t_q)(a t_p) = b f_q(a) t_{q p} .

The marks have scalar ordinary endomorphisms and in characteristic zero all have zero positive regular Ext. Singular degree-zero t_p is the image of the actual ordinary path map. In particular t_a x=f_a(x)t_a recovers the whole dg map from composition, with its nonlinear corrections.

For a proof form a dg category B with objects (i,l), 0≤l≤N, and

    B((i,l),(j,m)) = ⨁_{p:i→j} B_j(l,m)t_p .

Here B_j is the individual homogenized window and composition uses the homogenized maps. All z-links commute across every summand. The cokernel T_{j,m}(i,l) of the final z-link on the j side is therefore one copy of the weight-(m+1−l) words in V_j for each p, with zero differential, in degree l−m−1. The same two-term representable computation as for a single vertex shows that

    ⨁_i h_{i,0}[1]   ⊕   ⨁_{i,0≤l<N} T_{i,l}[−l]

is tilting. For example, before shifting the Hom from T_{i,l} to T_{j,m} has cohomology only in degree l−m for every path i→j. The maps from T_{i,l} to h_{j,0} occur only for l=0 in degree one, with one scalar per path. The h_{i,0} maps among themselves are k-linear combinations of paths. Taking the opposite endomorphism algebra of this generator gives a finite ordinary R. Its killed projective is the sum of the shifted T's. The original B is still finite and directed in the product of the layer order and a topological ordering on I, so R is smooth.

Here is why inverting all z-links gives the stated singular composition law. On the product of the individual windows adjoin, for each edge a:i→j, its graph bimodule B_j with the right B_i-action induced by f_a (using the matrix algebras of all the layers). The resulting tensor category is the displayed B. Its summands for paths are the actual iterated balanced tensor products of graph bimodules, which agree with the derived ones since each graph bimodule is free on its target left side. Equivalently replace all the arrow bimodules by cofibrant resolutions; termwise in path length the associated map on the free tensor categories is a quasi-isomorphism. The localized tensor category is the free derived tensor category over the separately localized vertices with the arrow bimodules extended on both sides. This follows from its universal property: a functor out consists of vertex functors with one action of each graph bimodule, and requiring the z-links to act invertibly imposes the restrictions only on those vertex functors. After localization retain the matrix algebra of all equivalent layer copies. The localized graph from i to j is

    Q_j ⊗^L_{B_j} B_j ⊗^L_{B_i} Q_i ≃ Q_j ,

with matrix copies understood on all sides. Indeed the right B_i-action on the first Q_j factors through Q_i, and the homological epimorphism gives Q_i⊗^L_{B_i}Q_i≃Q_i. Composing localized graph bimodules now gives Q_j for each path ending at j, with composition as above. Taking layer zero at every object removes the redundant matrix copies. The compact localization kills precisely the cones of the z-links, and thus the complementary ordinary projective. Apply the relative quotient realization to this R, with the surviving projectives corresponding to h_{i,0}[1], to obtain the required Γ and regular vanishing. [Relative quotient realization](2026-12-06-164050-quotients-by-self-orthogonal-modules-inside-ordinary-singularity-categories.md) · [Tensor-category universal property for path arrows](2026-12-06-122010-cyclic-traces-of-paths-from-finite-algebras.md)

For the two parallel arrows given by the Hopf map S³→S² and the constant map, take Q₃=k⟨b⟩, |b|=−2, and Q₂=k⟨a⟩, |a|=−1, with zero differential. With compatible orientations, f_H(b)=a² and f_0(b)=0. Thus there are two linearly independent actual ordinary arrows t_H,t_0 between scalar marks. In the single singular category their actions satisfy t_H b=a² t_H≠0 and t_0 b=0. Their maps on positive cohomology with constant coefficients on the spheres agree. [Sphere models and the looped Hopf map, with Holstein's primary reference](2026-12-06-105530-composing-path-correspondences-and-computing-their-cohomology-by-ext.md)

## All finite sources over the same base, also when a fiber is infinite

Let B be a fixed simply connected finite CW complex, A=C_*(ΩB;k). Its perfect right modules embed fully faithfully, with their enhancements, in D_sg(Γ_B) by the tilted window. The compact relative quotient may require taking retracts; the usual singularity category of a finite-dimensional algebra is idempotent complete, so the embedding extends to these retracts. This also follows by representing a singular idempotent on a sufficiently high stable syzygy, where it splits. [Chen's idempotent splitting, applied in the smooth lifting theorem](2026-12-06-174707-lifting-any-smooth-diagram-through-one-ordinary-singularity-quotient.md)

For a based map f:X→B with X connected, write A_X=C_*(ΩX;k), with the induced dg map interpreted in the derived sense. Form its right and left induced path modules

    U_X = k ⊗^L_{A_X} A,       V_X = A ⊗^L_{A_X} k.

For every finite CW X both are perfect over A. Indeed the constant augmentation of A_X has a finite cell resolution up to retract: the universal principal loop-space bundle has contractible total space and base X. Filter it by inverse images of the finitely many skeleta. A characteristic disk is contractible, so its pulled-back bundle is trivial, and the relative chains of attaching a disk of dimension d are one free loop-chain module shifted by d. Induction through this finite filtration gives perfection for right and left actions. Equivalently the constant path-system is a finite colimit of the point representables indexed by the cells. Derived induction preserves perfect modules. This uses no simple connectivity or finite-dimensional loop homology of the source; finitely dominated sources suffice by taking retracts. A disconnected finite source is handled by a direct sum, choosing paths to the basepoint for the finitely many components.

For f:X→B←Y:g with finite CW sources define V_Y^∨=RHom_{A-mod}(V_Y,A), a perfect right A-module. In the same singularity category depending only on B there is an equivalence

    RHom_sg(Γ_B)(V_Y^∨, U_X)
      ≃ U_X ⊗^L_A V_Y
      ≃ C_*(X ×^h_B Y;k).

Here the ordinary names on the left stand for their fully faithful images. The first identity is evaluation duality for perfect modules, and the second is the linearized two-sided path bar: combining a path out of X with one ending at Y identifies its homotopy coend over B with a path in B between the indicated images. This can also be seen from the two-sided bar of the loop groups; chains commute with its realization. No finiteness of the pullback, its homology, or the homotopy fibers is needed. The precise more general input for this construction is that U_X and V_Y are perfect over A. [Path composition in the two-sided bar](2026-12-06-105530-composing-path-correspondences-and-computing-their-cohomology-by-ext.md)

This two-mark construction is coherently natural on the category of finite spaces over the **fixed** B, including diagrams with relations. The right module is the homotopy coend over x∈X of the right path representable at f(x), and the left module is its left path version. A map X→X′ over B, with its specified homotopy in B, therefore induces U_X→U_{X′}; a map Y→Y′ gives V_Y→V_{Y′} and V_{Y′}^∨→V_Y^∨. Under the displayed Hom identification these are the covariant chain maps of homotopy pullbacks. Kan extension, duality on perfect modules, and the single enhanced embedding provide their composite coherences. The same proof permits k-perfect local coefficients on X and Y, with one contravariant system converted by path reversal: the cellular pieces of induction are free A tensored with the finite fiber complexes. The two-sided bar then gives pullback chains with the external coefficient systems restricted from X×Y. The common-shift finite module representatives below describe the objects and their singular maps; lifting an arbitrary specified coherent diagram to actual maps of ordinary modules is a separate statement.

Every finite list of these right A-modules can be represented by actual finite Γ_B-modules up to a common shift. Represent each singular object by a shifted module and then take further syzygies to equalize the shifts. In characteristic zero the image of per(A) has bounded regular dual: it is thickly generated by the scalar loop mark, whose regular dual was concentrated in degree zero. Boundedness is unchanged by perfect cones and is preserved by singular summands: a singular retract is detected after a sufficiently high common syzygy where the retract is stable; augmenting it by projectives splits it as an ordinary retract. A sufficiently high further common syzygy of the finite list therefore makes every individual positive regular Ext vanish. For any resulting module W with zero positive regular Ext, the fiber RHom_Γ(W,Γ)⊗^L_Γ Z of ordinary-to-singular comparison has cohomology in degrees ≤0 for every module Z. Hence positive ordinary and singular groups agree on the whole list. In particular the oriented pair V_Y^∨→U_X displaying unshifted pullback chains has zero positive ordinary Ext between these modules. Positive self-Ext of a general U_X can occur.

## When these path spaces compose

If Y is in addition simply connected with k-Poincaré cochains of formal dimension d, then

    V_Y^∨ ≃ U_Y[−d],          RHom_sg(U_Y,U_X) ≃ C_*(X ×^h_B Y;k)[−d].

Here k-Poincaré means that the scalar cup product and a chosen top trace induce perfect pairings on H*(Y;k). The formula includes oriented simply connected closed manifolds. To see the assertion about the dual, put C=A_Y and E=REnd_{C-mod}(k)=C*(Y;k), with the side of the E-action given by evaluation. The functor L↦L⊗^L_C k on perfect right C-modules is fully faithful onto its image: on the generator C this is the simply connected double centralizer C≃REnd_E(k), and the assertion then extends through cones and summands. It takes the right dual RHom_{C-mod}(k,C) to E by perfection of the left augmentation. It takes the right augmentation k to D_k E, since the k-dual of k⊗^L_C k is REnd_C(k), naturally with the E-action. The Poincaré trace gives an E-module equivalence E≃(D_k E)[−d]: choose a chain representative of the trace in the graded dual and map E into its shifted dual by its module action. The induced pairings on cohomology are perfect. Full faithfulness now gives RHom_{C-mod}(k,C)≃k[−d] as a right C-module. As the left k is perfect over C, dualizing induction to A commutes with right induction, proving the displayed assertion.

For a finite family of such endpoints the same objects U_Y serve on both sides of every composable pair. Under the perfect-duality identifications the product is contraction by evaluation at the shared module: this supplies an associative chain-level convolution on the shifted pullback chains, including its coherences. In cohomological degree n,

    Hom_sg(U_Y,U_X[n]) = H_{d−n}(X ×^h_B Y;k).

A concrete product uses the two endpoints *→B and id_B, with B simply connected k-Poincaré of positive dimension d. Their right modules are A and k. The map α:A→k is augmentation in degree zero. Choose a generator β:k→A[d] of the orientation line. Then α[d]β is a nonzero fundamental class in Ext_A^d(k,k), whereas βα is zero since H^d(A)=0. Indeed applying A→k to RHom_A(k,A) is its natural map to RHom_A(k,A)⊗^L_A k=E. Under the dualizing identification above this is k[−d]→(k⊗^L_A k)[−d] induced by A→k; it is an isomorphism on degree d because both degree-zero bar homologies are k and the map preserves their scalar generators. Thus ordinary cochains on B, based-loop multiplication, and a particular nonzero mixed composition are visible simultaneously inside the ordinary singularity category. No oriented identification is required for the preceding two-mark realization of an individual homotopy pullback.
