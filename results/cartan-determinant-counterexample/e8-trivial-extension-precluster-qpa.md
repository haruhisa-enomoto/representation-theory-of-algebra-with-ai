# Computation: E8 trivial-extension precluster counterexample

Date: 2026-08-06T09:20:42+09:00
Agent: Codex (GPT-5)
Status: verified-computationally

## Question and scope

Python QPA was used to reconstruct the `E8` trivial extension in Claim 62 and
check its decisive algebra invariants over each of the exact fields `Q`,
`GF(2)`, and `GF(5)`. This is a three-field reproduction, not a computational
proof of the arbitrary-field statement; the latter is supplied by the
field-independent argument in the mathematical note.

## Conventions and encoding

The vertices are ordered `v1,...,v8`, and QPA arrows are entered in
`(source,target,name)` order:

```text
v1->v3, v4->v3, v4->v2, v4->v5,
v6->v5, v6->v7, v8->v7.
```

The program forms `H=kQ` with no relations and then calls QPA's trivial
extension constructor to obtain `A=T(H)`. QPA's indecomposable projective and
injective calculations use right modules. The counterexample itself uses the
regular left module `M={}_A A`; formally,
`B=End_A(M)=A^op`, so its Cartan matrix is the transpose of QPA's matrix for
`A` and has the same determinant.

## Implementation

- Program: [`verify-e8-trivial-extension-precluster-qpa.py`](../../experiments/cartan-determinant-counterexample/verify-e8-trivial-extension-precluster-qpa.py)
- Backend: source-faithful QPA Python binding in the adjacent
  `QPA_rust_python` checkout, preflight passed at commit
  `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`
- Python: `3.12.11`
- SymPy: `1.14.0`, used only for the exact determinant of QPA's Cartan matrix
- Exact preflight command from the repository root:

  ```bash
  UV_CACHE_DIR=/tmp/uv-cache-bpc uv run python tools/research_preflight.py --profile qpa
  ```

- Exact verification command from the repository root:

  ```bash
  UV_CACHE_DIR=/tmp/uv-cache-bpc uv run python experiments/cartan-determinant-counterexample/verify-e8-trivial-extension-precluster-qpa.py --output data/cartan-determinant-counterexample/e8-trivial-extension-precluster-qpa.json
  ```

- The computation is deterministic and uses exact coefficients.

## Output

- Machine-readable artifact:
  `data/cartan-determinant-counterexample/e8-trivial-extension-precluster-qpa.json`
- Certificate and regeneration program:
  [`verify-e8-trivial-extension-precluster-qpa.py`](../../experiments/cartan-determinant-counterexample/verify-e8-trivial-extension-precluster-qpa.py)
- In every checked field the verifier recorded:

  ```text
  dim A = 30
  C(A) = 2I + adjacency(E8)
  det C(A) = 1
  A is self-injective
  Gorenstein dimension = 0
  dominant dimension = infinity
  global_dimension_bounded(2) = exceeds_bound
  ```

  It also computed all eight indecomposable projectives and injectives; their
  pairwise isomorphism matrix was the `8 x 8` identity in every checked field.

## Result

The Python QPA computation reproduces the presentation and all algebra
invariants needed for the counterexample. Two short formal steps remain:

1. Since a trivial extension is symmetric, `M=A` is a generator-cogenerator
   and `B=A^op` is self-injective. Thus `idim B=0` and
   `domdim B=infinity`, making `M` precluster tilting in the definition used by
   Marczinzik--Owens.
2. Since `M` is projective-injective, both of its `Ext^1` orthogonals are all
   of `mod(A)`. But `dim A=30>8`, so `A` is nonsemisimple and
   `add(A) != mod(A)`. Hence `M` is not 2-cluster tilting.

QPA's bounded global-dimension output by itself says only that the global
dimension exceeds two. Infinite global dimension follows instead from the
standard fact that a nonsemisimple self-injective finite-dimensional algebra
has infinite global dimension.

## Canonical implications

The computation supplies a cheap exact reproduction of Claim 62 in the Python
QPA fork. It does not enlarge the arbitrary-field scope of the proof.
