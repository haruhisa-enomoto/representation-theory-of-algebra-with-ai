# Which values of the finitistic dimensions can one algebra have consistently?

Date: 2027-01-01T10:12:10+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let T be a consistent computably axiomatized extension of ZFC. Use
finite-dimensional algebras. Write f for the supremum of the projective
dimensions of **finitely generated** modules of finite projective
dimension and B for the same supremum allowing arbitrary modules.
Use subscripts L,R for the sides. We ask which exact answers are
consistent with T for **one fixed finite multiplication table**.

## 1. One bit on three simples

There is a connected split basic algebra over 𝔽₂ with three simples
and J³=0 for which ZFC proves

    f_R = B_R = 0,        1 ≤ f_L ≤ B_L = 2,

while both f_L=1 and f_L=2 are consistent with T. In particular each
of the following is independent.

* Does any finite module have projective dimension two?
* Is every finite module of finite projective dimension of projective
  dimension at most one?
* Is the big finitistic dimension attained by a finite module?

One can require the witness of pd two to be indecomposable by taking
a summand. The answer to the first question in standard mathematics is
no. At the preceding threshold there is no such example over a finite
field. Indeed f_L=0 iff B_L=0 iff the right socle contains all right
simples, a finite test.

Here and below the table can be taken integral and free of finite rank,
with the same consistency statement **over all fields at once**. There
is also a single three-simple version in which (f_L,B_L) has all three
consistent answers (1,1),(1,2),(2,2), and the right side stays zero.

## 2. Both sides and the full range

For each line in this list there is a single connected split basic
table. It has Dᵇ(mod A)=thick(A⊕DA) on all fibres in the first two
lines, as well as in §1. Here D is field duality.

* **Seven simples, J³=0.** All nine pairs of rows from
  (1,1),(1,2),(2,2), independently on the two sides, are consistent.
  ZFC proves there are no other answers.
* **Twelve simples, J⁵=0.** Every quadruple satisfying

      1 ≤ f_L ≤ B_L ≤ ∞,         1 ≤ f_R ≤ B_R ≤ ∞                    (1)

  is consistent. This includes all choices of two positive little
  dimensions, independently finite or infinite. In particular equality
  of the two little dimensions, their finiteness separately and the
  two assertions that f=B are all undecided. The restriction to positive
  values costs exactly the decidable socle tests.
* **J³=0.** Prescribe four adjacent ranges {m,m+1} with their own
  positive lower endpoints. Assume the lower endpoint for f is at
  most the upper endpoint for B on each side. Every answer in these
  ranges satisfying (1) is consistent and ZFC proves the ranges.
  For instance taking {1,2} and {2,3} on each side gives **four
  freely independent exact values**, with all 16 combinations.

Alternatively for one positive pair with no upper cutoff one can keep
the opposite pair zero, with six simples and J⁵=0. Thus even finiteness
of the little finitistic dimension can be independent while the
opposite little dimension is provably zero.

Independence of the big value with a **provably constant little
value one** is possible with just two simples and J³=0. Here the two
right values are zero. In that example it is finiteness of B_L that
is independent. All standard positive finite projective dimensions
on finite modules on the left are one even in models where B_L is
arbitrarily large.

## 3. Proof and uniformity

Use P from [the proof-search lemma, §2](2027-01-01-100525-finitely-generated-modules-and-simultaneous-independence-over-zfc.md).
It never converges in the standard integers under the consistency
assumption. Any constant partial program, including one with a
specified output, can consistently be substituted for it by asserting
equality of partial functions. A new address suffices for each table.
All applications here are uniform ZFC constructions, with the
algebraic inputs at proved/agent status by Codex /root/singularity.
We use their proofs from **enumerations**, without first evaluating
any enumeration in the standard integers.

For one positive pair start with the default (1,∞). If P returns a
valid code at the chosen address, replace the default by the pair
(a,b) that was coded, using a separate symbol for ∞. Ignore illegal
outputs. This gives uniform enumerations of

    U_n = {f≥n},             W_n = {B<n}.

Before the event only U₁ (among n≥1) holds. On the event enumerate
all the new true thresholds by dovetailing. All tests are constant on
Spec ℤ, either empty or the whole space. They always satisfy the
necessary inclusions, as is provable from the code. The logic works
unchanged for finite ranges using the default (least f, greatest B),
and for several pairs with a tuple of outputs. Thus the construction
works in every model of T, including models whose first such event
occurs after every standard stage. A single prescribed tuple gives
one consistency assertion over every field.

For clarity the needed algebraic results and their interfaces are
as follows.

1. [Positive pairs, §§1–2](../../representation-at-infinity/notes/2027-01-01-072031-all-positive-pairs-of-finitistic-dimensions-over-the-parameter-space.md) construct a finite
   presentation H₁ from these enumerations, admitting a nonzero finite
   module exactly on U₂ and a nonzero arbitrary module exactly off
   W₂. Register and counter instructions use only finite descriptions.
   The split inclusions enforce the computation. This allows divergence
   and does not require a decision whether an instruction is ever
   reached. [The three-simple construction](../../representation-at-infinity/notes/2027-01-01-071811-projective-dimension-two-is-already-undecidable-on-three-simples.md)
   turns precisely these two tests into f_L=2 and B_L=2, with both
   dimensions already between one and two. It also proves the socle
   criterion. For §1 with B_L fixed use W₂ empty and enumerate U₂
   on convergence.
2. [The two-side construction](../../representation-at-infinity/notes/2027-01-01-073200-independent-exact-specialization-of-all-four-finitistic-dimensions.md), §2 for seven simples
   and §1 using [the full positive construction](../../representation-at-infinity/notes/2027-01-01-072031-all-positive-pairs-of-finitistic-dimensions-over-the-parameter-space.md)
   for twelve, takes the two enumerations independently for the two
   sides. It proves the *exact* dimensions over each field. In
   particular B=∞ can result from never enumerating any upper test,
   without an infinite input table. The six-simple version is the
   one-sided positive construction itself.
3. [Independent adjacent thresholds](../../representation-at-infinity/notes/2027-01-01-074434-exact-independent-finite-thresholds-with-radical-cube-zero.md) requires only
   enumeration of attaining the upper little value and of attaining
   the lower big value. Use the same default and then print the tests
   for the chosen legal output.
4. For the two-simple assertion use the [two-simple calculation with
   f_L=1](../../representation-at-infinity/notes/2027-01-01-074717-undecidable-big-dimension-with-every-positive-finite-module-pd-equal-to-one.md) on the program that waits for convergence.
   Its formula is B_L=h+3 for a halt at time h and ∞ otherwise.

With no event the standard values in the first three constructions
are the indicated defaults. These results separate consistency from
truth in ordinary natural numbers. None gives different values in
forcing extensions for a fixed finite-field table.

### More general joint prescriptions

In each of the first three lines of §2 one can also require an
arbitrary finite list of **allowed joint tuples** with a least
element in the order given by increasing f's and decreasing B's.
Use this element as default and accept only outputs from the list.
ZFC proves the disjunction, with each disjunct consistent with T.
The same argument works for finitely many tables simultaneously.
For a finite disjunction with ordinary numerical endpoints, the
least-element condition is necessary if T is arithmetically sound
and the disjunction is provable for fixed finite-field tables, with
every listed answer consistent. Indeed the actual tuple is listed.
Every true f≥n has a standard finite witness, and every true B<n
has a [finite certificate](2026-12-31-210917-finite-certificates-for-big-finitistic-bounds.md).
ZFC can therefore verify all such true numerical lower or upper
tests individually. Hence the actual tuple is least. This necessity
argument alone uses soundness.

### Independent choices across characteristics

For the first three constructions and §1, replace the address by
one address per positive prime. For the extra tests at p enumerate
the closed condition p=0 on Spec ℤ. Use the default at the generic
point. These sets are uniformly enumerable unions of constructible
tests and a given field satisfies at most one of the prime conditions.
All combinations on standard primes, even noncomputable assignments,
are simultaneously consistent by finite satisfiability and compactness.
A computable prescription provably total in T can instead be required
internally on all primes by the equality of partial programs.

For a version independent of T, use the column program of the
proof-search lemma, assigning primes computably to (theory index,
address) pairs. This gives one table before T is chosen. For each
consistent T its infinite column of primes has the full joint
freedom just described. Alternatively use one free table over ℤ[t],
already over 𝔽₂ after reduction, and the disjoint tests g_j(t)=0
in characteristic two for an effective list of distinct monic
irreducibles in 𝔽₂[t]. One concrete list can be obtained by taking
t first and at each step the first irreducible factor of one plus
the product of the preceding list. The degrees need not be bounded.
The column is now a sequence of points over the **single field**
algebraic closure of 𝔽₂. At these specializations even the numbers
of simples, radical bounds and vector-space dimensions are fixed
across the entire sequence.

Over ℂ one may even use the ordinary integer parameters j=0,1,…
in one polynomial table. For the jth test use t=j together with
t≠i for every 0≤i<j. The exclusions ensure disjointness also in
positive characteristic, so the integral construction still applies.
This gives, in particular, a fixed dimension and a single polynomial
family on the affine line over ℂ in which all nine finite answers
from §2 are independently prescribable at every standard nonnegative
integer. As above the whole family may be fixed before T if one uses
the T-column of parameters.
