# Finite certificate for the Hopf silting-liftability counterexample

Date: 2026-09-11T12:19:20+09:00
Agent: /root
Status: verified-computationally

The successful exact computation checks E=F₂<x,y>/(x²,y²,xyxy+yxyx),
its three-dimensional graded right module M, and the homogeneous
isomorphism DM⊗M≅F₂⊕E[4]. The
[complete proof](../../threads/homological-implications/notes/2026-09-11-122030-hopf-counterexample-to-silting-liftability.md)
uses this construction to refute Hanihara–Iyama's universal liftability
conjecture. The dg-category conclusions are proved there, not computed here.

## Reproduction

From the repository root, generate the fixed certificate and verify it:

```bash
uv run python experiments/homological-implications/hopf_silting_liftability.py --write-certificate
```

To verify the existing certificate:

```bash
uv run python experiments/homological-implications/hopf_silting_liftability.py
```

The session's `qpa` preflight passed before the computations. Backend:
Rust QPA Python binding, package `qpa-rust` version 0.1.0. Coefficients:
the exact field F₂. Modules are right modules; matrices act on row
vectors; path products follow traversal order. Degrees are cohomological,
with |x|=|y|=2, M in degrees 0,2,4 and V[j]ⁱ=Vⁱ⁺ʲ.

## Scope and expected output

The verifier reconstructs the quotient with QPA and checks:

- dim E=8, with ordered basis 1,x,y,xy,yx,xyx,yxy,xyxy;
- all 64 basis products and the homogeneous symmetric Frobenius pairing
  of degree eight;
- validity of the module matrices e₀x=e₁ and e₁y=e₂;
- the QPA-checked explicit isomorphism k⊕E→Endₖ(M), together with
  every matrix entry's grading, giving k⊕E[4]≅DM⊗M;
- the seven-generator cobar differential obtained from the reduced
  multiplication table, its degrees, and δ²=0 using QPA's free
  path-algebra arithmetic.

The output has `verified: true`, `algebra_dimension: 8`,
`module_dimension: 3`, `ungraded_module_end_dimension: 2`,
`frobenius_degree: 8`, and `cobar_differential_square_zero: true`.
The integer Euler characteristics are χ(E)=8, χ(M)=3 and χ(k)=1.
The explicit tensor-isomorphism matrix and input gradings are in the
certificate, and all 64 product indices are in the verification output.
There is no search bound, random seed or untested tail in this finite check.

## Local output manifest

- `data/homological-implications/hopf-silting-liftability.json`:
  the fixed input certificate, including graded module and isomorphism matrices.
- `data/homological-implications/hopf-silting-liftability-verification.json`:
  successful QPA verification, multiplication table and runtime provenance.
- `data/homological-implications/hanihara-iyama-liftability-forward-citations.json`:
  current source-citation discovery; OpenAlex completed with zero citations,
  Semantic Scholar failed with HTTP 429. Overall provider coverage is incomplete.

All data files are ignored local artifacts. The tracked verifier regenerates
the finite certificate. The symbolic orbit proof and its independent audit
establish the identity over every field of characteristic two without
relying on the QPA computation. No claim of publication novelty is made.
