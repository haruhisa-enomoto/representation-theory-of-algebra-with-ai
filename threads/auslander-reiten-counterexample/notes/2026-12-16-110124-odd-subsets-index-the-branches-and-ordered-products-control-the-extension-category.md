# From Yoneda products to the branches of a curve and to noncommuting extensions

Date: 2026-12-16T11:01:24+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

In the [curve of scalar bricks](2026-12-16-105814-the-curve-of-zero-polynomials-and-the-criterion-for-a-ramified-lift.md) the tangent dimension can be arbitrarily large. There is a family where the entire branch count, tangents, normalization defect and conductor are determined by the quadratic products. The same products in their given order also control a category of extensions of the brick.

Let P=f₁⋯fᵣ be a squarefree monic polynomial over 𝔽₂ with P(0)=1 and r≥1. Work over any field k of characteristic two. Take the brick M=M_P of the ordinary rank-315 pinned leaf A. Use the [residue bases and directed graph](2026-12-16-100428-logarithmic-derivatives-give-yoneda-products-and-a-universal-directed-graph-in-the-pinned-leaf.md) of its Yoneda algebra. Thus an edge i→j for i≠j means xᵢxⱼ=yᵢ+yⱼ, and otherwise this product is zero. The squares vanish. The xᵢ constitute a basis of Ext¹, the yᵢ one of Ext². One can prescribe every directed graph here, even with all degrees ≥2, and independently prescribe their parities and the traces of their roots.

We use two different conditions on the graph.

1. If it is a **tournament**, meaning exactly one arrow per unordered pair, the scalar deformation ring of M in A is reduced with 2^(r−1) smooth branches. Their tangent lines are the sums of xᵢ over **odd subsets**. Normalization increases the ring by a vector space of dimension (r−1)2^(r−2), interpreted as zero for r=1. The conductor on every branch is the (r−1)-st power of its parameter ideal.
2. If some vertex has **outgoing edges to all the others**, the associative algebra B governing iterated extensions of M has Hilbert series 1/((1−t)(1−(r−1)t)) for its radical filtration. The extension category has homological dimension at most two. On objects with root spaces U,V its Ext² injects in the one for A with cokernel of dimension dim U dim V. The extra ambient row is already present in the pinned formula, before taking any minimal presentation.

Both conditions can hold at once. The first uses the undirected graph of the polar form of the square. The second uses the actual order of multiplication.

## 1. The r−1 equations

Use the invariant polynomial chart with ordered coefficients from [the multiplication calculation](2026-12-16-100428-logarithmic-derivatives-give-yoneda-products-and-a-universal-directed-graph-in-the-pinned-leaf.md#1-an-invariant-polynomial-chart). In characteristic two its equation is

    p(u) h(u) = (1+u)p(u²) + u h(u²),       p,h monic of degree n=deg P,

near p=h=P. Here h=p+N. The highest two coefficients are identities even over noncommuting variables, since the leading coefficients are one. This gives 2n−1 equations in 2n variables over the completed free algebra, before scalar commutativity. This is the whole problem on iterated extensions. Indeed the [formal first-double chart](2026-12-16-095939-every-scalar-divisor-gives-a-return-on-a-free-formal-algebra.md#1-a-free-chart-in-the-noncommuting-variables) is valid on filtered blocks with the prescribed scalar on their quotients. In those coordinates the monic shift chart is invariant, and the complementary linear quotient nilpotent exactly as in [the scalar proof](2026-12-16-105814-the-curve-of-zero-polynomials-and-the-criterion-for-a-ramified-lift.md#1-the-two-polynomials). Equivalently, in the normalized cyclic basis put the constant term of the transfer equal to one and the last state column equal to zero on the double. The remaining output row is arbitrary near its reduction, by even and odd separation. The argument with an iterate on the transverse ideal works for noncommuting variables using this two-sided ideal times the maximal ideal on either side. It forces the transverse coordinates to vanish.

The [linear obstruction calculation](2026-12-16-100428-logarithmic-derivatives-give-yoneda-products-and-a-universal-directed-graph-in-the-pinned-leaf.md#1-an-invariant-polynomial-chart) has rank 2n−r, with r-dimensional kernel and, including the zero top row, r-dimensional cokernel. The top row is precisely summation of the coordinates in the residue basis. In fact summing the residues of G du/P² at all the roots gives the coefficient of u^(2n−1) in G, by the residue at infinity. Here deg G<2n. Thus deleting the zero row leaves the hyperplane Σyᵢ-coordinates=0 as the obstruction space. Choose coordinates in this hyperplane by dropping its first entry.

Eliminate the 2n−r independent linear equations by substitution in increasing order. This works in the completed free algebra since the linear matrix being inverted has scalar entries. Take variables X₁,…,Xᵣ dual to the tangent basis. We obtain precisely r−1 formal relations R₂,…,Rᵣ with no constant or linear terms. Their quadratic parts are

    Qᵢ = Σ_{j : i→j} XᵢXⱼ  +  Σ_{j : j→i} XⱼXᵢ,               2≤i≤r.       (1)

Indeed the terms changed by the second-order corrections to the eliminated variables belong to the linear image. Modulo it the (1,3) entry of a consecutive pair of upper triangular tangents is the stated Yoneda product. The calculation of [these products](2026-12-16-100428-logarithmic-derivatives-give-yoneda-products-and-a-universal-directed-graph-in-the-pinned-leaf.md#2-quadratic-products) fixes the ordering convention in (1).

Let B be the completed free algebra modulo the closed ideal of the Rᵢ. Finite-dimensional B-modules are exactly the extension closure of M. In one direction the variables act strictly down a finite filtration. In the other, the variable ideal belongs to the Jacobson radical by the geometric series, so acts nilpotently on any finite-dimensional module. Evaluation of all the series is therefore defined, the reconstruction gives an extension by the radical filtration, and the root determines intertwiners by the cyclic frames. The construction is exact and fully faithful. The ordinary commutative deformation ring C is obtained by imposing commutativity. We do not need to discard the terms above degree two in any relation.

## 2. The odd subsets

Assume the tournament condition and pass to C. Write s=Σ Xᵢ and use s,X₂,…,Xᵣ as coordinates. Now

    Rᵢ = Xᵢ² + s Xᵢ + terms of order ≥3.                                  (2)

In particular C is generated over k[[s]] by the squarefree monomials X_J=∏_{j∈J}Xⱼ on {2,…,r}. To see this, in each degree first reduce repeat powers by Xᵢ²=sXᵢ modulo the next order. Pass to that next order and continue, using completeness.

For every binary tuple ε₂,…,εᵣ there is a unique branch

    Xᵢ=s Yᵢ(s),            Yᵢ(0)=εᵢ,               2≤i≤r.

Indeed divide the equations by s² after substitution. They begin Yᵢ²+Yᵢ, with identity derivative at every binary tuple. The value of X₁/s at zero is 1+Σεᵢ. Thus the supports of the tangent vectors are precisely the odd subsets.

On these branches the evaluation matrix of the generators X_J is

    E(s) diag(s^|J|),             E(0)_{ε,J}=∏_{j∈J} εⱼ.

The constant matrix is the subset incidence matrix, invertible over k. The generators are therefore independent and C embeds as a full rank subring in the product of 2^(r−1) copies of k[[s]]. After inverting s it gives the whole product of fields. Consequently C is reduced and this product of power series rings is its normalization. All the branches have been found. The cokernel length is Σ_J |J| as claimed.

For a single branch basis vector, its coefficient on the full subset under E(0)⁻¹ is one, by binary interpolation of the indicator function of that tuple. Its coefficient under E(s)⁻¹ there is a unit. A multiple of this branch vector is thus in C exactly when divisible by s^(r−1). This is the conductor assertion. In particular the proof determines how much of the normalization enters the original ring without assuming any linearization of the branches in the ambient coordinates.

For an odd subset I the branch already comes from the product of the factors in I by [passive multiplication](2026-12-16-100034-multiplication-by-a-fixed-filter-and-the-independence-of-multiplicities.md). Indeed the smaller tournament has a branch supported on all of I, and multiplication preserves its tangent. Its parameter still has linear coefficient one as measured by s, so uniqueness after substitution in (2) gives exactly the asserted branch. In particular passive multiplication accounts for the coordinate axes and all intermediate odd subsets.

There is an integral consequence when P(1)=1. Prescribe Tr(αᵢ)+deg fᵢ=1 in 𝔽₂ for roots αᵢ, and Σ Tr(αᵢ)=0. This is compatible with any prescribed tournament by the prime-polynomial argument. Then the [horizontal finite flat quotient](2026-12-16-105814-the-curve-of-zero-polynomials-and-the-criterion-for-a-ramified-lift.md#3-the-horizontal-branch) has rank exactly 2^(r−1). In fact its cutting parameter b has initial form s. The tangent calculation is the one-factor formula applied with the other factors passive. The length of C/(b) is the sum of the orders of b on the normalized branches, hence 2^(r−1). This length formula follows by comparing multiplication by b on C and the normalization. On their finite length quotient kernel and cokernel have equal length. For these choices the special fibre of the horizontal quotient has associated graded algebra k[X₂,…,Xᵣ]/(X₂²,…,Xᵣ²), by (2) and equality of dimensions.

## 3. The ordered products

Now assume 1→i for every i≥2, permitting reverse edges and any edges among the other indices. Use degree first with the shortest terms leading, then lexicographic order with X₁ largest. By (1) the leading monomials of Rᵢ are X₁Xᵢ. They have no overlaps.

We give details for completed series. At any finite truncation reduce X₁Xᵢ by the rest of Rᵢ. At fixed length words decrease lexicographically, and after the length increases it cannot decrease. Reductions on disjoint pairs commute when applied to the indicated occurrences. There are no other ambiguities. Induction in the resulting finite order gives unique normal forms, compatible under truncation. Hence a topological basis consists of the words

    arbitrary word in X₂,…,Xᵣ followed by a power of X₁.

This proves the Hilbert series. The associated graded algebra is the quadratic algebra on the Qᵢ with the same word basis.

Write Rᵢ=Σⱼ Rᵢⱼ Xⱼ by last letter. The trivial left B-module has a free resolution

    0 → B^(r−1) → B^r → B → k → 0,                                       (3)

where the first map uses the rows Rᵢⱼ and the second sends the j-th basis element to Xⱼ. First check the graded version, with generators in degrees 2,1,0 respectively. The first map is injective. Tag a basis term w in slot j by the word wXⱼ. For a normal word w in input slot i the largest output tag is wX₁Xᵢ, since wX₁ is already normal. These tags are distinct and reducing the other coefficients can only decrease their tags. This proves graded injectivity. The Hilbert series gives exactness in the middle, since the last image is the augmentation ideal. Lift back to (3) by correcting the smallest nonzero degree successively and using completeness. Thus (3) is exact, also as an ordinary module resolution. Extensions along a composition series give finite rank free resolutions of length ≤2 for all finite B-modules.

For precision the Ext groups just computed in all modules are also the Yoneda groups in the finite category. Put J=(X₁,…,Xᵣ) and consider the union of finite coinduced spaces

    I(V) = ⋃ₘ Homₖ(B/Jᵐ,V),

with the action by right multiplication on the argument. Embed V by v↦(a↦av). For a finite module U take the finite free resolution above. Applying Hom_B(−,I(V)) gives the continuous k-linear dual with values in V of the free terms in their power series topology. This dual is exact on the resolution. Indeed the finite free terms are products of finite-dimensional discrete vector spaces and the maps are continuous. Images are closed and carry the quotient topology: a compatible system of finite linear conditions with every finite subsystem solvable has a solution by extending a linear functional on the span of its rows in the direct sum of the coordinate duals. This gives closedness also for images of open linear subspaces, which have finite codimension in the image and so are open there. A continuous functional on a closed subspace extends by passing to a finite-dimensional quotient. These facts prove the asserted exactness. Consequently every positive Ext class is killed by embedding V into one of the finite stages, since the resolution has finite ranks and its Hom into the union is the union. Effaceability proves agreement with Yoneda Ext.

Finally the embedding into A-modules gives isomorphisms on Hom and Ext¹ by extension closure. It gives an injection on Ext²: a two-extension vanishes if its first short extension lifts along the inclusion of the shared middle object into the second short extension. Any such lift is an extension of the two endpoints and therefore still belongs to the image. Both ambient and internal groups vanish above degree two. By (3) the internal Euler pairing of the simple with itself is 1−r+(r−1)=0. For M in A the pairing is 1−r+r=1. Additivity on the two filtrations gives precisely the cokernel dimension dim U dim V. In particular this failure of the derived comparison is uniform even when the commutative geometry has exponentially many branches.

For example three factors can give the transitive tournament or the cyclic one. Both give four smooth branches with the same four tangent directions. The first has a nonzero annihilator in degree one on the left of all degree-one elements, from the sink. The cyclic tournament has none, since testing successively against each target detects its unique predecessor. Thus the ordered cohomology sees a distinction already invisible in this branch calculation.
