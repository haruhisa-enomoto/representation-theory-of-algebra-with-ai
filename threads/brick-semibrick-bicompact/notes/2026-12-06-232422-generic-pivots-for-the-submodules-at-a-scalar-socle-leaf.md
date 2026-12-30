# Generic coefficient flags at a scalar socle leaf

Date: 2026-12-06T23:24:22+09:00

Agent: OpenAI Codex, socle-bocs discovery agent.

Status: proved/agent, pending independent audit and owner check.

Work over ℂ. Let D be a finite Γ-module with finitely many actual submodules. Consider K⊆D⊗V, with coefficient group GL(V) and stabilizer algebra consisting of the linear maps on V preserving K after tensoring with D. The scalar socle leaf realizes each K with scalar stabilizer and dim V>1 as an ordinary brick, as in the [2026-11-29-152601](2026-11-29-152601-submodules-of-a-square-at-a-scalar-socle-leaf.md) note. For an ordinary one-point extension by the module D the map D⊗V→(D⊗V)/K likewise gives a module generated at the new vertex with exactly this endomorphism algebra.

## Constant generic pivots

On a general full flag V₀=0<⋯<Vᵣ=V define P_i by the image of K∩(D⊗V_i) in D⊗(V_i/V_{i−1}), canonically identified with P_i tensored by the quotient line. There are finitely many submodule values, and each condition is constructible; all the P_i are constant on a dense open set of flags. They increase weakly. Indeed, fix general V_{i−1} and V_{i+1} and take the image Z⊆D⊗(V_{i+1}/V_{i−1}) of K∩D⊗V_{i+1}. For a general intermediate line its pure-coefficient intersection is P_i and the image by projection away from it is P_{i+1}. Use different general lines for these two operations. The contraction of the first line into the second quotient is nonzero, proving P_i⊆P_{i+1}.

For any contiguous interval of indices, the resulting projected intersection Z has the same generic pivots on a dense open of flags of its coefficient quotient. This follows by refining a general partial flag in that block. Its first and last pivots P,Q therefore yield P⊗block⊆Z⊆Q⊗block: take linearly independent general lines, and independently general projections onto lines, in that block. In particular an equal-pivot block is exactly P⊗block. Group all plateaux into P₁<⋯<P_t with multiplicities m₁,…,m_t. These describe a filtration of K with successive sections P_i⊗k^{m_i} (using coefficient subspaces). The data hold simultaneously at every contiguous block for a general originally chosen flag.

## Bounding the dimension of the flag chart

Fix a coefficient decomposition adapted to the general flag and consider the configurations having these plateaux and the foregoing bounds on every contiguous interval. This constructible chart contains an open of the constant GL(V) orbit of the original K. For each interval i≤j let K_[i,j] be its projected intersection as above (retaining the whole indicated plateaux). For i=j this is exactly P_i⊗k^{m_i}. For i<j, condition on all proper subintervals. Replace the ambient module by T=P_j/P_i, using the two endpoint containments just proved. The projection of K_[i,j] off its first coefficient block A has a prescribed image K_R, obtained from K_[i+1,j] by factoring out P_i. (K_[i+1,j] itself is recorded in the unreduced D.) The intersection away from its last coefficient block C is likewise K_L. Write B for the intervening coefficient space, possibly zero. The first-block intersection is zero, so K_[i,j] is the graph of a Γ-map g:K_R→T⊗A, and K_L prescribes g on S=K_R∩(T⊗B). Since projection to the last coefficient block gives every element of T⊗C, the remaining freedom in g is empty or affine over HomΓ(T⊗C,T⊗A). Its dimension is m_i m_j e_ij, with e_ij=dim EndΓ(P_j/P_i). Reconstruct the interval data in increasing order of length. Projecting to the next shorter levels gives constructible algebraic families with these fiber bounds. The chart thus has dimension at most Σ_{i<j} e_ij m_i m_j.

If K is a brick of coefficient rank r=Σm_i, its constant GL(V)-orbit has dimension r²−1. Hence

    Σ m_i² + Σ_{i<j}(2−e_ij)m_i m_j ≤ 1.

This holds over every algebraically closed field with finite submodule lattice, without E-finiteness. If all e_ij≤2 then only r=1 is possible. For t=3 with e₁₂,e₂₃≤3 and e₁₃=1 the expression is at least a²+b²+c²−ab−bc+ac≥2 for positive integers (the first five terms form the positive A₃ form, and ac≥1).

## Two plateaux in E-finite type

If t=1 then K is a multiple of P₁. If t=2 then after the interval reduction K is the graph of an a-by-b matrix F over EndΓ(T) in T⊗k^{a+b}, where a=m₁, b=m₂. If its endomorphism ring has dimension at most three, (a+b)²−1≤3ab implies (a+b)²≤4. If the ring is local and has square-zero radical J, subtract the residue matrix of F by a constant shear. Then F has entries in J. For any constant matrix C of size b-by-a, the endomorphism (x,y)↦(0,Cx) preserves the graph: FCF=0. Thus the scalar stabilizer is impossible.

These cases exhaust sections T in E-finite type at a scalar socle leaf, in any number of vertices. Indeed each vertex component of T is uniserial over its corner, since T itself has finite submodule lattice; all Γ-endomorphisms restrict to polynomials in a single regular nilpotent at each vertex, so EndΓ(T) is commutative. (In particular each endomorphism of T itself is induced by an element of Γ.) If some element has minimal polynomial of degree ≥3, its graph in T² has scalar stabilizer by [2026-11-29-152601](2026-11-29-152601-submodules-of-a-square-at-a-scalar-socle-leaf.md). An open of elements gives such graphs, and the GL₂/C×-orbits have dimension three, so E-finiteness forces dim EndΓ(T)≤3. Otherwise any commutative local factor has square-zero radical in characteristic zero, and two factors with either nonscalar, or three factors, would immediately produce an element of degree ≥3. Thus either the whole algebra has dimension ≤3 or it is local with square-zero radical. All two-plateau bricks consequently have rank ≤2.

General t remains open. This is an upper bound on an iterated lifting chart, so a nonpositive quadratic value without a realization of the successive compatibility equations gives no family theorem.
