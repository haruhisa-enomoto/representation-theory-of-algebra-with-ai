# Poset incidence weak/graded OP hunt (PARTIAL — ABORTED RUN)

Date: 2026-07-12T08:18:40

INCOMPLETE RUN. This was a checkpointed background job whose session ended
while it was still running; see
`threads/op-invariance/notes/2026-07-12-0848-claude-opweak-round-handoff.md`
("state at note time: 2 cases recorded"). Only the 2 cases below were ever
attempted, and the rest of the n = 7, width <= 3 scope was never run. The
counts below describe the checkpoint, NOT the scope. Do not read "0 graded OP
mismatches" as evidence over n = 7: it is one completed case.

Resume with:

    uv run python experiments/op-invariance/poset_incidence_op_hunt.py \
      --min-n 7 --max-n 7 --max-width 3 --resume \
      --out data/op-invariance/poset_incidence_op_hunt_n7w3_v1.json

then regenerate this file with `--summarize-only` on the same JSON. (The
command is reconstructed from the scope field and the script's CLI; it was
not recorded verbatim at run time.)

Script: `experiments/op-invariance/poset_incidence_op_hunt.py`; exact
command in the JSON scope field. Backend: QPA AR-knitting over GF(2)
via `lib/python/subcat/nonsb_op_test.py` + the Rust profiler.
Data: `poset_incidence_op_hunt_n7w3_v1.json` (paired).

Scope: connected non-self-dual poset incidence algebras, 7 <= |P| <= 7, one per dual pair, non-hereditary only, width <= 3 prefilter (wider posets out of scope). Convention: right modules; A^op(kP) = k(P^op),
so self-dual posets are excluded (OP trivial) and one poset per dual
pair is run. Posets with forest Hasse diagrams are excluded (hereditary,
covered by the weak-OP hereditary theorem). Cases whose AR knitting hits
the 60-module cap are reported as capped (likely representation-infinite,
NOT certified) and carry no evidence weight.

- cases run: 2
- completed (rep-finite, exact triple profile check): 1
- knitting-cap skips (likely representation-infinite, NOT certified): 1
- GAP timeouts (undecided — possibly rep-finite but heavy): 0
- graded OP mismatches: 0

| case | n_indec | states/side | op_ok | dual_ok | Aut(P) |
|---|---|---|---|---|---|
| poset_n7_01_02_03_04_05_06_14_15_23_24_34 | 54 | 1969920 | True | True | 1 |

Completed cases with |Aut(P)| > 1 are candidates for a future
folded/Galois-form probe (GF(4)/GF(2) descent on the incidence algebra).
