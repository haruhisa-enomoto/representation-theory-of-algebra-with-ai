Date: 2026-07-12 23:33 JST
Agent: codex
Type: proof

# A state-dependent Coxeter packet on the hereditary D4 slice stratum

## 0. Outcome

The principal-cone criterion does produce a genuine nonlinear packet on the
first branching control.  On the complete tau-slice stratum of the hereditary
`D4` AR quiver, the eight Q-covered sets and eight S-covered sets have an
explicit grade-preserving bijection.  The terminal all-mid state requires a
simultaneous jump to the bottom slice; it is not induced by a fixed vertex
permutation or a single principal pivot.

The same argument proves an abstract alternating-star slice lemma.  This is
only a stratum theorem, not the full OP identity, but it identifies a concrete
Coxeter/toppling mechanism which survives the A3/D4 first-contact battery.

## 1. Alternating-star translation quiver

Fix `r >= 1`.  Consider vertices

```text
c_0,c_1,c_2,
a_(j,0),a_(j,1),a_(j,2)       (1 <= j <= r),
```

with projective and injective walls

```text
P = {c_0} union {a_(j,0)},
I = {c_2} union {a_(j,2)},
```

translations

```text
tau c_1=c_0, tau c_2=c_1,
tau a_(j,1)=a_(j,0), tau a_(j,2)=a_(j,1),
```

and arrows

```text
a_(j,0) -> c_0 -> a_(j,1) -> c_1 -> a_(j,2) -> c_2             (1.1)
```

for every arm `j`.  The repeated arrows incident with a central vertex are
all retained.  These arrows satisfy the mesh pairing.

Call `D` a transversal slice when it contains exactly one `c_l` and exactly
one `a_(j,l_j)` on every arm.  Such a `D` has `r+1` vertices.  Because it
contains at most one vertex from every tau-orbit, its factor translation is
zero.  Hence its Green matrix is the path matrix of the induced acyclic
quiver, and the two old-wall tests reduce to ordinary directed reachability:

```text
Q-covered iff every vertex is reachable from D intersect P,
S-covered iff every vertex reaches D intersect I.                         (1.2)
```

This is also an immediate specialization of Theorem PC in
`2026-07-12-2317-codex-principal-cone-green-wall-criterion.md` together with
its correction note.

## 2. Exact classification

> **Alternating-star slice lemma.**  Among transversal slices:
>
> 1. The Q-covered slices are exactly
>
>    ```text
>    D_Q(S)={c_0}
>           union {a_(j,1):j in S}
>           union {a_(j,0):j not in S},                 S subset [r].      (2.1)
>    ```
>
> 2. The S-covered slices are exactly
>
>    ```text
>    D_S(S)={c_1}
>           union {a_(j,1):j in S}
>           union {a_(j,2):j not in S},                 S proper subset [r],
>
>    D_S([r])={c_2} union {a_(j,2):1<=j<=r}.                          (2.2)
>    ```
>
> Consequently both sides have `2^r` covered transversal slices, all in
> the same grade `|D|=r+1`.

Proof.  If `c_0` is selected, it is an old projective.  A selected arm vertex
at level zero is itself an old projective, while a level-one arm vertex is
reached by `c_0 -> a_(j,1)`.  A level-two arm vertex has no selected
predecessor and cannot be reached.  Thus precisely (2.1) is Q-covered.

If `c_1` or `c_2` is selected, that central vertex cannot be reached from a
selected old projective: for `c_1`, a possible predecessor `a_(j,1)` has no
selected predecessor from the old projective wall, and the same argument one
level lower applies to `c_2`.  This completes the Q classification.

Dually, with `c_1` selected, an arm may lie at level one or two, and at least
one arm must lie at level two.  Then every level-one arm reaches `c_1`, and
`c_1` reaches any selected level-two arm, which is an old injective.  This is
the first family in (2.2).  With `c_2` selected, every arm must itself be at
level two; then all vertices are old injectives or point directly to `c_2`.
With `c_0` selected, `c_0` cannot reach a selected old injective because the
intermediate central vertex is absent.  This gives exactly (2.2).  ∎

## 3. The nonlinear packet map

The classification gives the explicit bijection

```text
D_Q(S) -> D_S(S).                                                (3.1)
```

For a proper subset `S`, the move advances the central vertex one tau-step,
keeps the already-mid arms fixed, and advances every complementary arm from
top to bottom.  When `S=[r]`, there is no complementary arm to anchor the
middle central vertex, so the rule changes state: the central vertex and all
arms advance to the bottom slice simultaneously.

This exceptional terminal move is the important part.  It is the small
branching model of an asynchronous characteristic cascade: the next pivot is
determined by which arms have already reached the middle, and the final state
topples an entire saturated packet.  A fixed application of `C`, a fixed
Nakayama permutation, or a coordinatewise clamp cannot express (3.1).

## 4. Hereditary D4 identification

For the repository's hereditary `D4_star` mesh, use

```text
c_0=0, c_1=8, c_2=4,
(a_(1,0),a_(1,1),a_(1,2))=(1,9,5),
(a_(2,0),a_(2,1),a_(2,2))=(2,10,6),
(a_(3,0),a_(3,1),a_(3,2))=(3,11,7).
```

Thus the Q family is

```text
{0} union one of {1,9} union one of {2,10} union one of {3,11},
```

while the S family consists of

```text
{8} union one of {9,5} union one of {10,6} union one of {11,7},
with at least one of 5,6,7 chosen,
```

together with `{4,5,6,7}`.  Formula (3.1) pairs these eight sets exactly.

No computation is used in the proof; the repository mesh merely fixes the
labels.

## 5. A realizable obstruction to one-pivot bijections

Already in hereditary A3 with the repository labels `(a,b,c,x,y,t)`, the
deleted three-sets which are Q-covered but not S-covered are

```text
abc, aby, bcy,
```

and the S-covered but not Q-covered sets are

```text
ayt, cxy, xyt.
```

There are one-swap edges `aby <-> ayt` and `bcy <-> cxy`, but `abc` has no
one-swap neighbour in the S-only family, and `xyt` has no one-swap neighbour
in the Q-only family.  Hence the bipartite graph joining opposite surpluses
by a single principal pivot has no perfect matching.

This is a realizable, smallest-control obstruction: even a fully
state-dependent rule cannot prove graded OP by assigning **one** entering and
one leaving coordinate to every surplus set.  A valid Coxeter proof must
allow multi-pivot characteristics or packet/telescoping cancellation.  The
D4 map (3.1) supplies exactly such a multi-pivot packet.

## 6. Campaign consequence

The full AR-matrix principal-cone equinumeration remains open.  The next
credible formulation is not a pointwise cone map but a flow on the graph of
principal bases: ordinary states use characteristic pivots, while saturated
branch states discharge a whole packet as in `S=[r]`.  Any proposed global
flow must reproduce both the A3 isolated multi-pivot pair `abc <-> xyt` and
the D4 `2^3` packet above before being tested on cyclic controls.

## Proposed ledger changes

None.  If recorded later, the alternating-star slice lemma is
`proved/agent`; the one-pivot obstruction is a proved realizable obstruction.
Neither is a full-profile theorem or a proof of OP.
