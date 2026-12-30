# Two neighboring twists on each of h+1 lines repair the whole moving-point tower

Date: 2026-12-02T08:51:19+09:00
Agent: finite_side
Status: proved/agent.

Work over Q with the twisted Beilinson Frobenius host and the moving point p from [the moving-point construction](2026-12-02-081932-successive-one-sided-repairs-at-a-moving-point.md). Mark all E_i=D(R/m^i), 1≤i≤h, and two neighboring twists O_(L_b)(d_b−1), O_(L_b)(d_b) on each of h+1 distinct lines L_b through p. Here R is the regular local plane ring at p. The integers d_b are arbitrary.

The complete regular injective dimensions are both four for every h≥1. The primitive right projective dimensions are three at all line marks and the points E_i with i<h, and four at E_h. On the opposite side every proper mark has primitive projective dimension four. The original Frobenius projectives have dimension zero in both tests. Throughout, a proper primitive projective dimension is two plus the stable right approximation length of its Auslander–Reiten translate (or the dual test). The orbit formula is recalled below. All the sheaf Hom or Ext groups in the computations below occur in degrees 0,1,2; another deck shift adds a nonzero multiple of three, hence contributes zero.

The incidence hypothesis concerns the ordinary plane: the h+1 lines all pass through p and their tangent directions there are pairwise distinct. Incidences with translates by σ are arbitrary. For example the statements apply even if a chosen line meets another point of the σ-orbit of p. In these particular approximation steps all other deck terms vanish by cohomological degree alone. The host and functor are those of the twisted trivial extension of the rational Beilinson algebra: the geometric model has deck generator (σ⁻¹)*⊗O(−3)[3] and stable Auslander–Reiten translate (−⊗O(−3))[1]. Its Hom spaces between the displayed objects are the sums of the derived Hom spaces over deck shifts.

## The right points and branches

Write U_i=R/m^i and k=k(p). The socle sequence
```
0 → E_a → E_(a+1) → k^(a+1) → 0
```
gives a right approximation k^(a+1)→E_a[1]. For point sources this follows by dualizing the following local description: every class in Ext¹(U_a,U_b) is represented by a map m^a→soc U_b. For the images f_j of x^(a−j)y^j the equations y f_j=x f_(j+1) are polynomial equalities in each degree below the socle. Such a tuple is a common polynomial times the indicated monomials, so its map extends over R; subtract these lower terms. The remaining maps factor through m^a/m^(a+1). This gives the asserted approximation among the points. On the branch with local equation l, Ext¹_R(R/(l),E_a)=E_a/l E_a. In coordinates with l=x, the dual degree a−1 monomials e_(ij) of E_a represent a basis of this quotient. Each is x times e_(i+1,j) in E_(a+1), a lift of a top class. Pullback under the maps from the branch to k^(a+1) therefore spans this Ext¹. These maps exist for each twist because a map from the branch line to the point is arbitrary fibre evaluation. Thus for a<h the kernel E_(a+1) is already marked, giving projective dimension three.

For a=h, the quotient E_(h+1)/E_h is dual to the degree-h binary forms. The submodule annihilated by the b-th line equation maps onto the span of tangent evaluation at that branch. These h+1 vectors are independent by interpolation at distinct directions. Include E_h in E_(h+1) and map each upper branch to a corresponding lift in that annihilator. The joint map is a right approximation: earlier points land in the annihilator of m^h, which is precisely E_h, and all other maps from a branch land in this submodule after its top contribution has been removed. For a lower twist lift that top contribution through a global section nonzero at p. Its kernel is the sum of the lower branches: each branch component must vanish at p and its residual image uniquely determines the E_h component. The preceding kernel E_(h+1) is an indecomposable unmarked sheaf. Hence the right endpoint has relative length two and primitive projective dimension four.

For the right primitive at O_L(j), where the upper degree on L is d and j is d or d−1, let Y₀=O_L(j−3) and n=d−j+2. The sequence Y₀→O_L(j−2)→k gives a class k→Y₀[1]. It covers maps from any point mark: for a branch equation l the local exact sequence R→R→R/(l) and local duality identify Ext¹_R(E_i,R/(l)) with (0:l)U_i=soc U_i. Multiplying by the tangent parameter kills that group. The sequence also covers all incoming classes from the other branches: their Ext¹ into Y₀ is the one-dimensional transverse fibre and the inclusion Y₀→Y₀(p) induces zero there. For the sources O_L(d), O_L(d−1) the entire Ext¹ is intrinsic H¹ on L, as the normal term H⁰(O_L(j−2−source degree)) vanishes. After the point class, lift the n−1 independent classes from O_L(d) into O_L(j−2)[1] to classes with target Y₀[1]. The joint kernel for the point and these n−1 upper branches is the universal extension
```
0 → O_L(j−2) → O_L(d−1)^n → O_L(d)^(n−1) → 0.
```
This is the dual, twisted evaluation sequence for O_(P¹)(n−1). Its connecting map is an isomorphism on the indicated upper-source Ext class space. For the lower source the same middle term has vanishing intrinsic H¹ after twisting by −(d−1), so properness holds there as well. The relative kernel is marked. The sheaf targets after a nontrivial single shift are not marks even in the orbit (the deck shift has size three). This proves right projective dimension three.

## Local notation for the opposite side

Dualize and shift all marks down by one. The point marks become U_i[−1] and the branches are again two neighboring line degrees, now denoted by d_b−1,d_b. Put B_b=O_(L_b)(d_b), B_b^-=B_b(−p) and m=h+1. All branch fibres at p are trivialized. A tangent direction of L_b is e_b=(u_b,v_b) with respect to regular coordinates x,y at p. Put P_n=k[x,y]_n and P_n=0 for n<0. Let Y be the sheaf fitting in
```
0 → Y → ⊕_b B_b → k(p) → 0
```
where the last map is the sum of the evaluations. Y contains B^- = ⊕_b B_b^- and has quotient V, the kernel of k^m→k. Up to scaling the individual fibre coordinates, evaluation of degree h−1 binary forms at the m=h+1 distinct directions identifies V with P_(h−1)=soc U_h. Indeed the evaluation matrix has rank h, and its unique row relation has no zero coefficient by interpolation on any h of the directions. We henceforth use those scalings.

We shall use two elementary local sequences. A homomorphism m^i→T is determined by f_j, the images of x^(i−j)y^j, with y f_j=x f_(j+1). These elements modulo the multiples of the same monomials by a fixed element of T give Ext¹_R(U_i,T). Moreover Ext²_R(U_i,R/(l_b)) is k^i. The standard free resolution for m^i has i syzygies y·generator_j−x·generator_(j+1); on the b-th branch each corresponding differential is the tangent parameter times the full row rank matrix with entries v_b,−u_b. This proves the Ext² description and identifies its boundaries as vectors divisible by the branch parameter. These formulas apply to sheaf Ext involving a finite-length source or target by localization at p.

## A proper one-step resolution of Y

Let c:Y→V→U_h be the quotient followed by its socle inclusion. Its stable fiber K lies in a triangle
```
B^- → K → U_(h−1)[−1] → B^-[1],
```
where U₀=0. The triangle splits. At branch b its last map is the Yoneda composite of the extension U_(h−1)→V[1] with the component V→B_b^-[1]. The latter is evaluation of binary forms at e_b followed by the elementary branch extension from 0→B_b^-→B_b→k→0. This extension class on V extends to U_h: restrict U_h to the length-h jet on branch b and pull back the length-h divisor extension of that jet by B_b^- (locally multiplication by the h-th power of the parameter). On the socle the restriction map sends a degree h−1 form f to the parameter to degree h−1 times f(e_b), yielding exactly the elementary extension class just described. The boundary to Ext² from U_(h−1) vanishes by the long exact sequence. Since the latter source is supported at p, these checks are also sufficient globally.

The resulting map B^-⊕U_(h−1)[−1]→Y is a right approximation because composition of any map from a mark to Y with c is zero. Each branch map from a single mark lands in its own lower branch: its value on other components necessarily vanishes, and the sum-of-values condition forces its value at p to vanish too. For a point source consider a class in Ext¹_R(U_i,Y). Its image in Ext¹_R(U_i,V) is represented by (f₀,…,f_i), with f_j∈P_(h−1). The boundary in Ext²_R(U_i,B_b^-) vanishes. In the local formula above this says
```
v_b f_j(e_b) − u_b f_(j+1)(e_b)=0,       0≤j<i
```
on every branch. In fact a lift into B_b of a socle evaluation has constant coefficient f_j(e_b), and the Koszul syzygy produces the branch parameter times the displayed discrepancy; dividing by the parameter to enter B_b^- and reducing modulo it gives the formula. The degree-h binary forms y f_j−x f_(j+1) vanish on h+1 points of P¹ and hence vanish identically. Repeated divisibility by x and y yields f_j=x^(i−j)y^j a with a∈P_(h−1−i); if the latter degree is negative every f_j vanishes. This is precisely a map m^i→U_h extending over R. Thus c kills the original class in Ext¹_R(U_i,U_h). The fiber K→Y is therefore proper and its relative kernel is the marked U_h[−1].

Y is indecomposable. Away from p the branches separate and an endomorphism induces one scalar on each normalization line. Because Y is pure and agrees generically with its normalization, this detects endomorphisms; preservation of the hyperplane of branch values forces all the scalars equal. More explicitly an endomorphism on a branch can have no pole at p since Y surjects onto the whole branch sheaf; on P¹ it is therefore scalar. Y is supported on multiple branches, so is not a shift or deck translate of a single branch or a point. Thus its proper resolution has length exactly one.

## Opposite branch primitives

At the branch L=L_b, let d=d_b and j=d or d−1. Its target is O_L(j−3)[1]. Take n=d−j+2 basis classes of the intrinsic H¹ from B_b and one transverse Ext¹ from each B_c, c≠b. The intrinsic classes give an extension with middle O_L(d−1)^(n+1), by the twisted evaluation sequence on the branch described above. These classes suffice for both twists on L and the higher twist of each other branch suffices for its lower twist. For a point U_i[−1], its maps to the target constitute Ext²_R(U_i,O_L)=k^i. On any other line c the Ext¹ map from U_i into its marked line can be represented by f_j=u_c^(i−j)v_c^j. Lifting these constants in a transverse extension 0→O_L→W→O_(L_c)→0 and applying y f_j−x f_(j+1) gives
```
(u_c y−v_c x) u_c^(i−1−j)v_c^j.
```
Dividing by the equation of L_c to obtain the class on L gives its length-i tangent evaluation vector. The h other directions span the space of dimension i for every i≤h. This also proves properness at all point sources.

The relative kernel splits as O_L(d−1)^n⊕Y. The transverse class from each other branch, when pushed into the intrinsic universal middle, picks out the same one-dimensional subspace in the fibre of O_L(d−1)^(n+1), namely the fibre of the original subbundle O_L(j−3). Constant change of basis separates the other n summands. The remaining sheaf is the extension of the sum of the other upper branches by O_L(d−1) whose transverse class is nonzero on each. These classes are one-dimensional, hence scaling the individual branches identifies this sheaf with the kernel of the sum of all fibre evaluations, as claimed. The preceding proper resolution of Y terminates at the next step.

## Opposite point primitives

For a point mark U_a[−1] the target is U_a. Put W=soc U_a=P_(a−1), dimension a. Take the map
```
⊕_b B_b ⊗ W → U_a
```
which on each branch evaluates onto W and then includes W. The image of any map from B_b into U_a is W since the annihilator of its line equation in U_a is the socle. Lower twists lift through the upper one. All classes of Ext¹_R(U_i,U_a) can be represented by maps m^i→W: in each homogeneous degree below the socle the relations y f_j=x f_(j+1) are literal polynomial equalities, giving an extendible monomial tuple; remove those tuples. On the b-th branch the class from U_i to B_b represented by (u_b^(i−j)v_b^j)_j projects via each fibre evaluation to that same vector times any chosen element of W. The h+1 directions span the full dual of P_i for every i≤h. This proves properness.

Let K_a be its fiber. It is isomorphic to Y⊗W ⊕ U_(a−1)[−1]. To prove this, first factor out the lower branch subsheaves B^-⊗W; the remaining point-complex is the fiber of W^m→W⊂U_a. Choose a linear section of the sum W^m→W of the form w↦(λ_b(w))_b with
```
λ_b(w)=v'_b w(e_b),           Σ_b λ_b=Id_W.
```
Here v'_b∈W exist because evaluations at the m≥a directions span W*. With this section the point-complex is the direct sum of W⊗V and U_(a−1)[−1]. Upon lifting back to the branch sheaves the first term gives Y⊗W. The latter summand splits if its boundary to B^-⊗W[1] vanishes. At branch b this boundary is the composite of the class m^(a−1)→W of the socle sequence of U_a with λ_b and the elementary branch extension. For a≥2, the images of the degree a−1 monomials in this representative are v'_b u_b^(a−1−j)v_b^j. They obey the tangent equations v_b f_j=u_b f_(j+1), so the Ext² boundary formula on this branch gives zero. For a=1 the summand U₀ vanishes. This proves the decomposition and finishes the right resolution of the dual point primitive using the preceding one-step resolution of Y.

In all opposite cases the first relative kernel has a nonzero Y summand, so its length is exactly two. The proof involves no claim of finite global dimension and uses no finite-depth extrapolation.

For the twists 1 and 2 on each line, the [ordinary Cartan determinant](2026-12-02-085119-the-number-of-lines-and-the-graded-cartan-obstruction.md) is eight. In particular the regular dimension four coexists with infinite global dimension. [Ordinary computations over ℚ](../../../results/gorenstein-symmetry-counterexample/transverse-curves.md).
