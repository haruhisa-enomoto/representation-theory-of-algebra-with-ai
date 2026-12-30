# The block-triangular step of theorem P82-1, on the engine

Date: 2026-08-01
Thread: gorenstein-symmetry-proof (stratum P-74, claim 82)
Status: verified-computationally, closed scope; 352 presentations, 0
failures, negative control fails all 176

## What is being tested

Theorem P82-1 (claim 82(a)) reduces GSC to the strongly connected
components of the quiver. Its structural step is elementary and is the
only new part of the argument, so it is the part worth checking on the
engine:

1. order the components `C_1, …, C_m` by reachability; then
   `e_j A e_i = 0` for `j > i`, so `A` is block triangular;
2. the diagonal corner `e_i A e_i` is the algebra of the INDUCED
   subquiver on `C_i` with the induced relations.

Both are dimension statements. For right modules the indecomposable
projective is `P_v = e_v A`, so its dimension vector reads off a whole
row of the corner table `dim e_v A e_w`. Test (1) checks the backward
entries are zero; test (2) rebuilds each component algebra from its
subquiver and compares its corner table with the diagonal block.

## Exact scope

| quiver | arrows | components | presentations |
| --- | --- | --- | --- |
| `S_C2` | `a:1→2, b:2→3, c:3→2` | `{1}`, `{2,3}` | 8 |
| `C2_S` | `a:1→2, b:2→1, c:2→3` | `{1,2}`, `{3}` | 8 |
| `C2L_S` | `a:1→2, b:2→1, x:1→1, c:1→3` | `{1,2}`, `{3}` | 160 |

Ideals: every `GF(2)`-subspace of the degree-two span, block by block,
plus `rad^L`. On `C2L_S` the pair `(ab, xx)` is parallel, so 32 of its
160 ideals are NON-MONOMIAL — the theorem is not being tested only on
monomial algebras. Run at `L = 4` and at `L = 5`: 176 presentations
each, 352 in total.

## Outcome

| run | presentations | failures |
| --- | --- | --- |
| `L = 4` | 176 | 0 |
| `L = 5` | 176 | 0 |
| `L = 4`, component order REVERSED (negative control) | 176 | **176** |

Runtime 0.4 s and 0.9 s.

The negative control is the point: with the components in the wrong
order every single presentation fails the backward-corner test. So the
test discriminates, and the 0 failures in the correct order are
information rather than a tautology.

## Honest limits

- This checks the STRUCTURAL step of P82-1, not the finitistic-dimension
  inequality. That inequality is Fossum--Griffith--Reiten LNM 456
  Theorem 5.2, quoted from two secondary sources, primary text not held
  in `references/`. Nothing here audits it.
- Three quivers, two components each, `GF(2)`, ideals generated in
  degree two.

## Reproduce

```text
uv run python experiments/gorenstein-symmetry-proof/p74-scc-block-triangular-check.py \
  --loewy 4 --out data/gorenstein-symmetry-proof/p74-scc-block-triangular-gf2.json
uv run python experiments/gorenstein-symmetry-proof/p74-scc-block-triangular-check.py \
  --loewy 5 --out data/gorenstein-symmetry-proof/p74-scc-block-triangular-gf2-loewy5.json
uv run python experiments/gorenstein-symmetry-proof/p74-scc-block-triangular-check.py \
  --loewy 4 --negative-control --out /tmp/p74-negative.json
```

Engine: the Rust QPA port through its Python binding (`qpa-rust`).
