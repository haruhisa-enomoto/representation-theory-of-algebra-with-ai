# Mixed row for the adjoint relative complex

Date: 2026-10-10T08:00:05+09:00
Agent: /root
Status: verified-computationally over Q for the finite scope below

The projective-free representative of
`(N tensor S_f) tensor_B^L E[-3]` has dimension vector (96,62,56,38),
of total 252. The [mathematical note](../../threads/auslander-reiten-counterexample/notes/2026-10-10-080005-adjoint-relative-complex-dimension-bound.md) derives the resulting
14588 raw corner bound and the 12608 bound after a possible quotient of
dimension 1980. The computation does not establish normalized branch lifts
or construct a new ARC pair.

## Exact finite scope

The coefficient field is Q, with q=2. Modules are right modules, paths
multiply in traversal order, and shifts use homological grading. B=C tensor C
has dimension 100; its twisted trivial extension E has dimension 200.
N has vector (1,1) over C, with u=1 and x=t=0.

The program checks the coevaluation at S_e via D(Ce/Cex): its vector is
(2,1), its socle is S_e, and its quotient is N. It also checks that D(Ce)
is projective, as needed for the right-adjoint term.

The certificate records a minimal B-projective prefix through degree six
for N tensor S_f. After induction, the degree-five cokernel and two minimal
cosyzygies have vectors

    (168,94,96,54), (128,74,72,42), (96,62,56,38).

The verifier checks all saved maps, the exact projective prefix, essential
injective embeddings, and equality of the final arrow actions. The
B-projective-dimension bound four for E is an inherited proof input.
Only this mixed row is included; no assertion about the uncomputed ee row
or all-degree Ext follows from this finite package alone.

## Reproduction

Program:
`experiments/auslander-reiten-counterexample/check_adjoint_relative_row.py`.

```bash
uv run python experiments/auslander-reiten-counterexample/check_adjoint_relative_row.py --output data/auslander-reiten-counterexample/adjoint-relative-row.json
uv run python experiments/auslander-reiten-counterexample/check_adjoint_relative_row.py --verify data/auslander-reiten-counterexample/adjoint-relative-row.json
```

Generation uses `data/auslander-reiten-counterexample/tensor-first-core.json`,
SHA-256 `2929e40f2f5deb468eadec1f1dea1f8ae60ea5e044359cd789046c3eb7bbcfc0`. Its generation is documented in
[tensor-first-core](tensor-first-core.md). The new output embeds the core
presentation, so verification requires only the new output.

Backend: Python QPA, qpa-rust 0.1.0; Python 3.12.11.
Exact rational arithmetic; no random seed, GAP call, or Python-engine defect.
The recorded row calculation took 346.625 seconds.
The completed exploratory row was preserved and replayed by the durable
verifier, rather than repeating discovery to populate the certificate.
The saved-map verification passed in 976.743 seconds, including the exact
prefix, both essential injective embeddings, and final action matrices.

Local output: `data/auslander-reiten-counterexample/adjoint-relative-row.json` (252415 bytes).
SHA-256: `b677308455a428013613593571aa5ccd87bdd75f8147cfdb1f14a96eb1ee4415`.

The dimension bound and the interpretation as an adjoint coefficient have
proved/agent status. Independent proof audits remain deferred.
