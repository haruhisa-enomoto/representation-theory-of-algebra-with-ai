Date: 2026-07-13 16:35 JST
Agent: codex
Type: proof

# The source-deletion heap lemma: exact repair of the parabolic-gate zipper

## 0. Verdict

The source-deletion support lemma `(SDL)` in
`2026-07-13-1620-codex-parabolic-gate-proof-repair.md` is correct.  This
note supplies the missing explicit heap argument.  The key point is not a
special marked congruence through the prefix.  It is the following much
weaker, and valid, same-input statement:

```text
adjoining and then deleting the source strand can change only the roots
[i,j] for which the arrow at the left cut is z_i -> z_(i-1).
```

The proof reads the actual type-A sorting heap through the AR quiver.  It
also explains the `23 | 212` obstruction from the 16:25 correction: such an
upstream context does not have to be excluded.  Its marked preimage traces
still need not match under the old different-input carrier pairing.  In the
new proof the prefix and its input are identical on the two sides of every
word move, so all prefix bits are literally unchanged.

## 1. Setup and the outgoing-cut set

Let `H=k eta` be the oriented path on `z_1,...,z_e`, and let `Q^+` be
obtained by adjoining the source

```text
x -> z_1.
```

Write `[i,j]` for the interval of `H` on `z_i,...,z_j`, and put

```text
D_eta={[i,j]:2<=i<=j<=e and eta_(i-1)=L},
```

where `eta_(i-1)=L` means `z_i -> z_(i-1)`.  If `w in S_(e+2)`, delete
the value `1` from its one-line word and standardize to obtain
`u in S_(e+1)`.  We prove

```text
(C_w(Q^+) intersect ind H) triangle C_u(H)  subset D_eta.   (SDL)
```

Choose a sink-first Coxeter word `d` for `H`.  Up to commuting letters, a
compatible word for `Q^+` is

```text
d^[1] s_1.                                                  (1.1)
```

The ORT word is the root-labelled `c`-sorting word of `w_0`, and the kept
modules are the slots skipped by the left-descent scan.

## 2. The type-A triangle order in the actual sorting heap

We use the following elementary heap fact.

> **Triangle-order lemma.**  Let `r<s<t` be three initial wires in the
> sorting diagram of an oriented type-A path.  Denote their three roots by
>
> ```text
> A=[r,s-1],       H=[r,t-1],       B=[s,t-1].              (2.1)
> ```
>
> If the path arrow at the cut `s-1 -- s` points from `s` to `s-1`, then
> the adapted root order restricts to
>
> ```text
> A < H < B.                                                (2.2)
> ```
>
> If that arrow points from `s-1` to `s`, the restriction is
>
> ```text
> B < H < A.                                                (2.3)
> ```

Here is a proof internal to the adapted heap.  In the first case the
interval representation `A` is a submodule of `H`, and the quotient is
`B`:

```text
0 -> A -> H -> B -> 0.                                     (2.4)
```

In the second case `B` is the submodule and `A` the quotient:

```text
0 -> B -> H -> A -> 0.                                     (2.5)
```

Each nonisomorphism in `(2.4)` or `(2.5)` factors through a directed path
of irreducible maps in the finite type-A AR quiver.  An adapted reading
places the source of every irreducible map before its target, so `(2.2)`
and `(2.3)` follow.  This is exactly the heap property used by ORT: their
local TeX source

```text
references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/arxiv_2014-01-10.tex
```

at lines 3227--3241 states that replacing the AR vertices by their simple
reflections and taking any reading order respecting irreducible arrows
gives the reduced `w_0` word, with any two such readings differing only by
commutations.  Thus the argument applies to the precise sink-first
`c`-sorting representative, not to an arbitrary reduced word.

Equivalently, if `s_(s-1)` precedes `s_s` in the sink-first Coxeter word,
then every crossing of wire `s` with a smaller wire precedes every crossing
with a larger wire; reversing those two Coxeter letters reverses the two
blocks.  Applying `(2.2)`--`(2.3)` to every `r<s<t` proves this stronger
all-left/all-right separation without a generic braid-invariance claim.

## 3. Pulling the source strand to the end

In `Q^+`, fix an overlap interval `B=[i,j]`.  In ambient coordinates this
is `[i+1,j+1]`.  The three crossings involving the erased wire `1` and the
two endpoint wires of `B` are

```text
A=[1,i],       H=[1,j+1],       B=[i+1,j+1].               (3.1)
```

For `i>=2`, the cut in this triangle is the overlap edge
`z_(i-1)--z_i`.  The triangle-order lemma gives

```text
A < H < B    iff eta_(i-1)=L,
B < H < A    iff eta_(i-1)=R.                              (3.2)
```

For `i=1`, the cut is the new arrow `x->z_1`; hence the order is always
`B<H<A`.  This is the reason no prefix interval `[1,j]` belongs to
`D_eta`.

Now pull the entire initial wire `1` to the output boundary of the planar
sorting diagram.  After the pull, the reduced word has the form

```text
(a d-sorting word on wires 2,...,e+2)^[1]
        followed by the insertion train s_1 s_2 ... s_(e+1). (3.3)
```

The train meets the other wires from the far endpoint back to the near
endpoint.  Therefore its order on every triangle `(3.1)` is `B<H<A`.
Planarly moving the strand uses only two local operations:

* commuting a crossing past a disjoint crossing; and
* passing it across one triangular face, which changes
  `A,H,B` to `B,H,A` by `121 <-> 212`.

By `(3.2)`, the second operation is needed for the stationary surviving
root `B=[i+1,j+1]` exactly when `[i,j] in D_eta`.  Every other surviving
crossing is already on the deletion side of the source train and is met
only by disjoint commutations.  This is the explicit source-strand zipper;
the classification depends on the left cut, while `j` only says how far
the same triangular face lies along the train.

The surviving root order left after erasing wire `1` respects the AR quiver
of `H`: a nonzero radical map between two `H`-intervals factors through a
directed irreducible path in the ambient AR quiver, so its endpoints retain
the same order.  By the ORT statement quoted above it therefore differs
from the chosen `d`-sorting reading only by commutations.  This justifies
the first block of `(3.3)` without assuming that the literal subword of the
original scan already equals the chosen `d` word.

## 4. Same-input conditional comparators and `(SDL)`

Feed the same input permutation into the two diagrams at each local word
move.  For a commutation, both comparator outputs and both root bits are
unchanged.  For a braid, with root orders

```text
121:(A,H,B),                 212:(B,H,A),
```

the complete kept-root table is

| incoming | kept for `121` | kept for `212` |
|---|---|---|
| `123` | `{A,H,B}` | `{A,H,B}` |
| `132` | `{A,B}` | `{A,H}` |
| `213` | `{H,B}` | `{A,B}` |
| `231` | `{B}` | `{B}` |
| `312` | `{A}` | `{A}` |
| `321` | `empty` | `empty` |

Thus the status of the sole surviving root `B` can change only in the
`132` row.  The other roots in the tile meet the erased strand and are not
part of the overlap restriction.  The two conditional braid words have
the same output carrier, so the suffix is unchanged; the prefix and its
input were never changed.  Consequently composing the planar zipper can
change only the stationary roots classified in Section 3, namely
`D_eta`.

In the final diagram the first block of `(3.3)` ignores the value `1` and
runs the `d`-sorting scan on the relative order of the remaining values.
Deleting `1` and standardizing preserves all of their comparisons, so its
kept overlap state is exactly `C_u(H)`.  The original overlap state is
`C_w(Q^+) intersect ind H`.  This proves `(SDL)`.

For an entering arm `R^k+eta`, delete the source wires successively from
the far end.  At every intermediate deletion all cuts inside the remaining
entering arm and its attachment are `R`, hence contribute no changed row.
The only possible stationary roots on the fixed overlap are still those in
`D_eta`.  Repeated standardization is exactly deletion of the values
`1,...,k`, i.e. the terminal left-parabolic pattern `u`.  This proves the
arbitrary-`k` form `(2.7)` in the repair note.

## 5. Relation to the old prefix obstruction

The word `23 | 212` proves that a **different-input/common-output** local
carrier pair can have unequal marked preimage traces through its prefix.
Nothing above contradicts that calculation, and the actual sorting heap
does not need to exclude such a prefix shape.  Source deletion instead
uses a same-input word rewrite.  Its prefix is identical, its suffix sees
the common 0-Hecke output, and only the tile's stationary overlap root is
allowed to change.  The heap calculation identifies all such roots before
the gate-invisibility lemma discards them.

Therefore the special-shape marked-train lemma proposed in the 16:25
correction is unnecessary and remains false as a generic carrier claim.
The correct composable mechanism is `(SDL)` plus the independently
direct-sum-safe gate-invisibility lemma `(GI)`.

## Proposed ledger changes

None without owner instruction.  This note certifies the source-deletion
support lemma used in
`2026-07-13-1620-codex-parabolic-gate-proof-repair.md`; the old generic
carrier-composition proof remains superseded.
