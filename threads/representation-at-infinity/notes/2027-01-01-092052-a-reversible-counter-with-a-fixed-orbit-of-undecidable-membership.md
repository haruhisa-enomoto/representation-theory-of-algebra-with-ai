# A reversible counter with a fixed orbit of undecidable membership

Date: 2027-01-01T09:20:52+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

This is the computational input for representing a permutation
by syzygies of Gorenstein-projective modules. The ordinary
counter simulation we use is in [the fixed pd construction,
§3](2026-12-24-140937-one-counter-instruction-per-syzygy-and-undecidable-projective-dimension.md).
Here both directions must be deterministic and every elementary
rule must have a particularly simple inverse.

Take finitely many states and c registers with values in ℕ
starting at zero. A configuration has a state and a tuple
of register values, not necessarily zero. A rule goes from
one state to another, with one of the following operations
in **each** coordinate, performed simultaneously.

    1 : n ↦ n,       U : n ↦ n+1,      D : n+1 ↦ n,
    Z : 0 ↦ 0,       P : n+1 ↦ n+1.                                 (1)

Use each as a partial bijection with exactly the displayed
domain. A system is reversible if outgoing domains are disjoint
at every state and incoming ranges are disjoint there. A total
system covers everything in both directions, hence induces a
permutation T. Set

    size(x)=∏_j (1+x_j)

for the coordinate tuple of a configuration. Put W equal to
a fixed infinite computably enumerable complete subset of ℕ
including 0, enumerated without repetitions with 0 first.
Use checkpoint configurations q_n with just one designated
register n, all others zero, at a common state.

**Theorem.** There is a fixed total reversible system with

* q_n in the T-orbit of q₀ iff n∈W, and then q_n is
  a nonnegative iterate of q₀,
* liminf_{j→∞} size(T^j q₀)/(j+1)² = 0,
* size(T^j q_n)≥a_n (j+1)² for all j≥0 if n∉W,
  with a_n>0.

There is a second such system where q_n is periodic iff
n∈W and the same quadratic lower bound holds off W.
All trajectories in either system have size at most
size(x)(j+1)^c at distance j in either direction.

## 1. Reversible histories with elementary domains and ranges

We describe the elementary construction, including invalid
inputs at internal states. A deterministic counter computation
uses increment, test with decrement at a positive value, the
zero branch and jumps. Use distinct labels for every branch
of every instruction. Give the computation a separate entry
with no predecessors and one halting state with no successors.
There is a history register H, initially zero, and a spare
register B, initially zero. At transition label i push i
onto H by H↦bH+i, using b larger than all positive labels.
Thus effects at a shared destination can be run backwards
by reading the last label.

Here is the precise reversible merge into a destination.
For each incoming branch first perform its original elementary
operation to a private state. Then enter the inverse of the
following single splitter for the destination, at exit i.
The splitter takes (H,B)=(h,0) to

    (⌊h/b⌋,0)         at exit h mod b.

Enter a cycle of b states labeled 0 through b−1
at 0, testing B=0. For H>0 decrement H and advance
one state, incrementing B at the wrap to state 0.
Arrivals there from the wrap have positive B, so do
not meet initial arrivals. At H=0 transfer to a
private loop for the current residue, testing H=0.
There increment H and decrement B simultaneously on
B>0. These returns have positive H, disjoint from
entrance. On B=0 exit at the current residue. All
transitions are products of (1), with disjoint domains
and disjoint ranges even on malformed internal states.
Unused exits are allowed. Reversing the whole splitter
implements all the pushes with B restored to zero,
since every pair (quotient, residue) occurs once.

Use a separate reversed splitter for each destination.
There is no outgoing interference from its final state,
where the next original instruction starts. Thus the
simulation itself is a partial injection on **all**
configurations in the required format.

Add two clock registers and increment both on every
elementary transition of the simulation, including
the splitter steps. Their inverses simply decrement.
This preserves all disjointness assertions. In particular
an infinite forward computation from clean data has size
at least (j+1)² at step j within this simulation.

## 2. A clean computation of a partial function

Let f be any partial computable function of one natural
number. Use a deterministic counter program computing it
on unary inputs with a designated output register, by
the cited simulation. It runs forever when f is undefined.
Apply §1, keeping one additional register O untouched.
After halting copy the output m to initially zero O.
To do this move the output units one by one to a spare
initially zero register, incrementing O at each such step,
then move them back, leaving O untouched.

At entrance into the first loop test the spare for zero
and at entrance into the second test the original output
for zero. Returns have the respective tested coordinate
positive. The two exits use the zero test on the register
being emptied. This gives exactly the disjointness in §1.
Now use a separate reversed copy of the entire computation,
including its clocks, ignoring O. On valid finite paths
this restores all coordinates except O. At entry and exit
require all work registers zero by additional tests.
This gives a partial reversible routine

    n,0,0_work → n,f(n),0_work,

with no complete trajectory from the given entry if f(n)
is undefined. In that case it never leaves the first
simulation. Finite entrance overhead does not affect the
quadratic lower bound up to a positive factor.

## 3. One orbit and the growth distinction

Let f(n) be the successor to n in the fixed enumeration
of W, undefined if n∉W. Let g be the predecessor function,
undefined on the first element and outside W. Starting
at the checkpoint use the clean routine for f, followed
by the **inverse** clean routine for g with the two data
registers interchanged in its definition. On a valid pair
(n,m) with m=f(n) and n=g(m), this leaves just m in the
second register. Transfer the second register into the
empty first one by the same type of guarded loop, with
entry distinguished by zero in the first. Return to
the checkpoint with all work registers zero. There is
only one entry and one exit at the checkpoint. The
permitted tests and disjointness hold throughout.

The forward trajectory of q₀ now visits all the q_n for
n∈W, in enumeration order. The time j of reaching such
a checkpoint satisfies n≤j since every transition changes
each coordinate by at most one. Hence size there is at
most j+1. The visit times go to infinity. At q_n for
n∉W the forward trajectory instead remains inside the
first computation after entrance, with both clocks growing.

## 4. Completion and the periodic variant

Double the state set with signs. Keep the partial
injection forwards on the positive states and backwards
on the negative states. At missing successors change
from positive to negative, and at missing predecessors
change from negative to positive, without changing the
counters. These complements are finite unions of disjoint
zero/positive patterns since every domain and range in
(1) depends only on this pattern. Thus completion uses
only (1) and gives a total reversible system. Take the
checkpoints on its positive side. All forward checkpoint
runs from §3 are infinite already and therefore unchanged.
The liminf distinction proves that q_n for n∉W cannot
even be a negative iterate of q₀.

For the periodic version use instead just the forward
§1 simulation of a recognizer for W, with no predecessors
to the start and no successors at halt. Complete in
exactly the same way. On halting the trajectory retraces
itself in the negative states and returns to the start.
Without halting the two clocks give the strict growth
already proved. Finally a coordinate increases by at
most j in j steps in either direction, giving the
polynomial upper bound in the statement.
