# Thread: enumeration

Status: dormant (owner status audit 2026-12-30; legacy results updated 2026-12-31)
Active mode: none (dormant)
Last updated: 2026-12-31T17:54:11+09:00 by Codex
Claim catalog: CLAIMS.md
Active state: none

## Owner direction

Develop exact counting formulas, recurrences, generating functions, bijections,
and graded refinements for the subcategory-lattice objects of this repository
over natural classes of algebras.  The central families are all orientations of
Dynkin types, linear and cyclic Nakayama families with general admissible
relations, and comparably broad structured classes.  This thread owns counting;
structural theory stays in its originating thread.

The owner excludes rad-squared-zero-only enumeration programs, a quiver-free
CFY-distributivity route, and isolated single-algebra targets.  Known linear
type-A formulas are calibration anchors, not targets to rederive.  The approved
mandate is `2026-07-12-1945-claude-program-mandate.md`.

On 2026-08-11 the owner created `type-a-pretorsion-combinatorics` for the
publication-oriented type-`A_n` synthesis: graded pretorsion enumerators,
orientation-spectrum mechanisms, the coefficientwise bipartite-extremality
problem, and the now-proved minimum-middle `n!` theorem there.  This thread retains
the enumeration infrastructure, its existing primary claims and data, and
counting problems outside that focused type-A program.

## Conventions

- Algebras are basic, finite-dimensional, and representation-finite unless a
  row says otherwise.  `L_Q(A)`, `L_S(A)`, and `L_I(A)` are respectively the
  quotient-, submodule-, and image-closed additive subcategories; `PT(A)` is
  the set of pretorsion theories.  Rank polynomials are graded by the number of
  indecomposable isoclasses.
- Linear type-A interval coordinates use row-prefix vectors `beta`, column
  vectors `alpha`, and intervals `M[a,b]` as in pretorsion-partner note
  `2026-07-11-1810`.  Cyclic Nakayama modules are uniserial arcs `M(a,j)`.
- “Conditional on PT-row-1” means conditional on pretorsion-partner durable
  claim 2 (claim 1 before 2026-10-07), the exact pretorsion criterion.
- Membership in `L_Q(A)` uses the full condition
  `ind Fac(add C)=C`; checking quotients of individual indecomposables is not
  sufficient.
- `|G_{2m}|` denotes unsigned Genocchi numbers (OEIS A110501), median
  Genocchi numbers use A005439, and `Cat(W)` denotes the generalized Catalan
  number.

## Current theory map

Arbitrary Kupisch series now admit [partner boxes and transfers](notes/2026-12-31-174925-pretorsion-transfer-for-arbitrary-kupisch-series.md)
for pretorsion, torsion and distinct minimum partners, and a
[decreasing-length transfer](notes/2026-12-31-174925-cyclic-image-quasipolynomials-and-permutation-cells.md) for image-closed supports.
In the homogeneous cycle on n vertices the image count has degree 2n−1
on each residue of the Loewy length k modulo n, from the start.
The two- and three-vertex formulas, the permutation interpretation
(A087035 at **k+1**) and both cyclic companion identities are proved/agent.

For D_n, [shortest AR paths](notes/2026-12-31-175411-type-d-coranks-by-shortest-ar-paths.md)
give agreement with the squared Weyl polynomial below corank n−1.
At n−1 each directed diameter costs n−1. This proves the general
corank-two and -three laws and explains the corank-four variation in
D₅. A [common recurrence](notes/2026-12-31-175411-dynkin-transfer-for-image-closure-and-pretorsion.md)
counts both image-closed supports and pretorsion pairs in all Dynkin types.

The existing type-A orientation spectra are therefore inputs to
`type-a-pretorsion-combinatorics`, rather than an independent census target
here.  New type-A computation belongs here only when it improves reusable
enumeration infrastructure or supplies a controlled cross-family
discriminator requested by that program.

## Durable claims

Exact statements, statuses, and evidence for 28 claims are in
[`CLAIMS.md`](CLAIMS.md). Historical references to a ledger row mean the
claim with that ID in the catalog.

## Current opportunities

The five listed counting targets O1, O2, O4, O5 and O7 have answers
in Claims 6, 9–10, 18, 26 and 28. The alternating type-A conjecture
(Claim 11) belongs to the type-A program.

## Corrections and durable obstructions

- ID 8 corrects the former “C1 resolved as literature” wording: the
  recurrence is checked literature, but the AIR convention bridge remains
  unverified.  Do not transfer `proved/literature` across that bridge without
  an exact source audit.
- The July interpolation alone did not prove the cyclic formulas. Claim
  18 supplies a degree bound without a stabilization assumption and
  corrects the permutation-size shift.

- For ID 14, born-dead-free representatives, size vectors, and prefix-branching
  parameterizations were tested and refuted.  Full join closure still has one
  residual configuration, but it is no longer a dependency: the exact
  parent/last-column crossing-code recursion proves the factorial theorem and
  its Stirling refinement directly.
- `Lambda`-defect orientation invariance is refuted by mixed versus bipartite
  `D_4`.  Likewise, “one depth-two chain per partner edge” is false: hub edges
  can spawn two and other edges none.  Claim 26 bypasses the chain count.
- T2 chains in the corank-three taxonomy are possible in principle (a
  projective-to-injective boundary seed); their absence in the initial six
  datasets was not a theorem.
- The cyclic trace conjecture C2 and the constant-Loewy torsion recurrence C1
  are no longer frontier items: ID 9 proves the former, while ID 8 identifies
  the latter as literature subject to its explicit bridge caveat.
- The linear type-A Genocchi, Bell, and median-Genocchi formulas are closed
  calibration targets.  Do not start a new derivation of them.
- Owner exclusions are durable: no rad-squared-zero-only program, no
  quiver-free CFY distributivity route, and no isolated algebra as the target.
