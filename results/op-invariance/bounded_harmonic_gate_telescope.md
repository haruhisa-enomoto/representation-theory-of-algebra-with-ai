# Bounded-harmonic gate telescope

Run: `2026-07-16T19:31:34+09:00`

Command: `uv run python experiments/op-invariance/bounded_harmonic_gate_telescope.py`

| control | box states | Q/S profile | characteristic cycles | cyclewise zero? |
|---|---:|---|---|---|
| hereditary inward A3 | 288 | `[1, 3, 5, 6, 5, 3, 1]` | `0→3→2→5 ; 1→4` | no |
| hereditary subspace D4 | 829440 | `[1, 4, 9, 16, 23, 28, 30, 28, 23, 16, 9, 4, 1]` | `0→4→8 ; 1→5→9 ; 2→6→10 ; 3→7→11` | no |
| hereditary equioriented A4 | 34560 | `[1, 4, 9, 15, 20, 22, 20, 15, 9, 4, 1]` | `0→4→7→8→3 ; 1→5→9→2→6` | no |

For every nonprojective mesh `y` with `x=τy`, the run checks pointwise on the complete box that

`F_Q(y)−F_S(x)=(1_{δ_y=h_y}−1_{δ_x=h_x})(q−R_y)`,

and checks the equivalent rectangular transfer identity as the difference of two outer products (rank at most two). It then pairs the projective factors with injective factors through the Nakayama evaluation pairing and verifies the full ordered product telescope for every box state.

## Endpoint diagnostic

- hereditary inward A3: interior current `2*q^2 + 4*q^3 - q^4 - 5*q^5 - 3*q^6`; boundary current `-2*q^2 - 4*q^3 + q^4 + 5*q^5 + 3*q^6`.

- hereditary subspace D4: interior current `5*q^2 - 4*q^3 + 26*q^4 + 6*q^5 + 3*q^6 - 21*q^7 - 29*q^8 - 35*q^9 - 42*q^10 - 20*q^11 - 7*q^12`; boundary current `-5*q^2 + 4*q^3 - 26*q^4 - 6*q^5 - 3*q^6 + 21*q^7 + 29*q^8 + 35*q^9 + 42*q^10 + 20*q^11 + 7*q^12`.

- hereditary equioriented A4: interior current `-3*q - 2*q^2 + 2*q^3 + 5*q^4 + 6*q^5 - 9*q^6 - 25*q^7 - 20*q^8 - 10*q^9 - 3*q^10`; boundary current `3*q + 2*q^2 - 2*q^3 - 5*q^4 - 6*q^5 + 9*q^6 + 25*q^7 + 20*q^8 + 10*q^9 + 3*q^10`.

In all three controls the boundary current is the exact negative of the interior current. The `cyclewise zero?` column records whether this cancellation already occurs within each complete cycle of the extended translation permutation in the displayed characteristic-block product order. Product-replacement currents depend on that order, so the nonzero entries rule out this literal cycle-block telescope, not every possible invertible-pair transport. This calculation does not prove the cancellation for an arbitrary directed AR quiver; it isolates the remaining theorem as transport of the rank-two endpoint defect through the projective/injective characteristic boundary and across branching middle terms.
