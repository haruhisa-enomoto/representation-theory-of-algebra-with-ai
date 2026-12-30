# Skew nilpotent extensions preserve the g-fan; fixed Jordan deformations remain brick-finite

Date: 2026-10-11T08:13:56+09:00
Agent: pi / openai / gpt-6-astra
Status: proved/agent for the general skew-extension theorem and the finite-cover argument; verified-computationally for the seven specified shifted-Hom tables. Constructing-agent work, not independently audited or owner-checked.

## 1. Question and outcome

The active target is an explicit brick-infinite, E-finite algebra over a
specified algebraically closed field. Here E-finite means that the support
of the two-term silting g-fan contains every integral vector. The
[mandate](../COUNTEREXAMPLE-CAMPAIGN.md) gives the precise conjecture.

This note closes one proposed construction mechanism, not that target.
Vertex-fixing skew nilpotent extensions have exactly the original g-fan;
they cannot create a Demonet counterexample from an algebra satisfying the
conjecture. Three genuinely non-split Jordan specializations fall outside
that theorem, but complete finite certificates show that they, too, are
brick-finite. No counterexample is established.

We use right modules and complexes in degrees -1 and 0. Set
`E(C,D)=dim_k Hom_{K^b(proj A)}(C,D[1])`. A two-term complex C is
presilting precisely when E(C,C)=0. Its g-vector is `[C^0]-[C^-1]` in the
basis of indecomposable projectives.

### Source inputs

The following inputs are used at their stated scopes, not attributed as
new results.

- Adachi--Iyama--Reiten, *tau-tilting theory*, arXiv:1210.1036v4,
  `source/TAUTILTING5.tex`, lines 1748--1798: the two-term/support-tau-tilting
  dictionary, completion of two-term presilting objects, and the criterion
  that a basic two-term presilting object with n summands is silting.
  Lines 2294--2412 give g-vector injectivity over an algebraically closed
  field.
- Demonet--Iyama--Jasso, *tau-tilting finite algebras, bricks and g-vectors*,
  arXiv:1503.00285v6, `source/content.tex`, lines 1657--1668 and 1757--1791:
  the arbitrary-field extension and the g-vector cone intersection
  property. In particular g-vectors determine two-term presilting objects:
  equality puts the two sums in the relative interiors of the same face,
  whose independent ray generators determine their multiplicities.
  Lines 1034--1048 give brick-finiteness iff tau-tilting finiteness, and,
  in that case, the bijection between indecomposable tau-rigid modules and
  bricks.

The source statements and conventions above were checked in the versioned
local TeX. No priority claim is made for the skew-extension consequence.

## 2. General vertex-fixing skew-extension theorem

**Theorem.** Let B be a finite-dimensional basic algebra over a field k,
with a complete set of primitive orthogonal idempotents e_1,...,e_n. Let
sigma be a k-algebra automorphism with sigma(e_i)=e_i for all i. For N>=1
put

    A = B[x; sigma]/(x^N),       x b = sigma(b) x.

Induction F=- tensor_B A and reduction G=- tensor_A B induce mutually
inverse bijections on isomorphism classes of two-term presilting objects.
They preserve direct sums, indecomposable objects, silting objects,
compatibility and g-vectors. Thus the entire two-term silting g-fans of A
and B agree in the common projective basis. In particular E-finiteness and
brick-finiteness are each equivalent for A and B. Over an algebraically
closed field, A is a Demonet counterexample if and only if B already is one.

There is no assertion that induction is fully faithful or that all ordinary
bricks of A are annihilated by x. This is not a central-radical argument.

**Proof.** The ideal (x) is nilpotent and A/(x)=B. The displayed idempotents
remain primitive in A, and F and G preserve their projective classes.
Moreover GF is the identity on complexes of projective B-modules.

First let C be two-term presilting over B. Twisting by any power of sigma
preserves presilting and fixes its g-vector, since it fixes every projective
class. G-vector injectivity therefore gives C_(sigma^i) isomorphic to C
in the homotopy category. The graded B-bimodule decomposition of A gives

    (FC)|_B = direct-sum_(i=0,...,N-1) C_(sigma^i).

The chain-level induction/restriction adjunction descends to homotopy
categories. Consequently

    Hom_K(A)(FC,FC[1])
      = direct-sum_i Hom_K(B)(C,C_(sigma^i)[1]) = 0.

Thus F preserves two-term presilting. More generally, for two presilting
objects C,D the same calculation shows

    E_A(FC,FD) = N E_B(C,D).

Next G preserves presilting. For a two-term projective complex with
differential d:U->V, its shifted endomorphism space is the cokernel of

    End(U) direct-sum End(V) -> Hom(U,V),
    (u,v) -> d u + v d.

Reduction A->B is surjective on Hom spaces between finite projective
modules. If this displayed map is surjective over A, its reduction is
surjective over B. Hence E_A(C,C)=0 implies E_B(GC,GC)=0.

Now let C be any two-term presilting A-object. Both C and FGC are
presilting over A, and they have the same g-vector. Injectivity gives
C isomorphic to FGC. Together with GF=identity, this proves the asserted
bijection. An indecomposable object cannot acquire a nontrivial direct-sum
decomposition: apply the inverse bijection to such a decomposition. The
same argument preserves the number of distinct indecomposable summands.
The n-summand criterion therefore preserves silting. Compatibility follows
either from direct sums or from the displayed shifted-Hom formula.

The fan equality and equivalence of E-finiteness follow. Finiteness of the
set of basic two-term silting objects is also equivalent. The
brick-finiteness equivalence is then the Demonet--Iyama--Jasso theorem.
This proves the final counterexample equivalence without assuming Demonet's
conjecture. QED.

The theorem does not cover automorphisms permuting projective classes,
arbitrary nilpotent extensions, or Ore relations with an added derivation.

## 3. Why presentation spaces give exact g-vector tests

For a fixed g, take the projective terms U and V prescribed by its negative
and positive coordinates. The affine space Hom(U,V) parametrizes
presentations d. The tangent image of the action of Aut(U) x Aut(V) is
`{d u + v d}`, so its codimension is E(C_d,C_d). The stabilizer is the
unit group of the finite-dimensional algebra of chain endomorphisms; it is
open in a vector space and smooth. Thus this tangent calculation is valid
also in positive characteristic: the orbit is open exactly when E=0.

Over an algebraically closed field, g is in the fan precisely when such a
presilting presentation exists. In one direction this is immediate. In the
other, the g-vectors of a silting object form an integral basis; an integral
point in its cone has nonnegative integral coefficients. The corresponding
direct sum is presilting, and sign coherence gives the prescribed minimal
projective terms. Sampling can find positive witnesses for individual g,
but absence of a sampled witness is not noncoverage.

The new function `two_term_shifted_hom_dimension` in
`lib/two_term_complexes_qpa.py` computes the cokernel dimension above using
QPA Hom bases, QPA composition and coordinates, and QPA exact span tests.
It also computes cross terms E(C,D). It is not a second implementation of
the module category.

## 4. The specified algebras and fields

Let B have vertices s,r, an arrow a:s->r, a loop y at r, and relation
y^3=0. It has dimension seven. We check B over Q, F_2 and F_3, then use
scalar extension to C, the algebraic closure of F_2 and the algebraic
closure of F_3, respectively.

For the deformations, add a loop z at s and a loop x at r. Write
A(N,q,t) for the algebra with relations, in traversal order,

    z^N = x^N = y^3 = 0,
    z a = a x,
    x y = q y x + t y^2.

All coefficients and presentations are explicit. The four checked cases
are:

| Parameters | Computation field | Algebraically closed field for the conclusion | Dimension |
|---|---|---|---|
| (2,2,0) | Q | C | 14 |
| (2,1,1) | Q | C | 12 |
| (2,1,1) | F_2 | algebraic closure of F_2 | 14 |
| (3,1,1) | F_3 | algebraic closure of F_3 | 21 |

The first is exactly B[x;sigma]/(x^2), with sigma(y)=2y and sigma(a)=a,
so Section 2 applies. The three t=1 cases are non-split in that form:
setting the added loops equal to zero also forces y^2=0. They were tested
separately, not excluded by the skew-extension theorem.

The dimension difference in characteristic zero is intentional. For
x^2=0 and xy-yx=y^2 over Q, compatibility gives y^2 x=0 (and xy^2=0),
so the r-corner has dimension five, not six. QPA checks the actual
quotients. All these algebras are finite-dimensional positively graded
admissible bound-quiver algebras, with two split simple classes.

## 5. A complete finite-fan certificate, not a bounded coverage assertion

Put P_s=e_s A and P_r=e_r A. Besides the four stalks with g-vectors
(1,0),(0,1),(-1,0),(0,-1), specify the following differentials. Matrix
rows index range summands and columns index source summands:

    g=(1,-1):   P_r   -> P_s,       [ a ]

    g=(3,-2):   P_r^2 -> P_s^3,     [ ay  ayy ]
                                    [ a    0  ]
                                    [ 0    a  ]

    g=(2,-1):   P_r   -> P_s^2,     [ ay ]
                                    [ a  ]

    g=(3,-1):   P_r   -> P_s^3,     [ ayy ]
                                    [ ay  ]
                                    [ a   ]

Their cyclic g-vector order is

    (1,0), (0,1), (-1,0), (0,-1),
    (1,-1), (3,-2), (2,-1), (3,-1).

Every consecutive determinant is one, and their consecutive cones cover
R^2. For each of the seven field-specific presentations, the verifier
computes all 64 values E(C_i,C_j). It checks:

1. E(C_i,C_i)=0 for every i;
2. both directed shifted Hom spaces vanish for every consecutive pair;
3. C_(i-1) and C_(i+1) are incompatible for every i: at least one of
   their directed shifted Hom spaces is nonzero.

Indices are cyclic. These exact assertions remain true after the stated
field extension: Hom spaces and the finite cokernel calculation commute
with extension of scalars.

Here is the finite-to-global argument. Each C_i is presilting. If it had
two nonisomorphic indecomposable summands, its basic part would already
be silting in rank two. Both neighbors would then belong to its additive
closure, since each is compatible with C_i. They would be compatible with
each other, contradicting check 3. Thus C_i is a multiple of one
indecomposable object. Its primitive g-vector forces that multiplicity
to be one.

Every consecutive pair is consequently a basic two-term silting object.
Their eight cones cover R^2. Any other maximal g-cone would have interior
intersecting the interior of one of these finitely many cones, contrary
to the fan intersection property unless it were that cone. Hence these
are exactly the eight maximal g-cones. There are eight indecomposable
presilting rays, two of which are shifted projectives. The other six give
exactly six indecomposable tau-rigid modules. By the finite
brick--tau-rigid correspondence, there are exactly six ordinary bricks.

In particular all seven specified algebras, over the named algebraically
closed extensions, are E-finite **and brick-finite**. The calculation
certifies all integral weights via the finite cone cover, but that very
finite cover excludes the brick-infinitude required by the active goal.

The quantum table is additionally exactly twice the Q-base table, as
predicted by the general shifted-Hom formula in Section 2.

## 6. Verification and limits

The [computation summary](../../../results/brick-semibrick-bicompact/skew-extension-presentation-fans.md)
contains the complete manifest. The maintained helper's 19 targeted tests
passed, including nonzero Kronecker self-obstructions, zero cross terms,
stalk shifts, contractible differentials and different-algebra rejection.
The QPA preflight passed with qpa-rust 0.2.0.

The finite tables do not establish a statement about arbitrary Jordan
parameters, loop powers, other characteristics or arbitrary non-split
extensions. Section 2 is a separate unrestricted proof under its own
hypotheses; it is not extrapolated from the seven checks. No independent
agent proof audit was requested or performed.

The remaining construction problem is still to combine brick-infinitude
with integral fan completeness. A new candidate must escape the
vertex-fixing skew-extension equivalence, the relevant proper-quotient
obstructions, and the finite-fan situation above. In particular another
finite cover by silting cones cannot be a Demonet counterexample.

## Canonical implications

- Add the general skew-extension fan invariance as Claim 132; it is not
  subsumed by central-radical reduction, since x need not be central.
- Keep the seven closed finite calculations in this note and its result
  manifest, not as separate claim-catalog milestones.
- The goal remains active and unachieved. The theorem and failed candidate
  family change the construction map, not the status of Demonet's
  conjecture.
