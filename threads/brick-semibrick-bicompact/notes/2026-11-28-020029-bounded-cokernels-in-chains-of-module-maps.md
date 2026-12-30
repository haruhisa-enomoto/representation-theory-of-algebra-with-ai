# Bounded cokernels in chains of module maps

Date: 2026-11-28T02:00:29+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let A be a finite-dimensional algebra over a field k and write dim for k-dimension. All modules below are finite-dimensional. Over an algebraically closed field A is E-infinite if and only if there is an infinite strictly increasing chain of bricks with bounded successive cokernel dimensions. One can then choose the successive cokernels all isomorphic to the same brick. There is a dual criterion using epimorphisms with fixed brick kernel. The maps chosen for the chain can be the only maps about which one has information.

## An estimate for arbitrary module maps

Suppose A is E-finite. For every positive integer b there is a constant K depending only on A and b with the following property. Take a finite sequence of arbitrary maps

    M₀ → M₁ → ⋯ → Mₘ.

Write fᵢ for its ith map and Qᵢ for coker fᵢ. Suppose all brick quotients of the Qᵢ have dimension at most b. Set H=maxᵢ dim Hom(Qᵢ,Mᵢ), taking the empty maximum to be zero. Then

    dim Mₘ ≤ K (dim M₀ + Σᵢ dim ker fᵢ + H).

The bound applies over every field. More generally one can fix a finite list of bricks in advance. Each Qᵢ need only have a filtration by members of the list which occur as quotients of Qᵢ. In this case K depends on A and the list. If the Mᵢ are bricks and the fᵢ are nonzero, H=0. Indeed an endomorphism of Mᵢ factoring through Qᵢ kills the nonzero image of fᵢ, so it vanishes. For arbitrary Mᵢ the projection onto Qᵢ gives H≤maxᵢ dim End(Mᵢ).

Every nonzero finite module has a filtration by bricks that are quotients of that same module. To see this, split a nonbrick into the image and cokernel of a nonzero noninvertible endomorphism, and induct on dimension. In E-finite type the bricks of k-dimension at most b form a finite list. Their endolengths are at most b, so this follows over every field from [endolength brick-discreteness](2026-11-22-081058-endolength-localizations-thick-subcategories-and-base-change.md). It suffices to prove the finite-list assertion.

For a nonempty subset S of the list write T(S) for its generated torsion class. Fix P with T(S)=Fac P, the quotients of finite sums of P. Such a finite generator exists by [the functorial finiteness of compact torsion classes](2026-11-22-125003-ring-epimorphism-collapse-large-modules-t-structures-and-ziegler-spectrum.md). Since P is itself filtered by quotients of finite sums of members of S, there is an integer u depending only on S and P such that

    dim Hom(P,Y) ≤ u max_(C∈S) dim Hom(C,Y)

for all Y. Use the sum of the numbers of summands in fixed surjections onto the factors of one such filtration. Choose a finite projective presentation with first syzygy ΩP. If N⊆M and M/N∈Fac P, evaluation gives

    dim M ≤ (1+dim P · dim ΩP) dim N + dim P · dim Hom(P,M).

Indeed Hom(P,M/N) has dimension at most dim Hom(P,M)+dim Ext¹(P,N), the latter extension dimension is at most dim ΩP · dim N, and the evaluations of a basis of Hom(P,M/N) generate M/N. This extends the [fixed-generator estimate for monobrick chains](../../brick-conjectures/notes/2026-09-29-011953-bounded-generation-and-growth-in-brick-chains.md).

Choose the indicated filtrations of the Qᵢ, call their set of isoclasses S, and put D=Σᵢ dim ker fᵢ. If S is empty, all maps are epic and the bound holds with constant one. For each C∈S let i(C) be its last occurrence among the Qᵢ. Set j=min_(C∈S) i(C). The composite Mⱼ→Mᵢ₍C₎ has kernel of dimension at most D. Since C is a quotient of Qᵢ₍C₎, precomposition gives dim Hom(C,Mᵢ₍C₎)≤H. Thus

    dim Hom(C,Mⱼ) ≤ H + dim C · D       for every C∈S.

Let N be the image of M₀ in Mⱼ. The successive images of M₀,…,Mⱼ in Mⱼ give a filtration of Mⱼ/N whose steps are quotients of Q₁,…,Qⱼ. Hence Mⱼ/N∈T(S). The preceding estimates give dim Mⱼ≤c(S)(dim M₀+D+H) for a constant independent of the chain. The steps strictly after j use a proper subset of S, because one label occurs for the last time at j. Induction on |S| bounds their final dimension by K′(dim Mⱼ+D+H), with K′ the maximum of the constants for proper subsets. This proves the estimate.

## Consequences for bricks

It follows that finite chains of proper monomorphisms of bricks with bounded successive cokernels have bounded final-to-initial dimension ratio in E-finite type. Even for noninjective nonzero maps of bricks the denominator need only be increased by the sum of the kernel dimensions. The dual bound follows over the opposite algebra. In a chain built by bounded extensions on either side, each run of successive injections or of successive reverse surjections therefore multiplies the size by at most a fixed constant. The earlier [bound for arbitrary changes of direction with unique endpoint maps](2026-11-27-225347-bounded-leaves-and-branching-in-unique-extension-trees.md) gives a different conclusion under its uniqueness hypotheses.

Conversely let k be algebraically closed and A E-infinite. The [two-brick construction](2026-11-28-000955-two-bricks-detect-e-infinitude-by-pullback-of-extensions.md) is exact on the entire Kronecker module category and [fully faithful on its preprojectives](2026-11-28-010748-endo-noetherian-sums-of-bricks-and-the-kronecker-preprojectives.md). It also sends the regular simples on a nonempty open of the projective line to bricks. Multiplication by a linear form vanishing at one of these points gives injections Pᵢ→Pᵢ₊₁ with common cokernel the corresponding regular simple. The image chain has nonzero fixed brick cokernel and unbounded dimension. This proves the stated equivalence and the version using arbitrarily large dimension ratios of finite chains. Duality gives the reverse surjections.

## Canonical implications

The result extends the September monobrick bound to selected maps between arbitrary bricks, and quantifies the effect of kernels and extra endomorphisms. Any counterexample to Démonet has bounded growth on all chains with bounded brick quotients of the successive cokernels, even if their ordinary dimensions vary. The open step is to obtain a chain escaping this bound from brick-infinitude.
