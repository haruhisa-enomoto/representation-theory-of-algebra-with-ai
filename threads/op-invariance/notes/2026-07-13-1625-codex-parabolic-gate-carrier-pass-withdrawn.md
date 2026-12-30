Date: 2026-07-13 16:25 JST
Agent: codex
Type: correction

# Correction: the local common-output carrier does not yet prove the global parabolic gate lemma

## Corrected verdict

The pass verdict in
`2026-07-13-1615-codex-parabolic-gate-carrier-independent-audit.md` is too
broad and is withdrawn.  Consequently the full-proof verdict in
`2026-07-13-1620-codex-arbitrary-two-walk-independent-audit.md`, insofar as
it relies on that carrier composition, is not certified.

The rank-two `212` pairs in
`2026-07-13-1610-codex-parabolic-gate-local-carrier-addendum.md` are correct:
they reverse the overlap bit, retain the local exterior trace, and have a
common outgoing relative order.  What they do **not** prove is that the
paired incoming orders have marking-preserving lifts through an arbitrary
upstream comparator context.  The backward-induction paragraph in my 1615
audit silently assumed this missing lift.

Thus the parabolic gate lemma

```text
Sigma_m(F_w)=Sigma_m(E_u)
```

remains strongly and exactly verified on the bounded ORT scope of
`parabolic_gate_twowalk_certificate.py`, but the unbounded proof in Section
3 of `2026-07-13-1605-codex-parabolic-gate-two-walk-theorem.md` has a genuine
global-compatibility gap.  The arbitrary-overlap, arbitrary-arm two-walk
formula should be treated as unproved until that gap is repaired.

## 1. Exact rank-three obstruction to the claimed free composition

Work in `S_4` with conditional left-descent comparators.  Put the local
`212` tile after the upstream word `23`, so the context is

```text
23 . 212 = 23212.
```

At the boundary after the first two comparators, consider the paired orders

```text
1234 <-> 1324.
```

Their restrictions to the first three relative values are the local carrier
pair `123 <-> 132` from the `{a,h}` row of the `212` table.  Both members of
that local pair leave the tile in common relative order `123`, exactly as
the 1610 addendum states.

However their upstream lifts through the word `23` have different activation
traces.  Direct enumeration gives

```text
boundary 1234:
  input 1234, trace 00;
  input 1243, trace 01;
  input 1324, trace 10;
  input 1342, trace 11;

boundary 1324:
  input 1423, trace 01;
  input 1432, trace 11.
```

Hence the possible upstream traces are

```text
{00,01,10,11}              versus              {01,11}.   (1.1)
```

When the two upstream root slots are exterior markings, traces `00` and
`10` on the first side have no marking-preserving partner on the second.
This is already an exact `S_4` obstruction to the assertion that a local
common-output carrier pair can always be propagated backward while retaining
all earlier exterior roots.

The calculation uses the same convention as the ORT scripts: apply `s_2`
and then `s_3`, activating a letter exactly when left multiplication lowers
Coxeter length.  It is therefore a direct test of the conditional-comparator
claim, not a different sorting convention.

## 2. Location of the gap in the prior audits

The valid common-output statement says that replacing `123` by `132` at the
input of the active `212` tile leaves everything **downstream** unchanged.
My 1615 audit then said that one could move to the next upstream tile and
absorb the changed incoming order while preserving all earlier root bits.
Equation `(1.1)` shows that this does not follow: the upstream fragment may
have fewer marked preimages on one carrier state than on the other.

Equivalently, local equality of the projected `212` fibers is not a
congruence under arbitrary left context.  The three local involutions are
reversible only after the boundary order is supplied; they are not a
marked bisimulation for every comparator prefix.  Common outgoing order is
enough for right-context composition, not for the left-context composition
used by the proposed backward induction.

The same issue invalidates my assertion that several leaving strands can be
processed merely by declaring earlier roots to be downstream data.  A full
sorting network contains upstream exterior comparators whose admissible
activation patterns can depend on the paired carrier order.  Equality of
the one-tile traces, or even of every one-strand marginal, does not establish
equality of the joint exterior-support system.

## 3. What remains possible

The context `23212` refutes the **general composition principle**, not the
parabolic gate lemma itself.  The exact gate identity still has no failure
in the recorded scope

```text
all overlap orientations on e<=4,
0<=k<=2,                    1<=m<=2.
```

It is therefore plausible that the actual `L^m+eta` leftmost sorting words
have a special planar/nested shape excluding the bad upstream contexts, or
that several local mismatches cancel through a larger train relation.  A
repair must prove such a special-shape statement explicitly.  Sufficient
forms would include one of the following:

1. a marked bisimulation for the **complete** exterior comparator train,
   including its upstream boundary states;
2. a direct permutation-level bijection on full leaving-line ORT labels
   fixing every exterior root, not assembled from unconstrained local
   marginals; or
3. a Horn/peak-stem theorem showing that `F_w` and `E_u` induce the same
   complete exterior closure operator.

Until one of these is proved, `(PGL)` is an open marked lemma of essentially
the strength needed for the longer-arm factorization.  The formal factorial
calculation after `(PGL)` remains correct conditionally.

## 4. Relation to the earlier type-D atom

The caution in Section 4 of my 1615 note remains valid: the one-step
type-`D_n` parabolic product is unmarked and does not supply the missing
global carrier congruence.  The new `S_4` obstruction makes the distinction
sharper.  Length factorization and a correct rank-two local relation do not
automatically retain the joint root-selection data needed to compose a
longer leaving arm.

## Proposed ledger changes

None without owner instruction.  Do not record the arbitrary-overlap,
arbitrary-arm two-walk theorem as proved on the basis of the 1605--1620
notes.  Retain the exact bounded parabolic-gate certificate and the correct
one-step type-D theorem; list the unbounded parabolic gate lemma as open
pending a special-shape or full-train proof.
