Date: 2026-09-26T10:12:43+09:00
Agent: codex
Status: verified-computationally, exactly the twelve presentations below over F_2

# Matching with simple subsets and perpendicular-generator summands

The union of two specified containment subgraphs has a perfect matching for
all sixteen nontrivial complementary-rank pairs of the twelve presentations
in this calculation. This is a diagnostic of a proposed proof mechanism.
No unrestricted matching theorem follows from it.

For a wide subcategory `W`, let `S(W)` be its simple-object semibrick and
let `G(W)` be the summands of the unique gen-minimal tau-rigid module `M`
with `J(M)=W`. These are the encodings in
[the two-sided shadow proof](../../threads/wide-sperner/notes/2026-09-26-100011-two-sided-shadow-bounds.md).
For `rk U=i` and `rk V=n-i`, the graphs tested have edges:

- upper: `G(V) subset G(U)`;
- lower: `S(U) subset S(V)`;
- union: either of these conditions;
- full: `U subset V`.

All are subgraphs of actual containment. Each number below is the maximum
matching size, certified by a matching and a vertex cover of equal size.
The full graph has a perfect matching in every row as well.

| Presentation key | i | Rank size | Upper | Lower | Union |
|---|---:|---:|---:|---:|---:|
| outfork | 1 | 8 | 7 | 7 | 8 |
| linear_a4 | 1 | 10 | 10 | 10 | 10 |
| linear_a4_l3 | 1 | 9 | 9 | 9 | 9 |
| star_d4 | 1 | 12 | 8 | 8 | 12 |
| cycle4_l3 | 1 | 12 | 12 | 12 | 12 |
| linear_a5 | 1 | 15 | 15 | 15 | 15 |
| linear_a5 | 2 | 50 | 50 | 50 | 50 |
| fork5_rad2 | 1 | 10 | 9 | 9 | 10 |
| fork5_rad2 | 2 | 27 | 26 | 26 | 27 |
| d5 | 1 | 20 | 13 | 13 | 20 |
| d5 | 2 | 70 | 62 | 59 | 70 |
| preproj_a3_k | 1 | 12 | 10 | 10 | 12 |
| preproj_a4 | 1 | 26 | 20 | 16 | 26 |
| commutative_square | 1 | 11 | 9 | 9 | 11 |
| e6 | 1 | 36 | 24 | 23 | 36 |
| e6 | 2 | 204 | 172 | 148 | 204 |

## A concrete limitation of each one-sided construction

The outfork is `F_2(1 -> 2 -> 3, 2 -> 4)/rad^2`. Its eight bricks give
eight atoms and eight coatoms. Both one-sided graphs have maximum matching
seven, so neither can supply a uniform proof alone. Their union has maximum
matching eight. The JSON includes the corresponding primal and dual
certificates, and the verifier checks both the edge supports and optimality.

For orientation, the lower graph has no edge out of the brick with dimension
vector `(0,1,1,1)`: it belongs to no three-element semibrick. The upper graph
has no edge into `J(S_2)`: no gen-minimal tau-rigid module with three
summands has `S_2` as a summand. These facts are visible directly in the
complete encoded face sets. They concern the restricted graphs, not a failure
of the wide-Sperner conjecture.

## Reproduction and verification manifest

Program: [two_shadow_probe.py](../../experiments/wide-sperner/two_shadow_probe.py).
The fixed `CASES` dictionary supplies all twelve quivers and truncation
lengths. The source explicitly supplies the commutative-square relation and
the preprojective relations for the two preprojective entries.
There are no random choices, sampling bounds, or enumeration caps.

From the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/wide-sperner/two_shadow_probe.py
uv run python experiments/wide-sperner/two_shadow_probe.py --verify
```

The run used Python QPA (`qpa-rust` 0.1.0) and NetworkX 3.6.1, over `F_2`.
Modules are right modules and path products follow traversal order.
Vertex labels in the quivers start at one; encoded module and wide indices
start at zero. The AR knitting queue exhausted for every presentation.
The respective indecomposable counts, in the dictionary's order, were
`8,10,9,12,12,15,10,20,13,40,11,36`.

QPA supplies indecomposables, Hom spaces, Auslander--Reiten translates,
endomorphism radicals, and the trace/epimorphism tests for gen-minimality.
Python enumerates semibricks and gen-minimal compatible summand sets.
Two independent descriptions identify each wide: its perpendicular-generator
Hom conditions and its unique full-rank semibrick inside that category.

The certificate verifier trusts the recorded QPA tables; regenerating the
file checks their origin. It checks the full semibrick enumeration and
checks gen-minimality from `Gen N = ^perp(N^perp)` for tau-rigid `N`, using
the complete Hom table. This gives a second criterion for the trace tests.
For every graph, the verifier checks distinct matching endpoints, valid
edges, a vertex cover of every edge, and equality of the two certificate
sizes. It does not rerun maximum matching.

Output: `data/wide-sperner/two_shadow_probe.json`, local and untracked.
The recorded run has 669135 bytes and SHA-256
`f823a53085c247f0e1630d7fde5dcaca97e22f0215ffe5cfc329adecb0c3e080`.
The timestamp changes on regeneration; matching choices may differ without
changing any verified optimum. Generation and standalone verification both
passed. No assertion is made that these finite-field calculations certify
the same presentations over `C`; the uniform shadow theorem itself is
field-independent and does not depend on these calculations.
