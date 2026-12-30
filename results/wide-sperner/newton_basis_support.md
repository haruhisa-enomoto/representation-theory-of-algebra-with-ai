# Newton-basis support constraints on the outfork

Date: 2026-09-26T15:52:42+09:00
Agent: codex
Status: verified-computationally for the frozen outfork fan over Q

The prescribed basis is `z_W=product_(B in S(W)) z_B`, where each
`z_B` is the brick Newton-polytope divisor. This calculation proves
that the space of linear classes whose multiplication is supported
on adjacent wide containment is exactly `span_Q{z_1,z_3,z_4}`.

Five forbidden coefficients have rank five on the eight-dimensional
linear-class space. The supplied inverse certifies their independence.
The full support equations annihilate the displayed three-dimensional
space, and its three generators have square zero. The accompanying
[proof note](../../threads/wide-sperner/notes/2026-09-26-155353-newton-basis-multiplication-obstruction.md)
deduces the rank-at-most-six endpoint obstruction and its product
consequence. It separately proves that this outfork fan and its labels
are field-independent, using the complete module classification and
the four almost-split sequences. The computation itself uses the
previously certified `F_2` categorical input and rational fan arithmetic.

## Inputs and exactness

The algebra is the right-module outfork `1->2->{3,4}` with both
length-two paths zero. It has eight indecomposables, twelve g-rays,
and thirty-two maximal cones. The frozen inputs are:

- `data/wide-sperner/two_shadow_probe.json`, SHA-256
  `f823a53085c247f0e1630d7fde5dcaca97e22f0215ffe5cfc329adecb0c3e080`;
  [categorical manifest](two_shadow_probe.md).
- `data/wide-sperner/dual_perpendicular_basis.json`, SHA-256
  `530186581be373f0656e08639da66c02360d7592b2b3df9c9e61382c14851053`;
  [fan and provenance manifest](dual_perpendicular_basis.md).

The parent records were generated and verified using Python QPA
(`qpa-rust` 0.1.0). This program does not repeat their module census
or replace its module operations. It checks the input hashes and
performs only rational fan localization and linear algebra, using
SymPy 1.14.0. No floating-point rank calculation or random sampling
is used.

The verifier checks the Newton-basis pairing determinants, reconstructs
all adjacent multiplication matrices, verifies the selected forbidden
rows and the inverse of their minor, checks the full support kernel,
and checks the three square-zero identities. Evaluation at `(1,1,1,1)`
and `(1,2,3,4)` gives identical multiplication matrices. This is a
consistency check of the localization implementation, not a second
implementation of the module category.

## Reproduction and output

Program: [newton_basis_support.py](../../experiments/wide-sperner/newton_basis_support.py).
After restoring the two parent inputs if needed, run from the repository root:

```text
uv run python experiments/wide-sperner/newton_basis_support.py
uv run python experiments/wide-sperner/newton_basis_support.py --verify
```

Generation and standalone verification passed. The parent manifests
give their own generation commands; the new calculation is deterministic
apart from its timestamp.

Output: `data/wide-sperner/newton_basis_support.json`, local and untracked,
2047 bytes. SHA-256:
`02ccf0ce61a9ce46fc2f73a276b6fab304628fa99c2384c5c4a817c241576ac4`.
