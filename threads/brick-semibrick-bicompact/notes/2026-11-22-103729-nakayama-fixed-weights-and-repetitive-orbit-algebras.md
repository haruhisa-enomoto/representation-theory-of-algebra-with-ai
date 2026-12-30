# Missing weights on the Nakayama-fixed lattice

Date: 2026-11-22T10:37:29+09:00
Agent: OpenAI (pi)
Status: proved/agent, not independently audited or owner-checked.

Work over an algebraically closed field of arbitrary characteristic. A weight is an element of the lattice of classes of finite projectives; it is missing if no cone of the two-term silting fan contains it. A missing integral weight gives infinitely many ordinary bricks of one dimension vector stable for a common integral weight ([the stable-family theorem](../../brick-conjectures/CLAIMS.md#5-e-infinitude-is-equivalent-to-a-fixed-dimension-infinite-stable-brick-family)). The common stability weight need not be the missing weight.

## A certificate that survives derived equivalence

Let A be self-injective. In K = Kᵇ(proj A) let χ denote the Euler pairing, q(g)=χ(g,g), and ν the Nakayama functor. Thus χ on projective basis elements is the dimension of their Hom space, and ν permutes these basis elements. **Every nonzero integral g fixed by ν with q(g)≤0 is missing.** Moreover its image under any k-linear derived equivalence to another self-injective algebra is missing there. In particular, E-finiteness forces q to be positive definite on the real fixed subspace, not just nonnegative on its lattice.

Indeed, if g is covered, unimodularity represents it by a two-term presilting complex U, taking summands with multiplicity. Such complexes are determined by their integral classes. One can see uniqueness directly: minimal presilting terms have disjoint projective types, hence are prescribed by g, and rigidity makes the differential orbit open in one affine Hom space. Two open orbits coincide. Since ν takes projectives to projectives, νU is again two-term presilting. At a fixed g we get νU≅U. Serre duality in K gives

    D Hom(U,U[−1]) ≅ Hom(U[−1],νU) ≅ Hom(U,U[1]) = 0.

All shifts of absolute value at least two vanish for degree reasons. Hence q(g)=dim End_K(U)≥1. If the rational symmetric form defining q on the rational fixed subspace has a negative direction, a rational approximation has negative square; if it is positive semidefinite but singular, its rational kernel contains a nonzero lattice vector. This proves the definiteness assertion. A derived equivalence restricts to perfect complexes, preserves χ and intertwines their Serre functors by uniqueness. It thus transports the two numerical hypotheses, **not** necessarily the silting fan or the two-term complex.

For comparison, positive Cartan definiteness under *τ-tilting finiteness* of a symmetric trivial extension is credited to Hiramae, Proposition 3.2, in [Aihara, arXiv:2511.06695v1](https://arxiv.org/abs/2511.06695v1), TeX lines 206–219. Here one tests an individual integral class, permits a nonidentity Nakayama permutation, and assumes only integral coverage for the positive-definiteness conclusion.

## A class in which E-finiteness forces representation-finiteness

Let B be a connected piecewise hereditary finite-dimensional algebra. For r≥1 let Rᵣ(B) be its r-fold repetitive orbit algebra (the repetitive algebra modulo the rth power of the level translation). Then **for every self-injective A derived equivalent to Rᵣ(B), the following are equivalent:**

* A is E-finite;
* A is brick-finite;
* A is representation-finite;
* B is piecewise hereditary of Dynkin type.

In the other cases the test above supplies a missing integral class for A and hence a common-weight brick family. The ranks and the number of levels are unrestricted. For r=1 this concerns the symmetric trivial extension B⋉DB, not B itself.

To check the calculation, take basic B. The projectives have the labels of B in each of r cyclic levels. Within a level take the morphisms of proj B, and from each level to the next add the duals of the reverse B morphisms. Products of two dual entries are zero; composition with the B entries is the dual bimodule action. For r=1 both sorts of entries occur in the same block. Evaluation identifies the dual Hom out of a label with Hom into its copy at the next level; hence the Nakayama action translates levels (or its inverse under reversed indexing). For any x in the projective lattice of B, the vector g=(x,…,x) is fixed and

    q_R(g) = r χ_B(x,x) + r χ_B(x,x) = 2r χ_B(x,x).

Outside Dynkin type, there is a nonzero integral x of nonpositive Euler square. Indeed a hereditary model is either the representations of an acyclic quiver or the coherent sheaves of a weighted projective line; see the [piecewise hereditary proof and its sources](2026-11-18-161635-stable-brick-brauer-thrall-for-piecewise-hereditary-algebras.md). In the non-Dynkin quiver case the symmetrized Tits form is not positive definite by the Dynkin diagram criterion. The rational-form argument above supplies an integral vector. On a weighted line an ordinary skyscraper simple has nonzero class (Euler pairing one from the structure sheaf), endomorphism dimension one and first self-extension dimension one, hence square zero. Transport the class through the hereditary equivalence; B has finite global dimension, so its class is an integral projective class. Transport g from Rᵣ(B) to A by the first result. For instance for the three-arrow Kronecker base the difference of its two projective classes has square 1+1−3=−1; the repeated difference gives square −2r in every such model.

In Dynkin type, R₁(B) is representation-finite (the classical trivial-extension theorem; Aihara, cited above, TeX line 690 and its reference to Theorem 5.2). So is Rᵣ(B): push a representation down by summing its spaces over cyclic levels, then pull it up by copying spaces and using the prescribed degree of each B or dual arrow. The pull-up splits as the direct sum of all level translates of the original module: the difference between the internal summand index and the external level is preserved by each arrow. Thus each indecomposable upstairs occurs among the summands of pull-ups from the finite indecomposable list downstairs. No division by r is involved. Derived equivalent self-injective algebras are stably equivalent (Rickard; see [Dugas, arXiv:1110.1679v2](https://arxiv.org/abs/1110.1679v2), introduction, TeX line 122). Indecomposable nonprojectives remain indecomposable and distinct in the stable category by Krull–Schmidt. With only finitely many indecomposable projectives this gives representation-finiteness of A. Representation-finiteness implies brick-finiteness, and brick-finiteness gives completeness of the two-term fan. This proves the equivalences.

## The positive-definite case

Suppose A is weakly symmetric, i.e. self-injective with identity Nakayama permutation. Under E-finiteness the whole Cartan quadratic form is positive definite. If λ>0 is its smallest eigenvalue in the projective basis, then every indecomposable two-term presilting U satisfies

    λ ‖[U]‖² ≤ dim End_K(U).

This uses the same νU≅U argument, not any hypothesis on the ordinary endomorphism ring of its cokernel. There are only finitely many such U below any prescribed endomorphism dimension. In particular E-finiteness implies brick-finiteness if the basic endomorphism algebras of two-term tilting complexes have bounded Cartan diagonals. Each indecomposable presilting completes to two-term silting; in this case the completion is tilting by the same duality. The Cartan diagonal at its summand is exactly dim End_K(U). Thus the hypothesis covers, in particular, weakly symmetric A for which its derived equivalence class has bounded dimensions of basic algebra representatives. In a weakly symmetric E-finite counterexample, the largest Cartan diagonal must tend to infinity along every sequence of distinct basic two-term silting complexes: otherwise infinitely many would be assembled from one finite list of summands.

There is no bound here on those diagonals from A alone. Positive definiteness is insufficient by itself: for example Aihara's four-vertex example (same source, TeX lines 645–669) has a trivial extension with positive definite Cartan form and an extended-Dynkin hereditary quotient. Nor can an arbitrary algebra be replaced for free by its trivial extension: the base of that example is already τ-tilting finite. These are obstacles to extending the argument to general Demonet, not counterexamples to it.
