Date: 2026-07-13 16:25 JST
Agent: codex
Type: correction

# Correction: the local parabolic carrier does not compose through an arbitrary marked prefix

## Verdict

The rank-two tables in
`2026-07-13-1605-codex-parabolic-gate-two-walk-theorem.md` and
`2026-07-13-1610-codex-parabolic-gate-local-carrier-addendum.md` are
correct, but the asserted passage from one isolated `212` tile to an
arbitrary sorting network has a precise gap.  The different-input,
common-output pairing preserves the two exterior roots *inside the tile*;
it need not preserve exterior-root choices in a prefix which must produce
the changed incoming carrier.

Consequently the parabolic gate lemma

```text
Sigma_m(F_w)=Sigma_m(E_u)
```

and the arbitrary-overlap two-walk theorem are **unproved by the present
argument, not refuted**.  The exact ORT certificates remain valid bounded
evidence.  This correction supersedes the unrestricted carrier-composition
claims in the 16:10, 16:15, and 16:20 notes; it does not assert that the
stated PGL or profile formula is false.

## 1. An exact `S_4` context obstruction

Work in type `A_3`, with simple generators `1,2,3`, and consider the
reduced word

```text
23 | 212.                                                   (1.1)
```

Its root sequence is

```text
[2,2], [2,3] | [3,3], [1,3], [1,2].                       (1.2)
```

Indeed the first two roots follow immediately from the prefix `23`, and
the final `212` factor has root order `(b,h,a)` with

```text
b=[3,3],              h=[1,3],              a=[1,2].       (1.3)
```

Cut between vertices `2` and `3`.  Then `b` is wholly in the overlap,
whereas `a,h` and also both prefix roots `[2,2],[2,3]` meet the exterior.
Thus this is exactly the marking pattern used in the local carrier claim,
but with a nonempty exterior-marked prefix.

For the `212` tile, the local pair

```text
123 <-> 132                                                   (1.4)
```

keeps `{a,h,b}` and `{a,h}`, respectively.  It toggles `b`, fixes the
literal tile exterior trace `{a,h}`, and both inputs leave the tile in
order `123`, exactly as in the 16:10 table.

Now include the prefix `23`.  With the fourth value left fixed, the two
tile inputs in `(1.4)` are

```text
x=1234,                    y=1324.                          (1.5)
```

The possible activation-bit traces on the prefix `23`, among inputs which
the conditional comparators send to `x`, are

```text
for x:  00, 01, 10, 11.                                    (1.6)
```

Explicit witnesses are `1234,1243,1324,1342`, respectively.  For `y`, the
only possible prefix traces are

```text
for y:  01, 11,                                             (1.7)
```

with witnesses `1423,1432`.  Traces `00` and `10` cannot produce `y`:
the first `2`-comparator would have to leave the inverted relative order
of values `2,3` untouched.  Since the two prefix roots are exterior roots,
`(1.6)`--`(1.7)` show that the local pair does **not** extend to a
bijection preserving every upstream exterior-root choice.

Equivalently, after replacing activation bits by their complementary kept
bits, the literal exterior subsets still disagree.  Appending a reduced
word for the remaining factor to `w_0` does not repair the problem: the
two tile carriers have the same output, so an identical downstream suffix
sees no difference.  Therefore the statement that the local pairing
composes through an *arbitrary* sorting network is false.

This is not a counterexample to PGL for the special line words
`L^m eta`.  Word `(1.1)` has not been identified with the particular
compatible `c`-sorting train required by the theorem.  It is a
counterexample to the unrestricted composition lemma used to justify
that special case.

## 2. Where the current induction fails

The local replacement changes the incoming order of the tile while fixing
its outgoing order.  Hence it protects every already processed downstream
comparator.  It says nothing about the prefix which must now produce the
new incoming order.  The sentence

```text
roots wholly inside the leaving arm are never in a zipper tile
```

does not imply that their kept status is fixed: changing the carrier can
change whether their earlier comparators activate.  The calculation above
shows this already for two exterior-marked prefix roots.

Likewise, the ordinary `0`-Hecke braid relation controls the final carrier
map, not the root-labelled activation trace.  The original six-row table
already shows that a same-input braid can change an exterior root.  Thus
braid-order independence cannot fill the prefix gap without an additional
marked coherence theorem.

## 3. The exact special-shape lemma still needed

It would suffice to prove the following statement for the actual compatible
`c`-sorting networks of the leaving lines `L^m eta`.

> **Special-shape marked-train lemma.**  There is a fixed planar zipper
> order such that, whenever a zipper-generated `121 -> 212` move toggles an
> overlap root `b`, its different-input/common-output `212` pairing extends
> backward through the preceding train while preserving every kept root
> meeting the leaving arm.  The extension is reversible, and the statement
> remains true after adjoining the next leaving strand.

One concrete sufficient formulation is that before every active `212`
tile, all exterior-marked comparators are either already downstream or
belong to a prefix transfer whose sets of marked predecessor traces are
identical for the two paired tile inputs.  The `23|212` calculation proves
that this property is not automatic for a reduced word; it must be derived
from the special heap/planar geometry of `L^m eta`.

Proving this lemma would repair the carrier argument.  Replacing it merely
by the assertion that roots outside a tile remain fixed is insufficient.
Since the lemma is close to the marked content of PGL, care is also needed
to avoid restating the target as the missing step.

## 4. Additional exact controls beyond the recorded certificate

No PGL failure was found in the additional `e=5` probes completed before
this audit.  The following cases passed literal equality of exterior-support
sets:

```text
eta=RRRR: (k,m)=(1,1),(2,1),(1,2),(2,2);
eta=RRRL: (k,m)=(1,1),(2,1),(1,2);
eta=RLRL, LRLR, RLLR, LRRL: (k,m)=(2,2).
```

These are scratch controls only, not permanent computational certificates
and not proof input.  They support the possibility that the special-shape
lemma is true even though arbitrary carrier composition is false.

A related structural caution is that the one-leaf insertion map is genuinely
stateful.  For overlap `eta=LL`, insertion position `p=0`, the state

```text
E={(1,1),(1,2),(2,2),(3,3)}
```

acquires `(2,3)`, whereas the image of the empty state is only
`{(2,2),(3,3)}`.  Thus the insertion operator is not simply union with a
fixed packet; any repair must retain the carrier/overlap state.

## Proposed ledger changes

None without owner instruction.  Until the special-shape marked-train lemma
is independently proved, do not record the arbitrary-overlap two-walk
theorem or PGL as `proved/agent`.  Retain the existing exact bounded checks
at their stated `verified-computationally` scopes and describe the general
statement as open, not refuted.
