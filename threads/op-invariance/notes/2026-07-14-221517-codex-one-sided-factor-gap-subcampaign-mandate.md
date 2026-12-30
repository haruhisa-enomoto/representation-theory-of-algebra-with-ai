Date: 2026-07-14T22:15:17+09:00
Agent: codex
Type: theory
Strand: marked-ideal-factors
Campaign: one-sided-factor-gap
Related strands: cotilting-factors, factor-tau-ladders, exact-rejectivity

# One-sided closed factors: exact-closure/rejectivity gap mandate

## Exact target

The one-simple and semisimple packets are two-sided closed, so their canonical
factors have both the handed mechanisms needed to identify relative exact
closure with intrinsic rejectivity.  The next discriminator removes one of
those mechanisms.

Let `R` be quotient-closed, not assumed submodule-closed, and let

```text
E_R=(mod A)/[R]
```

carry its canonical dual `R`-conflation exact structure.  It has enough
projectives and injectives and `0`-cokernels, but need not have `0`-kernels.
On the right side compare

```text
Dfl(D): D is deflation-closed in E_R,
RR(D):  D is right rejective in the underlying additive category.
```

The obscure axiom gives the universal implication

```text
RR => Dfl.
```

The exact target is to decide the converse on this realizable one-sided
factor class.  Either prove equality under the weakest natural factor
hypothesis, or give a certified minimal quotient-closed `R` and subcategory
`D` with

```text
Dfl(D) and not RR(D),
```

together with the exact marked-AR/Hom obstruction to monicity of the minimal
right approximation.  The dual target is `Infl` versus `LR` for a
submodule-closed killed `R`.

## Required output

A strict example must include:

- an actual representation-finite algebra and a direct-sum-safe certificate
  that `R` is quotient-closed;
- the canonical factor exact wall and a proof that `D` is deflation-closed;
- the minimal right `D`-approximation of every relevant outsider, with a
  categorical monicity test showing the failure of `RR`;
- a note, JSON certificate, and permanent verifier if computation is used;
- minimality in an explicit measure, or an accurately scoped bounded
  minimality statement.

If equality survives the battery, a bounded census alone does not prove it.
The structural task is then to identify what replaces the missing
`0`-kernel factorization or to isolate the exact remaining lemma.

## First-contact battery

```text
hereditary A2 and every A3 orientation,
radical-square-zero A3,
hereditary A4 line and mixed orientation,
outward D4,
lollipop and commutative square if the hereditary boundary survives.
```

Enumerate quotient-closed killed subcategories, not arbitrary vertex sets.
The dual search may be obtained by opposite categories, but handed labels
must be normalized before comparing witnesses.

## Guardrails

- This is an in-program exact subcampaign, not a full OP or corank-five
  campaign.
- A naked factor by arbitrary `add P` remains outside the target.
- Do not infer `Dfl=>RR` from enough projectives alone; the known proof uses
  a deflation--monomorphism factorization supplied by `0`-kernels.
- A failure of categorical subobject closure for the next killed packet is
  not by itself a `Dfl/RR` counterexample.
- Keep relative exact deflations separate from arbitrary categorical
  epimorphisms in the factor.

## Proposed ledger changes

- Treat this as the active exact subcampaign under O9.
- On completion, record the universal equality criterion or the minimal
  realizable separation and replace O9 by the resulting structural boundary.
