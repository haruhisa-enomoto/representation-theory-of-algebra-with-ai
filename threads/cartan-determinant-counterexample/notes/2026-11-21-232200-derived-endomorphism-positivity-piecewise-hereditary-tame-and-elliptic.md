# Derived endomorphism Cartan positivity for piecewise hereditary tame, tubular, and genus-at-most-one curve categories

Date: 2026-11-21
Author: antigravity
Status: proved/agent, unaudited

## Summary

Combining the hereditary splitting of `D^b(H)` (`gldim(H) <= 1`), the block-triangular global-dimension reduction (Claim 270 Lemma 1.1), and the tube/directed-component endomorphism theorem (Claim 270), we prove a sweeping derived-endomorphism positivity theorem extending Claim 270 from modules over tame hereditary/tubular algebras to **arbitrary bounded complexes** in all tame hereditary, tubular, and genus `<= 1` curve derived categories (and hence all finite-global-dimension endomorphism algebras of modules or complexes over every piecewise hereditary algebra of Dynkin, Euclidean, or tubular type):

1. **General Hereditary Derived-Endomorphism Reduction:** Let `H` be any Hom-finite, `Ext^1`-finite hereditary abelian `k`-category (`Ext^m_H = 0` for `m >= 2`). For any object `X in D^b(H)` (decomposing as `X ~= direct-sum_(r in Z) N_r[r]`, `N_r in H`), the finite-dimensional algebra `A = End_(D^b(H))(X)` is block upper-triangular with diagonal blocks `End_H(N_r)`. Hence `gldim(A) < infinity` forces `gldim(End_H(N_r)) < infinity` for all `r in Z` and
   ```text
   det C(End_(D^b(H))(X)) = prod_(r in Z) det C(End_H(N_r)).
   ```
2. **All-Field Piecewise Hereditary Dynkin/Euclidean Theorem:** Let `k` be **any field** (no algebraic closure, splitness, or characteristic assumption), and let `Lambda` be any finite-dimensional piecewise hereditary `k`-algebra of Dynkin or Euclidean type (`D^b(mod Lambda) ~= D^b(mod H)` for a representation-finite or tame hereditary `k`-algebra `H`). Then for **every** bounded complex `X in D^b(mod Lambda)` (in particular, every finite-dimensional `Lambda`-module `M`),
   ```text
   gldim(End_(D^b(Lambda))(X)) < infinity   ==>   det C(End_(D^b(Lambda))(X)) = +1.
   ```
   This closes all finite-global-dimension `End_Lambda(M)` over all tilted and iterated tilted algebras of Dynkin and Euclidean type over every field `k`.
3. **Tubular Weighted Projective Lines, Piecewise Hereditary Tubular Algebras, and Elliptic Curves (algebraically closed fields):** Over any algebraically closed field `k`, if `T` is either `D^b(coh X)` for a weighted projective line `X` of domestic or tubular type (equivalently `D^b(mod Lambda)` for any piecewise hereditary algebra `Lambda` of tubular type), or `D^b(coh E)` for a smooth projective curve `E` of genus `g <= 1` (`P^1` or an elliptic curve `E`), then for **every** bounded complex `X in T`,
   ```text
   gldim(End_T(X)) < infinity   ==>   det C(End_T(X)) = +1.
   ```

The exact remaining boundary inside hereditary derived categories `D^b(H)` is precisely the **wild** regime: wild hereditary algebras (such as `K_3`, universal via Brenner's theorem `cartan-determinant-proof:14`), wild weighted projective lines, and smooth projective curves of genus `g >= 2` (where semistable slope categories `C_mu` are wild).

---

## 1. Hereditary Derived-Endomorphism Reduction

### Theorem 1 (Block-triangular reduction in `D^b(H)` for hereditary `H`)

Let `H` be a Hom-finite, `Ext^1`-finite hereditary abelian `k`-category (`Ext^m_H(U, V) = 0` for all `m != 0, 1` and all `U, V in H`). For every object `X in D^b(H)`, writing its canonical hereditary cohomology decomposition `X ~= direct-sum_(r in Z) N_r[r]` (`N_r = H^(-r)(X) in H`, nonzero for only finitely many `r`), the endomorphism algebra `A = End_(D^b(H))(X)` is a finite-dimensional `k`-algebra, block upper-triangular with diagonal blocks `End_H(N_r)`. Consequently, if `gldim(A) < infinity`, then `gldim(End_H(N_r)) <= gldim(A) < infinity` for every `r in Z` and
```text
det C(End_(D^b(H))(X)) = prod_(r in Z) det C(End_H(N_r)).
```

*Proof.* Because `H` is hereditary (`Ext^(>=2)_H = 0`), every object `X in D^b(H)` splits as `X ~= direct-sum_(r in Z) N_r[r]` with `N_r in H` nonzero for finitely many `r`. For any `a, b in Z`,
```text
Hom_(D^b(H))(N_a[a], N_b[b]) = Hom_(D^b(H))(N_a, N_b[b - a]) = Ext^(b - a)_H(N_a, N_b),
```
which is finite-dimensional for all `a, b` and vanishes whenever `b < a` (in fact whenever `b - a notin {0, 1}`). Hence `A = End_(D^b(H))(X)` is a finite-dimensional `k`-algebra (the `k`-algebra of matrices `(f_(ba))` with `f_(ba) in Hom(N_a[a], N_b[b])` and `f_(ba) = 0` for `b < a`). Ordering the summands `N_r[r]` by decreasing `r` (or increasing `r` for `A^op`), `A` is block upper-triangular with diagonal blocks `Hom_(D^b(H))(N_r[r], N_r[r]) = End_H(N_r)`. Applying Claim 270 Lemma 1.1 yields `gldim(End_H(N_r)) <= gldim(A) < infinity` for every `r` and `det C(A) = prod_r det C(End_H(N_r))`. `QED`

---

## 2. Piecewise Hereditary Tame, Tubular, and Genus `<= 1` Applications

### Corollary 2.1 (All-field piecewise hereditary Dynkin and Euclidean algebras)

Let `k` be an arbitrary field and `Lambda` a finite-dimensional piecewise hereditary `k`-algebra of Dynkin or Euclidean type (`D^b(mod Lambda) ~= D^b(mod H)` for a finite product `H` of representation-finite and tame hereditary `k`-algebras). Then for every `X in D^b(mod Lambda)` (in particular, every finite-dimensional `Lambda`-module `M`), `gldim(End_(D^b(Lambda))(X)) < infinity` implies `det C(End_(D^b(Lambda))(X)) = +1`.

*Proof.* Transporting `X` along the triangulated equivalence `Phi : D^b(mod Lambda) ~= D^b(mod H)` gives an algebra isomorphism `End_(D^b(Lambda))(X) ~= End_(D^b(H))(Phi(X))`. By Theorem 1, `det C(End_(D^b(H))(Phi(X))) = prod_r det C(End_H(N_r))` where every `End_H(N_r)` has finite global dimension. By Claim 270 Theorem 2.1, `det C(End_H(N_r)) = +1` for every `r`. `QED`

### Corollary 2.2 (Tubular weighted projective lines, piecewise hereditary tubular algebras, and curves of genus `<= 1`)

Let `k` be an algebraically closed field, and let `H` be either:
- `coh(X)` for a weighted projective line `X` of domestic or tubular type over `k` (Geigle–Lenzing 1987; Lenzing–Meltzer 1993), or
- `coh(E)` for a smooth projective curve `E` of genus `g <= 1` (`P^1` or an elliptic curve `E`) over `k` (Atiyah 1957).

Then for every `X in D^b(H)` with `gldim(End_(D^b(H))(X)) < infinity`, we have `det C(End_(D^b(H))(X)) = +1`. In particular, for every piecewise hereditary algebra `Lambda` of tubular type over `k` and every `X in D^b(mod Lambda)` (including every finite-dimensional `Lambda`-module `M`), `gldim(End_(D^b(Lambda))(X)) < infinity` implies `det C(End_(D^b(Lambda))(X)) = +1`.

*Proof.* Both `coh(X)` and `coh(E)` are Hom-finite, `Ext^1`-finite hereditary abelian `k`-categories (`gldim = 1`), so Theorem 1 reduces the claim to `End_H(N)` for a single object `N in H`.
- For `X` domestic or `E = P^1`, `D^b(H) ~= D^b(mod H_0)` for a tame hereditary `k`-algebra `H_0`, already covered by Corollary 2.1.
- For `X` tubular (Lenzing–Meltzer 1993) or `E` an elliptic curve (Atiyah 1957), every indecomposable object of `H` lies in a unique slope category `C_mu` (`mu in Q union {infinity}`), with `Hom_H(C_mu, C_nu) = 0` whenever `mu > nu`, and each `C_mu` is equivalent to `coh_0` (a direct sum of pairwise Hom-orthogonal standard uniserial tubes of finite rank `p >= 1`). Decomposing `N` by slope and tube makes `End_H(N)` block upper-triangular with diagonal blocks `End_(T)(N_T)` inside individual standard uniserial tubes `T`. By Claim 270 Lemma 1.1 and Theorem 2.1/3.1 (each bounded Loewy truncation of `T` is equivalent to `mod(B_L)` for a representation-finite Nakayama algebra `B_L`, and `T` is standard), every diagonal block has `det C = +1`, hence `det C(End_H(N)) = +1`. `QED`
