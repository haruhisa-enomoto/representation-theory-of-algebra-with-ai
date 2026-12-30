# The second-Ext b-action and first-syzygy support

Date: 2026-09-09T22:46:08+09:00
Agent: /root/fresh_nakayama_route
Status: proved/agent; the all-width replicated-algebra question remains open.
Audit: /root and /root/fresh_gsc_route independently checked sections 1–5; /root also checked the exact homology correction below.
Provenance: this agent derived the all-module criterion and its injective-envelope proof. The explicit lift of b through two steps of the left DA resolution is the previously audited HI85 input. /root supplied the matrix fixture in Section 5; this agent derived its unavoidable next-degree obstruction, which /root independently checked. No computation engine is used.

## 1. The all-module criterion

Work over any field. Let A have basis 1,a,b,c,w0,w1, with

    ac=ba=w0,   bc=ca=w1,

and all other products of radical basis vectors zero. Put J=rad A and W=J^2. Thus

    soc(_A A)=kb+W,   soc(A_A)=W,   Jb=0,   bJ=W.

For a finite RIGHT A-module N, let P->N be its minimal projective cover and Omega N its kernel. Left multiplication by b on the target regular module gives the indicated b-action on Ext_(Aop)^i(N,A).

We prove the exact equivalence

    b Ext_(Aop)^2(N,A)=0
        iff Omega N is contained in P J^2.                     (1)

Consequently this vanishing also implies b Ext_(Aop)^1(N,A)=0. Moreover

    b Hom_(Aop)(N,A)=0 and b Ext_(Aop)^2(N,A)=0
        imply N=0.                                             (2)

The minimality of P->N is part of (1). This is a statement about actual finite modules and their minimal projective covers, not an assertion about arbitrary free complexes.

## 2. The b-action as an extension condition on the socle

Set M=DN, a left A-module. Duality of Tor and Ext identifies

    Ext_(Aop)^2(N,A)=Ext_A^2(DA,M)

as vector spaces, with the left b-action on the first expression corresponding to precomposition by right multiplication by b on DA in the second. This is the same action convention as HI85.

The checked left resolution of DA has

    Omega_A^2 DA=J direct_sum J direct_sum W, inside A^3,

and the lifted map for right multiplication by b is

    F(x,y,z)=(0,0,xc-ya).                                      (3)

Thus Ext_A^2(DA,M) is Hom_A(J+J+W,M), modulo the maps extending to A^3. The image of the action in (3) is represented by

    (g R_c, -g R_a, 0),       g:W->M.                           (4)

Every g occurs: choose the original map on J+J+W to be zero on the first two factors and g on the last. Write

    p=g(w0), q=g(w1),       p,q in soc M.

The map in (4) extends to A^3 exactly when there are r,s in M satisfying

    ar=p,   br=q,   cr=0,
    as=0,   bs=-p,  cs=-q,                                    (5)

and Wr=Ws=0. The last two annihilations already follow from (5) and p,q in soc M: use w0=ba=ac and w1=ca=bc. The third free coordinate of A^3 can be sent to zero.

Therefore b Ext_(Aop)^2(N,A)=0 is equivalent to solvability of (5) for every ordered pair of socle elements p,q.

## 3. Identification inside the actual injective envelope

Let I=I(M). The left socle of DA is k alpha, where alpha=1*. Its second socle is

    soc^2 DA=span(alpha,xi,eta,zeta),
    xi=a*, eta=b*, zeta=c*.

Within this module the only nonzero arrow actions on the three displayed radical predecessors are

    a xi=alpha,   b eta=alpha,   c zeta=alpha.                  (6)

All three are annihilated by W. Since A is split local, I is a direct sum of copies of DA, one for each basis vector of soc M.

Assume (5) is solvable for every p,q. For any p in soc M, solve (5) first for (p,0), giving r,s, and then for (0,p), giving r',s'. The elements

    xi_p=r,    eta_p=-s,    zeta_p=-s'

obey exactly (6) with alpha replaced by p: all the other arrow actions are zero. Choosing these elements for a basis of soc M defines a map

    soc^2 I -> M

which is injective on the entire socle. It is therefore injective, since that socle is essential in soc^2 I. Compose this map with M->I. Its image is contained in soc^2 I, because its source is J^2-annihilated. Source and target soc^2 I have the same finite dimension, so the composite has image precisely soc^2 I. Hence

    soc^2 I is contained in M as submodules of I.                (7)

This proves containment in the fixed injective envelope, not merely the existence of an unrelated isomorphic submodule.

Conversely, if (7) holds, use its copies of (6). For arbitrary p,q in soc M take

    r=xi_p+eta_q,       s=-eta_p-zeta_q.

These satisfy (5). Thus the b-action vanishes exactly when (7) holds.

Now dualize the fixed injective envelope. D I is the minimal projective cover P of N, and

    soc^2 I=D(P/PJ^2),     M=D(P/Omega N).

Consequently (7) is equivalent to Omega N contained in PJ^2. This proves (1), including both implications and the minimality convention.

## 4. Consequences and the two-degree countertest

If Omega N is contained in PJ^2, it is semisimple. Every map from this right semisimple module to A has image in soc(A_A)=W, which left b annihilates. The usual first-syzygy description of Ext therefore gives b Ext_(Aop)^1(N,A)=0.

If N is nonzero, choose a free coordinate of its nonzero minimal cover P=A^r. The right A-linear map P->A given by left multiplication by a on that coordinate kills PJ^2 and hence Omega N. It factors through N. Postcomposing with left multiplication by b is nonzero, since ba=w0. Thus b Hom_(Aop)(N,A) is nonzero. This proves (2).

The two *consecutive* groups Hom and Ext^1 do not suffice. Take N=DA as a right module. Its top has basis b*,u,v, with u=w0*,v=w1*, and its radical has basis alpha,a*,c*. Every map N->A kills that radical and sends each top generator arbitrarily into W. Hence

    Hom_(Aop)(DA,A)=Hom_k(top DA,W),   dimension 6,
    b Hom_(Aop)(DA,A)=0.                                      (8)

For completeness, the first Tor calculation verifies the other initial vanishing with the actual b-action. The first two terms in the left DA resolution give

    d_1:N^3 -> N^2,
    d_1(x,y,z)=(xb+za,yb-zc),

whose incoming boundaries are NJ direct_sum NJ direct_sum NW. The lifted b-map sends a cycle to

    (0,0,xc-ya+zb),                                          (9)

modulo NW in the last coordinate. Here NW=k alpha and ker(right b on N)=span(alpha,a*,c*).

For z=u,v,a*,c*,b*,alpha, choose respectively

    (x,y)=(-v,0), (0,u), (-b*,0), (0,b*), (0,0), (0,0).

These solve d_1(x,y,z)=0. In each case the final expression in (9) lies in k alpha (for z=b* it equals alpha; in the other five cases it is zero). All other choices differ by elements of ker(right b), whose c- or a-products also lie in k alpha. Thus

    b Ext_(Aop)^1(DA,A)=0.                                  (10)

At degree two the b-action has rank 5. Indeed in Section 2 take M=A. There are six parameters p,q in soc(_A A)=kb+W. Solving (5) in A shows that (4) extends exactly when

    (p,q)=(lambda w0,lambda w1).

The extendible subspace is one-dimensional, proving rank 5.

A minimal right resolution of N, shifted to start in any chosen degree n, therefore gives

    H_n(G)b != 0,
    b H^n(G*)=b H^(n+1)(G*)=0,
    rank b on H^(n+2)(G*)=5.                               (11)

This disproves general propagation from two consecutive dual degrees, even using an actual shifted module resolution. It does not disprove a longer window or an all-positive-degree propagation statement.

## 5. The actual neighboring equation eliminates the earlier matrix fixture

The following independent calculation explains why a one-degree matrix fixture cannot simply be repeated. Consider the right-free segment

    A^3 --D--> A^2 --d--> A,

with d=[a,w0] and

    D = [[a,b,b],
         [a,c,a]].

One has dD=0. At the middle degree (-c,1) is a cycle, and its right b-multiple (0,b) is not in im D: the linear part of the second coordinate of im D lies in span(a,c). On the dual side the incoming and outgoing maps are

    u |-> (ua,uw0),
    (x,y) |-> (xa+ya,xb+yc,xb+ya).

The latter kernel has basis

    (a,0),(w0,0),(w1,0),(0,w0),(0,w1),

and the former image has basis (a,w0),(w0,0),(w1,0). The middle dual cohomology is two-dimensional semisimple.

However let E be any next right-free matrix satisfying DE=0. Every column (r1,r2,r3) of E lies in J direct_sum J direct_sum J. Write alpha_i and gamma_i for the a and c coefficients of r_i. Expansion of D(r1,r2,r3)=0 gives

    gamma1+alpha2+alpha3=0,
    gamma2+gamma3=0,
    gamma1+gamma3=0,
    alpha2=0.

In particular c r2=0. Therefore v=(0,c,0) is a cycle of E*, independently of the rank, size or coefficients of E. Its left b-multiple is (0,w1,0).

Every W-only element of im D* satisfies the relation

    coefficient of w1 in coordinate 2
       = coefficient of w0 in coordinate 3.

This follows directly by applying D* to radical inputs; its independent linear top columns ensure that W-only output has radical input. The vector (0,w1,0) violates the relation. Thus the next dual cohomology has nonzero b-action for every extension E. The neighboring actual complex equation removes this particular fixture.

## 6. Remaining all-width question

Criterion (1) is an exact all-module statement with finite-dimensional hypotheses and no field restriction. In a replicated resolution, however, an intermediate diagonal complex is not a resolution of its cokernel. Its dual cohomology in degree two need not equal that cokernel's Ext^2. This is the missing passage; criterion (1) is not substituted into those cohomology groups without further proof.

The target remains right semi-Gorenstein-projective freeness of every C_m(A), with the intended consequence for the characteristic-two Tachikawa host. Neither that theorem nor a nonprojective replicated example is proved here. No canonical edits, computation data, allocation or novelty assertion is made.

## 7. The exact homology correction for an intermediate complex

Let G be a minimal homological complex of finite right A-free modules. Write d_i:G_i->G_(i-1), and set

    E_i=H^i(Hom_(Aop)(G,A)).

Fix an index n and put

    N=coker d_(n+1),    V=coker d_(n+2),
    H=H_(n+1)(G),      K=im d_(n+1).

There are actual exact module sequences

    0->K->G_n->N->0,
    0->H->V->K->0.                                      (1)

The two Hom long exact sequences, with the inclusion K*->V*, give the natural left A-linear sequence

    0 -> Ext^1(N,A) -> E_(n+1) -> Hom(H,A)
      -> Ext^2(N,A) -> Ext^1(V,A).                       (2)

Here V*=ker(d_(n+2)^*) and its quotient by im(d_(n+1)^*) is E_(n+1). The connecting map from Hom(H,A) is the connecting map for the second sequence of (1), followed by dimension shifting through the first. It retains its full left A-action.

There is also a natural injection

    Ext^1(V,A) -> E_(n+2).                              (3)

Indeed a map im d_(n+2)->A pulls back to G_(n+2), kills im d_(n+3), and the maps extending across G_(n+1) give precisely the same coboundaries in both groups.

Suppose bE_(n+1)=bE_(n+2)=0. Then b Ext^1(N,A)=b Ext^1(V,A)=0. Equation (2) gives only

    b Ext^2(N,A) is contained in
      im[Hom(H,A)->Ext^2(N,A)].                         (4)

It does not say that the b-action on Ext^2 vanishes. This is the precise homology correction to substituting the new module criterion into an intermediate diagonal complex.

There is, however, an exact bridge when H=0. In that case (2)--(3) embed Ext^2(N,A) into E_(n+2). The second-Ext criterion then gives

    im d_(n+1) is contained in G_n J^2,                 (5)

since minimality makes G_n->N the minimal projective cover.

If in addition bE_n=0, every cycle of G_n lies in G_nJ. To see this, choose any free coordinate pi_i:G_n->A. The map f_i=a pi_i kills (5), so it is a degree-n cocycle of G*. The equality bE_n=0 says that

    b f_i=w0 pi_i

is a coboundary g_i d_n. For z in ker d_n, this gives w0 pi_i(z)=0. Since ann_right(w0)=J, every coordinate pi_i(z) lies in J. Hence

    H_n(G)b=0.                                        (6)

Thus H_(n+1)(G)=0 together with bE_n=bE_(n+2)=0 implies H_n(G)b=0; no middle-degree assumption is needed for this implication.

More generally, if those three dual degrees are b-annihilated but H_n(G)b is nonzero, then the connecting image in (4) is nonzero. Otherwise (4) would give b Ext^2(N,A)=0, and the same coordinate argument would prove (6). Thus a failure of propagation requires an actual nonzero connecting contribution from the next homology module, not merely a numerical possibility of cancellation.

This does not remove that contribution for a higher-width replicated diagonal. No unrestricted all-width freeness theorem or counterexample is asserted, and no computation data was generated.

## Canonical implications

HI85 now includes the exact second-Ext criterion, the degree-zero/degree-two
detection of every nonzero module, and the conditional complex bridge.
The first-syzygy condition cannot be inferred from an intermediate
complex without controlling the connecting image in section 7.
