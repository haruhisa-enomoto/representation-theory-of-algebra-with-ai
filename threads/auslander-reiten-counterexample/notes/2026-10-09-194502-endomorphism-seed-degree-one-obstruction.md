# A small endomorphism seed retains the degree-one obstruction

Date: 2026-10-09T19:45:02+09:00
Agent: /root
Status: verified-computationally for the specified QPA calculations; proved/agent for the Nakayama-shift interpretation and the conditional triangular obstruction

## Conclusion and scope

A 30-dimensional endomorphism algebra has a distinguished simple whose
regular Ext is concentrated in degree four. Its symmetric trivial extension
has dimension 60, four vertices and seven arrows, and the corresponding
simple first has a positive self-extension in degree nine. Nevertheless it
cannot replace the current core in the same two-branch construction using
the derived-induction coefficient: that construction retains a
one-dimensional degree-one self-extension, even if the required normalized
bimodule lifts exist.

The obstruction concerns this specified seed, simple and coefficient. It
does not establish ARC for every module over either small algebra. The
ordinary ARC dimension record remains 9688, and the target below 5000 is
unresolved. The proof below is a constructing-agent argument, not
independently audited or owner-checked. The
[computation manifest](../../../results/auslander-reiten-counterexample/endomorphism-seed-obstruction.md)
gives the complete regeneration command and finite scope. No GAP is used.

## 1. The endomorphism seed

Use right modules over Q and the ten-dimensional algebra C with vertices
e,f, arrows x:e→e, u:e→f, t:f→e, and relations

    x²=0,    utu=3xu,    tut=6tx.

Write P_e,P_f for its projectives, I_f for the injective with socle S_f,
and ΩS_f for the first syzygy. Form

    B=End_C(P_e⊕P_f⊕ΩS_f⊕I_f),

with endomorphisms multiplied in row order: fg applies f first and then g.
The four displayed summands fix the vertex order 1,2,3,4. QPA constructs
the complete bound-quiver presentation and checks dim B=30. Its quiver has
arrows 1→3, 1→4, 2→1, 3→2, 4→1. Its Cartan matrix, with right projectives
as rows, is

    [[4,2,2,2],
     [2,2,1,2],
     [2,2,2,1],
     [2,1,1,2]].

Let X=S_3 and X'=S_4. The computed projective dimensions of all injectives
are (0,2,4,0) on the right and (0,0,2,4) on the left. Thus both injective
dimensions of the regular algebra are four. QPA also verifies

    Ω²_B X≅X',          Hom_B(X,B)=0,
    Ext_B^i(X,B)=0 for i=1,2,3,
    Ext_B^4(X,B)≅D X'.                              (1)

The finite injective dimension makes regular Ext vanish for every i>4.
Positive self-Ext of X is checked to vanish through degree 12 only; no
all-degree selforthogonality is inferred. On the other hand, for the
computed module G=Ω⁴_B X of dimension vector (2,1,1,1),

    dim Ext_B^1(G,G)=1.                              (2)

This explains why the higher regular-Ext degree is misleading here.
Define the derived Nakayama functor by ν_B=D RHom_B(-,B). Equation (1)
gives ν_B X≅X'[4]. In the singularity category, projectives become zero,
so the two syzygy sequences give X'≅X[-2]. Consequently

    ν_B X≅X[2] in D_sg(B),

the same shift as in the ten-dimensional seed. The degree-four regular
Ext is supported at a different simple, namely the second syzygy of X.

## 2. The 60-dimensional core and its coefficient

Let E=B⋉DB be the ordinary symmetric trivial extension, and inflate X
along E→B. QPA gives the Cartan matrix

    [[8,4,4,4],
     [4,4,3,3],
     [4,3,4,2],
     [4,3,2,4]].

Its minimal quiver has a loop at 1 and arrows

    1→3, 1→4, 2→1, 3→2, 4→1, 4→2.

The explicit presentation in the certificate has 57 border relations;
minimality of this relation list is not asserted. The chosen simple has

    Ext_E^i(X,X)=0 for 1≤i≤8,
    dim Ext_E^9(X,X)=1.                              (3)

These are the exact checked degrees. In particular E with this X is not
itself an ARC counterexample.

Let J=X⊗_B^L E, and let Y represent J[-1] in the stable category of E.
To compute Y, induce the sixth differential of a minimal B-resolution of
X, take its cokernel K, and take four minimal cosyzygies of K over E.
The side projective-dimension bound four for E over B justifies this
representation: the induced complex is exact above degree four, its
projective terms vanish stably, and K represents J[-5]. The successive
dimension vectors are

    (4,2,2,2), (4,2,2,2), (8,5,4,6), (4,2,2,2), (8,5,6,4).

Write W^a=stableHom_E(X,Y[a]). QPA computes

    a:         −2  −1   0   1   3   9
    dim W^a:    0   1   1   0   0   0.               (4)

The degree −1 group is the obstruction. No claim about omitted degrees
is needed for the argument below.

## 3. Why the two-branch substitution leaves Ext¹

Suppose one tries the existing two-branch construction with this E,X,Y.
Let the two evaluated branch maps X→Y both represent the same nonzero
class w in W^0. Denote the evaluated fiber by V, so there is a stable
triangle

    V→X² --(w,w)→Y→V[1].

Use H^a=stableHom_E(X,X[a]). Since E is symmetric and X is a nonprojective
simple, stable Serre duality gives H^0=H^(-1)=Q. Equation (3) gives
H^1=0 and H^9=Q.

If β generates H^(-1), then w[-1]β=0. Indeed, if this composite were
nonzero, the perfect Serre pairing would supply a map h:Y[-1]→X[-1]
with nonzero trace on h w[-1]β. Since stableEnd_E(X[-1])=Q, this would
make w[-1] a section. Then X would be a stable summand of Y, forcing
W^9 to contain H^9=Q, contrary to (4).

Thus the triangle gives

    0→Q→stableHom_E(X,V)→Q² --(1,1)→Q→0,

and stableHom_E(X,V) has dimension two. The usual class v lifting
(1,−1) is nonzero. In the triangular comparison from the
[existing construction](2026-10-07-205211-quartic-twist-arc-construction.md),
the degree-zero map is

    Δ^0:Q²→stableHom_E(X,V),    (a,b)↦(a−b)v.

It has rank one. The degree-one source is (H^1)²=0. The comparison exact
sequence therefore yields

    dim Ext^1(Z,Z)=dim coker Δ^0=1.

This excludes the specified two-branch substitution independently of the
uncomputed higher groups and independently of whether the branch lifts
can actually be constructed. Other coefficients or different constructions
are not excluded.

## Canonical implications

The 60-dimensional candidate is a failed replacement core, not an improved
ARC algebra. A larger regular-Ext degree by itself is not a sufficient
seed discriminator: its target simple and resulting shift in the
singularity category matter. The finite matrices and the conditional
degree-one obstruction are reusable evidence for the ongoing minimization.
The established 9688-dimensional construction and its evidence status are
unchanged; its final connecting matrices remain unmaterialized.
