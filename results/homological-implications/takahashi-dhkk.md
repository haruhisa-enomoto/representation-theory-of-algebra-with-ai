# Takahashi DHKK counterexample: computation and source manifest

Date: 2026-09-27T16:53:33+09:00
Agent: /root/homological_candidates (computation); /root (integration)
Status: author-run fixed certificate passed; no independent audit or owner check.

The [full constructing proof](../../threads/homological-implications/notes/2026-09-27-165333-counterexample-to-dhkk-vanishing.md)
proves the all-field statement. The finite calculation covers only the
presentation and first syzygy over F_2; it does not calculate an infinite
category or approximate a real-parameter infimum.

The engine is source-faithful Python QPA (`import qpa`), qpa-rust 0.1.0.
Coefficients are exact F_2. Modules are right modules; path products use
traversal order. The algebra has one vertex, loops x,y, and zero paths
xx,xy,yx,yy. Equivalently R=F_2[x,y]/(x,y)^2. The author-run verifier
checks dimension 3, the unique one-dimensional simple S, the regular
indecomposable projective of dimension 3, radical square zero, and the
module isomorphism Omega(S)≅S⊕S.

The author ran `uv run python tools/research_preflight.py --profile qpa`
successfully; its output identified qpa-rust 0.1.0 and reported that the
GF(5) truncated-algebra smoke computation passed. The author generated
and checked the fixed certificate using the scratch copy of the program
now preserved verbatim in
[`experiments/homological-implications/verify_takahashi_dhkk.py`](../../experiments/homological-implications/verify_takahashi_dhkk.py).
No second mathematical run was performed by the integrating lead.

Reproduce the fixed check from the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/homological-implications/verify_takahashi_dhkk.py data/homological-implications/takahashi-dhkk/certificate.json
```

Regenerate the certificate, if needed:

```bash
uv run python experiments/homological-implications/verify_takahashi_dhkk.py --write data/homological-implications/takahashi-dhkk/certificate.json
```

Reported checker output:

```json
{"status": "PASS", "dimension": 3, "Omega_simple": "simple^2", "field": "F_2", "engine": {"name": "qpa-rust", "version": "0.1.0"}}
```

Program SHA256:
`332376206e185e1e859e9fb8014347f0d096efd482d8209e4bddbfb05ced3333`.
Certificate SHA256:
`9799f6b08ade3951200ed1bcd1cea2a9d8aa77f33c117f3eaa918430e3abaac2`.

Local data outputs preserved by this session:

- `data/homological-implications/takahashi-dhkk/certificate.json`
- `data/homological-implications/takahashi-dhkk/takahashi-citations.json`
- `data/homological-implications/takahashi-dhkk/ait-citations.json`

The latter two are forward-citation query records, not mathematical
certificates. Both providers completed pagination, with one merged citing
paper each; graph coverage and the later-paper screening are documented
in the proof note's source appendix. Data and reference originals remain
local and ignored by Git; the presentation and program above permit
regeneration of the finite certificate.
