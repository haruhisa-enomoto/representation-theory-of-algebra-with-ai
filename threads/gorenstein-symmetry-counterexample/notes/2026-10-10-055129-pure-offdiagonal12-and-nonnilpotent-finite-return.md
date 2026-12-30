# A pure off-diagonal mirror with two finite sides and a nonnilpotent return

Date: 2026-10-10T05:51:29+09:00
Agent: /root (recording; constructing provenance retained below)
Constructing agent: /root.
Status: proved/agent, not independently audited or owner-checked.

Let A=D=k, N=L=k, C=[[k,0],[k,k]], and let I be its arrow ideal.
Then E=C/I=k². The quotient-injective mirror is
R=End_(T(C))(T(C)⊕S1⊕S2). Its compressed top return is k[1],
because the actual pairing DL⊗_D N→DI0 has zero target. This return
is nonnilpotent. Nevertheless both regular injective dimensions of R are2.

Here is a proof over every field. T(C) is the symmetric Nakayama algebra
with two vertices and all length-three paths zero. Its projectives have
length3 and equal top and socle. The maps between its two projectives and
two simples give the following presentation of R, up to opposite:

vertices u1,u2,v1,v2;
arrows a:u1→u2, b:u2→u1, c_i:u_i→v_i, d_i:v_i→u_i;
traversal-order relations

    ab=c1d1, ba=c2d2,
    ac2=bc1=d1a=d2b=d1c1=d2c2=0.

The c maps are projective-cover maps onto the simples, and the d maps
are their socle inclusions. Composition of the two maps between distinct
projectives is the corresponding socle endomorphism. These observations
give all displayed relations. The four idempotents, six arrows and two
socle cycles span the presented algebra; all paths of length3 vanish.
Their images are a basis of the end algebra, by the ordinary Hom spaces
between the four specified Nakayama modules. Thus dim R=12.

The arrow reversal a↔b and c_i↔d_i fixes vertices and preserves the
relations in reverse order. It is an anti-involution. Hence left and right
regular injective dimensions agree for this explicit presentation.

Write P_x=e_xR. The two P_ui have dimension4; the two P_vi have
dimension2. The right injectives I_ui are projective: for the symmetric
base algebra, Hom(M,P_i)≅D Hom(P_i,M), with M=T(C)⊕S1⊕S2.
For i≠j, the remaining injective I_vi is the length-two quotient of
P_ui with top u_i and socle v_i. Its minimal projective resolution is

    0 → P_vj → P_uj → P_ui → I_vi → 0.

For i=1 the middle map sends e_u2 to a. Its image has basis a,ab;
its kernel is c2R, with basis c2,c2d2, and is isomorphic to P_v2.
The other case uses b. Every differential has radical image, so pd I_vi=2.
Consequently the left regular injective dimension is2. The anti-involution
gives the same value on the right.

An exploratory QPA0.1.0 check over F5 constructed the end algebra directly
and gave injective projective dimensions [0,0,2,2] for it and its opposite.
The field-independent conclusion above uses the explicit resolutions.

This benchmark rules out inferring nilpotence of the compressed K from
finiteness of either regular dimension in the pure off-diagonal family.
It does not decide that family in general. In particular a proposed shortcut
using j^L S_C=S_D j^R is invalid; the correct relation is
j^L S_C^(-1)=S_D^(-1)j^R. The complete ordinary seeds must remain.
