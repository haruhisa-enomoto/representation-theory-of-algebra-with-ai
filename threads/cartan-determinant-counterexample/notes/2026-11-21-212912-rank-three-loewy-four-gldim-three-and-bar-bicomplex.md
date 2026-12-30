# Unconditional positive Cartan determinant for rank-three Loewy-four algebras of global dimension at most three, and the `J^4 = 0` bar bicomplex

Date: 2026-11-21
Author: antigravity
Status: proved/agent, unaudited

## Summary

We prove unconditionally that every split-basic finite-dimensional algebra `A` over an arbitrary field `k` with three simple modules, `J(A)^4 = 0`, and `gldim(A) <= 3` satisfies `det C(A) = +1`. This removes all genuine-peak, strong-connectivity, and dimension restrictions from Claim 34. Along the way we prove:

1. **Bipartite Loewy-four automatic grading.** Every split-basic loopless algebra with `J(A)^4 = 0` whose ordinary quiver is bipartite is automatically path-length homogeneous (hence positively graded, with `det C(A) = +1` whenever `gldim(A) < infinity`). In particular, every two-simple split-basic `J^4 = 0` algebra of finite global dimension is positively graded.
2. **Singleton opposite-peak grading at rank three.** Every three-simple split-basic loopless algebra with `J(A)^4 = 0` and `J(A)^3 = e_j J(A)^3 e_i` for `i != j` admits a positive `Z`-grading with semisimple degree-zero part (for arbitrary global dimension), and hence has `det C(A) = +1` whenever `gldim(A) < infinity`.
3. **Exact `J^4 = 0` bar bicomplex.** Every split-basic algebra `A` with `J(A)^4 = 0` is parameterized as `A_c = (mu, c, lambda, rho)` with `gr_J(A_c) = A_0 = (mu, 0, lambda, rho)` and completely unconstrained `E`-bimodule map `c: V_1 tensor_E V_1 -> V_3 = J^3`. Its normalized bar complex `(B_*(A_c), d_0 + d_1)` is an exact bicomplex (`d_0^2 = d_1^2 = d_0 d_1 + d_1 d_0 = 0`), giving a strongly convergent weight spectral sequence `E^1_{p,w} = Tor_p^{A_0}(E, E)_w => Tor_p^{A_c}(E, E)`.

---

## 1. Preliminaries

Let `A` be a split-basic finite-dimensional `k`-algebra (`A / J(A) ~= E = k^n`, `J = J(A)`). Base change to an algebraic closure `kbar` preserves split-basicness, `n`, `J^4 = 0`, `gldim(A)`, and `C(A)`, so we may assume `k = kbar` whenever invoking Igusa's no-loops theorem (Igusa 1990; Claim 2): any split-basic finite-dimensional algebra of finite global dimension has `Ext^1_A(S_i, S_i) = 0` for all `i`.

We use left modules `P_i = A e_i`, simple tops `S_i = P_i / J P_i`, Cartan entries `C_{i,j} = dim_k(e_i A e_j) = [P_j : S_i]`, and Betti matrices `B_r[i, j] = dim_k Ext^r_A(S_j, S_i)`, so that the minimal projective resolution of `S_j` has `r`-th term `Q_r(S_j) = direct-sum_i P_i^{B_r[i, j]}`.

### Lemma 1.1 (Bipartite `J^4 = 0` algebras are length-graded)

Let `B = kQ / I` be a split-basic loopless algebra with `J_Q^4 subseteq I subseteq J_Q^2`. If `Q` is bipartite (`Q_0 = U disjoint-union V` with no arrows inside `U` or inside `V`), then `I` is homogeneous for the standard path-length grading on `kQ`. Consequently, if `gldim(B) < infinity`, then `det C(B) = +1`.

*Proof.* Decompose `I = direct-sum_{i,j in Q_0} e_j I e_i`. Because `Q` is bipartite, every path between two vertices in the same part has even length, and every path between opposite parts has odd length. Thus in `J_Q^2 / J_Q^4`:
- if `i, j` lie in the same part, `e_j (J_Q^2 / J_Q^4) e_i` is concentrated in path length `2`;
- if `i, j` lie in opposite parts, `e_j (J_Q^2 / J_Q^4) e_i` is concentrated in path length `3`.

Since `e_j J_Q^4 e_i subseteq e_j I e_i` is spanned by individual paths (hence homogeneous), every block `e_j I e_i` is the sum of a homogeneous subspace of degree `2` or `3` and `e_j J_Q^4 e_i`. Hence `I` is homogeneous, so `B` is positively graded with `B_0 = E`. By Wilson's theorem (Claim 5), `gldim(B) < infinity` implies `det C(B) = +1`. `QED`

In particular, every split-basic loopless two-simple algebra with `J^4 = 0` is bipartite and therefore positively graded (recovering the `J^4 = 0` case of rank-two CDC for arbitrary finite global dimension).

### Lemma 1.2 (Self-contained no-loop from `Ext^2(S, S) = 0`)

Over any Artin algebra `A`, if a simple module `S` satisfies `Ext^2_A(S, S) = 0`, then `Ext^1_A(S, S) = 0`.

*Proof.* If `Ext^1_A(S, S) != 0`, fix a nonsplit extension `0 -> S -> M_2 -> S -> 0` (so `J M_2 = S`). Inductively construct for every `m >= 1` a module `M_m` filtered by `m` copies of `S` with `J^{m-1} M_m ~= S`. For the step `m -> m+1`, `M_m / S` is filtered by `m-1` copies of `S`, so `Ext^2_A(M_m / S, S) = 0`. Thus pullback along `iota: S ~= J^{m-1} M_m -> M_m` induces a surjection `Ext^1_A(M_m, S) -> Ext^1_A(S, S)`. Choose an extension `0 -> S -> M_{m+1} -> M_m -> 0` whose pullback along `iota` is `M_2`. The preimage `N subseteq M_{m+1}` of `J^{m-1} M_m` is isomorphic to `M_2`, hence local with unique maximal submodule `S`. Since `J^{m-1} M_{m+1} subseteq N` surjects onto `J^{m-1} M_m = N / S`, we get `J^{m-1} M_{m+1} = N` and hence `J^m M_{m+1} = J N = S != 0`. Taking `m = LL(A)` contradicts `J^m = 0`. `QED`

---

## 2. Main Theorem: `(n = 3, J^4 = 0, gldim <= 3) => det C(A) = +1`

### Theorem 2.1

Let `A` be a split-basic finite-dimensional algebra over an arbitrary field `k` with three simple modules, `J(A)^4 = 0`, and `gldim(A) <= 3`. Then `det C(A) = +1`.

*Proof.* If `J^3 = 0`, then `det C(A) = +1` by Claim 2 (Fuller–Huisgen-Zimmermann). Assume `J^3 != 0`, and define the nonempty subsets of `{1, 2, 3}`:
```text
H  = { i : J^3 e_i != 0 },
H' = { j : e_j J^3 != 0 }.
```
Passing to `kbar`, `A` has no loops (`B_1[i, i] = 0`).

**Fact 1 (`B_3` support).** For every `i in H` and every `j in H'`, we have `B_3[i, *] = 0` and `B_3[*, j] = 0`.
*Proof of Fact 1.* Since `gldim(A) <= 3`, for any `j` the minimal projective resolution of `S_j` gives an embedding `Q_3(S_j) = Omega^3(S_j) -> J Q_2(S_j) -> J^2 Q_1(S_j) -> J^3 P_j`? More simply: `Q_3(S_j) -> J Q_2(S_j)` is injective, so `J^3 Q_3(S_j) subseteq J^4 Q_2(S_j) = 0`. Thus any summand `P_i` of `Q_3(S_j)` satisfies `J^3 P_i = 0`, i.e., `i not-in H`. Hence `B_3[i, *] = 0` for all `i in H`. Applying the same argument to `A^op` (whose minimal simple Ext groups satisfy `Ext^r_{A^op}(S_i^{op}, S_j^{op}) ~= Ext^r_A(S_j, S_i)` and whose radical cube is `J^3` with `H(A^op) = H'`) yields `B_3[*, j] = 0` for all `j in H'`.

In particular, if `|H| = 3` or `|H'| = 3`, then `B_3 = 0`, so `gldim(A) <= 2` and `det C(A) = +1` by Zacharia's theorem (Claim 2). Henceforth `1 <= |H|, |H'| <= 2`.

**Fact 2 (`B_2` support on `H'`).** For every `j in H'`, `pd_A(S_j) <= 2` and `B_2[i, j] = 0` for all `i in H`.
*Proof of Fact 2.* By Fact 1, `B_3[*, j] = 0`, so `pd_A(S_j) <= 2` and `Q_2(S_j) = Omega^2(S_j) -> J Q_1(S_j)` is injective. Multiplying by `J^3` gives `J^3 Q_2(S_j) subseteq J^4 Q_1(S_j) = 0`, so every summand `P_i` of `Q_2(S_j)` has `i not-in H`.

**Case 0: Two-sided peak (`H intersect H' != empty`).**
Choose `v in H intersect H'` and put `e = 1 - e_v`. By Fact 2, `pd_A(S_v) <= 2` and `B_2[v, v] = 0`. By Lemma 1.2 (or Igusa's no-loops theorem), `B_1[v, v] = 0`. Thus the minimal projective resolution of `S_v` is
```text
0 -> Q_2(S_v) -> Q_1(S_v) -> P_v -> S_v -> 0
```
with `Q_1(S_v), Q_2(S_v) in add(A e)`.
1. In `K_0(mod A)`, `[P_v] - [Q_1(S_v)] + [Q_2(S_v)] = [S_v]`, so column operations on `C(A)` replace column `v` by the standard basis vector `e_v` without changing the remaining columns. Therefore `det C(A) = det C(e A e)`.
2. Applying the exact idempotent truncation functor `e(-): mod A -> mod(e A e)` yields `0 -> e Q_2(S_v) -> e Q_1(S_v) -> e P_v -> 0`, where `e Q_1(S_v), e Q_2(S_v)` are projective `e A e`-modules. Hence `pd_{eAe}(e P_v) <= 1`. For every `i != v`, applying `e(-)` to the minimal projective resolution of `S_i` (of length `<= 3`) resolves `e S_i = S_i^{eAe}` by modules of projective dimension `<= 1` over `e A e`, giving `gldim(e A e) <= 4 < infinity`.
3. Since `J(e A e) = e J e`, we have `J(e A e)^4 subseteq e J^4 e = 0`. As `e A e` is a two-simple split-basic algebra of finite global dimension, it is loopless (Igusa), hence bipartite, hence positively graded by Lemma 1.1. Thus `det C(A) = det C(e A e) = +1`.

Henceforth `H intersect H' = empty`. Since `H, H'` are nonempty disjoint subsets of `{1, 2, 3}`, up to passing to `A^op` (which swaps `H <-> H'` and preserves `det C`, `n = 3`, `J^4 = 0`, and `gldim <= 3`) and relabeling vertices, only two shapes remain: `(H, H') = ({1}, {2})` and `(H, H') = ({1, 2}, {3})`.

**Case 1: `H = {1}`, `H' = {2}` (so `J^3 = e_2 J^3 e_1`).**
We prove a stronger result: *every* split-basic loopless three-simple algebra `A = kQ / I` (`J_Q^4 subseteq I subseteq J_Q^2`) with `J^3 = e_2 J^3 e_1` is positively graded (without using `gldim <= 3`).

Assign positive weights to the six off-diagonal arrow spaces `e_j Q_1 e_i` (`i != j`) by
```text
wt(e_2 Q_1 e_1) = wt(e_3 Q_1 e_2) = wt(e_1 Q_1 e_3) = 1,
wt(e_3 Q_1 e_1) = wt(e_2 Q_1 e_3) = wt(e_1 Q_1 e_2) = 2,
```
so every arrow `i -> j` has weight `wt(i -> j) in {1, 2}` congruent to `j - i (mod 3)`. We verify that every block `e_j I e_i` is homogeneous for this weighting:
- For every `(i, j) != (1, 2)`: since `e_j J^3 e_i = 0`, we have `e_j J_Q^3 e_i subseteq e_j I e_i`. Every element `r in e_j I e_i` splits as `r = r_2 + r_{>=3}` with `r_2 in e_j kQ_2 e_i` and `r_{>=3} in e_j J_Q^3 e_i subseteq e_j I e_i`, whence `r_2 in e_j I e_i`. Moreover, all length-2 paths in `e_j kQ_2 e_i` have the same weight (`3` if `i = j`, `2` if `j - i = 2 mod 3`, `4` if `j - i = 1 mod 3`), and `e_j J_Q^3 e_i` is spanned by individual paths. Thus `e_j I e_i = (e_j I e_i intersect kQ_2) + e_j J_Q^3 e_i` is homogeneous.
- For `(i, j) = (1, 2)`: we have `e_2 J_Q^4 e_1 subseteq e_2 I e_1`, which is spanned by individual paths. Every path of length `2` or `3` in `e_2 (kQ_2 + kQ_3) e_1` is one of four loopless path types:
  - `1 -> 3 -> 2`: weight `2 + 2 = 4`;
  - `1 -> 2 -> 1 -> 2`: weight `1 + 2 + 1 = 4`;
  - `1 -> 2 -> 3 -> 2`: weight `1 + 1 + 2 = 4`;
  - `1 -> 3 -> 1 -> 2`: weight `2 + 1 + 1 = 4`.
  Thus `e_2 (kQ_2 + kQ_3) e_1` lies purely in weight `4`, so `e_2 I e_1 = (e_2 I e_1 intersect (kQ_2 + kQ_3)) + e_2 J_Q^4 e_1` is homogeneous.

Hence `I` is homogeneous, `A` is positively graded with `A_0 = E`, and `det C(A) = +1` whenever `gldim(A) < infinity`.

**Case 2: `H = {1, 2}`, `H' = {3}` (so `J^3 = e_3 J^3 e_1 + e_3 J^3 e_2`).**
By Fact 2, `pd_A(S_3) <= 2` and `B_2[1, 3] = B_2[2, 3] = 0`, so `Q_2(S_3) ~= P_3^m` for some `m >= 0`. Write `b_{ji} = B_1[j, i] = dim_k(e_j Q_1 e_i)`.

- **Subcase 2a (`m = 0`).** Then `pd_A(S_3) <= 1`, with `0 -> Q_1(S_3) -> P_3 -> S_3 -> 0` and `Q_1(S_3) in add(P_1 + P_2)`. Letting `e = e_1 + e_2`, column elimination gives `det C(A) = det C(e A e)`, and applying `e(-)` gives `e P_3 ~= e Q_1(S_3)` projective over `e A e`. Hence `gldim(e A e) <= gldim(A) <= 3`, `J(e A e)^4 = 0`, and `e A e` is a two-simple split-basic algebra of finite global dimension, so `det C(A) = det C(e A e) = +1` by Lemma 1.1.

- **Subcase 2b (`m >= 1`).** The minimal resolution `0 -> P_3^m --iota--> Q_1(S_3) -> J P_3 -> 0` has `iota(P_3^m) subseteq J Q_1(S_3)`. Multiplying by `J^2` gives
  ```text
  iota(J^2 P_3^m) subseteq J^3 Q_1(S_3).
  ```
  Since `H' = {3}`, we have `e_1 J^3 = 0` and `e_2 J^3 = 0`, so `e_1 (J^3 Q_1(S_3)) = 0` and `e_2 (J^3 Q_1(S_3)) = 0`. Because `iota` is injective and `m >= 1`, this forces `e_1 J^2 e_3 = 0` and `e_2 J^2 e_3 = 0`.
  In an admissible presentation `A = kQ / I` (`J_Q^4 subseteq I subseteq J_Q^2`), the standard minimal-relation identification `dim_k(e_i (I / (J_Q I + I J_Q)) e_3) = B_2[i, 3]` gives `e_i I e_3 = e_i (J_Q I + I J_Q) e_3 subseteq e_i J_Q^3 e_3` for `i in {1, 2}` (since `B_2[1, 3] = B_2[2, 3] = 0` and `I subseteq J_Q^2`). On the other hand, `e_i J^2 e_3 = 0` means `e_i J_Q^2 e_3 subseteq e_i I e_3`. Comparing path-length degree `2` in `e_i J_Q^2 e_3 subseteq e_i J_Q^3 e_3` forces `e_i kQ_2 e_3 = 0` for `i = 1, 2`. Since `Q` is loopless, the length-2 paths are `3 -> 2 -> 1` and `3 -> 1 -> 2`, giving
  ```text
  b_{12} b_{23} = 0,      b_{21} b_{13} = 0.
  ```
  Because `m >= 1`, `Q_1(S_3) != 0`, so at least one of `b_{13}, b_{23}` is positive:
  - If `b_{13} > 0` and `b_{23} > 0`, then `b_{12} = b_{21} = 0`. Hence `Q` is bipartite with parts `{1, 2}` and `{3}`, so `A` is positively graded by Lemma 1.1 and `det C(A) = +1`.
  - Otherwise, by symmetry between `1` and `2`, assume `b_{23} > 0` and `b_{13} = 0`. Then `b_{12} = 0`. Together with `b_{11} = 0`, this gives `e_1 (J / J^2) = 0`, hence `e_1 J = 0` by Nakayama's lemma. Thus row `1` of `C(A)` is `(1, 0, 0)`, so `det C(A) = det C(e A e)` for `e = e_2 + e_3`. Moreover, `Hom_A(P_1, P_j) = e_1 A e_j = 0` for `j in {2, 3}`, so `P_1` never appears in the minimal projective resolutions of `S_2` and `S_3`. Applying `e(-)` restricts those resolutions directly to projective resolutions of `S_2^{eAe}` and `S_3^{eAe}`, giving `gldim(e A e) <= gldim(A) <= 3`. Since `e A e` is two-simple with `J(e A e)^4 = 0`, Lemma 1.1 yields `det C(A) = det C(e A e) = +1`. `QED`

### Corollary 2.2 (Singleton opposite peak at rank three, arbitrary global dimension)

Every split-basic loopless three-simple algebra `A` with `J(A)^4 = 0` and `J(A)^3 = e_j J(A)^3 e_i` (`i != j`) admits a positive `Z`-grading with `A_0 = E`, and hence satisfies `det C(A) = +1` whenever `gldim(A) < infinity`.

---

## 3. The `J^4 = 0` bar bicomplex and weight spectral sequence

For any split-basic algebra `A` (any number of simples `n`, any field `k`) with `J(A)^4 = 0`, choose `E`-bimodule decompositions `J = V_1 + J^2`, `J^2 = V_2 + J^3`, `V_3 = J^3`, so `A = E + V_1 + V_2 + V_3`. Multiplication is completely specified by four `E`-bimodule maps:
- `mu: V_1 tensor_E V_1 -> V_2` (surjective),
- `c: V_1 tensor_E V_1 -> V_3`,
- `lambda: V_1 tensor_E V_2 -> V_3`,
- `rho: V_2 tensor_E V_1 -> V_3`,
all other products on `J` vanishing because `J^4 = 0`. Associativity is equivalent to the single equation
```text
rho(mu(x, y), z) = lambda(x, mu(y, z))     (x, y, z in V_1),
```
which is completely independent of `c`. Thus `A_0 = (mu, 0, lambda, rho) ~= gr_J(A)` is positively graded (with `deg V_i = i`), and `A_c = (mu, c, lambda, rho)` is an associative algebra with `C(A_c) = C(A_0)` for every `E`-bimodule map `c: V_1 tensor_E V_1 -> V_3`.

Assign internal weight `i` to `V_i` (`i = 1, 2, 3`) on the normalized bar complex `B_p(A_c) = J^{tensor_E p}` (which computes `Tor_p^{A_c}(E, E)`). The bar differential `d = sum_{r=1}^{p-1} (-1)^{r-1} m_r` decomposes as `d = d_0 + d_1`, where:
- `d_0` uses `(mu, lambda, rho)` and has bidegree `(Delta p, Delta w) = (-1, 0)` (it is the bar differential of `A_0 = gr_J(A)`);
- `d_1` uses `c` and has bidegree `(Delta p, Delta w) = (-1, +1)`.

Separating `d^2 = 0` by weight shift `Delta w in {0, 1, 2}` gives
```text
d_0^2 = 0,       d_0 d_1 + d_1 d_0 = 0,       d_1^2 = 0,
```
so `(B_*(A_c), d_0, d_1)` is an exact bicomplex. Since `p <= w <= 3p` on `B_p(A_c)`, the decreasing weight filtration `F^w B = direct-sum_{w' >= w} B_{*, w'}` is finite in each homological degree `p` and induces a strongly convergent spectral sequence
```text
E^1_{p, w} = Tor_p^{A_0}(E, E)_w  ==>  Tor_p^{A_c}(E, E),
d^r : E^r_{p, w} -> E^r_{p-1, w+r}     (r >= 1).
```
For a `J^4 = 0` counterexample (`det C(A_c) = -1`, `gldim(A_c) = g < infinity`), `A_0 = gr_J(A_c)` is positively graded with `det C(A_0) = -1` and therefore has `gldim(A_0) = infinity`; consequently, the spectral sequence must kill all `Tor_p^{A_0}(E, E)_w` for `p > g` via differentials strictly increasing weight `w`.
