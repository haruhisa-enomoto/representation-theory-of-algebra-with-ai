Date: 2026-08-14T22:38:21+09:00
Agent: Claude
Type: certified computation, diagnostic, and audit checkpoint
Campaign: computer-assisted cosize-proof compression

# Small-support certificate, end-to-end AR diagnostic, and draft audit

This checkpoint extends the campaign of
`2026-08-14-210439-computer-assisted-cosize-proof-compression-campaign.md`
in three bounded strata.  No manuscript file was edited.

## 1. Exact small-support (k <= 3) certificate

The R1--R8 pattern enumeration is extended below four vertices.  Over all
rooted decorated patterns on one, two, and three labelled vertices
(1, 7, and 153 terminating patterns; 0 periodic exclusions), the following
are `verified-computationally`, with zero violations:

- S1: no pattern on at most two vertices is killed;
- S2: on three vertices, killed is equivalent to having a hook; every hook
  has a projective first vertex; a killed pattern has a unique hook
  `(P,u,b)`, the unique dying start is `b`, and the ladder is `(b,u,0)`;
- S3: every marked wall triple `P -> u -> b` with `tau b = P`, `P`
  projective, and `u, b` nonprojective automatically has induced
  predecessor sets `{P}` at `u` and `{u}` at `b`; there are 18 such marked
  triples, and no pattern retains an arrow `b -> u` or `P -> b`.

The soundness reduction is the same as for the four-vertex certificate,
restricted to induced subsets of at most three vertices.  Consequently
parts (1) and (2) of the paper's four-support lemma and the structural
half of the three-killed counting lemma are now machine-verified on a
complete over-approximation, uniformly with the four-vertex case.

Artifacts:

```text
experiments/op-invariance/small_support_ladder_certificate.py
experiments/op-invariance/verify_small_support_ladder_certificate.py
data/op-invariance/small_support_ladder_exact_v1.json
results/op-invariance/small_support_ladder_exact_v1.md
```

The verifier is an independent bit-mask re-enumeration.  Both scripts run
in about one second.

## 2. End-to-end diagnostic on real Auslander--Reiten quivers

`experiments/op-invariance/cosize_proof_ar_diagnostic.py` independently
reimplements every layer of the drafted compressed proof and checks it by
exact assertion on 15 representation-finite algebras over GF(2), through
the Rust QPA port (knitting, almost-split sequences, and the
module-theoretic `Fac`/`Sub` closure oracle).  All assertions hold on all
15 algebras; see `results/op-invariance/cosize_proof_ar_diagnostic_v1.md`
for the check list C1--C10 and the coverage table.

Highlights of what real algebras exercised: the ladder criterion agrees
with the module-theoretic closure oracle for every omitted set of size at
most four on both sides; rooted/corooted balance; the four-support
classification; `K4 = W4-B4+F4+T4`; the wall decomposition; the raw
contact balance per matched orbit pair; `e+T = U - Rfix`; the diagonal
identities `U(H,H) = c+r` and `e-B = U-2` for `L >= 5` together with the
`L <= 4` table; diagonal returns; double hooks; cyclic sigma-orbits; and
chains of length up to 8.

Fixed returns, T-configurations, and F-configurations did not occur on
this corpus; those sectors rest on the exact finite certificate alone,
which the over-approximation proof permits.

Evidence status: `verified-computationally` on the recorded corpus; this
is a diagnostic of the universal argument's bookkeeping, not a proof.

## 3. Draft audit and the one residual exposition gap

The working tree contains draft replacement sections
`paper/op_conjecture/four-ladders-computer.tex` and
`paper/op_conjecture/four-ladders-count-computer.tex` (created
2026-08-14T21:44, uncommitted, wired into `main.tex`).  This session
checked every number and every stated pattern condition in the drafts
against the regenerated certificate: all match (6933/329 terminating
patterns, the killed/hookless/F/T/double-hook table, 48 periodic
exclusions, and the 528 = 384+48+72+24 marked-exit table).  The
generator's filters and the drafts' Definition of a four-vertex test
pattern agree condition by condition.

One residual exposition gap was identified in the drafted count section.
The proof of the distinct-orbit lemma derives

```text
e_x(H,C) + T_x(H,C) = U_x(H,C) - Rfix_x(H,C)
```

from the marked-blocker lemma in one line, but it also uses the asserted
dictionary between boundary cells of the U-formulas and net signed
physical terms.  At the corner cells the dictionary is nontrivial: an
m1- or m2-term (negative), an interior m4-term (positive), and a
surviving preliminary term must cancel to the cell's single positive
count.  The diagnostic exercised exactly these corners (off-diagonal
m1/m2/m4 terms) and the dictionary held in every case, so the identity as
displayed is correct on all tested data; but the manuscript should either
prove the dictionary in a few sentences (projectives occupy only the top
two chain positions; mesh correspondence at the walls) or certify it over
bounded wall windows.  This is the main remaining audit item for the
later owner-authorized paper edit.

## 4. Updated compression assessment

- The small-support certificate makes the whole `|D| <= 4` classification
  machine-verified uniformly; if adopted in the paper it removes the
  remaining ~40 lines of part (1)/(2) case analysis and ~15 lines of the
  three-killed lemma's structural half.  Optional: the human proofs there
  are short, and retaining them is also reasonable.
- The rooted/corooted inclusion--exclusion proof and the two-cycle lemma
  should remain human: both are genuinely unbounded statements, already
  compact, and the two-cycle lemma is a soundness input of the
  certificates themselves.
- The raw contact telescoping stays human, as recorded in
  `2026-08-14-212341-unified-contact-flow-compression.md`.
- The only new mechanical work worth considering before the paper edit is
  the corner-dictionary repair of Section 3 above (short human lemma
  preferred; a bounded wall-window certificate is the fallback).

## Canonical implications

The ledger's campaign section should cite this checkpoint; no claim
statuses change.  The cosize-three/four theorem retains `proved/agent`.
