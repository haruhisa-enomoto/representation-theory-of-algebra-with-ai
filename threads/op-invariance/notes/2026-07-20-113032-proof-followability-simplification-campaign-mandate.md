Date: 2026-07-20T11:30:32+09:00
Agent: claude
Type: synthesis
Strand: representation-directed OP proof simplification
Campaign: proof-followability simplification campaign

# Mandate: simplify the claim-124 proof so the argument is easy to follow

## Authorization

The owner launched this campaign in conversation on 2026-07-20: the
representation-directed graded OP theorem (claim 124) is settled at
`proved/agent`, but its current write-up is about thirty pages of LaTeX; the
goal is to simplify the proof so that the argument can be followed easily.
The owner confirmed alignment on two points before launch: the target is the
mathematical argument itself (claims/notes level), with the human-facing TeX
rewritten afterward as a consequence; and this is not re-entry into the
universal OP campaign.

## Exact target

Produce a materially simpler, complete proof of the exact claim-124 theorem:
basic finite-dimensional representation-directed algebras over an
algebraically closed field, the graded quotient-closed/submodule-closed
equality, the explicit Bruhat formula, and the sorting-lattice description.
Simpler means: fewer load-bearing constructions, shorter dependency chains,
and each remaining hard step isolated and checkable.  A rewrite of
`representation-directed-graded-op-categorical-proof.tex` from the simplified
architecture is the final deliverable of this campaign (unlike the 2026-07-18
campaign, whose mandate excluded TeX work).

## Scope and constraints

- No theorem-scope change, no universal OP work, no status upgrade: claim 124
  remains `proved/agent` unless the owner checks it.
- The recorded corrections and false shortcuts are binding: no arbitrary-word
  sorting positivity, no global repetition-quiver embedding, no BGP
  sink-admissibility, no bounded braid moves, no selected-block-only
  witnesses, no inherited-Hom-for-factor-Hom substitution.
- The 2026-07-18 campaign's negative results remain binding; a new route must
  identify the new structure it uses.
- Candidate mechanisms are tested against the standard control battery
  before proof investment and before any canonical-state change.

## Route registry at launch

1. **Incremental antimatroid architecture** (primary).  Both closure families
   are increasing-shelling families on the same ordered ground set:
   quotient-closed complements satisfy the per-position condition "X_x is not
   a quotient of an object of add of the earlier kept modules" (elementary),
   and Armstrong-sorted supports satisfy the per-position suffix condition.
   The whole bridge then reduces to a one-step increment equivalence at a
   common sorted base D_0 with a new top position m.  Candidate ingredients:
   (a) an elementary trace/projectivity lemma identifying "no epi from kept"
   with nonvanishing factor-Hom from a deleted original projective;
   (b) claim 127's factor realization for the reduced case;
   (c) a knitting/mesh-ancestry construction of the epi in the nonsorted
   case, replacing the claims-123 transport identity;
   (d) a positivity statement for the original-projective row sum of
   K_{D'D'}^{-1} at the new column, for sorted reduced D'.
   If this lands, the mixed-basis operator, the restricted-Yoneda lifting
   lemma, the right adjoint, the dimension wall, and the first-divergence
   transport all leave the main proof.
2. **Fallback: presentation-level compression** of the existing claims
   126/127/123 architecture in incremental form, keeping the transport
   identity but specialized to last-letter cancellation.

## Completion contract

The campaign reaches a resolved checkpoint only when either route yields a
complete proof of the exact old statement with all interfaces, verified on
the control battery, recorded in a permanent note with synchronized claims
and ledger, and rendered in the rewritten TeX; or when both routes face a
precise recorded obstruction, in which case the strongest partial
simplification and its exact residual are recorded and the owner receives an
honest handoff.  Bounded computations remain convention checks, not evidence
of generality.

## Return conditions

Return to the owner on completion, on a genuine owner dependency (for
example a decision about replacing the current TeX artifact), or if both
routes collapse to equivalent-difficulty reformulations of the existing
transport identity.
