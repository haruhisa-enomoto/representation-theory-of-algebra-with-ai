# Return configurations characterize anti-exchange in linear Nakayama subcategories

Date: 2026-10-10T07:19:24+09:00
Agent: Codex /root
Question: relative-interval-obstructions
Serves: structural anti-exchange recognition in inherited exact subcategories
of arbitrary representation-finite algebras. Linear Nakayama is the test
class because its extension operations are explicit unions and intersections.
Status: proved/agent. Not independently audited or owner-checked.

## Question and source check

The proper four-object A₃ category showed that a decomposable binary middle
alone does not obstruct anti-exchange. The next action was to decide whether
every interval failure includes a crossing and a return concatenation, or
whether longer irreducible chains are necessary. Success would give a small
extension configuration to seek in general; failure would rule out that
form of local recognition. The linear Nakayama test has a positive answer.

The local catalog found Mazorchuk,
*On the number of extension closed additive subcategories for uniformly
oriented A_n quivers*, [arXiv:2607.00651v1](https://arxiv.org/abs/2607.00651v1).
Its `source/paper.tex`, lines 439–482, gives the hereditary interval
extension criterion; the relation-sensitive formula is proved in claim 25's
evidence. Focused public searches for extension closure, anti-exchange and
convex topologies did not locate this relative criterion. General convexity
results returned by the search concern different closure operations and are
not load-bearing here. No novelty claim is made.

## Exact criterion in the test class

Let A=k(1→⋯→n)/I with I admissible, and let E⊆mod A be full additive,
summand- and extension-closed. Use half-open valid intervals [a,b), with
the inherited exact structure. The main case is algebraically closed k;
the proof works over any field.

Extension-and-summand closure on ind E is anti-exchange if and only if
neither of the following configurations occurs. In each, the outer interval
[a,e) must be valid.

1. There are a<b≤d<c<e with

       [a,d), [b,c), [b,e) ∈ ind E.                       (L)

2. There are a<b<d≤c<e with

       [a,c), [b,c), [d,e) ∈ ind E.                       (R)

These are dual patterns. Their forced middles also belong to E by closure;
only the displayed three objects need to be checked. This characterizes
all proper closed subcategories of every linear Nakayama algebra, not just
the whole module category. It does not characterize arbitrary finite-type
exact subcategories.

## 1. Each configuration gives mutual generation

In (L), put P=[a,d), X=[b,c), Q=[b,e), and Y=[a,c).
The valid binary extension rules give

    {P,X} → Y,       {Y,Q} → X.

Take C=e({P,Q}). Every rule copies the left and right endpoints of its
inputs. The only initial right endpoints are d and e, so no interval
ending at c belongs to C. Thus X,Y∉C, while each generates the other
over C. Both belong to E, and C⊆E. This violates anti-exchange.
The return is realized by the usual crossing sequence; the first step
is a concatenation when d=b and a crossing union when d>b.

For (R), put P=[a,c), X=[b,c), Q=[d,e), Y=[b,e), and again
C=e({P,Q}). Now b is absent from the initial left endpoints, so X,Y∉C.
The rules {X,Q}→Y and {P,Y}→X give the dual violation.

## 2. Finite anti-exchange failure produces a nonsingleton cover

For any finite closure system, anti-exchange is equivalent to every cover
having singleton difference. Here is the needed argument. A nonsingleton
cover plainly makes any two of its new elements mutually generate the
upper closed set. Conversely, from a violation x,y over C, put
D=e(C∪{x})=e(C∪{y}). Choose a maximal closed C′ with C⊆C′⊊D
and x∉C′. It cannot contain y. Every proper enlargement inside D would
either contain x, hence equal D, or contradict maximality. Thus C′⋖D
and both x,y lie in its difference. This uses finiteness, not a module
classification or a lattice recognition algorithm.

Apply this inside E. If anti-exchange fails, choose C⋖D⊆E with
at least two new intervals. Claim 32 supplies the least new interval
X=[b,c), and every new interval contains X. Moreover, the proof of
claim 32 gives the stronger fact

    every interval of D is a connected valid union of X
    and finitely many intervals of C.                    (1)

## 3. The last step producing X supplies a return

Choose Y∈D\C different from X. Since C⋖D, forward binary saturation
from C∪{Y} eventually produces X. Consider its first production.

It cannot be a union: both proper input intervals would be shorter
than X, hence in C, forcing X∈C. It must therefore be the nonempty
intersection of a strict crossing pair

    J=[a,c),       H=[b,e),       a<b<c<e,

with valid union [a,e). At least one of J,H is outside C, since C is
closed. Both lie in D⊆E.

Suppose J∉C. By (1), J is a union of X and old intervals. The connected
component of the union of these old intervals which covers the left end
a must cover the whole segment [a,b), and meet or adjoin X. Write it
as P=[a,d); it is a connected valid union of old intervals, hence lies
in C. Its endpoint satisfies b≤d<c: it reaches b to avoid a gap, while
d=c would put J itself in C. Consequently P,X,H are configuration (L).

If instead H∉C, the component of its old pieces covering its right end
has the form Q=[d,e) with b<d≤c. The same reasoning puts Q in C,
and J,X,Q are configuration (R). This exhausts the possibilities and
proves necessity. ∎

The connected-component argument is literal interval union: overlapping
and adjacent old pieces may be joined because they all lie in the valid
target J or H. It never forces an intersection with an invalid outer
union, so it applies in the presence of relations.

## Interpretation and general frontier

An isolated crossing rectangle need not fail anti-exchange. What matters
is an extra object extending its smallest interval so that a second
extension returns it. In the four-object example of claim 31 no such
object is available. The theorem tells exactly what extra object restores
the failure for intervals.

The proof has two genuinely special inputs: a least new interval in every
cover, and the expression (1) by unions with that interval. These need
categorical replacements before the argument applies to arbitrary
representation-finite algebras. General binary implication systems can
require completed strongly connected components, so a two-step witness
cannot be inferred merely from having a binary basis.

Keep the general relative anti-exchange question live, with the next
action asking whether a failure in an arbitrary inherited exact category
can always be witnessed by two binary extension implications over an
endpoint-generated closed background, or whether a minimal longer return
cycle is necessary. The interval result settles its test case only.

## Canonical implications

Add the exact relative linear Nakayama criterion as claim 33 and broaden
the live question's wording to its stated general purpose. Preserve
claim 31: its counterexample remains a useful warning that the whole-module
binary-middle converse does not relativize. A disposable small interval
probe checked the pattern during proof development; no census is promoted
or needed for this symbolic proof.
