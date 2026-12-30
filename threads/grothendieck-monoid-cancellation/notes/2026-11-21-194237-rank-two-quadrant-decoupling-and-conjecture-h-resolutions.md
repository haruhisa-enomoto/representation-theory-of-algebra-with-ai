# Rank-2 Quadrant Decoupling and Unconditional Resolution of Conjecture (H) / Demonet's Conjecture for Radical-Cube-Zero, Radical-Square-Zero-Vertex, and Commutative-Vertex Triangular Two-Point Algebras

- Date: 2026-11-21T19:42:37+09:00
- Thread: `grothendieck-monoid-cancellation`
- Author: Antigravity
- Status: `proved/agent` (constructing-agent proofs; not independently audited; not owner-checked)
- Related claims: Claims 13, 18, 19, 20 (`CLAIMS.md`)

## Overview

In `notes/2026-11-21-192053-conjecture-h-rank-two-collapse-and-e-finite-reduction.md` (Claim 19), we proved that for every 2-point finite-dimensional algebra `A` over an algebraically closed field `k`, Conjecture (H) (`Property (H) => tau-tilting finite`) is logically equivalent to Demonet's Lattice Point Conjecture (`E-finite => tau-tilting finite`), the Second brick-Brauer--Thrall Conjecture, Enomoto's Infinite Semibrick Conjecture, and Mousavand's Unique-Rank-`n`-Semibrick Conjecture.

Here we push directly into that rank-2 frontier and prove four theorems over an **arbitrary field `K`** (with all proofs self-contained, characteristic-free, and requiring no monomial hypothesis):

1. **Theorem 1 (Exact Quadrant Decoupling — all 2-point algebras, arbitrary field `K`):** Every cone of the `g`-fan `Delta(A)` of a 2-point algebra `A` lies in a single closed quadrant of `R^2`, and the off-diagonal quadrants `Delta(A) cap Q_IV` and `Delta(A) cap Q_II` coincide ray-for-ray and cone-for-cone with those of the two upper-triangular 2-point algebras `Lambda_IV = [[E_1, M_{12}], [0, E_2]]` and `Lambda_II = [[E_2, M_{21}], [0, E_1]]`. Consequently, `A` is `tau`-tilting finite (resp. lattice-point rigid / `E`-finite) if and only if both `Lambda_IV` and `Lambda_II` are. Thus Conjecture (H) and Demonet's Conjecture for **all** 2-point algebras reduce exactly to triangular 2-point algebras.
2. **Theorem 2 (Complete classification & unconditional resolution for `J_i^2 M_{ij} = M_{ij} J_j^2 = 0` — arbitrary field `K`, arbitrary non-monomial relations):** For every basic split 2-point `K`-algebra `A` satisfying `J_i^2 M_{ij} = 0` and `M_{ij} J_j^2 = 0` for both `(i, j) in {(1, 2), (2, 1)}`—which includes **every** split 2-point algebra with `(rad A)^3 = 0` (removing the monomial and algebraically closed assumptions of Qi Wang, `arXiv:2206.00239v2`, Theorem 1.2) AND **every** split 2-point algebra with `(rad E_1)^2 = (rad E_2)^2 = 0` (even when `(rad A)^3 != 0`, covering arbitrary loops and relations)—`tau`-tilting finiteness, lattice-point rigidity (Demonet's Conjecture), rigidity of just the **six** vectors `{(+-1, -+1), (+-2, -+1), (+-1, -+2)}`, and explicit bimodule dimension criteria are all equivalent over **every** field `K` (and equivalent to Property (H) over every algebraically closed field `k`). Whenever finite, `# 2-silt A <= 14` (and `<= 10` when `J_i M_{ij} J_j = 0`, in particular when `(rad A)^3 = 0`).
3. **Theorem 3 (One-sided-simple-vertex triangular algebras `Lambda = [[K, M], [0, E_2]]` — commutative `E_2` of arbitrary nilpotency index, or arbitrary non-commutative `E_2` with `M J_2^3 = 0`):** Over any field `K`:
   - **(A) Commutative local `E_2` (arbitrary nilpotency index):** `Lambda` is `tau`-tilting finite `<=>` lattice-point rigid `<=>` `(1, -1)` and `(2, -1)` are rigid `<=>` `M` is uniserial of length `dim_K M <= 3` (`# 2-silt Lambda <= 8`).
   - **(B) Arbitrary non-commutative local `E_2` with `M J_2^3 = 0` (in particular `(rad Lambda)^4 = 0`):** `Lambda` is `tau`-tilting finite `<=>` lattice-point rigid `<=>` `(1, -1), (2, -1), (3, -1)` are rigid `<=>` `dim_K(M J_2^r / M J_2^{r+1}) <= 1` for `r = 0, 1, 2` (`dim_K M <= 3`, `E_2 / Ann(M)` isomorphic to `K[x]/(x^d)` for `d <= 3` or the 4-dimensional upper-triangular local algebra `T_3^{eq}(K)`, `# 2-silt Lambda <= 8`).
   - **(C) Non-commutative unbounded-length contrast:** For every `d >= 1`, `Lambda_d = [[K, K^d], [0, T_d^{eq}(K)]]` (where `T_d^{eq}(K)` is the algebra of upper-triangular `d x d` matrices with equal diagonal entries) is `tau`-tilting finite with `dim_K M = d` and exactly `d` interior rays `(d, -1), (d-1, -1), ..., (1, -1)` in `Q_IV`.
4. Over every algebraically closed field `k`, combining Theorems 2 and 3 with Claim 19(3) resolves **Conjecture (H)**, **Demonet's Lattice Point Conjecture**, **2nd bBT**, **Enomoto's ISC**, and **Mousavand's `U-n-SB` Conjecture** unconditionally for all algebras in Theorems 2 and 3.

---

## Conventions

Let `K` be any field and `A` a basic finite-dimensional `K`-algebra with `n = 2` indecomposable projective right `A`-modules `P_1, P_2` (all results apply identically to left modules via `A^{op}`). Set:
- `E_i := End_A(P_i)` (finite-dimensional local `K`-algebra) and `J_i := rad(E_i)`;
- `M_{12} := Hom_A(P_2, P_1)` as an `(E_1, E_2)`-bimodule under composition `(v, f, u) |-> v o f o u`, and `M_{21} := Hom_A(P_1, P_2)` as an `(E_2, E_1)`-bimodule.
- `A` is **split** if `E_i / J_i ~= K` for `i = 1, 2` (equivalently `End_A(S_i) ~= K`; automatic over algebraically closed `K`, and for any quiver algebra `KQ/I` over any field `K`).

For a 2-term complex `T = (P_2^b --F--> P_1^a)` (`a, b >= 0`) in `K^b(proj A)` with `F in Mat_{a x b}(M_{12})`:
- The `g`-vector of `T` in the basis `[P_1], [P_2]` of `K_0(proj A) = Z^2` is `[T] = (a, -b)`.
- A morphism `T -> T[1]` in `C^b(proj A)` is an arbitrary matrix `H in Mat_{a x b}(M_{12})`, and it is null-homotopic if and only if `H = F U + V F` for some `U in Mat_{b x b}(E_2)` and `V in Mat_{a x a}(E_1)`. Thus
  ```text
  Hom_{K^b(proj A)}(T, T[1]) ~= coker(psi_F : Mat_{b x b}(E_2) x Mat_{a x a}(E_1) -> Mat_{a x b}(M_{12})),
  psi_F(U, V) = F U - V F.
  ```
- More generally, for `U = (P_2^{b_1} --F_1--> P_1^{a_1})` and `V = (P_2^{b_2} --F_2--> P_1^{a_2})`, `Hom_{K^b(proj A)}(U, V[1]) = 0` holds if and only if every `H in Mat_{a_2 x b_1}(M_{12})` admits a representation
  ```text
  H = F_2 X + Y F_1    (X in Mat_{b_2 x b_1}(E_2), Y in Mat_{a_2 x a_1}(E_1)).
  ```
- A lattice point `(a, -b) in Z_{>0} x Z_{<0}` is **rigid** (lies in `|Delta(A)|`) if and only if there exists `F in Mat_{a x b}(M_{12})` such that `T = (P_2^b --F--> P_1^a)` is presilting (`Hom_{K^b}(T, T[1]) = 0`, i.e., `psi_F` is surjective).

---

## Theorem 1: Exact Quadrant Decoupling for All 2-Point Algebras (Arbitrary Field `K`)

**Theorem 1.** *Let `K` be any field and `A` a basic 2-point finite-dimensional `K`-algebra with `E_i = End_A(P_i)`, `M_{12} = Hom_A(P_2, P_1)`, `M_{21} = Hom_A(P_1, P_2)`. Define the two triangular 2-point `K`-algebras*
```text
Lambda_IV := [[E_1, M_{12}], [0, E_2]],      Lambda_II := [[E_2, M_{21}], [0, E_1]].
```
*(In `mod-Lambda_IV`, the indecomposable projectives `P_1' = (E_1, M_{12})` and `P_2' = (0, E_2)` satisfy `End(P_i') = E_i`, `Hom(P_2', P_1') = M_{12}`, and `Hom(P_1', P_2') = 0`; similarly for `Lambda_II` with indices swapped.) Then:*
1. *Every minimal 2-term presilting complex `T = (P^{-1} --f--> P^0)` in `K^b(proj A)` satisfies `add(P^{-1}) cap add(P^0) = {0}`.*
2. *Every cone of the `g`-fan `Delta(A)` lies entirely in one of the four closed quadrants `Q_I, Q_II, Q_III, Q_IV` of `R^2`. Moreover, `Delta(A) cap Q_I = {C(P_1 (+) P_2)}`, `Delta(A) cap Q_III = {C(P_1[1] (+) P_2[1])}`, and as fans of cones (ray-for-ray and cone-for-cone),*
   ```text
   Delta(A) cap Q_IV = Delta(Lambda_IV) cap Q_IV,      Delta(A) cap Q_II = Delta(Lambda_II) cap Q_II
   ```
   *(identifying `(a, -b)` in `Q_IV` for `Lambda_IV` and `(-a, b)` in `Q_II` with `(b, -a)` in `Q_IV` for `Lambda_II`).*
3. *Consequently, `A` is `tau`-tilting finite (resp. lattice-point rigid) if and only if both `Lambda_IV` and `Lambda_II` are `tau`-tilting finite (resp. lattice-point rigid).*

### Proof

**(1)** Suppose for contradiction that an indecomposable projective `P_i` is a direct summand of both `P^{-1}` and `P^0` in a minimal 2-term presilting complex `T = (P^{-1} --f--> P^0)`. Minimality means `f in rad_A(P^{-1}, P^0)`. Let `h : P^{-1} -> P^0` be the projection onto a direct summand `P_i` of `P^{-1}` composed with the inclusion into a direct summand `P_i` of `P^0`. Then `h notin rad_A(P^{-1}, P^0)`. Since `Hom_{K^b(proj A)}(T, T[1]) = 0`, `h` is null-homotopic: `h = f u + v f` for some `u in End_A(P^{-1})` and `v in End_A(P^0)`. Because `rad_A` is a two-sided ideal of `proj A`, `f in rad_A` implies `f u + v f in rad_A(P^{-1}, P^0)`, contradicting `h notin rad_A`.

**(2)** Since `n = 2`, by (1) every minimal 2-term presilting complex `T = (P^{-1} -> P^0)` in `K^b(proj A)` falls into one of four mutually exclusive shapes (up to summands on the coordinate axes):
- `P^{-1} = 0` (`T in add(P_1 (+) P_2)`, cone in `Q_I`);
- `P^0 = 0` (`T in add(P_1[1] (+) P_2[1])`, cone in `Q_III`);
- `P^{-1} in add(P_2)` and `P^0 in add(P_1)` (`T = (P_2^b --F--> P_1^a)`, `a, b >= 0`, cone in `Q_IV`);
- `P^{-1} in add(P_1)` and `P^0 in add(P_2)` (`T = (P_1^a --G--> P_2^b)`, `a, b >= 0`, cone in `Q_II`).

For any `T = (P_2^b --F--> P_1^a)` in `Q_IV`, the condition `Hom_{K^b}(T, T[1]) = 0` is equivalent to surjectivity of `psi_F(U, V) = F U - V F`, which depends exclusively on `(E_1, E_2, M_{12})` and is completely identical in `K^b(proj A)` and `K^b(proj Lambda_IV)`. Likewise, `End_{K^b}(T) = ker(psi_F)` (hence indecomposability and Krull--Schmidt decompositions of `T`) is identical in both categories. Thus `2-psilt(A) cap Q_IV = 2-psilt(Lambda_IV) cap Q_IV` and `Delta(A) cap Q_IV = Delta(Lambda_IV) cap Q_IV`. By symmetry, `Delta(A) cap Q_II = Delta(Lambda_II) cap Q_II`.

**(3)** Follows immediately from (2), since `|Delta(A)|` is the union of its four closed quadrant intersections, and `A` is `tau`-tilting finite if and only if `Delta(A)` has finitely many cones (`DIJ`, `arXiv:1503.00285v6`, Theorem 4.2 / Asai `2604.04505v2`, `Prop_brick_infin`). `Q.E.D.`

---

## Theorem 2: Complete Classification for Split 2-Point Algebras with `J_i^2 M_{ij} = M_{ij} J_j^2 = 0` (Arbitrary Field `K`)

**Theorem 2.** *Let `K` be any field and `A` a basic split 2-point `K`-algebra (`E_i / J_i ~= K` for `i = 1, 2`). Assume that for both `(i, j) in {(1, 2), (2, 1)}`,*
```text
J_i^2 M_{ij} = 0     and     M_{ij} J_j^2 = 0.
```
*(In particular, this holds whenever `(rad A)^3 = 0`, or whenever `J_1^2 = 0` and `J_2^2 = 0`.) For each `(i, j)`, set `M_1 := J_i M_{ij} + M_{ij} J_j` and `M_2 := J_i M_{ij} J_j`. Then the following are equivalent:*
- *(a) `A` is `tau`-tilting finite (brick-finite);*
- *(b) `A` is lattice-point rigid (`K_0(proj A) subset |Delta(A)|`);*
- *(c) the six lattice points `(+-1, -+1), (+-2, -+1), (+-1, -+2)` are rigid in `A`;*
- *(d) for both `(i, j) in {(1, 2), (2, 1)}`, either `M_{ij} = 0`, or (for any `e in M_{ij} \ M_1`):*
  1. `dim_K(M_{ij} / M_1) = 1`,
  2. `dim_K(M_1 / M_{ij} J_j) <= 1` and `dim_K(M_1 / J_i M_{ij}) <= 1`, and
  3. `M_2 <= J_i e + e J_j`.

*Moreover, when (a)--(d) hold, `# 2-silt A <= 14` (each off-diagonal quadrant has at most `5` interior rays `(2,-1), (3,-2), (1,-1), (2,-3), (1,-2)` and at most `6` chambers); if moreover `J_i M_{ij} J_j = 0` for both `(i, j)` (in particular whenever `(rad A)^3 = 0`), then `# 2-silt A <= 10` (at most `3` interior rays `(2,-1), (1,-1), (1,-2)` per quadrant).*

*When `K` is algebraically closed, (a)--(d) are also equivalent to Property (H), `DimMon`, `comp-tors = ftors`, `fLbrick = brick`, `U-2-SB`, `No-inf-SB`, brick-discreteness, and stably-discreteness (by Claim 19(3)).*

### Proof

By Theorem 1, it suffices to prove the quadrant-IV equivalence for a single split triangular 2-point algebra `Lambda = [[E_1, M], [0, E_2]]` with `J_1^2 M = 0` and `M J_2^2 = 0`, testing `(1, -1), (2, -1), (1, -2)`. Put `M_L := J_1 M`, `M_R := M J_2`, `M_1 := M_L + M_R`, `M_2 := J_1 M J_2`, `W_0 := M_L cap M_R`, `t := dim_K(M / M_1)`, `p := dim_K(M_1 / M_R)`, and `q := dim_K(M_1 / M_L)`.

Notice `(a) => (b) => (c)` is automatic.

#### Step 1: `(c) => (d)` (Necessity of `t <= 1`, `p <= 1`, `q <= 1`, and `M_2 <= J_1 e + e J_2`)

Assume `(1, -1), (2, -1), (1, -2)` are rigid in `Lambda`.

1. **If `t = 0`:** Then `M = J_1 M + M J_2`. Left-multiplying by `J_1` gives `J_1 M = J_1 M J_2` (as `J_1^2 M = 0`), and right-multiplying by `J_2` gives `M J_2 = J_1 M J_2` (as `M J_2^2 = 0`). Thus `M = J_1 M J_2`, so `J_1 M = J_1^2 M J_2 = 0`, whence `M = 0`.
2. **If `t >= 2`:** For any `f in M`, write `U = u_0 + u_2 in E_2` (`u_0 in K, u_2 in J_2`) and `V = v_0 + v_1 in E_1` (`v_0 in K, v_1 in J_1`). Then `(f U - V f) mod M_1 = (u_0 - v_0)(f mod M_1) in K * (f mod M_1)`, which has dimension `<= 1 < t`. Thus `psi_f` is never surjective, contradicting rigidity of `(1, -1)`.
3. **Assume `t = 1`:** Pick `e in M \ M_1`, so `M = K * e (+) M_1`. Since `J_1^2 M = M J_2^2 = 0`, we have `M_L = J_1(K e + M_1) = J_1 e + M_2`, `M_R = e J_2 + M_2`, and `M_2 = J_1 e J_2 <= M_L cap M_R = W_0`.
   - **Proof of `M_2 <= J_1 e + e J_2`:** Suppose `M_2` is not contained in `J_1 e + e J_2`. Let `f in M` be arbitrary and write `f = c e + x_L + x_R + z` with `c in K, x_L in J_1 e, x_R in e J_2, z in M_2`. If `c = 0`, then `im(psi_f) <= M_1 < M`. If `c != 0`, write `x_L = v_1 e`, `x_R = e u_2` (`v_1 in J_1, u_2 in J_2`); acting by `V = c^{-1}(1 - v_1) in Aut(E_1)` and `U = 1 + u_2 in Aut(E_2)` (whose inverse acts on `M` as `1 - u_2` since `M J_2^2 = 0`) replaces `f` by `g = e + z'` with `z' in M_2`. Since `J_1 M_2 = 0` and `M_2 J_2 = 0`, every `g(u_0 + u_2) - (v_0 + v_1)g = (u_0 - v_0)(e + z') + e u_2 - v_1 e` lies in `K(e + z') + J_1 e + e J_2`, which has dimension `1 + dim_K(J_1 e + e J_2) < 1 + dim_K(J_1 e + e J_2 + M_2) = dim_K M`. Thus `(1, -1)` is not rigid, contradiction.
   - **Proof of `q <= 1` and `p <= 1`:** Pass to the quotient `(E_1, E_2)`-bimodule `Mbar := M / M_2`, which satisfies `J_1 Mbar J_2 = 0`, `J_1^2 Mbar = Mbar J_2^2 = 0`, `Mbar_L = J_1 ebar`, `Mbar_R = ebar J_2`, `dim_K(Mbar_1 / Mbar_L) = q`, and `dim_K(Mbar_1 / Mbar_R) = p`. Since the projection `Mat_{a x b}(M) ->> Mat_{a x b}(Mbar)` is `Aut(E_1^a) x Aut(E_2^b)`-equivariant, `(2, -1)` and `(1, -2)` remain rigid for `Mbar`.
     Suppose `q >= 2` and let `f = [f_1, f_2]^T in Mat_{2 x 1}(Mbar)` be arbitrary. Write `f_i = c_i ebar + y_i` (`c_i in K, y_i in Mbar_1`). If `c_1 = c_2 = 0`, then `im(psi_f) <= Mat_{2 x 1}(Mbar_1) < Mat_{2 x 1}(Mbar)`. Otherwise, acting by `GL_2(K)` sets `c_1 = 1, c_2 = 0`, and acting by `1 + u_2 in Aut(E_2)` and `I_2 + V' in Aut(E_1^2)` kills `y_1` (since `ebar J_2 + J_1 ebar = Mbar_1`) and kills the `Mbar_L`-component of `y_2` (via `V'_{21} ebar`), reducing `f` to `g = [ebar, y_R]^T` with `y_R in W_R` (a complement of `Mbar_L` in `Mbar_1`, `dim_K W_R = q`). Computing `g U - V g` (using `Mbar_1 J_2 = J_1 Mbar_1 = 0`) gives:
     - Row 1: `(u_0 - v_{11}) ebar + (ebar u_2 - v'_{11} ebar - v_{12} y_R)`;
     - Row 2: `-v_{21} ebar + (-v'_{21} ebar + (u_0 - v_{22}) y_R)`.
     On elements with zero `ebar`-component in Row 2 (`v_{21} = 0`), projecting Row 2 onto `Mbar_1 / Mbar_L ~= W_R` kills `-v'_{21} ebar` and yields `(u_0 - v_{22}) y_R in K * y_R`, of dimension `<= 1 < 2 <= q`. Hence `psi_g` is not surjective, contradicting rigidity of `(2, -1)`. Thus `q <= 1`. By left-right symmetry using `(1, -2)`, `p <= 1`.

#### Step 2: `(d) => (a)` (Explicit complete finite `g`-fans in `Q_IV` over every field `K`)

Assume (d) holds for `M`. If `M = 0`, `C(P_1 (+) P_2[1])` covers `Q_IV` (`1` chamber, `0` interior rays). Assume now `t = 1`, `p <= 1`, `q <= 1`, and `M_2 <= J_1 e + e J_2`.

Note that if `q = 0`, then `M_R <= M_L = J_1 M`, so `M_2 = J_1 M_R <= J_1^2 M = 0`; similarly if `p = 0`, then `M_L <= M_R = M J_2`, so `M_2 = M_L J_2 <= M J_2^2 = 0`.

**Case I (`M_2 = 0`, including `p = 0` or `q = 0` and all `(rad A)^3 = 0` algebras):**
Then `M_L = J_1 e`, `M_R = e J_2`, `M_1 = J_1 e + e J_2`, `J_1 M_1 = M_1 J_2 = 0`. Pick `x_R in M_R \ M_L` (if `q = 1`) and `x_L in M_L \ M_R` (if `p = 1`). Define:
- `U_{1,1} := (P_2 --[e]--> P_1)` (`g = (1, -1)`),
- `U_{2,1} := (P_2 --[e, x_R]^T--> P_1^2)` (`g = (2, -1)`, when `q = 1`),
- `U_{1,2} := (P_2^2 --[e, x_L]--> P_1)` (`g = (1, -2)`, when `p = 1`).
Verify `Hom_{K^b}(T, T[1]) = 0` directly:
- `Hom(U_{1,1}, U_{1,1}[1]) = 0` since `E_1 e + e E_2 = M`.
- If `q = 0`: `M = E_1 e`, so `Hom(U_{1,1}, P_1[1]) = 0` (`Y e` hits all of `M`) and `Hom(P_1, U_{1,1}[1]) = 0` (vacuous); thus `P_1 (+) U_{1,1}` is silting.
- If `q = 1`: `E_1 e + E_1 x_R = M`, so `Hom(U_{2,1}, V[1]) = 0` for **every** `V` (`Y [e, x_R]^T` hits `M` in every row of `V`). For `Hom(U_{1,1}, U_{2,1}[1]) = 0`: given `H = [h_1, h_2]^T = [e, x_R]^T X + [Y_1, Y_2]^T e`, `[Y_1, Y_2]^T e` hits `E_1 e = K e + M_L` in both rows, `X^{(0)} in K` hits `K x_R` in Row 2 (adding `X^{(0)} e` to Row 1, absorbed by `Y_1`), and `X^{(2)} in J_2` hits `e J_2 >= K x_R` in Row 1 (adding `0` to Row 2 since `x_R J_2 = 0`). Thus `P_1 (+) U_{2,1}` and `U_{2,1} (+) U_{1,1}` are both 2-term silting complexes!
- By exact left-right symmetry, `U_{1,1} (+) P_2[1]` is silting when `p = 0`, and `U_{1,1} (+) U_{1,2}`, `U_{1,2} (+) P_2[1]` are silting when `p = 1`.
The resulting adjacent cones have determinant `-1` and partition `Q_IV` completely (`<= 4` chambers, `<= 3` interior rays).

**Case II (`M_2 != 0`, forcing `p = 1` and `q = 1`):**
Write `M_L = W_0 (+) K x_L` (`x_L = alpha e`, `alpha in J_1`) and `M_R = W_0 (+) K x_R` (`x_R = e beta`, `beta in J_2`). Since `W_0 <= M_R`, `W_0 J_2 <= M J_2^2 = 0`; since `W_0 <= M_L`, `J_1 W_0 <= J_1^2 M = 0`. Decompose `J_1 = K alpha (+) J_1'` with `J_1' e <= W_0` and `J_2 = K beta (+) J_2'` with `e J_2' <= W_0`. For any `u in J_1'`, `u e beta in W_0 J_2 = 0`; for any `v in J_2'`, `alpha e v in J_1 W_0 = 0`. Therefore
```text
M_2 = J_1 e J_2 = K * z,     where z := alpha e beta != 0.
```
Since `z in W_0 cap (J_1 e + e J_2)`, write `z = u_L + u_R` with `u_L in J_1 e` and `u_R in e J_2`. Because `z in W_0 <= M_R = e J_2 + K z`, we have `u_L = z - u_R in M_R cap J_1 e <= W_0`, and similarly `u_R in W_0`. Set `W_{00} := J_1 e cap e J_2`. For any `x in J_1 e cap W_0`, writing `x = y + c z` (`y in e J_2, c in K`) gives `x - c u_L = y + c u_R in W_{00}`, so `J_1 e cap W_0 = W_{00} + K u_L` and `e J_2 cap W_0 = W_{00} + K u_R`; hence `W_0 = W_{00} + K u_L + K u_R`, and
```text
E_1 e = K e + W_{00} + K u_L + K x_L,     e E_2 = K e + W_{00} + K u_R + K x_R,     E_1 e + e E_2 = M.
```
Also `E_1 e + E_1 x_R = M` (since `alpha x_R = z = u_L + u_R` recovers `u_R mod E_1 e`) and `e E_2 + x_L E_2 = M` (since `x_L beta = z = u_L + u_R` recovers `u_L mod e E_2`).

Hence `Hom(U_{2,1}, V[1]) = 0` for **every** `V` and `Hom(U, U_{1,2}[1]) = 0` for **every** `U` (in particular `P_1 (+) U_{2,1}` and `U_{1,2} (+) P_2[1]` are silting, and `U_{1,1}` is presilting). Now consider the upper half `{a > b}` of `Q_IV` (the lower half `{b > a}` is exact left-right dual):
- **If `z in J_1 e` (so `u_R in W_{00} <= E_1 e`, hence `M = E_1 e + K x_R`):** The exact same 3-line proof as Case I shows `Hom(U_{1,1}, U_{2,1}[1]) = 0`, so `U_{2,1} (+) U_{1,1}` is silting (only `1` ray `(2,-1)` in `{a > b}`).
- **If `z notin J_1 e` (so `u_R notin E_1 e` and `M = E_1 e (+) K x_R (+) K u_R`):** Define
  ```text
  U_{3,2} := (P_2^2 --F_{3,2}--> P_1^3),     F_{3,2} := [[e, 0], [0, e], [x_R, u_R]]    (g = (3, -2)).
  ```
  Notice `det((2,-1),(3,-2)) = -1` and `det((3,-2),(1,-1)) = -1`, and we verify the four remaining `Hom(-, -[1]) = 0` vanishings over **every** field `K` (since `Hom(U_{2,1}, U_{3,2}[1]) = 0` already holds!):
  1. `Hom(U_{3,2}, U_{1,1}[1]) = 0`: `H = [h_1, h_2] = e [X_1, X_2] + Y F_{3,2}`. Use `Y_{11}[e, 0] + Y_{12}[0, e]` (`Y_{11}, Y_{12} in E_1`) and `e[X_1, X_2]` (`X_1, X_2 in E_2`) to hit `E_1 e + e E_2 = M` in both entries.
  2. `Hom(U_{1,1}, U_{3,2}[1]) = 0`: `H = [h_1, h_2, h_3]^T = F_{3,2}[X_1, X_2]^T + [Y_1, Y_2, Y_3]^T e`. Use `Y_i e` to hit `E_1 e` in all 3 rows; modulo `E_1 e` only `K x_R + K u_R` remains. Use `X_1^{(0)}, X_2^{(0)} in K` so `[x_R, u_R][X_1^{(0)}, X_2^{(0)}]^T` hits `K x_R + K u_R` in Row 3 (adding `X_1^{(0)} e, X_2^{(0)} e in E_1 e` to Rows 1--2, absorbed by `Y_1, Y_2`); then use `X_1^{(2)}, X_2^{(2)} in J_2` so `e X_1^{(2)}, e X_2^{(2)}` hit `e J_2 >= K x_R + K u_R` in Rows 1--2 (adding `0` to Row 3 since `x_R J_2 = u_R J_2 = 0`).
  3. `Hom(U_{3,2}, U_{3,2}[1]) = 0`: `H = [h_{ij}]_{3 x 2} = F_{3,2} X + Y F_{3,2}`. Use `Y_{i1}[e, 0] + Y_{i2}[0, e]` to hit `E_1 e` in all 6 entries. Use `X^{(0)} in Mat_{2 x 2}(K)` so `[x_R, u_R] X^{(0)}` hits `K x_R + K u_R` in both entries of Row 3 (adding `e X^{(0)}` in `E_1 e` to Rows 1--2, absorbed by `Y`); then use `X^{(2)} in Mat_{2 x 2}(J_2)` so `e X^{(2)}` hits `e J_2 >= K x_R + K u_R` in all 4 entries of Rows 1--2 (adding `0` to Row 3 since `[x_R, u_R] J_2 = 0`).
  4. `Hom(U_{3,2}, U_{2,1}[1]) = 0`: `H = [h_{ij}]_{2 x 2} = [e, x_R]^T [X_1, X_2] + Y F_{3,2}`. Use `Y_{i1}[e, 0] + Y_{i2}[0, e]` to hit `E_1 e` in all 4 entries; modulo `E_1 e`, only `K x_R + K u_R` remains. First use `Y_{23} = c' in K` on Row 3 `[x_R, u_R]` to hit `K u_R` in `h_{22}` (adding `c' x_R` to `h_{21}`), and `Y_{23}' = c alpha in J_1` to hit `alpha [x_R, u_R] = [u_L + u_R, 0] == [u_R, 0] (mod E_1 e)` in `h_{21}` without touching `h_{22}` (note `alpha u_R in J_1 W_0 = 0`). Next use `X_1^{(0)}, X_2^{(0)} in K` to hit `K x_R` in both `h_{21}, h_{22}` (adding `X_j^{(0)} e in E_1 e` to Row 1, absorbed by `Y_{1j}`). Finally use `X_1^{(2)}, X_2^{(2)} in J_2` so `e X_j^{(2)}` hits `e J_2 >= K x_R + K u_R` in both `h_{11}, h_{12}` (adding `0` to Row 2 since `x_R J_2 = 0`).

Thus `U_{2,1} (+) U_{3,2}` and `U_{3,2} (+) U_{1,1}` are 2-term silting complexes! Dually, in `{b > a}`, either `U_{1,1} (+) U_{1,2}` is silting (if `z in e J_2`), or `U_{1,1} (+) U_{2,3}` and `U_{2,3} (+) U_{1,2}` are silting with `U_{2,3} = [[e, 0, x_L], [0, e, u_L]]` (if `z notin e J_2`). In all cases `Q_IV` is completely partitioned by at most `6` unimodular silting chambers (`<= 5` interior rays), so `Lambda` is `tau`-tilting finite. Summing `Q_I, Q_III, Q_IV, Q_II` gives `# 2-silt A <= 1 + 1 + 6 + 6 = 14` (and `<= 1 + 1 + 4 + 4 = 10` in Case I). `Q.E.D.`

---

## Theorem 3: One-Sided-Simple-Vertex Triangular Algebras `Lambda = [[K, M], [0, E_2]]` (Arbitrary Field `K`)

**Theorem 3.** *Let `K` be any field, `E_2` a finite-dimensional local `K`-algebra with `E_2 / J_2 ~= K`, `M` a finite-dimensional right `E_2`-module, and `Lambda = [[K, M], [0, E_2]]`.*

1. *(Commutative `E_2`, arbitrary nilpotency index)* *Assume `E_2` is commutative. Then the following are equivalent:*
   - *(a) `Lambda` is `tau`-tilting finite;*
   - *(b) `Lambda` is lattice-point rigid;*
   - *(c) `(1, -1)` and `(2, -1)` are rigid in `Lambda`;*
   - *(d) `M` is a uniserial `E_2`-module of length `dim_K M <= 3` (i.e., `M ~= K[x]/(x^d)` over `E_2 / Ann_{E_2}(M)` with `d in {0, 1, 2, 3}`), in which case `# 2-silt Lambda <= 8` (at most `4` interior rays `(3,-1), (2,-1), (3,-2), (1,-1)` in `Q_IV`).*
2. *(Arbitrary non-commutative `E_2` with `M J_2^3 = 0`)* *Assume `M J_2^3 = 0` (no commutativity assumption; includes all `(rad Lambda)^4 = 0`). Then the following are equivalent:*
   - *(a) `Lambda` is `tau`-tilting finite;*
   - *(b) `Lambda` is lattice-point rigid;*
   - *(c) `(1, -1)`, `(2, -1)`, and `(3, -1)` are rigid in `Lambda`;*
   - *(d) `dim_K(M J_2^r / M J_2^{r+1}) <= 1` for `r = 0, 1, 2` (equivalently `dim_K M <= 3`, and `E_2 / Ann_{E_2}(M)` is isomorphic to `K[x]/(x^d)` for `d <= 3` or to the 4-dimensional upper-triangular local algebra `T_3^{eq}(K)`), in which case `# 2-silt Lambda <= 8`.*
3. *(Unbounded-length non-commutative family)* *For every integer `d >= 1`, let `T_d^{eq}(K) <= Mat_{d x d}(K)` be the `(1 + d(d-1)/2)`-dimensional local `K`-algebra of lower-triangular `d x d` matrices with equal diagonal entries (acting on `M = K^d` by right multiplication on row vectors, or equivalently upper-triangular on column vectors). Then `Lambda_d = [[K, K^d], [0, T_d^{eq}(K)]]` is `tau`-tilting finite with `dim_K M = d` and exact `g`-fan in `Q_IV` having the `d` interior rays `(d, -1), (d-1, -1), ..., (1, -1)` (`# 2-silt Lambda_d = d + 4`).*

*Over every algebraically closed field `k`, Parts (1) and (2) also hold with Property (H) (and all conditions of Claim 19(3)) added to the equivalences.*

### Proof

#### Proof of (3) (Explicit `g`-fan of `Lambda_d = [[K, K^d], [0, T_d^{eq}(K)]]`)
Let `e_0, e_1, ..., e_{d-1}` be a `K`-basis of `M = K^d` such that `T_d^{eq}(K) = K * I (+) bigoplus_{0 <= i < j < d} K * E_{ij}` acts on the right by `e_i * E_{ij} = e_j` and `e_{i'} * E_{ij} = 0` for `i' != i`. For each `1 <= k <= d`, set
```text
U_{k, 1} := (P_2 --[e_0, e_1, ..., e_{k-1}]^T--> P_1^k)    (g = (k, -1)).
```
Note that `U_{d, 1}` has `span_K(e_0, ..., e_{d-1}) = M`, so `Hom(U_{d, 1}, P_1[1]) = 0` and `Hom(U_{d, 1}, U_{d, 1}[1]) = 0`, making `P_1 (+) U_{d, 1}` silting. Similarly `e_0 * T_d^{eq}(K) = M`, so `Hom(U_{1, 1}, U_{1, 1}[1]) = 0` and `U_{1, 1} (+) P_2[1]` is silting. For any `2 <= k <= d`:
- `Hom(U_{k, 1}, U_{k-1, 1}[1]) = 0`: given `H = [h_0, ..., h_{k-2}]^T = F_{k-1} X + Y F_k`, `Y F_k` hits `span(e_0, ..., e_{k-1})` in every row; for each row `0 <= i <= k-2` and each `j >= k`, the element `E_{ij} in T_d^{eq}(K)` maps `e_i |-> e_j` and kills all other `e_{i'}` (`i' != i`), so `F_{k-1} X` hits `span(e_k, ..., e_{d-1})` independently in every row `i`.
- `Hom(U_{k-1, 1}, U_{k, 1}[1]) = 0`: given `H = [h_0, ..., h_{k-1}]^T = F_k X + Y F_{k-1}`, `Y F_{k-1}` hits `span(e_0, ..., e_{k-2})` in every row; setting the scalar part `X_0 in K` hits `e_{k-1}` in row `k-1` (adding `X_0 e_i` to rows `i < k-1`, absorbed by `Y`), and for every `0 <= i <= k-1` and every `j >= k - 1` with `j > i`, `E_{ij}` hits `e_j` in row `i` without affecting any other row.
- The exact same argument gives `Hom(U_{k, 1}, U_{k, 1}[1]) = 0` for all `1 <= k <= d`.

Thus `P_1 (+) U_{d,1}, U_{d,1} (+) U_{d-1,1}, ..., U_{2,1} (+) U_{1,1}, U_{1,1} (+) P_2[1]` are `d + 1` unimodular silting chambers partitioning `Q_IV`. Together with `Q_I`, `Q_III`, and `Q_II` (`P_2 (+) P_1[1]`, since `M_{21} = 0`), `# 2-silt Lambda_d = d + 4`.

#### Explicit 5-chamber silting verification for `Lambda_3 = [[K, K[x]/(x^3)], [0, K[x]/(x^3)]]`
Let `M = K e (+) K (e x) (+) K (e x^2)` and `E_2 = K[x]/(x^3)`. Set `U_{3,1} = [e, e x, e x^2]^T`, `U_{2,1} = [e, e x]^T`, `U_{3,2} = [[e, 0], [0, e], [e x, e x^2]]`, `U_{1,1} = [e]`. Notice `det((1,0),(3,-1)) = det((3,-1),(2,-1)) = det((2,-1),(3,-2)) = det((3,-2),(1,-1)) = det((1,-1),(0,-1)) = -1`. We verify all `Hom(-, -[1]) = 0` needed for `P_1 (+) U_{3,1}`, `U_{3,1} (+) U_{2,1}`, `U_{2,1} (+) U_{3,2}`, `U_{3,2} (+) U_{1,1}`, `U_{1,1} (+) P_2[1]` over every field `K`:
- Since `K e + K e x + K e x^2 = M`, `Hom(U_{3,1}, V[1]) = 0` for every `V`. Since `e E_2 = M`, `Hom(U, U_{1,1}[1]) = 0` for every `U`.
- `Hom(U_{2,1}, U_{3,1}[1]) = 0`: `Y[e, e x]^T` hits `K e + K e x` in all 3 rows; in `X = c_0 + c_1 x + c_2 x^2`, `c_0` hits `e x^2` in Row 3 (adding `K e + K e x` to Rows 1--2, absorbed by `Y`), `c_1 x` hits `e x^2` in Row 2 (adding `c_1 e x` to Row 1, `0` to Row 3), and `c_2 x^2` hits `e x^2` in Row 1 (`0` to Rows 2--3).
- `Hom(U_{2,1}, U_{2,1}[1]) = 0`: same triangular elimination using `c_1 x` on Row 2 and `c_2 x^2` on Row 1.
- `Hom(U_{2,1}, U_{3,2}[1]) = 0`: `Y[e, e x]^T` hits `K e + K e x` in all 3 rows; `X_2^{(0)} in K` hits `e x^2` in Row 3 (adding `X_2^{(0)} e` to Row 2), and `X_1^{(2)} x^2, X_2^{(2)} x^2` hit `e x^2` in Rows 1 and 2 (`0` to Row 3).
- `Hom(U_{3,2}, U_{2,1}[1]) = 0`: for `H = [h_{ij}]_{2 x 2} = [e, e x]^T [X_1, X_2] + Y F_{3,2}` (`X_j = c_j + d_j x + f_j x^2`): (i) choose `d_2` to hit `e x` in `h_{12}` (adding `d_2 e x^2` to `h_{22}`); (ii) choose `Y_{23}` to hit `e x^2` in `h_{22}` (adding `Y_{23} e x` to `h_{21}`); (iii) choose `c_1, d_1, c_2` to hit `e x` in `h_{21}`, `e x^2` in `h_{21}`, and `e x` in `h_{22}` (adding only `K e` to `h_{12}` and `K e + K e x` to `h_{11}`); (iv) choose `Y_{13}` to hit `e x` in `h_{11}` (adding `Y_{13} e x^2` to `h_{12}`); (v) choose `f_1, f_2` to hit `e x^2` in `h_{11}, h_{12}` (without touching Row 2); (vi) choose `Y_{i1}, Y_{i2}` to hit `K e` in all 4 entries.
- `Hom(U_{3,2}, U_{3,2}[1]) = 0`: for `H = [h_{ij}]_{3 x 2} = F_{3,2}(C + D x + F x^2) + Y F_{3,2}`: (i) choose `c_{11}, c_{12}` to hit `e x` in Row 3 (`h_{31}, h_{32}`); (ii) choose `D` (`2 x 2`) to hit `e x` in all 4 entries of Rows 1--2 (adding `d_{1j} e x^2` to Row 3); (iii) choose `c_{21}, c_{22}` to hit `e x^2` in Row 3 (adding only `K e` to Row 2); (iv) choose `F` (`2 x 2`) to hit `e x^2` in Rows 1--2 (`0` to Row 3); (v) choose `Y_{i1}, Y_{i2}` to hit `K e` in all 6 entries.
- `Hom(U_{1,1}, U_{3,2}[1]) = 0`: for `H = [h_1, h_2, h_3]^T = F_{3,2}[X_1, X_2]^T + Y e` (`X_j = c_j + d_j x + f_j x^2`): choose `c_1` for `e x` in `h_3`; `d_1, d_2` for `e x` in `h_1, h_2`; `c_2` for `e x^2` in `h_3`; `f_1, f_2` for `e x^2` in `h_1, h_2`; and `Y` for `K e` in all 3 rows.

Hence `Lambda_3` has `5` chambers in `Q_IV`, so `# 2-silt Lambda_3 = 5 + 3 = 8`.

#### Proof of (1) (Commutative `E_2`)
`(a) => (b) => (c)` is immediate, and `(d) => (a)` follows from Theorem 2 (for `d <= 2`) and the `Lambda_3` verification above (for `d = 3`). For `(c) => (d)`: assume `(1, -1)` and `(2, -1)` are rigid. Passing to `M / M J_2^2` and applying Theorem 2 (`J_1 = 0`) yields `dim_K(M / M J_2) <= 1` and `dim_K(M J_2 / M J_2^2) <= 1`. If `M = 0` (`d = 0`) or `M J_2 = 0` (`d = 1`), done. Otherwise `M = e E_2 ~= E_2 / I` is a cyclic module over the commutative local ring `E_2`, so `S := E_2 / I` is a commutative local `K`-algebra whose maximal ideal `Jbar = J_2 / I` satisfies `dim_K(Jbar / Jbar^2) = 1`. By Nakayama's Lemma, `Jbar = (x)` is principal, hence `S ~= K[x]/(x^d)` for some `d >= 2`. If `d >= 4`, pass to the quotient `Mbar := M / M J_2^4 ~= K[x]/(x^4)` (whose action factors through `Ebar_2 := E_2 / Ann_{E_2}(Mbar) ~= K[x]/(x^4)`). At `(a, b) = (2, 1)`, `dim_K(End(Ebar_2) x End(K^2)) = 4 + 4 = 8 = dim_K Mat_{2 x 1}(Mbar)`, while `(1, I_2) in ker(psi_f)` is nonzero for every `f in Mat_{2 x 1}(Mbar)`, so `dim_K im(psi_f) <= 7 < 8`. Thus `(2, -1)` is non-rigid in `Mbar`, hence non-rigid in `M`, contradiction. Therefore `d <= 3`.

#### Proof of (2) (Arbitrary non-commutative `E_2` with `M J_2^3 = 0`)
`(a) => (b) => (c)` is immediate.
- **`(c) => (d)`:** Assume `(1, -1), (2, -1), (3, -1)` are rigid. Applying Theorem 2 to `M / M J_2^2` gives `dim_K(M / M J_2) <= 1` and `dim_K(M J_2 / M J_2^2) <= 1`. If either is `0`, `dim_K M <= 1` and (d) holds. Otherwise `M = K e (+) K (e beta) (+) W` where `W := M J_2^2` satisfies `W J_2 = 0`; put `s := dim_K W`. Suppose `s >= 2` and let `f = [f_1, f_2, f_3]^T in Mat_{3 x 1}(M)` be arbitrary. We show `psi_f(u, V) = f u - V f` (`u = u_0 + u_1 in K (+) J_2`, `V in Mat_{3 x 3}(K)`) is never surjective:
  - If all `f_i in M J_2`, then `im(psi_f) <= (M J_2)^3 < M^3`.
  - Otherwise, acting by `GL_3(K)` puts `f_1 = e + c_1 (e beta) + w_1`, `f_2 = c_2 (e beta) + w_2`, `f_3 = w_3` (`c_i in K, w_i in W`).
  - If `c_2 = 0`, then `f_2, f_3 in W`, so `f_2 u_1 = 0` for all `u_1 in J_2`. Hence Row 2 of `(f u - V f) mod W` is `-V_{21}(e + c_1 e beta) in K(e + c_1 e beta)`, of dimension `<= 1 < 2 = dim_K(M / W)`, so `psi_f` is not surjective.
  - If `c_2 != 0`, acting by `GL_3(K)` sets `c_2 = 1, c_1 = 0`, so `f_1 = e + w_1`, `f_2 = e beta + w_2`, `f_3 = w_3`. Since `f_3 u_1 = 0` for all `u_1 in J_2`, Row 3 of `f u - V f` is `u_0 w_3 - V_{31}(e + w_1) - V_{32}(e beta + w_2) - V_{33} w_3`. On elements of `im(psi_f)` whose Row-3 `e`- and `(e beta)`-components vanish, we must have `V_{31} = V_{32} = 0`, leaving `(u_0 - V_{33}) w_3 in K w_3 <= W`, of dimension `<= 1 < 2 <= s = dim_K W`. Thus `psi_f` is not surjective, contradicting rigidity of `(3, -1)`. Hence `s <= 1`.
- **`(d) => (a)`:** If `s = 0`, `M J_2^2 = 0` and Theorem 2 applies (`# 2-silt <= 6`). If `s = 1`, `M` has basis `v_1 = e`, `v_2 = e beta`, `v_3 = e beta gamma` (`dim_K M = 3`) with `M J_2 = span(v_2, v_3)` and `M J_2^2 = span(v_3)`. Thus `Ebar_2 := E_2 / Ann_{E_2}(M)` embeds as a unital subalgebra of `T_3^{eq}(K) = K I (+) K E_{12} (+) K E_{23} (+) K E_{13}`. Since `v_1 * Ebar_2 = M` and `v_2 * Jbar_2 = K v_3`, `Ebar_2` contains `A = E_{12} + c_1 E_{23} + c_2 E_{13}` (eliminating `c_2` by replacing `v_2` with `v_2 + c_2 v_3` gives `A = E_{12} + c_1 E_{23}`) and `B = d_1 E_{12} + E_{23} + d_2 E_{13}`. Then `A B = E_{13} in Ebar_2` (note right action: `v_1 (A B) = (v_1 A) B = v_2 B = v_3`, `v_2 (A B) = c_1 v_3 B = 0`). Modulo `K I (+) K E_{13}`, if `Abar, Bbar` are linearly independent then `Ebar_2 = T_3^{eq}(K)` (which is `tau`-tilting finite with `# 2-silt = 7` by Part (3)); if they are linearly dependent (`c_1 != 0`), rescaling `v_3` gives `A = E_{12} + E_{23}` and `Ebar_2 = K[A]/(A^3) ~= K[x]/(x^3)` (`tau`-tilting finite with `# 2-silt = 8` by the `Lambda_3` verification above). `Q.E.D.`
