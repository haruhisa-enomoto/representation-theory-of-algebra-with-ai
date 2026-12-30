# An ARC algebra of dimension 28,476 by a factor-swap corner

Date: 2026-10-09T12:30:53+09:00
Agent: /root
Status: proved/agent; specified finite inputs verified by Python QPA; not independently audited or owner-checked

## Result and scope

The owner asked to concentrate on making the ARC counterexample smaller.
Over Q, the existing construction admits a split basic algebra L with eight
simple modules and

    dim L=28476,
    dim Z'=110,
    Ext_L^n(Z',Z'⊕L)=0 for every n>0,

where Z' is nonprojective and Gorenstein-projective. An indecomposable
nonprojective summand has dimension at most 110 and endomorphism residue
field Q. The symmetric trivial extension L⋉DL consequently gives an
eight-vertex Tachikawa II algebra of dimension 56952.

This reduces the previous ARC dimension 30448 by 1972, approximately
6.48 percent, and its displayed module dimension 164 by 54. It is not a
minimum theorem. Full action matrices and a minimal arrow/relation count
for L are not computed. The proof uses the earlier all-degree construction;
the new finite certificate checks the small core's involution, corner
traces, a failed smaller seed corner, and the stated dimension arithmetic.
It does not verify unrestricted Ext vanishings by a finite computation.

All modules in the proof are finite left modules, D is Q-linear duality,
and paths use traversal order. The finite obstruction calculation uses
QPA's right-module interface.

## 1. Preserve an ARC witness through the right corner

Let A be a finite-dimensional algebra, e an idempotent, and P a projective
resolution of an A-module M whose terms belong to add(Ae). Then eP is
a projective resolution of eM over eAe. Termwise evaluation gives

    Hom_(eAe)(eP,eM)=Hom_A(P,M),
    Hom_(eAe)(eP,eAe)=Hom_A(P,Ae).

Consequently all positive self and regular Ext vanishings for M descend
to eM. Projectivity is reflected in this situation. The first two terms
of P show that the counit

    Ae⊗_(eAe)eM → M

is an isomorphism, by right exactness and its isomorphism on add(Ae).
Thus projectivity of eM would imply projectivity of M.

The same statements hold for a totally acyclic complex P whose terms
belong to add(Ae). Exactness is preserved by e(-), and the second Hom
identity proves total acyclicity of eP. The first identity preserves the
complete self-Ext groups in every integer degree. This elementary lemma
requires support of the whole resolution, not just support of M.

## 2. Make the original construction equivariant

Use the [bounded rational construction](2026-10-09-095909-bounded-tachikawa-algebras.md):

    B=C⊗C,  E=B⋉(DB)_theta,  theta=beta⊗beta,
    Lambda=[[E,0],[F,E]],
    dim E=200,  dim F=30048,  dim Lambda=30448.

Here beta(x)=−x, beta(u)=u, beta(t)=−t on the ten-dimensional seed,
and X is the ff-simple. Let s interchange the two C factors of B,
and act contragrediently on DB. It commutes with theta and is an
involutive automorphism of E. It preserves the Frobenius functional
(b,phi)↦phi(1), and X has the trivial equivariant structure.

All finite choices in the construction can be made s-equivariant.
The tensor product of the two seed bimodule resolutions has the usual
Koszul interchange action. Its first cokernel and the three controlled
cosyzygies inherit actions. Extensions of maps to the injective modules
J_0 and J_1 can be averaged; this preserves the prescribed restrictions
and the injectivity of the paired maps used in that construction.

The two scaling twists U_2 and U_4 commute with s. Write
I=E⊗_B^L E and let Y represent I[−1]. The nonzero evaluation space

    stableHom_E(X,YX)=Q

has trivial s-action. Indeed multiplication I→E identifies it with
stableHom_E(X,X[−1]), whose generator is the fixed socle character.
Thus averaging each previously existing lift U_H→Y preserves its
nonzero evaluation. Normalize them to the same invariant generator.
Taking the equivariant pullback yields the same dimension-30048
extension F. The triangular algebra Lambda inherits an involution.

The connecting class v:X→FX is invariant: its projection is (1,−1).
Average an ordinary representative. The socle embedding X→Ep, p=ff,
is also invariant, so the original module

    Z=(X,(FX⊕Ep)/{(v(x),−j(x)):x∈X},inclusion)

becomes equivariant. Its dimension remains 164. Averaging a lifted chain
map gives an equivariant version of the original totally acyclic cone
resolution. These choices can be specified by the earlier rational Solve
conventions, adding equivariance equations before selecting lifts.

Put G={1,s} and A_sk=Lambda⋊G. Regard Z as an A_sk-module. Because
2 is invertible, taking invariants is exact; equivariant projective
resolutions compute Ext over A_sk. In particular

    Ext_(A_sk)^n(Z,Z)=Ext_Lambda^n(Z,Z)^G=0,
    Ext_(A_sk)^n(Z,A_sk)=0                         (n>0).

The second equality uses Res A_sk≅Lambda². Nonprojectivity follows by
restriction, since an A_sk-projective restricts to a Lambda-projective.
The equivariant totally acyclic resolution also remains totally acyclic
over A_sk: projectivity can be checked after restriction by averaging
lifts, and Hom into A_sk is the corresponding induced regular Hom complex.

## 3. The ff-minus projectives never occur

Write E_sk=E⋊G. Its five simple types are

    ee+, ee−, m, ff+, ff−,

where m denotes the orbit {ef,fe}. The inherited calculation is

    Ext_E^*(X,X)=Q[tau],   degree(tau)=5.

The interchange fixes tau. One way to see its sign is to use the
coefficient triangle X[4]→E⊗_B^L X→X→X[5]. The top regular-Ext class
over B is the tensor product of the two degree-two seed classes, so its
interchange sign is (−1)^(2·2)=+1. The trace pairing is invariant, and
the degree-minus-one socle map is fixed. Stable duality therefore makes
the interchange act trivially on every nonzero complete self-Ext group
of X, in degrees 5m and −5m−1.

It follows that the complete Ext groups over E_sk from X=ff+ to ff−
are all zero. In a minimal complete projective resolution, Hom into a
simple has zero differentials. Hence the ff− projective occurs nowhere
in that resolution, including its negative tail.

The triangular cone has terms

    D_0(P_j)⊕D_1(P_(j−1)),

with D_0(U)=(U,FU,id), D_1(U)=(0,U), and P the equivariant complete
resolution of X. Therefore the ff− projective is absent in both diagonal
copies of A_sk. Every other projective type has a representative in

    h=h_0+h_1,
    h_r=e_(r,ee)+e_(r,ef)+e_(r,ff)(1+s)/2.        (1)

The idempotent e_(r,ee) retains both signs. The ef idempotent represents
the unique simple type of its two-element orbit. Thus h selects eight
primitive projective types, each once. Define

    L=h A_sk h,       Z'=hZ.                     (2)

The lemma in Section 1 proves the stated ARC and GPC assertions. The
algebra is split basic with eight vertices. Equations (1)–(2), together
with the equivariant finite matrix choices above, give a finite indexed
construction over Q.

## 4. Exact dimension from four character values

Order the original core vertices as ee,ef,fe,ff. The existing corner
dimension matrices for E and F are

    D_E=[[32,16,16,8],[16,16,8,8],[16,8,16,8],[8,8,8,8]],
    D_F=[[4096,2624,2624,1696],[2624,1728,1696,1120],
         [2624,1696,1728,1120],[1696,1120,1120,736]].

For fixed vertices ee,ff, the matrix of interchange traces on E-corners is

    T=[[8,4],[4,4]].                             (3)

For B the trace of the flip on (aCb)⊗(aCb) is dim aCb; duality contributes
the same trace, giving (3). Python QPA checks it directly from the
200-dimensional presentation, as well as the automorphism identities.

The controlled-cosyzygy construction gives the equivariant Euler identity

    [F]=[K_1]−[K_0]+[I]+[J_1]−[J_0]+[U_2]+[U_4]. (4)

On the four fixed corners, K_1 has trace zero: the arrows from the two
tensor factors are interchanged in pairs. K_0 has trace matrix T².
Likewise J_1 has trace zero, and J_0=Ep⊗pE has trace matrix
T_(*,ff) T_(ff,*).

The Euler trace of I is 2T. Explicitly, its decomposition has terms
B, two dual copies, and DB⊗_B^L DB with the stated twists. The last is
the tensor square of the corresponding dual-seed derived tensor. The
supertrace of interchange on a tensor square is the Euler dimension of
one factor. The seed's dual tensor has Euler corner dimensions equal to
those of C, by its finite dual resolution and nonsingular symmetric
Cartan matrix. Thus the four contributions give 4·dim aCb=2T_ab.
This also follows from its Tor groups in degrees zero and two, with
the latter supported at f on both sides. Twisting by beta fixes the
vertices and does not change these Euler dimensions.

Consequently the four traces of F are

    T_F=−T²−T_(*,ff)T_(ff,*)+4T
       =[[-64,−48],[−48,−32]].                  (5)

For a fixed source and target, taking sign idempotents epsilon,delta
selects dimension (d+epsilon·delta·t)/2 from a corner of dimension d
and interchange trace t. Orbit corners follow by ordinary matrix-block
selection. In the new order ee+,ee−,m,ff+, this gives

    D_newE=[[20,12,16,6],[12,20,16,2],
            [16,16,24,8],[6,2,8,6]],

    D_newF=[[2016,2080,2624,824],[2080,2016,2624,872],
            [2624,2624,3424,1120],[824,872,1120,352]].

The entries sum to 190 and 28096, respectively. The two diagonal
corners of L each have dimension 190, whence

    dim L=2·190+28096=28476.                     (6)

This is an exact dimension for the equivariant construction, not an
estimate obtained by dividing by the group order. The asymmetric choice
of fixed and orbit idempotents is essential.

## 5. The module becomes 110-dimensional

Originally FX has dimension vector (48,32,32,20). To recover its two
fixed-vertex characters, use right projectivity of the original F.
The trace matrix of its projective multiplicity spaces is

    T_F T^(-1)=[[-4,−8],[−4,−4]].

Tensoring with X selects the ff column, so the interchange traces on
(FX)_ee and (FX)_ff are −8 and −4. The lower component N of Z has
dimension vector (56,40,40,27). Its exact sequence with FX, Ep and X
therefore gives traces −4 and −1 at ee and ff. Applying h leaves

    dimvec(hN)=(26,30,40,13),
    dim hN=109,    dim Z'=1+109=110.             (7)

The complete stable endomorphism ring of Z' is Q: the identity spans
the original ring, is invariant, and survives the corner comparison.
Removing projective summands therefore gives the stated indecomposable
nonprojective witness with residue field Q and dimension at most 110.

## 6. Symmetric consequence and limits of the reduction

The original complete self-Ext was supported in degrees −1 and zero.
Taking invariants and the corner preserves vanishing in every other
degree. In particular the vanishings in degrees −n−1, n>0, survive.
The [existing symmetric transfer](2026-10-09-081633-symmetric-tachikawa-over-infinite-order-fields.md),
Section 5, therefore applies to L and a projective-free witness. It uses
total acyclicity, not finite injective dimension of L. Thus

    L⋉DL,    dimension 56952,

is symmetric and supplies a Tachikawa II witness with eight vertices.
No new bound for the dimension of its induced module or its Tachikawa I
endomorphism algebra is promoted here.

The original side projectivity of F need not survive the corner. Indeed
D_newE^(-1)D_newF has nonintegral entries. Thus the new connecting
module cannot be projective on that side. This explains why directly
reapplying the previous triangular side-projectivity proof would be
invalid; Section 1 supplies the preservation argument. The earlier
1-Iwanaga–Gorenstein consequences remain attached to the original Lambda.
No new minimum arrow or relation count is inferred from the smaller
vector-space dimension.

A simpler deletion was checked and fails. The ordinary corner of C⊗C
on ef,fe,ff has dimension 44. Its right ff-simple's first four minimal
projective terms have types

    [ff], [ef,fe], [ef,ef,fe,fe],
    [ef,ef,ef,fe,fe,fe,ff].

Thus its degree-three self-Ext is Q. This finite obstruction is included
in the same certificate; the factor-swap construction avoids assuming
that arbitrary smaller corners preserve the seed's self-orthogonality.

## Canonical implications

The current rational ARC/GPC construction improves from dimension 30448
to 28476, retaining eight vertices and reducing the displayed witness to
dimension 110. The resulting symmetric Tachikawa II algebra improves to
dimension 56952. These are proved/agent consequences of the inherited
all-degree input, not independently audited or owner-checked. The old
Tachikawa I bound remains available, and no separate conjecture campaign
or manuscript edit was undertaken.

The [finite certificate manifest](../../../results/auslander-reiten-counterexample/arc-factor-swap-reduction.md)
records the exact Python QPA scope. The new local output is
`data/auslander-reiten-counterexample/arc-factor-swap-reduction.json`.
No GAP computation was used.
