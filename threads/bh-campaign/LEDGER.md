# Thread: bh-campaign

Status: dormant (owner status audit 2026-12-30; last work 2026-07-13)
Active mode: none (dormant)
Last updated: 2026-07-20T11:23:59+09:00 by codex
Claim catalog: CLAIMS.md
Active state: none

## Owner direction

Develop the structural and ranked combinatorics of `L_Q(A)` for
representation-finite `A`, including unimodality, strong Sperner, bottom
heaviness, palindromy, copoints, and supersolvability. The frontier is a map,
not a queue. The 2026-07-07 local BH assembly wall and the dead ends below remain
binding; OP itself belongs to `op-invariance`.

## Conventions

`A` is a representation-finite artin algebra, with split/algebraically closed
scope stated per module-theoretic claim. `L_Q(A)` is the lattice of
quotient-closed additive subcategories, identified with the closed sets of the
trace-top convex geometry on `ind A`. Write
`R_A(q)=sum_{C in L_Q(A)}q^{|C|}=sum a_kq^k` and `n=|ind A|`. Rooted circuits
`(T,z)` are cones when `|T|=1` and junctions when `|T|>=2`. BH means
`a_k>=a_{n-k}` for `k<=n/2`; palindromic means equality at all ranks.

## Current theory map

The module-side conjectures U, S, and BH remain open, but they are now known to
be genuinely representation-theoretic: all three fail for abstract convex
geometries, while the recorded module censuses have no counterexample. BH is
proved through level two; level three has an exact transport/species toolkit and
is reduced to Lemma L plus one R3 aggregate. Palindromy is exceptional and has a
necessary radical/socle obstruction plus a strong cyclotomic-product law.

The program also produced a second structural axis. Left-modular closed sets are
exactly union-compatible ones; quotient algebras give principal ideals and
lattice quotients; hence supersolvability descends to algebra quotients. Copoints
and lazy maximal submodules are linked by trace, with `lambda=mu` proved for
local indecomposables. In general, full equality has two independent residues:
copoint coatoms must be codimension-one top hyperplanes, and copoint traces
must absorb the radical; shallow-cover exclusion is only a route to the second.

## Durable claims

Exact statements, statuses, and evidence for 36 stable claim IDs are in
[`CLAIMS.md`](CLAIMS.md). Historical references to a ledger row mean the
claim with that ID in the catalog.

## Current opportunities

| ID | Question | Current leverage | Exact obstruction | Best next discriminator |
|---|---|---|---|---|
| O1 | BH at level three | Row 30 gives a complete corrected species/transport architecture. | Lemma L and the R3 local-mono aggregate; earlier sharp `(dagger)` and INT shortcuts are false. | Attack the pure-mesh both-epi statement or produce one certified failure; do not reopen the old local inclusion-exclusion assembly. |
| O2 | Full `lambda=mu` / lazy-maximal characterization | Rows 34--35 give the copoint dictionary, trace theorem, local case, and a large exact GF(2) control set. | Independently: a copoint coatom can fail to be a codimension-one top hyperplane, or its trace can fail to absorb the radical. | Test the coatom-hyperplane and radical-absorption conditions separately. Shallow-cover exclusion addresses only the second; valued-field scans must target one of these exact boundaries. |
| O3 | Classify supersolvable `L_Q(A)` | UC and QF turn the question into junction-digraph acyclicity stable under quotients; every known failure has a lollipop quotient. | No proof that every junction cycle descends to a lollipop quotient. | Seek a minimal junction cycle without such a quotient, or contract a general minimal cycle to the radical-cube lollipop pattern. |
| O4 | Characterize palindromic profiles | Radical/socle obstruction, rad-square-zero theorem, crossed-flow failures, and 278/278 cyclotomic evidence. | No mechanism forcing a palindromic profile's roots onto the unit circle. | Test/prove the cyclotomic converse in a new structural family; do not rerun covered corpora. |
| O5 | Module-side U and strong Sperner | Extensive exact data; abstract counterexamples show module structure is essential. NM is known insufficient. | No chain decomposition or module-realizability theorem excludes the abstract killers. | Build a quotient-compatible chain/flow mechanism or isolate the representation-theoretic obstruction to the minimal abstract witnesses. |
| O6 | BH at level four | `op-invariance:7` now gives independently audited bottom- and corank-four formulas at its exact scope. | OP compares Q with S across opposition; BH needs the same-algebra bottom-versus-top difference, with field and computational dependencies imported literally. | Independently derive the level-four BH difference from `op-invariance:7` and state its exact remaining sign problem. |

## Corrections and durable obstructions

- Level-three shortcuts sharp `(dagger)` and global INT are refuted.  The
  current boundary is claim 30's Lemma-L-plus-R3 reduction; do not restart
  the old local inclusion-exclusion assembly.
- Full `lambda=mu` has two independent residues: the coatom-hyperplane
  condition and radical absorption.  Shallow-cover exclusion addresses only
  the second, and pointwise `lambda=mu` does not imply that a module is local.
- The multiplicity-free-top and pointwise junction converses are refuted.
  Claims 21, 25, and 26 also lack complete durable certification and remain
  `unverified` until paired artifacts or independent checks exist.
- Self-injectivity, cycle shape, local step inequalities, normalized
  matching, and deletion minors do not force palindromy, BH, or strong
  Sperner.  The module class is not minor-closed, so local recursion leaks
  into abstract convex geometries where BH fails.
- Supersolvability/dependency and copoint packages partly predate this
  program.  Check the owner's earlier briefs before making novelty claims.
- Computations, especially `GF(2)` scans, retain their exact scopes and do
  not prove algebraically closed or arbitrary-artin statements.
- The earlier local BH assembly was parked as a route, not as this thread's
  status.  Do not resume it without a mechanism that crosses the recorded
  global/nonminor obstruction.
