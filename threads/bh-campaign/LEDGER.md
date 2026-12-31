# Thread: bh-campaign

Status: dormant (owner status audit 2026-12-30)
Active mode: none (dormant)
Last updated: 2026-12-31T18:38:14+09:00 by Codex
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

The module-side conjectures U, S and BH remain open in general. In split
representation-directed finite type, the reversed Bruhat formula gives
BH in all ranks and a Kazhdan–Lusztig test for palindromy. In finite
Coxeter type this also proves the cyclotomic converse. For self-injective
algebras over an algebraically closed field, palindromy is equivalent to
the Nakayama property. The distributive case, hereditary type A and
radical-square-zero algebras with separated paths are Peck over an
algebraically closed field. The lollipops admit symmetric chains.

Copoint traces always contain the radical, with semisimple isotypic
quotient. Only its multiplicity remains to control. Claim 35 proves
`lambda=mu` for split directed finite type, representation-finite special
biserial algebras and the stated Loewy-length-two case. The general
extension to infinite type fails. Left-modular closed sets are exactly
union-compatible ones. Supersolvability descends to algebra quotients. The lollipop converse
is false. Claim 36 gives a family of loopless, quotient-minimal obstructions
of unbounded size, even with radical cube zero.

The third bottom coefficient is restored by annihilator factors (Claim 30).
The original list of supports was false. Claim 37 evaluates the fourth
difference using the residual top supports of at most three nonprojectives.

## Durable claims

Exact statements, statuses, and evidence for 37 claims are in
[`CLAIMS.md`](CLAIMS.md). Historical references to a ledger row mean the
claim with that ID in the catalog.

## Current opportunities

| ID | Question | Current leverage | Exact obstruction | Best next discriminator |
|---|---|---|---|---|
| O1 | BH at level three | Row 30 gives a complete corrected species/transport architecture. | Lemma L and the R3 local-mono aggregate; earlier sharp `(dagger)` and INT shortcuts are false. | Attack the pure-mesh both-epi statement or produce one certified failure; do not reopen the old local inclusion-exclusion assembly. |
| O2 | Full `lambda=mu` in algebraically closed finite type | Claim 35 gives radical absorption and several positive classes. | Only a repeated simple in a copoint quotient could obstruct equality. | Exclude multiplicity above one in the remaining nondirected cases. |
| O4 | Palindromy and cyclotomy | Claims 21 and 28 give the self-injective classification and directed criterion. | The cyclotomic converse is proved for directed algebras with finite ambient Coxeter group. | Address the remaining cases without revisiting the closed sweeps. |
| O5 | Module-side U and strong Sperner | Claims 7 and 9 prove Peckness in the stated families. Claim 2 gives upper-half monotonicity in the directed case. | The general module case lacks a chain or flow theorem. | Use the weak-order comparison or module-specific chain partitions where applicable. |
| O6 | BH at level four | Claim 37 gives the exact difference and cancels every singleton contribution. | The remaining sign is inequality (4) in [the difference formula](notes/2026-12-31-183756-fourth-rank-difference-and-top-supports.md). | Compare the pair and triple contributions with the residual positive terms. |

## Corrections and durable obstructions

- Level-three shortcuts sharp `(dagger)` and global INT are refuted.  The
  current boundary is claim 30's Lemma-L-plus-R3 reduction; do not restart
  the old local inclusion-exclusion assembly.
- Only the hyperplane condition remains for copoint traces. Pointwise
  `lambda=mu` does not imply locality. The infinite-type failure of
  claim 35 concerns a particular indecomposable.
- The multiplicity-free-top and pointwise junction converses are refuted.
  Claims 21, 25 and 26 now have direct proofs. These do not certify
  historical numerical sweep statistics.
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
