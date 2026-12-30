# A nine-dimensional canonical top is not tau-rigid

Date: 2026-09-10T19:12:01+09:00
Agent: /root and /root/fresh_nakayama_route
Status: proved/agent; construction and direct quotient witness proposed by /root, independently checked here; full text independently audited by /root and /root/fresh_arc_route
Scope: every field; actual canonical DA top over an algebra of global dimension two

The actual V=Ext_right-A²(DA,A) need not satisfy

    Ext_A¹(V,Fac V)=0

under id(_A A)=2. Here Fac V means quotients of finite direct sums
of V. The counterexample below retains the original DA coupling and
has global dimension two. It uses an explicit quotient and positive
Ext, so no converse criterion from tau-tilting theory is needed.

## 1. The algebra and its actual projective resolutions

Let Lambda be the bound quiver algebra with arrows

    a:1->2, b:2->3, c:1->3, d:3->4,
    relations ba=0, dc=0,

where products are read right to left. Work with LEFT Lambda modules
as representations following these arrows. The nonzero paths are
the four stationary paths, the four arrows, and db. Hence dim Lambda=9.
Its indecomposable left projectives have bases

    P1: e1,a,c;     P2: e2,b,db;
    P3: e3,d;       P4: e4.

In particular rad P1=S2 direct_sum S3. Multiplication by b gives
an injection P3->P2 with image rad P2, and multiplication by d gives
an injection P4->P3 with image rad P3. Thus the minimal resolutions
of the simples show

    pd S1=2, pd S2=1, pd S3=1, pd S4=0,
    gl.dim Lambda=2.                                  (1)

Since no arrow enters vertex 1, its indecomposable injective is
I1=D(e1 Lambda)=S1. Consequently its ACTUAL first syzygy is

    Omega_left-Lambda I1=S2 direct_sum S3.              (2)

Put A=Lambda^op. Then A also has global dimension two. In left-A
notation the arrows are

    a':2->1, b':3->2, c':3->1, d':4->3,
    relations a'b'=0, c'd'=0.

The right A-module DA identifies with the left Lambda-module
D Lambda. Since I1 is an actual summand of D Lambda, (2) produces
actual summands in the canonical left A-module

    V=Ext_right-A²(DA,A)=Ext_left-Lambda²(D Lambda,Lambda).

Explicitly, dualizing a minimal projective presentation of Omega I1
shows that

    Tr_Lambda S2 direct_sum Tr_Lambda S3

is a direct summand of V. This is an ordinary module decomposition,
not only a stable decomposition.

## 2. Two explicitly identified canonical summands

Dualize the resolution 0->P3->P2->S2->0. The resulting map of
right Lambda projectives is

    e2 Lambda -> e3 Lambda,       x |-> b x.

The source has basis e2,a; the target has basis e3,b,c. The image
is exactly kb, since ba=0. Therefore

    Tr_Lambda S2=N,

where N is the left A-module with k at vertices 3 and 1, zero at
the other vertices, and c':3->1 acting as the identity.

Likewise, dualizing 0->P4->P3->S3->0 gives

    e3 Lambda -> e4 Lambda,       x |-> d x.

Here e4 Lambda has basis e4,d,db and the image is span{d,db},
since dc=0. This is its radical. Thus

    Tr_Lambda S3=S4^A.

We have proved the actual summand inclusion

    N direct_sum S4^A is in add(V).                    (3)

The quotient of N by its vertex-1 submodule is S3^A. Hence

    S3^A belongs to Fac V.                             (4)

## 3. The nonzero first extension of this actual quotient

In A, the projective P4^A has paths e4,d',b'd'; the projective
P3^A has paths e3,b',c'. The map from P3^A to P4^A associated to
d' kills exactly kc', which is the simple projective P1^A.
This is the minimal projective resolution

    0 -> P1^A --c'--> P3^A --d'--> P4^A -> S4^A -> 0.
                                                               (5)

Apply Hom_A(-,S3^A). The three Hom spaces on its projective terms
are respectively 0,k,0 in cohomological degrees 0,1,2. Therefore

    Ext_A¹(S4^A,S3^A)=k.                               (6)

Since S4^A is a direct summand of V, (6) is a direct summand of
Ext_A¹(V,S3^A). Combining with (4) proves the claimed failure of
Ext_A¹(V,Fac V)=0, over every field.

There is also a direct verification using the definition of
tau-rigidity. Transpose the minimal presentation P3^A->P4^A->S4^A.
Its transpose is the left Lambda cokernel of P4->P3 by d, hence
Tr_A S4^A=S3^Lambda. Therefore

    tau_A S4^A=D Tr_A S4^A=S3^A.

Since Hom_A(N,S3^A)=k and V contains both N and S4^A, additivity
of the translate gives Hom_A(V,tau_A V)!=0. Thus the actual V is
not tau-rigid in the literal Hom-to-tau sense, independently of
any theorem equating that condition with the Fac(V) test.

The example is consistent with the canonical rigidity of V. Indeed
applying Hom_A(-,N) to (5) gives the nonzero map

    Hom_A(P3^A,N) -> Hom_A(P1^A,N),

identified with the identity N(c'). Thus Ext_A¹(S4^A,N)=0, while
passing to its quotient S3^A removes this next differential and
leaves exactly the class in (6).

Finally id(_A A)=2, not merely <=2. In (5), the last minimal
projective term is nonzero; its regular dual has nonzero cokernel,
so Ext_A²(S4^A,A)!=0. The global-dimension bound in (1), or the
analogous opposite simple resolutions, supplies the matching upper
bound. Both self-injective dimensions are finite here, so the
canonical localization R and its Q are zero. This is not a GSC
counterexample or an instance of nonzero O_Q. It refutes the proposed
universal tau-rigidity route using the full actual finite-id/DA
hypotheses.

The construction, canonical summands and quotient witness were
proposed by the lead. This agent independently checked all path
bases, minimal maps, module sides and the exact Hom complexes.
The ARC agent independently read the full proof, including the direct
ordinary AR translation, and requested no correction. No engine or
bounded numerical search is used.

## Canonical implications

This supplies an actual finite-id counterexample to extending the
projectivity of V in G₂ to all quotients of finite sums of V. It
closes the proposed universal tau-rigidity shortcut for claim 113.
The canonical quotient O_Q vanishes in this example because R=0;
its general vanishing remains unresolved.
