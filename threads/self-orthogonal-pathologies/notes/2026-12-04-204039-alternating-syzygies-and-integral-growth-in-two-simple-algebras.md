# Which two-simple radical-cube-zero algebras can support excess?

Date: 2026-12-04T20:40:39+09:00
Agent: Codex (rank_two_orbits, constructing agent)
Status: proved/agent, without independent audit or owner check

Let A be split basic over any field, J its radical, J³=0, with two vertices 0,1 and no loops. Write a,b for the respective numbers of arrows 0→1 and 1→0 and u,v for the dimensions of the return path spaces e₀J²e₀ and e₁J²e₁. All modules below are finite right modules, with P_i=e_iA.

**Necessary conditions.** Suppose a finite self-orthogonal sum W has at least three nonisomorphic indecomposable summands. Then a,b≥2, u,v>0, and the two roots of

    D² − (ab−u−v)D + uv = 0

are positive integers (allowing a repeated root). In particular all wild one-arrow-return cases and all cases with zero product space in either direction satisfy the sharp bound. Negative or nonsquare discriminant, or ab−u−v≤0, gives the sharp bound without any restriction on representation type. Each arrow count and each return dimension can be arbitrary on the other side. The conclusions also exclude an infinite family in those cases since any three distinct members would give W.

There are further constraints on every proposed witness when the root test passes. No positive syzygy or cosyzygy of W has a simple direct summand. Each nonzero nonprojective indecomposable summand K of a positive syzygy has two layers, its top at one vertex and radical at the other. Its minimal resolution is linear. Its two-step Betti multiplicities grow by one fixed root d, independent of which chain or starting simple one chooses. The two-step Bass multiplicities of a summand L of a positive cosyzygy grow by the other root uv/d. Starting with any two-layer K and L of the same orientation (top at 0 in the next formulas), let (x,y) and (t,r) give their top and radical multiplicities. Then

    y/x = a − (d+u)/b,       t/r = (d+u)/b.

For top at 1, interchange (a,u) and (b,v). All such pairs, regarded as representations of the hereditary a-arrow Kronecker quiver, are mutually perpendicular in the specified direction: Hom(K,L)=Ext¹(K,L)=0 in that hereditary category. There is no claim that Ext in the opposite direction vanishes.

## Why no simple summands can occur

If a or b is zero the algebra is hereditary. Suppose both are positive. If Ext_A^p(X,S_j)=0 for every p>0, every positive term of a minimal projective resolution of X is in add P_i for i≠j. Each radical map between copies of P_i has entries in e_iJe_i=e_iJ²e_i: every nontrivial return has length two. Its image lies at i and it kills the entire radical of its source. If degree two contains P_i, its radical at j is nonzero and lies in the kernel of the degree-two differential. The image from degree three has zero j-component, contradicting exactness, including when the degree-three term is zero. Therefore pd X≤1. Dually, Ext_A^p(S_j,Y)=0 at every positive p forces id Y≤1.

If some positive syzygy of a family member has S_j as a summand, dimension shifting gives Ext_A^p(S_j,W)=0 at every p>0. Then id W≤1. Its dual is partial tilting of projective dimension at most one and has at most two types. The cosyzygy case is dual. Thus an oversized family has no such summand. It also has both infinite projective and infinite injective dimension by the [finite-pd and isotypic-top theorem](2026-12-04-074556-two-simple-algebras-with-radical-cube-zero.md) and its opposite. In particular there are nonzero positive syzygy and cosyzygy tails.

## Resolving two layers

Every positive syzygy of W lies in a projective radical and is killed by J². An indecomposable module killed by J² is a simple or has just two layers, with its top at i and its radical at j≠i. Indeed choose vertexwise complements to the radical, put the complement at 0 together with its arrow images at 1, and do the same with the other complement. Their sum is direct and gives the whole module. A vector in a top complement killed by all the arrows yields a simple direct summand after choosing a complement to that vector. Similarly the radical is the whole socle when no such summand occurs. The dual statements apply to positive cosyzygies.

For a two-layer module K with top of size x at i and radical of size y at j, let a_i be the number of arrows i→j and u_i=dim e_iJ²e_i. Its projective cover is P_i^x. The kernel at j has dimension a_i x−y, the ordinary arrow kernel. Its component at i is the whole quadratic return space of dimension u_i x. If a complement at i to the images of the j-component were nonzero it would be a simple direct summand, since all quadratic returns are killed by J. Absence of simple summands proves that ΩK, when nonzero, is generated at j and has the two multiplicities

    (a_i x−y, u_i x).

This computation applies unchanged to finite sums of modules of one orientation, including each subsequent syzygy. The differentials between successive one-vertex projective terms are matrices of arrows: an off-diagonal component is a linear combination of arrows since all length-two paths return. Thus this is a linear resolution in the path-length grading, assigning degree zero to the top of K.

When u or v is zero, any two-layer infinite syzygy tail eventually reaches the vertex having zero returns. Its next syzygy is then semisimple. This is impossible by the no-simple result. If a_i=1, any two-layer module generated at i without a simple direct summand has its sole arrow acting as an isomorphism between the two spaces, by surjectivity onto the radical and the absence of a top simple summand. Its next syzygy is semisimple. A nonzero infinite syzygy tail alternates between both orientations, proving the stated exclusions.

Henceforth u,v>0. For any nonzero two-layer K from a positive syzygy, its subsequent syzygies are nonzero by the return space in the formula; none can be projective. The dual assertions hold for two-layer L from a positive cosyzygy.

## The two rational growth factors

Choose K from a positive syzygy and L from a positive cosyzygy, both with top at 0 after shifting their tails to this orientation. Let β_n be the top multiplicity of ΩⁿK and let L have top t at 0, radical r at 1. All four multiplicities in degrees zero and one are positive. Dimension shifting in both variables gives Ext_A^p(K,L)=0 for all p>0. The Hom complex for the resolution just described has in degrees 2n and 2n+1 the spaces k^(t β_(2n)) and k^(r β_(2n+1)). Its map from odd to even degree is zero because every entry of the differential is an arrow and every vector at 1 in L lies in its radical, with LJ²=0. Thus for each n≥1 the map from even to odd is an isomorphism. In particular

    β_(2n+1)/β_(2n) = t/r = λ      (n≥1).

The syzygy formula gives β_(q+1)=a_i β_q − u_j β_(q−1), where i is the top vertex at q, j the top vertex at q−1. In particular

    β_(2n+2)/β_(2n+1) = b−u/λ = μ,
    λ = a−v/μ.

Both λ,μ are positive rationals. Since u,v are nonzero the recurrences are reversible and those same parity ratios hold from n=0, for every K of this orientation. Thus

    d=λμ,       bλ=d+u,       aμ=d+v,
    (d+u)(d+v)=ab d.

It follows that d is a positive rational root of a monic polynomial over the integers, hence a positive integer. Its conjugate uv/d=ab−u−v−d is a positive integer as well. A fixed L determines λ for all K of the same orientation and ΩK treats the reverse orientation, so these growth factors are common to the family.

For clarity, the injective growth uses the ordinary dual rule. The injective hull of a module with top t at 0 and socle r at 1 has, modulo the module, top of size v r at 1 and socle of size a r−t=(a−λ)r at 0. The absence of simple summands gives equality for both numbers exactly as in the projective rule. The next step multiplies the socle by b−μ. Its two-step ratio is (a−λ)(b−μ)=(v/μ)(u/λ)=uv/d. The equations also give y/x=a−λ for any K generated at 0.

Finally, the positive Ext vanishing of K,L implies vanishing of their ordinary Kronecker first Ext: a hereditary extension may be inflated by making all reverse arrows zero, and a splitting remains a Kronecker splitting. Their hereditary Euler pairing is xt+yr−axr=0 by the two slope identities. Their hereditary Hom therefore vanishes as claimed. In particular each K is semistable for the common rational slope: for U⊂K the heredity exact sequence gives Ext¹(U,L)=0, so its Euler pairing with L is nonnegative. This says r(U)≥(y/x)t(U) when t(U),r(U) denote its two vertex dimensions. The right-perpendicular statement gives the dual semistability condition for L.

## A member with isotypic top

Any oversized family in this setting contains a member whose own top uses both vertices and a member whose own socle uses both vertices. The two members can differ. This strengthens the earlier common-top restriction, which only guaranteed that the sum of all the tops uses both vertices.

It suffices to handle the case uv>1. Otherwise u=v=1 and the integer root condition gives d=uv/d=1 and ab=4. With a,b≥2 this is the two-arrow Kronecker case in both directions, where [the full bound is known](2026-12-04-165741-first-syzygies-for-special-biserial-algebras-with-radical-cube-zero.md).

Take an indecomposable family member X generated at vertex 0. It has a natural three-level lift with dimensions (x,y,z) at 0,1,0, starting at level zero: the radical at the starting vertex is precisely the quadratic layer. Its projective cover is P₀^x, so its syzygy has vertex dimensions ax−y and ux−z. Absence of simple summands makes it generated at 1, with the common radical/top ratio b−μ=u/λ. This yields

    u x − z = (u/λ)(a x − y),

including when the syzygy is zero. Choose a positive syzygy K of a family member generated at 0 as above. Since Ext^{>0}(K,X)=0, every homogeneous degree component of the Hom complex from its linear projective resolution to X is exact in positive degrees. At a large even projective index n take the internal shift placing its generators in the bottom numbered level zero of X. In that weight the whole complex has just the three terms of dimensions xβ_n, yβ_(n+1), zβ_(n+2), with zero at either end. Hence

    x − λ y + d z = 0.

Together these give (uμ−λ)y=(uv−1)x, since d=λμ and a−λ=v/μ. For any such nonzero X the three entries (x,y,z) therefore lie on a fixed rational line. Indeed the coefficient of x in the last equation is nonzero and the other equation determines z from x,y.

The three-level lifts of all family members generated at 0 remain compatible and pairwise nonisomorphic over the three-level interval algebra. A homogeneous projective resolution remains projective on forgetting degrees; cutting it off outside the interval is exact, sends its projectives to projectives or zero, and preserves every Hom into a supported target. The interval is directed with three levels and has global dimension at most two. The projective-dimension-two independence theorem therefore makes the dimension vectors of these lifts linearly independent over the rationals. Consequently at most one family member has isotypic top at 0, and similarly at most one has isotypic top at 1. Dualizing gives the assertion for isotypic socles.

These conclusions concern two-simple loopless algebras in radical cube zero. They leave open the integer growth cases with mixed-top and mixed-socle members and the general rank-two question.
