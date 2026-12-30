# Thread: Algebras of finite waist type

Status: resolved (ARS P9 Artin criterion proved/agent, 2026-12-23; structural quiver classifications open)
Active mode: none
Last updated: 2026-12-23T11:54:52+09:00 by Codex
Claim catalog: [`CLAIMS.md`](CLAIMS.md)
Active state: none

## Owner direction

Study algebras with finitely many isomorphism classes of modules having
proper waists, including explicit structural classifications and examples
that explain how this property meets representation type.

On 2026-09-06 the owner authorized this dedicated thread and transfer of
the existing P9 claims, proofs, and supporting computations from
[`auslander-reiten-smalo-book-problems`](../auslander-reiten-smalo-book-problems/LEDGER.md).
The original book question remains in the
[ARS catalog](../auslander-reiten-smalo-book-problems/QUESTIONS.md#p9-finitely-many-modules-with-proper-waists).
The [union campaign](../auslander-reiten-smalo-book-problems/UNION-CAMPAIGN.md)
retains the campaign mandate and selection history. This thread owns the
waist mathematics and its subsequent records.

## Conventions

- A proper waist of M is a nonzero proper submodule comparable by
  inclusion with every submodule of M.
- An algebra has finite waist type when only finitely many isomorphism
  classes of finitely generated modules have a proper waist.
- Modules are left modules unless a computation specifies the opposite
  convention. Duality preserves the property and reverses the module side.
- Field assumptions are part of each claim. The quiver classifications
  use infinite fields. Finite rings pass by the length bound. The earlier
  constructible-set procedure uses algebraic closure.
- An algorithmic decision procedure and a structural classification are
  distinct results. All current proofs are `proved/agent`, without owner
  verification or a certified publication-novelty claim.

## Current theory map

The [general Artin criterion](notes/2026-12-23-115452-finite-waist-type-over-artin-algebras.md) solves ARS P9.
It constructs the simple-top and simple-socle lists recursively and checks
a linear map at one admissible extension for each possible waist and quotient.
On an infinite block each passing pair gives a unique marked class, and a
failure already produces a full residue-field family.
Structural classifications are established for radical-square-zero split
algebras and for finite acyclic path algebras over infinite fields. A short
corollary of known thin-module theory also gives the criterion for split
basic Schurian algebras; this is not asserted as a novel theorem. The two
earlier classified classes include connected wild examples of finite waist type.

The general test uses module data including the relations. The absence of parallel arrows and rectangles is necessary in the split
setting, but longer paths and their relations matter beyond radical square
zero. The diamond example in the structural notes records this limitation.

## Durable claims

The [claim catalog](CLAIMS.md) contains four independently useful results:

1. A finite Artin criterion and an alternative constructible-set dimension
   procedure over algebraically closed fields.
2. A separated-quiver classification and exact star-support count in
   radical square zero over infinite split fields.
3. A unique-directed-path and no-rectangle criterion for finite acyclic
   path algebras, with explicit representatives on tree supports.
4. For split basic Schurian algebras, absence of a four-arrow rectangle
   (not necessarily induced) is equivalent to finite waist type, as a corollary
   of known thin-module theory. Triangularity is unnecessary.

The original note filenames and proof dates are preserved. Supporting
records are under [`results/finite-waist-type`](../../results/finite-waist-type/),
with programs under [`experiments/finite-waist-type`](../../experiments/finite-waist-type/)
and local machine-readable outputs under
`data/finite-waist-type`.
The generic polynomial routines remain in
[`lib/constructible_sets.py`](../../lib/constructible_sets.py).

## Bounded discovery: a standard Schurian corollary

The [hypothesis and primary-source check](notes/2026-10-03-031604-schurian-waist-hypotheses-and-known-corollary.md)
resolves the earlier [candidate](notes/2026-10-03-030450-phenomenon-first-schurian-waist-dossier.md)
at proved/agent status as claim 4. For an infinite field and a split basic
Schurian algebra, finite waist type is equivalent to absence of arrows
s_i->t_j for i,j in {1,2} on four distinct vertices. The rectangle
need not be induced. Triangularity is unnecessary.

Waists force thinness; there are finitely many annihilator ideals; a
waist in the corresponding incidence quotient gives an ordinal-sum cut.
A connected side eliminates the known scalar-gluing parameters, while
two disconnected sides force a rectangle. The ingredients are established
thin-module theory, not a new classification mechanism. The exact
corollary's publication priority is unassessed.

The [GF(3) commutative-diamond check](../../results/finite-waist-type/commutative_diamond_thin_check.md)
remains finite calibration only. No new computation was used in the
hypothesis check. Long scalar-cycle families need not have waists, and
the unrestricted diamond explains why Schurianity matters. This bounded
novelty route is complete; the recommendation is to shelve further
development of this corollary. The owning program stays active and the
general criterion now applies beyond these quiver classifications.

## Current opportunities

- Determine how relations alter the path-algebra structural criterion and
  which parameter families survive them.
- Seek direct quiver descriptions of the linear tests for further classes.
- Compare the results with the announced 2025 D'Este--Kaynarca--Keskin
  Tütüncü manuscript if it becomes public, and deepen the novelty audit.
