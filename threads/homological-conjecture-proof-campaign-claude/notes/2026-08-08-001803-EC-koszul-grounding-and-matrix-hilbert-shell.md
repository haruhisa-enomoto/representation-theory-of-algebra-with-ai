# (EC-Koszul): one-vertex theorem, matrix-Hilbert shell, two-sided rigidity

Date: 2026-08-08T00:18:03+09:00
Agent: claude

Target (round 42): a finite-dimensional Koszul algebra `Λ = kQ/(R)`
with a loop at `v` has `dim_k e_v E e_v = ∞`, `E = Ext_Λ(⊕S, ⊕S)`
the (quadratic-dual) Ext-algebra. Graded EC on the Koszul stratum.

## Theorem (one vertex, proved)

If `Λ` is local graded quadratic finite-dimensional Koszul with
`Λ₁ ≠ 0`, then `E` is infinite-dimensional. Proof: Koszulness gives
`H_E(t)·H_Λ(−t) = 1`. `H_Λ(−t)` is a polynomial (finite dimension).
If `E` were finite-dimensional, `H_E(t)` would be a polynomial too,
and two polynomials with product 1 in `ℤ[t]` are units: constants.
So `H_Λ = 1`, contradicting `Λ₁ ≠ 0`. ∎ (Subsumed by classical
no-loop facts, recorded as the grounding case: the corner claim IS
the global claim when `r = 1`.)

## The matrix-Hilbert shell (`r` vertices)

Koszul duality gives the matrix identity `H_E(t) · H_Λ(−t) = I`
(`r×r` matrices of series; entries `(H_Λ)_{uw}` = graded dims of
`e_uΛe_w`). Write `P(t) = H_Λ(−t) = I − At + Bt² − ⋯` (polynomial,
`A` = arrow-count matrix, `A_{vv} ≥ 1` loop). Then (EC-Koszul) is
IMPLIED by the numerical statement:

```text
(POS): no r×r matrix polynomial P, P(0) = I, alternating-sign
entrywise (coming from H_Λ ≥ 0), with Q := P^{-1} entrywise
coefficient-nonnegative, A_vv ≥ 1, and Q_vv a POLYNOMIAL.
```

Findings (hand computation, exact):

- The corner conditions alone do NOT self-contradict: for `r = 2`,
  `Q₁₁ = 1 + t`, `A = [[1,a],[b,c]]`, `B = [[1+ab, β],[γ, δ]]`, the
  `t³`- and `t⁴`-corner equations reduce to `abc = 1 + aγ + bβ` and
  `δ = (1+β)(1+γ) + 1` — a consistent nonneg family. Hilbert
  bookkeeping restricted to the corner cannot prove (EC-Koszul).
- Entrywise positivity BITES elsewhere: the simplest member
  `a = b = c = 1, β = γ = 0, δ = 2` fails at `t⁴`: the coefficient
  matrix is `[[0,−4],[−4,0]]` — the off-corner entries of `H_E` go
  negative. The battleground for (POS) is positivity of the FULL
  inverse, not the corner.
- (POS) may still be false while (EC-Koszul) is true — Koszulness of
  an actual algebra is more than a nonneg inverse series (the
  quadratic-dual must exist as a ring). Both tracks stay open:
  numerical (prove (POS) or find its extremal solutions) and
  structural (corner pairing in the Koszul complex).

## Two-sided rigidity: the correct picture of the conjecture

For ANY finite-dimensional Koszul `Λ`: `Ext_E(T_v, T_v) ≅ e_vΛe_v`
is FINITE-dimensional at every vertex — i.e. over the Koszul dual
`E` (usually infinite-dimensional), every vertex is "eventually
rigid", and `v` carries a loop `η`. So eventually-rigid loop
vertices are ABUNDANT — on infinite-dimensional algebras. The
trivial example is `Λ = k[x]/x²`, `E = k[x]`: the simple over `k[x]`
has window `{0,1}` with `Ext¹ ≠ 0`. EC says exactly that this
phenomenon FORCES infinite dimension: finiteness of the ambient
algebra is the whole content, matching round 41 (`B₀` is the
A∞-shadow of a legal `E`-side object; realizability = living on the
finite side of the duality).

## Canonical implications

- Ledger: round 43; (EC-Koszul) grounded — one-vertex case proved,
  matrix-Hilbert reduction (POS) formulated with exact first
  constraints computed, corner-only bookkeeping shown insufficient,
  and the two-sided rigidity picture recorded. Next: the positivity
  structure of `P^{-1}` (Perron-style argument on the off-corner
  growth) or the Koszul-complex corner pairing.
