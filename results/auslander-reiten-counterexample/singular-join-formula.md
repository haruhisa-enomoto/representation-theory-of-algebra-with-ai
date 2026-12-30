# Computation: singular endomorphisms of circles, cones and joins over one-point extensions

Date: 2026-12-06T21:17:16+09:00
Agent: Claude (Fable 5.2)
Status: verified-computationally (exact over ℚ, only in the finite degree ranges listed)

## Question and scope

For 20 pairs (T, X) the program computes exactly over ℚ:

- dim Extⁿ_T(X,X) and dim Extⁿ_T(X,T) for 0 ≤ n ≤ N, where N is the last index of the lists in the table;
- in the cases with a window, dim Ext¹_T(ΩᵃX, ΩᵇX) for 0 ≤ b ≤ a+w.

Each number is compared with the value predicted in the note
[Recurrence, flows and filtrations](../../threads/auslander-reiten-counterexample/notes/2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md)
(Propositions 7.4, 7.6 and 8.3, Corollary 7.7, Theorem 8.6, Corollary 8.7, Example 8.9). The program stops at the first mismatch.

Finite boundary:

- Only the listed degrees were computed.
- The number dim Ext¹_T(ΩᵃX, ΩᵇX) is dim Hom_sg(X, X[a−b+1]) when Extⁿ_T(X,T)=0 for all n>a (claim 103). The computation shows this vanishing only up to degree N. Beyond N it is a statement of the note (`proved/agent`), not a computation.
- One field (ℚ) and one value of the scalar (q=2).
- No window was computed for the two cones on (k[a]/(aⁿ), k), where Extⁿ_T(X,T) does not vanish for large n, and for the join of three circles.

## Conventions and encoding

- The note uses left modules. The program uses QPA right modules, row vectors, and paths in traversal order (a·b means first a, then b). An arrow u→v acts as a map from the space at u to the space at v, so these are the left modules of the note for the same quiver.
- A pointed algebra is a bound quiver with a source vertex w. It is the one-point extension R[V]: R is the algebra on the other vertices and V is the radical of the projective at w. The join algebra T of two pointed algebras is their tensor product with the vertex (w,w) removed, and X is the radical of the projective at (w,w). For a single pointed algebra, T=R and X=V.
- Every module in the computation is supported away from the source, where projective resolutions over T and over the algebra with the source agree. So the program works over the algebra with the source and the numbers are Ext groups over T. The column dim T is the dimension of that algebra minus the dimension of the projective at the source.
- Extⁿ_T(X,T) is the sum over the indecomposable projectives of T, one copy of each.
- Inputs:
  - `point`: R=k, V=k.
  - `truncated_n`: R=k[a]/(aⁿ), V=k.
  - `circle_n`: R=M_h for Λ₀=k[a]/(aⁿ) and h(a)=2a (two copies of Λ₀ with loops a and b, arrows x and y with ax=xb and ay=2yb), V=Z=(k,k,1,1).
  - `circle_exterior`: the same for the exterior algebra on two generators, with h=2 on the generators.
  - `circle_syzygy_2`: R as for `circle_2`, V=ΩZ.
  - `quantum_pair`: R=k⟨x,y⟩/(x²,y²,xy+2yx) in traversal order, V=R/(x+y)R⊕R/(x+8y)R as right modules. In the left-module notation of Example 8.9 of the note this is q=1/2 and V=M₁⊕M_{q³}.
- A product `U * V` in the table is the join; `point * V` is the cone on V.

## Implementation

- Program: [`experiments/auslander-reiten-counterexample/verify_singular_join_formula.py`](../../experiments/auslander-reiten-counterexample/verify_singular_join_formula.py)
- Backend and version: qpa-rust 0.2.1 through its Python binding `qpa`, exact rational arithmetic (`qpa.Field.rational()`).
- Relevant dependency versions: Python 3.12.11, the `uv` environment of the repository.
- Exact command from repository root:

  ```bash
  uv run python experiments/auslander-reiten-counterexample/verify_singular_join_formula.py --output data/auslander-reiten-counterexample/singular-join-formula.json
  ```

  With `--fast` the four slow cases (`join_3_3`, `join_2_exterior`, `join_quantum_pair_quantum_pair`, `join_2_2_2`) are skipped; that run takes under one minute.
- Seed or nondeterminism information: none; the computation is deterministic.
- Running time of the recorded run: about 16 minutes (sum of the last column: 952 s). Program run finished at 2026-12-06T21:17:08+09:00.

## Output

- Machine-readable artifact (local, git-ignored, not tracked): `data/auslander-reiten-counterexample/singular-join-formula.json` (12640 bytes, SHA-256 `4c6920bf916930ffe929869bc6feb5767ee24610d7d569a8331136a1c8e88781`).
- Certificate or verifier: the program asserts every expected value; it printed `all 20 cases verified`.
- Decisive invariants: the table below.

## Result

All 20 cases agree with the predictions. Lists start in degree 0. In the last mathematical column, "m: v" means dim Ext¹_T(ΩᵃX, ΩᵇX)=v for m=a−b+1.

| Case | Pair | dim T | dim X | dim Extⁿ_T(X,X) | dim Extⁿ_T(X,T) | Ext¹_T(ΩᵃX, ΩᵇX) by m=a−b+1 | Seconds |
|---|---|---:|---:|---|---|---|---:|
| `circle_2` | Z over M_h, Lambda0 = k[a]/(a^2) | 8 | 2 | 1, 1, 0, 0, 0, 0, 0, 0 | 0, 2, 0, 0, 0, 0, 0, 0 | 0: 1, 1: 1; all other degrees in -5..2 give 0 (a = 1) | 0.0 |
| `circle_3` | Z over M_h, Lambda0 = k[a]/(a^3) | 12 | 2 | 1, 1, 0, 0, 0, 0, 0, 0 | 0, 2, 0, 0, 0, 0, 0, 0 | 0: 1, 1: 1; all other degrees in -5..2 give 0 (a = 1) | 0.0 |
| `circle_4` | Z over M_h, Lambda0 = k[a]/(a^4) | 16 | 2 | 1, 1, 0, 0, 0, 0, 0, 0 | 0, 2, 0, 0, 0, 0, 0, 0 | 0: 1, 1: 1; all other degrees in -5..2 give 0 (a = 1) | 0.0 |
| `circle_exterior` | Z over M_h, Lambda0 = exterior algebra on two generators | 16 | 2 | 1, 1, 0, 0, 0, 0, 0, 0 | 0, 2, 0, 0, 0, 0, 0, 0 | 0: 1, 1: 1; all other degrees in -5..2 give 0 (a = 1) | 0.1 |
| `circle_syzygy_2` | Omega Z over M_h, Lambda0 = k[a]/(a^2) | 8 | 4 | 3, 1, 0, 0, 0, 0, 0 | 4, 0, 0, 0, 0, 0, 0 | 0: 1, 1: 1; all other degrees in -6..2 give 0 (a = 1) | 0.0 |
| `cone_truncated_2` | point * (k[a]/(a^2), k) | 8 | 3 | 1, 0, 0, 0, 0, 0, 0, 0 | 0, 1, 1, 1, 1, 1, 1, 1 | not computed | 0.0 |
| `cone_truncated_3` | point * (k[a]/(a^3), k) | 11 | 3 | 1, 0, 0, 0, 0, 0, 0, 0 | 0, 1, 1, 1, 1, 1, 1, 1 | not computed | 0.0 |
| `cone_circle_2` | point * circle_2 | 27 | 5 | 1, 0, 0, 0, 0, 0, 0, 0 | 0, 0, 3, 0, 0, 0, 0, 0 | 0: 1, 1: 1; all other degrees in -5..3 give 0 (a = 2) | 0.0 |
| `cone_circle_syzygy_2` | point * circle_syzygy_2 | 29 | 9 | 1, 0, 0, 0, 0, 0, 0 | 0, 6, 1, 0, 0, 0, 0 | 0: 1, 1: 1; all other degrees in -6..3 give 0 (a = 2) | 0.0 |
| `join_2_2` | circle_2 * circle_2 | 112 | 8 | 1, 0, 0, 1, 0, 0, 0, 0 | 0, 0, 0, 8, 0, 0, 0, 0 | 0: 1, 3: 1; all other degrees in -8..4 give 0 (a = 3) | 5.2 |
| `join_2_3` | circle_2 * circle_3 | 156 | 8 | 1, 0, 0, 1, 0, 0, 0, 0 | 0, 0, 0, 8, 0, 0, 0, 0 | 0: 1, 3: 1; all other degrees in -8..4 give 0 (a = 3) | 15.1 |
| `join_3_3` | circle_3 * circle_3 | 216 | 8 | 1, 0, 0, 1, 0, 0, 0, 0 | 0, 0, 0, 8, 0, 0, 0, 0 | 0: 1, 3: 1; all other degrees in -8..4 give 0 (a = 3) | 57.4 |
| `join_2_exterior` | circle_2 * circle_exterior | 200 | 8 | 1, 0, 0, 1, 0, 0, 0 | 0, 0, 0, 8, 0, 0, 0 | 0: 1, 3: 1; all other degrees in -4..4 give 0 (a = 3) | 242.1 |
| `join_syzygy_circle` | circle_syzygy_2 * circle_2 | 128 | 14 | 1, 0, 2, 1, 0, 0, 0 | 0, 0, 16, 2, 0, 0, 0 | 0: 1, 3: 1; all other degrees in -6..4 give 0 (a = 3) | 3.4 |
| `join_syzygy_syzygy` | circle_syzygy_2 * circle_syzygy_2 | 144 | 24 | 1, 4, 4, 1, 0, 0, 0 | 0, 32, 8, 0, 0, 0, 0 | 0: 1, 3: 1; all other degrees in -6..3 give 0 (a = 2) | 3.1 |
| `quantum_pair` | V = R/(x+y)R + R/(x+8y)R over the quantum exterior algebra R | 4 | 4 | 6, 2, 0, 1, 1, 0, 0 | 4, 0, 0, 0, 0, 0, 0 | -3: 1, -2: 1, 0: 2, 1: 2, 3: 1, 4: 1; all other degrees in -8..6 give 0 (a = 5) | 0.0 |
| `cone_quantum_pair` | point * quantum_pair | 17 | 9 | 1, 0, 0, 0, 0, 0, 0, 0 | 0, 9, 2, 0, 1, 1, 0, 0 | -3: 1, -2: 1, 0: 2, 1: 2, 3: 1, 4: 1; all other degrees in -8..6 give 0 (a = 5) | 0.0 |
| `join_quantum_pair_circle` | quantum_pair * circle_2 | 84 | 14 | 1, 0, 5, 2, 0, 1, 1, 0, 0 | 0, 0, 22, 4, 0, 2, 2, 0, 0 | -1: 1, 0: 2, 2: 1, 3: 2, 5: 1, 6: 1; all other degrees in -5..7 give 0 (a = 6) | 16.7 |
| `join_quantum_pair_quantum_pair` | quantum_pair * quantum_pair | 56 | 24 | 1, 25, 20, 4, 10, 14, 4, 1, 2, 1, 0, 0 | 0, 56, 16, 0, 8, 8, 0, 0, 0, 0, 0, 0 | -5: 1, -4: 2, -3: 1, -2: 2, -1: 6, 0: 5, 1: 3, 2: 8, 3: 6, 4: 2, 5: 6, 6: 4, 7: 1, 8: 2, 9: 1; all other degrees in -6..11 give 0 (a = 10) | 193.9 |
| `join_2_2_2` | (circle_2 * circle_2) * circle_2 | 1304 | 26 | 1, 0, 0, 0, 0, 1, 0 | 0, 0, 0, 0, 0, 26, 0 | not computed | 415.2 |

What the cases test:

1. Circles (`circle_*`): Proposition 7.6. Ext*(Z,Z) has dimension 1 in degrees 0 and 1, the dual has dimension 2 in degree 1, and the singular self-maps agree with the ordinary ones.
2. Cones (`cone_*`): Proposition 8.3 and Corollary 8.7(1). The cone has no positive self-extensions, Extⁿ⁺¹_T(X,T) has the dimension of Extⁿ_R(V,R) plus that of the reduced Extⁿ_R(V,V), and the singular self-maps are those of V.
3. Joins of two circles (`join_2_2`, `join_2_3`, `join_3_3`, `join_2_exterior`): one class in degree 3, dual of dimension 8 in degree 3, singular self-maps in degrees 0 and 3 (Proposition 7.4, Theorem 8.6).
4. Joins with non-zero tensor side (`join_syzygy_circle`, `join_syzygy_syzygy`): the ordinary groups are larger, of dimensions 0, 2, 1 and 4, 4, 1 in degrees 1 to 3, and the singular self-maps are still one-dimensional in degrees 0 and 3 only (Theorem 8.6(2) and (3)).
5. An input with singular self-maps of negative degree (`quantum_pair`, `cone_quantum_pair`, `join_quantum_pair_circle`, `join_quantum_pair_quantum_pair`): Example 8.9. The join with a circle moves the reduced singular self-maps of V up by two degrees. The join of V with itself is the only case in which both factors of the tensor product have dimension greater than one: the reduced singular self-maps have total dimension 49, in degrees −5 to 9.
6. Three circles (`join_2_2_2`): one class in degree 5 and a dual of dimension 26 in degree 5 (Corollary 7.7, Theorem 8.6(3)); no window was computed.

Not computed: the removal step of the cubic removal criterion on any of these pairs; a join with a pair whose singular endomorphisms are k (Corollary 8.7(2)); other values of q; other fields.

Another session computed five of these pairs independently, by a different program and with a different formula for the singular groups
([its record](mapping-torus-join-and-cones.md): the circles for n=2 and n=3, the join `join_2_3`, the cone `cone_truncated_2`, and the cone `cone_circle_2`). The numbers agree on the common ranges.

## Canonical implications

- Supports claims 250, 251, 253, 259 and 263 of the thread catalog in the stated ranges. These claims are proved in the note; none of them rests on this computation.
