# Stratum P-3: torsionfreeness form of GSC and a finite decision procedure

Date: 2026-07-24T11:40:49+09:00
Agent: claude

Conventions as in [`CAMPAIGN.md`](../CAMPAIGN.md) and the P-2 note.
Standing hypothesis in this note: `id(_A A) = n >= 1`; `Q := _A D(A)`;
`Y_k := Ω^k Q` (minimal syzygies along the minimal projective
resolution `... -> P_1 -> P_0 -> Q -> 0`); `X := Y_n` and
`m := id(X) <= 2n - 1` (finite by P-2 Lemma B). `(-)^* = Hom_A(-, A)`,
`Tr` the Auslander--Bridger transpose from the minimal presentation,
`Σ := Tr Ω Tr` the left adjoint of `Ω` on `stmod A` (Auslander--Reiten;
Gelinas `depth.tex` line ~455, citing [AR96, Cor. 3.4]; this is Guo's
`℧`). "`M` is `t`-torsionfree" means `Ext^i_{A^op}(Tr M, A) = 0` for
`1 <= i <= t`; `1`-torsionfree = torsionless, `2`-torsionfree =
reflexive (Gelinas lines 497-500, citing [AB69]).

## 1. Free structure from `id(_A A) = n`

**Lemma H.** For `k >= n`:

1. `Y_k ∈ ⊥A` (semi-Gorenstein-projective), and there are exact
   sequences of right modules

   ```text
   (D_k)   0 -> Y_k^* -> P_k^* -> Y_{k+1}^* -> 0.
   ```

2. `Ext^i_{A^op}(Y_k^*, A) ≅ Ext^{i+1}_{A^op}(Y_{k+1}^*, A)` for
   `i >= 1` (telescope).
3. Each `Y_k^*` is a stable retract of `Ω^t(mod A^op)` for every
   `t >= 0` (infinitely deloopable), via splicing the sequences `(D_j)`,
   `j >= k`.
4. `Tr X ≅ Y_{n+2}^*` as right modules. In particular `Tr X` is
   infinitely deloopable.

Proof. (1) `Y_k ∈ ⊥A` is the free move (P-2 note; Ringel--Zhang lines
2027-2033). Dualizing `0 -> Y_{k+1} -> P_k -> Y_k -> 0` gives

```text
0 -> Y_k^* -> P_k^* -> Y_{k+1}^* -> Ext^1(Y_k, A) = 0,
```

which is `(D_k)`. (2) The long exact sequence of `Hom_{A^op}(-, A)` on
`(D_k)` with `Ext^{>=1}_{A^op}(P_k^*, A) = 0`. (3) Splicing
`(D_k), (D_{k+1}), ..., (D_{k+t-1})` exhibits `Y_k^*` as the `t`-th
kernel in an exact complex of projective right modules ending in
`Y_{k+t}^*`, hence `Y_k^* ⊕ proj ≅ Ω^t(Y_{k+t}^*) ⊕ proj`. (4) `Tr X`
is the cokernel of `P_n^* -> P_{n+1}^*` (minimal presentation
`P_{n+1} -> P_n -> X -> 0` is the tail of the minimal resolution of
`Q`). The image of `P_n^* -> P_{n+1}^*` is `Y_{n+1}^*` embedded by the
dual of `P_{n+1} ↠ Y_{n+1}`, because `Ext^1(Y_n, A) = 0` makes
`P_n^* -> Y_{n+1}^*` surjective; the cokernel of
`Y_{n+1}^* ↪ P_{n+1}^*` is `Y_{n+2}^*` by `(D_{n+1})`. QED

Conceptual reading of (3): the dual complex `P_•^*` of the minimal
resolution of `Q` has cohomology `Ext^i(Q, _A A)`, which vanishes for
`i > n` because `id(_A A) = n`; so it is exact from position `n + 1`
on, and every dual `Y_k^*` (`k >= n`) sits inside an infinite exact
complex of projectives.

## 2. Torsionfreeness form

**Theorem G.** Under the standing hypothesis, the following are
equivalent:

1. `id(A_A) < ∞` (and then `id(A_A) = n` by Zaks);
2. `X = Ω^n Q` is projective;
3. `X` is `(m+1)`-torsionfree:
   `Ext^i_{A^op}(Tr X, A) = 0` for `1 <= i <= m + 1`;
4. `X` is reflexive and `Ext^i_{A^op}(X^*, A) = 0` for
   `1 <= i <= m - 1`;
5. `Tr X` is projective (equivalently zero: the transpose of a
   minimal presentation has no nonzero projective summands);
6. `id((Tr X)_A) < ∞`.

Proof.

(1) => (2): `pd Q = id(A_A) = n` by Zaks (audited `zaks-1969`), so
`Ω^n Q` is projective. (2) => (5): minimal presentation of a
projective has `P_{n+1} = 0`. (5) => (3): trivial. (2) => (1):
`pd Q <= n`.

(3) => (2). `X` is `(m+1)`-torsionfree, so by the approximation-tower
proposition (Gelinas `depth.tex`, Prop `towerproperties` item v, lines
508-511, proof at 541-545, audited: `Σ^k X` is torsionless for
`k <= m` since `Ext^1(Tr Σ^k X, A) = Ext^{k+1}(Tr X, A) = 0`, using
`Tr Σ^k ≃ Ω^k Tr`), the unit maps compose to a stable equivalence

```text
X ≃ Ω^{m+1} Σ^{m+1} X.
```

In particular `X` is a stable retract of `Ω^{m+1}(Σ^{m+1} X)` with
`m + 1 > m = id(X)`, and Lemma A (P-2) forces `X` projective.

(3) <=> (4). Degree 1 is free: `X` is a first syzygy (`n >= 1`),
hence torsionless, hence `Ext^1(Tr X, A) = 0`. Degrees `{1, 2}`
together are equivalent to reflexivity (2-torsionfree, [AB69]).
Degrees `3 <= i <= m + 1` translate by the stable identity
`X^* ≃ Ω^2 Tr X` (Gelinas case ii proof, line ~532; also direct from
the 4-term dual sequence `0 -> X^* -> P_n^* -> P_{n+1}^* -> Tr X -> 0`)
and the first-argument shift:
`Ext^i(Tr X, A) ≅ Ext^{i-2}(Ω^2 Tr X, A) ≅ Ext^{i-2}(X^*, A)`.

(5) <=> (6). If `id((Tr X)_A) = s < ∞`: by Lemma H(3)-(4), `Tr X` is a
stable retract of `Ω^{s+1}(mod A^op)`, so Lemma A over `A^op` makes
`Tr X` projective. Conversely a projective (necessarily zero) transpose
has `id = 0`... more precisely `Tr X = 0` gives `id(Tr X)` finite
trivially. QED

Remarks.

- The full (untruncated) version of (3) — all `i >= 1` — together
  with `X ∈ ⊥A` says exactly that `X` is Gorenstein-projective
  ([AB69, Prop. 3.8], quoted at Gelinas line ~558). Theorem F (P-2)
  is the special case of Theorem G where left weak Gorensteinness
  supplies the full vanishing. The truncation at `m + 1 <= 2n` is the
  quantitative gain of this stratum: GSC needs only finitely many of
  the Gorenstein-projectivity conditions, with an explicit bound.
- Via Lemma H(4) and the telescope H(2), the conditions in (3) can be
  written entirely in terms of duals of deep cogenerator syzygies:
  `Ext^i_{A^op}(Y_{n+2}^*, A) = 0` for `1 <= i <= m + 1`, and
  degree-shifts trade depth for degree:
  `Ext^i(Y_{n+2}^*, A) ≅ Ext^{i+t}(Y_{n+2+t}^*, A)`.
- Uniform version (no reference to `m`): since `m + 1 <= 2n`,
  GSC-direction holds iff `Ext^i_{A^op}(Tr Ω^n Q, A) = 0` for
  `1 <= i <= 2n`. (Necessity: projective `X` has `Tr X = 0`.)

## 3. Finite decision procedure for the infinite side

**Corollary I.** Let `A` be given with a verified finite left
coresolution `id(_A A) = n`. Then the alternative

```text
id(A_A) = n     versus     id(A_A) = ∞
```

(no other value is possible, by Zaks) is decided by the following
finite computation: (a) compute `m = id(Ω^n Q)` by a minimal injective
coresolution, guaranteed to stop within `2n - 1` steps (P-2 Lemma B);
(b) compute `Tr Ω^n Q` from the minimal presentation; (c) compute the
`m + 1` groups `Ext^i_{A^op}(Tr Ω^n Q, A)`, `1 <= i <= m + 1`. All
zero iff `id(A_A) = n`.

This converts certifying the *infinite* side of a GSC counterexample —
previously an unbounded coresolution computation — into bounded linear
algebra over the base field. It is both a sieve and a certificate for
the sibling counterexample campaign: any candidate with one verified
finite side is decided completely.

## 4. Frontier after this stratum

The campaign target is now: prove, from `id(_A A) = n` alone, the
`m + 1` vanishings

```text
Ext^i_{A^op}(Tr Ω^n Q, A) = 0,   1 <= i <= m + 1   (m = id Ω^n Q).
```

Free inputs available: degree `1` vanishes (torsionless); `Tr Ω^n Q ≅
(Ω^{n+2} Q)^*` sits in the infinite exact projective complex of Lemma
H; the telescope trades degree for depth; all `Y_k` (`k >= n`) are
semi-Gorenstein-projective; `id(Y_k) <= n + k - 1`.

The first wall is degree `2`: `Ext^2_{A^op}(Tr X, A) = 0` says
`X = Ω^n Q` is reflexive. Attack surfaces recorded:

- The obstruction to reflexivity is the cokernel of
  `σ: X -> X^{**}`; the AB 4-term sequence gives
  `coker(σ) ≅ Ext^2_{A^op}(Tr X, A)`, and `X^{**} = (Y_{n+1}^*-dual
  data)`; try to compute `σ` against the exact chains `(D_k)` on both
  sides.
- Nakayama-functor form: `ν = D(-)^*` sends the chains `(D_k)` to
  injective coresolution data; compare with the `ν`-acyclicity of
  deep syzygies (`L_i ν = D Ext^i(-, A)`).
- At `n = 1` reflexivity of `Ω Q` must be a theorem (P-1 closed the
  stratum via Bongartz); find the direct AB-style proof at `n = 1`
  and try to push it up.
- Sibling minimal shape (`2` vertices, Loewy `4`): run Corollary I as
  a computational experiment per candidate once the sibling thread
  supplies algebras with one verified finite side.

Dependencies: P-2 (Lemmas A, B; Zaks; duality translation); Gelinas
`depth.tex` audited items: `Σ` adjunction (line ~455, [AR96]),
`n`-torsionfree definition and low cases (497-500), tower proposition
items (i), (ii), (v) with proofs (502-545), GP characterization
(~558, [AB69, Prop. 3.8]). All other steps proved inline above.
