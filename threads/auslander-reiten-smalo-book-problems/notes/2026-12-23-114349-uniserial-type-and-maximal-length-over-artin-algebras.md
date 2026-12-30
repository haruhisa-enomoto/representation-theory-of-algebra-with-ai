# Uniserial modules over Artin algebras

Date: 2026-12-23T11:43:49+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner checking.

We use finite left modules over a nonzero Artin algebra A. Write J for its radical, ℓ for composition length and L for its Loewy length. A nonzero uniserial of length r has simple layers JⁱU/Jⁱ⁺¹U for 0 ≤ i < r, in that order, so r ≤ L. Conversely, a module with these simple layers and JʳU = 0 is uniserial. Indeed a submodule meeting layer i nontrivially and contained in JⁱU surjects onto that layer, hence equals JⁱU by Nakayama's lemma.

## P1. Deciding isomorphism

Two nonzero uniserials U,V are isomorphic if and only if their lengths agree and the linear map

    Hom_A(U,V) → Hom_A(U,V/JV)

is nonzero. In fact this works for arbitrary U and any V with simple top. A map with nonzero projection surjects by Nakayama's lemma and equal lengths make it invertible. Zero modules are handled separately.

This gives a finite test that also constructs the isomorphism. Work over the commutative Artinian base. Take any finite presentation of U. Compute Hom(U,V) as the kernel of the resulting map between two finite powers of V. Project each member of any finite generating set of that kernel to the corresponding power of V/JV. Return any generator with nonzero projection. If no such generator exists, the map is zero. One can instead test whether the base lengths of Hom(U,V) and Hom(U,JV) differ. The base need not have a coefficient field. As for the [P3 procedure](2026-09-05-230806-uniserial-extension-decision.md), finite module operations are the input model. No computability of arbitrary presentations of the underlying scalars is presumed.

## P2. Finiteness and the ordered list of simple factors

**Theorem.** An Artin algebra has finite uniserial type if and only if on each block with infinite underlying set two uniserials with the same ordered list of simple factors are isomorphic. In a block violating this condition, one ordered list already supports |k| types, where k is the residue field of the center of the block.

Moreover the criterion can be decided by a finite recursion using Hom and Ext¹ and finite module operations, even in infinite representation type. This recursion constructs the full list in the finite case. There is no need to solve a family of polynomial equations over k.

For a finite block enumerate quotients of indecomposable projectives, retaining those with simple successive radical layers and using P1. The block is finite as a set exactly when its central residue field is finite. A uniserial lies in one block and has indecomposable projective cover.

Now let the block have infinite central residue field k. Fix a uniserial U of length r and a simple S, and form

    R = End_A(U),   B = rad R,   F = R/B,   D = End_A(S),
    H = Ext¹_A(U,S),           ρ : H → Ext¹_A(soc U,S).

Here ρ is restriction. H is a D–R-bimodule, finite-dimensional over k. Indeed the central maximal ideal kills S and the two central actions on Ext agree. Likewise F and D are finite-dimensional division k-algebras. The radical B kills soc U because every nonunit has nonzero kernel. Consequently HB ⊆ ker ρ.

The extensions with uniserial middle term are exactly the h ∈ H with ρ(h) ≠ 0. A splitting over soc U produces another simple submodule besides S. Conversely every nonzero submodule of the middle term disjoint from S would lift a copy of soc U. If none exists then every nonzero submodule contains S, and the other submodules are ordered by passage to U. Call these extension classes admissible. Their middle terms are classified up to isomorphism by the orbits of D× and R× acting on the left and right, since an isomorphism necessarily preserves the unique simple submodule. Here × denotes units.

If ρ = 0 there is no child at S. Otherwise take **any** h with ρ(h) ≠ 0. There is just one child precisely when one of the following tests succeeds.

1. H/HB has right F-dimension one.
2. H/HB has left D-dimension one and hB = HB.

If both tests fail, there are |k| children. Start with the simple modules, append one simple socle by these rules, and stop at length L or on detecting infinite type. At each successful extension step use the middle term of h. Ext and ρ can be computed from projective presentations, with the actual middle term given by pushout. The ideal B is the kernel of restriction to soc U. Thus this is a bounded recursion, with at most one visit per word in an infinite block until a failure. Different prefixes or different final simples give distinct words. This proves the theorem once we verify the tests.

### Proof of the tests

In case 1, h generates H on the right by Nakayama. Every admissible element is h times a unit because hB ⊆ ker ρ. In case 2, every admissible element is d h + y with d a nonzero element of D and y ∈ HB. Then d⁻¹y ∈ hB, giving the same orbit.

We use the following elementary counting observation. In a k-space of dimension n over an infinite field, fewer than |k| images of polynomial maps from spaces of dimensions < n cannot cover a nonempty Zariski open subset. Each image lies in a proper hypersurface by algebraic dependence. For fewer than |k| nonzero polynomials choose the first n−1 coordinates so that some coefficient in the last variable of each polynomial stays nonzero, by induction. Avoid the remaining roots and include a nonvanishing condition for a principal open set inside the given open set.

Put d = dim_k D, f = dim_k F and T = H/HB. Suppose T has both division-ring dimensions ≥ 2. Then dim_k T ≥ max(2d,2f) ≥ d+f. Each orbit in T is covered by finitely many polynomial images of dimension at most d+f−1. Indeed in the product a x b one can normalize a nonzero k-coordinate of a ∈ D to 1 by transferring a central scalar to b ∈ F. The projected admissible locus is the complement of a proper linear subspace. It has |k| orbits by the observation, and these must lift to at least as many orbits in H.

It remains that T has left dimension one, its right dimension is greater than one, and hB ≠ HB. Every admissible h′ has h′B ≠ HB. In fact h′ = a h + y with a ∈ D× and y ∈ HB. If h′B = HB, reduction modulo HB² gives HB = a hB + HB², hence HB = a hB by nilpotence. This would give hB = HB.

The nonzero right R-module HB/h′B has k-dimension at least f. Also h′R/h′B has k-dimension f, because the class of h′ survives in T. Hence

    dim_k h′R = f + dim_k h′B ≤ dim_k HB.

The orbit is contained in D×(h′R), covered by finitely many polynomial images of dimension at most d−1+dim_k HB = dim_k H−1 by the same normalization. This proves the required |k| alternatives in the last case. Only residue spaces enter the count, even over mixed characteristic.

The second test matters. For the lower triangular matrix algebra with upper-left entry ℝ, lower-right entry ℂ and lower-left bimodule ℂ, take U the first simple and S the second. The first projective has radical S, so H = ℂ with D = ℂ, R = ℝ. The extensions give one uniserial of length two although H is not cyclic on the right.

## P4. A criterion on the maps from projectives to injectives

We give a characterization on the original Artin algebra, including those of infinite uniserial type. It uses a finite list of incidence conditions on fixed finite modules. In this generality it is a classification by emptiness of loci, with no claim of a decision algorithm for points over arbitrary base rings. When P2 gives a finite list, the tests below are finite module calculations. The earlier [elimination procedure](2026-09-06-062412-maximal-uniserial-length-criterion.md) decides the condition over algebraically closed fields even in infinite uniserial type.

Take representatives P,I of the indecomposable projectives and injectives, independently. For each 1 ≤ r < L consider the following locus in Hom_A(P,I). In the tests write K = ker f, Y = im f, and (Y : J) = {v ∈ I | Jv ⊆ Y}.

    ℓ(Y) = r,                  J^{r−1}Y ≠ 0,
    JʳP ⊆ JK,                 Jʳ(Y : J) = 0.                    (1)

**Criterion.** Every maximal uniserial has length L if and only if all these loci are empty. Thus only the radical actions on the projectives and injectives, the Hom spaces between them and the indicated submodule operations are needed. There are no comparisons up to isomorphism and no tests over proposed larger modules.

Every uniserial occurs as such an image by composing its projective cover and injective envelope. The first line of (1) forces exactly r nonzero radical layers of length one. For any such f the surjection from P is a cover and the inclusion into I is essential, by simple top of P and simple socle of I.

An extension by a simple kernel with uniserial middle term exists exactly when JʳP is **not** contained in JK. Indeed if the containment fails choose a simple quotient of K/JK detecting the image of JʳP. Dividing P by its kernel in K gives length r+1 and nonzero r-th radical power. Conversely the longer uniserial has the same projective cover and the composite cover of Y can be identified with the given one. Its simple kernel over Y kills JK and sees JʳP.

An extension with simple quotient and uniserial middle term exists exactly when Jʳ(Y : J) ≠ 0. Any such extension embeds into I over Y by essentiality of Y in it, and is contained in (Y : J). Conversely (Y : J)/Y is semisimple. If Jʳ acts nontrivially on (Y : J), some inverse image of a simple summand already has this property. Its length is r+1, as required. A longer uniserial at either end would give a one-step extension by taking a submodule or a factor. This proves the criterion.

For clarity the conditions can all be imposed in bounded coordinates in the given algebra. In (1) one may replace the length equality by the following tests on the fixed layers JⁱP/Jⁱ⁺¹P. For every 0 ≤ i < r require

    ((JⁱP ∩ K) + Jⁱ⁺¹P)/Jⁱ⁺¹P

to have simple quotient in that layer. Nonzero J^{r−1}Y is then automatic, and JʳY = 0 follows from JʳP ⊆ JK. Simplicity of a semisimple quotient is the condition that it is nonzero and generated by each of its nonzero elements. With finite central generators of J, the containment in JK and membership in (Y : J) use finitely many products and linear equations. This gives finite first-order tests on the input modules. In the field case finite rank and kernel charts give constructible loci whose **ground-field points** must be used.

## Sources and scope

The questions are [ARS, printed p. 411](../QUESTIONS.md#p1-isomorphism-of-uniserial-modules). The finite Hom test in P1 is elementary. Compare D’Este–Kaynarca–Keskin Tütüncü, [arXiv:1910.06173v1](https://arxiv.org/abs/1910.06173v1), TeX lines 70–92 and 159–184, for morphism criteria without an Artin base.

K. Bongartz, [*A Note on Algebras of Finite Uniserial Type*](https://doi.org/10.1006/jabr.1996.6845), J. Algebra 188 (1997), 513–515, Theorem 1 on p. 513, proves the equivalence with ordered uniqueness over a local Artinian base with algebraically closed residue field. His proof on pp. 514–515 uses cyclicity of an Ext group and gives the inductive approach. We use the dual orientation and extend it by the two division-ring tests. Over an algebraically closed residue field both division algebras are k and only the first test is needed. The statement and base hypothesis were checked in the Benson scan, page 1, SHA-256 `ddb59276171d08abf01f8e17abb38cc3f77ccb4e36e60a8b55c34101caf52587`. Compare also Huisgen-Zimmermann, [arXiv:1407.2385v1](https://arxiv.org/abs/1407.2385v1), §5, for the quiver approach. The December 23 forward checks for the three papers completed on both providers. The book lookup was incomplete on Semantic Scholar. No priority claim is made.

## Canonical implications

P1 has a finite test and P2 a recursive classification over all Artin algebras. P4 has the characterization (1) in full scope. Its algorithmic scope is separate.
