# Stratum P-47: a 4-dimensional periodic non-Gorenstein-projective witness

Date: 2026-07-31T21:39:34+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

P-46 frontier item 2 asked whether `Proj`-periodic modules that are
not Gorenstein-projective exist at all. They do, in dimension 4, on
both sides. This certifies that the filter of claim 54(c) is not
vacuous and that the one-line proof of the free half is sharp.

## 1. The algebra

`Q`: two vertices `1, 2`; a loop `α : 1 → 1`; an arrow `β : 1 → 2`.
`I = (α², βα)`. `A = kQ/I`, basis `{e_1, e_2, α, β}`, `dim_k A = 4`.
Convention: `p = e_v p e_u` for a path `p : u → v`, so `Ae_u` is the
left projective at `u`. Note `J = rad A = span{α, β}` and `J² = 0`.

```text
Left projectives    P(1) = Ae_1 = span{e_1, α, β},  P(2) = Ae_2 = span{e_2}
Right projectives   e_1A  = span{e_1, α},           e_2A  = span{e_2, β}
```

`rad P(1) = span{α, β}` is semisimple (`J² = 0`) with `α` at vertex 1
and `β` at vertex 2, so `rad P(1) ≅ S_1 ⊕ S_2` and `S_2 = P(2)` is
projective.

## 2. The periodic module

```text
Ω(S_1) = rad P(1) = S_1 ⊕ P(2),   so   M := S_1 ⊕ P(2)
```

has projective cover `P(1) ⊕ P(2) = A` with kernel
`rad P(1) ⊕ 0 = M`. Hence

```text
0 → M → A → M → 0        exact,  M = S_1 ⊕ P(2),  dim M = 2.
```

`M` is `Proj`-periodic in the strict sense of claim 54.

**`M` is not Gorenstein-projective.** From
`0 → S_1 ⊕ S_2 → P(1) → S_1 → 0`,
`Ext^1(S_1, A) = coker(Hom(P(1), A) → Hom(S_1 ⊕ S_2, A))`. Using
`Hom_A(Ae_1, A) ≅ e_1A` and `Hom(S_i, A) = {a ∈ e_iA : Ja = 0}`:

```text
dim Hom(P(1), A) = dim e_1A = 2
dim Hom(S_1, A)  = dim span{α} = 1        (Je_1 ≠ 0, Jα = 0)
dim Hom(S_2, A)  = dim span{e_2, β} = 2   (Je_2 = 0, Jβ = 0)
```

The restriction `Hom(P(1), A) → Hom(rad P(1), A)` has kernel
`Hom(S_1, A)` of dimension 1, so its image has dimension 1 and
`dim Ext^1(S_1, A) = 3 − 1 = 2 ≠ 0`. Hence
`Ext^1(M, A) = Ext^1(S_1, A) ≠ 0` and `M ∉ gp(A)`.

Equivalently: `⋯ → A →^d A →^d A → ⋯`, with `d` the composite
`A ↠ M ↪ A`, is an explicit acyclic complex of finitely generated
projectives that is not totally acyclic.

The same happens on the right: `rad(e_1A) = span{α} ≅ S_1^r`, so
`0 → S_1^r → e_1A → S_1^r → 0` is exact, and the same count gives
`dim Ext^1_{A^op}(S_1^r, A) = 1 ≠ 0`.

## 3. Both self-injective dimensions are infinite (as they must be)

`Ω(S_2^r) = rad(e_2A) = span{β} ≅ S_1^r` and `Ω(S_1^r) = S_1^r`, so
`pd(S_2^r) = ∞`. Since `D(Ae_2) = D(S_2) = S_2^r` is a summand of
`D(A)_A`,

```text
id(_AA) = pd(D(A)_A) = ∞.
```

On the other side, `D(e_1A) ≅ P(1)/span{β}` has `Ω = span{β} = P(2)`,
so `pd = 1`; but `D(e_2A) ≅ P(1)/span{α}` has `Ω = span{α} = S_1` and
`pd(S_1) = ∞`. So `id(A_A) = pd(_A D(A)) = ∞` as well.

`A` is therefore not a GSC counterexample — both sides are infinite —
and it is in fact in a known GSC class (`J² = 0`).

## 4. What this settles

- **Claim 54(c) is a non-vacuous filter.** Periodic
  non-Gorenstein-projective modules exist; the content of the filter
  is that they cannot coexist with `id(_AA) < ∞`.
- **The free half's one-line proof is sharp.** Statement 54(b)
  ("every `Proj`-periodic LEFT module is Gorenstein-projective")
  FAILS here — `M` is a left module — precisely because its proof
  needs `id(_AQ) ≤ n`, and here `id(_AA) = ∞`. The hypothesis is not
  cosmetic.
- **Radical-square-zero algebras are a cheap test family.** For
  `J² = 0`, `Ω(S_i) = ⊕_j S_j^{a_{ij}}` with `a_{ij}` the number of
  arrows `i → j`, so periodic semisimple modules are exactly the
  integral fixed points of the adjacency matrix modulo the projective
  simples — a linear-algebra condition. Claim 54(c) predicts that
  every such algebra carrying a periodic non-Gorenstein-projective
  module has `id(_AA) = ∞`; verified here, and guaranteed in general
  because `J² = 0` is already a known GSC class.
- **Shape of a counterexample.** A GSC counterexample must carry a
  periodic witness (claim 54), and by §3-style reasoning that witness
  is either infinitely generated (`⊕_j Tr(Ω^j X)`, claim 55(b)) or a
  finitely generated `Ω`-periodic module whose transpose is not
  torsionless (claim 55(d)). The example shows the second shape is
  realisable in principle; the open question is whether it survives
  `id(_AA) < ∞`.

## Canonical implications

- Claim 56 (new): the example and the four consequences above.
- Claim 54(c), 55(d): non-vacuous; P-46 frontier item 2 answered.

## Frontier

1. Unchanged main target: at `id(_AA) < ∞`, show `Tr M` is
   torsionless for every finitely generated `Ω`-periodic right `M`
   (claim 55(d)).
2. Test family: algebras with `J³ = 0` (the `J² = 0` case is a known
   GSC class, so the first informative Loewy length is 3 — and claim
   51(c) already pushes the minimal open shape to Loewy length 4 with
   `A/J^3` representation-infinite). Search there for periodic
   non-Gorenstein-projective modules and record `id(_AA)` for each
   hit; every hit must have `id(_AA) = ∞`, and a hit with
   `id(_AA) < ∞` refutes GSC.
