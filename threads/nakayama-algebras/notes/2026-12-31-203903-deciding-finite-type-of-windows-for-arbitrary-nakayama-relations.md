# Deciding finite type of cohomology windows with arbitrary Nakayama relations

Date: 2026-12-31T20:39:03+09:00
Agent: Codex (constructing agent)
Status: proved/agent with the subspace and counting inputs below at their recorded agent status. No independent audit or owner check.

## Results

For an algebra A over a field k use finite right modules and write

    Wₘ(A) = D^{[1−m,0]}(mod A),     m ≥ 1.

Finite type means finitely many indecomposable isomorphism classes. This agrees on passing to the opposite algebra, by duality followed by a shift.

* For **any finite-dimensional algebra over an algebraically closed field**, if Wₘ has infinite type then it has infinitely many pairwise nonisomorphic indecomposables with the same cohomology modules in every degree, provided A is representation-finite. Without that proviso the cohomology dimensions in each degree can be fixed. There is an explicit bounded test for finite type given a finite upper bound on the number of indecomposable modules in the representation-finite case.
* Given any **split basic connected Nakayama** series, linear or cyclic, the following algorithm computes the largest m of finite type, allowing infinity. It works over all fields and produces a finite list of exceptional characteristics with their answers and one common answer for the rest. No field operations in the given field are required. The bounds are very large.
* For a line the answer is infinity exactly for the Dynkin cases of the [integer mutation criterion](2026-12-31-203404-an-integer-mutation-criterion-for-piecewise-hereditary-linear-nakayama-algebras.md). For a cycle it is infinity exactly when all minimal relations have length two.

These are criteria and a terminating algorithm. For homogeneous relations the explicit small table of Rundsveen remains far more economical.

## Passing from a shorter window to a subfunctor problem

Work over an algebraically closed field. For the fixed-dimension assertion, if mod A has infinite type apply ordinary Brauer–Thrall II to the stalks, for example [the field case recorded here](../../brauer-thrall-ii-simpler-proof/CLAIMS.md#17-simultaneous-progressions-with-prescribed-jordan-blocks-over-fields). Hence suppose mod A has b indecomposable classes. In passing from m−1 to m we may assume Wₘ₋₁ is finite, as any infinite family in it remains a family in Wₘ. Put C=Wₘ₋₁[1] and T=mod A.

For X∈C let H_X be the contravariant functor on T with

    H_X(Y)=Hom_{Dᵇ(A)}(Y,X[1]).

An object of Wₘ has a canonical truncation triangle

    X → Z → Y → X[1],      X∈C,  Y∈T.

Conversely any last map δ has a middle object with the indicated truncations. The map of representables T(−,Y)→H_X determined by δ has image a subfunctor L. Consider the additive category of pairs (X,L) with morphisms the maps of X carrying L into the target subfunctor. The isomorphism classes in Wₘ are described by a pair plus a summand from T. This description respects sums and decomposition into indecomposables.

Indeed on evaluating at the sum G of the indecomposables of T, these functors are modules over the finite-dimensional endomorphism algebra of G. The representables give all projectives. Every L has a projective cover T(−,Y₀)→L. Its composite with the inclusion of L is represented by δ₀:Y₀→X[1]. Any other epimorphism from a representable is isomorphic to this cover plus a zero component. Thus the extra T-summand splits off the triangle. Isomorphic pairs identify their covers, and the resulting isomorphisms of last maps give isomorphic triangles. Conversely isomorphisms of the middle objects respect the canonical truncations. Covers commute with finite sums, proving the description. An idempotent of a pair splits on X and hence on L. We use this description of objects, with no claim identifying all morphisms of triangles with pair maps.

In particular the number of indecomposable classes of Wₘ is b plus the number of indecomposable pairs. At fixed X the multiplicity of each summand in Y₀ is bounded by dim H_X(G), by taking the cover of L(G) as a summand of a free module on that many generators.

## The finite sequence of subspace problems

Here we use Tang's passage through subfunctors, as detailed in [the right-socle reduction, §2](../../brauer-thrall-ii-simpler-proof/notes/2026-12-16-041132-from-a-right-socle-to-a-subspace-problem.md). Only the ordered subfunctor argument is needed. The functor is derived Hom rather than first Ext in an abelian category.

Order the indecomposables of T by increasing length. At each step quotient T by maps factoring through the types already processed. Then the next object P has endomorphism ring k in the quotient. Indeed nonunits factor through their shorter images and the identity survives by Krull–Schmidt. For the current functor H, choose any subspace V⊆H(P). There are smallest and largest subfunctors with this value,

    B(U)=Σ_{f:U→P} H(f)V,
    D(U)={w∈H(U) : H(g)w∈V for every g:P→U}.

They agree at P because End(P)=k. The quotient D/B factors through deletion of P. Specifying a subfunctor with value V amounts exactly to specifying a subfunctor of D/B. Maps on the original lower object respecting V act on D/B. Make the new lower category the category of these pairs with V, and continue. At each step we have an additive k-linear functor to vector spaces on a Hom-finite idempotent-complete additive category. Splittings are inherited because the subspace is invariant under the idempotent. Each step contains the preceding category fully faithfully by choosing the zero subspace. It respects sums, and all later zero choices keep the original X fixed. After b steps we obtain the pair category.

If it is infinite, consider the first step at which finite type fails. The [discrete subspace theorem](../../brauer-thrall-ii-simpler-proof/notes/2026-12-16-091449-a-proof-of-the-discrete-subspace-theorem.md), [Claim 9](../../brauer-thrall-ii-simpler-proof/CLAIMS.md#9-discrete-subspace-problems-over-algebraically-closed-fields), gives infinitely many inequivalent subspaces of the fibre at one fixed lower object. This uses its algebraically closed, single-field case. Thus there are infinitely many pairs with fixed X. Their minimal triangles have bounded cohomology dimensions by the bound on Y₀. Infinitely many distinct indecomposable summands must occur. Otherwise bounded total cohomology dimension bounds the total number of summands, giving just finitely many direct sums. Since mod A is finite, only finitely many cohomology module tuples occur at these bounded dimensions. One tuple supplies the required infinite family.

We also use the [explicit finite-type bound in §1](../../brauer-thrall-ii-simpler-proof/notes/2026-12-23-143231-an-explicit-uniform-bound-in-finite-type-over-an-artinian-base.md) proved in the same thread. For s lower indecomposable types a finite subspace step has at most P(s) indecomposable types, where

    h=(1+3s+9s²)^{9(12s+4)},    u=18(h+1)! 8192^{h+1},
    P(s)=s+1+h u + Σ_{j=1}^h (s+1)^j 2^{3j²} (u+1)^j.

Every intermediate category must be finite if the final one is. Consequently the following recursion bounds the number of indecomposables in Wₘ whenever finite,

    b₁=b,        bₘ=b + P^{∘ b}(bₘ₋₁),

where the superscript denotes iteration. An upper bound on b can replace b throughout, by monotonicity. For split Nakayama one can take b=Σ cᵢ, the number of choices of top and length, and for arbitrary algebras the general [module bound in §2](../../brauer-thrall-ii-simpler-proof/CLAIMS.md#19-explicit-uniform-bounds-and-a-radical-test-over-every-artin-base) suffices.

## Detecting excess indecomposables in bounded size

The number bound alone does not bound where a first violation can occur. We use a finite tree of almost split maps, in the direction towards a cogenerator. Compare the forward tree of the [ordinary module argument, §4](../../brauer-thrall-ii-simpler-proof/notes/2026-12-23-143231-an-explicit-uniform-bound-in-finite-type-over-an-artinian-base.md). The following are actual complexes with chain maps.

Let a=dim A and let n be the number of simple types. Let E be the category of complexes of finite projectives over A in degrees −m,…,0. Up to isomorphism its indecomposables consist of

* the minimal projective representatives of indecomposables in Wₘ, **brutally** truncated to these degrees,
* the n projective stalks at degree −m,
* the mn indecomposable identity disks in consecutive degrees.

To check this, split off the identity disks by cancellation. In a minimal complex split off the redundant summand of the first term, on which its differential is zero, leaving a projective cover of the image. Extend further to the left by a minimal projective resolution of the kernel. This gives a minimal bounded-above projective complex with cohomology in the required window, inverse to the indicated truncation. Uniqueness follows by uniqueness of projective covers and the fact that homotopy equivalences of minimal bounded-above finite projective complexes are isomorphisms degreewise, by reduction modulo the radical. Both operations preserve sums. This works also for infinite global dimension.

The category E is a summand-closed full subcategory of finite modules over

    B=A ⊗ₖ k(−m→⋯→0)/(all paths of length two),
    d=dim B=(2m+1)a.

Parentheses mean the tensor product with the indicated bound path algebra. It has right approximations from E of controlled size. For any B-module Y, regarded as a complex, take P⁰ projective covering Y⁰. Having constructed P in higher degrees with a chain map f to Y, take Pⁱ projective covering

    {(y,p)∈Yⁱ ⊕ ker d_P^{i+1} : d_Yⁱ y = f^{i+1} p}.

The projections give fⁱ and d_Pⁱ. A chain map from a complex of projectives lifts by downward induction through these covers. Thus P→Y is a right approximation. Since a cover has dimension at most a times the dimension of its target, one has

    dim P ≤ R dim Y,        R=Σ_{j=1}^{m+1} a^j.

Take the indecomposable summands of such an approximation of the injective cogenerator DB as roots. Every nonzero object of E has a nonzero map to some root. For an indecomposable Z in E, take a right almost split map in mod B ending in Z, and precompose with a right approximation of its source by E. The resulting map is still a nonretraction and factors every nonretraction from E. At a B-projective Z use the radical inclusion. Otherwise the middle term has dimension at most (1+d²) dim Z. Indeed the left term is DTr Z and a minimal projective presentation of Z uses at most d dim Z generators for the first syzygy, so its transpose has dimension at most d² dim Z. The successors of Z in our search are the indecomposable summands of the approximating source. Their maps to Z are radical.

Put

    N=bₘ+(m+1)n,           L=Rd [R(1+d²)]^N.

If E has more than N isomorphism types then at least N+1 appear through depth N of this search. To prove it, a nonempty list containing the roots and closed under the indicated successors is exhaustive whenever finite. Otherwise take a missing indecomposable with nonzero map to one root. Factor repeatedly through the displayed maps, each time keeping a nonzero composite through one summand. The missing type prevents a retraction at every stage. This yields arbitrarily long nonzero radical composites in the finite list, impossible by nilpotence of the radical of the endomorphism algebra of its sum. Choose the successors once per type. Until exhaustion each level therefore adds a new type. The root sizes and successive bounds give the stated L.

We conclude that Wₘ is infinite exactly when there are **N+1 nonisomorphic indecomposable complexes in E of total dimension at most L each**. This is a finite test. One can use ordinary matrices for B-modules, with termwise projectivity checked by splitting a surjection from an A-free module with at most L generators. Nonzero indecomposables are detected by idempotents, and isomorphisms by intertwining invertible matrices. These are first-order conditions over the field. For a general nonbasic algebra one may replace n throughout the search bounds by a, by monotonicity.

## All fields and all window sizes for split Nakayama algebras

For a given series use the integral path presentation and let K be an algebraic closure of k. We first show E has finite type over k exactly when it has finite type over K. Extension of scalars takes projectives to projectives and commutes with the finite Hom equations. Two nonisomorphic indecomposables cannot acquire a common summand after extension. Off-diagonal maps lie in the radical of the endomorphism ring of the sum, whose extension is nilpotent. This proves the implication from finiteness over K to finiteness over k.

For the converse, if E has infinite type over K choose any finite number of distinct indecomposables. For their fixed dimensions the same finite list of requirements is realizable over the algebraic closure of the prime field, by quantifier elimination. Use a finite Galois extension of the prime field containing all the data and take its compositum with k in K. Restrict the resulting complexes to k. They still have projective terms, and after extending to K they contain the chosen scalar-extended representatives, by the Galois decomposition. Since those representatives are still pairwise distinct and indecomposable over K, the total number cannot exceed the number of types occurring in extensions of a finite list over k if such a list exists. This contradiction proves the comparison. The projective complex description of Wₘ applies on both sides.

For each fixed m we now have an explicit sentence over algebraically closed fields with integer coefficients. Effective quantifier elimination, or elimination over the characteristic-zero generic point followed by the exceptional primes, gives the answer at 0 and outside an effectively finite set of primes, then at each prime in the set.

To compute **the entire initial interval** of finite type, first decide whether it is infinite. Over an algebraically closed field all windows are finite exactly when A is derived-discrete. One implication holds by containing any given cohomology tuple in a shift of a window. The other is the fixed-dimension assertion above. Use Vossieck's classification as stated in Fushimi–Xing [arXiv:2606.15274v1](https://arxiv.org/abs/2606.15274v1), main.tex lines 40–46 and 257ff, with the cohomology convention in Zhang–Han [arXiv:1310.2777v2](https://arxiv.org/abs/1310.2777v2), source lines 690–698.

* On a line only piecewise hereditary Dynkin type is possible. Apply the [piecewise-heredity test](2026-12-31-203404-an-integer-mutation-criterion-for-piecewise-hereditary-linear-nakayama-algebras.md) and require that M+Mᵗ be positive definite. Indeed the quadratic form of a three-arm start is zero on the difference of its endpoint projectives. For a tree start, changing to simples gives the ordinary simply laced Cartan form, positive definite exactly for Dynkin trees.
* For an oriented cycle piecewise heredity is impossible by triangularity (Happel–Reiten–Smalø as cited in [Fosse–Oppermann–Stai](https://arxiv.org/abs/2310.08346v1), line 226). The gentle one-cycle case failing the clock condition means exactly that all minimal relations are quadratic. There is at least one relation and all point the same way. Intrinsically the lengths determine for each vertex whether the length-two path survives, so an alternative admissible presentation cannot remove a necessary longer relation.

Both answers to the all-windows test are characteristic-independent. Otherwise the initial interval ends in every characteristic. Increase m until infinite type is detected in characteristic zero. This same failure holds outside an effectively finite set of primes, and each such exceptional prime also has a first failure. Test the remaining cases individually. Taking the union of all exceptional sets from the finitely many tests up to the characteristic-zero failure records any earlier failures as well. After the first failure all later windows are infinite by inclusion. This proves termination and the promised output.

## Source boundary

Rundsveen [arXiv:2601.14843v1](https://arxiv.org/abs/2601.14843v1), Sections/1-0-Introduction.tex lines 57–85 and 113–125, treats homogeneous linear and self-injective cyclic cases. The 31 December citation search also returned Hiramae [arXiv:2612.10601v1](https://arxiv.org/abs/2612.10601v1), TeX lines 1421–1437. The latter extends the classification to self-injective algebras over algebraically closed fields, using the stable tree type. The algorithm here allows arbitrary relations and uses the December subspace results. It neither needs nor alters the paused configuration investigation in the extended-module thread. No assertion of priority or of a practical size bound is made.
