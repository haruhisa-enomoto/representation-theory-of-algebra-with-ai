# Cyclic Nakayama cokernel-lifting counterexample

Date: 2026-09-11T13:40:04.575375+09:00
Agent: /root
Status: verified-computationally over Q, F2 and F5; all-field proof linked below

The fixed algebra is the three-cycle `1 —a→ 2 —b→ 3 —c→ 1` modulo all
paths of length five. It has dimension 15. For finite right modules,
`M=P1⊕S2` is τ-rigid, and `X=P1/soc P1` is a cokernel of a map in add M.
The [proof](../../threads/brick-conjectures/notes/2026-09-11-134004-cokernel-lifting-fails-for-a-cyclic-nakayama-algebra.md) excludes X from the
source's cokernel image using the functional `(x1,x2,x3)↦x2+x3` on
projective g-vectors. Extra projective summands make the obstruction stronger.

The small verification program performs no search. It constructs the algebra
and the socle inclusion with QPA and checks:

- projective dimension vectors `(2,2,1)`, `(1,2,2)`, `(2,1,2)`;
- an injective map S2→P1, with cokernel dimension vector `(2,1,1)`;
- τM=S3, Hom(M,τM)=0, and Hom(P_i,M)≠0 for every i;
- minimal projective terms giving `g(P1)=(1,0,0)`,
  `g(S2)=(0,1,−1)` and `g(X)=(1,−1,0)`;
- the functional vanishes on the two generator g-vectors, is nonnegative
  on all projective basis vectors, and equals −1 on g(X).

Commands from the repository root:

```sh
uv run python tools/research_preflight.py --profile qpa
PYTHONPATH=. uv run python experiments/brick-conjectures/verify_rice_cokernel_counterexample.py --generate
PYTHONPATH=. uv run python experiments/brick-conjectures/verify_rice_cokernel_counterexample.py
```

All three commands passed. Engine: qpa-rust 0.1.0 through its Python binding;
Python 3.12.11; coefficient fields Q, F2, F5; finite right modules, row-action
matrices, traversal-order path products. No unreleased engine change is used.
The certificate records the field, module and inclusion matrices, exact
projective g-vectors, and separating functional. The verification command
reconstructs the small witness and compares every recorded case. This checks
the computational data; the proof note supplies the universal quantifiers.

Local untracked outputs:

- `data/brick-conjectures/rice-cokernel-counterexample.certificate.json`
- `data/brick-conjectures/rice-cokernel-counterexample.verification.json`
- `data/brick-conjectures/rice-cokernel-counterexample.citations.json`

The citation file records separate literature-discovery coverage, not a
mathematical certificate. Semantic Scholar returned four records; OpenAlex
failed to resolve the title. No full citation-coverage claim is made.
