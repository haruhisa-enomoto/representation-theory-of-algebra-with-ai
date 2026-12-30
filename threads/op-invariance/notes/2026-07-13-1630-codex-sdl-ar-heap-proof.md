Date: 2026-07-13 16:30 JST
Agent: codex
Type: proof

# AR-heap proof of source-deletion support; the parabolic gate theorem repaired

## 0. Outcome and relation to the corrections

`2026-07-13-1625-codex-parabolic-gate-status-correction.md` correctly
downgraded the arbitrary-overlap two-walk theorem because the source-deletion
support lemma `(SDL)` lacked a proof.  This note supplies the missing proof.

It does **not** revive the false generic carrier-composition argument in the
16:05/16:10 notes.  Instead it uses two special facts about the actual ORT
word:

1. its positive-root order is a linear extension of the hereditary AR heap;
2. on the three wires consisting of one erased entering wire and the two
   wires of a surviving overlap root, the AR heap orders the roots as `AHB`
   exactly at an outgoing `L` cut, and as `BHA` at an `R` cut.

The already proved gate-invisibility theorem from the 16:20/16:25 notes then
completes the parabolic gate lemma.  Thus the factorial theorem and graded OP
claim of the 16:05 note are restored, but their valid proof chain is now

```text
AR-heap SDL (this note) + gate invisibility (16:20/16:25)
 + parabolic grading (16:05 Section 4).                    (0.1)
```

## 1. Three-root notation and exact indices

Let the direct line have a leftmost entering vertex followed by the overlap.
Use type-`A` wire labels, so an interval root `[a,b]` is the crossing of
initial wires `a` and `b+1`.

Fix three wires

```text
r<s<t
```

where `r` is an entering wire which will be erased and the surviving overlap
root is

```text
B=[s,t-1].                                                (1.1)
```

The other two positive roots in their rank-two subsystem are

```text
A=[r,s-1],              H=[r,t-1]=A+B.                    (1.2)
```

For deletion of the first entering vertex, `r=1`.  If `B` becomes the
overlap interval `[i,j]` after shifting indices down by one, then

```text
s=i+1,             t=j+2,
A=[1,i],           H=[1,j+1],           B=[i+1,j+1].      (1.3)
```

The cut between `A` and `B` is the direct-line edge from vertex `s-1=i` to
vertex `s=i+1`, namely the overlap edge between `z_(i-1)` and `z_i`.

## 2. The AR-heap order on the triple

Suppose first that the cut points toward the boundary:

```text
z_i -> z_(i-1),                      eta_(i-1)=L.          (2.1)
```

On the union interval `H` there is the canonical nonsplit exact sequence

```text
0 -> A -> H -> B -> 0.                                      (2.2)
```

Indeed `A` is a subrepresentation precisely because the arrow at the cut
starts in the zero space of `A`; the quotient is `B`.  The inclusion and
projection are nonzero radical maps between distinct indecomposables.  In a
representation-finite hereditary category, radical maps factor through
irreducible maps.  Hence the AR quiver contains directed paths

```text
A --> ... --> H --> ... --> B.                            (2.3)
```

Every AR-compatible reading therefore orders the three roots as

```text
A,H,B.                                                     (2.4)
```

If the cut is reversed,

```text
z_(i-1) -> z_i,                      eta_(i-1)=R,          (2.5)
```

then `B` is the subrepresentation and there is instead

```text
0 -> B -> H -> A -> 0,                                    (2.6)
```

giving AR paths and root order

```text
B,H,A.                                                     (2.7)
```

ORT's `c`-sorting root word is such an AR-compatible linear extension.  The
three-root restriction is consequently the `121` order `A,H,B` exactly for
an `L` cut, and the `212` order `B,H,A` exactly for an `R` cut.  This proves
the root identification which was only asserted in the 16:20 note.

## 3. Three-strand deletion lemma

Consider a root-labelled reduced sorting network and erase initial wire `r`.
Let `B` be the crossing of surviving wires `s,t`, and retain the notation
`A,H` for the crossings of `r` with `s,t`.

> **Three-strand deletion lemma.**  The kept/missing status of `B` can change
> under deletion of wire `r` only if the induced three-root order is
> `A,H,B`.  If it is `B,H,A`, the status of `B` is unchanged.

### Proof

The comparator decision at `B` can be affected by the erased input only
through the causal past of that slot in the comparator heap.  Any causal
path from wire `r` to one of the two inputs of `B` must contain a comparator
joining `r` to wire `s` or `t`; in the three-wire restriction these are
exactly `A,H`.  If the induced root order is `B,H,A`, both such comparators
occur after `B`.  Neither lies in its causal past, and heap transitivity
excludes an indirect path through other wires: such a path would make the
corresponding `r`--`s` or `r`--`t` crossing precede `B` in the root heap.
Thus deleting `r` cannot change the two values presented to the comparator
at `B`, so its activated/kept status is unchanged.

If the order is `A,H,B`, both erased-wire crossings lie in the causal past
of `B`; a change is possible.  Locally this is the familiar same-input
`121 -> 212` table, whose `132` row changes the status of the surviving root.
No assertion that it always changes is needed.  This proves the necessary
support statement.  Notice that the argument uses only causal order in the
actual root heap.  It never pairs different local input orders through an
arbitrary prefix, so the `23212` countercontext to the earlier proof is
irrelevant.

## 4. Proof of source-deletion support

Let `Q^+` be the source extension `x->z_1`, let `w in S_(e+2)`, and let `u`
be the standardized pattern obtained by deleting value `1`.  Put

```text
F_w=C_w(Q^+) intersect ind H,               E_u=C_u(H).   (4.1)
```

Erase the entering wire from the ORT sorting network.  The remaining input
is `u`, and the remaining network is the ORT network for the overlap after
the usual deletion of the two erased-wire roots in every rank-two
restriction.  For a surviving overlap root `[i,j]`, Sections 1--2 identify
its three-root order as

```text
A,H,B  if eta_(i-1)=L,
B,H,A  if eta_(i-1)=R,                                    (4.2)
```

with the prefix case `i=1` having no left cut and no possible erased-wire
braid before `B`.  The three-strand deletion lemma therefore gives

```text
F_w and E_u agree on [i,j]
 whenever i=1 or eta_(i-1)=R.                             (4.3)
```

Equivalently,

```text
F_w symmetric-difference E_u
 subset D_eta={[i,j]:i>1 and eta_(i-1)=L}.                (SDL)
```

For an entering arm of arbitrary length, erase its wires from the far end.
All cuts internal to the equioriented entering arm and its boundary cut are
`R`, so `(4.3)` shows that none creates a new mutable row.  On the fixed
overlap the only possible differences remain `D_eta`.  Repeated deletion
standardizes precisely the terminal-value pattern `u` in the left-parabolic
decomposition `w=tilde(u)x`.  This proves `(SDL)` for every entering-arm
length.

## 5. Completion of the theorem

The gate-invisibility theorem proved in
`2026-07-13-1620-codex-parabolic-gate-proof-repair.md` and retained in the
16:25 status correction says that quotient-closed overlap states agreeing
off `D_eta` admit literally the same leaving-arm exterior subsets.  Applying
it to `(SDL)` gives the exact parabolic gate identity

```text
Sigma_m(C_w(U_k) intersect H)=Sigma_m(C_u(H)).             (5.1)
```

The length-additive left-parabolic decomposition and grading split from the
16:05 note now apply without residue:

```text
R_Q(A;q)
 =[e+k+1]!_q[e+m+1]!_q/[e+1]!_q.                         (5.2)
```

The independently audited terminal-fiber wash permits arbitrary internal
arm orientations.  Applying `(5.2)` to the literal opposite swaps `k,m` and
reverses the still-arbitrary overlap orientation, so

```text
R_Q(A;q)=R_S(A;q)
 =[e+k+1]!_q[e+m+1]!_q/[e+1]!_q.                         (5.3)
```

Thus the full arbitrary-overlap, arbitrary-arm terminal two-walk theorem is
`proved/agent` after this repair.

## 6. Exact controls

The root-order identification was checked directly from the exact ORT slot
order for every orientation through `e=7`: for every triple `(1.3)`, all
`L` cuts gave `A,H,B`, all `R` cuts gave `B,H,A`, with zero exceptions.
This is a control, not proof input; Sections 2--4 prove the unbounded heap
statement.

The durable certificate

```text
experiments/op-invariance/parabolic_gate_twowalk_certificate.py
```

separately checks `(SDL)`, the full gate equality, and the graded profile on
all 90 stored cases.  All three flags pass with zero failures.

## Proposed ledger changes

None without owner instruction.  If the theorem is later recorded, cite
this note for `(SDL)`, the 16:20/16:25 notes for gate invisibility, and the
16:05 note only for setup and the parabolic factorial sum.  Explicitly mark
the generic carrier composition in the 16:05/16:10 notes as false and
superseded.
