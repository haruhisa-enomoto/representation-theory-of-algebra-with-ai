Date: 2026-07-17T16:07:43+09:00
Agent: codex
Type: theory
Strand: Coxeter/mesh injectivity

# Split-orbit reduction and the interval-alternating frontier

## Scope and conventions

Let `Γ` be a finite acyclic full interval translation subquiver of a
simply-laced repetition quiver `ZΔ`.  Fix a linear extension of its arrow
order.  Let `D` be a subset of vertices, and suppose that the orbit word read
on `D` is Coxeter-reduced in `W(Δ)`.

For a word `Q=(i_1,...,i_m)` in the vertices of a simply-laced graph, its
**local word-mesh matrix** is the upper unitriangular matrix `K(Q)` defined
column by column as follows.  At an occurrence `q` of `i`:

- put `+1` from the immediately preceding occurrence of `i`, if it exists;
- for every neighbor `j` of `i`, put `-1` from the last occurrence of `j`
  when that occurrence lies strictly after the preceding occurrence of `i`
  (with no lower bound when this is the first `i`);
- put `1` on the diagonal and zero elsewhere.

This is the occurrence-word form of `I - (irreducible arrows) + τ`.

## The split-orbit construction

Split every old `τ`-orbit at the vertices omitted from `D`.  Thus a new
component `C` is a maximal string of vertices in `D` joined by inherited
`τ`-steps.  Write `π(C)` for its old `Δ`-orbit.  Define a graph `Σ_D` whose
vertices are the components and in which `C--B` precisely when an inherited
arrow of `Γ` joins a selected vertex in `C` to a selected vertex in `B`.
Replace every selected vertex by its component label and read in the ambient
linear extension; call the resulting word `Q_D^split`.

### Theorem (proved/agent)

`Q_D^split` is Coxeter-reduced in `W(Σ_D)`, and

```text
K(Q_D^split) = K_DD.
```

Here `K_DD` is the principal mesh submatrix inherited from `Γ`.

### Proof of reducedness

First form the complete blow-up graph `Σ_hat`: it has the same component
vertices, and `C--B` whenever the old labels `π(C),π(B)` are adjacent in
`Δ`, whether or not the two selected component intervals actually meet.
The assignment

```text
s_C |-> s_{π(C)}
```

defines a Coxeter-group homomorphism `W(Σ_hat) -> W(Δ)`.  An edge relation
maps to the old braid relation.  A nonedge either joins two components with
the same old label, in which case the two images are equal, or maps to a pair
of commuting old generators.

Let `m=|D|`.  The image of the element spelled by `Q_D^split` is exactly the
old reduced `D`-word and therefore has length `m`.  Since generators map to
generators,

```text
m = length(image) <= length(preimage) <= m.
```

Hence `Q_D^split` is reduced in `W(Σ_hat)`.

It remains to delete the blow-up edges not present in `Σ_D`.  For two
adjacent old orbits, the corresponding two lines in `ZΔ` interleave.  Two
selected components are intervals in those lines.  If they have no inherited
selected arrow, their occurrence intervals are disjoint: every occurrence of
one component precedes every occurrence of the other.  (If the intervals met,
an interleaving consecutive cross-pair would be an inherited arrow; fullness
of `Γ` retains it.)

Use the following edge-deletion lemma one absent edge at a time.

**Separated-edge lemma.**  Let `G` be simply laced with an edge `a--b`, and
let `G'` be obtained by deleting this edge.  If `Q` is reduced in `W(G)` and
all occurrences of `a` precede all occurrences of `b` (or conversely), then
`Q` is reduced in `W(G')`.

Proof: assume the `a`'s precede the `b`'s and write `Q=uv`, where `u` has no
`b` and `v` has no `a`.  Prefix roots belonging to `u` are unchanged.  For a
letter `c` in `v`, put `x=v_{<c}(α_c)`.  Since `v` is a reduced suffix,
`x` is positive.  Also `x_a=0`, and the calculation of `x` is identical in
`G` and `G'`: no `a` is fired, and a `b`-reflection cannot see the changed
Cartan entry because the `a`-coordinate stays zero.  Now apply `u`.  In `G'`
the `b`-coordinate remains `x_b`, since `u` has no `b`.  If `x_b>0`, the
resulting real root cannot be negative and hence is positive.  If `x_b=0`,
the changed `a--b` Cartan entry is never sampled anywhere in the calculation,
so the result is literally the same positive root as in `G`.  Thus every
prefix root remains positive.  The reverse order is symmetric.

Deleting all nonactual blow-up edges proves reducedness in `Σ_D`.

### Proof of the matrix identity

Two consecutive occurrences of a split component are precisely two selected
vertices joined by an inherited `τ`-step: this gives the same `+1` entries in
`K(Q_D^split)` and `K_DD`.  For two adjacent components, the two-line
interleaving in `ZΔ` says that the last occurrence of `B` lies strictly after
the previous occurrence of `C` exactly when that occurrence of `B` has an
inherited arrow to the current occurrence of `C` (with the orientation read
from the linear extension).  These are exactly the `-1` entries in the two
matrices.  The diagonal entries agree, so the matrices coincide column by
column.

## Reducedness alone does not imply mesh positivity

The split theorem is not yet the desired injectivity theorem.  On the path
`1--0--2`, the word

```text
(1,0,2,0,1)
```

is Coxeter-reduced (length five), but its local word-mesh matrix and inverse
are

```text
K = [ 1 -1  0  0  1 ]      K^-1 = [ 1  1  1  0 -1 ]
    [ 0  1 -1  1  0 ]             [ 0  1  1  0  0 ]
    [ 0  0  1 -1  0 ]             [ 0  0  1  1  1 ]
    [ 0  0  0  1 -1 ]             [ 0  0  0  1  1 ]
    [ 0  0  0  0  1 ]             [ 0  0  0  0  1 ].
```

The binary `1/0` projection is `1,0,0,1`: the repeated `0`-run is internal.
Equivalently, the `τ`-pair of the two `1` occurrences has no actual two-arrow
mesh middle.  This word cannot arise from two component intervals in a
repetition quiver.  It is also a certificate that arbitrary reduced-word
categories (without the interval geometry) cannot identify this `K` with a
Cartan or Hilbert matrix.

A second obstruction rules out the literal fixed-root shortcut.  The
representation-directed algebra `k(1->2->3)/rad^2` has orbit word

```text
0,1,0,2,0,
```

where `0` is the simple orbit and `1,2` are the two projective-injective leaf
orbits.  Take only the occurrence `1` and the final `0`.  There is no inherited
arrow between them, so `K_DD=I` and the corresponding inverse entry is zero.
Ordinary reflection of `α_1` at the final `0` in the fixed path graph still
reads the stale `1`-coordinate and produces a `0`-coordinate equal to one.
Processing the omitted occurrences by setting their own coordinates to zero
does not reset the stale `1`-coordinate.  What is missing is an edge-death
operation after the last actual `1--0` mesh interaction.  Such a wall operation
is noninvertible and is not a Coxeter reflection.

Likewise, the split word need not be source- or sink-admissible for any fixed
orientation.  The full radical-square-zero Nakayama algebra on five simples
gives the affine-`D4` star word

```text
0,1,0,2,0,3,0,4,0.
```

After the initial `0,1,0`, the center has both incoming and outgoing arms, so
the displayed general recipe is not an ordinary BGP-admissible sequence.

## The remaining interval-alternating statement

For every edge `i--j` of `Σ_D`, the occurrences belonging to the two
components are intervals in two globally interleaving orbit lines.  Therefore
the binary projection of `Q_D^split` to `{i,j}` has the following property:
only its initial and terminal constant runs can have length greater than one;
every internal run has length one.  Call such a word **interval-alternating**.

The exact remaining combinatorial target is:

**Interval-alternating mesh conjecture.**  If `Q` is an interval-alternating
word in a simply-laced Coxeter graph, then

```text
Q is Coxeter-reduced  =>  K(Q)^-1 is entrywise nonnegative.
```

The graded strengthening replaces every arrow entry `-1` by `-t` and every
same-letter/translation entry `+1` by `+t^2`; it predicts that every
coefficient of every entry of `K(Q,t)^-1` is nonnegative.

Exploratory exhaustive scratch tests found no failure:

- all four connected simple graphs of rank three, all reduced
  interval-alternating words through length 12: 384 words;
- all 38 connected simple graphs of rank four, all reduced
  interval-alternating words through length 10: 134,696 words;
- both the ungraded and coefficientwise graded conclusions were tested.

A stronger equivalence also survived smaller exhaustive universes.  At rank
three through length eight, the only status pairs were 300
`(reduced, nonnegative)` and 16,044 `(nonreduced, has a negative entry)`.  At
rank four through length seven, the corresponding counts were 39,800 and
504,072.  These are exploratory scratch results rather than a durable
experiment certificate; the enumerator recursively generated every binary
run-valid word, checked Coxeter length by prefix roots, formed the local
upper-unitriangular mesh matrix, and inverted it exactly over the integers (and
over integer coefficient lists for the graded check).

Appending the final occurrence gives a sharp inductive form.  If `R` is the
preceding word, `G_R=K(R)^-1`, `p` is the preceding occurrence of the final
letter, and `A` is the set of active neighbor occurrences since `p`, the new
inverse column is

```text
h = sum_{a in A} column_a(G_R) - column_p(G_R),
```

with the second term absent at the first occurrence.  The conjecture says
that Coxeter length increase forces `h>=0` under the interval-run condition.
This is the wall-corrected simple-summand inequality; proving it would close
the mesh-injectivity/`γ1` gap after the split theorem.

## Structural and literature boundary

The split graph need not be Dynkin: the radical-square-zero Nakayama example
on five simples gives affine `D4`.  In the abstract full-interval scope it can
also contain a cycle: a single acyclic slice over a triangle has split graph a
triangle and reduced word `(0,1,2)`.  All current actual algebra controls gave
forests, but no theorem that representation-directed split graphs are always
forests has been established.

Etingof--Eu's partial preprojective theorem gives the Hilbert series
`(1-Ct+D_J t^2)^-1` when the nonempty set `J` removes entire vertex relations.
It is close in form but does not directly apply here: the graph in that theorem
is fixed in every degree, while the component-interval mesh has edge-by-edge
birth and death.  The `0,1,0,2,0` stale-coordinate example is the smallest
precise mismatch.  Similarly, reduced-word/Tor-vanishing results of
Buan--Iyama--Reiten--Scott do not by themselves identify the local mesh matrix
with a Cartan matrix, as the reduced negative example above demonstrates.

## Proposed ledger changes

- Add the split-orbit theorem as `proved/agent`: every reduced orbit subword
  becomes a reduced component word in the actual split graph, with local mesh
  matrix exactly `K_DD`.
- Record that arbitrary Coxeter reducedness is insufficient, with the explicit
  reduced word `(1,0,2,0,1)` on `1--0--2` and its negative inverse entry.
- Replace the unrestricted word-mesh positivity target by the strictly sharper
  interval-alternating mesh conjecture, including its graded version and the
  exploratory rank-three/rank-four test scope.
- Record the fixed-root/admissible-word shortcut as blocked by the actual
  `0,1,0,2,0` edge-death example; a proof needs a genuine wall correction.
