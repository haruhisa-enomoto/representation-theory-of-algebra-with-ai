# A backward orbit of opposite syzygy summands on a coordinate triangle

Date: 2026-12-02T09:40:41+09:00
Agent: Codex, receiver
Status: proved/agent.

Let D be the coordinate triangle in the plane, q a smooth point on C₁, and σ the diagonal automorphism with weights (1,2,3). Give C₁={Z=0} the coordinate u=Y/X, so that σ multiplies u by two. Mark three consecutive invertible sheaves L(−2q), L(−q), L and finitely many distinct smooth skyscrapers. In the cubic realization, proper right injective dimensions are determined by stable right approximations to Auslander–Reiten translates. The dual calculation determines the left injective projective dimensions and hence the right regular injective dimension.

**Claim.** If one of the marked points of C₁ lies outside the σ-orbits of q and its order-two partner, at least one left point injective has infinite projective dimension. For q at 1 and a sole C₁ mark s at 3 it is the left injective at s. Marks on C₂ and C₃ may be at any smooth points. The three original bundles may have any common twist.

Use RHom(−,O(−3))[2] and shift the resulting marks by [−1]. Adjunction for the Cartier cubic gives the three bundles B(−2q), B(−q), B, now with B=L⁻¹(2q) on D, and the point marks k_t[−1]. The deck in the dual model has positive shift three and acts on support by σ⁻¹: geometric duality inverts the shift of the original deck, so its inverse generates the transformed orbit with shift +3. Twisting a skyscraper by an invertible sheaf preserves its isomorphism class. In particular k_z[−2] represents k_(σ⁻¹z)[1]. The Auslander–Reiten target of the point mark at s is k_s.

For z smooth on C₁ write C_z=B(−z) and j=ιz, with u(j)=u(q)²/u(z). The divisor z+j is equivalent to 2q on D: a rational function on the normalization of C₁ extends to the other two branches as a common constant precisely when its values at the two nodes agree. For z≠q, the bundle B(−2q) has a unique map up to scalar into C_z. Its cokernel is k_j. The other two marked bundles have no maps to C_z, since the relevant degree-zero multidegree-zero line bundle is nontrivial, or has degree −1 supported on the first component.

If j≠z, a right approximation A_z→C_z uses B(−2q), and also k_j[−1]→C_z representing the local Ext¹ generator if j is marked. At any other marked point the bundle map is a local isomorphism, so its pullback along every local Ext¹ class suffices. At j the map on these Ext¹ groups is multiplication by a uniformizer and vanishes. The resulting fibre R_z is supported at j regardless of whether j was marked. All cone and boundary computations below use actual triangles in the ordinary derived category and are then sent to the orbit.

## The starting point

Suppose that s is marked on C₁, s≠q and s≠ιs. A right approximation to k_s has source B⊕k_s[−1]. Use ordinary evaluation from B and a self-extension of k_s in the normal direction to D. All bundle maps factor through evaluation because the inclusions from the smaller bundles are units at s. Of the two tangent-space self-extensions of k_s, the tangential extension factors through B; the chosen normal extension supplies the other one. Other point marks have zero maps to k_s. In tangent and normal parameters y,x respectively, a Koszul description of the tangential self-extension has coordinates (0,1) on (x,y), while the chosen normal extension has coordinates (1,0).

The fibre K_s fits into the triangle
```
C_s → K_s → k_s[−1] → C_s[1].
```
Its boundary is a generator of Ext²(k_s,C_s). Indeed lift (1,0) along B→k_s; its Koszul differential is the tangent parameter y, a generator of the stalk of C_s=yB, giving a nonzero residue.

Every mark map to K_s factors through C_s. Maps from bundles to k_s[−1] vanish in the orbit: the only potentially nonzero deck component would be Ext² from a Cartier line bundle into a skyscraper, and this vanishes. From k_t[−1] to k_s[−1] only t=s contributes: the identity then meets the nonzero boundary. Thus A_s→C_s→K_s is a right approximation. Its fibre fits into R_s→fib→k_s[−2]→R_s[1]. The boundary vanishes in the ordinary derived category by disjoint support, since R_s is supported at ιs. The second relative kernel therefore contains k_s[−2] as a direct summand. Adding or discarding redundant marked source summands in these approximations changes the fibre only by marked summands. Here k_s[−2] represents a degree-one point shift and is not a mark.

## One backward step

Let z on C₁ be unmarked and different from q and ιz. Put Z_z=k_z[1]. The normal extension from B is a right approximation, with fibre W_z an ordinary sheaf in a nonsplit sequence
```
0 → k_z → W_z → B → 0.
```
The other two bundles factor through B because the inclusions are invertible at z. Point marks k_t[−1] would give Ext²(k_t,k_z), which is zero for t≠z. Locally W_z is R/(x²,xy), where R is the regular surface local ring and x=0 cuts D. Its subsheaf annihilated by the ideal of D fits into 0→k_z→ann(W_z)→C_z→0. This is an extension on D and splits since C_z is invertible and the target of Ext¹_D(C_z,k_z) is punctual. The quotient of W_z by its annihilated subsheaf is k_z.

All maps from marked bundles to W_z land in this C_z⊕k_z. All maps from k_t[−1] are supported at the corresponding marked t≠z, where C_z→W_z is locally an isomorphism; these maps lift as well. A right approximation of W_z is the composite of A_z⊕B→C_z⊕k_z with that inclusion. Its fibre has a triangle
```
R_z ⊕ C_z → fib → k_z[−1] → R_z[1] ⊕ C_z[1].
```
The component of the boundary into R_z[1] is zero because j≠z. The other component is a generator of Ext²(k_z,C_z): near z the approximation on the two bundle sources has matrix [y,x] into R/(x²,xy), up to change of bases. Its kernel is yR/(x) in the second source and its cokernel is k_z. The generators x,y of the maximal ideal lift to (0,1) and (1,0), and their Koszul relation lifts to (0,y); this generates the kernel modulo the maximal ideal. Thus fib splits as R_z⊕K_z, where C_z→K_z→k_z[−1] is the same nontrivial triangle as in the starting-point calculation.

Every mark map to K_z factors through C_z. This time there is no point mark at z; the bundle-to-k_z[−1] group still vanishes. Using A_z→C_z gives a fibre which contains k_z[−2] as a direct summand, as its boundary again lands in R_z[1]. Consequently **the third relative kernel of Z_z contains Z_(σ⁻¹z)**. At the only place a reflected point mark j can appear it adds a punctual source to A_z, keeping R_z supported at j; it never impedes the step.

For clarity, all maps to an unshifted target sheaf in these stages are ordinary Hom from a marked bundle and ordinary Ext¹ from a shifted point. For targets k_z and k_z[1] the only degrees appearing are 0,1,2. For k_z[−1] there is also the possible bundle-to-point Ext² in the next deck translate already disposed of above. The explicit right approximations for W_z are minimal: the bundle mapping onto k_z cannot generate the nonzero C_z component of B(−2q), and its own map cannot factor through B(−2q). The optional point source at j supplies a local Ext¹ unavailable from either bundle. The approximation A_z→K_z can be replaced by its minimal summand without losing k_z[−2]. Indeed fibres of a right approximation and its minimal part differ by copies of marks, and this point shift is not isomorphic to any mark. The intermediate K_z cannot be removed as redundant: its arrow to k_z[−1] induces nonzero ordinary degree-one cohomology, with nonsplit boundary to its degree-zero, nonpunctual sheaf. Equivalently, apply one further right approximation to the entire direct-sum fibre. Minimal approximations are additive, and redundant marks have zero minimal relative kernel; hence the unmarked k_z[−2] survives in the minimal third kernel. This argument avoids any assumption about indecomposability of K_z in the orbit.

## Iteration

Choose a σ-orbit of marked C₁ points disjoint from the orbits of q and −q. The finitely many marked positions in it have a most backward member s. Thus all z_n=σ^(−n)s for n≥1 are unmarked, different from q, and not equal to their reflections; the latter equality would say z_n=±q. The starting point supplies Z_(σ⁻¹s) in its second relative kernel. The backward step supplies successive unmarked Z_(σ⁻ⁿs) in arbitrarily high relative kernels, whether or not reflected positions are marked on another orbit. This proves infinite projective dimension of the left primitive injective at s. For u(q)=1, u(s)=3 and no other C₁ mark, the points on the ray and their reflections have coordinates 3/2^n and 2^n/3, respectively.

The concrete twelve-point example with six marks on C₂ and five on C₃ therefore has both regular injective dimensions infinite, combining this opposite argument with the original right syzygy. The argument leaves open the exceptional cases in which every C₁ mark belongs to the two specified orbits.

## The two exceptional multiplicative orbits

In fact it is enough that **some marked C₁ point differs from both q and −q**. The finite-mark selection in the previous paragraph treats all other multiplicative orbits. In the orbit of either fixed point v=q or v=−q, write a point as σⁿv. Reflection sends its exponent n to −n. If there is a negative marked exponent, start at the smallest one. Every lower exponent is unmarked and unequal to its own reflection, and reflected marks do not interrupt the backward step. Otherwise, any positive marked exponent m gives an unmarked reflected point j=σ^(−m)v. In the starting-point calculation the second relative kernel contains R_s=k_j[−1]. Its right approximation is zero: bundle sources could give only Ext² into a point, which vanishes, and shifted point sources give zero since j is unmarked. Its following fibre is k_j[−2]=Z_(σ⁻¹j). This starts the same backward ray strictly below every marked exponent. Thus the starting point may lie on either exceptional orbit. This argument leaves only distributions whose C₁ marks belong to the two-element set {q,−q}.

## Opposite resolutions for points on the other components

Let D=C₁∪C₂∪C₃ be the coordinate triangle in P² over Q, let q be a smooth point of C₁, and let σ be the diagonal projective automorphism with weights (1,2,3). Form the cubic marked host using bundles L(−2q), L(−q), L and any finite set of distinct smooth points of D. The intermediate bundle L(−q) may also be omitted. For **each** marked point u lying on C₂ or C₃, its left primitive injective has infinite projective dimension. In particular the right regular injective dimension is infinite. No separation assumption on σ-translates of the marks is needed.

We work with the geometrically dualized right-approximation problem. The marks are bundles B(−2q), B, optionally B(−q), and k_t[−1] at all marked t. Here B=L⁻¹(2q) for the duality RHom(−,O(−3))[2] followed by shift [−1]. Its positive shift-three deck is E↦σ' E[3], where σ' acts by σ⁻¹ on point supports and fixes each component of D. The relative target for the opposite point primitive at u is k_u. The transfer from stable relative resolutions to primitive dimensions is as in the cubic construction.

Set V=C₂∪C₃, let ∂ be the two reduced points C₁∩V, and put P=Σ_t t where t ranges over the marked points of V. In particular u occurs once in P. Write C=B(−u). Sheaves on D or V below are understood as sheaves on the plane by closed pushforward.

## The initial second relative kernel

Evaluation B→k_u and one normal self-extension k_u[−1]→k_u give a right approximation. The other bundle evaluations factor because the inclusions into B are invertible at u. Tangential self-Ext factors through B, while the normal self-Ext is independent. Its fibre K_u sits in
```
C → K_u → k_u[−1] → C[1].
```
The final map is the nonzero class α in Ext²(k_u,C). In regular parameters x,y at u, with x cutting out D and y tangent to D, the normal class on the generators (x,y) has coordinates (1,0). Its lift to B has Koszul differential y, a generator of C_u=yB_u. This gives a nonzero residue. All maps from marks to K_u factor through C: bundles have no stable maps to k_u[−1] even from the next deck (Ext² from a Cartier bundle into a skyscraper vanishes), and the identity from the one point source at u meets α.

There is a single bundle map a:B(−2q)→C up to scaling. On C₁ it is the section vanishing at its two boundary nodes, giving an isomorphism onto C|_(C₁)(−∂). On V it vanishes identically. A section of O_D(2q−u) must vanish on the component containing u, hence on the second component of V by constancy and gluing. A section on C₁ must then vanish at both nodes, leaving the one-dimensional space stated. Replacing 2q by q or 0 yields no sections.

At a marked point of C₁ the bundle map is locally an isomorphism, so it accounts for the point-to-C Ext¹. At each t in P, add the independent, nonzero map k_t[−1]→C representing the elementary extension on D. Thus a right approximation to C is
```
B(−2q) ⊕ ⊕_(t∈P) k_t[−1] → C.
```
The simultaneous point map corresponds to C→C(P), whose cokernel consists of these marked points. Denote the fibre of the full approximation by R. The octahedron identifies
```
R = fib(B(−2q) → C(P))
```
and factors the boundary C→R[1] through C→C(P). Apply this same approximation, composed with C→K_u, to K_u. Its fibre sits in R→fib→k_u[−2]→R[1], and the last map is the composite of α (shifted down once) with that boundary. It vanishes: C→C(P) is multiplication by a tangent parameter in local bases at u, hence induces zero on Ext²(k_u,−). These boundary maps are defined in the ordinary derived category before taking the orbit. Consequently R is a direct summand of the second relative kernel computed with these right approximations.

## The split kernel on V

The explicit map B(−2q)→C(P) has kernel and cokernel
```
F=B|_V(−∂),                 G=B|_V(P−u).
```
Its kernel consists of sections on V vanishing at ∂. Its image consists of sections on C₁ vanishing at ∂, and the quotient is the restriction of C(P) to V. Here B(−2q)|_V≅B|_V since q lies on C₁. We have the triangle
```
F → R → G[−1] → F[1].
```

There are no stable maps from any marked bundle B_i into R. First, Hom(B_i,F)=H⁰(V,O_V(−∂))=0. Second, the only possible deck contribution to maps B_i→G[−1] is Ext²(B_i,σ'G), which Serre duality identifies with D Hom(σ'G,B_i(−3)). The image of every map σ'G→B_i(−3) lies in B_i(−3)|_V(−∂), the subsheaf supported on V. Write n_i for the number of marked points on C_i, i=2,3. On these two components the bidegree of the resulting line-bundle Hom is
```
−n_i + 1_(u∈C_i) − 4,       i=2,3.
```
Indeed σ' preserves the multidegree of G and fixes each component. Both entries are negative because u was marked, so there are no such global sections.

All maps k_t[−1]→R factor through F. The next term Hom(k_t[−1],G[−1]) is zero because G is a pure line bundle on V, with the other deck degrees outside the surface Ext range. For the sources with t∈P, Hom(k_t[−1],F)=Ext¹(k_t,F) is one-dimensional and is generated by the divisor extension. For the other t it vanishes. Thus a valid right approximation to R is the simultaneous point map composed with F→R. Its fibre sits in
```
F(P)[−1] → fib → G[−2] → F(P).
```
The boundary group in the ordinary derived category vanishes. By surface Serre duality Ext²(G,F(P)) is dual to H⁰(V,G F(P)⁻¹(−3)). The component degrees are
```
−2 − 1_(u∈C_i),       i=2,3,
```
since the degrees of P cancel, ∂ has one point on each component and O(−3) has degree −3 on each line. Hence **both F(P)[−1] and G[−2] are direct summands of this fibre**, regardless of the number of marks or their distribution between the two lines. This is the step that removes the potentially large group Ext²(G,F) of the preceding triangle.

## Multirank obstruction

A bounded object supported on D with finite relative projective dimension against these marks has equal Euler ranks at the three generic points of D. Compute the Euler rank as the alternating sum of the stalk lengths of its cohomology over the three surface discrete valuation rings. For each marked bundle this vector is (1,1,1), and zero for each point mark. A deck translate preserves constant multirank, possibly changing its sign. Choose a right approximation at each stage whose generating maps are homogeneous: the orbit Hom is the direct sum of ordinary maps from deck translates of marks, so taking a basis in each component gives such an approximation. The resulting triangles lift to the derived category with support on D. Nonminimal approximations add copies of marks to a relative kernel, hence a finite relative resolution ends in an object whose orbit image is in the additive closure of the marks.

For this last lift decompose the bounded derived object into indecomposables. Each nonzero indecomposable summand has local endomorphism ring. A retraction from a sum of marks in the orbit expresses its ordinary identity as a finite sum of maps factoring through individual deck translates of marks, by taking the degree-zero component of the retraction identity. One such term is a unit in the local ring. The indecomposable is then a summand of that one translate and is isomorphic to it. This proves that the terminal lift also has constant multirank. Additivity in the bounded string of lifted triangles gives the assertion.

Both F(P) and G have rank vector (0,1,1). They have infinite relative projective dimension, as do their indicated shifts. A finite relative resolution of the point target would force finite relative projective dimension for every summand of these boundedly obtained kernels, even if intermediate right approximations were nonminimal. This contradicts the summand F(P)[−1] just obtained and proves the claim.

## Consequence for the two point counts

For the three consecutive bundles or the two separated bundles a point off C₁ forces infinite primitive injective dimensions on both sides. If all the points lie on C₁, at either of the two passing counts there are more than two points, so at least one lies outside {q,−q}. The backward-orbit argument supplies an infinite opposite primitive. The six-step return on the original side also applies because there are more than four points. For the separated pair the intermediate degree-one twist is absent. At every nonexceptional point in the backward-ray argument its maps already lift through the upper bundle, and all the displayed approximations still use the lower and upper bundles. Thus the same opposite proof applies. All other counts fail the full graded lattice test on both sides. These conclusions apply to any locations of distinct smooth rational marks and any common invertible twist L. [First orientation and numerical count](2026-12-02-093849-proper-resolutions-on-the-coordinate-triangle.md).
