# One exact tensor operation with a finite starting module and universal limits

Date: 2026-12-24T12:22:56+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

In the [first universality theorem](2026-12-24-115605-every-compact-metric-homeomorphism-in-the-limits-of-one-sequence-of-syzygies.md) the choices
of multiplicities at successive times were free. Here we want
a much stronger restriction. One fixes a **single finite module**
and obtains the entire sequence just by applying the same
exact tensor operation over and over. This is useful for
resolutions and in particular for complement sequences which
are determined by their initial term.

## 1. Statement

Let k be any field. There is a free associative algebra R on
finitely many generators, a positive integer b>1, an algebra
homomorphism σ:R→M_b(R) preserving the unit and a finite
nonzero R-module V such that the following holds. Write

    T(W)=W^b           with left action through σ,
    V_n=T^n V,         ρ_n=r_{V_n}/|V_n|,

where |W|=dimₖ W and r_W is the function of all rectangular
matrix ranks on W. Write θ for the operation on normalized
ranks under T. This is matrix substitution followed by division
by b. It is continuous for pointwise convergence.

Use Σ={0,1}^{ℤ²} with τ(a)_{i,j}=a_{i+1,j}. Write τ also
for its pushforward on probability measures. There is a
continuous affine embedding J of Prob(Σ) into the normalized
rank space with

    θ J=J τ.

For every μ in Prob(Σ) there are times n_i tending to infinity
such that simultaneously for **all** integers h

    ρ_{n_i+h} → J(τ^h μ).                                              (1)

Thus the subsequential limits of a single forward orbit already
contain every compact metric homeomorphism, by the
[probability construction](2026-12-24-115605-every-compact-metric-homeomorphism-in-the-limits-of-one-sequence-of-syzygies.md#3-from-the-shift-to-every-compact-metric-system).
One can multiply b by any positive integer, leaving all normalized
ranks unchanged, by repeating σ diagonally. One can take
V,σ over the prime field in each characteristic, extending
to k. The size is exactly b^n |V|.

The main point in the proof is to control **all** matrix
ranks, even those involving the operators that organize the
sequence. At the selected times they will have a fixed limiting
behavior independent of the selected pattern.

## 2. A finite list of matrices can perform a tape computation

Here and below a register means a square matrix on the current
space. At each step tensor the space with a fixed k-space and
replace each matrix by a noncommutative polynomial in the old
matrices and constant matrices on the fresh factor. We may
include the identity and have a fixed finite list of registers.
Such a rule is exactly a homomorphism from the free algebra
on the list to matrices over it. Expanding in the fresh factor
gives the entries. There is no invertibility requirement in
the algebra, so whenever we use inverses we keep them as
additional registers and give their updates as well.

We describe how this can carry out any fixed finite tape
program with one head, finitely many symbols and one end
where more blank cells may be inserted. Ordinary steps
read a symbol, change it, move by one position or stay
still and change a finite control state. Reserve separate
boundary symbols so that the line can be kept on a circle.
At the right end insert a cell next to the head before
moving the boundary there. One can use separate program
steps for these operations.

Take p=2 in characteristic other than two, and p=3 in
characteristic two. Use a primitive p-th root ζ. If it is
not in the prime field use restriction of scalars from
the finite extension of the prime field containing ζ, then
extend scalars to k. More explicitly, all matrices below
may have entries in this fixed extension tensored with k.
Multiplication by its constants is implemented on a fixed
factor by the regular representation, included among the
registers and extended by identities at each step. Keeping
this factor even when the extension splits over k causes
no change in the argument.

Encode the alphabet by vectors in 𝔽_p^q for one fixed q
large enough, with zero for the blank. This is an indexing
set, unrelated to the characteristic of k. On L active cells
use a basis indexed by

    D_L=(𝔽_p^q)^L.

With the head at 0, a word w∈D_L is held in a **single**
translation matrix B_w sending the basis element at t
to that at t+w. Keep its inverse. Also keep the cyclic
permutation U of the cells moving the value at position i
to i−1 modulo L and its inverse, and ordinary matrix units
on cell 0. The latter include by linear combination the
local translations and the diagonal maps Z_a multiplying
at t by ζ^{a·t₀}, for a∈𝔽_p^q.

The head symbol is readable as a scalar, since

    Z_a B_w Z_a⁻¹ B_w⁻¹ = ζ^{a·w₀} I.

For each coordinate the projections to individual values
are obtained by interpolation on the p distinct roots.
Taking products reads any symbol exactly. In the prescribed
models these tests give only 0 and I. They use polynomial
expressions over the prime field with the constant registers.
A write multiplies B_w by a local translation and updates
the inverse. Moving right conjugates B_w by U, moving left
by U⁻¹. Keep one register with value 0 or I per control
state. The product of a state and a read test selects one
of the finitely many transitions. Add the proposed updates
multiplied by their selectors. This implements a deterministic
program by one fixed polynomial rule, also for any other
matrices updated according to the selected transition.

For growth take a fresh factor of dimension p^q. Inserting
it just after position zero, in order 0,*,1,…,L−1, keeps
B_w tensored by the identity. Replace U by

    swap(0,*) (U⊗I).

The swap is a fixed sum of matrix units on the two cells.
This is exactly the new cyclic move. Use the reverse product
for its inverse. If no growth is required the new factor is
unused. All unused factors carry identities. This proves
the assertion about tape computation. The initial word,
finite control, one active finite tape and their finite
matrices are part of V.

## 3. Producing prescribed finite matrices

Use a separate fresh factor of dimension two at each step.
Thus we can take b=2 p^q. The tape program can initialize
a second list with one active binary cell and grow it to
any required length h by the same swap construction. Keep
its cyclic permutation and inverse and the four matrix
units at its position zero. This second list is used only
to construct the output matrices.

In particular the program can produce any finite prescribed
tuple of permutation matrices of size 2^h, from its tables
on the tape. For each pair of indices use their binary
digits. Multiply the corresponding local matrix units on
the h cells to obtain the single matrix unit for that pair.
One can do this with one accumulator, conjugating by the
cyclic permutation at each of the h steps and using the
digits in the order giving the desired positions. Add these
units for the entries of each permutation matrix. Separate
steps moving the program head can leave the accumulators
untouched. Thus the number of registers is bounded
independently of h. At the end erase all auxiliary registers
of this second list, including its permutation and its
local matrix units. Only the desired tuple remains active
on that factor. A later construction can start on a fresh
factor, erasing the old tuple and leaving all earlier
factors unused.

Here are the finite tables we use. Take the group actions of
[§2 of the shift construction](2026-12-24-115605-every-compact-metric-homeomorphism-in-the-limits-of-one-sequence-of-syzygies.md#2-a-shift-detected-in-finite-group-actions).
For a pattern a with period m=2^s in each variable the
group has two binary vectors indexed by (ℤ/m)², one central
bit and one translation in (ℤ/m)². Its order is

    m² 2^{2m²+1}.

Use the five generator permutations u,v,x,y,c and their
inverses from its regular action. Replacing x by u x u⁻¹
and its inverse accordingly, with the rest fixed, implements
τ on the ranks. A direct sum of 2^s such actions at fixed
m is still a tuple of permutation matrices of common
power-of-two size.

For each s=1,2,… enumerate all ordered lists of 2^s
patterns on the m by m square, with repetitions allowed.
For each list use this direct sum. These are finite
rounds. Along these lists the normalized output ranks
have as subsequential limits the embedded Prob(Σ) of the
shift construction. Indeed for any finite square of
indices and large m we can extend its patterns periodically.
Frequencies with denominator 2^s approximate arbitrary
probabilities on this fixed finite set. Increasing the
square slowly gives convergence on every cylinder for
any prescribed probability. The uniform rank estimate of
that construction gives convergence on **every** output
test, since for any fixed matrix one larger square suffices
for a given error, uniformly in all periodic inputs. This
uses no countability of k.

All the enumeration and table construction here are finite
tape procedures. In more detail the control can count s
in unary, use binary string counters with end markers for
each bounded enumeration, and concatenate the square tables
for a list as a single string whose bits run through all
possibilities. To obtain an entry of a permutation, read
the row label as the vectors, central bit and translation,
then perform the group multiplication of the cited §2 by
shifting indices modulo 2^s, adding binary vectors and
summing the indicated pairs of bits modulo two. Inverse
permutations can equally be found by enumeration. These
operations use just scans, copies of marked strings, and
increment with carries. Fixed finite nested loops use
separate delimited strings on the same tape. Retaining an
unchanged copy of the list lets the next enumeration resume.
This describes a finite program, although the running times
are large.

## 4. The selected times

For each such list we want a window of times in which **one
step of the polynomial rule** acts by τ. At the preparation
stage use the tuple twisted backwards s times, computed by
permutations on the tape. Enter a control state in which
each step, while reading a blank, does just the following.

* Move the head one position to the right.
* Conjugate x and its inverse by u.
* Leave all other data fixed, including the state.

Use such a blank interval of length 4s, followed by a
nonblank end marker at which to resume computation. The
selected time is after s steps from the start of the interval.
The letters on the output factor then give the desired direct
sum. Within any fixed distance j, positive or negative, they
give the twist by j. In this interval all the second list's
auxiliary registers are zero. Arrange also an isolated nonzero
tape symbol with at least s blanks on either side. For
example append a string of 2s blanks, a fresh marker, the
4s blanks of the scan and its end marker to the part holding
the program data. The finite control may enter the scan from
the fresh marker and return after reaching the end. The tape
procedures of §3 allow this preparation before each scan.

Consequently at the selected times and at every fixed
offset the tape length tends to infinity. The word is blank
on a growing interval about the head and the boundedly many
translates of the isolated marker are separated from the
other data. Only the scan state is on. We next prove that
these conditions make the tape's contribution independent
of the list.

## 5. Why the tape has a fixed limiting effect

Let W denote the output factor, carrying the indicated
permutations. Consider an arbitrary fixed matrix of word
sums in **all** the registers, with coefficients in k,
on the times in §4 at any fixed offset. Ignore repetitions
by unused factors. We claim its normalized rank can be
uniformly approximated as s grows by a fixed finite linear
combination of normalized matrix ranks on W. For a prescribed
accuracy the same combination works at every fixed offset
for sufficiently large s depending on the offset.

Expand matrix units on the head cell into partial translations
with domains specified by the symbol there. Every word
on the tape thus acts on t∈D_L by a partial permutation
of the form

    t ↦ U^a t + ∑_i v_i + ∑_j d_j U^j w.

Here v_i is a local translation at cell i with q coordinates,
d_j∈𝔽_p, and the finite sets of indices and the integer a
are fixed by the word. Its domain and scalar weights involve
only boundedly many coordinates near the head. This follows
by composing letter by letter and using the growing blank
interval of w. Constant field registers are fixed matrices
on a factor of bounded dimension, independent of L. Thus
the coefficients for each such partial permutation can be
taken as matrices on that factor and W, with entries words
in the output operators. They include all cancellations
in the original matrix.

Use the group of these **formal** transformations, keeping
the shifts of w as distinct extra translation generators.
It is the semidirect product of the finitely supported
translations with q+1 coordinates at each integer, by
the integer shift. It acts on D_L by the indicated formulas.
For any fixed finite list of distinct group elements their
values on a uniform t∈D_L are all distinct with probability
tending to one. Indeed a nonzero bounded translation stays
nonzero for all sufficiently large s. The shifts of w
can be read separately at translates of the isolated marker
away from the head, and the local coordinates remain distinct.
For a nonzero difference a of shift exponents, solving
U^a t=t+v has at most p^{q |a|} solutions, since its
homogeneous kernel is determined by at most |a| cells.
This proves the assertion, also for lists of inverses.

For a finite set P of group elements containing the identity
and the word transformations, take finite F with |PF|/|F|
as close to one as desired. Explicitly use U^i H_r,
−r≤i≤r, with H_r all formal translations supported in
[−r,r], and take their union. Left multiplication by a
translation generator at zero preserves this set, and a
unit shift loses only one slice. A fixed finite list of
words gives relative error O_P(1/r).

Denote the whole evaluated matrix by M. For each t take
its columns at all positions F t, with every column type
and all coefficient dimensions, and write M_t for the
restriction. Counting a basis of columns for the lower
bound and restricting a basis of rows for the upper bound
gives

    |F| rank M − o(|D_L| dim W) ≤ ∑_t rank M_t ≤ |PF| rank M.          (2)

For the lower bound a position is covered |F| times except
at coincidences of the inverse list, of vanishing density
by the preceding paragraph. For the upper bound a row at
a position can contribute only for centres with that
position in PF t, hence at most |PF| centres. The fixed
field factor and row and column multiplicities are
absorbed in the error bound.

Outside another set of vanishing density, all formal
positions in PF t are distinct. With columns and rows
ordered by them, the restricted matrix is specified by a
fixed finite window of the coordinates of t about the head.
Indeed for each element of F the bounded shifts of w vanish
on every cell needed for the tests there. The symbols of t
on this window are uniform and independent for the uniform
centre. Thus the sum divided by |D_L|, normalized also by
the coefficient dimensions, is up to o(1) a fixed finite
average of normalized ranks on W. This includes the fixed
field factor by taking larger matrices over k. Removing
the exceptional centres only costs o(1), uniformly in W.
Taking |PF|/|F| close to one in (2) proves the claim.

## 6. Conclusion

For any sequence of output ranks in the selected windows
converging to the embedded probability μ, §5 now determines
a unique limit for all registers, denoted Jμ. It depends
continuously and affinely on μ by the uniform estimates,
since each output test does. It is injective by restricting
back to the output registers, which read all cylinder
probabilities as in the shift construction. Applying the
same estimates at all fixed offsets gives exactly (1)
and hence equivariance by continuity. This proves the
statement over every field.
