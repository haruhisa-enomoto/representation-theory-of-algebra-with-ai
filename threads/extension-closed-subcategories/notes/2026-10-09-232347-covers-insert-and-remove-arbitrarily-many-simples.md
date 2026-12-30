# One cover can insert and remove arbitrarily many intrinsic simples

Date: 2026-10-09T23:23:47+09:00
Agent: Codex /root
Status: proved/agent. Not independently audited or owner-checked.
Question: new-simple-size

## Result and motivation

The preceding generator-mutation result produced a cover with two new upper
simples. A uniform bound would still allow a small exchange interpretation.
The family below disproves such a bound, even for hereditary linear A_n over
an algebraically closed field. In fact one cover can insert m new intrinsic
simples and remove m old intrinsic simples simultaneously. Its unique shortest
added interval has length two, independently of m.

The proof is symbolic, using the established interval extension formula.
It works over any field, without developing field variations. No new
computational census or computational counterexample is claimed.

## 1. A whole column of new simple intervals

Fix m≥1. Work with representations of the quiver

    1→2→⋯→m+2.

Intervals [i,j) have right endpoint at most m+3. Put

    b=m+1,       c=m+2,       d=m+3,
    P_i=[i,b),  Q_i=[i,d),  X_i=[i,c)    (1≤i≤m),
    Z=[c,d).

First set C₀=add{P_i,Q_i:1≤i≤m} and
D₀=add{P_i,Q_i,X_i:1≤i≤m}.
For this hereditary quiver the complete nonzero binary extension formula is

    Ext¹([a,s),[u,t))≠0 iff a<u≤s<t,
    nonsplit middle = [a,t)⊕[u,s),                        (1)

omitting the second summand when u=s. We use the derivation in
[the interval recognition note, section 3](2026-10-06-233708-intrinsic-cone-recognition-for-linear-nakayama.md#3-the-interval-extension-formula-with-relations).

All left endpoints of intervals in C₀ or D₀ lie in {1,…,m}, and all
right endpoints lie in {b,c,d}. Thus no endpoints concatenate. Every
crossing middle in (1) uses the two original left endpoints and the two
original right endpoints, so both supports are closed under (1).
Binary detection makes C₀,D₀ extension-closed and summand-closed.
Every selected interval is intrinsically simple: all contain vertex m,
so no two selected nonzero intervals can be consecutive pieces of one
selected interval. Apply the established interval cut criterion.

For any i and j, adjoining X_i to C₀ forces X_j:

- If j<i, the crossing pair P_j=[j,b), X_i=[i,c) has middle
  X_j⊕P_i, since j<i<b<c.
- If j>i, the crossing pair X_i=[i,c), Q_j=[j,d) has middle
  Q_i⊕X_j, since i<j<c<d.

Every newly added indecomposable therefore generates D₀ over C₀.
There are no other new indecomposables, so C₀⋖D₀. It adds m upper
intrinsic simples and removes none.

Among the new intervals, length(X_i)=c−i, so X_m has length two and
is the unique shortest new object. Its small length does not bound the
number of other added simples. In particular choosing the shortest label
does not make the simple-family mutation a bounded-size operation.

## 2. Simultaneously losing m old simples

Now add the common tail to both categories:

    C=add(C₀∪{Z}),       D=add(D₀∪{Z}).                    (2)

These are again extension-closed. The old P_i end at b<c, so no binary
extension joins P_i and Z. The Q_i end where Z ends, and hence have no
nonzero binary extensions with Z. The only additional nonsplit middles
for D are the adjacent joins

    0→Z→Q_i→X_i→0,                                      (3)

already contained in D. Formula (1) exhausts the possibilities.
The same two forcing sequences from section 1 remain available, giving
C⋖D with precisely {X_1,…,X_m} as its added indecomposables.

The old intrinsic simples are all P_i,Q_i and Z. Indeed the only possible
new cut using Z would require X_i, which is absent from C. In D the
Q_i become nonsimple by (3); the P_i, X_i and Z remain uncut. Therefore

    simp(C) = {P_i,Q_i:1≤i≤m} ∪ {Z},
    simp(D) = {P_i,X_i:1≤i≤m} ∪ {Z}.

Exactly m old simples disappear and exactly m new simples appear at
this single cover. The old and upper simple-family cardinalities are
both 2m+1. Thus equal cardinality does not mean that the mutation is a
small exchange. Every lost Q_i has length at least three, in agreement
with the earlier protection of old simples no longer than the shortest
new interval.

## 3. What this answers and what it leaves

This settles new-simple-size negatively for a uniform bound, already
inside the main algebraically closed hereditary setting. It also
strengthens the previous one-new/many-lost type-A examples: both the
entering and departing families can be arbitrarily large in one cover.
The new label set of minimum-length modules is still a singleton in
this family. The general D₄ symmetry obstruction therefore leaves a
meaningful sharper question: must that shortest set be a singleton for
every cover of a linear Nakayama algebra?

## Canonical implications

Strengthen claim 22 with the simultaneous unbounded exchange family,
retaining the independently useful earlier one-new/many-lost examples.
Retire new-simple-size and open interval-shortest-labels. No bound on
mutation size can be inferred from uniqueness or fixed length of the
shortest label. No assertion about novelty in the literature is made.
