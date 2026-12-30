# Jonsson Loewy-length counterexample: reproduction and source manifest

Date: 2026-09-27T18:34:16+09:00
Agent: /root; constructing author: /root/fresh_candidates
Status: complete constructing-agent refutation; not independently audited or owner-checked.

The [full proof](../../threads/homological-implications/notes/2026-09-27-183416-jonsson-loewy-length-counterexample.md)
refutes Jonsson Conjecture 43, *J-equivalence for associative algebras*,
Beiträge zur Algebra und Geometrie 66 (2025), 539–574,
DOI 10.1007/s13366-024-00757-8. The same formal statement appears in
arXiv:2306.07589v2, TeX lines 1802–1805. It asserts that A≥_J B implies
LL(A)≤LL(B), where A is a bimodule direct summand of M⊗_B N.

The witness consists of connected symmetric Brauer-line and Brauer-star
algebras L and S with three edges and exceptional multiplicity one.
Over every algebraically closed field they are derived equivalent, hence
stably equivalent of Morita type and J-equivalent. Yet LL(L)=3 and
LL(S)=4. The constructing proof includes presentations, path bases,
symmetrizing forms and a general n-edge family with Loewy lengths 3 and n+1.

## Fixed computational scope

The author generated and checked a certificate for these two presentations
over F_3. QPA computes quotient-algebra dimensions, radical lengths and
the radical-layer dimension vectors of all indecomposable projectives.
Expected invariants are dimension 10 and Loewy length 3 for L, with projective
layer lengths (1,1,1), (1,2,1), (1,1,1); dimension 12 and Loewy length 4 for S,
with all projectives uniserial of length 4. The certificate stores the
full vertexwise layer vectors.

The calculation does not compute the equivalence or its bimodules and does
not by itself establish the algebraically closed field assertion. Those
parts are supplied by the preserved proof and the Rickard source inputs.

Backend: source-faithful QPA Rust Python binding, qpa-rust 0.1.0;
Python 3.12.11; right modules; path products in left-to-right traversal order.
The author's `qpa` preflight passed, as did both generation and `check`.
The lead copied the frozen program and output unchanged without rerunning
or independently auditing the mathematical argument.

Program: [jonsson-loewy-length-counterexample.py](../../experiments/homological-implications/jonsson-loewy-length-counterexample.py).
Program SHA256: `83fb088751f7816740b0e4d34d9024c90d537b835f696ed462edfd7f98879531`.

Run from the repository root:

```sh
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/homological-implications/jonsson-loewy-length-counterexample.py check data/homological-implications/jonsson-loewy-length/certificate.json
```

If the local certificate is absent, generate it first:

```sh
uv run python experiments/homological-implications/jonsson-loewy-length-counterexample.py generate data/homological-implications/jonsson-loewy-length/certificate.json
```

The actual author-run commands used identical program and certificate bytes
at `.research-scratch/homological-implications/2026-09-27-seventeenth-campaign/fresh/jonsson_loewy_certificate.py`
and `jonsson-loewy-certificate.json` in that directory, with `generate` and
`check` respectively. Generation records a timestamp, so a later regenerated
file may have a different hash while `check` verifies the same invariants.

## Sources and citation coverage

The note identifies the source version and published statement, preserves
Rickard's original theorem locators and visual source checks, and screens
the sole distinct later work found in the forward graph. No earlier exact
resolution was located. Provider pagination completed, but citation graphs
and focused searches do not certify exhaustive coverage or publication priority.

Regenerate current citation queries with:

```sh
uv run python tools/reference_citations.py doi:10.1007/s13366-024-00757-8 --json
uv run python tools/reference_citations.py arxiv:2306.07589v2 --json
```

The DOI query returned 0 Semantic Scholar journal citations and 0 OpenAlex
preprint citations. The arXiv query returned both reported Semantic Scholar
preprint citations and 0 OpenAlex citations. The preprint citations are the
journal version of the same work and the now-withdrawn Luo–Liu arXiv:2511.13255;
its historical v1 has no matching closure. The note explains the unrelated
DOI initially extracted from a bibliography and the correction of local
metadata; both actual resolved preprint identities were correct.

Local data produced, all ignored by Git:

- `data/homological-implications/jonsson-loewy-length/forward-citations-arxiv.json`
  SHA256: `5793831eb5f028ed0ca48d5f27af9ac4e7b07ddd50d9ba285d58fccb3af69309`.
- `data/homological-implications/jonsson-loewy-length/certificate.json`
  SHA256: `ecf506eb042db700abf40a9ca38740a70c1487769c51e5b41a3d80ec99c488fa`.
- `data/homological-implications/jonsson-loewy-length/source-eligibility.json`
  SHA256: `a1909da7fe392b410856105cf0ee7bbc34817b357f8ea34494e7bc16bd542d0c`.
- `data/homological-implications/jonsson-loewy-length/forward-citations-doi.json`
  SHA256: `38d9219b3ae742ef1ef2a51876bc1f2fd3000ed44a93c1939201d431686c5e44`.
