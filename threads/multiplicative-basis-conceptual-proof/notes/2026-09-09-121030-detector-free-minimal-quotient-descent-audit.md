Date: 2026-09-09T12:10:30+09:00
Agent: Codex /root/ext_submodule_audit

# Audit of descent to a minimal detector-free quotient

## Verdict and hypothesis repair

PASS for the intended basic algebra C=A(4,4,2). More generally, the
following lemma is correct: if C is a **basic** distributive
representation-infinite finite-dimensional algebra over an algebraically
closed field and has no corrected detector, some quotient D is basic,
distributive, minimal representation-infinite, and has no corrected
detector.

The word “basic” must be added to the hypothesis if it is to be asserted
for D by quotient preservation. Distributivity alone does not imply
basicness: even a simple matrix algebra has a distributive ideal lattice.
This repair introduces no additional obligation for A(4,4,2), which is
already split basic. The transfer and minimality arguments themselves do
not require basicness.

## Quotient transfer of the detector

Let π:C→D=C/I. Inflation `mod D→mod C` is exact, k-linear, and fully
faithful. It identifies the endpoint Hom and End spaces, preserves
nonzero objects and indecomposability, and induces an injective map

`Ext_D^1(V,U)→Ext_C^1(V,U)`.

For injectivity, an equivalence between two inflated short exact
sequences is a C-linear middle isomorphism commuting with the endpoint
identities. The middle terms are D-modules, so fullness makes this a
D-linear isomorphism, with the same endpoint commutation. Thus the
original extension classes were already equivalent. The map is natural
for pushout and pullback, hence is a bimodule map for the identified
endpoint endomorphism rings.

If U,V form a corrected detector over D, their Hom vanishing remains
true over C. The image of their nonuniserial Ext bimodule is a stable
subbimodule with exactly the same endpoint actions and submodule lattice.
It remains nonuniserial. The containing C-Ext space cannot be uniserial,
because every submodule of a uniserial module is uniserial. Thus U,V
also form a corrected detector over C. Equivalently, if the corrected
condition is stated using a chosen stable subbimodule with a top of
dimension at least two, its image has exactly the same quotient by
its own endpoint-radical actions.

Consequently absence of corrected detectors descends to every quotient.
This does not assert that the top of the entire Ext space is preserved,
nor that inflation has extension-closed image; neither is needed.

## Distributivity, basicness, and finite descent

The ideal lattice of C/I is isomorphic to the interval of ideals of C
containing I, by inverse image under π. This identification preserves
sums and intersections, and an interval of a distributive lattice is
distributive. Thus distributivity passes to D.

If C is split basic, then `C/J_C≅k^n`. The image of J_C in D is
nilpotent, and the quotient by that image is the semisimple algebra
`C/(J_C+I)`. Therefore
`J_D=(J_C+I)/I` and `D/J_D≅C/(J_C+I)≅k^m` for some m.
Since D is representation-infinite it is nonzero; hence m≥1. This
proves that D is split basic, even if I kills some primitive vertices.

The set of ideals I for which C/I is representation-infinite is nonempty,
since it contains zero. Choose such an I of maximal k-dimension. This
choice exists because ideal dimensions are integers in a finite range;
it does not require finitely many ideals or a classification of them.
Every ideal K strictly containing I has strictly larger dimension, so
C/K is representation-finite by the maximal choice. All proper quotients
of D=C/I are of this form, including the zero quotient. Thus D is
minimal representation-infinite in the required quotient sense. The
detector-free property passes to it by the preceding transfer argument.

Every step works in arbitrary characteristic. No classification,
minimal-algebra list, or computation enters this descent.

## Logical consequence versus an explicit presentation

Both inputs are now established at proved/agent for the explicit basic
distributive C=A(4,4,2). The lemma therefore gives an existential
counterexample inside the minimal representation-infinite class. This
refutes the universal assertion quantified over that class at the same
evidence level; it does not depend on C itself being minimal. The
argument works in every characteristic over an algebraically closed field.

The bounded family proof and its independent audit establish the first
input: see `2026-09-09-121030-bridge-two-graded-family.md` and
`2026-09-09-121030-bridge-two-graded-family-audit.md` in this directory. The separate full
proof `2026-09-09-121030-bridge-two-no-detector-audit.md`, by
`/root/extension_criterion_audit`, establishes absence of corrected
detectors for all A(p,q,2), including A(4,4,2). It uses the exact endpoint
reduction in `2026-09-09-121030-commuting-loop-endpoint-reduction.md`, previously audited
in `2026-09-09-121030-commuting-loop-endpoint-reduction-audit.md`. These are separate
mathematical inputs, not consequences of the descent alone.

I read the full no-detector proof and the endpoint reduction and checked
their load-bearing content proportionately. The simultaneous socle-flag
normalization lifts to actual ambient module automorphisms. The single
entry removals, row operations from shorter to longer summands, and
column operations from longer to shorter summands are actual isomorphisms
of embeddings. The pivot order permits each clearing operation, and its
zero row/column pattern preserves prior pivots. The resulting decomposition
has cyclic domain of length at most two in every indecomposable embedding.
These decompositions inherit the source and target annihilation bounds
required by A(p,q,2).

For the endpoint application, the direct Hom arguments leave exactly the
injective and surjective cases with one pure endpoint. The displayed
periodic resolutions identify the Ext group as an interval subquotient of
a cyclic k[t]-module. In the injective case the full pure-endpoint left
action is multiplication by t. In the surjective case the full
pure-endpoint right action is also multiplication by t, since it lifts
as multiplication by t on the resolution. Thus the subbimodule lattice
is a chain regardless of the restricted action of the other endpoint.
I found no gap in these load-bearing steps. No classification theorem
is used by that proof or by this application.

The ideal I produced by dimension maximality is not identified here.
Accordingly this argument supplies no explicit presentation of its
minimal quotient and does not certify that A(4,4,2) itself is minimal.
If the goal additionally requires a concrete minimal presentation, that
requirement remains open until such an I is specified or minimality of
the displayed C is independently proved.

This report audits the reduction only. It contains no canonical edit,
classification argument, or computation, and it does not replace the
separate no-detector audit.
