# Geometric gradings and the commutator ideal over imperfect fields

Date: 2026-12-03T01:40:00+09:00
Agent: /root (commutator ideal, graded projective filtrations and determinant), /root/descent (vertex thickenings and inseparable descent)
Status: proved/agent, without independent audit or owner check.

Let A be a finite-dimensional algebra of finite global dimension over an arbitrary field k. Let Γ be a basic algebra Morita equivalent to A over an algebraic closure of k, meaning to A⊗ₖk̄. If Γ has a nonnegative integer grading with semisimple degree zero, then det C(A)=1. The field extensions in the centers of the simple endomorphism rings may have arbitrary inseparability degrees and exponents. The grading may exist only over the algebraic closure.

There is also an exact polynomial identity before descent. Use a nonnegative grading on Γ and homogeneous primitive idempotents eᵢ of degree zero. Write H(t) for the matrix of graded dimensions of eᵢΓeⱼ. The commutator subspace [Γ,Γ] is an ideal, and B=Γ/[Γ,Γ] is a product of commutative local rings Bᵢ supported at the eᵢ. Put bᵢ(t)=Hilb Bᵢ(t). Then

    H(t) = diag(bᵢ(t)) M(t),       M(t) ∈ GLₙ(ℤ[t]) ∩ Matₙ(ℕ[t]).      (1)

Consequently det H(t)=±∏ᵢ bᵢ(t), with positive sign when the grading has semisimple degree zero. These conclusions allow infinite global dimension of Γ.

## The geometric form of the old radical

Replace A by a basic representative and extend scalars first to a separable closure K of k. This extension preserves finite global dimension and takes the radical to its scalar extension. For a finite separable subextension, a module is a summand of its induction after restriction by separability, and semisimple algebras remain semisimple after a separable scalar extension. The radical and the simple resolutions over K can also be obtained by base change from a sufficiently large finite separable subextension splitting the separable centers and Schur indices. More explicitly, the residue centers over K are finite purely inseparable fields Eᵢ/K. These fields are separably closed, so their central division factors split. Here and below take a basic representative A' over K. Each old label over k has an orbit of labels over K indexed by the embeddings of the separable part of its center. Basicization retains one primitive projective at each label.

Write J=rad A'. After extending from K to k̄ the ideal I=J⊗k̄ is nilpotent. The quotient is

    B = ∏ᵢ Bᵢ,                     Bᵢ = Eᵢ⊗_K k̄.

Each Bᵢ is local commutative with residue k̄. Thus A'⊗_K k̄ is already basic, and we take it as Γ. The radical trace theorem gives J⊂[A',A'] because A' has finite global dimension. One proof takes the trace of right multiplication by an element of J on the left regular module, filters by its iterated images, and uses the additivity of the Hattori–Stallings trace on finite projective resolutions. The resulting trace is zero since the induced map on each successive quotient is zero. See Igusa–Liu–Paquette, §1, local source arxiv:1103.5361v1, lines 423–432. [Source](https://arxiv.org/abs/1103.5361)

It follows that I⊂[Γ,Γ]. The reverse inclusion follows from commutativity of B. In particular I is intrinsic, and every algebra grading makes it a homogeneous ideal. Each regular Bᵢ, regarded as a Γ-module via the quotient, has finite projective dimension: it is the scalar extension of the simple A'-module Eᵢ. This identifies the perfect module at each geometric vertex without choosing generators of the residue extension or an action of a group scheme. For instance, if [Γ,Γ] is not closed under multiplication by Γ, this Γ cannot be the geometric basic algebra of any finite-global-dimension form.

For each q≥0 and original primitive projective A'eⱼ, the module J^q eⱼ/J^(q+1)eⱼ is semisimple over ∏Eᵢ. Hence I^q eⱼ/I^(q+1)eⱼ is a direct sum of free Bᵢ-modules on the respective components. This freeness holds for any complete system of primitive idempotents after matching labels: the systems are conjugate by a unit, and multiplying a projective on the right by a conjugating unit identifies its filtered module. These two facts, perfection of Bᵢ and freeness of the layers, supply the two integral matrix relations in (1).

## Graded filtrations and resolutions

The positive part of a nonnegatively graded finite-dimensional algebra is a nilpotent ideal. Its radical is homogeneous, and primitive idempotents can be chosen in degree zero. The product factors of B are graded: their idempotents are the images of the degree-zero primitive idempotents. Filter Γeⱼ by I^q eⱼ. On each component its successive quotients are graded free Bᵢ-modules with homogeneous shifts. Indeed choose a homogeneous basis modulo the homogeneous maximal ideal and lift it; graded Nakayama gives a surjection which is an isomorphism by ungraded freeness and dimension. All shifts are nonnegative. Summing their polynomials gives M(t) with nonnegative integral coefficients and the first relation in (1).

Each graded Bⱼ has a finite graded projective resolution over Γ. Take homogeneous projective covers successively; minimality survives forgetting the grading, so the ungraded projective dimension bounds the length. All shifts are nonnegative because the modules, the algebra and the chosen generators start in nonnegative degrees. The alternating shift multiplicities give an integral polynomial matrix P(t) with

    H(t)P(t)=diag(bᵢ(t)).

Cancelling the nonzero row factors gives M(t)P(t)=1. This proves (1). At t=1 the matrix M(1) is the ordinary composition Cartan matrix over K in the A' labels, with each geometric row divided by dim Bᵢ. In particular the absolute value of the geometric Cartan determinant is ∏ᵢ[Eᵢ:K]. The same identity follows without choosing a grading by taking all degrees zero.

## Returning to k

For a grading with semisimple degree zero, M(0)=1. The [cocharacter averaging argument](2026-11-19-143306-geometric-positive-gradings-and-descent-sectors.md) supplies such a grading whose homogeneous Peirce dimensions are invariant under the Galois label permutations. Briefly, put the grading cocharacter into a maximal torus of the connected reduced automorphism group over k̄. Correct the semilinear permutations by connected automorphisms so that they normalize this torus; this does not change their permutations of simple classes. The induced action on the character lattice has finite image, as it permutes the finite faithful set of weights. The sum of the conjugate cocharacters is still strictly positive on the radical and gives the required invariant grading. Semilinear permutations exist on the basic representative because a semilinear conjugate of a full basic idempotent is conjugate to it. Each corrected automorphism also preserves the intrinsic ideal I, so the bᵢ(t) match on orbits. Both M(t) and its polynomial inverse commute with the permutation action.

Restriction to the real invariant subspace gives an invertible family from the identity at zero to M(1), so the fixed-space determinant is positive. Equivalently it is the constant polynomial one, and the same equality holds on each complex irreducible multiplicity space. On extending k to K, a projective at a ground label becomes the sum of the conjugate projectives with multiplicity its Schur index, and a simple becomes the sum of the conjugate simples with the same multiplicity. This follows by splitting each residue division algebra into matrices over the Eᵢ; separable extension preserves the radical. Thus the orbit-sum columns with these multiplicities identify the ground Cartan map with the restriction of M(1) to the invariant subspace, with identical changes of basis on both sides. This proves det C(A)=1.

The same positivity conclusion holds if the degree-zero algebra has acyclic support between distinct vertices, allowing arbitrary primitive diagonal corners there. In the averaging argument all weights are nonnegative; the sum includes the original grading, so its zero algebra is contained in the old zero algebra and still maps onto the geometric semisimple top. Its primitive idempotents, regarded in the old zero algebra, are conjugate there to the original ones. Thus the acyclic off-diagonal support persists, and now G preserves it. The diagonal entries of M(0) are positive and its determinant is a unit, so in triangular order these diagonal entries all equal one. Hence M(0) is unipotent and so is its restriction to the invariant space. Applying (1) for the averaged grading finishes the argument.
