# One positive vertex suffices for the varying subspace

Date: 2026-12-29T20:10:12+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

In the [fixed radical calculation](2026-12-29-201012-fixed-radicals-and-the-extension-obstruction.md) work
at the target i of a [single new operator](2026-12-29-175143-the-effect-of-one-rank-one-operator-on-the-negative-row.md).
Thus A′=A+kz, where z=e_i z is the new element, J=rad A,
Jz⊆J, zJ=0. The vertex i is positive. Such an i always exists
in the maximal negative row model. Put

    q=1−e_i,               B=qAq,                 C=A/AqA.

There are two choices of an ideal I of A, leading to the following
two versions of the calculation.

    I=J+AqA,     L=A/I=k,
    I=AqA,       L=A/I=C.

In both cases L is local. Use the same open cone and notations
P_j=A e_j, M_g the presilting cokernel, m(g)=−g_e as before.
In this note put

    D_j=I e_j,             K_g=I M_g,          u(g)=g_i.

Thus D_j=P_j unless j=i, and e is the negative vertex.

## One space and the full extension obstruction

There is a fixed sum K=⊕K_s of pairwise nonisomorphic indecomposable
A-modules and linear forms a_s positive on the cone such that

    K_g ≅ ⨁ K_s^{a_s(g)}.

Use the algebra Γ=End_A K. For the commuting actions of Γ and L
put V=Ext¹_A(L,K), where L acts by pullback by right multiplication.
There are injections of L-modules

    U_g=L^{u(g)} ↪ V(g)=Ext¹_A(L,K_g)

given by the top sequence

    0 → K_g → M_g → L^{u(g)} → 0.

Then for any g,h in the cone one has an exact sequence

    0 → Hom_A(M_g,M_h) → Hom_A(K_g,K_h)
      → Hom_L(U_g,V(h)/U_h) → Ext¹_A(M_g,M_h) → 0.              (1)

The middle map is the induced map on extension spaces, restricted
to the displayed submodule and projected on the target. In the
first version this gives an ordinary Grassmannian for just one
varying subspace. In the second it gives a free L-submodule.
In both versions the displayed embedding represents an open orbit
of Aut_A K_g × Aut_L U_g in the full vector space Hom_L(U_g,V(g)).
Its stabilizer algebra is End_A M_g. The same choices work for
all pairs since only the isomorphism classes of the embeddings
enter (1).

To prove fixed multiplicities observe that I A′=I. For the second
case this follows from qA z⊆qA since q z=0 and Jz⊆J.
For the first case also use Jz⊆J. Hence K_g=I(A′⊗_A M_g)
by the injection, and apply the same fixed decomposition of the
induced modules as in the radical calculation. We have

    0 → D_e^{m(g)} → ⨁_{j≠e} D_j^{g_j} → K_g → 0               (2)

by applying the ideal to the original presentation. The quotient
by the ideal in M_g is L^{u(g)} since D_e=P_e. All K_g and M_g
have socle supported at e, so the displayed boundary is injective.

The proof of (1) works verbatim with I in place of J. Explicitly,
a map between M's preserves the I-parts, and a map of K's lifts
precisely when it sends the extension submodule into the extension
submodule. A lift is unique by the socle condition. Pushout of
extensions from L^{u(g)} along K_h→M_h has image identified with
Hom_L(U_g,V(h)/U_h), since U_g is free over L. The kernel there
of pullback by M_g→L^{u(g)} comes from maps K_g→M_h. Their
composites to L^{u(h)} must extend to M_g by the exact sequence
for pullback. Such extensions kill K_g, so only maps to K_h
contribute. This gives the injection of the indicated cokernel
into Ext¹_A(M_g,M_h). The expression

    hom_A(K_g,K_h) − u(g)(dim V(h)−u(h) dim L)

is bilinear and agrees with the Euler pairing of the M's on
a common full chamber. It thus agrees everywhere, giving the
surjectivity as in the radical calculation. The open orbit and
stabilizer assertion follow by taking g=h and lifting through
V(g)→V(g)/U_g.

## The approximation sequences

With H(Y)=Hom_A(Y,K) set H_j=H(D_j) as left Γ-modules. One has

    pd_Γ H_j ≤ 1,      Hom_Γ(H_j,K)=D_j,       Ext¹_Γ(H_j,K)=0.

Each D_j has an exact sequence

    0 → D_j → W_j → Z_j → 0,        W_j,Z_j in add K,             (3)

sent by H to a minimal projective resolution of H_j. The image
of (2) under H is short exact. The assertions of the preceding
calculation on exactness against t and against every module in
any of the full chambers in the cone hold here too.

Here are the details of the adjustments. For Y=K_h, Hom to Y
from the L-quotient is zero, so

    hom_A(D_j,Y)=dim e_jY + δ_{ij} dim V(h).

Combine with [M_h]=[K_h]+u(h)[L] and the bilinear identity in
(1) to see that (2) stays exact on applying Hom_A(−,K_h).
The same argument as before with Ext² applied to its image
under H proves the projective dimension assertion. At g in a
full chamber, the restriction

    e_j M_g → Hom_A(D_j,K_g)

is an injection. For j≠i it is a bijection. For j=i its image
contains e_i K_g, and the induced map on quotients is precisely
U_g⊂V(g). The span under End_A K_g is again the full space by
(1), since an L-linear map from U_g may take arbitrary values
on a chosen free generator. The same commutant argument on
the classical tilting module therefore shows that a Γ-map
H_j→K is evaluation by some x∈A e_j acting on M_g with image
in K_g. Such x belongs to D_j since M_g/K_g is free of positive
rank over L.

Now dualize the minimal projective resolutions against K.
The possible Ext¹ terms vanish by the identical composition
class comparison with (2) as in the radical calculation. For
the uniformity of exactness, the condition eY⊆tr_K Y guarantees
exactness of Hom_A(−,Y) on (2) by projectivity of P_e and the
assertion against K. The comparison of linear forms then gives
exactness on (3) and hence the converse by j=e. This condition
holds whenever Y is generated by some M_g, since eK_g=eM_g.
This covers t and all modules over a sufficiently late genuine
stage. As before we have

    Hom_A(K,Y) ⊗_Γ H_j ≅ Hom_A(D_j,Y)

on this domain, with Tor₁ zero for every Y even off the domain.

## No maps from the fixed modules to the missing top

In either version, for all g one has

    Hom_A(K,K_g) = Hom_A(K,M_g).                                 (4)

For L=C this follows from K=AqK since the top quotient is
annihilated by q. For L=k, any map D_i=JP_i→M_g has zero
projection onto the i-top. Indeed this projection is exactly
the simultaneous mixed product for the loops at i, as maps
from P_i restrict with zero image on the top. These products
vanish by the [path test](2026-12-29-201012-hereditary-quotients-from-mixed-products.md) applied to arbitrary
sums of the rigid M_g, since no loop survives and a nonzero
product has arbitrary rank after amplification. Maps from
D_j=P_j for j≠i automatically have zero projection. Use (2)
and take a summand K of some K_h to conclude. In particular
K_g is the trace of K in M_g in both versions.

## A partial tilting module of rank n−1

In both versions the Γ-module N=qK=⊕_{j≠i} H_j is faithful
and partial tilting, with

    End_Γ N=B.

Faithfulness follows by the socle condition on K. The extension
and dimension tests above prove partial tilting, and the
commutant follows from evaluation on the P_j. Thus the number
of indecomposable summands K_s of K is at least n−1. More
precisely the matrix sending g to (a_s(g),u(g)) has rank n,
by (2) under H and independence of the n−1 classes H_j, j≠i.

For L=C there is also the identification

    Γ=End_B N,         H_i=Hom_B(qA e_i,N).

Indeed restriction by q is fully faithful on A-modules generated
and cogenerated by q. To verify it in the form needed here,
for X generated by q and Y having no submodule killed by q,
apply the adjunctions to the surjection Aq⊗_B qX→X and the
injection Y→Hom_B(qA,qY). A map from qX to qY induces a map
from the induction into Y killing the kernel of that surjection,
since the kernel is killed by q. Both K and D_i=AqA e_i have
the required generation and the socle condition. In particular
the off-i restrictions qM_g belong to one fixed additive closure.
