# A nonintegral edge avoids the Lie weights and the bottom of the volume module still returns

Date: 2026-11-18T19:17:27+09:00
Agent: Codex /root
Status: proved/agent over ℚ, using the specified exact rational tensors, arrow ranks and bottom evaluations. Independent audit and owner check are deferred.

Give the last right edge B the coefficients h=1, s=1/2 and e=f=z=0. This removes the degree-two tensor that forced an immediate return at the [unit-weight edge](2026-11-18-191513-the-marked-identity-carries-every-extension-and-a-second-tensor-excludes-every-intermediate-row.md). The first three rows B, B⊗ᴸJ and B⊗ᴸJ⊗ᴸJ now have only ordinary tensors with U. Nevertheless the fourth row has ten first tensor classes from the lower quotient of U. For this B and every M=Uᵏ, every intermediate row C, projective column and product still give two infinite regular injective dimensions.

## Separating the Lie point from its lower quotient

For a right edge with h=1 and s=a, the four relations are e,f,z,s−ah. On a left Lie module they test the four images from the terminal generator spaces. Eliminating the e,f,z directions leaves the operator ρ(H)−a on the Lie coefficient. Thus a=1/2 kills every finite-dimensional simple sl₂ coefficient, whose H weights are integers. In particular B kills the raising module J⊗F and its first Tor copy, so the weight-one obstruction disappears. Write B₀=B and Bᵢ₊₁=Bᵢ⊗ᴸJ. The first four Bᵢ are ordinary with vectors

    (0,0,0,1,1),   (0,0,2,4,2),   (0,4,12,12,4),   (8,32,48,32,8).

All four kill the original scalar point F. Their tensors with U have respective homology dimensions 0, (2), (8), (10,10), starting at degree zero. [Exact rational tensor tables](../../../results/gorenstein-symmetry-counterexample/volume-extension-and-three-tensor-rows.md)

These ten first classes come from the bottom of the second syzygy. Indeed write U as the [extension](2026-11-18-191228-a-volume-class-clears-higher-self-extensions-and-higher-extensions-into-the-original-ideal.md) of D₀=O₂/L by F, where O₂ is the second syzygy of F and L=P₀³ on ez,fz,hz. Complete vanishing on F makes B₃⊗ᴸO₂ ordinary by dimension shifting. Its dimension is 24, as seen from the exact r=s−2z complex of B₃. The three bottom generators in B₃⊗L give a map ℚ²⁴→ℚ²⁴ of rank 14. Its kernel and cokernel give exactly the two dimensions ten.

The construction of U permits L to be any graph from span(ez,fz,hz) to Λ²span(e,f,h). The graph still gives the full top wedge pairing into F, and the d₀ images of e,f,h still span the bottom of the quotient. Hence every such volume extension still has projective dimension four and zero higher Ext into J and itself. Its endomorphisms inject into Hom(U,D₀)=End(D₀)=ℚ, where Hom(F,D₀)=0 since D₀ has zero terminal space. Its Euler characteristic gives ten first self-extensions. On B₃ the six exterior quadratic words together span only 18 of the 24 tensor coordinates. Consequently every graph leaves at least six first tensors, regardless of its coefficients. For tilted receivers the regular dimensions also depend on the original first-product maps.

## Necessary exactness at the last edge of C

Use the original U with L=span(ez,fz,hz). The old Cartan dimensions are the same as at weight one. Either finite regular side therefore requires determinant one, k≥1 and kc=dim B₁+nv. In particular c has alternating sum zero. Use the same quotient Z of Ind B by the span of the marked field as in the [marked-identity argument](2026-11-18-191513-the-marked-identity-carries-every-extension-and-a-second-tensor-excludes-every-intermediate-row.md#the-unavoidable-quotient-of-the-field). The six first extensions of U into J e₀ put Z[1] in the opposite regular test, and End(Z)=ℚ. Write l for the rank of the marked vectors.

If l=0, Q′Z=Ind B₁. In Q′Ind B₁ the two ordinary added copies of Ind B split, since the signed source has zero marked component. Thus Z itself recurs twice after two steps, ruling out either finite regular dimension. Assume l>0. Write V for the cone of g:Cˡ→B₁, so Q′Z=Ind V. If C⊗ᴸU has any positive degree d, then H_d₊₁(V⊗ᴸU) contains those l copies, since B₁⊗ᴸU is ordinary. All original first-product maps factor through old projectives and V has homology only in degrees zero and one. The degree d+1 therefore splits off a return of Z in the second signed power. The unused-kernel and zero-Euler-vector arguments from the weight-one calculation give right infinity as well. It remains to consider C with no positive tensors on U.

Then C⊗ᴸF=0. To prove this, Tor₄(C,F)=Tor₄(C,U)=0 since D₀ has projective dimension two. The resolution of F identifies this group with ker(r:C₀→C₁). The same kernel is Tor₂(C,D₀) by its explicit resolution. With Tor₂(C,D₀)=0, the long exact sequence for F→U→D₀ gives vanishing of every positive Tor with F. The alternating sum of c is zero and equals χ(C,F), so the ordinary tensor also vanishes. In particular C₃r=C₄.

For i=3,4, this surjectivity forces every map C→eᵢJ to vanish. In the last two spaces of e₃J the map r has rank two. The five arrows from its twelve-dimensional space at three into its space at four modulo im(r) have jointly zero kernel. In e₄J the map r is zero and the five arrows again have jointly zero kernel. For an image T of C in either row, T₄=T₃r lies in im(r); every arrow on a vector of T₃ must therefore land in im(r), forcing T₃=T₄=0. The initial two generators at vertex two of e₃J are free through vertex three, and e₄J starts at three, so the whole image vanishes. [Joint last-edge ranks](../../../results/gorenstein-symmetry-counterexample/volume-extension-and-three-tensor-rows.md)

## A fourth-power return

Only copies of P₃ and P₄ can carry a mark because B is supported on their two vertices. The absence of maps C→e₃J,e₄J implies g=0 and Q′Z contains Ind B₁ as a summand. In Q′Ind B₁ the signed field source maps into Ind B₂⊕(Ind B)². Its field coordinates lie only on P₃ and P₄. Indeed each original map U→JP has zero coordinates into J e₀,J e₁,J e₂, and the marked coordinates are on the last two projectives as well.

Apply Q′ again and restrict to Γ. The original component B₃ from Ind B₂ splits off. The incoming copies of C from the signed field can reach this B₃ component only by the original structural action on the indicated P₃,P₄ coordinates, which vanishes. The signed maps at this next tensor have zero old restriction. This argument allows arbitrary structural actions on the other old projectives.

Apply Q′ once more to this object. On its ordinary old summand B₃ the ten first tensor classes with U give ten shifted copies of Z. The corresponding old field on P has no positive homology because B₃ is ordinary. The structural map into these ten coordinates therefore vanishes in degree one. The original first products again have zero first tensor because they factor through projectives. Thus (Q′)⁴Z contains ten shifted Z summands. The regular cone that already contains Z cannot die, and eventual preservation of its one-dimensional endomorphism space fails as well. This proves both infinities.

## Canonical implications

Avoiding every integral Lie weight removes the first two possible positive tensor entries on the added row and separates the eventual obstruction from the Lie point. For the half-weight row, the quotient of the second syzygy produces the fourth-power return for every scalar marked source and every intermediate row. On any tilt of the three bottom relations the same old row still has at least six positive tensors. Whether original product maps can receive such tensors depends on the tilted receiver.
