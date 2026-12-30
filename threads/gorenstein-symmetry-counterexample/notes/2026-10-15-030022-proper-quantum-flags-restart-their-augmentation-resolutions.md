# Proper quantum flags restart their augmentation resolutions

Date: 2026-10-15T03:00:22+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: proper flags over a seven-cycle quantum complete intersection, over
every field. The 27-dimensional family allows every four-dimensional source
N with soc(P_0²)⊂N⊂rad²(P_0²), including singular and indecomposable
choices. Both regular injective dimensions are infinite. No GSC
counterexample is constructed.

The source envelope is not retained, the retained projective support is not
Nakayama-stable, and the 27-dimensional algebras have unimodular Cartan matrix
and Loewy length four. Thus the preceding full-envelope, stable-support and
radical-cube filters do not close this family. The obstruction here is an
actual simple summand returning in a minimal syzygy.

## 1. The source and the actual flag

Fix a field k and q∈k×. Let S have vertices Z/7 and arrows
x_i,y_i:i→i+1, with relations

    x_i x_(i+1)=0,
    y_i y_(i+1)y_(i+2)=0,
    x_i y_(i+1)+q y_i x_(i+1)=0.                  (1)

Paths are multiplied from left to right. Write P_i=e_iS. The normal basis
of P_i consists of

    e_i, x_i, y_i, x_i y_(i+1), y_i y_(i+1),
    x_i y_(i+1)y_(i+2).                            (2)

In particular dim S=42 and rad⁴ S=0. The functional taking value one on
each degree-three basis path and zero on the other basis paths is Frobenius:
each normal monomial pairs with its complementary monomial, with a nonzero
power of q as coefficient. The right Nakayama functor takes

    Nak_S(P_i)≅P_(i-3).                            (3)

This also follows from the top and socle types in (2). In subsequent formulas,
x,y,xy,y² and xy² have the indices determined by their starting projective.

Set

    E=P_1⊕P_2⊕P_4⊕P_6.

For an s-by-s matrix C over k, define N_C⊂P_0^s as follows. If v is a column
in k^s, its degree-two generators and their right y-products are

    n(v)=xy·v+y²·Cv,        n(v)y=xy²·v.            (4)

Thus N_C has dimension 2s, with s-dimensional components at vertices 2
and 3; its right x-action from 2 to 3 is q^(-2)C and its right y-action
is the identity. This definition includes singular C. It contains the
whole socle of P_0^s, so its injective envelope is P_0^s.

Allow also r copies of rad²P_0:

    m=r+s>0,
    J=P_0^m,
    N=(rad²P_0)^r⊕N_C⊂J,
    T=E⊕J/N.                                      (5)

We also consider, with J=P_0², every source

    soc J⊂N⊂rad²J,          dim N=4.               (5a)

Such a source is specified by an arbitrary two-dimensional subspace of
the four-dimensional degree-two component of J, together with soc J.
The graph sources N_C with C∈M₂(k) form one coordinate chart of (5a).

The ordinary flag is

    B_flat=[[S,0],[N,k]],
    A=End_(B_flat)((E,0)⊕(J,k,i)),                  (6)

with ordinary composition multiplication. Its new idempotent is f and its
augmentation ε records the scalar on the new k-component. For an S-module Y
put

    H(Y)=Hom_S(T,Y),

with the actual right A-action by precomposition. Write Q_i=H(P_i)=a_iA
for i=1,2,4,6, write Q_f=fA, and let T_i be the right A-simple at a_i.
The letter T without a subscript retains the meaning in (5).

Here J∉add(E). The support {0,1,2,4,6} of E⊕J is not stable under (3).
Moreover End_S(P_0)=k. An endomorphism of J acting by one scalar on N
acts by that scalar on soc J, and hence is that scalar matrix on J.
Consequently fAf=k and (6) is basic with five simples.

We prove:

1. If r≥1, both regular injective dimensions of A are infinite, for
   every s and C.
2. Every source in (5a) gives both regular dimensions infinite.

## 2. Cartan data and the surviving numerical tests

In the order (1,2,4,6,f), the matrix of Hom dimensions from flag summands
to flag summands is

    H_flag =
       [1 0 0 2 2m]
       [2 1 0 1 2m]
       [1 2 1 0  0]
       [0 0 2 1  0]
       [0 0 m s  1].                               (7)

Its transpose is the right Cartan matrix of the ordinary algebra A.
The old blocks follow from (2). Maps from J/N to P_4 are arbitrary
socle maps, giving m dimensions. A map from the N_C part of J to P_6
has the form

    a x+b y,         b=q aC,                       (8)

where a,b are rows; it has s free coefficients. No nonzero degree-one
map from P_0/rad²P_0 to P_6 exists. Maps to P_1 and P_2 vanish by
their vertex degrees. This proves the last row and (7).

For (5a), a degree-one map J→P_6 pairs nondegenerately with the
degree-two component of J by composition into soc P_6. Killing the
two-dimensional subspace specifying N imposes two independent linear
conditions on four coefficients. Thus (7) applies with m=s=2 to
EVERY source in (5a), not just the graph chart.

Thus

    dim A=15+5m+s,
    det H_flag=2m(2s-m)-7.                         (9)

For (5a) the dimension is 27 and the determinant is 1. The projective
and injective Cartan row lattices are therefore both Z⁵. For r=1,s=2
the dimension is 32 and the determinant is -1, so the same conclusion
holds.

All radical maps in (6) have strictly positive source degree, since its
five diagonal corners are k. Hence rad⁴ A=0. In the 27-dimensional family,
take a nonzero map from the flag to P_6. In some source component it
is ax+by with (a,b)≠(0,0). If a≠0, compose with y_0 and y_1 through
P_1 and P_2; if a=0, compose instead with x_0 and y_1. The resulting
socle path has respectively nonzero coefficient a or -b/q. Each factor
is radical. Therefore

    rad³ A≠0,         rad⁴ A=0                     (10)

for every source in (5a). There is no augmentation loop because
fAf=k.

## 3. The first three augmentation syzygies

All syzygies below are minimal right A-syzygies. Put F=H(P_0). It has
dimension vector (2,2,0,0,0), independent of r,s,C. The augmentation
sequence is

    0→F^m→Q_f→k_ε→0.                              (11)

There are minimal projective presentations

    0→K→Q_1²→F→0,
    0→T_4²→Q_2²→K→0.                              (12)

The first source map P_1²→P_0 is (x_0,y_0). Its kernel has retained
components of dimensions two at 2 and two at 4, and none at the other
retained or new vertices. The second cover is induced by its degree-two
relations

    (x_1,0),        (y_1,q x_1).

These generate both retained components. For example multiplying the
first by y_2y_3 gives the first socle coordinate, and multiplying the
second by y_2y_3 gives q times the second. The remaining kernel is supported
only at 4 and has dimension two. This verifies the maps, minimality and
the actual module kernels in (12).

Consequently

    Ω_A²F≅T_4²,          Ω_A³k_ε≅T_4^(2m).         (13)

We will use the following source-kernel observation in the next step.
A minimal cover of H(Y) is induced by a map

    (Q,0)⊕(J,k,i)^t→(Y,0),       Q∈add(E).

If its S-component has kernel Z, the A-module kernel is H(Z).
Indeed the B_flat-kernel has source Z and new component k^t. A map
from (J,k,i) into that kernel with nonzero new scalar would give, on
composition into the cover, an endomorphism of a new summand whose
scalar on N is nonzero. Essentiality of N⊂J makes that endomorphism a
unit, contradicting minimality of the cover. Thus every such map has
zero new scalar and factors through J/N. This identifies the kernel
with H(Z), including its A-action. No Nakayama-stable-support hypothesis
is used in this observation.

Equations (11)--(13) use only soc J⊂N⊂rad²J and remain valid for
every source in (5a).

## 4. A radical-square source summand immediately restarts the resolution

The radical of Q_4 has components

    (0,0,0,2,m).

Every map out of its new component is zero: its new-component elements
are socle maps J→P_4, and precomposing with the positive-degree old maps
raises the source degree beyond three. The images into that new component
from vertex 6 lie only in its N_C coordinates, by (8). Its r coordinates
belonging to P_0/rad²P_0 receive no such images. They therefore split off
as augmentation simples:

    Ω_A T_4=rad Q_4 contains k_ε^r
    as a direct summand.                          (14)

If r≥1, (13)--(14) give

    Ω_A⁴k_ε contains k_ε^(2mr),
    dim Ext_A^(4n)(k_ε,k_ε)≥(2mr)^n   (n≥1).       (15)

This is an actual summand recurrence, not a deduction from a dimension
vector alone. It applies to arbitrary C, including singular matrices,
and proves both right and left augmentation projective dimensions infinite.
The left assertion follows by field duality of the self-Ext groups.
The argument for (14) also applies whenever N has a rad²P_0 direct
summand, with any remaining source between the socle and radical square
of its complementary envelope. In particular it covers
N=rad²P_0⊕soc P_0 in (5a), with m=2 and r=1.

## 5. The next source kernel for the 27-dimensional family

Through Section 7.4 let r=0,s=2, so J=P_0² and N=N_C. The first
cover of ΩT_4 is Q_6², induced by

    d:P_6²→rad P_4,       d=(x_4y_5,y_4y_5).

Its image is rad²P_4, and it is onto after applying H. At the new
component the second source map composed with (8) detects the socle,
so no new projective is needed. Let Y=ker d. Its nonzero source
components are

    dim Y_0=3,        dim Y_1=4,        dim Y_2=2,

and

    Ω_A²T_4≅H(Y),       dimvec H(Y)=(4,2,0,0,2).   (16)

The two new-component generators of H(Y) are indexed by rows a∈k².
Their source maps J→Y⊂P_6² have x- and y-coefficient matrices

    [ a        ] x + [ q aC     ] y.
    [-q³ aC    ]     [-q⁴ aC²   ]                 (17)

To verify this, a map J→P_6² killing N has y coefficient q times its
x coefficient multiplied by C. The condition that its composite with
d vanish says that the second x row is -q³ times the first row
multiplied by C. This gives (17) and its two-dimensional parameter space.
In particular

    dim Hom_A(H(Y),k_ε)=2.                         (18)

Old projectives cannot generate these new components: Q_1f=Q_2f=0,
and H(Y) has no component at 4 or 6.

We now prove that T_4 returns as a summand of either Ω³T_4 or Ω⁴T_4
for every C. Similarity C↦GCG^(-1) is induced by the automorphism G
of J in (4), so it gives an isomorphic flag.

## 6. Nonsingular nonscalar matrices

Write t=tr C and d_0=det C. Suppose d_0≠0 and C is not scalar.
By Cayley--Hamilton, the four source columns in the two maps (17)
are the combinations δ_ij g_0+C_ij g_1, where

    g_0=(x, d_0 q⁴y),
    g_1=(q y, -q³x-tq⁴y).                         (19)

The matrices I,C are linearly independent. A change of basis in the
source P_0⁴ therefore leaves the two active columns g_0,g_1 and two
zero columns.

The four vectors g_0x,g_0y,g_1x,g_1y form a basis of Y_1. Explicitly,
in the two target coordinates they are

    (0,-d_0q³xy),        (xy,d_0q⁴y²),
    (-xy,tq³xy),         (q y²,-q³xy-tq⁴y²).

Their independence uses only qd_0≠0. Also g_0y²=(xy²,0) and
g_1y²=(0,-q³xy²), so the source map is onto Y_2. Hence (17) gives
the whole minimal A-projective cover Q_f²→H(Y), without old summands.

The active source kernel Z_0=ker(P_0² --(g_0,g_1)→Y) is supported at
vertices 2 and 3, with dimension two at each. Its H-value is therefore
T_2²: only vertex 2 is retained, and it has no component at 0 to
receive a map from J/N. Including the two zero source columns gives

    Ω_A³T_4≅F²⊕T_2².                              (20)

Since rad Q_2=T_4², we obtain

    Ω_A⁴T_4 contains T_4⁴.                         (21)

This includes nonsplit quadratic matrices and invertible Jordan matrices;
there is no diagonalizability assumption or field extension.

## 7. Scalar and singular matrices

All remaining cases can be treated over k itself.

### 7.1 A nonzero scalar matrix

Let C=cI, c≠0. Set ℓ=x+cq y and v=(1,-cq³), choosing a constant
vector u independent of v in k². In (17), the two active columns
both equal vℓ. After a source basis change there are three zero
P_0 columns and one vℓ column. Its degree-one image is two-dimensional,
so the minimal cover additionally uses two old P_1 columns
u xy and u y².

The source map now separates along v and u. Its kernel contains
ker(P_0 --ℓ→P_6)=N_(c), the two-dimensional module generated by
xy+c y². Its H-value is T_2. The remaining summands do not affect
this splitting. Thus Ω³T_4 contains T_2, and Ω⁴T_4 contains T_4².

### 7.2 A rank-one matrix of nonzero trace

Such a matrix is similar over k to diag(c,0), c≠0. The two active
columns in (17) lie in independent constant target directions and
are respectively multiples of x+cq y and x. The latter needs one
old P_1 column y² to complete its degree-one image. The former
direction remains separate and again contributes the source kernel
N_(c). Consequently Ω³T_4 contains T_2 and Ω⁴T_4 contains T_4².

### 7.3 A rank-one nilpotent matrix

It is similar over k to [[0,1],[0,0]]. Formula (19), now with
t=d_0=0, leaves two active P_0 columns

    (x,0),        (q y,-q³x)

and two zero columns. Their degree-one images have dimension two.
Two old P_1 columns (0,xy),(0,y²) complete them to all of Y_1;
the images also span Y_2. Thus this is the minimal cover.

Let Z_1 be the kernel of the active map P_0²⊕P_1²→Y. Its
components at vertices 0,1,2,3,4 have dimensions

    (0,2,6,6,2).

Therefore W=H(Z_1) is supported on old vertices 1,2,4 with dimensions
(2,6,2), and Ω³T_4 has W as a direct summand.

Here is a useful elementary dimension argument WITH its module
splittings specified. For a module W supported on 1,2,4, any top
at 4 splits off as T_4: the outgoing actions from 4 are zero and
one can complement the incoming images in W_4. If W has no such
summand, its cover is Q_1²⊕Q_2^h for some h≥2. Its kernel is
supported on 2,4 with dimensions

    (h-2,2h).

There are two action maps from 2 to 4. Their total image has dimension
at most 2(h-2), so a complement of dimension at least four in the
4-component splits off as T_4⁴. Thus either Ω³T_4 contains T_4 or
Ω⁴T_4 contains T_4⁴.

### 7.4 The zero matrix

Now (17) leaves one active column (x,0) and three zero columns.
Three old P_1 columns (y²,0),(0,xy),(0,y²) complete the cover.
The active source kernel separates by target coordinates. It has
as a direct summand

    Z_2=ker(P_1² --(xy,y²)→P_6).

The H-value W=H(Z_2) is supported on 2,4 with dimensions (3,2).
If its 4-component has a top, that top splits off as T_4. Otherwise
Q_2³ is its cover and its kernel is T_4⁴. Thus again either Ω³T_4
contains T_4 or Ω⁴T_4 contains T_4⁴.

These cases exhaust M₂(k): a singular nonscalar matrix has either
nonzero trace or is rank-one nilpotent. The source kernels and all
splittings above are actual module constructions.

### 7.5 Sources outside the graph chart

Let U⊂k²⊕k² be the two-dimensional degree-two subspace defining (5a),
where the two projections are its xy and y² coefficients. If its
xy projection is invertible, it is the graph chart already proved.

If its y² projection is invertible, write its generators as

    y²·v+xy·Cv.                                    (21a)

For invertible C this is N_(C^(-1)) after a generator change. It remains
to consider singular C. The source maps into Y now have the form

    [ -q^(-4)aC² ] x + [ -q^(-3)aC ] y,
    [  q^(-1)aC  ]     [       a   ]

as follows by the same annihilation and kernel equations as (17).

For C=0 there is one active column (0,y), with three zero P_0 columns.
Its degree-one image has dimension two, and two old P_1 columns in
the other target direction complete the cover. Its source kernel contains
ker(y:P_0→P_6)=y²S, whose H-value is T_2. Thus the same restart follows.

For rank-one C of nonzero trace, diagonalize it to diag(c,0). The two
active source maps are independent constant target directions times
linear forms having nonzero y coefficient. Their degree-one images span
Y_1, their degree-two images span Y_2, and their source kernels are
supported at 2 and 3. Thus Ω³T_4 again contains T_2².

For nonzero nilpotent C, use its Jordan form. There are two active columns

    (0,y),          (-q^(-3)y,q^(-1)x)

and two zero columns. Multiplying the active columns by x,y gives four
independent vectors in Y_1, and their degree-two products span Y_2.
Their source kernel is supported at 2 and 3 with dimension two at each,
so Ω³T_4 again contains T_2².

Finally suppose neither projection of U is invertible. Both must have
rank one, and their kernels in U must be distinct, since the combined
inclusion U→k²⊕k² is injective. Thus U has a basis xy·v,y²·w with
v,w nonzero. If v,w are independent, a change of basis in J makes
N=(xyS)⊕(y²S). The two active columns into Y have independent target
directions and linear forms x,y. The x direction needs one old P_1
column y²; the y direction stays separate and contributes the source
kernel y²S. Its H-value T_2 again restarts the syzygy.

If v,w are dependent, N≅rad²P_0⊕soc P_0. This is already covered by
the direct augmentation recurrence in Section 4. These alternatives
exhaust (5a) over the original field.

## 8. Infinite self-Ext and both regular dimensions

Sections 6--7 give, for every graph source and each additional regular
case in Section 7.5, an integer b∈{3,4} such that Ω^bT_4
contains T_4 as a direct summand. Minimal syzygy is additive, so the
summand recurs at every multiple of b. Equations (13), (16) and (18)
therefore give

    Ext_A^(5+nb)(k_ε,k_ε)≠0    for every n≥0.       (22)

For nonsingular nonscalar C, (21) gives the sharper bound

    dim Ext_A^(5+4n)(k_ε,k_ε)≥8·4^n.              (23)

In particular both augmentation projective dimensions are infinite:
duality identifies its left and right self-Ext groups.

It remains to connect this to the regular modules. This step also applies
to the mixed sources of Section 4. By (3), Nak_S(P_2)≅P_6. Natural
Nakayama duality identifies the old right injective I_2 with
Hom_S(E⊕J,P_6). Restricting maps to N gives the actual sequence

    0→Q_6→I_2→k_ε^h→0,       h=dim_k N_2.         (24)

Surjectivity uses injectivity of P_6; the multiplicity is
dim Hom_S(P_2,N). It is 2r+s for (5) and two for (5a).
The quotient action is scalar because the flag acts by ε on N.

In both families under consideration this multiplicity is positive.
The infinite right augmentation pd makes I_2 have infinite right pd,
so id(_A A)=∞. Dualizing (24) gives

    0→{}_εk^h→D I_2→D Q_6→0.

Here D I_2 is left-projective and D Q_6 is left-injective. The infinite
left augmentation pd makes D Q_6 have infinite left pd. Hence

    id(_A A)=id(A_A)=∞.                            (25)

Neither conclusion is inferred from a bounded nontermination calculation.

## Canonical implications

The entire 27-dimensional family (5a) is excluded, including
parameter collisions, Jordan coupling, singular projections and sources
outside both graph charts. It has an unretained envelope, nonstable Nakayama support,
unimodular Cartan data and Loewy length four. The missing finite side
fails through the explicit recurring old simple T_4.

Adding any positive number of rad²P_0 source summands with this retention
also fails, by the even shorter augmentation recurrence (15). In
particular the 32-dimensional example with r=1,s=2 is excluded for
every matrix C, despite its unimodular Cartan matrix.

A continuation must change the retained support or the source placement
so that these actual kernel summands no longer return to T_4. Merely
changing the degree-two subspace, choosing a singular specialization, or
adding the displayed growing source component cannot do so. The general
proper-flag construction and the independent dg and counit routes remain
open.

Exploratory QPA 0.2.1 calculations over Q with q=2 guided the choice of
these source maps. The proofs above establish the unrestricted statements;
no computation is load-bearing and no data/ file is produced. Disposable
prefixes remain in .research-scratch/gorenstein-symmetry-counterexample/
2026-10-15-frobenius-unitizers/. The earlier four-cycle resolution jobs were
intentionally terminated; all seven-cycle probes used here finished.
