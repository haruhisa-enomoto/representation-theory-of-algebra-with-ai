# Images of projectives in injectives and the quiver of radical-square products

Date: 2026-11-18T13:53:46+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let M,N be finite generators of a bicompact torsion pair. Pass to the geometric basic algebra A, write J=rad A and use right modules. The simple quotients of M and simple submodules of N partition the vertices into sets E and F. Form a bipartite quiver with one source for each a∈E and one sink for each b∈F, with dim e_a J² e_b arrows a→b. This quiver uses only elements of the radical square.

**Theorem.** If all components of this quiver are Dynkin or Euclidean, the pair is functorially finite over the original field. In particular every-field Asai holds whenever the geometric basic radical square has dimension at most two. More generally one can use the hereditary fixed-Hom rank criteria below. The algebra can have arbitrary Loewy length and oriented cycles.

In a failure there is ε>0 and a dense arithmetic open on which every finite geometric closed-fibre witness W has a vertex i with the following two properties. Its space ((rad W)/(soc W))e_i has dimension at least ε dim W. The matrix of radical products through i realizing this same space as an image loses at least ε dim W in rank relative to a general evaluation of the radical square on the same top and socle multiplicities. A subset inequality below controls both numbers simultaneously.

## A common set of parameters for the two tests

Write P_a=e_a A, I_b=D_k(Ae_b). The given pair has a model on which the simple partition and cross vanishing persist, by keeping ordinary ranks in the fixed modules. A common orthogonal W there has top supported on E and socle on F. Indeed a simple quotient of W in F would map nontrivially to N, and a simple submodule in E would receive a nonzero map from M. In particular W has no simple direct summand and soc W⊆rad W. A simple submodule not contained in the radical would split by projection through the top.

Let u_a,v_b be the top and socle multiplicities of W. Its projective cover followed by its inclusion in its injective envelope is a map
```
φ:P=⊕ P_a⊗k^{u_a} → I=⊕ I_b⊗k^{v_b},             W=im φ .
```
An arbitrary such map is given by independent evaluations Z_ab:e_a A e_b→Hom(k^{u_a},k^{v_b}). At vertex i its matrix F_i has entries Z_ab(xy), with x ranging through bases of e_a A e_i and y through bases of e_i A e_b. This follows from Hom(P_a,I_b)=D_k(e_a A e_b) and the right action on the dual. Inside F_i take the submatrix L_i using x∈e_a J e_i and y∈e_i J e_b. Equivalently L_i represents rad P→I/soc I at i. It is linear in the restrictions of the Z_ab to the radical square, which are independent arrow matrices on the stated bipartite quiver. Put r_i=rank F_i and ρ_i=rank L_i. For arbitrary φ, with missing multiplicities understood as zero, one has
```
r_i ≤ u_i+v_i+ρ_i .
```
Indeed the omitted column and row volumes are u_i and v_i. For the actual minimal φ of W equality holds at every vertex. The image of rad P in W is rad W and W∩soc I=soc W. Hence ρ_i=dim ((rad W)/(soc W))e_i and r_i=dim W e_i.

For a projective presentation d:L₁→L₀ of M, the space Hom(L₀,im φ) is im Hom(L₀,φ). Thus the dimension of Hom(M,im φ) is the rank of Hom(L₀,φ) minus that of the matrix Hom(d,I) Hom(L₀,φ). With L₀ minimal the first rank is Σ_i m_i r_i, with m_i the top multiplicity of M. Apply the same calculation over the opposite algebra to DN and Dφ. With n_i the socle multiplicity of N and h(φ) the sum of the two Hom dimensions, this gives
```
h(φ) = Σ_i (m_i+n_i)r_i − rank B_M(φ) − rank B_N(φ),
```
where B_M is the displayed composition and B_N its dual-test counterpart. These are linear matrices in the same free variables, transposed for the second computation. The formula does not require minimality of φ, only of the chosen test covers.

## Lifting the internal product ranks

Each ker L_i is Hom from a fixed module on the bipartite radical-square quiver: form the map of sums of vertex projectives in the reverse direction whose entries are the linear combinations of arrows given by the products xy, and take its cokernel. Applying Hom into the variable representation recovers the required matrix. On Dynkin or Euclidean components the simultaneous rank charts for a finite list of such matrices have universally open projections in all multiplicities after one arithmetic localization. More generally the same holds if on each wild component the combined regular part of the fixed cokernels is rigid. [Simultaneous hereditary ranks](2026-11-18-125523-five-term-cubic-relations-and-the-six-term-arithmetic-boundary.md) and [wild regular coefficient criterion](2026-11-18-133156-hereditary-rank-conditions-for-reconstructing-the-triangular-diagonals.md#hereditary-presentations-and-arithmetic-lifting)

At the actual point on such a chart adjoin the remaining Z_ab entries freely, by splitting e_a J² e_b⊆e_a A e_b. Require r_i≥u_i+v_i+ρ_i for every i. This open contains the minimal φ and equality holds throughout by the upper bound. The two Hom vanishings are then open by the formula for h, or by the individual composed matrices. The nonzero image has constant dimension. In a failing pair every closed fibre has a finite witness, so these open conditions would give one on the geometric generic fibre. Finite scalar descent proves the conclusion over the original field. [Finite-fibre specialization](2026-11-18-130524-normalized-matrix-ranks-detect-functorial-finiteness.md#finite-fibres-and-the-ring-of-matrices)

## Positive rank and positive rank loss at the same vertex

For any subset S of vertices set I_S=Σ_{k∈S} J e_k J. Restrict the matrix variables to evaluations vanishing on e_a I_S e_b. This family is still free linear, including S empty. On the size vector (u,v) write r_i^S, b_M^S and b_N^S for the maximum amplified ranks per unit of the three corresponding matrices in the formula. Write R_i for the maximum amplified rank of L_i with unrestricted variables. All these functions are homogeneous rational piecewise linear; in some common multiple the maxima for a given family are attained simultaneously. The lists of linear forms are constant on a single dense arithmetic open. [Free matrix rank formula and simultaneous attainment](2026-11-18-134928-a-hom-dimension-bound-on-rational-matrix-families-and-the-three-section-tensor.md#rank-bounds-for-finitely-many-free-matrix-parameters)

Set w_S=Σr_i^S and h_S=Σ(m_i+n_i)r_i^S−b_M^S−b_N^S. At a failing geometric generic pair h_S has no zero on w_S>0, since a rational ray with these properties gives by amplification a nonzero finite witness. Both are nonnegative on the size cone by attainment and rational density. Subdivide into finitely many rational cones and compare their linear values on the generating rays. This gives h_S≥η w_S with one η>0 for all S, on the arithmetic open just chosen. Rays with w_S=0 impose no bound.

For the minimal φ of a closed-fibre witness take φ_S by setting to zero its evaluations on a basis of the subspace e_a I_S e_b, retaining the evaluations on a complementary basis. Use a basis of this subspace chosen from products through individual vertices k∈S. Their evaluated blocks have ranks at most ρ_k, since each is a submatrix or fixed row and column combination of L_k. Choose the bases for the finitely many S on a common arithmetic open. Every block coefficient change in F_i, B_M and B_N has rank bounded by a fixed constant times Σ_{k∈S}ρ_k. Their numbers of blocks on coefficient spaces are fixed, independently of u,v. Consequently there is a single constant K bounding the corresponding rank differences by KΣ_{k∈S}ρ_k. In particular h(φ_S) is at most such a bound, since h(φ)=0, and w_S≥Σ r_i(φ_S)≥dim W−K'Σ_{k∈S}ρ_k.

For i∈S the internal matrix on the restricted family is zero, so r_i^S≤u_i+v_i. For i outside S it is at most R_i in amplified rank, so r_i^S≤u_i+v_i+R_i. Use the actual equality r_i(φ)=u_i+v_i+ρ_i. Subtracting the two rank expressions at the restricted generic point and at φ_S, the b_M,b_N terms contribute nonpositively. The preceding estimates therefore give, for a uniform C,
```
η dim W ≤ C Σ_{k∈S} ρ_k + Σ_{i∉S} (m_i+n_i)(R_i−ρ_i).
```
This holds for every subset on the same open. Minimizing position by position proves
```
η dim W ≤ Σ_i min( Cρ_i, (m_i+n_i)(R_i−ρ_i) ).
```
It follows that at one vertex both rank and amplified rank loss are proportional to dim W. The ordinary general rank of L_i in the original sizes is within a uniform additive constant of R_i. On each rational linearity cone decompose the size vector into its finite integral semigroup generators, keep their simultaneously optimal multiples over a dense open, and use direct sums leaving only bounded remainder. Removing all bounded-dimensional witnesses by constructibility absorbs this constant into ε. [Comparison at the original sizes](2026-11-18-135121-negative-coordinates-of-the-generator-index-detect-rank-loss-in-minimal-presentations.md#comparison-at-the-original-unamplified-sizes)
