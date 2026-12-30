# Thread: faithful-coefficient

Status: dormant / legacy (last work 2026-07-14; primary FL1 and faithful-coefficient equalities subsumed by `op-invariance:31` for all rep-finite Artin algebras and `op-invariance:38` for finite-size annihilator-preserving equidistribution over arbitrary fields, including torsionless-finite algebras)
Active mode: none (dormant)
Last updated: 2026-12-30 (legacy & `op-invariance:38` sync)
Claim catalog: CLAIMS.md
Active state: none

## Owner direction

Prove FL1, the equality `f_Q^1(A)=f_S^1(A)` for every representation-finite
algebra, through the faithful relative AR-defect hypergraph.  The
trace/joint-kernel test is canonical; never substitute proper quotients or
submodules of a single candidate module.  Hereditary cases are controls, not
the target.  The per-orbit killer ballot conjecture is background only and was
explicitly judged not to warrant a full campaign; ordinary sessions may chip
at its endpoint/conservation lemma.  Do not reopen the parked radical-square-
zero residual sweep.  Log identities for other orientations and a direct
BIF--cone bijection remain owner-gated/parked as recorded below.

## Conventions

`A` is a basic finite-dimensional representation-finite algebra over a field;
QPA computations use right modules over `GF(2)`.  `ind A` is the set of
indecomposables, and quotient/submodule-closed subsets form `L_Q(A)` and
`L_S(A)`.  Put

```text
K_Q=ind Fac(injectives),       K_S=ind Sub(projectives),
m=|K_Q|=|K_S|,                r=|ind A|-m.
```

The faithful profiles are `F_Q(A;q)` and `F_S(A;q)`.  Their first faithful
coefficients are
`f_Q^1=[q^(m+1)]F_Q=|O_Q(K_Q)|` and
`f_S^1=[q^(m+1)]F_S=|O_S(K_S)|`, where `O(C)` is the one-point closed fringe.
`Gamma=End_A(sum ind A)^op`, and `B_Q`, `B_S` are its costable/stable
Auslander boundary quotients.  Cite notes by filename, never by forked legacy
memo number.

## Current theory map

All faithful coefficients agree for every representation-finite Artin
algebra by [op-invariance:31](../op-invariance/CLAIMS.md#31-quotientsubmodule-equidistribution)
([proof](../op-invariance/notes/2026-12-15-222135-quotient-submodule-equidistribution-artin-algebras.md), Section 7, `proved/agent`, no independent audit or owner
check). In particular the q^(m+1) coefficients agree, settling FL1
without any restriction on m or r. This follows by taking annihilator
zero. The proof uses periodic sorting and does not give a separate
relative hypergraph proof.

At level one, the exact relative AR-defect hypergraph, Auslander-corner
criterion, mesh identities, stable-dominator diagram, and one-inverse Green
deletion inequalities are built.  They calculate both sides faithfully, but
every natural pointwise/refined Q--S transport is chiral.  The only surviving
orbit-local pattern is equality and ballot dominance of killer counts on all
23 `GF(2)` controls; it remains an open background mechanism, not a theorem.

Hereditary faithful profiles have a complete Schubert/Bruhat description and
several exact product/bridge theorems, but those are controls and publication
packages.  A direct comparison of row and column minima in the embedded
factorization diagram remains a separate mechanism question. Simple
socle/top data, Green point labels and orbit-wise geometry lose information.

## Durable claims

The [catalog](CLAIMS.md) records the relative tests, exact formulas
and obstructions to refined comparisons.

## Current opportunities

| ID | Question | Current leverage | Exact obstruction | Best next discriminator |
|---|---|---|---|---|
| O2 | Find a tractable invariant of the full embedded stable-dominator/Green image diagram. | Claim 31 isolates partial spanning as the simple-data failure; claim 5 expresses every deletion by `2x2` Green minors. | Abstract socle/top constituents, multiplicities, and the full natural point signature all lose embedded-subspace incidence. | Track ranks of terminal composition images under the special Ringel-related `(p,t)` marking and seek a global row/column conservation law. |
| O3 | Decide the FL1-orbit ballot conjecture as a background mechanism. | Row 30 has killer equality and prefix dominance on every orbit of all 23 controls; adjacency transport confines sources to their orbit. | Strict alternation is refuted, other orbit-local marginals fail, and OGR/core content is refuted. | Prove or refute multi-charge conservation (T1 endpoint duel, T2 conservation, T3 cyclic orbits) without promoting it to a full campaign. |
| O4 | Find explicit faithful profile formulas for bound quotients beyond hereditary algebras. | Claims 15–22 give hereditary formulas. | The universal equality alone does not evaluate the coefficients. | Use claim 5 with the complete trace and joint-kernel core. |
| O5 | Finish the secondary type-D/publication package. | Row 21 gives exhaustive palindromicity data and the D-flow product through `D_7`; rows 19--22 have audited Schubert/bridge proofs. | Type-D smoothness and the D-flow product lack proofs; several historical machine scripts remain only in archived session scratchpads. | Prove the two-peel D-flow formula and match the exact Schubert literature before any status or novelty upgrade. |

## Corrections and durable obstructions

- The trace/joint-kernel criterion of claim 7 is canonical.  Testing only
  quotients or submodules of the candidate misses mixed generation with the
  faithful core; faithful is also strictly finer than sincere.
- Simple socle/top support and multiplicity do not determine the embedded
  stable-boundary coordinate ideals.  Claim 31's hereditary `D_4` witness
  has equal leaf counts but incompatible supports and many nonsimple minima.
- Ext, AR-sink, mesh-boundary, cone-boundary, Green-signature, tau, and
  orbit-graded pointwise transports are refuted on the recorded hostile
  controls.  Only the orbit-local killer marginal remains open, and owner
  direction keeps it a background mechanism.
- Equal faithful profiles do not imply isomorphic relative geometries.
  Ordinary quotient-category or `K_0` descent loses the ambient
  monic-approximation data, and the full faithful identity is equivalent to
  general OP rather than an FL1 reduction.
- Hereditary cases are controls for the relative mechanism.  The type-D
  smoothness/product package and its literature obligations retain their
  current unproved or computational statuses; archived session scripts are
  not repository certificates.
- Most computational evidence is over `GF(2)`.  Cross-thread coefficient
  inputs retain the exact field scopes and audit repairs of
  `op-invariance:7`; the corank-to-faithful induction remains in
  `threads/op-invariance/notes/2026-07-13-0332-codex-corank-to-global-four-outsider-euler-projection.md`.
- The radical-square-zero residual sweep remains parked; do not reopen it
  under this thread.
