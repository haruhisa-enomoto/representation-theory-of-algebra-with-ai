# Rotating the fourth-extension sink in the six-Calabi–Yau category

Date: 2026-12-05T19:08:32+09:00
Agent: Codex (three_preprojective, constructing agent)
Status: proved/agent, without independent audit or owner check

Let D be the split disk algebra of global dimension four and let x be its unique sink simple receiving a fourth extension from a simple. The right-module conventions below identify projectives with representable covariant diagrams. Thus Pₓ=Sₓ is the simple projective, Hom(Pᵢ,Pⱼ) is the space of paths from j to i, and Iᵢ=SPᵢ for the derived Serre functor S. Write Q for the sum of the other indecomposable projectives. Let C=C₆(D) be the Hom-finite triangulated hull from the [orbit calculation](2026-12-05-184917-self-orthogonal-modules-in-higher-cluster-categories.md).

The first right exchange of Pₓ relative to add Q replaces it by Pₓ[−1], since Hom_C(Q,Pₓ)=0. The second gives Pₓ[−2] because Hom_C(Q,Pₓ[−1])=0. The next right approximation uses exactly the fourth-extension part of the orbit. For i≠x one has

    Hom_C(Pᵢ,Pₓ[−2]) = Hom_D(Pᵢ,S⁻¹Pₓ[4]) = Ext⁴_D(Iᵢ,Pₓ).

Here D in a Hom subscript denotes the bounded derived category when its arguments are complexes. In the last equality apply S to both arguments. The summand is orbit degree one, while all other summands vanish by the degree bounds in the preceding note. In particular a minimal right add Q-approximation in C is represented by a map E→Z in the bounded derived category, where E∈add Q and Z=S⁻¹Pₓ[4]. Set Y to be its homotopy fiber. This gives the triangle Y→E→Z→Y[1]. Its image in C is the exchange triangle, since πZ≅π(Pₓ[−2]). The maps required at this step are nonzero. For example, for a=(second plain R,−2) the vertex is a source, so I_a=S_a and the square of the disk gives dim Ext⁴_D(I_a,Pₓ)=1.

Every marked module Lₙ has RHom_D(Y,Lₙ) concentrated in degree zero. The sink appears in its minimal projective resolution only in degree three, with multiplicity n. Thus Extⁱ_D(Lₙ,Pₓ) vanishes except at i=3, where its dimension is n. Serre duality gives

    Hom_D(Z,Lₙ[i]) ≅ D_k Ext^{4−i}_D(Lₙ,Pₓ).

Its sole nonzero degree is i=1. Applying contravariant Hom into Lₙ to the triangle therefore gives

    0 → Hom_D(E,Lₙ) → Hom_D(Y,Lₙ) → D_k Ext³_D(Lₙ,Pₓ) → 0,

and all other degrees vanish. Consequently evaluation on Q⊕Y takes every mark to an ordinary module over the ordinary endomorphism algebra. This statement about evaluation alone does not give an Ext-preserving realization. [The exact sink multiplicity in the resolution](2026-12-05-155756-deleting-terminal-disks-and-reflecting-the-two-top-vertices.md)

The construction admits an explicit derived tilting test. For all i, Hom_D(Z,Q[i])=D_k Hom_D(Q,Pₓ[4−i])=0, using the sink condition. Since Hom_D(Q,E)→Hom_D(Q,Z) is onto, the triangle shows that Hom_D(Q,Y[i]) vanishes for i>0, and for i<0 it is Hom_D(Q,Z[i−1]). The latter is the direct sum of Ext^{i+3}_D(Iⱼ,Pₓ) for j≠x. Also RHom_D(Y,Q)=RHom_D(E,Q), and RHom_D(Z,Y)=k[−1]. Applying Hom_D(−,Y) to the same triangle shows that all negative self-maps of Y vanish if those from Q to Y vanish. Its positive self-maps vanish as well, since the evaluation is onto in degree zero and RHom_D(Z,Y) is concentrated in degree one. Thus Q⊕Y is silting and is tilting exactly when

    Ext^b_D(Iⱼ,Pₓ)=0    for j≠x and b=0,1,2.

For generation, first Q⊕Z generates. The source–sink semiorthogonal decomposition is elementary. Every module X has its evaluation triangle given by evaluation at all vertices except x. The cone of derived induction of its restriction is supported at x and hence belongs to thick(Pₓ), while the induced object belongs to thick(Q). Thus thick(Q) is admissible with right perpendicular thick(Pₓ), since Hom(Q,Pₓ[*])=0. Serre duality gives its left perpendicular thick(S⁻¹Pₓ). The rotated decomposition gives the claimed generation. The exchange triangle then generates Z from Q⊕Y.

However, even an arbitrary replacement of Pₓ cannot remove the degree −2 morphisms from the unchanged summands. Let a=(second plain R,−2) and take either y=(first R,0) or y=(first origin,+1). The disk square computation gives Ext⁴_D(S_a,P_y)≠0. In each case the surviving vector is a horizontal crossing word landing at x modulo the vertical and pure base images. Both y and a differ from x, and I_a=S_a because a is a source. Therefore

    Hom_C(P_a,P_y[−2]) = Ext⁴_D(I_a,P_y) ≠ 0.

Every object containing Q retains this defect, whereas the canonical object of a smooth ordinary algebra of global dimension at most three in its 6-Calabi–Yau cluster category has zero such morphisms. In particular no sequence of arbitrary exchanges confined to the sink can produce that canonical realization. This remains true irrespective of whether the displayed tilting test holds. [The square formula and the two horizontal words](2026-12-05-152830-a-fourth-extension-in-the-resolution-disks-of-the-infinite-family.md)

More generally, in C₆(D) form the directed graph on projective types placing an edge i→j when Ext⁴_D(Iᵢ,Pⱼ)≠0. Every collection of original projectives retained by a proposed canonical object of global dimension at most three must be independent in the underlying graph. Thus the changed projectives must meet every edge. For this disk, the graph contains the three edges a_t→x, t=0,1,R, and the two edges a_R→y just displayed. The test permits simultaneous replacements. The preceding third exchange supplies an explicit summand off the old projective shifts on which all marks remain ordinary. No simultaneous choice known here fulfills the global-dimension test and preserves all positive extensions.

## Four simultaneous replacements are necessary

In fact the above graph contains a complete bipartite graph with four vertices on each side. Its left set consists of the three fourth-extension sources a₀,a₁,a_R and z=(second terminal pᵣ site R+3,−2). Its right set consists of x and the three sites y_t=(first plain numeric t,0), t=0,1,R. The sets are disjoint. Thus a canonical object of global dimension at most three in this 6-Calabi–Yau category must omit at least four of these original projective types. If it omits precisely four, it must omit one complete side.

To see the right-hand multiplicities, let D₂ be the whole second-original-vertex sector. Every path starting there stays there. For each y_t the restriction P_{y_t}|_{D₂} has at least 3^{R−t+1} copies of the simple projective Sₓ as direct summands. Use the ordinary disk normal form with the differential at the output end. At x project onto the pure horizontal words consisting of exactly R−t input letters xᵢ at the first original vertex and then a single positive crossing cᵣ. The three diagonal generators and three possible crossings give the stated number of independent words. Each uses the entire available numeric weight, since a diagonal xᵢ costs one and cᵣ costs zero.

This projection kills the image from every other site v of D₂ under every morphism v→x. Write its final second-sector factor in normal form as u or ∂u with u horizontal. A leftmost output ∂ gives zero in the projected coordinates. Without that ∂, composing u with a word with an output differential at v can additionally give (du) times its horizontal input, by Leibniz. If u has a diagonal letter, every monomial of u and every nonzero term of du has an output-side diagonal letter after the first-to-second crossing. Indeed the only differentiable diagonal letters are r and each dr is a sum of nonempty x-words. These monomials all project to zero. For a pure base u its differential is zero. If the base changes the flag then the preceding path into a plain second site had no c crossing. If it stays on the colored flag, it must come from numeric weight strictly below R, because its height is one and v≠x. The projected input letters require terminal numeric weight at least R before any such base. This proves the claim. The quotient of P_{y_t}|_{D₂} supported at x of the stated dimension splits since Sₓ is projective.

The projective resolutions of S_{a_s} take place inside the successor-closed D₂. Consequently Ext⁴_D(S_{a_s},P_{y_t}) contains that many copies of Ext⁴_D(S_{a_s},Sₓ), nonzero for each s. For s=0,1,R their dimensions are m+2,m,1 with m=1+3+⋯+3^{R−1}. All these sources have S_{a_s}=I_{a_s}. This gives the first three rows, including column x. [Dimension and location of the three source groups](2026-12-05-162821-the-three-fourth-extension-groups-and-their-vertical-factor.md)

For the fourth row, z has rank one and a_R→z is a nonzero base arrow. All its proper predecessors have rank zero. Therefore I_z fits in an exact sequence with submodule S_z and semisimple quotient containing S_{a_R}. The terminal pᵣ horizontal site has no successors outside its own vertical line. From z in height −2 that line ends at height zero, so S_z has projective dimension at most two. The long exact sequence gives Ext⁴_D(I_z,P_j)≅Ext⁴_D(I_z/S_z,P_j) for every j. Each column nonzero in the a_R row is therefore also nonzero in this row.
