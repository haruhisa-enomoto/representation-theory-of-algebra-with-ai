# Stratum P-44: GSC is the left-right transfer of "acyclic implies totally acyclic"

Date: 2026-07-31T21:08:06+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

P-42 and P-43 put the kernel in syzygy-category language. This
stratum translates it into complex language, where both halves become
elementary: at `id(_AA) < ∞` the statement "every acyclic complex of
projectives is totally acyclic" is FREE on the left and EQUIVALENT TO
GSC on the right. The proof needs no unaudited leaf and gives the
sharp bound `id(A_A) ≤ id(_AA)`.

## 1. Source audited

Jian Wang, Yunxia Li, Jiangsheng Hu, Haiyan Zhu, *Totally acyclic
complexes and homological invariants over arbitrary rings*,
arXiv:2506.23277, local TeX
`references/items/arxiv/2506.23277v5/source/Totally-acyclicity-and-homological-invariants-4-27.tex`
(fetched 2026-07-31). Locators:

- Definitions of totally acyclic / F-totally acyclic and the history
  (Iyengar--Krause 2006, Murfet--Salarian, Estrada--Fu--Iacob,
  Christensen--Kato, Christensen--Foxby--Holm): lines 194-195.
- Commutative model theorem (Christensen--Foxby--Holm 19.5.25): 197-211.
- `silp`, `spli`, `sfli` and the note that for an Artin algebra
  `spli = silp` IS the Gorenstein Symmetry Conjecture: lines 226-233.
- Theorem A (`(1) ⟺ (2)` forces `spli = silp`): lines 237-249; proof
  at 487-499.
- Proposition 2.x = `lem:lem1501`: `silp(R) < ∞ ⟹ K_ac(Prj R) =
  K_tac(Prj R)`; `sfli(R) < ∞ ⟹ K_ac(Inj R) = K_tac(Inj R)`:
  lines 457-467.
- Lemma `lem: lemactac120701`(i): `spli(R) = n < ∞ ⟹ Ω^n(M)` is a
  cycle of a complex in `K_ac(Prj R)` for every `M`; attributed to
  Gedrich--Gruenberg 4.1: lines 469-481.
- Theorem 1.4 (`cor: thmeq2-1`), hypothesis "`fd E^i(_RR) ≤ n` for all
  `i`": lines 263-283 — this hypothesis is claim 51(a)(2), which at
  `id(_AA) < ∞` is already equivalent to GSC, so the theorem adds
  nothing here.
- Corollary 1.5: characterizations of the Nakayama conjecture at
  infinite dominant dimension: lines 285-296 (relevant to the sibling
  `yamdom-counterexample` thread, not to this one).
- Remark: Dalezios--Emmanouil prove `silp(R) ≤ spli(R)` when
  `R ≅ R^op` (line 250) — the campaign's `A ≅ A^op` known class.

## 2. Dictionary for an Artin algebra

```text
silp(A)     = id(_AA)      spli(A)     = pd(_A D(A))  = id(A_A)
silp(A^op)  = id(A_A)      spli(A^op)  = pd(D(_AA)_A) = id(_AA)
sfli(A^op)  = spli(A^op)   = id(_AA)      (fd = pd for f.g.; injectives are
                                           sums of f.g. indecomposables)
```

So at `id(_AA) = n < ∞` BOTH `silp(A) = n` and `spli(A^op) = n` are
finite: one hypothesis feeds a left-module statement and a
right-module statement at once. That is the source of the free half,
seen from this side.

## 3. Free facts at `id(_AA) = n < ∞`

**(a)** Every acyclic complex of projective left `A`-modules is
totally acyclic; equivalently, every cycle of such a complex is
Gorenstein-projective.

Proof (elementary, = the proof of `lem:lem1501`(i) with
`silp(A) = n`). Let `P^•` be acyclic with all terms projective and
let `Z` be a cycle. Then `Z ≅ Ω^k(Z_k)` for the cycle `Z_k` placed
`k` steps later, for every `k ≥ 0`; taking `k > n`,
`Ext^i(Z, A) ≅ Ext^{i+k}(Z_k, A) = 0` for all `i ≥ 1` because
`id(_AA) = n`. So every cycle is semi-Gorenstein-projective, hence
each `0 → Z^i → P^i → Z^{i+1} → 0` stays exact under `Hom(−, A)` and
`Hom(P^•, A)` is exact. ∎

**(b)** For every right module `M`, `Ω^n M` is a cycle of an acyclic
complex of finitely generated projective right modules. In particular
`Ω^n(mod A^op) ⊆ Ω^∞(mod A^op)`.

Proof (= Gedrich--Gruenberg 4.1 with `spli(A^op) = n`). Take the
injective coresolution `0 → M → I^0 → C^1 → 0`, `0 → C^1 → I^1 → C^2 → 0`,
… of right modules. Each `I^k` has `pd ≤ n` by (F2), so the horseshoe
applied to the first sequence gives
`0 → Ω^n M → P → Ω^n C^1 → 0` with `P` projective (`Ω^n I^0 = 0` up to
projectives). Iterating, `Ω^n M ≅ Ω^k(Ω^n C^k)` for every `k`, and
splicing these with a projective resolution of `Ω^n M` produces an
acyclic complex of projectives with `Ω^n M` as a cycle. ∎

## 4. Theorem P44 (the kernel in complex language)

Let `A` be an Artin algebra with `id(_AA) = n < ∞`. TFAE:

1. `A` is Gorenstein (`id(A_A) = n`);
2. every acyclic complex of finitely generated projective RIGHT
   `A`-modules is totally acyclic;
3. every cycle of every acyclic complex of finitely generated
   projective right `A`-modules is Gorenstein-projective;
4. every acyclic complex of finitely generated injective LEFT
   `A`-modules is totally acyclic.

Proof. (2) ⟹ (1): given a right module `M`, (b) makes `Ω^n M` a cycle
of an acyclic complex of projectives; by (2) that complex is totally
acyclic, so `Ext^1(Ω^n M, P) = 0` for every projective right `P`,
i.e. `Ext^{n+1}(M, P) = 0` for every right `M`. Hence `id(P_A) ≤ n`
for all projective right `P`, so `id(A_A) ≤ n`. (1) ⟹ (2) is (a)
applied to `A^op`, whose `silp(A^op) = id(A_A)` is then finite.
(2) ⟺ (3) is the standard cycle/complex translation used in (a).
(2) ⟺ (4) is the duality `D : mod A ↔ mod A^op`, which exchanges
projective right modules with injective left modules and preserves
acyclicity and total acyclicity. ∎

Statements (a) and P44 together:

```text
id(_AA) < ∞  ⟹  acyclic ⟹ totally acyclic  for projective LEFT modules   (free)
GSC          ⟺  acyclic ⟹ totally acyclic  for projective RIGHT modules
```

So GSC, restricted to algebras of finite left self-injective
dimension, is exactly the left-right transfer of "acyclicity implies
total acyclicity" — the non-commutative form of the property that
Iyengar--Krause and Estrada--Fu--Iacob characterize as Gorensteinness
over commutative Noetherian rings.

### Consequences

- Theorem P42-1 now has an elementary, leaf-free proof: (2) fails iff
  some cycle `Z` (necessarily in `Ω^∞(mod A^op)`) has
  `Ext^{≥1}(Z, A) ≠ 0`. Huang's Lemma 4.1 route is no longer needed,
  and the bound sharpens from `id(A_A) ≤ n + m` to `id(A_A) ≤ n`.
- The right infinite-syzygy category is large for free: by (b) it
  contains `Ω^n(mod A^op)`. So the collapse
  `Ω^∞(mod A^op) = gp(A^op)` demanded by P42-1 is equivalent to
  `Ω^n(mod A^op) ⊆ gp(A^op)`, i.e. to `gl.Gpd(A^op) ≤ n`.
- Free half restated: at `id(_AA) < ∞`, for every right module `M`,
  `Gpd_{A^op}(M) = sup{i : Ext^i_{A^op}(M, A) ≠ 0}`, because
  `⊥(A_A) ∩ mod A^op = gp(A^op)`. Hence
  `gl.Gpd(A^op) = id(A_A)`, and GSC for `A` says exactly that `A` is
  right Gorenstein regular.
- Counterexample anatomy (with claim 52(a)): a counterexample gives an
  EXPLICIT acyclic, non-totally-acyclic complex of finitely generated
  projective right modules — splice a projective resolution of `X^*`
  onto the exact dual complex `0 → X^* → P_0^* → P_1^* → ⋯` of a
  non-torsionless semi-Gorenstein-projective left module `X`. Its
  cycles are `Tr(Ω^j X)`, with `Ext^{j+1}(Tr(Ω^j X), A) ≅ t(X) ≠ 0`.

## 5. Attribution

Ingredients (a) and (b) are literature: (a) is Wang--Li--Hu--Zhu
Proposition `lem:lem1501`(i) (elementary, likely folklore), (b) is
Gedrich--Gruenberg 4.1 as quoted in their Lemma `lem: lemactac120701`(i).
The transfer argument in Theorem P44 (2) ⟹ (1) is the first paragraph
of their proof of Theorem A(i). What is the campaign's here is only
the specialization: they state the symmetric hypothesis "(1) ⟺ (2)",
whereas at `id(_AA) < ∞` one of the two conditions is free, so GSC
reduces to the single remaining one. Status recorded accordingly.

## Canonical implications

- Claim 53 (new): Theorem P44 with the free facts (a), (b) and the
  `gl.Gpd(A^op) = id(A_A)` identity.
- Claim 50: Theorem P42-1 keeps its statement; its proof is superseded
  by the elementary one, and the leaf [HI, Theorem 3.4] is no longer
  needed for the main equivalence (it remains only for the auxiliary
  identity `Ω^∞(mod A) = T(mod A)`).
- Ledger: kernel restated in complex language.

## Frontier

1. Prove (2): every acyclic complex of finitely generated projective
   right modules over an algebra with `id(_AA) < ∞` is totally
   acyclic. Equivalently `gl.Gpd(A^op) ≤ n`. This is now the whole
   campaign target, in its most classical formulation.
2. Import: which classes of algebras are known to satisfy "acyclic ⟹
   totally acyclic" for projectives? Any such class with a left-right
   symmetric definition becomes a new known GSC class by P44. Sources
   to audit: Iyengar--Krause (Doc. Math. 11 (2006) 207-240),
   Estrada--Fu--Iacob (arXiv:1603.03850), Christensen--Kato,
   Christensen--Foxby--Holm 19.5.25, Murfet--Salarian.
3. The `sfli`/flat conditions in the audited paper are automatic for
   Artin algebras (`sfli(A^op) = spli(A^op)`), so their flat-side
   equivalences collapse onto the projective side here; nothing more
   to extract from that direction.
