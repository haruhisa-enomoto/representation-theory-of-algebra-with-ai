# A 15-dimensional derived-delooping counterexample: finite verification

Date: 2026-09-06T22:56:05+09:00
Agent: codex

The exact QPA checks pass for the algebra `B=[[k,D(A)],[0,A]]`, where
`A=k<x,y>/(all words of length three)`, over Q and F_2. The all-field
proof that `ddell B=2>Findim B^op=1` is in the
[proof note](../../threads/homological-implications/notes/2026-09-06-225605-derived-delooping-exceeds-finitistic-dimension.md).

Run from the repository root:

```bash
uv run python experiments/homological-implications/verify_derived_delooping_gap.py --out data/homological-implications/derived-delooping-gap.json
```

The verifier uses the QPA Rust port through its Python bindings,
`qpa-rust` 0.1.0, with Python 3.12.11. The qpa preflight passed before
the computation. Modules are right modules, paths multiply in traversal
order, and the left witness is computed as a right module over an
explicitly reversed presentation. All arithmetic is exact.

In each field the checks establish:

- Dimensions: A has dimension 7; B and its opposite have dimension 15.
- For `I=D(_A A)`, `R=rad I` has dimension 3 and simple socle.
  `Hom_A(I,A)` has dimension 16 and every basis map kills R.
  `Hom_A(R,A)` has dimension 8 and every basis map kills `soc R`.
  QPA's exact torsionlessness decision independently returns false for R.
- With `S=A/rad A` and `L=A/(rad A)^2`, the identities are
  `Omega S=L²`, `Omega L=S⁴`, and `Omega I=L⁶ direct-sum S³`.
- The source simple T of B has `Omega T=(0,I)` and
  `Omega² T=(0,L⁶ direct-sum S³)`. Its first three projective terms have
  dimension vectors `(1,7)`, `(0,28)`, and `(0,63)` in vertex order `(v,o)`.
- The left module inflated from `_A A` has projective dimension 1;
  its first syzygy has dimension vector `(7,0)` and is projective.

The machine-readable certificate contains the quiver, signed path relations,
dual-word matrices, software information, and these checked invariants:
`data/homological-implications/derived-delooping-gap.json`.
This data file is local and ignored by Git; the command regenerates it.

The finite checks do not compute the supremum over arbitrary modules or
search every derived certificate. Those two quantifiers are addressed by
the proof note. No broad enumeration or extra implementation of module
operations is used.
