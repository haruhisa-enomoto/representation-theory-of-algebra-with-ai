# Stai density conjecture: the restricted reverse-gradability obstruction

Date: 2026-08-19T21:18:37+09:00
Agent: Codex (GPT-5)

## Target and status

Torkil Stai's formal conjecture in *The triangulated hull of periodic
complexes*, arXiv:1510.03574v1, TeX lines 1185--1193, says that for every
finite-dimensional algebra `Lambda` of finite global dimension and every
`n>=1`, the compression embedding

```text
Delta_n: D^b(mod Lambda)/Sigma^n -> D_n(mod Lambda)
```

is dense if and only if `Lambda` is piecewise hereditary.  The standing
scope is an arbitrary field and finitely generated right modules (lines
104--105).  This note does **not** resolve the conjecture.  It records the
exact obstruction reached by the campaign and explains why the present
routes have diminishing expected value.

## Exact reformulation at period one

Put

```text
R = Lambda[epsilon]/(epsilon^2),  deg Lambda=0,  deg epsilon=1.
```

A finite-dimensional ungraded right `R`-module whose restriction to
`Lambda` is projective is exactly a relatively projective differential
`Lambda`-module `(P,d)`.  A finite-dimensional graded right `R`-module whose
restriction to `Lambda` is projective is exactly a bounded complex of
finitely generated projective `Lambda`-modules.  Forgetting the grading is
compression.

Consequently, density at period one is equivalent to the following
restricted gradability property:

> (RP-F4) Every finite-dimensional ungraded `R`-module whose underlying
> `Lambda`-module is projective admits a compatible finite `Z`-grading.

Here is the only potentially nonformal direction.  If `(P,d)` is isomorphic
in `K_1(proj Lambda)` to the compression of a bounded projective complex,
then the two objects become isomorphic after adjoining contractible summands
in the Frobenius category of differential projectives.  Contractible
summands are gradable, and a direct summand of a finite-dimensional gradable
module over a graded Artin algebra is gradable.  Thus stable gradability
already implies literal gradability.  Stai uses precisely this
stable-to-literal argument in arXiv:1602.06795v2, TeX lines 196--200; the
compression description is at lines 127--145.

On the graded side, after deleting contractible summands, the graded length
minus one of an indecomposable such `R`-module is the length of the
corresponding indecomposable object of `K^b(proj Lambda)`.  Hence

> (RP-F3) The graded lengths of indecomposable graded `R`-modules whose
> underlying `Lambda`-module is projective are uniformly bounded

is equivalent to finite strong global dimension.  Happel--Zacharia define
strong global dimension by this supremum and prove that it is finite exactly
when `Lambda` is piecewise hereditary; see *A homological characterization
of piecewise hereditary algebras*, derived text lines 43--65 and Theorem 3.2
at lines 457--480.

Thus, at period one, Stai's unknown converse is exactly

```text
(RP-F4)  ==>  (RP-F3).
```

This is a relative-projective version of a recognized open reverse-
gradability implication.  For a general graded right Artinian ring, Dugas
proves `(F3)=>(F4)` (arXiv:1808.01375v1, TeX lines 154--173) and explicitly
asks whether `(F4)=>(F3)` (lines 491--494).  Dugas's question does not
logically subsume the restricted implication above, so it is not a proof
that Stai's conjecture is equivalent to another named open problem.  It does
show exactly why the available graded-module machinery runs in the wrong
direction: bounded graded width forces gradability, whereas the conjecture
needs gradability to force bounded width in a distinguished exact
subcategory.

## Routes exhausted

1. **Strong-global-dimension route.**  Happel--Zacharia construct
   indecomposable bounded projective complexes of arbitrarily large length
   when `Lambda` is not piecewise hereditary (derived text lines 457--480).
   Compression makes each one gradable; unbounded width alone does not
   produce a single nongradable finite differential module.  Turning their
   family into such a module is precisely the missing `(RP-F4)=>(RP-F3)`
   contrapositive.

2. **Periodic-complex route.**  Stai proves that an indecomposable periodic
   projective complex supplies a nongradable object
   (arXiv:1510.03574v1, TeX lines 1102--1129).  This detects a non-triangular
   algebra through an oriented cycle.  The unresolved stratum is triangular
   but not piecewise hereditary; its directed projective order prevents this
   construction from closing into a minimal periodic cycle.  Arbitrarily
   long bounded complexes do not supply that missing return map.

3. **Known gradability theorems.**  Gordon--Green's direct-summand and
   uniqueness results, their sequel on graded representation theory, and
   Dugas's pure-projective criterion all support the forward implication.
   None supplies the required reverse implication, even before imposing the
   relative-projective restriction.

4. **Current-source audit.**  Stai's follow-up arXiv:1602.06795v2 proves
   period-independence in its basic algebraically closed setting (TeX lines
   146--194) and the conjecture for stably hereditary and gentle one-cycle
   algebras (lines 361--386).  Jian Liu's arXiv:2109.08831v1 extends the
   triangulated-hull framework, and Chaio--Gonzalez Chaio--Pratti--Souto
   Salorio, arXiv:2304.04844, prove density from finite strong global
   dimension.  No checked source provides the converse or a counterexample.

## Campaign decision

The Stai conjecture remains `open`.  The reduction above is useful reusable
progress, but it is equivalent-strength reformulation rather than a
resolution.  With the direct construction, strong-global-dimension, and
graded-module routes all meeting the same reverse implication, the campaign
pivots to a different formally stated paper conjecture.
