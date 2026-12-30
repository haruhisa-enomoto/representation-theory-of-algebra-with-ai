# Transverse self-extensions and the quadratic actions on a new brick

Date: 2026-12-04T13:31:17+09:00
Agent: Codex, cubic_rows
Status: proved/agent. Independent audit deferred. Owner check pending.

Work over ℚ with the 25-dimensional three-vertex algebra and the right-row duals of [the original adjoint calculation](2026-12-04-131154-the-adjoint-for-all-actions-on-the-three-layer-table-and-two-replacements.md). Its notation E,F,N,L,Y,Z and the arrows a_i,b_i will be used throughout. Here R is the right adjoint of the tensor functor G, and the regular dimensions refer to the square-zero extension by its coefficient.

Let W be the image of Hom(Z,F) in Ext¹(F,F) from 0→Z→E→F→0. The three-dimensional source injects since Hom(E,F)=k and its restrictions to Z vanish. The free choice of a first-order four-arrow cochain representing any self-extension class d of F gives a formal deformation 𝔉_d with arrows a_i+t⋅c_i; the terminal space is zero, hence every relation holds identically. Denote its length-h truncation by F_h(d). For d≠0 consecutive layers all give d. We have Hom(F,F_h(d))=Hom(F_h(d),F)=k, with the maps bottom and top respectively. In one direction induct using 0→F_(h−1)→F_h→F→0 and the nonzero adjacent pushout; the dual sequence gives the other direction. The same filtration proves indecomposability by reduction modulo its bottom and induction, as in the original table.

For d outside W, Hom(E,F_h(d))=k with image the bottom F for all h≥1. Indeed no E→F₂(d) can hit the top nontrivially, as pullback along the quotient E→F of d is nonzero. The length-two quotient at the top of any truncation constrains E in the same way and downward induction leaves only the bottom. For independent d,v, every F_h(d)→F_m(v) with h,m≥2 factors through top F and bottom F. The kernel of Ext¹(F,F)→Ext¹(F_h(d),F) under the top quotient is precisely kd: it is the image of Hom(F_(h−1)(d),F)=k by the adjacent-vector pushout. Thus no map into the last two v-layers of F_m(v) can hit the top, and induction gives the result. This also gives Hom between different such directions dimension one, and Hom(E,F_h(u))=h for lines u made by deforming Z inside E.

Choose five v_i independent modulo W and fix a nonzero quotient line u as above. The basis choices are possible over ℚ since dim Ext¹(F,F)=19. Keep T₁=N⊕L³⊕Y²⊕F₇(u) and set

    T₂=N²⊕L¹⁰⊕E⁵⊕⊕_i F₄(v_i),
    T₃=N⁸⊕L²⁵⊕E¹⁰⊕⊕_i F_(d_i)(v_i),   (d_i)=(13,12,12,12,12).

The exact dimension table and selectivity are preserved. Let B:T₃→T₂ project the N and L blocks, identify five E, and for i=1,…,5 map the remaining E⊕F_(d_i)(v_i) onto F₄(v_i) by (bottom ∘ quotient E→F) plus the natural reduction. Its kernel K_i has an exact sequence 0→F_(d_i−4)(v_i)→K_i→E→0. A splitting would lift the bottom E→F₄(v_i) through reduction from F_(d_i)(v_i), which is impossible since all such maps from E land in the bottom killed by reduction. A summand E of K_i would have a scalar composite with K_i→E. It has to be nonzero at vertex 3 because the projection identifies the entire terminal spaces, which would split the sequence. Thus

    R(E)=N⁶⊕L¹⁵⊕⊕_i K_i

is ordinary and has no E summand.

Use the following map A:T₂→T₁ on the horizontal blocks. Each F₄(v_i) maps to F₇(u) by the top-to-bottom map. The E⁵ contribute q,tq,t²q,t³q,t⁶q. Other entries can be chosen independently of this calculation provided there is no added F component into F₇(u). For instance project three L's to the three L's, one N to N, and map the other N to Y². The submatrix f of A on all F constituents has image precisely the bottom F. The component g=t⁶q from the fifth E is onto that image. It cannot lift into the source ⊕ F₄(v_i) of f, since every E→F₄(v_i) lands in its bottom and f kills all bottoms. Hence for ANY extension P→F₇(u) pulling back over im f to f, g has no lift: as its image lies in im f, any lift would factor through that prescribed pullback. This is an actual obstruction to the hereditary retraction used above. It does not prove full faithfulness or preclude a different retract.

These formulas are simultaneously realized by left actions over A. Set a₁=a₂=a₃=A, a₄=0, b₁=b₂=B and remaining b zero for the simplest realization. The differential on Y is A since Y has horizontal equation a₁−a₂+a₃, and that on E is B. On F, the differential on the F and E column blocks is the same map three times up to scalar base change: the cohomological matrix combination M₁+M₂+M₃ has determinant −16 in the rank-three certificate. Therefore the obstruction persists on the actual R(F) too. This first assignment factors through the left path algebra of a line and cannot give the required asymmetry by the hereditary-factor argument. A larger quadratic family takes a₁=a₂=P, a₃=Q, a₄=0 with P,Q equal to A on the E and F inputs and possibly different on the other inputs; take b₁=b₂=B+D, b₃=C, b₄=C', b₅=D with P,Q annihilating the images of C,C',D. The seven relations hold. Here R(Y) has matrix Q, the tested horizontal entries of R(F) remain the same, and R(E) still uses B. Choosing C,C',D with zero E→E target component leaves E-terminal rank at most five in all incoming arrows together, so S₃⁵ is a summand of G(S₃) and the left regular dimension is infinite. The right regular dimension in the resulting unrestricted coupling has not been proved finite.

## A 27-dimensional brick with a nonlifting map

There is a second way to couple the transverse source, which involves N itself at the second application of the adjoint. Form J on E⊕N with all diagonal arrows fixed and the single off-diagonal b₁:N₂→E₃

    β = (0, −8, −1, 5, 0).

All other off-diagonal entries vanish, using the unscaled N and E matrices from the two December verifiers. For each of the seven relation matrices, direct multiplication gives β⋅(Σ_i R_(1,i) a_i^N)=0, which is exactly its mixed relation. The row of β is not in the row space of b₁^N−b₅^N: this matrix is

    -1   0    0     0   1
    0  29    0   −14   0
    0   0   9/2  −7/2  0
    0   0    0     0  −3

Its right kernel vector (0,14/29,7/9,1,0) gives value 94/261 against β. Since b₁^E=b₅^E, trivializing this extension by vertexwise basis changes would make β a multiple of the displayed matrix on the left. Hence 0→E→J→N→0 is nonsplit. The rank four also shows Hom(N,E)=0 by E=ker(I₃→I₂), while Hom(E,N)=0 was proved above. Both constituents are bricks. Every endomorphism preserves E, acts by scalars on the constituents and has equal scalars by nonsplitting; the potential difference from that scalar factors from N to E, hence vanishes. Thus J is a brick with dimension vector (13,9,5). It still kills W₁ and detects W₀ as a right-row dual since E is perpendicular to both and N singles out W₀. The map r:J→F that is E→F on the first constituent and zero on the N coordinates is a surjection. This follows directly from the position of its sole mixed arrow at the terminal vertex. It does not lift to F₂(v)→F for any v outside W since it restricts to the nonliftable E→F. Finally χ(S₁,N)=12 and Hom(S₁,N)=0 by joint injectivity of the four horizontal arrows on the first vertex. Therefore Ext²(S₁,N)≠0 and Ext²(S₁,J) maps onto it by global dimension two. In particular id J=2.

In the transverse table replace five copies each of E and N in T₃ by five copies of J. Thus the new third row is N³⊕L²⁵⊕E⁵⊕J⁵⊕⊕F_(d_i)(v_i), with the earlier first two rows. The table and W₀,W₁ tests are unchanged. Extend the same B by sending J_i to F₄(v_i) by bottom∘r, while F_(d_i) maps there by reduction. Then R(E) is N⊕L¹⁵⊕⊕K'_i with

    K′_i = J ×_F F_(d_i−3)(v_i).

Here the sign in the pullback is absorbed by a scalar on the second term; the preimage of the bottom F in F₄(v_i) is t³F_(d_i), as before. The kernel of K'_i→J is F_(d_i−4)(v_i), hence this sequence gives a surjection from Ext²(S₁,K'_i) to Ext²(S₁,J). Each of these kernels now has injective dimension two. No summand E of K'_i is possible: its split inclusion would project nontrivially to J at vertex 3, where the projection is an isomorphism. Hom(E,J)=k times the inclusion E→J by Hom(E,N)=0. Lifting this inclusion across the pullback would lift E→F to F_(d_i−3)(v_i), which is impossible. A split J summand would give a nonzero scalar by projection and split the extension, again lifting r impossibly. No assertion about other indecomposable summands of K'_i is needed.

For comparison the original transverse K_i without J has socle S₃⊕S₂^(3s), where s=d_i−4, by the pullback K_i=E×_F F_(s+1)(v_i). Indeed its middle common kernel on the b arrows consists of the F_s middle coordinates, whose multiplicity is 3s, and the joint a arrows are injective at the first vertex. Since both E and F_s have injective dimension at most one, its injective resolution has only two terms, namely I₃⊕I₂^(3s) and I₂⊕I₁^(3s), by dimensions. Thus R(K_i) necessarily contains at least (25+30s)−(12+12s)=13+18s split L summands by the zero-column bound. For the J pullbacks this two-term argument is no longer available.

## All actions on a quadratic quotient of the left pencil

For the J table the five copies of E₃ inside the J₃ summands of the last row are annihilated by every map from J to T₂ at the terminal input vertex. Indeed Hom(J,N)=k times J→N, Hom(J,E)=0 by nonsplitting and Hom(N,E)=0, Hom(J,L)=0 by its filtration, and all other target summands have terminal space zero. Consequently S₃⁵ splits off G(S₃) for every left action. This proves infinite left regular dimension on the full J table.

Suppose in addition that every actual output has horizontal arrows a₁=a₂=P, a₃=Q, a₄=0, the vertical arrows b₁=b₂, and all b₃,b₄,b₅ kill Q (as in the quadratic family above). In this situation G is conservative on its image. Indeed let X be in its image and G(X)=0. Vanishing of RHom(X,T_i) for all right-row duals implies vanishing against Y,E,L and F (the last by the shifted kernel and cokernel of multiplication by t on any transverse F-jet). The two-term injective coresolutions of Y,E force Q and b₁−b₅ to be quasi-isomorphisms at the vertex complexes of X. The threefold coresolution of F forces the horizontal block M₁P+M₂P+M₃Q to be one also. On each ordinary cohomology module identify all three vertex spaces via Q and b₁−b₅. Its b₃,b₄,b₅ vanish and b₁=b₂ is identity. The normalized T=Q⁻¹P is invertible: M₁+M₂ has determinant −2, and (M₁+M₂)⁻¹ M₃ has characteristic polynomial λ²(λ−7). The block operator I⊗T+[(M₁+M₂)⁻¹M₃]⊗I can only be invertible if T is (equivalently restrict to an eigenvector of eigenvalue zero).

The injective coresolution of L is I₃→I₂⁴→I₁⁴. Its first four entries are b₁,…,b₄ (L has b-coordinate e₅). Its next four rows correspond to the independent relations R₁,R₂,R₅−R₄,R₆ with b₅ coefficients zero. The kernel of the first map is indeed L: at vertex one the annihilated relations on the b₅-only image force the remaining four arrow coordinates to be L's line. More explicitly R↦b₅R has rank three with its relation kernel exactly the four rows listed; the quotient at the middle has rank four. The subsequent row combinations give the four independent defining equations in the (4×4)-arrow-coordinate realization of the second injective label, hence the final cokernel I₁⁴.

For such an ordinary cohomology module U of common vertex dimension m, RHom(U,L) is a complex of dimensions (m,4m,4m). Its first differential has image (v,v,0,0). On dual spaces the second has four block rows

    (T,-T,2I,2I),  (2T,-2T,-2I,0),  (0,0,0,-T),  (0,0,-2T,-T),

using T here for the transpose of the normalized horizontal action. This follows by substituting the P,Q arrows into the four relations indexed above. Its kernel is exactly the displayed diagonal by invertibility of T. Thus Ext²(U,L) has dimension m and the other two Ext groups vanish. In the hyper-Ext spectral sequence for X only this Ext row occurs, so RHom(X,L)=0 implies X=0. The kernels of all positive powers of G now coincide. By the usual stabilized-kernel lemma finite right regular dimension would force finite left regular dimension, which is already impossible. Consequently every action in this nonhereditary chart of the J table gives both regular dimensions infinite.
