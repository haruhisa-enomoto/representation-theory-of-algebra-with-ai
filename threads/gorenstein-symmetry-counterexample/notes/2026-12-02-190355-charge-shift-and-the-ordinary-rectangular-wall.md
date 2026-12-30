# Homogeneous derivatives on the rectangular cokernel and a generic Euler obstruction

Date: 2026-12-02T19:03:55+09:00
Agent: direct_entrance
Status: proved/agent. Independent audit deferred.

Use the spatial Weyl variables z_i,∂_i with bidegrees (1,0),(−1,1), a central u of degree (0,1), commuting z's and commuting ∂'s, and [∂_i,z_l]=δ_il u. Write E=Σ z_i∂_i and λ_s=E−s u on the spatial row s, a central family across rows (with vertical degree one). The algebra B is the full finite interval on 0≤s≤S and 0≤j≤D; thus by definition its path spaces are the homogeneous Weyl components for differences of vertices. On the simultaneous affine polynomial and dual polynomial families the earlier gl generators can be set to a_ij=−z_j∂_i; the scalar t may be set to tr(a)+(s+1−d)u. Shearing the old rectangular target by subtracting the column of ∂_i applied to its second entry replaces (Q,μ) by (cI,μ), where c=−(λ_s+u), with the degree and spatial level matched at each vertex. The identity uses (∂_i z_j)=(z_j∂_i)+uI.

The resulting ordinary path bimodule can be given a homogeneous left Weyl action without inverting c. Start with the right presentations
```
 (cI,μ):(P_(s,2j))^d → (P_(s,2j+1))^d ⊕ P_(s+1,2j)
```
with μ(v)=Σ z_i v_i. In the full uncharged Weyl algebra c is injective on these right path rows by the PBW filtration with commutative polynomial associated graded. On the target quotient put
```
 z'_i(a,b)=(z_i a,z_i b),   ∂'_i(a,b)=(c∂_i a,c∂_i b−u a_i),   u'=cu.
```
The source operators have z'_i=z_i, ∂'_i=c∂_i and u'=cu. Central families in these formulas are taken at the actual matched spatial level. One has ∂'_i(c v,μv)=(c²∂_i v, c μ∂_i v), using ∂_i μ(v)=μ(∂_i v)+u v_i. The spatial relations therefore descend. The commutators are [∂'_i,z'_l]=δ_il cu, [∂'_i,∂'_l]=0; in the second case the two lower-left cross terms are symmetric in i,l. The displayed degrees require the doubling of the vertical j step. On the quotient λ'_s=c(λ_s+u): subtracting these two operators on a class gives the relation vector −(c u a,u μ(a)). An increasing positive charge and the distributed opposite charge therefore undergo the normalized translation λ/u↦λ/u+1 wherever c/u is nonzero. This is an actual left action before specializing to those modules. The doubled vertical operator separately fails the campaign's stable-eigenvalue test.

Over the charge curve take the degree-preserving relation E−s u=λ u on the finite chart and shift λ to λ+1 on output. For the version whose source first component is P_(s,j) and first target is P_(s,j+1), replace c by c'=−(λ+1) in the derivatives, setting the lower-left term to −a_i (rather than −u a_i); the scalar multiplying the first component of the column is c'u. The same computation works without doubling. At the singular fibre λ=−1, on the affine polynomial module with V_(s−1) at spatial s (negative symmetric degrees zero), the column is (0,Mult). Provided the actual finite-window path rows compute those affine values, its cohomology at s=0 has only k in degree zero. At s≥1 its degree-zero value is W*⊗V_(s−1) and its degree-minus-one value is ker(Mult:W*⊗V_(s−1)→V_s). Output u is zero on the representative complex. On zeroth cohomology only the derivatives from s=1 to s=0 survive, as coordinate projections with a minus sign. Distinguish this calculation with affine row evaluation from a conclusion about propagation of arbitrary u-singular inputs.

## Exact generic-fibre class test

There is an independent obstruction already on the generic fibre of the above *different vertical slice* column. At a fixed generic charge write p=s+j,q=j, and h(n)=binomial(n+d−1,d−1) as a polynomial in n; write h₊(n)=h(n) for n≥0 and zero otherwise. The charged Cartan path dimensions between two rectangle vertices are
```
 G_(p,q),(a,b) = h₊(p−a) h₊(q−b).
```
Indeed in the uncharged Weyl algebra order the z monomials, the commuting ∂ monomials, and u. For any increments (Δp,Δq) the PBW count is Σ_k≥0 h₊(Δp−k)h₊(Δq−k). The central charge element of bidegree (1,1) is a homogeneous nonzerodivisor: in a filtration in which its top part is the nonzero polynomial Σ z_i∂_i the associated graded is an ordinary polynomial domain. Quotienting by it subtracts the same sum shifted once, giving the formula. This computation concerns the charged path-image interval, rather than a quotient with additional extraneous boundary relations.

Suppose S,D≥d−1. For indices (a,b)=(s₀+j₀,j₀), 0≤s₀,j₀<d, the left projective column f_ab agrees throughout the entire rectangle with the polynomial h(p−a)h(q−b). If q<b, the latter vanishes as b≤d−1; if q≥b then p≥q≥b so p−a≥−(d−1). Thus all negative differences needed are genuine zeros of h. These d² projective profiles form a basis of the space obtained by evaluating bivariate polynomials of degree ≤d−1 in each variable: for each fixed b the d distinct shifts in a form a basis in p, and the b shifts likewise form a basis in q. Evaluation is injective, as seen first on the d horizontal points in each of the d initial rows and then on those d rows.

For projectives the Euler pairing on these vectors is just evaluation, so χ(f_ab,f_ce)=h(a−c)h(b−e). The same formula holds for all the shifted polynomial profiles indexed by arbitrary integers a,b,c,e, by interpolation in each pair of indices (the initial d² sampling points are unisolvent in the parameters just as above). The class T of the rectangular column on this space is
```
 T f(p,q)=d(f(p+1,q+1)−f(p,q))+f(p+1,q).
```
On the projectives this is just the dimension of the corresponding actual path components of the target minus source, since c'u is injective at the generic charge. The formula remains valid at increased p or q by the same clipped-polynomial check. Thus T is unipotent on this full polynomial space, being a constant-one linear combination of commuting unipotent translations. Every such vector is in the stable image. Nevertheless for f=f_00 one has
```
 χ(f,f)=1,   Tf=d f_(-1,-1)+f_(-1,0)−d f_(0,0),
 χ(Tf,Tf)=1+2d²−d⁴ .
```
The last computation uses h(0)=1,h(1)=d,h(−1)=0. For d≥2 this violates the stable Euler isometry demanded by either finite regular side. The argument uses only the generic fibre class; it does not establish any projective-parameter global realization. At d=2 the self-pairing changes by −8.

Finally the variant with equal vertical slices in *both* first components has a different class and is not ruled out by this test. On the chart use the column (c'I,μ) from (P_(s,j+k))^d to (P_(s,j+k))^d⊕P_(s+1,j+k). The same left Weyl relations follow with ∂'_i(a,b)=(c'∂_i a,c'∂_i b−u a_i), u'=c'u. Away from λ=−1, the two first slices cancel and the generic class is the single translation (s,j)↦(s+1,j+k). Controlling the actual wall graph and the global projective-line coefficient is a separate task.

The equal-slice variant has an [ordinary global realization and a singular-fibre obstruction](2026-12-02-185525-a-globally-isometric-charge-transfer-with-a-singular-fibre.md).
