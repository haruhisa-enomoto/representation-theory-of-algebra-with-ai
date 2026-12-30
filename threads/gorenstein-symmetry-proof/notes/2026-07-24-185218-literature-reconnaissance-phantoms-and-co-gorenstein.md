# Stratum P-7: literature reconnaissance — phantoms kill rank-only Route S; co-Gorenstein audit

Date: 2026-07-24T18:52:18+09:00
Agent: claude

Bounded stratum: four literature questions raised by the P-6 frontier,
answered by web search plus two ingested references. No new mathematics
proved here; two strategy verdicts and one imported squeeze tool.

## 1. Question list and verdicts

1. Is a full-rank presilting complex automatically silting (Normal
   form C shortcut)? — **No** (section 2).
2. Does the co-Gorenstein literature contain the claim-13 staircase
   criterion or machinery for it? — **No criterion found; one
   symmetric window theorem imported** (section 3).
3. Status of `id <= domdim => selfinjective`-type results in the
   finite-`id` regime? — **Assembled from the co-Gorenstein note:
   Nakayama conjecture holds when `id(Λ_Λ) < ∞`** (section 3).
4. Any published algebra with the claim-12 live signature
   (`id(_A A) = n`, `id(Ω^n D(A)) >= n + 1`)? — none surfaced in the
   searches run; unresolved negative, left to the sibling thread.

## 2. Route S verdict: phantoms — rank counting cannot detect silting

arXiv:2304.08417 (2023, building on J. Krah's example on smooth
rational surfaces): there is a finite-dimensional `ℂ`-algebra `A` of
**finite global dimension** whose `D^b(A)` contains an admissible
subcategory `𝒫 ≠ 0` with `K_0(𝒫) = 0` — a phantom. Consequences
recorded there: presilting objects that cannot be completed to
silting.

Campaign consequence. The Grothendieck group cannot see `𝒫`, so an
object can generate a proper thick subcategory while having full
`K_0`-rank: **"presilting + `|σ| = n(A)` ⟹ silting" is false in
general**. Normal form C (the `(n+1)`-term presilting complex
`P_•(D(A))` of full rank `n(A)`) therefore cannot be closed by rank
bookkeeping; any Route S proof must use the special feature that the
homology of our complex is the injective cogenerator (plus, per
claim 11, the nonvanishing top defect). Note the phantom algebra has
`gldim < ∞`, so it satisfies GSC and poses no counterexample risk;
it only blocks the generic completion strategy. Silting-discrete
categories do satisfy Bongartz-type completion (2-term case
classical), matching P-1's success at `id <= 1` and the wall at
`id = 2`.

Ingested for possible later audit: arXiv:2402.13356 "Fishing for
complements" (2024; completability criteria, completion relative to
a chosen silting object; `references/items/arxiv/2402.13356v2/`,
unaudited).

## 3. Co-Gorenstein audit (Kvamme--Marczinzik, arXiv:1805.00274)

Ingested: `references/items/arxiv/1805.00274v2/` (source tex) and
derivative `references/derived/text/kvamme-marczinzik-co-gorenstein-2018.txt`
(line locators below refer to the derivative).

- Definition (lines 674-679): `Λ` right Co-Gorenstein iff
  `Ω^∞(mod-Λ) ⊆ ⊥Λ` iff `Ω^∞(mod-Λ) = GP(mod-Λ)`.
- Proposition 21(ii) (lines 764-782): `id(Λ_Λ) = s < ∞` implies `Λ`
  right Co-Gorenstein, by the dimension shift
  `Ext^i(M, Λ) ≅ Ext^{i+s}(K, Λ) = 0` for `M ∈ Ω^∞`. (Same free
  move as our `Ω^n(mod A) ⊆ ⊥A`.)
- Proposition 18(ii) (lines 741-758): `domdim Λ = ∞` + right
  Co-Gorenstein imply `Λ` selfinjective (the cokernel of the
  injective envelope lands in `Ω^∞ ∩ ⊥Λ`, forcing the envelope to
  split). Assembled corollary (18(ii) + 21(ii)): **the Nakayama
  conjecture holds for algebras with `id(Λ_Λ) < ∞`** — tangent to
  GSC, recorded for the map.
- Theorem 16 (lines 723-727, citing Auslander--Reiten, *Syzygy
  modules for Noetherian rings*, J. Algebra 183 (1996), Theorem
  4.7): `Ω^k(mod-Λ)` extension-closed for `1 <= k <= n` iff
  `id P_k(DΛ) <= k + 1` for `0 <= k < n`.
- Theorem 17 (lines 732-735, citing Fossum--Griffith--Reiten, LNM
  456 (1975), Theorem 3.7): for every `n`:
  `id P_k(DΛ) <= k` for all `k < n` **iff** `pd I^k(Λ) <= k` for
  all `k < n`. This is the left-right symmetric Auslander-condition
  window — the precise locator behind claim 10's `[FGR]` citation.

Mechanism comparison. The co-Gorenstein splitting mechanism operates
on cosyzygies lying in `Ω^∞` (infinite-`pd` world). Staircase
cosyzygies `Z_j = D(Ω^j Q)` have *finite* `pd = j`, so the two
mechanisms are disjoint; no import kills the staircase directly.

Imported squeeze tool for P-8: by FGR75 the Auslander window
condition holds on the left up to length `n` iff it holds on the
right up to the same length. Claim 10 (GSC for all-`k`-Gorenstein
algebras) plus `id(_A A) = n` reduces the all-`k` condition to the
finite list `pd I_j(_A A) <= j` for `j <= n`. So a staircase
algebra must have some `j_0 <= n` with `pd I_{j_0}(_A A) > j_0`,
and by FGR75 symmetry the window failure is mirrored on the other
side at the same length. The failure position `j_0` is a discrete
invariant to play against the staircase rigidity.

## 4. Search verdict on the staircase criterion

No published statement of claim 13 (`id(A_A) < ∞` iff
`id(Ω^j D(A)) < j` for some `j >= n`, under `id(_A A) = n`) was
found in the searches run (queries around cosyzygy `pd` criteria,
co-Gorenstein, Marczinzik--Kvamme circle). Status proved/agent
stands; novelty is plausible but not certified — the campaign goal
is the proof, not priority.

Sources (web): arXiv:2304.08417 (phantom), arXiv:2402.13356
(fishing for complements), arXiv:1805.00274 (co-Gorenstein),
arXiv:1911.02325 (Ω^n-finite, CoGC chain GNC ⟹ CoGC ⟹ NC).

## 5. Frontier after this stratum

Back to theory (P-8): the `n = 2` exact staircase with two new
inputs — (a) the Auslander-window failure position `j_0 <= n - 1`
(FGR75-symmetric on both sides) as a discrete invariant; (b) any
silting-style argument must consume homology-injectivity, not rank.
Priority attack: on a staircase algebra with `id(_A A) = 2`, locate
`j_0` (`pd I_{j_0}` too big) and cross it with claim 11
(`γ^2 ≠ 0`) and the staircase `pd Z_j = j` to squeeze the minimal
injective coresolution of `A_A` at its start.

Dependencies: P-6 (frontier), claim 10 (AR94), claim 11; web
sources and ingested references above.
