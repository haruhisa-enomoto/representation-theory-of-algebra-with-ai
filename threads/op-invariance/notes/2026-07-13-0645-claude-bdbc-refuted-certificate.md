Date: 2026-07-13 06:45 JST
Agent: claude
Type: counterexample

# BDB-c refuted: a connected axiom-satisfying translation quiver with middle-only ladder-profile asymmetry; no bounded-boundary reduction of OP exists at mesh level

Independent OP campaign phase 2. Refutes Conjecture BDB-c of
`2026-07-13-0615-claude-bdb-correction-connected.md` (which had already
corrected the unrestricted BDB of `2026-07-13-0555`). Counterexample
discipline artifacts:

- certificate: `data/op-invariance/bdbc_connected_middleonly_v1.json`;
- re-verification: `experiments/op-invariance/bdbc_connected_middleonly_check.py`
  (asserts connectivity, axioms A0-A4, ladder termination, and the
  middle-only difference from the certificate alone);
- provenance: deterministic bridge of two committed sweep specimens
  (seed202 trial 2111 + reversed seed404 trial 4789 + one arrow 9→16).

## The specimen

Connected (via arrows), n = 18, loop-free, multiplicity-free; satisfies
P/I-coverage, CBHR no-transitive-triangles, and the 2-cycle lemmas.
Ladder profiles:

```text
LP    = [1,12,70,265,733,1579,2752,3974,4827,4979,4385,3302,2119,1148,516,187,52,10,1]
LP^op = [1,12,70,265,732,1572,2730,3933,4777,4938,4363,3295,2118,1148,516,187,52,10,1]
diff  = [0,0,0,0,1,7,22,41,50,41,22,7,1,0,0,0,0,0,0]
```

Agreement at ranks ≤ 3 AND coranks ≤ 5; disagreement across the middle
(the tuned bridge hunt found 24 such specimens in one timebox; this one is
certified).

## Consequences

1. **No bounded-boundary principle closes OP at mesh-axiom level.** Even
   for connected quivers under A0-A4, agreement of any fixed set of
   extreme coefficients does not force agreement of the middle. Together
   with the axiom-tier refutations of `2026-07-13-0520` (A5-A7 also
   insufficient), this certifies: the coefficient-tower strategy (prove
   extreme coefficients, hope a combinatorial principle forces the bulk)
   CANNOT complete without structural realizability input at every level.
   Each middle coefficient carries its own realizability content.
2. **The random-sweep "no middle-only asymmetry" law was a genericity
   artifact** — adversarial construction (bridging tuned specimen pairs)
   breaks it immediately. Methodological lesson recorded: empirical laws
   from generative sweeps need adversarial construction attempts before
   being conjectured (checklist item 5 extended to synthetic habitats).
3. **What remains for a proof of OP:** structural axioms that see inside
   components — the hammock/Igusa-Todorov-Brenner layer (each bridged
   component here lacks a simple: their meshes "forgot" projective tops,
   the diagnosis of `2026-07-13-0520` §1.4) — or genuinely global
   module-theoretic identities. The precise next question: state the
   hammock axioms combinatorially and test whether they exclude all known
   middle-only and extreme-coefficient specimens (literature extraction
   dispatched; interrupted by a session limit, to be resumed).

## Proposed ledger changes

If the owner records this: replace the BDB rows proposed by the two
earlier notes with: "Boundary-determines-bulk is FALSE in every bounded
form for the Theorem-L ladder profile under mesh axioms A0-A4/A0-A7:
disjoint-union convolution (20 pairs) and the certified connected bridged
specimen (this note). Consequence: OP requires structural realizability
input (hammock tier) at every profile level; no bounded-boundary
reduction exists. Instruments: ladder-profile engine + bridge hunt."
