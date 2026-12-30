# Every linear Nakayama cover has a least added interval

Date: 2026-10-10T06:51:45+09:00
Agent: Codex /root
Status: proved/agent. Not independently audited or owner-checked.
Question: interval-shortest-labels

## Result and literature check

Let A=k(1→⋯→n)/I be any linear Nakayama algebra, with an admissible ideal
I, and use representations along the arrows. The main case is algebraically
closed k; the argument works over any field. Intervals [a,b) have vertices
a,...,b−1, and are valid when they satisfy I. All subcategories below are
full, additive, summand- and extension-closed.

For every cover C⋖D, the set K=ind D\ind C has a least element under
containment of intervals. Consequently it has a unique member of minimum
ambient length, and that member is an intrinsic simple of D. In the
hereditary case, all members of K have a common left endpoint or a common
right endpoint. The latter assertion fails with relations: section 4 gives
a cover whose block is a two-by-two rectangle.

Success on the original question would give a canonical single-simple
label despite unbounded changes in the full simple family. Failure would
extend the D₄ ambiguity to intervals. The answer is affirmative, with the
stronger containment assertion. No bounded local cover test is asserted.

The local catalog lookup and focused public searches for shortest interval
cover labels and covers of convex topologies found the nearby source
Mazorchuk, *On the number of extension closed additive subcategories for
uniformly oriented A_n quivers*,
[arXiv:2607.00651v1](https://arxiv.org/abs/2607.00651v1).
Its `source/paper.tex`, lines 439–482, gives the interval extension rule;
lines 2325–2354 relate interval families containing the full interval to
convex topologies; lines 2420 onward classify coatoms by rows and columns,
and lines 2539–2570 state the meet-irreducible classification. These are
related precedents, not checked statements of the theorem above. The proof
below is an agent deduction from the established interval formula, with no
claim of literature novelty. A small disposable implication probe motivated
the proof; no finite census is used as evidence for the theorem.

## 1. A minimal new interval controls its whole generated category

We use the complete binary rule from claim 25's evidence:

    [a,b), [c,d) → [a,d), [c,b)
    if a<c≤b<d and [a,d) is valid,

omitting the empty intersection when c=b. Thus overlapping or adjacent
intervals force their union whenever it is valid, and overlapping intervals
also force their intersection under the same validity proviso. For nested
intervals union and intersection are already the inputs.

**Lemma.** Let C⊂D be closed, and choose an interval x of minimum length
in ind D\ind C. Every interval in e(C∪{x})\C contains x.

Proof. Let F consist of the valid intervals expressible as a union of
finitely many intervals from ind C∪{x}. Only unions which are intervals
are included. Every member of F belongs to D: a connected union of finitely
many intervals can be assembled using overlapping or adjacent unions, and
all intermediate unions are subintervals of the valid final interval.
In particular F⊆e(C∪{x}).

We prove that F is extension-closed. Suppose two members J,J′ activate
the binary rule, with valid union T. Their union lies in F. Express each
as a union of pieces from ind C∪{x}, and distribute intersection over
these finite unions. Consider any nonempty intersection P∩Q of two pieces.
Both pieces lie in T, so their union, when overlapping, is a valid interval.

- If P,Q∈C, their intersection belongs to C by its closure.
- If both pieces are x, their intersection is x.
- If one piece is x and the other belongs to C, their intersection belongs
  to D by its closure. If it is a proper subinterval of x, it has smaller
  length and therefore belongs to C by the choice of x; otherwise it is x.

Hence J∩J′ is a union of pieces in ind C∪{x}, so it belongs to F when
nonempty. Binary detection now proves that add F is extension-closed.
Thus F=ind e(C∪{x}). A member of F outside C must use x in such a union:
a connected valid union of old intervals alone is already in C. It
therefore contains x. ∎

This proof explicitly checks validity inside T. An unrestricted topology
argument would not suffice with relations: in radical-square-zero A₃,
{[1,3),[2,4)} is closed, although the intersection [2,3) is absent, because
the outer union [1,4) is invalid.

## 2. The canonical shortest label

For a cover C⋖D, every x∈K generates D over C (claim 22). Apply the
lemma to one of minimum length. Every y∈K contains x. Thus x is the
least interval of K; every other member is strictly longer, proving
uniqueness independently of the choice of minimum.

It is an intrinsic simple of D. Indeed, a proper exact decomposition of
x in D would have nonzero endpoints of smaller ambient length. Decompose
those endpoints into indecomposables. All their summands lie in C by
minimality, so extension closure would put x in C, a contradiction.

This gives an isomorphism-invariant single-simple label in this interval
setting, where the D₄ symmetry obstruction does not apply. It does not
bound the number of other new simples or the number of disappearing old
simples. The earlier unbounded exchange families retain their full force.

## 3. Hereditary cover blocks have a common endpoint

Assume now I=0. For a closed interval family C and any interval y, the
closure e(C∪{y}) consists exactly of interval unions of the pieces

    ind C,  y,  and y∩c for c∈ind C with nonempty intersection.     (1)

To see this, C is closed under every nonempty intersection of its intervals.
The pieces in (1) are therefore closed under intersections. Their finite
unions are closed under unions and intersections; retaining the unions
which are intervals gives a family closed under the binary rule. Conversely
each piece is generated by C and y, and connected unions are generated by
the union rule. This proves (1).

Let x=[a,b) be the least added interval of a cover, and let y∈K\{x}.
Since x∈e(C∪{y}), formula (1) expresses x as a union of pieces contained
in x. If all pieces belonged to C then x would belong to C. A piece
outside C must equal x by minimality of its length. Since y strictly
contains x, that piece must be y∩c=x for some c∈C.

If y extends x on both sides, this intersection equation forces c=x,
impossible. Hence each new y shares at least one endpoint with x.
If y extends x to the left, its corresponding old c has left endpoint
a and right endpoint strictly greater than b. If another new interval
extends x to the right, its old c′ has right endpoint b and left endpoint
strictly less than a. But c∩c′=x, contradicting intersection closure of C.
Both types cannot occur. Therefore all intervals of K share a common
left endpoint or all share a common right endpoint. ∎

## 4. Relations allow both endpoints to vary

Take the quiver 1→2→3→4→5 and impose that its unique path from 1 to 5
is zero. The valid intervals are all intervals except [1,6). Define

    A=[1,4), B=[3,6), L=[2,3), R=[4,5),
    A′=[1,5), B′=[2,6),
    x=[3,4), y=[2,4), z=[3,5), w=[2,5).

Let C=add{A,B,L,R,A′,B′} and D=add(C∪{x,y,z,w}).
Among old pairs the only binary rules with new conclusions relative to
the pair itself are A,R→A′ and L,B→B′. Pairs with outer interval [1,6)
have no extension rule. Thus C is closed.

The additional nontrivial rules among objects of D are precisely

    L,x→y;       x,R→z;       L,z→w;       y,R→w;
    y,B→B′,x;    A,z→A′,x;    A,w→A′,y;
    w,B→B′,z;    y,z→w,x.

These follow by inspecting the endpoint inequalities in the binary formula
and exhaust its eligible pairs. All conclusions lie in D, so D is closed.
Adjoining x generates y,z,w. Adjoining y or z forces x by the second
line, while adjoining w first forces y and then x. Hence C⋖D and

    K={ [i,j) : i∈{2,3}, j∈{4,5} }.

The block changes both endpoints, but its least interval is x=[3,4).
This is an exact symbolic example over every field, not a computational
counterexample. The proof also pinpoints the hereditary argument's failure:
the old intervals A and B have intersection x but invalid union [1,6),
so x is not forced in C.

## Canonical implications and batch handoff

Retire interval-shortest-labels as answered for all linear Nakayama algebras,
and add the theorem and its precise hereditary refinement as claim 32.
The two-by-two block raises the next question: must every cover block be
a Cartesian product of its left-endpoint and right-endpoint sets? The
least-interval theorem puts all of the block around one common interval,
but does not by itself prove closure under swapping endpoints inside K.

This completes the owner's three-question batch, with one commit per
question. The live questions now concern numerical simplicity without
cancellation or unique length, configurations obstructing relative
anti-exchange, and the geometry of interval cover blocks. Every question
present at the start was worked on; none remains skipped for two runs.
One question was retired as refuted and one as answered; none was parked,
dropped or reopened. The retired file has no parked entries.

Compared with the ledger's territory, there is no separate live question
on general Artin simple-family recognition, functorial finiteness or
finiteness beyond the established finite-type/gentle boundaries, JHP beyond
the existing string results, general mutation on simple generators, CE
reconstruction, prescribed extension middles, or the broader finite
extriangulated setting. Numerical simplicity is related to, but does not
replace, general simple-family recognition. No new observation in this
batch requires opening those other routes. The local-overlap monoid route
remains shelved. The return condition is the agreed three-question budget.
