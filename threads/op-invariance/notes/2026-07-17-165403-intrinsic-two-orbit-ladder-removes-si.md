Date: 2026-07-17T16:54:03+09:00
Agent: codex
Type: proof
Campaign: representation-directed-green-duality
Strand: intrinsic translation-quiver structure
Related strands: Coxeter/mesh injectivity, killed-green-duality

# Intrinsic two-orbit ladders remove the global `Z Delta` embedding import

## Outcome

The pairwise interval geometry used by the split-word theorem and by the
row-transport proofs is intrinsic to a finite acyclic translation quiver; it
does not require a simultaneous embedding into a repetition quiver.

More precisely, let `Gamma` be a finite acyclic translation quiver without
multiple arrows, and assume that every nonprojective mesh has nonzero middle.
Then:

1. every `tau`-orbit is totally ordered by the path order;
2. any two `tau`-orbits joined by an arrow form one forced alternating ladder,
   with only a possible constant run at either end;
3. there is no arrow within one `tau`-orbit and no second arrow-pairing orbit
   between two fixed `tau`-orbits;
4. consequently the orbit graph is simple, equal or adjacent orbit labels are
   path-comparable, and the missing-middle and interval-alternation properties
   previously imported from `[SI]` hold intrinsically.

For a representation-directed algebra over an algebraically closed field,
these hypotheses are automatic: its Auslander--Reiten quiver is finite and
acyclic, almost-split middles at nonprojectives are nonzero, and a
representation-finite algebra has no multiple Auslander--Reiten arrows (ASS,
*Elements I*, Proposition IV.4.9). Thus the global `[SI]`/cycle-holonomy gap is
not needed in the graded-OP proof chain.

## 1. The two-orbit ladder

Write two finite `tau`-orbits as

```text
X=(x_0,...,x_r),   Y=(y_0,...,y_s),
tau x_i=x_(i-1),   tau y_j=y_(j-1).
```

First, `x_i < x_(i+1)` in the path order: the nonzero mesh ending at
`x_(i+1)` contains a path

```text
x_i -> m -> x_(i+1).
```

The same holds in `Y`.

Suppose, after interchanging `X,Y` if necessary, that there is an arrow
`x_a -> y_b`, and put `c=b-a`. Translation incidence forces, whenever the
displayed endpoints exist,

```text
x_(a+n) -> y_(b+n) -> x_(a+n+1).                       (1.1)
```

Indeed, pairing the arrow into a nonprojective `y_(b+n)` gives
`y_(b+n-1) -> x_(a+n)`, while the inverse pairing at the mesh ending in
`x_(a+n+1)` gives `y_(b+n) -> x_(a+n+1)`; iteration in both directions
gives (1.1).

Define integer heights

```text
h(x_i)=2i,                 h(y_j)=2(j-c)+1.             (1.2)
```

The arrows (1.1) join consecutive available vertices in this height order.
When a vertex of the other orbit is absent at an end, consecutive available
vertices belong to one orbit and are joined by the within-orbit paths above.
It follows that `X union Y` is a chain in the path order, in exactly the order
given by `h`. Its binary label word alternates wherever both intervals are
present; only the initial and terminal runs can have length greater than one.

## 2. Uniqueness of the ladder and absence of orbit loops

Consider any other arrow `x_i -> y_j`. Acyclicity requires it to point forward
in the already established height/path order.

If `j>0`, translation incidence also gives `y_(j-1) -> x_i`. Hence

```text
h(y_(j-1)) < h(x_i) < h(y_j),
```

and (1.2) forces `j=i+c`. Thus this arrow is already in (1.1).

If `j=0` and `i<r`, the paired arrow at the mesh ending in `x_(i+1)` is
`y_0 -> x_(i+1)`. The inequalities

```text
h(x_i) < h(y_0) < h(x_(i+1))
```

again force `0=i+c`. The only unpaired boundary possibility is an arrow from
the injective end of one orbit to the projective end of the other. If such an
arrow points forward in the height order, all vertices of the source orbit
precede all vertices of the target orbit. Then it is the unique cross-edge
joining the two chains, hence is already the terminal member of (1.1), not a
second ladder. The opposite arrow orientation is symmetric.

An arrow `x_i -> x_j` within one `tau`-orbit is also impossible. The orbit
chain gives `i<j`. If `j>0`, its paired arrow `x_(j-1) -> x_i` gives
`j-1<i`, incompatible with the integer inequalities `j-1<i<j`; if `j=0`,
the arrow already contradicts the orbit-chain order. Thus the orbit graph has
no loops. The preceding uniqueness proves that it has no parallel arrow
orbits. (The assumption of no literal multiple arrows rules out repeated
copies of the same ladder arrow.)

## 3. Exact intrinsic substitutes for `[SI]`

The height description gives all of the local facts used downstream.

### Mesh window and missing side

Between consecutive vertices `x_i,x_(i+1)`, the only possible `Y`-vertex in
the merged chain has height `2i+1`, namely `y_(i+c)`. If it exists, (1.1)
is exactly the mesh pair

```text
x_i -> y_(i+c) -> x_(i+1).
```

If it does not exist, the interval of `Y` lies wholly on one side of this
mesh window. Thus every predecessor of a vertex is the last occurrence of
its orbit in the path order, and a missing adjacent-orbit predecessor means
that the entire adjacent orbit lies before or after the window. These are
exactly the facts used in the row-transport invariant and the no-mask-before-
cancellation lemma.

### Reading-order invariance

Vertices with equal or adjacent orbit labels are path-comparable. Hence two
incomparable vertices have distinct nonadjacent labels, so swapping adjacent
incomparable vertices in a linear extension swaps commuting Coxeter
generators. The spelled element, reducedness, and greedy left/right positions
are independent of the chosen linear extension.

### Split components

After selecting vertices, split each old `tau`-orbit into maximal selected
index intervals. Two selected components in adjacent old orbits are intervals
inside the single merged ladder. If no inherited arrow joins them, their
occurrence ranges are separated; if an inherited arrow joins them, their
binary projection alternates on the overlap and has only possible initial and
terminal constant runs. Therefore the separated-edge step in the split-word
reducedness theorem and the interval-alternating hypothesis of the mesh-
positivity theorem hold without a global `Z Delta` model.

## 4. Consequence for the remaining OP chain

The former uses of `[SI]` in G2--G4 were precisely:

- adjacent/equal-letter comparability and mesh windows;
- identifying mesh predecessors with the last orbit occurrences;
- showing that a missing neighbor at a mesh lies wholly on one side;
- separating nonadjacent selected split components.

Section 3 supplies each item intrinsically. No argument uses a simultaneous
choice of orbit offsets around an orbit-graph cycle. Hence the unresolved
global holonomy statement in the G5 deliverable is unnecessary.

Combining this lemma with the proved split-orbit theorem and the proved
coefficientwise interval-word mesh theorem makes graded `gamma1`
unconditional for representation-directed algebras over an algebraically
closed field. The already proved G4.5/G4.6 event arguments and the immediate
G4.7 first-row consequence of `gamma1` then have the same unconditional
scope.

## Proposed ledger changes

- Record the intrinsic two-orbit ladder theorem as `proved/agent`.
- Remove `[SI]` and its sectionless holonomy lemma from the remaining
  representation-directed OP dependency list; replace them by the intrinsic
  finite-acyclic translation-quiver lemma above.
- Record that simplicity of the orbit graph is a consequence, rather than an
  extra assumption, in the algebraically closed representation-directed
  scope.
