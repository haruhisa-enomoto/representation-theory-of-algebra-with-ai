# Torsionfreeness collapses on the right, and GSC becomes one Ext group

Date: 2026-08-01T00:14:00+09:00 (OS clock)
Thread: gorenstein-symmetry-proof, stratum P-57
Status: proved/agent, self-contained except for the cited claims

Standing hypothesis throughout: `A` is an artin algebra with
`id(_AA) = n < ∞`. "Left"/"right" are module sides; `Tr` is the
Auslander transpose, which swaps sides.

Conventions used without further comment (Auslander--Bridger; the
formulation is Ringel--Zhang's, already the thread's):

- `M` is **semi-Gorenstein-projective** (semi-GP) if `Ext^i(M,A) = 0`
  for all `i ≥ 1`.
- `M` is **`k`-torsionfree** if `Ext^i(Tr M, A) = 0` for `1 ≤ i ≤ k`,
  and **∞-torsionfree** if it is `k`-torsionfree for every `k`.
- `M` is Gorenstein-projective iff it is semi-GP **and**
  ∞-torsionfree.
- `Tr` exchanges the two halves: `M` semi-GP `⟺` `Tr M`
  ∞-torsionfree, and `M` ∞-torsionfree `⟺` `Tr M` semi-GP. Both
  read off the definitions using `Tr Tr M ≅ M` modulo projectives.

## 1. The collapse

**Lemma P57-1.** Let `id(_AA) = n < ∞` and let `W` be a f.g. RIGHT
`A`-module. Then

```text
W is n-torsionfree  ⟺  W is ∞-torsionfree.
```

*Proof.* `Tr W` is a LEFT module, so `Ext^i_{A^op}(Tr W, {}_AA) = 0`
for every `i > id(_AA) = n`. The conditions defining `k`-torsionfreeness
for `k > n` are therefore automatic, and `k`-torsionfree for `k = n`
already implies them all. ∎

This is the exact mirror of the free fact on the other side: for LEFT
modules `N`, semi-GP is the finite condition `Ext^i(N,A) = 0`,
`1 ≤ i ≤ n`, for the same reason. So under `id(_AA) = n < ∞`:

| side | semi-GP | ∞-torsionfree |
| --- | --- | --- |
| left | finite (`i ≤ n`) | infinitely many conditions |
| right | infinitely many conditions | finite (`i ≤ n`) |

Each side has exactly one cheap half of Gorenstein-projectivity. The
conjecture is the statement that the cheap half already implies the
expensive one.

**Warning (not the same statement).** "Every `n`-th syzygy right module
is `n`-torsionfree" is Auslander's `n`-Gorenstein condition, and it is
NOT free here. The ledger's free-move bullet `Ω^n(mod A) ⊆ ⊥A` is the
LEFT-side statement `Ext^i(Ω^n N, A) = Ext^{i+n}(N,A) = 0`, which is
free precisely because `Ext^{>n}(−,A)` vanishes on left modules. The
right-side analogue is equivalent to `id(A_A) ≤ n`, i.e. to the
conjecture. Do not conflate them.

## 2. The class is closed under syzygies

**Lemma P57-2 (CORRECTED 2026-08-01, see the audit below).** If `W` is
∞-torsionfree AND `Ext^1_A(W,A) = 0`, then `ΩW` is ∞-torsionfree.

*Proof.* `W` ∞-torsionfree `⟺` `G := Tr W` semi-GP. The extra
hypothesis `Ext^1_A(W,A) = 0` says exactly `ker φ_G = 0`, i.e. `G` is
TORSIONLESS, by Auslander's four-term sequence
`0 → Ext^1(Tr G,A) → G → G^{**} → Ext^2(Tr G,A) → 0`. For a
torsionless `G` the minimal left `add(A)`-approximation
`0 → G → R → ℧G → 0` is exact, `Ext^1(℧G,A) = coker(R^* → G^*) = 0`
and `Ext^i(℧G,A) ≅ Ext^{i-1}(G,A) = 0` for `i ≥ 2`, so `℧G` is
semi-GP; and `Tr ΩW ≅ ℧ Tr W`. Hence `ΩW` is ∞-torsionfree. ∎

**AUDIT (2026-08-01).** The first version of this lemma had no
`Ext^1(W,A) = 0` hypothesis and cited "the `℧`-orbit of a semi-GP
module stays semi-GP". That is FALSE without torsionlessness, and
claim 61(a) states the `℧`-recursion only for torsionless `N`. For `G`
semi-GP with `K = ker φ_G ≠ 0` the approximation `G → R` has kernel
`K`, so the exact sequence is `0 → G/K → R → ℧G → 0` and
`Ext^2(℧G, A) ≅ Ext^1(G/K, A) ≅ K^*` (Lemma P59-8), which need not
vanish. Precisely: `℧G` is semi-GP iff `K` is totally `A`-orthogonal
(Lemma P59-9). Theorem P57-3 below is UNAFFECTED — its proof is
rewritten to run on the left, where the needed torsionlessness is
supplied by the hypothesis being assumed.

Nothing here uses `id(_AA) < ∞`.

## 3. GSC is the vanishing of one Ext group on a finitely-checkable class

**Theorem P57-3.** Let `id(_AA) = n < ∞`. The following are equivalent.

1. `id(A_A) < ∞` (i.e. `GSC(A)` holds), and then `id(A_A) ≤ n`.
2. Every ∞-torsionfree right `A`-module is Gorenstein-projective.
3. Every `n`-torsionfree right `A`-module `V` satisfies
   `Ext^1_A(V, A) = 0`.

*Proof.*

(1) ⟹ (2). Under (1) `A` is Iwanaga--Gorenstein, where semi-GP,
∞-torsionfree and Gorenstein-projective coincide.

(2) ⟹ (3). By Lemma P57-1 an `n`-torsionfree `V` is ∞-torsionfree,
hence Gorenstein-projective, hence semi-GP, hence `Ext^1(V,A) = 0`.

(3) ⟹ (1). Read (3) on the left. `V` ranges over the `n`-torsionfree
right modules, i.e. (Lemma P57-1) the ∞-torsionfree ones, i.e. the
`Tr G` for `G` semi-GP left; and `Ext^1_A(Tr G, A) = ker φ_G`. So (3)
says: EVERY semi-Gorenstein-projective left module is torsionless.

Now let `G` be semi-GP. By (3) it is torsionless, so the minimal left
`add(A)`-approximation gives an exact `0 → G → R → ℧G → 0`, and `℧G`
is semi-GP (Lemma P57-2's proof). By (3) again `℧G` is torsionless,
and by induction every `℧^j G` is torsionless and semi-GP. Splicing
the resulting sequences to the right of a projective resolution of `G`
produces a totally acyclic complex of projectives with `G` as a cycle,
so `G` is Gorenstein-projective. Hence `A` is LEFT weakly Gorenstein;
by the kernel identity (claim 48) this is `GSC(A)`, and claim 53 gives
the sharp bound `id(A_A) ≤ n`. ∎

Note the induction runs on the left precisely because torsionlessness
— the thing the `℧`-recursion needs — is what (3) hands us at each
step. The right-hand phrasing cannot bootstrap on its own; that was
the flaw the audit above records.

**Corollary P57-4 (refutation certificate).** A GSC counterexample with
`id(_AA) = n` is exactly a single right module `V` with

```text
Ext^i_{A^op}(Tr V, A) = 0   for 1 ≤ i ≤ n,      (n conditions)
Ext^1_A(V, A) ≠ 0 .                             (one condition)
```

Both halves are finite computations from the minimal presentation of
`V` and the first `n+1` steps of the minimal resolution of `Tr V`. No
module needs to be tested for semi-Gorenstein-projectivity, and no
infinite tower appears.

Compare the other certificates in this thread: claim 52 needs an
obstruction tower, claim 65(d) needs the whole `Ext`-tower of a simple
plus its dual tower and only fires in the concentrated case. This one
fires on any module at all and asks for `n+1` `Ext` groups.

**Corollary P57-5 (class identity).** At `id(_AA) = n < ∞` the right-hand
classes satisfy, freely,

```text
Gorenstein-projective = semi-GP        (claim 48(a)),
∞-torsionfree         = n-torsionfree  (Lemma P57-1),
```

and `GSC(A)` says exactly that these two classes coincide. Both are
therefore descriptions of `gp(A)`; the conjecture is that the finite
description on the torsionfree side and the finite description on the
semi-GP side (which lives on the opposite side) cut out the same
subcategory.

## 4. Why this is not another formal trap

Claims 64(f) and 65(e) record two arguments that proved too much,
both detected by `Λ(q)` of Ringel--Zhang: an algebra with semi-GP
modules that are not torsionless. Test this stratum against it.

Over `Λ(q)` the module `M` with `Ext^{≥1}(M,A) = 0` and `M` not
torsionless is a LEFT semi-GP module that is not ∞-torsionfree, i.e.
`Tr M` is an ∞-torsionfree RIGHT module with `Ext^1(Tr M, A) ≠ 0`. So
`Λ(q)` violates condition (3) of Theorem P57-3 — as it must, since
`Λ(q)` is not Gorenstein. No contradiction: Lemma P57-1 is never
available for `Λ(q)`, whose `id(_AA)` is infinite. The theorem's
content is entirely in the hypothesis `id(_AA) = n < ∞`, which is what
claim 65(e) says any proof must use. Consistent.

Second check, self-injective `A`: `n = 0`, `0`-torsionfree is vacuous,
so (3) says every right module has `Ext^1(−,A) = 0` — true, `A` is
injective. Consistent.

Third check, `gldim A = g < ∞`: `n = g`, and an `n`-torsionfree module
is an `n`-th syzygy up to the usual `Tr` bookkeeping, hence projective
when `n ≥ g`; `Ext^1 = 0`. Consistent.

## 5. What is now open, in these coordinates

Prove: at `id(_AA) = n < ∞`, an `n`-torsionfree right module has no
`Ext^1` into `A`. Equivalently, by §1's table, the cheap half of
Gorenstein-projectivity on the right implies the expensive half.

Two concrete sub-questions this exposes, both new here:

- (Auslander bridge.) Auslander's `k`-Gorenstein condition — every
  `k`-th syzygy is `k`-torsionfree — is LEFT-RIGHT SYMMETRIC
  (Auslander; also Fossum--Griffith--Reiten, Auslander--Reiten
  "`k`-Gorenstein algebras and syzygy modules"; unaudited pointer).
  Under `id(_AA) = n < ∞` the conditions for `k > n` are vacuous
  (`I^k = 0`), so "`A` is `k`-Gorenstein for all `k`" is a FINITE
  condition here. A symmetric condition is exactly the kind of tool
  claim 65(e) demands: it crosses sides for free. Open: does
  `id(_AA) < ∞` plus Auslander-Gorenstein give `id(A_A) < ∞`? If yes,
  GSC reduces to the Auslander condition, which is a same-side
  statement. AUDIT THIS FIRST — the symmetry theorem is the only
  side-crossing tool in the literature that this thread has not used.
- (Minimal witness.) The `V` of Corollary P57-4 may be taken
  indecomposable, non-projective, and with `Ext^1(V,A) ≠ 0` but
  `Ext^i(Ω^{i-1}V, A)` chosen at the FIRST nonvanishing degree; the
  proof of (3) ⟹ (1) shows the whole syzygy chain of `V` stays in the
  class, so a counterexample carries an infinite family of witnesses,
  all `n`-torsionfree. Hand this to the counterexample thread with
  Corollary P52-4 and P56-4.

## 6. Overlap check, and the readable form

Run after the fact, as the thread requires. Condition (3) of Theorem
P57-3 is NOT new: `Ext^1_A(V,A) ≅ ker φ_{Tr V}` by the Auslander
four-term sequence, so (3) says "`Tr V` is torsionless for every
semi-GP left module `Tr V`", which is claim 41(3) / claim 4, already
recorded as "`A` is left weakly Gorenstein iff every `X ∈ ⊥A` is
torsionless". Theorem P57-3 is that statement in transposed
coordinates.

Additive here: Lemma P57-1 (the collapse, a right-side statement with
no left-side counterpart), Lemma P57-2, the SHAPE of Corollary P57-4
(one module, `n+1` `Ext` groups, no tower and no concentration
hypothesis — the other certificates in the thread need towers), and the
warning in §1 against reading `Ω^n(mod A) ⊆ ⊥A` on the right.

The cleanest way to say the whole thing, which is what should be
quoted:

> Let `id(_AA) = n < ∞`. Then `A` is Gorenstein if and only if every
> f.g. left module `G` with `Ext^i(G,A) = 0` for `1 ≤ i ≤ n` is
> torsionless.

Finite hypothesis (`n` conditions), single conclusion (`ker φ_G = 0`).
Everything else in this thread's kernel — reflexivity, the `℧`-tower,
`∞`-torsionfreeness — is downstream of that one embedding.
