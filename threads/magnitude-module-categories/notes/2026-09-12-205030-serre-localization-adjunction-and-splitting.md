# Serre localization, adjunction, and splitting of indecomposables

Date: 2026-09-12T20:50:30+09:00
Agent: Codex (GPT-6)

The owner directed the investigation toward Serre localization. The general
magnitude comparison remains open. This note proves an adjunction formula,
magnitude preservation when localization preserves indecomposables, and
transport statements for tau-sequences. It also proposes a sharper equality
conjecture. Proofs are proved/agent, awaiting independent audit; finite
computations have only the field and scope stated below. No novelty claim
is made for the elementary adjunction argument or the abelian localization.

## 1. The abelian localization is intrinsic

Use the setting of the [previous note](2026-09-12-202725-torsionfree-magnitude-localization-and-nakayama.md):
Lambda is basic finite-dimensional over an algebraically closed field k;
(T,F) is a faithful hereditary torsion pair; F has finitely many
indecomposables. Let e select the simple Lambda-modules belonging to F,
put B=e Lambda e, and write

    q:F -> mod B,       qM=Me,
    j_*:mod B -> F,     j_*V=Hom_B(Lambda e,V),
    L=j_*q,            F_loc=image(j_*).

The previous note proves that B is representation-finite, j_* is fully
faithful, and the unit eta_M:M->LM is monic with cokernel in T. Put
b=n(B), the number of ambient simples belonging to F.

In fact mod B is the categorical localization of F at its bimorphisms,
meaning morphisms that are both monic and epic in F. This makes the target
and the splitting property below independent of the chosen realization.

To verify the assertion, a morphism f in F is monic in F exactly when its
ambient kernel is zero: that kernel belongs to F. It is epic in F exactly
when its ambient cokernel lies in T. In one direction use Hom(T,F)=0; in
the other, the map from its target to the nonzero torsionfree quotient of
its cokernel would contradict epimorphy. Exactness of restriction now shows

    qf is invertible  iff  f is a bimorphism in F.

For the reverse implication here, ker f belongs to both F and ker q=T and
therefore vanishes. Every unit eta_M is such a bimorphism. Since L is a
reflector onto F_loc, a functor sending these units to isomorphisms factors,
up to the canonical natural isomorphism, through L: restrict it to F_loc
and use its values on eta. This is the localization universal property.

Thus the proposed lower bound can be stated intrinsically as

    chi(F) >= number of simples in its abelian localization.

The source category can also be specified intrinsically as a finite
Hom-finite tau-category with a positive two-sided additive function, using
Iyama's realization theorem. Opposition gives the torsion-class formulation.

## 2. An adjunction identity for the magnitude change

For M in ind F, let r(M) be the number of indecomposable summands of qM,
counted with multiplicity. It is positive. Let H be the Hom matrix of ind F,
and define its coweighting by

    c^t=1^t H^{-1}.

For a strict tau-category this has the direct interpretation

    c(M)=1-m^+(M)+epsilon^+(M),

where m^+(M) is the number of indecomposable occurrences in the middle of
the right tau-sequence ending at M, and epsilon^+(M) is one if tau^+M is
nonzero and zero otherwise. This follows by summing the corresponding
column of the inverse mesh matrix (Claim 121).

**Proposition (proved/agent).** The localization defect is

    chi(F)-chi(mod B) = sum_{M in ind F} (1-r(M)) c(M).  (2.1)

Proof: order ind F with the local objects first. Let A be their Hom matrix,
E the matrix selecting those columns, and R the matrix whose row at M
records the multiplicities of the local indecomposables in LM. Adjunction
gives

    H E = R A.

Multiplying by the coweighting on the left gives

    c^t R = 1_loc^t A^{-1}.

Since r=R1_loc, summing yields chi(mod B)=sum_M c(M)r(M).
Subtract this from chi(F)=sum_M c(M). This proves (2.1).

This replaces the Schur-complement expression in the previous note by a
formula directly in the tau-quiver and the splitting of localized objects.
The same matrix proof works for a fully faithful right adjoint between any
two finite additive Hom-finite Krull–Schmidt categories with invertible Hom
matrices. Positivity and strictness are not needed for that general identity.

**Corollary (proved/agent).** If q preserves indecomposability, then

    chi(F)=chi(mod B)>=b.

Under this preservation hypothesis, chi(F)=b if and only if B is special
biserial. The inequality and the last equivalence use the original
module-category theorem, Claim 21. The magnitude equality follows directly
from r(M)=1 in (2.1).

This is the additive version of the familiar invariance under adjunction
when the functors restrict to the chosen finite object sets. Compare Tom
Leinster, *The Euler characteristic of a category*, arXiv:math/0610260v1,
`references/items/arxiv/math-0610260v1/source/euler.tex`, lines 85–115:
the proposition labelled `propn:euler-adjn-eqv` proves adjunction invariance
for finite ordinary categories by the same Hom-matrix calculation. Its
ordinary-category theorem is not being cited as a direct theorem about our
infinite Hom sets or additive completions. Formula (2.1) accounts explicitly
for the failure of an additive functor to preserve indecomposables.

## 3. What localization does to tau-sequences

These statements give categorical constraints beyond a bare matrix identity.

**Proposition (proved/agent).** Let

    X --g--> theta^-X --h--> tau^-X

be a left tau-sequence in F.

(a) If X is not local, its image under q is split exact, including zeros
at both ends.

(b) If X is local, qg is left almost split and not a section. After removing
a direct summand of the form 0->W--identity-->W, the image complex is the
minimal left tau-sequence in mod B starting at qX.

Proof of (a): eta_X is not a section. Otherwise X would be a direct summand
of the local object LX and hence local. Left almost-splitness therefore
factors eta_X through g. Applying q shows that qg is a split monomorphism.
Adjunction, tested against all j_*V, shows that qh is a weak cokernel of qg.
Moreover h is a categorical epimorphism by strictness, and adjunction shows
that qh is an epimorphism in mod B. An epic weak cokernel in an abelian
category is the cokernel. Thus the image complex is split exact.

For (b), write X=j_*V. Any nonsection V->W corresponds by adjunction to a
nonsection X->j_*W, so factors through qg. If qg had a retraction, adjunction
would lift that retraction to theta^-X->X. Faithfulness of q would then
make g a section, a contradiction. Hence qg is left almost split and not
a section. Minimalization writes it as (g_min,0):V->theta^-_B V plus W.
As above qh is its cokernel, namely tau^-_B V plus W, proving (b).

There is a useful companion on the right.

**Proposition (proved/agent).** If qX is decomposable, then restriction sends
the right tau-sequence ending at X to a split short exact sequence.

Choose a nontrivial decomposition qX=V_1 direct_sum V_2. Inside
LX=j_*V_1 direct_sum j_*V_2, let X_i be the inverse image of j_*V_i under
eta_X. These are nonzero proper submodules of X and belong to F.
Exactness of q gives qX_i=V_i. Their inclusions into indecomposable X are
nonretractions and factor through the right almost-split map f:theta^+X->X.
The sum of the localized factorizations is a section of qf, since
q(X_1 direct_sum X_2)->qX is an isomorphism. The ambient kernel of f belongs
to F and is its minimal weak kernel tau^+X. Applying exact q gives the
claimed split sequence. This also covers tau-projective X.

In particular r satisfies

    r(X)-r(theta^-X)+r(tau^-X)=0  for nonlocal X,
    r(X)-r(theta^+X)+r(tau^+X)=0  whenever r(X)>1.       (3.1)

The first identity for local X instead gives the left-mesh coefficient of
qX in mod B, because the redundant summands cancel. These relations do not
by themselves establish the sign of (2.1).

## 4. A sharper conjecture and its known directions

The proposed strengthening is

    chi(F)>=chi(mod B),
    equality iff q preserves every indecomposable.     (4.1)

Equivalently, by Section 2 and integrality, the only remaining assertion is
that the defect is at least one whenever some indecomposable splits under q.
This is open in general. The direction from preservation to equality is
proved above, without directedness. Claim 126 proves the full assertion when
F is directed and b=1: then B=k and r(M)=dim Me. Claim 125 also fits (4.1),
since restricting a nonzero uniserial Nakayama module to a corner leaves it
uniserial and indecomposable.

If (4.1) holds, it supplies the following intrinsic equality criterion:

    chi(F)=b  iff  B is special biserial and q preserves indecomposables.

The reverse implication is already proved; the forward implication is
conditional on (4.1). This criterion specializes to the original theorem
when F=mod Lambda, since q is then the identity. It also distinguishes
splitting under localization from thinness in the original ambient module
coordinates, which was refuted as an equality criterion in Claim 123.

## 5. Evidence, failed sign arguments, and remaining work

The [computation record](../../../results/magnitude-module-categories/serre-localization-defect.md)
preserves the exact command, input references, and output. All computations
here use GF(2), QPA Rust Python binding 0.1.0, and exact rational matrix algebra.

The 1,718 previously specified presentation/class pairs satisfy (4.1): 631
preserve indecomposables and have zero defect; the other 1,087 have positive
defect. There are 1,044 negative individual contributions to (2.1), among
33,667 object occurrences. Therefore a pointwise sign proof is unavailable.
Even summing by tau-orbit fails: the outward D4 orientation with its central
simple excluded has orbit contributions 6,-1,-1,-1. These are exact matrix
calculations, not a sign theorem about an arbitrary tau-category.

A new cyclic family has a square-zero loop at the first endpoint of an
oriented path on n vertices. Every orientation is used for 2<=n<=5, with
the sole relation a*a=0. These are representation-finite string algebras:
there are n(n+1)/2 strings not using the loop and n^2 strings using it, up
to inversion, and no bands. Exact QPA knitting matches n(3n+1)/2
indecomposables in every case. All 30 algebras and all their 230 faithful
hereditary torsionfree classes satisfy (4.1). Equality occurs in 120 classes;
the other 110 split an indecomposable and have positive defect.

A stronger numerical guess, defect>=max_M r(M)-1, passed the preceding
directed census but fails in 52 of the cyclic finite-field cases. The
smallest recorded example has three vertices, arrows 1->0, 1->2, a loop a
at 0, relation a*a=0, and excludes the simple at 1. Its defect is 3-2=1,
while max r(M)=3. This is a scoped computational rejection of the numerical
guess; it is not a counterexample to (4.1). No all-field counterexample
certificate or general quantitative bound is asserted here.

The remaining task is to prove positivity after the cancellations in (2.1),
or find a counterexample to (4.1). The split localized sequences and the
local almost-split sequences in Section 3 are available for a compensation
argument. Neither positivity of the localization multiplicity matrix,
pointwise positivity, nor positivity on individual tau-orbits supplies it.

## Canonical implications

The general ambient-simple bound stays open. The localization comparison
and its splitting criterion are the current directed research question.
The adjunction identity, preservation theorem, and tau-sequence transport
are proved/agent. They provide a categorical explanation of the equality
cases and replace the earlier Schur-complement expression as the simpler
starting point. Frozen proof F1, the paper, and Lean remain unchanged.
