# Stratum P-6: top defect never vanishes; GSC becomes a syzygy-staircase exclusion

> Scope update (2026-09-09): the [canonical tilting completion](2026-09-09-020650-canonical-tilting-completion-excludes-the-equality-staircase.md)
> proves that pd Z_j≤j, j≥pd DA, forces Gorenstein symmetry.
> Thus the hypothetical whole-module equality staircase discussed below
> cannot occur. The conditional construction from an individual low-pd
> summand alongside high-pd summands remains valid. Historical numbering
> is retained in this note.

Date: 2026-07-24T12:40:30+09:00
Agent: claude

Standing hypothesis and notation as in P-2..P-5: `id(_A A) = n >= 1`,
`Q = _A D(A)`, `Y_k = Ω^k Q` along the fixed minimal projective
resolution `P_•` of `Q`, `X = Y_n`, `m = id(X)`,
`γ^i = Ext^i_A(D(A), A)`. Convention `id(0) = -∞`.

## 1. Two elementary top lemmas

**Lemma T1 (top-Ext).** If `pd M = d < ∞` (over any artin algebra
`Λ`), then `Ext^d_Λ(M, Λ) ≠ 0`.

Proof. If `Ext^d(M, Λ) = 0`, then for any `N` take a free cover
`0 -> K -> F -> N -> 0`: the segment
`Ext^d(M, F) -> Ext^d(M, N) -> Ext^{d+1}(M, K) = 0` (using
`pd M = d`) shows `Ext^d(M, N) = 0` (`Ext^d(M, F)` is a finite sum
of `Ext^d(M, Λ) = 0`). Then `pd M < d`, contradiction. QED

**Lemma T2 (cogenerator detects top id).** If `id(_Λ N) = e < ∞`,
then `Ext^e_Λ(D(Λ), N) ≠ 0`.

Proof. If `Ext^e(D(Λ), N) = 0`, embed any `M` as
`0 -> M -> D(Λ)^r -> C -> 0` (`D(Λ)` is an injective cogenerator,
all modules finitely generated). The segment
`Ext^e(D(Λ)^r, N) -> Ext^e(M, N) -> Ext^{e+1}(C, N) = 0` (using
`id N = e`) gives `Ext^e(M, N) = 0` for every `M`, so `id N < e`,
contradiction. QED

Consequence of T1 for `⊥A`-modules: any `M ∈ ⊥A` has
`pd M ∈ {0, ∞}`. In particular `X` nonprojective implies
`pd X = ∞` and `Ω^k X ≠ 0` for all `k`.

## 2. Theorem O: the top defect never vanishes — claim 9 corrected

**Defect symmetry (classical).** The duality `D` gives
`Ext^i_A(M, N) ≅ Ext^i_{A^op}(DN, DM)`; with `M = _A D(A)`,
`N = _A A` this reads

```text
γ^i = Ext^i_A(D(A), A) ≅ Ext^i_{A^op}(D(A), A).
```

The defect sequence is left-right symmetric.

**Theorem O.** If `id(_A A) = n >= 1`, then `γ^n ≠ 0`.

Proof. `pd(D(A)_A) = id(_A A) = n`, so Lemma T1 over `A^op` gives
`Ext^n_{A^op}(D(A), A) ≠ 0`; conclude by defect symmetry. QED

**Correction to claim 9.** Theorem N (P-5) is true as an
implication but its hypothesis `[id(_A A) = n >= 1, γ^{1..n} = 0]`
is *unsatisfiable*: Theorem O forces `γ^n ≠ 0`. Consequences:

- Consequence (b) of claim 9 — the certified counterexample
  signature via defect vanishing — is dead: that signature class is
  empty over every field. The sibling-ledger hunt line is retracted
  this stratum (replaced by the live signature of section 4).
- Consequence (a) is strengthened and de-conditionalized: *every*
  algebra with one finite self-injective dimension `n >= 1` (not
  just Gorenstein ones) has `γ^n ≠ 0`.
- The windowed Tachikawa statement in the finite-`id` regime is now
  a theorem outright, with the vanishing pinned at the top: it
  needs no GSC input.
- The P-5 mandate "any proof must use `γ ≠ 0`" is discharged: the
  resource is unconditionally available, concentrated in degree
  `n`.

## 3. The persistent class: st-End(X) in every top corner

**Lemma P1.** For `X = Ω^n Q` and every `j >= n + 1`:

```text
st-End(X) ≅ Ext^1_A(X, Y_{n+1}) ≅ Ext^j_A(Q, Y_j).
```

Proof. `X ∈ ⊥A` (`Ext^i(X, A) = γ^{n+i} = 0`, `i >= 1`). Lemma L
(P-5) with `U = V = X`: `st-End(X) ≅ Ext^1(X, ΩX)` and
`ΩX = Y_{n+1}` (minimal resolution). Second-argument ladder: from
`0 -> Y_{j+1} -> P_j -> Y_j -> 0` and `Ext^i(X, P_j) = 0` for all
`i >= 1` (again `X ∈ ⊥A`), `Ext^i(X, Y_j) ≅ Ext^{i+1}(X, Y_{j+1})`
for all `i >= 1`, so `Ext^1(X, Y_{n+1}) ≅ Ext^{1+t}(X, Y_{n+1+t})`.
First-argument shift: `Ext^{1+t}(Ω^n Q, Y_j) ≅ Ext^{n+1+t}(Q, Y_j)`.
Set `j = n + 1 + t`. QED

So one fixed group — `st-End(X)`, whose nonvanishing is exactly
"`X` nonprojective", i.e. exactly `id(A_A) = ∞` (Theorem C) — sits
as the diagonal `Ext^j(Q, Y_j)` for every `j > n`.

## 4. Theorem P: the staircase dichotomy

**Theorem P.** Let `id(_A A) = n >= 1`. Then:

```text
id(A_A) < ∞   <=>   id(Ω^j Q) < j for some j >= n.
```

Moreover, if `id(A_A) = ∞` (i.e. `X` nonprojective), then

```text
id(Ω^j Q) >= j for all j >= n,   and if additionally m = n:
id(Ω^j Q) = j exactly, for all j >= n.
```

(Upper bound in general: `id(Ω^j Q) <= j + n - 1`, Lemma B.)

Proof. (<=) If `id(Y_j) < j` for some `j >= n`: for `j = n` this is
`m <= n - 1`, Theorem D, giving `id(A_A) = n`. For `j >= n + 1`,
Lemma P1 gives `st-End(X) ≅ Ext^j(Q, Y_j) = 0` since the degree `j`
exceeds `id(Y_j)`; so `X` is projective and Theorem C gives
`id(A_A) = n`.

(=>) If `id(A_A) < ∞` then `X` is projective (Theorem C), so
`Y_{n+1} = ΩX = 0` and `id(Y_{n+1}) = -∞ < n + 1`.

Now let `id(A_A) = ∞`, so `X` is nonprojective and
`st-End(X) ≠ 0`. For `j >= n + 1`: `Ext^j(Q, Y_j) ≠ 0` (Lemma P1)
forces `id(Y_j) >= j`. For `j = n`: `m <= n - 1` would contradict
Theorem D. So `id(Y_j) >= j` for all `j >= n`.

If moreover `m = n`, induct with `e_k := id(Y_{n+k})`: `e_0 = n`,
and `0 -> Y_{n+k} -> P_{n+k-1} -> Y_{n+k-1} -> 0` gives
`e_k <= max(id P, e_{k-1} + 1) = e_{k-1} + 1` (since
`e_{k-1} >= n >= id P`); with the lower bound, `e_k = n + k`. QED

**Corollary P2 (sub-target (A) resolved at every n).** Under the
standing hypothesis:

1. If `m >= n + 1`, then `id(A_A) = ∞`. (Direct proof: Lemma T2
   gives `Ext^m(Q, Y_n) ≠ 0`; the ladder of Lemma P1's proof in
   degrees `>= n + 1` transports it to
   `Ext^{n+1}(Q, Y_{2n+1-m}) ≠ 0` with `2n + 1 - m ∈ [2, n]`, a
   grand-form member (Theorem M), which must vanish when
   `id(A_A) < ∞`.)
2. If `m = n`, all (A)-members vanish automatically:
   `Ext^{n+1}(Q, Y_j) ≅ Ext^{2n+1-j}(Q, Y_n) = 0` for
   `2 <= j <= n` since `2n + 1 - j > n = id(Y_n)`.
3. Hence sub-target (A) of P-4 holds if and only if `m <= n`; its
   failure (`m >= n + 1`) already certifies `id(A_A) = ∞`.

**Live certified counterexample signature (replaces the dead
claim-9 signature).** Any algebra with

```text
id(_A A) = n >= 2   and   id(Ω^n D(A)) >= n + 1
```

IS a GSC counterexample (Corollary P2.1 supplies the infinite side;
no further certification). Both quantities are finite computations:
the coresolution of `Ω^n D(A)` terminates within `2n - 1` steps
(Lemma B). At `n = 2`: `id(_A A) = 2` and `id(Ω^2 D(A)) = 3`.

## 5. Consequences and consistency checks

1. **Known reduction reproved (Findim).** A counterexample's
   modules `Y_j` (`j >= n`) have finite injective dimensions
   `>= j`, unbounded. Dually `Z_j := D(Y_j)` — exactly the `j`-th
   cosyzygy of `A_A` along its minimal injective coresolution —
   has `pd Z_j = id Y_j >= j`. So a counterexample forces
   `Findim(A^op) = ∞`, witnessed by the cosyzygies of `A_A`
   themselves. Contrapositive: `Findim(A^op) < ∞ =>` GSC-direction
   for `A` — the classical finitistic-dimension reduction, now with
   an elementary self-contained proof and an explicit witness
   family.
2. **Representation-finite reproved.** The staircase needs
   indecomposables of finite injective dimension `>= j` for every
   `j`, hence infinitely many nonisomorphic indecomposables. So
   rep-finite algebras (more generally: algebras whose
   finite-`id` indecomposables have bounded `id`) satisfy the
   GSC-direction.
3. **`n = 1` cross-check.** At `n = 1` the staircase forces
   `id(Ω^j Q) = j` for all `j >= 1` (window `[j, j]` — Lemma B
   ceiling equals floor). P-1 proved no such algebra exists;
   consistent, and P-1 stays the stronger statement at `n = 1`.
4. **Gorenstein consistency.** If `id(A_A) < ∞` then `X` is
   projective and `id(Y_j) = -∞` (`Y_j = 0`) for `j > n`: the
   condition `id(Ω^j Q) < j` holds at every `j > n`, as the
   theorem demands.

## 6. Frontier after this stratum

The open kernel of the GSC-direction is now a single exclusion:

```text
(Staircase) No algebra has id(_A A) = n >= 2 and
            id(Ω^j D(A)) >= j for all j >= n.
```

Equivalently (dual form): no algebra has `pd(D(A)_A) = n >= 2`
whose cosyzygies `Z_j = coΩ^j(A_A)` satisfy `pd Z_j >= j` for all
`j >= n`. All of P-2..P-5's forms collapse to this; sub-target (A)
is closed (Corollary P2), and the tautology-guard band is now the
statement that the staircase, if it starts, never descends.

Candidate tools for P-7:

- Route S/T at `n = 2` on the staircase profile: `m = n = 2` means
  `id(Ω^2 Q) = 2`; the three-term structure may admit a
  Bongartz-style completion argument as in P-1.
- The persistent class: one nonzero element of `st-End(X)` is
  realized as a top `Ext^j(Q, Y_j)`-class for every `j`; top-`Ext`
  classes are detected on socles/simples — a uniform simple-module
  witness along the tower may be extractable, feeding a
  Nakayama-style counting contradiction.
- Igusa--Todorov functions on the cosyzygy family `{Z_j}` (each an
  extension of `Z_{j+1}`-side by `add D(A)`); parked: no uniform
  bound known.

Dependencies: P-2 (Theorems C, D, Lemma B), P-4 (Theorem K
statement of (A)), P-5 (Lemma L, Theorem M); Lemmas T1, T2, P1 and
Theorems O, P, Corollary P2 proved inline; claim 9 corrected here.
