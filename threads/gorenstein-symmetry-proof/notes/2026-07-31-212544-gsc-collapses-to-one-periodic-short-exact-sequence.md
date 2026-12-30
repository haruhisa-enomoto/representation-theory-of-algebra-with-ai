# Stratum P-45: GSC collapses to one periodic short exact sequence

Date: 2026-07-31T21:25:44+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

P-44 restated GSC at `id(_AA) < ∞` as "every acyclic complex of
projective right modules is totally acyclic". The averaging trick of
Christensen--Holm / Fu--Herzog collapses that quantifier to a SINGLE
short exact sequence. The resulting normal form is two lines long and
makes the free half and the open half visible side by side.

## 1. Source audited

Sergio Estrada, Xianhui Fu, Alina Iacob, *Totally acyclic complexes*,
J. Algebra 470 (2017) 300-319, arXiv:1603.03850v2, local TeX
`references/items/arxiv/1603.03850v2/source/arxiv-source.tex`
(fetched 2026-07-31). Locators:

- Definitions (totally acyclic, F-totally acyclic, cotorsion pairs,
  `dw`/`dg`/tilde classes, right `n`-perfect): lines 245-272.
- `A`-periodic module, averaging complex `⊕_n Σ^n A`, attribution to
  Christensen--Holm Prop 7.6 and Fu--Herzog: lines 273-292.
- **Proposition 1** (`eq.periodic`), the reduction used here: lines
  293-302; Proposition 2 (products version) 303-314.
- Theorem 1 (`A`-periodic vs `B`-periodic dévissage): 315-380.
- Proposition 3 (projective/Gorenstein-projective form): 381-392;
  Proposition 4 (injective form): 393-401; Proposition 5 (flat form,
  GF-closed): 402-408.
- Theorem 2 (left noetherian, injective side): 423-445; Theorem 3
  (left coherent, flat side): 446-466; Corollary 1 (commutative
  noetherian): 467-492.
- **Theorem 4** (left coherent + right `n`-perfect: flat-side and
  projective-side total acyclicity agree on the RIGHT): 507-536;
  Corollary 2 (commutative noetherian, finite Krull dimension,
  Iwanaga--Gorenstein): 537-565.
- Section 5, Auslander condition: 598-716; Proposition 7: 717-726;
  **Theorem 7**: 727-745.

## 2. The periodic reduction

**Proposition (EFI Prop 1).** Let `A` be a class of modules closed
under direct sums and `B` a class closed under isomorphisms and direct
summands. TFAE: (1) every cycle of every acyclic complex with all
terms in `A` lies in `B`; (2) every `A`-periodic module lies in `B`
(`M` is `A`-periodic if `0 → M → X → M → 0` is exact for some
`X ∈ A`).

Proof of the nontrivial direction: replace the acyclic complex `X` by
its averaging complex `⊕_{j∈Z} Σ^j X`, whose terms are `⊕_j X_j ∈ A`
and whose cycles all equal `Z := ⊕_j Z_j(X)`, so `Z` is `A`-periodic;
each `Z_j(X)` is a direct summand of `Z`. ∎

With `A = Proj`, `B = gp` (Gorenstein projectives — closed under sums
and summands) this converts P-44 into a statement about one short
exact sequence. Note the averaging complex is infinitely generated,
so the normal form below is about arbitrary modules.

## 3. Theorem P45-1 (periodic normal form)

Let `A` be an Artin algebra with `id(_AA) = n < ∞`. TFAE:

1. `A` is Gorenstein;
2. every `Proj`-periodic RIGHT `A`-module is Gorenstein-projective;
3. for every exact `0 → M → P → M → 0` of right `A`-modules with `P`
   projective, `Ext^1_{A^op}(M, Q) = 0` for every projective right
   module `Q`.

Free counterparts, with proofs that fit on one line each:

4. every `Proj`-periodic LEFT `A`-module is Gorenstein-projective;
5. every `Inj`-periodic RIGHT `A`-module is Gorenstein-injective.

Proofs. The one computation behind all five statements: if
`0 → M → P → M → 0` is exact with `P` projective, then
`Ext^i(P, N) = 0` for `i ≥ 1` gives

```text
Ext^i(M, N) ≅ Ext^{i+1}(M, N)   for all i ≥ 1 and every N,
```

naturally in `N`. So `Ext^{≥1}(M, N)` is a single group `Ê(N)`, and
it vanishes iff it vanishes in one high degree.

(4): for a projective LEFT module `Q`, `id(_AQ) ≤ n` (`Q` is a summand
of `A^{(I)}` and `A` is noetherian), so `Ê(Q) = Ext^{n+1}(M, Q) = 0`;
the periodic complex `⋯ → P → P → ⋯` is then totally acyclic and `M`
is its cycle. (5): dually, `Ext^i(E', M) ≅ Ext^{i+1}(E', M)` for
`i ≥ 1` and every injective right `E'` has `pd ≤ n` by (F2), so
`Ext^1(E', M) = Ext^{n+1}(E', M) = 0`.
(1) ⟹ (3): the same computation with `id(Q_A) ≤ n`.
(3) ⟺ (2): a `Proj`-periodic module with `Ext^{≥1}(M, Proj) = 0` is
the cycle of the totally acyclic complex `⋯ → P → P → ⋯`, and
conversely.
(2) ⟹ (1): by §2 every acyclic complex of projective right modules is
then totally acyclic, which is P-44 Theorem P44(2) ⟹ (1). ∎

### The whole conjecture in one line

For a `Proj`-periodic module `M`, `Ext^i(M, A)` is the same group in
every degree `i ≥ 1`. It therefore vanishes iff it vanishes in some
degree `> id(A)` — i.e. iff the coefficient module `A` has finite
injective dimension on the relevant side. On the LEFT that is the
hypothesis; on the RIGHT it is the conclusion. GSC at `id(_AA) < ∞`
is exactly this asymmetry, and nothing else.

## 4. Corollary P45-2 (a finitely generated refutation target)

If `A` has `id(_AA) < ∞` and there is a FINITELY GENERATED right
`A`-module `M` with `Ω^p M ≅ M` for some `p ≥ 1` (`M` not projective)
and `Ext^i_{A^op}(M, A) ≠ 0` for some `i ≥ 1`, then GSC fails.

Proof. Splice the periodic exact sequence
`0 → M → P_{p-1} → ⋯ → P_0 → M → 0` into an acyclic complex of
finitely generated projective right modules. If `A` were Gorenstein
this complex would be totally acyclic, forcing `Ext^{≥1}(M, A) = 0`. ∎

Contrapositive, as a positive constraint: over any algebra with
`id(_AA) < ∞`, every `Ω`-periodic finitely generated right module is
Gorenstein-projective. This is a cheap, decidable filter — periodic
syzygies are computable — and unlike the general kernel it needs no
infinite-dimensional modules. It does NOT imply GSC (the reduction of
§2 needs infinite direct sums), so it is a refutation target and a
sanity check, not a proof route.

## 5. The obstruction as a periodic cohomological functor

Fix a `Proj`-periodic right module `M` and write
`Ê(N) := Ext^1_{A^op}(M, N) ≅ Ext^{≥1}(M, N)`. Then:

- `Ê` is cohomological with period 1: every short exact sequence
  `0 → N' → N → N'' → 0` yields an exact 3-periodic sequence
  `⋯ → Ê(N') → Ê(N) → Ê(N'') → Ê(N') → ⋯`.
- `Ê(E) = 0` for `E` injective, hence `Ê(N) = 0` whenever
  `id(N_A) < ∞`, and `Ê(N) ≅ Ê(Ω^{-1}N)` for every `N`.
- `M` is Gorenstein-projective ⟺ `Ê` kills the projectives; GSC at
  `id(_AA) < ∞` ⟺ `Ê ≡ 0` on projectives for every such `M`.
- What the free half contributes: `D(A)_A` is injective with
  `pd(D(A)_A) = n` (F2), so `Ê(D(A)) = 0` and the syzygies
  `K_j = Ω^j(D(A)_A)` satisfy `K_n` projective and 3-periodic exact
  sequences `⋯ → Ê(K_{j+1}) → Ê(P_j) → Ê(K_j) → ⋯`. For `j = 0` this
  gives `Ê(K_1) ≅ Ê(P_0)`; at `n = 1` it says `Ê(d_1)` is an
  isomorphism, where `d_1 : P_1 → P_0` is the minimal projective
  presentation of `D(A)_A`. That chain of constraints is the ENTIRE
  content of `id(_AA) = n` seen by `Ê`.

So a counterexample is a periodic cohomological functor on `mod A^op`
that kills every module of finite injective dimension (in particular
all of `add D(A)`, whose members have `pd ≤ n`) but not `A_A`.

## 6. Cross-checks and verdicts on the source

- EFI Theorem 4 (507-536) applies to every Artin algebra (left
  coherent ✓; right `0`-perfect, since flat right modules over a
  perfect ring are projective ✓). It says the flat-side and
  projective-side total acyclicity conditions agree on the right —
  the arbitrary-module version of the `D`-duality step in Theorem P44
  (2) ⟺ (4). Independent confirmation, no new content.
- EFI Corollary 2 (537-565) is the commutative model of P-44: for
  commutative noetherian `R` of finite Krull dimension,
  Iwanaga--Gorenstein ⟺ acyclic = totally acyclic (ten equivalent
  forms), via Murfet--Salarian Theorem 4.27.
- EFI Theorem 7 (727-745): two-sided noetherian, finite finitistic
  flat dimension, Auslander condition ⟹ [Iwanaga--Gorenstein ⟺
  acyclic complexes of injectives are totally acyclic on BOTH sides].
  Because it needs both sides it does not close anything here; the
  right-hand side is free for us (dual of P-44(a)) and the left-hand
  side IS GSC (P44(4)). Algebras with the Auslander condition are
  already a known GSC class (claim 51(c), via `_AA ∈ G_∞(0) ⊆ G_∞(1)`).
  Verdict: no new class.
- Flag (not load-bearing): the last line of EFI's proof of Theorem 7
  derives `id(R_R) < ∞` from `id(_RR) < ∞` by citing
  [Enochs--Jenda, Proposition 9.1.6]. If that proposition is the Zaks
  equality (both sides finite ⟹ equal), the step needs instead the
  symmetric application of their Proposition 7, which requires finite
  finitistic flat dimension on the right as well. Book not held
  locally; recorded for a future audit, and used nowhere here.

## Canonical implications

- Claim 54 (new): Theorem P45-1, Corollary P45-2, the `Ê` package.
- Claim 53: the periodic form is the sharpest normal form of the P-44
  equivalence.
- Sibling thread `gorenstein-symmetry-counterexample`: Corollary
  P45-2 is a new computable filter (search `Ω`-periodic modules over
  algebras with finite left self-injective dimension).

## Frontier

1. Prove: for every exact `0 → M → P → M → 0` of right `A`-modules
   over an algebra with `id(_AA) < ∞`, `Ext^1(M, A) = 0`. This is now
   the entire conjecture. Resources not yet spent on it: the free
   left-side statement (4) for the modules `M^*`, `D(M)`, `M^+`
   derived from `M` — all of them land on the target side, so a proof
   must break that symmetry.
2. Is the finitely generated version (Corollary P45-2) provable?
   If yes it does not close GSC, but it would isolate exactly what
   infinite generation buys the counterexample.
3. Read Bazzoni--Cortés-Izurdiaga--Estrada, *Periodic modules and
   acyclic complexes* (Algebr. Represent. Theory 23 (2020) 1861-1883)
   for the current state of "periodic ⟹ nice" theorems; the
   Benson--Goodearl theorem (`Proj`-periodic flat ⟹ projective) is
   the model. A theorem of the form "`Proj`-periodic + (something
   free at `id(_AA) < ∞`) ⟹ Gorenstein-projective" would close the
   campaign.
