# Homotopy pushouts, odd Calabi–Yau, and graded matrix factorization positivity

Date: 2026-11-21
Author: antigravity (with Non-Connective DG Researcher subagent)
Status: proved/agent, unaudited

## Summary

We record two structural results on derived constructions and non-connective smooth proper categories:

1. **Homotopy pushouts `P = A *_C^L B` (all fields).** We establish the cotangent exact triangle (giving automatic smoothness and `H_P^(-1) = H_A^(-1) + H_B^(-1) - H_C^(-1)`), Mayer–Vietoris `HH_*` and `Ext^*`-pullback triangles, the `HH_1`-obstruction (`[A, Q] intersect [B, Q] = [C, Q]` and `HH_1(Q) = 0` for ordinary `A, B, C` with `Q = H_0(P)` split basic and `P` proper), the positive-grading obstruction, and the exact gauge-cancellation mechanism showing why pairwise single-arrow transvections of monomial ideals remain positively graded.
2. **Odd Calabi–Yau and graded matrix factorization positivity.** Every odd Calabi–Yau smooth proper dg category over any field has `det(chi) = Pf(chi)^2 > 0`, and every graded matrix factorization category `MF_Z(C[x_1, ..., x_n], W)` of an isolated quasihomogeneous hypersurface singularity `W` over `C` satisfies `det(chi) > 0` (via Orlov's semiorthogonal decomposition, Toën's orbifold GRR, and V-manifold Hard Lefschetz / Hodge–Riemann bilinear relations).

---

## 1. Homotopy pushouts `P = A *_C^L B`

### Theorem 1 (Smoothness, Mayer–Vietoris `HH_*`, and `HH_1(Q)`-obstruction)

Let `k` be any field, `E = k^m`, and let `C -> A`, `C -> B` be homomorphisms of smooth `E`-dg algebras with homotopy pushout `P = A *_C^L B`.

1. **Smoothness and Euler formula.** Base change of cotangent bimodules yields an exact triangle in `D(P^e)`:
   ```text
   P tensor_C^L Omega^1_(C/E) tensor_C^L P
     -> (P tensor_A^L Omega^1_(A/E) tensor_A^L P) + (P tensor_B^L Omega^1_(B/E) tensor_B^L P)
     -> Omega^1_(P/E) -> .
   ```
   Hence `P` is smooth and its Euler matrix satisfies `H_P (M_A + M_B - M_C) H_P = H_P` (so `H_P^(-1) = H_A^(-1) + H_B^(-1) - H_C^(-1)` whenever `P` is proper and `H_A, H_B, H_C` are invertible).
2. **Mayer–Vietoris triangles.** Tensoring with `P` over `P^e` gives an exact triangle
   ```text
   HH_*(C, P) -> HH_*(A, P) + HH_*(B, P) -> HH_*(P) -> HH_(*-1)(C, P).
   ```
   When augmented over `E`, tensoring on both sides with `E` gives `Ext^*_P(E, E) ~= Ext^*_A(E, E) x^h_(Ext^*_C(E, E)) Ext^*_B(E, E)`.
3. **Ordinary pushout `HH_1`-obstruction.** Suppose `A, B, C` are ordinary `E`-algebras and `P` is proper with split-basic `Q = H_0(P) = A *_C B` (so `HH_1(P) = 0`). Then
   ```text
   [A, Q] intersect [B, Q] = [C, Q]       and       HH_1(Q) = 0.
   ```
4. **Positive-grading obstruction and single-arrow transvection cancellation.** If `(C -> A, C -> B)` admits a strictly positive grading with weight-`0` part `E`, then properness of `P` forces `det H_P(t) = 1` identically and `det H_P = +1`. For quotient pushouts `A = C/phi_1(J_1)`, `B = C/phi_2(J_2)`, twisting gives `(C/phi_1(J_1)) *_C^L (C/phi_2(J_2)) ~= (C/J_1) *_C^L (C/phi_1^(-1) phi_2(J_2))`; when `phi_1, phi_2` are pairwise single-arrow transvections on a positively graded monomial algebra `C`, `phi_1^(-1) phi_2` multiplies affected generators by units `1 - c in C^x` and returns `phi_1^(-1) phi_2(J_2)` to a positively graded ideal.

*Proof of (3).* Replace `P` by a connective semifree model (`P_(<0) = 0` in homological grading) with `P_0 ->> Q` surjective and `I_0 = ker(P_0 -> Q) = im(d: P_1 -> P_0)`. Let `F = ker(B_*(P) -> B_*(Q))` on Hochschild bar complexes. Then `F_0 = I_0`, while `F_1 = P_1 + (I_0 tensor P_0 + P_0 tensor I_0)` maps `P_1` surjectively onto `I_0 = F_0`, so `H_0(F) = 0`. The exact sequence `HH_1(P) -> HH_1(Q) -> H_0(F) = 0` makes `HH_1(P) -> HH_1(Q)` surjective, so `HH_1(P) = 0` forces `HH_1(Q) = 0`. Likewise, in the Mayer–Vietoris exact sequence `HH_1(P) -> HH_0(C, P) -> HH_0(A, P) + HH_0(B, P)`, we have `HH_0(X, P) = Q / [X, Q]` for `X in {A, B, C}`, so `HH_1(P) = 0` forces injectivity of `Q/[C, Q] -> Q/[A, Q] + Q/[B, Q]`, i.e., `[A, Q] intersect [B, Q] = [C, Q]`. `QED`

---

## 2. Odd Calabi–Yau and graded matrix factorizations

### Theorem 2 (Positivity for odd Calabi–Yau and graded matrix factorizations)

1. Every smooth proper `d`-Calabi–Yau dg category with `d` odd over any field has skew-symmetric Euler form on `K_0^num`, hence `det(chi) = Pf(chi)^2 > 0`.
2. For every isolated quasihomogeneous hypersurface singularity `W in C[x_1, ..., x_n]` (`n >= 1`, arbitrary positive weights), the graded matrix factorization category `MF_Z(C[x_1, ..., x_n], W)` has `det(chi) > 0`.

*Proof.* (1) is immediate from Serre duality `chi(X, Y) = (-1)^d chi(Y, X) = -chi(Y, X)`. For (2), Orlov's semiorthogonal decomposition (`arXiv:math/0503632`) relates `MF_Z(S, W)` and `D^b(X_W)` — where `X_W` is the smooth projective weighted hypersurface Deligne–Mumford stack — by adjoining or removing finitely many exceptional objects `O(i)`, which preserves `det(chi)` (since each exceptional object contributes `+1`). By Toën's orbifold Grothendieck–Riemann–Roch theorem, `chi` on `K_0^num(X_W)_R` decomposes orthogonally over the inertia stack `I X_W = disjoint-union X_W^g`:
- **Conjugate pairs `{g, g^(-1)}` (`g != g^(-1)`):** For a real bilinear form on `V_R` whose complexification splits as `V_g + V_(g^(-1))` (`dim_C V_g = r`, `V_(g^(-1)) = bar(V_g)`), the pairing is `(e_a, bar(e)_b) = H_(ab)` and `(bar(e)_b, e_a) = bar(H_(ab))` with `(e_a, e_b) = (bar(e)_a, bar(e)_b) = 0`. Changing from the complex basis `(e, bar(e))` to the real basis `(e + bar(e), i(e - bar(e)))` has Jacobian `det = (-2i)^r`, whose square `(-4)^r = (-1)^r 4^r` cancels the `(-1)^r` in `det([[0, H], [bar(H)^T, 0]]) = (-1)^r |det H|^2`, yielding real block determinant `+4^r |det H|^2 > 0`.
- **Real sectors (`g^2 = 1`):** Each fixed substack `X_W^g` is a smooth weighted projective hypersurface (compact Kähler V-manifold satisfying Hard Lefschetz and the Hodge–Riemann bilinear relations on algebraic cycles). The normal-bundle orbifold Todd factor `1 / ch(Lambda^*_(-1) N^vee)` has strictly positive leading term `2^(-codim) > 0`. If `dim X_W^g` is odd, the Mukai pairing on `X_W^g` is skew-symmetric (`det > 0`). If `dim X_W^g = 2k` is even, decomposing algebraic cohomology into orthogonal Lefschetz chains `W_x = span_R(x, omega x, ..., omega^m x)` (`m = 2k - 2p`, `x in P^(p,p)`) gives on each chain an `(m+1) x (m+1)` anti-diagonal pairing matrix `G_(j, m-j) = (-1)^j a_x` with `a_x = (-1)^p integral omega^m x^2 > 0` by Hodge–Riemann; its determinant is `(-1)^(m(m+1)/2) prod_(j=0)^m ((-1)^j a_x) = (-1)^(m(m+1)) a_x^(m+1) = +a_x^(m+1) > 0`.

Multiplying across all inertia components gives `det(chi_(MF_Z(S, W))) = det(chi_(X_W)) > 0`. `QED`
