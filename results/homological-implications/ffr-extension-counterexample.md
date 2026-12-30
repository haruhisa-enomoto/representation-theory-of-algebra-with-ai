# Dynkin extension criterion: computation and source manifest

Date: 2026-09-27T17:39:09+09:00
Agent: /root/paper_candidates (computation); /root (integration)
Status: author-run fixed certificate passed; no independent audit or owner check.

The [constructing proof](../../threads/homological-implications/notes/2026-09-27-173605-counterexample-to-the-dynkin-extension-criterion.md)
refutes Fang–Fourier–Reineke's formal preprint Conjecture 2,
arXiv:1911.11828v2, §4.3. Over every field it gives an E7 path-algebra
module with the required dimension vector and AR-interval summands but
which cannot be the proposed extension middle term. The journal version
omits the conjecture; the proof note records this source distinction.

The finite computation uses seven prescribed right modules over F_3, row
vectors and paths multiplied in traversal order. It uses the source-faithful
Python QPA binding, qpa-rust 0.1.0, and Python 3.12.11. All arithmetic is exact.
The program checks:

- the path algebra has dimension 17;
- each of the seven modules has one-dimensional endomorphism ring;
- eight prescribed vertex-matrix families are nonzero module maps;
- dim X=dim U+dim V;
- dim Hom(Z,U)=dim Hom(Z,V)=0 and dim Hom(Z,X)=1.

The arbitrary-field proof and the conversion of nonzero maps into AR paths
are symbolic. This fixed verifier does not repeat the discovery search.
The constructing author ran both certificate generation and replay after
a successful QPA preflight. The integrating lead did not repeat those runs
or audit the proof.

Reproduce from the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/homological-implications/verify_ffr_extension_counterexample.py
```

Regenerate if the local certificate is unavailable:

```bash
uv run python experiments/homological-implications/verify_ffr_extension_counterexample.py --write
```

Use `--certificate PATH` to select another output or input location. The
author reports both invocations passed.

Program SHA256: `c7c29664974614f5160a31e7a73a160f9397097d8732219f1121ac881fb3b212`.
Certificate SHA256: `6ec78a2ee5bf8dde9a7166f556651b3249948f962052d794d8312fc0e151c27f`.

Local data outputs, all ignored by Git:

- `data/homological-implications/ffr-extension-counterexample/certificate.json`
- `data/homological-implications/ffr-extension-counterexample/forward-citations.json`
- `data/homological-implications/ffr-extension-counterexample/source-eligibility.json`

The last two are literature records, not mathematical certificates. The source
screen found no located exact prior resolution, with the journal omission,
an incomplete fourth citation record, and graph-coverage limits stated in
the proof note. Publication priority is not certified. Regenerate the query:

```bash
uv run python tools/reference_citations.py arxiv:1911.11828 --json
```
