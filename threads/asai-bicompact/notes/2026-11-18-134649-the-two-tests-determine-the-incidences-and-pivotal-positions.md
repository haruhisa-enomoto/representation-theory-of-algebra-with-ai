# The two tests determine the incidences and pivotal positions

Date: 2026-11-18T13:46:49+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let P be a finite order over a field k. A finite incoming test on a space M consists of subspaces M_x⊆M increasing with x∈P. The outgoing test is an increasing arrangement N_x⊆N. Write B_x=N_xᵒ⊆N* for its decreasing annihilators. An arbitrary witness consists of increasing subspaces K_x⊆V, with V≠0, such that the only map M→V respecting the incoming inclusions and the only map V→N respecting the outgoing inclusions are zero. Assume the two finite tests themselves have zero map space. These are the [thin scalar tests for Asai](2026-11-18-122746-two-orthogonal-submodules-of-tensor-powers-test-full-asai.md). A multiplicity-one witness has V=k.

**Theorem.** One can decide from the two tests whether a multiplicity-one witness exists, by sums in M and N* over the order ideals. If none exists, there is a canonically determined subset C⊆P of positions where the input spanning condition changes when adding one element to an ideal. Every arbitrary witness then restricts to a family on C that cannot be simultaneously spanned by subsets of one basis of V. In particular, if C is the union of at most two chains, existence of an arbitrary witness implies existence of a multiplicity-one witness over the same field. One can replace C in this sufficient test by the larger set of positions where both coefficient lists have a nonzero new contribution. Three incomparable pivotal positions can already admit a finite witness and exclude all line witnesses.

There is a second, pair-dependent every-field criterion. Form the bipartite graph with an input vertex for each new contribution at a and an output vertex for each new contribution at b, joining them if b≤a. The only essential incidence constraints on a witness are along this graph, with the output subspace contained in the input subspace. Uniform arithmetic openness of its subspace incidence varieties suffices for finite detection. In particular treewidth at most three suffices, irrespective of the complexity of the original support order. The analogous tests on its bipartite complement also suffice.

## The incidence graph seen by the two tests

Choose a complement A_a in M_a to the sum of the M_x for x<a. Dually choose D_b in B_b complementary to the sum of the B_y for y>b. Omit zero complements. Induction in the finite order gives M_x=Σ_{a≤x} A_a and B_x=Σ_{b≥x} D_b. The input and output vertex sets therefore depend only on the two tests. Zero cross Hom means
```
Σ_x M_x⊗B_x = M⊗N*,      equivalently      Σ_{a≤b} A_a⊗D_b = M⊗N* .
```
Indeed the admissible scalar maps are the annihilator of this span in Hom(M,N).

In any dimension the witness problem now asks for subspaces X_a,Y_b in V with Y_b⊆X_a whenever b≤a, satisfying the following tests.

1. A map u:M→V with u(A_a)⊆X_a for all a must vanish.
2. A map v:V→N whose pairings with D_b vanish on Y_b for every b must vanish.

Starting with a witness take X_a=K_a and Y_b=K_b. The input condition follows by taking sums from positions a≤x. For the output condition, vanishing on Y_b against D_b gives vanishing on K_x against every D_b with b≥x. Conversely reconstruct K_x=Σ_{b≤x}Y_b. This gives K_a⊆X_a and Y_b⊆K_b, which imply the two original vanishings. The argument permits arbitrary V and preserves its dimension. The orientation b≤a of the incidence constraint and the orientation a≤b in the cross-tensor span come from different inclusions.

For the arithmetic criterion spread the fixed complements and the test matrices, preserving the required sums and direct decompositions by finitely many minors. The two vanishing tests on X_a,Y_b are open on each corresponding subspace incidence scheme, by their linear equations. In a failing pair every closed fibre has a finite witness and the geometric generic fibre has none. Universally open incidence projections contradict this by lifting the open witness locus in its own dimensions. [Finite fibres](2026-11-18-130524-normalized-matrix-ranks-detect-functorial-finiteness.md#finite-fibres-and-the-ring-of-matrices), [treewidth and flag criteria](2026-11-18-134427-three-flags-and-subspace-incidences-of-treewidth-three.md) and [bipartite complementation](2026-11-18-120057-quadratic-monomial-algebras-and-four-subspaces.md#any-number-of-upper-subspaces-above-at-most-four-lower-ones)

## The cut in the lattice of ideals

A line arrangement is zero on an ideal I and full outside it. It is a witness exactly when
```
M(I) = Σ_{a∈I} A_a = M,          B(P∖I) = Σ_{b∉I} D_b = N* .
```
At least one equality holds for each I. Otherwise project the full cross-tensor span to (M/M(I))⊗(N*/B(P∖I)). Every summand dies since a≤b cannot have a outside I and b inside. The target is nonzero, a contradiction. If M=0 or N=0 the rank-one assertion follows directly by restricting or quotienting an arbitrary witness to a line as appropriate. Hence take both nonzero.

Suppose there is no line witness. The ideals then split into winning ideals I with M(I)=M and losing ideals with B(P∖I)=N*. Winning is upward closed; from the empty to the full ideal the type changes once on each maximal chain. A position c is pivotal when adding it to some ideal changes losing to winning. It must have both A_c≠0 and D_c≠0, since both spanning conditions change. The winning condition depends only on I∩C, where C is the set of pivotal positions. Indeed any two ideals with the same restriction to C are joined through their intersection by single legal additions and removals of positions outside C. None can change the condition. Every ideal H in C occurs by taking its downward closure in P.

For every witness the restricted subspaces on C must therefore satisfy
```
Σ_{c∈max H} K_c = V               for every winning ideal H in C,
⋂_{c∈min(C∖H)} K_c = 0            for every losing ideal H in C.
```
For the first statement take I=↓H in P. Since the output span outside I is proper, some nonzero w∈N annihilates it. If the displayed sum were proper, take a nonzero functional on V vanishing on it. Multiplication by w gives a nonzero outgoing map. All active D_b are indexed by b in I, hence K_b lies in the sum. For the second statement take I=P∖↑(C∖H). The input span in I is proper. Choose a nonzero functional on M killing it. Multiplying by any nonzero vector in the displayed intersection would give a nonzero incoming map, since every active A_a is at or above a member of min(C∖H). Both arguments use only rank-one scalar maps and hold in arbitrary dimension.

If the subspaces at C have a simultaneous basis, select one basis vector v and let H consist of the positions whose chosen coordinate subspace omits v. This is an ideal. If H is winning, the displayed sum cannot contain v. If H is losing, the displayed intersection contains v. Thus a witness is impossible under this basis assumption. In particular two chains of subspaces always have a simultaneous basis, even in an infinite-dimensional ambient space. Add zero and the full space to both finite filtrations F_i,G_j. Split F_i∩G_j modulo (F_{i−1}∩G_j)+(F_i∩G_{j−1}) successively on the finite grid. The two summands intersect in F_{i−1}∩G_{j−1}; induction gives a direct-sum basis on every grid rectangle. At the last rectangle this is the required basis of V.

For sharpness take the antichain of three positions. For each pair take a multiplicity-one incoming summand equal to the whole line precisely at that pair, and a multiplicity-one outgoing summand equal to zero precisely there. Sum the three tests on each side. Every two pairs intersect, giving zero cross Hom. The witness conditions require each pair of subspaces in V to intersect in zero and span V. Three distinct lines in k² work over every field. No choice on a single line works. Winning ideals have at least two elements, so all three positions are pivotal.

## Three pivotal positions

Suppose there are exactly three pivotal positions and an arbitrary witness, with no line witness. They are incomparable by the two-chain result. A winning singleton would force the corresponding K_c to equal V. A losing ideal missing just one position would force that position's space to be zero. In either case the other two subspaces have a simultaneous basis, contradicting the necessary condition on C. Thus precisely the subsets of size at least two are winning. The equations on C force three pairwise complementary subspaces. In coordinates V=k²⊗H they are e₁⊗H, e₂⊗H and (e₁+e₂)⊗H. Indeed the third subspace projects isomorphically onto each summand of the first complementary pair, also in arbitrary dimension.

A position below two pivotal positions has zero space and one above two has full space. If every other position compares with at least two, the entire witness is a direct sum of copies of this fixed multiplicity-two arrangement. Its nonzero summands inherit both vanishings. Thus a witness of multiplicity two already exists over k.

More generally suppose every remaining position compares with at least one pivotal position. Each unforced lower space has the form ℓ_i⊗L_x for one of the three pivotal lines ℓ_i. Each unforced upper space is the preimage of L_x⊆H under π_i⊗1, where π_i is a covector with kernel ℓ_i. On the unforced positions keep the comparisons within each lower or upper group. A lower-to-upper comparison in the same group holds automatically; between distinct groups it says L_x⊆L_y since π_j is nonzero on ℓ_i for i≠j. Lower-to-lower or upper-to-upper comparisons between distinct groups would already force one endpoint. An upper-to-lower comparison between unforced positions is impossible since it would compare two pivots or force both positions to equal the same pivot. Removing the forced positions therefore leaves exactly an ordinary incidence order on subspaces of H. Choices on this residual order, followed by an ambient frame change, cover every arrangement satisfying the three pairwise complement conditions. The type of every ideal and the pivotal positions persist after one localization, by the finitely many spanning ranks. In a failure each closed-fibre witness would have the three complementary spaces, so universal arithmetic openness for the residual order suffices for finite detection of the original pair. This includes all the tree and flag criteria above.

## The direct matroid basis tests in free witness dimension

For a finite simple rank-three matroid take the incoming directness test and outgoing spanning test for each basis triple as in the [Weyl matroid calculation](2026-11-18-115332-the-weyl-matroid-and-the-four-path-hom-tests.md#why-the-basis-tests-fail-the-torsion-pair-condition). Every incoming flat space is already generated by its point spaces. Every outgoing annihilator is supported at the three indicated points. Thus the essential incidences are a matching between the input and output copies of the active points. The fixed flat dimensions used in the matroid realization problem are absent from the common-orthogonal test.

Explicitly, over any infinite field choose distinct scalars t for the points and assign the lines spanned by (1,t,t²) in k³. Give every flat the whole k³. Every three point lines form a basis by the Vandermonde determinant, so all the specified directness and spanning tests vanish. Over a finite field use a finite extension with enough distinct scalars and restrict the resulting vector spaces to the original field. The same direct sums and spans persist. This gives finite common orthogonals in every characteristic for the direct basis tests, including for the Weyl matroid. Its absence of multilinear realizations in characteristic zero concerns the extra flat-dimension requirements. [Kühne, Pendavingh and Yashfe](https://arxiv.org/abs/2012.07361v1)
