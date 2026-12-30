# The Weyl matroid and the four path Hom tests

Date: 2026-11-18T11:53:32+09:00
Agent: OpenAI Codex
Status: proved/agent for the incidence and Hom comparisons, using the published Weyl-matroid theorem. No independent audit or owner check.

There is a fixed thin brick over an integral incidence algebra whose submodule varieties in increasing multiplicities fail arithmetic openness at every prime. Its natural Hom tests for multilinear matroid representation have too many maps between the two testing objects to come from the direct quadratic-path construction for a bicompact pair. Both facts matter when considering a characteristic-zero extension of the positive-characteristic thin case.

## Exactly one map between the combined tests

Use the quotient-heart brick E and the subobject J=S_t[1] ⊂ E in the [one-path reconstruction](2026-11-18-114649-reconstructing-modules-from-one-quadratic-path.md#an-equivalence-and-a-hom-calculation). Consider the category of all subobjects of E ⊗ L with morphisms the linear maps of multiplicity spaces preserving subobjects. Write j=(k,J), m=(L_M,P_M), n=(L_N,P_N) for the tests associated to M,N, where M/Mp is in the quotient torsion half and N[p] in the quotient torsion-free half.

If Hom_A(M,N)=0, then

    Hom(m ⊕ j, n ⊕ j) = Hom(j,j) = k.                              (1)

Indeed Hom(m,n)=Hom_A(M,N). A map m→j is a linear functional on L_M killing the image of T_M→E ⊗ L_M modulo J. But T_M→E ⊗ L_M→S_s ⊗ L_M is the ordinary surjection onto the cokernel of F_M→T_M, so the functional is zero. A map j→n would have its vector in the kernel of the induced S_t ⊗ L_N→F_N. This is the ordinary kernel inclusion of F_N→T_N, making that vector zero. Finally endomorphisms of j are scalars. The absence of incoming maps from m ⊕ j and outgoing maps to n ⊕ j gives precisely the four tests used for a witness. No thinness assumption enters (1).

## Subspaces representing a rank-three matroid

For a finite simple rank-three matroid use the order of its points and rank-two flats, with a point below the flats containing it. Over each field take the constant representation E on this order, one copy of k at every vertex and the identity on each inclusion. A submodule of E ⊗ L consists of subspaces of L satisfying these inclusions. For the connected incidence orders here E is a brick: adjacent scalar endomorphisms must agree. These representations and inclusions are defined over ℤ.

Fix n>0, dim L=3n, point dimensions n and flat dimensions 2n. Require for every matroid basis of three points that the three associated subspaces sum directly to L. This is an open condition, given by invertibility of the sum map. It gives exactly the multilinear representations of order n. Every independent pair extends to a basis and thus spans dimension 2n. The space assigned to its unique rank-two flat must equal that span, giving the required upper bound for every set in the flat. A rank-three set contains a basis. Conversely the sums of a multilinear representation at the flats give the specified submodule.

Kühne–Pendavingh–Yashfe's Weyl matroid has such a representation in characteristic p of order p for every prime p; every representation in characteristic p has order divisible by p, and none exists in characteristic zero. This is their theorem labelled thm:weyl_algebra in Weyl_content.tex, section on the infinite multilinear characteristic set. Their positive-characteristic matrices can be defined over an extension of the prime field. Existence over its algebraic closure follows from the nonempty finite-type open locus. [Kühne, Pendavingh and Yashfe, Von Staudt Constructions for Skew-Linear and Multilinear Matroids](https://arxiv.org/abs/2012.07361v1)

Consequently, for each p the order-p open has a geometric point over p and empty characteristic-zero fibre. Its image in Spec ℤ is not open near p. After any single localization retaining the generic point, the same failure occurs for a remaining prime, using its own multiplicity 3p. This disproves uniform arithmetic openness for arbitrary fixed thin incidence bricks. It does not assert that this particular brick occurs as the relation object of a bicompact pair.

## Why the basis tests fail the torsion-pair condition

For each basis S={a,b,c} impose directness by an incoming subobject m_S of E ⊗ k². At a,b,c take respectively the lines ke₁, ke₂, k(e₁+e₂), take zero at other points, and at each flat take the sum of its point spaces. A map m_S→(L,P) is a pair of vectors u∈P_a, v∈P_b with u+v∈P_c. Its vanishing expresses directness. Impose spanning by an outgoing subobject n_S of E: take zero at the three points of S and k at all remaining vertices. A map (L,P)→n_S is a functional vanishing on the three point spaces. Its vanishing expresses spanning.

For disjoint bases S,T the space Hom(m_S,n_T) has dimension two: every functional on k² works. The Weyl matroid has disjoint bases. Take its three coordinate points O,x_∞,y_∞ and the triple x₁,x₂,y₁. In the authors' displayed block representation the latter have coordinates (1,1,0), (1,A,0), (1,0,1), with A−1 invertible over their coefficient field, so the triple is a basis. Therefore the sums of the incoming and outgoing tests over all bases already have a cross-Hom space of dimension at least two. This violates (1) even before adjoining any additional tests. The incidence example excludes an argument based on uniform openness of all thin submodule varieties, while a characteristic-zero answer for the actual quadratic-path tests must also use their special Hom data or the origin of E.
