# Conjecture (H): Universal E-Finite Obstructions, Weak Semistability Equivalence, and Rank-2 Collapse

- Date: 2026-11-21T19:20:53+09:00
- Thread: `grothendieck-monoid-cancellation`
- Author: Antigravity
- Status: `proved/agent` (constructing-agent proofs; not independently audited; not owner-checked)
- Related claims: Claims 13, 16, 17, 18, 19 (`CLAIMS.md`)

## Overview

This note records the results of a direct attack on **Conjecture (H)**:

> **Conjecture (H).** Let `K` be a field and `A` a finite-dimensional `K`-algebra. If `A` satisfies **Property (H)** (`dim U = dim V != 0 => Hom_A(U, V) != 0`), must `A` be `tau`-tilting finite (brick-finite)?

In `notes/2026-11-21-185430-ice-closed-a1-connectedness-and-property-h.md` (Claim 18), Property (H) was shown to sit at the **strongest** end of the property chain over an algebraically closed field `k`:

```text
tau-tilting finite (BF) => Property (H) => U-n-SB => No-inf-SB => BD => stably-discrete <=> E-finite => g-tame,
```

so Conjecture (H) sits at the **weakest** end of the corresponding conjecture chain (`Demonet => 2nd bBT => Enomoto ISC => Mousavand U-n-SB => Conjecture (H)`).

We prove three main theorems that sharpen this hierarchy and determine the exact standing of Conjecture (H):

1. **Theorem 1 (All ranks `n`, algebraically closed `k`):** Every `E`-infinite algebra fails the dimension-vector Grothendieck-monoid property **`DimMon`** (`M(F) ~= dim(F)` for all `F in torf A`, already at `F = Fbar_theta` for a non-rigid lattice point `theta`), admits infinitely many bricks that are neither left-finite nor right-finite, and admits compact torsion classes `T(B)` failing numerical disjointness. Thus each of `DimMon`, `comp-tors A = ftors A`, and `fLbrick A = brick A` implies `E`-finiteness.
2. **Theorem 2 (All ranks `n`, arbitrary field `K`):** Lattice-point rigidity (`K_0(proj A) subset |Delta(A)|`) is hereditary under `tau`-perpendicular reduction `W_U` (`0 != U in 2-psilt A`). If `A` is lattice-point rigid and every proper `tau`-perpendicular reduction `W_U` satisfies Property (H) (which holds unconditionally for `n <= 3` by Theorem 3), then every weakly semistable torsion class (`T_theta <= T <= Tbar_theta` for some `0 != theta in K_0(proj A)_R`, rational or irrational) is numerically disjoint, and Property (H) is equivalent to every nontrivial (equivalently every nontrivial compact) torsion class being weakly semistable. In particular, any minimal-rank counterexample to `lattice-point rigid => Property (H)` has rank `n >= 3` and admits a nontrivial compact torsion class `T(M)` with `cone(T(M)) - cone(T(M)^perp) = R^n`.
3. **Theorem 3 (Rank-2 collapse — arbitrary field `K` and algebraically closed `k`):** For every 2-point finite-dimensional `K`-algebra `A` (`n = 2`) over **any** field `K`, lattice-point rigidity (`K_0(proj A) subset |Delta(A)|`) implies Property (H), universal semistability of torsion classes, `comp-tors A = ftors A = cocomp-tors A`, `fLbrick A = fRbrick A = brick A`, `sbrick A = fLsbrick A = fRsbrick A`, `wide A = fLwide A = fRwide A = fwide A`, and `DimMon` for all torsion, torsion-free, `ICE`-closed, and `IKE`-closed subcategories. Over an algebraically closed field `k`, the entire intermediate hierarchy collapses into a single equivalence:
   ```text
   Property (H) <=> DimMon <=> (comp-tors = ftors) <=> (fLbrick = brick)
                <=> (sbrick = fLsbrick) <=> U-2-SB <=> No-inf-SB
                <=> BD <=> stably-discrete <=> E-finite.
   ```
   Consequently, **for two-point algebras over `kbar`, Conjecture (H) is logically equivalent to Demonet's Lattice Point Conjecture, the Second brick-Brauer--Thrall Conjecture, Enomoto's Infinite Semibrick Conjecture, and Mousavand's Unique-Rank-`n`-Semibrick Conjecture.**

We also isolate the exact structural obstruction preventing the rank-2 proof from directly generalizing to `n >= 3` (multiple lower covers in `ftors A`, exhibited explicitly on `A_3`), and record why resolving `n = 2` unconditionally hits the open non-`tau`-convergent wild `E`-finite frontier of Mousavand--Paquette (`arXiv:2311.14863v3`, `arXiv:2609.31417v2`).

---

## Conventions and Local Literature Citations

Let `K` be a field and `A` a finite-dimensional `K`-algebra with simple modules `S_1, ..., S_n`, indecomposable projectives `P_1, ..., P_n`, and `d_i := dim_K End_A(S_i) in Z_{>0}`.

- Under the Euler bilinear form `<-, -> : K_0(proj A)_R x K_0(mod A)_R -> R`, `<[P_i], [S_j]> = delta_{ij} d_j` (Asai, `arXiv:2604.04505v2`, `references/items/arxiv/2604.04505v2/source/bicompact_tors4_arXiv2.tex`, lines 624--645).
- For `theta in K_0(proj A)_R`, the semistable torsion pairs `(Tbar_theta, F_theta)` and `(T_theta, Fbar_theta)` and the `theta`-semistable wide subcategory `W_theta := Tbar_theta cap Fbar_theta` follow King and Asai (`2604.04505v2`, `Def_sst_tors`, lines 655--671):
  - `Tbar_theta = { M : theta(Q) >= 0 for every quotient Q of M }`, `F_theta = { M : theta(L) < 0 for every 0 != L <= M }`;
  - `T_theta = { M : theta(Q) > 0 for every nonzero quotient Q of M }`, `Fbar_theta = { M : theta(L) <= 0 for every L <= M }`.
- A nonzero module `B` is **`theta`-stable** if `theta(B) = 0` and `theta(L) < 0` for every proper nonzero submodule `L < B` (equivalently `theta(Q) > 0` for every proper nonzero quotient `Q` of `B`), matching Mousavand--Paquette (`arXiv:2609.31417v2`, `references/items/arxiv/2609.31417v2/source/Version_November2026_arXiv_v2.tex`, line 96).
- An element `theta in K_0(proj A)_R` is **rigid** if `theta in C^circ(U)` for some `U in 2-psilt A`, i.e., `theta` lies in the support `|Delta(A)|` of the `g`-fan (`2604.04505v2`, lines 718--725). We say `A` is **lattice-point rigid** if every `theta in K_0(proj A)` is rigid (equivalently `K_0(proj A)_Q subset |Delta(A)|`); over algebraically closed `k`, this is equivalent to **`E`-finiteness** (`2609.31417v2`, line 129).
- A torsion class `T in tors A` is **compact** if `T = T(M) := Filt(Fac M)` for some `M in mod A` (equivalently `T = T(S)` for a finite semibrick `S`, `2604.04505v2`, `Prop_cpt_fin_sbrick`, lines 1329--1333), and **cocompact** if `T^perp = F(N) := Filt(Sub N)` for some `N in mod A`.

---

## Theorem 1: Universal Obstructions to E-Infiniteness (All Ranks `n`, Algebraically Closed `k`)

**Theorem 1.** *Let `k` be an algebraically closed field and `A` a finite-dimensional `k`-algebra of arbitrary rank `n`. If `A` is `E`-infinite, then there exist a lattice point `theta in K_0(proj A)` and infinitely many pairwise non-isomorphic `theta`-stable bricks `{B_lambda}` of a common dimension vector `b` such that for any two distinct `B_1 !~= B_2` in this family:*
1. *`B_1` and `B_2` are non-isomorphic relative simple objects of `Fbar_theta in torf A` (and dually of `Tbar_theta in tors A`), so `[B_1] != [B_2]` in `M(Fbar_theta)` (and in `M(Tbar_theta)`) despite `dim B_1 = dim B_2`. In particular, the dimension-vector map `M(Fbar_theta) -> dim(Fbar_theta)` is not injective (`DimMon` fails).*
2. *`B_2 in T(B_1)^perp`, so the compact torsion class `T(B_1) = Filt(Fac B_1)` fails numerical disjointness and is not functorially finite. In particular, `B_1` is not left-finite (and dually `B_2` is not right-finite).*

*Consequently, over `kbar`, each of the following properties implies that `A` is `E`-finite (equivalently stably-discrete):*
- *(`DimMon`) `M(F) -> dim(F)` is injective for every `F in torf A` (already for all `F = Fbar_theta`, `theta in K_0(proj A)`);*
- *`comp-tors A = ftors A` (or `cocomp-tors A = ftors A`);*
- *`fLbrick A = brick A` (or `fRbrick A = brick A`).*

### Proof

By Mousavand--Paquette (`2609.31417v2`, Theorem A, lines 140--143 and proof at lines 501--508), since `A` is `E`-infinite, there exist an integral weight `theta in K_0(proj A)` and a dimension vector `b` admitting infinitely many pairwise non-isomorphic `theta`-stable bricks `{B_lambda}` of dimension vector `b`. Pick any two non-isomorphic `B_1, B_2` from this family.

**(1)** Both `B_1, B_2` lie in `W_theta = Tbar_theta cap Fbar_theta <= Fbar_theta`. Each `B_i` is a relative simple object of the exact category `Fbar_theta`: if `0 -> U -> B_i -> V -> 0` is a short exact sequence in `Fbar_theta` with `U != 0` and `V != 0`, then `U` is a proper nonzero submodule of the `theta`-stable module `B_i`, so `theta(U) < 0`, forcing `theta(V) = theta(B_i) - theta(U) = -theta(U) > 0`, contradicting `V in Fbar_theta`.

In the Grothendieck monoid `M(E)` of any skeletally small exact category `E`, the defining congruence on the free commutative monoid of isomorphism classes is generated by elementary conflation relations `[M] ~ [U] + [V]` for conflations `0 -> U -> M -> V -> 0` with `U, V != 0` (together with `[0] ~ 0`). Starting from the singleton multiset `{B_1}`, no merge relation `[U] + [V] -> [M]` can apply (only one nonzero object is present) and no split relation `[B_1] -> [U] + [V]` can apply (since `B_1` is relative simple in `E`). Therefore `[B_1] = [X]` in `M(E)` holds if and only if `X ~= B_1`. Since `B_1 !~= B_2`, we have `[B_1] != [B_2]` in `M(Fbar_theta)` despite `dim B_1 = b = dim B_2`. The dual argument gives `[B_1] != [B_2]` in `M(Tbar_theta)`.

**(2)** We show `Hom_A(Q, B_2) = 0` for every nonzero quotient `Q` of `B_1`, hence `Hom_A(Fac B_1, B_2) = 0` and `B_2 in T(B_1)^perp`:
- If `Q ~= B_1`, then `Hom_A(B_1, B_2) = 0` because `B_1, B_2` are non-isomorphic simple objects of the abelian category `W_theta`.
- If `Q` is a proper nonzero quotient of `B_1`, then every nonzero quotient `Q'` of `Q` is also a proper nonzero quotient of the `theta`-stable module `B_1`, so `theta(Q') > 0`. Hence `Q in T_theta`. Since `B_2 in W_theta <= Fbar_theta = (T_theta)^perp`, we get `Hom_A(Q, B_2) = 0`.

Thus `B_1 in T(B_1)` and `B_2 in T(B_1)^perp` with `dim B_1 = dim B_2 != 0`, so `T(B_1)` fails numerical disjointness. Since every functorially finite torsion class is numerically disjoint (Claim 18(1) / Asai `2604.04505v2`, `Thm_bicpt_num_dis`, lines 338--344), `T(B_1) notin ftors A`, i.e., `B_1` is not left-finite. Dually `B_1 in {}^perp F(B_2)`, so `F(B_2)` fails numerical disjointness and `B_2` is not right-finite.

The final implications follow by contraposition together with Mousavand--Paquette (`2609.31417v2`, Theorem B, lines 159--161, `E`-finite `<=>` stably-discrete). `Q.E.D.`

> **Remark (`DimMon` vs. abstract cancellativity `Can`):** Part (1) refutes injectivity of `M(Fbar_theta) -> dim(Fbar_theta)` for every `E`-infinite algebra over `kbar`. Abstract non-cancellativity of `M(Fbar_theta)` additionally requires `[B_1] = [B_2]` in `K_0(Fbar_theta)`; in `k(1 => 2)` and Mousavand--Paquette's `Ex: non-tau-convergence` (`2609.31417v2`, lines 522--543), `0 -> S_2 -> P_1 -> B_lambda -> 0` lies in `Fbar_theta` and yields `[S_2] + [B_1] = [P_1] = [S_2] + [B_2]` directly. Whether every `E`-infinite algebra admits some `F in torf A` with non-cancellative `M(F)` when `K_0(Fbar_theta) -> K_0(mod A)` fails to be injective is left open here.

---

## Theorem 2: Hereditariness of Lattice-Point Rigidity and Weak Semistability Reduction (All Ranks `n`, Arbitrary Field `K`)

**Theorem 2.** *Let `K` be any field and `A` a finite-dimensional `K`-algebra of rank `n` such that every lattice point `theta in K_0(proj A)` is rigid (`K_0(proj A) subset |Delta(A)|`). Then:*
1. *(Hereditariness under `tau`-perpendicular reduction)* *For every `U in 2-psilt A` (`|U| = r >= 1`), the `tau`-perpendicular wide subcategory `W_U = Tbar_U cap Fbar_U ~= mod B` (of rank `m = n - r < n`) is again lattice-point rigid (`K_0(proj B) subset |Delta(B)|`).*
2. *(Perturbation reduction for weakly semistable torsion classes)* *Suppose every proper `tau`-perpendicular reduction `W_U` (`0 != U in 2-psilt A`) satisfies Property (H) (which holds unconditionally whenever `n <= 3`, by Theorem 3). Then:*
   - *(a) Every weakly semistable torsion class `T in tors A` (`T_theta <= T <= Tbar_theta` for some `0 != theta in K_0(proj A)_R`, rational or irrational) is numerically disjoint.*
   - *(b) `A` satisfies Property (H) if and only if every nontrivial `T in tors A` is weakly semistable, if and only if every nontrivial compact `T in tors A` is weakly semistable (`cone(T) - cone(T^perp) != R^n`).*
3. *(Minimal-rank counterexample constraint)* *Any minimal-rank counterexample `A` to `lattice-point rigid => Property (H)` over `K` has rank `n >= 3` and admits a nontrivial compact torsion class `T(M)` that is not weakly semistable (`cone(T(M)) - cone(T(M)^perp) = R^n`).*

### Proof

**(1)** Let `U in 2-psilt A` with `|U| = r >= 1`, and let `T = bigoplus_{i=1}^n T_i in 2-silt A` be its Bongartz completion with `U = bigoplus_{i=m+1}^n T_i`, `m = n - r`, and `B := End_{K^b(proj A)}(T) / <e_U>` as in Asai (`arXiv:1905.02180v2`, `references/items/arxiv/1905.02180v2/source/chamber_structure_arXiv2.tex`, `Prop_Jasso_wide`, lines 2450--2465; valid over any field `K` per line 586). Then `phi = Hom_A(T, -) : W_U -> mod B` is an equivalence sending the simple objects `X_1, ..., X_m` of `W_U` to the simple `B`-modules `S_1^B, ..., S_m^B`.

Consider the open neighborhood `N_U = { eta in K_0(proj A)_R : T_U <= T_eta <= Tbar_eta <= Tbar_U }` of `C^+(U) = C^circ(U)` (`1905.02180v2`, `Lem_N_U_open`, lines 2538--2551) and the linear map `pi : K_0(proj A)_R -> K_0(proj B)_R` defined by
```text
pi(eta) := sum_{i=1}^m (eta(X_i) / d'_i) [P_i^B],   where d'_i := dim_K End_A(X_i) = dim_K End_B(S_i^B) in Z_{>0}
```
(`1905.02180v2`, line 2558). Since `eta(X_i) in Z` for `eta in K_0(proj A)` and `pi` is surjective over `R` (`Lem_p(N_U)(1)`, line 2568), `pi` is a rational linear surjection, so `pi(K_0(proj A)_Q) = K_0(proj B)_Q`.

Let `eta_B in K_0(proj B)` be any lattice point, and choose `eta in K_0(proj A)_Q` with `pi(eta) = eta_B`. Pick `theta_0 := sum_{j=m+1}^n [T_j] in C^circ(U) cap K_0(proj A)`. Since `X_i in W_U = W_{theta_0}`, we have `theta_0(X_i) = 0` for all `i = 1, ..., m`, so `pi(theta_0) = 0`. Since `N_U` is an open cone containing `theta_0`, for a sufficiently large integer `N > 0` we have `theta_N := N * theta_0 + eta in N_U cap K_0(proj A)_Q`, and `pi(theta_N) = eta_B`. Clearing denominators by a positive integer `D > 0` gives a lattice point `D * theta_N in N_U cap K_0(proj A)`.

By lattice-point rigidity of `A`, `D * theta_N` is rigid in `A`, so `T_{theta_N} = T_{D * theta_N} in ftors A` (`2604.04505v2`, `Prop_rigid_func_fin`, lines 722--725). Let `V in 2-silt A` be the unique 2-term silting complex with `Tbar_V = T_{theta_N}` (`2604.04505v2`, `Prop_AIR`, lines 603--609). Since `theta_N in N_U`, we have `T_U <= Tbar_V <= Tbar_U`, which implies `V in 2-silt_U A` (equivalently `U in add V`, by Jasso's bijection `[T_U, Tbar_U] cap ftors A ~= ftors B` in `1905.02180v2`, `Prop_Jasso_silt(1)`, lines 2506--2511). By `Lem_p(N_U)(3)` (`1905.02180v2`, lines 2573--2580),
```text
T_{eta_B} = T_{pi(theta_N)} = phi(T_{theta_N} cap W_U) = phi(Tbar_V cap W_U) = Tbar_{red(V)} in ftors B.
```
By Asai (`2604.04505v2`, `Thm_sst_bicpt`, lines 732--752, `(d) => (a)`), `eta_B` is rigid in `B`.

**(2)(a)** Suppose `T in tors A` satisfies `T_theta <= T <= Tbar_theta` (`0 != theta in K_0(proj A)_R`), and suppose for contradiction there exist `0 != X in T` and `0 != Y in T^perp` with `dim_A X = dim_A Y`.
- Since `X in T <= Tbar_theta` and `Y in T^perp <= Fbar_theta`, we have `theta(X) >= 0` and `theta(Y) <= 0`. Because `[X] = [Y]` in `K_0(mod A)`, `theta(X) = theta(Y) = 0`, hence `X, Y in W_theta`.
- Let `V_Q := ker(theta) cap K_0(mod A)_Q <= K_0(mod A)_Q`. Since `theta != 0`, `V_Q != K_0(mod A)_Q`, so its annihilator `V_Q^perp := { eta in K_0(proj A)_R : eta|_{V_Q} = 0 }` is a nonzero rational subspace containing `theta`. Thus `V_Q^perp cap K_0(proj A)_Q` is dense in `V_Q^perp`.
- Since `X` and `Y` have only finitely many dimension vectors of quotients and submodules, the finite sets
  ```text
  S_X := { [Q] : Q quotient of X, theta(Q) > 0 },   S_Y := { [L] : L <= Y, theta(L) < 0 }
  ```
  remain strictly positive (resp. strictly negative) on an open neighborhood of `theta` in `V_Q^perp`. Pick a nonzero rational point in that neighborhood and clear denominators to obtain a nonzero lattice point `theta' in V_Q^perp cap K_0(proj A)` such that `theta'(Q) > 0` for all `[Q] in S_X` and `theta'(L) < 0` for all `[L] in S_Y`.
- For every quotient `Q` of `X`, either `theta(Q) > 0` (so `[Q] in S_X`, giving `theta'(Q) > 0`) or `theta(Q) = 0` (so `[Q] in V_Q`, giving `theta'(Q) = 0`). Thus `X in Tbar_{theta'}`; combined with `theta'(X) = 0` (`[X] in V_Q`), this gives `X in W_{theta'}`. Dually `Y in W_{theta'}`.
- Since `0 != theta' in K_0(proj A)` is rigid in `A`, `theta' in C^circ(U)` for some `U in 2-psilt A` with `|U| >= 1`, so `W_{theta'} = W_U ~= mod B` via `phi = Hom_A(T, -)` as in (1).
- We verify `dim_B phi(X) = dim_B phi(Y)`: by Asai (`1905.02180v2`, `Lem_p(N_U)(2)`, lines 2570--2571), for every `eta in K_0(proj A)_R` we have
  ```text
  pi(eta)(phi(X)) = eta(X) = eta(Y) = pi(eta)(phi(Y)).
  ```
  Since `pi : K_0(proj A)_R -> K_0(proj B)_R` is surjective (`Lem_p(N_U)(1)`) and the Euler form of `B` is nondegenerate (`<[P_i^B], [S_j^B]>_B = delta_{ij} d'_j`), we obtain `[phi(X)] = [phi(Y)]` in `K_0(mod B)`, i.e., `dim_B phi(X) = dim_B phi(Y) != 0`.
- By hypothesis, `W_U ~= mod B` satisfies Property (H), so `Hom_A(X, Y) ~= Hom_B(phi(X), phi(Y)) != 0`, contradicting `X in T` and `Y in T^perp`.

**(2)(b)** By Claim 18(2), Property (H) implies every nontrivial `T in tors A` is weakly semistable, hence every nontrivial compact `T in tors A` is weakly semistable. Conversely, suppose `A` fails Property (H). Then there exist `0 != X, Y in mod A` with `dim_A X = dim_A Y` and `Hom_A(X, Y) = 0`. Let `T_0 := T(X) = Filt(Fac X)`. Then `X in T_0`, `Y in T_0^perp`, and `T_0` is a nontrivial compact torsion class failing numerical disjointness. By (2)(a), `T_0` cannot be weakly semistable (equivalently `cone(T_0) - cone(T_0^perp) = R^n`, since weak separation `theta >= 0` on `cone(T_0)` and `theta <= 0` on `cone(T_0^perp)` is equivalent to `cone(T_0) - cone(T_0^perp) != R^n` by the separating hyperplane theorem).

**(3)** If `A` is a minimal-rank counterexample to `lattice-point rigid => Property (H)` over `K`, then `n >= 3` by Theorem 3 below. By (1), every proper `tau`-perpendicular reduction `W_U` (`0 != U in 2-psilt A`) is lattice-point rigid of rank `< n`, hence satisfies Property (H) by minimality of `n`. Applying (2)(b) yields a nontrivial compact torsion class `T(M)` with `cone(T(M)) - cone(T(M)^perp) = R^n`. `Q.E.D.`

---

## Theorem 3: Rank-2 Collapse (Arbitrary Field `K` and Algebraically Closed `k`)

**Theorem 3.** *Let `K` be any field and `A` a finite-dimensional `K`-algebra with `n = 2` simple modules `S_1, S_2`.*

1. *(Arbitrary field `K`)* *If `A` is lattice-point rigid (`K_0(proj A) subset |Delta(A)|`), then:*
   - *(a) `A` satisfies **Property (H)** (equivalently every `T in tors A` is numerically disjoint);*
   - *(b) every nontrivial `T in tors A` is **semistable** (`T = T_theta` or `T = Tbar_theta` for some `0 != theta in K_0(proj A)_R`), and every `T in tors A \ ftors A` equals `T_theta = Tbar_theta` for an irrational non-rigid ray `theta`;*
   - *(c) `comp-tors A = ftors A = cocomp-tors A`, `fLbrick A = fRbrick A = brick A`, `fLsbrick A = fRsbrick A = sbrick A`, and `fLwide A = fRwide A = fwide A = wide A`;*
   - *(d) for every torsion, torsion-free, `ICE`-closed, or `IKE`-closed subcategory `E <= mod A`, `[X] |-> dim_A X` induces a monoid isomorphism `M(E) ~= dim_A(E) <= N^2` (`DimMon`).*
2. *(Algebraically closed field `k`)* *When `K = k` is algebraically closed, the following eight conditions on a 2-point finite-dimensional `k`-algebra `A` are pairwise equivalent:*
   - *(i) `A` satisfies Property (H);*
   - *(ii) `DimMon`: `M(F) ~= dim(F)` for every `F in torf A` (equivalently for every torsion, torsion-free, `ICE`-closed, or `IKE`-closed subcategory);*
   - *(iii) `comp-tors A = ftors A` (equivalently `cocomp-tors A = ftors A`, `fLbrick A = brick A`, `fRbrick A = brick A`, or `sbrick A = fLsbrick A`);*
   - *(iv) `{S_1, S_2}` is the unique semibrick of size `2` (`U-2-SB`);*
   - *(v) `A` admits no infinite semibrick (`No-inf-SB`);*
   - *(vi) `A` is brick-discrete (`BD`);*
   - *(vii) `A` is stably-discrete (multiplicity-free);*
   - *(viii) `A` is `E`-finite (`K_0(proj A) subset |Delta(A)|`).*

*Consequently, for 2-point algebras over `kbar`, Conjecture (H) is logically equivalent to Demonet's Lattice Point Conjecture, the Second brick-Brauer--Thrall Conjecture, Enomoto's Infinite Semibrick Conjecture, and Mousavand's Unique-Rank-`n`-Semibrick Conjecture.*

### Proof

**(1)(a)** Suppose for contradiction that `A` is lattice-point rigid (`n = 2`) and fails Property (H). By Claim 18(1), there exists a torsion class `T in tors A` which is not numerically disjoint, so there exist `0 != X_0 in T` and `0 != Y_0 in T^perp` with `dim X_0 = dim Y_0`. Since `T != 0, mod A`, the two simple modules `S_1, S_2` cannot both lie in `T` or both in `T^perp`. As each simple module lies in `T` or `T^perp`, we may assume without loss of generality that `S_1 in T` and `S_2 in T^perp`.

For any nonzero `M in mod A`, define its slope `s(M) := dim_2(M) / dim_1(M) in [0, inf]`.
- Every nonzero `X in T` satisfies `s(X) < inf` (if `dim_1(X) = 0`, then `X in Filt(S_2) <= T^perp`, impossible).
- Every nonzero `Y in T^perp` satisfies `s(Y) > 0` (if `dim_2(Y) = 0`, then `Y in Filt(S_1) <= T`, impossible).

Define
```text
M := { (X, Y) : 0 != X in T, 0 != Y in T^perp, s(Y) <= s(X) }.
```
Then `(X_0, Y_0) in M` (since `s(Y_0) = s(X_0)`), so `M != empty`, and every `(X, Y) in M` satisfies `0 < s(Y) <= s(X) < inf` (all four dimension coordinates are strictly positive). Choose `(X, Y) in M` minimizing `length(X) + length(Y)`.

Write `dim X = (m_1, m_2)` (`m_1, m_2 > 0`) and define the nonzero lattice point
```text
theta_X := (m_2 d_2)[P_1] - (m_1 d_1)[P_2] in K_0(proj A),
```
where `d_i = dim_K End_A(S_i) in Z_{>0}`. For every nonzero `N in mod A`,
```text
theta_X(N) = d_1 d_2 (m_2 dim_1(N) - m_1 dim_2(N)),
```
so `theta_X(X) = 0`, and `theta_X(N) > 0 <=> s(N) < s(X)`, `theta_X(N) = 0 <=> s(N) = s(X)`, `theta_X(N) < 0 <=> s(N) > s(X)`.

We claim `X in W_{theta_X}`: if `Q` is any nonzero quotient of `X` with `theta_X(Q) < 0`, then `Q` is a proper quotient of `X` (as `theta_X(X) = 0`), `Q in T` (quotient-closure), and `s(Q) > s(X) >= s(Y)`, so `(Q, Y) in M` with `length(Q) + length(Y) < length(X) + length(Y)`, contradicting minimality. Hence `theta_X(Q) >= 0` for every quotient `Q` of `X`, i.e., `X in Tbar_{theta_X}`. Automatically every submodule `L <= X` satisfies `theta_X(L) = theta_X(X) - theta_X(X/L) <= 0`, so `X in Fbar_{theta_X}` as well; thus `X in W_{theta_X}`.

By lattice-point rigidity of `A`, `theta_X in C^circ(U)` for some basic `U in 2-psilt A`. Since `theta_X != 0`, `|U| >= 1`; since `0 != X in W_{theta_X} = W_U`, `T_{theta_X} < Tbar_{theta_X}`, so `U` is not complete (`|U| < 2`). Thus `|U| = 1`, meaning `U` is an almost complete 2-term silting complex. By Asai (`2604.04505v2`, `Prop_Yurikusa(1)`, lines 696--705, and AIR Theorem 2.18), `U_2 := Tbar_{theta_X} = Tbar_U` and `U_1 := T_{theta_X} = T_U` are functorially finite torsion classes corresponding to the Bongartz and co-Bongartz completions `T^+, T^- in 2-silt A` of `U`, which form a left mutation `T^+ -> T^-` (`U_1 <. U_2` in `ftors A`). By Asai (`arXiv:1610.05860v5`, `references/items/arxiv/1610.05860v5/source/arxiv-source.tex`, `Prop_brick_label_prop`, lines 1359--1370; valid over any field `K` per line 621), `W_{theta_X} = U_2 cap U_1^perp = Filt(B)` for a unique brick `B`, which is the brick label of the left mutation `T^+ -> T^-`. Since `0 != X in Filt(B)`, `B` is a quotient of `X`, so `B in T` and `s(B) = s(X)`. By minimality of `length(X) + length(Y)`, `X ~= B`.

Dually, writing `dim Y = (k_1, k_2)` (`k_1, k_2 > 0`) and `theta_Y := (k_2 d_2)[P_1] - (k_1 d_1)[P_2] in K_0(proj A)`, every nonzero submodule `L <= Y` satisfies `theta_Y(L) <= 0` (otherwise `L < Y`, `L in T^perp`, and `s(L) < s(Y) <= s(X)`, contradicting minimality), so `Y in W_{theta_Y}`. By rigidity of `theta_Y`, `W_{theta_Y} = Filt(C)` for a unique brick `C`. Since `0 != Y in Filt(C)`, `C` embeds into `Y`, so `C in T^perp` and `s(C) = s(Y)`; minimality forces `Y ~= C`.

Now compare `s(C)` and `s(B)`:
- If `s(C) = s(B)`, then `theta_Y` is a positive scalar multiple of `theta_X`, so `W_{theta_Y} = W_{theta_X}`, hence `B ~= C`, contradicting `B in T` and `C in T^perp`.
- Therefore `s(C) < s(B)`. Since `C in W_{theta_Y} <= Tbar_{theta_Y}`, every nonzero quotient `Q` of `C` satisfies `theta_Y(Q) >= 0`, i.e., `s(Q) <= s(C) < s(B)`, hence `theta_X(Q) > 0`. Thus `C in T_{theta_X} = U_1 < U_2`.

Finally, observe that `theta_X(S_2) = -m_1 d_1 d_2 < 0`, so `S_2 notin Tbar_{theta_X} = U_2`, hence `U_2 != mod A` and `U_2^perp != 0`. Let `M in sttilt A` correspond to `U_2 = Fac M` (`T^+`), and let `M' in stitilt A` correspond to `M` under Asai's bijection (`1610.05860v5`, `Prop_sttilt_stitilt`, lines 1208--1226), so `Sub M' = U_2^perp != 0`. By `Prop_comm_3(2)` (`1610.05860v5`, lines 1109--1124), `Sub M' = sF(ind(soc_{End M'} M'))`, so `ind(soc_{End M'} M')` is nonempty. By the dual of `Prop_brick_eq` (`1610.05860v5`, lines 1236--1247) and `Prop_sttilt_stitilt(2)`, `M` admits at least one right mutation in `sttilt A`. Since every vertex in the exchange quiver of `sttilt A` has total degree `n = 2` (AIR Theorem 2.18; `1610.05860v5`, line 1184) and `T^+ -> T^-` (`U_2 -> U_1`) is a left mutation, `U_2 -> U_1` is the **unique** left mutation of `U_2`. By `Prop_comm_3(1)`, `Prop_brick_eq`, and `Def_label_mod_def(1)` (`1610.05860v5`, lines 1093--1108, 1236--1291), the left-finite semibrick of `U_2` is `{B}`, and
```text
U_2 = sT({B}) = Filt(Fac B).
```
Since `B in T` and `T` is a torsion class, `U_2 = Filt(Fac B) <= T`. Therefore `C in U_1 < U_2 <= T`, contradicting `0 != C in T^perp`. This proves (1)(a).

**(1)(b)** Let `T in tors A` be nontrivial. By (1)(a) and Claim 18(2), `T` is weakly semistable: `T_theta <= T <= Tbar_theta` for some `0 != theta in K_0(proj A)_R`.
- If `theta` is a real scalar multiple of a lattice point `theta_0 in K_0(proj A)`, then `theta_0` is rigid, so either `T_{theta_0} = Tbar_{theta_0}` (chamber) or `T_{theta_0} <. Tbar_{theta_0}` is a cover in `tors A` with no torsion class strictly between them (`1610.05860v5`, `Lem_no_tors_between`, lines 1188--1192). Hence `T in {T_{theta_0}, Tbar_{theta_0}} subset ftors A`.
- If `theta` is irrational (not a real multiple of any element of `K_0(proj A)`), then since `n = 2` we have `ker(theta) cap K_0(mod A) = {0}`, hence `W_theta = 0` and `T_theta = T = Tbar_theta`.

**(1)(c)** Let `T in tors A` be compact. If `T notin ftors A`, then by (1)(b) we have `T = T_theta = Tbar_theta` for a non-rigid irrational `theta`. By Asai (`2604.04505v2`, `Thm_sst_bicpt`, lines 732--752, `(c) => (a)`), compactness of `T_theta` forces `theta` to be rigid, a contradiction. Hence `comp-tors A = ftors A`, and dually `cocomp-tors A = ftors A`. For any brick `B`, `T(B)` is compact and `F(B)` is cocompact, so `fLbrick A = fRbrick A = brick A`. By (1)(a) and Claim 18(2), every semibrick `S` has `#S <= 2`, hence is finite, so `T(S)` is compact and therefore functorially finite; thus `sbrick A = fLsbrick A = fRsbrick A`, and under Ringel's bijection `S |-> Filt(S)`, `wide A = fLwide A = fRwide A = fwide A`.

**(1)(d)** Follows immediately from (1)(a) and Claims 16(3) and 17(1).

**(2)** Assume `K = k` is algebraically closed (`n = 2`):
- `(i) => (ii)` by Claim 16(3) (and Claim 17(1)), and `(ii) => (viii)` by Theorem 1.
- `(i) => (iv) => (v) => (vi) => (vii) <=> (viii)` by Claim 18 and Mousavand--Paquette (`2609.31417v2`, Theorem B, lines 159--161).
- `(viii) => (i)` and `(viii) => (iii)` (for all five formulations in (iii)) by Part (1).
- `(iii) => (viii)`: `comp-tors A = ftors A => fLbrick A = brick A => (viii)` (and dually `cocomp-tors A = ftors A => fRbrick A = brick A => (viii)`) by Theorem 1; `sbrick A = fLsbrick A => (v) => (viii)` because every left-finite semibrick has cardinality `<= n = 2` (`1610.05860v5`, `Cor_card_bound`, lines 1138--1141).

The equivalence of Conjecture (H) with Demonet's Lattice Point Conjecture, 2nd bBT, Enomoto's ISC, and Mousavand's U-`n`-SB Conjecture for 2-point algebras over `kbar` follows immediately because each conjecture asserts that the corresponding property in `(i)--(viii)` implies brick-finiteness. `Q.E.D.`

---

## Obstruction Analysis for `n >= 3` and Frontier Diagnosis for `n = 2`

### 1. Exact obstruction to generalizing Theorem 3(1)(a) to `n >= 3`

In the proof of Theorem 3(1)(a), rank `n = 2` is used in two tightly coupled ways:
1. A single nonzero vector `dim X in Z_{>0}^2` determines a unique ray `theta_X in K_0(proj A)` orthogonal to `dim X`, forcing `W_{theta_X} = Filt(B)` to be a 1-dimensional wall (`U_1 <. U_2`).
2. Because `U_2 != mod A` has at least one right mutation and total mutation degree `n = 2`, `U_1 <. U_2` is the **unique** lower cover of `U_2` in `ftors A`, forcing `U_2 = Filt(Fac B) <= T`.

For `n >= 3`, step (2) fails even over Dynkin algebras. Explicitly, let `A = k(1 -> 2 -> 3)` (`A_3`), with `U_2 = add(S_1, S_3) = Fac(S_1 (+) S_3)` (support `tau`-tilting with `P_2[1]`), which has **two** lower covers `U_1 = add(S_3)` (brick label `B = S_1`) and `U'_1 = add(S_1)` (brick label `B' = S_3`). Taking `T = add(S_1)` gives `B = S_1 in T` while `S_3 in U_1 cap T^perp`, so `B in T` no longer implies `U_2 <= T` (nor `U_1 <= T`). In rank `n >= 3`, extending `E-finite => Property (H)` reduces by Theorem 2(2)--(3) precisely to deciding whether a lattice-point rigid algebra of rank `n >= 3` can admit a nontrivial compact torsion class `T(M)` with `cone(T(M)) - cone(T(M)^perp) = R^n`.

### 2. Why unconditional Conjecture (H) for `n = 2` hits the 2026 frontier

By Theorem 3(2), proving Conjecture (H) unconditionally for 2-point algebras over `kbar` is equivalent to proving Demonet's Lattice Point Conjecture for 2-point algebras. By Mousavand--Paquette (`arXiv:2311.14863v3`, `thm:rational_g_vector`, lines 948--954; `arXiv:2606.27063v2`, `Prop_wild` and `Prop_mintau`, lines 269--281 and 352--355; `arXiv:2609.31417v2`, `Ex: non-tau-convergence`, lines 518--543), any minimal brick-infinite 2-point counterexample `A` over `kbar` would have to be:
- **wild but not strictly wild** (tame / `E`-tame algebras satisfy Demonet's conjecture; strictly wild algebras fail `BD`);
- **`E`-finite and `g`-tame**, with its infinite `2-silt` mutation chain(s) converging solely to irrational ray(s) `v = (1, -alpha)` (`alpha notin Q`) outside `|Delta(A)|`;
- **non-`tau`-convergent**, meaning the Cartan quadratic form `q_A(g_k) = dim_k End_A(M_k)` satisfies `q_A(v) > 0`, so `dim_k End_A(M_k)` grows quadratically in `dim_k M_k` along the `pd = 1` indecomposable `tau`-rigid sequence `M_k` (which Mousavand--Paquette's `Ex: non-tau-convergence` shows *can* occur for a wild minimal brick-infinite 2-point algebra, though at a rational ray `(2, -1)`).

Ruling out an irrational missing ray in this non-`tau`-convergent wild 2-point regime is the exact open core of Demonet's Lattice Point Conjecture in rank 2.
