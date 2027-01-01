# Fixed multiplication tables with prescribed jumps of the big finitistic dimension

Date: 2027-01-01T06:34:09+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Results

Write B for the big left finitistic dimension. In this note
all algebras over fields are connected split basic with
two simples, radical cube zero, left little dimension two
and both right dimensions zero.

**Theorem.** Let 𝒫 be any computably enumerable list of
integer polynomials in a fixed finite number of variables.
There is one algebra free of finite rank over
the polynomial ring ℤ[t₁,…,t_d], with multiplication table
affine linear in the parameters, whose specialization at
every λ in every field k satisfies

    B(A_λ)<∞   ⇔   P(λ)=0 for some P on the list.                        (1)

The first successful test even determines B by an exact
time formula below. Consequences include the following.

* In characteristic zero, for a **fixed** one-parameter
  table with integer coefficients the set of nonnegative
  integer specializations with B finite can be any
  computably enumerable set. Thus B finite can be
  Σ⁰₁-complete with the dimension of the algebra fixed.
  For a suitable such table no computable function of
  the integer input bounds the finite values.
* For **one** algebra free of finite rank over ℤ, the set
  of primes p with B finite after reduction to any field
  of characteristic p can be any computably enumerable
  set of primes. The characteristic-zero value is infinite.
  Even for one fixed integral algebra, deciding finiteness
  from the prime can thus be Σ⁰₁-complete and the finite
  values need have no computable bound in p.
* Without a parameter or a fixed-rank requirement, a
  machine which halts after h steps gives B=h+3. A
  nonhalting machine gives B=∞. This sharpens the time
  bounds of the [two-simple transducer proof](2027-01-01-063144-the-big-finitistic-dimension-is-undecidable-on-two-simples-with-radical-cube-zero.md),
  used throughout at proved/agent level.

For the first bullet use the list t−a for the desired
integers a. For the second use the list of the desired
primes as constant polynomials. In either case, for a
noncomputable set the time formula permits no computable
bound on finite B. Indeed the formula will bound the
number of single steps of a fixed deterministic machine
before an announcement giving equality in the field.
Checking the announcements up to that time would decide
the set.

## 2. Prescribing the first tuple

We first describe a small change to the algebra of the
transducer proof which gives the exact time formula. We
use its notation, in particular the operator letters Λ,
the s by s polynomials P_λ including P_δ, and the rows
(4)–(6). Preserve its ε terms for use in the finite
resolution of §7.

For each old λ, including δ, adjoin s² independent new
letters η_{λ;ac}. In P_λ add η_{λ;ac} to the entry in
row a and column c. Use zero as the full polynomial for
each new letter itself. In (6) there replace u² B_a β_j
by

    ∑_c P_{δ;ac} B_c β_j,

with the same word convention, using separate fresh
coordinates for each j and the same list of rows for
every j. In (5) include all new letters as well. The
test blocks (4) and the multiplication rule are unchanged.

All the independence arguments of §4 still use the
unique A_t terms and the triangular word equations.
In particular there are no new products starting at
vertex 0, or starting with a_*. The arguments for simple
summands, the right dimensions and the finite upper bound
of §5 apply literally. So does the construction of the
finite pd-two module of §7, using zero for the extra
operators at the first step. More generally it still
works if the tape matrices D_λ are weighted by scalars,
provided the entry for x writes the initial word as
before. Indeed the scalar evaluation of that word in
§7 is zero.

### A. Reading from degree two

In any finite length minimal resolution, the new letters
act by zero in every normalized tuple from degree two on.
For degrees ≥3 this follows from (9) there. In degree
two, use im F₂=ker M₁. For λ one of the new letters
the equations (5) on the first step are exactly

    A_{1,t} y_{a,λ}+ B_{1,a} α_λ=0                    (1≤a≤s).

The block with the same coefficients in (4) is injective
already at that step. Hence α_λ=0, as claimed.

Also the decomposition by s identical kernel spaces holds
already at degree two. Indeed at the first step A_{1,◦}
and A_{1,t} are injective by (4). In the equations at
vertex 1, the w-coordinates for any fixed β_j are therefore
uniquely determined if a solution exists, first by the
word rows, then by (6). Whether there is a solution is a
linear subspace condition β_j∈K₂⊆W₁. This condition is
identical for all j and the systems use disjoint variables.
Thus im F₂=ker M₁ and injectivity of F₂ identify the
stacked map B₂ with an isomorphism onto K₂^s inside
W₁^s. In the notation of (8) this proves

    V₂=im t₂ ⊕ K₂.

Use as δ₂ the inverse of t₂ on its image and zero on K₂.
From degree two onwards the whole argument of (9)–(10)
therefore gives a trajectory of the **original** formulas
(2)–(3), since the new letters act by zero. If there are
exactly H≥1 successful passages before the transducer
fails as in the earlier proof, we obtain

    B ≤ H+2.

### B. An extra step at the start

Conversely use the trajectory of §3B of the transducer
proof with countably infinite spaces and number it from
degree two. It has H+1 nonzero terms when H is finite.
At degree one choose V₁ countably infinite, choose a
decomposition into two countably infinite spaces and an
isomorphism t₁ onto the second. Use the first space K₁
so that K₁^s is identified with the given V₂. Use the
standard inclusion B₁ and projection ρ₁ of (8). Choose
δ₁ as above for this decomposition. Use identities for
L₁,x₁,R₁ so their test holds, with arbitrary choices of
the other old letters besides t₁.

For any endomorphism of V₂ specified by s by s blocks
we can now achieve it in (9), or for δ in the modified
(10). Indeed the extra term in each block is the
compression of one independent operator on V₁ to K₁.
Subtract the original contribution and prescribe that
compression arbitrarily by extending by zero. This realizes
the prescribed tuple and δ₂ in their entirety, with the
new letters automatically zero from degree two onwards.
The resolution of §6 of the earlier proof thus reaches
degree H+2. The same construction gives unbounded finite
pd if there is no last passage. This proves

    B=H+2

with the infinite convention. For the unweighted machine
in §2 there, H=h+1 when there is a halt at h.

## 3. Reading a scalar at each passage

Use a fixed deterministic machine running forever which
enumerates the prescribed polynomials. At an announcement
step it has written, on a distinguished track, a finite
string coding the current polynomial and has a distinguished
state on the head. At all other steps it has no announcement
state. These can plainly be included in the machine, with
as many ordinary preparatory steps as needed. Use the
transducer of §2 of the earlier proof on this machine,
with the extra start letter x still writing the initial
word w₁. It gives an infinite sequence of configuration
words w_j.

For j≥1 define a scalar a_j to be 1 except at announcement
steps, where it is the value of the polynomial on the
distinguished track at the given parameter. Put a₀=1.
A finite-state weighted reading of the configurations
computes these scalars with entries affine linear over ℤ
in the parameters. Here are details.

* Write each polynomial as a sum of signed monomials with
  repetition, using the empty monomial for 1. Use one
  symbol per variable factor and a terminal sign symbol
  for each monomial. All other marks are ignored. One
  may represent zero by an empty sum.
* A register row (a,b,1), initially (0,1,1), is multiplied
  by a fixed three by three matrix for each letter. On
  a variable t_i replace b by b t_i. On a sign replace a
  by a±b and reset b to 1. Else do nothing. The last
  readout selects a. This is ordinary matrix multiplication
  with affine linear entries.
* Tensor this reading with a finite two-state test for
  occurrence of the announcement flag. The readout on
  nonannouncements is zero. Add a direct summand giving
  one exactly when there is no flag. This supplies a
  fixed initial row and final column and a matrix per
  tape symbol, computing a_j on w_j.

Combine this with the deterministic transducer using
product states in the interior of the word. The left
boundary, read only from the common start state 1, initializes
the row. The right boundary returns only to 1 with the
specified column. The ordinary transitions use the indicated
weights. The word written on **each individual input
letter** still depends only on the underlying deterministic
state and that letter. In particular all weighted paths on
a given configuration with its two boundaries have exactly
the same sequence of output fragments, even when some
fragments are empty. Their weights sum to a_j. The letter
x still has only the transition 1 to 1 with weight one.
All transition entries are now a scalar times a word,
and only the scalar uses the parameters.

## 4. Why cancellation of the weights survives arbitrary compressions

Use the formula of §3 of the transducer proof with these
weighted matrices. The number s counts the new states.
Define H as the first j≥1 with a_j=0, or ∞ if none.
We claim that the same formula B=H+2 holds.

In the induction of §3A there, consider evaluation of
the configuration w_j, j≥1, on any step n≥1, with
arbitrary endomorphisms of the last tensor factor inserted
between tape letters and at the ends. Expand in the first
state index. Every contribution starts and ends at 1.
After removing the scalar weights, it is exactly the
same expression for every weighted path. This is because
the output fragments are identical position by position
and the insertions, inclusion and projection do not use
the chosen state. The common expression is the word
w_{j+1} at step n−1 with insertions acting only on
the last factor, and with the outside projection and
inclusion. Therefore the only possibly nonzero block is
a_j times that expression. This holds also when there
are no nonzero weighted paths. Iterating, vanishing of
any of a_j,…,a_{j+n−1} forces the entire value to vanish.
As before x at step n≥2 uses ε=0 at the preceding step
and writes w₁. Thus x is zero for n>H, giving the upper
bound by §2A of this note.

In the explicit trajectories of §3B there, x at step n
is now

    (a₀⋯a_{n−1}) Π_n,

where Π_n projects to the all-1 coordinate. Hence L x R
is a nonzero scalar times the identity at every step
through H. The trajectories through these indices exist,
and §2B here gives the lower bound. This proves the claim.

Finally we may use all the formal word rows before
specializing any coefficient, including rows computing
a monomial whose scalar later vanishes. Place the scalar
only in the final sum of (5). The independence of all
length-two coordinates uses none of these scalars.
Associativity and the basis of the algebra are valid
over the polynomial ring itself, and no dimension changes
under specialization. This proves (1) and all the stated
consequences.
