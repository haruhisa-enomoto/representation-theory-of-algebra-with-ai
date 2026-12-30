Date: 2026-07-15T09:41:25+09:00
Agent: codex
Type: synthesis
Campaign: universal-op-algebraically-closed
Strand: cumulative-marked-activity
Related strands: native-relative-op, translation-quiver-realizability, exact-euler-characteristics, terminal-wall-charge

# Cross-rank characteristic Hall conjecture, boundary-flow coordinate, and exact obstructions to stronger forms

## 0. Outcome

Universal cross-rank purity remains open, and this wave found no exact
counterexample.  It does isolate a stronger-looking structural candidate
which survives every exact test performed.

For a cross pair of full relative owners

```text
B=R union D,                  C=R union E,
```

form a bipartite graph on `D` and `E` from the complete plus/minus singleton
witness sets and directed ambient reachability.  The precise graph is defined
in Section 1.  The new candidate is:

> **Characteristic Hall conjecture.**  Every such graph has a perfect
> matching.

This implies `|D|=|E|` and hence cross-rank purity.  It has been verified on

```text
all connected acyclic binary exact presentations n=2,...,5:
    2, 12, 156, 3942;
nine acyclic exact stored controls;
all 120 connected exact completions of the repaired minimal n=7 core.
```

Every Hall margin in those scopes is nonnegative.  The conjecture passes both
mandatory hereditary `A3` tests where bare translation and private-witness
pairings fail.

There is a useful exact flow reformulation.  A nonnegative integral unit flow
on a layered characteristic network, with one unit of divergence at each
`E`-source and minus one at each `D`-sink, decomposes into a perfect matching.
Conversely a matching gives such a flow.  Thus the flow statement is
equivalent in strength, but it exposes mesh conservation and tangent leakage,
which are invisible in the Boolean rank equation.  This is the kind of
equivalent formulation which remains useful under the owner's clarification:
its value is the new tool, not any claim that the target has already been
proved.

The exact missing input is a representation-theoretic construction of this
unit flow.  No such construction was obtained.  Several tempting stronger
forms are false, including on A5-positive controls:

1. the support matrix need not be nonsingular;
2. the natural directed-path-count transfer matrix need not be nonsingular;
3. connected support components need not be complete bipartite;
4. support neighborhoods need not be nested, equivalently induced `2K2`s
   occur;
5. even a minimal proper tight Hall block need not have complete support.

The only stable tight-set structure found is the standard
Dulmage--Mendelsohn source/sink description **after** a perfect matching is
known.  This explains the observed tight sets but does not prove Hall.

## 1. The whole-characteristic support graph

Fix a plus top `B` and a minus top `C` whose mandatory cells meet.  Put

```text
R=B intersect C,
D=B-C,
E=C-B,
F=V-(B union C).
```

The cross-intersection criterion says precisely that `D` is contained in the
plus mandatory mark of `B` and `E` is contained in the minus mandatory mark
of `C`.  Thus `D` and `E` are opposite full relative owners over `R`.

For `d in D`, let `P_d` be the set of all plus radical-support witnesses whose
mandatory hyperedge in `B` is the singleton `{d}`.  Compute the reversed
minus wall in the same convention, and for `e in E` let `M_e` be the set of
all minus singleton witnesses for `{e}`.  Write

```text
m <= p
```

when there is a directed path `m -> ... -> p` in the original ambient
translation quiver; the trivial path is allowed.  Define `G(B,C)` on shores
`D,E` by

```text
d ~ e
iff
   e in P_d
   or d in M_e
   or there exist m in M_e and p in P_d with m <= p.        (1.1)
```

The first two clauses are direct boundary contacts.  They cannot be omitted
at the formal exact translation-incidence level: zero-middle translation
edges already require them in the two-vertex sector.  The third clause is the
whole directed characteristic joining the two singleton boundaries.
Restricting the witnesses to `F`, identifying the witnesses, or retaining
only a single equality orbit all lose valid edges.

The empirical claim is stronger than rank purity: `G(B,C)` has a perfect
matching, not merely equally large shores.  It is not asserted as a theorem.

## 2. Mandatory `A3` mechanism tests

### 2.1 Inward `A3`

Use the stored exact inward-fork presentation

```text
arrows: 4->3, 2->4, 0->4, 4->5, 1->0, 1->2,
tau={3:2,4:1,5:0}.
```

For

```text
R={0},       B={0,1}, D={1},       C={0,3}, E={3},
```

the plus and minus marks are exactly `D` and `E`.  The bare slide sends
`D={1}` to `tau^-D={4}`, but `{0,4}` is not minus-admissible.  The common
outside sector is `F={2,4,5}`; restricting singleton witnesses to `F` gives
no edge.  An individual equality orbit also has unequal `D/E` vertex counts.

The complete witness data instead give

```text
P_1={3},                  M_3={1},
1 -> 2 -> 4 -> 3.
```

Thus (1.1) has its required edge.  The endpoints lie outside `F`, while the
path uses the full ambient characteristic.  This is why an `F`-only transport
is too small.

### 2.2 Equioriented `A3`

For the stored exact equioriented presentation, take

```text
R={0},
B={0,1,2},       D={1,2},
C={0,3,4},       E={3,4}.
```

The complete singleton witnesses are

```text
P_1={3},     P_2={5},
M_3={5},     M_4={2}.
```

Matching identical witnesses gives adjacency rows `[[],[0]]` and maximum
matching size one.  Directed reachability gives the complete support matrix

```text
S = [[1,1],
     [1,1]],                                                 (2.1)
```

so the whole-characteristic graph has matching size two.  This example is
simultaneously the first mandatory obstruction to a private-witness proof
and to an unweighted determinant proof: `det(S)=0` despite the perfect
matching.

## 3. Boundary-flow theorem and the exact missing representation lemma

For fixed `(B,C)`, make a layered directed network `N(B,C)` as follows.

1. Introduce a source vertex `s_e` for each `e in E` and a sink vertex `t_d`
   for each `d in D`.
2. Put an arc `s_e -> m` for each `m in M_e`.
3. Put a copy of every directed ambient arrow between witness-layer vertices.
4. Put an arc `p -> t_d` for each `p in P_d`.
5. Put a direct arc `s_e -> t_d` for each direct boundary contact
   `e in P_d` or `d in M_e`.

Layering the source and sink copies makes this a finite acyclic network when
the ambient quiver is acyclic.  A directed source-to-sink path exists exactly
when (1.1) gives the corresponding support edge.

### Theorem 3.1 (conditional integral boundary flow)

Suppose `N(B,C)` carries a nonnegative integral flow `f` with divergence
`out-in` satisfying

```text
div(s_e)=+1          for every e in E,
div(t_d)=-1          for every d in D,
div(v)=0             at every other vertex.                 (3.1)
```

Then `|D|=|E|` and `G(B,C)` has a perfect matching.

### Proof

Summing divergence over the finite network gives

```text
|E|-|D|=0.
```

An integral flow on a finite acyclic digraph decomposes into unit directed
paths from positive-divergence vertices to negative-divergence vertices.
There are no cycle terms.  The unit boundary divergences imply that every
`s_e` occurs exactly once as a path origin and every `t_d` exactly once as a
path endpoint.  Projecting the resulting paths to their boundary labels gives
a bijection `E -> D`, and each paired endpoint is an edge of `G(B,C)` by the
construction of the network.  QED

A perfect matching conversely gives a flow satisfying (3.1): choose one
characteristic path for each matched edge and add their unit flows.  Hence
Theorem 3.1 is an equivalent Hall coordinate, not an independent proof.
Nevertheless it identifies a concrete categorical target:

> Construct the unit boundary divergence from full-owner hammock data, with
> zero divergence at internal meshes and no unaccounted tangent leakage.

The equality-orbit law alone does not provide this flow.  The inward-`A3`
orbit imbalance and the equioriented-`A3` coupled witnesses show that flow
must be allowed to move across several orbits and share internal vertices.
Individual hammock branches can have tangent defects, so plain mesh
additivity does not give zero internal divergence.

## 4. Hall margins and the Dulmage--Mendelsohn tight-set coordinate

For `S subset D`, write

```text
delta(S)=|N(S)|-|S|.                                      (4.1)
```

Every nonempty subset margin was enumerated in the permanent computation.
All are nonnegative in the exact scopes of Section 6.  Proper tight subsets
with `delta(S)=0` occur frequently; they are not an artifact of disconnected
graphs.

There is a complete graph-theoretic source/sink description conditional on a
perfect matching.  Fix a perfect matching `mu:D -> E`, and define a directed
graph `Q_mu` on `D` by

```text
d -> d'       iff       d ~ mu(d').                        (4.2)
```

### Proposition 4.1 (tight sets are successor-closed)

For `S subset D`, the following are equivalent:

```text
delta(S)=0;
N(S)=mu(S);
there is no arrow in Q_mu from S to D-S.                    (4.3)
```

### Proof

Every matching edge from `S` ends in `N(S)`, so `mu(S) subset N(S)` and both
sets have size `|S|` exactly in the tight case.  Thus tightness is equivalent
to `N(S)=mu(S)`.  An edge from `S` to `mu(D-S)` is exactly an arrow from `S`
to `D-S` in (4.2).  QED

Consequently tight sets are successor-closed unions in the condensation DAG
of `Q_mu`, and its sink SCCs give the inclusion-minimal nonempty tight blocks.
This is the relevant Dulmage--Mendelsohn boundary coordinate.

On the exact A5-positive `D4_star` control, the first connected noncomplete
component is

```text
B={0,1,2,3,5,6,7,8},        C={0,2,3,4,5,6,7,9},
D={1,8},                     E={4,9},
S=[[0,1],
   [1,1]].                                                 (4.4)
```

The proper subset `{1}` is tight with neighborhood `{9}`.  For the matching
`mu(1)=9, mu(8)=4`, the quotient has an arrow `8 -> 1`, and `{1}` is its sink
block.  This is a clean source/sink explanation of the equality case.

It does not supply the missing categorical lift: the construction presumes a
perfect matching.  Nor do the tight blocks have a simpler universal shape.
The `A5_zigzag` control has eight pairs with a minimal proper tight block
whose induced support is noncomplete.  Its first recorded example is

```text
D={1,3,4,10},       E={6,9,11,14},
S=[[0,0,1,1],
   [1,0,1,1],
   [1,0,1,1],
   [1,1,1,1]],
tight block {1,3,4} with neighborhood {6,11,14}.            (4.5)
```

Thus the stable invariant is the conditional DM successor closure, not
completeness of terminal boundary blocks.

## 5. Exact obstructions to determinant, component, and Ferrers shortcuts

### 5.1 Naive transfer matrices

The support determinant is too rigid by (2.1).  A more informative natural
weight is

```text
H_(d,e)
 = 1_(e in P_d)+1_(d in M_e)
   + sum_(m in M_e, p in P_d) # directed paths m -> p,       (5.1)
```

with trivial paths counted.  Its support is exactly `G(B,C)`.  On equioriented
`A3`,

```text
H=[[2,2],
   [1,2]],                  det(H)=2,
```

so path weights repair the first cancellation.  They are still not a
universal inverse identity.  The exact A0--A5 `crossing` control has the pair

```text
B={0,1,2,9,10},               C={1,2,5,11,12},
D={0,9,10},                    E={5,11,12},
P_0={8}, P_9={7}, P_10={6},
M_5={8}, M_11={3}, M_12={4},
```

and

```text
H=[[1,2,2],
   [2,6,6],
   [2,6,6]],                 det(H)=0.                       (5.2)
```

The support is `K_(3,3)`, so it is perfectly matchable.  This refutes only
the naive nonnegative path-count matrix.  A genuinely signed categorical
boundary map or Schur complement could behave differently and remains a
possible tool; (5.2) prevents identifying it with raw path enumeration.

### 5.2 Components and nested neighborhoods

A perfect matching forces each connected support component to have equally
many vertices on its two shores.  Therefore the observed component balance
is a consequence of Hall, not a simpler independent invariant.  Completeness
fails in the A5-positive `D4_star` example (4.4).

The Ferrers/chain-graph proposal also fails.  The first exact connected binary
translation-incidence witness already has `n=4`:

```text
tau={0:2,1:3},
arrows: 0->3, 1->2, 1->3,
B={2,3}, C={0,1},
S=[[1,0],
   [0,1]].                                                   (5.3)
```

Thus the two left neighborhoods are incomparable and give an induced `2K2`.
This formal presentation is not A0--A5, but the phenomenon survives the
realizability filters.  In the exact A0--A5 `A4_mixed` control,

```text
D={0,2,3},                E={4,5,7},
S=[[0,1,1],
   [1,1,1],
   [1,1,0]],                                               (5.4)
```

and left vertices `{0,3}` with right vertices `{7,4}` induce a `2K2`.
Consequently Hall cannot be reduced to strict growth along a global inclusion
order of neighborhoods.

## 6. Permanent computation and the repaired `n=7` discriminator

The permanent verifier and paired artifacts are

```text
experiments/op-invariance/mandatory_rank_purity_tq_audit.py
data/op-invariance/cross_rank_characteristic_wave.json
results/op-invariance/cross_rank_characteristic_wave.md
```

Run from the repository root by

```text
uv run python experiments/op-invariance/mandatory_rank_purity_tq_audit.py --characteristic-wave
```

The exact exhaustive sector is:

| `n` | connected exact presentations | rank-pure | Hall | all path matrices nonsingular | all chain graphs | presentations with proper tight set |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 2 | 2 | 2 | 2 | 2 | 0 |
| 3 | 12 | 12 | 12 | 12 | 12 | 0 |
| 4 | 156 | 156 | 156 | 156 | 144 | 12 |
| 5 | 3942 | 3942 | 3942 | 3942 | 3179 | 763 |

Only `3926/3942` of the `n=5` presentations have every unweighted support
matrix nonsingular.  The first singular support is a matchable `K_(2,2)`;
its path matrix is `[[3,1],[1,3]]` with determinant eight.  All support
components are balanced in this scope, and all are complete bipartite through
`n=5`; (5.3) shows that disconnected complete components do not make the
whole graph Ferrers.

The nine stored acyclic exact controls are `A2`, `A3_fork`, `A3_line`,
`A3_rad2`, `D4_star`, `crossing`, `A4_line`, `A4_mixed`, and `A5_zigzag`.
Every cross pair in all nine is rank-pure and satisfies Hall.  Their complete
margin histograms and first matrix/component/`2K2`/tight witnesses are in the
JSON.  The controls are where completeness, Ferrers support, path-matrix
nonsingularity, and complete minimal tight blocks separately fail.

The mechanism-guided `n=7` wave starts from the smallest malformed rank-mixed
record

```text
tau={5:3,6:1},
arrows: 1->2, 1->3, 3->4, 4->5, 2->6, 3->6.
```

Its exact translation-incidence mate `6->5` is missing.  Adding precisely
that arrow restores exact incidence and rank purity; the result remains
disconnected only because vertex `0` was already isolated.  After relabelling
the topological order, the repaired core is the union of the three full
equality orbits

```text
{1->2,2->5},
{1->3,3->5,5->6},
{3->4,4->6}.
```

There are `120` connected equality-orbit completions containing this core.
All `120` are exact, pointwise incidence-equal, rank-pure, Hall, and
component-balanced.  Thirteen pass A0--A4 and none admits the positive A5
function.  This is a targeted completion fibre, not a full `n=7` census, and
it gives no new AR-realizability claim.  Its value is diagnostic: completing
the missing equality orbit removes the rank-mixed mark.

## 7. Nearby hammock literature and tangent leakage

Markus Schmidmeier, *Hammocks to visualize the support of finitely presented
functors*, Journal of Algebra 616 (2023), arXiv:`2111.06525v3`, gives the
closest source-checked framework.  The local TeX source is

```text
references/items/arxiv/2111.06525/source/arxiv-source.tex.
```

It defines hammock sources, sinks, and tangent meshes at lines `530--551`.
For a short right-exact presentation `X -> Y -> Z -> 0`, its main theorem
places isolated sources at summands of `X`, noninjective sinks at translates
of summands of `Z`, tangents at summands of the middle term `Y`, and proves
mesh additivity away from `X,Y,Z`; see lines `556--573` and the directed
interpretation at `578--588`.  The Cokernel Complex Lemma is stated at lines
`635--649`, and the proof at lines `962--1007` identifies the mesh homology
with the multiplicities of the presentation terms.

This does not prove a Hall theorem or construct (3.1).  It does identify the
precise obstruction to the naive conservation argument: the middle
presentation term creates tangent leakage.  A successful categorical lift
must cancel, double, or otherwise account for those tangent defects before
claiming zero internal divergence.  The Cokernel Complex is therefore a
plausible tool for the missing representation lemma, not literature evidence
that the lemma is already known.

## 8. Status and next exact gap

- The integral boundary-flow decomposition theorem and the
  Dulmage--Mendelsohn tight-set proposition are `proved/agent` finite-graph
  statements.
- Characteristic Hall, hence universal cross-rank purity, remains `open`.
- Characteristic Hall is `verified-computationally` on every exact scope
  listed in Section 6.  This is not an unbounded translation-quiver theorem
  or an AR-realizability theorem.
- No exact counterexample was found.  The malformed `122`-record corpus is not
  used as exact evidence.
- Bare fixed-base `tau^-`, common-outside-only witnesses, equality-orbitwise
  balance, identical-witness matching, determinant of raw support, determinant
  of the naive path matrix, complete components, Ferrers support, and complete
  minimal tight blocks are all closed as universal proof mechanisms by the
  displayed exact controls.
- The surviving exact target is to construct a layered characteristic flow
  with unit owner-boundary divergence and controlled tangent defects.  It is
  equivalent to Hall but remains active because mesh homology and hammock
  conservation may make that form easier than the original cardinality
  assertion.
- Conditional on a matching, tight Hall sets are completely organized by sink
  SCCs of the DM quotient.  No fixed-`A` categorical construction of those
  boundary-transfer blocks was found in this wave.

## Proposed ledger changes

- Add the characteristic Hall conjecture as the surviving whole-characteristic
  strengthening of cross-rank purity, with its exact direct-contact and
  directed-reachability definition.  Record the exhaustive `n<=5`, nine-control,
  and targeted repaired-`n=7` verification scopes.
- Add `proved/agent` for the conditional unit-divergence flow theorem and for
  the DM successor-closed characterization of tight Hall sets; make explicit
  that both are conditional/equivalent coordinates, not a universal purity
  proof.
- Record the exact route closures: equioriented `A3` singular support;
  A5-positive `crossing` singular path-transfer matrix; A5-positive `D4_star`
  balanced noncomplete tight component; exact `n=4` and A5-positive
  `A4_mixed` induced `2K2`s; A5-positive `A5_zigzag` noncomplete minimal proper
  tight block.
- Record the minimal `n=7` orbit repair `6->5` and its 120 connected exact
  completions, with the qualification that none is A5-positive.
- Keep universal cross-rank purity open.  The next exact gap is a categorical
  construction of unit boundary flow with tangent leakage controlled; cite
  Schmidmeier's hammock/Cokernel Complex framework as nearby literature, not
  as a proof of that missing lemma.
