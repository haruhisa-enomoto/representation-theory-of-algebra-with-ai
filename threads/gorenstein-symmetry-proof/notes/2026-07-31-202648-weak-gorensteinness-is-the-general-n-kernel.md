# Stratum P-41: weak Gorensteinness is the whole kernel at every n

Date: 2026-07-31T20:26:48+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

Claim 41 (P-33) put the `n = 2` kernel in its final campaign form: GSC
at `id(_A A) = 2` holds iff every semi-Gorenstein-projective left
module is torsionless. That note carried a literature flag ("the
inclusion `⊥A ⊆ Sub(A)` ... may be classical; not audited"). This
stratum discharges the flag against the local Ringel--Zhang source and
finds that the criterion is (i) **id-free** as an equivalence with weak
Gorensteinness, hence (ii) valid at **every** `n`, not only `n = 2`.
It also imports four new known classes and pins the campaign's kernel
to a named open question in the literature.

Setting and notation as in the thread: `A` a finite-dimensional
algebra over a field (an artin algebra suffices throughout),
`Q = _A D(A)`, `⊥A = {X ∈ A-mod : Ext^{≥1}(X, _AA) = 0}` (the
*semi-Gorenstein-projective* left modules in Ringel--Zhang's
terminology), `gp(A)` the Gorenstein-projective left modules, `Tr` the
Auslander transpose, `t(M) = ker(φ_M : M → M^{**})`. `A` is *left
weakly Gorenstein* iff `⊥A = gp(A)`; *right weakly Gorenstein* iff
`A^op` is left weakly Gorenstein.

## 1. Audit of the source

Source: Ringel--Zhang, *Gorenstein-projective and semi-Gorenstein-projective
modules*, arXiv:1808.01809v2, local TeX
`references/items/arxiv/1808.01809v2/source/arxiv-source.tex`. Setting
declared at lines 75-78 (artin algebra, finitely generated modules,
left modules by default) — identical to the campaign's. Definitions of
torsionless / reflexive / transpose / complete projective resolution /
semi-Gorenstein-projective / left weakly Gorenstein: lines 94-125.

**RZ Theorem 1.2 (lines 129-142).** For an artin algebra `A` TFAE:
(1) `A` is left weakly Gorenstein; (2) every semi-Gorenstein-projective
module is torsionless; (3) every semi-Gorenstein-projective module is
reflexive; (4) `φ_M` is surjective for every semi-Gorenstein-projective
`M`; (5) `M^*` is semi-Gorenstein-projective for every
semi-Gorenstein-projective `M`; (6) `Ext^1(M^*, A_A) = 0` for every
such `M`; (7) `Ext^1(Tr M, A_A) = 0` for every such `M`.

Proof audited (lines 321-337 Lemma 2.1 on approximation sequences,
391-437 observations 2.4(a),(b), 465-506 the proof proper). The
implication (2) ⟹ (1) at lines 494-506 is exactly the iteration this
session derived independently: for torsionless semi-Gorenstein-projective
`M` the minimal left `proj(A)`-approximation gives an approximation
sequence `0 → M → P → ℧M → 0` (i.e. one with `M^* ↞ P^*` surjective),
`℧M` is again semi-Gorenstein-projective, hypothesis (2) makes it
torsionless again, and concatenating the sequences with a projective
resolution of `M` produces a complete projective resolution.

**RZ Theorem 1.3 (lines 146-150), Lemma 3.4 and proof 3.5 (lines
589-609).** If there are only finitely many isomorphism classes of
indecomposable modules that are both semi-Gorenstein-projective and
torsionless, then `A` is left weakly Gorenstein, and every
indecomposable non-projective semi-Gorenstein-projective module is
`Ω`-periodic. (Ingredient 2.3, lines 377-389: semi-Gorenstein-projective
plus `Ω`-periodic implies Gorenstein-projective.)

**RZ 3.6 (lines 611-630).** `A` *torsionless-finite* (finitely many
indecomposable torsionless modules) implies left weakly Gorenstein
(due to Marczinzik, [M1] = arXiv:1608.04212; RZ derive it from Theorem
1.3). Torsionless-finite classes listed, citing Ringel [R2] (*On the
representation dimension of artin algebras*, Bull. Inst. Math. Acad.
Sinica 7 (2012), 33-70): (1) algebras with `A/soc(_AA)`
representation-finite; (2) algebras stably equivalent to hereditary
algebras, in particular all algebras with `rad^2 = 0`; (3) minimal
representation-infinite algebras; (4) special biserial algebras without
indecomposable projective-injective modules.

**RZ 1.4, Corollary 2 (lines 195-199).** `A` is left weakly Gorenstein
iff `⊥A` with its canonical exact structure is a Frobenius subcategory.

**RZ Theorem 1.5 with 6.1-6.2 (lines 1162-1240).** `Λ(q)` is the
6-dimensional local `k`-algebra on generators `x, y, z` with relations
`x², y², z², yz, xy + qyx, zx − xz, zy − xz` (basis `1, x, y, z, yx,
xz`). For `q` of infinite multiplicative order the 3-dimensional module
`M(q)` is semi-Gorenstein-projective and **not torsionless**.

**RZ Question 8.2 (lines 2014-2060).** If every right weakly Gorenstein
algebra were left weakly Gorenstein, GSC would follow; and `id(_AA) ≤ n`
already forces `A` to be right weakly Gorenstein (their argument runs
through the `Ω℧`-quiver: no component of type `ℕ`). This is the
"free move" recorded in the boot note section 5, whose conclusion was
then carried only as context.

## 2. The free half, reproved directly

**Lemma RZ0.** Let `M` be a semi-Gorenstein-projective left module,
`P_• → M` a minimal projective resolution. Then
`0 → M^* → P_0^* → P_1^* → ⋯` is exact; writing
`K_i = ker(P_i^* → P_{i+1}^*)` one has `K_{j+2} ≅ Tr(Ω^j M)` for
`j ≥ 0` and

```text
Ext^i_{A^op}(K_{j+2}, A) ≅ Ext^1_{A^op}(K_{j+3-i}, A) = t(Ω^{j+1-i} M)
                                                        for 1 ≤ i ≤ j+1.
```

In particular `Ext^i(Tr Ω^j M, A) = 0` for `1 ≤ i ≤ j` and
`Ext^{j+1}(Tr Ω^j M, A) ≅ t(M)`.

Proof. Exactness of the dual complex is `Ext^{≥1}(M, A) = 0`. The
identification `K_{j+2} = coker(P_j^* → P_{j+1}^*) = Tr(Ω^j M)` is the
definition of the transpose applied to the minimal presentation
`P_{j+1} → P_j` of `Ω^j M`. Each `0 → K_i → P_i^* → K_{i+1} → 0` has
projective middle term, so `Ext^i(K_{l}, A) ≅ Ext^{i-1}(K_{l-1}, A)`
for `i ≥ 2`; iterate down to degree 1 and use Auslander--Bridger
`Ext^1(Tr N, A) ≅ t(N)`. Finally `t(Ω^l M) = 0` for `l ≥ 1` because
syzygies are torsionless. ∎

**Theorem RZ1 (side-crossed free half).** If `id(A_A) < ∞` then `A` is
left weakly Gorenstein. Mirrored: if `id(_AA) < ∞` then `A` is right
weakly Gorenstein.

Proof. Let `M` be semi-Gorenstein-projective. By Lemma RZ0,
`Ext^1_{A^op}(Tr M, A) ≅ Ext^{j+1}_{A^op}(K_{j+2}, A)` for every
`j ≥ 0`, and `Ext^{j+1}_{A^op}(−, A_A) = 0` once `j + 1 > id(A_A)`.
So RZ Theorem 1.2(7) holds and `A` is left weakly Gorenstein. ∎

This reproves RZ's `Ω℧`-quiver conclusion without their quiver theory,
and displays the exact asymmetry the campaign faces:

```text
id(A_A) < ∞  ⟹  LEFT  weakly Gorenstein      (free)
id(_AA) < ∞  ⟹  RIGHT weakly Gorenstein      (free)
claim 4:  LEFT weakly Gorenstein + id(_AA) < ∞  ⟹  Gorenstein
```

The two free implications cross sides; claim 4 needs them uncrossed.
GSC-direction is exactly the missing uncrossed half.

## 3. The general-n theorem

**Theorem RZ2.** Let `A` be a finite-dimensional algebra with
`id(_AA) = n < ∞`. TFAE:

1. `id(A_A) < ∞` (then `= n`, Zaks);
2. `A` is left weakly Gorenstein, i.e. `⊥A = gp(A)`;
3. every `X ∈ ⊥A` is torsionless (`⊥A ⊆ Sub(_AA)`);
4. every `X ∈ ⊥A` is reflexive;
5. `φ_X` is surjective for every `X ∈ ⊥A`;
6. `X^*` is semi-Gorenstein-projective (right) for every `X ∈ ⊥A`;
7. `Ext^1(X^*, A_A) = 0` for every `X ∈ ⊥A`;
8. `Ext^1(Tr X, A_A) = 0` for every `X ∈ ⊥A`;
9. `⊥A` with its canonical exact structure is a Frobenius subcategory;
10. `DA^⊥ ⊆ Fac(add DA)` for right modules, `DA = D(_AA)`.

Proof. (2)–(9) are equivalent for any artin algebra: (2)–(8) is RZ
Theorem 1.2, (9) is RZ Corollary 2 in 1.4. (2) ⟹ (1) is claim 4
(Theorem F). (1) ⟹ (8) is Theorem RZ1. (3) ⟺ (10) is the `k`-duality
argument of claim 41's Theorem II16, which is id-free: `Ext^i(DA, N) ≅
Ext^i(DN, _AA)` identifies `DA^⊥` with `⊥A` under `D`, and `DA^N ↠ N`
dualizes to `DN ↪ A^N`. ∎

Claim 41 is the case `n = 2` of (1) ⟺ (3) ⟺ (10). The campaign's
route to it (claims 11, 19-25, 31, 40, i.e. strata P-11 to P-33) is
therefore a longer path to a special case of an id-free theorem
available in the local sources since 2018 — recorded plainly for route
economy; those strata retain independent content (the `γ²`/trace
anatomy, the evaluation lemma II15, the anchor censuses).

**Corollary RZ3 (counterexample characterization).** A GSC
counterexample is exactly an algebra with `id(_AA) < ∞` that is **not
left weakly Gorenstein**; equivalently, one carrying a
semi-Gorenstein-projective left module that is not torsionless. There
is no `n`-dependence and no `n = 2` restriction.

**Corollary RZ4 (gap form, generalizes claim 27 to all `n`).** Let
`id(_AA) = n < ∞`. Suppose that for some `N ≥ 1` every right module `W`
with `Ext^i(W, A) = 0` for `1 ≤ i ≤ N` also has `Ext^{N+1}(W, A) = 0`.
Then `A` is Gorenstein.

Proof. Otherwise pick `X ∈ ⊥A` with `t(X) ≠ 0` (Corollary RZ3 and RZ
Theorem 1.2(2)). Lemma RZ0 with `j = N` gives `W = Tr(Ω^N X)` with
`Ext^{1..N}(W, A) = 0` and `Ext^{N+1}(W, A) ≅ t(X) ≠ 0`. ∎

So a counterexample carries, for every `j`, a right module of grade
exactly `j + 1` whose first nonvanishing `Ext` is the *same* space
`t(X)`: unbounded Ext-gaps with a constant obstruction. At `n = 2`,
`N = 2` this is claim 27's cascade (there an equivalence).

## 4. New known classes for GSC

**Corollary RZ5.** Let `id(_AA) < ∞`. Then `A` is Gorenstein as soon as
any of the following holds:

- `A` is torsionless-finite; in particular when `A/soc(_AA)` is
  representation-finite, when `A` is stably equivalent to a hereditary
  algebra (e.g. `rad^2 = 0`), when `A` is minimal representation-infinite,
  or when `A` is special biserial without indecomposable
  projective-injective modules;
- only finitely many indecomposable modules are both
  semi-Gorenstein-projective and torsionless;
- `⊥A` is a Frobenius exact subcategory of `A-mod`.

Proof. Each hypothesis gives left weak Gorensteinness (RZ 1.3, 3.6,
Corollary 2); apply claim 4. ∎

Relative to the campaign's known-class frontier (`gldim < ∞`,
monomial, `J² = 0`, `J³ = 0`, representation-finite, local,
self-injective, `A ≅ A^op`), items (1), (3), (4) of the
torsionless-finite list are new; `rad² = 0` and representation-finite
are reproved.

**Corollary RZ6 (counterexample anatomy).** A GSC counterexample has
infinitely many isomorphism classes of indecomposable modules that are
both semi-Gorenstein-projective and torsionless (RZ Theorem 1.3), it is
not torsionless-finite, and its non-Gorenstein-projective
semi-Gorenstein-projective modules are not `Ω`-periodic (RZ 2.3). Note
`Ω^n Q` is always one of the torsionless semi-Gorenstein-projective
modules, and on a counterexample it is not Gorenstein-projective.

**Corollary RZ7 (all known witnesses are on the wrong side).** Every
algebra known to fail left weak Gorensteinness has `id(A_A) = ∞` by
Theorem RZ1 — this applies to Ringel--Zhang's `Λ(q)` (`o(q) = ∞`),
to Jorgensen--Şega's commutative 8-dimensional example and to
Marczinzik's [M2] examples. Turning such an example into a GSC
counterexample requires the *other* self-injective dimension,
`id(_AA)`, to be finite.

## 5. What this closes and what it opens

- The `n = 2` restriction on the campaign's endgame coordinates is
  removed. Everything from claim 41 now reads at general `n`.
- The kernel has a literature identity: it is Marczinzik's Question 1
  ([M1]) = Ringel--Zhang Question 8.2 (left/right symmetry of weak
  Gorensteinness), restricted to algebras with one finite
  self-injective dimension. Restricting to that class is a genuine
  weakening: the free half already supplies weak Gorensteinness on the
  opposite side.
- **Obstruction (recorded).** The target `⊥A ⊆ Sub(_AA)` is *false*
  without a finiteness hypothesis: `Λ(q)` with `o(q) = ∞` is a
  counterexample (RZ Theorem 1.5). Hence no id-free argument can prove
  it, and every attempted proof must consume `id(_AA) < ∞` (or the free
  right weak Gorensteinness it produces). This retires the hope that
  the `n = 2` machinery might close by a general module-theoretic
  identity.
- The counterexample hunt gets a sharper filter for the sibling thread:
  hunt algebras that are **not left weakly Gorenstein** and have
  `id(_AA) < ∞`. Not-left-weakly-Gorenstein is detectable by exhibiting
  one non-torsionless module in `⊥A`; `id(_AA) < ∞` is a finite
  computation.

## Canonical implications

- Claim 48 (new): Theorems RZ1, RZ2, Corollaries RZ3, RZ4.
- Claim 49 (new): Corollaries RZ5, RZ6, RZ7 (new known classes and
  anatomy).
- Claim 41: annotated as the `n = 2` case of claim 48; its evaluation
  lemma II15 and its anchor census keep independent value.
- Claim 4: unchanged, and now the load-bearing step of claim 48
  (2) ⟹ (1).
- Ledger: known-class frontier extended; the open kernel restated
  id-free and `n`-free.

## Frontier

1. Prove: `id(_AA) < ∞ ⟹ A` left weakly Gorenstein. Equivalent forms
   now available at every `n`: torsionless, reflexive, `φ` surjective,
   `X^*` semi-Gorenstein-projective, `Ext^1(Tr X, A) = 0`, `⊥A`
   Frobenius, `DA^⊥ ⊆ Fac(add DA)`.
2. Resources that must be consumed (by the `Λ(q)` obstruction): finite
   `id(_AA)`; free right weak Gorensteinness (Theorem RZ1 mirrored);
   claim 11's `γ^n ≠ 0`; the `χ`-arithmetic of claims 42-44.
3. A uniform Auslander-type bound on the right side closes the case
   (Corollary RZ4) — is a bound `N` available at finite `id(_AA)`?
4. Unread in the source: sections 4 (`Ω℧`-quiver: components, 4.5
   summary dictionary), 5 (Frobenius subcategories), 7 (`Λ(q)`
   right-module side). The `Ω℧`-quiver dictionary (lines 978-1042)
   is the natural language for the horn trichotomy of claims 29-34 and
   should be crossed with it.
