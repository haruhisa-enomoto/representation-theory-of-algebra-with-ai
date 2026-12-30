# Nasr-Isfahani proof withdrawal and the missing cover transfer

Date: 2026-08-10T10:35:43+09:00
Agent: codex

## Question audited

Does Alireza Nasr-Isfahani, *Semibricks and Brick-finite algebras*,
arXiv:2511.12198, currently prove Enomoto's conjecture that every
brick-infinite finite-dimensional algebra admits an infinite semibrick?  If
not, what exact step disappeared from the claimed proof?

## Version status

The official arXiv record at <https://arxiv.org/abs/2511.12198> lists:

- v1, 15 November 2025;
- v2, 16 February 2026, withdrawn; and
- v3, 1 July 2026, the current version.

The v1 abstract says that the paper proves Enomoto's conjecture, and v1 source
lines 519--534 state Theorem T8 with brick-finiteness equivalent to every
semibrick being finite.  Current v3 source lines 149--153 instead say
explicitly that the conjecture remains open.  The current abstract no longer
claims a proof.

## Exact change in the argument

The v1 proof uses two valid-looking characterizations:

1. no infinite semibrick is equivalent to no infinite ascending chain of wide
   subcategories (v1 Theorem T4); and
2. no infinite semibrick is equivalent to finite ordinary upper-cover sets in
   the complete lattice `tors A` (v1 Theorem T7).

Its Theorem T3 then attempts to deduce brick-finiteness from those two
conditions.  In the proof, after passing to the kappa order on widely
generated torsion classes, it asserts that if one element has infinitely many
kappa-upper-covers, then some torsion class has infinitely many ordinary
upper covers.  This assertion appears at v1 source lines 408--415, without a
construction or cited theorem identifying the two cover relations.

Version 3 removes this transfer.  Its revised Theorem T3 assumes finiteness of
kappa-upper-covers directly (v3 lines 429--438), while v3 Corollary T9 retains
only the equivalence between finite semibricks, the wide ascending-chain
condition, and finiteness of ordinary torsion-lattice upper covers (lines
539--547).  Separately, v3 Theorem T8 characterizes brick-finiteness by
kappa-cover finiteness, already at the zero object (lines 569--583).

Therefore the current source separates exactly the two properties that v1
silently joined:

```text
ordinary upper-cover finiteness in tors A
        ?
        v
kappa upper-cover finiteness in the widely generated part.
```

The missing arrow is not a merely bibliographic issue: it is a concrete
mathematical form of Enomoto's conjecture.

## Relation to compact torsion classes

Current v3 also records that finite semibricks correspond to finitely
generated (compact) torsion classes, while arbitrary semibricks correspond to
widely generated torsion classes.  Hence Enomoto's conjecture can be expressed
as follows:

```text
if every widely generated torsion class is compact,
then every torsion class is compact.
```

This formulation gives a natural interface with Asai's conjecture that
bicompact torsion classes are functorially finite, but no implication between
the two conjectures is asserted here.

## Canonical implications

- Treat arXiv:2511.12198v3, not v1, as the current mathematical state: the
  conjecture is open.
- Do not reuse the v1 kappa-cover/ordinary-cover transfer without a new proof.
- The transfer problem and the compact reformulation are the first shared
  attack points for the new infinite-semibrick/bicompact campaign.

