# Theorem: EC holds at loops with stratifying complement; the pincer

Date: 2026-08-07T23:35:30+09:00
Agent: claude

`Λ = kQ/I` elementary, `v` a vertex carrying a loop `x`,
`e = e_v`, `f = 1 - e`, `L = Λ/ΛfΛ` the local quotient.

## Lemma A (proved/agent): the loop always survives in L

In an elementary algebra, `eΛfΛe = (eΛf)(fΛe) ⊆ (eJf)(fJe) ⊆ eJ²e`:
every path `v → v` through another vertex has length at least 2.
Since a loop is an arrow, `x ∉ J²` (admissibility), so
`x̄ = x + ΛfΛ ≠ 0` and indeed `x̄ ∈ rad L \ rad²L`.  In particular
`L ≠ k`, so the simple `L`-module `S_L` has `pd_L S_L = ∞` and — `L`
being local, so every indecomposable projective is `L` with top `S_L` —

```text
Ext^i_L(S_L, S_L) ≠ 0  for ALL i >= 0.
```

## Theorem B (proved/agent modulo the standard CPS citation): stratified EC

If `ΛfΛ` is a STRATIFYING ideal (the multiplication map
`Λf ⊗_{fΛf} fΛ → ΛfΛ` is bijective and
`Tor^{fΛf}_i(Λf, fΛ) = 0` for `i > 0`), then

```text
Ext^i_Λ(S_v, S_v) ≠ 0  for all i >= 0.
```

Proof.  For a stratifying ideal, derived inflation
`D^-(Λ/ΛfΛ) → D^-(Λ)` is fully faithful (Cline--Parshall--Scott;
in the form `Ext^*_{Λ/J}(M,N) ≅ Ext^*_Λ(M,N)` for `Λ/J`-modules, as
used by Koenig--Nagase — exact locator to be filed).  Apply it to
`M = N = S_v`, an `L`-module, and use Lemma A.  ∎

EC holds at every loop vertex whose complementary idempotent is
stratifying — in the strong no-gap form, over any elementary algebra
(no symmetry, no monomiality, no special-biserial hypothesis).  This
is the campaign's first fully new EC stratum beyond the known
GSZ/LM classes.  (Consistency: over `Λ` monomial the theorem's scope
overlaps GSZ only partially — the hypotheses are genuinely different.)

## The pincer (durable)

Two proved sufficient conditions for EC at a loop vertex now stand:

1. STRATIFYING regime (Theorem B): if the quotient is derived-embedded,
   the local algebra's total non-rigidity transports up.  Here
   `Tor_i^Λ(S, L) = 0` for `i ≥ 2` (computed: `S ⊗^L_Λ ΛfΛ ≃ 0`
   because `Sf = 0` and `Λf` is projective).
2. TOR-PERSISTENT regime (round 34): if `Tor_i^Λ(S, L) ≠ 0` for
   infinitely many `i`, eventual rigidity is impossible outright.

An EC-counterexample vertex must therefore sit EXACTLY in between:
`ΛfΛ` non-stratifying (so the derived embedding fails), yet
`Tor_i^Λ(S, L)` eventually vanishing (so the failure is homologically
finite from `S`'s viewpoint).  The stratification-failure modules —
`ker/coker` of `Λf ⊗_{fΛf} fΛ → ΛfΛ` and `Tor^{fΛf}_{>0}(Λf, fΛ)` —
are now the campaign's central objects: EC reduces to showing that a
FINITE stratification failure cannot coexist with an eventually
vanishing `Tor^Λ_*(S, L)` when a loop is present.

## Queue

1. File the CPS/Koenig--Nagase source with exact locator (claim
   hygiene for Theorem B's citation).
2. Express `Tor^Λ_*(S, L)` through the failure modules (the standard
   long exact sequence / CPS spectral sequence) and run the pincer on
   the smallest non-stratifying two-vertex examples.
3. Test on a two-vertex algebra with loop and non-stratifying `f`
   (QPA): compute both `Tor^Λ_*(S, L)` and the window.

## Canonical implications

- Ledger: round 35; new theorem (stratified EC) recorded; the
  counterexample locus is pinched between the stratifying and
  Tor-persistent regimes; failure modules promoted to central objects.
