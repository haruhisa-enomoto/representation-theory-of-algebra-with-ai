Date: 2026-11-22T08:19:02+09:00
Agent: antigravity

# Obstruction to pure new-layer gluing in two-brick radical quotients (Claim 49 / `O1`)

Status: `proved/agent` (all-field construction and finite-field QPA certificates over `F_2, F_3`, not independently audited, not owner-checked); accompanied by certificates in [`refutations_aut_o5_pnew.md`](../../../results/wide-sperner/refutations_aut_o5_pnew.md).

## 1. Main results

In Claim 49 (`2026-09-26-165632-two-brick-overlap-reduction.md` and `2026-09-26-170657-identify-the-two-brick-overlap.md`), for a representation-finite algebra `A` and radical ideal `I subset rad A` affecting exactly two bricks `S, T` with nonsplit extension `0 -> X -> T -> S -> 0`, the new layer `P_new = {W in wide(A) : S(W) cap {S, T} != empty}` has rank-symmetric decomposition `w_{P_new}(t) = t w_B(t) + t w_E(t)` (where `B, E` have rank `n - 2`, their overlap and the `T`-star are shifted copies of `wide(D)` of rank `n - 3`, and `B` has `R_B = wide(B) \ (wide(D) union St_B(X))`).

**Theorem 1 (Failure of pure new-layer matching in Claim 49).**
Let `k` be any field, and let `A_7 = k Q_7 / rad^2` where `Q_7` has vertices `{1, 2, 3, 4, 5, 6, 7}` and `8` arrows:
`2 -> 1, 3 -> 1, 4 -> 1, 5 -> 2, 5 -> 3, 1 -> 5, 6 -> 7, 6 -> 4`.
Then:
1. `A_7` is a connected representation-finite radical-square-zero algebra over every field `k` (its separated quiver `Q_sep(Q_7)` is the disjoint union of Dynkin quivers `D_4 + A_4 + A_3 + A_2 + A_1`, giving `22` indecomposables, all bricks, independent of `k`), with wide rank vector `W(A_7) = (1, 22, 131, 303, 303, 131, 22, 1)`.
2. The radical ideal `I = (6 -> 7)` affects **exactly two bricks**:
   - `S = [6 -> 7]` (dimension vector `(0, 0, 0, 0, 0, 1, 1)`), and
   - `T = [4 <- 6 -> 7]` (dimension vector `(0, 0, 0, 1, 0, 1, 1)`),
   fitting into the unique nonsplit extension `0 -> S_4 -> T -> S -> 0` (with `X = S_4`).
3. The Claim 49 stars are `B = rad2_5_nonSB^{op}` (`n = 5`, arrows `2->1, 3->1, 4->1, 5->2, 5->3, 1->5`, `rad^2 = 0`), `D = B/(e_4)` (`n = 4`), and `E = D x k` (`n = 5`).
4. The induced new-layer subposet `P_new = {W in wide(A_7) : S(W) cap {S, T} != empty}` has rank-symmetric Whitney vector `(0, 2, 29, 88, 88, 29, 2, 0)`, yet **fails Hall at `p = 3`**: the maximum matching between `P_new(3)` and `P_new(4)` inside `P_new` has size **`87 / 88`** (Hall cut `|X| = 39 > 38 = |N(X)|`, deficit `1`).
5. Full `wide(A_7)` still admits a perfect matching `303 / 303` between ranks `3` and `4`; every perfect matching of `wide(A_7)` MUST match at least one element of `P_new(3)` upward into `wide_4(A_7/I)` via `(T2)` brick-splitting (`S = [6 -> 7]` splitting into `{S_6, S_7}`).

**Proposition 2 (Standalone `R_B` failure).**
For the 5-vertex radical-square-zero algebra `B_5 = rad2_5_nonSB = k(1->2, 1->3, 1->4, 2->5, 3->5, 5->1)/rad^2` (`Q_sep = D_4 + A_4 + A_2`, `17` indecomposables = `17` bricks over every field `k`, `W = (1, 17, 55, 55, 17, 1)`), with `X = S_4` and `D = B_5/(e_4)`: the rank-symmetric remainder `R_{B_5} = wide(B_5) \ (wide(D) union St_{B_5}(S_4))` has Whitney vector `(0, 8, 22, 22, 8, 0)` and fails Hall at `p = 2` with maximum matching **`21 / 22`** (Hall cut `|X| = 6 > 5 = |N(X)|`, deficit `1`).

## 2. Field-independence justification

Both `B_5` and `A_7` are radical-square-zero algebras whose separated quivers are disjoint unions of Dynkin trees (`D_4 + A_4 + A_2` for `B_5`; `D_4 + A_4 + A_3 + A_2 + A_1` for `A_7`). By Gabriel's classification of `rad^2 = 0` algebras, the indecomposable modules, dimension vectors, Hom dimensions, Auslander--Reiten translation `tau`, semibricks, wide subcategories, and wide inclusion posets are completely independent of the base field `k`. (Explicit QPA verification over both `F_2` and `F_3` confirms identical tables, `21/22` on `R_{B_5}`, `87/88` on `P_new(A_7)`, and `303/303` on `wide(A_7)`.)

## 3. Structural mechanism of the obstruction

In `A_7`, the subposet `P_new` is obtained by gluing the shifted `S`-star in `B` (which contains the deficient remainder `R_B` with matching `21/22`) to the `T`-star and the shifted `S`-star in `E = D x k`. Because `E = D x k` has an isolated simple `[6 -> 4]` that interacts only with `D`, the cross-containments inside `P_new` cannot absorb the `1`-element matching deficit inherited from `R_B`. Thus, unlike the one-brick and greatest-simple-wide cases of Claim 46 (where `P_new` always decomposes cleanly into centered `wide(B_E)` copies and matches internally), two-brick radical quotients with overlapping coatoms do NOT satisfy pure new-layer matching: any valid proof of two-brick strong-Sperner transfer MUST allow matching edges crossing from `P_new` into `wide(A/I)`.

## Canonical implications

- Refutes pure new-layer matching inside `P_new` for Claim 49's two-brick radical quotient overlap over every field `k` (sharpening the exact obstruction of `O1`).
- Establishes that two-brick strong-Sperner transfer cannot be proved by partitioning `wide(A) = wide(A/I) disjoint-union P_new` and matching the two pieces separately; cross-boundary containments into `wide(A/I)` are indispensable.
