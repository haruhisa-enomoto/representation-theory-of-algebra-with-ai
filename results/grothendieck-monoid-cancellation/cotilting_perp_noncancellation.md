# Computation: cotilting perpendicular category with noncancellative Grothendieck monoid

Date: 2026-11-25T10:51:02+09:00
Agent: Claude Fable 5.2 (Claude Code)
Status: verified-computationally (finite inputs of a hand proof)

## Question and scope

Check the finite inputs of the counterexample in
[the thread note](../../threads/grothendieck-monoid-cancellation/notes/2026-11-25-105102-cotilting-perpendicular-category-over-a-representation-finite-algebra-with-noncancellative-monoid.md):
the Auslander algebra `Lambda` of `k[x]/(x^3)` and `E = {}^perp S_2`.
Fields: `GF(2)`, `GF(3)`, `GF(5)`, `Q`. One witness is verified; this is not a
search.

## Conventions and encoding

Quiver vertices `1, 2, 3`; arrows `a1: 1 -> 2`, `b1: 2 -> 1`, `a2: 2 -> 3`,
`b2: 3 -> 2`; relations `a1*b1` and `b1*a1 - a2*b2`, paths in traversal
order. QPA right modules. `Ext^2(Y, -)` is computed as `Ext^1` of the first
syzygy.

## Implementation

- Program: `experiments/grothendieck-monoid-cancellation/cotilting_perp_noncancellation.py`
- Backend and version: `qpa-rust` 0.2.1 through `import qpa`; AR knitting
  through `lib/python/subcat/qpa_lattice.py`
- Exact command from repository root:
  `uv run python experiments/grothendieck-monoid-cancellation/cotilting_perp_noncancellation.py`
- Deterministic; no seed. Run time under one second.

## Output

- Machine-readable artifact (local, untracked):
  `data/grothendieck-monoid-cancellation/cotilting-perp-noncancellation.json`
- Decisive invariants over all four fields:
  - `dim Lambda = 14`; simples have projective dimension at most 2 and
    `pd S_1 = 2`; `P_3` is injective;
  - `P_1`, `I_1` are uniserial of length three with tops `S_1`, `S_3`, both of
    dimension vector `(1,1,1)`, not isomorphic;
  - `N = P_3/P_1` has dimension vector `(0,1,2)`, is the syzygy of `I_1`, and
    has syzygy `P_1`; exact sequences `0 -> P_1 -> P_3 -> N -> 0` and
    `0 -> N -> P_3 -> I_1 -> 0` exist;
  - `(dim Ext^1, dim Ext^2)` into `S_2` is `(0,0)` for `P_1, N, P_3, I_1`;
    it is `(0,1)` for `P_1/soc`, `(1,0)` for `S_1`, `(0,1)` for `I_1/soc`,
    `(1,0)` for `S_3`.
- Finite fields only (QPA decomposes modules only over finite fields):
  - AR knitting exhausts with 21 indecomposables;
  - `E` has nine indecomposables, of dimension vectors `(0,1,1)`, `(0,1,2)`,
    `(1,1,0)`, `(1,1,1)` twice, `(1,2,2)` twice, `(1,2,3)`, `(2,2,2)`;
  - `E` has three Ext-injective indecomposables, of dimension vectors
    `(1,1,1)`, `(1,2,2)`, `(1,2,3)`; their sum `U` passes QPA's cotilting test
    with injective dimension 2, and `{}^perp U` has the same nine
    indecomposables.

## Result

All checks passed on 2026-11-25.

## Canonical implications

Supports claim 24 of the thread catalog.
