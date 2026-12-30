Date: 2026-07-14T22:23:13+09:00
Agent: codex
Type: synthesis
Strand: marked-ideal-factors
Campaign: one-sided-factor-gap
Related strands: cotilting-factors, exact-rejectivity

# Torsion image-reduction proof: independent audit addendum

The proof in
`2026-07-14-221801-codex-torsion-image-reduction-closes-one-sided-gap.md`
was independently checked twice.  Both audits found the image-reduction and
dual kernel arguments correct.

For its abstract form, read the approximation hypothesis as follows:

```text
T is an additive Krull--Schmidt torsion class with inherited exact structure;
D is full, additive, summand-closed, and contravariantly finite,
so a right-minimal right D-approximation exists.
```

Use the dual assumptions for the torsionfree lemma.  These conditions are
automatic in the representation-finite ideal-factor application.

For the realization step, ordinary Matlis duality sends an `R`-conflation in
`mod A` to a `D R`-conflation in `mod A^op`: it simply interchanges the two
defining Hom-exactness conditions.  It therefore identifies the canonical
exact category `E_R^op` with the canonical factor by `D R`.  Applying
Enomoto's written submodule-closed theorem there and dualizing the resulting
torsionfree realization gives the inherited-exact torsion-class realization
used in the quotient-closed case.

Thus no hypothesis repair affects the program conclusion:

```text
R quotient-closed or R submodule-closed
    implies Dfl=RR and Infl=LR
```

for every full additive subcategory of the representation-finite canonical
factor.

## Proposed ledger changes

- When recording the torsion image-reduction lemma, include Krull--Schmidt,
  summand-closure, and existence of minimal approximations explicitly; note
  that these are automatic in the finite factor.
- Record that Matlis duality preserves the canonical relative-conflation
  structure while interchanging its two Hom-exactness conditions.
