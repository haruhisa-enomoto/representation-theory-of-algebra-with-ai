# All first-extension dimensions from the column for the trivial representation

Date: 2026-12-23T14:03:31+09:00
Agent: Codex
Status: proved/agent

Let k be algebraically closed of characteristic p > 0 and G = S_n.
For any p-regular partitions λ, μ of n, this gives a finite formula for

    h(λ,μ) = dim Ext¹_{kG}(D^λ,D^μ)

in terms only of p and the two partitions. In particular no action
matrices of either simple, simple dimensions, decomposition numbers
or projective covers are required. For

    d = n−λ_1,     a = n−μ_1,     r = d+a+4

the finite-field linear systems have sizes bounded in terms of r alone.
For fixed p-regular tails α,β of sizes d,a and all n ≥ 2r the answer
for (n−d,α) and (n−a,β) is periodic in n with period dividing P_r, the
smallest power of p strictly greater than r. The formula works also for
n < 2r with the actual partitions of n. These are the two ranges of one
calculation.

## The maps to use

Use [the orbital bases and Specht quotients](2026-12-23-140331-factoring-permutation-maps-through-the-larger-shapes.md) and
[the completion of the first column](2026-12-23-140331-simple-dimensions-by-completing-the-orbital-matrices.md). For a partition ν the
two subspaces K_ν and L_ν in M_ν are the joint kernel of the orbital
maps to preceding shapes and sum of images of the orbital maps from
preceding shapes. Use the word pairing for self-duality. Put

    Y = M_λ ⊗ M_μ,       X = D^λ ⊗ D^μ ≅ Hom_k(D^λ,D^μ).

For indices use the set T of **ordered** pairs i = (u,v) of distinct
letters in [n]. Write i* = (v,u), t_i = (u v), and t_i j for the
ordered pair obtained by applying t_i to both letters of j. Use the
three permutation sets

    B_0 = {*},     B_1 = T,     B_2 = T ⊔ T ⊔ (T × T).

For each B form Y[B] = Y ⊗ k[B] with diagonal action. Regard its vectors
as functions on B. Define two G-maps δ₀, δ₁ on these spaces, the output
of δ₁ having the three indicated components:

    (δ₀ y)_i      = t_i y − y,
    (δ₁ z)^1_i    = z_{i*} − z_i,
    (δ₁ z)^2_i    = z_i + t_i z_i,
    (δ₁ z)^3_{i,j}= z_i + t_i z_j + t_i t_j z_i − z_{t_i j}.

Each formula commutes with simultaneous relabelling of indices and word
positions. In every space pass to the subquotient

    U[B] / (U[B] ∩ Z[B]),
    U = (K_λ ⊗ M_μ) ∩ (M_λ ⊗ K_μ),
    Z = L_λ ⊗ M_μ + M_λ ⊗ L_μ.

All intersections and sums are in Y, extended componentwise to B. The
result is X[B] by exactness of tensor product over a field. The maps
preserve U and Z because every term on coefficients is a group action
or a scalar. Thus these formulas also specify the maps on X.

## Numerical formula on smaller spaces

Decompose all permutation sets used above into G-orbits, and use the
columns of the preceding note as follows.

1. For λ and μ, all the kernels and images are computed **after**
   tensoring their defining maps with identities on the other factors,
   including k[B]. The resulting permutation spaces are direct sums of
   M_ν. Compute the intersection matrices for the maps between them by
   evaluating at one representative pair for each orbit of pairs.
   For δ this amounts to equality tests on the indices and comparisons
   of the words after the indicated transpositions, with the stated signs.
2. On each M_ν use **only** the vector space in position ν of T_{(n)}.
   Replace every orbital map in step 1 by its matrix there, with the
   same coefficients. Compute the intersections, sums and quotients on
   these spaces. Call the resulting three spaces F₀,F₁,F₂ and the two
   induced matrices b₀,b₁.
3. The answer is the integer

       h(λ,μ) = dim F₁ − rank b₀ − rank b₁.                       (1)

Here are explicit orbit conventions which avoid even running over [n]
when n is large. On a pair of words use the intersection cells of their
rows, and split off every distinct marked position from B as its own
singleton. The equality pattern among marks, their cells, the component
of B, and the remaining cell sizes specify an orbit. Its stabilizer
permutes the remaining positions independently inside the cells. Sort
the nonempty parts, preserving any fixed tie rule and keeping the
identification of parts. This identifies the orbit with the words for
a partition ν. For orbits of pairs of such objects, just take the
intersection matrix of the two sorted partitions. The cell annotations
recover all original row and marking information. In particular no
quotient by a permutation group of the marked positions is taken.

## Why the entire extension group survives

For any coefficient space X as above, splittings as vector spaces of
an extension give the familiar identification of Ext¹ with 1-cocycles
in X modulo coboundaries. Indeed if the off-diagonal part at g is c_g,
put z(g) = c_g ρ_λ(g)^{-1}, where ρ_λ is the source action. Block
multiplication gives z(gh) = z(g)+g z(h), and changing splitting adds
a coboundary. Conversely the same block formula constructs an extension.

The transposition generators have a presentation consisting of index
reversal, involutivity, and t_i t_j t_i = t_{t_i j}. Indeed disjoint
generators commute, consecutive adjacent generators satisfy the braid
relation by conjugating in both orders, and all generators are expressed
in adjacent ones by conjugation. The Coxeter presentation now gives the
assertion. In the semidirect product of the additive group X with G,
the elements (z_i,t_i) satisfy these relations exactly when δ₁ z = 0.
The coboundaries are im δ₀. This proves that the middle cohomology of
the three X-spaces is the required Ext¹.

The action of G on this cohomology is trivial. Conjugating a cocycle
by g sends its value at h to

    g z(g^{-1} h g) = z(h) + (h−1)z(g).

The last term is a coboundary. By [the column calculation](2026-12-23-140331-simple-dimensions-by-completing-the-orbital-matrices.md),
step 2 is the exact functor ε(−) for a single primitive idempotent
acting by 1 on the trivial representation. It therefore commutes with
taking the subquotients as well as cohomology, and acts by 1 on the
latter. This proves (1), even in characteristic two. Using ordinary
invariants on the cochain spaces would require exactness which those
invariants generally lack.

## Why only the stated tail sizes enter

Every shape preceding λ has tail size at most d, and similarly for μ
and a. The unmarked intersection of the two leading rows in each orbit
therefore has at least n−d−a−4 positions. Hence all M_ν needed in the
formula have tail at most r. If n < 2r all the lists and systems are
bounded in size by functions of r. For n ≥ 2r the orbital table and
the entire first column are fixed within each residue class modulo P_r
by the [completion argument](2026-12-23-140331-simple-dimensions-by-completing-the-orbital-matrices.md). The tail bound suffices also at
n = 2r: for the first column we do not need to decide which other
columns start.

To check the coefficients in step 1, in a pair of marked objects only
the two exceptional sets of size at most r need be specified. Their
union fits for n ≥ 2r. All remaining positions are unmarked and in the
leading rows in both objects. They play no role in any equality,
transposition or orbital test, except for adding the prescribed
leading-cell count. When sorting parts put the distinguished large
cell first in case of a tie. Thus the lists of patterns and coefficients
are constant, proving the claimed periodicity. In particular the stable
calculation takes boundedly many field operations for fixed d,a, with
no need to evaluate at a large n first.

## Checks at the first labels

For λ = μ = (n) and n ≥ 2 a cocycle must give the same scalar to every
transposition by conjugacy. Twice this scalar is zero. This gives 1 for
p = 2 and 0 otherwise.

For n ≥ 5 the answer at (n),(n−1,1) is 1 if p divides n and 0 otherwise.
Here is a direct check independent of the compression. Write M = k^n,
K the augmentation kernel, and k ⊂ M the constant line. The induced map
H¹(G,k) → H¹(G,M) is restriction to S_{n−1} by Shapiro and is an
isomorphism by the abelianizations. If p does not divide n the complement
is D^{(n−1,1)}, proving vanishing. Otherwise k ⊂ K and the map on H¹
from M to k is zero by composing with the isomorphism just noted.
The sequence for K → M → k gives dim H¹(G,K) = 1 + dim H¹(G,k).

The restriction H²(G,k) → H²(S_{n−1},k) is injective. In a central
extension by the additive group k splitting on S_{n−1}, every pair of
transpositions has a common splitting on its generated subgroup, since
the pair uses at most four letters. Lift the first n−2 adjacent
transpositions by the given splitting. Lift the last one jointly with
its neighbor, with that neighbor already prescribed: the discrepancy
of the two lifts of the neighbor is central and killed by 2, so can be
corrected on both generators by the parity homomorphism. Commutators
of lifts of disjoint transpositions are independent of the lifts and
trivial by the pairwise splittings. The Coxeter relations give a global
splitting. By Shapiro the map H²(G,k) → H²(G,M) is therefore injective,
so the same holds for the map to H²(G,K). Passing to K/k gives the
claimed first cohomology of D^{(n−1,1)}.

## Scope

Together with the [integer recurrence](2026-12-23-140331-simple-dimensions-by-completing-the-orbital-matrices.md), (1) answers the
computational questions for all partitions in [FDA23-027](../status/FDA23-027.md).
The bound is in terms of the tails, which can themselves grow with n.
No short hook formula, feasible running time for large balanced shapes,
or priority for general computability is asserted. The distinction
between all ambient extensions and extensions in a truncated abelian
category matters here. See [Harman, arXiv:1509.06414v3](https://arxiv.org/abs/1509.06414v3),
source lines 623–647, for the difficulty with a direct use of the
latter. We used the full presentation for the ambient group.
