# Stratum P-43: the obstruction tower lives in the right infinite-syzygy category

Date: 2026-07-31T20:59:07+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

P-42 showed that at `id(_AA) = n < ∞` GSC is exactly the collapse
`Ω^∞(mod A^op) = gp(A^op)` of the RIGHT infinite-syzygy tower. This
stratum locates the obstruction inside that tower explicitly, proves
an id-free half of the collapse criterion, and records the resulting
two-sided sandwich picture.

Notation as in P-41/P-42. `K_i` denotes the terms of the dual complex
of a semi-Gorenstein-projective module (Lemma RZ0).

## 1. Lemma P43-1 (id-free): the dual complex of a semi-GP module
   consists of infinite syzygies

Let `X ∈ ⊥(_AA)` be semi-Gorenstein-projective, `P_• → X` a projective
resolution, `K_0 = X^*` and `K_i = ker(P_i^* → P_{i+1}^*)` for
`i ≥ 1`. Then every `K_i` is an infinite syzygy right module:

```text
K_i ∈ Ω^∞(mod A^op)   for all i ≥ 0.
```

In particular `X^* ∈ Ω^∞(mod A^op)` and, for every `j ≥ 0`,
`Tr(Ω^j X) ≅ K_{j+2} ∈ Ω^∞(mod A^op)`. No hypothesis on `id` is used.

Proof. `Ext^{≥1}(X, A) = 0` makes the dual complex
`0 → X^* → P_0^* → P_1^* → ⋯` exact (Lemma RZ0), so
`K_{i+1} = im(P_i^* → P_{i+1}^*)` and each
`0 → K_i → P_i^* → K_{i+1} → 0` is exact with `P_i^*` projective.
Hence `K_i ≅ Ω^m(K_{i+m})` up to projective summands for every
`m ≥ 0`, i.e. `K_i` is an `m`-th syzygy for every `m`. The
identification `K_{j+2} ≅ Tr(Ω^j X)` is Lemma RZ0, and `Ω^∞` is closed
under projective summands. ∎

Combining with the Ext-computation of Lemma RZ0: if `t(X) ≠ 0` then
for every `j ≥ 0` the module `W_j := Tr(Ω^j X)` satisfies

```text
W_j ∈ Ω^∞(mod A^op),   Ext^{1..j}(W_j, A) = 0,   Ext^{j+1}(W_j, A) ≅ t(X) ≠ 0.
```

So the failure of GSC is not merely *detected* by the right
infinite-syzygy category (P-42); the whole obstruction tower already
lies inside it, with one fixed obstruction space `t(X)` re-appearing
at every depth.

### Corollary P43-2 (id-free half of the collapse criterion)

If `Ω^∞(mod A^op) = gp(A^op)` then `A` is left weakly Gorenstein.

Proof. Let `X ∈ ⊥(_AA)`. By Lemma P43-1, `Tr X = K_2 ∈ Ω^∞(mod A^op)
= gp(A^op)`, hence `X ≅ Tr(Tr X)` is Gorenstein-projective. ∎

At `id(_AA) < ∞` the converse holds as well (Theorem P42-1), so both
are then equivalent to GSC. Without the id hypothesis only this
direction is available — consistent with the `Λ(q)` obstruction of
claim 49(c).

### Corollary P43-3 (sharpened gap criterion)

Claim 48(d) / Corollary RZ4 may be restricted to infinite syzygies:
if for some `N ≥ 1` every right module `W ∈ Ω^∞(mod A^op)` with
`Ext^{1..N}(W, A) = 0` also has `Ext^{N+1}(W, A) = 0`, then every
algebra with `id(_AA) < ∞` is Gorenstein. The witness `W_N` supplied
by Lemma P43-1 is an infinite syzygy, so the smaller quantifier still
catches it.

## 2. The left tower collapses for free

**Proposition P43-4.** Let `id(_AA) = n < ∞`. Then

```text
Ω^∞(mod A) = gp(A)      (LEFT modules).
```

Proof. `⊆`: if `X ∈ Ω^∞(mod A)` write `X = Ω^k Y` with `k > n`; then
`Ext^i(X, A) ≅ Ext^{i+k}(Y, A) = 0` for `i ≥ 1`, so
`Ω^∞(mod A) ⊆ ⊥(_AA)`. By (F3) (P-42, from [HI, Theorem 3.4] applied
to the free condition `A_A ∈ G_∞(n)^op`) we also have
`Ω^∞(mod A) = T(mod A)`. Auslander--Bridger: `gp(A) = ⊥(_AA) ∩ T(mod A)`.
Hence `Ω^∞(mod A) ⊆ gp(A)`; the reverse inclusion is automatic. ∎

(Leaf: [HI, Theorem 3.4], not audited locally. The first inclusion is
unconditional.)

## 3. The sandwich picture

At `id(_AA) = n < ∞`, on each side there is a chain
`gp ⊆ Ω^∞ ⊆ ⊥`, and exactly one of the two inclusions is free — on
opposite sides:

```text
LEFT   gp(A)     =  Ω^∞(mod A)      ⊆  ⊥(_AA)        (equality free, P43-4)
RIGHT  gp(A^op)  ⊆  Ω^∞(mod A^op)   ⊆  ⊥(A_A) = gp(A^op)   (right equality free, F1)
```

GSC is the missing inclusion, on either side:

- LEFT form: `⊥(_AA) ⊆ Ω^∞(mod A)` — every semi-Gorenstein-projective
  left module is an infinite syzygy (claim 50(11));
- RIGHT form: `Ω^∞(mod A^op) ⊆ ⊥(A_A)` — every infinite-syzygy right
  module is semi-Gorenstein-projective (Theorem P42-1(4)).

The two are transposes of one another: Lemma P43-1 sends a left
witness `X ∈ ⊥(_AA) \ gp(A)` to a right witness
`Tr X ∈ Ω^∞(mod A^op) \ ⊥(A_A)`, and `Tr` sends a right witness back
by Corollary P43-2. The free half of the picture (`⊥(A_A) = gp(A^op)`
and `Ω^∞(mod A) = gp(A)`) says the *crossed* pair of inclusions costs
nothing; the campaign target is the uncrossed pair, in either of the
two equivalent forms.

## 4. What this changes for the attack

The right-hand form is the better-supplied one and now has an
explicit witness family. A proof must show: at `id(_AA) = n < ∞`, no
infinite-syzygy right module has its first nonvanishing positive Ext
into `A` in degree `> N` for a uniform `N` (then `id(A_A) ≤ n + N` by
Theorem P42-1). Facts available for that:

- `W ∈ Ω^∞(mod A^op)` is torsionless, so `Hom(W, A) ≠ 0` for `W ≠ 0`:
  only the POSITIVE degrees are at stake.
- Every indecomposable injective right module has `pd ≤ n` (F2) —
  this is exactly what Huang's Lemma 4.1 consumes, so no further
  input is needed on that side.
- On a counterexample, no syzygy `Ω^j X` of a non-Gorenstein-projective
  `X ∈ ⊥(_AA)` is an infinite syzygy (else `Ω^j X ∈ gp(A)` by P43-4
  and then `X ∈ gp(A)`, since `X ∈ ⊥(_AA)` lets one lift Gorenstein-
  projectivity along `0 → Ω^{j}X → P → Ω^{j-1}X → 0`). So the
  syzygy-depth function `d(j) = sup{k : Ω^j X ∈ Ω^k(mod A)}` is
  finite for every `j` while `d(j+1) ≥ d(j) + 1`: a counterexample
  carries an unbounded but everywhere-finite depth function on the
  left, mirroring the unbounded finite Ext-depth on the right.

## Canonical implications

- Claim 52 (new): Lemma P43-1, Corollaries P43-2, P43-3,
  Proposition P43-4, and the sandwich picture.
- Claim 48(d): quantifier may be restricted to `Ω^∞(mod A^op)`.
- Claim 50: (11) now reads as the left form of the missing inclusion,
  with `Ω^∞(mod A) = gp(A)` free.

## Frontier

1. Bound the positive Ext-depth of infinite-syzygy right modules at
   `id(_AA) < ∞`. Equivalent to GSC by Theorem P42-1, so this is the
   target, not a lemma — but it is now a statement about ONE
   subcategory with a known witness family.
2. Is `Ω^∞(mod A^op) = gp(A^op)` (right tower collapse) studied in the
   literature id-free? Auslander--Reiten, *Syzygy modules for
   Noetherian rings* (J. Algebra 183 (1996) 167-185) is the natural
   source; it is cited by Huang as [AR2] for exactly this circle
   (`Ω^∞ = T` under `G_∞(1)`). Not held locally; try to fetch.
3. Cross the depth function `d(j)` of §4 with the `Ω℧`-quiver
   dictionary of Ringel--Zhang section 4 (lines 978-1042, still
   unread) — the quiver is designed to record precisely this kind of
   depth data.
