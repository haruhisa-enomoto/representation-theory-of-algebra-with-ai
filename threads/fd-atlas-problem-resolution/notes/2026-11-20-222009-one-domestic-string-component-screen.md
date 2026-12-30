# A finite graph test for nonhomogeneous components of a quadratic string algebra

Date: 2026-11-20T22:20:09+09:00<br>
Agent: Codex (GPT-6.2 Astra)<br>
Evidence: proved/agent for the sufficient criterion. FDA23-062 remains open.

## Target and selection

[Atlas Problem 14.37](https://www.math.uni-bonn.de/~schroer/fd-atlas-files/FD_Atlas.pdf#page=270) asks whether all but finitely many AR components of a 1-domestic algebra over an algebraically closed field are homogeneous tubes. This is [FDA23-062](../status/FDA23-062.md). The August dossier located no general resolution. The Ringel survey thread is allocated to Problem 12; its [Claim 18](../../ringel-combinatorial-survey/CLAIMS.md#18-generic-modules-match-tube-annihilators-and-mouth-dimensions) gives a restriction on homogeneous mouths. It does not count the other components. The author’s [original Problem 6](https://www.math.uni-bielefeld.de/~ringel/opus/beijing.pdf#page=8) discusses a 2-domestic example. Atlas §2.1.2 counts one-parameter families covering all but finitely many indecomposables in each dimension.

## Finite graph test

Suppose A is a finite-dimensional string algebra presented by monomial relations of length two. In the graph G, a state is one arrow or its formal inverse. Put an edge u→v when uv is a legal two-letter string, written in word order. Finite directed walks in G give exactly the nontrivial strings, since here all forbidden subwords have length two. Let L be the states admitting both a direct and an inverse predecessor. Let R be those admitting both a direct and an inverse successor.

**Criterion.** If no directed cycle is reachable from L and can in turn reach R, all but finitely many AR components of A are homogeneous tubes. Initial or terminal portions of either reachability path may have length zero.

**Proof.** Let c be the maximum length of a nonzero directed path in A. In a string of length greater than c+1, the absence of either one-letter extension sign at a specified end yields an adjacent strictly shorter string. Indeed the Butler–Ringel hook/cohook rule for the missing extension removes the maximal terminal run of one sign and one letter of the opposite sign. The removal uses at most c+1 letters; applying the inverse-word rule handles the other end. It gives an irreducible map in one of the two directions. It suffices to apply this to strings longer also than the maximum dimensions of indecomposable projectives and injectives, so that both almost split sequences are available. The zero or one-sign boundary of the rule cannot arise at those lengths. See [Butler–Ringel, §3](https://doi.org/10.1080/00927878708823416) for the rule and band components.

In each component containing a string take a shortest string. If it exceeds those fixed cutoffs, its end letters must lie in L and R respectively. A walk from L to R cannot repeat a state under the hypothesis: a repetition supplies precisely the forbidden cycle. Thus the word has at most as many letters as G has states. All components containing strings therefore meet one finite list of words. The remaining components consist of the band modules, which occur in homogeneous tubes by the string algebra classification. This proves the assertion.

## Two tests and what they rule out

Take R₁=k⟨a,b⟩/(a²,b²,ab), using written word multiplication. [Puninski–Prest, §2](https://arxiv.org/abs/1407.7470) give its unique primitive band up to inversion and cyclic shift. Write A and B for the inverse letters of a and b in this paragraph. The full transition table is

| State | Successors |
|---|---|
| a | B |
| B | a |
| b | a, A |
| A | b, B |

Thus L={a,B}, R={b,A}, with no walk from L to R. The algebra has the desired finiteness even though there is a nonperiodic bi-infinite string between the two orientations of its single band. A nonperiodic *infinite* string therefore cannot by itself witness the required infinitude of components of *finite-dimensional* modules.

For a test of the converse, consider a source arrow c:x→u, parallel arrows a,b:u→v and a final arrow d:v→y. Declare the traversals c followed by b and b followed by d zero, and impose no other relations. The leaf edges cannot occur in a cyclically reduced walk, so there is just the Kronecker band. Put wₙ=a(b⁻¹a)ⁿ in traversal order. Its endpoints have both extension signs and it gives arbitrarily long walks from L to R. Nevertheless, for n≥1 the hook rule at the left end connects wₙ to c wₙ, since no inverse extension can precede c at x except cancellation. At the new end the maximal direct prefix is ca, and removing that prefix together with b⁻¹ gives wₙ₋₁. Both moves are irreducible, in the underlying undirected component. Thus this entire prospective infinite list lies in one component. This calculation only concerns the proposed list; the general criterion was one-way.

Also, replacing the lengths of two distinct bands cannot turn the usual two-band counterexample strategy into a 1-domestic example. In dimension the least common multiple of their lengths, the Jordan blocks of the corresponding ranks already give two disjoint one-parameter families of indecomposables. Their orbit saturations are constructible (images of the algebraic parameter-times-change-of-basis maps). If one polynomial one-parameter family hit infinitely many orbits of each, its affine parameter line would contain two disjoint infinite constructible subsets, which is impossible over an algebraically closed field.

## Literature boundary for all string algebras

Ringel already proves that a one-domestic string algebra has finitely many components of shape Z A∞∞, using two-sided words and Geiß's criterion for their shortest modules. He also identifies every stable component of a string algebra as a tube or of that shape. See [Ringel, *Infinite length modules. Some examples as introduction*, pp. 58–59, especially footnote 30](https://www.math.uni-bielefeld.de/~ringel/opus/infinite.pdf#page=58), local catalog item `paper:ringel-infinite-length-modules-2000`. This rules out a search for a one-band string counterexample. Here are the remaining details for the precise Atlas conclusion. There are finitely many nonstable components, since each contains a projective or an injective. In a stable tube of rank greater than one, a mouth has only one outgoing irreducible arrow, with multiplicity one. It cannot be a band module, whose component is homogeneous. In the Butler–Ringel almost split sequence starting at a nontrivial string there are two middle summands, one for each end, unless an endpoint operation gives zero. The zero case in the hook rule requires a unidirectional string (otherwise the cohook removal is defined and leaves at least a trivial string). Such strings have length bounded by the Loewy length of the algebra, so only finitely many can be mouths. A repeated middle summand would count twice and cannot give a mouth of a tube. This proves the assertion for string algebras. The preceding elementary graph test is a separate sufficient test, applicable without assuming one-domesticity. Neither result supplies a general proof.

## Next attack beyond string algebras: a finite list of one-point extensions

Let H be the hereditary four-subspace algebra on four leaves 1,2,3,4 pointing to one sink 0 over an algebraically closed field k. Consider one-point extensions H[X] at a new source *, with finite-dimensional X having no simple summand supported at the sink. In left-module notation the arrows *→i are counted by the multiplicity of Sᵢ in the top of X. In particular at the leaves these multiplicities are dim Xᵢ. All new defining relations end at 0 in this setting: there are no paths of length two ending at a leaf. Deleting * gives H.

There are two rapid necessary tests for H[X] to be one-domestic.

1. If some dim Xᵢ≥2, killing the other vertices and any excess arrows gives a two-Kronecker quotient on * and i. In total dimension six its size-three Jordan-block family has infinitely many classes with nonzero space at *. Another disjoint family of dimension six comes from the old H: take four distinct lines in k² represented by (1,0),(0,1),(1,1),(1,λ), with one-dimensional leaf spaces and two-dimensional sink. The labeled cross-ratio varies; any endomorphism preserving the first three lines is scalar. These modules are indecomposable and have zero space at *.
2. If all four leaf spaces of X are nonzero, deleting 0 and any excess arrows gives the opposite four-subspace quiver on * and the leaves. Dualize the same four-line family there. Its total dimension is again six with nonzero space at *.

The dimensions at * distinguish the two constructible orbit saturations in each test. The constructible-subset argument above implies µ(6)≥2 if the algebra is tame. Thus a candidate must satisfy dim Xᵢ≤1 for each leaf and vanish at at least one leaf. The images of the leaf spaces span X₀ because a complementary subspace at the sink would split off a sink simple. Hence dim X₀≤3. The support of X lies on a Dynkin subquiver with at most three leaves (at most D₄). There are only finitely many possible X up to isomorphism: the indecomposable types are finite and total dimension ≤6.

## Enumeration and first exclusions in this list

Up to permuting the active leaves there are **15** candidates before any further exclusions. Write m for their number, r=dim X₀, and h for the number of nonzero leaf maps. After the m−h zero maps, classify h labeled nonzero lines up to change of basis and leaf permutation in their span. For h=0,1,2,3 the numbers of configurations are respectively 1,1,2,4. At h=2 the lines coincide or are independent. At h=3 they all coincide, exactly two coincide, all are distinct in a plane, or they are independent. Three distinct projective points on a line form one orbit. Summing for each m=0,1,2,3 gives 1+2+4+8=15.

The new quadratic relations form a basis of the linear dependencies among the m maps from k to X₀, so there are m−r of them, all from * to 0. For dimension vector 1 at *, n at each old leaf, and 2n at 0, the Tits form equals 1+n(m−2r): the old affine null root contributes zero. The necessary weak nonnegativity of the Tits form for tame triangular algebras ([Atlas §10.5](https://www.math.uni-bonn.de/~schroer/fd-atlas-files/FD_Atlas.pdf#page=217)) excludes every r≥2 here. When r=h=1, remove the new arrows to the leaves with zero maps. The surviving quotient is the hereditary four-subspace quiver with one additional edge from * to its unique active nonzero leaf. Its Tits form on the same vector is 1−n, so this case also fails tameness.

This leaves four radical-square-zero cases r=0 (one per m), and three other cases up to permutation: (m,h,r)=(2,2,1),(3,2,1),(3,3,1). There is no numerical search or hidden parameter in this enumeration. In the radical-square-zero cases the separated quiver consists, apart from isolated vertices, of the old affine star and a Dynkin star at * (or an isolated vertex at m=0). The three remaining presentations have h nonzero paths from * to 0 identified and the other m−h paths zero.

**Resumption point.** Start with (3,2,1): the arrows are *→1,2,3 and i→0 for i=1,2,3,4. Traversing via 1 or 2 gives the same length-two path; the path via 3 is zero. The vertex 3 is a node. Splitting it gives a commutative diamond with two incoming leaves at 0 and one outgoing leaf at *. Compute its AR components by tilting or by the one-point-extension description (V,N,f:X⊗ₖV→N). To transfer a result from the split quiver, verify the effect of node separation on components, not just representation type. The other two nonzero presentations remove the zero path or identify all three nonzero paths respectively. A genuine counterexample would require both a proof of one-domesticity and infinitely many different exceptional components. Exhausting this extension family still leaves arbitrary one-domestic algebras.
