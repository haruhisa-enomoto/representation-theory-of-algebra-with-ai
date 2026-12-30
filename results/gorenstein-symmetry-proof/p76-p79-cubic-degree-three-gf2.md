# Computation: free cubic relation layer on the two-vertex GSC frontier

Date: 2026-08-06T23:32:39+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Search the smallest untested graded Loewy-4 frontier for a counterexample to
the Gorenstein Symmetry Conjecture over `GF(2)`.  The quivers are

```text
C2L: a:1->2, b:2->1, x:1->1
K2R: a,c:1->2, b:2->1.
```

The ideals are every blockwise homogeneous ideal

```text
I = V + W + rad^4,
V subset (kQ)_2,
W subset (kQ)_3,
W contains (kQ)_1 V + V (kQ)_1,
```

with `rad^3 != 0`; monomial ideals are omitted because GSC is already known
for them.  Cases are reduced by the graded linear changes of parallel arrows:
the trivial group on `C2L` and `GL_2(GF(2))` on the pair `(a,c)` of `K2R`.
The reduction is exhaustive but may retain isomorphic duplicates under
non-graded changes.

## Conventions and encoding

QPA computes right modules.  For a basic algebra `A`, the projective
dimension of the direct sum of the indecomposable injective right modules is
`id(_A A)`; the same computation over `A^op` is `id(A_A)`.  The Cartan matrix
uses `C[v][w] = dim e_v A e_w`.

If `id(_A A) < infinity`, claims 42 and 44 require an integral solution of
`C^T chi = C 1`; the transposed condition is necessary for `id(A_A) <
infinity`.  Failure is therefore an exact infinite-dimension certificate.
A repeated nonzero minimal syzygy is an exact infinite-projective-dimension
certificate.

## Implementation

- Programs:
  - `experiments/gorenstein-symmetry-proof/p76-loewy4-degree-three-stratum.py`
  - `experiments/gorenstein-symmetry-proof/p77-repeat-certificates-one-sided-cubic.py`
  - `experiments/gorenstein-symmetry-proof/p78-simple-prune-one-sided-cubic.py`
  - `experiments/gorenstein-symmetry-proof/p79-radical-layer-prune-one-sided-cubic.py`
- Backend: Python binding of `qpa-rust` 0.1.0; exact `GF(2)` arithmetic.
- Python: 3.12.11.
- Preflight: `uv run python tools/research_preflight.py --profile qpa`, passed;
  port commit reported incidentally as `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.
- Deterministic; no seed.

Exact commands from the repository root:

```bash
uv run python experiments/gorenstein-symmetry-proof/p76-loewy4-degree-three-stratum.py \
  --count-only --out /tmp/p76-cartan-sign-audit.json

uv run python experiments/gorenstein-symmetry-proof/p76-loewy4-degree-three-stratum.py \
  --cartan-filter one-sided --candidate-only --bound 12 --dimension-cap 400 \
  --out data/gorenstein-symmetry-proof/p76-one-sided-cartan-targets-bound12-gf2.json

uv run python experiments/gorenstein-symmetry-proof/p77-repeat-certificates-one-sided-cubic.py \
  --input data/gorenstein-symmetry-proof/p76-one-sided-cartan-targets-bound12-gf2.json \
  --out data/gorenstein-symmetry-proof/p77-repeat-certificates-one-sided-cubic-gf2.json

uv run python experiments/gorenstein-symmetry-proof/p78-simple-prune-one-sided-cubic.py \
  --input data/gorenstein-symmetry-proof/p76-one-sided-cartan-targets-bound12-gf2.json \
  --repeats data/gorenstein-symmetry-proof/p77-repeat-certificates-one-sided-cubic-gf2.json \
  --bound 6 --dimension-cap 120 \
  --out data/gorenstein-symmetry-proof/p78-simple-prune-one-sided-cubic-gf2.json

uv run python experiments/gorenstein-symmetry-proof/p79-radical-layer-prune-one-sided-cubic.py \
  --input data/gorenstein-symmetry-proof/p76-one-sided-cartan-targets-bound12-gf2.json \
  --repeats data/gorenstein-symmetry-proof/p77-repeat-certificates-one-sided-cubic-gf2.json \
  --bound 6 --dimension-cap 120 \
  --out data/gorenstein-symmetry-proof/p79-radical-layer-prune-one-sided-cubic-gf2.json
```

The earlier complete bound-six run is
`data/gorenstein-symmetry-proof/p76-loewy4-degree-three-gf2.json`.

## Output

The four named files under `data/gorenstein-symmetry-proof/` contain the
machine-readable relation bases, Cartan matrices, syzygy dimension vectors,
actual repeat certificates, and the two finitistic-dimension prune reports.
The data directory is ignored; the commands above regenerate the artifacts.

Internal checks used during this run:

- the count-only pass reproduced exactly 777 retained representatives;
- every rebuilt P-77--P-79 algebra reproduced its stored dimension and Cartan
  matrix;
- P-77 reproduced every stored syzygy dimension vector before testing module
  isomorphism;
- every terminating projective-dimension run was asserted compatible with its
  Cartan necessary condition.

## Result

The exact enumeration has 777 retained representatives: 678 on `C2L` and 99
on `K2R`.

| outcome | representatives |
| --- | ---: |
| both self-injective dimensions certified infinite by Cartan arithmetic | 249 |
| both finite (`0/0` twice, `1/1` five times) | 7 |
| one-sided Cartan target closed by an actual nonzero syzygy repeat | 8 |
| unresolved | 513 |

Thus GSC is certified for 264 representatives.  Among the 146 cases with
exactly one Cartan-certified infinite side, none of the opposite dual-regular
modules has projective dimension at most 12.  The walks stop by the
dimension-400 cap in 130 cases and by the degree-12 bound in 16.  Twenty have
repeated dimension vectors; QPA module-isomorphism tests certify actual
repeats in eight: two of period 1, four of period 2, and two of period 4.

On the remaining 138 one-sided targets, neither the simple-injective-dimension
certificate (C11) nor the radical-layer certificate (C10), each at bound 6 and
cap 120, closes a case.  No GSC counterexample was found.  The 513 unresolved
representatives are not proved to satisfy GSC.

## Canonical implications

The formerly unsearched free-cubic `GF(2)` frontier on `C2L` and `K2R` is now
partitioned exactly.  Further computation should target the 513 residual
representatives, `K22`, or other finite fields; it should not repeat the full
777-case enumeration.
