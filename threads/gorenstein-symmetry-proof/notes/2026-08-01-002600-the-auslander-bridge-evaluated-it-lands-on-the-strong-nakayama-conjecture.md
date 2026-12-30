# The Auslander bridge, evaluated: it lands on the Strong Nakayama Conjecture

Date: 2026-08-01T00:26:00+09:00 (OS clock)
Thread: gorenstein-symmetry-proof, stratum P-58
Status: proved/agent; the lead of claim 66(g) is now evaluated and it
does NOT close GSC. Recorded so nobody re-opens it as a fresh hope.

## 1. The condition

`A` artin algebra, `0 → {}_AA → I^0 → I^1 → ⋯` the minimal injective
coresolution of the LEFT regular module.

**Auslander's `k`-Gorenstein condition.** `fd(I^i) ≤ i` for
`0 ≤ i ≤ k - 1`. Auslander's theorem (unaudited pointer: Auslander,
via Fossum--Griffith--Reiten; Auslander--Reiten, "`k`-Gorenstein
algebras and syzygy modules") gives two equivalent forms and the
left-right symmetry:

```text
A is k-Gorenstein
  ⟺ grade Ext^i(M,A) ≥ i  for every f.g. M and 1 ≤ i ≤ k
  ⟺ every i-th syzygy is i-torsionfree, 1 ≤ i ≤ k
  ⟺ the same for A^op        (SYMMETRY)
```

Say `A` is **Auslander-Gorenstein** if it is `k`-Gorenstein for all `k`.

**Why it looked decisive.** Claim 65(e) says a proof of GSC must use
`id(_AA) < ∞` essentially, and the METHOD CONSTRAINT says every purely
formal route proves too much. The symmetry theorem is the one tool in
the literature that crosses sides for free. Moreover, under
`id(_AA) = n < ∞` the condition is FINITE: `I^k = 0` for `k > n`, so
all conditions above degree `n - 1` are vacuous and
"Auslander-Gorenstein" `=` "`n`-Gorenstein" here.

## 2. What it actually buys

**Lemma P58-1.** Let `id(_AA) = n < ∞` and let `A` be
Auslander-Gorenstein. Then for every f.g. RIGHT module `M` and every
`i > n`, the LEFT module `X = Ext^i_A(M, A)` is totally
`A`-orthogonal: `Ext^j_{A^op}(X, A) = 0` for every `j ≥ 0`.

*Proof.* The Auslander condition at degree `i` gives
`grade_{A^op} X ≥ i > n`, i.e. `Ext^j_{A^op}(X,A) = 0` for `j < i`, in
particular for `j ≤ n`. And `Ext^j_{A^op}(-, {}_AA) = 0` for `j > n`
because `id(_AA) = n`. The two ranges cover all `j ≥ 0`. ∎

**Theorem P58-2.** Let `id(_AA) = n < ∞` with `A` Auslander-Gorenstein.
Then

```text
id(A_A) ≤ n   ⟺   no nonzero f.g. LEFT module of the form
                  Ext^{i}_A(M,A), i > n, exists,
```

and in particular the Strong Nakayama Conjecture for LEFT modules
implies `GSC(A)` on this stratum.

*Proof.* `⟸`: by Lemma P58-1 each `Ext^i_A(M,A)`, `i > n`, is totally
`A`-orthogonal; SNC on the left forces it to be `0`; so
`Ext^{n+1}_A(M,A) = 0` for every right `M`, i.e. `id(A_A) ≤ n`. `⟹` is
Zaks. ∎

## 3. Why this is not a proof, stated plainly

The residual object is a nonzero LEFT module `X` with
`Ext^j_{A^op}(X,A) = 0` for all `j ≥ 0`. In particular `X` is
semi-Gorenstein-projective and `X^* = 0`, so `X` is not torsionless:
exactly the `Λ(q)` phenomenon (claim 49(c)), and exactly what LEFT weak
Gorensteinness — the open half (claim 48) — forbids. The bridge has
moved GSC from "left weakly Gorenstein" to "SNC on the left", which is
weaker but still open. It has not crossed the gap.

Three failed attempts to close it, recorded so they are not retried:

1. **Right-hand SNC is free (claim 64(d)) — wrong side.**
   `Ext^i_A(M,A)` for `M` right is a LEFT module. The free statement
   is about right modules. The excess degrees `i > n` only ever occur
   on the side where SNC is not free; that is the whole asymmetry.
2. **Transport by `Tr`.** With `W = Tr X` (a right module) one gets
   `Ext^1_A(W,A) ≅ ker φ_X = X` and `Ext^i_A(W,A) = 0` for `i ≥ 2`
   (using `X^* = 0`, hence `X^{**} = 0`, hence `φ_X = 0`). So `ΩW` is
   semi-GP on the RIGHT, hence Gorenstein-projective by claim 48(a).
   Dualizing `0 → W^* → P^* → B → 0` with `B = im(P^* → (ΩW)^*)` then
   returns only `W ≅ W^{**}`, i.e. `Ext^1(X,A) = Ext^2(X,A) = 0`,
   which was the hypothesis. Circular.
3. **Auslander condition applied to `W`.** `grade Ext^1(W,A) ≥ 1` says
   `Hom_{A^op}(X,A) = 0`, already known; the higher conditions are
   vacuous because `Ext^{≥2}(W,A) = 0`.

## 4. Two things the stratum does settle

**Corollary P58-3 (the symmetry theorem is not a crossing for `id`).**
Auslander's symmetry transports the GRADE conditions between sides; it
says nothing about `id`. The standard definition of an
"Auslander-Gorenstein ring" bundles the Auslander condition WITH finite
injective dimension on both sides, and Theorem P58-2 explains why the
bundling is not redundant: on the Auslander stratum, dropping one side
of the `id` hypothesis leaves exactly SNC.

**Corollary P58-4 (partial converse, free).** Claim 65(h) proves, for
`A` Gorenstein, `grade_{A^op} Ext^{e(S)}_A(S,A) ≥ 2` for every simple
`S` with `e(S) ≥ 2`. That is a fragment of the Auslander condition
DERIVED from Gorensteinness. So the two conditions are not independent:
Gorensteinness forces the Auslander condition at exactly the places
where the finite test of claim 61 is evaluated. The general implication
fails — Iwanaga-Gorenstein does not imply Auslander-Gorenstein — but on
the top-degree `Ext` of simples it holds.

## 5. Status of the lead

Downgrade claim 66(g) from "top new lead" to "evaluated, lands on SNC".
The Auslander stratum is a genuine reduction (GSC there `=` SNC-left),
so it is worth recording as a known class only if SNC-left is provable
for some family. It is NOT a route to the general conjecture.

Next in these coordinates: the criterion of Theorem P57-3 — every
`n`-torsionfree right `V` has `Ext^1_A(V,A) = 0` — is untouched by this
stratum and remains the cheapest open form.
