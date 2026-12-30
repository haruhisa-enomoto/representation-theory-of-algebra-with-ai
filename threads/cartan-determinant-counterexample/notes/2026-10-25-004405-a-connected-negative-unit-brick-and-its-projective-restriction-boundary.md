# A connected zero-defect brick and its projective restriction boundary

Date: 2026-10-25T00:44:05+09:00
Agent: /root/field_reductions
Recorded by: /root
Constructing attribution: `/root/field_reductions`.
Status: `proved/agent`, over any field; not independently audited or
owner-checked. No parameter or module census is used.

The parent assigned a connected coefficient construction with Schur
determinant1, in particular testing t=c=k=0. This note constructs one
such family explicitly, changes the left terminal actions so that the
old S2 direct summand is absent, and proves an exact restriction
boundary for the whole t=k=0 mechanism. The ordinary source R itself
is not proved singular here: its finite-global-dimension question remains
a genuine separate obligation.

The actual Schur formula and operator/basicness inputs are
`2026-10-25-001427-the-balanced-cartan-determinant-is-an-exact-rank-two-coefficient-correction.md`
and `2026-10-25-001427-regular-coefficient-summands-force-an-even-basic-cartan-determinant.md` in the same directory. The exact
terminal criterion is `2026-10-25-001427-the-exact-terminal-simple-summand-criterion-for-active-coefficient-actions.md` there. Those
constructing results are applied, not independently audited.

## 1. The connected coefficient source

Let T be the path algebra of the line

    0 --alpha--> 1 --beta--> 2.

Its basis is e0,e1,e2,alpha,beta,alpha beta. Use traversal-order
multiplication and the augmentation epsilon(e2)=1, with the other
basis vectors killed. Thus dim T=6, and

    I=span(e0,e1,alpha,beta,alpha beta).

Specify the two source generators and the terminal left actions by

    x=e0+beta,     y=e1+alpha,
    u=e1,         v=beta.                                   (1)

These are actual algebra generators: x^2=e0,

    beta=x-x^2, alpha=x^2 y, e1=y-alpha, e2=1-e0-e1.

Moreover xu=xv=0. The vectors 1,x,u,v are linearly independent:
the e2, e0, e1, beta coefficients successively detect their four
coefficients. The algebra T is connected; there is no disconnected
spectator factor carrying the chosen module.

Choose C=L0, the one-dimensional right simple at coefficient vertex0.
Then

    End_T(C)=k, Hom_T(C,T)=0,
    C/CI=0, Tor_1^T(C,k_epsilon)=0.                         (2)

For the Hom vanishing, a possible image of the simple generator
belongs to T e0=k e0, but multiplication by alpha forces it to zero.
The top vanishing follows from e0 in I. Finally the exact resolution

    0 -> e1T --(e1 maps to alpha)--> e0T -> C ->0

tensors with the left augmentation simple to zero in both projective
positions. This proves the Tor vanishing directly. In the notation of
the Schur formula, t=c=k=0 and r=1.

## 2. The ordinary source and its changed kernel

Construct R by the established coefficient-extension rule, with its
own directed arrows a,b:0->1 and a',c,d:1->2. Its square-zero
coefficient ideal has T in every position except (2,0), where it
has I. Set left b=L_x, left c=L_u, left d=L_v, right b=0, right
c=R_x, right d=R_y, and keep identity a,a' transports. The return
values are bc=z02(1), bd=z02(y).

The relations xu=xv=0 verify the nontrivial left coefficient-module
relations. Left and right multiplication in T commute as operators,
and the same independent-return cocycle construction therefore gives
an associative source. Its right-projective dimension vectors are

    P0=(7,8,10), P1=(6,7,9), P2=(5,6,7).

Thus dim R=65 and det C(R)=-1. Let

    X=rad P2=(I,T,T), U=P0^5+P1, K=ker(U -> X).

Their dimensions are17,147,130. The exact terminal criterion applies
to (1), since 1,x,u,v are independent. Hence K has no S2 direct
summand. In particular the former terminal-simple return has not
merely been retained in an unnoticed coefficient-only subspace.
This is not an assertion that R has finite global dimension.

The strict left-T presentation is the same one used in the general
operator construction, with X=T^2+I and K=T^20+I^2 as left modules.
Put M=Hom_T(X,K), B=R semidirect M. For reference, I_left=Te0+Te1^2.
Thus K has left projective multiplicities (22,24,20), and X has
multiplicities (3,4,2). Its idempotent-component dimensions are
(66,44,20), giving

    dim M=3*66+4*44+2*20=414,  dim B=479.

These counts use only the displayed projective coefficient modules.

## 3. An actual negative-unit balanced algebra

For the chosen C the multiplication map C tensor I -> C is an
isomorphism. The strict pushout gives U_C=P0. Its source X_C is
the ordinary identity chain

    Q_c=(k,k,k), a=a'=c=identity, b=d=J_R=0,

because Cx=C and Cy=0. The balanced module is

    E_C=P0(first)+P0(second), dim E_C=50,
    (p,q)theta=((C tensor theta)rho_C(q),0).

Its actual action image is K_C=ker(P0 -> Q_c), of dimension22.
The full evaluation reaches this kernel; it is not a zero-action
module attached to a disconnected coefficient component. Its
annihilator is P0+K_C. The general operator theorem has quotient
End_T(C)=k and nilpotent zero-operator kernel, so E_C is a new split
indecomposable.

In order (P0,P1,P2,E_C), the complete actual Hom matrix is

    H=[ 7 6 5 13]
      [ 8 7 6 15]
      [10 9 7 19]
      [ 7 6 5 14].                                         (3)

The last column on old-projective rows is 2 dimvec(P0)-dimvec(Q_c).
For the last row, all Q_c -> P_i maps vanish by (2), leaving the
P0 row. The diagonal is

    1+h(P0,P0)+h(P0,K_C)=1+7+6=14;

both X_C reverse blocks vanish here. Subtracting row P0 from row
E_C leaves (0,0,0,1), so det H=-1. Its entries sum to144. Thus

    Gamma=End_B(R+E_C)

is an actual split-basic algebra of dimension144 and Cartan
determinant -1. Its global dimension is not determined by (3).

## 4. The exact projective restriction boundary

Let e be the idempotent of Gamma selecting R. Since C has t=0,
every map E_C -> R factors uniquely through the second-copy
projection

    pi:E_C -> U_C=P0.

Indeed E_C/E_C M=X_C+U_C and Hom_R(X_C,R)=0. The factorization is
natural under postcomposition by End_R(R). Consequently

    e Gamma=Hom_B(R+E_C,R)
            =End_R(R)+Hom_R(P0,R)

is projective as a left eGamma e=End_R(R)=R module.

This gives the precise inequality

    gldim R <= gldim Gamma.                                 (4)

For any finite left R-module L, form the left Gamma-module
Gamma e tensor_R L. Applying the exact idempotent restriction e
recovers L. Every Gamma-projective restricts to an R-projective
because eGamma is left-R-projective. Thus a finite Gamma-projective
resolution restricts to an R-projective resolution of the same
length, proving (4).

The same proof works for any finite coefficient family satisfying

    Hom_T(C_i,T)=0, Tor_1^T(C_i,k_epsilon)=0 for all i.        (5)

The latter condition makes each U_i a sum of P0 and P1; the former
makes Hom_R(X_i,R)=0. Hence every outgoing map to R factors through
the projective U_i, and the same restriction theorem applies. No
assumption c_i=0 is needed for this obstruction.

Thus the t=c=k=0 recipe can realize a negative unit with connected
coefficients and changed source syzygies, but cannot turn an already
singular R into a finite-global-dimension algebra. For the present
new R, singularity has not been proved here. If Gamma were finite
global dimension, (4) would make the 65-dimensional ordinary R
itself a counterexample. This leaves a concrete source homological
obligation rather than falsely declaring the construction closed.

The separate Tor-carrier adjunction R+E_C+Z is treated in
`2026-10-25-004405-adjoining-the-tensor-carrier-has-an-exact-cartan-border.md`; it is not conflated with Gamma.

## Canonical implications

This supplies the stated stage or boundary in the encoded balanced
construction. The eleven-simple outputs have determinant minus one. The original
nilpotent-action version is now excluded by a new-vertex loop; the
idempotent-action repair has open global dimension. Finite global dimension of a coefficient
input is not finite global dimension of that output. Symbolic arguments
remain proved/agent, unaudited and not owner-checked.

Source provenance: frozen scratch SHA256 `39e44fab9fd0d172415930fefbaad16a28dfc8dfb2bffd772174b5435ac3b3cc` before date, link, and
record normalization.
