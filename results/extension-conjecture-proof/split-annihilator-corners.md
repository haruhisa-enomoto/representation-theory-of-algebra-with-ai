# Noncommutative split-annihilator corners

Date: 2026-09-05
Agent: codex
Status: verified-computationally (the nine presentations specified below)

The computation checks the noncommutative examples accompanying the
[retraction and constant-tail proof](../../threads/extension-conjecture-proof/notes/2026-09-05-131623-split-annihilators-and-constant-corner-tails.md).
Infinite-degree conclusions are proved in that note; the present
calculation verifies finite presentations and resolution prefixes.

## Reproduction

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/extension-conjecture-proof/verify_split_annihilator_corners.py --output data/extension-conjecture-proof/split-annihilator-corners.json
```

Engine: QPA Rust port through Python bindings, package `qpa-rust 0.1.0`.
Fields: `Q`, `GF(2)`, and `GF(5)`. Modules are right modules and path
products are in traversal order. Minimal projective multiplicities
are the top dimension vectors of QPA's projective resolution objects.

The machine-readable output is the ignored local file
`data/extension-conjecture-proof/split-annihilator-corners.json`.
Its invocation completed successfully with nine checks. No random
choices or coverage caps are involved.

## Presentations and scope

For `N=4,5,6`, put `L=N-2`. Use vertices `p,q`, arrows
`x:p->p`, `a:p->q`, `b:q->p`, and `z,w:q->q`, and relations

```text
x^2-ab, x^L a, b x^L, b x^(L-2) a, b x^(L-1) a,
z^2, w^2, wz, az, aw, zb, wb.
```

Deleting `z,w` and their relations gives the retract algebra `B`.
The larger algebra has complementary corner
`E_L x_k k<z,w>/(z^2,w^2,wz)`. The proof's normal form identifies
the action kernel with the span of `z,w,zw`; the verifier checks
its annihilation products and `wz=0`, `zw!=0` explicitly.

The following values agree over all three fields. Peirce rows list
the dimensions of `pA` and `qA`, respectively.

| N | dim B | dim A | Peirce rows | Marked self-Ext dimensions, degrees 0--5 |
|---|---|---|---|---|
| 4 | 9 | 12 | `(4,2); (2,4)` | `1,1,1,2,4,9` |
| 5 | 13 | 16 | `(5,3); (3,5)` | `1,1,1,2,4,9` |
| 6 | 17 | 20 | `(6,4); (4,6)` | `1,1,1,2,4,9` |

The retract's marked dimensions in degrees zero through five are
`1,1,1,0,1,1` for every listed `N`. The verifier checks the
degreewise dimension inequality for the split injection of Yoneda
algebras through degree five. That numerical check is separate from
the proof of the actual split injection in every degree.

It also checks the exact nilpotency index `N` of `x`, the exact
bridge lengths `L`, the algebra and Peirce dimensions, and both
annihilation products between the kernel generators and the reverse
pairing image. These finite checks do not establish a growth formula
for the displayed self-Ext dimensions or the constant-tail theorem.
