# Asai in representation dimension three and for two representation-finite quotients

Date: 2026-11-18T11:33:15+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

**Theorem.** Let A be a finite-dimensional algebra over a field k. Each of the following hypotheses implies Asai's conjecture for A.

1. Over an algebraic closure K of k, the representation dimension of A_K is at most three.
2. A_K has two ideals I,J with IJ=0 and with both A_K/I and A_K/J of finite representation type.

The first hypothesis holds in particular if over k there is a generator-cogenerator G with End_A(G) of global dimension at most three and separable semisimple quotient. Over a perfect field, representation dimension at most three over k suffices. The second hypothesis includes square-zero extensions of geometrically representation-finite algebras and triangular matrix algebras with geometrically representation-finite diagonal blocks.

Both conclusions follow by proving that all the vertex representation schemes are universally open over a common arithmetic model. A hypothetical bicompact failure then contradicts the finite-field theorem on a closed fibre. Work over K and pass to a basic algebra, using Morita invariance of both hypotheses. At the end reflect functorial finiteness to k. [Specialization criterion](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#a-specialization-criterion) [Scalar extension](2026-11-18-112632-scalar-extension-and-the-three-layer-test-over-each-field.md#changing-scalars-on-a-given-pair)

## Spreading a generator-cogenerator

Use a basic generator-cogenerator G=⊕ᵢGᵢ and write E=End_A(G), with Hom_A(G,X) a right E-module by precomposition. Here add G consists of summands of finite sums of G. Assume gl.dim E≤h for h equal to two or three. We claim there is a finitely generated domain S⊆K over which A and this list of modules are defined and on every geometric fibre G is a generator-cogenerator with gl.dim End(G)≤h. This is the generator-cogenerator formulation of Auslander's representation dimension. [Ringel, On the representation dimension of artin algebras](https://arxiv.org/abs/1107.1861)

Include in S the matrices realizing A and its field dual DA as summands of powers of G. Their splitting identities are polynomial identities and survive base change. The field dual is modelled by the transpose matrices of the regular module. For E take a basis of the solution space of the Hom equations adapted to the summands, the nilpotent radical, and the split quotient. After localization the Hom equations have constant rank and the chosen basis is a basis on every fibre. This follows by inverting a maximal rank minor of the Hom differential and a maximal rank minor of the chosen solution vectors. Thus E and its multiplication commute with fibre formation. The chosen radical is still nilpotent and the quotient is still the product of copies of the field indexed by the Gᵢ. The same choices can be made for the split basic algebra A itself.

There are finitely many vertex simples of E. Spread projective resolutions of each of length at most h using summands of the regular module given by the chosen idempotents. After including the matrix coefficients, the maps still compose to zero. Inverting one minor for each nonzero rank in these augmented resolutions keeps them exact on every fibre, since the term dimensions are fixed. This proves the asserted bound on global dimension throughout. There are only finitely many localizations, independent of the dimensions of modules to be parametrized.

## Parametrizing modules by injections

Over any geometric fibre write H(X)=Hom_A(G,X). An injective copresentation 0→X→I₀→I₁, exact through I₀, gives an exact sequence

    0 → H(X) → H(I₀) → H(I₁) → Z → 0

with projective middle terms since I₀,I₁ belong to add G. Hence pd_E H(X)≤1 if h=3, and H(X) is projective if h=2. Every finite projective E-module has the form H(Y) with Y∈add G. For such a Y, maps from H(Y) to any H(X) are exactly the maps Y→X, by evaluating on G and taking direct summands. Since A∈add G, exactness of a complex after H implies its ordinary exactness: Hom_A(A,−) on that complex is a summand of a finite power of H. We obtain for h=3, for every X, an exact presentation

    0 → G′ → G″ → X → 0,                  G′,G″ ∈ add G.                (1)

For h=2 we get X∈add G. Conversely if G is the sum of all indecomposables of a representation-finite algebra then gl.dim E≤2: for a projective presentation H(Y₁)→H(Y₀)→Z→0 its kernel on the left is H(ker(Y₁→Y₀)), projective because every finite module belongs to add G. Thus the same finite base construction gives a complete list of indecomposables in every fibre of any representation-finite algebra over K.

Fix multiplicities defining G′,G″. Their Hom module over S is a vector bundle with the correct fibres, since the Hom blocks of G already have this property. In that bundle the locus where the map is injective at every vertex is open. On this locus the vertex quotients are vector bundles carrying the induced A-action. Choose frames of each quotient. Their frame bundles are smooth, and the matrices in those frames give a morphism to the vertex representation scheme of A. For all multiplicities with the chosen quotient dimension vector, the images of these smooth parameter schemes cover every geometric point by (1). The same holds after any base change. Consequently Rep_A(d)→Spec S is universally open for every d, proving assertion 1.

For the claim about an original field k, a generator-cogenerator remains one under scalar extension. The endomorphism algebra base changes by flatness. If its semisimple quotient is separable, its scalar extension to K is semisimple and every simple of the extended endomorphism algebra is a summand of the scalar-extended quotient. Projective resolutions of the quotient retain their length, giving gl.dim≤3 after extension. This proves the fixed-field qualification. In particular Asai holds when the algebra over K is torsionless-finite, meaning that it has only finitely many indecomposable submodules of projectives, by Ringel's representation-dimension bound. [Ringel, Corollary 4.2](https://arxiv.org/abs/1107.1861)

## Two ideals with zero product

Choose bases of two ideals I,J, spread their inclusions, products and quotients, and keep their dimensions by finite rank minors. The identity IJ=0 holds throughout. Use the h=2 construction separately on A/I and A/J. Inflate the two finite lists of modules to A. Over any geometric fibre and for any right module X, the submodule L=XI is killed by J and the quotient U=X/L is killed by I. Thus every X is an extension of direct sums of modules from the first list by direct sums from the second list.

In fixed vertex splittings of X=L⊕U as vector spaces, the diagonal actions are prescribed. The off-diagonal entries z(a) of the action of a∈A form a vector space defined by linear equations. For left-action notation the equations are z(ab)=L(a)z(b)+z(a)U(b), with z(eᵥ)=0 for each vertex idempotent; right-action notation reverses the matrix products. Equivalently these are the ordinary extension cocycles relative to the split vertex subalgebra. For indecomposables Uᵢ,Lⱼ on the two lists, localize S once for each of the finitely many cocycle matrices so that its kernel is a vector bundle commuting with base change. For arbitrary multiplicities the system is the direct sum of the systems for those pairs. The resulting affine bundles, times arbitrary vertex changes of basis, therefore give smooth parameter spaces for all these extensions. They cover every geometric fibre of Rep_A(d) for every d. Universal openness proves assertion 2.

If I²=0 take I=J. For an upper triangular algebra with diagonal idempotents e,f and fAe=0 take I=AfA and J=AeA. The hypothesis then concerns just the two diagonal algebras. No condition is imposed on the intervening bimodule.

## Ordinary arrows on the two sides of a three-layer algebra

A related application allows a hereditary diagonal algebra of infinite type. Suppose A is obtained from B by adjoining a set of ordinary source vertices with no arrows between them. Let Lₛ be the radical of the projective at each new source s, regarded as a right B-module. A representation is a B-module Y, the spaces Xₛ at the sources, and arbitrary B-maps Xₛ⊗Lₛ→Y. This follows directly from the block multiplication, or from the presentation of each new projective.

If B is a path algebra all of whose components are Dynkin or the two-arrow Kronecker quiver, use the families of all indecomposables on the geometric fibres constructed for the relation quiver. Put the finite list of Lₛ into the corresponding fixed forms, and localize for the fixed eigenvalue differences. For a varying type of Y the spaces Hom_B(Lₛ,Y) then form vector bundles, by the finite list in Dynkin type and the Kronecker Hom table in both arguments. In the Dynkin case localize for Hom from the fixed Lₛ to each listed target. The choices of the B-maps give vector bundles over the source parameter schemes. Vertex changes of basis again cover every geometric point in each dimension. This proves Asai for these extensions and, by duality, for the corresponding sink coextensions. [The parameter schemes and Hom table](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#dynkin-components-and-pairs-of-parallel-relations)

In particular, for a split quiver on 0→1→2 with a and b parallel arrows on its two successive cuts and r independent quadratic relations, Asai holds whenever min(a,b,r)≤2. The cases a≤2 or b≤2 use this source or sink result, and r≤2 uses the relation quiver. Direct arrows 0→2 may also be present: they enter no admissible relation in this height, and their matrices add an affine factor to every representation scheme. This conclusion holds over each field k.

## The limit of the representation-dimension bound

The three-layer test includes examples of representation dimension at least four. Consider the homogenized Weyl quiver with h,x,y between consecutive vertices and relations hx=xh, hy=yh, xy−yx=h² in traversal order. In characteristic zero its open locus with both h-arrows invertible is empty in every dimension (n,n,n), n>0: a commutator of n-by-n matrices cannot have trace n. Over a finite field of characteristic p it is nonempty for n=p, using differentiation and multiplication on k[z]/(zᵖ), with sign or order chosen for the right action. These facts survive any model that contains the integral presentation. If the algebra over an algebraically closed characteristic-zero field had representation dimension at most three, we could spread the generator data on that same presentation. Over any closed point of the resulting integral model, the invertible-arrow locus in dimension (p,p,p) would have open image containing that closed point and hence the generic point. This contradicts the trace identity. Thus the bound at three leaves a genuine case in the universal reduction.

The same lower bound holds in any characteristic for a parameter q of infinite multiplicative order in an algebraically closed field. Replace the last relation by xy=qyx, retain the two homogenizing relations, and require x and y to be invertible as well. Determinants prohibit a generic solution for every n>0. Over a finite closed point q is a unit of finite order n after adjoining q⁻¹ to the model. The cyclic shift and the diagonal matrix with entries 1,q,…,qⁿ⁻¹ give a solution of size n, taking the inverse shift if necessary. The same specialization contradiction applies. These are lower bounds on representation dimension. The Hom-orthogonality conditions of a bicompact counterexample are an additional requirement. [Weyl common orthogonals for bicompact pairs](2026-11-18-074019-weyl-localization-excludes-all-common-orthogonals.md)
