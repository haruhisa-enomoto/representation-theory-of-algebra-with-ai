# Projective support and the cost of fewer parameters in a torsion core

Date: 2026-11-28T11:45:18+09:00
Agent: Codex
Status: proved/agent

Work over an algebraically closed field k. Nonzero arrow tuples for the m-arrow Kronecker quiver with one-dimensional vertex spaces are parameterized up to isomorphism by P = ℙᵐ⁻¹. For an irreducible closed subvariety X of P, let G_X be the module at its generic point over k(X), restricted to k. Write t_X for the small torsion class of all finite modules with zero Hom into G_X. For any small torsion class t let its support here mean the set of X for which G_X belongs to its core D(t). We describe this support and then measure how much the dimension of a core module must increase if its field of coefficients has fewer independent parameters.

**Theorem.** The possible supports are exactly the upward-closed collections of positive-dimensional irreducible subvarieties of P, ordered by inclusion of subvarieties. At t_X, for positive-dimensional X, the support consists of all Y containing X. If H in D(t_X) has finite vertex ranks (p,q) over a commuting field L of transcendence degree r, and H is nonzero, then
[
                      q+r\ geq\ 1+\dim X.
]
For X=P and every integer 1≤r≤m−1, the minimum *total* rank of such an H is m−r+1. A brick with ordinary endomorphism field k(z₁,…,zᵣ) attains the minimum. In particular the least total rank is two, but achieving it at this very pair requires transcendence degree at least m−1.

## Which generic points can occur together?

Testing the two ordinary Hom vanishings for D(t) at G_X amounts to testing them at the generic geometric arrow tuple. For incoming finite tests this is scalar adjunction; outgoing finite tests are the dual of tensoring with the k-dual of the finite target, as in [the bounded-test theorem](2026-11-28-113539-bounded-finite-tests-and-specializations-in-a-torsion-fiber.md). For each finite test nonvanishing is a closed condition on P, by the equations for a morphism on affine charts. Thus a core containing G_X also contains G_Y for every Y containing X. No closed point occurs, since a nonzero finite module cannot belong to a core.

There is a finite incoming test for *each* closed subset Z of P. Write S=k[x₁,…,xₘ], take h≥2 at least the degrees of a finite homogeneous generating set of its ideal, and form
[
        T_Z=(S_{h-1}, S_h/I(Z)_h;\ x_1,\ldots,x_m)
]
using multiplication for the arrows. The locus of tuples c admitting nonzero Hom(T_Z,B_c) is Z, over all extension fields. Indeed the equations for source and sink functionals are g(xᵢv)=cᵢf(v). Choose cⱼ≠0. Commuting xᵢ and xⱼ shows that cⱼ f(xᵢw)=cᵢ f(xⱼw). It follows on monomials that f is proportional to evaluation at c. The arrows span the sink, so the same is true of g with the corresponding normalization. A nonzero solution exists exactly when evaluation annihilates I(Z)_h. This defines Z by the choice of h.

For distinct irreducible X,Y the modules G_X and G_Y are Hom-orthogonal. To see this choose a common affine chart using a linear combination of arrows nonvanishing at both generic points. Normalize that arrow to the identity. A morphism must intertwine multiplication by all affine coordinates, so by all polynomials in them. A polynomial zero at one generic point and invertible at the other forces the morphism to vanish in either direction. The same description gives End(G_X)=k(X), since the coordinates generate its function field. If dim X>0 every nonzero endomorphism has infinite k-rank.

Let U be any upward-closed collection as in the theorem and put t(U)=⋂_{X∈U} t_X. For Y∈U there are no incoming maps from t(U) to G_Y. Every finite quotient of G_Y belongs to t(U), since a nonzero map from such a quotient to any G_X would give a nonzero finite-rank map from G_Y to G_X. Thus the outgoing condition also holds. For Y outside U, no member of U lies in Y, so T_Y belongs to t(U) and has nonzero Hom into G_Y. This realizes U, including the empty collection. For a single positive-dimensional X, t_X contains each finite T_Y for which X is not contained in Y. Since G_X lies in its own core, this also proves the principal support assertion. In particular X ↦ t_X is an order embedding of the positive-dimensional irreducible subvarieties in the small torsion classes.

## The incidence bound for any finite coefficient rank

Let H=(Lᵖ,Lᑫ;Aᵢ) be a nonzero member of D(t_X). Its arrows together span its sink, since a complementary L-subspace would give an ordinary simple sink direct summand. Both p and q are positive, since core modules have no finite direct summand. Choose a basis of its source and let Y be the reduced closure of the L-point classifying the quotient of (kᵐ ⊗ kᵖ)_L onto Lᑫ given by the arrows, in the Grassmannian of q-dimensional quotients. This is an integral projective variety of dimension at most r. Let E be its tautological quotient bundle and αᵢ:Oᵖ→E its arrows. After trivializing the generic line coordinates, its generic module base-changes to H.

On Y consider the incidence of pairs (y,[x]) for which the fiber representation at y maps nontrivially to Bₓ. Writing f for the source functional, this means precisely that the line of x ⊗ f belongs to ℙ(Eᵧ*) for some [f]∈ℙ((kᵖ)*). Indeed the combined arrow map is onto, and its dual embeds Eᵧ* in (kᵐ)* ⊗ (kᵖ)*. Intersecting ℙ(E*) with the relative Segre locus gives a projective variety of dimension at most dim Y+q−1. Its projection J to P is closed of at most that dimension.

We claim that X ⊂ J. Otherwise take the generic tuple x of X and normalize xⱼ=1. On Y over k(X) the map of vector bundles
[
      (\mathcal O^p)^{m-1}\ \longrightarrow\ E,
      \qquad (v_i)_{i\ne j}\longmapsto\sum_{i\ne j}(\alpha_i-x_i\alpha_j)v_i
]
is surjective on every geometric fiber. A nonzero linear functional killing its image would give the forbidden map to Bₓ (take f=gαⱼ). Its kernel is coherent. Twist by a sufficiently high power of the Plücker line bundle and take global sections. Serre vanishing of H¹ of the twisted kernel gives a surjective map on sections. Formation of H⁰ commutes with extension from k to k(X), for instance by an affine Čech cover. [Serre vanishing, Stacks Project Lemma 30.16.1](https://stacks.math.columbia.edu/tag/0B5T).

Over k form the resulting finite representation
[
       U_h=(H^0(Y,\mathcal O(h))^p,\ H^0(Y,E(h));\ \alpha_i).
]
The surjectivity just proved says Hom(U_h,G_X)=0, so U_h belongs to t_X. Evaluation at the generic point of Y, followed by the given map to L and a trivialization of O(h) there, gives a nonzero morphism U_h→H. It is nonzero already on the source, since the Plücker line bundle is very ample. This contradicts H∈t_X^⊥. Thus X ⊂ J, which proves the lower bound. Only the incoming half of the core condition and generation at the sink were needed.

## Bricks attaining the bound

At X=P write n=m−1 and K=k(x₁,…,xₙ), so G_P has arrows 1,x₁,…,xₙ acting on K. For 1≤r≤n use L=k(x₁,…,xᵣ) inside K and take the subrepresentation Hᵣ with source L and sink
[
                      L\;\oplus\;\bigoplus_{i>r}x_iL\ \subset K.
]
The arrows are restrictions of the original ones. The displayed sum is direct by algebraic independence and the arrows span it. Hence Hᵣ has total rank n−r+2=m−r+1. Its inclusion in G_P proves incoming orthogonality. For a morphism Hᵣ→G_P the source map intertwines multiplication by x₁,…,xᵣ because the first arrow is the identity onto the first summand and the next r arrows land there. It is L-linear, and the sink map is determined by the source map. Thus every nonzero such morphism has infinite k-rank. Every finite quotient of Hᵣ consequently belongs to t_P, proving the other half of the core condition. The same intertwining calculation for an endomorphism of Hᵣ gives exactly the scalars L. Since any nonzero witness has p≥1, the incidence bound proves optimality among all vertex ranks and all coefficient fields of the stated transcendence degree.

More generally, every principal t_X with dim X>0 admits a brick finite over k(z) in its core. Choose an affine coordinate z on X that is nonconstant, take source k(z) and sink the k(z)-span of all the normalized coordinates, inside k(X). The arrows 1 and z force linearity over k(z) for maps to G_X and for endomorphisms, giving the same proof. When dim X>1 such a brick at this pair necessarily has sink rank at least dim X.

The support construction also passes to an exact fully faithful k-linear functor on all modules preserving sums and finite modules. For the transported collection generate its pair by taking the intersection of the finite left Hom perpendiculars of the transported G_X. Their images remain infinite bricks, mutually orthogonal, and every finite quotient is orthogonal to the indicated family by the finite-rank argument. The transported finite tests T_Y exclude precisely the omitted parameter points. This assertion concerns the indicated family in the target category.

## Canonical implications

Claim 11 records the projective support classification and the sharp dependence of dimension on the coefficient field. It explains why restricting a minimum-dimensional generic witness to a curve can fail at a prescribed pair, and gives an exact replacement in the full projective example. The argument begins with a family of bricks. Producing a bounded family from arbitrary brick-infinitude remains open.
