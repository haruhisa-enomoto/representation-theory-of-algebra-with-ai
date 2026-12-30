# Extensions with fixed ends through a brick

Date: 2026-11-28T02:45:57+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let A be a finite-dimensional algebra over an algebraically closed field k. All modules in this note have finite dimension. Say that A is E-infinite if an integral weight lies outside its two-term silting fan.

**Theorem.** Each of the following is equivalent to E-infinitude.

1. Some two extensions of the same Q by the same U have nonisomorphic brick middle terms.
2. For some brick B and some submodule U, with inclusion i and quotient p to Q=B/U, the linear map

       Ext¹(Q,U) → Ext¹(B,B),       η ↦ i_* p^*η

   is nonzero.
3. For some brick B and nonzero proper submodule U, the variety of submodules U′ of B with U′≅U and B/U′≅Q has dimension strictly less than

       dim Ext¹(Q,U) − dim End(U) − dim End(Q) + 1.

The two ends may be decomposable. In each existence statement one can also choose them to be bricks. In (3) one can then take a stratum consisting of one point. At E-finiteness every such nonempty stratum in a brick, with its reduced structure, is smooth, irreducible and stably rational of the displayed dimension.

## A pencil through two brick middle terms

Write E=Ext¹(Q,U). Choose a linear space of representatives for E among the extension cocycles Q→U. The corresponding upper triangular action matrices on U⊕Q give a morphism from E to the variety of A-module structures. The subset Eᵇ with brick middle term is open. In the brick locus of the module variety each isomorphism class is relatively closed. Indeed, the stabilizer of every point is the scalar group and all orbits have the same dimension. Orbits in the boundary of an orbit have strictly smaller dimension.

Suppose two points of Eᵇ give nonisomorphic modules. On the affine line through them, the brick locus is a nonempty open and no brick isomorphism class is dense there. Fix one such middle term B. A general middle term on the line is Hom-orthogonal to B in both directions. For example, if Hom(B,−) were generically nonzero it would have dimension at least one everywhere by semicontinuity. Near the given point its dimension would be constantly one. These Hom spaces form a line bundle there by the constant rank of the module-map equations. A local section specializing to the identity of B gives isomorphisms on an open neighborhood. This would make the isomorphism class dense. The argument for Hom(−,B) uses the same identity. The resulting pair has equal composition class and zero Hom, which implies E-infinitude by the [equal-class criterion](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md).

Conversely, in E-infinite type the [two-brick extension theorem](2026-11-28-000955-two-bricks-detect-e-infinitude-by-pullback-of-extensions.md) gives bricks U,Q and a pencil whose middle terms on a nonempty affine open are pairwise Hom-orthogonal bricks. At one such class ξ every map from U to the middle term B is a multiple of its inclusion. In particular U is the only submodule of B isomorphic to U. Here dim E≥2.

## The infinitesimal calculation

Let ξ be the class of a sequence with nonzero ends and brick middle term B. Write u=dim End(U) and q=dim End(Q). Define

    D: Hom(U,Q) → Ext¹(U,U) ⊕ Ext¹(Q,Q),       g ↦ (g*ξ, g_*ξ).

For arbitrary A in the stated field scope one has

    rank(i_* p^*) = dim E − u − q + 1 − dim ker D.

To prove the formula choose a vector-space splitting B=U⊕Q and write c(a) for the upper right block of a∈A. The class `i_*p^*η` has cocycle with the representative n(a) of η in its upper right block and zero elsewhere. Its class vanishes precisely when this matrix is a commutator with a single linear endomorphism T of B for all a. In the lower left block the commutator equation says that g=T₂₁ is A-linear. The two diagonal equations say that c(a)g and g c(a) are coboundaries, exactly the defining conditions for ker D. Conversely for any such g choose diagonal blocks of T solving these equations. The upper right block of the commutator is now an extension cocycle Q→U. Changing T₁₂ changes it by a coboundary. Changing either diagonal solution changes the class by an endpoint action `r_*ξ−s^*ξ` with r∈End(U) and s∈End(Q), up to the common sign convention for commutators.

The kernel of the endpoint action consists of the pairs lifting to endomorphisms of B preserving U, by the equality criterion for pushouts and pullbacks. These pairs form exactly the scalar line. The construction thus identifies ker D with `ker(i_*p^*)` modulo the (u+q−1)-dimensional space of endpoint actions. Indeed a zero class in this quotient permits changing the diagonal blocks and T₁₂ until T commutes with A. Then T is scalar and g=0. Every class in `ker(i_*p^*)` comes from such a commutator. This proves the formula.

For any η the actions with upper right block c(a)+t n(a) define an actual affine line of extensions. If `i_*p^*η` is nonzero, its tangent at B lies outside the orbit tangent space, since the latter consists of commutators. A neighborhood of the parameter cannot consist of copies of B. The orbit is locally closed and smooth, and a morphism from a reduced open of the line with image in the orbit factors through it. Brickness is open, so (2) implies (1). For the pair ξ supplied above, pullback `g↦g^*ξ` is injective by the Hom exact sequence and Hom(U,B)=ki. Hence ker D=0, u=q=1, and the rank is dim E−1>0. This proves the converse.

## Submodules with prescribed isomorphism types

Put H={U′⊂B : U′≅U, B/U′≅Q} with its reduced locally closed structure in the submodule Grassmannian. It is locally closed by taking module structures on the tautological subbundle and quotient in local frames and pulling back their isomorphism orbits. Let E_B⊂Eᵇ be the reduced locus of classes with middle term isomorphic to B. Locally over E_B, isomorphisms from each middle term to B are the nonzero sections of a line bundle, again by the constant rank of the Hom equations. They send the specified copy of U to the same submodule of B independently of the scalar. This gives a morphism E_B→H.

This map is Zariski locally a product with fibre (Aut U × Aut Q)/k×, with simultaneous scalar multiplication on the two groups. To see this, over H choose local isomorphisms from U and Q to the tautological submodule and quotient. Such frames exist because the two Hom bundles have constant rank and an invertible value at any given point extends to a section invertible nearby. The frames define an exact sequence with identified ends, using the inverse quotient frame as the projection. Its extension class varies regularly, as one sees by locally splitting the sequence of underlying vector bundles and taking the resulting cocycle modulo coboundaries. All changes of frames produce all classes over that submodule. Two frame pairs give the same class precisely when a middle automorphism relates them, that is, when they differ by simultaneous scalar multiplication. In the other direction a local isomorphism of the universal middle term to B recovers the frames modulo that scalar. These constructions give the local product isomorphisms. This is the geometric version of the comparison between framed sequences, extension classes and submodules in Riedtmann's Hall-number formula. [Hubery, Proposition 2.3 and its proof](https://www.math.uni-bielefeld.de/~hubery/pdf-files/RHAlg.pdf).

The fibre is an open subset of the projective space of End(U)⊕End(Q), of dimension u+q−1. In particular dim H=dim E_B−u−q+1. At E-finiteness (1) gives E_B=Eᵇ, a smooth irreducible rational open subset of E. The local products and the rational fibre give the asserted smoothness, irreducibility and stable rationality of H. In particular a finite nonempty stratum consists of one point. Conversely a strict dimension deficit forces more than one brick middle term. For the pencil of the two-brick theorem H has one point and the predicted dimension is dim E−1>0. This proves (3).

## The radical of a brick

Let J be the radical of A. If U=JʳB then H has one point. Any U′ with the given quotient must contain JʳB, and its dimension is fixed. The dual assertion holds for socle powers. Another singleton occurs when U is the sum of the images of maps from a fixed module to B. Every map from U to B takes values in U, by precomposing with those maps. Thus every E-finite brick satisfies

    dim Ext¹(B/U,U) = dim End(U) + dim End(B/U) − 1

at every one of these cuts. This condition allows arbitrary endomorphism algebras on the two ends. The [earlier orbit calculation](2026-11-27-072754-extension-orbits-of-bricks-at-radical-powers-and-ideal-submodules.md) established this equality for every ideal submodule and an upper bound for arbitrary submodules.

Restricting to U=JB alone loses information. Take the arrow s→v into a local vertex algebra R with two radical generators x,y and radical square zero. The source ring is k and there are no further relations. A mixed brick is an injection f:V→M of a vector space into an R-module. Indeed a kernel splits off a source summand. The image of f generates M over R, since otherwise a nonzero map from M/(fV+rad M) into soc M gives an endomorphism with zero source component. Also fV∩rad M=0. A nonzero vector there would allow a rank-one map from M/rad M to that intersection. It preserves fV and induces a nonzero square-zero endomorphism of the mixed brick. Thus fV is a vector-space complement to rad M. All such complements for fixed M are conjugate under Aut_R(M), since every linear map M/rad M→rad M gives an R-linear shear. Single-vertex bricks are simple. It follows that every brick extension with the same ends as a first radical sequence of a brick has the same middle term.

Nevertheless let V=k, M=kz⊕kw, f(1)=z, xz=w and yz=λw, with xw=yw=0. A morphism between two such modules must take z to a scalar times z by the frame and then w to the same scalar times w by x. The y equation gives zero Hom for different parameters. All these bricks have the same socle kw and the same quotient, the arrow k→k with zero loop actions. Their radicals as modules at v vary with λ. Here the submodule or the quotient to fix is a substantive choice even for a family given explicitly.

## Canonical implications

The remaining implication of Démonet is equivalent to producing two nonisomorphic brick middle terms with the same end types, starting solely from infinitely many brick isoclasses. The dimension and Yoneda-product tests apply to any individual brick and need no stability weight or choice of Kronecker functor.
