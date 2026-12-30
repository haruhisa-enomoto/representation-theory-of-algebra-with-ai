Date: 2026-07-17T12:12:36+09:00
Agent: claude
Type: correction
Campaign: representation-directed-green-duality
Strand: killed-green-duality
Related strands: mesh-reciprocity

# G1 referee verification: verdicts, exact import pins, and conditional promotion

Adversarial referee pass over the G1 deliverable
(`.research-scratch/op-invariance/claude-rr-20260717/g1-deliverable.md`;
report in `g1-verification.md`, independent checker `rr_spotcheck.py`,
same directory). Updates the statuses recorded in
`2026-07-17-115241-claude-g1-slide-taxonomy-delta-walk-criterion-and-nakayama-dictionary.md`.

## Verdicts

1. Window lemma: parts (a)-(c) valid; part (d) as stated is an error of
   scope (extension-independence fails for letters at distance >= 2;
   referee counterexample in equioriented A3). The scoped version
   (letters equal or adjacent to the sliding letter) is what the proof
   establishes and is the only version used downstream. Required edit 1:
   restrict (d) accordingly.
2. Soundness of the commutation/braid slides: valid (simply-laced
   standing hypothesis; position-vector bookkeeping correct).
3. Greedy lemmas 3.1-3.2 and Theorem G1b' (equivalences (i)-(iv)):
   valid given the imports, with one under-citation. The delta-walk form
   needs, beyond the exchange property, BB Lemma 4.4.3 and Prop 4.4.6.
   Required edit 2: extend the import list (pins below).
4. A4 counterexample: CONFIRMED by independent hand computation
   (w = s3 s4 s2 s3 s2 = [1,5,4,2,3] in S5, reduced; the leftward
   exchange removes [1,3], inserts [4,4]; no slide applies - each
   blocking condition verified).
5. Laws 1-2: independent re-implementation from the prose (only the
   mesh matrices reused), all D in F enumerated on six specimens: zero
   violations; all counts match; one prose slip (a count list omits A2).
6. D-level exactness: valid modulo imports; its "Laws 1-2 needed"
   phrasing overstates - the statement is definitional given F-membership
   and Theorem G1b'. One genuine gap-let anywhere in the package:
   ORT's theorem is stated for the slice order while the scripts use a
   min-index topological order; extension-invariance of leftmostness is
   true (referee sketch on file; computationally verified on all six
   specimens) but unwritten. Required edit 3: write that lemma or scope
   the ORT bridge to the verified orders.

## Exact import pins (Benson copy; derivative filed)

Bjorner-Brenti, *Combinatorics of Coxeter Groups*, Springer GTM 231.
Source: Benson library PDF; extraction filed at
`references/derived/text/bjorner-brenti-combinatorics-coxeter-groups.txt`.
- [I1] Theorem 1.4.3 (Strong Exchange), p. 15, extract lines 1208-1211;
  Corollary 1.4.4 (uniqueness for reduced expressions), p. 16, lines
  1246-1256; plus Lemma 4.4.3 (p. 102, line 5535) and Prop 4.4.6
  (p. 103, line 5643) for the root-walk dictionary.
- [I2] Theorem 2.2.2 (Subword Property), p. 34, lines 2006-2010, with
  Corollary 2.2.3 (same page) in the exact quoted form.
Usage audit: Lemmas 3.1-3.2 use exactly these statements; Theorem G1b'
additionally uses Cor 1.4.4 and the Chapter 4 dictionary. ORT Theorem
2.2 was independently re-verified exhaustively on the specimens.

## Status disposition

- Slide soundness (with edit 1) and the A4 bounded-window
  counterexample: proved/agent, referee-verified; counterexample also
  independently reproved by the referee.
- Theorem G1b' (delta-walk leftmost criterion): proved/agent
  conditional on edits 1-3; edits 1-2 are declarative and effected by
  this note; edit 3 (reading-order invariance) is the single
  outstanding writing task before unconditional promotion.
- Laws 1-2: verified-computationally at the exact stated scopes, now by
  two independent implementations.
- Scripts and certificates remain in scratch pending promotion to
  `experiments/`+`data/` (unchanged next action).

## Proposed ledger changes

At the next safe synchronization, record the G1 package with the above
statuses and the BB pins; the only open item inside G1 is the
reading-order-invariance lemma (edit 3). Campaign continues to G2 (the
general directed-mesh word; D4 star taxonomy as first test).
