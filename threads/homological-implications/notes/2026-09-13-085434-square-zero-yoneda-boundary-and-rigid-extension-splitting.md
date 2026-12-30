# The square-zero Yoneda boundary and rigidity of extension repairs

Date: 2026-09-13T08:54:34+09:00
Agent: /root
Status: proved/agent. The symmetric ext-finite phenomenon is already
recorded in the literature; the calculations and splitting argument below
were checked by the constructing agent. No independent or owner audit,
publication novelty, or universal conjecture resolution is claimed.

## 1. What changes in the attack

The implication

    A is symmetric and Ext_A^{>0}(M,M) has square zero
        implies M is projective

is false, even for a local eight-dimensional quantum complete
intersection and a four-dimensional module with stable endomorphism
ring k. The known symmetric ext-finite examples already give this
obstruction. Section 2 checks one explicitly, including its grading.

This does not contradict claim 128. In the original induced construction
the positive self-Ext has internal degree ONE. In the example below its
only positive self-Ext has internal degree ZERO. Forgetting that
distinction loses the unresolved part of the problem.

There is a separate obstruction to repairing the induced module by an
extension. For a split square-zero algebra R direct_sum I, any rigid
module Z with indecomposable R-quotient Z/IZ splits as an R-module
above that quotient. In particular a nonsplit R-extension with fixed
indecomposable quotient cannot become rigid by installing a square-zero
ideal action. This works over every field.

All modules are finite LEFT modules. D denotes k-duality. A rigid
module has Ext^1(M,M)=0. Stable Hom means Hom modulo maps through
finite projective modules. An extension class is zero exactly when the
corresponding short exact sequence splits.

## 2. A symmetric nonprojective module with square-zero positive Ext

Let k contain q of infinite multiplicative order, and choose lambda in
k^times. One concrete permitted choice is k=Q, q=2 and lambda=1.
Put

    S=k<x,y>/(x^2,y^2,xy+q yx).

Its basis is 1,x,y,xy. The coefficient of xy is a Frobenius functional
eta, with Nakayama automorphism

    alpha(x)=-q x,             alpha(y)=-q^(-1)y.

Here eta(ab)=eta(b alpha(a)). As a bimodule DS is isomorphic to
_1 S_alpha: the map sends u to the functional b |-> eta(bu), and
right multiplication by a becomes multiplication by alpha(a).
Consequently its ordinary symmetric trivial extension is

    C=T(S)=S[z;alpha]/(z^2),
    z x=-q x z,                z y=-q^(-1)y z.                 (1)

It is a local symmetric algebra of dimension eight. Equation (1)
also makes C a three-generator quantum complete intersection.

For mu in k^times let N_mu have basis v,w, with

    x v=w,       y v=mu w,       xw=yw=0.

The projective cover S -> N_mu sending 1 to v has kernel spanned by
y-mu x and xy. Since

    x(y-mu x)=xy,
    y(y-mu x)=mu q^(-1) xy,

this kernel is N_(q^(-1)mu). Thus

    Omega_S^j N_mu = N_(q^(-j)mu),          j>=0.               (2)

The Hom equations give

    dim Hom_S(N_mu,N_lambda)=1+[mu=lambda],

where [condition] is one or zero according as it holds or fails.
Applying Hom_S(-,N_lambda) to the projective-cover sequence yields

    dim Ext_S^1(N_mu,N_lambda)
       =[mu=lambda]+[mu=q lambda].                            (3)

Indeed the dimensions of the first, second and third Hom terms are
1+[mu=lambda], 2, and 1+[q^(-1)mu=lambda], respectively.
The Nakayama functor DS tensor_S - twists by alpha^(-1), so

    DS tensor_S N_lambda isomorphic to N_(q^2 lambda).         (4)

Let Y=C tensor_S N_lambda. Both left and right restrictions of C to
S are free of rank two, so induction is exact, preserves projectives,
and gives derived adjunction. Using (4),

    Ext_C^n(Y,Y)
      isomorphic to Ext_S^n(N_lambda,N_lambda)
        direct_sum Ext_S^n(N_lambda,N_(q^2 lambda)).            (5)

Equations (2)-(3) give

    Ext_C^1(Y,Y)=k,       Ext_C^n(Y,Y)=0 for all n>=2.           (6)

For the second summand in (5), the only possible equalities in (3)
would require q^(-(n-1))=q^2 or q^3, impossible for n>=1.
For the first summand, n=1 gives dimension one and n>=2 gives zero.
Thus the positive Yoneda ideal is nonzero and square-zero.

The module Y has dimension four, hence is nonprojective over the
local algebra C, whose nonzero projectives have dimension divisible
by eight. It is indecomposable: reduction modulo z maps End_C(Y)
onto the local ring End_S(N_lambda), with square-zero kernel. The
kernel consists of maps whose image lies in zY; composing two kills
Y. Inducing an S-endomorphism proves surjectivity.

It is even a stable brick. From (2)-(3) and the stable syzygy
autoequivalence for S,

    dim Hom_st-S(N_mu,N_lambda)
       =[mu=lambda]+[mu=q^(-1)lambda].                        (7)

Induction-restriction adjunction passes to stable Hom: restriction
preserves projectives, and an S-projective factorization induces a
C-projective factorization. Equations (4) and (7) then give

    End_st-C(Y)=k.                                             (8)

In particular symmetry, a division stable endomorphism ring, and a
square-zero positive Yoneda ideal do not force projectivity. This is
not a counterexample to Tachikawa II because Ext_C^1(Y,Y) is nonzero.
The algebra C satisfies ARC by claim 164, so it also gives the strict
separation between ARC and numerical GARC within symmetric algebras.

## 3. The grading that the example does not satisfy

Give C=T(S) the integer grading with S in degree zero and DS=zS in
degree one. Put N_lambda in degree zero before induction. Then Y is
supported in degrees zero and one, and its induced projective
resolution has generators only in degree zero.

In (5), the first summand has internal degree zero and the second
has internal degree one. Therefore the sole nonzero positive self-Ext
in (6) has internal degree ZERO. It survives in the degree-zero part
for the Z/2 cover T_2(S). In particular this example does not give a
self-orthogonal module over that cover.

For comparison, let Gamma and X satisfy the actual full ARC hypothesis

    Ext_Gamma^n(X,X direct_sum Gamma)=0 for every n>0,

and put Y_X=T(Gamma) tensor_Gamma X. Give T(Gamma) and Y_X the same
standard integer gradings. The regular-Ext vanishing makes induction
of a projective Gamma-resolution exact. The internal-degree-zero part
of its self-Hom complex computes Ext_Gamma^*(X,X); the other part has
internal degree one. Consequently every positive self-Ext of Y_X
has internal degree ONE and, as in claim 128, is

    Ext_T(Gamma)^n(Y_X,Y_X)=D Tor_n^Gamma(X*,X), n>0,
    X*=Hom_Gamma(X,Gamma).

Products vanish because their internal degree would be two, not
because the groups themselves vanish. The symmetric example in
section 2 refutes a proposed ungraded shortcut, not this more
restrictive hypothetical configuration.

## 4. Rigidity forces splitting above an indecomposable quotient

Let R be any finite-dimensional k-algebra, I any finite R-bimodule,
and B=R direct_sum I its split square-zero extension. Thus

    (a,i)(b,j)=(ab,aj+ib).

Give B its integer grading B_0=R, B_1=I. For a finite B-module Z
write X=Z/IZ.

**Theorem.** If Z is rigid and X is an indecomposable R-module,
then

    0 -> IZ -> Z -> X -> 0                                    (9)

splits as R-modules. Moreover Z admits an integer grading supported
in two consecutive degrees, with X in the lower degree and IZ in
the upper degree. Its B-module structure is determined by a
surjection I tensor_R X -> IZ.

The ordinary action map I tensor_R X -> IZ is well-defined because
I^2=0, and it is always surjective. If it is also injective, the
theorem in particular gives

    Z isomorphic to B tensor_R X.                             (10)

No flatness, self-injectivity, algebraic-closure or characteristic
assumption is made.

**Proof.** By the all-field rigid-gradability theorem in the evidence
for claim 164, Z admits the indicated B grading. Its quotient X is
then a graded R-module. Since R has degree zero, each graded piece
of X is an ordinary R-submodule. Indecomposability puts X entirely
in a single degree d.

For i not equal to d, the quotient condition gives

    Z_i=(IZ)_i=I Z_(i-1).

If neither i nor i-1 equals d, substitute again to obtain
Z_i=I^2 Z_(i-2)=0. Hence only Z_d and Z_(d+1) can be nonzero.
The component (IZ)_d=I Z_(d-1) is zero, so Z_d -> X is an
R-isomorphism and supplies a section of (9). The remaining piece
is Z_(d+1)=IZ. The I action is exactly the stated surjection; if
it is an isomorphism, its direct sum with Z_d -> X identifies Z
with the induced module. This proves the theorem.

Here is a precise extension-family formulation. Fix indecomposable
X, a finite R-module W, and an R-linear surjection

    mu:I tensor_R X -> W.

Every R-extension 0->W --j-> Z --p-> X->0 acquires a B action by

    i z = j(mu(i tensor p(z)))       for i in I.                (11)

The bimodule identities verify associativity, and I^2 acts as zero.
Surjectivity of mu gives IZ=jW, so its quotient really is X.
If the R-extension class is nonzero, this B-module is NOT rigid,
by (9). The assertion concerns the entire extension family, not just
first-order perturbations. A zero extension class need not give a
rigid B-module.

## 5. Consequence for the original induced-module repair

Suppose X is indecomposable and satisfies the full ARC hypothesis
over Gamma. Set I=D Gamma and W=I tensor_Gamma X. Consider every
Gamma-extension of X by W equipped with the ideal action (11) for
mu the identity of W. These are precisely the modules in this
extension family with the fixed quotient and full induced ideal
action.

The only member of the family which CAN be rigid is its split member
Y_X=T(Gamma) tensor_Gamma X. It is rigid exactly when

    Tor_1^Gamma(X*,X)=0,

by claim 128. If this Tor group is nonzero, every member of the
family has a nonzero first self-Ext. If it is zero, no nonsplit
member is rigid; any higher mixed Tor in the split member remains
the obstruction already recorded in claim 128.

Thus altering only the Gamma-extension class, while keeping X and
the full D Gamma action fixed, cannot repair the mixed-Ext problem.
Changes of the quotient, ideal-action rank, ambient algebra, or other
cone constructions are not excluded by this theorem.

## 6. Literature comparison and evidence scope

Kosmas Diveris and Marju Purin, *Vanishing of self-extensions over
symmetric algebras*, arXiv:1309.1088v1,
DOI 10.1016/j.jpaa.2013.10.012, already
records the symmetric ext-finite phenomenon. The exact locator is
`references/items/arxiv/1309.1088v1/source/arxiv-source.tex`, line 430,
the remark following the theorem labelled `thm:ZAinfty`. It states
that the Liu-Schulz module has extension degree one. Lines 420-428
describe how extension degrees grow with quasilength. The official
arXiv record was checked and still lists v1.

Karin Erdmann, *Ext-finite modules for weakly symmetric algebras with
radical cube zero*, arXiv:1511.01418v1, contains the rank-one input
in section 4.1:
`references/items/arxiv/1511.01418v1/source/arxiv-source.tex`,
lines 759-822. Its left-module convention and parameter normalization
are the ones in section 2. The source's Ext-vanishing lemma has a
wording typo involving “or”; equations (2)-(3) above compute the exact
two exceptional parameter values directly, without relying on that
wording. This source also gives the all-degree syzygy formula.

The construction in section 2 is an explicit proof of the needed
boundary, not a new claim to have refuted GARC. The split-extension
theorem in section 4 follows from the existing all-field grading
argument and does not use an external deformation theorem.
No numerical experiment or QPA computation is being used as evidence.
There are no new data/ files, source downloads or derivatives in this
checkpoint.

## Canonical implications

Claim 17 now includes the symmetric witness and its square-zero
positive Yoneda ideal. Claim 171 records the general rigid splitting
theorem and its induced-quotient case. The ledger distinguishes the
known degree-zero example from the unresolved degree-one configuration
of claim 128, and records the failure of the fixed-quotient extension
repair. The universal objective remains open; no campaign resolution
is counted, and no manuscript has been edited.
