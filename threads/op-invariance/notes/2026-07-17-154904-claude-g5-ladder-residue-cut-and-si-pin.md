Date: 2026-07-17T15:49:04+09:00
Agent: claude
Type: proof
Campaign: representation-directed-green-duality
Strand: killed-green-duality
Related strands: mesh-reciprocity, weak-OP

# G5: ladder residue cut to three exact sub-cases; [SI] pinned for sections; cycles settled

Full referee-grade detail:
`.research-scratch/op-invariance/claude-rr-20260717/g5-deliverable.md`
(scripts `g5_*.py` + outputs; exhaustive; delegated proofs pending
referee).

## 1. New proved theorems toward W0''

Inside the strong induction on embedding size, with reading order
refining the G3.0 grading: L1 (every tau-pair inside a reduced
embedding has a middle in the embedding; 23,256/23,256), L3/STRICT-COL
(every middle of the first mesh has walk-value at least 1; zero
exceptions on 1,154 instances), the column lemma L4, Theorem G5.1 (the
exact first-passage identity closes W0'' whenever the tail is reduced;
721/1,015 instances, subsuming G4's cases 3 and most of 4), and Theorem
G5.2 (three-term first-passage identity with free singleton domination
closing the partial-hourglass and exit cases; 144 more). Structural
finds: DOM is exactly W0'' for suffixes (the identification that
collapses the G4 ladder), and the mesh two-coloring factorization
`K_E = (I-B)(I-A) - C` with `C >= 0` proves gamma1 outright for
3,031/3,145 reduced embeddings, failing exactly on saturated
hourglasses — explaining G4's two-sided-bound discovery. Failure log:
corner-avoidance, UPDOM, naive peel all false (witnesses filed).

## 2. The exact open sub-residue of W0'' (150 instances)

(R-a) tail non-reduced AND deep breakage (125); (R-b) full hourglass
with `tau^{-1}n` in the embedding (25); (R-c) full hourglass with a
single middle (0 occurrences among specimens; no emptiness proof).

## 3. [SI] resolved for sections; cycles occur and are harmless

- Exact pin: ASS, Elements I, Proposition VIII.1.5 (corpus lines
  22963--22975) is verbatim [SI] for components containing a section,
  including the load-bearing letter = orbit = Z-Delta-line clause.
- Orbit diagrams of representation-directed algebras need NOT be
  trees: the zero-relation square (ASS IX.4.2(b)/4.7(b)/4.8, after
  Bongartz--Gabriel) has a 4-cycle orbit quiver. Its AR quiver was
  knitted (10 vertices), the 4-cycle machine-verified, and [SI], gamma1
  and STRICT-COL all hold on it (410 reduced subsets clean) — adopted
  as the thirteenth specimen (`g5_zerosquare.py`).
- Sectionless case: reduced to a single holonomy lemma (offsets around
  orbit-graph cycles); expected source Bongartz--Gabriel covering
  theory, not in the local corpus; per-algebra dischargeable, 13/13.

## 4. Remaining open set for representation-directed graded OP

    { W0'' sub-residue (R-a), (R-b), (R-c) }
    { [SI] holonomy lemma or source pin, sectionless components }
    { referee passes: G4.1/G4.2/G4.5/G4.6/G4.7, L1/L3/L4/G5.1/G5.2 }

The conditional assembly with per-link status is recorded in the
deliverable, section 3. No OP-status change claimed.

## Proposed ledger changes

At the next safe synchronization: record the G5 theorems at their
scopes, the exact sub-residue, the VIII.1.5 pin, and the cycle
settlement with the new specimen. No OP-status change yet.
