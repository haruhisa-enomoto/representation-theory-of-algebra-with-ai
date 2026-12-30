Date: 2026-07-13 16:10 JST
Agent: codex
Type: proof

# Local-carrier addendum to the parabolic gate theorem

## Purpose

This addendum makes explicit the boundary-state map used in Section 3 of
`2026-07-13-1605-codex-parabolic-gate-two-walk-theorem.md`.  The six kept-
root sets there prove more than an equality of local generating functions:
they give a reversible carrier correspondence which can be composed through
an arbitrary sorting network.

Use the same rank-two notation:

```text
121 root order=(a,h,b),         212 root order=(b,h,a),
h=a+b,
```

where `a,h` meet the exterior strand and `b` is wholly in the overlap.

## 1. Same-input comparison: the direct zipper toggle

For the six incoming relative orders, the kept sets are

| incoming | `K_121` | `K_212` | overlap `b` changes? |
|---|---|---|---|
| `123` | `{a,h,b}` | `{a,h,b}` | no |
| `132` | `{a,b}` | `{a,h}` | **yes: `1 -> 0`** |
| `213` | `{h,b}` | `{a,b}` | no |
| `231` | `{b}` | `{b}` | no |
| `312` | `{a}` | `{a}` | no |
| `321` | `empty` | `empty` | no |

Thus a `121 -> 212` zipper changes the surviving overlap coordinate only
in the `132` carrier state.  The roots `a,h` on the direct zipper strand are
deleted, so their change is irrelevant after strand deletion.  This is the
local source of every difference between the literal restriction state
`F_w` and the parabolic state `E_u`.

## 2. Opposite-side correspondence with both boundary orders shown

On the oppositely attached leaving line the local word is `212`.  The exact
pairing for a fixed exterior trace `T=K intersect {a,h}` is:

| exterior trace `T` | incoming order with `b` kept | incoming order with `b` absent | common outgoing order |
|---|---|---|---|
| `{a,h}` | `123` | `132` | `123` |
| `{a}` | `213` | `312` | `123` |
| `empty` | `231` | `321` | `123` |
| `{h}` | no state | no state | — |

The corresponding kept-set pairs are exactly

```text
{a,h,b} <-> {a,h},       {a,b} <-> {a},       {b} <-> empty. (2.1)
```

This table supplies the missing boundary information:

* the two members of a pair have the same literal exterior subset `T`;
* they have opposite `b` status; and
* after the three conditional comparators, they have the **same outgoing
  relative order**.

Therefore a required `b` toggle can be absorbed by changing only the
incoming carrier order of the leaving diagram.  Everything downstream of
the tile sees the same order and is unchanged.

## 3. Formal composition

Process a strand zipper from its output end toward its input end.  Suppose
all tiles downstream have already been paired and have identical outgoing
orders and identical exterior selections.  At the next tile:

* if the direct `121 -> 212` move does not toggle `b`, use the same leaving
  carrier state;
* if it toggles `b`, use the unique row of the second table determined by
  the already fixed exterior trace `T`, and replace the incoming order by
  its paired order.

The outgoing order remains the one already fixed, so backward induction is
valid.  At the network input it merely replaces the leaving Weyl label by
another permutation; that is allowed because the claim compares the sets
of all categories in the two exact restriction fibers.  The construction
is reversible, using the same three involutive pairs, hence it is a
bijection and proves literal equality of exterior-support sets rather than
only one inclusion.

For several entering strands, repeat the construction.  For several leaving
strands, apply the same backward induction to each leaving strand.  Roots
wholly inside the leaving arm are never in a zipper tile.  In a tile for the
new strand, its roots `a,h` are fixed by `(2.1)`; roots belonging to earlier
strands are downstream data and remain fixed by the common-outgoing-order
property.  Hence all exterior roots are preserved simultaneously.

The construction does not require a canonical braid order.  Two zipper
orders differ by disjoint commutations and rank-two braid moves.  A
commutation is literal equality on the relevant root selections, while the
complete tables above give a reversible exterior-trace-preserving relation
for a braid.  Composing either sequence therefore gives a bijection fixing
the same exterior subset; both terminate at the standardized terminal
pattern `u`.  Equality of support sets is consequently braid-order
independent even if the resulting bijections are not identical.

This supplies the local carrier detail required in the proof of the
parabolic gate lemma `(PGL)` and changes none of the theorem's statement or
grading calculation.

## Proposed ledger changes

None.  If the arbitrary-overlap two-walk theorem is recorded, cite this
addendum together with
`2026-07-13-1605-codex-parabolic-gate-two-walk-theorem.md` as the explicit
rank-two carrier proof of the parabolic gate lemma.
