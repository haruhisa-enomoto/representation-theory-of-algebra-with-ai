# Selective image enlargement of the finite-syzygy category

Date: 2026-10-24T03:19:49+09:00
Agents: /root/graded_realization (construction); /root (canonical verification)
Status: verified-computationally over GF(2); characteristic-two scalar extension
is proved/agent. Not independently audited or owner-checked.

## Scope and outcome

For the fixed 48-dimensional ADR algebra of global dimension four in
[the evidence note](../../threads/cartan-determinant-proof/notes/2026-10-24-031949-loop-free-image-repair-still-has-singular-graded-corner.md),
the calculation reconstructs exactly two finite module categories: the
eleven original projective/simple/syzygy objects, and their enlargement by
the three specified image modules. It is not a census of algebras or modules.

The enlarged endomorphism algebra has dimension 242 and radical dimension
228. Its radical-power dimensions, starting at degree zero, are

```text
242, 228, 202, 171, 140, 109, 83, 61, 42, 27, 17, 9, 4, 1, 0.
```

All fourteen diagonal components of J/J² vanish. The old eleven-object
category has exactly one self-loop at each of K2 and K3. Thus the enlargement
removes every categorical self-loop. Nevertheless its graded projective
corner has determinant `1-t^4+t^5`, just as before. The exact change is

```text
C14(t) = (I+(t^4-t^3)E34) C11(t),
```

with one-based matrix indices. This certifies infinite global dimension of
both graded corners. The original algebra has Cartan determinant one.
Neither full image closure nor closure under syzygies of the new objects is
asserted. The note supplies the field-extension argument and conventions.

## Program and reproduction

The driver is
[`verify_selective_image_corner.py`](../../experiments/cartan-determinant-proof/verify_selective_image_corner.py),
with adjacent companion
[`selective_image_radical_powers.g`](../../experiments/cartan-determinant-proof/selective_image_radical_powers.g).
Run from the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python tools/research_preflight.py --profile qpa-gap
timeout 180s uv run python experiments/cartan-determinant-proof/verify_selective_image_corner.py --output-dir .research-scratch/cartan-determinant-proof/selective-image-graded-corner --timeout 175
mkdir -p data/cartan-determinant-proof/selective-image-graded-corner
cp .research-scratch/cartan-determinant-proof/selective-image-graded-corner/certificate-GF2.json data/cartan-determinant-proof/selective-image-graded-corner/certificate-GF2.json
```

The canonical run used the equivalent scratch output directory
`.research-scratch/cartan-determinant-proof/2026-10-24-continuation/canonical-selective-image/`
and completed in 60.12 seconds. Both preflights passed. The driver imposes a
1.5 GiB address-space limit and a remaining-time limit on GAP; the outer
command imposes the wall limit. No random seed or sampling is used.

Runtime versions: Python 3.12.11, qpa-rust 0.2.1, GAP 4.11.1, QPA 1.36,
SymPy 1.14.0. All algebra and module operations use QPA or the supported GAP
operations used by QPA. SymPy only handles integer-polynomial matrices.

QPA reconstructs the algebra and modules, computes Hom bases and the small
diagonal endomorphism radicals, and embeds these blocks by its direct-sum
maps. The radical of the whole category algebra is their standard
Krull–Schmidt assembly. GAP checks the exported basis ranks, the complete
orthogonal projectors, all radical powers, and the Peirce dimensions. The
driver also checks all seven original syzygy identities, split residue
quotients, both Cartan specializations, the graded determinants and the row
identity. No global bound-quiver reconstruction is required.

## Local output

The single promoted data file is

```text
data/cartan-determinant-proof/selective-image-graded-corner/certificate-GF2.json
```

SHA-256 of the archived canonical run:

```text
1191c000630595d0eff975f1b41f4d24ca8b18f38664c5850b9883d90627c9ad
```

It contains both complete graded matrices and their layer coefficients,
radical-power dimensions, diagonal J and J² dimensions, all self-loop
counts, module/Hom dimensions, residue dimensions, syzygy checks, backend
versions, and the verified row identity. Runtime fields can differ on
regeneration; the hash identifies these archived bytes rather than requiring
byte-for-byte runtime equality. The exported matrix bases, GAP input and
diagnostic logs remain reproducible scratch intermediates.
