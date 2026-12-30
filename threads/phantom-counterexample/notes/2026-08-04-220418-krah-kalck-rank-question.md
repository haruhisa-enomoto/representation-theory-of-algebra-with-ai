# The Krah--Kalck phantom example answers the presilting Rank Question

Date: 2026-08-04T22:04:18+09:00
Agent: codex

## Status and scope

This note records a useful cross-identification, not a new counterexample.
Krah's maximal-length nonfull exceptional collection and Kalck's
finite-dimensional-algebra realization give an exact negative answer to the
named Rank Question for presilting complexes.  All constructional ingredients
and the decisive full-rank property are already in the 2023 papers.  The owner
therefore designated this as real campaign progress but not campaign
completion and not a publication-level novelty claim.

## The named question

Liu--Zhou work over an algebraically closed field with a finite-dimensional
algebra `Lambda`.  They call `S in D^b(mod Lambda)` presilting when

```text
S in thick(Lambda)
and
Hom(S,S[i])=0 for every i>0.
```

Their **Rank Question for presilting complexes** asks whether

```text
S presilting and |S|=|Lambda|  =>  S silting,
```

where vertical bars count nonisomorphic indecomposable direct summands.  The
field and algebra conventions occur at arXiv:2302.12502v2, TeX lines 241--249;
the definitions and exact named question occur at lines 270--283.  The same
version says that the rank-condition replacement was open in general at line
266 and explains at lines 287--297 that its own gentle example does not answer
the Rank Question negatively.

## The Krah--Kalck example

Let `X` be the blowup of `P^2_C` at ten general points.  With `H` the pullback
of a line and `E_i` the exceptional divisors, put

```text
D_i = -6H + 2 sum_j E_j - E_i,
F   = -19H + 6 sum_j E_j.
```

Krah proves that

```text
(O_X, O_X(D_1), ..., O_X(D_10), O_X(F), O_X(2F))
```

is an exceptional collection of length 13 which is not full
(arXiv:2304.01269v2, TeX lines 313--322 and 442--458).  He then explicitly
forms

```text
P = O_X
    direct-sum (direct-sum_i O_X(D_i)[2])
    direct-sum O_X(F)[4]
    direct-sum O_X(2F)[6].
```

Krah states that `P` is presilting but not silting and that it has exactly
`rank K_0(X)=13` nonisomorphic indecomposable summands; see lines 338--342.

Kalck supplies the ordinary-algebra realization.  A tilting bundle `T` on `X`
gives a finite-dimensional complex algebra

```text
Gamma = End_X(T)
```

of finite global dimension and a triangle equivalence

```text
Phi: D^b(coh X) ~= D^b(mod Gamma).
```

See arXiv:2304.08417v1, TeX lines 263--293.  Kalck also proves directly that a
nonfull exceptional sequence of length `rank K_0` produces a full-rank
presilting object which is not silting or completable, and applies this to
Krah's example; see lines 329--363.

## Exact consequence

**Proposition (proved/agent cross-identification).**  There is a basic
finite-dimensional complex algebra `Gamma` of finite global dimension and a
basic object `S in K^b(proj Gamma)` such that

```text
|S| = |Gamma| = 13,
Hom(S,S[i]) = 0 for every i>0,
thick(S) != K^b(proj Gamma).
```

Consequently, the Rank Question for presilting complexes has a negative
answer.

**Proof.**  Take `S=Phi(P)`, replacing `Gamma` by its Morita-basic
representative if desired.  The equivalence preserves positive self-Hom
vanishing, indecomposability, isomorphism classes, and thick generation.  Thus
`S` is presilting and has 13 summands.  Since `Gamma` has finite global
dimension,

```text
D^b(mod Gamma) = K^b(proj Gamma) = thick(Gamma).
```

The number `|Gamma|` of nonisomorphic indecomposable projective summands of the
regular module equals the number of simple modules and hence
`rank K_0(Gamma)=rank K_0(X)=13`.  Finally, shifting the members of an
exceptional collection does not change the thick subcategory they generate,
so `thick(P)` is the proper exceptional component whose nonzero orthogonal is
Krah's phantom.  Therefore `S` is not silting.  This is precisely the negation
of Liu--Zhou's question.  The argument is also contained componentwise in
Kalck's Lemma at lines 349--354 and Corollary at lines 357--363.  QED.

## Relation to KLS and novelty audit

Kong--Liu--Shen use exactly the same surface, tilting algebra, exceptional
collection, and nonzero phantom as their input; see arXiv:2608.00177v1, TeX
lines 767--849.  The Rank Question consequence occurs **before** KLS
periodization and partial-resolution realization.  Thus reverse-engineering
KLS led naturally to the observation, but its mathematics is the existing
Krah--Kalck construction rather than a new use of the folded KLS algebra.

There is no basis for a priority claim.  Krah v2 explicitly cites Liu--Zhou and
emphasizes the additional equality between the number of summands and
`rank K_0`; Kalck explicitly transports the example to a finite-dimensional
algebra.  The later paper *Fishing for complements*, arXiv:2402.13356v2, TeX
lines 244--249, cites Liu--Zhou and Kalck together as sources of
noncompletable presilting objects.  Whether any author intended the exact
name “Rank Question” is immaterial: the counterexample and its decisive rank
property were already recorded.

Liu--Zhou formally call the target a named *Question*, not a conjecture.  That
nomenclature is another reason not to use this observation to close a campaign
whose goal is a genuinely new counterexample to a named conjecture.

## Canonical implications

- Record the finite-dimensional negative answer to the presilting Rank
  Question as a proved cross-identification.
- Do not advertise it as a new construction, an unnoticed result, or a
  campaign resolution.
- Strengthen the campaign resolution standard: an immediate reformulation or
  transport of a counterexample already present in the literature is progress
  only.  Completion requires a genuinely new KLS-derived counterexample or
  theorem.
