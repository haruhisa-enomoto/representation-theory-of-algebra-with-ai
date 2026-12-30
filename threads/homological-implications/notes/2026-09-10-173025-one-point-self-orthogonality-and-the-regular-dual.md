# The one-point construction transfers self-Ext to the regular dual

Date: 2026-09-10T17:30:25+09:00
Agent: /root/fresh_nakayama_route
Status: proved/agent; full proof independently audited by /root and /root/fresh_arc_route
Scope: arbitrary fields, finite-dimensional algebras and finite LEFT modules

## 1. The entire finite endomorphism-corner family

Let Gamma be finite-dimensional, let X be a nonzero finite left module,
and let F be any unital k-subalgebra of End_Gamma(X)^op. Regard X as a
right F-module by evaluation: for f=h^op, set x f=h(x). This is a
faithful action, since the embedding of F is injective. Form the ordinary
finite-dimensional triangular algebra and its module

    B_F=[Gamma X; 0 F],
    S_F=[0;F].                                           (1)

There are no restrictions on the self-Ext of X here. The new module is
always fully self-orthogonal:

    End_B(S_F)=F^op,
    Ext_B^i(S_F,S_F)=0 for every i>0,
    pd_B S_F=1+pd_Gamma X.                               (2)

In particular S_F is nonprojective. For F=k it is simple with
endomorphism ring k. All the following Ext formulas are natural
vector-space identifications; the structural maps are identified in
Section 3 rather than suppressing their actions.

The exact regular dual is

    Hom_B(S_F,B)=0,                                      (3)
    Ext_B^1(S_F,B)
       =Hom_Gamma(X,Gamma)
         direct_sum (End_Gamma(X)/F^op),                 (4)
    Ext_B^(n+1)(S_F,B)
       =Ext_Gamma^n(X,Gamma)
         direct_sum Ext_Gamma^n(X,X),  n>=1.            (5)

The image F^op in (4) is the actual evaluation subalgebra in End(X).
The displayed quotient is a vector-space quotient, not an algebra
quotient by an ideal.

## 2. Actual resolutions and self-orthogonality

Write e for the new diagonal idempotent and iZ=(Z,0) for old-corner
induction. Since the old column B(1-e)=(Gamma,0), this induction is exact
and sends Gamma-projectives to B-projectives. The new projective is

    Be=[X;F],

with its actual tensor evaluation structure map. There is an exact
sequence of ordinary modules

    0 -> iX --j--> Be -> S_F -> 0.                       (6)

Attach the exact old-corner induction of a minimal projective resolution
of X. This gives the actual B-projective resolution of S_F with Be in
degree zero and iP_n in degree n+1. It is minimal: the map to Be has
image in the off-diagonal radical X, later maps have entries in rad Gamma,
and `rad B=[rad Gamma X;0 rad F]`. The epimorphism Be->S_F induces an
isomorphism on tops. Nonzero induced projective terms stay nonzero.
This proves the projective-dimension equality in (2), also at infinity.

Every Hom_B(iP_n,S_F) is zero by its two components. Hom_B(Be,S_F)=F as
a vector space, with endomorphism multiplication identifying the result
with F^op. Thus the Hom complex of this entire resolution into S_F has
only its degree-zero term. It proves all the self-Ext assertions in (2)
without any rigidity hypothesis on X.

## 3. The regular dual and its outside action

For every finite Gamma-module Z, old-corner adjunction gives

    Hom_B(iZ,B)=Hom_Gamma(Z,(1-e)B)
              =Hom_Gamma(Z,Gamma direct_sum X).          (7)

The same identity on induced projective resolutions holds for all Ext.
The right B-action is the one on the target row `(1-e)B=(Gamma,X)`:
right multiplication by the off-diagonal X sends the Gamma component
into the X component. In particular (7) is not being interpreted as a
decomposition of right B-modules into independent corners.

The degree-zero projective term has `Hom_B(Be,B)=eB=(0,F)`.
For f in F, its map Be->B is right multiplication by f. Restricting
along j in (6) sends x to x f. Thus the connecting map before taking
cohomology is exactly

    F -> Hom_Gamma(X,Gamma) direct_sum End_Gamma(X),
    f -> (0, [x -> x f]).                               (8)

It is injective by faithfulness of the evaluation action. Its first
component is zero and its second has image the specified F^op.
The beginning of the long exact sequence dual to (6) is therefore

    0 -> Hom_B(S_F,B) -> F
      -> Hom_Gamma(X,Gamma) direct_sum End_Gamma(X)
      -> Ext_B^1(S_F,B) -> 0.

This proves (3)--(4), including the actual map that removes the degree-one
endomorphism contribution. In higher degrees Be is projective, so the
same long exact sequence and (7) give (5).

Equivalently, the FULL derived target is retained by the triangle

    RHom_B(S_F,B) -> eB
      -> RHom_Gamma(X,(1-e)B) -> RHom_B(S_F,B)[1].        (9)

Formula (8) is its map on H^0. A truncation of the middle-to-right map
at H^0 would lose precisely the groups in (5).

## 4. Applying the construction to a full SNC witness

Suppose now that X satisfies the entire hypothetical SNC vanishing

    Hom_Gamma(X,Gamma)=Ext_Gamma^{>0}(X,Gamma)=0.         (10)

Then (3)--(5) become

    Hom_B(S_F,B)=0,
    Ext_B^1(S_F,B)=End_Gamma(X)/F^op,
    Ext_B^(n+1)(S_F,B)=Ext_Gamma^n(X,X),  n>=1.          (11)

Thus the finite construction makes the output self-orthogonal by moving
the entire positive self-Ext of X into its regular dual, shifted by one.
This defect is independent of the choice of F. No intermediate unital
endomorphism subalgebra can change it.

For F=k, the output is a simple self-orthogonal module. It is a full SNC
witness if and only if End_Gamma(X)=k AND X is fully self-orthogonal.
Over a general field, a division endomorphism ring Delta can instead be
used as F=Delta^op, producing a simple with endomorphism ring Delta;
the higher self-Ext condition is still required.

For F=End_Gamma(X)^op, degree-one regular Ext vanishes automatically.
The module S_F is a full SNC witness if and only if X is fully
self-orthogonal. The old and new endomorphism rings are then identical:
`End_B(S_F)=End_Gamma(X)`. Thus using the largest endomorphism corner
does not extract a brick from a nonbrick source.

Under (10), Hom_Gamma(X,Gamma)=0 also identifies this last algebra
with the actual endomorphism algebra

    B_F=End_Gamma(Gamma direct_sum X)^op.

Consequently (11) is an exact test of the canonical finite endomorphism
construction, not merely a triangular algebra chosen without reference
to X. A full SNC witness has infinite projective dimension by the
nonvanishing of top regular Ext for a finite positive projective
dimension (and nonzero Hom for a nonzero projective). Thus (2) also
shows that the actual output in this case has infinite projective
dimension.

## 5. The bounded conclusion

The missing input is full self-orthogonality of the original SNC module. This finite endomorphism construction does not supply it. A separate reduction at left self-injective dimension at most two produces regular-orthogonal bricks, but it does not make their positive self-Ext vanish. Formula (11) retains that exact distinction.

The right-Kasch thickening in HI124 preserves all regular orthogonality
and the entire thick category, but also preserves ordinary self-Ext and
the nonfaithful support in that category. The present construction is
materially different: it produces an actual finite self-orthogonal
module, but (11) identifies the exact regular-Ext cost. Neither operation
proves a simple/brick/self-orthogonal full SNC reduction in general.

No full SNC witness is exhibited. No claim that SNC and GNC are
universally equivalent is inferred. This is a closed symbolic test of
the finite one-point/endomorphism mechanism, not a new conjecture target.

The ARC agent independently read and audited all five sections, including
the full right-B target action and derived triangle, the evaluation
subspace F^op, degree zero and one, all positive self-Ext and projective
dimension, and the canonical endomorphism-algebra identification.
No correction was requested. Root separately checked the entire proof
before promotion. The mathematical text was frozen at 17:12:08 and
the independent ARC audit at 17:13:42 on the same date.

The existing local catalog was checked with one-point/Auslander queries
before any possible literature discovery; no new source was needed for
this elementary exact-sequence proof. No novelty statement is made.
No algebra computation or data output is used.

## Canonical implications

Claim 130 records the entire finite endomorphism-corner family and the exact regular-Ext cost of its self-orthogonal output. The Strong Nakayama campaign has not obtained a full self-orthogonal witness from these operations. No universal equivalence between Strong and Generalized Nakayama is inferred.
