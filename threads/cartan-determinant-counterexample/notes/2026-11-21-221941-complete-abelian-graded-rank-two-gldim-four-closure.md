# Complete closure of the abelian-graded rank-two global-dimension-four two-sided-peak and `Z/2`-graded cell

Date: 2026-11-21
Author: antigravity (with Z2 Rank2 Gldim4 Researcher subagent)
Status: proved/agent, unaudited (with QPA sanity checks over `GF(2)` and `GF(3)`)

## Summary

We unconditionally close the rigid `Z/2`-graded rank-two global-dimension-four residual cell left open by Claim 260 — and in fact eliminate ALL nontrivial trivial units `det C_A = h in G \ {1}` for **every** abelian group `G` and **every** field `k`:

1. **Two-sided Loewy peak closure (all abelian `G`, all fields):** If `A` is a split-basic `G`-graded `2`-vertex `k`-algebra (`e_1, e_2 in A_1`, `J(A)` `G`-homogeneous) with `gldim(A) <= 4`, some vertex is a two-sided Loewy peak, and `det C_A = epsilon * h` (`epsilon in {+1, -1}`, `h in G`), then `epsilon = +1` and `h = 1`.
2. **All-abelian trivial-unit closure (`det C_A in G`):** Combining (1) with Claim 260 Theorem 2(1) (disjoint peaks), if `det C_A = h in G`, then `h = 1`.
3. **Complete `G = Z/2` closure (all fields, all dimensions):** Every split-basic `Z/2`-graded `2`-vertex `k`-algebra `A` (`e_1, e_2 in A_0`, `J(A)` `Z/2`-homogeneous) with `gldim(A) <= 4` and `det C(A_ungr) = +1` satisfies `det C_A = 1` in `Z[Z/2]` identically (`det C_A(-1) = +1`). Consequently, no `4`-vertex split-basic CDC counterexample of `gldim <= 4` can arise as `B_2 = A # (k[Z/2])^*` from any `2`-vertex algebra `A` (without already having a `2`-vertex `gldim <= 4` counterexample).

---

## 1. Main Theorem and Self-Contained Proof

### Theorem 1 (Complete closure of rank-two, `gldim <= 4` abelian-graded trivial units)

Let `k` be any field, `G` any abelian group (written multiplicatively, identity `1`), and `A = direct-sum_(g in G) A_g` a finite-dimensional split-basic `G`-graded `k`-algebra on `2` vertices (`e_1, e_2 in A_1`, `J(A)` `G`-homogeneous) with `gldim(A) <= 4`.
1. If some vertex maximizes both left and right projective Loewy lengths and `det C_A = epsilon * h` (`epsilon in {+1, -1}`, `h in G`), then `epsilon = +1` and `h = 1`.
2. If `det C_A = h in G` (arbitrary Loewy peak configuration), then `h = 1`.
3. In particular, when `G = Z/2` (or any abelian group with `Z[G]^x = +-G`, such as `Z^r, Z/2, Z/3, Z/4, Z/6, (Z/2)^r`), `det C(A_ungr) = +1` implies `det C_A = 1` in `Z[G]` identically.

*Proof.* By Claim 260 Theorem 2(1), disjoint left/right Loewy peaks cannot occur with `epsilon = +1` and `h != 1`, so (2) and (3) follow immediately from (1).

For (1), assume WLOG vertex `1` is a two-sided Loewy peak and suppose for contradiction `det C_A = epsilon * h` with `h in G \ {1}`. By Claim 260 Theorem 2(2), writing `C_A = [[a, b], [c, d]]`, `R = e_1 A e_1`, `Gamma = e_2 A e_2`, `N = e_1 J e_2`, `M = e_2 J e_1`:
- `epsilon = +1`, `w := (B_2)_(11) = h^(-1) d - 1 in Z_(>=0)[G]` is nonzero;
- `J(Gamma)^2 = 0`, `e_2 J^4 e_2 = 0`, `J(A)^5 = 0`, `e_1 J^4 e_1 != 0`;
- `(h^(-1) - 1) sigma = 0` and `sigma' sigma = w^3` in `Z[G]`.

**Step 1 (Lenzing 1969, all characteristics): `J(A) subseteq [A, A]`.**
For any f.g. projective left `A`-module `P`, the Hattori–Stallings trace `Tr: End_A(P) ~= P^* tensor_A P -> A / [A, A]` satisfies `Tr(u o v) = Tr(v o u)`, `Tr(R_x : A -> A) = bar(x)`, and additivity on upper-triangular endomorphisms. Since `gldim(A) < infinity`, alternating-sum extension along finite projective resolutions is chain-homotopy invariant and additive on short exact sequences. For any `x in J(A)`, right multiplication `R_x: A -> A` preserves the radical filtration `A >= J >= ... >= J^L = 0` and induces `0` on every subquotient `J^m / J^(m+1)`, so `bar(x) = Tr(R_x) = 0` in `A / [A, A]`, i.e., `J(A) subseteq [A, A]`. (Note also that `e_i J e_i subseteq e_i [A, A] e_i subseteq e_i J^2 e_i` shows `Q` is bipartite without invoking Igusa's theorem.)

**Step 2 (Commutator lower bound on `ker(bar_mu)`).**
In the Peirce decomposition `A = R + N + M + Gamma`, diagonal projections of commutators satisfy `[R, R] = [J(R), J(R)] subseteq (e_1 J^2 e_1)^2 subseteq e_1 J^4 e_1`, `[Gamma, Gamma] subseteq J(Gamma)^2 = 0`, diagonal-vs-off-diagonal commutators are off-diagonal, and off-diagonal commutators `[n, m] = n m - m n` give `(n m, -m n) in J(R) + J(Gamma)`. Since `J(R) + J(Gamma) subseteq J(A) subseteq [A, A]`, projecting modulo `e_1 J^4 e_1` kills `[R, R]` and makes
```text
Phi: N tensor_k M ->> (e_1 J^2 e_1 / e_1 J^4 e_1) + J(Gamma),      n tensor m |-> (bar(n m), -m n)
```
surjective. Because `G` is abelian, `deg(n m) = deg(n) deg(m) = deg(m n)`, so `Phi` is `G`-degree-preserving. On `(e_1 J^3 e_2) tensor M + N tensor (e_2 J^3 e_1)`, we have `n m in e_1 J^4 e_1` (`bar(n m) = 0`) and `m n in e_2 J^4 e_2 = 0`. Since `Q` is bipartite, `U_12 = N / e_1 J^3 e_2` and `U_21 = M / e_2 J^3 e_1` are the arrow spaces, so `Phi` factors through a `G`-degree-preserving surjection
```text
bar_Phi = (bar_mu, -bar_nu): U_12 tensor_k U_21 ->> (e_1 J^2 e_1 / e_1 J^4 e_1) + J(Gamma).
```
Restricting to `ker(bar_mu)` yields a `G`-degree-preserving surjection `-bar_nu|_{ker(bar_mu)}: ker(bar_mu) ->> J(Gamma)`, giving the coefficientwise inequality in `Z[G]`:
```text
dim_G ker(bar_mu) >= dim_G J(Gamma) = d - 1.          (*)
```

**Step 3 (Minimal-relation upper bound on `ker(bar_mu)`).**
In the minimal `G`-graded projective resolution of `S_1` (in `G`-degree `1`),
```text
Q_2(S_1) = (A e_1 tensor W) + (A e_2 tensor V_2) --d_2--> Q_1(S_1) = A e_2 tensor U_21 --d_1--> A e_1 -> S_1 -> 0,
```
we have `Omega^2(S_1) = ker(d_1) subseteq J e_2 tensor U_21`, `dim_G W = (B_2)_(11) = w`, and `W ~= e_1 Omega^2(S_1) / e_1 J Omega^2(S_1)`. Because `Q` is bipartite, `e_1 J Omega^2(S_1) subseteq (e_1 J^2 e_2) tensor U_21 = (e_1 J^3 e_2) tensor U_21`, so the canonical projection `e_1 J e_2 tensor U_21 ->> U_12 tensor U_21` restricts to a `G`-degree-preserving map `bar_psi: W -> U_12 tensor U_21`.
- Clearly `im(bar_psi) subseteq ker(bar_mu)` (for `x = sum n_i tensor u_i in e_1 Omega^2(S_1)`, `sum n_i u_i = d_1(x) = 0`).
- Conversely, choosing a `G`-graded lift `U_21 subseteq e_2 J e_1` (`e_2 J e_1 = U_21 + e_2 J^3 e_1`), bipartiteness (`e_1 J^3 e_1 = 0`) and `J^5 = 0` give
  ```text
  e_1 J^4 e_1 = (e_1 J^3 e_2)(e_2 J e_1) = (e_1 J^3 e_2)(U_21 + e_2 J^3 e_1) = (e_1 J^3 e_2) U_21,
  ```
  so `d_1: (e_1 J^3 e_2) tensor U_21 -> e_1 J^4 e_1` is surjective. For any `z in ker(bar_mu)_g`, lift `z` to `tilde_z in (e_1 J e_2 tensor U_21)_g`; then `d_1(tilde_z) in (e_1 J^4 e_1)_g`, so `d_1(tilde_z) = d_1(y)` for some `y in ((e_1 J^3 e_2) tensor U_21)_g`, whence `x = tilde_z - y in (e_1 Omega^2(S_1))_g` satisfies `bar_psi(bar(x)) = z`.

Hence `bar_psi: W ->> ker(bar_mu)` is surjective, giving the coefficientwise inequality in `Z[G]`:
```text
w = h^(-1) d - 1 >= dim_G ker(bar_mu).          (**)
```

**Step 4 (Contradiction for all abelian `G`).**
Combining `(*)` and `(**)` gives the coefficientwise inequality `h^(-1) d - 1 >= d - 1` in `Z[G]`, i.e., `d_(h g) >= d_g` for all `g in G`. Because `d` has finite support and `g |-> h g` permutes `G`, summing over `G` forces `d_(h g) = d_g` for all `g`, i.e.,
```text
(h^(-1) - 1) d = 0     in Z[G],       whence  w = h^(-1) d - 1 = d - 1.
```
(For `G = Z/2`, `h = t`, `d = k + (k+1)t`, this already contradicts `k >= k + 1` on the `t`-coefficient!) For general abelian `G`, multiplying `sigma' sigma = w^3 = (d - 1)^3` by `(h^(-1) - 1)` and using `(h^(-1) - 1) sigma = 0` and `(h^(-1) - 1) d^m = 0` (`m >= 1`) yields
```text
0 = (h^(-1) - 1) sigma' sigma = (h^(-1) - 1)(d^3 - 3 d^2 + 3 d - 1) = -(h^(-1) - 1) = 1 - h^(-1) != 0
```
in `Z[G]`, contradiction! `QED`
