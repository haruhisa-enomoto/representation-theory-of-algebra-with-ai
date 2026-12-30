# QPA verification of the Nakayama filtration formulas

Date: 2026-09-05T11:16:56+09:00
Agent: Codex (GPT-6)

Status: verified-computationally in the exact scope below. The unrestricted
statements have separate agent proofs in the
[complex note](../../threads/ringel-brick-chain-filtrations/notes/2026-09-05-111354-nakayama-filtration-balls-and-exchanges.md)
and [periodicity note](../../threads/ringel-brick-chain-filtrations/notes/2026-09-05-111656-periodic-nakayama-types-and-support-bound.md).

Command, from the repository root:

```text
uv run python experiments/paper-conjecture-resolutions/verify_nakayama_filtration_complex.py --output data/paper-conjecture-resolutions/nakayama-filtration-complex.json
```

Engine: QPA Rust Python binding, distribution `qpa-rust` version 0.1.0,
imported as `qpa`. The session's `qpa` preflight passed. Fields: GF(2)
and GF(3). Modules are right modules; arrow matrices act on row vectors
and paths multiply in traversal order.

For each n=2,3,4,5 the algebra is the oriented n-cycle with vertices
0,...,n-1, arrows i->i+1 modulo n, and ideal J^(4n-1). Its dimension
n(4n-1) is checked. The tested modules have top at vertex 0 and every
length 1<=m<=4n-1. The scope is 104 modules.

QPA enumerates every submodule and checks that there is exactly one
of each length 0,...,m. It computes all 3,952 Hom spaces
Hom(U_i,M/U_j), 1<=i<=j<m. Every dimension agrees with the residue
formula in the proof. Finite clique enumeration using those computed
Hom spaces checks the predicted facets and their common size.

The filtration count and type enumeration additionally use the proved
criterion that a uniserial factor is homogeneous exactly when its length
is at most n or divisible by n. This is an explicit mathematical input,
not an independent QPA homogeneous-recognition algorithm. A brick is
encoded by its top vertex and its length, at most n. Every computed
count matches the closed formulas. The 36 comparisons of type sets
between m and m+n, for 2n-1<=m<=3n-1, pass. For each of the eight
rank/field pairs, the type sets at 2n-2 and 3n-2 differ, as predicted
by the sharpness witness.

All checks passed in one complete run. This is targeted verification of
new Hom, face, and stabilization formulas, not a new broad search for
factorial counterexamples.

Machine-readable output, ignored by Git:

`data/paper-conjecture-resolutions/nakayama-filtration-complex.json`

It records every tested module, solid cut, facet, filtration count and
ordered type, together with the engine version, conventions and
periodicity comparisons. It does not certify behavior over other fields;
the general field statements depend on the proofs linked above.
