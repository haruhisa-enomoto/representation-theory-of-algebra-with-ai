# Repeated weights on tame concealed pieces of a covering

Date: 2026-11-27T12:50:39+09:00
Agent: OpenAI Codex, weightcover discovery agent
Status: proved/agent, pending independent audit and owner check.

Let C→A be a regular bound-quiver covering with deck group G, over an algebraically closed field. Write F for push-down of representations of finite support. Let H be a finite convex tame concealed subcategory of C, and let Eλ denote its homogeneous quasi-simples, extended by zero to C. Assume that no nonidentity element of G preserves H. This holds for torsion-free G. We say a weight on H is periodic if it has equal coefficients on vertices with the same image in A. Call these weights W. The results below apply in particular to universal covers of triangular E-finite algebras. The two examples are triangular and their fields may have any characteristic.

## A periodic weight test

For any finite-dimensional split basic algebra D and rational linear space W of projective weights containing the all-ones vector, the following are equivalent over an algebraically closed field.

1. W contains an integral weight outside the two-term silting fan of D.
2. At some integral θ in W there are infinitely many θ-stable D-modules of one dimension vector.

Indeed the [minimum-image proof for a fixed missing g](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md) gives the stable family at θ=dg−e[D] with integral d>0 and e. The coefficients of [D] in the basic projective basis are all one. Conversely a covered weight has only finitely many stable objects up to isomorphism, by the description of its semistable category used in the same note.

For H tame concealed, the only infinite fixed-vector family of bricks consists, after dropping finitely many isomorphism classes, of homogeneous quasi-simples. The preprojective and preinjective components have only finitely many indecomposables per vector, as do the finitely many exceptional tubes; in a homogeneous tube the quasi-simple is its only brick. Thus the integral periodic lattice has a missing weight on H if and only if some integral periodic θ stabilizes infinitely many homogeneous Eλ there.

This last condition is a finite system of linear inequalities once the subdimension vectors of a general Eλ are given. Indeed the parameter space is an irreducible open curve. For each of the finitely many candidate subdimension vectors, the condition that a subrepresentation of that vector exists is closed in a representation variety, by properness of the product of Grassmannians. On a family of representatives for the general homogeneous quasi-simple the list is therefore constant off finitely many parameters. Equivalently, one can use the generic representation in the irreducible homogeneous family and constructibility. Require θ(dim Eλ)=0 and θ(u)<0 for each nonzero proper subdimension vector u on this list, together with periodicity. A real solution can be chosen rational and rescaled to an integral solution.

In particular if H has even one opposite-defect witness from the [overlap theorem](2026-11-27-121233-opposite-defects-and-stability-under-pushdown.md), every integral periodic weight is covered on H, irrespective of E-finiteness of A. Such a witness gives a nonzero map Eλ→gEλ for some g≠1 for every homogeneous parameter. If Eλ were stable at a periodic weight, extend the weight by labels to all of C. Both objects would be stable there by extension by zero, with different supports. Distinct stable objects of the same weight are Hom-orthogonal. This argument requires no order on the group. In particular the repetition of integral weights cannot give a stronger obstruction on one piece whose entire homogeneous family already fails the overlap test.

## The maps between the pushed-down homogeneous modules

Suppose there is at least one opposite-defect witness. For g≠1 meeting H, the overlap H∩gH has finite representation type. The indicated theorem lists its indecomposable modules of positive defect for H and negative defect for gH. An image of any nonzero map Eλ→gEμ is a direct sum of modules on this list. A shortest member for g occurs as image for every pair λ,μ, with a quotient map from Eλ and an inclusion into gEμ. There are finitely many relevant g.

For the next assertion assume G is torsion-free, or more generally that the isomorphism stabilizers of the shortest overlap modules are trivial. Take the smallest length L over all these lists, and all members Z of length L, keeping track of their respective g. The different isomorphism classes of the modules FZ form a semibrick. Each is simultaneously a submodule and a quotient of every Xλ=FEλ. To see orthogonality, take any nonzero map Z→tZ′ and sandwich it between Eλ↠Z and the translate of Z′↪g′Eμ, with λ≠μ. Its image keeps the same length in the resulting map Eλ→tg′Eμ. The deck element tg′ must be nonidentity by orthogonality of distinct homogeneous quasi-simples. Minimality of L implies that Z→tZ′ is an isomorphism. In particular when Z=Z′ there are no maps to a nonidentity translate by the stabilizer hypothesis, and End(Z) is a finite-dimensional division algebra, hence k. The covering Hom formula proves the assertion. The common submodule and quotient are obtained by pushing down the above inclusion and quotient maps.

There is also a bound on the maps among the Xλ, requiring only that the stabilizer of H is trivial. Set

    m = max_i |{x in H : x lies over i}|.

Let T be the finite direct sum of the push-downs of all indecomposables on the opposite-defect lists, taking all g≠1. On the additive category generated by the Xλ the maps factoring through add(T) form an ideal I satisfying I^m=0. In the additive quotient by this ideal, each Xλ has scalar endomorphisms and the different Xλ are Hom-orthogonal.

Indeed Hom(Xλ,Xμ) is the direct sum of the homogeneous spaces Hom(Eλ,gEμ). Each component with g≠1 factors through add(T) by its image. Conversely, a contribution of degree one coming from a factorization through T is a sum of maps Eλ→tZ→Eμ. For λ≠μ these vanish by orthogonality. For λ=μ a nonzero scalar composite would split Eλ off the indecomposable tZ. Its support has fewer vertices than H, since H∩gH is proper and Eλ is sincere. This proves equality of the factoring ideal with the space of off-identity degree components. At the identity the Hom spaces are zero off the diagonal and k on each diagonal.

Consider a nonzero product of r pure off-identity degree maps. After translating the factors, it visits r+1 translates of H, starting at H. If a cumulative deck element occurred twice, the intervening product would be a map between homogeneous quasi-simples on the same translate. Each factor has proper image in both support translates; indeed these modules have the same total dimension and distinct supports. The intervening product has less than full rank. Homogeneous quasi-simples on the same translate admit only zero or an isomorphism between them, so the product would vanish. All r+1 translates are consequently distinct. The product is a nonzero linear transformation at some vertex x, which therefore belongs to all these translates. By freeness and transitivity on the fibre, at most m translates of H contain x. This proves r+1≤m, and expansion handles arbitrary sums and finite direct sums. In particular each Xλ is indecomposable and distinct parameters give nonisomorphic push-downs.

## A finite cyclic covering of a triangular algebra with 29 bricks

Let Q have arrows p→q, p→a, a→q, p→b and d→q, and put A=kQ/J². If both maps through a are nonzero in a representation M, one can choose a nonzero linear map from M(a)/ker(M(a)→M(q)) to im(M(p)→M(a)). Extending it by zero off a gives a nonzero square-zero endomorphism since the composite from p through a to q vanishes. Every brick therefore kills at least one of these two arrows. Either one-arrow quotient is hereditary of type D₅, with 20 indecomposables, all bricks. Their common quotient is hereditary of type A₄⊔A₁, with 11. Consequently A has 29 bricks.

Its ordinary universal covering quiver is a tree. At one lift of p→q take its two incident leaf arrows at each end, obtaining the bipartitely oriented affine D̃₅. The two lifts of a are distinct since the triangle is a reduced closed walk in the ordinary quiver and the relations are monomial. This connected subtree is convex and hereditary. The only repeated label is a, a source leaf on one side and a sink leaf on the other. The simple at the overlap is both a quotient of the homogeneous quasi-simple at the source leaf and a submodule at the sink leaf, and it is the sole opposite-defect witness downstairs. Thus the bound I²=0 is attained with I≠0. The category modulo maps through the single simple S_a already has the indicated infinite collection of orthogonal objects.

The ordinary fundamental group is infinite cyclic. Each finite cyclic cover of degree at least two separates the two lifts of a (their difference is the generator given by the triangle), so H projects injectively on vertices there. Distinct translates of H under the group of the universal-to-finite cover then have disjoint supports. The homogeneous family pushes down to pairwise Hom-orthogonal bricks on that finite cover by the covering Hom formula. Thus E-finiteness need not ascend even to finite connected cyclic coverings of triangular algebras.

## Unbounded affine and wild pieces above a triangular algebra with 41 bricks

Now take vertices p,q,a,u,v,b with arrows

    p→u,  p→a,  q→a,  q→v,  a→u,  a→v,  p→b

and again put A=kQ/J². Every brick kills all arrows into a or all arrows out of a. Otherwise the image of some incoming arrow lies nontrivially in the common kernel of the outgoing arrows, while that common kernel is a proper subspace. A nonzero linear map from the quotient by this kernel to the incoming image gives a square-zero endomorphism supported at a. The quotient discarding the incoming arrows has hereditary type A₆, the path b-p-u-a-v-q. Discarding the outgoing arrows gives hereditary type D₆ with arms of lengths one, one and three at p. Discarding both gives A₃⊔A₂⊔A₁. Hence the brick count is 21+30−10=41.

The bipartitely oriented hexagon

    p⁺–u⁻–a⁺–v⁻–q⁺–a⁻–p⁺

with the extra leaf b⁻ at p⁺ maps to Q by forgetting signs. This is an immersion of ordinary graphs. Its universal graph cover embeds in the universal graph cover of Q: reduced walks map to reduced walks, so distinct vertices in the tree cannot be identified there. The embedded tree is a two-sided line with an extra leaf at every sixth vertex. All edges are oriented from plus to minus. Any connected subtree is convex since the ambient universal quiver is a tree, and all its arrow relations are vacuous since it has no composable pair.

Choose two leaf attachment vertices at distance 6d on the line. Keep the interval between them, the adjoining outside line edge at each end, and the attached leaf at each end. The resulting finite convex hereditary algebra has type D̃_{6d+4} for every d≥1. Keeping additional intermediate leaves gives finite convex wild hereditary trees with arbitrarily many branch vertices (the tree strictly contains the affine one). Thus even unbounded rank of affine pieces, or unbounded branching on finite wild pieces in one universal cover, does not force infinitely many bricks on a triangular base.
