# Stratum P-4: equivalence web, a tautology guard, and the two-part split

Date: 2026-07-24T11:50:29+09:00
Agent: claude

Standing hypothesis and notation as in P-3: `id(_A A) = n >= 1`,
`Q = _A D(A)`, `Y_k = Ω^k Q`, `X = Y_n`, `m = id(X) ∈ [?, 2n-1]`,
chains `(D_k): 0 -> Y_k^* -> P_k^* -> Y_{k+1}^* -> 0` for `k >= n`,
`Σ = Tr Ω Tr`, `τ = D Tr` the AR translate, `ν = D Hom_A(-, A)` the
Nakayama functor. `st-Hom` is `Hom` in `stmod` (modulo projectives).

## 1. More equivalent forms

**Theorem J.** Under the standing hypothesis, each of the following is
also equivalent to `id(A_A) < ∞`:

7. `id((Y_{n+1}^*)_A) < ∞`;
8. `pd(_A ν Y_{n+1}) < ∞`;
9. `st-Hom(Ω^n Q, Ω^k Q) = 0` for all `0 <= k <= m`.

Proof. (7): If `id(Y_{n+1}^*) < ∞ `, Lemma A over `A^op` plus infinite
deloopability (P-3 Lemma H(3)) make `Y_{n+1}^*` projective; then
`(D_n)` splits, so `X^* = Y_n^*` is projective as well, and the
4-term dual sequence argument (P-3 Theorem G proof) computes
`coker(σ: X -> X^{**}) ≅ Ext^1_{A^op}(Y_{n+1}^*, A) = 0`, so `X` is
reflexive and `X ≅ X^{**} = (projective)^*` is projective; conclude by
Theorem G(2). Conversely `id(A_A) < ∞` gives `X` projective, so
`Y_{n+1} = Ω X = 0` and `Y_{n+1}^* = 0`.

(8): `D(W^*) = ν W` for any left module `W`, so
`id((Y_{n+1}^*)_A) = pd(_A D(Y_{n+1}^*)) = pd(ν Y_{n+1})`, and (8) is
(7). Note `Y_{n+1} ∈ ⊥A` is `ν`-acyclic (`L_i ν = D Ext^i(-, A)`), so
`ν Y_{n+1} ≃ D(A) ⊗^L_A Y_{n+1}` — form (8) is a statement inside
`D^b(A)`: the tail of the complex `ν P_•` (whose homology
`D Ext^i(Q, A)` vanishes in degrees `> n` by the hypothesis) is
perfect.

(9): By the AR formula `Ext^1_A(M, τ N) ≅ D st-Hom(N, M)` and
`Tr X = D τ X` (both sides are `D` of each other:
`τ X = D Tr X`), the torsionfreeness conditions of Theorem G(3)
translate: using `A_A = D(Q)` and the `D`-swap
`Ext^i_{A^op}(D V, D W) ≅ Ext^i_A(W, V)`,

```text
Ext^i_{A^op}(Tr X, A) = Ext^i_{A^op}(D(τX), D(Q)) ≅ Ext^i_A(Q, τX)
                      ≅ Ext^1_A(Ω^{i-1} Q, τX)
                      ≅ D st-Hom(X, Ω^{i-1} Q),
```

so condition `i` of G(3) is exactly `st-Hom(X, Y_{i-1}) = 0`, and
`i = 1, ..., m+1` gives `k = i-1 = 0, ..., m`. QED

Degree/depth dictionary collected (all under the standing hypothesis):

```text
i = 1     <-> st-Hom(X, Q) = 0        : free (Q injective: any map
                                        X -> Q extends over X ⊆ P_{n-1})
i = 2     <-> st-Hom(X, ΩQ) = 0       : X reflexive
3<=i<=m+1 <-> st-Hom(X, Y_{i-1}) = 0  : Ext^{i-2}_{A^op}(X^*, A) = 0
```

## 2. Tautology guard

In form (9) the member `k = n` reads `st-Hom(X, X) = 0`, which is
*verbatim* `id_X = 0` in `stmod`, i.e. `X` projective — the goal
itself. So the `m + 1` conditions are not independent leverage: their
joint content equals their `k = n` member. Any proof strategy must
therefore produce the diagonal member from structure, not check
conditions one at a time. The band `k ∈ [n, m]` (equivalently
`Ext^j_{A^op}(X^*, A) = 0` for `j ∈ [n-1, m-1]`) is where the entire
content lives; the below-diagonal part `k < n` is potentially provable
separately and is necessary anyway. This guard also explains why
Theorem D (P-2) worked: when `m <= n - 1` the band is empty.

## 3. The two-part split

**Theorem K.** Under the standing hypothesis, `id(A_A) < ∞` if and
only if both:

- (A) `X = Ω^n Q` is `n`-torsionfree
  (`Ext^i_{A^op}(Tr X, A) = 0` for `i <= n`; equivalently
  `st-Hom(X, Y_k) = 0` for `k <= n-1`); and
- (B) `W := Σ^n Ω^n Q` is `(m + 1 - n)`-torsionfree
  (for `m = n` this is: `W` torsionless).

Proof. If (A) and (B): by the tower proposition (audited P-3), (A)
gives the stable equivalence `X ≃ Ω^n W`. (B) gives, again by the
tower (applied to `W` at level `m + 1 - n`), a stable equivalence
`W ≃ Ω^{m+1-n} Σ^{m+1-n} W`; in particular `W` is a stable retract of
an `(m+1-n)`-th syzygy, so `X ≃ Ω^n W` is a stable retract of an
`(m+1)`-th syzygy. Lemma A (`m + 1 > m = id X`) makes `X` projective,
and Theorem G finishes. Conversely if `id(A_A) < ∞` then `X` is
projective, `X ≃ 0` in `stmod`, so `W = Σ^n X ≃ 0` and both
torsionfreeness statements hold trivially. QED

Bookkeeping identities for `W` (from `Tr Σ^k ≃ Ω^k Tr`, `Tr^2 = id`,
and `Ω^2 Y_{n+2}^* ≃ Y_n^*` along the chains `(D_k)`):

```text
Tr W ≃ Ω^n Tr X ≃ Ω^{n-2}(X^*)   (n >= 2),
W (m+1-n)-torsionfree <=> Ext^j_{A^op}(X^*, A) = 0, n-1 <= j <= m-1.
```

The first member of (B) — `W` torsionless — is, given (A), already
equivalent to the goal (tautology guard: it is
`Ext^{n+1}(Tr X, A) = 0`, i.e. `st-End(X) = 0`). The gain of form (B)
is not logical but structural: torsionless-ness of `W` is a
*separation* statement — `t W = ker(W -> W^{**}) = 0`, i.e. the
`A`-valued functionals on the canonical module `W = Σ^n Ω^n D(A)`
separate points. This is the exact shape of Gelinas's torsionfreeness
criterion (`depth.tex` line 237 and Cor. `torsionfreenesscriterion`),
localized at the cogenerator instead of ranging over all simples.

## 4. Defect calculus (recorded for the attack on (A))

Below the range of the chains `(D_k)` the duals accumulate the
Gorenstein defect groups `γ^{j+1} := Ext^{j+1}_A(Q, A)` (right
modules, nonzero in general even for Gorenstein `A`): dualizing
`0 -> Y_j -> P_{j-1} -> Y_{j-1} -> 0` for `j <= n` gives the 4-term
exact sequences

```text
0 -> Y_{j-1}^* -> P_{j-1}^* -> Y_j^* -> γ^j -> 0    (1 <= j <= n),
```

(`γ^j = Ext^1(Y_{j-1}, A) ≅ Ext^j(Q, A)`; the sequence for `j = n`
ends at `γ^n` because `Ext^1(Y_n, A) = 0`). So `Ext^*_{A^op}(X^*, A)`
— the modules controlling both (A)'s higher members and all of (B) —
are computed by a finite ladder mixing projectives `P_j^*` and the
defects `γ^1, ..., γ^n`. A proof of (A) or (B) will be an argument
about this ladder; `id(_A A) = n` enters as the vanishing
`γ^{> n} = 0` (already used: it is exactly what makes the chains
`(D_k)` exact for `k >= n`).

## 5. Frontier decision

Sub-target (A) — `Ω^n Q` is `n`-torsionfree — is the next stratum: it
is necessary, it is *not* individually tautological (its members stay
strictly below the diagonal), and at `n = 1` it is free, matching the
fact that P-1's entire difficulty sat in (B). First open instance:
`n = 2`, i.e. *`Ω^2 Q` is reflexive when `id(_A A) = 2`*. If (A)
resists at `n = 2`, that resistance is itself informative: a
non-reflexive `Ω^2 Q` over an algebra with `id(_A A) = 2` would be a
counterexample *candidate signature* to hand the sibling thread
(claim 6 then decides it finitely).

Dependencies: P-2 (Lemma A, Theorem D), P-3 (Lemma H, Theorem G,
tower audits), AR formula (classical), `D`-swap (classical),
`Tr Σ^k ≃ Ω^k Tr` (Gelinas line 541, classical AB).
