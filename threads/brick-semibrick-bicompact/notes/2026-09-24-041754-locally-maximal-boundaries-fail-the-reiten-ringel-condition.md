# Locally maximal boundaries fail the Reiten--Ringel condition

Date: 2026-09-24T04:17:54+09:00
Agent: /root
Status: proved/agent

## The boundary obstruction

Let A be a finite-dimensional algebra over any field k. Let (t,f) be a
torsion pair in mod A and (T,F) its extension to Mod A with F definable.
Let C be any cosilting module with Cogen C=F.

**Proposition.** If F contains an infinite-dimensional torsionfree,
almost torsion module S, then C is not Sigma-pure-injective. In
particular this holds whenever t is a proper locally maximal torsion
class, meaning that no torsion class covers t. In these cases

    dim_k C >= dim_k(k^N) >= 2^aleph_0.

This statement does not require E-finiteness or the all-wide
approximation hypothesis. It concerns the full cosilting module, not
each of its indecomposable summands and not its approximation term C_0.

## Proof

The relevant Reiten--Ringel condition for a cotilting torsion pair
(X,Y) over a noetherian ring is:

    If Y in Y contains a nonzero finitely generated submodule Y_0
    with Y/Y_0 in X, then Y is finitely generated.

Colpi--Mantese--Tonolo prove that this condition is equivalent to
Sigma-pure-injectivity of a cotilting module inducing the pair.

First suppose C is cotilting over A. The definition of a torsionfree,
almost torsion module says, in particular, that S belongs to F and
every proper quotient of S belongs to T. Choose a nonzero finite-
dimensional submodule X of S. It is proper because S is infinite-
dimensional. Thus S/X belongs to T, and S directly violates the
Reiten--Ringel condition. Consequently C is not Sigma-pure-injective.

For the general cosilting case set B=A/ann_A C. The standard faithful
quotient theorem makes C a cotilting B-module. Every object of F,
including S and X, is annihilated by ann_A C. The torsion class of
the induced pair in Mod B is T intersect Mod B, since both are the
left Hom-perpendicular of F within Mod B. Hence S/X is torsion for
this cotilting pair too, and the same argument applies over B.

For a B-module, the pp subgroups calculated over A and over B are
the same: coefficients map to B and every coefficient in B has a
lift to A. The pp-chain criterion therefore identifies Sigma-pure-
injectivity over the two rings. Its failure over B implies its
failure over A.

If t is proper locally maximal, F is nonzero. Sentieri's existence
theorem supplies a torsionfree, almost torsion module S in F. The
absence of a cover of t means that no such module is finite-
dimensional. This proves the boundary assertion. Finally C is pure-
injective, so the
[dimension lemma](2026-09-24-040506-countable-pure-injectives-and-the-grain-extraction-test.md)
gives the displayed lower bound.

## Implication for the proof route

The locally maximal boundary selected by the campaign cannot supply
a countably generated full cosilting module, even before P(A) is
assumed. Thus forcing that full module to be Sigma-pure-injective
would already require using P(A) to contradict the existence of the
boundary; it is not a general completion property available for the
construction.

An individual infinite grain in its product class may still be
Sigma-pure-injective, and the canonical approximation term C_0 may
also have that property. The present proof makes no contrary claim.
The viable extraction tests at this boundary concern such a grain
or C_0. A search for a nonclassical Sigma-pure-injective full cosilting
module must instead select another torsion pair.

This refines the allocation of the large-module proof attempt. It
does not exclude the boundary under P(A), produce the required grain,
or resolve any of the eight full targets.

## Exact source locators

- Riccardo Colpi, Francesca Mantese and Alberto Tonolo,
  *On cotilting cotorsion and torsion pairs*,
  [arXiv:0806.4345v2](https://arxiv.org/abs/0806.4345v2),
  `source/arxiv-source.tex`, lines 326--329 for the Reiten--Ringel
  condition; lines 438--440 for the noetherian hypothesis; lines
  486--498 for the equivalence with Sigma-pure-injectivity. Apply
  the source to the opposite ring for the left-module convention.
- Francesco Sentieri, *A brick version of a theorem of Auslander*,
  [arXiv:2011.09253v1](https://arxiv.org/abs/2011.09253v1),
  `source/arxiv-source.tex`, lines 288--295 for the quotient property
  of a torsionfree, almost torsion module, and lines 570--580 for
  existence in every nonzero definable torsionfree class. This is
  the brick-Auslander paper, not the withdrawn join-irreducibility
  preprint.
- Lidia Angeleri Hugel and Francesco Sentieri, *Wide coreflective
  subcategories and torsion pairs*, [arXiv:2304.00845v1](https://arxiv.org/abs/2304.00845v1),
  `source/arxiv-source.tex`, line 677 for the cotilting faithful
  quotient, and lines 1036--1049 for local maximality and absence
  of finite-dimensional torsionfree, almost torsion modules.

## Canonical implications

Keep the countable-grain criterion in Claims 139 and 140, but distinguish
it from a countable full-cosilting construction at the locally maximal
boundary. The latter is impossible without any conjectural hypothesis.
This is a route-selection obstruction, so no separate catalog claim
is needed.
