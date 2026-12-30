# A proper triangular action delays the field return to the fifth tensor

Date: 2026-11-18T12:48:45+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

**Correction of November 18, 2026.** [Multiplication by s−z in the actual quartic quotient](2026-11-18-130258-the-quartic-row-relation-and-the-two-boundary-coefficients.md).

A proper submodule of the last two spaces of the old right row e₀J yields an ordinary 401-dimensional algebra over ℚ with nonzero products and graded determinant one. In the field test, the first three derived coefficient complexes vanish entirely. At the fourth coefficient a 64-dimensional kernel returns the intermediate component after five signed tensors. There is also a 465-dimensional version with a surjective nonsplit product in an eight-dimensional extension space. Its first two coefficient complexes vanish, and its third gives a return after four tensors. In both examples the auxiliary right and left dimensions are five and infinity, and all six old right primitives are infinite.

## A partial action on a boundary submodule

Use P=Γe₀=S₀, and write S_i for the original simples in this note. In e₀J take the entire vertex-four space B₄ and an eight-dimensional space B₃ at vertex three on which right multiplication by s−z maps isomorphically onto B₄. All remaining components of B are zero. This defines a right submodule because B₄ is the entire final column. In the [extreme-corner presentation](2026-11-18-121526-every-paired-source-over-the-five-vertex-core-has-two-infinite-regular-dimensions.md), write W=span(e,f,h,z), V=span(e,f,h) and use the two-dimensional coefficient space A₀. The final column has pure exterior dimension two and an s component (Λ³W⊗A₀)/F(A₀) of dimension six. The identity F(a)z=−ωa makes zΛ²V⊗A₀ complementary to F(A₀). One explicit choice at vertex three is

    B₃ = (Λ³V⊗A₀) ⊕ (Λ²V⊗A₀)s.

The two pure degree-three generators have independent volume components after right multiplication by s−z. The other six generators give the indicated complementary six s components since sz=−zs. Thus multiplication has full rank.

Set C=D B and give the triangular row the inclusion P⊗ₖB→J. Its image is the prescribed 16-dimensional proper submodule of the 60-dimensional row. Let L=N(k,1) be the old Lie module of vector v. One has J⊗^L L=0 and B⊗^L L=0: the first is the invertible old coefficient operator, and the second is dual to the [Lie cochain calculation](2026-11-18-122242-a-cone-over-the-old-base-and-the-complete-auxiliary-return-test.md) on C, where the only nonzero differential is the transpose of this isomorphism s−z. The support of B in the last two vertices gives a right projective resolution using only e₃Γ,e₄Γ, with the relation term at four. For an input supported through vertex three its tensor is ordinary, equal to eight copies of the vertex-three space. Indeed the top at three has dimension eight, B is generated there, and the right projective e₄Γ sees zero.

For an arbitrary first arm M', write F_j(Z)=B⊗_Γ^L J^{⊗(j−1)}⊗_Γ^L Z. The [field-component proof](2026-11-18-124742-a-field-component-returns-through-every-nonzero-product-over-full-coinduction.md) works verbatim with B in place of Hom(P,J). The Γ component of QX is still the cone of iM'⊗X_p→J⊗X_Γ restricted to Γ, with arrow factoring through im f, and (QX)_p=B⊗X_Γ. If F₁ through F_{j−1} vanish on M', each cohomological kernel in F_j(M')→F_j(im f) yields its shift by one tensored with X_p in (Q^{j+1}X)_p. On the opposite side Q'(D T)=Ind B. When the earlier coefficients vanish, the successive tensors are Ind(B⊗J^{j−1}) until the same comparison gives the shifted kernel tensored with D T in (Q')^{j+1}(D T). Here T is the intermediate simple, and the reverse calculation uses only the right signed tensor on Ind Z.

## Three vanishing coefficients in dimension 401

Use M'=S₀⊕U, U=L/S₀, and take the first product to be any nonzero embedding of the S₀ summand into J e₀, zero on U. Its vector is v. The inclusion of the old bottom into L gives J^n⊗U≅(J^n⊗S₀)[1] for n≥1, because J kills L. Also B⊗U=0. The old tensors J^n⊗S₀ for 0≤n≤3 are ordinary with highest row n of dimension 2ⁿ, by the projective presentation with all right relations supported at four. Consequently

    F₁(M')=F₂(M')=F₃(M')=0,
    F₄(S₀)=k⁶⁴,       F₄(U)=k⁶⁴[1].

The fourth coefficient map onto F₄(im f) kills exactly the shifted 64-dimensional term. Thus (Q⁵X)_p contains 64 copies of X_p[2] for every X, and (Q')⁵(D T) contains 64 copies of D T[2]. The signed right and left orbits detected by these comparisons are infinite.

Here c=(0,0,0,8,8)ᵀ=4J_cᵀe₄. Since cᵀG⁻¹v=0, the [graded determinant](2026-11-18-124512-coupling-the-entire-last-column-and-the-graded-kernel-at-the-two-roots.md) is one. In each original right regular cone the intermediate component has Euler characteristic from the row e₀ᵀGᵀ−4e₄ᵀJ_cG⁻¹J_cᵀ, with entries (97,320,400,224,48). At p the characteristic is 1−χ(C,C)=193. All six right primitives therefore have infinite id. In each original left regular cone the unused U gives a zero cross evaluation with coefficient D(J e_d)⊗U. Its Euler vector J_cᵀG⁻¹(v−e₀) is the negative of the nonzero first row of J_c, so all five retain a shift of the recurrent D T. At the left auxiliary comparison the unused U contributes D T tensored with D RHom(U,U)[1]. Since χ(U,U)=−1, it has a positive self-extension; the corresponding shift at least two maps to zero in D T[1]. The right auxiliary dimension is five by the [source calculation](2026-11-18-124141-a-projective-cover-cancels-the-degree-zero-raising-term-and-preserves-every-reflected-infinity.md) since Hom(P,M') has dimension one.

The old base including g has dimension 83. The four entries of H have dimensions 256,4,16,0. The paired sources, arms and socle entries add 42. This gives the asserted connected 401-dimensional algebra.

## Two vanishing coefficients with a nonsplit full first product

Let I=J e₀, from the [511-dimensional construction](2026-11-18-124742-a-field-component-returns-through-every-nonzero-product-over-full-coinduction.md). Fix ℓ≥3 and let N be an extension of I by the two-row semisimple module of vector (ℓ−2,4ℓ−2,0,0,0). Its first extension space has dimension 8(ℓ−2) from the old resolution S₀⁸→(Γe₁)²→I. Take any nonzero class. In L^ℓ take the submodule H₀₁ consisting of the two entire bottom spaces at zero and one. Put V=L^ℓ/H₀₁ and M'=N⊕V, with the first product given by N→I as zero on V. It surjects onto J e₀ with a nonsplit kernel. The vector is ℓv, so the determinant is again one.

F₁(M') and F₂(M') vanish. On the bottom modules N,H₀₁,I this is the support calculation, even after one tensor with J. On V use B⊗L=0 and J⊗L=0 with the defining short exact sequence. At the next coefficient J² of any bottom module is ordinary and its row-three dimension is four times the input row-one dimension. Therefore

    F₃(N)=k^(128ℓ),       F₃(V)=k^(128ℓ)[1],       F₃(I)=k⁶⁴.

From N the comparison is surjective; from V it is zero. Hence the fourth signed tensor returns at least 128ℓ−64 copies of the intermediate field component shifted by one, and 128ℓ copies shifted by two. The opposite return has the same multiplicities on D T. The six right primitive field characteristics are unchanged. All five original left primitives detect the unused V by the nonzero Euler vector ℓ(30,142,260,220,72)ᵀ for D(J e_d)⊗V. Since V is ℓ copies of one nonzero old module, its ordinary endomorphism space has dimension at least ℓ². In the transposed auxiliary comparison scalar evaluation leaves at least ℓ²−1 copies of the recurrent simple in the shifted cone. The right auxiliary id is five because Hom(P,M') has dimension ℓ. The total dimension is 369+32ℓ, giving 465 at ℓ=3.

## Canonical implications

A proper, nonzero triangular action can make the complete field coefficient vanish at three consecutive stages. The fourth comparison detects the quotient of the killed Lie module by its old bottom. A nonsplit full first product also permits two consecutive vanishings, before the tensor reaches the top of its two-row image. These are exact delayed recurrences in both orientations, and finite testing through only the initial stages would miss them.
