# Computation: finite-type torsion-free class with noncancellative Grothendieck monoid

Date: 2026-11-25T10:31:11+09:00
Agent: Claude Fable 5.2 (Claude Code)
Status: verified-computationally (finite inputs of a field-independent proof)

## Question and scope

Check the finite inputs of the counterexample in
[the thread note](../../threads/grothendieck-monoid-cancellation/notes/2026-11-25-103046-finite-type-torsion-free-class-with-noncancellative-monoid.md):
the algebra `A = kQ/(bc, ad)`, the eight modules of `F`, and the two objects
`X = S_v + M_a`, `Y = S_u + M_b`. Fields: `GF(2)`, `GF(3)`, `GF(5)`, `Q`.
The program verifies one witness; it is not a search. The statement over
every field rests on the proof in the note.

## Conventions and encoding

Quiver vertices `t, s, u, v`; arrows `a, b : t -> s`, `c : s -> u`,
`d : s -> v`; relations `b*c` and `a*d` with paths in traversal order. QPA
right modules, given by one matrix per arrow acting on row vectors. Dimension
vectors are ordered `(t, s, u, v)`.

## Implementation

- Program: `experiments/grothendieck-monoid-cancellation/finite_type_torsion_free_noncancellation.py`
- Backend and version: `qpa-rust` 0.2.1 through `import qpa`
- Exact command from repository root:
  `uv run python experiments/grothendieck-monoid-cancellation/finite_type_torsion_free_noncancellation.py`
- Deterministic; no seed. Run time under one second.

## Output

- Machine-readable artifact (local, untracked):
  `data/grothendieck-monoid-cancellation/finite-type-torsion-free-noncancellation.json`
- Decisive invariants, identical over all four fields unless stated:
  - `dim A = 10`, gentle;
  - the eight modules are indecomposable and pairwise nonisomorphic;
    `P_t, P_s, S_u, S_v` are the indecomposable projectives;
  - `C = P_s + M_a + M_b + P_t`: `Ext^1(C, C) = 0`, injective dimension 1;
  - `Ext^1(Z, C) = 0` for each of the eight modules `Z`;
  - the 8 x 8 table `dim Ext^1` is zero except for the four entries
    `(N_a, S_v)`, `(N_b, S_u)`, `(M_a, N_b)`, `(M_b, N_a)`, each equal to 1;
  - `Ext^1(Z, C) != 0` for `Z = S_t, S_s, R_0, R_inf`;
  - exact sequences `0 -> N_b -> P_t -> M_a -> 0`, `0 -> N_a -> P_t -> M_b -> 0`,
    `0 -> S_v -> P_s -> N_a -> 0`, `0 -> S_u -> P_s -> N_b -> 0` exist;
  - `dim X = dim Y = (1,1,1,1)`, `X` not isomorphic to `Y`,
    `dim Hom(X, Y) = dim Hom(Y, X) = 1`;
  - finite fields only: every submodule of each of the eight modules lies in
    the additive closure of the eight (submodule counts for `P_t`: 11, 12, 14
    over `GF(2)`, `GF(3)`, `GF(5)`; other counts 2, 2, 3, 3, 5, 4, 4);
  - finite fields only: `X` has 8 submodules, and the only proper nonzero
    submodules whose quotient lies in `{}^perp C` are the two direct summands.

## Result

All checks passed on 2026-11-25. A first run failed because the helper that
forms direct sums dropped its first summand; the helper now checks the
dimension vector of every sum it builds.

A separate bounded sanity check (scratch, not part of the verifier): QPA's
`all_indec_modules_of_length_at_most(7)` over `GF(2)` returns 37
indecomposables, and exactly the eight modules of `F` have `Ext^1(-, C) = 0`.
This is a bounded-length census only.

## Canonical implications

Supports claim 23 of the thread catalog.
