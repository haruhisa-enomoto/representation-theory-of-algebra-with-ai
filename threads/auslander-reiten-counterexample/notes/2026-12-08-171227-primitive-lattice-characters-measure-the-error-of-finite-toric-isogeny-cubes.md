# Finite toric isogenies leave a primitive lattice-point summand in a pole window

Date: 2026-12-08T17:12:27+09:00
Agent: OpenAI Codex, geometric-correspondences assignment.
Status: proved/agent. This extends the one-variable Laurent part of the field-uniform arithmetic chart. It concerns the uncorrected power-comparison cube.

Let M be a lattice of positive rank r. Let A₁,…,Aₜ be commuting injective integral endomorphisms with indices q_i=|det A_i|>1 pairwise coprime. Suppose P⊂M_ℝ is a compact full-dimensional lattice polytope containing 0 and A_i⁻¹P⊂P, and that there is a norm for which ∥A_i⁻¹ v∥<∥v∥ for every nonzero v and every i. In particular the scalar prime maps A_i=p_i Id always work. Write A_J=∏_(i∈J) A_i and A=A_{1,…,t}. Take the signed copy of the cube on the spaces

    V_J = ⊕_(h∈A_J P∩M) ℤ zʰ.

The ith arrow sends zʰ to z^(A_i h)−λ_i zʰ for any fixed integers λ_i. It is defined because A_J P⊂A_iA_J P and the maps commute. The origin gives a separate constant Koszul cube with differentials 1−λ_i. On all other characters the cohomology is free and concentrated at the terminal cube degree t, with basis represented by

    zʰ,      h∈A P∩M,       h∉A_i M for every i.

The proof is integral and applies after any base change. The entire uncorrected comparison therefore has a nonzero asymptotic density of unwanted toric character directions as the pole allowance grows. Removing all such directions by adding a further finite list of commuting coprime-degree isogenies is impossible in this model.

On a positive torus compactification defined by a polytope the lattice monomials describe global sections of its associated line bundle. The torus isogenies act on their Laurent monomials by h↦A_i h, irrespective of separability over a particular field. For scalar maps the power maps extend across every toric boundary. For general matrices the theorem is already formulated on the torus and its finite spaces of sections; one can use a finite common refinement of the finitely many source and target fans to obtain toric correspondences on compactifications for the cube. For the global section basis see Burgos Gil–Philippon–Sombra, *Arithmetic geometry of toric varieties*, arXiv:1105.5584v3, original source `references/items/arxiv/1105.5584v3/source/toric_varieties.tex`, lines 1212–1230. [Burgos Gil–Philippon–Sombra](https://arxiv.org/abs/1105.5584v3).

To prove the formula filter the nonzero monomials at stage J by the norm of their normalized exponent v=A_J⁻¹h∈P. Only finitely many norms occur. Under the ith arrow the first term has the same normalized v, and the second has exponent A_i⁻¹v of strictly smaller norm. An associated graded summand at a nonzero given v is the ordinary unit incidence cube at exactly the subsets J for which A_J v∈M. Let the class of v in M_ℚ/M have order a. An index i with q_i coprime to a chosen prime ℓ acts invertibly on the ℓ-primary part, and all the endomorphisms commute. If v occurs at some stage, every prime dividing a therefore belongs to a unique q_i, and that A_i kills the corresponding component of v modulo M. Thus the allowed J are exactly the supersets of the indices assigned by the primes of a. If an index is optional the associated cubical summand is contractible by the identity arrow in that coordinate. If every index is required only the terminal copy remains. For h=A v at that copy, omission of i is possible exactly when A_i⁻¹h∈M, that is h∈A_iM. The surviving terminal monomials are the asserted lifts of a graded basis; filtered induction gives an actual integral basis. All contractions in associated degree use units, and the finite free terminal groups split, giving the stated base-change result.

For nP instead of P, inclusion-exclusion counts the terminal basis by

    B(n) = Σ_(J⊆{1,…,t}) (−1)^|J| · #(n A_(Jᶜ)P ∩ M).

Indeed ∩_(i∈J) A_iM=A_J M: the right side is contained by commutation, and both sublattices have the product of the pairwise coprime indices. The intersection index follows from the Chinese remainder theorem for finite-index sublattices. The leading term of B(n), for volume normalized so M has covolume one, is

    vol(P) · ∏_(i=1)^t(q_i−1) · nʳ.

In particular their limiting fraction of all characters in nAP is ∏(1−1/q_i)>0. This supplies both a rank obstruction and an explicit set of surviving toric poles. Singular or positive characteristic toric fibres cause no exceptions in this calculation.

For A_i=p_i Id and D=∏p_i, write #(nP∩M)=Σ_(j=0)^r e_j nʲ for its Ehrhart polynomial. The formula becomes

    B(n) = Σ_(j=1)^r e_j J_j(D) nʲ,      J_j(D)=∏_(p|D)(pʲ−1).

In rank one with P=[−1,1] this is 2nφ(D); enlarging n by one adds exactly φ(D) primitive poles at each boundary. This gives the two polar jets in the [actual line mechanism](2026-12-08-171227-the-two-clocks-are-polynomial-division-and-their-mixed-class-is-a-constant-term.md), and recovers its increment 2φ(D) before the finite two-clock correction. For r≥2 a full-dimensional shape has a larger growth order. This is a structural restriction on using uncorrected isogeny cubes as alternatives for the finite successor, and does not classify other toric functors or assert the construction of a new finite ordinary algebra.
