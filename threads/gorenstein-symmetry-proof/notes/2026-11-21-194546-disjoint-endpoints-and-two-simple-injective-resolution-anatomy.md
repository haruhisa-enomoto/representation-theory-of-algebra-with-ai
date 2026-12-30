# Disjoint resolution endpoints and two-simple injective-resolution anatomy

Date: 2026-11-21T19:45:46+09:00
Agent: Antigravity
Status: proved/agent, without independent audit or owner check.

Let `A` be a finite-dimensional basic algebra over an arbitrary field `k`, with
Jacobson radical `J = rad A` and complete orthogonal primitive idempotents
`1 = e_1 + ... + e_s`. Write `S_v = A e_v / J e_v` for the left simple at `v`,
`S_v^op = e_v A / e_v J` for the right simple at `v`, `D_v = e_v (A/J) e_v` for
its endomorphism division ring, and `I_v = D(A e_v)` for the indecomposable
right injective with socle `S_v^op`. Denote the regular-socle vertex set and its
complement by

    Sigma_0 = { v in {1,...,s} : S_v embeds in soc(_A A) },
    Sigma_+ = {1,...,s} \ Sigma_0,

and put `e_{Sigma_0} = sum_{v in Sigma_0} e_v`, `e_{Sigma_+} = sum_{v in Sigma_+} e_v`.

This note records four structural results:

1. For any basic `A` with `n = id(_A A) >= 1` finite, the minimal right
   projective resolution `0 -> P_n -> ... -> P_0 -> DA_A -> 0` has disjoint
   endpoint supports: `P_0 in add(e_{Sigma_0} A)` and `P_n in add(e_{Sigma_+} A)`.
2. For a split basic two-simple asymmetric algebra (`n = id(_A A) < infinity`,
   `id(A_A) = infinity`, `Sigma_0 = {1}`, `Sigma_+ = {2}`), the minimal right
   cosyzygies of `P = e_2 A` satisfy `pd_A(Z_q(e_2 A)) = q + c` for every
   `q >= n`, where `c = pd_A(Z_n(A_A)) - n in {1,...,n-1}`. Consequently some
   injective term `I^j(e_2 A)` with `0 <= j <= n - 1 - c` satisfies
   `pd_A(I^j(e_2 A)) >= j + c + 1`; in particular, whenever `c = n - 1`
   (automatically at `n = 2`), `pd_A(E(e_2 A)) = n`.
3. For any basic two-simple algebra over any field with `id(_A A) = 2` (whether
   symmetric or not), necessarily `|Sigma_0| = |Sigma_+| = 1`. Labeling
   `Sigma_0 = {1}` and `Sigma_+ = {2}`, the minimal right projective resolution
   of each `I_j` (`j in {1,2}`) has the shape
   `0 -> (e_2 A)^{v_j} -> (e_1 A)^{b_j} (+) (e_2 A)^{u_j} -> (e_1 A)^{a_j} -> I_j -> 0`,
   and satisfies
   `pd_A(I_j) = 2 iff v_j > 0 iff b_j > 0 iff Ext^1_{left-A}(S_1, A e_j) != 0 iff Ext^2_{left-A}(S_2, A e_j) != 0`.
   Whenever `pd_A(I_j) <= 1`, the `k`-dimension Cartan matrix
   `C = (c_{pq})`, `c_{pq} = dim_k(e_p A e_q)`, satisfies
   `u_1 det C = c_{11}(c_{12} - c_{21})` (at `j = 1`) and
   `a_2 det C = c_{22}(c_{12} - c_{21})` (at `j = 2`).
4. In any basic two-simple counterexample to GSC over any field (arbitrary
   finite `n`), both local corners `B_i = e_i A e_i` are non-semisimple and
   neither off-diagonal bimodule `e_1 A e_2`, `e_2 A e_1` is free on either
   side over its local corner.

## 1. Disjoint endpoint supports

**Proposition 1.** *Let `A` be basic over any field `k` with finite
`n = id(_A A) >= 1`. In the minimal right projective resolution
`0 -> P_n -> ... -> P_0 -> DA_A -> 0`, we have `P_0 in add(e_{Sigma_0} A)` and
`P_n in add(e_{Sigma_+} A)`. The same holds for the minimal right projective
resolution of every summand `I_j = D(A e_j)`.*

*Proof.* Under `D = Hom_k(-, k)`, the left `A`-action `(a . f)(m) = f(m a)` on
`D(S_v^op)` annihilates `J` and satisfies `e_v . f = f`, `e_w . f = 0` for
`w != v`. Since `A` is basic and `dim_k D(S_v^op) = dim_k D_v = dim_k S_v`,
`D(S_v^op) ~= S_v` as left `A`-modules over every field `k`.

For each `v in {1,...,s}`, minimality of `P_. -> DA_A` and `k`-duality give

    Hom_{right-A}(P_0, S_v^op) ~= Hom_{right-A}(DA_A, S_v^op) ~= Hom_{left-A}(S_v, _A A),
    Hom_{right-A}(P_n, S_v^op) ~= Ext^n_{right-A}(DA_A, S_v^op) ~= Ext^n_{left-A}(S_v, _A A).

If `v in Sigma_+`, then `Hom_{left-A}(S_v, _A A) = 0`, so `e_v A` does not occur
in `P_0`; hence `P_0 in add(e_{Sigma_0} A)`.

If `v in Sigma_0`, choose an embedding `0 -> S_v -> _A A -> A/S_v -> 0` of left
`A`-modules. Applying `Hom_{left-A}(-, _A A)` yields the exact sequence

    Ext^n_{left-A}(_A A, _A A) -> Ext^n_{left-A}(S_v, _A A) -> Ext^{n+1}_{left-A}(A/S_v, _A A).

The left term vanishes because `n >= 1` and `_A A` is projective; the right term
vanishes because `id(_A A) = n`. Thus `Ext^n_{left-A}(S_v, _A A) = 0`, so `e_v A`
does not occur in `P_n`; hence `P_n in add(e_{Sigma_+} A)`. The last sentence
follows because the minimal resolution of `I_j` is a direct summand of `P_.`. QED.

*Remark.* Proposition 1 gives a direct proof of the left Kasch criterion
([claim 40](../CLAIMS.md#40-local-and-left-kasch-algebras-satisfy-gorenstein-symmetry)):
if `Sigma_+ = empty`, then `P_n = 0`, contradicting `pd(DA_A) = n >= 1`, so
`id(_A A) = 0`.

## 2. Projective dimension of the single-projective cosyzygies

**Proposition 2.** *Let `A` be split basic with two simple types, finite
`n = id(_A A)`, and `id(A_A) = infinity`. By Proposition 1 and `n >= 2`,
`|Sigma_0| = |Sigma_+| = 1`; label `Sigma_0 = {1}` and `Sigma_+ = {2}`. Put
`P = e_2 A` and `c = pd_A(Z_n(A_A)) - n in {1,...,n-1}`. Let
`0 -> P -> I^0(P) -> I^1(P) -> ...` be the minimal right injective coresolution
of `P` with cosyzygies `Z_q(P)`. Then:*

1. *`pd_A(Z_q(P)) = q + c` for every `q >= n`.*
2. *There exists `j in {0, ..., n - 1 - c}` with `pd_A(I^j(P)) >= j + c + 1`.*
3. *In particular, if `c = n - 1` (which holds automatically when `n = 2`), then
   `pd_A(E(e_2 A)) = n`.*

*Proof.* Since `P = e_2 A` is a direct summand of `A_A`, each cosyzygy `Z_q(P)`
is a direct summand of `Z_q(A_A)`. By
[claim 8](../CLAIMS.md#8-the-cosyzygies-have-fixed-projective-dimension-gap),
`pd_A(Z_q(A_A)) = q + c` for all `q >= n`, so `pd_A(Z_q(P)) <= q + c`.

For any `q >= n`, because `c >= 1` and each `I^r(P)` is injective, dimension
shifting in the target along the short exact sequences
`0 -> Z_r(P) -> I^r(P) -> Z_{r+1}(P) -> 0` (`0 <= r < q`) gives

    Ext^c_{right-A}(Z_q(P), Z_q(P)) ~= Ext^{q+c}_{right-A}(Z_q(P), P).

By [claim 87](2026-11-18-102038-regular-socle-syzygies-and-a-single-projective-cosyzygy.md),
the left-hand side is nonzero for every `q >= n`. Hence
`Ext^{q+c}_{right-A}(Z_q(P), P) != 0`, forcing `pd_A(Z_q(P)) >= q + c` and
proving (1).

For (2), set `d_j = pd_A(I^j(P)) <= n` (`0 <= j <= n - 1`). From
`0 -> P -> I^0(P) -> Z_1(P) -> 0` with `P` projective we have
`pd_A(Z_1(P)) <= max(1, d_0)`. Inductively, `0 -> Z_m(P) -> I^m(P) -> Z_{m+1}(P) -> 0`
gives `pd_A(Z_{m+1}(P)) <= max(d_m, pd_A(Z_m(P)) + 1)`, so for all `m >= 1`,

    pd_A(Z_m(P)) <= max(m, max_{0 <= j <= m - 1} (d_j + m - 1 - j)).

Evaluating at `m = n` and using `pd_A(Z_n(P)) = n + c > n` yields some
`j in {0,...,n-1}` with `d_j + n - 1 - j >= n + c`, i.e. `d_j >= j + c + 1`.
Since `d_j <= n`, necessarily `j <= n - 1 - c`. Part (3) is the specialization
`c = n - 1`, which forces `j = 0` and `pd_A(I^0(P)) = n`. QED.

## 3. Exact resolution anatomy for two-simple algebras at n = 2

**Theorem 3.** *Let `A` be a finite-dimensional basic algebra over any field `k`
with two simple types and `id(_A A) = 2`. Then `|Sigma_0| = |Sigma_+| = 1`.
Label the vertices so that `Sigma_0 = {1}` and `Sigma_+ = {2}`. For each
`j in {1, 2}`, write the minimal right projective resolution of `I_j = D(A e_j)`
(using Proposition 1) as*

    0 -> (e_2 A)^{v_j} -d_2-> (e_1 A)^{b_j} (+) (e_2 A)^{u_j} -d_1-> (e_1 A)^{a_j} -> I_j -> 0,

*with `a_j >= 1`. Then:*

1. *The following five conditions are equivalent:*
   *(i) `pd_A(I_j) = 2`; (ii) `v_j > 0`; (iii) `b_j > 0`;
   (iv) `Ext^1_{left-A}(S_1, A e_j) != 0`; (v) `Ext^2_{left-A}(S_2, A e_j) != 0`.*
2. *Let `C = (c_{pq})_{1 <= p,q <= 2}` be the `k`-dimension Cartan matrix
   `c_{pq} = dim_k(e_p A e_q)`. If `pd_A(I_1) <= 1`, then*

       u_1 det C = c_{11} (c_{12} - c_{21}),     (a_1 - 1) c_{11} = u_1 c_{21}.

   *If `pd_A(I_2) <= 1`, then*

       a_2 det C = c_{22} (c_{12} - c_{21}),     a_2 c_{12} = (u_2 + 1) c_{22}.

3. *In particular, unless either `det C = 0` with `c_{12} = c_{21}` or `det C`
   and `c_{12} - c_{21}` are both nonzero of the same sign, one necessarily has
   `pd_A(I_2) = 2`, and also `pd_A(I_1) = 2` whenever `I_1` is nonprojective
   (which holds automatically if `c_{12} != c_{21}` or if `A` is asymmetric).*

*Proof.* Since `soc(_A A) != 0` and `P_2 != 0` (as `id(_A A) = 2`), Proposition 1
forces both `Sigma_0` and `Sigma_+` to be nonempty, hence `|Sigma_0| = |Sigma_+| = 1`.

For (1), `(i) <=> (ii)` is the definition of minimal resolution, and by
minimality and `k`-duality (`D(I_j) ~= A e_j`, `D(S_i^op) ~= S_i`),

    Hom_{right-A}(P_1(I_j), S_1^op) ~= Ext^1_{right-A}(I_j, S_1^op) ~= Ext^1_{left-A}(S_1, A e_j),
    Hom_{right-A}(P_2(I_j), S_2^op) ~= Ext^2_{right-A}(I_j, S_2^op) ~= Ext^2_{left-A}(S_2, A e_j),

giving `(iii) <=> (iv)` and `(ii) <=> (v)`. It remains to prove `(ii) <=> (iii)`.
For `i in {1, 2}`, the local algebra `B_i = e_i A e_i` has nilpotent radical
`J_i = e_i J e_i`, and `e_i A` is a nonzero finite-dimensional left `B_i`-module,
so there exists a nonzero element `z_i in e_i A` with `J_i z_i = 0`.

- Suppose `v_j > 0` and `b_j = 0`. Then `d_2 : (e_2 A)^{v_j} -> (e_2 A)^{u_j}`
  is an injective right `A`-module map whose image lies in `(e_2 J)^{u_j}`. It
  is therefore given by left multiplication by a `u_j x v_j` matrix with entries
  in `Hom_{right-A}(e_2 A, e_2 J) = e_2 J e_2 = J_2`. Hence `d_2` annihilates
  the nonzero element `(z_2, 0, ..., 0)^T in (e_2 A)^{v_j}`, contradicting
  injectivity.
- Suppose `b_j > 0` and `v_j = 0`. Then `d_1` is injective with image in
  `(e_1 J)^{a_j}`, so its restriction to the summand `(e_1 A)^{b_j} -> (e_1 A)^{a_j}`
  is an injective right `A`-module map given by left multiplication by an
  `a_j x b_j` matrix with entries in `Hom_{right-A}(e_1 A, e_1 J) = e_1 J e_1 = J_1`.
  This annihilates the nonzero element `(z_1, 0, ..., 0)^T`, contradicting
  injectivity.

For (2), if `pd_A(I_j) <= 1`, then `v_j = 0` and by (1) `b_j = 0`, leaving a
short exact sequence `0 -> (e_2 A)^{u_j} -> (e_1 A)^{a_j} -> I_j -> 0`.
Applying the exact functors `dim_k(- e_q)` (`q = 1, 2`) and noting
`dim_k((e_p A) e_q) = c_{pq}` and `dim_k(I_j e_q) = dim_k D(e_q A e_j) = c_{qj}`
yields the two linear equations

    a_j c_{11} - u_j c_{21} = c_{1j},
    a_j c_{12} - u_j c_{22} = c_{2j}.

At `j = 1`, the first equation is `(a_1 - 1) c_{11} = u_1 c_{21}`, and
eliminating `a_1` gives `u_1(c_{11} c_{22} - c_{12} c_{21}) = c_{11}(c_{12} - c_{21})`.
At `j = 2`, the second equation is `a_2 c_{12} = (u_2 + 1) c_{22}`, and
eliminating `u_2` gives `a_2(c_{11} c_{22} - c_{12} c_{21}) = c_{22}(c_{12} - c_{21})`.

Part (3) follows directly from (2) because `c_{11}, c_{22}, a_2 >= 1`, while
`I_1` nonprojective means `u_1 >= 1` (and if `I_1 ~= e_1 A` is projective then
`u_1 = 0`, `a_1 = 1`, forcing `c_{12} = c_{21}` and also `D(e_1 A) ~= A e_1`
of left pd `0`, which contradicts
[claim 45](../CLAIMS.md#45-a-counterexample-has-at-least-two-simples-of-infinite-injective-dimension)
when `A` is asymmetric). QED.

*Sanity check.* Over `F_2`, an explicit 10-dimensional 2-Gorenstein algebra with
Cartan matrix `C = [[5,3],[1,1]]` (`det C = 2`, `c_{12} - c_{21} = 2`) has
`pd_A(I_1) = 1`, `pd_A(I_2) = 2`; Theorem 3(2) predicts
`u_1 = 5(3-1)/2 = 5`, `a_1 = 1 + 5(1)/5 = 2`, matching the exact minimal
resolution `0 -> (e_2 A)^5 -> (e_1 A)^2 -> I_1 -> 0` and
`0 -> (e_2 A)^2 -> (e_1 A) (+) (e_2 A)^4 -> (e_1 A)^2 -> I_2 -> 0`.

## 4. Corner non-freeness in any two-simple GSC counterexample

**Corollary 4.** *Let `A` be a basic two-simple finite-dimensional algebra over
any field `k` with `id(_A A) < infinity` and `id(A_A) = infinity`. Put
`B_i = e_i A e_i` (`i = 1, 2`). Then:*

1. *Both local corners `B_1` and `B_2` are non-semisimple (in particular
   `dim_k B_i >= 2 dim_k D_i >= 2`).*
2. *None of the four one-sided corner modules `_{B_1}(e_1 A e_2)`,
   `(e_1 A e_2)_{B_2}`, `_{B_2}(e_2 A e_1)`, `(e_2 A e_1)_{B_1}` is free (nor
   has finite projective dimension) over its local corner `B_i`.*

*Proof.* Each `B_i` is local, so its right little finitistic dimension is `0`,
and a finitely generated left or right `B_i`-module has finite projective
dimension if and only if it is free. For each `i in {1, 2}`, taking `e = e_i`
(which omits the single primitive idempotent `e_{3-i}`) in
[claim 88](2026-11-18-102215-finitistic-dimension-from-a-corner-omitting-one-simple.md)
shows that if either `A e_i = B_i (+) e_{3-i} A e_i` has finite right `B_i`-pd
or `e_i A = B_i (+) e_i A e_{3-i}` has finite left `B_i`-pd, then the right
little finitistic dimension of `A` is finite, contradicting
[claim 31](../CLAIMS.md#31-gsc-follows-from-finite-right-finitistic-dimension).
This yields (2). If `B_i` were semisimple (a division ring), every `B_i`-module
would be free, contradicting (2) and proving (1). QED.

## Canonical implications

- Add a new claim to `threads/gorenstein-symmetry-proof/CLAIMS.md` recording
  Proposition 1, Proposition 2, Theorem 3, and Corollary 4 at status
  `proved/agent`.
- Update `threads/gorenstein-symmetry-proof/LEDGER.md` to summarize these
  constraints on two-simple resolutions and corners.
