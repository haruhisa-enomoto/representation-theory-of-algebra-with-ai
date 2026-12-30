# Round 50: the Tor-test criterion, syzygy returns, and the exhaustive two-vertex census

Date: 2026-09-02T11:04:22+09:00
Agent: claude

Conventions as in round 49: `A = kQ/I` finite-dimensional elementary,
left modules, `v` a vertex with a loop, `e = e_v`, `f = 1-e`, `S = S_v`,
`Γ = fAf`, `U = eAf` (a right `Γ`-module, the outgoing bridge),
`V = fAe` (a left `Γ`-module, the incoming bridge),
`Φ = Af ⊗_Γ - : mod Γ -> mod A` (induction).  The Strong No Loop theorem
(Igusa--Liu--Paquette) is used in the form: `Ext_A^1(S,S) != 0` forces
`pd_A S = ∞`.

## 1. EC failure is entrance of the syzygy orbit into the left orthogonal of `S` (proved)

Put `^⊥S = { M in mod A : Ext_A^j(M,S) = 0 for all j >= 0 }` and
`T_Γ(U) = { X in mod Γ : Tor_i^Γ(U,X) = 0 for all i >= 1 }`.

Lemma 1.  `M in ^⊥S` iff the minimal projective resolution of `M` contains
no copy of `Ae`, iff `M ≅ Φ(X)` with `X = fM in T_Γ(U)`.  For such `M`,
`pd_A M = pd_Γ X`, and `Φ` restricts to an exact fully faithful functor
`T_Γ(U) -> ^⊥S` with inverse `f·`.

Proof.  `Ext^j_A(M,S) = Hom(P_j, S)` for the minimal resolution `P_•`, so
`M in ^⊥S` iff every `P_j` lies in `add(Af)`.  Then `fP_• -> fM` is a
`Γ`-projective resolution (`f·` is exact and `f(Aw) = Γe_w`), and
`P_• = Af ⊗_Γ fP_•` because `P_j in add(Af)`; exactness of `Af ⊗_Γ fP_•`
is `Tor_{>0}^Γ(Af, fM) = Tor_{>0}^Γ(U, fM) = 0` since `Af = Γ ⊕ U` as right
`Γ`-modules.  Conversely if `X in T_Γ(U)`, then `Af ⊗_Γ (Γ-resolution of X)`
is an `A`-projective resolution of `Φ(X)` in `add(Af)`.  The two resolutions
have the same length, giving `pd_A M = pd_Γ X`; full faithfulness is
`f Φ = id` on `mod Γ`.  ∎

Theorem 1.  EC fails at `v` iff some syzygy `Ω_A^m S` lies in `^⊥S`, iff
`Ω_A^m S ≅ Φ(X)` for some `m >= 1` and `X in T_Γ(U)`; such `X` has
`pd_Γ X = ∞`.

Proof.  `Ext_A^{m+j}(S,S) = Ext_A^j(Ω^m S, S)`; the last clause is Lemma 1
plus the Strong No Loop theorem.  ∎

(This is the module-theoretic content of `extension-conjecture-proof:6`,
stated for all `m` and both directions.)

## 2. The Tor-test criterion (proved)

Theorem 2.  If every `X in T_Γ(U)` has finite projective dimension over
`Γ`, then EC holds at `v`.

Proof.  Immediate from Theorem 1.  ∎

Corollary 2.1.  EC holds at `v` in each of the following cases.

- `gldim Γ < ∞` (in particular `Γ` semisimple; for two vertices, `fAf = k`).
- `Γ` is local and `U` has a direct summand isomorphic to the simple
  `Γ`-module: `Tor_1^Γ(k,X) = 0` forces `X` projective.
- `Γ` is a truncated polynomial algebra `k[t]/(t^n)` and `U` is not
  `Γ`-free: for `1 <= i, j <= n-1`, `Tor_1(Γ/t^i, Γ/t^j)` has dimension
  `min(i,j)` when `i + j <= n` and `n - max(i,j)` when `i + j > n`, never
  zero, so `T_Γ(U)` consists of free modules.
- `U` is `Γ`-projective: then `Tor_{>0}^Γ(U,V) = 0`, the derived quotient
  has bounded homology, and `extension-conjecture-proof:23` applies (or
  directly: `Tor_{>0}^Γ(U,-) = 0` makes `Φ` exact on all of `mod Γ`, and the
  round-49 bounded-corner-Tor corollary applies).

Hence every two-vertex algebra whose second corner `fAf` is uniserial
(`k` or `k[t]/(t^n)`) satisfies EC at the loop vertex.  A two-vertex
counterexample needs `dim rad(fAf)/rad^2(fAf) >= 2`, i.e. at least two
independent cycles at `w` (loops at `w` or paths through `v`), and a
bridge `U` admitting an infinite-projective-dimension Tor-orthogonal
module.

## 3. Syzygy return gives a non-nilpotent class (proved)

Theorem 3.  If `S` is a direct summand of `Ω_A^p S` for some `p >= 1`, then
`S` is a summand of `Ω^{mp} S` for all `m`, `Ext_A^{mp+j}(S,S) ⊇
Ext_A^j(S,S)` for all `m, j`, and the class `ρ in Ext_A^p(S,S) =
\underline{Hom}(Ω^p S, S)` of the split projection is non-nilpotent.

Proof.  `Ω` preserves direct summands, so `Ω^{p}` of the split projection
`π: Ω^p S -> S` is a split projection `Ω^{2p} S -> Ω^p S`, and the Yoneda
product `ρ^2` is represented by the composite split epimorphism
`Ω^{2p}S -> Ω^p S -> S`, which cannot factor through a projective because
`S` is not projective; induct.  The containment follows from
`Ext^{mp+j}(S,S) = Ext^j(Ω^{mp}S, S)`.  ∎

In particular EC holds, in all degrees when `p <= 3` (using
`Ext^{0,1,2}(S,S) != 0`).  Eventual periodicity `Ω^{p+q} S ≅ Ω^p S` is a
second recurrence mechanism; it gives EC only when some
`Ext^i(S,S)` with `p < i <= p+q` is nonzero.

## 4. Neither round-49 (a) nor Theorem 3 is exhaustive

Let `L = k[x,y]/(x^2 - y^2, xy)` over `GF(3)`: a 4-dimensional commutative
complete intersection of codimension two.  Every loop representative
`αx + βy` has nilpotency index 3 with cube in `JI + IJ` (`α^2 + β^2 != 0`
over `GF(3)`), so (a) fails; and `Ω^p k` has linear Betti growth and is
indecomposable (self-injective local), so no syzygy return occurs.  The
one-point extension `A = L[a]` with an arrow `a: 1 -> 2` and `xa = ya = 0`
is a non-local algebra with the same syzygies for `S_1`, and EC holds there
by Corollary 2.1 (`Γ = k`); intrinsically, the non-nilpotent classes are the
Eisenbud operators of the complete intersection.  So the working
conjecture (EC-strong) survives, but no single elementary mechanism covers
all cases.

## 5. Exhaustive two-vertex census over `GF(2)` (verified-computationally)

Quiver: loop `x` at `1`, `a: 1 -> 2`, `b: 2 -> 1`.  Relation menu:
quadratic `{x^2, x^2+ab, xa, bx, ba, ab}` (all subsets, redundant pairs
removed) times one optional cubic from
`{x^3, xab, abx, x^3+xab, x^3+abx, aba, bab, x^2a, bx^2, bxa}`.
Finite-dimensionality was decided exactly in the graded free algebra
(`driver.py`); QPA (python binding, port commit `d4ffd709`) computed
`Ext^i(S_1,S_j)` for `i <= 8`, the loop nilpotency index, the round-49
minimal-relation test for `x^n` (exact `GF(2)` linear algebra in the free
algebra, `worker.py`), syzygy returns `S_1 | Ω^p S_1`, and syzygy
isomorphisms `Ω^p ≅ Ω^{p+q}` for `p + q <= 8`.

| stratum | candidates | finite | (a) power relation | (b) return | (c) eventually periodic | none |
|---|---|---|---|---|---|---|
| quadratic only | 39 | 18 | 11 | 11 | 12 | 0 |
| with one cubic | 439 | 252 | 169 | 154 | 158 | 0 |

Every finite case has `Ext^i(S_1,S_1) != 0` for all `i <= 8` except one
(`(x^2+ab, ba, bxa)`, pattern `1,1,1,0,1,1,1,0,1`, period 4 with return),
and every case satisfies (a), (b), or (c).  All 28 growth cases failing (a)
return at degree 3 or 4.  In every case the corner `fAf` is `k` or
`k[t]/(t^2)` with `U` simple or free, so Corollary 2.1 already decides the
whole stratum; the census therefore calibrates the criteria rather than
testing the hard core.  Data: `results/.../ec-two-vertex-mechanisms-gf2.jsonl`.

## 6. The hard core and the next round

By Theorems 1--2 a counterexample at `v` requires a corner `Γ` with an
infinite-projective-dimension module `X` Tor-orthogonal to `U`, with `X`
embedded in `V^m ⊕ proj` (`extension-conjecture-proof:6`) and with `Ω^m S`
equal to `Φ(X)`.  The smallest candidate corners are `Γ = k[s,t]/(s^2,t^2)`
with `U ≅ Γ/(s)`, `V ≅ Γ/(t)` (Tor-independent pair).  Round 51 builds
these "Klein-four-corner" two-vertex algebras explicitly and computes
their syzygy dynamics, to find the mechanism that survives when the
Tor-test, the power-relation test, and recurrence all fail.

## Canonical implications

- Ledger: round 50; Tor-test criterion (Theorem 2) and its corollaries
  proved; syzygy-return theorem proved; EC reformulated as entrance of the
  syzygy orbit into `^⊥S = Φ(T_Γ(U))`; two-vertex census closed
  (252 finite algebras) with every case decided by Corollary 2.1.
