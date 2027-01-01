# Independence when all ordinary halting questions have their true answers

Date: 2027-01-01T10:21:18+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. What additional axioms do we allow?

Let T extend ZFC and have a computable axiom enumeration. Write

    T⁺ = T + all true Π⁰₁ sentences of arithmetic.

Equivalently add the correct answer to every halting question for
an ordinary program with standard integer input. The affirmative
answers are already provable by a finite run. A Π⁰₁ sentence can
be written as absence of a counterexample to a computable finite
test. We assume **consistency of T⁺**, or equivalently that T proves
no false Σ⁰₁ sentence. This is a stronger assumption than consistency
of T. It follows for example from existence of a model of T with
standard natural numbers.

All models used below are correct about every such individual
halting question. They can still have nonstandard integers. They
also know every true ordinary arithmetic consistency sentence for
a computably axiomatized theory. Consequently the new results survive
adding all such true consistency assertions at once. The variation
cannot be obtained by set forcing between universes with the same
integers.

Both here and in [the original lemma](2027-01-01-100525-finitely-generated-modules-and-simultaneous-independence-over-zfc.md) one can use a
**single construction** against any uniformly computable sequence
of theories T_i, assuming the corresponding consistency hypotheses
for each one separately. They need not be jointly consistent.
For instance one may include ZFC+V=L and ZFC+¬CH in the same list,
as well as any chosen uniform list of large cardinal extensions,
under the respective hypotheses. This will follow from the proof.
It would be impossible to include all consistent effective extensions
with no restriction on how the list is given.

## 2. The proof search with one oracle

Let K be the set of ordinary halting computations. All its uses
inside a theory mean the set defined there by the usual arithmetic
formula for halting. There is a single oracle program P such that,
assuming each T_i⁺ consistent,

* in ordinary arithmetic P with oracle K returns no value anywhere,
* for every i and every oracle program Q, the sentence P^K=Q^K as
  partial functions is consistent with T_i⁺.

To construct it, enumerate proofs using the oracle K to recognize
the extra true universal arithmetic sentences. One can use the
equivalent axioms asserting nonhalting for each code outside K.
Dovetail over the theories too. As in the original lemma, on input
x search for the first proof, in any of the theories, that the
program's own code z and some q give different partial functions
when both have oracle K. On finding it run q with that oracle on x.
Use z=s(a,a) from the ordinary compiler for oracle programs applied
to the code a which does this with z=s(b,b) on inputs (b,x). The
search and the order of ties are independent of x.

If a first success occurs in the actual search, every oracle answer
in that finite prefix is correct and verifiable in each T_i⁺. For a
positive answer give the finite computation. For a negative answer
use its universal axiom. In the very theory yielding this proof
one can now prove equality to q, for every input in the model,
a contradiction. So there is no such proof and deduction gives
the assertion. Dropping the oracle and the extra axioms gives the
same simultaneous version under consistency alone.

In particular an arbitrary assignment on standard addresses is
jointly consistent in each theory by compactness, using programs
with finite prescribed graphs for the finite subproblems. A single
total computable assignment can be imposed internally if the
theory proves its totality.

## 3. An ordinary enumeration for the algebra

No oracle is used to compute the multiplication tables. A halting
computation of P^K(a) is certified by a transcript, including witnesses
for all positive oracle answers. Ordinary finite checks verify the
program steps, witnesses and output. Every negative oracle answer
has to pass every time bound. Thus validity of a transcript is Π⁰₁.
In particular any event asserting convergence with output satisfying
a fixed decidable condition is Σ⁰₂.

At stage s choose the least candidate transcript of code ≤s passing
the finite checks and all the negative checks through s steps. If
none passes, use a special label carrying s. Print once at the
initial stage and once at every change of this choice. In each
model of ZFC this ordinary stream is finite iff a valid transcript
exists. If there is one, all smaller invalid candidates eventually
fail. Conversely a stable choice has to be a genuine transcript
and pass every check. An optional decidable condition on the output
is just another finite test. For finite streams the last choice
contains the requested output. With no allowed transcript, all
the standard initial stages still give a computable ordinary stream.

More generally a predicate ∃u ∀v R(u,v) with an ordinary computable
matrix has exactly the same construction, choosing u by its finite
tests. These are proofs of the equivalences in ZFC for the actual
code. Merely having a nonuniform enumeration with the right behavior
on standard integers would be insufficient.

## 4. Application to the two little dimensions

On **one** connected split basic 𝔽₂-algebra with 12 simples and
radical fifth power zero the following are all consistent with T⁺.

* Both little finitistic dimensions are infinite.
* Just the left is finite, or just the right is finite.
* Both are finite, with any prescribed standard integer difference
  between them (in particular equal).

ZFC proves that both big dimensions are infinite. Both little values
are infinite in ordinary mathematics. The same alternatives hold
simultaneously over every field with a single integral table.

For the construction read the two statuses and the optional
difference from the chosen transcript at each stage of §3. Start
both lower bounds at one. Whenever the choice changes, take a common
base greater than both preceding bounds. Give the coordinates
declared finite this value plus nonnegative offsets giving the
required difference when both are finite. Put the others at the
base and increase these others at each subsequent unchanged stage.
For an invalid or absent choice simply increase both. Enumerate all
attained lower thresholds. If the choice changes infinitely often,
both suprema are infinite. On stabilization the finite entries and
the difference are exactly as requested. Enumerate no upper test
for the big dimensions. Use [the positive-pair construction on
both sides](2027-01-01-101210-consistent-values-of-all-four-finitistic-dimensions-on-one-algebra.md), which takes just these ordinary
enumerations. This proves the assertions by §2.

Each statement f≥n, for each specified standard n, has a finite
witness in this example and is provable. In a model with finite f
the bound is **nonstandard**, even though the model is right
about every ordinary program halting on every standard input.
For a fixed finite-field table this distinction is necessary.
Existence of a finite module of pd n is computably enumerable, and
syzygies give every preceding pd. Exact finite values and individual
standard lower thresholds are therefore settled by T⁺. For big
dimensions the [finite upper certificates](2026-12-31-210917-finite-certificates-for-big-finitistic-bounds.md)
even make finiteness itself a halting question by dovetailing over
the upper bound. This explains the fixed big dimensions here.

The same proof works with a finite number of little dimensions on
separate tables and arbitrary orders and finite offsets among those
declared finite. Using disjoint characteristic tests or the disjoint
integer-parameter tests in the cited note gives the choices at any
number of standard primes or integer parameters of one family.
For independent choices of offsets across several coordinates, raise
all finite coordinates above the preceding maximum by a common
translation when the finite prescription changes.

## 5. Application to eventual vanishing and finite generation

Use §3 to print matching zeros in [the length-nine example](2027-01-01-101546-one-pair-over-a-ring-of-length-nine-with-infinitely-many-independent-ext-tests.md).
There is at least one print. The following questions are independent
of T⁺ on fixed finite data over 𝔽₂, with the same simultaneous result
over every field.

* For the cyclic source B and an absolutely indecomposable linear
  target N over B⊗B, does Ext vanish in all sufficiently high degrees?
  Is its dimension series rational?
* For the modules over the length-nine and length-eighteen rings
  of §3 there, are there only finitely many positive syzygies with a
  simple summand on the first ring? Is linearity defect finite on
  either ring? Is Ext to the residue field finitely generated over
  its Yoneda algebra? Are the Betti series rational?
* On the quadratic commutative rings of that section, is the Yoneda
  algebra finitely generated? Finitely presented? Is the curvature
  of the residue field algebraic?
* On [the two-simple algebra with J³=0](2027-01-01-101815-self-orthogonality-of-one-simple-at-radical-cube-zero.md), are the
  simple and whole Yoneda algebras finitely generated? Is the simple
  self-extension series rational? Is its growth rate algebraic?

In each case finite support of the print stream gives yes, infinite
support gives no. Use a fresh address to vary the groups of tests
independently. Here the first positive occurrence can already be
verified. It is independent whether they stop. By contrast positive
Ext vanishing of a *specified* finite pair over a finite field is
always settled by T⁺. The next application uses the freedom to range
over all finite modules.
