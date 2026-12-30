# ADR projective-quotient certificate

Date: 2026-10-24T08:14:11+09:00
Agent: /root/graded_realization (computation); /root (integration)
Status: verified-computationally at the exact finite GF(3) scope below.
No independent mathematical audit or owner check was performed.

Question: Is the quotient of ADR(A) by the original projectives always
of finite global dimension when A is? The certified counterexample is
the opposite of the thirteen-dimensional source from the prescribed-cut
obstruction. Its source global dimension is four, its ADR algebra has
dimension seventy-seven, and the nineteen-dimensional quotient has
Cartan determinant zero.

## Files

All paths are relative to the repository root.

- Program: `experiments/cartan-determinant-proof/verify_adr_projective_quotient.py`.
- Local certificate: `data/cartan-determinant-proof/adr-projective-quotient-GF3.json`.
- [Mathematical note](../../threads/cartan-determinant-proof/notes/2026-10-24-081411-ordinary-adr-projective-quotients-can-be-singular.md).

## Exact regeneration command

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/cartan-determinant-proof/verify_adr_projective_quotient.py --certificate data/cartan-determinant-proof/adr-projective-quotient-GF3.json
```

The constructing agent passed the preflight and complete fixed-input verifier.
The certificate was copied unchanged from that successful run; integration
checked its identity and metadata. The promoted program differs only in its
default certificate destination and passes Python syntax parsing. No broader
search, independent mathematical audit or second engine is claimed.

## Backend and conventions

* Engine: qpa-rust 0.2.1, imported as `qpa`.
* Field: exact GF(3).
* Python version is recorded at runtime in `backend.python`.
* Right R-modules; path multiplication is traversal order.
* Cartan matrices use source-row Peirce dimensions.
* The engine ADR category uses first-map-then-second composition:
  B=End_R(G)^op in ordinary function-composition notation. Its original
  projective corner is R^op. Therefore use A=R^op for the left-module
  formulation eBe=A. The input R and A both have global dimension four.

The engine's ADR ordering is source-confirmed in qpa-rust v0.2.0,
`crates/qpa-gbnp/src/algebra_conversion.rs`, lines 470--482, with proper
radical quotients constructed at lines 528--550. The verifier also
reconstructs that ordered module list through supported module operations
and checks all its Hom dimensions against the ADR Cartan matrix. There
is no Git-hash compatibility gate.

## Certificate checks

The complete run checked:

* source dimension 13 and minimal simple projective dimensions 2,4,3;
* 12 projective-cover maps, each with projective domain, surjectivity and
  isomorphism on tops;
* 9 nonzero-kernel short exact sequences;
* 3 terminal isomorphisms, each also checked through exact homology of its
  two-term complex;
* the 10-object ADR manifest and all 100 pairwise Hom dimensions;
* ADR dimension 77 and the three-vertex corner Cartan transpose;
* quotient dimension 19 and all 7 projective dimension vectors;
* the displayed 7-by-7 integer Cartan matrix and its nonzero integer kernel
  vector `(0,-1,-1,0,2,1,0)`.

The terminal two-term check avoids the already documented engine edge
case for a short-exact-sequence constructor with zero kernel; all nonzero
kernels retain the actual short exactness check.

No indefinite quotient resolution is computed. The Cartan kernel proves
infinite global dimension by the standard integer-invertibility consequence
of finite simple projective resolutions. Quasi-heredity of the ADR algebra
is the supplied ADR theorem, not a new computation of a heredity chain.

## Successful run and output identity

The final scratch run completed in 0.867757055995753 seconds and reported
197132 KiB peak RSS. The enforced guards were 180 seconds wall time and
1610612736 bytes (1.5 GiB) address-space limit.

`data/cartan-determinant-proof/adr-projective-quotient-GF3.json` has 28347 bytes and SHA-256

    cf05fc96956f253e4c24ed5be69751ee947066b007c4ab68f9146e6d5282026a

The JSON schema is `adr-projective-quotient-v1`. Top-level fields are
`schema`, `date_utc`, `backend`, `conventions`, `source`, `adr`, `quotient`,
`source_locators`, `checks`, `scope`, and `metrics`. The source field
contains the full presentation and finite resolution maps; the ADR field
contains the object manifest and Hom/Cartan matrices; the quotient field
contains its presentation, Cartan matrix and integer kernel witness.

Timing and timestamp fields vary on regeneration, so the hash identifies
this completed output rather than prescribing byte-for-byte rerun identity.
The certificate is stored locally under data/ and is not tracked by Git.
