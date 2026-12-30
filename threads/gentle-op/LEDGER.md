# Thread: gentle-op

Status: dormant / legacy (last work 2026-07-14; campaign target subsumed by `op-invariance:31` for rep-finite Artin algebras and `op-invariance:38` for finite-size equidistribution over all gentle algebras over fields)
Active mode: none (dormant)
Last updated: 2026-12-30 (legacy & `op-invariance:38` sync)
Claim catalog: CLAIMS.md
Active state: none

## Owner direction

Prove graded OP, or failing that weak OP, for every representation-finite
gentle algebra over an algebraically closed field.  Any certified graded-OP or
weak-OP counterexample among representation-finite algebras completes the
campaign immediately, even outside the gentle class.  Use gentle-specific
structure; do not turn this into a second general-OP campaign or extend the
closed gentle census merely for more positive evidence.  A proper subclass
theorem, bounded verification, or target-strength reformulation does not
complete the campaign.  Mandate:
`2026-07-12-0743-codex-campaign-mandate.md`.

For a counterexample preserve a note, machine-readable certificate in
`data/gentle-op/`, and re-verification script in `experiments/gentle-op/`.

## Conventions

`A=kQ/I` is basic, finite-dimensional, representation-finite, and gentle in
the standard bound-quiver sense; `k` is algebraically closed unless a narrower
computational field is stated.  Modules are **right** modules and
`n=|ind A|`.  `C⊆ind A` is quotient closed exactly when
`ind Fac(add C)=C`, so quotients of direct sums—not only individual modules—
are load-bearing; submodule closure is dual.  Write

```text
R_Q(A;q)=sum_{C in L_Q(A)} q^|C|,       R_S(A)=R_Q(A^op)
```

where the second equality is only the trivial duality half.  Both closure
systems are convex geometries.  `[r]_q`, `[r]!_q`, and `Gauss(a,b)` have their
standard meanings.  ORT grades by the missing set, so
`|C_w|=N-ell(w)`.  For strings, occurrences are retained when a vertex or
isomorphism class repeats.  Cite notes by filename, never by legacy memo
number.

## Current theory map

Graded and weak Gentle OP follow from [op-invariance:31](../op-invariance/CLAIMS.md#31-quotientsubmodule-equidistribution)
([proof](../op-invariance/notes/2026-12-15-222135-quotient-submodule-equidistribution-artin-algebras.md), `proved/agent`, no independent audit or owner check).
The same applies to all representation-finite string algebras. This is
a consequence of the universal campaign. The specific gentle constructions
below retain their own scopes.

Graph-map images turn quotient closure into collective peak-occurrence
coverage, and submodule closure into collective valley-occurrence coverage.
Maximal-string restriction gives an inverse-limit model with full overlap
contraction. Non-hit port halfspaces give positive formal-context normal
forms. These retain direct-sum generation and transpose locally under
opposite reversal.

The local campaign proved an infinite two-parameter family inside tilted
Dynkin type `A` by a two-axis `(Z,K)` crossing identity.  Later work in the
OP thread adds unbounded terminal-overlap lines, terminal chains and fans,
the corrected three-line source class, and equioriented double-fork families
(claim 1). These results give more explicit class formulas.

The first campaign phase also establishes a sharp negative boundary.  Scalar
or bounded local transfer loses repeated `A_3/A_2` data; even complete
single-line `A_3` states have incompatible reversal ranks; leaf and terminal-
ear interfaces have unbounded remote-port memory.  A viable continuation must
therefore perform cancellation only after several lines or the complete
global path response are retained.

## Durable claims

The [catalog](CLAIMS.md) records the occurrence models, formulas and
counterexamples to finer transfers. The [computational survey](../op-invariance/notes/2026-08-08-224243-computational-op-verification-status.md)
retains the bounded census scope.

## Current opportunities

A direct transform on the full maximal-string or non-hit model remains
a separate structural question. Claims 9–11 give the inputs. Reversal
on individual lines or individual contexts need not work. The numerical
equality for tilted type A, cluster-tilted type A and radical-cube-zero
gentle algebras is already included in the universal theorem.

## Corrections and durable obstructions

- `L_Q(A)` is not the biclosed-string/torsion-shadow lattice: the 13-string
  crossing has 504 Q-closed subcategories and 516 biclosed sets.  Swapping
  dual dissections realizes Koszul duality, not `A^op`.
- No scalar six-state turn gauge exists.  Sink/source `A_3` kernels have ranks
  6 and 3 over `Q(q)`; their naturally reachable incoming/outgoing message
  spaces still have dimensions 6 and 3, including at `q=1`.
- Restoring the complete 24-state `A_3` boundary does not repair a linewise
  gauge: the `RRL` and `LRR` `A_4` kernels have ranks 18 and 8 over `Q(q)`
  and at `q=1`.  Adjacent crossings require a joint square over a repeated
  common `A_2`.
- Bounded/nested leaf memory is impossible for admissibility-complete transfer.
  Alternating hereditary `A_{2r+1}` supplies `r-1` independently testable
  remote valley ports.  This does not refute cancellation after the full
  response is summed.
- Tilting, heart mutation, and derived equivalence do not preserve `R_Q`.
  The exact mixed-sector wall-crossing formula is target-strength at the last
  step; arbitrary-context relation removal remains unproved.
- Fixed positive-root-window inversion traces are complement-closed and hence
  palindromic, while the tilted crossing profile is not.  Do not revive this
  route from the accidental radical-square-zero `A_3` coincidence.
- Top--socle block incidence can contain unbounded 2-connected Ferrers cores,
  and factor-leaf pruning may have no first move.  Vertex factors alone discard
  the Horn boundary response.
- `J^3=0` matching does not make live turns independent, and literal formal-
  context transpose already fails on hereditary `A_3`.  Seriality/Nakayama is
  the positive boundary for the simple product-of-chains transpose.
- Cluster-tilted terminal-ear deletion does not give a fixed finite state;
  self-oppositeness and triangle-count/derived-invariance shortcuts are both
  refuted.
- All relevant `op-invariance` dead ends remain binding: no elementwise or
  functorial bijection, no pointwise maximal-string contraction, no
  single-brick deletion layer, no scalar local-uncrossed nerve beyond the
  proved terminal subclasses, and no abstract-convex-geometry-only proof.
