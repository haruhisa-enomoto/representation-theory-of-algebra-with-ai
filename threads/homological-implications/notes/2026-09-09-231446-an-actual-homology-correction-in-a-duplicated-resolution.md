# An actual duplicated module with three vanishing b-degrees

Date: 2026-09-09T23:14:46+09:00
Agent: /root/fresh_nakayama_route
Status: proved/agent; independently audited by /root and /root/fresh_gsc_route.
Audit: /root and /root/fresh_gsc_route independently checked the full construction, envelope, action formulas, ranks and actual diagonal identification in Sections 1–6; neither requested a correction.
Provenance: this agent supplied the graph module, the matrix-unit choice, the complete action calculations and the realization of the connecting image. The first- and second-syzygy lifts of right b on DA, and the two-LES correction sequence, are the audited HI85 inputs. No computation engine is used.

## 1. Statement and scope

The construction works over every field, including the intended characteristic-two field. Let A have basis 1,a,b,c,w0,w1 with ac=ba=w0 and bc=ca=w1; all other radical-basis products are zero. Put J=rad A and W=J^2.

Let R=C_1(A), with left injectives

    I0=(DA,0),    I1=(A,DA),

and right projectives Q_i=D I_i. We construct a finite left R-module M of dimension 20 and put X=DM. Left multiplication by b on Q0, or equivalently precomposition by right b on I0, has the following actions:

    b Hom_Rop(X,Q0)=0,
    b Ext_Rop^1(X,Q0)=0,
    b Ext_Rop^2(X,Q0)=0,
    rank b on Ext_Rop^3(X,Q0)=11.                       (1)

For the initial A-diagonal G of an actual minimal right R-projective resolution of X,

    rank[H_0(G) --right b--> H_0(G)]=2,
    H_1(G)=D(A/W)^2,    H_j(G)=0 for j>=2,              (2)

while the first three dual cohomology degrees in (1) are b-annihilated. Thus a three-degree propagation assertion fails even for a diagonal in an actual replicated resolution. The nonzero b-image in the true second Ext of H_0(G) has dimension three and survives through the actual connecting image from Hom(H_1(G),A).

This module is not semi-Gorenstein-projective: the last assertion in (1) detects its failure. No all-degree counterexample or all-width freeness theorem is claimed.

## 2. The module and its fixed injective envelope

Use the left DA basis

    alpha=1*, xi=a*, eta=b*, zeta=c*, u=w0*, v=w1*.

The left actions on its second socle L0=soc^2 DA are

    a xi=alpha,    b eta=alpha,    c zeta=alpha,

and the remaining actions on xi,eta,zeta are zero. On its top generators,

    a u=eta, c u=xi, b u=0,
    a v=zeta, c v=eta, b v=0.                          (3)

Take column vectors in k^2 and the matrices

    S=E12,    T=E21.

They satisfy S^2=T^2=0 and ST+TS=I over every field. Put L=L0^2. Define the A-map psi:L->A^2 by

    psi(alpha x)=0,
    psi(xi x)=w0 x,
    psi(eta x)=w0 Sx+w1 Tx,
    psi(zeta x)=w1 x.                                 (4)

It is A-linear: it kills the socle of L and takes its three predecessor directions into W^2, which J annihilates. Its image is W^2.

Inside I0^2 direct_sum I1^2, set

    M_0=graph(psi) inside (DA)^2 direct_sum A^2,
    M_1=(DA)^2.

The cross action sends f acting on (l,psi(l)) to f psi(l) in M_1. This explicitly makes M a left R-submodule. Its dimension is 8+12=20.

At vertex zero, M contains the entire socle alpha k^2 of I0^2. At vertex one it contains all of I1^2, hence its socle. Thus M contains the full socle of I=I0^2 direct_sum I1^2, so its embedding is essential and I is its actual minimal injective envelope.

The quotient is

    I/M=(C,0),    C=((DA)^2 direct_sum A^2)/graph(psi),

of dimension 16. In C we may retain A^2 and the four top directions u k^2,v k^2. The eliminated DA directions give the exact formulas

    a(u x)=-w0 Sx-w1 Tx,     c(u x)=-w0 x,
    a(v x)=-w1 x,           c(v x)=-w0 Sx-w1 Tx,
    b(u x)=b(v x)=0.                                  (5)

All products by W on u and v are zero; the A^2 summand has its ordinary left regular action.

## 3. Degree zero and degree one

Let K=ker psi. It has basis alpha k^2 together with the elements

    h(x)=eta x-xi Sx-zeta Tx.

Its actions are

    a h(x)=-alpha Sx,  b h(x)=alpha x,
    c h(x)=-alpha Tx.                                 (6)

The elements of M_0 killed by every cross DA action are exactly K, since the DA action on the A-part of I1 is faithful. Therefore

    Hom_R(I0,M)=Hom_A(DA,K).

In K, ker(left b)=soc K=alpha k^2. Since b kills u and v in DA, every map DA->K takes both top generators into soc K; hence it kills JDA. Right multiplication by b on DA has image in JDA, so it acts trivially by precomposition. This proves the degree-zero vanishing in (1).

The exact injective-envelope sequence gives

    Ext_R^1(I0,M)=coker[Hom_R(I0,I)->Hom_A(DA,C)].       (7)

There are no nonzero maps I0->I1: a submodule of I1 supported at vertex zero is zero because its cross action is faithful. Thus the incoming term is Hom_A(DA,(DA)^2), followed by the quotient map q:(DA)^2->C.

Let f:DA->C. Since its top-generator images are killed by b, write

    f(u)=u lambda+v mu+e,
    f(v)=u nu+v rho+e',

where e,e' lie in soc(_A A)^2=b k^2+W^2. The relation a f(u)=c f(v), using (5), gives

    nu=S(lambda-rho),    mu=-T(lambda-rho).            (8)

All remaining source relations hold with f(alpha)=0. In particular precomposing f with right b, which sends u to xi and v to zeta, gives

    (f R_b)(u)=-w0[lambda-ST(lambda-rho)],
    (f R_b)(v)=-w1[rho+TS(lambda-rho)].                (9)

The two bracketed vectors coincide because ST+TS=I. Hence (9) equals q composed with a map DA->(DA)^2 whose coordinates are the corresponding scalar multiples of right multiplication by b. It lies in the incoming image of (7). This proves b Ext_R^1(I0,M)=0, with the actual action retained.

## 4. Degree two

For modules supported at vertex zero,

    Ext_R^j(I0,(C,0))=Ext_A^j(DA,C).                  (10)

Restriction of a left R-projective resolution to vertex zero is a left A-projective resolution; applying Hom into (C,0) ignores all boundary-projective terms. The envelope sequence therefore identifies Ext_R^i(I0,M) with Ext_A^(i-1)(DA,C) for i>=2, compatibly with precomposition by right b.

Recall Omega_A DA=S_A^2 direct_sum A/W, generated by e1,e2,h. The first lifted b-map is

    e1 |-> c h,   e2 |-> -a h,   h |-> b h.

Its image on Ext_A^1(DA,C) is represented by (cr,-ar,br), where r ranges through ann_C W. Such a class vanishes exactly when there exist s,t in C with

    bs=cr,    bt=-ar,    as-ct=br.                    (11)

Here ann_C W=J A^2+u k^2+v k^2. The following choices verify (11) on a spanning set; all assignments are linear in x:

| r | s | t |
|---|---|---|
| a x | c x | 0 |
| c x | 0 | -a x |
| b x, w0 x, w1 x | 0 | 0 |
| u x | -a x-v Sx | a Sx+c Tx |
| v x | -a Sx-c Tx | c x+u Tx |

Substitution into (5) verifies every equality, with signs valid in all characteristics. Therefore b Ext_A^1(DA,C)=0 and, by (10), b Ext_R^2(I0,M)=0.

## 5. The next b-action has rank eleven

The socle of C consists of

    soc(_A A)^2 direct_sum k(u e1-v e2),

and has dimension seven. To check that there are no other socle directions, left b first forces the A-part into soc(_A A)^2. For u lambda+v mu, the equations for left a and c are

    S lambda=0,    T lambda+mu=0,
    lambda+S mu=0, T mu=0.

Their solution space is lambda=t e1, mu=-t e2.

By the second-syzygy b-lift in HI85, the b-image of Ext_A^2(DA,C) is parametrized by pairs (p,q) in (soc C)^2 modulo those pairs for which there exist r,s with

    ar=p, br=q, cr=0,
    as=0, bs=-p, cs=-q.                               (12)

The parameter space has dimension fourteen. Both r and s in (12) are W-annihilated. Modulo vectors killed by J, write

    r=a x+c y+u lambda+v mu.

The condition cr=0 gives lambda=-S mu and x=T mu. Consequently

    p=w0 y-w1 ST mu,
    q=w0 T mu+w1 y.                                  (13)

These pairs form a three-dimensional subspace: y supplies two parameters and the first coordinate of mu supplies one. All of them satisfy the remaining s conditions. If t is the first coordinate of mu, take

    s=-a y+c(t e1)+u(t e2).

Directly, as=0, bs=-p and cs=-q. Thus the extendible subspace is exactly three-dimensional, and

    rank b on Ext_A^2(DA,C)=14-3=11.

Equation (10) proves the degree-three assertion in (1). In particular X=DM is not semi-Gorenstein-projective.

## 6. Actual diagonal complexes and the nonzero correction

Dualizing the essential envelope produces the minimal right R-projective cover

    Q0^2 direct_sum Q1^2 -> X.

Its kernel is (DC,0). The terminal right A-layer of X is A^2, so its terminal diagonal complex G_1 is A^2 in degree zero and zero afterwards. Every higher projective in the resolution is supported at vertex zero. Let G be its initial diagonal complex, consisting of the Q0 multiplicities and actual diagonal maps.

The vertex-zero short exact sequence of complexes gives

    0 -> H_1(G) -> (DA)^2 --D psi--> D L
      -> H_0(G) -> 0,

and H_j(G)=0 for j>=2. Since im psi=W^2 and ker psi=K, this proves

    H_0(G)=D K,     H_1(G)=D(A/W)^2.                 (14)

By (6), the right b-action on H_0(G) has rank two. Also Hom_Rop(Q1,Q0)=0, so the actual dual diagonal complex satisfies

    H^i(G*)=Ext_Rop^i(X,Q0).

Thus (1) supplies three vanishing b-degrees for this very diagonal, with all adjacent replicated-module equations satisfied.

Finally consider the true group Ext_A^2(DK,A). Using M=K in the HI85 second-syzygy action criterion, its four socle parameters (p,q) extend exactly when there are top vectors x,y in K satisfying

    p=-Sx, q=x, Tx=0,
    Sy=0, y=-p, Ty=q.

The solutions are x=t e2 and y=t e1, giving a one-dimensional extendible pair space. Hence

    rank b on Ext_A^2(DK,A)=4-1=3.                   (15)

Apply the already audited homology-correction sequence to G at n=0. Its cokernel N is H_0(G)=DK, and its correction module is H_1(G)=D(A/W)^2. Since bH^1(G*)=bH^2(G*)=0, the entire three-dimensional b-image in (15) is contained in

    im[Hom_Aop(H_1(G),A)->Ext_Aop^2(DK,A)].          (16)

In particular (16) is an actual nonzero connecting image in an actual replicated resolution. It cannot be removed solely by those three b-annihilation conditions and adjacent-corner compatibility.

## 7. Remaining scope

The next dual group has nonzero b-action, and the tail is an ordinary A-resolution of DC. Thus this example respects the existing right C_1 semi-Gorenstein-projective-freeness theorem. It rules out a fixed three-degree propagation step; it does not rule out a longer or all-degree invariant across finitely many corners. No module with full semi-Gorenstein-projective vanishing has been constructed, and the full classical target remains unresolved.

There is a stronger condition available in the actual target. For every C_m(A), each left injective I_i with i>=1 is also projective. Consequently a right module X is semi-Gorenstein-projective exactly when its dual M satisfies Ext_Cm^j(I0,M)=0 for every j>0. The present example imposes vanishing of selected b-actions, not this full Ext vanishing. A further attack can use that stronger condition to constrain the correction image; the present countertest does not refute such an argument.

Indeed the first two full Ext groups in this example already have dimensions eight and twelve. The parametrization in Section 3 gives dim Hom_A(DA,C)=16. The incoming Hom_A(DA,(DA)^2) has dimension 12 and kernel Hom_A(DA,K) of dimension four, so (7) gives dim Ext_R^1(I0,M)=16-(12-4)=8. Also dim Hom_A(Omega_A DA,C)=2 dim soc C+dim ann_C W=14+14=28. The restrictions from Hom_A(A^2,C) have rank 32-16=16, giving dim Ext_R^2(I0,M)=28-16=12. /root independently checked these two dimension calculations after the full-proof audit.

## Canonical implications

HI85 retains its exact all-module detector and records that three consecutive
b-annihilated dual degrees do not force propagation even in an actual
duplicated resolution. The connecting image is nonzero in this explicit
module. Full Ext vanishing remains a stronger available hypothesis, and
right semi-Gorenstein-projective freeness for all replicated widths remains
open. No computation data or publication-novelty claim is added.
