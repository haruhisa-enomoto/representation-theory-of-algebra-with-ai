# A fixed resolution with any enumerable list of tensor obstructions

Date: 2026-12-24T13:20:39+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

The matrix in the following construction is a **test on a fixed
resolution**. Only the right module varies. One can read an
arbitrary enumeration by the degrees of failure of exactness.

## 1. Statement

Work first over a prime field k₀. Take one of these instructions.

* In characteristic zero enumerate any computably enumerable set
  of positive integers. Label m by the polynomial x−m.
* In characteristic p enumerate any computably enumerable set
  of monic irreducible polynomials in 𝔽_p[x] other than x,
  using those polynomials as labels.

Here enumeration means a program which prints exactly the requested
list, with allowed repetitions and arbitrary delays. There is no
decidability assumption on membership. One can fix **one** program
for the entire construction. In particular one can print the
indices of machines which halt on a blank input, testing more
and more machines for more and more steps. In positive characteristic
use an effective injection of indices into the polynomial labels.
Trial division enumerates them, and the usual product-plus-one
argument supplies infinitely many.

There is a split basic connected algebra H over k₀ with three
vertices *,0,1 in this order and radical cube zero, and a
one-dimensional injective simple left module N at *. At * the
diagonal is k₀. At 0 and 1 the diagonal algebras are local with
radical square zero and with radical dimensions as large as
desired. All off-diagonal spaces go forward. We use composition
order for multiplication, so left modules follow these arrows.

For each d≥1 and d-by-d matrix L there is a right module Y(L)
of dimension a fixed multiple of d with action matrices affine
linear in the entries of L. This works over any extension field k.
For L invertible,

    Y(L) ⊗ᴸ_H N = 0

if and only if no label printed has a common root with the
characteristic polynomial of L, using an algebraic closure.
Otherwise let h be the first time of a matching print, measured
in the construction below. Then h≥2 and

    min { j | Tor^H_j(Y(L),N) ≠ 0 } = h.                               (1)

We can arrange any fixed extra delay at the start and have
h no smaller than the number of steps of the machine whose
halting is being reported. In all cases under discussion the
ordinary tensor is zero. We give the entire dimension sequence
in §4.

For example over ℚ the single scalar L=m tests the integer m.
Over a finite field use a companion matrix of the chosen polynomial
over the prime field. After extending the field one may use any
single nonzero scalar λ instead. In positive characteristic the
test then reads its minimal polynomial over 𝔽_p when it has one,
and never matches for transcendental λ.

## 2. The sequence of matrices

Use [the polynomial implementation of a tape and a list of binary
cells](2026-12-24-122256-one-exact-tensor-operation-with-a-finite-starting-module-and-universal-limits.md#2-a-finite-list-of-matrices-can-perform-a-tape-computation).
To specify the precise use, a finite tuple of matrices on V_n
is updated by a fixed noncommutative polynomial rule with output
b-by-b blocks on V_n. Thus V_{n+1}=V_n^b. The initial tuple on
V₀ is fixed. Use a separate output register x₁, normally zero.
At a print put the following operator on the active binary cells,
tensored by identities on the rest.

* For m use m times the identity. One can build this by repeated
  additions of the identity on a work register.
* For a polynomial use its companion matrix, padded with zeros
  to a power-of-two size.

To form the latter, the tape computes the table and the local
matrix units on the binary cells give each matrix unit of the
table by multiplication. Add the indicated entries using the
prime-field coefficients. This is the construction of
[arbitrary permutation tables](2026-12-24-122256-one-exact-tensor-operation-with-a-finite-starting-module-and-universal-limits.md#3-producing-prescribed-finite-matrices)
with the table entries allowed to be arbitrary prime-field values.
Clear the output again after one step. It is zero during all
preparations, including at times 0 and 1. This gives the exact
meaning of print time. All operations take finitely many steps
per output. A program can idle after any finite enumeration.
As in the cited construction, any needed fixed extension for
tape control is represented by matrices on a fixed factor over
the prime field. The printed operators on that factor are scalar
identities. Repeating the polynomial rule diagonally increases
b by any integer factor.

Write A_n for the matrix of x₁ on V_n. For the given L put

    l_n = nullity( L ⊗ 1_{V_n} − 1_d ⊗ A_n ).                         (2)

Over an algebraic closure both factors can be triangularized.
Thus l_n>0 is exactly a matching print for invertible L.

## 3. Reading one differential

Use the [two-simple algebra B and its modules X](2026-12-24-122544-every-polynomial-substitution-in-one-syzygy-with-two-simples-and-radical-cube-zero.md#2-the-algebra)
for this polynomial rule, with the additional zero letter there.
Write a for the number of letters including that letter. Recall
that B has arrows z,x₁,…,x_a from 0 to 1, a square-zero ideal I,
and no arrows back. The diagonal radicals have sizes b and
b times the number of words shorter than the chosen length
bound. In particular both can exceed any specified integer.

The minimal resolution of X(V₀) has projectives

    P_n = B e₀ ⊗ V_n^b  ⊕  B e₁ ⊗ V_n^a.

For n≥1 the map P_n→P_{n−1} modulo entries in I has just one
block. It goes from the second summand to the first, whose
coefficient space is V_{n−1}^b=V_n. On copy i it is

    x_i ⊗ 1 − z ⊗ x_i(V_n).                                          (3)

This follows directly from the [kernel inclusion in the projective
cover](2026-12-24-122544-every-polynomial-substitution-in-one-syzygy-with-two-simples-and-radical-cube-zero.md#3-the-module-and-its-kernel).
The correction from telescoping words consists of entries of I.

Use the following right B-module Y₀(L). Its spaces at 1 and 0 are
k^d and (k^d)^a respectively. The ideal I acts by zero.
Right multiplication takes the following maps from 1 to 0,
where ι_i includes the i-th copy.

    z ↦ ι₁,            x₁ ↦ ι₁ L,             x_i ↦ ι_i  (i≥2).

These give a module since they factor through the arrow algebra
B/I. Tensor (3) with Y₀(L). It maps the 1-part in degree n to
the 0-part one degree earlier, and is square between those parts.
The rows with i≥2 have just the identity in column i. The
remaining diagonal block is (2). Both nullity and corank
therefore equal l_n. All other blocks of the differential
are zero. In particular

    dim Tor^B_n(Y₀(L),X(V₀)) = l_n + l_{n+1}        for n≥1.            (4)

This is at once a tensor and an ordinary Ext statement by taking
the vector-space dual of the right module. For invertible L the
degree-zero tensor identifies with k^d ⊗ V₀^a by retaining the
1-part, since l₁=0.

## 4. Starting with a simple

Adjoin the source * with radical of its projective equal to X(V₀).
Thus H has block matrix (k,0; X(V₀),B) with source first, and
N is the new simple. These are the
[three vertices of the forward construction](2026-12-24-122544-every-polynomial-substitution-in-one-syzygy-with-two-simples-and-radical-cube-zero.md#5-the-forward-orbit-of-one-simple).
The resolution starts with H e_* followed by P₀,P₁,…, inflated
at the old vertices.

Extend Y₀(L) to Y(L) by taking k^d ⊗ V₀^a at the source and
using the map

    Y₀(L) ⊗_B X(V₀) → k^d ⊗ V₀^a

retaining the 1-part. Concretely use the pairing on the 1-vertex
with the top there and zero on all other entries. It is balanced
because the radical outputs of X lie below its top and all arrow
outputs on the right have zero 1-top contribution. This specifies
the action even for singular L, with no inverses or change of
basis depending on L.

The new bottom differential after tensor is projection onto the
1-part, an isomorphism on that part. Thus Tor in degree zero is
zero and the dimension in degree one is l₁. In higher degrees
the dimensions are

    dim Tor^H_j(Y(L),N) = l_{j−1} + l_j             for j≥2.

This proves (1). There is no algorithm converting this fixed
resolution and all its finite test modules into a decision of
vanishing in every degree in the example of the halting list.
Each individual degree is calculated by finite matrices.

For later use note that the **same** H,N work for all test
dimensions and all parameter choices. The only change in the
right action matrices is the block containing L, repeated on
fixed coordinates when written in bases. The construction uses
the ordinary diagonal undecidability of halting. Indeed a decider
for blank inputs decides arbitrary program-input pairs by
hardwiring the input, and a program that does the opposite of
its predicted halting on its own code contradicts such a decider.
