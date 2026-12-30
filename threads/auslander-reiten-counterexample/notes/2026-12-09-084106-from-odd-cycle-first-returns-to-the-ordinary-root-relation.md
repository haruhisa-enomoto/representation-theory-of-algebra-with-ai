# From the first return on two odd cycles to the ordinary root relation

Date: 2026-12-09T08:41:06+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks of the complete argument remain outstanding.

This handoff explains the existing integral construction for gap 1 of [§6 of the ARC report](../../../results/auslander-reiten-counterexample/arc-mechanisms-and-classification.html#sec-honest-audit).

There are two separate integral calculations here. One eliminates rows in a mapping complex whose size depends on the two cycle lengths. The other shows that a fixed list of 67 quadratic path relations spans a primitive sublattice. The bridge between them is evaluation of the finite presentation on the cycles. We use the chart with **one backward return and a root holonomy** throughout. It gives the six-vertex factor of rank 145 without the central parameters in the earlier presentation.

## The rows that the polynomial misses

Work over a field k for the moment. There are two vertex spaces, a root P and a bulk space. Write X=P⊕O⊕I, with O and I identified copies of the bulk. The matrix T identifies O with I and is an invertible block P⊕I→P⊕O on the remaining summands. D fixes P and restricts to an automorphism of V=O⊕I. We also use the summand letters for their projections. For the height-n mark Mₙ, n≥1, take the basis indexed by residues modulo 2n+1, with root 0, O the odd positions and I the positive even positions. T adds one and D doubles the index.

For source height x and target height y write a rectangular matrix unit as (i,j), with target row i and source column j. Set t=y−x. Write a=T⁻¹δT on P⊕I and b=D⁻¹δD on V, using the target inverse in a rectangular product. If s subtracts one in each cyclic index and d divides both indices by two in their respective odd cyclic groups, differentiation of 1−(DT)⁻¹T²D gives

    (s−1)b + (1−d(1+s))a.

The b columns identify (i,j) with (i−1,j−1) whenever i,j>0. Each connected component is a finite path, so its incidence matrix contracts integrally to one row eᵣ for the difference r=i−j. The column of a at (2u,2v) then becomes

    δₕ = e₂ₕ − eₕ − eₕ₊ₜ,       h=u−v,   −x≤h≤y.

Indeed the cyclic halves of 2u−1 and 2v−1 are u+y and v+x. This is the polynomial operator in the report after translating indices. It supplies only some of the necessary columns.

Add an arrow z=OzP and a row w=PwO. Set H=z+wT⁻¹. Add one bulk matrix Q=VQV with the derived relation Q=VT⁻¹(H+Q)TV. Write B for the boundary part of T⁻¹(H+Q)T, i.e. subtract its V,V block. The full relation is the matrix equation

    1−T⁻¹g⁻¹T(DT)⁻¹T²D = L+M,
    L = OBP + D⁻¹IBP + PBP,        M = PBIT + PBOT⁻¹DT.

In the common chart g is a root unit extended by 1 on V. The pinned chart sets g=1. The two root words K₋=P−MP and K₊=P−MP−PBP−MD⁻¹IBP are also inverted. They evaluate to the identity at all marks, where z,w,Q vanish. Each matrix equation is initially imposed by a degree −1 generator with that differential. On a marked pair the operator Q↦VT⁻¹QTV is nilpotent since backward translation of an interior unit eventually reaches an axis. Thus 1 minus this operator has a finite geometric-series inverse over ℤ. Eliminating the state and its equation sends an outgoing boundary unit to its first *positive-time* return to a boundary. The number of entries in Q grows on evaluation, while the presentation uses the same four bulk-to-bulk letters at every height.

Here is the entire return calculation. The entries are the new pair of indices *before* applying L or M.

| Outgoing unit | Condition | First return |
| --- | --- | --- |
| (2h−1,0), 1≤h≤y | h≤x | (0,2(x−h+1)) |
| | h=x+1 | (0,0) |
| | h≥x+2 | (2(h−x−1),0) |
| (0,2j), 1≤j≤x | j≤y | (2(y−j)+1,0) |
| | j>y | (0,2(j−y)−1) |

For example the first unit waits 2h−1 steps for its target root and 2x+1 for its source root. The smaller time gives the first three rows. The other two compare 2j with 2y+1. L preserves the odd root column, halves the position in the even root column and preserves the root-root unit. M sends a root row at position 2k to difference 1−2k and one at position 2k−1 to difference 1−k. The latter follows by applying the inverse index maps for the three right factors T⁻¹DT. Finally δg supplies the row e₂ₜ at (2y,2x).

For t>0 these extra unit columns strike every row except the exterior even rows e₂ⱼ for j<0 or j>t and the terminal interval t≤r<2t. For t<0 reflect this description through zero. For t=0 only the nonzero even rows remain. On the retained rows with t>0, pivot at e₂ⱼ using δⱼ. For j<0 the correction terms come from columns indexed by 2j or 2j−t, both smaller than j. For j>t both indices exceed j. Eliminate the two exteriors starting at their outer ends. For 0≤h<t pivot at r=h+t in δₕ, with coefficient −1. Its term eₕ has already disappeared and any e₂ₕ in the terminal interval has smaller index there since 2h−t<h. Also δ₀=δₜ for t≠0. For t=0 only the exterior pivots are needed. Reflection gives the same signs for t<0. This proves surjectivity in cochain degree two at **every** ordered pair, including characteristic two.

For example, x=1 and y=2 leave difference rows −2 through 4. The outgoing arrows supply e₋₁,e₀,e₃ and the holonomy supplies e₂. On the three remaining rows δ₋₁ gives e₋₂, δ₀=δ₁ gives −e₁ and δ₂ gives e₄. These are the three types of pivots in the general interval proof.

After cancelling the state and difference paths the three cochain ranks are 1+xy, (1+x)(1+y)+x+y+1, and 2(x+y)+1. Their Euler characteristic is zero. The root and its translates generate each marked space. An intertwiner must preserve the root and commute with its translated projectors. The first return to the root at the shorter length rules out a nonzero scalar on the root if the lengths differ. At equal lengths that scalar determines the whole map. Hence common derived Hom vanishes at unequal heights and equals k in degrees zero and one at equal heights. The argument also gives free integral cohomology by the pivots and base change to every prime field. [Subdivision proof](2026-12-08-101903-subdivision-and-the-holonomy-component-of-a-rooted-cycle.md) · [One-return presentation](2026-12-08-112025-one-outgoing-boundary-return-for-every-height.md)

To see what the pin does on the diagonal, give the last edge of T weight λ, with the other weights τᵢ=1. Set D eᵢ=dᵢ e₂ᵢ and d₀=1. With the auxiliary arrows zero, T²D=DgT gives dᵢ₊₁/dᵢ=τ₂ᵢτ₂ᵢ₊₁/(τᵢgᵢ₊₁), with cyclic indices and gᵢ=1 off the root. The product around the cycle is λ/g₀. Thus g₀=λ works over ℤ[λ,λ⁻¹]. At λ=1+ε its tangent maps to 1 under differentiation of the pin, and every diagonal common degree-one class is a multiple of it. To see the effect in both degrees, adjoining the pin adds one degree-two equation row in the mapping complex. Forgetting that row gives a triangle k[−2]→RHom_pinned(Mₓ,Mᵧ)→RHom_common(Mₓ,Mᵧ)→k[−1], since the two root fibers are lines. On the diagonal the connecting map from common Ext¹ to k is the computed derivative of the holonomy, an isomorphism. This leaves just the scalar identity on the pinned diagonal. At unequal heights the common term is zero, so the pin accounts for exactly one pinned Ext². [Holonomy family](2026-12-08-110017-two-boundary-returns-and-a-single-return-on-the-marked-cycles.md)

## The finite list of relations

Use the following linear matrices. Matrix products in this display are ordinary compositions. In the layered quiver we write a path ab in travel order.

    T = (a 0 b)      D = (1 0 0)      B = (b₀ σ τ)
        (c 0 d)          (0 e f)          (u  0 0)
        (0 1 0)          (0 j k)          (v  0 0)

Write H at its (O,P) and (P,I) entries as two letters. Take the four entries of Q and five entries of B as letters. The nine entries of (H+Q)T=T(B+Q) encode both the state and its boundary output. The following fourteen named entries and their fourteen equations turn the covariance relation into quadratics.

1. Solve D|ᵥ (ℓₒ,ℓᵢ)ᵗ=(0,v)ᵗ. Define α=σj, β=σk, m₀=αc and mᵢ=αd. Then L has the single column (b₀,u+ℓₒ,ℓᵢ)ᵗ and M the single row (m₀,τ+β,mᵢ).
2. Name the six entries in the first two rows of U=T(1−L−M). Its last row is already linear.
3. Name ab and cb. With these letters T² has rows (a²,b,ab), (ca,d,cb), (c,0,d), so T²D has degree at most two.

Impose the nine entries of D diag(g,1,1) U=T²D. The totals are 34 letters (including g) and 9+14+9=32 equations. Place P and the bulk at each of three layers. Add the two copies of every letter and the successive identity links at each color. There are 72 arrows. Add a commuting square for each of the 34 letters and the 32 equations padded to length two by links. This is the common leaf R. For the full leaf E add exactly one relation h=(g₀−t₀)t₁ where t₀,t₁ are the root links. Inverting the links identifies the layers. Inverting T,D,g,K₊,K₋ then gives the original charts. A mark is local for every inversion, so its derived maps agree before and after these derived localizations by fully faithful restriction. [Quadratic equations and layer construction](2026-12-08-113442-two-six-vertex-ordinary-quivers-for-the-odd-cycle-charts.md) · [Common and pinned leaves](2026-12-08-115217-one-socle-relation-and-its-exterior-square-produce-the-three-sphere.md)

Here is why the integral quotient is ordinary. At length three every vertex fiber has rank one. A linear dependence between the 32 **word vectors** over a field would give the same dependence of their differential rows at this mark. Those rows are surjective as a Jacobian. The five new boundary variables are eliminated after multiplying the first equation by T⁻¹, the ℓ equations by the bulk D, and the twelve remaining definitions by their own variables. The last matrix equation is the old residual multiplied on the left by DgT, which is invertible. The remaining Jacobian is precisely the common degree-two map just proved surjective.

The commuting squares have independent pivots at the distinct words consisting of the early letter and the late link. Modulo those squares, setting links to 1 recovers the 32 independent word vectors. Finally evaluation in the integral family λ=1+ε with identity links takes h to ε and annihilates the first 66 rows. Thus all 67 vectors are independent modulo every prime and over ℚ. Smith normal form gives a split injection of the relation lattice over ℤ. The corresponding degree −1 cells go from the first layer to the last, with no paths extending them. Their differential is exactly this split injection, so projection of the derived presentation to its ordinary quotient is a quasi-isomorphism. This proves primitivity without requiring a prescribed order of 67 individual path pivots.

## The ordinary modules and the actual comparison map

For E write r=Σ c(r,ab)ab for each quadratic relator. Its ordinary dual D₀ has the six vertices, 72 reverse arrows a†, and 67 reverse relation functionals r†. Its products of reverse arrows are b†a†=Σᵣ c(r,ab)r†. Products extending a relation functional vanish. This is an integral multiplication table of rank 145. Put u=h†. The pure root-link word occurs only in h, with coefficient −1, so u=−t₁†t₀†, from the source p (old terminal root) to the sink q (old initial root).

To verify the duality, resolve each vertex simple Sᵥ by its outgoing arrows and then its relation rows. In layer zero the kernel of multiplication on length-two paths is exactly the primitive relation module. Layer one has only its arrow step, and layer two none. Against a simple these differentials vanish. Composition evaluates two arrows on the coefficients of the relation, giving the product above. Thus the shifted simples Sᵥ[layer(v)] have their derived endomorphisms in degree zero. They generate since the regular module has a finite layer filtration. Their direct sum is a tilting object Tₑ with ordinary endomorphism algebra D₀.

For the mark Mₙ on E set Xₙ=RHom_E(Tₑ,Mₙ[2]), using right modules for the dual. At the terminal layer this is the original vertex space. At the middle layer the identity link splits off degree zero in the simple-resolution cochain. At the first layer the link again splits off degree zero, and the commuting row t₀a₁−a₀t₁ has coefficient −1 on its own remaining arrow column a₀. Eliminating these leaves the chart rows and the pin. All surviving terms were in degree 2−layer(v), so the shifts place Xₙ in degree zero. In particular (Xₙ)ₚ=k and multiplication by u includes it as the separate h slot at q. Write Π=e_qD₀ for this simple projective. Under tilting it corresponds to the injective S_q of E at the original source. Hence RHom(Xᵢ,Π)=k[−2] by evaluation at that root.

The ideal ku≅D₀eₚ⊗e_qD₀ is projective on both sides. Tensoring its two-term quotient resolution with Xⱼ therefore gives Xⱼ⊗ᴸ_{D₀}D₀/(u)=Xⱼ/Xⱼu, since u acts injectively from the source line. The choice of input matters here. For D′=D₀/(u) itself the same resolution gives Tor₁^{D₀}(D′,D′)=ku, since u²=0. Applying RHom(Xᵢ,−) to the inclusion Xⱼu→Xⱼ and using adjunction identifies its cone with

    RHom_{D₀/(u)}(Xᵢ/Xᵢu, Xⱼ/Xⱼu).

Omitting h from the simple-resolution relation coalgebra dualizes to killing h†. Consequently extension along D₀→D₀/(u) corresponds under tilting to restriction along R→E. Indeed restriction takes each shifted E-simple to the corresponding shifted R-simple. On their resolutions it keeps the arrows and old relation rows and forgets the h coordinate. Thus on the tilting generators the induced algebra map is precisely D₀→D₀/(u). Both shifted-simple endomorphism algebras are concentrated in degree zero up to quasi-isomorphism, so this computes the bimodule functor on their perfect closures, which contain the marks. The displayed cone is the common mapping complex already computed. Thus for **every** i≠j the inclusion induces the requested isomorphism fᵢⱼ. On the diagonal its source is k[−2] and its target is k. In a d-fold tensor power the map is fᵢⱼ to the external dth power. Its cone on the diagonal has reduced cohomology in degree 2d−1 and off the diagonal is zero. [Ordinary quotient, tilting and marks](2026-12-08-121706-a-single-ordinary-path-relation-realizes-the-sphere-and-all-its-marks.md)

## Recovering the five-vertex count

In the rank-100 variant first eliminate two generator–relation pairs in the common circuit. In travel order the first state rows read w=σa+qᵢₒb, qₒᵢ=σc+qᵢₒd, qₒᵢ=dqᵢₒ, where qᵢₒ and qₒᵢ denote the corresponding entries of Q. Eliminate w and replace the last two rows by their difference after eliminating qₒᵢ. A letter needs an early copy when it is used first in a quadratic word and a late copy when it is used second. The ten needed in both positions are a,b,c,d,e,f,j,k,qᵢₒ,σ. There are 26 early letters, 16 late letters, four links, ten commuting rows and 31 chart rows including the pin. These two eliminations are unit pivots over every field. Thus the remaining chart rows are independent over every field, and the retained commuting rows have distinct letter-link coordinates.

In the cochain for an initial vertex, the commuting rows dispose of the ten double letters. Two pairs (b₀,v) and (τ,qᵢᵢ) are then read by the invertible block of T, u by a link, and (ℓₒ,ℓᵢ) by the bulk D. The definitions of β,m₀,mᵢ and the six U entries remove the remaining early variables by identity. The pin survives in a separate slot. This gives the sparse factor with six vertices, 46 arrows and 41 rows.

Merging the middle colors into one direct sum adds two cross-link zero rows and one complementary-support row for each of 26 early and 16 late letters. These 44 rows are distinct new word coordinates. Inverting the two block links splits that middle vertex again. One can pack eleven early columns and one late row by their two complementary components. Each packing removes one arrow and two support rows.

The packed early pairs at root source are (a,c),(b₀,u),(m₀,ℓₒ),(U₀₀,U₁₀), and at bulk source (b,d),(σ,qᵢₒ),(τ,qᵢᵢ),(β,f),(mᵢ,k),(U₀₁,U₁₁),(U₀₂,U₁₂). The packed late pair is (z,qₒₒ). The only products in which the packed middle entries both contribute are az+c qₒₒ and bz+d qₒₒ, with matching coefficients. A path through a packed pair expands as the sum through its component colors. Under this expansion the old 41 rows have their original independent images and the remaining support rows, each a distinct mismatched word, map to zero. This proves primitivity by reduction to every field. Link projections read all single components. Thus the ordinary dual has 5+34+61=100 basis elements. Under the splitting the extra cochain rows cancel the extra complementary components by identity, and the same pin and common cone prove the same fᵢⱼ statement. The 67-row argument above belongs to the six-vertex presentation. [Sparse split-color factor](2026-12-08-132946-a-sparse-three-layer-presentation-of-the-rooted-cycle-sphere.md) · [Five-vertex packing, including all twelve pairs](2026-12-08-140113-five-vertices-and-a-single-middle-direct-sum-realize-the-rooted-circle-factor.md)
