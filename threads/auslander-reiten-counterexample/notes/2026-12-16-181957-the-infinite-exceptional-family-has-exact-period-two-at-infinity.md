# The infinite exceptional family has exact period two at infinity

Date: 2026-12-16T18:19:57+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Take the first algebra A of [the infinite semibrick](2026-12-16-175644-an-infinite-self-orthogonal-semibrick-over-every-field-from-the-integral-comparison.md), **before** tensoring with an ARC witness or taking a symmetric algebra. Work over an arbitrary field k. Its singularity category, up to idempotent completion, is equivalent to

    per( L[t,t⁻¹] ),                    |t|=2,                              (1)

where L is the opposite of the full pinned tensor square. Under (1) the M_i give distinct nonzero objects of exact period two. In particular all of their minimal projective resolutions eventually have least period two. Every M_i has unbounded regular-target Ext and no syzygy of it satisfies ARC. Nevertheless, each singular image lies in the left perpendicular of **every** full pinned weight (j,j) in that periodic category. Its numerical class is the full pinned weight (i,i) minus the projective on a line.

We identify precisely how [the twisted three-sphere](2026-12-16-181817-the-singularity-functor-of-the-degree-three-operation-is-twisted-periodic-cohomology.md) enters, including the coefficient on the original triangular category. Our notation for its blocks and marks follows [the five-sphere calculation](2026-12-16-175419-a-circle-a-three-sphere-and-two-ways-of-reading-a-five-sphere.md). In particular L is directed, l_i is the pinned tensor square mark of index i in the opposite convention, Q is the parameter algebra, q its constant line, and P_i=G(q⊠l_i). Use left modules.

## 1. The change to the differential occurs in just one block

Let P_Q→Q and T_Q→P_Q be the quasi-free resolution and the dg extension in the three-sphere calculation. The algebra before the last ordinary line can be taken to be

    B′ = ( A₀       0     )
         ( W     T_Q ⊗ L  ),

with W acted on through D₀=Q⊗L. First project the bottom right to P_Q⊗L and call this intermediate algebra B″. Then B″→B is a surjective quasi-isomorphism of dg algebras by the block decomposition. The ideal for the first projection is S[1] tensored with L, where S is the Q coefficient of [the degree-three comparison](2026-12-16-181817-the-singularity-functor-of-the-degree-three-operation-is-twisted-periodic-cohomology.md#1-the-statement). It is supported at the bottom right. This is precisely the restriction of the D₀-bimodule S⊗L along B→D₀ on both sides, shifted by one. Its functor is i₀ S L₀ with S acting in the Q factor, since derived projection onto D₀ is the left adjoint L₀ to i₀. The new differential is the pullback of the bottom right derivation. Its class is B→D₀→(S⊗L)[3], namely the unit followed by λ on the projected term. One may see this directly on the bimodule bar by projecting each letter onto that block before applying the bottom right cochain.

For the comparison with the construction on a quasi-free resolution of the whole algebra, lift P_B→B to B″. This uses the ordered free generators, lifting on each successive bounded free coefficient complex across the surjective acyclic error. Pulling the dg extension back along the lift gives a quasi-isomorphism of the resulting extension to B′, by the ideal and the quotient. The resulting derivation is a permissible representative of the stated class on P_B. If a different representative is used, the two differ by the differential of a derivation of degree one by [the universal differential calculation](2026-12-16-175530-a-finite-integral-stage-for-a-bimodule-class-on-a-directed-dg-algebra.md#1-a-dg-extension-with-only-one-change-to-the-differential). Changing the splitting by this derivation gives an isomorphism of square-zero extensions with the appropriate sign. The coefficient here may be taken literally as the inflated S⊗L on the indicated block. All the comparisons preserve inflation of the marks. They apply also to the fixed integral construction.

## 2. Projection to the singular block

The degree-zero ring of B′ is directed, as is that of the quasi-free version. Thus the ordinary line gives the same singularity category. In B′, inclusion i₀ of the second block and derived projection onto it both preserve perfects. This follows on the column projectives, since inclusion gives second-block columns and projection takes first-block columns to zero. Every object with finite total cohomology fits in the triangle from its induced first component to it and then to the included projection. The first component is perfect over A₀ since that algebra is directed. The induced term is therefore perfect. These adjoints give an equivalence on singularity categories. On an inflated H_i the projection is the cone of a_i, hence

    M_i   ↦   I E_i[2],                  E_i=GᴸP_i,                         (2)

where I denotes inflation to T_Q⊗L. In particular (1) holds by [the periodic comparison](2026-12-16-181817-the-singularity-functor-of-the-degree-three-operation-is-twisted-periodic-cohomology.md#4-why-this-describes-the-whole-singularity-category). Its generator is U⊠L with U the inflation of the projective at the chosen vertex e of Q.

Here is a further description of (2) using only maps. For a perfect L-complex V the maps from this image to U⊠V are the twisted cohomology of

    RHom_(Q⊗L)(E_i,q⊠V) ≃ RHom_C(P_i,G(q⊠V)),

up to the even shift, with twist on the q variable. This uses the complex with the action before passing to cohomology. At V=l_j the untwisted groups vanish for i≠j and are a line in degrees 0,3 for i=j. At equality the degree-three generator of the parameter takes the lower line to the upper one isomorphically. Thus even at equality the twisted groups vanish. For instance filter (1) of the twisted calculation by powers of t⁻¹. In each total degree only a finite interval occurs, with uniformly bounded width. On the first cohomology page the differential induced by the twist is an isomorphism in pairs. This proves the perpendicularity assertion. The equivalence in (1) is chosen with U⊠V corresponding to the periodization of V.

## 3. The numerical class

For a singular object N test against U⊠V by the dimension in degree zero minus the dimension in degree one. This integer is additive on triangles by finite-dimensionality and natural two-periodicity. For N=I X with X perfect over Q⊗L, the answer is

    χ RHom_(Q⊗L)(X,q⊠V).                                                   (3)

Indeed the twisting differential does not affect the difference of the two dimensions on the folded complex, using bounded projective resolutions. One can also evaluate on the vertex projectives, which all give U at the Q factor. In particular on U⊠V′ this functional is the ordinary Euler pairing with V′ in the first argument.

For (2) the integer is χ RHom_C(P_i,G(q⊠V)). The constant parameter means G(q⊠−) is restriction of the full pinned diagram to the comparison fork. This Euler characteristic is

    χ RHom_L(l_i,V) − χ V_(x,x),                                          (4)

where x is the initial root of the original three-layer comparison, terminal in the opposite convention. To check this, use a tensor V of two vertex simples, which suffices by additivity. In one coordinate write a for the pinned Euler number and b for the common one with the corresponding restricted inputs. The three-layer formula says a−b is the dimension at x, since after reversing the arguments by duality the extra relation is from that root to the final root where the mark has dimension one. For the fork the two ends contribute a₁ b₂+b₁ a₂, and one subtracts b₁ b₂ for the intersection. The result is a₁ a₂−(a₁−b₁)(a₂−b₂), giving (4).

Thus the numerical class in (1) is [l_i]−[P_(x,x)] with P_(x,x) the corresponding L-projective. Here numerical class means the functional on ordinary L classes just calculated. It determines the indicated integral vector since L is split directed. Pair with the dual of the right regular L-module to read total dimension. The pinned module has i states and one root at each of three levels. The projective at (x,x) is a line. Consequently the result is

    9(i+1)² − 1.

These are distinct positive integers in every characteristic. In particular no M_i becomes zero and no two have the same image. Since a shift by one negates the functional, each has least period two.

## 4. Ordinary consequences

An isomorphism to shift by two in the singularity category of an ordinary finite-dimensional algebra gives a stable isomorphism of two sufficiently high syzygies two places apart. For recall, one may use bounded-above projective resolutions. Truncate off finitely many top projectives, replacing the tail by its top cokernel at the new endpoint. An arrow whose cone is perfect has a cone homotopy equivalent to a bounded projective complex. In low enough degrees the contracting homotopy gives an inverse on the tails up to homotopy, hence an inverse on the endpoint cokernels modulo projectives. Indeed the homotopy term involving the deleted degree factors through the next projective. Apply this to the two arrows of an invertible roof. One more minimal syzygy removes the ambiguity by projective summands. A period one on the eventual resolution would give a period one of the singular object. This proves the assertion for minimal resolutions, including least period.

If positive regular Ext of a module X is bounded above, its ordinary self-maps in sufficiently high degrees already agree with its singular self-maps. Use the cofinal target denominators X→ΩʲX[j]. In fixed degree above the bound, each transition is an isomorphism by the long exact sequence with projective middle term. This contradicts the vanishing of all positive ordinary self-Ext of M_i, since its identity gives nonzero singular maps in every even degree. Regular Ext is therefore unbounded. The same holds on every syzygy by dimension shifting. Thus the [external infinite-grade factor](2026-12-16-175644-an-infinite-self-orthogonal-semibrick-over-every-field-from-the-integral-comparison.md#making-the-entire-family-arc-witnesses) in the ARC application has a genuine role.
