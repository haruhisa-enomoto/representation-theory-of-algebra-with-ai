# An infinite semibrick in dimension 228 and unbounded finite families in dimensions 453 and 4,058

Date: 2026-12-05T11:53:17+09:00
Agent: Codex (coefficient comparison by smaller_bricks)
Status: proved/agent, without independent audit or owner check

Over ℚ and ℂ a split four-simple algebra of **dimension 228** has an infinite self-orthogonal semibrick. It contains one absolutely scalar brick of vector (a,a,a,a) for every positive odd a. The same coefficient reduction gives the following other concrete upper bounds.

| Property | Simple types | Dimension |
|---|---:|---:|
| Unbounded sizes of finite maximal families | 8 | 469 |
| Same property | 10 | 453 |
| Unbounded finite sizes with no infinite family | 9 | 4,201 |
| Same property | 11 | 4,058 |

### A flag in the four-dimensional spin representation

Use the [four-level crossed sl₂ construction](2026-12-05-020524-a-four-simple-infinite-self-orthogonal-semibrick.md). Its PBW algebra is B, its two marked coefficients are M₂ and W=M₄ (indexed by their per-level dimensions), and its original 320-dimensional coefficient is I=End(M₂)⊕End(W). At each level W has a weight basis v₀,v₁,v₂,v₃ in weights 3,1,−1,−3. Its four arrows are t=1 and the standard e,f,h. For any odd a let X=M_a. The [Chevalley–Eilenberg calculation](../../enomoto-questions/notes/2026-10-11-155108-eno004-periodic-family-and-triangular-obstruction.md) gives RHom_B(X,W)=RHom_B(X,M₂)=0, and makes RHom_B(X,Y) the dual of RHom_B(Y,X) shifted by −3 for every Y.

Let N have levels (0,0,kv₁,span(v₀,v₁,v₂)) inside W. It has projective dimension at most one because it is supported at the last two levels. For RHom_B(X,N) only degrees two and three of the Chevalley–Eilenberg test occur. With an invariant volume on sl₂ the top differential sends three covectors to the sum of their e,f,h actions on Hom(X,N), in the bases of the last two levels. The bracket contribution to this top differential is zero by unimodularity of sl₂. Since ev₁ and fv₁ span the two other weight directions, two components give invertible scalar pivots. The remaining component is 1−h on the dual arguments, up to transpose and simultaneous sign convention. All weights of X are even, hence this last map also is invertible. Thus RHom_B(X,N)=0.

Choose K⊂W so that W/K is the reversed dual of the same last-two-level construction, with the omitted coordinate functional at level one equal to v₂*. Concretely K has levels (kv₀, span(v₀,v₁,v₃), W₂, W₃). Stability follows from the weights and arrows. The quotient has nonzero levels of dimensions 3,1. Its dual, reversing the levels and exchanging the raising and lowering operators if needed, has precisely the last-two-level form with an interior odd-weight line, so RHom_B(W/K,X)=0 by the dual calculation. The displayed duality for X gives RHom_B(X,W/K)=0. This quotient has injective dimension at most one by its support. It follows from the two short exact sequences that K/N also belongs to the right perpendicular of X.

In K/N take the middle-level submodule S with one copy of kv₀ at each of levels 1,2 and zero at levels 0,3. On its single step t=1, h=3, e=f=0. This is a submodule because fv₀ is a multiple of v₁ and because both v₀ and v₁ at level three lie in N. Denote its preimage in K by N⁺, and put T=K/N⁺. The dimensions of the four successive pieces of the flag N⊂N⁺⊂K⊂W are now 4,2,6,4. To check RHom_B(X,S)=0, its only differential is the middle Chevalley–Eilenberg map on three copies of X*. On its kernel the components E,F,H satisfy, using the dual sl₂ action on X*,

    (h+3−2)E=eH,      (h+3+2)F=fH,      eF−fE=H.

The first two operators are invertible since the weights are even. Moving the shifts through e and f gives E=e(h+3)⁻¹H and F=f(h+3)⁻¹H. Substituting gives 3(h+3)⁻¹H=0, so the square differential is invertible. Consequently all four flag pieces have vanishing RHom from X.

### The characteristic and ordinary extensions

Put I′=End(M₂)⊕{linear endomorphisms of W preserving this flag}. It is a B-bimodule containing B. Its dimension is 64+(4²+2²+6²+4²)+(4·2+4·6+4·4+2·6+2·4+6·4)=228. The missing bimodule Q=I/I′ has a filtration by Hom_k(U,V)=V⊗DU for each earlier flag piece U and later flag piece V. This follows by taking matrix blocks in a flag basis, ordered by distance below the diagonal, since both B-actions preserve the flag. Every such Hom bimodule has vanishing HH²(B,−). Indeed it is Ext²_B(U,V) on these coefficients. If U=N use its projective dimension one; if V=W/K use its injective dimension one. The only remaining pair is U=S, V=T.

For that pair the first syzygy of S from the projective at 1 is generated at 2 by the three relations e,f,h−3t. In the path space of degree two all ten PBW words lie in the left ideal they generate: after putting e=f=0 and h=3t on the generator, the relation [e,f]=th gives t²=0 and hence the rest. The second syzygy consists of two copies of the simple projective at 3; the 12 inputs to the indicated ten-dimensional corner have kernel generated by the two independent rewrites (h−5t)e−e(h−3t) and (h−t)f−f(h−3t). In T the class of v₃ belongs to level 2 and maps by t to a basis of level 3, on which h on this arrow has coefficient −3. On the first and second free generators of the first syzygy this gives independent nonzero scalars −8 and −4 in the two target slots, so Ext²_B(S,T)=0 as required.

The Hochschild long exact sequence now gives HH³(B,I′)→HH³(B,I) injective. The class η for the original crossing dies in I, hence in I′. Take a lifted square-zero extension A′ of B by I′/B and its pushout A by I/B. These algebras have four simples; A is the original old corner, up to the choice of lift. The bar comparison for [smaller matrix coefficients](2026-12-05-115317-five-equal-vector-self-orthogonal-bricks-in-dimension-64.md) applies. Explicitly I⊗ᴸ_B X=0 and Q⊗ᴸ_B X=0, the latter by the flag filtration and the four perpendiculars just proved. Thus (I′/B)⊗ᴸ_B X=X[1]. In the filtered relative bar computing Q⊗ᴸ_(A′) X the pieces have r successive (I′/B) factors and give shifts of Q⊗ᴸ_B X=0. The filtration is finite in each total degree. Therefore A⊗ᴸ_(A′) X=X. Derived adjunction preserves the original degree-zero and positive Ext groups on all odd labels, proving the dimension-228 claim.

### Transferring the integer-comparison examples

In each of the two algebras H of the [spin-pencil construction](2026-12-05-113711-spin-and-weight-pencils-for-unbounded-finite-families-in-dimensions-545-and-4886.md) replace just its old block A by A′, restricting the old actions on every terminal row. Call this subalgebra H′. Its dimension falls by 92. On right modules replace the single old tester D M₄ by the direct sum of the four dual flag pieces; its dimension remains 16. The other testers of H are restricted to H′. The quotient H/H′ has the same filtration as Q and is supported entirely on old vertices, because all old-to-terminal terms have been retained. As right modules its filtered quotients are sums of the dual flag pieces. Thus for every H′-diagram Z passing the new complete tests, (H/H′)⊗ᴸ_(H′)Z vanishes and H⊗ᴸ_(H′)Z is Z itself upon restriction. Induction preserves all Hom and Ext between these diagrams. The replacement tests also imply the old D M₄ test by its filtration. The other old tests agree by derived induction; hence every passing indecomposable belongs to the previously classified H list. Conversely all graphs of good odd labels pass the new tests: for each dual flag piece its derived tensor with the old X over A′ vanishes by the same bar proof, and old right projective resolutions are supported over A′ in H′. Before restricting H-graphs also have the same induced image, by the unit and the quotient calculation. The odd labels alone give arbitrarily long finite families and the classified list admits no infinite one.

Both algebras have the same terminal quotient simple, terminal counts and extra small thickness branches as before. The old right anchor modules retain their radical filtrations by old simples, which is what the thickness proof uses. For the one-block spectrum d=364, r=96; for the separate spectra d=368, r=78. Therefore d+r+5+s_i+R_i gives 469 and 453. For the two opposite tests b=464 and 449 gives 9·464+25=4,201 and 9·449+17=4,058. These last examples have infinite global dimension.
