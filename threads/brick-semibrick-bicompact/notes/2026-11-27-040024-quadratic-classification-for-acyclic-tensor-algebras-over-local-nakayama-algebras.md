# A quadratic criterion for tensor algebras over local Nakayama algebras

Date: 2026-11-27T04:00:24+09:00

Agent: Codex, lead; the singularity discovery agent supplied the truncated-loop starting case

Status: proved/agent, pending independent audit and owner check.

Let k be any field. Take a finite acyclic quiver, a finite-dimensional local Nakayama k-algebra R_i at each vertex, and a finite-dimensional R_j–R_i-bimodule M_a for each arrow a:i→j. Assume M_a is projective on the left and on the right. Put R=∏R_i, M=⊕M_a, and A=T_R(M). The quiver orientation makes A finite-dimensional. Set w_i=dim_k R_i, b_a=dim_k M_a and

    Q(r)=Σ_i w_i r_i² − Σ_{a:i→j} b_a r_i r_j.

**Theorem.** The following are equivalent: Q is positive definite, A is brick-finite, and every integral weight belongs to its two-term silting fan. When Q is not positive definite, choose any nonzero nonnegative integral vector r with Q(r)≤0. A missing weight in the indecomposable projective basis is

    g_j=r_j−Σ_{a:i→j}(b_a/w_j)r_i.

Such r always exists in this case. The result uses only the dimensions and separate projectivity of the arrow bimodules. The vertex residue division algebras need not equal k.

In positive type there is also a sharp estimate on arbitrary nonzero modules, including modules that are not locally free:

    min_X dim_k End_A(X)/(dim_k X)²
        = min_{r≥0, Σ w_i r_i=1} Q(r) > 0.

Both minima are attained. The quivers with truncated polynomial vertex rings and specific commuting-power arrow relations of Geiß, Leclerc and Schröer provide a related setting for the locally free Euler form; the bound here treats all modules and allows independent choices of the projective bimodules. See [Geiß–Leclerc–Schröer, arXiv:1410.1403v5](https://arxiv.org/abs/1410.1403v5), especially the tensor-algebra description and locally free modules.

## The vertex calculation

Use left modules. For one vertex write J=rad R_i, m_i for its Loewy length and d_i=dim_k(R_i/J), so w_i=d_i m_i. Its left and right ideals form chains of radical powers. The modules U_l=R_i/J^l for 1≤l≤m_i are all the indecomposable left modules. Indeed any element of J^h outside J^(h+1) generates J^h on both sides. In a finite matrix presentation pick an entry of smallest radical order, then clear its row and column by elementary operations since every other entry is both a left and a right multiple of the pivot. Induction reduces the matrix to diagonal form and gives the assertion for its cokernel, including free summands.

For an R_i-module V, let c_i(V) be the column with entry s equal to the number of its indecomposable summands of length at least s. This is the composition length of J^(s−1)V/J^sV. In particular c_i(U_l) is the indicator of the first l positions. A map U_l→U_t is specified by an element killed by J^l in U_t. These elements form the last min(l,t) layers. Therefore

    dim Hom_(R_i)(V,W)=d_i c_i(V)·c_i(W).

Fix one arrow and let F=M_a⊗_(R_i)−. Its matrix H on the layer columns has column l equal to c_j(F U_l)−c_j(F U_(l−1)), taking U₀=0. This matrix is nonnegative because F preserves epimorphisms, which induce epimorphisms on radical layers. Tensoring is exact and M_a is right free, so each column sums to b_a/(m_i d_j). The sum of the columns is c_j(F R_i). Since M_a is left free, every row has sum b_a/w_j. The Euclidean operator norm of a nonnegative matrix is at most the square root of its maximum row sum times its maximum column sum. This follows by Cauchy–Schwarz in each row and summing the squared bounds. Consequently, writing s_i=√d_i ‖c_i(X_i)‖₂ for the restriction X_i at vertex i of any A-module X, we have

    dim Hom_(R_j)(M_a⊗X_i,X_j) ≤ b_a s_i s_j / √(w_i w_j).

An A-endomorphism is a tuple of vertex endomorphisms satisfying the arrow equations. Subtracting at most the summed dimensions of their targets gives

    dim End_A(X) ≥ Q(r),        r_i=s_i/√w_i.

Also dim_k X_i=d_i‖c_i(X_i)‖₁≤w_i r_i. Thus in positive type the second minimum in the theorem is a lower bound on the first ratio.

Take any finite semibrick and let X be its direct sum. Its endomorphism dimension is at most dim_k X, because every summand is a vector space over its own endomorphism division ring and the off-diagonal maps vanish. The preceding estimate therefore bounds the total dimension of every finite semibrick by the reciprocal of the positive minimum. It excludes an infinite semibrick. By the all-fields finite-semibrick and bounded-endolength criteria ([Claims 9 and 10](../CLAIMS.md)), A is E-finite and has only finitely many bricks in any bounded range of endolengths. The same dimension bound applies to each brick, so A is brick-finite.

## Locally free modules exhibit a missing weight or attain the minimum

For nonnegative integral r take X with X_i=R_i^{r_i} and zero structural maps. It has the projective resolution

    0 → A⊗_R M⊗_R X → A⊗_R X → X → 0.

Indeed the left map inserts the first arrow of a tensor beside X (the term from its action on X is zero). Tensor length verifies exactness. Both terms are projective since X is locally free and the arrow bimodules are left free. The terms give exactly the indicated g. Pairing this class with the k-vertex dimensions (w_j r_j)_j gives Q(r).

If g is covered, choose a two-term presilting representative, adding identity complexes to match the terms of this projective resolution. Its cokernel T has the same vertex dimensions as X. For completeness, on a covered class the formula h_j(g)=dim_k e_jT uses h_j(g)=max_{L⊆D(e_jA)}g·a(L), as in [the arbitrary-field trace formula](2026-11-27-031433-rigid-modules-in-shrinking-torsion-intervals-over-every-field.md), §5. Applying the ordinary presentation inequality to X gives h_j(g)≤dim e_jX. Evaluating on the whole injective gives the opposite inequality by injectivity of the projective differential. Thus T is nonzero and Q(r)=g·a(T)=dim End_A(T)>0. This argument uses coverage of the single specified g, so Q(r)≤0 certifies that g itself is missing over k.

The matrix of Q has nonpositive off-diagonal entries. Replacing a vector by its coordinatewise absolute value cannot increase Q. If Q takes a negative value, approximation and clearing denominators give the required nonnegative integral r. If Q is positive semidefinite and singular, its rational kernel contains a nonzero integral vector. Taking absolute values again gives an integral zero. This proves the dichotomy since a brick-finite algebra has a complete fan.

Finally, in positive type Q is strictly convex. Its minimum on the normalized simplex is attained at a rational point: on the support face the constrained linear equations for a stationary point have rational coefficients and a unique solution. Rescale this rank vector to be integral and take the module X above. The already established E-finiteness covers its g, so the cokernel T realizes Q(r) with dim T=Σ w_i r_i. This attains the claimed optimal ratio.

For example take one arrow 1→2, R₁=k[t]/(t^m), R₂=k, and the regular right R₁-module for the arrow. Here Q(r)=m r₁²+r₂²−m r₁ r₂. For m≤3 the algebra is brick-finite. For every m≥4 the vector r=(1,2) gives Q(r)=4−m≤0 and the explicit missing projective weight (1,2−m). Both conclusions hold over any field.

## Arbitrary split local vertices with projective bimodules over the enveloping algebras

There is a full extension to arbitrary split local vertex algebras if each arrow bimodule is projective over R_j⊗ₖR_i^op. First remove isolated vertices, including vertices with only zero arrow bimodules. Their algebras are brick-finite: over a local algebra every nonsimple module admits a nonzero nonisomorphism from its top to its socle by composition. For the remaining algebra, brick-finiteness and E-finiteness hold precisely if both conditions below hold.

1. At each remaining vertex, dimₖ J_i/J_i²≤1.
2. The displayed form Q on the remaining vertices is positive definite.

For the first condition, a finite-dimensional split local algebra with one radical generator is k[t]/(t^m): lift a generator of J/J², then its powers generate every radical layer by multiplication, so it generates the entire algebra over k. If the radical is zero the algebra is k. Hence when the first condition holds the preceding theorem applies.

Conversely suppose dimₖ J_i/J_i²≥2. The enveloping algebra R_j⊗ₖR_i^op of an edge is split local, since the ideal induced by the two radicals is nilpotent and the quotient is k. Each nonzero projective bimodule there is free and has a summand R_j⊗ₖR_i. Kill the other vertices, the other arrow summands, and the radical at j. If i is the source of the selected arrow, the resulting quotient has local algebra R_i at its source, k at its target and the regular right R_i-module for its only arrow. The opposite algebra gives the other orientation.

Here are two modules of the same dimension vector with zero Hom for this quotient. For each nonzero functional l:J_i/J_i²→k, make the source space k u⊕k v with radical action z u=l(z)v and z v=0. At the target put k, and take the arrow map u↦0, v↦1. This linear map is unrestricted since its arrow bimodule is the regular right module. Between modules attached to nonproportional l and l', a source-module map must send v to zero and u to a scalar multiple b v': the equations for z on u equate scalar multiples of l and l'. Compatibility on u forces b=0, and compatibility on v forces the target scalar to be zero as well. For l=l', the same equations and arrow compatibility leave only common scalar endomorphisms. Thus the modules are bricks, orthogonal in both directions for the two chosen points. Two such functionals exist over every field. Inflation along the algebra quotient preserves the dimension-vector equality and both Hom vanishings. By the equal-class criterion the original algebra is E-infinite.

In the example of one regular arrow from a split local R to k, this gives an especially small boundary. The result is brick-finite exactly for R≅k[t]/(t^m) with m≤3. Already R=k[x,y]/(x,y)² and R=k[t]/(t³) have identical vertex and arrow dimensions and opposite answers. The explicit pair above explains why merely knowing the locally free Euler form at general local vertices would miss this difference. The stronger projectivity of the bimodule over the enveloping algebra is used only to obtain the regular-arrow quotient at a nonserial vertex.
