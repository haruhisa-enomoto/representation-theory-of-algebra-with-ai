Date: 2026-07-12 08:40 JST
Agent: codex
Type: handoff

# Adjacent crossings force a repeated `A3/A2` boundary

## Outcome

The maximal-string transfer and the two-axis crossing identity do **not** yet
assemble to graded OP for gentle tree algebras.  The first obstruction occurs
for two adjacent crossings in an underlying tree.  Four new maximal `A4`
strings run across the common arrow.  Their row and column overlaps are full
`A3` string systems, and those four `A3` boundaries meet again in the same
`A2` shared-arrow triple.  Thus this is a repeated boundary, not a composition
of two isolated crossing scalars.

Concretely, eliminating the first crossing by the `(Z,K)` recurrence sums an
optional incoming-thread choice before the second crossing is known.  A new
direct-sum Horn rule at the second crossing conditions on that exact choice.
The continuation therefore needs marked `A3` data (already the membership of
one length-two string), not only the universal one-axis response used in the
two-axis identity.

Exact computations on the minimal specimen and on a non-self-opposite
one-leaf extension find full graded Q/S agreement, so this is not an OP
counterexample.  In the asymmetric extension a factor `[3]_q` migrates from a
two-element Q component into a 27-element S component, but an exhaustive test
shows that this is not a literal product with a three-chain.

## 1. The minimal adjacent-crossing gentle tree

Let `B` have arrows

```text
1 --a--> v <--b-- 2,       v --c--> 3,       v --e--> w,
4 --f--> w,                w --g--> 5,       w --h--> 6,
```

and relations

```text
ae=0,       bc=0,       eh=0,       fg=0.             (1.1)
```

Thus the live direct continuations are `ac`, `be`, `eg`, and `fh`.
The presentation is gentle.  Its underlying undirected quiver is a tree, so a
reduced string cannot close; hence there is no band and `B` is
representation-finite.

Besides the four maximal `A3` strings

```text
ac,       a^{-1}b,       fh,       gh^{-1},            (1.2)
```

there are four maximal `A4` strings through the shared arrow `e`:

```text
T_00 = beg,              T_01 = be f^{-1},
T_10 = c^{-1}eg,         T_11 = c^{-1}e f^{-1}.        (1.3)
```

The overlap diagram of (1.3) is a square.  The two strings in each row share
the full left `A3` substring `be` or `c^{-1}e`; the two in each column share
the full right `A3` substring `eg` or `ef^{-1}`.  Diagonal pairs share the
`A2` substring `e`, and all four copies of the boundary identify the same
three modules

```text
S_v,       M(e),       S_w.                              (1.4)
```

The exact maximal-string inverse-limit theorem remains valid.  What fails is
the proposed scalar elimination order: the four `A4` local systems cannot be
replaced by two already-contracted isolated crossing values.

## 2. The missing marked channel

Put

```text
X=M(be),       Y=M(c^{-1}e),       U=M(eg),       F=M(f),
W_ij=M(T_ij).                                             (2.1)
```

The following quotient Horn implications are immediate from the thin string
representations:

```text
W_00 -> X,

{X,F} -> W_01,       W_01 -> M(b), S_4,

W_10 -> Y,U,

{Y,F} -> W_11,       W_11 -> M(c), S_4.                 (2.2)
```

For example, the two natural inclusions of `X` and `F` into `W_01` have
images whose sum is all of `W_01`; hence `X direct-sum F -> W_01` is an
epimorphism.  This is exactly the direct-sum peak-cover rule which may not be
replaced by a single-source quotient test.  The displayed quotients follow by
deleting the appropriate successor-closed subrepresentations.  The rules for
`W_11` are identical with `X,M(b)` replaced by `Y,M(c)`.

There are two quotient-closed states on the left hereditary `A3` thread `be`,

```text
C_0 = empty,
C_1 = {S_2, M(b), X},                                    (2.3)
```

which have the same restriction—namely the empty state—on the shared `A2`
triple (1.4).  If `F` is present on the right, (2.2) forces `W_01` over
`C_1` but not over `C_0`.  Thus even the complete six-state pattern on the
central arrow does not determine the continuation; the membership bit of the
length-two boundary string `X` is already necessary.

This identifies the precise failure of the two-axis recurrence.  In the
isolated crossing proof, optional incoming-thread choices are summed into the
axis factor `t=1+q`, while `K` marks only the specified projection statistic
`f_m(P_1(C))`.  The two terms differing by the optional choice of `X` have
already been combined when the arm is replaced by its universal `(Z,K)`
response.  Rule `{X,F}->W_01` weights those terms differently after the next
crossing is attached.  One must retain at least the separate `X` and `Y`
characters and the forbidden-cover channels `X and F`, `Y and F`; equivalently,
one may retain the full marked `A3` boundary state.

This passes the hereditary `A3` fork audit for the same reason as the exact
sink kernel: deletion forbids a two-arm cover, while contraction forces proper
quotients.  It also realizes, inside a loop-free gentle tree, the boundary
character loss previously seen in bowtie-style scalar attachment tests.  The
new feature is the repeated `A3/A2` overlap (1.3)--(1.4), so self-opposite
symmetry of one isolated crossing cannot be used as a gluing argument.

## 3. Exact computational audit

The paired fixed computation is:

- `experiments/gentle-op/adjacent_crossing_tree_probe.py`;
- `data/gentle-op/adjacent_crossing_tree_probe.json`;
- `results/gentle-op/adjacent_crossing_tree_probe.md`.

Exact command:

```text
bash tools/uv-run python experiments/gentle-op/adjacent_crossing_tree_probe.py
```

It works over `GF(2)` with right modules.  Q closure uses all Hom images and S
closure uses independent joint kernels, so both computations include direct
sums.  The string/no-band certificate gives exactly `27` indecomposables for
`B`.  Both profiles are

```text
[1,8,35,113,298,671,1325,2336,3723,5412,7224,8900,10159,10773,
 10632,9774,8369,6667,4930,3371,2119,1214,626,285,111,35,8,1],
```

with `99,120` closed sets.  The Q and S Horn-component sizes are both
`[1,1,1,4,20]`.

Now add a single arrow `i:3->7`, with no new relation.  This breaks the
visible self-opposite symmetry while preserving gentleness and the tree
condition.  There are `34` indecomposables and `865,440` closed sets on each
side; the full common profile and presentation are in the paired artifacts.
The Horn components are

```text
Q: 1,1,1,2,4,25,          S: 1,1,1,4,27.             (3.1)
```

The four-element components have common profile `[1,1,2,1,1]`; the
two-element Q component has `[3]_q`.  If `P_25^Q,P_27^S` are the large
component profiles, then coefficientwise

```text
P_27^S(q) = [3]_q P_25^Q(q).                           (3.2)
```

Equation (3.2) is not a product decomposition of closure systems.  The script
enumerates all `18,030` closed sets in the S component and tests every ordered
pair of its 27 ground elements.  No pair has the three constant fibers
`empty,{x},{x,y}` over the projected 25-element core.  Thus no literal unary
two-element chain splits off; the compensation is genuinely aggregate.

These are verified computations in their exact finite-field scopes, not a
gentle-tree theorem and not a census extrapolation.

## 4. Consequence for the named-class target

The two proved ingredients give an exact framework but not an induction for
all representation-finite gentle tree algebras.  A valid next step is a
two-ended marked hereditary-line identity: retain the quotient-closed state
on overlapping `A3` end segments (with their common `A2` restriction) until
all strings spanning the next crossing have been inserted.  Only then may one
seek a reversal-invariant contraction.  Replacing this marked response by the
isolated `(Z,K)` scalar before attachment is invalid by (2.2)--(2.3).

No OP or weak-OP counterexample was found.

## Proposed ledger changes

- Add a precise route obstruction: two adjacent crossings create four `A4`
  maximal strings with row/column `A3` overlaps and a repeated common `A2`;
  the isolated two-axis `(Z,K)` state loses the length-two boundary characters
  used by the cross-cell Horn rules (2.2).
- Record the exact `GF(2)` computational checks for the 27-indec minimal tree
  and its 34-indec asymmetric leaf extension, explicitly as bounded
  verification rather than a class theorem.
- Record the aggregate component migration (3.2) and the exhaustive negative
  test showing it is not a literal three-chain product.
- Refine the frontier to a two-ended marked hereditary-line response; do not
  claim that the present two lemmas alone prove gentle-tree OP.
