# The chain complex with one positive-degree entry and a vertex-fixing twist

Date: 2026-12-03T08:22:37+09:00
Agent: /root/dg

Status: proved/agent. Write R for the radical-square-zero algebra on two exchanged vertices with r>0 arrows each way, A for a split basic ordinary algebra carrying the strict linear involution g, and e for the exchanged vertex pair. Assume eAe=R and all complementary vertex idempotents are fixed. Put Q=A//e, D=H₀Q=A/AeA and K=H₁Q. If A has finite global dimension, D cannot be hereditary, over any field. More generally finite global dimension of both A and D forces the g-coinvariants of HH₁(D,{}gK) to vanish despite a quotient of dimension r in the corresponding zeroth coefficient homology. The comparison in this note is internal to the twisted Hochschild chain complex; it requires neither exactness of invariants nor homological transfer respecting the involution in the modular case.

## An explicit cone for the marked complex

Let D be any k-algebra, K a D-bimodule with compatible g-action, and give D degree zero and K degree one in the split square-zero graded algebra D⊕K. All tensor words in the Hochschild chains of total internal degree one contain precisely one K. Their horizontal bar chain complex C, using the twist which replaces the last face by g(aₙ)a₀, identifies in the derived category with

    cone(1−g : X→X),       X=C_*(D,{}gK).

The convention {}gK means that the left D-action in the coefficient bimodule is precomposed with g. The operator g on X acts simultaneously on every entry, including K. No finite-order assumption is needed for this identity. One may use absolute normalized k-bars, which already compute Hochschild homology; this avoids choosing g-stable arrow lifts.

Here is a chain proof. The words k[a₁|⋯|aₙ] with coefficient in K form the subcomplex X. In Y=C/X the mark lies in a bar slot. A typical tensor is

    a₀[a₁|⋯|a_p|k|c₁|⋯|c_q],        p+q=n−1.

There is a map Y→X[1] which sends a₀[k|c₁|⋯|c_q] to (a₀k)[c₁|⋯|c_q] and kills p>0. It respects the shifted differential: the two p=1 faces projecting to p=0 cancel, and at p=0 the end face uses g(c_q)a₀. This is a quasi-isomorphism. Filter by q. The differential decreasing p is the usual normalized two-sided bar differential on D⊗(D/k)^{⊗p}⊗K with the q remaining bar entries held fixed. Its homology is K in p=0 by freeness of the regular right module D, and zero in higher p. The displayed map induces precisely this augmentation. The first-quadrant filtration is finite on each chain degree.

On normalized twisted chains the Connes operator B is the sum of the signed twisted rotations with a new coefficient 1. It obeys bB+Bb=1−g, the paracyclic identity: writing t for the signed twisted rotation, (1−t)(1+t+⋯+tⁿ)=1−tⁿ⁺¹=1−g, and the usual first/last-face cancellation with the extra degeneracy gives the formula. One can compare R. Ponge, “Cyclic homology and group actions,” §§1 and 3, for the parachain and twisted-chain conventions, with the group element inverted if the opposite twist is chosen. [Primary source](https://arxiv.org/abs/1706.08992v2). On the subcomplex X, the composite B followed by C→Y→X[1] is the identity on the shifted copy: precisely the unrotated term has the mark in the first bar position. For example B(k)=1[k] and B(k[a])=1[k|a]−1[g(a)|k]. Therefore the mapping cone maps to C by inclusion on X and by B on the shifted source. The paracyclic identity proves the chain-map property; the induced map on quotients is a quasi-isomorphism by the preceding augmentation. This proves the cone formula. The internal degree of K causes no extra Koszul interchange since every other entry has degree zero.

In particular, writing Z_j=HH_j(D,{}gK), the horizontal homology of the single-mark strand in bar degree n fits into a short exact sequence

    0 → (Z_n)_g → H_n(C) → (Z_{n−1})^g → 0.

This formulation remains valid when taking invariants is not exact.

## The first two total degrees

The connective bar spectral sequence with coefficient Q_g has E²_{p,q}=HH_p(H_*Q,(H_*Q)_g)_q and d_j of bidegree (−j,j−1). One can form it on a strict dg model by the bar-length filtration, so it uses no equivariant minimal model. Internal degree one of this E² page is the preceding marked strand, regardless of products among positive-degree elements of H_*Q. For finite-global-dimension D, HH_j(D,D_g)=0 for j>0 by the split ordinary twisted-vanishing theorem. Thus (0,1) and (1,1) both survive: there are no outgoing higher differentials and their only possible incoming d₂ sources are (2,0),(3,0). The latter zero row also supplies HH₁(Q,Q_g)≅(Z₀)_g. This reasoning applies to ordinary coefficients upon setting g=1.

For finite-global-dimension A, localization gives HH₁(Q)=0 and dim HH₁(Q,Q_g)=r as in [the corner calculation](2026-12-03-075450-inner-symmetries-on-the-quotient-by-an-exchanged-corner.md). It also gives HH₂(Q,Q_g)≅HH₁(R,R_g), of dimension r. In the relative normalized chains of R the twisted length-one vertex-coefficient terms are the two exchanged copies of the r arrows. The differential is the difference with the g-translate, of rank r and kernel dimension r in every characteristic. There are no length-two arrow-only chains in bar degree one since their endpoints have the wrong parity, and the bar-degree-two boundaries cannot alter these vertex-coefficient terms because all quadratic products vanish. Thus the dimension is as stated. As dim(Z₀)^g=dim(Z₀)_g=r, the contribution of (1,1) to HH₂(Q,Q_g) already uses all r dimensions before counting (Z₁)_g. We conclude

    HH₀(D,K)=0,    dim(Z₀)_g=r,    (Z₁)_g=0.

## Hereditary D in all characteristics

For a split finite-dimensional hereditary D=kΓ (Γ acyclic) the usual bimodule resolution on vertices and arrows gives a two-term complex computing coefficient homology. For K and {}gK its chain dimensions coincide degree by degree, since g fixes all vertex labels. In characteristic different from two choose a g-invariant vertex-bimodule complement of rad²D in rad D by averaging. These lifted arrows generate the same tensor presentation of D, and the small resolution is equivariant. After closing the tensors with coefficients the two complexes have identical underlying g-representations: their corner spaces are the same, and twisting changes an end face in the differential. The g-invariants of the ordinary degree-one term surject onto those of the degree-zero term because HH₀(D,K)=0 and averaging is exact. Thus

    dim(Z₁)^g ≥ dim(Z₀)^g=r.

This contradicts zero coinvariants in degree one. In characteristic two no equivariant choice of arrow lifts is needed. The ordinary differential is surjective, so the common dimension of the degree-one spaces is at least that of the degree-zero spaces. Hence dim Z₁≥dim Z₀≥r. An involution on any nonzero vector space has nonzero coinvariants in characteristic two since (1−g)²=0. This gives the same contradiction.

## A finite-global-dimension quotient beyond the hereditary case

Let D be the path algebra on 1⇉2⇉3, with arrows a,b and then c,d, modulo ac=bd=0. Exchange a with b and c with d. The algebra has global dimension at most two: the two monomial relations have no overlaps; equivalently the simple projective resolutions are obtained from the arrows and these two relations, with no length-three paths. Let U have dimension one at each vertex with a=d=1 and b=c=0, and V=gU. For both pairs (U,U),(U,V), the Hom/Ext complex has dimensions (3,4,2), with one component per vertex, arrow and relation. This follows directly by resolving the representation by its vertex, arrow and relation projectives; in this three-layer quiver that complex is exact before applying Hom, by separating paths according to their first arrow. The two differentials on a pair X,Y are the usual commutation defects and the maps sending an arrow variation f to (Y_c f_a + f_c X_a, Y_d f_b + f_d X_b). For (U,U) the ranks are 2 and 2. For (U,V) the ranks are 3 and 1. Thus Ext*(U,U)=k in degree zero and Ext*(U,V)=k in degree two, with the reverse/translates as prescribed by symmetry.

For right D-modules write duals as left modules. Take K to consist of r copies of V*⊗U and r copies of its conjugate U*⊗V. For a bimodule Y*⊗X the coefficient Hochschild homology is Tor^D_*(X,Y*)≅Ext_D^*(X,Y)*. Consequently ordinary HH(D,K) is concentrated in degree two, while HH(D,{}gK) is concentrated in degree zero with r copies of the regular C₂ representation. This meets the preceding necessary conditions in every characteristic. Thus even a quotient of global dimension two with this abstract coefficient is compatible with the low-degree comparison. The corresponding [ordinary Morita context](2026-12-03-082237-nonzero-products-through-an-exchanged-pair-and-a-33-dimensional-form.md) has infinite global dimension.
