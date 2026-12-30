# Stratum P-33: the Fac-form of GSC at n = 2 — receivers are non-torsionless ⊥A-modules

Correction (2026-09-09T01:43:08+09:00): Lemma II15(2) requires Ext¹(I⁰,M)=0, and the remark claiming the
two injective traces may differ is false. The Fac criterion remains valid.
See [the exact correction and counterexample](2026-09-09-014308-canonical-injective-trace-and-corrected-ext-scope.md).

Date: 2026-07-29T11:18:39+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

After P-32 closed route (i), the sole content of the γ²-side is the
claim-25 witness origin: a counterexample at `id(_A A) = 2` is
exactly an indecomposable non-injective `M ∈ DA^⊥` with
`Ext¹(Z₁, M) ≠ 0`. This stratum converts that receiver condition
into a subcategory inclusion and a torsionless statement, and
unifies it with the trace-ideal theory of claims 31–39.

Setting: `E = E(A_A)`, `ι : A → E` the envelope, `Z₁ = E/A`;
`DA^⊥ = {M : Ext^{1,2}(DA, M) = 0}` (right modules; at
`id(_A A) = 2` only degrees 1, 2 matter since `pd DA = 2`);
`Fac(add DA)` = epimorphic images of injective modules;
`⊥A = {X ∈ A-mod : Ext^{≥1}(X, A) = 0}` (left modules).

## Lemma II15 (evaluation computes the injective trace)

For any f.d. algebra and any right module `M`, consider
`ev : Hom(E, M) → M`, `h ↦ h(ι(1))`. Then:

1. `im(ev) = tr_E(M)`, the trace of `E` in `M` (in particular a
   submodule; for `M = A` this is the claim-31 trace ideal `𝔷`);
2. `dim coker(ev) = dim Ext¹(Z₁, M)`;
3. `ev` is surjective ⟺ `M ∈ Fac(add DA)` ⟺ `tr_{DA}(M) = M`.

Proof. (1) `⊆` is clear. For `⊇` let `h : E → M`, `x ∈ E`: by
injectivity of `E` extend `A → E`, `a ↦ x·a` along `ι` to
`σ : E → E` with `σ(ι(1)) = x`; then `h(x) = (h∘σ)(ι(1)) ∈ im(ev)`.
(2) Apply `Hom(−, M)` to `0 → A → E → Z₁ → 0`; `Hom(A, M) = M`
via `f ↦ f(1)` and `Ext¹(E, M) = 0`. (3) If `π : I ↠ M` with `I`
injective: for `m ∈ M` pick `x ∈ I` with `π(x) = m`; extend
`A → I, 1 ↦ x` along `ι` to `h : E → I`; then `(π∘h)(ι(1)) = m`.
So `ev` is surjective, and the same argument with `I` any injective
gives both directions of the second equivalence: `ev` surjective
⟹ `M = tr_E(M) ⊆ tr_{DA}(M)` ⟹ `M ∈ Fac(add DA)` (a basis of
`Hom(DA, M)` assembles a surjection `DA^N ↠ M`) ⟹ `ev`
surjective. ∎

Remark. `tr_E(M)` and `tr_{DA}(M)` may differ as proper
submodules when some `I(v)` misses `E(A_A)`; the three conditions
in (3) are nevertheless equivalent as stated.

## Theorem II16 (the Fac-form / torsionless form of GSC at n = 2)

Let `id(_A A) = 2`. TFAE:

1. `id(A_A) = 2` (A Gorenstein);
2. `DA^⊥ ⊆ Fac(add DA)`;
3. every left module `X ∈ ⊥A` is torsionless (`X ∈ Sub(_A A)`).

Consequently a GSC counterexample at `n = 2` is exactly an algebra
with `id(_A A) = 2` carrying an indecomposable non-injective
`M ∈ DA^⊥` with `tr_{DA}(M) ≠ M` — equivalently (dually) an
indecomposable non-projective NON-TORSIONLESS `X ∈ ⊥A`, i.e.
`t(X) = ker(can_X) ≠ 0`.

Proof. (1) ⟺ `Ext¹(Z₁, M) = 0` for all `M ∈ DA^⊥` is claim 25
(1) ⟺ (3); by Lemma II15(2)+(3) this is (2). (2) ⟺ (3): the
k-duality `D` gives `Ext^i(DA, M) ≅ Ext^i(DM, D(DA)) =
Ext^i(DM, _A A)`, so `M ∈ DA^⊥ ⟺ DM ∈ ⊥A`; and `DA^N ↠ M` dualizes
to `DM ↪ A^N`, so `M ∈ Fac(add DA) ⟺ DM ∈ Sub(_A A)`.
Indecomposability and non-injectivity/non-projectivity match under
`D`; both subcategories are closed under summands. ∎

Remark (Tr-pairing, not re-derived): `t(X) ≅ Ext¹(Tr X, A)` by
Auslander–Bridger, with `Tr X` a right module — the claim-26(10)
witness (a reflexive right `W` with `Ext¹(W, A) ≠ 0`) and the new
left witness `X` are transpose partners; the new form drops the
reflexivity bookkeeping.

Literature flag: the inclusion `⊥A ⊆ Sub(A)` and its relation to
Gorenstein symmetry may be classical (Auslander–Reiten "Syzygy
modules for noetherian rings" and the Gorenstein-homological
school); not audited against a local source. The derivation here
(via claim 25(3) and the evaluation lemma) is the campaign's own
and is what ties it to the trace strata P-25–P-31.

## What this unifies

- The trace-ideal thread (claims 31–39) is the `M = A` fiber of the
  receiver test: `δ_A = dim A − dim 𝔷`. The witness thread
  (claims 20, 25) is the same evaluation on `DA^⊥`.
- The witness has pd data: any `X ∈ ⊥A` has `pd X ∈ {0, ∞}`
  (claim 11), so a counterexample receiver `X` is non-projective
  with `pd X = ∞`, non-torsionless, `Ext^{≥1}(X, A) = 0`.
- The chain-dynamics invariants apply to `X`: `t(X) ≅
  Ext¹(Tr X, A) ≠ 0` while `X ∈ ⊥A` — the horn machinery
  (claims 29–32) and the new witness form speak the same language.

## Census (verified-computationally, exact scope)

Program:
`experiments/gorenstein-symmetry-proof/census-receivers-and-fac-membership-id2-anchors.py`
(engine: qpa rust port, PORT_GIT_COMMIT
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`, GF(2)). Scope: ALL
indecomposables of length ≤ 6 (up to isomorphism; the anchors are
representation-infinite, decided by the port) on 4 anchors: the two
claim-40 fake-lock LL domdim-0 anchors, one LT domdim-0 control,
one LL domdim-2 control. Data:
`data/gorenstein-symmetry-proof/receiver-census-id2-gf2-loewy4.json`.

| anchor | indecs (len ≤ 6) | in `DA^⊥` | non-inj in `DA^⊥` | receivers | `δ > 0` overall |
|---|---|---|---|---|---|
| LL fake-lock 1 (claim 40) | 61 | 4 | 2 | 0 | 55 |
| LL fake-lock 2 (claim 40) | 61 | 4 | 2 | 0 | 55 |
| LT control (R = DA, domdim 0) | 265 | 3 | 1 | 0 | 260 |
| LL control (domdim 2) | 46 | 10 | 8 | 0 | 28 |

Per module, the census asserts Lemma II15's identity
`δ_M = 0 ⟺ tr_{DA}(M) = M` — machine-verified on every
enumerated indecomposable — and that no receivers exist (the
anchors are Gorenstein, claim 25 consistency). Headline structure:
`DA^⊥` is SPARSE (a handful of indecomposables per anchor at this
scale), while `δ_M > 0` for the vast majority of modules: the
receiver condition fails to fire on Gorenstein algebras not
because `δ` is generically zero (it is not) but because
`DA^⊥`-membership and trace-fullness coincide exactly there.

## Canonical implications

- Claim 41 (new): Lemma II15, Theorem II16, and the census.
- Attack map: the witness origin gets its final form — hunt an
  indecomposable non-projective non-torsionless `X ∈ ⊥A` at
  `id(_A A) = 2`, or prove `⊥A ⊆ Sub(A)` there.

## Frontier

1. Prove or refute: `id(_A A) = 2 ⟹ ⊥A ⊆ Sub(_A A)`. Sub-questions:
   `X ∈ ⊥A` gives `t(X) ≅ Ext¹(Tr X, A)`; the syzygy `ΩX ∈ ⊥A ∩
   Sub(A)` always — the question is whether `⊥A`-modules are
   syzygies. Cross with claim 26–32 anatomy of the horns.
2. The claim-39 socle theory now applies to receivers: which socle
   lines can `t(X)` meet? (`t(X) ⊆ X` vs `soc` structure.)
3. Carried: (C*-per) pressure points (claim 34); (B*) via II3;
   `𝔞 = 𝔷'` vs `𝔞 ⊋ 𝔷'` dichotomy (claim 40 frontier).
