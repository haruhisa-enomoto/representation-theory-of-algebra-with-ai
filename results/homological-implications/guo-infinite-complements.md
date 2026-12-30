# Finite certificate for Guo's complement counterexample

Date: 2026-09-11T13:55:04+09:00
Agent: /root
Status: verified-computationally

The exact rational computation checks A=kQ/(ab), k=ℚ, where Q is the oriented
triangle 1 --a→ 2 --b→ 3 --c→ 1, together with T=S3⊕P2⊕P3 and
M=P3/soc P3. The [complete proof](../../threads/homological-implications/notes/2026-09-11-135504-guo-infinite-complement-counterexample.md)
uses its completed 4-Calabi–Yau completion over C to refute Guo's
Conjecture 7.10. The dg-category and infinite-family conclusions are
proved there, not computed here.

## Reproduction and conventions

Generate the fixed certificate and verify it from the repository root:

```bash
uv run python experiments/homological-implications/guo_infinite_complements.py --write-certificate
```

To verify the existing certificate, omit `--write-certificate`.
The `qpa` preflight passed this session. The successful run was
2026-09-11T13:49:42+09:00. Backend: Rust QPA through Python,
package `qpa-rust` version 0.1.0, Python 3.12.11. Coefficients are
exact rationals. All modules are right modules, matrices act on rows,
and path products follow traversal order. No GAP is used.

The module M has dimension vector (1,0,1), with c represented by [1]
and the other arrow maps zero. Pi=e_i A and Si=top Pi. These inputs,
the quiver and relation, the nine basis words, and the expected
invariants are preserved in the certificate and generator.

## Exact scope and expected values

The verifier uses QPA for every algebra and module operation. It checks:

- dim A=9, basis e1,e2,e3,a,b,c,bc,ca,bca, and simple projective
  dimensions (2,1,1).
- The injection P1→P3 has cokernel S3 and is a minimal left
  add(P2⊕P3)-approximation: the nonzero factorization spans Hom(P1,P2).
- T has projective dimensions (1,0,0) and all nine first self-Ext
  dimensions zero. Hom(T,M) has dimension vector (0,0,1), and
  Ext^1(T,M)=0.
- M has terminal minimal resolution P3,P2,P3,0, projective dimension
  two, and self-Ext dimensions (1,0,1,0) in degrees 0 through 3.
- The diagonal A-bimodule has projective dimension two with zero
  degree-three projective term. Hochschild cohomology dimensions are
  (2,1,0,0), and homology dimensions are (3,0,0,0), in degrees 0 through 3.
  Homology uses D Tor_(A^e)(A,A)=Ext_(A^e)(A,DA).

The terminal resolutions certify all higher vanishing, rather than
only a bounded range. The output has `verified: true`,
`mutation_exact_sequence_and_approximation: true`, and
`terminal_diagonal_resolution: true`. A sanity check replacing M's
c-matrix by [0] was rejected before computation with a nonzero exit.
There is no search bound or random seed in this fixed verification.

## Local output manifest

- `data/homological-implications/guo-infinite-complements.json`:
  the fixed finite-algebra and module certificate.
- `data/homological-implications/guo-infinite-complements-verification.json`:
  the successful verification, terminal-resolution values and runtime provenance.
- `data/homological-implications/guo-complement-forward-citations.json`:
  the source-citation discovery and explicit provider identity audit.

The citation discovery command was
`uv run python tools/reference_citations.py arxiv:1201.1822v1 --json`.
OpenAlex resolved the correct target and retrieved three raw citations.
Semantic Scholar conflated the paper with arXiv:1005.3564; its reported
55-record completion is invalid for this target. The saved wrapper
records this mismatch and does not claim complete provider coverage.
Publication novelty is unassessed.

All data outputs are ignored local files. The tracked verifier regenerates
the finite certificate. The symbolic proof and its independent audit
establish the result over C without treating the rational calculation
as a computation of the cluster category.
