# Campaign: settle Gorenstein symmetry over a field

Owner direction (2026-12-12, renewed campaign): "Settle GSC. You can assume any field assumption like k=C or k=F_2 or k: char 7 etc."

Interpretation (agent): The finite dimension remains unrestricted. A proof for all finite-dimensional algebras over any one field, or a single counterexample over any field, suffices.

Outcome (2026-12-12, updated after publication & Lean formalization): The [finite-dimensional counterexample](../gorenstein-symmetry-counterexample/CLAIMS.md#255-gorenstein-symmetry-fails-over-every-field) resolves this campaign negatively over every field (`proved/literature`, published as [`hexagon:2612.01488v1`](https://hexagonmath.org/2612.01488v1) Theorem A + Tang v2 audit [`hexagon:2612.01633v2`](https://hexagonmath.org/2612.01633v2); Lean 4 formalization of Theorem A registered as [`PALOMAR-2026-12-23-000024`](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-23-000024&version=1)).

The [result through dimension two](notes/2026-12-12-082341-gorenstein-symmetry-through-dimension-two-and-the-next-tilting-test.md) leaves dimension three as the first open case.

Owner direction (2026-11-18, renewed GSC goal): "Settle Gorenstein symmetry conjecture under any suitable field assumption: you can assume a field is finite, a field is F_3, a field is C, a field is F_9(t) etc."

Interpretation (agent): The exact target is again unrestricted in the
finite self-injective dimension.

Owner direction (2026-11-18, clarification of field examples): "Do not literally treat F_3 or C as special case, they are just EXAMPLES, not something I want you to attack with."

Interpretation (agent): Choose a field hypothesis when the argument uses it.
The named fields carry no research priority.

Owner direction (2026-11-18, after the corner and periodic-resolution results): "Actually I suspect the conjecture has counterexample, especially after OpenAI refutation of ARC or Tachikawa or finitistic dim conjectures. So I want you to look for counterexamples, not for proofs"

Interpretation (agent): Pursue the refutation branch of the target in the
[counterexample campaign](../gorenstein-symmetry-counterexample/CAMPAIGN.md).

On 2026-09-12 the owner authorized a focused full-resolution campaign:
"set goal for first 'self-inj-dim two case' settle, and do campaign for
that ... concentrate on dim 2 case." This was the active target until the November renewal.

Authorized by the owner on 2026-07-24 as a new-thread full-resolution
campaign: "Your job is to prove Gorenstein symmetry conjecture. ... Goal is
achieved if you prove GSC under any field assumption you like, e.g.
alg-closed, finite field, GF(2), etc."

The owner renewed the campaign on 2026-09-05: "Begin campaign! You can assume
our field is good, like k = C or k = F_2 or k alg-closed or k: char zero
etc." That renewal concerned the broader target; the September 12
direction narrows the then-current campaign to self-injective dimension two.
The renewed attack starts with an audit of the field reductions and then
uses the special structure of the dual regular module; it is not restricted
to the earlier route census or to a predetermined field.

## Exact target

Fix a base field `k`. The campaign may impose any genuine assumption on `k`
(algebraically closed, finite, `GF(2)`, perfect, ...), chosen freely per
route. The target is:

```text
For every finite-dimensional k-algebra A,
    id(_A A)<infinity  implies  id(A_A)<infinity.
```

Here `id` is the self-injective dimension of the regular module on the
stated side; modules are finitely generated. Applying the same assertion
to the opposite algebra covers the other orientation. A proof for all
finite-dimensional algebras with the displayed hypothesis over at least
one field completes the field-restricted goal. The result through finite-side dimension two is partial progress.

## Conventions

Those of the sibling thread
[`gorenstein-symmetry-counterexample`](../gorenstein-symmetry-counterexample/LEDGER.md):
`D = Hom_k(-, k)`; a minimal injective coresolution of `_A A` dualizes to a
minimal projective resolution of the right module `D(A)`, so
`id(_A A) = pd(D(A)_A)` and `id(A_A) = pd(_A D(A))`. Both `id`s and both
`findim`s are Morita invariant, so `A` may be assumed basic. QPA computations
use right modules over exact fields.

## Completion standard

- Completion: a proof of the displayed target at its full scope
  (`proved/agent` at minimum, written for owner checking), or a certified
  refutation. A certified counterexample would belong canonically to the
  sibling counterexample thread and would settle this campaign negatively.
- Valuable but not completion: proofs for restricted algebra classes,
  closures of finite strata, equivalent-strength reformulations, or
  candidate arguments with unresolved steps.

## Scope and limits

- Theory work, targeted literature (Benson archive and arXiv per
  `docs/LITERATURE.md`), and QPA-engine computations are in scope.
- The sibling counterexample thread's certified exclusions and computations
  may be used; its owner direction must not be changed from here.
- Census claims are cited as `homological-implications:<n>`; corrections to
  census state follow the usual checkpoint rules.
- Return to the owner on resolution, a precise obstruction, an owner
  dependency, or clearly diminishing expected value.

## Working rhythm

Strata per `docs/CAMPAIGN-CONTRACT.md`: each stratum ends with a definite
statement, a durable note when warranted, a ledger update, and a scoped
commit.
