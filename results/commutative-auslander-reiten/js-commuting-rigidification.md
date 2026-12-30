# JS rigidification by a commuting operator

Date: 2026-10-28T06:53:03+09:00
Agent: /root
Status: verified-computationally over Q in the exact finite scope below.

The [research note](../../threads/commutative-auslander-reiten/notes/2026-10-28-065303-commuting-rigidification-of-the-js-fiber.md)
gives the ring and module presentations, the all-action dimension
restriction, and the canonical-kernel obstruction. This computation
does not resolve ARC or assert any uncomputed higher Ext vanishing.

The standalone program uses qpa-rust 0.2.1, rational coefficients,
commutative quotient path algebras and right row-vector modules.
Presentation columns are module relations. Every quotient, Hom,
kernel, image, syzygy and linear-space rank is native QPA. No
experiment is imported, and there is no random input.

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/commutative-auslander-reiten/js_commuting_rigidification.py --generate data/commutative-auslander-reiten/js-commuting-rigidification.json
```

The completed generation run checks:

| Object or map | Exact result |
|---|---|
| JS module U over G | Dimensions 12 and 12; U layers (2,8,2) |
| E=End_G(U) | Graded dimensions (1,12,4) |
| Center of E | Equals the G-image; graded dimensions (1,5,4) |
| Ext¹ over the faithful G-image | Dimension 5 |
| Full End evaluation E²→U | Kernel dimension 22 |
| Ext_E¹(U,U) | Dimension 21 |
| Restriction to Ext_G¹(U,U) | Zero, target dimension 9 |
| New commutative operator algebra A | Dimension 11, layers (1,6,4) |
| New module M | Faithful, dimension 12, layers (2,8,2), G-restriction U |
| End_A(M) | Dimension 13 |
| Betti numbers in degrees 0,1,2 | 2,4,18 |
| Self-Ext in degrees 1,2,3 | 0,7,48 |
| Regular-target Ext in degrees 1,2,3 | 8,50,264 |
| ω_A⊗_A M | Dimension 12 |
| Hom_A(ω_A⊗_A M,M) | Dimension 16 |

The local ignored artifact is
`data/commutative-auslander-reiten/js-commuting-rigidification.json`:
7,854 bytes, SHA256
`d4874252ff10f376a35f586e43db13464dfd63a2bea08729181a3d3ca17bb28e`.
It records presentations, action matrices, the End basis, evaluation
matrix, restriction matrix, low resolution differentials and the
computed dimensions. All assertions passed.

Reconstruction and comparison are available with:

```bash
uv run python experiments/commutative-auslander-reiten/js_commuting_rigidification.py --verify data/commutative-auslander-reiten/js-commuting-rigidification.json
```

The engine version is provenance, not a compatibility gate. No
separate replay or independent audit was performed. The extension
of these rational ranks to characteristic-zero fields, the necessary
eleven-dimensional image for every rigid commuting action, and the
lower bound of nine on canonical-cover first Ext are separate
arguments in the note.
