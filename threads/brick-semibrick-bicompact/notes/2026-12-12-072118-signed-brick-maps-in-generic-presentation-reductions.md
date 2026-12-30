# Signed bricks and maps at the successive rank reductions of a presentation

Date: 2026-12-12T07:21:18+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Let A be basic and E-finite over an algebraically closed field. Write U(g) for the two-term presilting complex at an integral projective weight g. We use the convention that a stable module has negative weight on its nonzero proper submodules. The [evaluation identity](2026-12-07-013612-bilateral-mediant-descent-covers-every-rational-plane-in-every-rank.md) gives

    h_X(g) = max_{L≤X} g[L] = dim Hom(U(g),X),
    h_X(g) − g[X] = dim Hom(U(g),X[1]).

Homs involving complexes are derived. Write e_i for the ith coordinate vector.

## A basis with dual signed modules

Let G be an integral unimodular basis of projective classes, with columns g_i. Suppose T_i are modules B_i or shifts B_i[1] of modules with

    dim Hom(U(g_k),T_i[p]) = δ_ki δ_p0.                             (1)

Write d_i=[T_i] for the signed class, the ith column of G^(-t). For m≥0 integral, put F_m=Hom(U(Gm),−). Subadditivity of both support functions above shows that the same Hom spaces at Gm vanish off p=0 and that dim F_m(T_i)=m_i. In particular every summand of U(Gm) has its class in the G cone, by pairing with the T_i. Also B_i is stable on the open facet m_i=0, all other m_k>0. Indeed a subobject of weight zero there has weight zero on each other column and its class would have to be a multiple of the primitive vector [B_i].

**Faithfulness.** For every strictly positive integral m the functor F_m is faithful on add(⊕T_i). In particular at m=1 (all entries one), the endomorphism algebra of the sum is the incidence algebra of a partial order. A nonzero morphism T_j→T_i with j≠i requires d_j−d_i nonnegative and nonzero. Its fibre, the cone shifted by −1, is an ordinary brick. It is stable at weights with m_i=m_j positive and strictly smaller than all other coordinates.

Here is the proof. If T_j=X is positive and T_i=Y[1] negative, Hom(X,Y)=0 by the strict numerical torsion pair at an interior point, since X has strictly positive quotients and Y strictly negative submodules. Thus all negative degree Homs vanish, and there are no degree zero maps from a negative to a positive. To see the strict signs, every quotient of X has nonnegative weight at every column, and its weights cannot all vanish unless it is zero. Use the dual argument for Y.

For any map f:T_j→T_i, let r_f(m) be the rank of F_m(f). It is a nonnegative concave homogeneous piecewise linear function with integral pieces. For two ordinary modules,

    r_f(m)=m_j−h_{ker f}(Gm).

For two shifted modules use the ordinary cokernel C of the unshifted map, giving

    r_f(m)=m_i−(h_C(Gm)−Gm[C]).

This follows by applying Hom from U(Gm) first to the image-quotient sequence and then to the kernel-image sequence, using vanishing in degree two. For a map X→Y[1] use the middle module Z of the extension, giving r_f(m)=m_j−h_Z(Gm). The formulas extend from integers to real m≥0. Each is a minimum of integral linear forms, all with nonnegative coefficients.

For nonzero f the rank is positive at some interior integral m. Indeed the cone contains an interior point of a full silting chamber, since any rational interior point has a silting completion and one can perturb into its interior. Scale an integral point there. Both objects are in its silting heart by the Hom vanishings, so F_m detects f by the projective generator of that heart. Hence no defining form for r_f is zero and r_f(m)≥min_k m_k. This proves faithfulness. At m=1 choose bases in the one-dimensional spaces. All existing matrix units occur in the image, all their composable products are nonzero, and a pair of opposite units would yield isomorphic objects contrary to the independent classes.

For two ordinary modules f is surjective. At m_i=1 with all other m_k positive we have r_f(m)=1. The cokernel C has Hom(U(Gm),C[1])=0 as a quotient of B_i, and every map from U(Gm) to C lifts to B_i since im f is a quotient of B_j. Thus Gm[C]=0 on a spanning set, proving C=0. Dually between shifted modules the unshifted map is injective. Explicitly its kernel K and the image are submodules of modules with h=0. Hom(U(Gm),K[1]) injects into Hom(U(Gm),B_j[1]) with image the kernel of F_m(f), which vanishes for all positive integral m with m_j=1. In all cases the fibre Z is an ordinary module with

    [Z]=d_j−d_i,   h_Z(Gm)=m_j−r_f(m).                             (2)

It is semistable wherever m_i=m_j≤min_{k≠i,j}m_k by the rank bound. At a point with both inequalities strict against all other coordinates, stability follows by the same basis argument as for a facet, on the hyperplane m_i=m_j. At G1 there is a further constraint. For any nonzero proper submodule L of weight zero there, choose a nonnegative integral linear form a attaining r_f(1)=1. All such forms are coordinate forms. The possible forms attaining the minimum include m_i and m_j, since both can be added to the minimum. At 1 the supporting slopes of h_Z are the convex hull of e_j−e_l over the attaining indices l. Therefore G^t[L] is one of these vectors, by integrality. The indices i,j would give the entire module or zero. An additional attaining index can occur when a morphism factors through an intermediate T_l, in which case stability can fail.

## When one comparison cuts the whole cone

For f as above the following conditions are equivalent.

* The rank at e_i+e_j is one.
* r_f(m)=min(m_i,m_j) throughout the cone.
* The fibre Z is semistable on all of m_i=m_j.

Indeed the first condition means every form in the minimum contains at least one of m_i,m_j. The rest follows from (2). In this case both children, obtained by subdividing the coordinate pair at e_i+e_j, again satisfy (1). For m_j≥m_i replace g_i by g_i+g_j and T_j by Z. For m_i≥m_j replace g_j by g_i+g_j and T_i by Z[1]. These statements use (2) on the new columns. The signed modules generate the same thick subcategory before and after either step, by the triangle.

We now show that every top arrow in the [generic maximal-rank reductions](2026-11-27-054913-generic-matrix-reduction-scalar-loops-and-quadratic-corner-growth.md) starting at a full sign orthant gives exactly such a comparison. In particular an infinite branch would be an infinite sequence of actual triangles of signed bricks, with no arbitrary scalar or isoclass choices once the two indices are specified. Keep both labels after every pivot, restricting to one closed half-cone. Ineffective-ideal pruning does not affect the assertion.

Initially (1) holds for the original simples with their signs. Suppose the current chart satisfies (1) and the unremovable top coefficient is an arrow i→j on the multiplicity spaces. By the [oriented wall argument](2026-12-07-003512-wall-bricks-and-subquotient-dimensions-in-returning-matrix-reductions.md), d_j−d_i is positive. We first justify the slightly stronger assertion that a **single** brick W of that class is semistable on the entire equality cone. Choose a balanced positive integral multiplicity m for which W of this class is stable, using the facet constructed in that argument.

On the current normalized affine parameter space at m, consider the determinant of evaluation of the lifted presentation on W. It is nonzero on the open orbit by semistability. Under the coefficient unit group its character is det_j / det_i on the multiplicity groups, just like the determinant of the projected arrow. Indeed a new differential p d q⁻¹ acts by precomposition with p at the input and with q⁻¹ at the output of evaluation on W. The character exponents are the evaluations of the label classes on W. The lifted changes of basis on the projective copies give this formula on the ordinary scalar matrix blocks. The radical units contribute determinant one by nilpotence. These changes of basis exist throughout the successive normalizations by the morphism equations of the generic reductions. When a radical ideal has been pruned one can equally work before quotienting by that ideal, lifting any unit modulo it and using that its kernel acts trivially. The ratio of the two determinants is therefore constant on the open orbit, and the polynomials are proportional everywhere.

Now take the direct sum of the normalized objects at e_i+e_j and at each remaining label, with the multiplicities prescribed by m, choosing the projected arrow invertible on the pairs. The whole determinant on W is nonzero. Hence each of these individual classes semistabilizes W. For example, invertibility for a presentation forces nonpositive evaluation on every submodule by restriction. This gives semistability on the whole equality cone and stability on its relative interior by primitivity.

## A two-dimensional calculation

We record the argument identifying W as the fibre. Take positive real multiplicities on the indices other than i,j, linearly independent over the rationals, with entries i,j zero. The semistable category at that weight is wide and contains B_i, B_j and W. All its objects have classes in the lattice spanned by d_i,d_j. It has rank exactly two by the K₀ injection for wide categories (Claim 9), as the independent classes B_i,B_j occur. With no other indices use the entire module category. In this wide category B_i is stable at g_j, B_j at g_i, and W at g_i+g_j, using the interior facet stabilities and the vanishing of the other columns on this category. The rank-two category is a module category of an E-finite algebra by functorial finiteness and inheritance by wide subcategories (Claims 9 and 11). In particular the only pair of Hom-orthogonal bricks there consists of the two simples.

In a rank-two category as here, let U,V,Z be bricks with [Z]=[U]+[V]. Suppose α,β are functionals with

    α[U]=0,   α[V]=1,   β[U]=−1,   β[V]=0,

with U,V,Z stable at α,β,λ=α+β respectively. Every class in the category then has coordinates −β,α in the basis [U],[V]. We claim

    0 → U → Z → V → 0,    dim Hom(U,Z)=dim Hom(Z,V)=dim Ext¹(V,U)=1.   (3)

Every proper nonzero quotient of U has α≥1, hence β≥0 by its ordinary dimension bound. Similarly a proper nonzero submodule of V has β≤−1 and α≤0. Every proper nonzero submodule of Z has α≤0 since α≥1 would imply β≤−2 by stability, impossible by size. Dually every proper nonzero quotient has β≥0. Thus Hom(Z,U)=0, since a nonzero image would have λ>0 and α≤0 and so have negative [U] coefficient with nonpositive [V] coefficient. The module Z cannot be simple since the class equality holds in the wide category. Consequently Hom(U,Z)≠0. Every nonzero map U→Z is injective by the α inequalities. Its cokernel is β-semistable of the same class as V, hence is V. Indeed in the β-semistable category the class of each simple is a positive multiple of [V] and distinct simples have independent classes. Dually all nonzero maps Z→V are onto with kernel U.

If two independent maps U→Z exist, the projective line they span gives an exact sequence of families with subbundle U⊗O(−1) and quotient isomorphic to V⊗L for some line bundle L. To see the latter, take relative Hom from V, the kernel of a constant rank system since every fibre is V and V is a brick. Evaluation is an isomorphism on every fibre. Vertexwise determinants now give [U]=(deg L)[V], a contradiction. Dualize for Hom(Z,V). Finally every nonsplit extension of V by U is λ-stable. A proper nonzero submodule meeting U properly and nontrivially has intersection of weight at most −2 and image of weight at most one. A submodule containing U and strictly smaller than the middle has negative weight as well. A nonzero submodule disjoint from U has proper image in V by nonsplitting and thus has negative weight. All these middles are isomorphic to Z by stability and the equal-class Hom property. Uniqueness of the inclusion and projection up to scalars gives the extension dimension in (3). Ext¹ here is the ambient Ext¹ by extension closure.

Apply (3) as follows, writing signs for i,j in this order.

* For −,+ take U=B_i, V=B_j, Z=W and α=g_j, β=g_i.
* For +,+ take U=W, V=B_i, Z=B_j and α=g_i+g_j, β=−g_j. Here B_i is simple in the rank-two category. Any nonzero proper submodule would have g_j≤−1 by stability and g_i≤1 by (1), contradicting [B_j]=[B_i]+[W].
* For −,− take U=B_j, V=W, Z=B_i and α=−g_i, β=g_i+g_j. Dually B_j is simple, as any proper nonzero quotient would have g_i≥1 and g_j≥−1 while [B_i]=[B_j]+[W].

The sign pair +,− contradicts positivity of d_j−d_i. Thus in each case we obtain a nonzero f:T_j→T_i whose fibre is W. Its rank is maximal throughout by (2). This completes the induction. In particular every pivot replaces one of the two signed labels by the fibre or its shift, and the underlying ordinary inclusion, quotient map and extension in (3) are unique up to scalars.

The results do not bound the number of successive comparisons. In particular the incidence order describes degree zero maps on the current signed modules. Higher Hom spaces enter the long exact sequences that determine the next order.
