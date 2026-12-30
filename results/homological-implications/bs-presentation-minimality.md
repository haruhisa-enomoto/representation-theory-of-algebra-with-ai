# Fixed-presentation minimality: reproduction and source manifest

Date: 2026-09-27T20:05:48+09:00
Agent: /root; constructing author: /root/fresh_candidates
Status: proved/agent; literal 2017 preprint conjecture refuted;
not independently audited or owner-checked.

The [complete proof](../../threads/homological-implications/notes/2026-09-27-200548-bs-presentation-minimality.md)
gives a connected basic 15-dimensional algebra with three simple modules over
every algebraically closed field. Every dimension-vector representation variety
is irreducible. Its fixed presentation satisfies the relation-support minimality
definition of Bobiński–Schröer, arXiv:1709.05841v1, Conjecture 2.1, but another
presentation is a nonminimal gluing.

The **2019 published paper already requires every presentation** in its
minimality definition, p.629. Its conjecture and the later intrinsic gluing
conjecture remain unaffected. Only the literal 2017 preprint formulation is
refuted. The note preserves the source-only published comparison and the
unchanged constructing proof, with its provenance.

## Exact finite computation

Field GF(3); right modules; paths multiply in traversal order. Backend:
source-faithful QPA Rust port, Python package `qpa-rust` 0.1.0;
Python 3.12.11. Inputs are deterministic, with no random seed or search.

The quiver has loops x at 1 and y at 2, with c:1→2, a:1→3, b:3→2.
The two fixed ideals are (x²,y²,xc−cy) and (x²,y²,xc−cy+xab−aby).
Both quotients have dimension 15, Loewy length 5 and right projective dimension
vectors [[2,6,2],[0,2,0],[0,2,1]]. Their radical layers are:

```
P1: [1,0,0], [1,1,1], [0,2,1], [0,2,0], [0,1,0]
P2: [0,1,0], [0,1,0]
P3: [0,0,1], [0,1,0], [0,1,0].
```

The certificate also verifies xaby≠0 and the defining relations after both
inverse arrow substitutions. It certifies only these fixed GF(3) computations.
The symbolic proof establishes admissibility over arbitrary fields, geometric
irreducibility over every algebraically closed field in all dimensions, and
minimality for every generating set of the fixed ideal.

## Program and reproduction

Program: [bs-presentation-minimality.py](../../experiments/homological-implications/bs-presentation-minimality.py).
SHA256: `579bd91558a2ac9a065e63007798262d133786e9db0754373d89113429ec08c1`.

From the repository root:

```sh
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/homological-implications/bs-presentation-minimality.py generate data/homological-implications/bs-presentation-minimality/certificate.json
uv run python experiments/homological-implications/bs-presentation-minimality.py check data/homological-implications/bs-presentation-minimality/certificate.json
```

The constructing author ran preflight, generation and `check` successfully
using the unchanged script and output under
`.research-scratch/homological-implications/2026-09-27-twentieth-campaign/fresh/`.
Both certificate commands exited zero and printed PASS. Generation timestamp:
2026-09-27T11:00:14.542013+00:00. The note preserves the exact actual commands.
Root copied the frozen program and certificate unchanged and checked transfer
hashes; root did not repeat the computation or independently review the proof.
The verifier recomputes these two fixed inputs and compares the certificate,
without repeating a discovery search. Regeneration includes a fresh timestamp.

## Source and status coverage

The formal conjecture is at arXiv:1709.05841v1, TeX 723–727, its definition at
658–676. Its exact excerpt was already in the repository's ninth-campaign
source pool, entry 144; source-eligibility.json preserves that entry. The
arXiv source has no later version. The exact published PDF was acquired from
a public institutional library and compared: Section 2.3 p.629 adds a universal
presentation quantifier; the Outlook p.639 gives the stronger conjecture.
The published PDF SHA256 is
`f490e275fdf5d7a3cdd8a22fe6ca7a9232d99e5a1880dc4f49dbfed349c7c164`.
The note preserves the public retrieval route and exact locators.

Bobiński–Zwara, arXiv:2311.06173v2, Theorem 1.1 at TeX 96–110, supplies the
named two-vertex irreducibility ingredient; the author's proof explains the
application. The standing field includes all algebraically closed fields.

Forward citations resolved the correct identities: Semantic Scholar 6/6,
OpenAlex 5/5, six merged works. Current-version checks and focused public
queries supplemented the graph. No prior explicit refutation of this exact
fixed-presentation statement was found in the documented scope. Magaña–Ngo
was screened only through its publisher abstract, and Čmrlec through its
current preprint rather than journal full text. Priority is not certified.
These findings do not claim the published/current intrinsic conjecture closed.

The citation query can be refreshed with:

```sh
uv run python tools/reference_citations.py arxiv:1709.05841v1 --json
```

## Local outputs

These files are ignored by Git; the mathematical proof and reproduction
program are tracked. `source-artifacts.json` records hashes of the versioned
primary sources, the acquired published PDF and the pre-existing target pool.
`source-eligibility.json` records exact target scope, the original pool entry,
source limitations, provenance and transfer hashes.

- `data/homological-implications/bs-presentation-minimality/certificate.json`
  SHA256: `8816dfe8cc6530399ba397d2007d151bc5b1569d701f2398f69bd36e87cdcf76`.
- `data/homological-implications/bs-presentation-minimality/forward-citations.json`
  SHA256: `fe7d52d7d8f8cb7e6ea86e42f85c537d81c7df088a2f7948fccc79374638559f`.
- `data/homological-implications/bs-presentation-minimality/source-artifacts.json`
  SHA256: `1626cbe6b660b0afec8f1d666d295f2670b924e61a5acd92d4057182820c2191`.
- `data/homological-implications/bs-presentation-minimality/source-eligibility.json`
  SHA256: `516314fd6cbb08044f921eb3dfa0f7962244f542e7d00cc0b309e86cf7370bd0`.
