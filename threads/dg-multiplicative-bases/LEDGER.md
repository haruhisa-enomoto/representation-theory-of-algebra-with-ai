# Thread: Multiplicative bases of dg algebras

Status: resolved (fixed-algebra assertion refuted 2026-11-04, also with ∂J⊆J² on 2026-12-31)
Active mode: none
Last updated: 2026-12-31T20:46:38+09:00 by Codex
Claim catalog: [CLAIMS.md](CLAIMS.md)
Active state: none
Question catalog: none
Research question list: none

## Owner direction

Owner direction (2026-11-04; discussion of a dg analogue of multiplicative
bases for representation-finite algebras):

> Okay then I want you to create new thread about multiplicative basis of dg algebras, and first search for counterexamples of your proposed strong compatibility requirements of differentials, so that we are sure we will try to prove something which can not be easily refuted.

Interpretation (agent): create this thread and conduct an initial directed
search against strict dg-basis definitions. Keep multiplication unsigned;
test zero/single-vector differential outputs with and without signs, and
distinguish bases on a given presentation from existence on a finite
quasi-isomorphic dg model. This does not authorize a full-resolution campaign
or resume the separate characteristic-two configuration campaign.

Owner direction (2026-11-04; selecting the first target after discussing
unrestricted differentials):

> I think just ` A basis of the given finite-dimensional dg algebra ` will be the first thing we should investigate and try to prove, not your proposed weak version allowing quasi-isomorphic replacements, but I am not sure because I am noob of dg settings. Wdyt?

Interpretation (agent): prioritize the fixed-algebra question and evaluate
its plausibility; do not silently substitute the finite-model existence
question. The resulting counterexample below refutes the unrestricted
unsigned version and, in characteristic zero, its signed relaxation.

## Conventions

Use cohomological grading, right dg modules, and travel-order path products.
The intended existence setting is a proper connective d-truncated algebra
over an algebraically closed field with finite C_d(Λ). Individual
counterexample statements below hold over more general fields.

A homogeneous multiplicative basis contains primitive identities, respects
their corners, and has products in B∪{0}. A normed basis also respects all
powers of the ordinary radical of the underlying finite-dimensional algebra.
Strict dg algebras are the working objects; no A∞ basis condition is imposed.
The earlier A∞ proposal
remains a separate formulation, not this thread's selected definition.

## Current theory map

- [Claim 4](notes/2026-12-31-204638-no-multiplicative-basis-even-without-linear-differential-terms.md): even under ∂J⊆J², multiplication can fail over every field, allowing arbitrary scalar products. The local example is quasi-isomorphic to the dual numbers. Directed examples include one in the literal two-layer chain range.
- [Claim 3](CLAIMS.md#3-finite-windows-do-not-force-a-basis-of-the-given-dg-algebra):
  connected local dg algebras quasi-isomorphic to k need not have homogeneous
  unsigned multiplicative bases, even with no differential compatibility;
  a characteristic-zero example also excludes signed multiplication.
- [Claim 1](CLAIMS.md#1-single-output-differentials-fail-in-finite-window-examples):
  single-output compatibility fails even allowing arbitrary scalar outputs;
  examples include a quadratic dg path presentation and a dg algebra
  quasi-isomorphic to k.
- [Claim 2](CLAIMS.md#2-unsigned-differential-sums-fail-outside-characteristic-two):
  a normed multiplication table can force negative differential coefficients;
  allowing signed sums succeeds on that same example.
- The [proof note](notes/2026-11-04-220011-differential-compatibility-counterexamples.md#4-scope-of-the-refutations-and-a-nonformal-positive-control)
  separates these fixed-presentation refutations from the open finite-model
  questions and retains a nonformal positive control.

All new proofs are proved/agent, not independently audited or owner-checked.
The initial search produced no counterexample to existence after replacing
the algebra by a finite-dimensional quasi-isomorphic dg model.

## Current opportunities

The selected fixed-algebra assertion fails even with ∂J⊆J² and in the literal chain range for every d≥2. Every new counterexample has a finite quasi-isomorphic model with a path basis. The replacement question remains separate from the owner's selected target.

The extended-module thread owns the
dg-standardness and finite-window results. The
[conceptual multiplicative-basis thread](../multiplicative-basis-conceptual-proof/LEDGER.md)
owns the classical projective-corner normalization and scalar-removal inputs.
This thread owns subsequent dg-basis definitions, obstruction tests and
existence results.
