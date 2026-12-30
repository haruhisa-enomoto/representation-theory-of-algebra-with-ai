# Stratum P-46: periodic witnesses, the transpose-torsion obstruction, and the periodicity literature

Date: 2026-07-31T21:32:54+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

Follow-up to P-45, closing its frontier item 3 (the periodicity
literature) and pinning down what a periodic witness looks like.

## 1. Verdict: the periodicity literature is vacuous over Artin algebras

Audited: Silvana Bazzoni, Manuel Cortés Izurdiaga, Sergio Estrada,
*Periodic modules and acyclic complexes*, Algebr. Represent. Theory 23
(2020) 1861-1883, arXiv:1704.06672v1, local TeX
`references/items/arxiv/1704.06672v1/source/Periodic16042017.tex`.
Locators: introduction 106-240; `C`-periodic definitions 541-615;
Corollary `p:ConstructionPeriodic` (how to build nontrivial periodic
modules) 597-613; splitting theorem `t:SplittingSequence` 616-1175;
hereditary-cotorsion-pair part 1176-1479; `c:GorInj` 1440-1460;
acyclic complexes 1480-1557.

Every theorem in this circle needs a purity or cotorsion hypothesis
that is automatic — hence empty — over an Artin algebra:

- Benson--Goodearl (`Proj`-periodic FLAT ⟹ projective) and its
  reformulation "pure `Proj`-periodic ⟹ projective": an Artin algebra
  is perfect, so flat = projective and the statement is trivial.
- "Every `Cot`-periodic module is trivial" (their Theorem 2(2)): over
  a right perfect ring every module is cotorsion (they say so at line
  196), so this is trivial too.
- Šťovíček's dual (pure `PInj`-periodic ⟹ pure injective): our
  periodic sequence `0 → M → P → M → 0` is not pure — if it were, `M`
  would be flat, hence projective.
- `c:GorInj`(3) ("each finitely generated right ideal has finite
  injective dimension ⟹ every Gorenstein injective is injective")
  contains `I = A_A`, so its hypothesis already asserts
  `id(A_A) < ∞`. Vacuous for GSC, in the same way as the Becerril
  corollaries (claim 51(d)).
- Their Corollary `p:ConstructionPeriodic` runs the other way: over
  any algebra where `Proj` is generating and cogenerating (e.g. any
  self-injective algebra) nontrivial `Proj`-periodic modules exist in
  abundance. So no "periodic ⟹ projective" theorem can hold here, and
  none is needed: the P-45 normal form asks only for
  `Gorenstein`-projectivity.

Conclusion: nothing to import. P-45 frontier item 3 is closed
negative. The Benson--Goodearl model does not transfer.

## 2. What a periodic witness is

**Lemma P46-1 (id-free).** Let `M` be a finitely generated
`Proj`-periodic right `A`-module. If `Ext^1_{A^op}(M, A) = 0` then `M`
is Gorenstein-projective.

Proof. `Ext^i(M, Q) ≅ Ext^1(M, Q) = 0` for all `i ≥ 1` and all
`Q ∈ add A`, so the periodic complex `⋯ → P → P → ⋯` is totally
acyclic. ∎

Consequences.

- Periodic modules are NEVER Ringel--Zhang witnesses: a
  semi-Gorenstein-projective non-Gorenstein-projective module (the
  `Λ(q)` phenomenon, claim 49(c)) is never `Ω`-periodic. The two known
  failure shapes are disjoint.
- Hence the periodic witness produced by the P-45 reduction on a GSC
  counterexample has `Ext^1(M, A) ≠ 0`. It is exactly the P-43 tower
  packaged as one module: applying the averaging complex to the
  spliced complex of claim 52(a) gives

```text
M = ⊕_{j≥0} Tr(Ω^j X)   (plus the finitely many terms X^*, K_1),
```

  `Proj`-periodic, with `Ext^1(M, A) ≠ 0` because
  `Ext^{j+1}(Tr(Ω^j X), A) ≅ t(X) ≠ 0` and the constant-Ext property
  of `M` picks up every degree at once. P-43 and P-45 describe the
  same object.

## 3. The target as an extension problem

For a `Proj`-periodic `M` with `0 → M → P → M → 0` and any projective
`Q`,

```text
Ext^1_{A^op}(M, Q) = coker( Hom(P, Q) → Hom(M, Q) ).
```

So GSC at `id(_AA) < ∞` says: **every homomorphism `M → A` extends
along the inclusion `M ⊆ P`.** The free left-hand statement is the
same sentence with "left" in place of "right"; it holds because
`Ext^1(M, Q) ≅ Ext^{n+1}(M, Q) = 0` when `id(_AQ) ≤ n`.

Numerical form for period 1 and finitely generated `M` (lengths over
the centre): the exact sequence
`0 → M^* → P^* → M^* → Ext^1(M, A) → 0` gives

```text
ℓ Ext^1(M, A) = 2 ℓ Hom(M, A) − ℓ Hom(P, A),   ℓ P = 2 ℓ M.
```

## 4. Why the finitely generated case does not reduce to the free half

Every natural transport of a periodic RIGHT module lands on the target
side, never the free side:

```text
M  Proj-periodic right   ⟶ D(M)  Inj-periodic LEFT      (target side)
M  Proj-periodic right   ⟶ M^+   Inj-periodic LEFT      (target side)
```

and the transpose does not stay periodic. Precisely, with a minimal
resolution `⋯ → P_2 → P_1 → P_0 → M → 0`,

```text
0 → Ext^1_{A^op}(M, A) → Tr M → P_2^* → Tr(Ω M) → 0
```

is exact, i.e. `Ext^1(M, A) ≅ t(Tr M)` — the Auslander--Bridger
identity `t(X) ≅ Ext^1(Tr X, A)` at `X = Tr M`. So `Tr M` is a syzygy
of `Tr(ΩM)` exactly when the obstruction vanishes; the obstruction is
the torsion submodule of `Tr M`. For a `p`-periodic `M` this says:

**The finitely generated form of the P-45 filter (claim 54(c)) is:
at `id(_AA) < ∞`, `Tr M` is torsionless for every finitely generated
`Ω`-periodic right module `M`.**

Same shape as the kernel (claim 48: every `X ∈ ⊥(_AA)` is
torsionless), but over a different, much smaller family, and — by
Lemma P46-1 — a family disjoint from the `Λ(q)` obstruction. That
makes it the most promising sub-target: an argument here cannot be
blocked by the known id-free counterexample, so it is allowed to be
easier than the full kernel.

## Canonical implications

- Claim 55 (new): Lemma P46-1, the witness identification, the
  extension/numerical form, the transpose-torsion form of the
  finitely generated filter, and the negative verdict on the
  periodicity literature.
- Claim 54(c): the finitely generated filter now reads "`Tr M`
  torsionless".
- Claim 52(a): the P-43 tower and the P-45 periodic witness are the
  same object.

## Frontier

1. Prove: at `id(_AA) < ∞`, `Tr M` is torsionless for every finitely
   generated `Ω`-periodic right module `M`. Free inputs available:
   `M ∈ Ω^∞(mod A^op)`; `pd(E_A) ≤ n` for injective right `E`;
   `Ω^∞(mod A) = gp(A)` on the left; and `Ext^i(M, N)` is `p`-periodic
   in `i ≥ 1` for EVERY coefficient `N`, hence `0` for every `N` of
   finite injective dimension.
2. Do finitely generated `Ω`-periodic modules exist at all over an
   algebra with `id(_AA) < ∞` that is not Gorenstein? If a
   counterexample must avoid them, item 1 is empty and the real
   witness is the infinitely generated `⊕_j Tr(Ω^j X)`.
3. Sibling thread: the filter of claim 54(c) is computable — periodic
   syzygies over small algebras with finite left self-injective
   dimension.
