# Interval cover blocks have no internal endpoint holes

Date: 2026-10-10T07:25:16+09:00
Agent: Codex /root
Question: interval-cover-rectangles
Serves: intrinsic structure of cover blocks and mutation for arbitrary
representation-finite algebras. Endpoint rectangles are a proposed model
in linear Nakayama, not a substitute for the general question.
Status: proved/agent for the theorem below. The rectangle conjecture and
the general categorical question remain open. Not independently audited
or owner-checked.

## Question and literature boundary

The preceding two-by-two example suggested that a cover block might be
the Cartesian product of its left and right endpoint sets. Success would
describe it from two coordinate sets; failure would show what extension
condition correlates those choices. The next action was to determine
whether an endpoint swap can lie in the old category. The theorem below
reduces all such failures to the outermost interval, but does not exclude it.

The local catalog again identified Mazorchuk,
*On the number of extension closed additive subcategories for uniformly
oriented A_n quivers*, [arXiv:2607.00651v1](https://arxiv.org/abs/2607.00651v1).
The checked source `source/paper.tex`, lines 2539–2635, describes
rectangular complements of meet-irreducibles and their column-shaped
unique covers in the hereditary case. It does not supply a statement
for covers of bound linear Nakayama extension lattices. Focused searches
for minimal extensions of sublattices also located related abstract
lattice work, but no checked result applies to the partially defined
interval union rule here. No such result is used or novelty claimed.

## The structural reduction

Let A=k(1→⋯→n)/I with I admissible, and let C⋖D be a cover of full
additive, summand- and extension-closed subcategories. Use half-open
intervals, over any field. Put K=ind D\ind C. Let x=[a,b) be its least
interval, supplied by claim 32, and define

    L={l : [l,r)∈K for some r},
    R={r : [l,r)∈K for some l}.

Thus l≤a<b≤r for all (l,r)∈L×R. Then:

1. For each l∈L and r∈R, the two intervals [l,b) and [a,r) lie in K.
2. Every valid interval [l,r) with (l,r)∈L×R belongs to D.
3. K is an order ideal in L×R ordered by interval containment. Explicitly,
   if [l,r)∈K, l′∈L, r′∈R, and l≤l′≤a<b≤r′≤r, then [l′,r′)∈K.
4. Put h=[min L,max R). Then K is the full Cartesian product L×R
   if and only if h is valid and h∉C. If h is valid, it automatically
   belongs to D.

In particular, there are no missing endpoint combinations below an added
one. Any failure of rectangularity has its outer corner either forbidden
by a relation or already present in C. Part 4 is an equivalent-strength
reduction of the interval conjecture, not a proof of rectangularity.

## Proof

The proof of claim 32 gives the useful normal form

    every Y∈D is a connected valid union of x and old intervals,
    or a connected valid union of old intervals alone.             (1)

Here “old” means belonging to ind C. An immediate consequence is:

    Y∈K and x⊆T⊆Y imply T∉C.                                      (2)

Indeed, if T∈C, replace x by T in the expression (1) for Y. The union
is still Y, now a connected valid union of old intervals, hence belongs
to C. All these unions may be assembled by overlapping or adjacent joins
inside the valid Y, so relations cause no problem.

Take Y=[l,r)∈K. If l<a, consider the connected component of the union
of its old pieces in (1) which contains l. It must meet or adjoin x;
otherwise the union has a gap before a. Write that component P=[l,d).
It is old, as a connected valid union of old pieces. Its endpoint obeys
a≤d<b: if d≥b then P contains x and lies in Y, contradicting (2).
Thus P∪x=[l,b) belongs to D. It is outside C by (2), and therefore
belongs to K. When l=a the assertion is just x∈K. The dual argument
gives [a,r)∈K. This proves part 1.

The union of [l,b) and [a,r) is [l,r). If valid, it is forced in D
by the interval extension rule, or is already an input when an endpoint
agrees. This proves part 2.

For part 3, [l′,r′) is a subinterval of the valid Y=[l,r), hence valid.
By part 2 it belongs to D, and (2) excludes membership in C. Thus it
belongs to K. This is exactly the asserted order-ideal property.

The corner h is the greatest member of the endpoint product. If it is
valid and not old, part 2 puts it in K and part 3 puts every element of
the product in K. Conversely a rectangular K contains h. This proves
part 4. ∎

## What remains to prove

The theorem permits a staircase-shaped proper order ideal with several
maximal intervals. To prove that actual covers exclude this shape one
must use mutual generation, not just the normal form from the shortest
interval. Specifically, rule out either of these possibilities:

- extreme added intervals have an invalid outer union;
- their valid outer union lies in C and nevertheless each added interval
  still generates the least interval x over C.

The hereditary common-endpoint theorem already rules these out when I=0.
With relations, distributing intersections through a derivation can
require an invalid outer union, so that proof cannot be reused silently.
Disposable finite probes did not supply a counterexample, but no census
is promoted and no finite verification is used as proof of rectangularity.

A possible further discriminator is whether single-object generation can
be accomplished by rules with one old input throughout. Small probes
support that possibility, but it is unproved here and not used in any
canonical claim. In general categories claim 28 requires graph completion;
the interval observations do not remove that step outside this test class.

## Canonical implications and three-question handoff

Strengthen claim 32 with parts 1–4 rather than creating a separate catalog
milestone. Keep the cover-structure question live at its general purpose;
the next interval action is the outer-corner obstruction just isolated.

This run read the revised research-mode and record rules, including the
new `Serves:` requirement and the warning against retiring a general
question after a test case. The old question-list preamble required a
retirement before every addition even with free slots; remove that local
restriction to follow the current six-question cap and instruction to act
on neglected territory.

Open input-simple-families from the explicit unresolved owner target and
the [pre-pilot opportunity record](2026-10-09-215445-opportunities-before-question-pilot.md).
The existing numerical question recognizes individual simples only after
a closed category is supplied. It does not recognize a proposed family
without constructing its extension closure. This is a distinct owner
objective, supported by the already recorded contrast between successful
string occurrence cones and the vacuous full Hom-cone condition. The new
entry asks what relative approximation maps can detect about summand
closure of filtrations; it is an upcoming question, not a fourth worked
question in this batch.

All three questions present at the start were worked on and remain live
in their general scope. None was parked, dropped, retired or reopened;
there are no questions skipped for two or more runs and no parked records
whose reopening condition needs attention. The four live entries now
cover individual simplicity, input-family recognition, relative
anti-exchange and general cover structure/mutation.

The ledger's broader finiteness/functorial-finiteness, JHP beyond the
established string scope, CE reconstruction, prescribed-middle realization,
and finite extriangulated directions still have no dedicated live entry.
This batch acts on the recognition gap using existing records; it does
not manufacture an entry for every area or resume the shelved monoid route.
The return condition is the owner's three-question budget.

The session produced one local data output:
`data/extension-closed-subcategories/d2-numerical-simplicity.json`.
