# Rejective is strictly stronger than bireflective

Date: 2026-08-28T22:31:33+09:00
Agent: Claude (Opus 5)

## Question

The manuscript defined a *two-sided rejective* subcategory as one whose
inclusion has both adjoints, and applied `[IyamaTauII, Theorem 6.1]` to it.
Iyama's Definition 5.1(1) asks for more: a right adjoint whose counit is a
monomorphism and a left adjoint whose unit is an epimorphism.  The question
was whether the extra conditions are automatic, by a short argument or by a
known result.

## Answer: they are not automatic, and Iyama says so

`references/derived/text/iyama-rejective-subcategories-artin-algebras-orders.txt`,
Definition 1.5(1):

> A subcategory `C'` of an additive category `C` is called right (resp. left)
> rejective if the following equivalent conditions are satisfied.
> (i) Any `X` in `C` has a monic right (resp. epic left) `C'`-approximation.
> (ii) The inclusion functor `C' -> C` has a right (resp. left) adjoint with a
> counit `eps^-` (resp. unit `eps^+`) such that `eps^-_X` is monic (resp.
> `eps^+_X` is epic) for any `X` in `C`.
> ... Any right (resp. left) rejective subcategories are coreflective (resp.
> reflective), **but the converse does not hold in general** (see 1.6.1).

Theorem 1.6.1 of the same paper explains the gap conceptually, for `C` a
subcategory of `mod Lambda` over an artin algebra:

- `C` is **rejective** iff `C = phi^*(mod Gamma)` for a **surjective** ring
  morphism `phi`, iff `C` is closed under submodules and factor modules.  These
  correspond to factor algebras of `Lambda`.
- `C` is **bireflective** iff `C = phi^*(mod Gamma)` for a **ring epimorphism**
  `phi`, iff `C` is functorially finite and closed under kernels and cokernels.
  These correspond to ring epimorphisms out of `Lambda`.

A ring epimorphism need not be surjective, so the two classes differ.  The
manuscript's original definition was the bireflective one, which is strictly
weaker than the hypothesis of the theorem it invokes.

## Explicit witness

`experiments/magnitude-module-categories/bireflective_not_rejective.py`.

Let `A = k(1 -> 2)` and `U = add(P)` with `P` the projective at vertex 1.  The
three indecomposables are `S1`, `S2`, `P`, with Hom dimensions

|  | S1 | S2 | P |
|---|---|---|---|
| S1 | 1 | 0 | 0 |
| S2 | 0 | 1 | 1 |
| P  | 1 | 0 | 1 |

Since `End(P) = k`, the functors `X -> P^{dim Hom(P,X)}` and
`X -> P^{dim Hom(X,P)}` are right and left adjoint to the inclusion, so `U` is
bireflective.  But the counit at `S1` is the nonzero map `P -> S1` and the unit
at `S2` is the nonzero map `S2 -> P`, and `Hom(S2,S1) = 0`, so their composite
vanishes with both factors nonzero: the counit is not monic and the unit is not
epic.  QPA's own minimal approximations agree --- the right `add(P)`-approximation
of `S1` is `(1,1) -> (1,0)`, not injective, and the left `add(P)`-approximation
of `S2` is `(0,1) -> (1,1)`, not surjective.  Consistent with 1.6.1(1)(iii):
`S2` is a submodule of `P` and `S1` a quotient of `P`, neither in `add(P)`.

Field `GF(5)`, port commit `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`,
completeness by AR-knitting queue exhaustion.

## Consequence for the manuscript

The repair at commit `45f1dca7` --- stating the two conditions in the definition
and checking them where the theorem is applied --- was necessary, not
cosmetic.  For `mod B` inside `mod A` both hold trivially: the counit of `R` is
the inclusion `R(X) subset X` and the unit of `L` is the projection
`X ->> X/X(AeA)`.

There is a shorter route, if a new reference is acceptable.  Iyama 1.5.2 says a
subcategory of `M_Lambda` is right rejective iff closed under factor modules and
left rejective iff closed under submodules; 1.6.1(1)(iii) packages both.  The
manuscript already records, one sentence earlier, that `mod B` is closed under
submodules and quotients, so that citation would give rejectivity with no
verification at all.  Not applied; it trades a one-clause check for a
bibliography entry.
