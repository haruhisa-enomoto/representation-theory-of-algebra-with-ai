# Torsionfree magnitude: localization and two proved cases

Date: 2026-09-12T20:27:25+09:00
Agent: Codex (GPT-6)

The owner requested a serious investigation of the lower bound in its
tau-categorical realization, with the number of ambient simples as the bound.
The general conjecture remains open. Sections 2–4 give agent proofs; Section 5
is a proposed reduction, not a positivity proof. Section 6 records an explicit
obstruction to transferring the old Ext argument. No independent audit or
novelty claim is made. The frozen proof F1, manuscript, and Lean were not edited.

## 1. Exact setting

Let Lambda be a basic finite-dimensional algebra over an algebraically closed
field k. Let (T,F) be a faithful hereditary torsion pair: Lambda belongs to F
and T is Serre. Suppose F has finitely many indecomposables. Write S for the
simple Lambda-modules in T, J for the complementary set of vertices, and

    b = |J| = number of simple Lambda-modules belonging to F.

For representatives M_1,...,M_N of ind F, put H_ij=dim Hom(M_i,M_j) and
chi(F)=sum of the entries of H^{-1}. Iyama's realization theorem makes F a
strict tau-category with a positive two-sided additive function; its Hom
matrix is invertible and

    chi(F)=2N-a-p_tau,

where a counts irreducible arrows with multiplicity and p_tau counts
tau-projectives. The conjecture is chi(F)>=b. Here b is intrinsic: it counts
tau-projectives whose sink is not a categorical epimorphism (Claim 123).
Opposition gives precisely the corresponding statement for a finite
cofaithful torsion class whose complementary torsionfree class is Serre.

The tau-projectives of F are exactly the indecomposable Lambda-projectives.
For a projective, rad P->P is the sink and rad P belongs to F. For a
nonprojective X, its nonsplit projective cover belongs to F and factors through
the sink V->X, making that sink surjective as a module map. Its nonzero kernel
belongs to F and represents the minimal weak kernel. Thus tau^+X is nonzero.
In particular p_tau=n(Lambda). This argument does not identify the
tau-injectives with the ambient injectives; that identification is false.

Source: Iyama, *The relationship between homological properties and
representation theoretic realization of artin algebras*, Trans. AMS 357 (2005),
709–734, arXiv:math/0307392v1. Exact local source:
`references/items/arxiv/math0307392v1/source/TAU4new.tex`, lines 382–410 for
strictness and torsionfree examples, 575–589 for the hereditary realization,
883–901 for additive functions and the distinguished boundary. The strict
magnitude identity is Claim 121. These source results do not assert our
conjectured magnitude inequality.

## 2. A canonical representation-finite abelian localization

Let e=sum_{j in J} e_j and B=e Lambda e. Restriction q(M)=Me is exact and
has the fully faithful right adjoint

    j_*(V)=Hom_B(Lambda e,V).

Its counit q j_* -> identity is an isomorphism. The kernel of q is T.
The image of j_* consists exactly of the T-local modules, characterized by
Hom(T_0,M)=Ext^1(T_0,M)=0 for every T_0 in T.

Here are direct verifications needed for this application. Adjunction gives
Hom(T_0,j_*V)=0, so j_*V belongs to F. An extension of T_0 by j_*V becomes an
isomorphism after q. Naturality of the adjunction unit then gives a retraction
onto j_*V, so the extension splits. Conversely, for a T-local M, the unit
M->j_*qM has kernel and cokernel in T. Its kernel is zero, and its cokernel
splits off by Ext vanishing. Since j_*qM belongs to F, that cokernel is zero.
It suffices to test Hom and Ext^1 on the simples in S: induction on length,
using the long exact sequence, proves their vanishing on all of T.

Consequently j_*(mod B) is a full subcategory of F equivalent to mod B.
Full faithfulness preserves and distinguishes indecomposables. Thus B is
representation-finite, even though representation finiteness of Lambda was
not assumed. B has exactly b simple modules, since its primitive idempotents
are those indexed by J.

For M in F the unit eta_M:M->j_*qM is an ambient monomorphism with cokernel
in T. It is also a categorical epimorphism in F: a morphism out of its target
annihilating M factors through T and hence vanishes. Restriction q is faithful
on F, since the image of a morphism killed by q belongs to F intersect T.

Put L=j_*q and F_loc=j_*(mod B). Then L is a reflector from F onto F_loc.
The stronger, presently open comparison is

    chi(F) >= chi(F_loc) = chi(mod B).                  (2.1)

If (2.1) holds, the original module-category theorem (Claim 21) immediately
gives chi(F)>=n(B)=b. This is a sufficient reduction; no converse between
(2.1) and the original conjecture is claimed. On the dual torsion-class side,
use the fully faithful left adjoint to restriction and the corresponding
coreflective module category.

## 3. Equality for every Nakayama ambient algebra

**Proposition (proved/agent).** In the setting of Section 1, if Lambda is
Nakayama, then chi(F)=b. Connected cyclic Nakayama algebras are included.

Every indecomposable Lambda-module is uniserial. Since T is Serre, F consists
exactly of modules whose socles have composition factors in J. In particular
F is closed under injective envelopes. Let N=|ind F| and n=n(Lambda).

We count the irreducible maps in F.

First, an irreducible map between indecomposables must be injective or
surjective. Indeed its image belongs to F as a submodule of its target; the
factorization through the image would otherwise have neither factor split.

Fix an allowed simple socle. All indecomposables with that socle are the
successive nonzero submodules of its uniserial injective hull. Every adjacent
inclusion is irreducible in F. To check this, suppose its composite through
an indecomposable Y is injective. The first factor is injective. The kernel
of the second has zero intersection with its nonzero image, so uniseriality
of Y forces that kernel to be zero. Both factors are therefore inclusions;
their lengths force a split factor. For a factorization through a direct
sum, at least one component composite is injective: otherwise all component
composites kill the simple socle and so does their sum. The same argument
applies to that component. Nonadjacent inclusions factor through an
intermediate member of the same chain. There are N-b irreducible inclusions.

Fix a simple top. Its indecomposable modules form the quotient chain of its
projective cover. Retain the terms belonging to F. Consecutive retained terms
give all irreducible surjections in F, including when omitted terms lie
between them. For a surjective composite through an indecomposable Y, the
second map is surjective. If the first image were proper, it would lie in
rad Y and could not surject onto the target. Thus the first map is also
surjective; consecutiveness forces a split factor. Through a direct sum,
some component composite must surject, since otherwise the sum has image
in the target radical. Conversely, any nonconsecutive surjection factors
through an intermediate retained quotient. There are n nonempty chains,
because all projective covers belong to F, so there are N-n such arrows.

These arrows each have multiplicity one. For inclusions, their image is the
unique submodule of the required length; two embeddings differ by an
automorphism of the source. For surjections, their kernel is the unique
submodule of the required colength, and two surjections differ by an
automorphism of the target. Modulo the radical of these local endomorphism
rings only k remains. The preceding factorization argument also shows that
the displayed nonzero classes cannot lie in rad^2. Thus

    a=(N-b)+(N-n),      p_tau=n,
    chi(F)=2N-a-p_tau=b.

This proves the proposition, including disconnected products. No
directedness or scalar-endomorphism assumption was used. In particular the
proof applies when indecomposables have repeated composition factors.

The corner B of a Nakayama algebra is again Nakayama: passing to selected
vertices replaces each consecutive surviving segment by a single arrow,
preserving the uniserial projective and injective chains. Hence both sides
of (2.1) equal b in this family, by the proposition and the module theorem.

## 4. The directed case with one ambient simple

**Proposition (proved/agent).** If F is directed and b=1, then chi(F)>=1.
Equality implies dim_k Me=1 for every indecomposable M in F, where e is the
idempotent of the unique simple in F.

This is an application of the intrinsic part of F1, not of its boundary
compensation argument. We verify the interfaces explicitly. Put P=e Lambda,
I=D(Lambda e), and d(M)=dim Me. Both P and I belong to F. The function d is
positive, since every nonzero object of F has its socle supported at e.
It is both dim F(P,M) and dim F(M,I), and F(P,-) is faithful by Section 2.
Directedness gives End(M)=k for every indecomposable M. The nonzero maps
P->M and M->I make P the unique source and I the unique sink.

The strict right and left tau-sequences, evaluated by these representable
functors, give

    d(phi^+X)=[X=P],       d(phi^-X)=[X=I].

Thus d^-={I}=ind_0^-F. Iyama's projective-socle recognition applies exactly
as in F1, Section 3. Equations (3.3) and the faithful functor (3.1) there
have now been established for F itself. F1, Sections 4–6, use only these
categorical inputs, finite directedness, and scalar endomorphisms. They
therefore yield a finite poset T and a grading with

    chi(F)-1=L-|T|=sum_j(delta_j-1)>=0.

Each delta_j is the radical depth of one nonzero rank-one support inclusion,
so delta_j>=1. The equality conclusion is F1, equation (6.6). This proof
does not assume that F is all modules over a representation-directed algebra.

Reference: [Frozen research proof F1](2026-09-10-211227-frozen-research-proof.md),
Sections 3–6; Section 2 specifies the exact Iyama recognition input.

## 5. An exact localization defect, without a sign proof

Order ind F as the local objects followed by the nonlocal objects. Let A be
the Hom matrix of F_loc. Let R have as its row at M the multiplicities in
the decomposition of LM into local indecomposables. Adjunction gives

    H = [ A    U ],
        [ R A  V ]
    K = V-RU.

The entries of K are the Hom dimensions in F/[F_loc]. Indeed the map
Hom(LM,N)->Hom(M,N) induced by eta_M is injective, since its cokernel in the
ambient module category lies in T. Its image is exactly the maps factoring
through F_loc: any map from M to a local object factors through eta_M.
Therefore K is entrywise nonnegative. It is invertible because H and A are.
Block inversion gives the exact identity

    chi(F)-chi(F_loc)
      = (1_D^t-1_loc^t A^{-1}U) K^{-1}(1_D-R1_loc).    (5.1)

Every row sum of R is positive, since LM is nonzero for nonzero M. Thus the
last vector is nonpositive. This does not prove the sign of (5.1): the other
factor and K^{-1} have no sign conclusion from this argument. In particular
entrywise nonnegativity of the quotient Hom matrix is insufficient.

Another tested sufficient approach is ambient-simple deletion. For j in J,
put F_j={M in F:Me_j=0}. The stronger proposed inequality is

    chi(F)-chi(F_j)>=1.                                (5.2)

F_j is again a finite hereditary torsionfree class after replacing its ambient
algebra by its faithful quotient; its simple objects inherited from ambient
simples are exactly J minus {j}. For clarity, faithfulness can be obtained
by quotienting by the annihilator of an additive generator. Its regular
module embeds in a finite sum of copies of that generator, so belongs to
the same submodule-closed class. The class is determined by the allowed
socles also over this quotient. Therefore (5.2) would prove the conjecture
by induction. Neither (5.1) nor the computations prove (5.2).

## 6. Why the existing Hom–Ext proof does not transfer

There is an all-field three-vertex example. Let Lambda=k(1->2->3), let
T=add S_2, and let F be its torsionfree complement. In interval notation,

    ind F = {S_3, [2,3], [1,3], S_1}.

The class contains every projective. Its right tau-sequence ending at S_1 is

    0 -> [2,3] -> [1,3] -> S_1 -> 0.

One checks this from the four objects: their irreducible quiver is the chain
S_3->[2,3]->[1,3]->S_1, with the composition [2,3]->S_1 zero. Thus
tau_F(S_1)=[2,3], while

    Ext^1_Lambda(S_1,S_3)=0,
    Hom_Lambda(S_3,tau_F S_1)=k.

The first equality also follows from the projective resolution
0->[2,3]->[1,3]->S_1->0. The simple S_3 is Ext-injective in F although it is
not an ambient injective. AR duality quotients the second Hom space by maps
through relative Ext-injectives, and here the whole line is killed.

Thus the ordinary-Hom version of F1 equation (7.2) is false after replacing
the ambient module AR translate by tau_F. This is an obstruction to copying
that proof, not a counterexample to (5.2) or the conjecture. Here chi(F)=2=b.

## 7. Computed evidence and scope

The [computation record](../../../results/magnitude-module-categories/torsionfree-localization.md)
and its two scripts preserve exact commands and matrices. Over GF(2):

- Exact reanalysis of the 1,310 existing faithful hereditary torsionfree
  classes in all orientations of A4,D4,D5,D6,E6 verifies (2.1), and all
  4,887 deletions verify (5.2).
- Fresh QPA knitting handles all 104 quadratic monomial quotients of every
  orientation of D4 and D5, comprising 610 classes and 2,105 deletions. All
  three inequalities hold. Of these, 80 proper quotients, 408 classes, and
  1,470 deletions are outside the previous hereditary census. Do not add the
  two raw census sizes as if disjoint.
- Four specified cyclic Nakayama algebras give ten faithful hereditary
  torsionfree classes, all with chi=b. These are sanity checks of Section 3;
  the all-Nakayama statement rests on its proof, not this finite sample.

The nonhereditary localization objects are selected by QPA Hom and Ext^1
vanishing against the excluded simples. In the hereditary reanalysis the
same Ext^1 dimensions are obtained from the exact Euler formula and the
stored Hom matrix. No characteristic-zero transport is claimed for the
census, and no general equality characterization is asserted.

## Canonical implications

Claim 124 remains open and is now stated primarily in its torsionfree and
dual torsion realization. The Nakayama equality theorem and directed
single-simple theorem are proved/agent. The localization comparison is a
specific sufficient route, supported by the stated finite computations.
The relative-injective example is a necessary guard on attempts to reuse
F1's boundary compensation. A new proof of that compensation, or a sign
argument for the localization defect, is still required for the general case.
