# The complex Cartan sign from periodic bar heat operators

Date: 2026-12-29T14:16:41+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be split basic over ℂ, with vertex section S and radical J.
Give each corner of J a Hermitian metric. On Vₙ=J^{⊗_S n} use the
tensor product metric, with different vertex paths orthogonal. Write
m:J⊗_S J→J for multiplication. The open bar differential dₙ:Vₙ→Vₙ₋₁
sums adjacent mergers with signs +,−,+,… . Put

    Δₙ = dₙ* dₙ + dₙ₊₁ dₙ₊₁*.

**Theorem.** If A has finite global dimension and, for some c>0,

    Δₙ ≥ cn I     for all sufficiently large n,                       (1)

then det C(A)=1. In particular, in a complex counterexample one
would have λ_min(Δₙ)≤η in every length and for every such metric,
whenever the two-site term G below satisfies G≥−η I with η≥0.
One can take η=2||m||². Use +∞ for an empty minimum.

This extends the energy criterion of [the two reductions of the bar
resolution](2026-12-12-193748-the-cartan-sign-from-the-two-ends-of-the-bar-resolution.md)
to complex algebras. The real pairing argument there uses transposes.
We use traces with all integral powers of a cyclic rotation. The
determinant for rotation zero starts with the sign of det C(A) and
ends positive. We show that its real zeros have even order.

## 1. Cyclic words

Let Dₙ be the diagonal corners of Vₙ and let ρₙ rotate a word to
the right by one, with no sign. On Dₙ use the periodic Hamiltonian Hₙ
obtained by taking all n cyclic translates of each of

    a = m m*,
    G = m* m − (1⊗m)(m*⊗1) − (m⊗1)(1⊗m*).                           (2)

Take n≥3. The open sum, omitting the pair across the end, is Δₙ.
Indeed the terms with disjoint operations cancel between the two
orders, and the overlapping terms are just (2). Thus (1) gives
Hₙ≥(cn−||G||)I for all large n. Conversely, if Δₗ>η I for even one
length l, then cutting into blocks of size l and a remainder gives
(1). Each cut costs at most η in the lower bound and the remainder
has nonnegative open energy. If Vₗ=0 then all longer words vanish.

For r∈ℤ and complex β put

    Kₙ(r) = (−1)^{rn} ρₙ^r exp(−β Hₙ).

We will use functions Fᵣ with the following Taylor series in z at zero,

    log Fᵣ(z,β) = Σ_{n≥3} (−1)^{n−1} zⁿ tr Kₙ(r) / n.              (3)

We need the following analytic facts. We give details in §§2–3.

* Fᵣ is entire in both variables. Write fᵣ(β)=Fᵣ(1,β). Under (1)
  none of the fᵣ is identically zero, and fᵣ(β)≠0 for real β>0
  and |r| sufficiently large.
* Sums like Σ (−z)ⁿ tr(Kₙ(r) Bₙ) for a fixed local insertion Bₙ
  are meromorphic, with poles only at zeros of Fᵣ. Here Bₙ acts
  on a fixed interval of a cyclic word and by the identity outside.
  The same holds for holomorphic local insertions with a tail
  decreasing faster than every exponential in the interval length,
  uniformly on compact β sets, as specified in §2.
* Let mᵢ:Dₙ₊₁→Dₙ merge in position i, without sign, and let
  mᵢ* split. The series

      Σ_{n≥N} (−z)ⁿ Σ_{k=3}^n (−1)^{k−1} tr(Kₙ(r) mₖ m₁*)          (4)

  is meromorphic with poles only at zeros of Fᵣ and Fᵣ₊₁.
  Here and below we may take any sufficiently large fixed N.
  Changing finitely many coefficients by entire functions never
  affects a claim about poles or principal parts.

## 2. Transfer in the spatial direction

We include the analytic construction to keep track of which determinants
can occur in the denominators. Work with ordinary tensor powers of the
finite-dimensional letter space, using an orthonormal basis by corners.
Extend the pair operator h=a⊗1+G by zero on noncomposable pairs.
It preserves the endpoints of a composable pair. Thus the periodic
sum of h preserves the cyclic path space, and restricts to Hₙ.

There are Hilbert–Schmidt operators Mᵤᵛ, holomorphic in β, indexed by
input and output letters, such that the matrix entry from the input
word u to the output word v of exp(−β Hₙ), extended by zero off
cyclic words, is

    tr(M_{u₁}^{v₁} ⋯ M_{uₙ}^{vₙ}).                                  (5)

Use row input and column output in this product. Here is a direct
construction. Write h=Σ_l B_l⊗C_l, a finite sum. On each bond take
a list of events (s,l) with 0<s<1 in increasing order of s. Use
Lebesgue measure on the ordered simplex times counting measure on
the types l, including mass one at the empty list. If there are b
types the total mass is exp(b). Use the L² space of lists, with an
additional finite index for a vertex at the bond. The kernel at a site
has as row and column variables the lists on the preceding and following
bonds. Require their vertices to be the start and end of the input
letter. In chronological order apply C_l from the preceding list and
B_l from the following list to the input letter, and take the coefficient
of the output letter. Multiply by (−β) to the power of the size of the
following list. Ties can be ignored. Each kernel is entire in the
Hilbert–Schmidt norm, by the factorial simplex volumes. On taking
the trace in (5), ordering all events together gives the exponential
series for the sum of the bond operators. Absolute convergence follows
also by bounding every local matrix by its norm. The vertex tests
project the input, so (5) follows. These kernel traces use at least
two factors and can equally be computed by finite-rank approximation.

For each fixed r, (5) gives a Hilbert–Schmidt operator Tᵣ with

    tr(Tᵣⁿ)=tr Kₙ(r),             n≥3.

Indeed close the letters by vᵢ=u_{i+r}, subscripts cyclic, and put
the sign (−1)^r at each site. For r>0 keep the list of letters
uᵢ,…,u_{i+r−1} as a finite auxiliary index on the preceding bond.
Drop the first letter and append vᵢ. For r<0 store u_{i+r},…,u_{i−1},
read the first as vᵢ, drop it and append uᵢ. For r=0 sum the
diagonal letter entries. This counts each closed labeling once, also
when |r|≥n.

Here are the elementary determinant details. For a Hilbert–Schmidt T,
the regularized determinant det₂(1+zT) has the expansion (3) starting
at n=2 with tr(Tⁿ). It is the limit of
det(1+zT') exp(−z tr T') for finite compressions T'. This follows
from their uniformly convergent logarithmic series on small disks
and the bound exp(|z|²||T'||₂²/2) everywhere. For the bound use
|1+w|²≤exp(2 Re w+|w|²) on the eigenvalues and triangularize.
The compressions converge in Hilbert–Schmidt norm, locally uniformly
also for a holomorphic family. The bound and the power series give
local uniform convergence on all disks by the Cauchy estimates.
The zeros are precisely the failures of invertibility of 1+zT.
For detail, write T=U+V locally with U finite rank and ||zV||<1,
using fixed finite-dimensional compressions for U. Factor
1+zT=(1+zV)(1+z(1+zV)⁻¹U). The determinant is the product of
det₂(1+zV), the ordinary finite-rank determinant of the second
factor and exp(−z tr U), by the finite-dimensional formula and
passage to the limit. The first factor is nonzero by the logarithm
series. The same factorization gives a meromorphic inverse with
poles only on this zero set. Taking T=Tᵣ and multiplying det₂
by exp(z² tr Tᵣ²/2) proves the assertion about (3).

A local insertion in the trace changes the letter tests only on
a finite interval, enlarged by |r| on either side if necessary.
Outside it, the product is an ordinary power of Tᵣ. More explicitly
one can sum over all letter indices in the enlarged interval,
leaving the two boundary lists of |r| letters open. This gives
a matrix of products of the kernels (5) on the interval, with
coefficients from the insertion and the remaining letter equalities.
We may include two extra ordinary sites in the interval to make
the product trace class. Summing the complementary powers of
−zTᵣ uses (1+zTᵣ)⁻¹. For an insertion on l sites, on compact
parameter sets the trace norm of the matrix just described is at
most C^{l+1} times the norm of the insertion for C depending on
the compact set and r. This follows by counting the letter choices
and using the Hilbert–Schmidt bounds on all the kernels. The
short lengths n≤2l+2|r|+6 can be treated separately with the same
type of exponential bound, by ||Hₙ||≤C'n. Thus the argument also
works for a sum of local insertions of increasing lengths l whose
norms decrease faster than every exponential. Each term need only
be specified for n larger than a fixed affine function of l, with
the same exponential estimates for the short lengths if included.
An error of norm decreasing faster than every exponential in n
contributes an entire function.

For (4), in tr(Kₙ(r)mₖ m₁*) the letters before the split are
xᵢ=v_{i−r}. After splitting x₁ and merging at k, the input to (5)
satisfies uᵢ=x_{i−1} for 3≤i<k and uᵢ=xᵢ for k<i≤n.
The split and merge supply the coefficients at the remaining sites.
Thus there are two ordinary runs, with displacements r+1 and r.
The factor (−1)^{k−1} changes the site sign on the former run,
up to a fixed sign at the ends. Enlarge the two exceptional
intervals by |r|+3 sites on each side. When disjoint, the two
lengths remaining range independently over nonnegative integers,
with only finitely many initial terms to adjust. The same finite
letter summation at each interval gives two fixed matrices joining
the two auxiliary spaces. The sum uses the two resolvents between
them. When the intervals overlap, one run has bounded length and
there are only finitely many cases with a single ordinary run,
or bounded total length. This proves the assertion about (4).

## 3. Nonvanishing for large rotations

First, (1) implies that for large real β, (3) converges at z=1
with an exponential bound on the tail, for every r. Indeed
dim Dₙ≤dⁿ for d=max(1,dim J), and Hₙ≥cn I/2 for large n.
In particular fᵣ is not identically zero and f₀ is then positive.

Fix now any real β>0. We claim that, for large enough |r| depending
on β, the traces in (3) decay exponentially in n. It suffices to
use r>0 by taking adjoints. Write n=pr+s with 0≤s<r, and take p≥2.
Cut at the ends of the p full blocks and the possible remaining block.
On the tensor product of these open path spaces use the sum H₀ of
the open Hamiltonians. Restricting to composable seams and adding
the missing copies of G recovers Hₙ. Each missing G is a fixed
finite sum of tensor products at the two block ends with the sum
of products of norms at most a constant B. To see this, use the
matrix units on the two letters, compressing to open paths within
each block. Each missing G preserves composability across its seam
and the external endpoints of its pair. The projection onto composable
seams is likewise a sum of at most b^{p+1} products of norm at most
one in every block, by choosing the vertex at each cut, for a fixed b.

Expand the exponential in the added bonds by ordered integrals,
with exp(−tH₀) between consecutive insertions. At order j, the
sum of the products of block norms is at most

    b^{p+1} exp(−β cpr) ((p+1)Bβ)^j / j!.

Here every full block contributes the energy bound cr throughout
the time interval, and the leftover block has nonnegative open energy.
Closing a product of block maps by ρₙ^r costs at most d^{2r} times
the product of the norms. Indeed extend block maps by zero to all
letter tensors. The output on each of the first p−1 full blocks
is identified with the input of the next one. Compose these maps
in order, leaving at most r+s letters to close by a permutation.
This proves the bound. Summing in j gives exponential decay in n
as soon as βcr>log b+Bβ, with r large enough for (1).
This proves fᵣ(β)≠0 for large |r| at each such β.

## 4. Moving a merger through the heat operator

For fixed n, define mᵢ:Dₙ₊₁→Dₙ for every integer i by
mᵢ=ρₙ^{i−1}m₁ρₙ₊₁^{1−i}. This fixes the convention even when a
merger crosses the chosen end of the word. Use the same translation
for any maps between these two lengths. We construct maps Qᵣ,ᵢ
with

    mᵢ Kₙ₊₁(r) = Kₙ(r)(mᵢ − Qᵣ,ᵢ − Qᵣ,ᵢ₊₁),                      (5a)
    Qᵣ₊₁,ᵢ = mᵢ₋₁ − Qᵣ,ᵢ₋₁.                                      (5b)

The second rule is reversible. It suffices to prove (5a) for r=0
since mᵢρₙ₊₁=ρₙ mᵢ₋₁ and the sign changes between neighboring lengths.

There is a three-letter map U to two letters such that

    Hₙ mᵢ − mᵢ Hₙ₊₁ = Uᵢ₋₁ + Uᵢ,                                  (6)

with Uᵢ starting at i. To check this first on open chains, all
terms disjoint from the merge cancel. The terms inside the merged
pair cancel since Δ₁ m=m Δ₂. What remains is a contribution from
each neighbor, with just one at an end. On three input letters
the two end contributions are equal by Δ₂ d₃=d₃ Δ₃ with d₃=m₁−m₂.
Call this common map U. This proves (6) also on the circle, by
placing the merger in the interior and then translating. All these
equations are used only above a fixed minimum length.

We can therefore take

    Q₀,ᵢ = −∫₀^β exp(t Hₙ) Uᵢ₋₁ exp(−t Hₙ₊₁) dt.

In the traces below Qᵣ,ᵢ is multiplied by a split within fixed
distance of i. The resulting degree-zero insertion satisfies the
locality estimates of §2. Here are details for the integral. Expand
the conjugated map in powers of the operation Y↦HₙY−YHₙ₊₁.
Use an interval starting with the three input letters, extended by
identities outside, with the output interval one letter shorter.
At each step all disjoint terms cancel, and there are at most a
constant number of terms growing the interval by one letter.
After j growth steps there are at most C(j+3) choices for terms
inside the interval. All operations cost a bounded factor in norm.
Consequently the sum of norms at fixed j, for |t|≤T, is bounded by

    C₀ (C₁ T)^j exp(C₁ T(j+3)) / j!.

Indeed in order k choose the j growth steps in binom(k,j) ways
and sum with the factorial k! in the denominator. This gives a
sum of local maps with faster than exponential tails. One can
stop the local expansion when j reaches ⌊n/3⌋. For later steps
use the bound O(n) on the full operation, still bounded by
C(j+3) after this stopping point. The resulting remainder decreases
faster than every exponential in n. Equivalently one can translate
the initial interval away from the ends before expanding. A fixed
number of translations and the extra split in the traces preserve
these estimates. This proves the assertion for every fixed r by (5b).

## 5. Pairing the principal parts

Use meromorphic functions of β, identifying two if their difference
is entire. We denote this equivalence by ≡. All infinite sums below
are first taken with the factor (−z)ⁿ for small z and then evaluated
at z=1 by §2. This means first taking β away from the isolated zeros
of the finitely many relevant fᵣ and then using meromorphic continuation.
In particular a factor 1−z gives zero on evaluation, and shifting
the lower bound N changes only an entire function. Write Kₙ=Kₙ(r)
and Qᵢ=Qᵣ,ᵢ when r is fixed. Put

    Aᵣ = Σ (−1)ⁿ tr Kₙ (Q₂ − m₁) m₂*,
    Bᵣ = Σ (−1)ⁿ tr Kₙ (Q₂ − m₂) m₁*.

Both have poles only at zeros of fᵣ. We will prove

    fᵣ'/fᵣ ≡ Aᵣ + Bᵣ,                Bᵣ ≡ Aᵣ₊₁.                      (7)

For the first identity differentiate (3). By cyclic translation,
Hₙ/n in the trace can be replaced by

    mᵢ mᵢ* + mᵢ* mᵢ − mᵢ₋₁ mᵢ* − mᵢ₊₁ mᵢ*,

where in mᵢ* mᵢ the merger has input of length n. Reindex this
term from length n+1 and use

    tr Kₙ₊₁ mᵢ* mᵢ = tr Kₙ (mᵢ − Qᵢ − Qᵢ₊₁) mᵢ*

by (5a). It enters with opposite sign. The two copies of mᵢ mᵢ*
cancel, leaving the indicated Aᵣ and Bᵣ after translating the sites.

For the second identity let

    Cₙ(i) = tr Kₙ (mᵢ − Qᵢ) m₁*,
    Eₙ(i) = tr Kₙ mᵢ m₁*,
    Sₙ = Σ_{k=3}^n (−1)^{k−1} Eₙ(k).

For 2≤i≤n equation (5a) gives

    Cₙ(i) + Cₙ(i+1) = Eₙ₊₁(i+1) + Eₙ(i+1).

Indeed tr(mᵢ Kₙ₊₁ m₁*)=tr(Kₙ₊₁ m₁* mᵢ) and m₁* mᵢ=mᵢ₊₁ m₁*
by disjointness. Sum with signs (−1)^i to obtain

    Cₙ(2) = Sₙ + Sₙ₊₁ + (−1)ⁿ tr Kₙ Qₙ₊₁ m₁*.

In the sum defining Bᵣ the two S terms cancel on evaluation, by
the assertion about (4). Finally Qₙ₊₁=Q₁ ρₙ₊₁ by the translation
convention, so

    tr Kₙ Qₙ₊₁ m₁* = tr ρₙ Kₙ Q₁ m₂*
                    = (−1)ⁿ tr Kₙ(r+1) Q₁ m₂*.

Since Bᵣ sums −Cₙ(2) with the alternating sign, (5b) now gives
Bᵣ ≡ Aᵣ₊₁, as asserted.

## 6. The sign

Fix β₀>0 real. Let hᵣ be the order of the zero of fᵣ there, using
zero when fᵣ(β₀)≠0, and let pᵣ be the residue of Bᵣ. By §§2–3 both
sequences have finite support. Equation (7) gives

    hᵣ = pᵣ₋₁ + pᵣ.

Consequently Σ_{r∈ℤ} (−1)^r hᵣ=0. As Hₙ is Hermitian and commutes
with rotation, f₋ᵣ is the complex conjugate of fᵣ on the real axis,
first by (3) near z=0 and then at z=1. Thus h₋ᵣ=hᵣ and h₀ is even.

The entire function f₀ is real on the real axis. It is positive
for large positive β by §3, and cannot change sign on β>0. At β=0,
tr Kₙ(0) is tr Pⁿ with P the dimension matrix of J. By (3),

    f₀(0) = det(I+P) exp(−tr P + tr P²/2).

The exponential is positive and I+P is the Cartan matrix. Its
determinant is ±1 by finite global dimension. Hence it is +1.

## Canonical implications

In any complex counterexample the uniform upper bound on minimum
bar energy follows in every product metric. In particular the
stationary-state conditions of [the local contraction](2026-12-12-201556-local-contractions-and-cyclic-rotation.md)
and the [fixed-vector argument](2026-12-12-205312-fixed-vectors-and-bar-correlations.md)
would apply without a real form. The argument here does not prove
(1) for all algebras of finite global dimension.
