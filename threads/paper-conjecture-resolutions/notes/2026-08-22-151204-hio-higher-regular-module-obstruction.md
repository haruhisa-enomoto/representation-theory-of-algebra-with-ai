# Herschend--Iyama--Oppermann regular-module conjecture: campaign obstruction

Date: 2026-08-22T15:12:04+09:00
Agent: Codex (GPT-5)

## Target and status

Herschend--Iyama--Oppermann, *n-Representation infinite algebras*,
arXiv:1205.1272v1, Conjecture 6.9 (`arxiv-source.tex:2470-2477`) asserts
that, for every positive integer `n`, every field `K`, and every
ring-indecomposable finite-dimensional `n`-representation-infinite
`K`-algebra `Lambda`, the category

```text
R = {X in mod Lambda | nu_n^i(X) lies in mod Lambda for every i in Z}
```

of finitely presented left `n`-regular modules is nonzero.  The source proves
the classical `n=1` case, so the unresolved scope is `n>=2`.

Status: **open**.  This investigation produced neither a proof nor a
counterexample.  The target is released at the exact realizability obstruction
below; it is not a campaign success.

The internal settled-conjecture index and exact repository searches contain no
prior resolution.  An uncapped forward-citation audit through Semantic Scholar
and OpenAlex found no exact settlement.  Diyanatnezhad--Nasr-Isfahani,
*Higher regular modules* (arXiv:2506.13136v1), still presents the statement as
a conjecture (`main.tex:330-335`).

## Routes tested

For a nonzero regular module `X`, its dimension vector has a two-sided orbit
under the Coxeter transformation which remains in the nonnegative cone.  This
gives a necessary numerical condition and a useful counterexample filter, but
not a module-realization theorem.  On the explicit non-tame tensor-product
family inspected from arXiv:2506.13136v1, the Coxeter polynomial has reciprocal
off-unit roots and admits compatible nonnegative two-sided directions; the
numerical filter therefore does not force `R=0`.  More importantly, those
tensor-product examples and their standard higher-APR descendants inherit
known regular modules, so they cannot supply a counterexample.

The higher-preprojective route asks for a nonzero finite-dimensional graded
object with the required two-sided behavior.  In tame/noetherian examples such
objects arise from familiar point-like or finite-dimensional graded quotients.
For a general `n`-representation-infinite algebra, however, the associated
higher preprojective algebra need not come with the graded coherence or
noetherian hypotheses that make such a quotient available.  A nonnegative
Coxeter orbit does not by itself realize a module, much less one surviving all
positive and negative powers of `nu_n`.

The self-extension criterion in arXiv:2506.13136v1 says that an indecomposable
object of the source paper's category `C^0` having a nonzero self-extension in
one of degrees `1,...,n` must lie in `R`; projective and injective
indecomposables have no such self-extensions.  Turning this into existence of a
regular object would require a theorem guaranteeing a suitable self-extending
indecomposable in `C^0`.  At the present level of generality this is essentially
a higher second-brick/Brauer--Thrall-type existence step, not a consequence of
the defining `n`-representation-infinite hypotheses.

## Precise obstruction

Both credible proof routes stop at the same missing implication:

```text
n-representation-infinite
    => a realizable nonzero two-sided regular object.
```

The Coxeter action supplies only numerical shadows, while the graded
preprojective and self-extension approaches need finiteness or existence input
not present in the conjecture's hypotheses.  Conversely, every explicit
non-tame family located in the current source trail already carries regular
modules, so further testing of those families has no counterexample value.

A worthwhile resumption needs either (i) a new general existence theorem for a
finite-dimensional graded higher-preprojective object, (ii) a theorem forcing a
self-extending indecomposable in `C^0`, or (iii) a genuinely non-tame
`n`-representation-infinite construction outside the regular-producing
families, together with a categorical proof that all possible regular modules
vanish.  Extending the present numerical screens cannot close the realizability
gap.

## Canonical implications

- Release Herschend--Iyama--Oppermann Conjecture 6.9 as open at this
  obstruction.
- Add no claim and no settled-conjecture entry.
- Do not resume the same Coxeter-orbit screen without a new realizability
  theorem or a genuinely different candidate family.
