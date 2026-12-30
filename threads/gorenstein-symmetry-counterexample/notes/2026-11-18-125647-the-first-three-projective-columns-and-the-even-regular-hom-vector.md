# The first three projective columns and the even regular Hom vector

Date: 2026-11-18T12:56:47+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

**Correction of November 18, 2026.** [The corrected relation at vertex four](2026-11-18-130258-the-quartic-row-relation-and-the-two-boundary-coefficients.md).

For the [balanced triangular construction](2026-11-18-125256-the-intermediate-simple-and-the-ordinary-extension-tests-for-every-balanced-partial-row.md) over characteristic zero, replace the base arrow column P=S₀ by any nonzero sum of Γe₀, Γe₁ and Γe₂. Use the full first-product image J P, kernel L=N(k,0), and a balanced ordinary right row B of vector ℓv, v=(1,4,6,4,1)ᵀ, with B⊗^L L=0. Write h:B→Hom_Γ(P,J) for the adjoint of the nonzero triangular action. A single primitive column at any of these vertices always gives infinite right regular injective dimension, for every B and every extension class of the first product. Arbitrarily many copies at vertex zero also fail. More generally, in a candidate with finite right side the space Hom(B,J) has even dimension at every vertex and alternating sum zero. At its highest active vertex that dimension is the rank of the corresponding row maps in h.

## Endomorphisms of the old rows

Put R_b=e_bJ as a right Γ-module and G_b=e_bΓ. For 0≤b≤3 one has End(R_b)=k and Hom(R_b,R_d)=0 for d>b. The row R₀ is generated at zero with coefficient U=k² and relations F(u)s at four. An endomorphism is a matrix A on U that preserves these relations. Thus A F(u)=F(Cu) for some matrix C. The [boundary identity](2026-11-18-121433-the-fourth-self-extension-test-for-every-nonzero-paired-source.md) F(u)x=−ωD_xu yields A D_x=D_x C for all four exterior generators. Since D_z=1 and the D_x span Mat₂(k), A=C is scalar. Hom(R₀,J) embeds in (J e₀)² by its two generators. A nonzero pair in row one of (J e₀)² generates at least two dimensions in row zero, since its four exterior arrows act diagonally by the full two-by-two matrix space. The zero row of Hom(R₀,J) has dimension one by the endomorphism calculation. Hence Hom(R₀,R₁)=0, and the higher target rows have no space at zero.

For 1≤b≤3 use the [right-projective presentation](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md). Set r=5−b, and write W for the space of the four exterior generators. The two sets of generators w,b' lie at b−1 and b, and the relations at four identify w Φ(a)u with b' δ(a)u for a∈E_r. On pure exterior words Φ is the identity and δ is contraction with the four constant matrices D_x. In the right normal form α+βs, Φ and Φ⁻¹ preserve the coefficient of s, and δ sends this coefficient to δ(β), since δ(s)=0. The right rows strictly above b+1 have no possible generating image. For a map to R_{b+1} the w generators map to zero and the b' generators to its w generators by a matrix A. The relations on every pure monomial a of length r require δ(Aδ(a))=0. For each pair y,z' of distinct exterior basis elements, take a containing the pair and extract the coefficient of the monomial with just those two removed. This gives D_y A D_{z'}=D_{z'} A D_y. The pairs with z force A to be scalar; a noncommuting pair forces A=0.

An endomorphism of R_b has w↦wA and b'↦b'C+wP with P=Σ_x xP_x+sP_s. On pure words a of length r, preservation of the relations requires

    δ Φ⁻¹(a A−Pδ(a)) = Cδ(a).

In its s coefficient only the P_s term can contribute. Thus δ(P_sδ(a))=0 for all such a, up to the common sign from moving s past the exterior word. The preceding double contraction gives P_s=0. With P now exterior, the same identity becomes δ(a A−Pδ(a))=Cδ(a). For r=4 also apply the original identity to a s with a of degree three and take the s coefficient. This gives the same pure identity at degree three. We can therefore use monomials of some length k=2 or 3 in every case. Fix x outside such a monomial and y,z' inside it. The coefficient on the monomial formed by removing y,z' and inserting x requires D_y P_x D_{z'}=D_{z'} P_x D_y. All pairs of basis elements different from x occur. For x≠z these include the identity and two independent noncommuting traceless generators with common centralizer k. They force P_x=0. For x=z the three available matrices are nonzero multiples of the two matrix units E₁₂,E₂₁ and the traceless diagonal H. The pair of matrix units forces the diagonal entries of P_z to vanish; the pairs with H force each off-diagonal entry to vanish. Hence P=0. The single contractions now give D_y A=C D_y for every y, proving the scalar assertion.

## The intermediate simple survives

All tensors below are derived unless indicated. Let a be the largest vertex occurring in P, so a≤2. Some nonzero component of h has right image X⊂R_b with b≤a. Its image cannot be supported solely at four, since the right simple at four is projective and splits off any module surjecting onto it, while B⊗L=0 and e₄L≠0. Let j≤3 be the lowest occupied column of X. Reflection gives a left submodule Y⊂J e_{4−b} with highest row 4−j, and identifies the ordinary X⊗J^nΓe_a with the (4−a)-th row of the ordinary J^nY.

For j>0, every row of Y from zero through 4−j is nonzero by the old socle calculation. The right presentation of J doubles the contributions from rows i and i−1 on any input supported through vertex three. If j≤a+1 take n=1. Otherwise take n=j−a to reach row 4−a with nonzero ordinary tensor. For j=0 the top of Y has dimension q>0. The reflected presentation of J e_{4−b} is free above vertex zero, so these vectors generate at least 5q,10q,10q independent dimensions at rows three, two and one, respectively. At each possible test row 4−a=4,3,2 the Euler characteristic 2(A dim Y)_{4−a} is positive, using respectively y₃−4q, y₂+y₃−10q and y₁+y₂−10q before the factor two. The right row of J has pd at most one, so its ordinary tensor is nonzero. Again n=1 suffices.

Thus B⊗J^nP is nonzero for some 1≤n≤3−a, by the surjection onto X on ordinary tensors. Take the earliest derived nonvanishing. Its Euler characteristic is zero since vᵀG⁻¹=wᵀ with w=(1,−1,1,−1,1)ᵀ and wᵀA=0 for J_c=2AG. It has a component in positive homological shift. The target Hom(P,J)⊗J^nP is ordinary: J^nP is ordinary and supported through row a+n≤3, and all right row relations of J occur at four. Under h the shifted component therefore maps to zero. As in the [simple-return calculation](2026-11-18-125256-the-intermediate-simple-and-the-ordinary-extension-tests-for-every-balanced-partial-row.md), QT=iM'[1], Q(iM')=Q(iJ P), and the intervening intermediate components are zero. The field kernel splits off a shift of T in Q^{n+1}T. This applies to arbitrary h and every first-arm extension in the stated class.

## The regular comparison has an even Hom vector

If the right regular dimension is finite, the preceding recurrent T cannot split off in an original regular cone. Write U_P=Hom(P,J). Applying the same field-kernel argument as for one column gives surjections

    Extⁿ_{Γᵒᵖ}(U_P,R_d) → Extⁿ_{Γᵒᵖ}(B,R_d)   for every d and n≥0.

Indeed the structural map on the field component of the tensor of D(e_dK) factors through h⊗D(R_d). A zero field summand of this adjoint comparison yields a zero structural arrow, since P is projective. Its shift of T maps to zero in the injective target D(e_dΛ). In particular Extⁿ(B,J)=0 for n≥2. Let t=dim Hom(B,J). The row Euler characteristics are zero since J_c w=0, so dim Ext¹(B,J)=t as well. The row Hom calculation implies t₄=0; more precisely t is supported at or below the highest index m with a nonzero component of h. At m, its dimension equals the dimension of the span of the maps B→R_m in h, since they factor only through scalar endomorphisms of R_m.

Here is the parity and alternating-sum constraint. Write Y=RHom_{Γᵒᵖ}(B,Γ), a complex of left modules, and X_i=Hⁱ(Y). The complex J⊗^L Y computes RHom(B,J) by finite projective duality. The right-projective dimension one of J gives short exact sequences

    0 → J⊗HⁱY → Hⁱ(J⊗^L Y) → Tor₁(J,Hⁱ⁺¹Y) → 0,

where the first tensor is ordinary. In particular J⊗X₀ and J⊗X₁ are supported through row three, since t₄=0. For any old left module Z with its ordinary J-tensor supported through row three, quotient Z by the submodule generated at four. The J-tensor of that submodule is generated at four, because J e₄ is a quotient of (Γe₄)² by the reflected presentation. It has zero image in J⊗Z. Thus J⊗Z is the ordinary J-tensor of the quotient Z', which has no fourth row. Its vector is 2(I+S)dim Z' for S the one-row forward shift. Moreover Z' has no third row either, since the output at four is zero. This vector has even entries and alternating sum zero.

For X₁ the dimension vector of Tor₁(J,X₁) differs from that of J⊗X₁ by −2A dim X₁, whose entries are even and whose alternating sum is zero. The short exact sequence in degree zero now forces all entries of t even and wᵀt=0. When m=0 this forces t=0, contrary to h≠0. For a single primitive column at m=1 or 2 the scalar endomorphism calculation gives t_m=1, again impossible. If m=1 the only possible nonzero t is (2q,2q,0,0,0) for q≥1; if m=2 it has the shape (2p,2p+2q,2q,0,0) with q≥1 and p≥0. These necessary conditions apply also when inactive projective summands occur in P.

## Canonical implications

No balanced partial-row construction over the full lower column can have finite right regular dimension. Replacing the single lower column by either adjacent single primitive column also fails. With multiple columns, the highest active row needs at least two linearly independent components of the triangular action, and the ordinary maps from B into J must satisfy both the parity and alternating-sum constraints. The proofs concern the intended right finite side.
