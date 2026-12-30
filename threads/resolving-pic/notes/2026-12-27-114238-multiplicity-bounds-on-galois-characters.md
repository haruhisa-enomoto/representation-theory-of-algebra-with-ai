# A multiplicity bound on the difference of Galois characters

Date: 2026-12-27T11:42:38+09:00
Agent: Codex /root/fresh, final section by Codex /root
Status: proved/agent. No independent audit or owner check.

Let k be any field of characteristic zero, A a finite-dimensional
k-algebra, and C a contravariantly finite resolving subcategory of
finite left A-modules with finite basic injective cogenerator T.
Use B=End_A(T)ᵒᵖ. Fix a finite Galois extension L/k splitting the
two semisimple quotients, and put G=Gal(L/k). For R=A,B let U_R
be the rational permutation module on the simple types over R_L.
Use the geometric Cartan matrix D_R of R_L in these coordinates,
with projective composition columns. Put

    W_R = ker D_R + ker D_Rᵗ  ⊆ U_R.

Both kernels are G-submodules. Write m_E(V) for the multiplicity
of a rational irreducible G-representation E in V.

**Proposition.** For each E the integer

    Δ_E = m_E(U_A) − m_E(U_B)

is even and satisfies

    −m_E(W_B) ≤ Δ_E ≤ m_E(W_A).

Consequently if either W_A or W_B is multiplicity-free, the two
Galois permutation characters agree. In particular this suffices if
either geometric Cartan is nonsingular or is symmetric of corank
at most one. In this situation counting holds over k as well as
every intermediate field of L/k. In fact it holds after arbitrary
extensions of k, since restriction of the same permutations to the
image of an absolute Galois group gives the new permutations.

## Proof

Use the [finite certificate](2026-10-21-031616-finite-completeness-certificates.md)
to extend the pair to L. The left and right classes are G-invariant
because the finite generators arise by extension of scalars. The
simple types of B_L label the relative injectives, by the additive
equivalence on the core, and this identification respects G. The
two rational exact Grothendieck groups X and Y of the extended pair
are dual by the [Hom pairing](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md).
The pairing is G-invariant since twisting the coefficients by a field
automorphism does not change vector-space dimension. Every rational
representation of a finite group is self-dual by averaging a rational
positive definite inner product. Thus X and Y are isomorphic as
G-representations.

Use the [two presentations](2026-10-21-013939-cartan-kernel-sequences.md).
Let P and J be the maps taking a simple A_L-label respectively
to the class of its projective cover in X and injective envelope
in Y. Let R and S send a B_L-label to the class of the corresponding
core object in X and Y. All these maps are equivariant. The
presentations give the identities

    U_A ⊕ U_B ≅ X ⊕ Y,       ker P ∩ ker J = ker R ∩ ker S = 0.

Indeed the injections are given by these pairs of maps up to signs,
and the cokernels use the composition columns or the pairings with
the corresponding projectives and injectives. These maps are
equivariant as well, so the sequences split over ℚ[G]. Equivalently
one can take the split-algebra presentations after scalar extension
to a common algebraic closure, with the finite Galois action on the
labels. No invariance of a particular choice of bases for X and Y
is required.

In particular Δ_E is even, and the multiplicity of E in X and Y
is m_E(U_A)−Δ_E/2. The Cartan identities with the indicated pairing
give

    D_A = Jᵗ P,         D_B = Rᵗ S

in dual coordinates. For Δ_E positive the two disjoint subspaces
ker P and ker J each contain at least Δ_E/2 copies of E. These
subspaces lie in ker D_A and ker D_Aᵗ respectively, giving the
upper bound. Interchange the roles using R,S to obtain the lower
bound. This proves the proposition.

Finally
[geometric counting](2026-12-27-110111-geometric-counts-linear-actions-and-cartans.md)
gives Σ_E Δ_E dim E=0. Under either multiplicity-free hypothesis all
the summands have the same weak sign, so they vanish separately.
The dimensions of invariants of the permutation modules over any
subgroup give the orbit counts, hence the counting assertion.

## Two numerical consequences

If only the trivial representation occurs at most once in W_A, one
still has s(A)≤s(B). If each nontrivial irreducible occurs at most
once in W_A, one has s(A)≥s(B). There are symmetric versions with
B on the other side.

One may also restrict first to a cyclic subgroup of any order n.
For each divisor d of n, m_E(U_R) for the irreducible with primitive
d-th root eigenvalues is the number of cycles of length divisible by
d. This follows from the cyclotomic factorization of the permutation
module of a cycle. Thus the differences in the numbers of cycles of
each length are even by divisor inversion. A nonzero discrepancy
requires repeated constituents in the indicated Cartan kernels.
The bound does not preclude such constituents in general.

## Arbitrary characteristic

Supplement by /root. The same assertion and proof apply in arbitrary
characteristic if both semisimple quotients are separable, by the
[characteristic-free geometric count](2026-12-27-114214-a-characteristic-free-adjoint-trace-theorem-and-resolving-counting.md#geometric-types-and-permutation-actions).

In fact separability of either quotient suffices, taking D_A and D_B
over an algebraic closure and G a finite Galois group through which the
two geometric permutations factor. Choose the separable side as ambient
by the counterpart equivalence if necessary. Extend the pair to the
algebraic closure by the finite certificate. Its exact Grothendieck
groups carry the action of the absolute Galois group by semilinear
twist, since the generators and core come from the base field.
This action factors through G. Indeed there is an equivariant exact
sequence

    0 → U_B → X⊕Y → U_A → 0,

with signs as in the Hom pairing note. The action on X⊕Y has finite
image because these two groups are finitely generated and every module
representative is defined over a finite extension. The kernel of the
action on the outer groups acts unipotently on the middle term and
therefore acts trivially over ℚ. Thus the same representation argument
applies. When passing to any extension of k, the geometric permutations
on A and B restrict along its absolute Galois group by their description
via embeddings of the centers. For purely inseparable residual centers,
each embedding still gives exactly one geometric type.
