# Cohomological confinement, noncommutative surfaces and stabilized heart ends

Date: 2026-11-18T21:39:16+09:00
Agent: Antigravity (session antigravity-4b822a5f)
Status: proved/agent; not independently audited and not owner-checked. Asai's conjecture remains open.

This note addresses the open questions raised in the [heart-first and two rigid ends note](2026-11-18-205317-heart-first-search-for-a-counterexample-and-the-two-rigid-ends-problem.md) and records a general dichotomy for the radical and socle series of an infinite-length object in a bicompact heart, together with a Kronecker example showing that an infinite common orthogonal of a cross-orthogonal pair need not admit any finite-dimensional submodule or quotient witness.

## 1. Uniform cohomological confinement and connected autoequivalences

Let D be a triangulated category equipped with two bounded t-structures `(D_1^{<=0}, D_1^{>=0})` and `(D_2^{<=0}, D_2^{>=0})` with hearts `H_1, H_2`. Assume they have bounded gap `d >= 0` in the sense that

    D_1^{<=0} subset D_2^{<=d},    D_2^{<=0} subset D_1^{<=d},
    D_1^{>=0} subset D_2^{>=-d},   D_2^{>=0} subset D_1^{>=-d}.

(This holds automatically whenever `D = D^b(mod B)` for a finite-dimensional algebra B and `H_1, H_2` have compact generators or finitely many simples generating D.)

**Lemma 1 (Uniform cohomological confinement).** Let `Phi : D -> D` be an autoequivalence such that `Phi` is left t-exact for `H_1` (`Phi(D_1^{>=0}) subset D_1^{>=0}`) and `Phi^{-1}` is left t-exact for `H_2` (`Phi^{-1}(D_2^{>=0}) subset D_2^{>=0}`).

1. For every `X in H_1` and every `n >= 0`, `Phi^n(X) in D_1^{[0, 2d]}` and `Phi^{-n}(X) in D_1^{[-2d, 0]}`.
2. If `D_2^{<=0} subset D_1^{<=0}` and `D_1^{>=0} subset D_2^{>=0}` (for example when `H_2 = F_0[1] * T_0` is the HRS tilt of `H_1` at a torsion pair `(T_0, F_0)`), then `Phi(H_1 intersect H_2) subset H_1 intersect H_2`.

Proof. Because `Phi` is an autoequivalence, `Y in D_2^{<=0}` iff `Hom_D(Y, Z) = 0` for all `Z in D_2^{>=1}`. For `Y in D_2^{<=0}` and `Z in D_2^{>=1}`, `Phi^{-1}(Z) in D_2^{>=1}` by left t-exactness of `Phi^{-1}` for `H_2`, so `Hom_D(Phi Y, Z) = Hom_D(Y, Phi^{-1} Z) = 0`. Thus `Phi(D_2^{<=0}) subset D_2^{<=0}`. Symmetrically, left t-exactness of `Phi` for `H_1` is equivalent to `Phi^{-1}(D_1^{<=0}) subset D_1^{<=0}`.

For `X in H_1` and `n >= 0`, `X in D_1^{>=0}` gives `Phi^n(X) in D_1^{>=0}`, while `X in D_1^{<=0} subset D_2^{<=d}` gives `Phi^n(X) in D_2^{<=d} subset D_1^{<=2d}`. Likewise `X in D_1^{<=0}` gives `Phi^{-n}(X) in D_1^{<=0}`, while `X in D_1^{>=0} subset D_2^{>=-d}` gives `Phi^{-n}(X) in D_2^{>=-d} subset D_1^{>=-2d}`. This proves (1). Under the hypotheses of (2), `D_1^{>=0} intersect D_2^{<=0}` is contained in both `D_1^{>=0} intersect D_1^{<=0} = H_1` and `D_2^{>=0} intersect D_2^{<=0} = H_2`, so it equals `H_1 intersect H_2` and is preserved by `Phi`. ∎

**Proposition 2 (Virtually connected autoequivalences fix simple modules).** Let B be a finite-dimensional algebra over an algebraically closed field k, and let `Aut^0(D^b(mod B))` be the identity component of the algebraic group of standard/derived autoequivalences of `D^b(mod B)`.

1. `Aut^0(D^b(mod B))` is isomorphic to `Out^0(B) = Aut^0_alg(B) / Inn(B)`, which is a linear algebraic group and therefore contains no elliptic curves or nontrivial abelian varieties.
2. Every `Phi` with `Phi^m in Aut^0(D^b(mod B))` for some `m >= 1` satisfies `Phi^m(S) ~= S` for every simple B-module S. In particular, if `L` is an invertible B-bimodule whose derived tensor functor has a positive power in `Aut^0(D^b(mod B))`, then `A = [[B, 0], [B + L, B]]` always admits a nonzero finite-dimensional common orthogonal for `(i_0 X, i_inf X)` as in Section 4 of the [two rigid ends note](2026-11-18-205317-heart-first-search-for-a-counterexample-and-the-two-rigid-ends-problem.md#4-twisted-kronecker-algebras-over-a-base-never-work).

Proof. By Rouquier (*Automorphismes, graduations et catégories triangulées*, J. Inst. Math. Jussieu 10 (2011), Theorem 4.2 and Corollary 4.5; compare Huisgen-Zimmermann and Saorín, Trans. Amer. Math. Soc. 353 (2001), Theorem 15), `Aut^0(D^b(mod B)) = Out^0(B)`. Since `Aut_alg(B)` is a closed subgroup of `GL(B)`, it is a linear algebraic group, and its quotient by the closed normal subgroup `Inn(B)` is again a linear algebraic group (Borel, *Linear Algebraic Groups*, Theorem 6.8), hence affine; every morphism from a connected projective group variety to an affine variety is constant, proving (1).

For (2), every `alpha in Aut^0_alg(B)` preserves `rad B` and induces an algebra automorphism in the identity component of `Aut_alg(B / rad B)`. Since `k` is algebraically closed, `B / rad B` is a finite product of full matrix algebras `Mat_{d_i}(k)`. A connected algebraic group acts trivially on the finite set of minimal central idempotents, and every k-algebra automorphism of `Mat_{d_i}(k)` is inner, so twisting by `alpha` fixes the isomorphism class of every simple B-module S. Applying this to `Phi^m` gives `Phi^m(S) ~= S`. For an invertible bimodule `L` with `S tensor_B L^{tensor m} ~= S`, setting `X_0 = sum_{j=0}^{m-1} S tensor_B L^{tensor j}` gives `X_0 tensor_B L ~= X_0`, and the Section 4 lemma of the two rigid ends note produces the finite common orthogonal. ∎

Thus a fibration twist whose specialization to finite fields has finite order while having infinite order over k cannot come from `Aut^0(D^b(mod B))`; any viable twist must be a discrete class in `Aut(D^b(mod B)) / Aut^0(D^b(mod B))` whose restriction to an invariant subcategory acquires finite order on finite-field fibres.

## 2. Exclusion of line-bundle twists on elliptic noncommutative quadrics and blown-up planes

Section 5 of the [two rigid ends note](2026-11-18-205317-heart-first-search-for-a-counterexample-and-the-two-rigid-ends-problem.md#no-commutative-surface-base-works) proved that no nontrivial line-bundle twist works on a commutative surface with `chi(O_X) = 1`, and singled out elliptic noncommutative quadrics and elliptic noncommutative surfaces of Picard rank at least two as the first open cases. In noncommutative projective geometry one cannot multiply an arbitrary global section `O_X -> M` onto a right module `F` of higher rank because right multiplication by a non-normal element is not right-linear. The argument below avoids non-normal section multiplication by combining Euler-form asymptotics with Goldie domain embeddings and Van den Bergh's blow-down functor.

**Proposition 3 (Elliptic and general noncommutative quadrics).** Let `A_qgr = qgr Q` be any smooth noncommutative quadric over an algebraically closed field k in the sense of Van den Bergh (*Noncommutative quadrics*, Mem. Amer. Math. Soc. 213 (2011), No. 1001), with standard full strong exceptional collection `O(0,0), O(1,0), O(0,1), O(1,1)`. Let `Phi` be an exact autoequivalence of `A_qgr` acting on `K_0(A_qgr)` as the bidegree shift `(a, b) in Z^2` (that is, `chi(O(i,j), Phi^n O(i',j')) = (i' + n a - i + 1)(j' + n b - j + 1)` and, when `a > 0` and `b > 0`, shifting the diagonal ample grading `(1,1)` properly upward so that `Hom_{A_qgr}(O(-i,-i), Phi^{-n} O(u,u)) = 0` for `n >> 0`). Let `T` and `T'` be tilting complexes in `D^b(A_qgr)`, each having an indecomposable summand (`E = F[s]`, `E' = F'[s']`) that is a shift of a torsion-free object `F, F' in A_qgr` of positive rank `r, r' > 0`. If `Phi` is left t-exact for the heart of `T` and `Phi^{-1}` is left t-exact for the heart of `T'`, then `(a, b) = (0, 0)`.

Proof. As in Section 5 of the two rigid ends note, left t-exactness of `Phi` for `T` implies `Phi^{-n}(T) in D_T^{<=0}` for all `n >= 0`, so `Ext^m_{A_qgr}(F, Phi^{-n} F) = Hom_{D^b}(E, Phi^{-n} E [m]) = 0` for all `m > 0` and `n >= 0`. Since `F` and `Phi^{-n} F` lie in the heart `A_qgr` of global dimension two, `Hom_{D^b}(E, Phi^{-n} E [m]) = 0` for `m < 0` as well, giving

    chi(F, Phi^{-n} F) = dim_k Hom_{A_qgr}(F, Phi^{-n} F) >= 0    for all n >= 0.

Symmetrically, `T'` gives `chi(F', Phi^n F') = dim_k Hom_{A_qgr}(F', Phi^n F') >= 0` for all `n >= 0`.

On `K_0(A_qgr) ~= Z^4`, the basis `O(0,0), O(1,0), O(0,1), O(1,1)` has the same Euler bilinear form and bidegree-shift action as `P^1 x P^1`, where `chi(O(i,j), O(i',j')) = (i' - i + 1)(j' - j + 1)`. Writing any class of rank `r` in the basis `[O] = [O(0,0)]`, `e_1 = [O(1,0)] - [O]`, `e_2 = [O(0,1)] - [O]`, `[pt] = [O(1,1)] - [O(1,0)] - [O(0,1)] + [O]` as `[G] = r [O] + d_1 e_1 + d_2 e_2 + c [pt]`, the shift `(m_1, m_2)` sends `[G]` to `[G] + r m_1 e_1 + r m_2 e_2 + (r m_1 m_2 + d_1 m_2 + d_2 m_1) [pt]`. Using `chi([O], [pt]) = chi([pt], [O]) = 1`, `chi(e_i, [pt]) = chi([pt], e_i) = 0`, `chi([pt], [pt]) = 0`, `chi([O], e_i) = 1`, `chi(e_i, [O]) = -1`, and `chi(e_1, e_2) = chi(e_2, e_1) = -1` (`chi(e_i, e_i) = 0`), all `d_1, d_2, c` cross-terms in `chi(G, G(m_1, m_2)) - chi(G, G)` cancel identically (`d_1 r m_2 chi(e_1, e_2) + r d_1 m_2 chi([O], [pt]) = -r d_1 m_2 + r d_1 m_2 = 0`, and similarly for `d_2` and `c`), leaving `chi(G, G(m_1, m_2)) = r^2 (m_1 m_2 + m_1 + m_2) + chi(G, G)`. Evaluating at `(m_1, m_2) = (-n a, -n b)` and `(+n a, +n b)` gives the exact identities

    chi(F, Phi^{-n} F)  = r^2 a b n^2 - r^2 (a + b) n + chi(F, F),
    chi(F', Phi^n F')   = (r')^2 a b n^2 + (r')^2 (a + b) n + chi(F', F').

1. If `a b < 0` (including `(a, b) = (1, -1)`), then `chi(F, Phi^{-n} F) -> -infinity` as `n -> +infinity`, contradicting `chi(F, Phi^{-n} F) >= 0`.
2. If `a b = 0`, then nonnegativity of both linear polynomials for all `n >= 0` forces `-(a + b) >= 0` and `+(a + b) >= 0`, hence `a + b = 0` and `(a, b) = (0, 0)`.
3. Suppose `a b > 0`. Replacing `(T, T', Phi)` by `(T', T, Phi^{-1})` if necessary, assume `a > 0` and `b > 0`. The diagonal algebra `R = sum_{k >= 0} Hom_{A_qgr}(O(0,0), O(k,k))` is a Noetherian N-graded domain with `qgr R ~= A_qgr` (Van den Bergh, Mem. Amer. Math. Soc. 213 (2011), Sections 3-4). Under this equivalence, a finitely generated torsion-free graded right R-module `M` representing `F` is generated in finitely many degrees, giving an epimorphism `sum_j O(-i_j, -i_j) ->> F`, and embeds into `(Frac R)^r` by Goldie's theorem; clearing a common right Ore denominator of generators of `M` embeds `F` into a finite sum `sum_t O(u_t, u_t)`. Applying `Hom_{A_qgr}(-, -)` gives an injection

       Hom_{A_qgr}(F, Phi^{-n} F) -> sum_{j, t} Hom_{A_qgr}(O(-i_j, -i_j), Phi^{-n} O(u_t, u_t)).

   Since `a > 0` and `b > 0`, the right-hand side vanishes for all `n >> 0` (in the Z^2-algebra realization `Q_{(i_j + u_t - n a, i_j + u_t - n b)} = 0` as soon as `n a > i_j + u_t`). Thus `Hom_{A_qgr}(F, Phi^{-n} F) = 0` for `n >> 0`, contradicting `chi(F, Phi^{-n} F) = r^2 a b n^2 + O(n) -> +infinity`. ∎

**Proposition 4 (Blown-up noncommutative projective planes through Picard rank ten).** Let `X = Bl_{p_1, ..., p_m}(P^2_sigma)` be Van den Bergh's blow-up of a noncommutative projective plane `P^2_sigma` at `0 <= m <= 9` points on its commutative elliptic divisor `E` (*Blowing up of non-commutative smooth surfaces*, Mem. Amer. Math. Soc. 154 (2001), No. 734), with abelian category `A_qgr = qgr X` of global dimension two, blow-down functor `pi_* : qgr X -> qgr P^2_sigma`, Neron-Severi lattice `NS(X) = Z H + Z E_1 + ... + Z E_m` (`H^2 = 1`, `E_i^2 = -1`, `K_X = -3 H + E_1 + ... + E_m`), and invertible bimodule twist `Phi = - tensor_X L` for a divisor class `[L] = a_0 H - sum_{i=1}^m b_i E_i` (`Phi` determined up to isomorphism by `[L]` in the discrete Picard group generated by `H, E_1, ..., E_m`, or more generally any invertible bimodule `L` on `X` satisfying `[L] in NS(X)` with `[L] = 0 ==> L ~= O_X`). Let `T` and `T'` be tilting complexes in `D^b(qgr X)` having indecomposable summands `E = F[s]`, `E' = F'[s']` with `F, F' in qgr X` torsion-free of ranks `r, r' > 0`. If `Phi` is left t-exact for `T` and `Phi^{-1}` is left t-exact for `T'`, then `L ~= O_X`.

Proof. Exactly as in Proposition 3, vanishing of positive `Ext` on `A_qgr` gives

    dim_k Hom_X(F, F tensor L^{-n}) = chi(F, F tensor L^{-n}) = (r^2 / 2)(n^2 L^2 + n L . K_X) + chi(F, F) >= 0,
    dim_k Hom_X(F', F' tensor L^n)  = chi(F', F' tensor L^n)  = ((r')^2 / 2)(n^2 L^2 - n L . K_X) + chi(F', F') >= 0

for all `n >= 0`. Hence `L^2 >= 0`, and if `L^2 = 0` then `L . K_X = 0`.

Suppose first that `L^2 = a_0^2 - sum_{i=1}^m b_i^2 > 0`. Then `a_0 != 0`. Exchanging `(T, F, L)` with `(T', F', L^{-1})` if needed, assume `a_0 > 0`. Let `varphi : F -> F tensor L^{-n}` be any nonzero morphism; since `F tensor L^{-n}` is torsion-free, `im(varphi)` is torsion-free of positive rank, so its support is not contained in the rank-zero exceptional locus `E_1 union ... union E_m`. Pushing forward along `pi_* : qgr X -> qgr P^2_sigma` (which is an equivalence modulo the Serre subcategory generated by the exceptional curve objects, Van den Bergh, Mem. Amer. Math. Soc. 154 (2001), Theorem 6.3.1 / Section 8) gives a nonzero morphism `(pi_* F)^{tf} -> (pi_* (F tensor L^{-n}))^{tf}` on `P^2_sigma`. Away from the exceptional points `L^{-n}` agrees with `O_{P^2_sigma}(-n a_0)`, so `(pi_* (F tensor L^{-n}))^{tf}` embeds into `(pi_* F)^{tf}(c - n a_0)` for a constant `c` independent of `n` (coming from the finitely many `E_i` multiplicities of `F` and `b_i`, or directly by testing on the open complement `X \setminus union E_i` and extending reflexively to `P^2_sigma`). Since the homogeneous coordinate ring of `P^2_sigma` is a Noetherian N-graded Goldie domain, embedding `(pi_* F)^{tf}` into a finite sum of `O(u_t)` and covering it by a finite sum of `O(-i_j)` as in Proposition 3 forces `Hom_{P^2_sigma}((pi_* F)^{tf}, (pi_* F)^{tf}(c - n a_0)) = 0` for `n a_0 > c + max(i_j + u_t)`. Hence `Hom_X(F, F tensor L^{-n}) = 0` for `n >> 0`, contradicting `chi(F, F tensor L^{-n}) -> +infinity`.

Therefore `L^2 = 0` and `L . K_X = 0`.

- For `0 <= m <= 8`, `K_X^2 = 9 - m > 0`, so `K_X^{perp}` is strictly negative definite on `NS(X)` of signature `(1, m)`. Thus `[L] = 0`, and `L ~= O_X`.
- For `m = 9`, `K_X^2 = 0` and `K_X^{perp}` is negative semidefinite with radical `Z K_X`, so `[L] = -c K_X = c [E]` (`L ~= omega_X^{-c}`) for some integer `c`, where `E subset X` is the strict transform of the commutative elliptic curve (`omega_X = O_X(-E)`). If `c != 0`, replacing `(T, F, L)` by `(T', F', L^{-1})` if needed, assume `c >= 1`. By Serre duality on `X` (Van den Bergh, Mem. Amer. Math. Soc. 154 (2001), Section 8), `0 = Ext^2_X(F, F tensor L^{-1}) = D_k Hom_X(F, F tensor L tensor omega_X) = D_k Hom_X(F, F tensor O_X((c - 1) E))`. For `c = 1` the target is `F`, which fails since `id_F != 0`. For `c >= 2`, the canonical bimodule inclusion `O_X(-E) -> O_X` cutting out `i_* O_E` tensors to a canonical morphism `F -> F tensor O_X((c - 1) E)` whose cokernel is an iterated extension of objects supported on `E` and therefore has rank zero; since `rk(F tensor O_X((c - 1) E)) = r > 0`, this morphism has rank-`r` image and is nonzero, a contradiction. Hence `c = 0` and `L ~= O_X`. ∎

## 3. Stabilized cohomology at the two ends of an infinite-length heart object

Let `A` be a finite-dimensional algebra over an arbitrary field `k`, modules right `A`-modules, `(T, F) = (T(M), F(N))` a bicompact torsion pair in `mod A`, and `H = F[1] * T` its HRS heart (so the simple objects of `H` are the lower canonical bricks `D_1, ..., D_a in T` and the shifted upper canonical bricks `U_1[1], ..., U_b[1]` with `U_j in F`, as in [Claim 1](../CLAIMS.md#1-bicompactness-heart-length-and-canonical-thick-generation) and [Claim 29](../CLAIMS.md#29-in-a-least-counterexample-all-projectives-are-torsion-free-and-all-injectives-are-torsion)).

**Proposition 5 (Radical and socle series stabilization).** Suppose `(T, F)` is not functorially finite and let `E in H` be an object of infinite length in `H`. Define the descending radical series `R_0 = E`, `R_{k+1} = rad_H(R_k)` (`k >= 0`) and the ascending socle series `S_0 = 0`, `S_{m+1} / S_m = soc_H(E / S_m)` (`m >= 0`).

1. For every `k, m >= 0`, `E / R_k` and `S_m` have finite length in `H`, while `R_k` and `E / S_m` are nonzero of infinite length, with `R_{k+1}` a proper subobject of `R_k` and `S_m` a proper subobject of `S_{m+1}`.
2. There exist `k_0 >= 0` and fixed finite-dimensional modules `F_rad, F_mid in F` and `T_mid, T_top in T` such that for all `k >= k_0`, `H^{-1}(R_k) = F_rad`, `H^0(E / R_k) = T_top`, and the connecting map `delta_k : H^{-1}(E / R_k) -> H^0(R_k)` of `0 -> R_k -> E -> E / R_k -> 0` has image `M_k in mod A` fitting into short exact sequences

       0 -> F_mid -> H^{-1}(E / R_k) -> M_k -> 0,
       0 -> M_k   -> H^0(R_k)        -> T_mid -> 0.

   In particular, for all `k >= k_0`,

       dim_k Hom_A(M, M_k) <= dim_k Ext^1_A(M, F_mid),
       dim_k Hom_A(M_k, N) <= dim_k Ext^1_A(T_mid, N).

3. Either `lim_{k -> infinity} dim_k M_k = infinity` (giving an unbounded sequence in `mod A` with `O(1)` incoming and outgoing Hom dimensions against `(M, N)`), or `liminf_{k -> infinity} dim_k M_k < infinity`. In the latter case there exist `k_0 <= k_1 < k_2` such that the nonzero finite-length heart subquotient `Q = R_{k_1} / R_{k_2}` satisfies `[Q] = 0` in `K_0(mod A)`, yielding a nontrivial nonnegative integral relation

       sum_{i=1}^a c_i [D_i] = sum_{j=1}^b d_j [U_j] != 0

   directly among the classes of the canonical lower and upper brick labels.
4. Dually, there exist `m_0 >= 0` and fixed finite-dimensional `F_bot, F'_mid in F` and `T'_mid, T_soc in T` such that for all `m >= m_0`, `H^{-1}(S_m) = F_bot`, `H^0(E / S_m) = T_soc`, and `N_m = im(H^{-1}(E / S_m) -> H^0(S_m))` satisfies `0 -> F'_mid -> H^{-1}(E / S_m) -> N_m -> 0` and `0 -> N_m -> H^0(S_m) -> T'_mid -> 0`, with the same bounded-Hom and `K_0`-vanishing dichotomy as `m -> infinity`.

Proof. (1) `H` is Hom-finite with finitely many simple isomorphism classes, and every nonzero object of `H` has both a simple quotient and a simple subobject ([Claim 1](../CLAIMS.md#1-bicompactness-heart-length-and-canonical-thick-generation)). Thus `R_k / R_{k+1} = top_H(R_k)` and `S_{m+1} / S_m = soc_H(E / S_m)` are finite semisimple and nonzero whenever `R_k != 0` and `E / S_m != 0`; induction shows `E / R_k` and `S_m` have finite length, so neither remainder can vanish because `E` has infinite length.

(2) The exact sequence `0 -> R_k -> E -> E / R_k -> 0` in `H = F[1] * T` gives the six-term exact sequence in `mod A`:

    0 -> H^{-1}(R_k) -> H^{-1}(E) -> H^{-1}(E / R_k) -delta_k-> H^0(R_k) -> H^0(E) -> H^0(E / R_k) -> 0.

As `k` increases, `H^{-1}(R_k)` is a descending chain of `A`-submodules of the finite-dimensional module `H^{-1}(E) in F`, and `im(H^0(R_k) -> H^0(E)) = ker(H^0(E) -> H^0(E / R_k))` is a descending chain of `A`-submodules of the finite-dimensional module `H^0(E) in T`. Both chains stabilize for `k >= k_0` at `F_rad subset H^{-1}(E)` and `T_mid subset H^0(E)` (with `T_top = H^0(E) / T_mid in T`, a quotient of `H^0(E)`). Set `F_mid = H^{-1}(E) / F_rad`; since `F_mid` embeds in `H^{-1}(E / R_{k_0}) in F`, `F_mid` lies in `F`. Splitting the six-term sequence at `M_k = im(delta_k)` gives the two short exact sequences. Applying `Hom_A(M, -)` to the first uses `Hom_A(M, H^{-1}(E / R_k)) = 0` (`H^{-1}(E / R_k) in F`), and applying `Hom_A(-, N)` to the second uses `Hom_A(H^0(R_k), N) = 0` (`H^0(R_k) in T`).

(3) Suppose `dim_k M_{k_r} <= B` along an infinite subsequence `k_0 <= k_1 < k_2 < ...`. By the first exact sequence of (2), `dim_k H^{-1}(E / R_{k_r}) = dim_k F_mid + dim_k M_{k_r} <= dim_k F_mid + B`, while `H^0(E / R_{k_r}) = T_top` is fixed. A finite-dimensional algebra has only finitely many classes `[X] in K_0(mod A)` of modules of bounded k-dimension (at most `(C + 1)^n` nonnegative multiplicity vectors of simple factors). Hence there exist `r_1 < r_2` with `[H^{-1}(E / R_{k_{r_1}})] = [H^{-1}(E / R_{k_{r_2}})]` and `[H^0(E / R_{k_{r_1}})] = [H^0(E / R_{k_{r_2}})]` in `K_0(mod A)`. For `Q = R_{k_{r_1}} / R_{k_{r_2}} != 0` (`0 -> Q -> E / R_{k_{r_2}} -> E / R_{k_{r_1}} -> 0` exact in `H`), `Q` has finite nonzero length in `H` and `[Q] = [E / R_{k_{r_2}}] - [E / R_{k_{r_1}}] = 0` in `K_0(D^b(mod A)) = K_0(mod A)`. Expanding `[Q]` by its `H`-composition factors (`[D_i]` in degree 0 and `-[U_j]` from `U_j[1]`) gives `sum c_i [D_i] - sum d_j [U_j] = 0` with `sum c_i + sum d_j = length_H(Q) > 0`; since `[D_i], [U_j] > 0`, both sides are nonzero.

(4) For `0 -> S_m -> E -> E / S_m -> 0`, `H^{-1}(S_m) subset H^{-1}(E)` is an ascending chain in `H^{-1}(E)` and `ker(H^0(E) -> H^0(E / S_m))` is an ascending chain in `H^0(E)`. Both stabilize for `m >= m_0`, giving the dual sequences and dichotomy (`Q' = S_{m_{r_2}} / S_{m_{r_1}}`). ∎

## 4. An infinite common orthogonal with no finite submodule or quotient witness

In the [one injective and one surjective radical action formulation](2026-11-18-164934-every-faithful-two-dimensional-mark-generates-a-cyclic-coefficient-in-a-failure.md#one-injective-action-and-one-surjective-action) (`j : f Y -> g Y` injective, `h : v Y -> u Y` surjective, `u L f = h L f + u L j`), any finite-dimensional `L`-submodule `W_0 != 0` of a witness `Y` with `u W_0 subset h(v W_0)` is a finite witness, and dually any finite-dimensional `L`-quotient `Z = Y / K != 0` invariant under a k-linear left inverse `s` of `j` (`s(g K) subset f K`) is a finite witness. Even over the two-arrow Kronecker algebra in characteristic zero, neither kind of witness need exist inside or under a given infinite witness `Y`.

**Proposition 6.** Let `k` be a field of characteristic zero and `L` the path algebra of the two-arrow Kronecker quiver `v ==(h, b)==> u` (left `L`-modules `(Y_v, Y_u; h_Y, b_Y)`). Put `M = L v / L b` and `N = D_k(u L / h L)`. Then:

1. `Hom_L(M, N) = 0`, and a finite witness exists in `mod L` (for instance `Z = (k, k; 1, 1)`).
2. Let `Y = (k[t], k[t]; d/dt, id)`. Then `Y` is an infinite-dimensional witness (`Hom_L(M, Y) = 0 = Hom_L(Y, N)`), yet `Y` has no nonzero finite-dimensional `L`-submodule `W_0` with `Hom_L(W_0, N) = 0` and no nonzero finite-dimensional `L`-quotient `Q` with `Hom_L(M, Q) = 0`.

Proof. (1) `u L v = k h + k b = h (v L v) + (u L u) b`, so `(u L / h L) tensor_L (L v / L b) = 0` and `Hom_L(M, N) = 0`. On `Z = (k, k; 1, 1)` both `b_Z` and `h_Z` are invertible, so `Hom_L(M, Z) = ker(b_Z) = 0` and `Hom_L(Z, N) = D_k coker(h_Z) = 0`.

(2) On `Y`, `b_Y = id` is injective and `h_Y = d/dt : k[t] -> k[t]` is surjective in characteristic zero, so `Y` is a witness. Suppose `W_0 = (W_v, W_u) subset Y` is a finite-dimensional `L`-submodule with `Hom_L(W_0, N) = 0`, meaning `(d/dt)(W_v) = W_u`. Since `b_Y(W_v) = W_v subset W_u = (d/dt)(W_v)` and `d/dt` strictly lowers polynomial degree on nonzero polynomials, `W_v = 0` and hence `W_u = 0`.

Dually, suppose `Q = Y / K` (`K = (K_v, K_u)`) is a finite-dimensional `L`-quotient with `Hom_L(M, Q) = 0`, meaning `b_Q` is injective. Since `b_Y = id`, injectivity of `b_Q` means `K_v >= K_u`, while `L`-invariance `b_Y(K_v) subset K_u` gives `K_v = K_u`. Then `h_Y(K_v) subset K_u` says `(d/dt)(K_v) subset K_v`. In characteristic zero every nonzero `d/dt`-invariant subspace `K_v subset k[t]` containing a polynomial of degree `d` contains `(d/dt)^d p != 0`, hence `1`, and by induction on degree either equals `k[t]` or equals `k[t]_{<= m}` for some integer `m >= 0`; neither has finite nonzero codimension in `k[t]`. Thus `Q = 0`. ∎

Consequently, a general proof of Asai cannot extract a finite witness purely as a submodule or quotient of a single arbitrary infinite witness `Y`; it must use deformation/interpolation of presentations or global invariants of the algebra and torsion pair.

## Canonical implications

- Add Claim 182 recording the uniform cohomological confinement of oppositely left t-exact autoequivalences, the Rouquier exclusion of virtually connected base twists, the exclusion of line-bundle twists on Van den Bergh noncommutative quadrics and blown-up noncommutative projective planes through Picard rank ten, and the radical/socle stabilization dichotomy for infinite-length bicompact heart objects.
- Update the heart-first route in `ACTIVE.md` and `LEDGER.md` accordingly.
