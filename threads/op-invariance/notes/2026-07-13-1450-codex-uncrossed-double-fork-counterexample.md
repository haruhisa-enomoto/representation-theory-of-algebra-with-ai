Date: 2026-07-13 14:50 JST
Agent: codex
Type: counterexample

# The locally uncrossed double fork refutes the nerve formula: source-overlap geometry and the first `K_{2,2}` packet

## 0. Outcome

The local definition of **uncrossed** in ledger row 24 is not strong enough
for the nerve formula.  The six-vertex gentle tree

```text
b:2 -> v,       c:v -> 3,       e:v -> w,
f:4 -> w,       g:w -> 5,

bc=0,           fg=0                                           (0.1)
```

has no vertex carrying two disjoint nonzero length-two flows: both branching
vertices are trivalent.  Nevertheless its four maximal strings form a
`K_{2,2}` overlap packet, and exact computation gives

```text
R_Q(A;q)
 = (1,6,20,49,99,172,262,355,432,475,473,427,349,257,
      169,98,49,20,6,1),                                      (0.2)

R_Q(A;q)-R_nerve(q)=-q^8[2]_q[3]_q[5]_q.                     (0.3)
```

In particular

```text
R_Q(A;1)=3720,                  R_nerve(1)=3750.              (0.4)
```

Thus row 24's current locally defined uncrossed nerve conjecture is
**refuted**, already for a representation-finite gentle algebra on a tree.
This is not a counterexample to OP.  In fact `A isomorphic to A^op`, and the
independent exact control gives

```text
R_Q(A;q)=R_S(A;q)=R_Q(A^op;q).                                (0.5)
```

The same profile is nonpalindromic: its coefficients at `q^4` and `q^15`
are respectively `99` and `98`.  Hence the empirical statement in ledger
row 28(ii), “palindromic iff uncrossed,” is also refuted under that same
local meaning of uncrossed.  This says nothing against row 28(i)'s empirical
palindromic/cyclotomic equivalence.

The geometry is nevertheless highly structured.  For a locally uncrossed
**gentle** tree, every maximal line has at most two maximal residual overlap
segments, one at each end.  They are disjoint exactly when its branch-stem
word has no inward-facing `RL` pair.  The double fork is the first possible
`RL` packet: the two terminal overlaps meet, their four recombinations make
a valued-nerve `C_4`, and the disjoint two-ended source peel no longer
applies.

## 1. Local switch geometry for gentle trees

Let `A=kQ/I` be a gentle algebra whose underlying unoriented graph is a
tree, and assume the current local uncrossed condition: no vertex has two
disjoint nonzero directed length-two flows.

At a trivalent vertex the arrows have type `2-in/1-out` or `1-in/2-out`.
The gentle axioms force exactly one of the two mixed directed turns to be
zero and the other to be nonzero.  The two same-sense arrows always form a
string turn.  Consequently the compatibility graph on the three incident
edges is a path `P_3`.  Denote its middle edge by

```text
sigma(v).                                                     (1.1)
```

Thus `sigma(v)` is the unique incident edge compatible with both other
edges; the other two form the local dead turn.

A degree-four gentle vertex has two incoming and two outgoing arrows.  The
gentle axioms force two disjoint nonzero mixed continuations, so it is
crossed in the local sense.  Hence a locally uncrossed gentle tree is
subcubic, and every trivalent vertex is exactly the switch `(1.1)`.

Let `U` be a maximal string line, oriented from endpoint `p` to endpoint
`q`.  At every internal trivalent vertex `v` of `U`, the two edges used by
`U` are compatible, so one of them is `sigma(v)`.  Mark `v` by

```text
L  if sigma(v) points along U toward p,
R  if sigma(v) points along U toward q.                       (1.2)
```

The unused third edge is compatible only with the marked direction.

## 2. Source-line overlap lemma

> **Lemma 2.1 (two terminal dominators).**  In the setting of Section 1,
> let `M(U)` be the family of interval modules on `U`, and let the residual
> system be the union of the other maximal-string interval families.  There
> are at most two terminal subpaths
>
> ```text
> H_L=[p,l],                  H_R=[r,q]                        (2.1)
> ```
>
> such that
>
> ```text
> M(U) intersection union_(V != U) M(V)
>    = M(H_L) union M(H_R).                                  (2.2)
> ```
>
> When nonempty, `H_L` and `H_R` are themselves literal intersections of
> `U` with residual maximal strings.  Moreover, away from endpoint-only
> dead contacts, `H_L` and `H_R` are disjoint if and only if the word of
> marks along `U` avoids an `R` occurring before an `L`, equivalently it has
> the form
>
> ```text
> L...L R...R.                                                (2.3)
> ```

### Proof

Take `l` to be the rightmost `L`-marked vertex and `r` the leftmost
`R`-marked vertex, omitting the corresponding segment if that mark type is
absent.  If another maximal string meets `U` only at an endpoint through a
dead degree-two turn, include that endpoint singleton in the corresponding
terminal segment.

For another maximal string `V`, the intersection `V intersection U` is a
connected path because the underlying graph is a tree.  Suppose its left
boundary `x` is internal to `U`.  Then `V` leaves `U` through the unused
edge at `x` and follows `U` to the right inside the intersection.  The local
switch rule forces `sigma(x)` to point right, so `x` is `R`-marked.  Hence
the intersection lies in the suffix beginning at `r`.  Dually, an internal
right boundary is `L`-marked, and the intersection lies in the prefix ending
at `l`.  An intersection with both boundaries internal is therefore
contained in both terminal dominators.  A singleton intersection internal
to `U` cannot occur at a gentle trivalent switch: there is only one unused
edge, and a maximal string cannot end there.

Conversely, at an `L`-marked vertex the unused edge can be followed into
the vertex and then along `U` all the way to `p`.  Extend the other end
maximally in its off-`U` component.  The resulting maximal string intersects
`U` in exactly that prefix; a tree prevents re-entry.  The same construction
at an `R` mark gives the suffix.  It also realizes the endpoint singleton
when there is a dead degree-two contact.  This proves `(2.2)`.

Finally, the prefix and suffix meet precisely when some `R` mark lies to the
left of some `L` mark.  This is exactly failure of `(2.3)`.  QED.

The lemma answers the purely geometric source question positively for
gentle trees: indeed every maximal line has at most two terminal dominators.
It does **not** say that every line is peelable.  The disjoint two-ended peel
requires `(2.3)`; meeting dominators retain a correlated square state.

### Special-biserial caveat

The gentle hypothesis in Lemma 2.1 is essential.  For a special-biserial
algebra, take the radical-square-zero four-arm star

```text
1 -> v <- 2,                   v -> 3, v -> 4,
all four length-two paths zero.                              (2.4)
```

It is locally uncrossed, but its incoming valley line and outgoing peak line
meet only in the internal vertex `v`.  Neither line has a terminal overlap.
Thus literal terminal-dominator geometry already fails in the broader
special-biserial scope unless internal vertex-contact atoms are separately
allowed.

## 3. Inward-facing stems force a `K_{2,2}` rectangle

Suppose `U` has an `R`-marked switch `x` to the left of an `L`-marked switch
`y`.  The common segment `K=U[x,y]` is entered at `x` from either the `U`
twig or the unused twig and is left at `y` through either corresponding
twig.  All four choices are admissible.  Extending them maximally gives four
strings

```text
W_ij=L_i union K union R_j,             i,j in {0,1}.          (3.1)
```

The two choices at each switch are mutually incompatible, while each is
compatible with the stem into `K`.  Hence `(3.1)` is a genuine recombination
rectangle.  Conversely, every such double-fork rectangle displays an `RL`
pair on each of its four spanning strings.

For the minimal instance `(0.1)`, the common segment is the arrow `e` and
the four lines are

```text
W_00=2-v-w-5   (RRR),          W_01=2-v-w-4   (RRL),
W_10=3-v-w-5   (LRR),          W_11=3-v-w-4   (LRL).           (3.2)
```

These are all maximal strings.  Every string is a subpath of one of them,
there is no band because the graph is a tree, and inclusion-exclusion gives
`19` distinct indecomposables.

Write

```text
H=e,
A_i=L_i union H,              B_j=H union R_j.                 (3.3)
```

Then the valued overlap nerve is

```text
W_i0 intersection W_i1=A_i,
W_0j intersection W_1j=B_j,
W_00 intersection W_11=W_01 intersection W_10=H,
every intersection of at least three W_ij is H.               (3.4)
```

The four proper pair-overlaps require the four edges of a `C_4` in any
running-intersection graph: `A_0,A_1` require the two row edges, while
`B_0,B_1` require the two column edges.  A tree on four line nodes has only
three edges.  Therefore the maximal-line cover is not a join tree (not
alpha-acyclic), despite local uncrossedness.

This also shows why no choice of source line repairs the problem.  For
`W_00`, the two maximal terminal overlaps are `A_0` and `B_0`, meeting in
`H`; the same statement holds at every corner.  The diagonal line supplies
their common core, so deleting one line does not produce a disjoint
two-ended interface.

## 4. The nerve prediction and its exact failure

The valued inclusion-exclusion formula for `(3.4)` is

```text
R_nerve(q)
 = product_(i,j) P(W_ij) P(H)
   / (P(A_0)P(A_1)P(B_0)P(B_1)),                            (4.1)

P(X)=[|X|+1]!_q.
```

For the unit-arm double fork, all `W_ij` are `A_4` lines, all `A_i,B_j`
are `A_3` lines, and `H` is an `A_2` line.  Hence

```text
R_nerve(q)
 =[5]!_q^4[3]!_q/[4]!_q^4
 =[3]!_q[5]_q^4.                                           (4.2)
```

Its profile is

```text
(1,6,20,49,99,172,262,355,433,478,478,433,355,262,
 172,99,49,20,6,1),                                        (4.3)
```

of total `3750`.  Subtracting `(4.3)` from the exact profile `(0.2)` gives
precisely `(0.3)`, coefficient by coefficient.

The failure means that this maximal-line rectangle is **not** a concrete
trace-orthogonal rectangle extension in the strong sense of
`2026-07-13-1326-codex-general-rectangle-rejective-transfer-theorem.md`.
It has the visible `2 x 2` overlap shape, but the coordinate-compatible
residual prefix product required there is absent.  Removing one line is not
an ideal-quotient rejection step, and the two meeting terminal fibers remain
correlated.  Thus the double fork is the first genuine correlated square
target, not the previously missing realization of the Gaussian rectangle
multiplier.

## 5. Exact certificate and direct-sum audit

The preserved certificate triplet is

```text
experiments/op-invariance/uncrossed_double_fork_nerve_counterexample.py
data/op-invariance/uncrossed_double_fork_nerve_counterexample.json
results/op-invariance/uncrossed_double_fork_nerve_counterexample.md.       (5.1)
```

Run it with

```text
bash tools/uv-run python \
  experiments/op-invariance/uncrossed_double_fork_nerve_counterexample.py
```

It performs two independent exact computations.

1. Each line in `(3.2)` is enumerated by its type-`A_4` ORT system.  The
   four states are contracted only when their full `A_3` row/column
   restrictions agree; these restrictions already identify the repeated
   `A_2` state on `H`.  The `3720` compatible tuples give `3720` distinct
   unions and profile `(0.2)`.  Reversing all four orientation words gives
   the same profile.
2. The QPA/GF(2) pipeline computes the quotient trace Horn system, the
   independent submodule joint-kernel Horn system, and quotient closure for
   the literal opposite.  All three reproduce `(0.2)`.

The inverse-limit contraction includes quotients of arbitrary direct sums.
Indeed, for a compatible tuple of line-closed systems, expand a map between
string intervals in graph maps.  Each component image is an interval
quotient of its source, hence is selected on a maximal source line; the same
interval occurs on a maximal target line and is transferred there by overlap
agreement.  If the sum of these images covers the target, quotient closure
on that target line selects it.  This is the clean-tree direct-sum argument
of `2026-07-13-1420-codex-adjacent-crossing-joint-square-tensor.md`, now
applied to the pure four-cell square with no peripheral caps.

Finally, OP in this minimal control is formal, not an inference from the
calculation.  An isomorphism `A^op -> A` sends

```text
v -> w,  w -> v,  2 -> 5,  3 -> 4,  4 -> 3,  5 -> 2,          (5.2)
```

and exchanges the reversed relations with `fg=0` and `bc=0`.

## 6. Corrected frontier

The geometrically valid separation is now:

```text
one terminal overlap / nested same-end overlaps: proved peel mechanisms;
two disjoint terminal overlaps: the disjoint two-ended source peel;
meeting opposite-end overlaps: an inward-stem K2,2 correlated square.     (6.1)
```

The next finite target is therefore not another scalar nerve multiplier.
It is the full two-ended four-cell tensor for `(3.1)`, with the common core
retained until the final contraction, and then its behavior under total
reversal for arbitrary arm lengths and orientations.  The exact joint-square
machinery in the 14:20 note is the correct state space; the factorial nerve
formula has now been ruled out at its smallest pure instance.

The six-vertex algebra is vertex-minimal **within the double-fork shape**:
two distinct trivalent switches joined by a nonempty path require four
external endpoints and the two switches.  I did not perform an exhaustive
search claiming that it is the smallest counterexample among every possible
presentation covered by the old row-24 wording.

## Proposed ledger changes

- Change row 24's current locally defined uncrossed nerve formula from
  `open; verified-computationally` to `refuted`, citing this note and the
  certificate triplet.  Preserve the proved two-walk, terminal-chain,
  nested-fan, and disjoint-source subclasses separately.
- Change row 28(ii), “palindromic iff uncrossed,” to `refuted` under the
  same local definition.  Do not alter the distinct empirical
  palindromic/cyclotomic statement in row 28(i).
- Replace “local uncrossed implies forest-like nerve” by the precise gentle
  source-line lemma: two terminal dominators always exist, but they are
  disjoint exactly for an `RL`-free branch-stem word.  Meeting dominators
  create a `K_{2,2}` valued-nerve cycle and require a joint-square transfer.
