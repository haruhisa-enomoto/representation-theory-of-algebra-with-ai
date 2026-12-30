Date: 2026-07-16T07:01:20+09:00
Agent: codex
Type: proof
Campaign: representation-directed-op-algebraically-closed
Strand: realizable-first-contact
Related strands: Tits-roots, low-size-sieve, counterexample-search

# Graded OP for representation-directed algebras with twelve indecomposables

## Outcome

> **Theorem.** Let `k` be algebraically closed and let `A` be a basic
> representation-directed finite-dimensional `k`-algebra with exactly twelve
> isomorphism classes of indecomposable modules. Then
>
> ```text
> R_Q(A;q)=R_S(A;q).
> ```

Together with
`2026-07-16-065430-codex-eleven-indecomposable-representation-directed-op-theorem.md`,
this proves graded OP for every representation-directed algebra with at most
twelve indecomposables. Thus a representation-directed counterexample has at
least thirteen indecomposables.

The proof uses the notation and the three elementary restrictions established
there. For a connected algebra let `r` be the number of simples, `m` the number
of arrows in its ordinary quiver `Q`, and

```text
W(Q)=sum_v [ C(indeg(v),2)+C(outdeg(v),2) ].
```

The quiver is acyclic, simple, and triangle-free, and

```text
12=|ind A| >= r+m+W(Q).                                  (0.1)
```

Every undirected cycle contributes at least two to `W`. Every surviving
length-two path in a tree gives a further thin indecomposable, distinct by its
dimension vector from the simples, arrow modules, and same-handed wedges.

## 1. Six simples

Here `m>=5`. If `m>=6`, the graph contains a cycle, so (0.1) gives
`12>=6+6+2=14`, impossible. Thus `m=5`, the graph is a tree, and `W<=1`.

A tree with `W<=1` has maximum degree at most three, at most one vertex of
degree three, and no additional orientation defect at a degree-two vertex.
Consequently its underlying tree is one of `A_6`, `D_6`, or `E_6`. These are
Dynkin diagrams, so the established Dynkin-quotient theorem gives graded OP
for every admissible ideal.

## 2. Five simples

### The tree case

Suppose `m=4`. The tree is `A_5`, `D_5`, or the four-arm star `K_(1,4)`.
The first two are covered by the Dynkin-quotient theorem.

For the star, let `p` arms enter the center and `4-p` leave. Then

```text
W=C(p,2)+C(4-p,2).
```

The orientations with `p=0` or `4` have `W=6` and violate (0.1).

If `p=1` or `3`, then `W=3`, so the simple, arrow, and wedge modules already
account for all twelve indecomposables. Every composable length-two path must
therefore vanish; otherwise its thin path module would be a thirteenth
indecomposable. Hence `rad^2 A=0`, and graded OP follows from the
radical-square-zero theorem.

If `p=2`, then `W=2`. Of the four in-arm/out-arm length-two paths, at most one
can survive. If none survives, again `rad^2 A=0`. If exactly one survives,
permuting the two incoming arms and the two outgoing arms reduces the algebra
to

```text
a,b -> c -> d,e,
```

with `acd` the unique nonzero length-two path. The bijection of vertices

```text
a <-> d,     b <-> e,     c <-> c
```

identifies the bound quiver with its opposite: it preserves the unique
surviving composite and hence also the other three zero relations. Thus
`A ~= A^op`. Vector-space duality then gives a rank-preserving bijection
between quotient-closed and submodule-closed additive subcategories, proving
graded OP.

### The cyclic case

If `m=5`, (0.1) and the cycle lemma force `W=2`, and the simple, arrow, and
wedge modules already exhaust all twelve indecomposables. Therefore every
composable length-two path vanishes, so `rad^2 A=0` and graded OP follows.
This covers both possible triangle-free unicyclic graphs, the five-cycle and
a four-cycle with one pendant edge.

If `m>=6`, the cycle lemma gives

```text
|ind A| >= 5+6+2=13,
```

so no such case occurs.

## 3. Four or fewer simples

For `r=4`, a three-arrow connected quiver has underlying tree `A_4` or `D_4`,
so the Dynkin-quotient theorem applies. A simple triangle-free graph on four
vertices has at most four edges. With four edges it is the four-cycle.

The alternating acyclic orientation of the four-cycle has `W=4`, so its
simple, arrow, and wedge modules account for twelve dimension vectors. It has
no composable length-two path and hence no nonzero admissible ideal; it is the
representation-infinite hereditary affine algebra, contrary to the
hypothesis.

Every remaining acyclic orientation has one source, one sink, and `W=2`.
If source and sink are opposite, the admissible ideals in the two-dimensional
space of parallel length-two paths give exactly the cases already classified:

- killing both paths gives ten nonnegative Tits `1`-roots;
- killing exactly one path produces two nonisomorphic sincere indecomposables
  with the same dimension vector; and
- a relation using both paths gives the commutative diamond, which has eleven
  indecomposables.

If source and sink are adjacent, the relation classification from the
eleven-indecomposable theorem is independent of the value of `|ind A|`: no
relation is representation-infinite; a minimal length-three relation makes
the direct-arrow module have Tits value two; one killed length-two subpath
produces duplicate sincere dimension vectors; and two killed length-two
subpaths make a wedge module have Tits value two. Thus no four-cycle has
twelve indecomposables.

For `r<=3`, the connected triangle-free graph is a Dynkin path, so the
Dynkin-quotient theorem applies (and in fact these algebras have fewer than
twelve indecomposables).

## 4. Disconnected algebras

If `A=A_1 x ... x A_c` is disconnected, the indecomposable counts add and
both closure polynomials multiply over the components. When the total is
twelve and `c>1`, every component has at most eleven indecomposables. The
previous theorem gives graded OP componentwise, hence for `A`.

This completes the proof.

## 5. Adversarial checklist

- The dimension-vector injectivity and Tits-form contradictions are used only
  over an algebraically closed field and for representation-directed
  algebras.
- The only counted modules are explicit simples, arrow modules, same-handed
  wedges, and thin surviving paths; arbitrary synthetic AR quivers are not
  used.
- The balanced-star self-opposite map preserves the bound-quiver ideal, not
  merely the underlying graph.
- The cyclic equality case forces every length-two path to be zero before the
  radical-square-zero theorem is invoked.
- The result is a low-size theorem, not an induction step for arbitrary
  numbers of indecomposables.

## Proposed ledger changes

1. Add at `proved/agent`: every representation-directed algebra over an
   algebraically closed field with `|ind A|<=12` satisfies graded OP.
2. Raise the representation-directed first-counterexample floor from `n>=12`
   to `n>=13`, while retaining the earlier decomposable-AR-middle obstruction.
3. Record the exact new exceptional shape in the proof: the balanced
   four-arm star with one surviving composite is self-opposite.
4. Keep all `n>=13` cases open; the first asymmetric star orientation appears
   there and is the next realizable candidate to test.
