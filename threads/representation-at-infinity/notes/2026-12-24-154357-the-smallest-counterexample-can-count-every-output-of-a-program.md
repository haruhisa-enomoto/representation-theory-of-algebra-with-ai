# The smallest counterexample can count every output of a program

Date: 2026-12-24T15:43:57+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

There is no computable bound in the multiplication table on
the dimension of the smallest counterexample to Auslander–Reiten,
Strong Nakayama or Tachikawa II, when a counterexample exists.
This holds even with a **unique** smallest witness up to
isomorphism, an absolutely rigid brick, and with no simple
witness. The assertions concern entire algebras and use all
finite modules, without a promise that some given family will
suffice. We give precise bounds in the other direction as
well, in terms of the number of outputs of a program.

We use the [cycle construction](2026-12-24-104543-an-asymmetric-construction-from-reading-a-cycle-in-two-orders.md)
and [selection by a program](2026-12-24-152915-selecting-the-category-of-exceptions-by-an-enumerable-list-of-maps.md)
at proved/agent status. The fixed input algebra of the
cycle construction is by an existence argument. Numerical
size bounds on that constant are not used.

## 1. Two families

Over each prime field take any uniformly computably
enumerable sets W_i of natural numbers, i≥1. Write

    t_i = number of distinct elements of W_i, allowing ∞.

There are two effective families of connected finite-dimensional
algebras B_i,R_i, the latter symmetric. The following statements
remain true for all modules over **any** extension field. Use
left modules and the [five conditions](2026-12-24-153416-one-hundred-possibilities-for-left-and-right-homological-vanishing.md)
there, including the numerical version of generalized
Auslander–Reiten.

**If t_i is finite**, the following lists all have minimum
dimension 3(t_i+1).

* Nonzero modules of infinite grade over B_i.
* Nonprojectives M with zero positive Ext into B_i over B_i.
* Nonprojectives M with Ext^{>0}(M,M⊕B_i)=0 over B_i.
* Nonprojectives M with Ext^{>0}(M,M)=0 over R_i.
* Nonprojectives M with Extⁿ(M,M)=0 for all sufficiently
  large n over R_i.

Within either algebra there is one and the same module at
that minimum on all indicated lists, up to isomorphism.
It has endomorphism ring k over the working field k. There
is an indecomposable brick without positive self-extensions
on each list in every dimension 3(n+1) for n≥t_i.

**If t_i is infinite** all five lists are empty. In fact
over B_i a bounded complex with bounded derived regular
dual is perfect, on either side. Over R_i all pairs M,N
of nonprojectives have exponentially growing Extⁿ(M,N)
in every sufficiently high degree.

Thus the following failures occur exactly for finite t_i.

* On B_i, failure of ARC, GARC, Strong Nakayama or weakly
  Gorenstein, existence of a nonzero bounded object of
  infinite grade, or existence of a nonperfect bounded
  object with bounded regular dual.
* On R_i, failure of Tachikawa II, equivalently ARC there,
  or of GARC.

In every case B_i is CM-free on both sides, satisfies
Generalized Nakayama on the left, and has only projectives
with zero positive regular Ext on the right. The B_i are
one-sink extensions of a common algebra and their two
singularity categories are fixed up to equivalence.
The numbers of simples and bounds on Loewy lengths are
fixed within both families.

The tables are affine linear in a matrix parameter L for
each fixed parameter order. In characteristic zero **one
affine line of constant dimension** suffices, sampled at
the positive integers. In positive characteristic use
the companion matrix of the i-th chosen irreducible over
the prime field. After passing to its algebraic closure
one can again use an affine line of constant dimension,
sampled at one root of each irreducible. In particular
there need be no bound at all on finite minima at a fixed
algebra dimension over ℚ.

## 2. Application of the return tests

Use C and the module tests of the
[exceptional cycles of minimum size](2026-12-24-153957-exceptional-modules-of-a-prescribed-minimum-size-by-testing-returns-to-a-root.md).
Print the pair (i,s) when the s-th distinct element of W_i
appears. Use dovetailing so every such event is processed
in finite time. The active tests at i are precisely an
initial segment of length t_i in the sense of §5 of that
construction. Each category 𝒜 of surviving modules is wide,
by exactness of the evaluated functors. It is zero for
t_i infinite, and otherwise contains precisely one module
of smallest nonzero dimension 3(t_i+1) up to isomorphism,
the exceptional P_{t_i}. It contains all P_n with n≥t_i.
Each P_n is represented by the cycle matrices with zero
additional letters m,Z, independent of i. No nonzero
survivor is a simple C-module, since the links identify
three nonempty layers.

Now use the [ordinary and symmetric outputs](2026-12-24-152915-selecting-the-category-of-exceptions-by-an-enumerable-list-of-maps.md#1-statements)
with the empty list of shifts and just the printed tests
including the initial ones. Make the choice (1) of the
[minimum size theorem](2026-12-24-154222-the-first-cohomology-degree-and-the-exact-minimum-size-of-a-witness.md).
The selected category 𝒟 consists of complexes with
cohomology in 𝒜. On the B side its objects are precisely
the objects of infinite grade via inflation and give
exactly the singular objects with bounded regular dual.
Modules of infinite grade are therefore the inflations
of 𝒜. Every such P_n gives an ARC witness, preserving its
dimension and endomorphisms. The minimum size theorem
gives the sharp lower bound for *all* modules with zero
positive regular Ext except projectives. These B are
CM-free on both sides by [the shift argument](2026-12-24-153416-one-hundred-possibilities-for-left-and-right-homological-vanishing.md#2-how-to-use-the-inputs).
If 𝒟=0 then bounded regular dual detects perfection.
All the claimed conditions follow at once, using that a
finite-pd module of positive pd has nonzero Ext into
the algebra in its last projective degree by minimality.

On the R side, the same inflations have no positive
self-extensions. Outside a=0 all high Ext from the object
to any nonprojective grow exponentially. Inside a=0,
reduction is to an X in 𝒟 and high self-maps agree with
the high self-maps of X. The latter vanish because C has
global dimension two or less. Thus the last list in §1
is exactly a=0 among nonprojectives. The same minimum
size theorem applies even to nonzero functionals on X.
When 𝒟=0 there is no such nonprojective, proving the
remaining claims on R.

All modules are finite over the working field. The proofs
of deletion, the dimension formulas and the bounds use
only invertibility or linear maps over that field. For
the fixed simple of infinite grade one can start with
a prime-field table, then use the scalar extension in
[the first decision construction](2026-12-24-132201-undecidability-of-auslander-reiten-and-the-two-nakayama-conditions.md#5-field-extension).
Its semisimple quotient stays semisimple. The multiplicities
in the selection theorem may be fixed with strict bounds
over the prime field. Radical bounds follow from the
[single-vertex construction](2026-12-24-142656-one-extra-vertex-for-the-four-tests-of-total-acyclicity.md#2-adding-one-vertex)
and the one-sink formula, since the order of the parameter
changes the size of the added row only. In the symmetric
case choose the loop number by the same dimension formula
for the whole family of each order. All coefficient maps
vary affine linearly at fixed order, as proved in §5 of
the return tests and §4 of the selection theorem. This
establishes the family statements. The fixed prime-field
constants can be built into an algorithm as in
[the effectivity argument](2026-12-24-132201-undecidability-of-auslander-reiten-and-the-two-nakayama-conditions.md#4-constancy-and-effectivity).
All varying data are computable.

## 3. Exact decision complexity and absence of a size bound

Over any fixed computably presented field, each of the
failure problems in §1 on finite multiplication tables
is Σ⁰₂-complete under computable many-one reductions,
using symmetric tables where specified. In particular
this holds over every prime field. The reductions use
only prime-field tables and are valid over arbitrary
extensions as in §1. On the computable lists of inputs
in §1 the complexity assertion therefore holds even
when asking for the answer over an arbitrary fixed
extension. The unrestricted upper bound below uses
an effective enumeration of the field.

Recall the elementary argument. A Σ⁰₂ set of indices
is given by a decidable predicate D with membership
equivalent to

    ∃u ∀v D(i,u,v).

At stage n find the least u≤n passing all v≤n, using
n+1 if none does. Print a fresh number whenever this
guess changes. The guesses stabilize exactly when such
a u exists, so membership is equivalent to finiteness
of the output set. Conversely finiteness says that
there exists a stage after which there are no new
outputs. Thus the families of §1 give all the required
lower bounds. The complementary truth problems are
Π⁰₂-complete.

For the upper bounds, enumerate finite module matrices
and bounded complexes. Any individual degree of Ext or
of cohomology of a derived dual is computable by finite
linear algebra. Projectivity is decidable by splitting
a finite free surjection. For GARC include a proposed
cutoff n and test nonprojectivity of the n-th syzygy.
For nonperfection use the universal test that every
sufficiently far successive last cokernel in a projective
resolution is nonprojective, starting below the cohomology
support of the complex. Equivalently none of the cuts
below the lowest term is projective. In the perfect case
the resolution is contractible far to the left, so a
projective cut then exists.

For weakly Gorenstein the assertion that M is not
Gorenstein-projective has a finite witness. Indeed
with (−)*=Hom(−,regular) on either side, the necessary
and sufficient tests are the isomorphism M→M** and
zero positive regular Ext for M and M*. To see this,
dualize a complete resolution in both directions for
necessity, using biduality of its projective terms.
For sufficiency splice a projective resolution of M to
the dual of one of M*, matching the cycles by biduality.
It and its dual are exact by the two vanishings. This
gives the needed finite witness to failure of one test.
Together these arguments put each failure in the stated
class.

Finally, for the size assertion take a uniform enumeration
that prints one new number per completed time step until
the i-th machine halts, and keeps doing so forever if it
does not. A finite output size is then its running time,
using a fixed convention for the last instruction. One
can combine this family and a complete list as above by
using odd and even indices. Any computable upper bound
from the table on the minimum dimension on any one list
of §1, required only when the list is nonempty, would
therefore bound the running time **when finite**. Computing
the bound and running that many steps decides halting,
which is impossible by diagonalization. Here a computable
bound means a total computable function on inputs, even
when the inequality is asked only for finite values.
This argument also applies to bounds given solely in
terms of algebra dimension, and already to the indicated
affine families. For a fixed finite field it allows the
dimension of the algebra to vary.

The same lower bound for existence holds when requiring
the witness to be a brick or even to have endomorphism
ring the ground field. The constructed smallest modules
already meet both requirements.
