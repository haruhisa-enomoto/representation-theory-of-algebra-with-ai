# Factoring permutation maps through the larger shapes

Date: 2026-12-23T14:03:31+09:00
Agent: Codex
Status: proved/agent

This is the integral calculation used to answer [FDA23-027](../status/FDA23-027.md).
The facts behind it are classical Schur algebra and Specht module theory.
The proof is included to specify the matrices, integrality and both
directions of a factorization property needed in small characteristic.

Fix n ≥ 1, let G = S_n, and use left modules over a field k. For a
partition α of n write M_α for the permutation space on words of content
α. Equivalently a basis word is an ordered decomposition of [n] into
rows of sizes α_i. A pair (output word, input word) has an intersection
matrix C whose ij entry counts positions in output row i and input row j.
For each matrix C of nonnegative integers with margins α, β let [C] be
the zero-one map M_β → M_α indicating this orbit of pairs. These maps
form the orbital basis of the equivariant maps. Transpose is adjoint for
the word bases, which are orthonormal.

For composition, fix the outer words with table C. Sum over three-way
tables with all three prescribed pair margins. For each such table take
the product over the outer cells ij of the multinomial dividing C_ij
positions among the middle rows. The sum is the coefficient at [C],
since it counts the possible middle words. Work over the integers before
reduction.

Use the partitions in decreasing lexicographic order, a linear extension
of decreasing dominance. Put

    E = End_G(⊕_α M_α),     e_α = projection onto M_α,
    ω = (1,…,1),            V = E e_ω.

Evaluation at one fixed word identifies the components e_α V with M_α,
as M_ω is regular. On this identification E acts by its actual matrices.
For a new partition λ let e = e_λ and f be the sum of the preceding
idempotents. Write R = fEf.

**Factorization.** The following statements hold, with zero spaces when
there are no preceding shapes.

1. eEe is the sum of k e and (eEf)(fEe), direct as vector spaces.
2. Multiplication eEf ⊗_R fV → eV is injective.
3. Evaluation eV → Hom_R(fEe,fV), sending w to (b ↦ bw), is surjective.
4. The orthogonal complement of the image in 2 is the kernel in 3,
   namely the Specht space S^λ. Its dimension is the number of standard
   tableaux of shape λ.

These properties are used successively. They also hold for a prefix of
the list, with V restricted to the prefix. The proof of 2 uses the full
list only to identify the last column V.

## A basis compatible with factorization

For a semistandard tableau T of shape ρ and content α (weakly increasing
rows and strictly increasing columns) let u_T : M_ρ → M_α be the orbital
map whose column s records the counts of letters in row s of T. Then

    u_T u_U^t    (T,U of shape ρ and contents α,β)

is an integral basis of maps M_β → M_α as ρ varies. More precisely, maps
factoring additively through the first h shapes have basis the indicated
products for those shapes.

Here are details. Pair [C] with the monomial X^C by coefficient
extraction, for a matrix X of indeterminates. The pairing of u_T u_U^t
with a polynomial F is the coefficient of the monomial specified by T,U
in F(Y Z^t), where Y has rows indexed by letters of T and columns by
rows of the common shape, and likewise for Z. This follows from the
middle-word count. Use test polynomials B_{I,J} for semistandard
tableaux I,J of a common shape σ and the indicated contents. Take the
product over columns of σ of the minors with rows that column of I and
columns that column of J, in increasing order.

By Cauchy–Binet each column of σ uses distinct middle labels. A middle
content ρ is therefore possible only if σ dominates ρ, by counting the
first i labels for every i. This vanishing holds for arbitrary orbital
products through M_ρ. When ρ = σ, each column of height h must use exactly
labels 1,…,h. The coefficient matrix on this diagonal block is the tensor
product of two unitriangular matrices. Indeed the identity term of each
minor places the smallest letter first, and so on down that column.
Ordering the sorted lists of letters row after row, these choices
minimize the resulting sequence lexicographically. At the first affected
row a nonidentity permutation only increases entries, with a strict
increase somewhere. Thus the coefficient at I itself is 1, and the
same applies to J.

The matrix is square by the usual Robinson–Schensted–Knuth
correspondence for nonnegative matrices. To recall the count, list the
pairs of row and column indices with their prescribed multiplicities
in lexicographic order, insert the second indices by row insertion
(bump the first strictly larger letter), and record the first indices.
Consecutive insertions for equal first index form a horizontal strip.
Reverse row insertion from the rightmost box of the largest recording
letter recovers the pairs in reverse order. This gives precisely the
pairs of semistandard tableaux with these contents. The block triangular
pairing thus has determinant ±1. The vanishing on later test blocks and
invertibility of that later diagonal submatrix give the assertion about
each prefix.

## Proof of the factorization properties

A semistandard tableau of content λ has shape dominating λ, and at
shape λ there is just the tableau with constant rows, giving the
identity. Apply the basis statement to eEe. This proves 1.

For 2 consider tensors x ⊗ y through one preceding object μ. Expand x
in the basis above. Its terms factor through shapes ρ preceding or equal
to μ, with left factor u_T. Move the right factor into y over R. Expand
the new right factor in the basis for maps M_ω → M_ρ. Terms at ρ have
the desired form u_U^t. Terms through strictly preceding shapes move
back across the tensor sign and are handled by induction on the middle
shape. Thus the tensor space is spanned by u_T ⊗ u_U^t through preceding
shapes. Their products are linearly independent. This proves 2.

For 3, a map b ↦ v_b in Hom_R(fEe,fV) pairs with x ⊗ u by
⟨v_{x^t},u⟩. This is a perfect pairing, since balanced forms correspond
to such linear maps by the nondegenerate word pairing on fV. Evaluation
is the dual of 2, giving 3 and the orthogonality in 4.

The basis statement for maps M_ω → M_λ shows that the codimension of the
image in 2 is the number of standard λ-tableaux. Recall that the
polytabloid of a filling t is the signed column sum of its row word.
Every orbital map to an earlier shape kills it. Indeed an output word
that has no repeat in any column of t would require λ to dominate that
earlier shape. A repeat pairs the column terms with opposite signs.
Standard polytabloids are independent since their own sorted rows are the
distinct lexicographic minima of their supports. This proves 4, including
the assertion about the span of all polytabloids.

## The residual space and the labels

For any partition λ set

    L_λ = sum of images from preceding shapes,
    K_λ = intersection of kernels to preceding shapes,
    D^λ = K_λ / (K_λ ∩ L_λ).

Here all equivariant maps are used, equivalently the orbital maps. Thus
D^λ is the usual Specht quotient by the radical of its word pairing.
This gives its self-duality. The next note proves completeness and
simplicity of the nonzero labels by the commutant. For clarity here is
also the classical nonvanishing test.

If a positive row size occurs at least p times in characteristic p,
permuting p such rows cyclically acts freely on the common row words
of any two polytabloids. It preserves the product of their signs,
since a row permutation contributes the same sign to both. All pairings
vanish. Conversely, take a filling t and the filling obtained by
reversing each row. Their pairing has absolute value

    ∏_j (m_j!)^j,     m_j = number of rows of size j.

Indeed a letter in column i of t and column h of the reversal arose
from a row of length i+h−1. A common row of maximal length j must use
each index 1,…,j exactly once on each side. The sum of i+h over this
row is j(j+1), so each entry came from a longest row. Remove all these
rows and repeat. Within size j, for each i the assignment of its m_j
letters to the rows of that size is arbitrary and contributes the same
permutation sign on the two sides. The original row word contributes
+1. This proves the formula, hence nonvanishing precisely for p-regular
partitions. No division by a factorial is used.
