# Core-weight-0 homotopy pushout obstruction, same-side C-projective amalgamated free product rigidity, rank-1 X^2=2X unification, and flat A!=B / both-injective pushout scans

Date: 2026-11-22
Author: antigravity
Status: proved/agent, unaudited (Theorems 1–3); verified-computationally over QQ (qpa-rust 0.2.1) and GF(10007)

## Summary

Addressing the surviving homotopy pushout frontiers of Claims 272 and 278 (strictly flat `A != B` all-vertex coupled ungradable quotient pushouts with all-9/9 `H_1 != 0`, and both-injective / neither-surjective amalgamated pushouts `P = A *_C^L B`), we construct explicit witnesses evading both Claim 278 mechanisms (strictly flat `A != B` hits with zero even-loop zero-diff generators through degree `4`, and opposite-sign flat `(C, A, B)` hits with strict monotone spectral-sequence drops) and prove **three general arbitrary-field, arbitrary-rank structural obstructions** explaining why every hit across all tested surjective, both-injective, and mixed pushout families fails to terminate:

1. **Core-Weight-`0` Homotopy Pushout Obstruction (Theorem 1 — all fields, all ranks, corollary of Claim 274):** If `f: C -> A` and `g: C -> B` are weight-`0` homomorphisms of `Z_(>= 0)`-weight-graded finite-dimensional finite-`gldim` algebras (`X = direct-sum_(w >= 0) X^(w)`, where `X^(0)` may be an arbitrary ungradable core such as `C7u` or `C6u`), then `P = A *_C^L B` inherits a `Z_(>= 0)`-weight grading with `P^(0) ~= A^(0) *_(C^(0))^L B^(0)`; hence properness of `P` forces **`det(M_P) = det(M_(P^(0)))`**. In particular, whenever `f^(0), g^(0)` are isomorphisms onto a `det = +1` core `C_0` (attaching positive-weight arrows/ideals to any ungradable core `C_0`), **every** `det(M_P) = -1` pushout (surjective, both-injective, or mixed) is unconditionally non-proper (`dim H_*(P) = infinity`) over every field.
2. **Same-Side `C`-Projective Amalgamated Free Product Rigidity (Theorem 2 — all fields, all ranks):** For unital `E`-algebra inclusions `C >-> A`, `C >-> B` of split-basic finite-dimensional algebras with `A / C` and `B / C` both right `C`-projective (or both left `C`-projective), `H_A = (I + D_A) H_C`, `H_B = (I + D_B) H_C` (`D_A, D_B >= 0`), and Cohn's normal form shows `dim_k(A *_C B) < infinity` if and only if `D_A D_B` is nilpotent, in which case `H(A *_C B) = M_P^(-1)` and **`det(M_P) = det(M_A) det(M_B) / det(M_C)`** (`= +1` whenever `C, A, B` have `det = +1`).
3. **Rank-`1` Difference `X^2 = 2 X` Unification (Theorem 3 — all fields, all ranks):** For any homotopy pushout `P = A *_C^L B` with finite-dimensional `Q = H_0(P)`, `det C(Q) = +1`, `det(M_P) = -1`, and `rank(M_P - C(Q)^(-1)) = 1`, `X := I - H_Q M_P` automatically satisfies `tr(X) = 2` and **`X^2 = 2 X`**, unifying Claim 278's flat 9-arrow hit, flat quotient hits `H2`/`H3`, and all `21` `C7u` 1-arrow both-injective hits.
4. **Empirical Both-Injective Non-Positivity & All-Arrow-Rigid Cyclic Seeds (`QQ` [QPA] & `GF(10007)`):** Across `3,254` finite-dimensional `A *_C B` `det(M_P) = -1` both-injective hits (2v/3v/4v ordered, non-ordered quadratic, ungradable `C7u`, `Cu3`), **`0 / 3,254`** satisfy `M_P^(-1) >= 0`; across `1,350` irreducible `C7u` neither-surjective-nor-injective `det = -1` triples, **`0`** satisfy `M_P^(-1) >= 0`. Constructing all-arrow-rigid (`Z_(>= 0)`-weight-rigid) cyclic seeds `C8u` (`dim 60, gldim 4`) and `C9u` (`dim 88, gldim 5`) evading Theorem 1 yields `0` strictly flat len-`2` quotients and `0` `det = -1` hits.

---

## 1. Three Structural Homotopy Pushout Obstructions

### Theorem 1 (Core-weight-`0` homotopy pushout obstruction — all fields, all ranks)

Let `k` be an arbitrary field and `C -> A`, `C -> B` weight-preserving homomorphisms of `Z_(>= 0)`-weight-graded finite-dimensional `k`-algebras of finite global dimension (`X = direct-sum_(w >= 0) X^(w)`, where `X^(0)` need not be semisimple or positively gradable). Then the connective dg algebra `P = A *_C^L B` is smooth and inherits a `Z_(>= 0)`-weight grading `P = direct-sum_(w >= 0) P^(w)` with `P^(0) ~= A^(0) *_(C^(0))^L B^(0)`. If `P` is proper (`dim_k H_*(P) < infinity`), then
```text
det(M_P) = det(chi(P)) = det(chi(P^(0))) = det(M_(P^(0))).
```
In particular, if `C^(0) -> A^(0)` and `C^(0) -> B^(0)` are isomorphisms onto a finite-`gldim` core `C_0` with `det C(C_0) = +1` (e.g., attaching positive-weight arrows and/or killing positive-weight ideals over any ungradable core `C_0` such as `C7u`, `C6u`, or `Cu3`), then **every** `det(M_P) = -1` pushout `P = A *_C^L B` (surjective, both-injective, or mixed) is unconditionally non-proper (`dim_k H_*(P) = infinity`).

*Proof.* Taking a `Z_(>= 0)`-weight-graded semi-free resolution `R_A -> A` over `C` (whose weight-`0` part `R_A^(0) -> A^(0)` is a semi-free resolution over `C^(0)` since weights are `>= 0`), `P = R_A *_C B` is a `Z_(>= 0)`-weight-graded connective dg algebra with `P^(0) = R_A^(0) *_(C^(0)) B^(0) ~= A^(0) *_(C^(0))^L B^(0)`. Since `C, A, B` have finite global dimension (hence are smooth), their homotopy pushout `P` is smooth. Applying Claim 274(2) directly gives `det(chi(P)) = det(chi(P^(0)))` whenever `P` is proper. When `C^(0) ~= A^(0) ~= B^(0) ~= C_0`, `P^(0) ~= C_0`, giving `det(M_P) = det(M_(C_0)) = +1`, contradicting `det(M_P) = -1`. `QED`

### Theorem 2 (Same-side `C`-projective amalgamated free product rigidity — all fields, all ranks)

Let `k` be an arbitrary field and `C >-> A`, `C >-> B` unital `E`-algebra inclusions (`E = k^m`) of split-basic finite-dimensional `k`-algebras such that `A / C` and `B / C` are **both projective right `C`-modules** (or dually both projective left `C`-modules). Write `H_A = (I + D_A) H_C` and `H_B = (I + D_B) H_C` (`D_A, D_B >= 0` the nonnegative integer multiplicity matrices of `A / C` and `B / C` in `add(C_C)`). Then:
1. `dim_k(A *_C B) < infinity` **if and only if** `D_A D_B` is nilpotent.
2. Whenever `dim_k(A *_C B) < infinity`, `H(A *_C B) = (I + D_B)(I - D_A D_B)^(-1)(I + D_A) H_C = M_P^(-1)` and
   ```text
   det(M_P) = det(M_A) det(M_B) / det(M_C).
   ```
   In particular, if `det C(C) = det C(A) = det C(B) = +1`, then **`det(M_P) = +1` unconditionally** (never `-1`).

*Proof.* Since `A / C` and `B / C` are projective (hence flat) right `C`-modules, `A ~= C direct-sum (A / C)` and `B ~= C direct-sum (B / C)` as right `C`-modules, and Cohn's normal form for the amalgamated free product gives a filtration whose associated graded `E`-bimodule is the alternating tensor sum
```text
gr(A *_C B) ~= C direct-sum (A / C) direct-sum (B / C) direct-sum (A / C tensor_C B / C) direct-sum (B / C tensor_C A / C) direct-sum ...
```
Because `A / C in proj(C^op)` has Peirce matrix `D_A H_C` and `B / C in proj(C^op)` has Peirce matrix `D_B H_C`, the `n`-th alternating summands have Peirce dimension matrices `D_A D_B ... H_C` and `D_B D_A ... H_C`. Since `H_C >= I` has nonnegative entries with positive diagonal, this sum is finite-dimensional iff `(D_A D_B)^r = 0` for large `r`, i.e., `D_A D_B` is nilpotent. In that case `H(A *_C B) = (I + D_B)(I - D_A D_B)^(-1)(I + D_A) H_C`. Directly computing `M_P = H_A^(-1) + H_B^(-1) - H_C^(-1)` yields
```text
M_P = H_C^(-1) ((I + D_A)^(-1) + (I + D_B)^(-1) - I)
    = H_C^(-1) (I + D_A)^(-1) (I - D_A D_B) (I + D_B)^(-1),
```
whose inverse is `H(A *_C B)`. Taking determinants and using `det(I - D_A D_B) = 1` (by nilpotency of `D_A D_B`) gives `det(M_P) = det(H_C)^(-1) det(I + D_A)^(-1) det(I + D_B)^(-1) = det(M_A) det(M_B) / det(M_C)`. The left-projective case is dual via `(-)^op`. `QED`

### Theorem 3 (Rank-`1` difference `X^2 = 2 X` unification — all fields, all ranks)

For any homotopy pushout `P = A *_C^L B` with finite-dimensional `Q = H_0(P)`, `det C(Q) = +1`, `det(M_P) = -1`, and `rank(M_P - C(Q)^(-1)) = 1`, the matrix `X := I - H_Q M_P = H_Q (C(Q)^(-1) - M_P)` satisfies `rank(X) = 1`, `tr(X) = 2`, **`X^2 = 2 X`**, and `M_P^(-1) = (I - X) H_Q != H_Q`.

*Proof.* Since `rank(X) = 1`, `det(I - X) = 1 - tr(X)`. On the other hand `I - X = H_Q M_P`, so `det(I - X) = det(H_Q) det(M_P) = (+1)(-1) = -1`, giving `tr(X) = 2`. Every rank-`1` matrix satisfies `X^2 = tr(X) X`, so `X^2 = 2 X`, and `(I - X)^2 = I - 2 X + X^2 = I` gives `M_P^(-1) = (I - X)^(-1) H_Q = (I - X) H_Q != H_Q`. `QED`

---

## 2. Computational Evidence (`QQ` [QPA 0.2.1] & `GF(10007)`, `.research-scratch/cartan-determinant-counterexample/2026-11-22-sub9-flat-pushouts/`)

1. **Strictly flat `A != B` all-3-vertex coupled `C7u` pushouts (Target 1, Regime 1A):**
   - Exhaustive 8-arrow scan (`48` configs): `0` strictly flat `A != B` hits.
   - 9-arrow scan: `24` strictly flat `A != B` hits, including `7` with `H_1(P_gr) != 0` covering all 3 vertices (`6` on all `9/9` Peirce blocks). Flagship hits `H5` and `H6` (`dim(C,A,B,Q) = (70,41,45,41)`, QPA/`QQ` `gldim = (5,4,5,4)`, `tr(X) = 1, X^2 != 2X`, **zero** even-loop zero-diff generators through degree `4`, all `9/9` `H_1 != 0`) exhibit exact zero drop across all `36` Peirce blocks: `H_0..H_3(P_u) = H_0..H_3(P_gr) = [41, 21, 67, 46]` (`H5`) and `[41, 21, 39, 21]` (`H6`). All `24` are unconditionally non-proper by Theorem 1 (`w(C7u) = 0, w(extra) = 1`).
2. **Opposite-sign flat `(C, A, B)` pushouts with strict monotone drops (Target 1, Regime 1B):**
   - On `W8` (`dim 72, gldim 4` over `QQ` in QPA), `A = C/U_m, B = C/(U_p, (6,7))` (`dim_u = (72,52,40,36)` vs `dim_gr = (72,52,40,40)`, `gd = (4,4,5,>8)`, `HH_1(Q) = 0`, `det(M_P) = -1` irreducible) drops monotonically from `H_0..H_2(P_gr) = [40, 16, 96]` to `H_0..H_2(P_u) = [36, 12, 96]` (killing both deg-`1` zero-diff generators), yet is still non-proper by Theorem 1 (`w(a_5) = w(a_6) = 0`, `w(others) = 1`).
3. **All-arrow-rigid (`Z_(>= 0)`-weight-rigid) cyclic seeds:** `C8u` (`dim 60, gldim 4, HH_1 = 0`) and `C9u` (`dim 88, gldim 5, HH_1 = 0`) over `QQ` force `w(a_i) = 0` for every arrow (evading Theorem 1), but admit `0` strictly flat len-`2` quotients and `0` `det = -1` hits.
4. **Both-injective & mixed pushouts (Target 2):**
   - Across `3,254` finite-dimensional `A *_C B` `det(M_P) = -1` both-injective hits (`26` at `2v L=7`, `578` at `2v L=8`, `2,379` at `3v L=7,8` including `920` opposite-side `C`-proj and `0` same-side `C`-proj confirming Theorem 2, `200` at `4v L=8`, `7` at `3v L=9` multi-arrow, `32` non-ordered quadratic, `21` on `C7u` all satisfying `X^2 = 2X`, `11` on `Cu3`), **`0 / 3,254`** satisfy `M_P^(-1) >= 0` (and all `10` `M_P^(-1) >= I` triples among `66,447` `3v L=7` both-inj triples have infinite-dimensional `A *_C B`).
   - Across `1,350` irreducible `C7u` neither-surjective-nor-injective `det = -1` triples, **`0`** satisfy `M_P^(-1) >= 0` (and all are non-proper by Theorem 1).
