Date: 2026-07-13 17:12 JST
Agent: codex
Type: proof

# Adversarial two-tail audit: the top-trace matrix is unchanged by the outgoing tail

## 0. Verdict

I independently audited the representation-theoretic part of

```text
2026-07-13-1700-codex-two-tail-double-fork-transfer.md
2026-07-13-1702-codex-two-tail-base-provenance-correction.md
2026-07-13-1704-codex-two-tail-transfer-independent-audit.md.
```

The audit passes.  In particular, an outgoing tail of arbitrary length
creates no hidden joint epimorphism.  It only lengthens the chain of new
trunk strings.  The exact new-target top-trace table proves completeness for
`Fac(add -)` and gives the stated fibers

```text
X:    [r+s+5],
Y,Z1: [r+s+6],
Z0 -> Z1: q^(r+3)[s+3].                                  (0.1)
```

I also checked the two pieces of opposite bookkeeping: the base is literally

```text
A_(0,s) isomorphic to A_(s,0)^op,                         (0.2)
```

and in general

```text
A_(r,s)^op isomorphic to A_(s,r).                         (0.3)
```

Together with the corrected uniform-overlap input, this supports the
two-parameter formula

```text
R_Q(A_(r,s);q)=R_S(A_(r,s);q)
 =[r+s+5]!_q
    ( [5]_q[r+s+6]_q+q^4[r+1]_q[s+1]_q )                 (0.4)
```

over an algebraically closed field.

## 1. Setup and the complete new string list

Write the equioriented trunk as

```text
x_r -> ... -> x_1 -> 2 -> v -> w -> 5 -> y_1 -> ... -> y_s,
```

with the extra arrows `v->3` and `4->w` and the two zero relations

```text
(2->v->3)=0,                 (4->w->5)=0.                (1.1)
```

Delete the new source `x_r`, and call the resulting old algebra `B`.
Every new string contains `x_r`.  Relation `(1.1)` prevents such a string
from reaching `3`; at `w` it can either continue along the outgoing trunk
or turn to `4`, but the latter choice cannot subsequently use `w->5`.
Consequently the complete new list is

```text
N_0,...,N_(r+s+3), F_r,                                  (1.2)
```

where the `N_i` end successively at

```text
x_r,...,x_1,2,v,w,5,y_1,...,y_s
```

and

```text
F_r=x_r-...-x_1-2-v-w-4.                                 (1.3)
```

The tree has no reduced closed walk, so there is no additional band or
string hidden from `(1.2)`.

## 2. The new-target top-trace matrix

All modules in `(1.2)` are split thin strings.  The following assertions
come directly from the morphism equation

```text
T_a phi_tail = phi_head S_a                               (2.1)
```

on the first arrow where the two supports differ.

### 2.1 Targets in the `N` chain

The top of every `N_j` is the one-dimensional simple `S_(x_r)`.  An old
source has zero space at `x_r`, so its image misses this top.  For new
sources one has:

```text
N_i has nonzero trace on top(N_j)  iff  i>=j;
F_r has nonzero trace on top(N_j)  iff  N_j ends no later than v. (2.2)
```

For `i<j`, the arrow immediately after the endpoint of `N_i` has identity
map in the target and zero map in the source.  Equation `(2.1)` kills the
endpoint component and then all components back to `x_r`.  This proves the
first assertion.  For `F_r`, projection to any trunk prefix through `v` is
a quotient.  If the target reaches `w`, the source has identity on
`4->w` while the target has zero space at `4`; `(2.1)` kills the `w`
component and hence the whole trunk component.  This proves the second.

It follows that a missing `N_j` is generated exactly in the two cases
already recorded by the prefix rule or by the quotients forced by `F_r`.
Because its top is one-dimensional, summing any number of maps whose top
components vanish cannot create another case.

### 2.2 Target `F_r`

The semisimple top of `F_r` is

```text
top(F_r)=S_(x_r) direct-sum S_4.                          (2.3)
```

The traces of sources on these two top coordinates are exactly:

| selected source | `S_(x_r)` coordinate | `S_4` coordinate |
|---|---:|---:|
| `N_i` ending before `w` | 0 | 0 |
| `N_i` ending at `w` or farther | nonzero | 0 |
| old string using `4->w` | 0 | nonzero |
| any other old string, including `S_4` | 0 | 0 |

For a short `N_i`, the first target arrow beyond its endpoint kills its
component and propagates zero backwards.  A trunk string reaching `w`
maps onto the entire new main arm of `F_r`.  An old source can hit the
`S_4` top only when it contains the arrow `4->w`; such an `f`-string maps
onto the terminal carrier in `F_r`.  The apparent exception `S_4` does not
map nontrivially to `F_r`: on `4->w`, equation `(2.1)` reads

```text
id phi_4 = phi_w 0,
```

and kills `phi_4`.

Therefore the trace of selected sources equals `F_r` precisely when a
selected trunk prefix reaches `w` and an old selected `f`-string is present.
Since a later trunk prefix already forces `N_w`, this is exactly the single
joint rule

```text
N_w + an old f-string  ==> F_r.                           (2.4)
```

The implication from surjectivity on `(2.3)` to surjectivity on `F_r` is
also formal: if the trace has full image in `top(F_r)`, Nakayama applied to
the quotient by the trace makes that quotient zero.  Thus the table tests
the sum of all component images, not only individual epimorphisms.

## 3. Why the longer `g` tail creates no extra rule

The only new effect of `5->y_1->...->y_s` is that there are `s` additional
members after `N_5` in the same prefix chain.

A tempting but false extra rule would use `N_w` together with an old string
on the `g` tail to generate `N_5` or a later `N_(y_i)`.  It cannot occur.
For the first outgoing arrow at which the shorter source stops, the target
arrow is the identity and the source arrow is zero, so `(2.1)` kills the
component at the preceding vertex.  In particular

```text
Hom(N_w,N_5)=0,
```

and the same calculation applies to every shorter-to-longer pair in the
trunk chain.  Every old-source image misses `S_(x_r)`, so adding any number
of old `g`-tail images cannot repair this missing top.  Conversely, each
later `N_i` maps to `F_r` in the same way as `N_w`, but it already forces
`N_w`.  Hence it adds no new implication to `(2.4)`.

This proves that the presence and length of the outgoing tail do not refine
the old `X/Y/Z_0/Z_1` state.  They change only the chain length and the
number of optional continuations after the forced prefix through `v`.

## 4. Old targets and the arbitrary-direct-sum guard

It remains to ensure that an allowed choice from `(1.2)` cannot generate a
missing old target.

For a map `N_i->M` with `M` old, equation `(2.1)` on the new arrow from
`x_r` to its successor (`x_(r-1)`, or `2` when `r=1`) kills the component
at that successor.  The identity arrows in
the source then propagate zero along its whole support, so the map is zero.
For a map `F_r->M`, the same argument kills the components on the main arm
through `w`.  If `M` uses `4->w`, its identity target map on that arrow then
kills the component at `4` as well.  The only old indecomposable target on
which a component may survive is `S_4` itself.  But selecting `F_r` already
forces `S_4`.

Thus every image in an old target generated by a new source is either zero
or lies in the already selected `S_4`.  Combining it with all old-source
images cannot generate an old target outside the old quotient-closed
category.  Sections 2 and 4 exhaust old and new targets and therefore give
the full `Fac(add -)` completeness check.

## 5. Fiber consequences

Let the `N` chain have length

```text
L=r+s+4,
```

and note that the prefixes ending no later than `v` are the first `r+2`
members.

* In `X`, `S_4` is absent, so `F_r` is forbidden and the arbitrary prefix
  gives `[L+1]=[r+s+5]`.
* In `Y` or `Z_1`, an old `f`-string is present.  The `F_r`-absent ranks are
  `0,...,r+2`; the `F_r`-present ranks are `r+3,...,L+1`.  Together they
  give `[L+2]=[r+s+6]`.
* In `Z_0`, the `F_r`-absent lifts give `[L+1]` and remain in `Z_0`.
  Selecting `F_r` forces `r+2` chain members, for initial weight
  `q^(r+3)`.  The optional continuation

  ```text
  N_w,N_5,N_(y_1),...,N_(y_s)
  ```

  has `s+2` members and contributes `[s+3]`.  These lifts enter `Z_1`.

This proves `(0.1)` without an assumption about a compressed local boundary
tensor.

## 6. The base and opposite relabelings

Use the vertex permutation

```text
5 -> 2,   w -> v,   v -> w,   2 -> 5,
4 -> 3,   3 -> 4,   y_i -> x_i,   x_i -> y_i.             (6.1)
```

After reversing all arrows, the relation `4->w->5=0` becomes
`5->w->4=0`, which `(6.1)` sends to `2->v->3=0`.  Likewise the reversed
relation `3->v->2=0` is sent to `4->w->5=0`.  The old outgoing `y` tail
becomes the new incoming `x` tail and the old incoming tail becomes the new
outgoing tail.  This proves `(0.3)`; setting `r=0` gives `(0.2)`.

The independently audited one-arm theorem in
`2026-07-13-1638-codex-through-arm-op-independent-audit-and-retraction.md`
therefore gives the required scalar base profile for `A_(0,s)` with no
self-opposite or rank-reversal argument.

Finally, deleting vertex `4` leaves the uniform-overlap two-walk with

```text
e=s+3,                 k=r+1,                 m=1.
```

The correct inputs are

```text
2026-07-13-1032-codex-full-terminal-fiber-wash-and-mixed-arm-op.md
2026-07-13-1041-codex-terminal-fiber-wash-independent-audit.md,
```

which give

```text
X_(r,s)=[s+5][r+s+5]!.                                  (6.2)
```

No withdrawn arbitrary-overlap theorem is used.  Substitution of `(6.2)`
and the one-arm base in the scalar recurrence of the `17:00` note gives
`(0.4)`, whose right side is symmetric in `r,s`; `(0.3)` then proves OP.

## Proposed ledger changes

- None without owner instruction.  This note independently supports the
  `17:00` two-tail theorem after its `17:02` provenance correction.  If it
  is consolidated, cite the one-arm audit at `16:38` and the proved
  uniform-overlap theorem/audit at `10:32/10:41`; do not cite a withdrawn
  arbitrary-overlap theorem.
