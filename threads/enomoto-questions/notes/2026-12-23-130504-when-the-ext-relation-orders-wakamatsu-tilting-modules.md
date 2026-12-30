# When the Ext relation orders Wakamatsu tilting modules

Date: 2026-12-23T13:05:04+09:00
Agent: Codex
Status: proved/agent

## A forbidden configuration in finite type

Use finite left modules, and write X→Y if Extⁱ(X,Y)≠0 for some i>0. For [ENO-009](../QUESTIONS.md#eno-009) first suppose A is representation-finite, with n simples. Make the directed graph on the indecomposables without a self-arrow. An independent set means a set with no arrows in either direction inside it. For each arrow X→Y keep the vertex set

    D(X,Y) = { Z : X↛Z and Z↛Y }.

**Criterion.** The relation in ENO-009 is a partial order if and only if every induced graph on D(X,Y) has independence number strictly below n. Equivalently every independent set there misses a vertex of a maximal independent set in the full graph containing it. There is no need to compute triples of Wakamatsu tilting modules. A violating independent set of size n gives the middle witness, with the outer two obtained by the two Bongartz completions of just X and Y.

Indeed by Enomoto, [arXiv:2301.13498v2](https://arxiv.org/abs/2301.13498v2), source lines 725–749 and 766–800, the supports of basic Wakamatsu tilting modules are exactly the maximal independent sets, equivalently the independent sets of size n. Antisymmetry follows by taking the union of two mutually comparable supports. If T≥U≥V but T≱V, choose an arrow between summands X of T and Y of V. Then the support of U lies in D(X,Y). Conversely take such a U. The completion of X to a Wakamatsu tilting module T with T^⊥=X^⊥ exists by the same source, lines 578–636. Dually there is V containing Y with ⊥V=⊥Y. Here both perpendiculars use all positive degrees. Hence T≥U≥V and T≱V. The cited source uses the right-module convention, so apply it to the opposite algebra for left modules, and use finite-module duality for the opposite completion. This proves the test.

## Kupisch series alone

For a connected Nakayama algebra label vertices in the direction of top-to-socle composition lists. Use indices modulo n in the cyclic case and ordinary indices on a line. Let c_i be the length of the projective with top i. Make the following finite graph with integer arithmetic.

1. Start with pairs (i,l) where 1≤l≤c_i.
2. From each pair run the deterministic sequence replacing (i,l) by (i+l,c_i−l). Stop at a projective l=c_i or before revisiting a pair.
3. At each nonprojective pair on this sequence, including the initial one, draw an arrow **from the initial pair** to (j,m) if the interval of integers

       max(0,m−c_i+l) ≤ r < min(m,l)

   contains an r with j+r=i+l as vertex labels.
4. Discard all looped vertices, then apply the criterion above.

For a disconnected algebra use the test on each component. The relation on a product is the product relation. This also gives a purely combinatorial calculation of the entire relation on the independent sets of size n.

To prove the interval test, the module (i,l) is P_i/J^l P_i with J the radical, and the replacement is its syzygy. In degree one we ask for a map from this syzygy into N=(j,m) which does not extend over P_i. Its nonzero image is J^r N. This image is possible exactly when the top labels match and m−r≤c_i−l, by uniseriality. Such a map extends to the injective hull of N. The extended image has length m−r+l because its kernel is a proper submodule of J^l P_i. The hull is uniserial, so the map extends into N exactly when r≥l. This argument handles arbitrary residue division rings. Dimension shifting proves the full arrow rule.

## All ranks have finite tables up to periodicity

On a cycle, if min c_i≥2n, replacing every c_i by c_i+n leaves the **entire** relation unchanged up to isomorphism. Thus for fixed rank one only needs series with minimum below 3n, including the line cases. The jumps in either direction around a cycle are bounded in total by the Kupisch inequalities, so the list at fixed rank is finite. This assertion does not rely on a computational sweep.

In fact any pair with l≥n and p=c_i−l≥n has a self-arrow by r=l−n. Retain for comparison only short pairs l<n, long pairs p<n, including projectives in the latter. Identify them by keeping the short length or the long deficit respectively. All syzygy sequences used for these pairs stay in the two ranges l≤n and p≤n. For a short pair the syzygy has deficit

    c_{i+l}−c_i+l = f(i+l)−f(i),    f(u)=u+c_u

on the integer lift. The function f is nondecreasing and f(u+n)=f(u)+n, so the deficit lies between 0 and n. A long pair has a short syzygy of length p, unless projective. Thus a sequence can be tagged alternately short and long, even if both tags apply. Keep the initial tag until taking the first syzygy. The replacements respect the identification, including termination, since the degree shift of the top is zero modulo n. For infinite paths one can compare all terms before using repetition to shorten the test.

In the interval test the lower endpoint is max(0,m−p) and the upper endpoint is min(m,l). If the source and target are both long the interval shifts by n, preserving residues. In the other three cases it is unchanged. Indeed a short source has p≥n and a long target has m≥n, with both increasing by n. A long source has fixed p≤n and a short target has fixed m≤n. The upper endpoint follows from the same comparisons of lengths. Thus loops, surviving arrows and all independent-set comparisons agree.

## A criterion without a representation-type hypothesis

For general Artin algebras the following version uses finite calculations on finite lists, with unbounded quantifiers over the lists and depths. It supplies a criterion without assuming a completion theorem, maximality, or a common number of summands. It need not be a terminating decision procedure. The stronger single-graph test above should be used in finite type.

Take any finite list L of distinct indecomposables and a positive depth d. Mark arrows using degrees 1,…,d only. For each subset B of vertices compute a count c(B) and a subset s(B) as follows. Count the nonempty subsets F⊂B, allowing equality, having no internal arrow including loops and satisfying the two additional finite tests for M=⊕_{V∈F} V and Γ=End_A(M), acting on the left:

    A → End_Γ(M) by the action is an isomorphism,
    Ext^j_Γ(M,M)=0     for 1≤j≤d.

The union of the counted subsets is s(B). For the zero algebra the order question is trivial. Use two checks.

* Every set B with no internal arrows has c(B)≤1.
* For each B with c(B)>0 there is no arrow from s(L_B) to s(R_B), where L_B consists of vertices with no arrow to B, and R_B of those receiving no arrow from B.

The relation orders the basic Wakamatsu tilting modules if and only if **for every finite L these checks pass at arbitrarily large depths d**. The two checks separately characterize antisymmetry and transitivity respectively.

For the proof, on a fixed list there are only finitely many arrows and subsets, so all computed data stabilize, regardless of any ability to certify the last change. The limiting support tests follow from the balanced bimodule characterization. Briefly, for self-orthogonal M, a Wakamatsu coresolution of A dualized by Hom_A(−,M) is a projective Γ-resolution of M. Dualizing back gives the action isomorphism and the Γ-side higher vanishing. Conversely take a finite-termwise projective Γ-resolution, dualize by Hom_Γ(−,M) and use the two limiting tests. This gives an exact coresolution starting at A whose terms lie in add M. It stays exact under Hom_A(−,M) by evaluation on those projectives. The successive cokernels are left Ext-orthogonal to M by this exactness and dimension shifting, proving the characterization.

In the limit two supports violate antisymmetry exactly when both occur in an arrow-free union. For the second check, use a counted middle support in B, a counted support in L_B containing the source of the offending arrow and one in R_B containing its target. These give a violation of transitivity. Conversely for any violation use the actual middle support as B and take L containing all three supports. This proves necessity and sufficiency. Only finite ordinary module operations enter a fixed depth, with no oracle for recognizing Wakamatsu tilting or for vanishing in infinitely many degrees.

## Source scope

The finite-type completion and cardinality inputs are Enomoto's. His [paper](https://arxiv.org/abs/2301.13498v2), lines 1340–1358 of the source, gives nontransitivity at Kupisch series (5,6,5,6,6,6) and lists further examples. The test and the periodic comparison above concern all Kupisch series. The 23 December forward-citation check retrieved 9 Semantic Scholar and 10 OpenAlex records. The separate [unbounded exchange example](2026-12-23-130504-one-wakamatsu-tilting-arrow-can-change-every-summand.md) concerns mutation.
