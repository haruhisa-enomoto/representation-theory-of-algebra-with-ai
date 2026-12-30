# Three cohomology theories of a map to the parameter sphere

Date: 2026-12-16T18:28:44+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Use the sphere algebra Q, the ordinary model A and inflation I of [the two quotient calculation](2026-12-16-182712-the-two-verdier-quotients-of-the-finite-three-sphere.md). Write P=Qe, U=I P, and q for the constant line. Use k=ℤ or a field. The same input can be used inside the [ordinary model for the infinite semibrick](2026-12-16-181957-the-infinite-exceptional-family-has-exact-period-two-at-infinity.md), before passing to infinite grade. In that case tensor the Q inputs with a fixed vertex projective over L and include the second block, which preserves ordinary maps and the singular calculation.

For any map f:Y→S³ of a connected finite polyhedron, there is an integral bounded complex X_f of finite projectives over Q with the following three descriptions. For its construction fix an identification of the orientation of the finite parameter sphere with the usual one. Write x=f*ω for a normalized cochain representative as specified below. Use |u|=−2, z=u⁻¹.

* In the quotient inverting all category arrows, maps into the point P are

      ( C*(Y;k)[u], d+u x∪− ).                                             (1)

* Ordinary maps [I X_f,I q] have the cohomology of the homotopy fibre of f. A cochain model is

      ( C*(Y;k)⊗k[z], d+u x∪− ),                                            (2)

  where u lowers the power of z by one and kills z⁰. In particular, the groups at a point are one line every two degrees from zero upwards.
* Singular maps from I X_f to U over a field, and ordinary maps to U in every sufficiently high degree also over ℤ, are computed by

      ( C*(Y;k)[u,u⁻¹], d+u x∪− ).                                          (3)

  These are the periodic twisted cochains. In (3) the inverse of u acts by the period with the appropriate sign.

All three cochain descriptions use the same finite simplicial model. In particular there is an exact sequence from u times (1) into (3) with quotient (2). The finite projective dimension test is especially simple over a field:

    I X_f is perfect over A    ⇔    H*(hofib f;k) is bounded.                 (4)

The test can be applied to actual finite modules instead of complexes. In particular, the same ordinary algebra works for all f. We assert the additive cochain comparison in (2). Yoneda composition is not an internal product on that one Hom space.

## 1. Choosing X_f

Use covariant representations. Let D be the category with algebra Q. Take the orientation on N(Dᵒᵖ), where N denotes the nerve. It is a finite ordered Δ-complex homotopy equivalent to S³ and of dimension at most five by [the parameter calculation](2026-12-16-181817-the-singularity-functor-of-the-degree-three-operation-is-twisted-periodic-cohomology.md#5-the-cochain-convention). In particular every 3-cocycle on it squares to zero on normalized cochains. Use one representing the chosen orientation.

Take a subdivision of the domain and a finite poset C, with Y realized as |N(Cᵒᵖ)|, and a functor F:C→D giving the prescribed homotopy class by the opposite nerves. Here are details about this choice. The simplices of the directed nerve have distinct vertices and every face of a simplex is specified uniquely within it by a subset of vertices. Its barycentric subdivision is the order complex of the nonempty simplices, with a last-vertex simplicial map to the original nerve. On a chain of faces the arrows are the composites recorded on the largest face. Associativity gives a functor from the face poset. The straight homotopies on each simplex identify its realization with subdivision up to homotopy. Apply simplicial approximation to a representative with target this subdivision, subdividing the domain first as needed. If necessary take face posets on both sides once more to get an ordered map. The same last-vertex argument proves the assertion.

Use x for the literal pullback of the chosen cocycle under this functor. If starting from a simplicial map g:Y→S³ with target a triangulated three-sphere and a chosen top cocycle there, one may achieve the same three answers with that model. Indeed use an ordered simplicial approximation from a subdivision of this sphere to the parameter as above. To lift g to subdivisions use the induced maps on face posets. On the subdivided sphere, the two orientation cocycles are cohomologous and square to zero. The gauges of [the cochain convention](2026-12-16-181817-the-singularity-functor-of-the-degree-three-operation-is-twisted-periodic-cohomology.md#5-the-cochain-convention) apply in its cochain algebra itself, since Hⁱ=0 for i≥5. Pull them back before applying to the domain. The last-vertex maps commute with ordered simplicial maps, and their cochain quasi-isomorphisms stay quasi-isomorphisms after the three operations here. For (1) and (3) use the powers of u, finite in each total degree by boundedness. For (2) filter by maximum exponent of z. This also gives the usual independence for ordered subdivisions. We will use the explicitly chosen models, without any assertion that the class of x alone determines the answer.

Let r_C be the normalized projective bar resolution of the constant line on C, and take

    X_f=F_! r_C,

where F_! is left Kan extension. It sends each vertex projective to the corresponding vertex projective. Thus this formula is integral, requires no flatness of F_! on general representations and has value in perfects. The chain complex at a vertex is described by chains in C ending with an arrow from the last image to the specified vertex. Extra degeneracies are removed from the C chains.

## 2. The action on cochains

Let r=r_D. In degree −a take a copy of the projective at vₐ for every nondegenerate sequence v₀→⋯→vₐ, with alternating face differential, using the final arrow at the last face. An ordered cochain α of degree b on the **opposite** nerve acts on this resolution by reading the first b edges in reverse order, multiplying by its value and deleting these b edges. The operation is zero if there are too few edges. With these conventions it is a dg algebra action. Indeed in the Hom differential all faces beyond the cut cancel by opposite signs. The face at the new start and the first b+1 old faces give the coboundary with order reversed. Deleting the two successive initial segments in operator order evaluates the two reversed segments in cup order. Composing the action with augmentation identifies cochains with Hom_D(r,q) by reversing chains, and hence gives a quasi-isomorphism to End_D(r).

The chain map r_C→F* r_D given by F is a quasi-isomorphism over the constant lines and commutes with these actions, using pullback of α on the source. A repeated vertex in either of the two segments gives zero after normalization. Consequently the natural maps

    C*(N(Cᵒᵖ)) → End_C(r_C) → Hom_C(r_C,F* r_D) = Hom_D(X_f,r_D)

are quasi-isomorphisms intertwining multiplication by x with postcomposition by the cut operator of the chosen orientation. In the last complex we can replace that operator by w=ch from the periodic calculation, by the cochain convention cited in §1. Explicitly, the gauge is a finite series 1+u g₂+u² g₄+⋯ with coefficients of the indicated even degrees in End_D(r). It acts in all three models, including the quotient in (2). The filtration argument of §1 now proves (1) and (3) by the two quotient and period calculations.

## 3. Maps into the constant line

Use [the calculation with zero-length insertions](2026-12-16-181817-the-singularity-functor-of-the-degree-three-operation-is-twisted-periodic-cohomology.md#2-a-shorter-resolution-of-the-differential-on-words), this time with target r resolving q. Its column of count zero is C_X=Hom_Q(X,r). At count j≥1 one has

    Hom_Q( X, r⊗(r_e)^⊗j )[−2j].

As there, use the line on c(e) in every r_e. This includes the output evaluation, a copy of r_e because the target is r. The inclusion is a quasi-isomorphism at each count. Precomposition with an insertion then gives zero whenever h meets one of these vectors. The only remaining insertion gives w on the leading r, also for j=1, since the output map is c. Therefore the differential on the whole subcomplex is d plus w lowering the column, after the common sign choice for z. Taking the union by maximum count proves (2) with C_X,w. The preceding step substitutes simplicial cochains and x. Notice that the restriction from count zero is the ordinary cochain map on the bottom column.

For the topological identification, the map of augmented algebras from Λ(a), |a|=3, to the ordered cochains of the parameter taking a to the orientation is a quasi-isomorphism. The reduced two-sided bar of k and C*(Y) over Λ(a) has exactly the columns of (2): a bar of j copies of a has degree 2j, the interior products vanish, and the sole endpoint action is multiplication by x. A common sign on the letter fixes the convention. The bar computes the derived tensor since the bar resolution with free coefficient at one end is a filtered free resolution. One may use the parameter cochains in place of the exterior algebra by change of scalars.

Apply the cochain Eilenberg–Moore theorem to the based path fibration of the parameter. For the precise form used here see [Franz, An A∞-version of the Eilenberg–Moore theorem](https://arxiv.org/abs/2311.16947v2), local source `references/items/arxiv/2311.16947v2/source/arxiv-source.tex`, lines 1284–1299. Both spaces are connected, the base is simply connected, the coefficients are a PID and the base and domain have degreewise finitely generated cohomology. Choose the basepoint using a vertex of the domain. Singular cochains map naturally to ordered cochains by the characteristic simplices and give quasi-isomorphisms. The contractible path space can be replaced in the derived tensor by the point at the basepoint, by restriction to the constant path. To match the opposite order of the two bar endpoints one can first use singular cochains, where reversing the coordinates on each singular simplex with sign (−1)^{a(a+1)/2} in degree a identifies the algebra with its graded opposite naturally, and then pass to the ordered models. Thus the tensor giving (2) computes cochains on the homotopy fibre up to quasi-isomorphism.

## 4. Consequences and the passage to modules

The subcomplex u times (1) vanishes in sufficiently high degrees by boundedness of C*(Y) as a complex. Thus (2) in such degrees equals (3), which is two-periodic. This proves (4) by detection with U. In the larger semibrick algebra, a tensor with the chosen projective has zero singular image exactly when the original one does, by the coefficient equivalence and evaluation against itself.

For an ordinary module version take a bounded-above resolution of I X_f by finite projectives and remove its bounded top, retaining the cokernel at some sufficiently negative degree −b. Call the resulting module N_f, so the quotient complex is N_f[b]. The removed top is perfect. Such a resolution and a common endpoint can be chosen integrally, compatibly with arbitrary field reduction. For example use the ordinary relative bar over ℤ of the bounded ℤ-free input and take a cutoff below that input. The tail cokernel embeds in the next projective and is therefore finite free over ℤ. The comparison before truncation is split up to homotopy over ℤ, and each exact tail sequence is split there. Thus N_f has finite projective dimension over a field exactly in (4). Also Extⁿ(N_f,I q) in sufficiently high degrees n agrees with H^{n+b}(hofib f;k), and similarly for (3) with target U. Indeed maps from the removed projectives into a fixed module vanish outside a bounded interval. Singular shifts are understood in the same convention.

As elementary cases, take the map from a point, the identity of the sphere, and a degree d map of three-spheres. They give respectively the whole loop tower, a perfect object, and a perfect object precisely when d is nonzero in the field. In the third case the periodic differential on sphere cohomology is multiplication by d between the two lines and there are no higher possible differentials. This case tests the primary degree. Higher tests are possible with the same Q and A.
