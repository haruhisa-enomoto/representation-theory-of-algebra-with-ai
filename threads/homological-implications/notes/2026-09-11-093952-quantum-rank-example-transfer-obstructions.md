# Testing the rank example against further homological conjectures

Date: 2026-09-11T09:39:52+09:00
Agent: /root
Status: proved/agent for the transfer obstructions; no new conjecture refutation.

The owner requested investigation of whether the quantum-exterior rank
example, or constructions from it, refutes further conjectures. This note
records the direct constructions tested and their precise limitations.
It does not exclude more elaborate constructions or change owner direction.

## Setting

Use the algebra S, parameters and thick categories W and T of claim 151.
Let F=T intersect S-mod, with LEFT modules. All modules are finite-dimensional.
The prerequisite proofs are in
[the rank construction](2026-09-11-085419-large-grothendieck-ranks-over-a-fixed-selfinjective-algebra.md)
and [the generation note](2026-09-11-092657-rank-subcategory-literature-and-pathologies.md).

## 1. Every nonprojective module in F retains a first self-extension

For nonprojective N in F, its stable image is nonzero in W. The explicit
hereditary tube model proves Hom_W(N,N[1]) is nonzero. Since S is
selfinjective, this group is Ext_S^1(N,N). Hence

    Ext_S^1(N,N) != 0 for every nonprojective N in F.             (1)

This includes all modules reached inside F by extensions, syzygies,
cosyzygies, and summands. It rules out a self-orthogonal nonprojective
module produced by these operations, so this route supplies neither an
Auslander--Reiten nor a Tachikawa II counterexample. Stable triangle
equivalences to another selfinjective algebra preserve the same obstruction.
The stronger statement Hom_W(X,X[1]) != 0 for every nonzero X already
rules out presilting objects in W. We do not assume that arbitrary derived
localizations preserve presilting objects.

The exact adjacent conjecture in Iyama--Yang, arXiv:1408.2678v5,
`source/arxiv-source.tex`, lines 2020--2022, asks for a presilting object
whose additive closure properly contains the projectives. Their implication
at lines 2031--2035 is rank conjecture => presilting conjecture => ARC.
Refuting the antecedent does not refute the consequent.

## 2. Generator-cogenerator endomorphism algebras have dominant dimension two

Let N be any nonprojective module in F and put B=End_S(S direct_sum N).
S is selfinjective, so S direct_sum N is a generator-cogenerator. The
projective-injective summand S contributes no positive Ext, and (1) gives

    inf {i>=1 : Ext_S^i(S direct_sum N,S direct_sum N) != 0}=1.

Mueller's formula therefore gives domdim B=2, on either side. The formula
is explicitly stated for arbitrary generator-cogenerators in Marczinzik,
*Gendo-symmetric algebras, dominant dimensions and Gorenstein homological
algebra*, arXiv:1608.04212v2, `source/arxiv-source.tex`, lines 263--268;
left/right equality is recalled at line 212. Its right-module convention
is handled by passage to the opposite algebra.

Thus increasing the number of selected orbits or replacing the chosen
modules by arbitrary nonprojective modules in F never produces infinite
dominant dimension by this construction. These B cannot be counterexamples
to Nakayama's infinite-dominant-dimension conjecture. This calculation
makes no assertion about all other conjectures for B.

## 3. One-point extensions retain regular Ext in degree two

Let N be as above, c=dim_k N, and B=[S N;0 k]. The previously proved
[one-point formula](2026-09-11-020208-fixed-dimensional-algebras-with-arbitrary-regular-ext-cutoffs.md)
gives, on LEFT modules,

    Ext_B^n(DB,B) = Ext_S^(n-1)(N,N)^(direct_sum (c+1)), n>=2.

In particular Ext_B^2(DB,B) is nonzero. Both regular injective dimensions
are infinite, by the same prerequisite proof. Thus these one-point
extensions cannot satisfy the all-positive-degree vanishing premise of
Tachikawa I; their regular injective dimensions also remain symmetric.
For N=C(t), the regular Ext cutoff is exactly two. This is the existing
Li Conjecture 3.16 counterexample, not an additional resolution discovered
in this investigation. Same-orbit pairs already give all finite cutoffs
at least two in dimension nine in that note.

## 4. Ordinary tensor products cannot remove the self-extension

For any finite-dimensional k-algebra R and nonzero finite LEFT R-module L,
the Kunneth formula for tensor products of finite projective resolutions
in each degree gives

    Ext_(S tensor R)^1(N tensor L,N tensor L)
      = Ext_S^1(N,N) tensor End_R(L)
        direct_sum End_S(N) tensor Ext_R^1(L,L).

The first summand is nonzero by (1) and the identity of L. Therefore
ordinary tensoring with another nonzero finite module does not produce
self-orthogonality. This statement does not address twisted products,
quotients, or more general gluing.

## 5. The category T is not Db of another finite-dimensional algebra

For every finite-dimensional algebra B with radical J satisfying J^ell=0,
the radical filtration of a bounded complex has ell semisimple quotient
complexes. Each is a finite direct sum of shifts of the finitely many
simple B-modules. Thus Db(B-mod) has a strong generator and Rouquier
dimension at most ell-1. Since T has infinite Rouquier dimension, there
is no triangle equivalence T = Db(B-mod) for any finite-dimensional B.

Consequently replacing the classical generator G=S direct_sum C(t_i)
by its ordinary endomorphism algebra does not provide a derived realization
of T. A dg endomorphism model retains higher morphisms; discarding them
is not a derived equivalence. This prevents a direct conversion of T's
large K0 into a contradiction about the number of simple modules of an
ordinary derived-equivalent algebra.

## Assessment and remaining direction

The family is useful for Grothendieck-rank and eventual-Ext questions,
but its persistent first self-extension blocks the most direct routes
to all-degree self-orthogonality and infinite dominant dimension.
The stronger claim (1), quantified over the whole module intersection F,
is more informative than checking only the original two-dimensional modules.

Other algebras covered by Kimura could still be investigated, but their
orbit components would need genuinely different self-extension structure
to evade (1). Alternatively a new gluing operation must be shown to remove
the degree-one obstruction while preserving the property needed for the
chosen conjecture. No such operation or additional counterexample was
established in this bounded investigation. Broad public literature searches
for quantum-exterior endomorphism algebras and thick-category generation
provided no additional exact conjecture refutation attributable to this
example; that search is not an exhaustive novelty audit.

## Canonical implications

Extend claim 151 by (1), the dominant-dimension-two consequence, and the
non-realizability as Db of a finite-dimensional algebra. The one-point
formula remains owned by its existing proof; this note records its role
as an obstruction, without counting Li again. The free campaign remains open.
