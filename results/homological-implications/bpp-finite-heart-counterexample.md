# BPP finite-heart counterexample: reproduction and source manifest

Date: 2026-09-27T19:19:47+09:00
Agent: /root; constructing author: /root/homological_candidates
Status: complete constructing-agent refutation; not independently audited or owner-checked.

The [full proof](../../threads/homological-implications/notes/2026-09-27-191947-bpp-finite-heart-counterexample.md) refutes Broomhead–Pauksztello–Ploog,
*Discrete triangulated categories*, Conjecture 2.7(iii), arXiv:1512.01482v3,
DOI 10.1112/blms.12125. Over every finite field k, the radical-square-zero
diamond algebra A has dimension 8, global dimension 2 and exactly ten
indecomposable modules. Its bounded derived category is discrete with respect
to the standard heart, but a tilting object transports the module category of
the hereditary opposite-diamond algebra B to an infinite bounded heart.
This refutes the source's arbitrary-field statement; it does not decide an
algebraically closed variant or the other parts of the conjecture.

## Exact finite computational scope

The author's fixed calculation uses F₂, finite-dimensional right modules and
left-to-right path multiplication and row-vector actions. Backend:
source-faithful QPA Rust port, Python package `qpa-rust` 0.1.0;
Python 3.12.11. Inputs are deterministic and no search or random seeds are used.

The quiver is `a:1→2`, `b:1→3`, `c:2→4`, `d:3→4`, and A=kQ/(ac,bd).
The certificate records dimension 8, simple projective dimensions (2,1,1,0),
resolution dimension vectors through degree 3, and all simple-pair Hom, Ext¹
and Ext² dimensions. The complete AR-knitting queue exhausts with ten
indecomposables and no cap. For B=kQ^op it records dimension 10 and simple
projective dimensions (0,1,1,1). For the four displayed modules N_r, 1≤r≤4,
it records explicit matrices, indecomposability and endomorphism dimension r.

The symbolic proof supplies multiplication in the tilting endomorphism algebra,
the derived equivalence, discreteness, all r≥1 and all finite fields. The
certificate does not establish those statements by extrapolation.

## Program and reproduction

Program: [bpp-finite-heart-counterexample.py](../../experiments/homological-implications/bpp-finite-heart-counterexample.py).
SHA256: `6ccfdf3d90c162d3d9183115c36cbdb98adcae4773497d1b825f051d0a13644c`.

From the repository root:

```sh
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/homological-implications/bpp-finite-heart-counterexample.py --output data/homological-implications/bpp-finite-heart/certificate.json
uv run python experiments/homological-implications/bpp-finite-heart-counterexample.py --check data/homological-implications/bpp-finite-heart/certificate.json
```

The author ran the preflight and the `--output` command successfully in this
session using the unchanged program and output under
`.research-scratch/homological-implications/2026-09-27-eighteenth-campaign/homological/`.
Generation asserts all listed invariants and writes the certificate. The
separate `--check` replay command is provided for future use and was not run
in this session. The root copied the frozen files unchanged and did not rerun
the calculation or independently audit the proof. The full handoff in the
note preserves the exact actual command and output.

## Source and status coverage

The exact conjecture is at `dtc.tex:364–372`; the arbitrary-field convention
is at line 134. Current v3 is the authors' final version after referee report.
A separately hosted Lancaster author manuscript agrees. Publisher-formatted
journal full text was not accessed. Rickard's tilting input is Theorem 1.1(d)⇔(e)
of *Derived equivalences as derived functors* (1991), printed p.38; the
constructing author records its right-module convention and exact use.

The citation query resolved the correct Semantic Scholar paper (11 of 11
records) and an OpenAlex institutional identity (6 of 6), yielding 11 merged
records and 9 distinct works. The source helper screened these works, and
focused public queries supplemented that coverage. No matching prior resolution
was located; this is not an exhaustive search or publication-priority certificate.
The note preserves exact identities, versions, locators and access limits.

The current forward query can be repeated with:

```sh
uv run python tools/reference_citations.py arxiv:1512.01482v3 --json
```

Local data produced, ignored by Git:

- `data/homological-implications/bpp-finite-heart/certificate.json`
  SHA256: `e925dd27d7c91c7a3752fde9e7d820e8acf47bf75be4c06bdc3c090b37519248`.
- `data/homological-implications/bpp-finite-heart/forward-citations.json`
  SHA256: `55338a1551da54ea12da1d1e844086356d768438f7b9d05439c51f94ce739274`.
- `data/homological-implications/bpp-finite-heart/source-artifacts.json`
  SHA256: `4b48f7a81cf9cf4ec219eb6ae1fa3cc17205cafe81e94d4aa885294fd10ff202`.
- `data/homological-implications/bpp-finite-heart/source-eligibility.json`
  SHA256: `e68c402c049476cd5dbdd3651a01a738237ee0e27a02031f227bed21a08a2cc7`.
