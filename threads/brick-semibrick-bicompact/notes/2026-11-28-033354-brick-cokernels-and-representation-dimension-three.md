# Brick cokernels and representation dimension three

Date: 2026-11-28T03:33:54+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let A be a finite-dimensional algebra over an algebraically closed field of any characteristic. Fix finite A-modules X,Y. On the open subset of Hom(X,Y) consisting of monomorphisms write C_f=Y/fX. If A is not strictly wild, then either there is at most one brick cokernel up to isomorphism, or, with finitely many exceptions, the brick cokernels are parametrized without repetition by one open subset of the affine line. The family gives a Schur-embedding from a localization of k[t] in the sense of [Carroll and Chindris, §2](https://arxiv.org/abs/1407.7775v1).

In particular every algebra of representation dimension at most three is Schur-tame or strictly wild. This gives a case of the dichotomy attributed to Ringel by [Bodnarchuk and Drozd, introduction](https://arxiv.org/abs/0903.4374v2). For Démonet, the significance of the one-step presentations is that a brick over an E-finite algebra has a rigid presentation whenever the quotient map is a right approximation. Its multiplicities then satisfy an explicit quadratic equation.

## Extending maps across two quotients

Let V be the open set of monomorphisms and suppose it contains a point with nonzero brick cokernel. Over V the quotients form a vector bundle with A-action. Write p_g:Y→C_g for the quotient. For each h:X→Y there is a cross extension in Ext¹(C_f,C_g), obtained by pushing the defining sequence of C_f out along p_g h. It splits precisely when there is an A-map L:Y→C_g such that

    L f = p_g h.

Two solutions differ by a map through C_f. If Hom(C_f,C_g)=0, a solution is unique. In local vector-bundle coordinates impose A-linearity on L and the displayed equality as a single linear system on all k-linear maps Y→C_g. Its coefficient matrix has full column rank at each such pair. Solvability there is closed, and a solution, wherever it exists throughout the open, is regular by solving on maximal minors.

Suppose one h gives a nonsplit extension at a pair with zero Hom. These two properties hold together on a dense open of V². Choose six brick points such that all ordered pairs of distinct points lie in this open. This is possible by irreducibility of V⁶ and density of the brick locus. The six bricks are mutually Hom-orthogonal. The five nonzero extension classes from the last five to the first embed representations of the five-subspace quiver fully and exactly, by taking the corresponding extensions of sums of the six bricks. Orthogonality identifies the submodule layer, makes the lift of maps between the two layers unique, and comparison of extension classes imposes the five arrow equations. The two coordinate inclusions, the diagonal and the graphs of two operators in a doubled vector space embed modules over the free algebra on two generators. Thus A is strictly wild. The construction and its precursors are detailed in the [fixed-ends extension argument](2026-11-28-030624-a-single-brick-extension-detects-strict-wildness.md).

Assume now that A is not strictly wild and fix a brick point f. In a neighborhood of f every nonzero map C_f→C_g is invertible. Indeed projectivize the vector space of maps in local coordinates and project the closed incidence of singular A-maps. It misses f since C_f is a brick. Thus Hom(C_f,C_g) is zero off the isomorphism locus in this neighborhood. Take a basis h_j of Hom(X,Y). Off the isomorphism locus the unique solutions L_j for h_j satisfy

    Σ_j (f_j−g_j)L_j = p_g.

In fact p_g(f−g)=p_g f, and both sides are A-linear. If the isomorphism locus had local codimension at least two at f, trivialize the quotient bundle and extend the L_j across that locus by normality of the smooth parameter space. Evaluation at f gives 0=p_f. This proves that every point of the isomorphism locus lies on a component of codimension at most one. Isomorphism loci are relatively closed in the brick locus since all brick orbits in the given representation variety have the same dimension. Hence, if there is more than one isoclass, every one of these loci is a pure divisor in the brick locus. This last statement follows by taking a point of each component away from all other components.

In the latter case the saturation in the variety of A-actions admits on an invariant dense open a generically free PGL quotient of dimension one. To obtain the saturation use frames of the quotient bundle and the associated map to the variety of actions. The induced rational map from V to the orbit space has the isomorphism loci as fibres on its domain. It restricts nonconstantly to a line, so the quotient curve is rational by Lüroth. The generic PGL-torsor splits by Tsen. On an open of the affine line a section gives actual A-modules, one per retained orbit. Each omitted isoclass contains a component of the closed complement of its preimage in the brick locus, since it is a divisor there. This leaves finitely many exceptions. The derivative of the section maps to the identity on the tangent line to the quotient, so each first jet is nonsplit even in positive characteristic. The length-category argument for a [Schur-embedding on a rational quotient curve](2026-11-28-030741-one-parameter-families-of-brick-extensions-with-prescribed-ends.md) now applies: it gives full faithfulness on each primary category and reflection of isomorphisms across their finite sums.

For E-finite A there are finitely many bricks in each dimension vector. The nonempty open brick locus in V is irreducible and its isomorphism loci are relatively closed, hence all its cokernels are isomorphic. Conversely the [three-brick test](2026-11-28-014340-short-exact-sequences-of-bricks-detect-kronecker-embeddings.md) gives a pencil of monomorphisms with varying brick cokernels in every E-infinite algebra. The existence of two different brick cokernels for one X,Y therefore characterizes E-infinitude.

## A brick at any position of a sequence with repeated terms

For each fixed m≥2, A is strictly wild if and only if some brick is the cokernel of a monomorphism Xᵐ→Yᵐ. The dual statement holds for the kernel of an epimorphism. Together with the [criterion for the middle term](2026-11-28-030624-a-single-brick-extension-detects-strict-wildness.md) this covers all three positions in a short exact sequence.

For sufficiency let GL_m act on the parameter matrices by simultaneous conjugation. The action on the quotient bundle has central weight one. If A were not strictly wild, the generic quotient of its saturated family would have dimension at most one by the codimension bound just proved. Tsen gives a representative over its function field, also in dimension zero. Shrink to a nonempty invariant open of the parameter space over which the representative pulls back to a family of the same isoclasses. The Hom from that family to the tautological quotient is a GL_m-linearized line bundle of central weight one. It is trivial as a line bundle since the parameter space is open in an affine space. At one point the action in a trivialization is an invertible regular function on GL_m, hence a constant times a power of the determinant. On scalar matrices the exponent would give ma=1 for an integer a. This is the same central-character argument as for a repeated extension and rules out m≥2. Conversely, in the three-arrow Kronecker quiver take the representation on (kᵐ,kᵐ) with arrow maps the identity, a diagonal matrix with distinct eigenvalues, and a cyclic permutation. It is a brick and the kernel of its epimorphism from m copies of the source projective is 2m copies of the sink simple. A fully faithful exact embedding preserves this sequence. Duality exchanges the kernel and cokernel criteria since the opposite three-arrow Kronecker quiver is isomorphic to the original one.

## One-step approximations

Write add G for the summands of finite sums of a fixed finite module G. Suppose

    0 → X →ᶠ Y →ᵖ B → 0,       X,Y∈add G,

and every map G→B factors through p. The latter condition says that p is a right add G-approximation. It is open in the space of monomorphisms X→Y. Indeed it is equivalent there to dim Hom(G,C_f)=dim Hom(G,Y)−dim Hom(G,X), the smallest possible value. Equivalently Ext¹(G,f) is injective. For fixed X,Y, every approximation with given cokernel B is in one Aut(X)×Aut(Y)-orbit. A right approximation from Y is the direct sum of the minimal one and a zero map on a complementary summand. Its isomorphism class as a map to B is therefore determined by Y and B, and its kernel inclusion is determined as well.

Write G=⊕G_i with pairwise nonisomorphic indecomposables, using one copy of each. Put g=[Y]−[X] in the split Grothendieck group of add G and q_G(g)=Σ_ij g_i g_j dim Hom(G_i,G_j). If B is a brick, its orbit has codimension 1−q_G(g) in Hom(X,Y). Indeed the algebra of endomorphisms of f maps onto End B=k and its kernel consists of the pairs (h f,f h) for h:Y→X. Its group of units is open. Subtracting the orbit dimension gives the formula. It also gives

    dim Ext¹_Γ(HB,HB) = 1−q_G(g),

where Γ=End_A(G) and H=Hom_A(G,−) takes values in right Γ-modules. In fact HB has projective resolution HX→HY from the given approximation. The natural map End B→End_Γ HB is an isomorphism: a map on HB lifts on the projective terms, and Yoneda on add G turns the lift into a map of presentations. Conversely endomorphisms of B killed by H vanish since p is an epimorphism from add G. Taking the Euler characteristic of the projective resolution gives the equality.

Consequently, at E-finiteness every such brick has q_G(g)=1 and HB is rigid. In non-strictly-wild type q_G(g) is either zero or one. One obtains these conclusions by intersecting the brick isomorphism locus with the open approximation locus, where it is precisely the orbit just computed. If p is right minimal in the E-finite case, then X and Y share no indecomposable summand. Indeed f is radical by minimality of p. The open orbit means End(Y)f+f End(X)=Hom(X,Y), using the smooth stabilizer given above. A shared summand would supply a nonradical map.

For each fixed dimension of B the minimal approximations use only finitely many term pairs. The source Y is a direct summand of G to the power dim Hom(G,B), since evaluation on a basis is a right approximation. Also dim X≤dim Y. If G is a generator-cogenerator and gl.dim End(G)≤3, every B admits this one-step resolution by Auslander's approximation criterion. In particular the kernel of the minimal right approximation belongs to add G. [Erdmann, Holm, Iyama and Schröer, Lemma 2.1](https://arxiv.org/abs/math/0210362).

It follows that under the representation-dimension hypothesis the rational curves from the first part cover all but finitely many brick isoclasses in each dimension, using finitely many curves, whenever A is not strictly wild. Strict wildness excludes Schur-tameness since the three-arrow Kronecker embedding supplies brick families with at least two independent parameters in a single dimension. In fact the conclusion needs only finitely many pairs of possible monic presentation terms per dimension for the bricks in question, allowing also the dual presentations.

## Canonical implications

The Schur-tame dichotomy is dimension by dimension. The open implication of Démonet can still fail these tests through an unbounded collection of isolated bricks in different dimensions. For one-step approximations their images under H must all be rigid of projective dimension at most one, and their minimal presentation multiplicities are determined by the integral vectors of value one.
