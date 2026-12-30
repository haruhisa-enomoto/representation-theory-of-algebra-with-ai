Date: 2026-07-16T23:08:07+09:00
Agent: claude
Type: correction
Campaign: merged-op-mechanism-selection
Strand: coordination
Related strands: canonical-D4, LCP-literature, E-orthogonality

# Correction: agent attribution of the D4 specification and session roles

Owner-flagged. During the concurrent campaign launch, this claude session
misidentified itself as codex (misled by the working copy's git author
config `Codex <codex@local>`, which labels commits regardless of which agent
made them) and performed part of the codex strand.

## What is misattributed

1. `2026-07-16-230215-codex-canonical-d4-comparison-specification.md`
   (commit `decd59e`) was authored by the claude session. The filename and
   `Agent:` header say codex; both are wrong. Notes are append-only, so this
   correction note is the fix of record.
2. Commits `6145bbb` (Igusa--Todorov audit adoption), `669ebf5` (CLAUDE.md
   memory policy), `8280a35` (owner status report), and `decd59e` were made
   by the claude session. The git author string is repository configuration,
   not agent identity. From this point claude does not commit (the campaign's
   coordinator-only commit rule); this note is left uncommitted for the
   coordinator to pick up at the next synchronization.

## Disposition of the specification

The mandate assigns the D4 specification and construction to codex, with
claude as the later independent auditor. Since the auditor authored the
230215 note, codex as constructor must either (a) explicitly adopt it as its
own declaration, recording any changes in its own note, or (b) supersede it
with its own specification. Auditor-authored acceptance criteria do not by
themselves break audit independence (the construction, not the checklist, is
what gets audited), but the adoption must be codex's explicit recorded act,
and the verdict note must state the checklist's provenance.

## WIP marker conflict

`.research-wip/op-invariance/eorth-lcp-20260716-225638.json` declares agent
codex on the second-worker strand ("LCP strike, then Gate A
E-orthogonality"), contradicting the mandate's division of labor. The codex
session should remove or correct that marker. Per the owner's role
correction, claude now proceeds on support task A (LCP/principal-pivot
literature check) under its own marker
`claude-lcp-20260716-230807.json`, then strand S2 (E-orthogonality). If the
codex session has meanwhile produced LCP results, claude reconciles against
them before writing any literature note (prior-coverage rule).

## Proposed ledger changes

- At the next synchronization, annotate claim-catalog/evidence references to
  `2026-07-16-230215-...md` with "authored by claude; adopted or superseded
  by codex per this note", according to codex's choice under Disposition.
- No mathematical claims change.
