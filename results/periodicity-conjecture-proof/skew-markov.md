# Computation supporting the 36-dimensional Periodicity counterexample

Date: 2026-09-08T22:46:18+09:00
Agent: /root; verifier by /root/gsc_n2, reviewed by /root
Status: verified-computationally in the finite scopes below

The [proof](../../threads/periodicity-conjecture-proof/notes/2026-09-08-222812-twisted-periodic-algebra-with-a-nonperiodic-module.md)
establishes the all-parameter algebra basis, exact simple resolutions and
formula Ω²U_λ≅U_(qλ) symbolically. This record checks the rational
specialization q=2. The computation alone does not certify an infinite
syzygy orbit or every field specialization.

## Certificate and reproduction

The engine is Rust QPA 0.1.0, distribution `qpa-rust`, through its Python
binding, with Python 3.12.11. Coefficients are exact rationals. Modules
are right modules, paths multiply in traversal order, and arrow matrices
act on row vectors. The session's `qpa` preflight passed before use.

The presentation and exact check results are in the ignored local file
`data/periodicity-conjecture-proof/skew-markov-q2.json`. Regenerate and
verify it with

```bash
uv run python experiments/periodicity-conjecture-proof/verify_skew_markov.py --write-certificate
uv run python experiments/periodicity-conjecture-proof/verify_skew_markov.py --verify
```

Both generation and saved-certificate verification passed. The lead
reverified the promoted certificate using the durable script. A deliberately
corrupted dimension was rejected in the agent's targeted failure check.
There is no revision allowlist; recorded engine versions are provenance.

The updated Periodicity claim catalog passes its strict structural audit.
The broader homological-implications catalog retains pre-existing legacy
metadata and size diagnostics; the revised claim 49 adds no diagnostic.

The certificate checks:

- An admissible 36-dimensional quotient of Loewy length seven, with the
  36 named normal paths independent in QPA's exact quotient basis.
- All three simple modules' first four minimal syzygies, with dimensions
  1,11,13,11,1 and least period four.
- The displayed simple differentials' consecutive composites.
- Ω²U_1≅U_2, Ω⁴U_1≅U_4, Ω⁶U_1≅U_8 and Ω⁸U_1≅U_16,
  with pairwise nonisomorphism at those five even stages.
- Every row of the twelve-input multiplication table for a−λA at λ=1,2,
  and the second-kernel generators' arrow identities.

All quotient, module, syzygy and isomorphism operations use QPA. The
host script only constructs inputs, combines path entries, asserts the
specified results and serializes the certificate. The symbolic proof
supplies the rank and all-degree arguments.

## Additional completed diagnostics

`data/periodicity-conjecture-proof/skew-markov-bimodule-q2.json` preserves
the slower regular-bimodule calculation over Q,q=2, including its original
command and software. The successive minimal bimodule syzygy dimensions
were 396,468,396,36. The fourth was not isomorphic to the regular bimodule.
The run took about 727 seconds and was not repeated. Its optional
regeneration command is

```bash
uv run python experiments/periodicity-conjecture-proof/verify_skew_markov.py --bimodule-output data/periodicity-conjecture-proof/skew-markov-bimodule-q2.json
```

The optional wrapper preserves the pilot's algebra construction and QPA
operations. It is excluded from the fast certificate verification. This
diagnostic rules out period four only; the proof rules out every period.

`data/periodicity-conjecture-proof/skew-markov-gap-reference-q2.json`
preserves the source and observations from the one completed GAP 4.11.1 /
QPA 1.36 reference check. It agreed on dimension 36, all three simple
periods, and U_1's even parameters 2,4,8,16. Its arrow matrices were
normalized as a=1, A=1/2ⁿ, equivalent to a=2ⁿ, A=1. The owner subsequently
reaffirmed Rust QPA as the preferred engine; no further GAP run was needed.

Earlier Rust QPA pilots over GF(8), with a primitive Conway parameter,
and GF(2), with q=1, also gave dimension 36 and all three simple periods
four. They were exploratory checks and are not used as certificates of
the generic positive-characteristic theorem.

## Source-discovery output

`data/periodicity-conjecture-proof/skew-markov-cdim-forward-citations.json`
records the September 8 forward-citation query for arXiv:2012.11927v4:
18 Semantic Scholar and 5 OpenAlex records, giving 20 deduplicated works.
Both providers completed pagination. This records provider coverage,
not exhaustive literature coverage or a proof of publication novelty.
The command was

```bash
uv run python tools/reference_citations.py arxiv:2012.11927v4 --json
```

Plausible 2026 followups and the deformation literature were checked
against their versioned sources. Exact mathematical comparisons and
the bounded novelty conclusion belong to the linked proof note.
