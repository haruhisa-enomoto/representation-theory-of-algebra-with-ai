Date: 2026-07-14T21:25:41+09:00
Agent: codex
Type: synthesis

# Cotilting factor dictionary synchronization

## Coverage

This synchronization covers the owner-requested record
`2026-07-14-212443-codex-cotilting-factor-old-new-wall-dictionary.md` and the
exact source check of H. Enomoto, *Classifying exact categories via Wakamatsu
tilting*, J. Algebra 485 (2017), 1--44.  It refines the marked factor-tau
opportunity; it does not start a relative-OP campaign or resume corank five.

## Canonical addition

When `R` is a functorially finite submodule-closed subcategory of `mod A`, the
published theorem gives `E_R=(mod A)/[R]` a relative exact structure with
`0`-kernels, enough projectives and injectives, and an exact realization as a
`1`-cotilting torsion-free class in finite type.  Its walls are

```text
P(E_R)=add pi(A,tau^-R),       I(E_R)=add pi(DA,tau R).
```

The dual theorem for quotient-closed `R` gives a torsion-class realization
and `0`-cokernels.  In representation-finite type the finiteness and
functorial-finiteness hypotheses are automatic.

This identifies the factor wall as an old/new decomposition.  For
quotient-closed `R` and `B` containing `R`, ambient quotient closure of `B`
is detection in `(mod A)/[B]` from the old wall `pi A`, whereas deflation
closure of `B/[R]` in `E_R` permits all relative projectives, including the
new shell `pi(tau^-R)`.  Thus ambient quotient-closed supersets map into the
relative deflation-closed family; the only possible discrepancy is a
new-shell-only witness.  The injective/inflation statement is dual.

The paper's quotient-functor proposition also gives, in the noetherian
functorially finite scope,

```text
quotient-closed R iff mod A -> (mod A)/[R] preserves epimorphisms,
```

dually for submodule closure and monomorphisms.

Finally, finite type plus `0`-kernels gives the one-way implication
`deflation-closed => right rejective`; dually `0`-cokernels gives
`inflation-closed => left rejective`.  No converse is asserted.

## Program consequence

The marked one-step state now has a published exact-category realization on
closed factors.  The first discriminator is the semisimple/simple-projective
factor: compare the old-wall ambient interval profile with the full relative
profile by isolating the `tau^-S` new-projective correction and its `tau S`
dual.  Arbitrary indecomposable-projective deletion remains outside the
theorem because `add P` is generally not closed.

No coefficient equality or general relative OP theorem follows from this
dictionary.  Ordinary OP for the Morita/cotilting realizing algebra does not
automatically restrict to the torsion(-free) class.

## Proposed ledger changes

- Add the published exact-factor wall theorem and the old/all-wall closure
  dictionary as a durable row.
- Refine the marked one-step opportunity to start at the APR shell correction.
- Add the scope distinction to the adversarial checklist.
- Synchronize through this note without changing owner direction or active
  mode.
