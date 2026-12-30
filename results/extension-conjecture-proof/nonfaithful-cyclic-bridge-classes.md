# Fixed checks for nonfaithful cyclic-bridge theorems

Date: 2026-09-05T12:42:47+09:00
Agent: codex
Status: verified-computationally in the exact scope below

The [uniform proof](../../threads/extension-conjecture-proof/notes/2026-09-05-124247-nonfaithful-cyclic-bridges-and-self-tor.md)
proves infinite marked self-Ext using the finite prefix and the corner
tails. This computation checks fixed examples in its different length
cases and in a family with an additional complementary loop.

## Reproduction

```bash
uv run python experiments/extension-conjecture-proof/verify_nonfaithful_cyclic_bridge_classes.py --output data/extension-conjecture-proof/nonfaithful-cyclic-bridge-classes.json
```

The deterministic run uses the QPA Rust port through Python, distribution
`qpa-rust` version `0.1.0`, after a successful QPA preflight. Modules are
right modules, vertex order is `p,q`, and path products use traversal
order. Coefficients are `Q`, `GF(2)`, and `GF(5)`.

The local ignored output is
`data/extension-conjecture-proof/nonfaithful-cyclic-bridge-classes.json`.
The tracked verifier and this manifest reproduce the data.

## Exact scope and results

On the quiver `x:p->p, a:p->q, b:q->p`, use the relations

```text
x^2-ab,       x^N,       x^l a,       b x^m.
```

All three fields gave the following results. Each row records the
four Peirce dimensions as the two projective dimension vectors.

| `(N,l,m)` | `dim A` | Peirce rows | Kernel dimensions on `(U,V)` |
|---|---:|---|---|
| `(4,2,3)` | 12 | `(4,2),(3,3)` | `(2,1)` |
| `(5,3,4)` | 16 | `(5,3),(4,4)` | `(2,1)` |
| `(6,4,5)` | 20 | `(6,4),(5,5)` | `(2,1)` |
| `(6,4,4)` | 19 | `(6,4),(4,5)` | `(2,2)` |
| `(6,4,6)` | 21 | `(6,4),(6,5)` | `(2,0)` |
| `(6,6,6)` | 25 | `(6,6),(6,7)` | `(2,2)` |

The verifier checks the indicated loop and bridge lengths, corner
dimensions, and the identities `st=ts` and `t^2=s^3` for `s=ba`,
`t=bxa`. Kernel dimensions in the last column follow from these
certified normal forms and the action image `k+x^2R_j`; they are
explicitly labelled as normal-form consequences in the JSON.

For the quiver with an additional loop `z:q->q`, use

```text
x^2-ab,       bx^2a,       az,       zb,       z^r-bx^3a.
```

For `r=2,3,5`, in each of the three fields, dimensions are respectively
`19,20,22`, with Peirce rows `(6,4),(4,r+3)`. The element `z^r=st`
is nonzero, `z^(r+1)=0`, and `z` annihilates both bridges and the
elements `s,t`. Each bridge action has kernel `(z)`, of dimension `r`.
The projective top vectors through degree three are
`(1,0),(1,1),(1,1),(1,1)` in these nine checks.

All 27 checks passed. The recorded resolution prefixes are sanity checks,
not evidence of unrestricted recurrence on their own. The linked proof
establishes infinitely many returns for every admissible ideal in the
three-arrow class and at both vertices of the additional-loop family
for every `r>=2`, over every field.
