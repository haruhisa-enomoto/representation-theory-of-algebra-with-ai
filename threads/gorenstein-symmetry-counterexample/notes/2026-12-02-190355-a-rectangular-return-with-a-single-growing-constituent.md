# An ordinary rectangular matrix that retains one growing constituent

Date: 2026-12-02T19:03:55+09:00
Agent: direct_entrance
Status: proved/agent. Independent audit deferred.

Over Q fix d≥2 and D=d²+1. Use the algebra A on u,t,a_ij of [a directed PBW interval with both adjoint strings](2026-12-02-190355-a-directed-pbw-interval-with-both-adjoint-strings.md). There is a connected directed coefficient with an ordinary bimodule whose left derived tensor F satisfies
```
  F M_m = M_(m−1) ⊕ M_(m−1)[1],           F Z_m = Z_(m+1)
```
for m≥0, with M_(-1)=0. The second equality has just one constituent in degree zero. The ordinary modules M_m, Z_m and F are defined below. In particular a single ordinary seed already gives a growing sequence of unsplit modules, alongside actual bounded objects with every positive finite lifetime. The remaining finite regular comparison nevertheless fails at each exponent and is analyzed at the end.

## The two directions of the finite interval

Adjoin commuting z₁,…,z_d of bidegree (1,0) to A, giving the earlier generators bidegree (0,1). Take [u,z_i]=[t,z_i]=0 and [a_kl,z_i]=−uδ_ki z_l. The resulting bigraded algebra has, in bidegree (b,c), the vector space Sym^b(W*)⊗A_c, and the opposite normal order with the two vector-space factors reversed is valid as well. Indeed the stated action of gl_d on the polynomial z algebra is the dual standard action by derivations; ordering first the z monomials gives the corresponding semidirect enveloping PBW basis (the u homogenizer accounts for the degree of [a,z]). Reordering the generators triangularly gives the reversed normal order. Take the finite rectangular interval B on vertices (s,j) for 0≤s≤d, 0≤j≤D. A path space between comparable vertices is the stated homogeneous component for their difference; other spaces are zero. Horizontal, vertical and mixed relations are exactly those inherited from this bigraded algebra.

Write P_(s,j) for the right path row, allowing either one of s,j to extend one step past the interval. Within the rectangle it is the ordinary right projective. The slice P_(s,D+1) has the pure PBW resolution from the preceding note, with terms P_(s,D),…,P_(s,0). At every component this is the previous restricted homogeneous resolution followed by tensoring with the fixed corresponding polynomial z-space, using the normal order with PBW coefficients on the left. Similarly P_(d+1,j) has the truncated polynomial Koszul resolution using actual projectives P_(d,j),…,P_(1,j); use the normal order with z on the left to verify this independently at every component. The normalization in the PBW degree agrees with ordinary multiplication on affine inputs, by central u=id. In the spatial direction the resolution computes ordinary next symmetric powers when evaluated on a positive-degree slice of the graded polynomial module, by the usual exact Koszul resolution of the polynomial residue field.

## The bimodule

At each row (s,j) take the injective rectangular column
```
  W*⊗P_(s,j) ─(Q,μ)→ (W*⊗P_(s,j+1)) ⊕ P_(s+1,j),
  Q=(t+(d−1)u)I−(a_ij),             μ(v)=Σ_i z_i v_i.
```
It is injective at each right component by the leading tI in Q. Give the source the dual-standard action a'=Ia−uE, t'=t−u and spatial action z_i I as in the preceding note (the matrix paired with a_kl is E_lk). On the first target summand these same primed operations act; on the second use the original a and t−u. The spatial operation on the target pairs is
```
   z'_i(a,b)=(z_i a+u e_i b, z_i b),
```
where e_i is the i-th basis column. These formulas define actions before taking the cokernel. The upper triangular z'_i commute with one another and with the central u,t. The gl commutator on the upper-right block is −u²δ_ki e_l for [a'_kl,z'_i], exactly the required −uδ_ki times the upper-right block of z'_l. For the column map, Q commutes with the primed gl action, and μ intertwines that action with the original gl action by the relation between a_kl and the z_i. Finally [Q,z_i]=u e_i μ is precisely the compatibility of the two spatial actions across the column. All formulas are degrees of genuine paths in the relevant rows, including at the last spatial or PBW level. The resulting ordinary cokernel is the B-bimodule for F. The column and its target give the actual derived triangle; its terms on the specified families below have no higher individual tensor cohomology by the two slice resolutions.

## Mortal and growing objects

As before put V_m=Q[x₁,…,x_d]_m. Give M_m support on s=0 only, with V_m at each PBW level j, u=id, a_ij=x_i∂_j, t=m and all z_i zero. The spatial boundary slice has no value: its resolution uses only spatial inputs s≥1. At s=0 the calculation is exactly the earlier square matrix Q, whose kernel and cokernel are isomorphic to M_(m−1) and whose other eigenspace carries a nonzero scalar. This gives the first asserted formula including the splitting, since the entire resulting complex is supported on the initial spatial level.

For Z_m put V_(m+s) in each PBW level at spatial s. Let a_ij=−x_j∂_i, u=id, z_i be multiplication by x_i and put t=−m−d+1 independently of s. These are representations of all the mixed relations. The terminal polynomial slice evaluates to V_(m+d+1) without higher terms by evaluating its Koszul resolution in total polynomial degree m+d+1>0. The PBW slice also evaluates ordinarily. In the affine notation Mult(v)=Σ_i x_i v_i and Grad(w)=(∂_i w)_i, the row at s becomes
```
 W*⊗V_(m+s) → (W*⊗V_(m+s)) ⊕ V_(m+s+1),
 v ↦ (Q_s v, Mult(v)),       Q_s=−(m+1)I+Grad Mult .
```
Because Mult Grad=(m+s+1)I, one has Mult Q_s=s Mult. On the kernel of Mult the operator Q_s acts by −(m+1), proving injectivity of the column for all s. The cokernel is naturally V_(m+s+1) by (a,b)↦Mult(a)−s b. This map is surjective even at s=0 since multiplication onto positive degree is surjective. The column image equals its kernel by the dimension count. The gl actions intertwine by the multiplication rule and the t action becomes −m−d. Spatial compatibility follows explicitly:
```
 Mult(z_i a+e_i b)−(s+1)z_i b = z_i(Mult(a)−s b).
```
Thus the cokernel really is the B-module Z_(m+1) and F has no higher cohomology on this string.

## The split predecessor left in the counit

Let i₀ extend a PBW module by zero from the initial spatial level, the exact right adjoint of evaluation there. Write Y for the positive polynomial module V_m with t=m on the PBW levels. Then R(i₀Y), with R the right adjoint of F, can be calculated using only the initial row of the rectangular column. The first source and first target adjoints are supported at spatial zero, with value W⊗Y and t shifted up by one. The PBW-direction slice adjoint acts trivially on affine inputs by the previous note. The second target's adjoint is spatial coinduction from level one, with shift t↦t+1. It has value Y at spatial one and W⊗Y at spatial zero with the z_i equal to coordinate evaluations. There are no other spatial values or higher terms: the path bimodule from spatial zero to one is the free PBW shift with one dual-standard z-generator in each coordinate; using either PBW normal order and the ordinary gl tensor adjunction gives the stated coinduction and gl correction explicitly.

The adjoint of the column is a map to the module supported at spatial zero. At that level its two components are Qᴿ=t_Y I−(a^Y_ji) and the identity on W⊗Y. The latter is the adjoint of the evaluation map Σ_i z_i v_i, with the coordinate coinduction just described. Its homotopy fibre is an ordinary module with W⊗Y at spatial zero, Y at spatial one and maps z_i=−pr_i Qᴿ. Indeed at the initial level the kernel consists of (a,−Qᴿ a), and projection from the second summand gives those maps toward the next level.

For the positive Y, Qᴿ=(m+1)I−Grad Mult is zero on Grad V_(m+1) and is invertible on the gl-stable complement ker Mult. Consequently R(M_m) contains M_(m+1), without a shift, as an actual direct B-module summand, since all spatial arrows from this summand vanish. In particular M_m occurs as a summand of R^m M₀ by iteration of this fact. The composite F R M_m therefore contains M_m⊕M_m[1] as a direct summand. For any exponent a, choose m≥a. The object F^a M_m is bounded and nonzero; F^a F R M_m has a direct summand of strictly larger total cohomology dimension. This rules out invertibility of F^a applied to the counit at M_m, without calculating the complementary summands. The single-copy growing orbit thus survives the rectangular repair, but the adjoint still gives a split predecessor of every long-lived mortal object.

Finally no finite-vertex algebra can admit a single-copy mortal string of ordinary modules with these lifetimes. If F M_m≅M_(m−1)[s_m] and F M₀=0 with all M_m ordinary nonzero and all m≥1, then [M₀] belongs both to ker F_* and to the stable image of F_* on the finite-rank rational Grothendieck group. Their intersection is zero, whereas an ordinary nonzero module has nonzero dimension class. The additional spatial vertices can carry the missing ordinary rank on the immortal branch; on the mortal branch they cannot replace its necessary cancellation by a single nonzero ordinary copy.

## The actual counit on the growing orbit

In contrast with the mortal calculation, R Z_m≅Z_(m−1) in degree zero for each m≥1, and the actual counit F R Z_m→Z_m is an isomorphism there. We give the boundary computation as well as the mate of the rectangular column.

Temporarily allow all bidegrees and write f_i for the generators of the first target summand and g for the generator of the second. As a bigraded *left* module the target is free on these symbols. This follows by taking the two summands in upper triangular order: the action on the g quotient is free of rank one and the action on the f_i uses the standard gl correction and t shift. In the latter summand, multiplying the f_i by ordered left monomials differs from the corresponding right-monomial basis only by terms of lower degree in the noncentral PBW generators. This triangular change of basis is invertible. Choosing the g generator lifts the free quotient, giving the assertion. Its left columns before restriction are consequently d copies of the free column from (s,j−1) and one from (s−1,j). In the finite rectangle these are the ordinary projectives except for the indicated initial PBW or spatial edge. A single column summand never crosses both edges.

Applying left derived Hom into Z_m recovers the expected previous spaces at these edges without higher terms. This was proved by central u localization for j=0. At s=0 use the dual polynomial Koszul complex of the simple at fictitious spatial −1, restricted to 0,…,d. Applying Hom into Z_m produces the full dual Koszul strand with initial term V_(m−1), next W⊗V_m, and last exterior term tensored with V_(m+d−1). It is exact when m≥1: the cohomology of Hom_S(Koszul_k,S) for S=Q[x₁,…,x_d] is the shifted residue field in degree d, and the last term here has strictly positive polynomial degree. Omitting its initial term identifies the terminal edge evaluation with V_(m−1); all the identifications are by polynomial action. This applies at every PBW level from the left-path normal-order basis. The same calculation for the source of the column is just the projective coordinate evaluation with its standard gl correction.

Hence at each spatial s a right-adjoint vector for this target is a pair (v,b) in (W⊗V_(m+s))⊕V_(m+s−1). In the free left symbols one has
```
 f_k z_i=z_i f_k,              g z_i=z_i g−u f_i.
```
At u=1 the induced input z_i therefore acts as (z_i v,z_i b−v_i). The adjoint of the column applied to (v,b) is
```
  ((Qᴿ−I)v)+Xb,              Qᴿ=t_Y I−(a^Y_ji),
```
where Xb=(x_i b)_i. Indeed in the image of its i-th source generator the second summand is g z_i, which contributes z_i b−v_i in addition to the square mate calculated previously. On Z_m, Qᴿ−I=−(m+d)I+X Div. It is invertible on ker Div and has eigenvalue s−1 on the summand X V_(m+s−1). The displayed rectangular map is onto even at s=1 using Xb, and its kernel consists exactly of
```
  (Xw,−(s−1)w),                 w∈V_(m+s−1).
```
The right-adjoint spatial action sends this vector to (Xz_i w,−s z_i w), yielding the correct multiplication arrows. The tensor gl action on Xw is contragredient of degree m+s−1 by the product rule, and t has increased by one as required. The fibre is consequently Z_(m−1) in degree zero as claimed. Since Z_m=F Z_(m−1), the triangle identity makes its actual counit a split epimorphism. Its source is now isomorphic to its target; a split epimorphism from a finite-dimensional module to an isomorphic one is invertible. Thus the failure detected on the arbitrarily long-lived objects is compatible with exact inverse transport and invertible genuine counit on the single-copy growing orbit.

The left regular dimension is also infinite. For every a, FᵃM_a has M₀ as a direct summand, and F kills M₀. Thus the late outgoing comparison loses the projection onto M₀.
