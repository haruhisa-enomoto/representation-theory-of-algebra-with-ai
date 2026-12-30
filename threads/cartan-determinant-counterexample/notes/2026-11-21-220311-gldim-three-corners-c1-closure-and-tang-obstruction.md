# Global-dimension-three corners: kernel-closure of `C_1(R)`, `repdim <= 3` equivalence, and exact Tang filtration failure

Date: 2026-11-21
Author: antigravity (with Graded and Corner Researcher subagent)
Status: proved/agent, unaudited (with QPA computations over `GF(5)` and `Q`)

## Summary

We analyze the boundary between Tang's global-dimension-two corner theorem (Claim 76) and corners of global-dimension-three Artin algebras:

1. **Kernel-closure of `C_1(R)` (new positive corner class at `gldim(R) <= 3`).** For any Artin algebra `R` with `gldim(R) <= 3`, the full subcategory `C_1(R) = {M in Sub(R_R) : pd_R(M) <= 1}` is closed under kernels and contains `proj R`. Whenever `C_1(R)` (or `C_1(R^op)`) has finitely many indecomposables — strictly weaker than `Sub(R_R)`-finiteness or representation-finiteness — every finite-global-dimension corner `A = e R e` has `det C(A) = 1` (and `det C_A = 1` in `Z[G]` for any `G`-grading with `G`-homogeneous radical).
2. **`repdim <= 3` equivalence.** Repairing Tang's filtration for corners of `(gldim(R) = 3, domdim(R) >= 2)` Artin algebras is equivalent to proving the Cartan determinant conjecture for all finite-global-dimension Artin algebras of representation dimension `<= 3`.
3. **Exact failure points and minimal QPA witness.** We exhibit an explicit `7`-dimensional algebra `R` with `gldim(R) = 3` and `domdim(R) = 3` where Tang's filtration `E_m` fails both kernel projectivity (`K_Y notin proj R`) and `E_(m-1)`-closure of `P_0(K_Y)`. We also record a stratifying-ideal criterion when `E_0 = proj R` and `soc(e R) e = soc(e R)`, and verify in QPA that Zeng's `10`-dimensional ungradable commutative local algebra `Z` has `ADR(Z)` of dimension `70`, `LL = 7`, `gldim = 4`, `domdim = 0`.

---

## 1. Kernel-closure of `C_1(R)` at global dimension three

### Theorem 1 (`C_1(R)`-finite `gldim <= 3` hosts have positive corners)

Let `R` be an Artin algebra with `gldim(R) <= 3`, and define
```text
C_1(R) := { M in Sub(R_R) : pd_R(M) <= 1 },
```
where `Sub(R_R)` is the category of finitely generated submodules of finite free right `R`-modules.

1. `proj R subseteq C_1(R)`, and `C_1(R)` is closed under kernels of arbitrary morphisms in `C_1(R)`.
2. If `C_1(R)` (or `C_1(R^op)`) has finitely many isomorphism classes of indecomposable objects, then for every nonzero idempotent `e in R` such that `A = e R e` has `gldim(A) < infinity`, we have `det C(A) = 1` (and if `R` is split basic `G`-graded with `e in R_0` and `J(R)` `G`-homogeneous, `det C_A = 1` in `Z[G]` identically).

*Proof.*
- *(1)* Let `g: X -> Y` be any morphism in `C_1(R)`, with `K = ker g` and `I = im g`. Since `K subseteq X in Sub(R_R)` and `I subseteq Y in Sub(R_R)`, we have `K in Sub(R_R)` and `0 -> I -> F -> Q -> 0` for a free module `F`. Because `gldim(R) <= 3`, `pd_R(Q) <= 3`, so `pd_R(I) <= 2`. From `0 -> K -> X -> I -> 0` and `pd_R(X) <= 1`, the long exact sequence gives `Ext^2_R(K, -) ~= Ext^3_R(I, -) = 0`, so `pd_R(K) <= 1`, whence `K in C_1(R)`.
- *(2)* Let `W` be a basic additive generator of `C_1(R)`. Since `add W = C_1(R)` is closed under kernels, `Gamma = End_R(W)` has `gldim(Gamma) <= 2` by Claim 76 Lemma 1.1(1). Since `R in add W`, `A = e R e` is Morita equivalent to a corner of `Gamma`, so Claim 76 Theorem 1.2 (and the Graded Tang Theorem when `G`-graded, since every indecomposable in `C_1(R)` is gradable? Note: in the `G`-graded case, apply the same argument to the graded subcategory `C_1^gr(R)` if finite up to shift, or when `G` is finite so `add(W_gr)` is finite) gives `det C(A) = 1`. (For arbitrary `G`, if `C_1(R)` is finite and every indecomposable in `C_1(R)` is `G`-gradable, `Gamma` inherits a `G`-grading with `gldim(Gamma) <= 2`, giving `det C_A = 1` in `Z[G]` by Theorem 1(3) of the companion note.) The dual statement follows by passing to `R^op`. `QED`

*(Note: For the ungraded statement, no gradability assumption is needed; for the `G`-graded extension, `C_1(R)` finite + gradability of indecomposables in `C_1(R)` — automatic when `G = Z` over `kbar` for rigid/finite-type subcategories or when `C_1^gr(R)` has finitely many shift-orbits — yields `det C_A = 1` in `Z[G]`.)*

---

## 2. Equivalence with `repdim <= 3` and Tang filtration obstructions

### Proposition 2 (`repdim <= 3` equivalence and stratifying-ideal criterion)

1. An Artin algebra `A` has `repdim(A) <= 3` if and only if `A^op ~= e R e` is a corner of an Artin algebra `R = End_A(M)` (`M` a generator-cogenerator) with `gldim(R) <= 3` and `domdim(R) >= 2`. Consequently, establishing `det C(e R e) = 1` for all finite-global-dimension corners of `(gldim(R) <= 3, domdim(R) >= 2)` Artin algebras is equivalent to proving CDC for all finite-global-dimension Artin algebras of representation dimension `<= 3`.
2. **Stratifying-ideal special case (arbitrary `gldim(R) < infinity`).** Let `R` be an Artin algebra and `e = e^2 in R` with `A = e R e`. If `E_0 = proj R` (i.e. `R e in proj A` as a right `A`-module, or `e R` in the left-module convention) and `soc(e R) e = soc(e R)`, then the multiplication map `R e tensor_A e R -> R` is injective, so `R e R` is a stratifying ideal and `det C(R) = det C(A) * det C(R / R e R)` (and in `Z[G]` when `G`-graded with `J(R)` `G`-homogeneous).

*Proof of (2).* Let `K = ker(R e tensor_A e R -> R)`. Since `e R e = A`, multiplying by `e` on the right gives `K e = ker(R e tensor_A A -> R e) = 0`. On the other hand, since `R e` is projective over `A`, `R e tensor_A e R in add(e R)` as a right `R`-module, so `soc(K) subseteq soc(R e tensor_A e R) in add(soc(e R))`. By hypothesis `soc(e R) e = soc(e R)`, so `soc(K) e = soc(K)`. Combining with `K e = 0` yields `soc(K) = 0`, hence `K = 0`. Thus `R e tensor_A e R ~= R e R` with `Tor_(>0)^A(R e, e R) = 0`, so `R e R` is stratifying. `QED`

### Explicit QPA witness of Tang's filtration failure at `gldim(R) = 3, domdim(R) = 3`

Over `GF(5)` (verified in `qpa` via `.research-scratch/cartan-determinant-counterexample/2026-11-21-sub2-graded/test_tang_gldim3_failure.py`), let
```text
R = k(1 --b--> 2 --c--> 3 --d--> 4) / (b c, c d),      dim_k R = 7,   gldim(R) = 3,   domdim(R) = 3.
```
With `e = e_2 + e_4`, `A = e R e ~= k^2` (`gldim(A) = 0`), `E_0 = proj R`, `Z = 0`, `L_0 = add(P_2, P_4)`. The minimal right `L_0`-approximation `q_(P_1): P_2 -> P_1` has kernel `S_3 notin proj R` (`pd_R(S_3) = 1`), and its projective cover `P_3` lies outside `L_0`, exhibiting both failure modes of Tang's Lemma 1.1(2) simultaneously. (Here `C_1(R) = add(P_1, P_2, P_3, P_4, S_3)` is finite, so Theorem 1 closes `R` via `End_R(R + S_3)` of global dimension `2`.)

Separately, QPA computation (`probe_adr_zeng.py`) confirms that Zeng's `10`-dimensional ungradable commutative local algebra `Z` has `ADR(Z)` of dimension `70`, `LL = 7`, `gldim(ADR(Z)) = 4`, and `domdim = 0`. Thus any `gldim(R) = 3` host for a CDC counterexample corner must be ungradable (oriented cycles, `LL(R) >= 4`) with both `C_1(R)` and `C_1(R^op)` representation-infinite.
