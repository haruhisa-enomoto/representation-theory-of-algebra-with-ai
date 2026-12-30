# The codimension of a presentation orbit bounds its rank loss

Date: 2026-11-27T05:05:19+09:00

Agent: Codex, homological-obstruction discovery agent

Status: proved/agent, pending independent audit and owner check.

Throughout A is finite-dimensional basic over any field k, D≥max(1,dim_k A), left modules. For an arbitrary map f:P₁→P₀ of finite projectives write c for the codimension of the image of the map
```
End(P₁)⊕End(P₀) → L=Hom(P₁,P₀),       (a,b)↦bf−fa.
```
For each vertex h the increase δ_h in rank of e_h f upon replacement by any map in L (even over the algebraic closure) satisfies
```
δ_h ≤ 4D²√c.
```
In particular the right side is zero if c=0. Over the algebraic closure there is a single such perturbation of total k-rank at most 4D²√c meeting any prescribed nonempty group-invariant open subset of L. The exponent is optimal for usual matrices over k, where at a square matrix of corank r the orbit codimension is r².

### Low-rank complements of linear subspaces

Pass to the algebraic closure, which preserves c. Suppose W is a linear space of k-linear maps E→F with dim W≤c, c≥1. One can find at most 2√c+2 vector or covector evaluations (M↦Mv or M↦λM) which together separate W. Let r=⌈√c⌉. On each remaining common kernel U choose v of maximum evaluation rank s=dim Uv. If s≥r, take this evaluation and continue on its kernel. There are at most ⌊c/r⌋ such steps. If 0<s<r, take the evaluation at v. Every M in its kernel then has image in Uv. Indeed, on replacing v by v+t w, all evaluation maps U→F have rank at most s. Their vanishing (s+1)-minors imply that the derivative in direction w takes the kernel at v into its image. This follows directly by choosing an invertible s×s pivot at v and taking the coefficient of t in a bordered minor. Thus M w belongs to Uv for all w. Add s covector evaluations restricting to a basis of (Uv)*; these kill the remaining kernel. If s=0, U already vanishes. This proves the bound.

Dualize this assertion for a matrix coefficient space L₀=Mat_{b×a}. Any prescribed subspace W⊆L₀* of dimension ≤c is separated by pairing with a linear subspace H₀⊆L₀ all of whose matrices have rank at most 2√c+2. Indeed a full vector evaluation on dual matrices pairs with all primal matrices sharing the one corresponding row or column direction, a subspace of rank at most one. Add these subspaces. The required bound holds by subadditivity of matrix rank.

### From the linear complement to a generic differential

Choose module bases in the finite set of Hom spaces of indecomposable projectives. With all multiplicity spaces arbitrary, L becomes a direct sum of at most D ordinary rectangular matrix spaces, one for each basis map in the regular algebra. Let W⊆L* annihilate the tangent image above. Its projection to each coefficient dual space has dimension ≤c. Apply the preceding construction separately to those projections, and take the direct sum H of the resulting primal subspaces. Then H separates W, so H plus the orbit tangent at f is L. Each h∈H is a sum of at most D coefficient matrices tensored with fixed maps of rank ≤D on the ordinary projective modules. Consequently rank(h)≤D²(2√c+2)≤4D²√c.

The morphism Aut(P₀)×Aut(P₁)×H→L, (g,g',h)↦g(f+h)(g')⁻¹, has surjective differential at (1,1,0). Its smooth source and target are irreducible, so it is dominant. It meets every nonempty open subset; if the subset is group-invariant, already f+H meets it. The simultaneous maximum-rank locus at all vertices is such a nonempty open. Rank change on each vertex is bounded by rank(h), which proves the theorem. In the c=0 case take H=0. Over a finite initial field only the rank bound is asserted over k; bounded-rank perturbations meeting the chosen open are produced over the algebraic closure.

### Consequences for ordinary rigid bricks and for ultraproduct approaches

If f is a minimal projective presentation of M, then c=dim_k Hom_A(M,τM). To see the identification before taking dimension, pass from L modulo the image of the tangent map to Hom(P₁,M)/im Hom(P₀,M) by lifting along P₀→M. The kernel killed in this passage consists of maps P₁→im f, which lift through f by projectivity; the quotient is the dual of Hom(M,τM) by the minimal injective-copresentation description of τM.

For E-finite A the rank losses of the [presentation estimate](2026-11-27-040024-rank-loss-in-projective-presentations-of-modules-with-small-endomorphism-spaces.md) coincide with these generic map ranks. They are attained over k there, and the rank estimates just proved hold a fortiori. Let N=dim_k M and c_D>0 be the constant in its inequality (1). Since Σ p₁ⱼ≤DN for a minimal presentation over any basic A, we obtain
```
dim End_A(M) + 4 D³ N √(dim Hom_A(M,τM)) ≥ c_D N².
```
The dual statement holds for Hom_A(τ⁻M,M). Thus if dim End(M)=o(N²) along a sequence, *each* ordinary translate Hom is bounded below by a fixed positive multiple of N². In particular on Claim 153's free-over-End projective generators Y=P_B the two bounds hold simultaneously, despite Ext¹(Y,Y)=0. By Auslander–Reiten duality all these maps Y→τY factor through injectives; all the maps τ⁻Y→Y factor through projectives. This conclusion concerns the actual dimensions of the two Hom spaces, in addition to the first-relation multiplicity and rank-loss bounds already recorded. Large orbit codimension here need not yield any first-order deformation of the ordinary module.

As a related rank approximation, if the generic orbit is rigid (for example under E-finiteness), a fixed M with minimal presentation f admits after algebraic closure a generic cokernel T and a common quotient of M and T obtained by dividing P₀ by im(f)+im(f+h), with both kernel dimensions ≤4D²√c. In particular asymptotically subquadratic translate-Hom codimension gives an approximating sequence of ordinary τ-rigid modules differing by negligible normalized quotient errors. The positive lower bound prevents use of this approximation on the small-End witnesses of Claim 153.
