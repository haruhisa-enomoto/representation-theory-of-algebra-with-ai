# Two explicit second enlargements and the common E,Q lifting boundary

Date: 2026-10-10T02:01:51+09:00
Agent: /root and /root/cotilting_construction; record assembled by /root
Status: proved/agent; not independently audited or owner-checked.
Constructing provenance: /root proposed both second enlargements and
the73-dimensional coevaluation diagram; /root/cotilting_construction
derived the common quotient, the all-shifts obstruction for73, and the
exact-heart obstruction for34. No new QPA calculation is used.

The [69-dimensional enlargement](2026-10-10-015306-ordinary69-enlargement-with-f-boundary.md) has ordinary lifts of E and Y but not Q.
The [earlier29-dimensional enlargement](2026-10-10-012733-five-ordinary-lifts-and-exact-sandwich-transfer.md) lifts Q but not any shift of E.
This note tests two small second enlargements with an actual common
right adjoint. Neither yields a common ordinary E,Q lift. It does not
exclude larger or differently coupled enlargements.

## 1. The general second step and its shift convention

Work over k=ℚ. Suppose C is ordinary of finite global dimension, M is an ordinary
exceptional C-module, and S_C M=H[d] with H ordinary exceptional.
The one-point extension Γ=[[C,M],[0,k]] has T=jC⊕S_e[-d−1]. When
RHom_C(M,C)=DH[-d], the same exact tilting computation as before gives

    C'=[[C,0],[DH,k]],
    i'=R_(h'M)g',       r'=(i')^R,
    r'g'=Id,       i'M=P'[d],       r'P'=M[-d].             (1)

Here h' is inflation, g' is derived induction, and P' the new simple
projective. The kernel of r' is thick(h'M). The actual triangular
triangle is

    P' tensor RHom_C(M,X)[d]→g'X→h'X.

Applying r' gives the actual evaluation cone

    r'h'X=L_MX.                                            (2)

In each application below the required Serre concentration and the
ordinary tilting equivalence are supplied explicitly, not assumed.

## 2. The73-dimensional step over the69-dimensional model

Use the preceding69-dimensional algebra C=Σ69 with notation i1,r1,g1,h1,
new simple P1, and B1=h1F of dimension3. Its identities include

    S_Cg1=h1S_A,       S_C B1=P1[3].

Set M'=g1N_F. It is an ordinary exceptional module of dimension116,
and

    S_C M'=h1F[2]=B1[2].

Thus (1) with d=2 gives

    C'=[[Σ69,0],[D B1,k]],       dim C'=73.

Write i2,r2,g2,h2 for the new step, and put

    i=i2i1,       r=r1r2,
    B2=h2M',       K=i2B1.

The identity RHom_C(B1,g1X)=0 follows by transporting
RHomΓ(P_e,jX)=0 through the first tilting equivalence. In particular
RHom_C(B1,M')=0, so

    K=g2B1.

It is ordinary of dimension4, because
RHom_C(M',B1)=RHom_A(N_F,F)=k[-2]. There is an actual exact sequence

    0→P2→K→h2B1→0,                                      (3)

where P2 is the second new simple projective. The two kernel objects
B2 and K are completely orthogonal exceptional modules. In one
direction this follows from i2C={}^perp B2; in the other,
RHom(B2,g2B1)=0 transports RHom(P_e,jB1)=0 at the second step.
Consequently

    ir=R_K R_(B2),       ker r=thick(K,B2)≃Perf(k×k).       (4)

Fix coordinates consisting of the three original vertices, the first
new vertex, and the second new vertex. Then

    dimvec B2=(4,12,33,67,0),       dim B2=116,
    dimvec K=(1,1,1,0,1),          dim K=4.

## 3. Q does have an ordinary lift under this common quotient

The module

    M_Q=h2(g1N_G)

is ordinary exceptional of dimension658. Formula(2), full faithfulness
of g1, and rg1=Id at the first step give

    r2M_Q=L_(g1N_F)(g1N_G)=g1L_(N_F)N_G=g1Q,
    rM_Q=Q.                                                (5)

This is an actual common-quotient lift, not merely two unrelated
placements of Q in separate categories.

## 4. The actual projection of E and its remaining cohomology

At the first step the actual triangle is

    i1E→g1E=h1E→B1[2]^5.                                 (6)

Applying RHom_C(M',-) identifies the map on its only nonzero
cohomology as k^5→k^5. It is an isomorphism: it is the perfect Serre
pairing between Hom(N_F,E) and Ext²(E,F), with the canonical
coevaluation in(6). Thus RHom_C(M',i1E)=0.

For direct cohomology bookkeeping, g2g1E has H^-2=P2^5 and H⁰=h2g1E.
The mutation to i2g1E adds B2^288 in degree−1, because
RHom_A(E,N_F)=k[-2]^288. The degree−2 source map to B2[2]^288 is
zero, as B2 has zero second-new coordinate. Applying i2 to(6) then
gives the degree−2 coevaluation

    P2^5→K^5,

which is exactly the direct sum of the inclusions in(3). Its kernel
is zero and its cokernel is (h2B1)^5. Therefore

    H^-1(iE)=J,
    H⁰(iE)=h2g1E,
    0→(h2B1)^5→J→B2^288→0.                              (7)

All other cohomology vanishes. The extension in(7) splits, since

    Ext¹_C'(B2,h2B1)=Ext¹_C(M',B1)=Ext¹_A(N_F,F)=0.

Only its dimension vector is needed below:

    [J]=288[B2]+5[h2B1],
    dimvec J=(1157,3461,9509,19296,0).                     (8)

No module of dimension33423 was allocated; (7) and the source Hom
tables determine this direct-sum cohomology algebraically.

## 5. No shift of E has an ordinary lift in the73-dimensional model

The same mutation triangles give exact Hom complexes

    RHom(K,iE)=k[1]^5,
    RHom(B2,iE)=k[1]^288.                                 (9)

For K use full faithfulness of i2 and the first-step triangle(6).
For B2, apply RHom(B2,-) to the second-step mutation triangle for
i1E; its value on g2i1E is zero and the coefficient is dual to
RHom(i1E,M')=RHom_A(E,N_F).

Suppose an ordinary module M satisfies rM=E[t]. Its projector triangle
has the form

    iE[t]→M→C0→iE[t+1],       C0∈thick(K,B2).              (10)

By(4), C0 is a direct sum of shifts of K and B2. Equation(9) says the
connecting map can be nonzero only on the summands K[t+2] or
B2[t+2]. Every other summand splits off the middle object of(10).
An ordinary module's derived direct summands are ordinary, so these
split summands can be discarded when testing existence. We may thus
assume C0=K[t+2]^u⊕B2[t+2]^v.

After shifting(10) by[-t], the middle object's H⁰ is necessarily
h2g1E≠0, by(7), because the third term is concentrated in degree−2.
If M is ordinary this forces t=0. Concentration in degree zero would
then require an isomorphism

    K^u⊕B2^v ≅ J                                           (11)

on the cohomology exact sequence of(10). The second-new coordinate
of(8) forces u=0. The first-new coordinate forces v=288. The old
coordinates then leave the nonzero residual5[h2B1], contradicting(11).
Therefore no ordinary module lifts any shift of E under r.

This is an obstruction for the actual common quotient(4), despite the
ordinary Q lift(5). It is not a claim about every73-dimensional algebra
or about a different quotient on this algebra.

## 6. A differently coupled34-dimensional step

Now start instead with the earlier29-dimensional algebra C=Σ29,
its quotient r1, ordinary Q lift h1N_G, new simple projective P, and
I=S_C P=g1F of dimension4. Take M'=P. This time d=0 in(1), giving

    C''=[[Σ29,0],[DI,k]],       dim C''=34.

The one-point extension before tilting has dimension31. Since
S_CP=I is ordinary, the construction uses jC⊕S_e[-1]. The new
embedding i2 has ordinary kernel module B2=h2P of dimension1 and

    r2P2=P,       r2g2=Id,       r2h2X=L_PX.                (12)

The old Q lift is retained: g2(h1N_G) is ordinary because P is
projective and Hom(P,h1N_G)=0. Its image under r1r2 is Q.

However, r2 sends every ordinary C''-module to an ordinary C-module.
First, for ordinary X the evaluation

    P tensor Hom_C(P,X)→X

is injective: P is simple projective and this is its full isotypic
simple-submodule evaluation. Hence L_PX is its ordinary cokernel.
Second, every ordinary triangular C''-module fits into an exact
sequence

    0→P2 tensor V→M→h2X→0.

By(12), both end terms map to ordinary C-modules. Applying r2 gives
an extension triangle of ordinary modules, so its middle object is
ordinary too. It follows also that r2 is exact between the ordinary
module hearts.

Consequently, if an ordinary C''-module M satisfied r1r2M=E[t], then
the ordinary C-module r2M would lift E[t] under the old quotient r1.
The established29-dimensional no-lift theorem excludes this for every
t. Thus the34-dimensional step also fails to give a common E,Q lift.

This second obstruction uses exactness of the new quotient on hearts;
it does not rely on treating the new kernel as orthogonal to the old
one. In fact the transported old kernel and the new one are coupled
by a degree-three Hom. That coupling is present, but it does not change
the ordinary-image restriction just proved.

## 7. Scope and next construction requirement

The73-dimensional model supplies a common quotient with an ordinary Q
lift but fails E by the precise cohomology obstruction. The34-dimensional
model retains Q and fails E because its new quotient is exact on
ordinary modules. Neither test invokes a large algebra allocation or
an independent audit.

A further enlargement must change one of these two features. It must
allow the nonordinary E projection to be canceled by a genuinely
coupled kernel, and its right adjoint must send some ordinary module
to a nonordinary object of the preceding model. These are necessary
construction requirements, not sufficient criteria for an eventual
finite regular dimension. Any successful next quotient would still
need all of its positive and negative Serre-boundary seeds recorded.

## Canonical implications

The73- and34-dimensional second attachments are closed as common ordinary
E/Q placements under their specified quotients. Both retain Q. This adds
a necessary new coupling and nonexact-heart requirement for the next
placement, without claiming a universal enlargement obstruction or a
regular injective-dimension result. Claim37 remains the positive transfer
input; no separate catalog milestone is needed for these two closed tests.
