# The same universal equivalence relation for symmetric algebras, stable autoequivalences and Betti growth

Date: 2027-01-01T09:56:01+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. Statement

Let E be a computably enumerable equivalence relation
on ℕ. There is a fixed connected split basic symmetric
algebra Λ with absolutely indecomposable nonprojectives
Z_i over it, and a family of connected split basic
symmetric algebras Σ_i of bounded Loewy length with a
fixed number of simples. All of these are trivial
extensions. The following conditions are equivalent.

1. i E j.
2. Z_i and Z_j lie in the same Auslander–Reiten component,
   or equivalently here on the same τ-orbit or Ω-orbit.
3. Some k-linear triangle autoequivalence of the stable
   module category of Λ carries Z_i to Z_j.
4. Z_i belongs to thick(Z_j) in this stable category.
5. The Betti numbers β_n(Z_i) are O(β_n(Z_j)) as n→∞.
6. Σ_i and Σ_j are k-linearly derived equivalent.
7. Σ_i and Σ_j are connected by tilting steps of width
   at most one.

One may require a stable equivalence induced by a
derived autoequivalence in (3). The modules have
polynomial growth of one bounded degree in both
directions, vanish in all sufficiently high self-Ext
degrees with a common cutoff and are nonperiodic.
For each prime field all data are computable over
that field after a fixed existential choice, and work
over all extensions. As in [the ordinary realization](2027-01-01-093435-inequivalent-algebras-agreeing-on-every-computable-derived-invariant.md),
§1, one fixed system suffices for all E by passing to
computable subsequences.

In particular there exist infinitely many pairwise
derived inequivalent symmetric algebras agreeing on
all computable derived invariants with decidable
equality, and in positive characteristic even with
isomorphic Hochschild rings and graded dual homology
modules. Use §§2–3 of the ordinary realization with
the symmetric families here.

## 2. Distinguishing permutation orbits by growth

Here is the extra device. We build a total reversible
counter with the elementary moves of
[the reversible histories](2027-01-01-092052-a-reversible-counter-with-a-fixed-orbit-of-undecidable-membership.md)
and with checkpoints q_x, x≥0, for a computable
permutation p without finite cycles. Use p from §1
of the ordinary realization, so that the indices i
are represented by q_{2i}. The successor checkpoint
from q_x is q_{p(x)}. For a configuration z put

    s(z)=∏(1+z_i)

over all its registers. We will have for x,y on
distinct p-orbits, with T the elementary-step permutation,

    limsup_{a→∞} s(T^a q_x)/s(T^a q_y) = ∞.                           (1)

This will hold in both orders. It suffices to have
brief intervals with many simultaneously large
registers, at time scales distinguishing all
different transition labels. No bound on the
computational complexity of p is required.

Take fixed ordinary deterministic unary counter
programs for p and p⁻¹, and let t(x) be the sum of
their instruction counts on x and on p(x), respectively.
These two runs can be concatenated and timed on unary
counters, preserving x by copying first. Compute the
positive integer

    d(x)=2^x(2t(x)+1).

It is injective in x. Computing it from the clean
input by the preceding simulations and repeated
doubling costs at most a fixed polynomial in d(x)
ordinary counter steps. Indeed clocks can be
incremented by fixed overhead, the original copy
costs O(x+1), and transfer or doubling a unary
number is linear in its size.

Follow this by computing E_d=2^{2^d} by two rounds
of repeated doubling, d=d(x). Use the plain unary
loops, so that the second round takes Θ(E_d) steps
by the geometric sum of the successive sizes. This
whole timed routine before reversible simulation
takes Θ(E_d) steps, with constants uniform in x.

At each q_x first run the routine reversibly with
the history splitter and two elementary-step clocks
in §1 of the reversible histories. Stop at its
halting state before uncomputing. Write L(x) for the
number of elementary simulation steps just taken, also
the value of either clock. For some constants 0<c<C
and all sufficiently large d=d(x),

    exp(c E_d) ≤ L(x) ≤ exp(C E_d).                                   (2)

Indeed each simulated instruction pushes a positive
digit in a fixed base b≥2. From zero, after t′ such
instructions the history lies between b^{t′−1} and
b^{t′}. One elementary step changes that counter by
at most one. Conversely the splitter and its reverse
take at most a fixed multiple of one plus the larger
history value, directly by their transfer loops.
Summing these bounds gives (2).

Between this simulation and a reversed copy restoring
all its registers, introduce m extra registers.
Transfer the first clock to all m at once, decrementing
it while incrementing each of the m. Then exactly
reverse this action. These are reversible guarded
loops as in §2 of the reversible histories. For
example entry to the first loop tests all m for
zero, returns give all positive, exit tests the
clock for zero, and the second loop uses the reversed
rules in private states. The m registers are zero
outside these two loops. Choose m larger than twice
the number b₀ of all other registers, plus two.
That number is fixed before this insertion.

After restoring the original x, perform the ordinary
clean transition from x to p(x), using the two
programs timed above, as in §§2–3 of the reversible
histories. Its reversible time is at most exponential
in a fixed polynomial in d(x), by the same history
bound and since p(x)≤x+t(x) in unary counters.
It is negligible in comparison with (2). Thus the
whole transition has length O(L(x)). Complete the
partial injection to a permutation as before. The
checkpoint orbits are already two-sided and unaffected.

Fix an initial q_x and take the successive record
values d along its forward p-orbit. There are infinitely
many since all indices on this orbit are distinct.
Write u for the current record label, so d=d(u),
and a for the absolute elementary time at which all
m registers have just reached L(u). At most d
previous transitions have occurred, each of length
at most O(exp(C E_{d−1})) for fixed C increased to
cover small values. Since E_d/E_{d−1} tends to infinity,
a is between L(u) and a fixed multiple of L(u).

On the other orbit starting at q_y, the m registers
at this same time cannot be in their transfer loops
for a label of index ≥d. Equality would require
exactly the same u by injectivity of d, and for
larger indices even the initial simulation alone
takes longer than a. Hence those m values are at
most O(exp(C E_{d−1})). All other values are at most
a plus a fixed initial constant. Their size product
is therefore

    s(T^a q_y) ≤ O((1+a)^{b₀} exp(m C E_{d−1})) = o(L(u)^m),

while s(T^a q_x)≥L(u)^m. This proves (1).
The large time scales affect lengths of computations.
As in the original theorem the sizes of all modules
along any orbit are still polynomially bounded in
the number of elementary steps from a fixed point.

## 3. The module tests

Apply [the reversible syzygy construction](2027-01-01-092504-every-reversible-counter-runs-on-gorenstein-projectives.md),
with h even, and use [the symmetric induction and
component criterion](2027-01-01-095117-undecidable-periodicity-and-auslander-reiten-components-over-a-fixed-symmetric-algebra.md). Use its connected
version of R and set Λ=T(R). Write M_i for the module
at q_{2i} before induction and Z_i for its induced module.
This proves the equivalence of (1) and (2) in §1 and
all the asserted module bounds. On distinct orbits
the two modules have no stable maps in any shift.
The right perpendicular in all shifts to Z_i is thick,
so this also rules out (4). The estimate β_{ah}(Z_i)≍
s(T^a q_{2i})⁶ and (1) of §2 rule out (5), in both
orders. In the same orbit shifts imply (3) and (4),
and fixed shifts of Betti numbers on a complete
resolution over a self-injective algebra have
comparable sizes. For the last assertion use the
one-step bound on growth by projective covers and
in reverse by injective envelopes, and compare
the tops with module dimensions.

Finally (3) implies (5) independently of (1).
Indeed β_n(Z) for n>0 is the dimension of stable
maps from ΩⁿZ to the sum of the simples. A stable
triangle equivalence commutes with Ω, and the
image of the sum of the simples is represented
by a fixed finite module. The resulting stable
Hom dimension for Z_j is bounded by a constant
times dim ΩⁿZ_j, hence by a constant times β_n(Z_j).
A derived shift induces any required Ω power on
the singularity category.

## 4. Uniform choice of loops in the symmetric equivalence test

Use [the symmetric algebras Σ_M](2027-01-01-095327-derived-equivalence-to-a-fixed-symmetric-algebra-is-undecidable.md)
there with M=M_i. We explain why r can be chosen
once even though **both** inputs now vary.
Keep the notation of §§2–3 of that proof.
Choose the even r≥8 with r−2 larger than the
endomorphism dimensions of the old summands
of R (fixed), and also larger than the common
bound on dim End̲_R(M_i).

Consider an equivalence from Σ_N to Σ_M for two
inputs, and take the minimal complexes representing
the images of their projectives. No t occurs in
any image of a projective belonging to R by the
degree-zero estimate of §3. If the image of the
remaining old summand N has t terms, the same
estimate gives a subspace of its endomorphisms of
dimension at least r−2 represented by cycles with
all entries in V between t terms. Every such map
annihilates all maps from and to the images of
summands of R, because V kills crossings.

In End_{B_N}(fB_N)=End_R(N)⋉D End_R(N) the space
annihilating these maps has dimension at most
dim End̲_R(N). Indeed the ordinary component is
zero by precomposing with all maps R→N. The
dual component must vanish on composites N→R→N,
by precomposition with R→N and evaluation on
N→R. These composites span all maps factoring
through projectives. This contradicts the choice
of r. Consequently all old terms are recognized,
and the entire argument of §§3–6 there applies.
Derived equivalence implies comparable Betti numbers,
which forces i E j by §3 here.

Conversely in the same orbit §2 there connects
the two algebras by width-one steps. These edges
are undirected in (7) of §1. Inverse tilting
equivalences have the same width by the highest
cohomology calculation in [the distance formula,
§4](2027-01-01-093253-all-tilting-distances-and-derived-automorphisms-along-a-syzygy-orbit.md).
This finishes the proof.
