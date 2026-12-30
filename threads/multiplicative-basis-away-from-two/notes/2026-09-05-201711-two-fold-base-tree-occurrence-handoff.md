# Two-fold-base tree occurrence: handoff to the mathematical worker

Date: 2026-09-05T20:17:11+09:00
Agent: Codex
Status: open — load-bearing occurrence data missing; no counterexample established

## Scope and stop

The owner-authorized bridge repair is now Lean checked, including its exact
ordinary-side conclusion and the full nondeep bridge forest; see the
compiled checkpoint
and commit `f30e99ad`. This handoff does not reopen that repair.

The next attachment is Proposition `prop:6-3`, Step 4: a bridge component
contains at most one completed-fold base. The owner explicitly requires the
formalization worker to record and stop at a nonroutine mathematical gap.
The source-occurrence compression already recorded in the
uniform-tree note
is now the active obstruction. Formalization stops here; no new repair is
attempted by this worker.

## Frozen source and exact obligation

Source: frozen
`body.tex`
at commit `c819ea6ddf18035264ca54f737d5c03277c25bcf`, lines 3942–4011.

Assume a minimal directed bridge path `x₀→⋯→x_m`, `m≥1`, with completed
folds at the two endpoints. Cut each simple fold cycle at a nonbase vertex,
giving two full return segments at each end. The bridge rays and base loops
are ordinary arrows. The claimed contradiction should follow from these
data and the previously established fold support and interlaced no-loop
properties, not from an assumed occurrence or from the desired one-base
conclusion.

The frozen display puts all separated copies `x_i⁻,x_i⁺` in a central
chain and attaches a direct leaf plus a length-two branch at each outer
endpoint. It then assigns weight two to that chain and weight one to six
extra vertices. The zero Tits-value calculation for this abstract tree is
correct and already Lean checked for every path length.

The missing step is constructing the functor from that source:

1. Lines 3958–3983 say that one fold segment gives a direct leaf and the
   other a length-two branch, but do not specify the orientations, the
   images of the six occurrence vertices, or the two arrow values on either
   length-two branch. A single full segment does not specify two arrows
   and an intermediate occurrence object.
2. Lines 3985–3991 give useful factorization exclusions. Without the
   preceding assignments one cannot match them to **every** common-source
   or common-target pair in the source, as required by Lemma `lem:3-4`,
   lines 1015–1051. Duplicating a base loop at the same source or target
   would not work: its identity factorization is not excluded.
3. Lines 4007–4010 assert all source-path survival and transfer to a
   quotient. The intended target and, if a proper quotient is used, its
   ideal and the relevant survival equations must be specified. The
   abstract zero Tits value alone does not supply a cleaving diagram.

There is a useful provenance warning, not an accepted substitute proof:
the older
[one-anchor note](2026-08-27-063811-bridges-form-one-anchor-paths.md), Section 3,
speaks of attaching at an **inner** spine vertex and a length-two arm
through an **outer** spine vertex; its weight-two path is the path between
the trivalent vertices. The frozen diagram instead labels the trivalent
vertices by the outer separated endpoints and adds six vertices beyond
the full separated chain. These descriptions need to be reconciled by an
explicit occurrence map. No corrected graph or argument is asserted here.

## Available formal inputs

Under the established mild, split-basic, representation-finite manuscript
setting over an infinite field:

- `Bridge.exists_exact_ordinary_literalReplacement` supplies the ordinary
  connector, ordinary endpoint loops, both exponents one, zero reverse Hom,
  and the original contour up to side exchange.
- `Bridge.nondeepRayCollection` contains all nondeep bridge connecting rays;
  `nondeepRayCollection_isAcyclic` proves its forest property. Existing
  A17/A23 collection results exclude common sources, common targets,
  parallel distinct rays, opposite arrows and directed cycles.
- `CompletedFold` is the explicit completed-fold input, with its proper
  segment fullness and no-loop/no-chord conditions. The desired Step-4
  theorem may take completed folds as inputs; deriving every completed
  fold from a raw fold is a separate remaining assembly task.
- `BridgePathTwoFoldBases.quiver_representationInfinite` verifies the
  currently encoded bipartite tree uniformly. `RelativeData` records an
  occurrence-object map, relative-arrow values and common-endpoint object
  separation. `RelativeData.false_of_isRepresentationFinite_algebra`
  derives the contradiction once these data are supplied.

The latter interface is sufficient, not mandatory: a justified correction
of the source graph, orientation, or proof route can replace it. The
mathematical worker need not force an invalid occurrence into the existing
Lean structure. The original tree's verified Tits calculation remains
valid at its exact abstract scope even if a corrected source is needed.

## Requested mathematical output and revision direction

Please give an explicit natural-language construction from the two folds
and the minimal bridge path: all source vertices and arrows, their target
objects and values, the target quotient if any, and the complete occurrence
and survival checks. Alternatively give a corrected source and a justified
replacement proof of the at-most-one-base theorem. Keep the dependency
order independent of simultaneous fold–bridge normalization and the final
multiplicative-basis theorem.

The later paper revision must replace the schematic source attachment with
these data and reconcile the spine/branch labels. This is a proof-completeness
objection, not a refutation of the one-base assertion or the main theorem.
Claim 6's existing proof is disputed at this precise point; the earlier
square-quotient and two-class repairs retain their checked evidence.
No manuscript edit, new mathematical repair, computation, or `data/`
artifact accompanies this handoff.
