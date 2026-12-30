Date: 2026-11-22T08:19:01+09:00
Agent: antigravity

# All-field refutation of `O5` (`U_G union U_S`) on representation-finite gentle algebras `A_n^{gentle}` and the three-shadow union `U_G union U_{G*} union U_S`

Status: `proved/agent` (all-field proofs for `A_n^{gentle}` and all `n >= 7`, plus exact `n = 6` witness; not independently audited, not owner-checked); accompanied by finite QPA certificates over `F_2, F_3` in [`refutations_aut_o5_pnew.md`](../../../results/wide-sperner/refutations_aut_o5_pnew.md).

## 1. Main results

For each integer `n >= 1` and every field `k`, define the monomial gentle algebra
`A_n^{gentle} = k(1 <-> 2 <-> ... <-> n) / (a_i b_i, b_i a_i : 1 <= i <= n - 1)`,
where `a_i : i -> i + 1` and `b_i : i + 1 -> i`.

**Theorem 1 (Representation-finite gentle realization of `Psi(A_n)`).**
Over every field `k` and for every `n >= 1`:
1. `A_n^{gentle}` is a representation-finite gentle algebra with exactly `2^{n+1} - n - 2` indecomposable modules, every one of which is a thin brick (`dim_v B in {0, 1}` for all `v`).
2. `A_n^{gentle}` is the quotient of the preprojective algebra `Pi(A_n)` by the ideal `I = (a_i b_i, b_i a_i)`, which annihilates every brick of `Pi(A_n)`. Consequently, `tors(A_n^{gentle}) cong tors(Pi(A_n)) cong Weak(S_{n+1})` and `wide(A_n^{gentle}) cong Psi(A_n)` (the shard intersection order of `S_{n+1}`), preserving the encodings `S(W)`, `G(W)`, and `G^*(W)`.

**Theorem 2 (All-field refutation of `O5 = U_G union U_S`).**
Over every field `k`:
1. For every `n >= 7`, the `|X_0| = 2^{n+1} - n^2 - n - 2` non-uniserial bricks of `A_n^{gentle}` have `U_S`-out-degree `0` toward `wide_{n-1}(A_n^{gentle})`, while at least `2^{n-1} - n` coatoms in `wide_{n-1}(A_n^{gentle})` have `U_G`-in-degree `0` from `wide_1(A_n^{gentle})`. Hence
   `|N_{U_G union U_S}(X_0)| = |N_{U_G}(X_0)| <= (3/2) 2^n - 2 < 2^{n+1} - n^2 - n - 2 = |X_0|`,
   so `O5 = U_G union U_S` fails Hall at `p = 1` for every `n >= 7`, with asymptotic unmatched fraction at least `1/4` (empirically `~ 1/3`).
2. Already at `n = 6` (`A_6^{gentle}`, `120` indecomposables = `120` bricks), `O5 = U_G union U_S` fails at `p = 1` with maximum matching `116 / 120` and an explicit Hall obstruction `X_6 subset X_0` of size `|X_6| = 40 > 36 = |N_{O5}(X_6)|`.

Thus `O5` is refuted within the exact representation-finite campaign scope over every field `k` (even for monomial gentle string algebras). Outside the gentle family, `O5` also fails on `Psi(B_n)` for `n >= 5` (`230/237` at `n = 5`, Hall cut `70 > 63`) and `Psi(D_n)` for `n >= 6` (`498/530` at `n = 6`, Hall cut `212 > 180`).

## 2. All-field proof

### Proof of Theorem 1

`A_n^{gentle}` is manifestly a gentle (hence special biserial) algebra over any field `k`. Suppose for contradiction that `A_n^{gentle}` admitted a band (a primitive cyclic string), and let `M in {1, ..., n}` be the maximum vertex visited by the band. The only arrows incident to `M` that stay within `{1, ..., M}` are `a_{M-1} : M-1 -> M` and `b_{M-1} : M -> M-1`. Since `a_{M-1} b_{M-1} = 0` and backtracking `a_{M-1} a_{M-1}^{-1}` or `b_{M-1}^{-1} b_{M-1}` is forbidden, no string can enter `M` from `<= M - 1` and leave `M` to `<= M - 1`. Thus no band exists, and no string can repeat a vertex!

Consequently, every indecomposable `A_n^{gentle}`-module is a thin string module supported on a contiguous interval `[i, j] subset {1, ..., n}` with an arbitrary choice of arrow direction (`a_r` or `b_r`) on each of the `j - i` edges `(r, r + 1)` (`i <= r < j`). Counting over all `1 <= i <= j <= n` gives
`n + sum_{1 <= i < j <= n} 2^{j - i} = n + sum_{d=1}^{n-1} (n - d) 2^d = 2^{n+1} - n - 2`
indecomposable modules. Every thin string module has endomorphism ring `k`, so all `2^{n+1} - n - 2` indecomposables are bricks.

Now consider the preprojective algebra `Pi(A_n)` with relations `a_1 b_1 = 0`, `b_i a_i = a_{i+1} b_{i+1}`, `b_{n-1} a_{n-1} = 0`. Over every field `k`, `tors(Pi(A_n)) cong Weak(S_{n+1})` (Mizuno 2014), so `Pi(A_n)` has exactly `2^{n+1} - n - 2` bricks (corresponding to the join-irreducibles of `Weak(S_{n+1})`, i.e., Grassmannian permutations of `{0, 1, ..., n}` with a unique descent). Since `A_n^{gentle} = Pi(A_n) / (a_i b_i, b_i a_i)` is a quotient of `Pi(A_n)`, every brick of `A_n^{gentle}` is a brick of `Pi(A_n)`. Comparing cardinalities (`2^{n+1} - n - 2`), every brick of `Pi(A_n)` is annihilated by `I = (a_i b_i, b_i a_i)`. By the quotient congruence theorem for `tors` (Demonet--Iyama--Reading--Reiten--Thomas / Asai), the lattice surjection `tors(Pi(A_n)) -> tors(A_n^{gentle})` contracts precisely the bricks not annihilated by `I` — hence contracts nothing and is a lattice isomorphism `tors(A_n^{gentle}) cong Weak(S_{n+1})`. Therefore `wide(A_n^{gentle}) cong Psi(A_n)` over every field `k`, with identical `S`, `G`, and `G^*` encodings.

### Proof of Theorem 2

Work in `Weak(S_{n+1})` on `{0, 1, ..., n}` (right weak order, where `u <=_R w` iff `Inv_L(u) subset Inv_L(w)`).
- Rank-1 elements `L = wide_1` are the `2^{n+1} - n - 2` Grassmannian permutations `u = (A, B)` (`A` sorted increasing, `B = {0..n} \ A` sorted increasing, `A != {0..k-1}`), with unique descent at `d = |A| - 1` (`b = max(A) > min(B) = a`).
- Rank-`(n-1)` elements `R = wide_{n-1}` are the `2^{n+1} - n - 2` permutations `v` with a unique ascent at `a_v`, so `v = (P_{desc}, P^c_{desc})` consists of two decreasing runs, uniquely parametrized by the prefix subset `P(v) = {v(0), ..., v(a_v)} subset {0..n}` (any nonempty proper subset other than `{n-k+1..n}`).
- Under the `g`-fan (Coxeter fan of `S_{n+1}`):
  - `G(v) = { P(v) }` (the single ray corresponding to the unique ascent of `v`).
  - `G(u) = { {u(0), ..., u(j-1)} : 1 <= j <= n, j != |A| }` (the `n - 1` proper prefixes of `u = (A, B)` other than `A`).

**Claim A (`|X_0| = 2^{n+1} - n^2 - n - 2` bricks have `U_S`-degree `0`).**
Let `v = (P_{desc}, P^c_{desc}) in R`, and let `i` be any descent of `v` (`v(i) > v(i+1)`). Both `v(i)` and `v(i+1)` lie in the same decreasing run of `v`. Since that run is strictly decreasing and `v(i), v(i+1)` are adjacent in it, NO integer `c` with `v(i+1) < c < v(i)` can lie in that same run. Thus every `c in (v(i+1), v(i))` lies in the OTHER decreasing run: either all such `c` appear after `(v(i), v(i+1))` (when `i < a_v`, giving `U = empty`) or all such `c` appear before `(v(i), v(i+1))` (when `i > a_v`, giving `L_s = empty`). Therefore the canonical joinand `u = cji(v s_i, v)` satisfies `U = empty` or `L_s = empty` (corresponding to a uniserial string module of `A_n^{gentle}`). There are exactly `n + 2 C(n, 2) = n^2` such bricks. The remaining `|X_0| = 2^{n+1} - n^2 - n - 2` bricks have `deg_{U_S}(u) = 0`.

**Claim B (`2^{n-1} - n` coatoms have `U_G`-in-degree `0`).**
Let `P subset {0, ..., n}` satisfy `n in P` and `0 not in P`. We claim `P` NEVER belongs to `G(u)` for ANY `u = (A, B) in L`:
- `P` cannot be a proper prefix of `A`, because `n = max({0..n}) in P` forces `n` to be the last element of `A`, hence `P = A`, which is excluded from `G(u)`.
- `P` cannot be of the form `A union (B cap {0..y})` strictly containing `A`, because if `0 in A` then `0 in P`, while if `0 in B` then `0 = min(B)` is the first element of `B`, so `0 in B cap {0..y} subset P`, contradicting `0 not in P`.

There are `2^{n-1}` subsets `P subset {0..n}` with `n in P` and `0 not in P`. Removing the `n` subsets `{n - k + 1, ..., n}` (`1 <= k <= n`, which are not coatoms in `R`) leaves exactly `2^{n-1} - n` coatoms `v in R` with `deg_{U_G}^-(v) = 0`.

**Conclusion for `n >= 7`.**
Combining Claims A and B,
`|N_{O5}(X_0)| = |N_{U_G}(X_0)| <= |R| - (2^{n-1} - n) = (2^{n+1} - n - 2) - (2^{n-1} - n) = (3/2) 2^n - 2`.
Therefore
`|X_0| - |N_{O5}(X_0)| >= (2^{n+1} - n^2 - n - 2) - ((3/2) 2^n - 2) = 2^{n-1} - n^2 - n > 0`
for every `n >= 7` (at `n = 7`: `64 - 56 = 8 > 0`, giving `|X_0| = 198 > 190 >= |N_{O5}(X_0)|`). For `n = 6`, the exact `40 > 36` subset `X_6 subset X_0` is verified in QPA over both `F_2` and `F_3` (matching `116/120`), and since `wide(A_6^{gentle}) cong Psi(A_6)` is field-independent, the `40 > 36` obstruction holds over every field `k`.

## 3. Surviving replacement: the three-shadow union `U_G union U_{G*} union U_S`

Let `G^*(W)` be the dual encoding of `W in wide_r(A)` by the `n - r` indecomposable summands of the unique cogen-minimal `tau^{-1}`-rigid module `N` with `W = {Y : Hom(Y, N) = Hom(tau^{-1} N, Y) = 0}` (equivalently `G_{A^{op}}(DW)`). Then `G^*(V) subset G^*(U)` implies `U subset V`, defining a third canonical containment subgraph `U_{G*}`.

While every proper sub-union fails on representation-finite algebras:
- `U_G union U_S` (`O5`) fails on `A_6^{gentle}` (`116/120`, all fields),
- `U_{G*} union U_S` fails on `(A_6^{gentle})^{op} cong A_6^{gentle}` (`116/120`, all fields),
- `U_G union U_{G*}` fails on `poset_3diamond` (`20/22`), `rad2_5_nonSB` (`16/17`), `rad2_7_E7E7` (`109/119`), `double_D6_cut1` (`106/114`), and `Psi(D_4..D_8)` (`42/44` through `5270/5528`),

the full **three-shadow union `U_G union U_{G*} union U_S`** passes 100% of all tested cases across both representation-finite algebras (`A_6^{gentle}`, asymmetric `A_6`/`A_7` gentle quotients, `poset_3diamond`, `poset_0<(2,2,1)<1`, `hered_E6/E7`, `rad2_6_E6E6`, `rad2_7_E7E7`, `double_D6_cut1`, `T(E_6)`, `Pi(A_4)`) and Coxeter shard intersection orders (`Psi(A_3..A_{10})` up to `2036/2036`, `Psi(B_3..B_7)` up to `2179/2179`, `Psi(D_4..D_8)` up to `5528/5528`, `Psi(F_4)` `236/236`, `Psi(H_3)` `59/59`, and `p = 2` on `Psi(A_5, A_6, D_5, B_5)`). Whether `U_G union U_{G*} union U_S` always admits a symmetric-rank perfect matching is open.

## Canonical implications

- Refutes `O5` (`U_G union U_S` universal matching) over every field `k` within the exact representation-finite campaign scope (`A_n^{gentle}` for all `n >= 6`).
- Introduces the symmetric three-shadow union `U_G union U_{G*} union U_S` as the live replacement candidate for `O5`, alongside refutations of every proper two-shadow sub-union.
