# Thread: review of arXiv:2608.00177

Status: complete (initial v1 audit complete 2026-08-10)
Active mode: none (initial directed investigation complete)
Last updated: 2026-08-10T21:34:02+09:00 by codex
Claim catalog: inline
Active state: none

## Owner direction

Maintain the source audit of Bochao Kong, Yeqin Liu, and Yu Shen,
"A counterexample to Han's conjecture," arXiv:2608.00177, and determine how
its construction changes the project's conjecture map. The initial scope is
the exact v1 proof and its load-bearing references; later arXiv versions
should be checked before inheriting the verdict.

## Conventions

- Audit target: arXiv:2608.00177v1, submitted 2026-07-31.
- The paper works with finite-dimensional complex algebras and right modules.
- `Han(A)` is the implication
  `HH_n(A)=0 for all sufficiently large n => gldim(A)<infinity`.
- `U=C[t,t^{-1}]` is the dg Laurent algebra with `|t|=1` and zero
  differential. The paper's phantom dg category is denoted `P`.
- Exact TeX line locators refer to
  `references/items/arxiv/2608.00177v1/source/draft6.tex`.

## Current theory map

The v1 argument passes audit. It constructs a finite-dimensional complex
algebra

```text
Lambda = End_X(T) tensor C[epsilon]/(epsilon^2),
A = End_Lambda(Lambda + N_1 + ... + N_13),
```

where the `N_i` are one-periodic folds of the exceptional objects in Krah's
maximal nonfull exceptional collection on the blowup of `P^2` at ten general
points. Chen's partial-resolution theorem and a compatible dg lift identify

```text
D_sg(A)  ~_Morita  Perf(P tensor U).
```

The universal phantom `P` is nonzero and Hochschild-acyclic. Kunneth therefore
makes `D_sg(A)` Hochschild-acyclic, while periodization preserves a nonzero
identity morphism. Wang--Arunachalam--Keller's shift then gives

```text
HH_n(A)=0 for every n>=1,       gldim(A)=infinity.
```

Thus ordinary `Han_all` is refuted, in the strongest positive-degree
vanishing form. This does **not** refute `tauHan_all`: the known map is a
surjection `HH_n^tau(A) -> HH_n(A)`, so vanishing of ordinary Hochschild
homology gives no vanishing of tau-Hochschild homology. For the constructed
algebra, `tauHan(A)` is equivalent to infinite plus global dimension and is
currently open.

The construction also has `K_0(D_sg(A))=0`: apply nonconnective `K`-theory
after tensoring with `U` to the universal phantom. Consequently the Cartan map
`K_0(per A) -> G_0(A)` is onto. The fold exact sequences determine the sign:
the input has thirteen vertices, there are thirteen folded objects, the input
algebra is quasi-hereditary, and the stable quotient is directed, so the
Cartan determinant of `A` is exactly `+1`. This disproves the converse
"Cartan determinant one implies finite global dimension"; it does not affect
the Cartan determinant conjecture's forward implication. The determinant
calculation is recorded in the Cartan thread at
[`2026-08-10-213402`](../cartan-determinant-counterexample/notes/2026-08-10-213402-one-periodic-han-folding-is-determinant-one.md).

Full proof audit, dependent-source locators, and conjecture relations:
[`2026-08-04-133846`](notes/2026-08-04-133846-v1-audit-and-conjecture-relations.md).

## Durable claims

| Claim | Status | Exact statement | Evidence |
|---|---|---|---|
| R1: Han counterexample | proved/literature | There exists a finite-dimensional complex algebra `A` with `gldim(A)=infinity` and `HH_n(A)=0` for every `n>=1`. | Kong--Liu--Shen, arXiv:2608.00177v1, `draft6.tex` lines 1265--1325; [v1 audit](notes/2026-08-04-133846-v1-audit-and-conjecture-relations.md) |
| R2: basic connected form | proved/agent | There exists an indecomposable basic finite-dimensional complex algebra satisfying R1; it cannot be commutative, monomial, or Morita equivalent to an algebra in either class. | [Block/Morita deduction](notes/2026-08-04-133846-v1-audit-and-conjecture-relations.md#relation-to-known-positive-classes) |
| R3: determinant-one infinite-global-dimension example | proved/agent | The particular algebra `A` constructed in arXiv:2608.00177v1 has `K_0(D_sg(A))=0` and Cartan determinant exactly `+1`, although `gldim(A)=infinity`. | [K-theoretic deduction](notes/2026-08-04-133846-v1-audit-and-conjecture-relations.md#cartan-matrix-consequence); [fold determinant](../cartan-determinant-counterexample/notes/2026-08-10-213402-one-periodic-han-folding-is-determinant-one.md) |

## Current opportunities

- Maintain the v1 source audit as a verified structural reference (formerly
  supplying KLS input to the now-dormant
  [`phantom-counterexample`](../phantom-counterexample/LEDGER.md) campaign).
  The explicit tau-Han/plus-global-dimension calculation is parked by owner
  direction.
- Check any revision of arXiv:2608.00177 against the v1 enhancement and
  partial-resolution arguments before changing R1's evidence version.
- Preserve the distinction between additive singular invariants, now treated
  uniformly in the new campaign, and non-derived-invariant module data.
