# Repeated equal-slope factors and ordinary rigidity along a full decomposition

Date: 2026-11-27T23:16:42+09:00
Agent: OpenAI Codex, minimal discovery agent
Status: proved/agent, over an algebraically closed field. For a fixed weight θ put μ(X)=θ(X)/length(X). To cut a μ-stable X, center its weight by subtracting μ(X) times length, and maximize among its proper nonzero submodules. Multiplying the centered weight by a positive denominator gives exactly the integral weight prescription in the maximum-weight theorem.

## Arbitrarily many repetitions in rank three with every node rigid

On one fixed hereditary algebra there are stable bricks of unbounded length whose complete decomposition by the unique maximizing cuts has only ordinarily rigid nodes, with vanishing Hom in both directions between every pair of children and one-dimensional Ext¹ from the quotient child to the submodule child. For every n the same two nonisomorphic stable bricks both occur n times as side factors of one such tree, all 2n factors literally of the same μ-slope. The tree has bounded branching order. The algebra has other nonrigid bricks.

Take the affine triangle 1→2→3 with the additional arrow 1→3. Let Hⱼ be binary forms of degree j in x,y, with H₋₁=0. In the order (first arrow, second arrow, direct arrow) put

    Bₘ = (Hₘ₋₁,Hₘ,Hₘ ; x,1,y)               for m≥0,
    Uₘ = (Hₘ₋₁,Hₘ₋₁,Hₘ ; 1,x,y)             for m≥1,
    R  = (k,0,k ; 0,0,1).

The two maps from Hₘ₋₁ to Hₘ are multiplication by x and multiplication by y. Take n≥1 and θ=(3(n+1),1,−3n−1). Both the simple S₂ and R have slope 1; R is stable since its only nonzero proper submodule is S₃. The complete longest branch is given by the two nonsplit sequences for m=n,n−1,…,1,

    0 → Uₘ → Bₘ → S₂ → 0,
    0 → Bₘ₋₁ → Uₘ → R → 0.

The remaining nonsimple nodes R and B₀ are thin two-vertex modules and each has a unique proper nonzero submodule.

We verify uniqueness under the single propagated slope at every step. A submodule of Bₘ has spaces (X,W,Y) where xX ⊂ W ⊂ Y and yX ⊂ Y. Write a,w,d for the three dimensions. A nonempty proper projected Kronecker submodule (X,Y) satisfies m d−(m+1)a≥1. Indeed for 0<a<m, the span xX+yX has dimension at least a+1 by taking leading monomials in a row-echelon basis, and a=m implies Y=Hₘ. The case a=0 is direct. The centered weight of Bₘ has the form ((m+1)t,s,−mt−s) with s=1−μ(Bₘ)>0, t=(3(n+1)−μ(Bₘ))/(m+1). Put L=n−m, so μ(Bₘ)=−3L/(3m+2). Then

    (m+1)(t−s) = 2(m+1)+3L−3mL/(3m+2) > 0.

The submodule deficit is t(md−(m+1)a)+s(d−w), at least t for a nonempty proper projection. A full projection gives the unique proper submodule W=xHₘ₋₁, of deficit s. The zero projection gives the zero submodule. This gives the first cut and proves stability of Bₘ at the centered θ.

In Uₘ a submodule is (X,W,Y) with X ⊂ W and xW+yX ⊂ Y, so a≤w≤d. Put s=1−μ(Uₘ)>0 and t=(3n+1+μ(Uₘ))/m, where μ(Uₘ)=−(3L+1)/(3m+1). The centered weight has first two entries summing to (m+1)t and third entry −mt. This time

    m(t−s) = 2m+1+3L−(m+1)(3L+1)/(3m+1) > 0.

For any nonzero proper submodule a≤m−1 and j=d−a≥1, again by the two multiplications, including a=0. Its deficit is t(mj−a)−s(w−a) ≥ (mt−s)j−ta ≥ t−s. Equality forces j=1, a=m−1, w=d=m. Thus W=Hₘ₋₁, Y=xHₘ₋₁ and X=xHₘ₋₂; the last equality follows from yX ⊂ xHₘ₋₁. This is exactly Bₘ₋₁ after dividing by x in the first and third spaces. The direct arrow on the quotient is an isomorphism, giving R. This proves the second cut and stability.

All modules Bₘ,Uₘ have scalar endomorphisms by their two binary-form multiplications (equivalently by the stability just proved). Their Euler squares are one, as are those of R, B₀ and the simples. Thus all nodes are rigid. S₂ and Uₘ are mutually Hom-orthogonal because Uₘ is generated at vertex 2 by the first arrow and its second arrow is injective. R and Bₘ₋₁ are mutually Hom-orthogonal by injectivity of the first arrow and surjectivity of the second arrow of Bₘ₋₁. The ordered Euler pairings are ⟨S₂,Uₘ⟩=⟨R,Bₘ₋₁⟩=−1, giving Ext¹ of dimension one in the indicated directions.

The missing rigidity can already be seen by regrouping two consecutive factors. The exact category Filt(R,S₂) identifies, by the invertible direct arrow, with nilpotent representations of the oriented two-cycle. The two nonsplit length-two extensions of its simples in opposite orders are bricks of ambient vector (1,1,1) and Euler square zero; each has a selfextension. No selfextension of a node in the selected full tree detects these two modules. Taking the entire family of E-finite torsion conditions, or checking other stabilizing weights, therefore carries information absent from one complete tree. [Single-cut affine-triangle construction](2026-11-27-222404-maximum-weight-cuts-of-large-kronecker-bricks.md)

## Arbitrary branching shape with every ambient brick rigid

Every finite *ordered* full binary tree with N leaves occurs, with the indicated order of the interval halves, as the unique optimizing tree of the sincere thin module on linearly oriented Dynkin A_N, up to using the suffix as submodule and the prefix as quotient. Order the leaves as positions 1,…,N, each subtree consisting of an interval (a,b]. Draw rational heights F(0)=F(N)=0. When a designated split at t of (a,b] is reached, put F(t) equal to the height of the chord from a to b at t plus a positive number ε, chosen strictly larger than all earlier levels' ε. Iterate down the tree. Set θᵢ=F(i)−F(i−1) and clear denominators.

At any node the submodule intervals are exactly the proper suffixes (j,b]. The deficit of this suffix in its centered weight is the height of F(j) above the chord from a to b at j. Subdividing a chord by a new point of positive excess leaves all subsequent chords above the original. Hence the designated t has excess ε, whereas each deeper breakpoint has excess at least its own, strictly larger ε. Thus the interval brick is stable and the chosen split is its unique maximizer. The endpoints of each cut have disjoint support and one joining arrow, so they are orthogonal and their ordered Ext¹ has dimension one. Every ambient indecomposable is rigid.

One can require any prescribed count of pairwise distinct large nodes of a balanced tree to share a literal slope. At one level with enough independent parent intervals, prescribe for each the slope of its prefix child to equal a single common large integer M. This sets ε=(t−a)(M−μ(parent)). Choosing M after the earlier heights makes every such ε larger than the previous ones, and still deeper ε can be chosen larger again. The chosen children can have arbitrary lower length bounds by starting with enough leaves. The number of simple classes in this example grows with the tree.

In rank n an equal-slope set of *pairwise nonisomorphic* stable bricks in E-finite type has size ≤n−1 whenever θ−μ length is nonzero: it is a semibrick, its dimension vectors are independent, and they lie on that hyperplane. This is sharp even in a single decomposition without any selfextensions. On Aₙ use θ₁=n−1, θ₂=⋯=θₙ=−1 for the sincere interval. At every remaining prefix the terminal simple is its unique maximizing suffix. Thus the n−1 different simples S₂,…,Sₙ of the same slope all occur. The examples leave open whether the branching order can tend to infinity in *one fixed* algebra in which every brick is rigid.

## A bound when the side factors form a semibrick with serial extension closure

Suppose now that *all* bricks of A are ordinarily rigid. This implies E-finiteness: a positive-dimensional stable family has nonrigid points, since a rigid module has open orbit in its fixed-vector scheme. For any semibrick S with s members, its extension closure W is equivalent to a finite-dimensional module category by the wide-finiteness theorem for E-finite A. Each simple of W is rigid. There is at most one arrow in each direction between two distinct simples of W, since two independent extension classes for orthogonal bricks X,Y would give a projective line of nonisomorphic brick middle terms. Here Hom(Y,X)=Hom(X,Y)=0 forces the indicated X-submodule to be fixed under isomorphisms of such extensions and each middle endomorphism to be scalar. Rigidity in A implies rigidity in W by injectivity of Ext¹ under an exact full embedding. [Wide subcategories under E-finiteness](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md)

Suppose W is Nakayama, equivalently each connected component of its ordinary quiver is a directed path or an oriented cycle (isolated vertices included). This is automatic for s≤2, by the preceding arrow bounds. A path component with t vertices has Loewy length at most t. A cycle component with t vertices has Loewy length at most 2t−1: otherwise an indecomposable projective has a uniserial quotient Z of length 2t. Its top and bottom blocks of length t have the same ordered simple factors and are isomorphic, because on an oriented cycle each uniserial module is the corresponding quotient of its projective cover. This block is a brick, since its simple factors are distinct and its top occurs nowhere in a proper submodule. The resulting selfextension of the block is nonsplit since Z is indecomposable, a contradiction. The Loewy bound is attained on the cyclic Nakayama algebra truncated at 2t−1 for t≥2. Its bricks have length at most t: any longer uniserial module has a nonzero proper endomorphism by shifting t steps. At lengths u<t, the top of the first syzygy is absent from the brick; at u=t that top occurs only at its own top, and the syzygy has length t−1. Both observations give rigidity. The t=1 rigid component is semisimple.

In particular every maximizing spine adjoining members of S has at most s(2s−1) steps, independent of A, the lengths of the individual S-members, the starting brick and the chosen orientations. To see this, use the elementary sandwich L⊂N⊂B at the terminal brick, with N/L equal to the starting core and L and T=B/N filtered by the attached side factors. Immediately after the last occurrence of an attached C, both Hom(C,−) and Hom(−,C) at that middle brick have dimension at most one, and subsequent attachments cannot increase them by orthogonality. Thus the relative socle of L and the relative top of T in W are multiplicity-free, including unseen simples which have multiplicity zero. These two lists of simples are disjoint: a shared simple would give a nonzero nonscalar endomorphism B→T→C→L→B. Consequently L embeds in a sum of intrinsic indecomposable injectives and T is a quotient of a sum of intrinsic indecomposable projectives, using at most s summands in total. Each such summand has W-length at most 2s−1. Finally the number of attachments is exactly the sum of the W-lengths of L and T. Thus a two-element semibrick permits at most six consecutive steps and a singleton at most one. The affine triangle above violates the two-member bound because the two length-two regular bricks off its selected tree are nonrigid. [Construction of the sandwich](2026-11-27-225347-bounded-leaves-and-branching-in-unique-extension-trees.md)
