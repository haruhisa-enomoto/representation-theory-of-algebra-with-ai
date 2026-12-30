# Stratum P-5: Ext^1 form, defect collapse, and a certified counterexample signature

Date: 2026-07-24T11:58:11+09:00
Agent: claude

Standing hypothesis and notation as in P-3/P-4: `id(_A A) = n >= 1`,
`Q = _A D(A)`, `Y_k = Ω^k Q` (minimal), `X = Y_n ∈ ⊥A`,
`m = id(X) <= 2n - 1`, defects `γ^i := Ext^i_A(Q, A)` (right modules;
`γ^i = 0` for `i > n` since `id(_A A) = n`).

## 1. Lifting isomorphism

**Lemma L.** Let `U` be any module with `Ext^1(U, A) = 0` and `V` any
module with projective cover `P(V) ↠ V` and kernel `ΩV`. Then

```text
st-Hom(U, V) ≅ Ext^1(U, ΩV).
```

Proof. The long exact sequence of `Hom(U, -)` on
`0 -> ΩV -> P(V) -> V -> 0` ends
`Hom(U, P(V)) -> Hom(U, V) -> Ext^1(U, ΩV) -> Ext^1(U, P(V)) = 0`.
A map `U -> V` factors through some projective iff it lifts through
`P(V)` (projectives lift through covers), so the maps factoring
through projectives are exactly the image of `Hom(U, P(V))`. QED

**Free member.** `st-Hom(X, Q) = 0` (any `X -> Q` extends over
`X ⊆ P_{n-1}` by injectivity of `Q`, hence factors through a
projective). With Lemma L: `Ext^1(Ω^n Q, Ω Q) = 0` — unconditionally
under the standing hypothesis.

## 2. Grand Ext^1 form

**Theorem M.** Under the standing hypothesis:

```text
id(A_A) < ∞   <=>   Ext^1_A(Ω^n Q, Ω^j Q) = 0 for 1 <= j <= m + 1.
```

The member `j = 1` is free (section 1). Members `2 <= j <= n` are
exactly sub-target (A) of P-4 (`X` is `n`-torsionfree); members
`n + 1 <= j <= m + 1` are the (B)-band, and `j = n + 1` reads
`Ext^1(X, Ω X) = 0 <=> st-End(X) = 0 <=> X projective` (tautology
guard, P-4).

Proof. By P-4 Theorem J(9), the goal is `st-Hom(X, Y_k) = 0` for
`0 <= k <= m`. Lemma L (with `U = X ∈ ⊥A`, `V = Y_k`, `ΩV = Y_{k+1}`
minimal) rewrites each member as `Ext^1(X, Y_{k+1})`. QED

Remark (degree/depth ladder). For `X ∈ ⊥A` the second argument
climbs: `Ext^1(X, Y_j) ≅ Ext^{1+t}(X, Y_{j+t})` for all `t >= 0`; and
`Ext^1(X, Y_j) ≅ Ext^{n+1}(Q, Y_j)` by the first-argument shift. So
all conditions are top-window `Ext`-groups of `Q` against its own
syzygies, and the descent `Ext^{i}(Q, Y_j) ≅ Ext^{i-1}(Q, Y_{j-1})`
holds whenever `γ^{i-1} = γ^i = 0` (both `Ext`-terms against `P_{j-1}`
vanish).

## 3. Defect collapse: an unconditional theorem

**Theorem N.** Let `id(_A A) = n >= 1` and suppose the defects vanish
in the window: `γ^i = Ext^i_A(D(A), A) = 0` for `1 <= i <= n`. Then
`id(A_A) = ∞`.

Proof. Suppose `id(A_A) < ∞`. The chain (`γ^{1..n} = 0`, plus
`γ^{n+1} = 0` free):

```text
Ext^1(X, Y_{n+1}) ≅ Ext^{n+1}(Q, Y_{n+1}) ≅ Ext^n(Q, Y_n)
                 ≅ ... ≅ Ext^1(Q, Y_1) ≅ st-End(Q),
```

where the first isomorphism is the first-argument shift, the middle
ones are the defect descents (each needs `Ext^{i}(Q, P_j) = 0` in two
consecutive degrees, supplied by `γ^{1..n+1} = 0`), and the last is
Lemma L (`U = Q`, which has `Ext^1(Q, A) = γ^1 = 0`; `V = Q`). By
Theorem M the finiteness of `id(A_A)` forces the left end to vanish,
so `st-End(Q) = 0`, so `Q = _A D(A)` is projective, so `A` is
self-injective and `n = 0` — contradicting `n >= 1`. QED

Consequences.

1. **Defect nonvanishing for Gorenstein algebras.** If `A` is
   Gorenstein of dimension `n >= 1` (both self-injective dimensions
   equal `n`), then `Ext^i(D(A), A) ≠ 0` for some `1 <= i <= n`.
   (Checked on the `A_2` path algebra: `n = 1`,
   `Ext^1(D(A), A) ⊇ Ext^1(S_1, S_2) ≠ 0`.)
2. **Certified counterexample signature.** Any algebra with

   ```text
   id(_A A) = n >= 1   and   Ext^i(D(A), A) = 0 for 1 <= i <= n
   ```

   *is* a GSC counterexample — no further certification of the
   infinite side is needed (Theorem N supplies it). GSC is therefore
   equivalent to: no such algebra exists (over the base field in
   question), in the sense that any counterexample of this signature
   refutes GSC outright, while GSC's truth makes the signature empty.
   The signature involves only finitely many linear-algebra checks
   per candidate. This is strictly cheaper to search than the raw
   two-sided profile.
3. **Tachikawa connection.** Tachikawa's first conjecture (TC1)
   asserts: `Ext^i(D(A), A) = 0` for all `i >= 1` implies `A`
   self-injective. Theorem N proves the TC1 conclusion-variant in the
   finite-`id` regime with only a window of vanishing: if
   `id(_A A) < ∞` and the window `γ^{1..n}` vanishes, `A` is either
   self-injective (`n = 0`) or a GSC counterexample. So within
   `id(_A A) < ∞`, GSC implies (the windowed) TC1, and a TC1
   counterexample with finite left self-injective dimension would
   refute GSC.

## 4. Known-class record: Auslander algebras in the sense of k-Gorenstein

Auslander--Reiten, *k-Gorenstein algebras and syzygy modules* (J.
Pure Appl. Algebra / derivative
`references/derived/text/auslander-reiten-k-gorenstein-syzygy-1994.txt`):
definition of left `k`-Gorenstein (`flatdim I_i <= i` for
`i <= k - 1` along the minimal injective resolution of `_Λ Λ`, lines
84-108; left-right symmetric by Auslander's theorem, cited there to
[FGR]); and the application statement (lines 55-83): if `Λ` is
`k`-Gorenstein for all `k` and `id_Λ Λ < ∞`, then `id Λ_Λ < ∞`. So
GSC holds (proved/literature) for algebras `k`-Gorenstein for all
`k`. Under `id(_A A) = n` the all-`k` condition reduces to
`pd I_j <= j` for `0 <= j <= n` along the finite left coresolution.
This adds a genuinely infinite class to the known-class frontier
(previous list: `gldim < ∞`, monomial, `J^2 = 0`, `J^3 = 0`,
rep-finite, local, self-injective, `A ≅ A^op`, plus strata P-1 and
the weakly Gorenstein class of claim 4).

## 5. Frontier after this stratum

The grand form (Theorem M) is the cleanest attack surface yet: `m+1`
`Ext^1`-vanishing statements between cogenerator syzygies, with the
`j = 1` member free, the `j <= n` members forming sub-target (A), and
the band containing the goal. Theorem N shows the conditions interact
with the defect groups `γ^i` in a way that *must* be used: any proof
of GSC must exploit `γ ≠ 0` (else Theorem N would produce a
counterexample), i.e. the nonvanishing of `Ext^i(D(A), A)` in the
window is not an obstacle but a *resource*. Next stratum: attack (A)
(`Ext^1(X, Y_j) = 0`, `2 <= j <= n`) using the defect ladder with
`γ ≠ 0` as input, starting at `n = 2`, `j = 2`:
`Ext^1(Ω^2 Q, Ω^2 Q) = 0` — rigidity of the second cogenerator
syzygy — with `γ^{1}, γ^{2}` not both zero.

Dependencies: P-2 (Lemma A, B), P-3 (Theorem G, Lemma H), P-4
(Theorems J, K, tautology guard), Zaks; Auslander--Reiten 1994
(literature, locators above); Lemma L and Theorems M, N proved
inline.
