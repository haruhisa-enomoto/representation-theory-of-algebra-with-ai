# Evaluation kernels and reverse extensions for canonical modules

Date: 2026-10-28T08:56:00+09:00
Agent: /root
Status: verified-computationally over Q for the displayed fixed inputs.

The standalone program uses qpa-rust 0.2.1 with exact rational
arithmetic, commutative quotient path algebras and right row-vector
modules. It imports no experiment and requires no earlier data file.
All Hom, Ext, kernel, socle, quotient and module-relation operations
use the native engine.

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/commutative-auslander-reiten/canonical_mixed_reverse_extensions.py --generate data/commutative-auslander-reiten/canonical-mixed-reverse-extensions.json
```

The completed run verifies:

| Input or calculation | Outcome |
|---|---|
| N(1/6859) and its A-dual over B | Dimensions 20 and 20 |
| Evaluation kernel | Equals m_B²N; dimension 3 |
| Parameter operators on the kernel | g₁, g₂, H₄ all zero |
| Type of B | 3 |
| JS fiber module | Dimension 12; socle dimension 2 |
| Canonical cover B⋉DB | Dimension 16 |
| Mixed module N⊕DB | Dimension 28; first self-Ext 275 |
| Chosen coefficient map N→B | Rank 6 |
| Kernel K and quotient W | Dimensions 14 and 3; soc K has dimension 9; W is semisimple |
| Reverse extension | Exact dimensions 28→56→28 |
| End of the mixed module | Dimension 99 |
| Hom to the reverse extension | Dimension 196, below the split threshold 198 |
| Bidirectional action at parameter one | First self-Ext dimension 271 |

The [research note](../../threads/commutative-auslander-reiten/notes/2026-10-28-085600-reverse-extensions-and-mixed-canonical-modules.md)
proves the reverse-extension injection and its consequences for
arbitrary matrix sizes. The finite calibration alone does not
establish those universal statements or any higher Ext pattern.

The local ignored artifact is
`data/commutative-auslander-reiten/canonical-mixed-reverse-extensions.json`:
8,458 bytes, SHA256
`0ac210134ce86c7c1b2294a10879cec32c7ccc5c6b5f6299ef0206cfad456838`.
It records the coefficient presentation, basis of dual maps,
evaluation-kernel inclusion, fiber presentation, canonical-cover
relations, both mixed-module actions, the reverse extension and
its exact-sequence and Hom checks. All assertions passed.

```bash
uv run python experiments/commutative-auslander-reiten/canonical_mixed_reverse_extensions.py --verify data/commutative-auslander-reiten/canonical-mixed-reverse-extensions.json
```

No independent audit or separate replay was performed. The engine
version is provenance, not a compatibility gate.
