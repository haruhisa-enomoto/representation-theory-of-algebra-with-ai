# Campaign: audit arXiv:2607.28011v1

Status: resolved

## Exact target

Audit Weiqing Li, *On a proof of the Gorenstein Symmetry Conjecture*,
arXiv:2607.28011v1, which claims that every Artin algebra `Λ` satisfies

```text
id(Λ_Λ) < infinity  <=>  id(_Λ Λ) < infinity.
```

The audit must decide whether the cited version proves this claim. Modules in
the paper are right modules unless explicitly passed to `Λ^op`.

## Scope and exclusions

The owner authorized a new durable review thread on 2026-07-31. Exact reading
of the versioned arXiv source, reconstruction of every load-bearing argument,
and targeted verification of every cited result used in those arguments are
in scope. Related references may be followed as far as needed to distinguish
a genuine theorem from a circular, misstated, or inapplicable dependency.

There are no owner exclusions. The review does not authorize editing the
paper or contacting its author.

## Resolution standard

The campaign resolves in either of two ways:

1. identify one or more concrete gaps that prevent the paper's argument from
   proving Gorenstein symmetry, with exact locations and enough mathematical
   detail for independent checking; or
2. verify the full proof and every load-bearing cited result, including
   hypotheses, module sides, finiteness conventions, and logical dependence,
   to a level justifying high confidence that the conjecture is proved.

A suspicious line, unverified citation, equivalent reformulation, or failure
to find a gap is not completion.

## Return conditions

Return on resolution, a precise external-source obstruction, an owner
dependency, or clearly diminishing expected value after the complete
dependency graph has been audited.

## Resolution

Resolved negatively on 2026-07-31. Corollary 2.5 is false; the explicit
counterexample over `k[t]/(t^3)` is recorded in
[`2026-07-31-130459`](notes/2026-07-31-130459-false-filtration-corollary-breaks-the-proof.md).
Theorem 3.5(2) depends on that corollary, so Theorems 3.8 and 3.9 do not
prove Gorenstein symmetry.
