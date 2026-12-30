# Computation: middle-size polynomial of pretorsion theories at q = -1

Date: 2026-09-23T17:36:37+09:00
Agent: Claude Opus 5.5
Status: verified-computationally

## Question and scope

For a representation-finite algebra `A` put
`H_A(q) = sum over (T,F) in PT(A) of q^{|T ∩ F|}`, where `|C|` counts
indecomposable isomorphism classes. The question is the value `H_A(-1)`
and its relation to the reduction class 𝔄 of
`threads/pretorsion-partner/notes/2026-09-23-173637-middle-parity-identity.md`.

Exact scope over `GF(2)`:

1. **Named examples (6):**
   - linear `A_3`;
   - the cyclic Nakayama algebra with Kupisch series `(3,3,2)`;
   - the radical-square-zero algebras of the doubled `A_3` and `A_4` quivers;
   - the preprojective algebra `Π(A_3)`;
   - the radical-square-zero algebra of `1 ⇄ 2` with a loop at `1`.
2. **Radical-square-zero stratum.**
   - The stratum is every connected algebra `kQ/rad^2`, with `Q` a simple
     digraph on at most 3 vertices (loops allowed, no multiple arrows)
     whose separated graph is a disjoint union of ADE Dynkin trees, up to
     digraph isomorphism. There are 56 isomorphism classes.
   - Computed: the 48 classes with at most 18 indecomposables (2 on one
     vertex, 6 on two, 40 on three).
   - Excluded: the 8 three-vertex classes with 33 indecomposables, which
     are listed in the JSON under `skipped_over_max_ind`.

## Conventions and encoding

- Right modules; QPA path convention (left to right).
- A subcategory is recorded as a set of indices into the AR-knitted list of
  indecomposables.
- `reducible` means: the greedy sequence of moves reaches the zero category.
  The moves are
  - delete a vertex whose simple module is projective or injective in the
    current subcategory;
  - delete an indecomposable that is projective and injective in it.

## Implementation

- Program: `experiments/pretorsion-partner/pretorsion_middle_parity.py`.
- Method: τ-classification of pretorsion partners (pretorsion-partner claims
  58--59). Pairs are `(T,Z)` with `T` quotient-closed, `Z = T ∩ Sub Z`, and
  `Z ⊇ T ∩ Sub(τ M_T)`.
- Module computations: Python QPA binding (`import qpa`, Rust port,
  qpa-rust 0.1.0), through `subcat.qpa_lattice`. This covers AR knitting,
  traces, rejects, `τ`, and isomorphism tests.
- Command from the repository root:
  `uv run python experiments/pretorsion-partner/pretorsion_middle_parity.py --named --rad2-stratum`
- The run is deterministic.
- Run time: about 4 minutes. Each 18-indecomposable case takes 20--30 s.

## Output

- Machine-readable: `data/pretorsion-partner/pretorsion_middle_parity.json`
  (local, untracked). It holds, per case, `H`, `H(-1)`, `|L_Q|`, `|PT|`,
  `reducible`, and the reduction steps.
- Decisive invariants:

| case | ind | abs(PT) | H(-1) | reducible |
|---|---:|---:|---:|---|
| linear `A_3` | 6 | 155 | 1 | yes |
| cyclic Nakayama `(3,3,2)` | 8 | 383 | 1 | yes |
| rad² doubled `A_3` | 9 | 652 | 0 | no |
| rad² doubled `A_4` | 16 | 32620 | 0 | no |
| `Π(A_3)` | 12 | 1842 | 0 | no (reduces to doubled `A_3`) |
| rad² `1 ⇄ 2` with a loop at `1` | 8 | 176 | 0 | no |

- Stratum, 48 cases:

| `(reducible, H(-1))` | cases |
|---|---:|
| `(yes, 1)` | 30 |
| `(no, 0)` | 12 |
| `(no, -7)` | 4 |
| `(no, -8)` | 1 |
| `(no, -6)` | 1 |

The six cases with negative values all have 5 arrows and 18
indecomposables; vertex labels and arrow lists are in the JSON.

## Cross-checks

- **GAP census.** For `A_3`, the doubled `A_3` algebra, `Π(A_3)` and the
  cyclic Nakayama `(3,3,2)` algebra, the whole polynomial `H` agrees with
  the GAP/QPA Theorem A census
  (`experiments/pretorsion-partner/pretorsion_residual_qpa.py`). These two
  runs differ in engine and in pretorsion criterion.
- **Dual count.** For the `-6` and `-8` cases and for the doubled `A_3`
  algebra, `H` agrees with an independent count over second halves. That
  count uses the dual classification: `τ^{-1}` of the split injectives of
  `F`, and quotient closure inside `F`.
- **GAP census for a negative case.** For the `-6` case (`kQ/rad^2` with
  arrows `1→2, 1→3, 2→1, 2→3, 3→1`), the GAP/QPA Theorem A census gives
  the same 27656 pretorsion theories and the identical polynomial `H`
  (run time about 52 minutes).
- **Torsion pairs.** `Π(A_3)` has 24 torsion pairs, matching the known
  count `|S_4|`.

## Result

- Every reducible case gives `H(-1) = 1`, as Corollary 3 of the note
  predicts.
- Every non-reducible case in scope gives a value other than 1: either 0
  or a negative value. So membership in 𝔄 was exactly detected by
  `H(-1) = 1` in this scope, and the value on non-reducible algebras is
  not constant.
