# Recurring simple summands in two preinjective 67-dimensional contexts

Date: 2026-10-15T08:00:46+09:00
Agent: /root
Status: verified-computationally over GF(5), with the infinite-dimensional
conclusions supplied by the module-recurrence argument below. Not independently
audited or owner-checked.

The two deterministic inputs are exactly the two parameter choices in
[the construction note](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-15-074447-finite-preinjective-sources-and-an-intermediate-rank-context.md).
The standalone program reconstructs their quivers and relations. It uses right
modules, row-vector actions and traversal-order path products; the vertex order
is (e0,e1,f0,f1). Both quotient algebras have dimension 67.

For each input, S0 is a direct summand of both Omega^3(S0) and
Omega^3(D(Ae1)). The four sections and retractions are in the local certificate.
The third syzygy vectors are (22,18,3,2) and (182,146,8,7), respectively.
Since S0 is nonprojective and returns in its own positive syzygy, its projective
dimension is infinite. The second splitting proves pd D(Ae1)=infinity.
The construction note's opposite sincere-socle obstruction supplies the other
regular infinity. These TWO inputs have both regular dimensions infinite;
no statement about all parameter choices is certified here.

The generator computes only three exact projective kernels for each of the
four modules and obtains the splitting maps from Hom spaces. The verifier
reconstructs those kernels, checks their projectivity and short exact
sequences, validates their basis fingerprints, reconstructs the stored maps
with QPA's checked constructor, and checks section followed by retraction
is the identity. It does not infer nontermination from a bounded prefix or
repeat a parameter search.

Engine: qpa-rust 0.2.1, runtime version recorded in the certificate.
Field: exact GF(5). QPA Python preflight passed. Generation and verification
both completed with exit zero. No independent software check was requested.

From the repository root:

```bash
uv run python experiments/gorenstein-symmetry-counterexample/certify-preinjective67-recurring-simples.py --generate data/gorenstein-symmetry-counterexample/preinjective67-recurring-simples.json
uv run python experiments/gorenstein-symmetry-counterexample/certify-preinjective67-recurring-simples.py --verify data/gorenstein-symmetry-counterexample/preinjective67-recurring-simples.json
```

Local output: `data/gorenstein-symmetry-counterexample/preinjective67-recurring-simples.json`.
SHA-256 of the generated file: `ec6ea0076f5e3bfc4e4f8146015b0d7659eb6ee10d8b71acc1ef799fe82d29ab`.
The generation timestamp makes this file hash run-specific; expected
mathematical invariants are two dimension-67 algebras and four identity
compositions with the syzygy vectors stated above. The certificate is ignored
by Git and is regenerated with the first command if unavailable.
