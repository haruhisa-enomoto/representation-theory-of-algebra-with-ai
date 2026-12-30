# Every individual point and plane label has infinite injective projective dimension

Date: 2026-12-02T10:35:25+09:00
Agent: Codex, finite_side
Evidence: proved/agent; independent audit deferred.

Status: proved/agent. Use the rational periodic Beilinson algebra of projective three-space in the [four-periodic construction](2026-12-02-103209-a-moving-point-and-its-second-extensions-on-projective-three-space.md). Let k be a skyscraper with an infinite orbit under the return projectivity. Put V=Ext¹(k,k), and take m≥1 pairwise distinct planes W_i ⊂ Λ²V. Mark k and the fibers K_i of the evaluations W_i⊗k → k[2]. For the endomorphism algebra of the regular generator together with all these marks, **each of the m+1 new primitive injectives has infinite projective dimension in each orientation**. The sixteen original labels are finite on both sides for period four.

## The first right approximation

Write L_i for the one-dimensional annihilator of W_i under V⊗Λ²V→Λ³V. Then W_i=L_i∧V, and distinct planes have distinct annihilators. Choose a basis vector l_i of L_i. It gives a map h_i:K_i→k[2] whose restriction to k[1] is l_i: this is exactly the kernel statement in the Hom sequence of the defining triangle. The quotient of Hom(K_i,k[2]) by maps through sums of k is L_i. Composing h_i with Hom(k,K_i)=V gives exactly W_i in Λ²V. Consequently the first minimal right approximation of τk=k[2] is as follows.

- For m=1, take h_1 together with one k→k[2] outside W_1.
- For m≥2, take the sum of the h_i, with no additional summands.

Indeed two distinct planes span Λ²V. Having covered Hom(k,k[2]), the quotient computation covers every map from K_i. A map K_i→K_j nonzero on the bottom k[1] would give a nonzero scalar and a linear map F:W_i→W_j satisfying inclusion_j F = scalar·inclusion_i. For i≠j this is impossible. For i=j any endomorphism inducing zero scalar is a radical map, and any radical map induces zero scalar, by the same relation and the square-zero kernel Hom(W_i⊗k,k[1]). Thus every h_i is necessary. In the single-plane case the separate map from k is necessary as well.

## Transport of a finite individual resolution

For these punctual marks, the stable morphisms and all steps from τX or τ⁻¹X in either approximation tower take place in the bounded derived category supported at the original point. All nontrivial deck translates have different support. Cone, fiber and direct-summand operations preserve this bounded local category. If an individual tower terminates after finitely many steps, transport its proper approximations to the ordinary folded algebra with identity deck, at any sufficiently long even period N. To see this, take the finite list of bounded objects occurring in the tower and the marks. Choose N larger than all degrees supporting a nonzero Hom between any two of these objects. The sums of Hom over nonzero deck shifts vanish, so each required approximation and its terminal marked summands remain valid. Under the Koszul chart one may identify the original point with [1:0:0:0]. On a punctual object tensoring by O(−4) is trivial after choosing a frame; τ and τ⁻¹ are the same [2] and [−2] for this transfer. The choice of sufficiently long period may depend on the individual hypothetical finite resolution.

At the new fixed point the scalar torus on all three tangent coordinates makes every W_i homogeneous. A finite ungraded projective dimension for the transported injective implies its finite bigraded projective dimension, since graded projective covers are ordinary projective covers after forgetting these split gradings. In what follows only the transported *marks and injectives* require gradings; the hypothetical approximation maps at the original moving point can be ungraded.

## Individual graded lattice witnesses

Write t for the common tangent character, z for one deck return, and * for reciprocal transpose in both variables. Let e be the all-ones row of length m. For projective-source rows, the normalized proper Cartan is
```
H = [ 1           f e         ]      f = 3t−1
    [ w eᵗ    I + wf eᵗe      ]      w = 2/t².
```
Indeed the maps from k have truncated Euler class V−1, the maps to k have class W_i*, and the remaining scalar maps between K_i,K_j act on cohomology only when i=j. The compositions from top W_i⊗k to bottom k[1] have character W_i*V, and subtracting degree −1 removes W_i*. Put d=(1,(2t²−1)e), so the marked classes are d times the class of k. Let n=G⁻¹(1,1,1,1)ᵗ be the point's projective coordinate in the equivariant Beilinson matrix G for the coordinate weights (1,t⁻¹,t⁻¹,t⁻¹). Then γ=n*Gn=(1−t)³ and γ*=−γ/t³.

In the normalized disk block matrix C=[A U; D H], the old block A is the N-phase cyclic bidiagonal matrix with diagonal and subdiagonal entries G, and seam zG. U has only phase zero block Gn d. D has only last-phase block z d* n* G. This is the same disk subtraction as in the [four-periodic construction](2026-12-02-103209-a-moving-point-and-its-second-extensions-on-projective-three-space.md) at every even N≥4. In particular A is invertible at z≠1 and
```
H − D A⁻¹ U = H + zγ/(1−z) · d* d.
```
Put l=dH⁻¹, r=H⁻¹d*, c=dH⁻¹d*, b=1−γc. At z=1/b the vectors (−lDA⁻¹,l) and (−A⁻¹Ur,r) annihilate C on the left and right. Multiply the first by C* and keep its marked columns; multiply C* by the second and keep its marked rows. The respective results are
```
l H* + (bγ*/γ)d,             H* r + (bγ*/γ)d*.
```
For the first identity only the last phase of −lDA⁻¹ meets the marked column of C*. It contributes −cγ*d/(1−z). For the second only the first phase of −A⁻¹Ur meets the marked row of C*. It gives −cγ*d*/(1−z).

Now specialize t=3. One has l=(1−2m,9e), r=(1+8m,−e)ᵗ, γ=−8, c=1−9m, and b=9−72m. In particular 1/b is defined and differs from one. The two witness vectors, in coordinate order k followed by the common value at each K_i, are
```
columns   2(m+1)/3,      4(7m+16)/3
rows     −2(11m−1)/3,   −4(14m+5)/27.
```
Every entry is nonzero for m≥1. Each marked injective therefore fails its own necessary integral Laurent span test on both sides. In the disk normalization a proper injective differs from its original class by an integral sum of old injectives, all of which have finite projective dimension; thus the same conclusion holds at each specified primitive. The finite-resolution transport now proves the assertion at the original moving point for every configuration of distinct planes.


The [arithmetic manifest](../../../results/gorenstein-symmetry-counterexample/threefold-point.md) lists the symbolic and finite matrix checks.
