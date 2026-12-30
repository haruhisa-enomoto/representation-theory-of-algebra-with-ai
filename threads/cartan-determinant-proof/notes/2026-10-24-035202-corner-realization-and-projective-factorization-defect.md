# Corner realization and the projective-factorization defect

Date: 2026-10-24T03:52:02+09:00
Agent: /root/field_reductions; recorded by /root
Status: proved/agent for the arguments below; the general realization
criterion is also identified in Iyama's source. Not independently audited
or owner-checked.

This note concerns the finite stable-Hom construction in Claim 75. It does
not require associated grading of the original A-projective-cover maps.
It gives exact finite conditions and a sufficient injective-presentation
criterion, not a universal choice of the enlargement M.

## 1. Setup and the comparison map

Let A be a finite-dimensional algebra over a field k and let M be a finite
generator containing A as a summand. A cogenerator summand D(A) will be
specified when needed. Put

    Gamma=End_A(M)^op,       J=rad Gamma,
    Lambda=gr_J Gamma,      B=e Lambda e,

where e selects the A-projective summands. For a summand X of M write

    Q_X=Lambda epsilon_X,       X#=e Q_X.

The natural corner comparison is

    c_XY: Hom_Lambda(Q_X,Q_Y) -> Hom_B(X#,Y#).

The source is the whole graded-category Hom space with the grading
forgotten; it is not restricted to degree-zero maps. When X is an original
A-projective, c_XY is automatically an isomorphism by the usual corner
Yoneda identification. The difficulty is in nonprojective source labels.

Before grading the analogous functor is fully faithful: Hom_A(A,-) identifies
the chosen full category add M with its original A-module realization.
This property is an additional question after radical grading.

## 2. A targetwise exact obstruction sequence

The following statement applies to any finite-dimensional algebra R,
idempotent e, and left R-module W. Put

    T=ReR,       L=R/T,       B=eRe.

Assume first that

    Hom_R(L,W)=0.                                  (1)

Then there is a natural exact sequence of left R-modules

    0 -> W -> Hom_B(eR,eW) -> Ext_R^1(L,W) -> 0.    (2)

The middle module has its left R-action induced by the right action on eR.
The Ext group has the left action induced by the right R-action on L.

To prove (2), use the multiplication epimorphism

    Re tensor_B eR -> T.

Its kernel K is killed by e, since multiplication becomes the identity
after applying e. Assumption (1) implies Hom_R(U,W)=0 for every module U
killed by e: such a U is a quotient of a finite sum of copies of L.
Therefore Hom_R(K,W)=0, and restriction gives

    Hom_R(T,W) = Hom_R(Re tensor_B eR,W)
              = Hom_B(eR,eW).

Applying Hom_R(-,W) to 0->T->R->L->0 gives (2).

For every projective Q_X=R epsilon_X, applying Hom_R(Q_X,-) to (2) yields

    0 -> Hom_R(Q_X,W)
      -> Hom_B(eQ_X,eW)
      -> epsilon_X Ext_R^1(L,W) -> 0.             (3)

Thus, once the target W is faithful in the sense (1), its failure of
fullness from a selected source Q_X is exactly one idempotent component
of Ext_R^1(L,W). In particular the dimensions of the Hom-comparison
cokernels are explicit finite Ext dimensions.

Without (1), the kernel of the unit W->Hom_B(eR,eW) is exactly

    Hom_R(L,W).

Indeed it consists of the w in W killed by eR, equivalently killed by ReR.
Hence the corner comparison is faithful from all projectives into W
exactly when (1) holds. Formula (3) should not be applied before checking
that hypothesis.

## 3. Relative grade two and the fixed idempotent

For a target W, the following are equivalent:

1. Corner restriction induces an isomorphism
   Hom_R(Q,W)->Hom_B(eQ,eW) for every projective Q.
2. Hom_R(L,W)=0 and Ext_R^1(L,W)=0.
3. For every module U killed by e, both Hom_R(U,W) and Ext_R^1(U,W) vanish.
4. In a minimal injective copresentation of W, its first two injective
   terms belong to add D(eR).

The equivalence of 1 and 2 follows from the unit and (3). To obtain 3
from 2, take an epimorphism L^m->U with kernel again killed by e and use
the Hom long exact sequence. Conversely take U=L. Condition 4 is the
injective-socle formulation of 3: the excluded simple labels may occur
in neither of the first two injective terms.

Taking W=R gives the exact criterion

    e:proj R -> mod(eRe) is fully faithful
    iff Hom_R(R/ReR,R)=Ext_R^1(R/ReR,R)=0.          (4)

This is a relative grade-two condition for the specified idempotent e.
The condition can be checked on a finite selected target list W=Q_Y;
for a selected source list it is enough in (3) to kill the corresponding
components epsilon_X Ext^1, after targetwise faithfulness is known.

The general realization criterion is in Iyama, *The relationship between
homological properties and representation theoretic realization of Artin
algebras*, arXiv:math/0307392v1, local source
`references/items/arxiv/math0307392v1/source/TAU4new.tex`, lines 473--497.
The targetwise exact sequence above also supplies a direct proof in the
finite-dimensional setting and identifies the pairwise defect explicitly.

If M is an A-generator-cogenerator, then before grading

    Hom_A(M,I_i) = D Hom_A(P_i,M)

for the matching original projective P_i and injective I_i. Consequently
D(eGamma) consists of projective-injective Gamma-modules. The original
relative grade-two condition therefore implies dominant dimension at least
two for Gamma.

After grading, ordinary dominant dimension by itself is not the required
condition: the first two injectives must be supported on the particular
idempotent e selecting the original projectives. Moreover D(eLambda) need
not remain projective merely because D(eGamma) was projective. Thus a
generator-cogenerator or an enlargement with finite endomorphism global
dimension does not by itself supply (4) for Lambda.

## 4. Generator-cogenerator alone does not preserve even faithfulness

There is a small exact boundary example, without finite global dimension
for its base algebra. Let

    A=k[t]/(t^4),       S=A/(t),       M=A direct-sum S.

The algebra A is symmetric, so M is a generator-cogenerator. Let p:A->S
be the top quotient and i:S->A send 1 to t^3. The nonidentity radical maps
in add M are generated by t,p,i, with

    i p=t^3,       p i=0,       t i=0,       p t=0.

For Gamma=End_A(M)^op, its radical powers, expressed as categorical maps,
are

    J=<t,t^2,t^3,p,i>,
    J^2=<t^2,t^3>,       J^3=<t^3>,       J^4=0.

Thus the leading symbol of i has degree one, but its product with the
degree-one symbol of p is zero in gr Gamma: the original product t^3 has
degree three. The corner image of S is spanned by p, so the nonzero
degree-one morphism i is killed by the graded corner functor. Full
faithfulness fails already at injectivity.

This example proves only that the generator-cogenerator hypothesis alone
does not survive grading. Its base algebra has infinite global dimension;
it is not an obstruction at the campaign's full finite-global-dimension
scope, nor to the existence of a better enlargement.

## 5. Stable Hom has a further initial-ideal defect

Return to Gamma and Lambda from Section 1. Let

    I=Gamma e Gamma

be the ideal of maps factoring through original A-projectives. Give I
the filtration induced from J^r Gamma, so gr I is a graded ideal in
Lambda. There is always an inclusion

    Lambda e Lambda subset gr I.                  (5)

Indeed the degree-zero idempotent e lies in gr I, and the latter is a
two-sided ideal. The quotient

    D=(gr I)/(Lambda e Lambda)                     (6)

measures leading symbols of original projective factorizations that cannot
be written as projective factorizations in the graded category. Equivalently,
there is a natural epimorphism

    Lambda/(Lambda e Lambda) -> gr(Gamma/I)

with kernel D. The right side uses the quotient filtration.

There is an equivalent finite filtration test for equality in (5). In every
degree r it asks for

    I intersect J^r
      = sum_(a+b=r) J^a e J^b + (I intersect J^(r+1)).

Equivalently, after recursively substituting through the nilpotent radical,

    I intersect J^r = sum_(a+b>=r) J^a e J^b.

These are equalities of subspaces, not merely membership of image modules
in the chosen category. They may be imposed only on the required Hom
blocks.

Fix X,Y in the finite probe list. Assume the corner comparisons are
isomorphisms for (X,Y) and for (X,P_i), for every original projective P_i.
Comparisons for (P_i,Y) are automatic. Then maps X#->Y# factoring through
B-projectives correspond exactly to the (X,Y)-block of Lambda e Lambda.
Consequently

    stableHom_B(X#,Y#)
      = Hom_Lambda(Q_X,Q_Y)/(Lambda e Lambda)_(X,Y).

Taking dimensions and using the filtration on the original I gives the
exact nonnegative defect formula

    dim stableHom_B(X#,Y#) - dim stableHom_A(X,Y)
        = dim D_(X,Y) >= 0.                       (7)

Here blocks are labelled as morphisms X->Y to avoid opposite-convention
ambiguity. No assumption about original projective-cover strictness occurs.

Thus full Hom comparison is not, by itself, the desired proof of stable
Hom preservation: one must also control the finite ideal quotient (6).
It is sufficient to have equality in (5) only on the selected blocks.
Global equality is stronger than the finite transport criterion needs.

If the sharp images are indecomposable with matching residue dimensions,
and their actual left tau-sequence object terms match the source terms as
in Claim 75's transport corollary, then (7) gives

    T^B_(X#,Y#)-T^A_(X,Y)
      = [dim D_(X,Y)-dim D_(theta_X,Y)+dim D_(tau_X,Y)]/w_X.

Therefore even equality of the stable Hom tables can be weakened to
vanishing of these finitely many three-term defects. A nonzero D need not
spoil every such combination. The actual target-side tau condition remains
an additional input; corner full faithfulness alone does not turn relative
tau-sequences into actual sequences in all of mod B.

## 6. A finite injective-filtration sufficient condition

There is a different sufficient condition for Hom realization which uses
only two terms of injective copresentations and is distinct from strictness
of the original A-projective covers.

For each selected target Y, choose an A-injective copresentation

    0 -> Y -> I^0_Y -> I^1_Y.

If M contains the A-injectives, applying Hom_A(M,-) gives a complex exact
at its first two places,

    0 -> Q^Gamma_Y -> Q^Gamma_(I^0_Y) -> Q^Gamma_(I^1_Y),

whose latter terms lie in add D(eGamma). Suppose this finite family has
filtration shifts for which associated grading remains exact at those
places, and suppose the associated graded versions of the injective terms
belong to add D(eLambda). Then

    Hom_Lambda(L,Q_Y)=Ext_Lambda^1(L,Q_Y)=0,
    L=Lambda/(Lambda e Lambda).

Indeed these graded sequences are injective copresentations with both
terms in add D(eLambda), so Section 3 applies. This certifies full Hom
comparison into the selected targets from every projective Lambda-object.

A concrete sufficient condition for an original indecomposable
projective-injective Q=Hom_A(M,I_i)=D(e_iGamma) to retain the required
injectivity is radical-socle rigidity. If its Loewy length is l and

    rad^r Q = soc^(l-r) Q             for 0<=r<=l,

then the natural dual pairings identify

    gr_J Q = D(e_iLambda)<l-1>

as graded Lambda-modules. This follows by dualizing the radical layers
of e_iGamma: their annihilators are the socle layers of Q, and rigidity
identifies those with the reversed radical layers. The degree shift has no
effect after forgetting the grading. The criterion can also be replaced
by any direct verification that the required graded terms are injective
with socles at the e-labels; rigidity is only a sufficient test.

This is a finite construction target, not an automatic property of
generator-cogenerators or bounded closures. No termination theorem is
proved for enlarging M until these injective conditions and the ideal
condition (5) hold simultaneously.

## 7. What full dimension caps do and do not supply

Over a finite field the category C_N of all indecomposables of dimension at
most N has the one-sided closure pointed out in the construction discussion.
For a map from an arbitrary finite direct sum to an indecomposable target
of dimension at most N, its image and cokernel belong to C_N. Dually, for
a map from such an indecomposable source into an arbitrary finite direct
sum, its kernel and image belong to C_N. This follows from their dimensions
and does not require a global bound on the direct sums.

This gives all those ordinary factorizations, including images of arbitrary
matrix maps into a small target. It does not yet prove the subspace
equalities above. Nor does it by itself prove the following exact
principal-symbol detection condition for corner faithfulness:

    if f is in rad_C^r(X,Y) and, for every original projective P_i
    and every s>=0,

        f rad_C^s(P_i,X) subset rad_C^(r+s+1)(P_i,Y),

    then f is in rad_C^(r+1)(X,Y).

This equivalence follows directly from evaluating a homogeneous morphism
on all homogeneous components of X#. It isolates the missing length
control: image membership supplies a factorization but does not state that
the radical degree of a detecting composite is the sum of the two degrees.

There is a rigorous asymptotic obstruction to this detection condition.
Suppose fixed X,Y admit a morphism f with finite ambient radical depth r,
such that R^infinity(P_i,X)=0 for every original projective P_i, but every
composite f Hom(P_i,X) lies in R^infinity(P_i,Y). Then for every sufficiently
large cap N the leading symbol of f is a nonzero morphism killed by the
corner functor. Indeed, the finitely many source filtrations stabilize
completely at bounded depths; the depth r of f also stabilizes. The image
spaces f Hom(P_i,X), being finite dimensional and contained in the ambient
infinite radical, eventually lie beyond every fixed capped radical degree.
They therefore lie beyond r plus the maximum source degree plus one,
which gives the displayed annihilation condition at those caps.

This implication is proved by the fixed-degree stabilization argument in
the earlier [capped-radical limit note](2026-10-24-032233-capped-radical-limit-and-tor-obstruction.md); it does not assert that such a pair
has been constructed at finite-global-dimension scope. The small
generator-cogenerator example in Section 4 is likewise not a counterexample
for a full dimension cap: adding the omitted intermediate cyclic modules
changes its radical degrees. No positive theorem or explicit full-cap
failure of relative grade two or initial-ideal equality is established by
this bounded follow-up. Those two questions remain open in this return.

## Outcome for the universal construction

The corner construction has three distinct finite burdens:

1. Relative grade two, or its selected-target/component form, supplies the
   necessary Hom comparisons and preserves indecomposable labels when
   imposed on their endomorphism blocks.
2. The initial projective-factorization ideal supplies the stable-Hom
   comparisons, or only their required tau-defect combinations.
3. Actual left tau-sequences in mod B must still be realized on the finite
   probe list.

The first two are now expressed directly in finite algebra and module data
of Gamma, Lambda, and e. They do not ask for strict transport of the
original simple resolutions, and they impose no derived equivalence with A.
What remains open is a finite enlargement achieving them at arbitrary
finite-global-dimension scope.

## Canonical implications

The finite transport route has distinct relative-grade and initial-ideal
requirements. The first also supplies the hypothesis of the companion
[local tau-recognition theorem](2026-10-24-035202-local-injective-recognition-of-corner-tau-sequences.md). Neither condition is
automatic from the generator-cogenerator hypothesis. The full dimension-cap
question and the universal enlargement remain open in this argument.
No computation or data output is used here.

The subsequent [Kronecker cap theorem](2026-10-24-035941-kronecker-dimension-caps-lose-corner-fullness.md)
refutes whole-cap fullness for every admissible cap containing a regular
Jordan block of size two. Its graded corners remain hereditary, and it
does not decide preservation on the selected probe list or the universal
initial-ideal equality.
