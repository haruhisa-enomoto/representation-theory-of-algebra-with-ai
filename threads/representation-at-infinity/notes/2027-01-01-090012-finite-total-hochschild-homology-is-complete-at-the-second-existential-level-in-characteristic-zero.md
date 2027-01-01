# Finite total Hochschild homology is Σ⁰₂-complete in characteristic zero

Date: 2027-01-01T09:00:12+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent using the cited preprint. No independent audit or owner check.

## 1. Statements and scope

For finite-dimensional ordinary algebras given by rational
multiplication tables, deciding whether

    HH_n(A)=0 for all sufficiently large n

is **Σ⁰₂-complete**. The same answer and lower bound hold
after base change to any characteristic-zero field. The
test for vanishing in **every** positive degree remains
Π⁰₁-complete even under the promise of finite total
Hochschild homology. In particular no recursive function
of input size or of algebra dimension bounds the **last**
nonzero degree on finite-total inputs.

Here is a version for families. Let C=ℚ[t₁,…,t_u].
For every computable enumeration with possible repetitions
of closed sets

    V_i = V(p_{i,1},…,p_{i,m_i})            over C,

there is a finite free C-algebra whose fibers have the
following behavior. A finite or empty enumeration is allowed.

* At any field point lying in none of the enumerated sets,
  all positive Hochschild homology vanishes.
* At a point lying in a positive finite number of occurrences,
  the last nonzero degree is positive and finite.
* At a point lying in infinitely many occurrences, the
  Hochschild homology is nonzero in arbitrarily high degrees.

Conversely the three loci of any finite free table arise
from such an enumeration. All realizing fibers can be
connected split basic with all four finitistic dimensions
infinite, Cartan determinant one and a common absolute bound
on the Loewy length. One may require no loops or parallel
arrows. In particular a **single table over ℚ[t]** can have
a Σ⁰₂-complete set of nonnegative integer specializations
with finite total Hochschild homology.

We use the following proved/agent inputs.

* The [positive Hochschild homology construction](2027-01-01-085222-prescribing-the-nonvanishing-of-positive-hochschild-homology.md),
  including its dependencies on the two stack operations,
  the ordinary global dimension proof and the four
  finitistic dimensions proof.
* The [rational trace construction](2027-01-01-085947-a-rational-construction-for-every-finite-positive-hochschild-homology-dimension.md),
  §§1–5, including its dependence on the first part of
  [Qiyue Tang, hexagon:2612.09232v1](https://hexagonmath.org/2612.09232v1).
  The source record describes primarily AI-generated
  text with partial human checking. We need the preprint
  inputs from §§3–4 there, not its later passage to a
  single positive homology class. Precise source locators
  and the change to rational coefficients are in the
  rational trace construction.

## 2. One ordinary bimodule

In the notation of §5 of the rational trace construction
take its fixed split basic finite-dimensional rational
algebra H and ordinary H-bimodule N. The algebra H has
finite global dimension, Loewy length at most 31, Cartan
determinant one and Hochschild homology concentrated in
degree zero of dimension the number of vertices. Using
derived products and derived trace one has

    Tr_H(N) ≃ ℚ⊕ℚ[1],           Tr_H(N^m)=0 for m≥2.                 (1)

This single test will count restarts of a machine.

We also use the cyclic calculation recalled there. For
the ordinary square-zero extension of the product of
split finite-global-dimension node algebras by a sum of
ordinary edge bimodules, a cyclic class of edge lists with
acyclic derived trace contributes no Hochschild homology.
A primitive cyclic class with l edges and derived trace T
contributes the dimension series

    z^{l−1}(1+z) ∑_j dim H_j(T) z^j.                                (2)

The extra part is Hochschild homology of the node algebras.

## 3. The family

Use the machine and graph of §§2–5 of the positive
Hochschild homology construction, over ℚ[t₁,…,t_u].
Clear the rational coefficients in each polynomial test
by nonzero integers. Use the same Kronecker tests on
the forward part, including the final separator. Make the
following two choices.

* For the one-sided machine simulated in §2 there, run
  the enumerator deterministically until a list is produced.
  At each occurrence either skip that occurrence and
  continue, or print that list in test notation and
  accept. Distinguish successive occurrences even if
  their lists coincide. A chosen occurrence determines
  the simulated run, and the number of simulated steps
  to reach successive occurrences is unbounded on an
  infinite sequence of them.
* Add H as a tensor factor at every node. Use the regular
  factor everywhere except at a restart. There implement
  N on the restart edge, taking its exterior product with
  the regular stack actions and the Kronecker test J as
  before. Make the stationary first transition mandatory
  as in the cited construction.

At the chosen occurrence the one-sided run can be realized
by a finite accepting path as proved there. Moreover there
are only **finitely many** such paths for a fixed occurrence.
Indeed before acceptance the growing interval is expanded
at most as many times as there are simulated steps.
Both the data and the auxiliary tape are inspected only
in this finite interval and a bounded neighborhood for
local moves. A repeated configuration within that window
would give a periodic infinite transition sequence by
repeating the intervening decisions, extending the tape
arbitrarily outside the window. This is excluded by the
machine construction. Thus the possible path lengths
for this occurrence are bounded by a finite configuration
count. The alphabet and the control graph are finite.
The same finiteness holds for reversed paths.

Consider now a nonempty cyclic class with nonzero trace.
The two stack factors again force a restart and a forward
path from start to acceptance by §§4–5 of that construction.
There is **exactly one** restart by (1), since the H
factor of the cyclic trace is the trace of the corresponding
power of N. The forward path's list vanishes at the
chosen point by the Kronecker test.

There is a small finiteness issue concerning the reverse
path. It might a priori correspond to some other accepting
path whose list does not vanish, since no reverse tests were
required in the preceding construction. For this reason
**also test the reverse path** here. For a transvection
output on a forward transition use the inverse
transvection on its reverse. Add a separate stack-identity
edge carrying J in reverse for every emitted separator.
The connecting edges at acceptance use the regular
Kronecker factor. These choices separate the forward tests
from the reverse ones. There is a separator after the
last forward polynomial and a separator before the first
reversed polynomial, and the restart tests the last
reversed polynomial. A reversed block now gives the
inverse of E_{21}(p), so tests −p, equivalent to p=0.
In particular the reverse path must also correspond to
a vanishing occurrence. All the operations implementing
these choices are ordinary with private nodes as before.

If only finitely many occurrences pass the test there
are therefore only finitely many cyclic classes with
nonzero trace. Each is primitive, having one restart,
and contributes only in finite degrees. If no occurrences
pass then all positive homology vanishes. Conversely
each passing occurrence can be followed by its **own**
reversed path and the restart, giving a primitive class.
The two stack traces are nonzero by matching reduction
as in §4 of the earlier construction. Both lists pass and
all empty test segments pass. The H trace is nonzero
by (1). Thus (2) gives a positive contribution, in some
degree at least the ordinary edge length minus one.
Infinitely many passing occurrences give unbounded lengths
and hence unbounded homology degrees. This proves the
three alternatives.

For the restrictions use the same fixed infinite-finitistic-
dimension component and connection by sources as in §8 of
the positive homology construction. No new positive
Hochschild homology is introduced, and both little and
both big infinitudes persist by the induction and restriction
there. Every node of the machine graph has Loewy length at
most 37. Indeed the two B factors of the **stack** proof
have length three each, the Kronecker factor has length
two, H has length at most 31, and at most one auxiliary
radical-square-zero line occurs at any node. Thus the
radical of the square-zero extension has 74th power zero.
All underlying tables and radical summands are free over C
in each vertex component.

The Cartan determinant is one for the nodes by §2, tensor
products, and directedness of the other factors. For the
square-zero extension, the action of the edge bimodule
on projective classes is nilpotent by the same fixed-sign
walk argument as in §8 of the earlier construction. The
new passive factors do not affect a vanishing stack action,
and the additional private chains have bounded length.
This gives determinant one. One may apply the subdivision
of §7 of the global dimension proof to every formal
radical basis arrow, with chains of length two, to remove
loops and parallel arrows. If an old formal arrow has
equal endpoints its two new arrows have opposite directions
between distinct vertices, and the same complete-chain
proof of the basis, trace and Cartan formulas applies.
The upper bound on Loewy length becomes 149. This operation
preserves all positive groups and the four infinitudes.


## 4. Computability

Conversely any free multiplication table over C gives a
computable enumeration of closed conditions by testing the
two adjacent Hochschild ranks in each degree n>0, as
in §1 of the preceding construction. The number of true
conditions is zero, positive finite or infinite exactly
in the three indicated cases.

For rational tables the upper bound Σ⁰₂ is immediate
from the condition ∃N ∀n>N that the computable n-th
homology rank be zero. For the lower bound use a computably
enumerable set W_e and its enumeration without repeats.
Print the singleton zero polynomial at each new entry.
The answer for finite total homology is precisely that
W_e is finite. Recall directly why this test is complete.
Given a predicate ∃x ∀y R(e,x,y) with computable R,
at stage s take the least x≤s satisfying R for all y≤s,
or s+1 if none. Enumerate all nonnegative integers up
to that value. If some x works forever these numbers
are bounded, whereas if none does they are unbounded.
The finitely many rational tables, complexes and maps
of §2 can be fixed once and for all in this reduction.
Only the program and the ensuing finite control graph
vary. In particular no effective choice of a transcendental
element or of infinitely many specializations is involved.

For the one-parameter assertion dovetail these enumerations
over e and emit t−e for each new entry in W_e. Evaluation
at e over ℚ sees exactly the occurrences from this input.
For the finite-total promise emit at most one singleton
zero list, on halting of an arbitrary program. Vanishing
in all positive degrees is then equivalent to nonhalting.
Its upper bound Π⁰₁ requires no promise. A computable
bound on the last successful degree under this promise
would decide nonhalting by a finite test. This proves
all assertions.
