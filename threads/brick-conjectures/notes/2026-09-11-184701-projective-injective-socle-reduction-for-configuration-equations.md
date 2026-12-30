# Projective-injective socle reduction for configuration equations

Date: 2026-09-11T18:47:01.197025+09:00
Agent: /root
Status: proved/agent

## Results

Let A be a basic representation-finite C-algebra and P=e_iA a nonsimple
indecomposable projective-injective module. Put S=soc P=S_j and B=A/S.
Then S is a two-sided ideal. If R_A and R_B denote the universal Laurent
mesh rings of [Claim 35](../CLAIMS.md#35-configuration-u-equations-are-invertible-mesh-relations),
there is a natural isomorphism

    R_A ≅ R_B[(t_(rad P)+y^(dim P))^(-1)].

The variables y, and the t-coordinates of all indecomposables other than
P, are identified. In particular, torus configuration equality for B
implies torus configuration equality for A. This does not claim an
unconditional reverse implication: localization can remove components.

Two consequences are:

1. Configuration equality, including the original boundary scheme
   structure, holds for every representation-finite Nakayama C-algebra,
   with arbitrary rank and arbitrary admissible projective lengths.
2. If the general configuration-space conjecture is false, choose a basic
   counterexample first with the fewest simple modules, then with the
   smallest algebra dimension. It is connected, has no projective-injective
   module, and its two-term AR quiver has an oriented cycle.

Neither consequence resolves the full recorded conjecture, allocation 53.
The first strengthens Claim 42; the reduction and minimal-counterexample
restriction are Claim 43.

## Module and quotient facts

The socle S of P is essential and simple. A homomorphism P→Q to an
indecomposable projective Q which is nonzero on S is injective: a nonzero
kernel would meet the essential socle. Since P is injective, the embedding
splits, forcing Q≅P. For Q=P, the image of S lies in S. Applying this
argument to left multiplication on the regular right module proves AS⊆S;
S is already a right ideal, so it is a two-sided ideal. As P is nonsimple,
S⊆rad A and A and B have the same simple modules.

If a module M is not annihilated by S, choose m∈Me_i such that mS≠0.
The map P=e_iA→M taking e_i to m is nonzero on S, hence is a split
monomorphism by the preceding argument. It follows that the
indecomposable B-modules are exactly the indecomposable A-modules other
than P. Their Hom spaces, submodule sets, and F-polynomials are unchanged.
In particular B is representation-finite.

Write

    X=P/S,    R=rad P,    H=R/S.

The modules X and R are nonzero and indecomposable: X has simple top and
R has simple essential socle. The new indecomposable projective over B
is X, replacing P. The new indecomposable injective is R, replacing P;
R is the largest submodule of P annihilated by S. All other projectives
and injectives remain unchanged. These assertions also follow by taking
the corresponding largest B-quotient and B-submodule of each projective
and injective. The two-sided ideal calculation shows that only P changes.

The standard almost split sequence through P is

    0 → R → P ⊕ H → X → 0.

Its exact form, including the case length(P)=2 and H=0, is
Auslander–Reiten–Smalø, *Representation Theory of Artin Algebras* (1995),
V.5, Proposition 5.5, printed p. 169. The original scan's PDF p. 179 was
visually checked; the inequality is length(P)≥2, which its old OCR renders
incorrectly as >2. The reused derivative is
`references/derived/text/auslander-reiten-smalo-middle-term-v.ocr.txt`,
lines 411–432; the checked image is
`references/derived/pages/ars-projective-injective-mesh/representation-theory-of-Artin-algebras_p179.png`.
This is a classical ingredient, not a new claim about almost split sequences.

No other almost split sequence has P in its middle term, by that same
proposition. All other almost split sequences therefore remain almost
split in mod B, since their terms are B-modules and the full subcategory
has the same morphisms and retractions. The displayed sequence is the
only one lost, as its end X becomes projective. This describes all changes
to the Laurent mesh presentation.

## The factorization in the universal ring

In the Laurent variables put

    a=t_X, b=t_R, c=t_P, d=t_H,
    z=y_j, U=y^(dim X).

For a direct sum, t_H is the product of the t-coordinates of its
indecomposable summands, and t_0=1. Thus d is a unit even if H=0.
The almost split sequence and the two boundary relations for P give

    ab=cd+U,       c=b+zU,       c=1+za.

Consequently

    c(a−U−d)=0.

Indeed c(a−U)=a+za²−U−zaU=ab−U=cd. Since c is invertible,

    a=d+U,       b=1+zd.

These are precisely the new projective relation for X and the new
injective relation for R over B. This computation is an identity in the
universal quotient ring. It requires no restriction such as y_j≠1,
no choice of a generic parameter, and no assumption of reducedness.

Conversely, start with the B-relations a=d+U and b=1+zd, and set
c=b+zU. After inverting c, all three A-relations follow by substitution.
Every other mesh relation and boundary relation was unchanged. Eliminating
c therefore gives the asserted ring isomorphism. The calculation remains
valid when X≅R, as happens for local Nakayama algebras; a and b may be the
same variable.

If torus equality holds for B, every t_M there equals its unchanged
F-polynomial. The remaining coordinate becomes

    c=F_(rad P)+y^(dim P)=F_P.

Thus torus equality holds for A as an equality of ideals. The rational
parameter ring is localized at F_P, exactly as required by the extra
invertible coordinate. This proves the transfer statement.

## All Nakayama algebras

In a representation-finite Nakayama algebra every indecomposable is
uniserial. An indecomposable of maximum composition length is both
projective and injective: its projective cover is uniserial and cannot
be longer, and its injective envelope is uniserial and cannot be longer.
If the algebra is not semisimple, such a module is nonsimple.

Deleting its socle gives a smaller Nakayama algebra. One way to see the
Nakayama property is that all indecomposables of the quotient are already
uniserial A-modules. Iterating reduces the algebra to a semisimple algebra.
The latter has t_(S_i)=1+y_i and satisfies torus equality immediately.
Applying the proved transfer at each reverse step gives torus equality
for every Nakayama algebra. This includes arbitrary cyclic Kupisch series;
constant projective lengths are not assumed.

For full scheme equality, use induction on the number of simple modules.
Every Jasso reduction of a Nakayama algebra is again Nakayama. Indeed,
its module category is equivalent to a wide subcategory of mod A. A wide
subcategory is full and closed under direct summands, so its indecomposable
objects are indecomposable A-modules. Its subobjects form a subset of their
linearly ordered ambient subobjects. Every indecomposable in the reduction
is therefore intrinsically uniserial, proving the assertion.

The zero-coordinate strata of the u- and Fhat-schemes consequently agree
by induction, as they are the schemes for smaller-rank Nakayama reductions.
On the torus they agree by the preceding socle induction. The Fhat ideal
is prime and contains no coordinate variable. The local Nakayama-lemma
argument of Claim 35 then glues these equalities to equality of the original
polynomial ideals, including nilpotent and boundary structure. The rank-zero
base is the zero algebra. Morita normalization and products preserve the
statement by the factorwise argument in the earlier local proof.

## The minimal-counterexample restriction

Assume the full conjecture fails, and minimize the pair
(number of simple modules, dimension) lexicographically among basic
counterexamples. A disconnected algebra splits its configuration ideals
factorwise, so a counterexample factor would have fewer simples. Hence a
minimal counterexample A is connected.

If A had a nonsimple projective-injective P, its quotient B=A/soc P
would have the same number of simples and smaller dimension. By minimality
B would satisfy full configuration equality, hence torus equality. The
transfer above gives torus equality for A. Every proper Jasso reduction of
A has fewer simples, so its full equality also holds by minimality. The
same boundary ideal argument then proves full equality for A, a contradiction.
A simple projective-injective splits off a C factor and is also impossible.
The source's theorem already proves equality if the AR quiver of the
two-term projective category has no oriented cycles. Thus that quiver in a
minimal counterexample must contain an oriented cycle.

This is a restriction on a minimal counterexample to the universal
assertion. It is not an assertion that every representation-finite algebra
can be reduced by deleting projective-injective socles, or that arbitrary
Jasso reductions preserve a chosen socle-deletion sequence.

## Evidence, probes and next obstruction

The configuration source is Arkani-Hamed–Frost–Plamondon–Salvatori–Thomas,
*Configuration Spaces of Finite Representation Type Algebras*,
[arXiv:2512.24870v2](https://arxiv.org/abs/2512.24870v2).
The already checked Claim 35 records the mesh identities, the matching
Jasso coordinate maps, and primality with exact TeX locators. The present
proof adds the socle-localization calculation and the induction arguments.
No hypothesis comes from the excluded parallel pool. Owner checking and
publication priority are not claimed.

Two symbolic probes in
`.research-scratch/brick-conjectures/configuration-socle/` tested small
representation-finite algebras with no projective-injective modules:

- k(0↔1, 0→2, 1→3)/J², dimension 8, ten indecomposables;
- k(0 with a loop x, 0→1)/J², dimension 4, five indecomposables.

Both rational Laurent mesh ideals contained all t_M−F_M(y) in the exact
Singular calculation. The first used an explicit 60-second diagnostic
limit and finished; the second ran to completion without a limit. No
counterexample was obtained. These exploratory outputs are not separate
durable claims and do not establish anything about larger algebras.
An initial rational knitting attempt was unavailable in QPA's decomposition
backend, so the probes used explicit complete module lists from their
separated A3 quivers instead. Module and Hom operations used QPA 0.1.0;
its session preflight passed. No new durable data output is based on these
probes, and the theorem does not depend on their execution.

The two displayed probe algebras are now covered by the [branching-family
theorem](2026-09-11-185404-configuration-equality-for-radical-square-zero-branching-algebras.md). The remaining attack concerns representation-finite
algebras whose cyclic
two-term AR quiver persists without any projective-injective module. The
two probes demonstrate that this class is nonempty. In the first, the
two opposite edge modules admit nonzero maps in both directions; in the
second, the length-two loop module has a nonzero nilpotent endomorphism.
These lift along the full H⁰ functor from minimal projective presentations.
In the finite two-term category, nonzero radical maps factor through finite
paths of irreducibles, giving oriented cycles. The positive calculations
do not show that every such algebra has the desired configuration scheme.

## Canonical implications

Strengthen Claim 42 from local to all Nakayama algebras and add Claim 43
for the general socle-localization theorem and minimal-counterexample
restriction. The former local theorem is subsumed, with its proof retained
as history. Allocation 53 and the free-choice goal remain open and active.
No new pool question or full resolution is counted. All jobs from this
continuation are complete or stopped; no computation is running.
