Date: 2026-07-15T08:17:20+09:00
Agent: codex
Type: computation
Campaign: universal-op-algebraically-closed
Strand: active-defect-exchange
Related strands: relative-exact-structures, auslander-coordinates, marked-ideal-factors

# Active hereditary-corner components are Q/S-balanced on seven controls, but low-context flux and coordinate duality are not the mechanism

## Outcome

The active-defect formulation has produced a new aggregate target that survives
the failure of confluence.  On each of seven exact `GF(2)` controls, form the
directed graph whose vertices are hereditary finite-defect exact structures
`E_R` and whose retained edges are precisely

```text
R -> (R-{Z}) union {tau L}
```

for which `L` is a missing submodule of the relative projective wall, `Z` is
an actual simple factor of the contravariant defect of the corresponding left
approximation, and the target passes the corner-amplitude/heredity test.
Every edge preserves `|R|`.

The exact result is:

```text
case              H      Q      S    directed edges   components
A3_zigzag          8      8      8          0              8
D4_hereditary     162    104    104         86             92
lollipop_r3        16      6      6         10              6
comm_square        70     24     24         68             14
crossing          114     24     24        139             16
loop_two_exits    133     52     52         96             56
star_tail         254    104    104        192            104
```

Every undirected active component has the same number of Q-boundary and
S-boundary states, rank by rank, and every Q state has a directed path to at
least one S state.  There are no unbalanced components and no Q states without
an S endpoint in this scope.  This remains true despite multiple endpoints:
there are respectively `7, 9, 13, 3, 7` multi-normal Q states on D4,
commutative square, crossing, loop-two-exits, and star-tail.

Thus automatic confluence is unnecessary for the observed aggregate balance.
Component balance is a strictly localized strengthening of the corresponding
global boundary count in this finite-defect stratum, not a proof of universal
OP.  It is nevertheless a useful OP-strength reformulation: the hereditary
corner condition supplies an exact local legality test and the mutation graph
supplies connectivity and component structure absent from the bare count.

The permanent certificate is

```text
experiments/op-invariance/active_defect_corner_exchange_probe.py
data/op-invariance/active_defect_corner_exchange_probe.json
results/op-invariance/active_defect_corner_exchange_probe.md
```

run by

```text
uv run python experiments/op-invariance/active_defect_corner_exchange_probe.py
```

## 1. Efficient exact activity via the universal evaluation approximation

The original QPA implementation called `MinimalLeftApproximation(L,Mbig)`
after making `Mbig` the direct sum of the relative projective indecomposables.
On loop-two-exits this attempts to construct the endomorphism algebra of a
large direct sum and stalls even on a single small request.

There is no need to minimize first.  For

```text
P=add(P_1,...,P_m)
```

take a basis of every `Hom(L,P_i)` and form the universal evaluation map

```text
u:L -> direct_sum_i P_i^(dim Hom(L,P_i)).                 (1.1)
```

This is a left `add P`-approximation.  In a Krull--Schmidt category a left
approximation is isomorphic, by an automorphism of its target, to

```text
(u_min,0):L -> P_min direct_sum P_red.
```

Consequently

```text
coker(u) isomorphic to coker(u_min) direct_sum P_red,
```

and for every `M` the map on the redundant summand is the identity in

```text
Hom(M,P_min direct_sum P_red)
  -> Hom(M,coker(u_min) direct_sum P_red).
```

Therefore the contravariant defects of `u` and `u_min` are naturally
isomorphic.  Their active simple factors, and hence all retained edges, are
identical.  The universal version reproduces the previously audited counts
on lollipop and commutative square and makes D4, crossing, loop-two-exits, and
star-tail feasible without a large-endomorphism calculation.

## 2. Raw and low-context divergence formulas fail exactly

Put

```text
b(R)=1_Q(R)-1_S(R).
```

If `b` were the ordinary directed divergence, summing over a component would
prove its balance.  This works accidentally on the lollipop, but it has
respectively `47,33,75,45,86` vertex failures on D4, commutative square,
crossing, loop-two-exits, and star-tail.  Counting edge labels rather than
distinct neighbors gives exactly the same failures in these controls.

Two stronger local ansatzes also fail.  First assign a rational weight
`w_(Z,Y)` depending only on the ordered exchange type

```text
removed Z, inserted Y=tau L.
```

Demand that its weighted divergence equal `b` at every hereditary state.
Second restrict further to endpoint-gradient weights

```text
w_(Z,Y)=a_Y-a_Z.
```

Exact rational row reduction gives the following coefficient/augmented
ranks:

```text
case              pair-type       endpoint-gradient
D4                   7 / 8              7 / 8
comm_square           9 / 10             6 / 7
crossing             11 / 12             7 / 8
loop_two_exits        8 / 9              7 / 8
star_tail             8 / 9              8 / 9
```

Thus both systems are inconsistent on every non-lollipop branching control.
This excludes an unweighted Euler boundary, a weight depending only on the
two exchanged defect vertices, and a vertex-potential gradient.  It does not
exclude a context-dependent corner, defect, or mandatory-mark weight.

For an arbitrary weight on each individual undirected edge, a solution of
`div f=b` exists exactly when the sum of `b` on every component is zero.
That is merely a linear-algebra restatement of component balance, so it gives
no proof unless a categorical rule constructs the weights independently.

## 3. Endpoint reflection explains only the first symmetric controls

Write every AR orbit from its projective endpoint toward its injective
endpoint using `tau^-`, delete the injective endpoint, and reverse the
remaining finite string.  This defines the canonical endpoint reflection on
the noninjective defect vertices.

For the three original nontrivial controls it is

```text
lollipop:    (0 5)(4 6),                 fixing 1;
comm_square: (1 8)(2 7)(3 10),           fixing 9;
crossing:    (0 8)(3 12)(4 11),          fixing 9,10.
```

Equivalently, the reversed truncated strings are

```text
lollipop:    [0,4,6,5], [1];
comm_square: [1,8], [2,7], [3,9,10];
crossing:    [0,8], [3,9,12], [4,10,11].
```

In each case this reflection preserves the hereditary locus, sends Q states
to S states, and preserves every active component.  On the lollipop it even
reverses every directed edge.  On commutative square and crossing it is not
an edge automorphism, but component preservation alone explains the
componentwise boundary balance.

This is not the universal mechanism.  On D4, loop-two-exits, and star-tail,
endpoint reflection fails to preserve the hereditary locus and fails to send
Q to S.  More strongly, encode the Q family and S family as colored bipartite
incidence graphs, coloring each boundary-state vertex by its active component
and rank.  Exact graph isomorphism finds **no coordinate permutation at all**
which sends Q states to S states inside the same component on any of those
three controls.  Their component balance is therefore not a disguised
coordinate relabelling, AR-string reflection, or opposite-quiver symmetry.

## 4. What the standard tilting/Bongartz interpretation does and does not see

For a hereditary state, `P_R` is the projective generator of the relative
exact category `(mod A,E_R)`.  It is consequently rigid and silting there in
a tautological sense, but the exact structure changes with `R`.  The legal
edges mutate the hereditary corner/exact structure, not silting objects in
one already fixed category.

In the fixed Auslander algebra

```text
Gamma=End_A(G)^op,       e_R=e_(P_R),
```

the load-bearing condition is

```text
pd_(e_R Gamma e_R)(e_R Gamma)<=1.                            (4.1)
```

The base corner in (4.1) varies with `R`.  If instead one regards `e_R Gamma`
as an object of the fixed `K^b(proj Gamma)`, it is a degree-zero projective
for every `R`; all corners are automatically rigid and their ordinary
Bongartz completion is just the complementary projective summand completing
`e_R Gamma` to `Gamma`.  This forgets (4.1), does not distinguish hereditary
from nonhereditary states, and does not identify Q versus S.

Nor are the ambient modules `P_R` generally rigid.  In the lollipop source
`R={4,5}`, one has

```text
P_R={0,1,3,6},          dim_GF(2) Ext_A^1(M_6,M_6)=1,
```

as the self-contained QPA calculation

```text
Length(ExtOverAlgebra(mods[7],mods[7])[2]) = 1
```

shows.  Finally, heredity of `E_R` alone does not supply the dominant-
dimension hypothesis required to invoke 0-Auslander Bongartz mutation.

Thus the naive fixed-category rigid/silting graph is not the observed active
graph.  A nontrivial **varying-corner relative groupoid** remains live: its
objects carry the amplitude-one condition (4.1), its arrows are active
rank-one corner replacements, and Q/S are two ambient closure boundary
sectors.  This is genuinely new context even if eventual component balance
is OP-equivalent in strength.  A successful next mechanism must use the
corner `Tor_2`, the changing defect sector, or an additional mandatory mark;
ordinary unmarked Bongartz completion supplies none of them.

## 5. Route assessment

The strongest surviving active-defect statement is now:

> In each rank-preserving connected component of the hereditary active-corner
> graph, the Q and S boundary sectors have equal cardinality (and perhaps
> every Q state reaches S).

This statement is computationally robust across seven controls and does not
require confluence.  The next useful attack is to seek a context-dependent
edge flux from the one-vertex corner `Tor_2` change or from mandatory activity
marks.  A proof should construct that flux before using component balance;
solving a free edge-flow system afterward is circular.  A counterexample
search should target an asymmetric representation-finite algebra beyond the
present battery, since D4, loop-two-exits, and star-tail already rule out the
most obvious symmetry explanation while retaining the balance.

## Proposed ledger changes

- Record the exact seven-control `GF(2)` observation: all hereditary
  legal-active components are rankwise Q/S-balanced and every Q state reaches
  an S state, despite nonconfluence and multiple endpoints.
- Record the universal-evaluation replacement for minimal left approximation
  as an exact and substantially faster activity computation.
- Record the exact obstructions to raw, exchange-pair, and endpoint-gradient
  divergence formulas on D4, commutative square, crossing, loop-two-exits,
  and star-tail.
- Record that endpoint reflection explains lollipop/commutative-square/
  crossing but fails, along with every componentwise coordinate relabelling,
  on D4/loop-two-exits/star-tail.
- Keep the varying-corner component-balance route active; do not identify it
  with ordinary fixed-category silting/Bongartz mutation.
