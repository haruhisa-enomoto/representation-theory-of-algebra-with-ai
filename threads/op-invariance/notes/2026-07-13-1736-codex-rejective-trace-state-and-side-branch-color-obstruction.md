Date: 2026-07-13 17:36 JST
Agent: codex
Type: handoff

# Rejective trace states and the first forked side-branch operator

## 0. Outcome

Iyama's right-rejective counit gives an exact categorical finite-state
formalism for quotient-closed subcategories: the state is the tuple of trace
submodules on the targets exposed by the next deletion.  This both explains
why the committed one-/two-tail calculation collapses to three states and
pinpoints why the same collapse fails when the new branch first meets a fork.

For the minimal double fork, lengthening the incoming `4`-arm by one source
has a provisional exact one-step transfer with 14 states.  There are 13
different lift polynomials, but one polynomial supports two genuinely
different transition rows.  The missing datum is the arm color

```text
A: M_(2v) is present,       B: M_(3v) is present.         (0.1)
```

It is not an Iyama `eta` endpoint defect: all 192 categories in the split
pass the tested strictness/positivity/endpoint checks.  The fork remembers
*which arm* supplies the trace, even when the scalar rank polynomial is the
same.

Reversing the double fork sends the two colors to

```text
A -> D: M_(w5),             B -> C: M_(4w).              (0.2)
```

But the reversal is an anti-isomorphism, and vector-space duality sends
factor-closed subcategories to submodule-closed subcategories.  Consequently
the quotient-closed transfer on the reversed sink arm is not the transpose
partner of the source-arm transfer.  Direct enumeration gives 13 source
fiber types and 19 target fiber types on that reversed quotient-closed step,
so a 14-by-14 weighted-transpose identity fails before weights are considered.

The 14-state computation below is an exploratory exact enumeration, not yet
a permanent computation artifact.  It should be promoted to an experiment
before being used as a ledger claim.  The trace-state lemma and the explicit
two-color witness are self-contained.

## 1. The right-rejective trace-state lemma

Let `A` be representation finite and let `C` be an additive subcategory of
`mod A`.  For a target `T`, put

```text
t_C(T) := sum_{X in C, f:X->T} im(f).                    (1.1)
```

Iyama defines right rejectivity by a monic right approximation/counit
(`CHAIN.tex`, lines 519--525), proves that factor-closed subcategories are
exactly the right rejective subcategories of `mod A` (lines 534--538), and in
the proof identifies the counit image with exactly the sum in (1.1).  Thus
`t_C(T) -> T` is the right-rejective counit when `C` is factor closed.

Here is the finite-state consequence needed for the OP computations.

**Trace-state lemma.**  Suppose `C` is factor closed and `E` is a finite set
of candidate indecomposables.  Then

```text
t_add(C union E)(T) = t_C(T) + sum_{N in E} t_N(T).       (1.2)
```

Moreover, `add(C union E)` is factor closed if and only if, for every
indecomposable target `T`,

```text
t_add(C union E)(T) = T   implies   T belongs to C union E. (1.3)
```

Consequently, if all traces created by the candidates are supported on a
finite frontier `F`, the tuple

```text
sigma(C) = (t_C(T))_(T in F)                              (1.4)
```

is an exact transfer state.  For two frontier states `sigma,tau`, the entry

```text
M_(sigma,tau)(q)
 = sum_{legal E taking sigma to tau} q^|E|               (1.5)
```

defines a finite `q`-weighted side-branch operator.

**Proof.**  Equation (1.2) is the definition of trace.  If the enlarged
subcategory is factor closed, (1.3) is immediate.  Conversely, let a direct
sum of selected objects surject onto a module `Y`.  Projection onto each
indecomposable summand `T` of `Y` shows that the selected sources have full
trace in `T`; (1.3) puts every such `T` in the enlarged subcategory.  Hence
`Y` is selected.  On a finite frontier, (1.2) determines every new trace from
(1.4) and the fixed individual traces of the candidates.  Notice that this
argument tests sums of images of arbitrary direct sums, not merely individual
epimorphisms.  QED.

This also supplies the categorical reading of Iyama's cancellation functor:
the radical trace functor and successive right cancellations are described in
`CHAIN.tex`, lines 771--821.  The state (1.4) is the counit data that must
survive such a cancellation.

## 2. Why the committed tail operator has three states

For the one-/two-tail double-fork deletion, the new complement is a chain of
trunk strings plus one exceptional carrier `F`.  On the exposed targets, the
old counit tuple has only three relevant values:

```text
X: S_4 is absent;
Z: S_4 is present but no old f-string supplies the carrier trace;
W: an old f-string supplies that trace.                   (2.1)
```

All other old trace coordinates are either zero, forced, or constant inside
one of these cases.  Formula (1.2) therefore descends to the triangular
three-state matrix already proved in the two-tail notes:

```text
X -> X with alpha,
Z -> Z with alpha and Z -> W with gamma,
W -> W with beta.                                        (2.2)
```

Thus the small matrix is not mysterious `q` numerology: it is a quotient of
the full right-rejective counit-state operator.  The necessary extra state at
a fork is likewise a missing counit coordinate, not necessarily a new scalar
rank statistic.

## 3. The first side fork and a self-contained two-color obstruction

Use the minimal double fork

```text
2 -> v -> w -> 5,
     |    ^
     v    |
     3    4,

(2->v->3)=0,                 (4->w->5)=0.                (3.1)
```

and add a new source `c->4`.  The six new indecomposable strings are

```text
U0 = S_c,                 U1 = c-4,
U2 = c-4-w,              U3 = c-4-w-v,
UA = c-4-w-v-2,          UB = c-4-w-v-3.                (3.2)
```

Consider the two old factor-closed subcategories

```text
K_A = {S_2, M_(2v), S_v, M_(vw)},
K_B = {S_v, M_(3v)}.                                      (3.3)
```

For `K_A`, the legal new selections are

```text
empty,
{U0},
{U0,U1},
{U0,U1,UA},
{U0,U1,U3},
{U0,U1,U3,UA},
{U0,U1,U2,U3},
{U0,U1,U2,U3,UA}.                                       (3.4)
```

For `K_B`, they are

```text
empty,
{U0},
{U0,U1},
{U0,U1,U2},
{U0,U1,U3},
{U0,U1,U3,UB},
{U0,U1,U2,U3},
{U0,U1,U2,U3,UB}.                                       (3.5)
```

Both fibers therefore have the same rank polynomial

```text
P(q)=1+q+q^2+2q^3+2q^4+q^5.                             (3.6)
```

Nevertheless their children have different next-step types.  With the
numbering in Section 4,

```text
K_A: q^3[3] -> state 2,       [5] -> state 8A;
K_B: q^4[2] -> state 2, q^3[2] -> state 5,
                              [4] -> state 8B.           (3.7)
```

Here `[n]=1+q+...+q^(n-1)`.  This is a concrete failure of every transfer
state that retains only the scalar fiber polynomial.  An even smaller
failure of the old three-state compression is that the empty old category
and `K_A` both have `S_4` absent (old state `X`), while their side-branch
fibers are respectively `[4]` and (3.6).

Categorically, the two fork continuations `UA` and `UB` place different
summands into the trace sum (1.2).  Their rank distributions happen to
coincide after forgetting the target on which the counit changes.

## 4. The provisional exact 14-state one-step operator

For an old factor-closed category `K`, let

```text
F_K(q) = sum_(legal lifts K') q^|K'-K|.                  (4.1)
```

The exact enumeration produces the following 13 coefficient vectors,
numbered `0,...,12`:

| state | coefficient vector of `F_K` |
|---:|---|
| 0 | `(1,1,1,1)` |
| 1 | `(1,1,1,1,1)` |
| 2 | `(1,1,1,1,1,1)` |
| 3 | `(1,1,1,1,1,1,1)` |
| 4 | `(1,1,1,1,1,2,1)` |
| 5 | `(1,1,1,1,2,1)` |
| 6 | `(1,1,1,1,2,2,1)` |
| 7 | `(1,1,1,2,1)` |
| 8 | `(1,1,1,2,2,1)` |
| 9 | `(1,1,1,2,2,2,1)` |
| 10 | `(1,1,1,2,3,3,1)` |
| 11 | `(1,1,1,3,3,1)` |
| 12 | `(1,1,1,3,4,3,1)` |

State `8` splits exactly as follows:

```text
8A: M_(2v) in K,             8B: M_(3v) in K.           (4.2)
```

Every type-8 category has exactly one of these two colors.  At the next
level, the corresponding scalar vectors are obtained from the table by
`P -> 1+qP`, and the same color convention is used.  If `T_ij(q)` denotes
the rank polynomial of lifts from source state `i` to target state `j`, all
nonzero rows are:

| source | nonzero target entries |
|---|---|
| 0 | `T_00=[4]` |
| 1 | `T_11=[5]` |
| 2 | `T_22=[6]` |
| 3 | `T_33=[7]` |
| 4 | `T_43=q^5[2]`, `T_44=[6]` |
| 5 | `T_52=q^4[2]`, `T_55=[5]` |
| 6 | `T_63=q^5[2]`, `T_64=q^4[2]`, `T_66=[5]` |
| 7 | `T_71=q^3[2]`, `T_77=[4]` |
| 8A | `T_(8A,2)=q^3[3]`, `T_(8A,8A)=[5]` |
| 8B | `T_(8B,2)=q^4[2]`, `T_(8B,5)=q^3[2]`, `T_(8B,8B)=[4]` |
| 9 | `T_93=q^3[4]`, `T_99=[6]` |
| 10 | `T_(10,3)=q^5[2]`, `T_(10,4)=q^3[3]`, `T_(10,9)=q^4[2]`, `T_(10,10)=[5]` |
| 11 | `T_(11,2)=q^4[2]`, `T_(11,5)=q^3[2]`, `T_(11,8A)=q^3[2]`, `T_(11,11)=[4]` |
| 12 | `T_(12,3)=q^5[2]`, `T_(12,4)=q^4[2]`, `T_(12,6)=q^3[2]`, `T_(12,9)=q^4[2]`, `T_(12,10)=q^3[2]`, `T_(12,12)=[4]` |

The source-state multiplicities among the 3,720 old categories are

```text
0:72, 1:360, 2:888, 3:792, 4:384, 5:360, 6:120,
7:108, 8A:120, 8B:72, 9:252, 10:120, 11:36, 12:36.       (4.3)
```

For each of these 14 classes, every old category has exactly the displayed
row.  This proves one-step lumpability at side length zero.  It does **not**
yet prove that the 14 labels are stationary for all side lengths: doing so
requires either the trace-frontier argument at arbitrary length or a further
level of exact continuation data.

## 5. `eta`/ladder test: a negative but useful result

Iyama proves that a co-Artinian rejective subcategory of a tau-category
inherits a tau-category structure (`tau-Categories II`, lines 1587--1727),
and identifies the altered Auslander--Reiten complexes with Nakayama-pair
data (lines 1728--1737).  Essential ladders admit the nonnegative `eta`-type
recurrences at lines 2210--2253.  These results suggested testing whether the
`120/72` split in (4.3) was a first-negative or endpoint defect.

On the exact 19-object AR mesh of (3.1), all 192 type-8 factor categories
gave the same qualitative answer:

```text
factor mesh strict:                         yes;
newly exposed projective has zero middle:   never;
Q-handed eta recurrence becomes negative:  never;
eta endpoint is factor-injective:           always.      (5.1)
```

Thus neither zero-middle, first-negative, nor injective/noninjective endpoint
separates `8A` from `8B`.  This is consistent with the fact that the two
families are both legal factor-closed states; their difference is the label
of the arm carrying the boundary trace.  Also, Iyama's theorem here concerns
two-sided rejective subcategories, whereas factor closure alone gives right
rejectivity, so it would be unsafe to promote (5.1) to a general theorem from
that citation.

The order-theoretic rejection paper points in a compatible but more local
direction: rejecting a summand `T` deforms the source-map complex and changes
its Euler class by subtracting `[T]` (OCR text, lines 438--478), with a
universal source-map property at lines 561--572.  This supports updating a
*colored boundary complex* one summand at a time.  It does not supply a reason
to identify the two arm colors.

## 6. Reversal and the weighted-transpose obstruction

The anti-isomorphism of the minimal double fork uses

```text
2 <-> 5,        v <-> w,        3 <-> 4.                 (6.1)
```

It sends the source-tail extension at `4` to a sink-tail extension after
`3`, and sends the color probes as in (0.2).  However,

```text
D(factor-closed) = submodule-closed,                      (6.2)
```

not factor-closed.  This is precisely Iyama's right/left duality: factor
closure is right rejective, while submodule closure is left rejective
(`CHAIN.tex`, lines 534--540), and his radical trace functors are exchanged
by duality (lines 771--774).

As a sanity check, retain factor closure on the reversed sink-tail problem.
For side lengths `0,1,2` the total category counts are again

```text
3720, 26640, 216720,                                      (6.3)
```

but the number of scalar next-fiber types is

```text
13 at level 0,                 19 at level 1.             (6.4)
```

Every one of the 13 source types has a single row, but its targets lie in 19
classes.  Therefore this factor-closed sink operator cannot be a diagonally
weighted transpose (even after the color permutation (0.2)) of the 14-state
factor-closed source operator in Section 4.  The correct transpose candidate
must pair the source-arm **right-rejective** operator with the reversed
sink-arm **left-rejective/submodule-closed** operator.  Constructing and
testing that mixed operator is the natural next experiment.

## 7. Scope and suggested next move

The durable conceptual gain is the trace-state lemma: it turns “which subsets
are rejectable?” into a finite counit-submodule calculation and automatically
guards against joint epimorphisms.  The concrete obstruction says that at a
fork, scalar rank data must be enriched by arm color.

The next proof-level target should be one of:

1. prove that the 14 colored trace states are stationary for an arbitrarily
   long incoming side arm; or
2. construct the reversed left-rejective operator and test the genuine
   mixed right/left weighted-transpose identity.

The second is closer to the OP duality and avoids comparing two notions that
duality does not preserve.

## Proposed ledger changes

None.  The trace-state lemma and the explicit color obstruction are ready for
independent audit; the 14-state and reversal counts still need promotion from
scratch to permanent computation artifacts before any official update.
