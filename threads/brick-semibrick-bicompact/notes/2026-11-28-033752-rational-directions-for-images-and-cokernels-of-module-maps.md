# Rational directions for images and cokernels of maps between fixed modules

Date: 2026-11-28T03:37:52+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let A be E-finite over an algebraically closed field k of arbitrary characteristic. Fix two finite lists of finite modules U_i,V_j. For a vector v=(a_i,b_j) of nonnegative integers consider maps

    f: ⊕ U_i^{a_i} → ⊕ V_j^{b_j}.

Write |v| for the sum of the coordinates. The rank defect s(f) is the largest k-linear rank in this entire Hom space minus rank(f). Fix either the operation im or the operation coker throughout.

**Theorem.** Suppose B_l is a brick obtained by the chosen operation on f_l, |v_l| tends to infinity, and dim B_l≥c|v_l| for a fixed c>0. If v_l/|v_l| tends to a rational point, then

    liminf s(f_l)/dim B_l > 0.

In particular an unbounded sequence of bricks with minimal one-step right approximations by a fixed add G has no rational accumulation direction among its normalized ordered term multiplicities. Dually the assertion holds for one-step left approximations. For arbitrary bricks there is a conclusion with no approximation hypothesis. Compose a projective cover of each brick with its inclusion into its injective envelope. Along any sequence with convergent rational normalized top and socle multiplicities, the ranks of these maps fall short of the maximal ranks by at least a positive proportion of the brick dimensions.

## Repeating the source and target

Fix modules U,V and write a generic map Uᵐ→Vᵐ as Σ h_j⊗Z_j for a basis of Hom(U,V) and independent generic m-by-m matrices. Consider the open of maximal rank, where both images and cokernels are A-module vector bundles. If the chosen generic output C is nonzero and m is prime to the characteristic in positive characteristic, then

    dim End_A(C) ≥ m².

Here and below a generic dimension is the value on a nonempty Zariski open. For completeness consider two independent copies of the same parameter space. Model their generic matrices in two independent central division algebras D₁,D₂ of degree m whose tensor product D₂⊗D₁^op is division. One can use the two independent symbol algebras over four successive Laurent variables in the [generic matrix rank argument](2026-11-18-084402-rank-approximation-and-top-socle-specialization.md). Their pure basis monomials have distinct valuations modulo the integral value group, also after replacing one factor by its opposite. Adjoin independent central coefficients for each entry in a basis of each division algebra. These purely transcendental extensions preserve the division properties. After passing to a common splitting field of the original symbols the substitutions are ordinary independent generic matrices by invertible linear changes of variables.

Before splitting, the matrix with entries in D_i acts on free right D_i-spaces. Its image and cokernel are right vector spaces over D_i carrying the action of A. Choose bases there. After splitting, the matrices for the A-action on the corresponding ordinary generic output are the split block matrices in these bases, up to changes of basis. In detail the Morita functor cuts down a right module over the split matrix algebra by a primitive matrix idempotent, and this functor commutes with images and cokernels. The two outputs have the same generic dimension vector. Their intertwiner equations, upon vectorization, are a block matrix over D₂⊗D₁^op. Row reduction over this division algebra shows that the ordinary generic mixed Hom dimension is divisible by m². Nonzero outputs of the same vector have nonzero Hom by the [equal-class criterion for E-finiteness](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md), so the mixed dimension is at least m². Equivalently one can check nonvanishing first at k-points of the nonempty open realizing the generic value. Upper semicontinuity on the maximal-rank locus gives the diagonal bound. No existence assumption at the scalar size is needed.

## Changing multiplicities

Write D for the largest dimension of any fixed U_i or V_j. For two multiplicity vectors v,w at distance δ=‖v−w‖₁, choose one generic block matrix with the coordinatewise maximum multiplicities for domain and target. Restrict to the two indicated domains and project onto the indicated targets. Both resulting matrices are individually generic since each block projection from the common affine parameter space is surjective.

Their cokernels have a common quotient with losses of at most Dδ on each side. Indeed project to the coordinatewise minimum target and divide by the projected image of the entire maximum domain. The two losses come from omitted target summands and additional images of domain summands. For images, project both images to the minimum target, killing at most Dδ dimensions. Each projected image contains the projected image of the minimum domain, of codimension at most Dδ. All of these subspaces and maps are A-linear.

If S⊂T has codimension t then the absolute difference of their endomorphism dimensions is at most (dim A+2)t dim T. Preserving S imposes at most t dim S linear conditions on End T, and restriction then has kernel of dimension at most t dim T. Conversely extend endomorphisms of S by zero on a vector-space complement. Commuting with a basis of A on the complement imposes at most (dim A)t dim T conditions. The same estimate holds for a quotient by duality. It follows in both constructions that the two generic outputs have endomorphism dimensions differing by at most K(|v|+|w|)δ, for K depending only on A and the fixed lists. Their dimensions differ by at most 4Dδ.

A special f at v can also be compared with the generic output there. Let r be the maximal rank and take the closure of the graph of the generic image in Hom times the Grassmannian of r-dimensional subspaces of the target. Its projection to Hom is surjective by properness. Over f there is an A-submodule L of dimension r containing im f, since both incidence conditions are closed. On the graph closure the tautological module, or its quotient in the constant target, has endomorphism dimension at least the generic value by upper semicontinuity. At f the respective module is L or the quotient by L. The first contains im f and the second is a quotient of coker f, with exactly s(f) dimensions of difference. Hence the endomorphism dimension of the actual output at f is at least the generic endomorphism dimension minus K′|v|s(f) with K′ depending only on A and the lists. Its dimension differs from the generic output by s(f).

## Rational limits and approximations

Suppose the limiting direction is d/|d| for a nonzero integral vector d. Choose m_l within two of |v_l|/|d|, prime to the characteristic when needed, and put w_l=m_l d. Thus ‖v_l−w_l‖₁=o(|v_l|). If the claimed positive lower limit failed, some subsequence would have s(f_l)=o(|v_l|), since dim B_l≤D|v_l|. The generic output at w_l has positive dimension for all sufficiently large l by the dimension comparisons and dim B_l≥c|v_l|. The repeated-source estimate applies with the fixed terms at d. Transferring it to the actual output twice gives

    dim End B_l ≥ m_l² − o(|v_l|²).

This contradicts dim End B_l=1, since m_l/|v_l| tends to 1/|d|>0.

For a minimal one-step right approximation X→Y→B as in the [presentation theorem](2026-11-28-033354-brick-cokernels-and-representation-dimension-three.md), dim X≤dim Y≤(dim G)² dim B. This gives the required linear bound on term multiplicities, and the rank defect is zero by monicity. For a projective cover and injective envelope the multiplicities are precisely the top and socle multiplicities after passing to a basic algebra. Their sum is at most 2 dim B. Their composite has image B, so the theorem applies independently of the homological dimensions of B.

For example, fix a finite G and consider minimal one-step approximations whose terms use specified disjoint sublists of indecomposable summands. At E-finiteness the [quadratic form](2026-11-28-033549-indices-of-bricks-for-an-auslander-generator.md) has value one on the signed index. Thus an unbounded such collection requires an irrational isotropic limit in that sign orthant. If its only nonzero real isotropic directions there are rational rays, the collection of brick cokernels is finite. In particular the conclusion holds when the restricted form is positive definite or positive semidefinite of corank one, or for an indefinite binary form of square discriminant. This version does not require G to contain any injective.

## Canonical implications

The condition on the maps from projective covers to injective envelopes holds for every hypothetical counterexample to Démonet. The proof leaves open both irrational limiting profiles and positive relative rank defects. For one-step approximations the latter alternative is absent. The possible irrational directions are also subject to the index and coindex equations when both approximations exist.
