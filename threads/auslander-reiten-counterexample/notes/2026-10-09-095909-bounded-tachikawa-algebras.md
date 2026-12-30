# Tachikawa counterexamples of dimension 60,896 and at most 71,193

Date: 2026-10-09T09:59:09+09:00
Agent: /root
Status: proved/agent, with the specified finite computational inputs

## Result and evidence boundary

Over Q the existing construction admits the following sizes:

| Object | Dimension | Number of simple modules |
|---|---:|---:|
| Symmetric Tachikawa II algebra A_II | 60,896 | 8 |
| Nonprojective indecomposable selforthogonal A_II-module M | at most 4,736 | — |
| Tachikawa I algebra A_I=End_(A_II)(A_II⊕M)^op | at most 71,193 | 9 |

The algebra A_I is not selfinjective and satisfies domdim A_I=infinity and
Ext_(A_I)^n(D A_I,A_I)=0 for n>0. These assertions use the inherited
all-degree counterexample proof at its recorded proved/agent level.
The new argument supplies explicit finite choices for the connecting
bimodule and bounds the endomorphism construction. It establishes no
minimum dimension. The final algebras and their action matrices have not
been materialized, independently audited, or owner-checked.

The improvement is to construct the connecting bimodule directly as an
extension of two twisted regular bimodules. Three small cosyzygies suffice
to specify its kernel. A large fourth coinduction and a new free cover are
unnecessary in this construction.

Use the [200-dimensional core](2026-10-09-094049-tensor-first-tachikawa-core.md)

    B=C⊗C,    E=B⋉(DB)_(beta⊗beta),    R=E^e,

over Q, with the same ten-dimensional seed C, sign involution beta, and
left ff-character X. Put p=ff, S=Hom_Q(X,X), and D=Hom_Q(-,Q).
All mathematical modules are left modules. An R-module is an E-bimodule;
"side-projective" means projective separately on both E-sides. Stable
shifts [1] are cosyzygies. The reader is assumed to know projective and
injective resolutions, stable categories and the preceding construction.

The finite inputs are the previously certified C-bimodule resolution
through degree six, the explicit 200-dimensional core, and two new
injective-envelope checks at its ff-simple on both sides. The
[manifest](../../../results/auslander-reiten-counterexample/tachikawa-dimension-bound.md)
distinguishes these checks from arithmetic consequences of this proof.
All software operations use Python QPA; no GAP call is used.

## 1. The induction complex and its top homology

Let P_C be a minimal C-bimodule projective resolution, and put

    K=E⊗_B Tot(P_C⊗P_C)⊗_B E.

It represents I=E⊗_B^L E. Its projective R-terms in degrees 0 through 6
have the already established dimensions

    (10816,34944,63168,91392,119616,147840,176064).

The previous note proves homology dimensions (381,0,18,0,1) in degrees
0 through 4 and vanishing above four. We need the additional identification

    H_4(K)=S,    H_3(K)=0.                              (1)

Here is the bimodule justification for the first equality. In the signed
seed calculation, Ext_C^2(DC,C) is one-dimensional, supported at f on
both sides: the source is D(fC) and the surviving target class is f.
Dual tensor–Hom evaluation therefore identifies Tor_2^C(DC,DC) with
the f-character bimodule. Taking its external tensor square gives the
ff-character bimodule in degree four. The sign twists fix this character.
Both actions of the dual ideal of E on positive Tor vanish: its action
maps the B summand of E into DB and maps DB to zero, whereas only the
DB–DB summand contributes positive Tor. Thus this is S as an E-bimodule,
not merely as a B-bimodule.

Put V_0=coker(K_6→K_5)=im(K_5→K_4). The second equality uses H_5(K)=0.
The sidewise finite-projective-dimension argument from the preceding
construction makes V_0 side-projective. Its dimension is 66864, and its
stable class is I[-5].

## 2. Three controlled cosyzygies

The core is weakly symmetric: its Nakayama automorphism fixes every vertex.
The injective resolution of its left p-simple begins with

    0→X→Ep→E(ef)⊕E(fe)→... ,

whose first two injective dimensions are 32 and 96. The right p-simple
has the corresponding terms pE and (ef)E⊕(fe)E. These terms also follow
from the explicit quiver, and Python QPA checks both sides, including
the embeddings, projectivity, injectivity and socle multiplicities.

Tensor the two injective resolutions over Q. This gives an injective
R-resolution of S beginning

    0→S→J_0→J_1→...,
    J_0=Ep⊗pE,
    J_1=(E(ef)⊕E(fe))⊗pE ⊕ Ep⊗((ef)E⊕(fe)E).

Consequently

    dim J_0=1024,    dim J_1=6144.                      (2)

All these injectives are projective because R is Frobenius. Write
S_1=J_0/S and use the induced injection S_1→J_1.

First take the available embedding V_0→K_4, and set V_1=K_4/V_0.
If B_i=im(K_(i+1)→K_i), then (1) gives

    0→S→V_1→B_3→0,    B_3⊂K_3.

Extend S→J_0 across S⊂V_1, using injectivity of J_0. Combining the
extension with V_1→B_3⊂K_3 gives an injection

    V_1→K_3⊕J_0.

Its cokernel V_2 fits into

    0→S_1→V_2→K_3/B_3→0.

Since H_3(K)=0, the last quotient identifies with B_2⊂K_2. Extend
S_1→J_1 across S_1⊂V_2 and combine it with V_2→B_2⊂K_2. This gives
an injection V_2→K_2⊕J_1; denote its cokernel by V_3.

These are three valid cosyzygy sequences over R. Their embeddings split
on each E-side because their sources are side-projective and E is
selfinjective. Thus every V_i remains side-projective. Their dimensions
are determined without constructing the large matrices:

| Module | Dimension calculation | Dimension |
|---|---|---:|
| V_0 | established fifth cokernel | 66864 |
| V_1 | 119616−66864 | 52752 |
| V_2 | 91392+1024−52752 | 39664 |
| V_3 | 63168+6144−39664 | 29648 |

In the stable R-category, V_3 represents I[-2]. No injective resolution
of the eighteen-dimensional H_2(K) is needed for these three steps.

## 3. Construct the connecting bimodule as an extension

Choose any finite projective-injective embedding V_3→P and set
Y=P/V_3. Then Y represents I[-1] and is side-projective. For H=2,4,
let U_H=E_(sigma_H), where sigma_H scales the single dual ideal by H.
The preceding weighted-trace proof supplies maps g_H:U_H→Y with
nonzero evaluated stable class. Normalize the two evaluations to agree.

Take the pullback of P→Y along (g_2,g_4):U_2⊕U_4→Y. Its middle
module F has two useful exact sequences:

    0→F→U_2⊕U_4⊕P→Y→0,
    0→V_3→F→U_2⊕U_4→0.                              (3)

The first gives the same stable triangle and branch maps used in the
counterexample proof. The second gives

    dim F=29648+200+200=30048.                         (4)

It also shows side projectivity, since both its end terms are
side-projective and it splits on each E-side. The dimension of P drops
out completely. Equivalently, choose the two corresponding classes in
Ext_R^1(U_H,V_3) and form their combined extension directly.

These are explicit finite construction rules. The earlier ordered rational
kernel, quotient and Solve conventions specify the extensions of maps in
Section 2; the earlier first-nonzero-evaluation rule specifies g_H. A
projective presentation of U_H gives an alternative finite matrix recipe
for its Ext^1 class and pushout. No unspecified generic scalar is required.

The inherited signed triangular construction now gives

    Lambda=[[E,0],[F,E]],    dim Lambda=30448,
    A_II=Lambda⋉D Lambda,   dim A_II=60896.               (5)

Its triangular Gorenstein-projective module has complete self-Ext only
in degrees −1 and 0. The symmetric transfer therefore still proves
Tachikawa II. This is an exact dimension for the representative in (3),
before removing any R-projective summands from F. It is not a claim that
such summands are absent.

## 4. The corner dimensions of F

This section supplies the module bound needed for Tachikawa I. Order the
core vertices as (ee,ef,fe,ff). Its symmetric Cartan matrix and the arrow
multiplicity matrix of the subalgebra B are

    G = [[32,16,16,8],       A_Q = [[2,1,1,0],
         [16,16, 8,8],               [1,1,0,1],
         [16, 8,16,8],               [1,0,1,1],
         [ 8, 8, 8,8]],              [0,1,1,0]].

By a corner-dimension matrix of an E-bimodule V we mean the matrix
with (i,j)-entry dim e_i V e_j. These matrices are additive on exact
sequences. The induced terms K_0 and K_1 have matrices G² and G A_Q G.
Let p_0=(0,0,0,1)^t and s_0=(0,1,1,0)^t. The matrices of J_0 and J_1
are respectively

    G p_0 p_0^t G,    G(s_0 p_0^t+p_0 s_0^t)G.

The alternating corner-dimension matrix of I is 2G. To see this without
identifying I with a module, the Cartan matrix of B is G/2 and is
nonsingular. Each right B-module e_i E has finite projective dimension
and the same dimension vector as 2e_i B. Injectivity of the Cartan map
therefore gives its projective Euler class 2[e_i B]. Derived tensoring
with E e_j shows that the (i,j) Euler dimension of I is 2G_ij.

From Section 2 and the truncated complex,

    [V_3]=[K_1]−[K_0]+[I]+[J_1]−[J_0].

Combining this with (3) gives the corner matrix of F:

    G_F=G L G+4G,
    L=A_Q−1+s_0 p_0^t+p_0 s_0^t−p_0 p_0^t,

where 1 denotes the identity matrix. Explicitly,

    G_F = [[4096,2624,2624,1696],
           [2624,1728,1696,1120],
           [2624,1696,1728,1120],
           [1696,1120,1120, 736]].                     (6)

Its entries sum to 30048. Since F is left-projective, the matrix of
multiplicities of E e_i in F e_j is G^(-1)G_F:

    P_F = [[68,40,40,24],
           [48,36,32,24],
           [48,32,36,24],
           [48,32,32,20]].                            (7)

The total multiplicities on either side are (172,140,140,132). Right
projectivity and symmetry of G_F show that F⊗_E X has dimension vector
equal to the last row of (7):

    dimvec(FX)=(48,32,32,20),    dim FX=132.             (8)

These are dimension deductions, not computed action matrices of F.

## 5. A 4,736-dimensional module before deleting projectives

Use the same nonzero stable map v:X→FX and socle inclusion j:X→Ep as
in the construction, and form the triangular module

    Z=(X,N,inclusion),
    N=(FX⊕Ep)/{(v(x),−j(x)):x∈X}.

The inclusion FX→N is injective and its cokernel is Q_X=Ep/jX. Thus

    dimvec Q_X=(8,8,8,7),
    dimvec N=(56,40,40,27),    dim N=163,    dim Z=164.   (9)

Write nu_Lambda Z=D Lambda⊗_Lambda Z. Ordinary finite-dimensional
tensor–Hom duality identifies it with D Hom_Lambda(Z,Lambda). Its lower
component is D Hom_E(Q_X,E)=nu_E Q_X, with the same dimension vector as
Q_X because the Nakayama permutation fixes vertices.

For the upper component, a map Z→(E,F,id) consists of a:X→E and b:N→F
such that b on FX equals F a. As F is E-injective, every a extends to
such a b. The kernel of this projection onto Hom_E(X,E) is Hom_E(Q_X,F).
For each primitive vertex e_i, applying Hom_E(-,F e_i) to
0→X→Ep→Q_X→0 gives

    dim Hom_E(Q_X,F e_i)=(G_F)_(p,i)−(P_F)_(p,i).

Here the last term counts the p-socle copies in F e_i; weak symmetry
identifies it with the projective multiplicity. Hom_E(X,E e_i) contributes
one only for i=p. Consequently the upper component of nu_Lambda Z has
dimension vector

    (1648,1088,1088,717).

Together with its lower component this gives dim nu_Lambda Z=4572. Hence
the raw induced module is

    M_raw=A_II⊗_Lambda Z,
    dim M_raw=dim Z+dim nu_Lambda Z=4736.                (10)

Remove the Lambda-projective summands of Z to obtain Z_0. The inherited
stable-endomorphism argument proves Z_0 indecomposable and proves that
M=A_II⊗_Lambda Z_0 is indecomposable with endomorphism residue field Q.
It is a summand of M_raw, so dim M≤4736. Nonprojectivity and selforthogonality
follow from the same all-degree proof as before.

## 6. An upper bound for the Tachikawa I endomorphism algebra

Every endomorphism of Z has a scalar action a on X. Subtracting the same
scalar multiple of the identity on N leaves a map N→N that vanishes on
FX. Thus

    End_Lambda(Z)≅Q⊕Hom_E(Q_X,N) as vector spaces.

Since Q_X is a quotient of Ep, Hom_E(Q_X,N) embeds in pN. Equation (9)
therefore gives

    dim End_Lambda(Z)≤1+27=28.                         (11)

A map Z→nu_Lambda Z consists of maps on the two E-components satisfying
one compatibility condition. Ignoring that condition gives an upper bound.
The upper map X→(nu_Lambda Z)_upper has dimension at most 717, its
target's p-component dimension. For the lower map, Section 2 gives an
embedding

    nu_E Q_X → nu_E(E(ef)⊕E(fe)) ≅ E(ef)⊕E(fe).

Weak symmetry and Frobenius duality imply
dim Hom_E(N,E e_i)=dim e_i N. Consequently the lower-map space has
dimension at most 40+40=80, and

    dim Hom_Lambda(Z,nu_Lambda Z)≤717+80=797.            (12)

Ordinary induction–restriction adjunction, using
Res M_raw=Z⊕nu_Lambda Z, now gives

    dim End_(A_II)(M_raw)
      =dim End_Lambda(Z)+dim Hom_Lambda(Z,nu_Lambda Z)
      ≤28+797=825.                                    (13)

Both dim M and dim End_(A_II)(M) are bounded by the corresponding raw
quantities because M is a direct summand of M_raw. Since A_II is symmetric,
dim Hom_(A_II)(M,A_II)=dim M. The endomorphism construction therefore gives

    dim A_I = dim A_II+2 dim M+dim End_(A_II)(M)
            ≤60896+2·4736+825
            =71193.                                  (14)

The inherited direct transfer proves that A_I is a Tachikawa I counterexample.
It is split basic with nine vertices because A_II has eight primitive
projectives and M is an additional nonprojective indecomposable with residue
field Q. Equation (14) is an upper bound, not an exact Hom computation.

## Canonical implications

The minimization problem now has concrete final-algebra bounds over Q:
dimension 60896 for a specified symmetric Tachikawa II construction and
at most 71193 for its nine-vertex Tachikawa I transfer. This improves the
previous situation where only the 200-dimensional core and dimensions of
heavily enlarged final representatives were known.

The evidence for claims 3–4 gains this construction, without changing their
field scope or evidence status. The finite injective calculation does not
certify any unrestricted Ext assertion. Further minimization can remove
R-projective summands of F, improve the representative V_3 or the extension
classes, or replace the core/transfer. None of those minima is determined
here. No manuscript or owner-directed audit has been undertaken.
