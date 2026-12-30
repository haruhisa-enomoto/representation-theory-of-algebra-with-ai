# Pair filtrations and forcing in every torsion interval

Date: 2026-12-22T05:09:22+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over **any field**.
Fix any interval J=[a,b] of tors A and put H=b∩a^⊥.
All modules here are finite-dimensional. H need not be wide.

## The pair theorem

On the bricks of H the following three orders coincide.

* **Forcing in J.** B forces C if every ordinary lattice
  congruence of J contracting a B-cover contracts the C-covers.
* **Filtration.** Take transitive closure of the steps B→C
  when C is filtered by a semibrick in H and B is among the
  factors.
* **Pair filtration.** Use only semibricks of size two
  in the preceding rule.

Orders include equality. The forcing order is the same if
one tests only **continuous finite quotients**, or only
complete congruences. A strict step increases both ordinary
length and endolength. A brick has only finitely many predecessors.

This extends the forcing theorem of
[Démonet–Iyama–Reading–Reiten–Thomas, hereafter DIRRT,
source lines 1967–2021](https://arxiv.org/abs/1711.01785v4)
from the whole lattice in τ-tilting finite type. The method
below works without a polygon assumption. The key inputs
are the finite observation quotients and the wide intervals
of Asai–Pfeifer.

### Any semibrick gives forcing

Use the brick labelling in DIRRT, lines 1427–1454.
Every brick of H occurs, and all occurrences are
forcing-equivalent inside J. Indeed the argument of
DIRRT, lines 1600–1611, uses just meets and joins of
the four endpoints of the two edges. A forcing in J is
also a forcing in the whole lattice by restriction of
congruences. Hence the strict size assertions and finiteness
of the predecessor set follow from
[the finite observation construction](2026-12-22-045906-automatic-continuity-of-torsion-lattice-quotients-over-every-field.md#keeping-one-brick-in-a-small-quotient)
and [its endolength estimate](2026-12-22-045906-automatic-continuity-of-torsion-lattice-quotients-over-every-field.md#a-numerical-restriction-on-forcing-over-any-field).

Let S be a semibrick in H. Put

    v = a ∨ tors S,            u = v∩{}^⊥S.

Then [u,v]⊆J and v∩u^⊥=Filt S. For the latter assertion,
each nonzero map from an object of v to a member of S is
epic with kernel in v. Indeed objects of v have filtrations
by objects of a and quotients of individual members of S.
On a factor the assertion follows from orthogonality and
the brick condition, then by induction on a filtration.
Thus a nonzero object of v∩u^⊥ maps onto a member of S
and the kernel remains in v∩u^⊥. This proves the equality.

By [Asai–Pfeifer, lines 745–759](https://arxiv.org/abs/1905.01148v2)
the interval is tors W with W=Filt S, preserving labels.
Take B∈S and let D=Filt(S∖{B}), a Serre subcategory in W.
If the edge 0⋖Filt B is contracted, D is identified with
the top since D∨Filt B=W. Hence every x in tors W is
identified with x∩D. If x⋖y has label C outside D then

    x∩D=y∩D.

Otherwise a nonzero x-free quotient of some object of
y∩D belongs to D∩Filt C, impossible by the Serre
property. Thus every edge with label outside D is
contracted. This proves the filtration implication
even for infinite S.

## Two finite lattice observations

### A closure rule for marked covers

Suppose certain edges of a finite lattice K are marked.
Impose both of the following rules.

1. For two distinct covers x⋖y,x⋖z with the first edge
   marked, mark all edges of [z,y∨z].
2. Impose the order dual rule as well.

If these rules hold, there is an ordinary congruence
contracting **exactly** the marked edges. We give the proof
to avoid any assumption on the shape of the intervals.

First, if x⋖y is marked and t≥x, there is a monotone
marked path from t to y∨t. Induct downwards on x.
For t=x use the given edge. For t>x choose x⋖z≤t.
If z=y there is nothing to prove. Otherwise take a
saturated chain from z to y∨z, all marked by rule 1.
For each step p⋖r use induction with lower endpoint p
and auxiliary element p∨t. This gives monotone marked
paths from p∨t to r∨t. Their concatenation works.

Replacing t by t∨x handles arbitrary t. A dual
induction does the same for meeting. Thus marked-path
connectivity is a congruence. If it identifies p⋖q,
apply w↦(w∨p)∧q to a connecting path. For each step,
first obtain the monotone paths after joining with p,
then apply the meeting assertion to every resulting
step. All final paths are within [p,q] by monotonicity.
Some step crosses p⋖q, which must be marked.

### Lifting at a common endpoint

Let q:J→K be a complete lattice surjection to a finite
lattice. Write l(c),h(c) for the least and greatest lifts
of c, which exist by completeness. If c⋖d then

    h(c) ⋖ h(c) ∨ l(d).                                       (1)

Indeed an intermediate point maps to c or d. In the first
case it is at most h(c), and in the second at least l(d).
Thus any number of covers at c lift simultaneously with
common lower endpoint. The upper-endpoint statement is dual.
Also the image of any interval is the whole interval of
the images by joining and meeting a lift with its endpoints.
In particular a cover projects to a cover or an equality.

Each cover in K has an unambiguous brick label taken from
any cover projecting to it. To see this let x⋖y project
to c⋖d. Joining with h(c) and then meeting with the upper
endpoint of (1) shows that contraction of x⋖y forces (1).
Conversely meet (1) with y. The results are x and y
since they lie in [x,y] and have images c,d. Thus the
edges force each other and have the same label, by
antisymmetry of forcing on labels in the whole lattice.

## From a finite quotient back to pairs

Fix a set U of labels closed upwards under pair filtration
in H. Mark the edges of K with labels in U. Suppose
c⋖d,c⋖e are distinct and the first edge is marked.
Lift them by (1) to x⋖y,x⋖z. Let their labels be B,D.
They form a semibrick and

    (y∨z)∩x^⊥ = Filt(B,D).

Indeed the join interval has only those two bottom
covers. A third would contradict meet semidistributivity,
since its meet with each of y,z would be x. Use
[DIRRT, lines 1388–1397](https://arxiv.org/abs/1711.01785v4)
and [Asai–Pfeifer, lines 687 and 893–905](https://arxiv.org/abs/1905.01148v2).
The dual statement holds for a common upper endpoint.

Every edge in [e,d∨e] lifts to an edge of [z,y∨z] by
applying (1) to the surjection of those intervals.
Its label C belongs to Filt(B,D) and cannot be D since
D already lies in z. The only brick in Filt D is D,
by composing a last quotient onto D with a first
inclusion. Hence B occurs in the filtration of C and
the edge is marked. The dual argument gives the second
rule. This proves that U prescribes a congruence on K.

If C does not follow from B by pair filtration, take U
to be the labels reachable from B including B. Take
a continuous finite complete quotient retaining C by
restricting the [finite observation quotient](2026-12-22-045906-automatic-continuity-of-torsion-lattice-quotients-over-every-field.md)
to J and its image. Contract the marked edges in that
finite image. The composite still retains C and contracts
B, even if the first quotient already contracted B.
This proves the converse and all versions of forcing.

## Consequences for building bricks

A brick C in H is minimal for forcing in J exactly when
it occurs on **every maximal chain** of J. Indeed for a
minimal C take the finite quotient as above with all
other labels marked. Its surviving edges have label C.
Two distinct edges at a common lower or upper endpoint
are impossible by (1). Two comparable successive edges
are impossible too. For instance lift the second starting
at the maximum over its lower endpoint, and lift the
first ending at the minimum over that same endpoint.
The upper lift of the first contains C and the lower
lift of the second is left perpendicular to C. Hence
the quotient is the two-element chain. Apply the
[crossing test](2026-12-22-050023-two-valued-lattice-maps-and-bricks-on-every-maximal-chain.md#the-finite-brick-part-for-arbitrary-a).
Conversely that test gives a map retaining C and killing
all other labels when C occurs on every maximal chain.

Thus every brick in H is obtained from common labels by
iterating the operation of taking bricks in Filt(B,D)
for already obtained orthogonal B,D. Indeed for a
nonminimal brick the last strict pair step uses two
strictly smaller predecessors. Both occur in H and both
force it. Recursion terminates. In particular the common
labels generate H under finite extensions, since every
object of H is brick filtered there. For the last
assertion use induction on ordinary length. Pass to
summands or, for an indecomposable nonbrick M, take
a nonzero square-zero endomorphism. Its image X lies
in H. Put Y=M/X. Since Y maps onto X it cannot lie
in a. Then Y/τ_a Y is nonzero in H and the kernel
of M→Y/τ_a Y lies in H as well, being an extension
of τ_a Y by X and a subobject of M. Both are shorter.

For the whole lattice the common labels are precisely
the ordinary simple modules. A nonsimple brick C has
a simple submodule S not occurring in its top (otherwise
there is a nonzero noninvertible endomorphism). The
torsion part at Filt S is nonzero and proper. Therefore
**every nonsimple brick is filtered by two smaller
Hom-orthogonal bricks**, with both present. Multiplicities
are allowed. More generally, each chosen ordinary
composition factor can be followed along a chain of such
pairs to C by the filtration implication and the pair
theorem.
