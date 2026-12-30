# Stable central annihilation does not force syzygies of the residue field

Date: 2026-09-11T19:52:02+09:00
Agent: /root/last_layer_audit
Status: proved/agent

Original audit: 2026-09-11T19:39:52+09:00; canonical copy finalized by /root.
The constructing agent and mathematical verdict are preserved.

Provenance: bounded independent audit of the root's proposed cubic stable-annihilation shortcut and test of its proposed stable-center classification shortcut. The auditor made no canonical edits or Git operations. The root has also checked the displayed module, matrix identities and exact periodic resolution.

**Verdict.** The root's cyclic-module exclusion and stable-central necessary condition pass. The suggested classification from that necessary condition is false, even for a nine-dimensional graded module. The counterexample below works over every field, in particular C. It is not 7-rigid and does not refute the constant-summand conjecture.

Throughout put

    R = k[x,y]/(x^3,y^3), |x|=|y|=2, d_R=0,

and use the shift convention M(s)^j=M^(j+s). All modules can be taken on the right since R is commutative.

## 1. Audit of the cyclic exclusion

For a nonzero proper homogeneous ideal I, the total internally graded stable endomorphism ring of R/I is

    direct_sum_s Hom_grstab-R(R/I,(R/I)(s))
      = R/(I+ann_R I).                                   (1)

Indeed an endomorphism is multiplication by an element of R/I. A map R/I -> R is determined by an element of ann I, and subsequent maps from shifted free modules to R/I give exactly its image in R/I. The same assertion holds componentwise in the internal grading.

Every nonzero ideal of this Artinian Gorenstein local ring contains its one-dimensional socle k x^2 y^2, in cohomological degree eight. If R/I is 7-rigid in its dg singular category, the degree-zero orbit component injects the graded stable Hom in every internal degree into the corresponding singular Hom. The positive degrees two, four and six of (1) must therefore vanish. Degree eight already vanishes because the socle is in I. Hence

    I + ann I = rad R.                                   (2)

If I has zero image in rad R/(rad R)^2, then ann I surjects onto that quotient, and Nakayama gives ann I = rad R. Thus (rad R) I=0, so the nonzero I is exactly the socle. If ann I has zero image in that quotient, the same argument gives I=rad R.

If both images are nonzero, choose nonzero linear forms l in I and m in ann I. Such homogeneous choices exist because I and its annihilator are homogeneous. Then lm=0 in rad^2/rad^3. This is impossible: the degree-two polynomial piece in the variables x,y has no defining relation, and the product of two nonzero linear forms in k[x,y] is nonzero. This argument is valid in every characteristic.

Thus the only nonprojective cyclic possibilities are k and R/soc R. The latter is a graded cosyzygy of k up to the internal shift determined by the socle inclusion, so both give shifts of k in the dg singular category. The qualification nonprojective excludes I=0; I=R gives the zero module. These are exactly the exclusions in the root note.

## 2. Audit of the stable-center necessary condition

For any finite graded 7-rigid module N, multiplication by x and y is zero in

    Hom_grstab-R(N,N(2)),

because this space injects as the zero orbit component into Hom_S(R)(N,N[2]). Thus these multiplication maps factor through finite graded projectives. Their products and sums do also, so the maximal ideal acts trivially as stable central endomorphisms in all internal degrees.

This is a valid necessary condition. The assertion that it forces a sum of syzygies of k, even up to projective summands and grading shifts, is disproved next.

## 3. Explicit finite graded counterexample

Let M have generators u,v of degrees zero and two, respectively, and relations

    x v = 0,       x^2 u + y v = 0.                      (3)

Equivalently, with P_0 = R direct_sum R(-2) and P_1 = R(-4)^2,

    M = coker(D:P_1 -> P_0),
    D = [[x^2, 0], [y, x]].                              (4)

The following nine homogeneous vectors form a basis:

    u, yu, y^2u, xu, xyu, xy^2u, v, yv, y^2v.

To see this directly, first impose x v=0, leaving nine monomials on u and three on v. The remaining three independent relations replace x^2u and x^2yu by -yv and -y^2v and kill x^2y^2u. Hence dim M=9 and its Hilbert series is

    h_M(t)=1+3t^2+3t^4+2t^6.

The top of M has the two generators u,v, so it is not the free rank-one module despite having the same dimension as R. The minimal periodic resolution below gives another proof that it is nonprojective.

## 4. Both variable multiplications factor through the same graded free module

Define a homogeneous degree-zero R-map

    alpha:M -> R(2)^2

by

    alpha(u)=(x,-y),       alpha(v)=(0,x^2).

The two free generators of R(2)^2 have degree -2, so these formulas have the correct degrees. They respect (3):

    alpha(xv)=(0,x^3)=0,
    alpha(x^2u+yv)=(x^3,-x^2y+yx^2)=0.

Define degree-zero maps beta_x,beta_y:R(2)^2 -> M(2) by

    beta_x(e_1)=u,  beta_x(e_2)=0,
    beta_y(e_1)=0,  beta_y(e_2)=-u.

Here u is viewed in M(2), so it has degree -2. Then

    beta_x alpha(u)=xu,   beta_x alpha(v)=0=xv,
    beta_y alpha(u)=yu,   beta_y alpha(v)=-x^2u=yv.

Thus beta_x alpha and beta_y alpha are exactly multiplication by x and y from M to M(2). Both vanish in graded stable Hom, and therefore the entire maximal ideal annihilates M stably. No ungraded factorization is being substituted for a graded one.

In matrix notation, put

    Q = [[x,0],[-y,x^2]].

Then alpha is the descended Q-map with the indicated shifts. The identities

    x I_2 = D diag(0,1) + diag(1,0) Q,
    y I_2 = D E_12 - E_12 Q

give the same two factorizations after passing to the cokernel of D.

## 5. Exact minimal periodic resolution

Work first over T=k[x,y]/(y^3), where x^3 is a nonzerodivisor. Direct matrix multiplication gives

    DQ = QD = x^3 I_2.

Reducing modulo x^3 gives alternating zero composites over R. The associated two-periodic complex is exact. For example, if D v=0 modulo x^3, lift v to T^2 and write D v=x^3w=DQw. The matrix D is injective over T: QD=x^3 I_2 and regularity of x^3 imply this. Hence v=Qw modulo x^3. Thus ker D=im Q. Interchanging D and Q proves the other equality.

With the homogeneous shifts the resolution is

    ... -> P_1(-6) --D--> P_0(-6) --Q--> P_1
        --D--> P_0 -> M -> 0.                            (5)

Every matrix entry belongs to rad R. Consequently (5) is minimal, every Betti number of M is two, and

    Omega_gr^2 M = M(-6).                               (6)

The module is therefore nonprojective and is two-periodic after forgetting the grading.

If desired, M is already graded indecomposable. A degree-zero endomorphism has u -> a u and v -> b xu+c yu+d v. Applying it to x v=0 gives -b yv+c xyu=0, so b=c=0 by the displayed basis. Applying it to x^2u+yv=0 then gives d=a. Therefore End_gr^0(M)=k. The finite-dimensional integer-graded endomorphism-algebra lemma audited in claim 162 also makes its full ungraded endomorphism algebra local, hence M is indecomposable ungraded as well. Indecomposability is not needed for the Betti-number obstruction below.

## 6. It is not a stable sum of syzygies of k

A minimal resolution of k over k[x]/(x^3) has rank one in every degree, with alternating differentials x and x^2. Tensor it over k with the analogous y-resolution and totalize. This is a minimal free resolution of k over R, with

    beta_n^R(k)=n+1 for n>=0.                            (7)

For a fixed positive or negative syzygy index a, the high Betti numbers of Omega^a k are just a shift of this sequence: after enough further syzygies, the index is positive. They are unbounded. Any nonzero finite direct sum of such syzygies, with arbitrary internal grading shifts, still has unbounded Betti numbers. Adding or removing projective summands does not change high Betti numbers.

Equation (5) has all Betti numbers equal to two. Thus M cannot be stably isomorphic to a nonzero finite sum of syzygies or cosyzygies of k. Since M is nonprojective, the empty sum is also impossible. This disproves the proposed stable-annihilation shortcut.

## 7. Why this is not a candidate cluster-tilting counterexample

In the dg singular category, syzygy becomes suspension [-1] and internal shift (s) becomes suspension [s]. Equation (6) therefore gives

    M[-2] = M[-6], and hence M[4] = M.

Its image is nonzero: the positive graded orbit formula detects the nonzero graded stable identity of a nonprojective M. Thus Hom_S(R)(M,M[4]) contains the periodicity isomorphism. Since degree four is among the forbidden degrees 1,...,6 for 7-rigidity, this module is not 7-rigid.

The example demonstrates that stable annihilation by the maximal ideal is substantially weaker than the necessary full rigidity. It refutes only the proposed classification shortcut, not the current constant-summand conjecture or the root's cyclic exclusion.

## 8. Bounded literature check and provenance

Before public discovery, the local catalog was searched for stable annihilator/stable-center terminology and complete intersections using `tools/reference_lookup.py`. It returned stable-center sources and the existing quantum complete-intersection item, but no exact module classification of the type proposed here. Focused public queries for stable annihilator modules and residue-field syzygies found the term in the primary article *Auslander--Reiten annihilators*, DOI 10.1007/s13348-025-00482-y. Its definition is consistent with the condition being tested, but no mathematical step above depends on that article or on a claimed literature classification.

No exhaustive classification or novelty search was attempted after the explicit counterexample closed the bounded question. The proof consists of exact module and matrix identities; no QPA/GAP run, host-language algebra computation or data file was produced. It is proved/agent, not owner-checked.
