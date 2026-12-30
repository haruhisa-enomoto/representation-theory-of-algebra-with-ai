# Stratum P-50: syzygy-finite algebras are left weakly Gorenstein

Date: 2026-07-31T22:20:12+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

A new known GSC class, obtained by isolating the mechanism behind
Ringel--Zhang's Theorem 1.3 and running it on a weaker finiteness
hypothesis.

## 1. The mechanism

All inputs are Ringel--Zhang, arXiv:1808.01809v2, local TeX
`references/items/arxiv/1808.01809v2/source/arxiv-source.tex`:

- **2.3** (verbatim): "A semi-Gorenstein-projective and `Ω`-periodic
  module is Gorenstein-projective." (Also proved independently as
  Lemma P46-1.)
- **3.3**: "If `M` is indecomposable, non-projective,
  semi-Gorenstein-projective, also `ΩM` is indecomposable,
  non-projective, semi-Gorenstein-projective and `M = ℧ΩM`."
- **4.1 Corollary**: every `Ω℧`-component is `A_n`, `Ã_n`, `-ℕ`, `ℕ`
  or `Z`; at each vertex at most one arrow starts and one ends.
- **4.5(3)**: `M` is of type `Ã_n` iff `M` is Gorenstein-projective
  and `Ω`-periodic.
- **3.4/3.5** (their Theorem 1.3): if there are only finitely many
  indecomposable modules that are both torsionless and
  semi-Gorenstein-projective, then `A` is left weakly Gorenstein.

**Lemma P50-1 (orbit-repetition criterion).** Let `A` be an artin
algebra. Suppose that for every indecomposable non-projective
semi-Gorenstein-projective module `M` the set
`{Ω^m M : m ≥ 0}` is finite up to isomorphism. Then `A` is left
weakly Gorenstein.

Proof. Let `M` be indecomposable, non-projective,
semi-Gorenstein-projective. By 3.3 every `Ω^m M` is again
indecomposable, non-projective and semi-Gorenstein-projective, so
`Ext^1(Ω^m M, A) = 0` and the `Ω℧`-arrows
`[M] → [ΩM] → [Ω²M] → ⋯` all exist. By hypothesis
`Ω^s M ≅ Ω^t M` for some `s < t`, so the component of `[M]` contains
an oriented cycle; by the 4.1 Corollary it is of type `Ã_n`. By
4.5(3) every vertex of that component is Gorenstein-projective, in
particular `M`. Semi-Gorenstein-projectivity and
Gorenstein-projectivity are closed under summands, so this settles
all modules. ∎

Ringel--Zhang's Theorem 1.3 is the instance where the finite set is
"indecomposable torsionless semi-Gorenstein-projective modules": each
`Ω^m M` with `m ≥ 1` is torsionless and semi-Gorenstein-projective.

## 2. Syzygy-finite algebras

Recall the standard notion: `A` is **`d`-syzygy-finite** if
`Ω^d(mod A)` has only finitely many indecomposable direct summands up
to isomorphism, and **syzygy-finite** if it is `d`-syzygy-finite for
some `d ≥ 0`. Monomial algebras are syzygy-finite; the class is a
standard source of positive cases for the finitistic dimension
conjecture (Igusa--Todorov circle). Note
`Ω^1(mod A) = {torsionless modules}` (a torsionless `M ⊆ P` is
`Ω(P/M)`, and conversely), so **torsionless-finite = 1-syzygy-finite**
and every torsionless-finite algebra is syzygy-finite.

**Theorem P50-2.** Every syzygy-finite artin algebra is left weakly
Gorenstein.

Proof. Let `M` be indecomposable non-projective
semi-Gorenstein-projective and let `d` be as above. For `m ≥ d` the
modules `Ω^m M` are indecomposable (3.3) and lie in `Ω^d(mod A)`, so
they take finitely many isomorphism classes. Apply Lemma P50-1. ∎

**Corollary P50-3.** If `A` is syzygy-finite and `id(_AA) < ∞`, then
`A` is Gorenstein and `id(A_A) = id(_AA)`. Same with sides swapped.

Proof. Theorem P50-2 and claim 4 (Theorem F). ∎

In particular this covers every monomial algebra with finite left
self-injective dimension.

## 3. Scope and honesty

- The proof of Theorem P50-2 is complete and elementary given
  Ringel--Zhang 2.3/3.3/4.1/4.5, all audited above.
- The statement "monomial algebras are syzygy-finite" is standard in
  the Igusa--Todorov literature but its primary source
  (Zimmermann-Huisgen's syzygy prediction for monomial relation
  algebras) is **not audited here**. Corollary P50-3 itself does not
  depend on it.
- Whether syzygy-finite is strictly larger than torsionless-finite
  *among algebras with `id(_AA) < ∞`* is not settled here. The
  containment torsionless-finite `⊆` syzygy-finite is proved above.
- Right-hand versions: syzygy-finiteness of `mod A^op` gives right
  weak Gorensteinness. Syzygy-finiteness is not claimed to be
  left-right symmetric.

## 4. Effect on the counterexample anatomy

Adding to claims 49(b) and 58, a GSC counterexample `A` with
`id(_AA) = n < ∞` must satisfy:

```text
for every d ≥ 0, Ω^d(mod A) is representation-infinite,
```

and, concretely, there is a simple left module `S` and an
indecomposable summand `G` of `Ω^n S` whose `Ω`-orbit
`G, ΩG, Ω²G, …` consists of pairwise non-isomorphic indecomposable
semi-Gorenstein-projective modules — the `-ℕ` component of claim
57(a), now anchored at a simple module. In particular the orbit never
repeats, which is the same fact as "the witness is never
`Ω`-periodic" (claim 55(a)).

## Canonical implications

- Claim 59 (new): Lemma P50-1, Theorem P50-2, Corollary P50-3, the
  strengthened counterexample anatomy.
- Claim 49(a): the torsionless-finite class is subsumed — it is the
  case `d = 1` — and the new class is at least as large.
- Claim 49(b), 58: counterexamples are syzygy-infinite at every `d`.

## 5. Sharpness: the mechanism stops at Loewy length 3

Ringel--Zhang's counterexample algebra (their 6.1) is
`Λ(q) = k⟨x,y,z⟩` modulo
`x², y², z², yz, xy+qyx, zx-xz, zy-xz`, with basis
`1, x, y, z, yx, xz`. Its radical cube vanishes: the only degree-2
basis elements are `yx` and `xz`, and

```text
x·yx = (xy)x = -q y x² = 0      y·yx = y²x = 0
z·yx = (zy)x = (xz)x = x(zx) = x(xz) = x²z = 0
x·xz = x²z = 0                  y·xz = y(zx) = (yz)x = 0
z·xz = (zx)z = xz² = 0
```

so `J³ = 0`. For `o(q) = ∞` this algebra is not left weakly
Gorenstein (RZ Theorem 1.5, claim 49(c)). Two consequences.

- **`Λ(q)` is not syzygy-finite**: by Theorem P50-2 a syzygy-finite
  algebra is left weakly Gorenstein. So `Ω^d(mod Λ(q))` is
  representation-infinite for every `d ≥ 0`.
- **The mechanism cannot be pushed to Igusa--Todorov algebras.**
  Algebras with `rad³ = 0` are Igusa--Todorov algebras (standard in
  that literature; not audited here), and `Λ(q)` is one of them. So no
  orbit-finiteness argument can cover that class. `rad² = 0` algebras
  are left weakly Gorenstein (torsionless-finite, claim 49(a)), so
  **Loewy length 3 is exactly where left weak Gorensteinness starts to
  fail** — while a GSC counterexample still needs Loewy length `m`
  with `A/J^{m-1}` representation-infinite (claim 51(c)).

## Frontier

1. Frontier item "extend to Igusa--Todorov algebras" is closed
   negative by §5. What remains open is the intermediate zone: classes
   between syzygy-finite and Igusa--Todorov that exclude `Λ(q)`.
2. Unchanged main target (claim 58): at `id(_AA) = n < ∞` show
   `Ω^n S` is `m`-torsionfree for all `m`, for each simple `S`.
