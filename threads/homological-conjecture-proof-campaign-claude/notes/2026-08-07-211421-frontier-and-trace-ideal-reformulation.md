# GBC frontier check and the trace-ideal reformulation

Date: 2026-08-07T21:14:21+09:00
Agent: claude

## Frontier (literature)

Cruz--Marczinzik, arXiv:2404.02274v1, state the TFAR conjecture (their
Conjecture at TeX lines 481--483) and record only: it follows from TC1,
hence from NC (line 486).  Their Proposition at lines 449--455 proves the
Iwanaga--Gorenstein case directly (`pd D(A) = g` finite forces
`Ext^g(D(A), A) != 0` by ARS VI.5.5).  They also pose the open Question
(lines 489--492): does an algebra with `m` simple modules and
`2m`-torsion-free AR sequences have to be self-injective?  True for
Nakayama algebras.  No other partial results are stated in either source.
So the campaign's frontier is exactly the four known classes recorded in
the grounding note.

Proof-shape consequence: since every known algebra of infinite dominant
dimension is self-injective (a non-self-injective one would refute NC), the
GBC hypothesis class contains no known nontrivial examples.  A realistic
proof is therefore a quantitative bound theorem — `domdim A >= f(A)` plus
`Ext_A^i(D(A), A) = 0` for `i <= g(A)` forces self-injectivity, with `f, g`
computable invariants (e.g. the `2m` of their Question).  Any such bound
proves `GBC_all` and is testable on finite-dominant-dimension algebras,
which the unbounded statement is not.

## Torsion identity and the ideal U

For a left module `M`, `t(M) := ker(M -> M**) ≅ Ext_{A^op}^1(Tr M, A)`
(arXiv:2404.02274v1, TeX lines 497--506).  For `M = D(A)`,
`Tr(D(A)) = τ^{-1}(A_A)`.

Define `U := tr_{D(A)}(A)`, the trace ideal of injectives: the set of
`a ∈ A` such that multiplication by `a` on the regular module factors
through an injective module.  `U` is a two-sided ideal.

Claim (proved/agent, elementary):

```text
t(D(A)) ≅ D(A/U)     and     Core <=> U = A.
```

Proof.  A map `A -> D(A)^n -> A` sends `1` to an element of `U`, and
conversely `ℓ_a` for `a ∈ U` factors through `add D(A)` because every
injective is a summand of some `D(A)^n`.  So the reject
`Rej_{D(A)}(A) = t(D(A))` is `D(A/U)` by dualizing
`0 -> U -> A -> A/U -> 0` against the trace/reject duality: a functional
kills all images of maps `D(A) -> A` iff it kills `U`.  The Core statement
`t(D(A)) = 0` is then `U = A`.  (Consistency: AR duality gives
`Ext^1(τ^{-1}A, A) ≅ D(\overline{Hom}(A, A))`, and
`\overline{Hom}(A,A) = A/U = 0` iff the identity factors through an
injective iff `A` is self-injective — Reduction 1 rederived.)  ∎

Consequences under the GBC hypotheses:

- (H1) plus Reiten's grade formula (arXiv:2404.02274v1, Theorem at TeX
  lines 510--515 and its full version) force `grade` of every torsion
  module to be at least `domdim A`; hence `Ext_A^i(D(A/U), A) = 0` for all
  `i >= 0`.
- `U ⊇ AeA` for the QF-3 idempotent `e` (minimal faithful
  projective-injective `eA`), because `eA ∈ add D(A)`.  Whether `U = AeA`
  in general is unknown; it holds on the gendo-symmetric stratum, where
  `D(A) ≅ Ae ⊗_{eAe} eA` gives `U = AeA`, and `U = A` becomes exactly
  "every self-orthogonal generator over a symmetric algebra is
  projective" — the correct specialization to the known hard kernel.
- Attack toolbox for `U`: Auslander--Platzeck--Todorov homological theory
  of idempotent ideals, stratifying-ideal recollements, and the iterated
  trace filtration of `A/U`.

## Next round

1. Calibrate `U` on boundary examples (Auslander algebra of `k[x]/(x^2)`,
   SGC extension algebras of non-Dynkin path algebras): is `U = AeA`?
   How do `t(D(A))` and the grade bound behave as `domdim` grows?  These
   test mechanisms only; the hypothesis class itself has no known
   nontrivial members.
2. Develop the quantitative target: what bound on `domdim` plus bounded
   Ext-vanishing forces `U = A`?  Their `2m` Question is the model case.

## Canonical implications

- Ledger updated: Core restated as `U = A`; proof shape fixed as a
  quantitative bound theorem.
