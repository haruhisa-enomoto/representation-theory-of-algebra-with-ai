Date: 2026-07-13 16:15 JST
Agent: codex
Type: correction

# Independent audit of the parabolic-gate carrier: pass, with ordinary marked braid invariance explicitly excluded

## Verdict

I audited Section 3 of
`2026-07-13-1605-codex-parabolic-gate-two-walk-theorem.md`, together with
the boundary-state repair
`2026-07-13-1610-codex-parabolic-gate-local-carrier-addendum.md`.

The parabolic gate lemma passes after the 1610 addendum.  The rank-two table
does compose with the carrier boundary state and proves literal equality

```text
Sigma_m(F_w)=Sigma_m(E_u),
```

not merely equality of its cardinality or rank polynomial.  The important
qualification is that an ordinary same-input braid does **not** preserve the
marked exterior trace.  The proof instead uses the different-input,
common-output carrier relation isolated in the addendum.  A fixed zipper
order is enough for the theorem; no ordinary marked braid-invariance claim
is needed.

## 1. The local carrier check

For the leaving tile with word `212` and root order `(b,h,a)`, the exact
pairs are

```text
incoming 123 <-> 132,       exterior trace {a,h},
incoming 213 <-> 312,       exterior trace {a},
incoming 231 <-> 321,       exterior trace empty.
```

Each pair has three simultaneous properties:

1. the status of the overlap root `b` is reversed;
2. the literal kept subset of the exterior roots `{a,h}` is unchanged; and
3. all three conditional comparators exit in relative order `123`.

There is also a useful permutation interpretation which makes the carrier
visible.  In the three displayed pairs the smallest exterior value occurs,
respectively, in insertion positions `0,1,2`; its position is the same in
the two members of each pair.  Deleting that value leaves the two possible
relative orders of the overlap values.  Thus the table is precisely the
local congruence needed for the insertion maps `Theta_p`, not a coincidental
equality of three generating functions.

The missing fourth exterior trace `{h}` is harmless: no conditional input
order realizes it on either side.  Hence every actual category passing
through the tile lies in exactly one of the three reversible pairs above.

## 2. Why the pairings compose

Fix an exterior subset `T` on the leaving line and process a comparator
train from its output end toward its input end.  At a tile where the direct
zipper does not change the overlap bit, retain the same local state.  At a
tile where it changes `b`, use the unique pair above selected by the already
fixed local trace `T cap {a,h}`.

The two paired rows have the same outgoing relative order.  Therefore the
entire already processed downstream diagram—including every previously
fixed root bit and every global carrier constraint—can be left literally
unchanged.  The replacement changes only the incoming local order.  Moving
backward through the next tile absorbs that change in the same way.  At the
network input the accumulated change is simply a different Weyl-group
label, which is allowed because `Sigma_m` ranges over all ORT categories in
the given restriction fiber.

The three local pairs are involutive, so reversing the train gives the
inverse construction.  For every fixed literal exterior subset `T` this is
a bijection

```text
{categories over F_w with exterior set T}
  <->
{categories over E_u with exterior set T}.
```

Since an ORT category is the root set `E union T` itself, each side has at
most one category for fixed `E,T`; the bijection is exactly the two-way
admissibility assertion defining equality of `Sigma_m`.

For several leaving strands, use the planar downstream-to-upstream order of
the comparator trains.  The roots `a,h` in the active tile are the roots
meeting its exterior strand and are fixed by the pair.  Crossings wholly
inside the leaving arm never form the overlap bit `b`; after their part of
the diagram is downstream, the common-output property leaves their kept
status fixed.  Induction over the exterior strands therefore preserves the
joint exterior subset, not merely each strand's marginal projection.  The
same argument may then be repeated for the `k` deleted entering strands.

This is the global-compatibility point which was only asserted in Section
3.3 of the 1605 note and is made explicit by the 1610 addendum.

## 3. The necessary caution: same-input braid markings change

The usual `0`-Hecke braid relation by itself is insufficient.  With incoming
order `132`, the complete rank-two table gives

```text
K_121={a,b},                 K_212={a,h}.
```

After projecting to the exterior roots `{a,h}`, these are `{a}` and
`{a,h}`.  Thus a same-input `121 <-> 212` move changes the exterior trace.
What survives is the **relation between paired incoming states** in Section
1, because those pairs have a common outgoing order.

Accordingly, the final braid-order paragraph should be read as composition
of this reversible carrier relation, not as ordinary marked braid
invariance of activated or kept root slots.  In fact the theorem needs no
braid-order independence: choose one fixed planar zipper order and run the
backward train induction.  Any broader wording about ordinary marked braid
invariance is non-load-bearing and is superseded by the explicit carrier
relation of the 1610 addendum.

## 4. Relation to the earlier type-D factorization

The unmarked type-`D_n` lower-interval factorization in
`2026-07-13-1525-codex-arbitrary-overlap-one-step-tbi.md`, repaired in
`2026-07-13-1107-codex-arbitrary-overlap-dn-proof-independent-audit.md`,
does not by itself prove this marked congruence.  Its decomposition

```text
[1,x_n]  ->  {a in W^J:a<=v} times W_J
```

retains length and the standard parabolic inversion data, but the literal
ORT kept-root set is read from the complement of a leftmost sorting
subword.  Those markings are not the standard inversion set of the lower
label `w_0u`.  In particular, if the `W_J` factor literally fixed the
restriction to one maximal line, the other one-step restriction fiber would
be the constant chain `[e+2]_q`; mixed overlaps have explicitly nonconstant
one-step fibers.  Hence the type-D product was an unmarked atom and could
only motivate, not supply, the composable statement.

The new proof genuinely adds the missing information: the `Theta_p`
insertion position is the carrier coordinate, and the `212` table shows
that the leaving exterior trace is constant along that carrier relation.

## 5. Final status

With the 1610 local-carrier addendum and the interpretation above, Section 3
passes.  The factorial calculation after the parabolic gate lemma is then
formal and was not re-audited here.  The exact bounded ORT certificate in
`parabolic_gate_twowalk_certificate.py` is consistent with the proof but is
not used as proof input.

## Proposed ledger changes

None without owner instruction.  If the arbitrary-overlap two-walk theorem
is later recorded, cite the 1605 proof, the 1610 carrier addendum, and this
audit; describe the load-bearing local mechanism as a reversible
different-input/common-output carrier relation, not ordinary marked braid
invariance.
