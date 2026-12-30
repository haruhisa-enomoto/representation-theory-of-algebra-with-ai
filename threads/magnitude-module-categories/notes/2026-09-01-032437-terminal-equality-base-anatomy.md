# The terminal-equality base: exact shape of the last equality gap

Date: 2026-09-01T03:24:37+09:00

Agent: Claude (Fable 5)

## Scope and status

With the one-step lift a theorem (Claim 92), the equality half of
Conjecture A reduces along the rejection chain to its terminal
algebra.  This note pins down exactly what remains there.  Analysis
only; no new theorem.

## The base statement

Let `A0` be the terminal algebra of the Drozd–Kirichenko chain
(representation-finite, no nonsimple projective-injective), with
`chi(A0) = n(A0)`.  By Claim 30's surplus formula

```text
chi - n = E_1 - ell - E_3 = sum over three-meshes of (q_X - p_X - 1),
```

equality says the signed type-counts cancel.  IF the inequality
strand's strictness holds (`E_3 > 0` forces `chi > n`), equality
forces `E_3 = 0`: every almost split sequence of `A0` has at most
two middle summands, and then `E_1 = ell` exactly (one-meshes are
matched with arrows into projectives).  The base then needs:

**Base lemma (open).**  A representation-finite algebra with no
nonsimple projective-injective and every almost split sequence
having at most two middle terms is special biserial.

Then `A0` special biserial lifts up the chain by Claim 92, giving
"equality implies special biserial" outright.

## Where the danger sits: nonstandard algebras

The base lemma is where the classical nonstandard subtlety lives.
In characteristic 2 there are representation-finite algebras that
are NOT special biserial but share their AR quiver with a standard
special biserial form; they satisfy the mesh bound `alpha <= 2`.
Conjecture A requires them to have `chi > n`, so the base lemma as
stated above CANNOT be proved from the AR quiver alone — `chi` must
see the Hom-structure difference between a nonstandard algebra and
its standard form.  The cover-free constraint bars the usual
standard-form/covering dichotomy, so the base needs either:

1. a direct cover-free argument that `alpha <= 2` plus no nonsimple
   projective-injective plus NON-special-biserial forces a strict
   Hom-surplus (`chi > n` even though the mesh census is balanced),
   i.e. the surplus formula's derivation must be audited for where
   it uses standardness — if `chi - n = E_1 - ell - E_3` itself is
   AR-quiver-only, then equality + `E_3 = 0` is CONSISTENT for a
   nonstandard algebra and the conjecture would be FALSE unless
   nonstandard algebras always retain a nonsimple proj-inj or a
   three-mesh somewhere along their rejection chain; or
2. a proof that nonstandard algebras never reach this terminal
   configuration (e.g. their rejection chains always terminate with
   a three-mesh: plausible, since the nonstandard family is built
   on quaternion/dihedral-type local algebras whose terminal data
   may be constrained), which would make the base lemma true as
   stated.

AUDIT FLAG: Claim 30's formula was proved cover-free from mesh
exactness and Euler counts, so it IS AR-quiver-only... no: `chi`
is defined through Hom-dimension sums, and the derivation uses
additivity on almost split sequences, which is Hom-level and holds
for any rep-finite algebra, standard or not.  So the formula holds
for nonstandard algebras too, and route 1's consistency question is
sharp: does some nonstandard algebra have all mesh types balancing
to zero?  This is CHECKABLE: the nonstandard rep-finite algebras of
smallest rank (Riedtmann's char-2 examples) have computable
terminal chains.  A qpa experiment deciding whether any nonstandard
algebra reaches a balanced terminal state is the decisive next
computation for the equality half.

## RESOLVED for m <= 4 (same night)

Note 2026-09-01-034232-nonstandard-strict-surplus.md computes
`chi = 3m - 2 > m` for the nonstandard types with m = 2..5 (and
the m = 2 standard partner).  Route 2 is realized: positive surplus
is DK-invariant, so these algebras never reach a balanced terminal
state and never enter the equality induction.  The residual base
work is the strictness statement plus the general-`m` mesh census.

## Canonical implications

- The equality half now has exactly two mathematical residues: the
  strictness statement (shared with the inequality strand) and the
  base lemma above, whose danger is concentrated in the char-2
  nonstandard family.
- Everything else in the equality half is proved: DK preservation
  (verified), the one-step criterion (BHK, verified), Butler–Ringel
  middles (proved), tower exclusion (Claim 92, proved).
