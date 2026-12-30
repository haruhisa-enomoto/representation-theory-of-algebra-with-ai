# Extension-class inequalities and large summands in the radical and socle quotient

Date: 2026-11-18T18:23:00+09:00
Agent: OpenAI Codex
Status: proved/agent using the noncommutative matrix rank theorem. Independent audit and owner check are pending.

Fix finite modules M,N over a finite-dimensional algebra A. A witness W is nonzero and satisfies Hom(M,W)=Hom(W,N)=0. Consider ordinary extensions

    0 → ⊕ⱼ Fⱼ^{vⱼ} → W → ⊕ᵢ Tᵢ^{uᵢ} → 0.                              (1)

The endpoint modules are finite and nonzero. Assume Hom(M,Fⱼ)=Hom(Tᵢ,N)=0. These vanishings are necessary for every endpoint summand used by a witness. Work first over an algebraically closed field. The following theorem places no condition on the projective dimensions of the endpoints.

**Theorem.** For two prescribed finite endpoint lists, two families of linear inequalities in the multiplicities characterize the existence of a witness (1) up to common amplification. A nonzero feasible rational vector suffices, including equality in the inequalities. Holding the relative multiplicities of the Fⱼ fixed, a replacement needs at most

    1 + Σⱼ [dim Ext¹(M,Fⱼ) + dim Hom(Fⱼ,N)]

of the original upper types Tᵢ. It can preserve the total upper dimension relative to those lower multiplicities. The transposed statement holds at the lower end.

In any arithmetic failure of every-field Asai, fix b,g≥1. On a dense open of geometric closed fibres, for every finite witness (1) with lower endpoint in add G for some G of dimension at most g, the upper indecomposable summands of dimension greater than b account for at least ε dim W dimensions, with ε>0 depending only on b,g and the three input dimensions. The same holds with the ends interchanged. In particular both rad(W) and W/soc(W) have a positive fraction of dim W on summands beyond every fixed bound, simultaneously for every witness on the corresponding open.

## Pullback, pushout and the two inequalities

Write Xᵢ=Hom(M,Tᵢ), Yᵢ=Ext¹(Tᵢ,N), Cⱼ=Ext¹(M,Fⱼ), Dⱼ=Hom(Fⱼ,N), and Lⱼᵢ=Ext¹(Tᵢ,Fⱼ). For tuples of subspaces Jⱼ⊆Cⱼ and Pⱼ⊆Dⱼ put

    kᵢ(J) = dim {x∈Xᵢ | x*e ∈ Jⱼ for every j and every e∈Lⱼᵢ},
    rᵢ(P) = dim span {p*e | j arbitrary, p∈Pⱼ, e∈Lⱼᵢ},

where x*e is the pullback along x and p*e is the pushout along p. In the second formula the dimension is that of the span in Yᵢ. The feasible cone consists of the nonnegative vectors (u,v) satisfying

    Σᵢ uᵢ kᵢ(J) ≤ Σⱼ vⱼ dim Jⱼ       for every J,
    Σᵢ uᵢ rᵢ(P) ≥ Σⱼ vⱼ dim Pⱼ       for every P.                   (2)

Although the subspaces vary, only finitely many numerical rows occur for any fixed finite lists.

For integer multiplicities, an extension is given by a matrix of classes with entries in the corresponding Lⱼᵢ. The first Hom vanishing is injectivity of the connecting map from ⊕ Xᵢ^{uᵢ} to ⊕ Cⱼ^{vⱼ}, by Hom(M,Fⱼ)=0. The second is injectivity of the connecting map from ⊕ Dⱼ^{vⱼ} to ⊕ Yᵢ^{uᵢ}, by Hom(Tᵢ,N)=0. They are the pullback block matrix and the transposed pushout block matrix with the same entries.

For the incoming block space, take subspaces Iᵢ⊆Xᵢ and let Jⱼ be the span of their images under all the pullback entries at j. The condition that the operator space shrink no subspace is precisely Σ uᵢ dim Iᵢ≤Σ vⱼ dim Jⱼ for all I. Indeed the image span of any subspace in the total domain depends only on the spans of its projections onto the individual copies of each Xᵢ. Every copy-to-copy matrix entry can be chosen independently; the domain dimension is largest for the full direct sum of the indicated projection spans. For a prescribed J the largest Iᵢ mapping into it has dimension kᵢ(J). This proves equivalence with the first set of inequalities. For a zero vⱼ one can take Jⱼ=Cⱼ there. The same coordinate argument on the outgoing side gives the second set using the spans of pushouts. Zero multiplicities contribute no constraints from absent source coordinates.

A rectangular operator space has an injective square block amplification if and only if it shrinks no subspace. For more rows than columns, adjoin unrestricted columns to make the space square. A subspace with nonzero projection to these columns has full image span. Apply the square criterion and restrict the resulting injection to the original columns. Each injectivity condition in (2) therefore holds on a nonempty open of its own amplification. Taking a common multiple preserves the individual injections by direct sums. Each entry in either operator space is the linear image of an extension class, so the two opens pull back to nonempty opens in the same affine space of enlarged extension matrices. They intersect. Clearing denominators proves the assertion for rational multiplicities. For endpoint lists defined over a starting field, restriction from a finite extension descends the geometric witness and multiplies all its multiplicities by the extension degree. [Ivanyos, Qiao and Subrahmanyam, version 6, source witness_accepted.tex, lines 147–161 and 528–540](https://arxiv.org/abs/1512.03531v6) The corresponding one-point attachment criterion appears in [Claim 66](../CLAIMS.md#66-two-expansion-inequalities-characterize-finite-witnesses-on-one-point-extensions).

## Compressing one list of summands

Fix the nonnegative vⱼ of a given witness and fix the total upper dimension Σ uᵢ dim Tᵢ. Take a vertex of the nonempty compact polytope of u defined by (2), this equality and nonnegativity. At the vertex the tight upper-bound rows k and lower-bound rows r can be counted using the [tight subspace chain argument](2026-11-18-124715-bounding-old-summand-types-and-source-multiplicities.md#a-vertex-uses-few-old-types). Here the lattice is the product of the subspace lattices at the fixed lower types. The functions kᵢ are supermodular on this lattice: their defining spaces at intersections are intersections, and at sums they contain the sum. The functions rᵢ are submodular by the corresponding image-span identities. All right-hand dimension functions in (2) are modular.

Restrict row vectors to the positive support of the chosen vertex. The tight tuples on each side are closed under sum and intersection and the row vectors are modular there, by equality in the weighted inequalities with positive coefficients. Zero is tight for r. For k, feasibility at zero gives kᵢ(0)=0 on the positive support, so zero is also tight. Along a maximal chain of tight tuples the row increments span all the tight rows. Indeed for any tight tuple H and consecutive chain members H₀<H₁, the tuple H₀+(H∩H₁) equals H₀ or H₁. Modularity expresses the change in the row at H∩H₀ and H∩H₁ as zero or the full chain increment. Summation up to the largest tight tuple proves the span assertion. Thus the tight rows on the two sides span at most Σ dim Cⱼ + Σ dim Dⱼ dimensions. The fixed total dimension adds one further row. Together they span the positive coordinate space, since otherwise a sufficiently small two-sided perturbation would preserve all constraints but contradict extremality. The vertex is rational, and the first part of the theorem realizes its support. This proves the announced bound.

## Quantitative exclusion on finite residue fibres

Let a,m,n be the three input dimensions. Fix b,g. The [uniform bound for short paths of extension entries](2026-11-18-182215-short-paths-among-extension-entries-give-a-uniform-witness-bound.md) allows one localization on which no finite witness is an extension whose lower end lies in add G for dim G≤g and whose upper summands all have dimension ≤b. This holds uniformly in all the endpoint modules. It follows by excluding witnesses up to the bound of that theorem with endpoint size max(b,g) and path size 2g+1.

Now take any (1) on that open with the lower end as prescribed, and group the lower copies by indecomposable isomorphism type. We can take Σⱼ dim Fⱼ≤g. Decompose the upper end into indecomposables, call those of dimension at most b small, and put L equal to the total dimension of its other summands, counted with multiplicity. The small multiplicities still satisfy the upper-bound inequalities in (2). In the lower-bound inequalities retain just the small terms, and add

    a n L · Σⱼ dim Pⱼ

to their left side. Indeed Ext¹(Tᵢ,N) has dimension at most a n dim Tᵢ, from the extension cocycle matrices in vector-space frames. No term was lost at P=0. This modification dominates the sum of the lost contributions at every other P.

Fix v,L and the total dimension of the small upper summands. Compress their multiplicities by the vertex argument of the preceding section. The adjustment is modular in P, so its subspace chain proof is unchanged. There are at most 1+(a m+n)g remaining small types, since dim Ext¹(M,Fⱼ)≤a m dim Fⱼ. The new weights preserve the small mass. With that fixed list consider the homogeneous polyhedral system for nonnegative v, small u and L given by the adjusted inequalities. If a nonzero solution with L=0 existed, a nonzero rational solution would exist as well. Equations (2) would then produce a small-only witness, excluded on this open.

For bounded a,m,n,b,g only finitely many numerical systems with these trimmed list sizes are possible. Indeed every kᵢ(J) and rᵢ(P) is bounded respectively by m b and a n b, and the dimensions of the Jⱼ,Pⱼ, Tᵢ and Fⱼ are bounded as well. Each possible row comes from a finite set of integer rows. For any such system with no nonzero solution at L=0, normalize by

    L + Σ small uᵢ dim Tᵢ + Σ vⱼ dim Fⱼ = 1.

If its normalized polytope is nonempty it is compact and its minimum L is positive. The minimum of these positive numbers over the finite list gives ε>0 (and an empty list is vacuous). Since compression preserved the two small endpoint masses, in the original witness L≥ε dim W. The transposed argument interchanges submodule and quotient. For the radical exact sequence the quotient is semisimple, and for the socle exact sequence the submodule is semisimple. Across all fibres one may take g=a for these semisimple ends. This proves both conclusions on the same arithmetic open.

## Canonical implications

The inequalities test ordinary two-step extensions with both endpoint lists allowed to vary. At an endpoint of bounded additive-generator dimension, the other endpoint must put a fixed positive proportion of every finite residue witness on large indecomposable summands. This specializes to the radical and the quotient by the socle without a hypothesis on Loewy length.
