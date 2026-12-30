# Adding the four actual disks to the partial cube mirrors

Date: 2026-10-10T04:47:00+09:00
Agent: /root/cotilting_construction
Status: proved/agent ordinary construction and homological quotient, not
independently audited or owner-checked. No regular-side conclusion is
inferred from the quotient alone. No new QPA computation is used.
Field: Q.

## 1. The changed objects and the two ordinary kernel algebras

Use the [projective cube model](2026-10-10-043800-projective-cube-mirrors-and-surviving-complete-seeds.md) and [complete seed formulas](2026-10-10-043531-partial-cube-mirrors-and-rectangular-complete-seeds.md).
Continue with Gamma=A25 tensor C, C=k(1->2->3)^tensor4, and the
ordinary staircase M=J(M_T). Let D_i(A), i=0,1,2,3, be the four actual
encoded disks. Their auxiliary modules are

    d_i=S3^tensor i tensor P1 tensor I2^tensor(3-i),
    S3=(0,0,1), P1=(1,1,1), I2=(1,1,0).

Put D=direct_sum_i A tensor d_i. Its four summand dimensions are
600,300,150,75; hence dim D=1125. The ordinary old block H0=M direct_sum D
has dimension10051, and

    E0=End_Gamma(H0)^op has dimension12758 and finite global dimension.

The fully faithful staircase embedding transports these statements
from the completed ordinary225 construction, including its actual
homological disk quotient E0->C0, where C0=End_Db(A)(T)^op has dimension1383.

For any subset S of the80 words, consider the genuinely enlarged module

    H_S^d=M direct_sum D direct_sum (A tensor direct_sum_(w in S) w).

Let L_S=D direct_sum (A tensor sum_S w) denote its full ordinary kernel
part. This adds actual objects and factorization maps; it does not replace
the chain endomorphism algebra9752 by its quotient1383 in a matrix formula.

The auxiliary ordinary Hom relations among the d_i are

    Hom(d_i,d_j)=k if j=i or j=i-1, and zero otherwise.

The only ordinary cross maps with the word modules are

    Hom(w,d_0)=k if w1 is not U,
    Hom(d_3,w)=k if w is U-free and w4=P,          (1)

and all remaining Hom(w,d_i), Hom(d_i,w) vanish. To obtain(1), apply the
same initial-U head and last-P tail complexes as in the projective
family note, this time to the two-term identity disk. A truncation of
the disk has nonzero cohomology only when it cuts the disk at its
single intervening differential. In ordinary degree zero these are
exactly the first and last disks displayed in(1).

The ordinary auxiliary end algebra of sum_i d_i direct_sum sum_S w
is directed: place d3,d2 before the word block and d1,d0 afterwards.
Its dimension is

    7+h(S)+n_in(S)+n_out(S),

with the notation of the projective-family note. Its tensor product
with End_A(A) therefore has finite global dimension. For the complete
word set this auxiliary dimension is612, and dim End_Gamma(L_full)=15300.

This is an ordinary end-algebra assertion, not selforthogonality of L_S
in Gamma. Its higher Ext is retained.

## 2. The first disk gives a stratifying ideal

Let R=End_Gamma(H_S^d) with ordinary composition, and let e select D0(A).
The corner eRe is End_A(A), up to the fixed convention, and has finite
global dimension. For every summand Y of H_S^d, the evaluation

    D0(A) tensor_(eRe) Hom(D0(A),Y) -> Y          (2)

is injective. For Y=M, this is the disk whose two terms are T^-4,
mapped into the first two staircase terms by(Id,d^-4). It is injective
because H^-4(T)=0. For Y=D0(A) it is the identity, and for the remaining
disks and the word modules its source is zero by(1).

Moreover Hom(D0(A),H_S^d) is projective as a right eRe-module: its only
nontrivial coefficient besides the regular module is T^-4, which is
A-projective. Therefore the multiplication map

    Re tensor_(eRe) eR -> ReR                    (3)

is an isomorphism. Injectivity follows componentwise from the monic
evaluation(2); projectivity permits replacing the tensor by the
corresponding Hom into a direct sum of D0(A)-summands. All higher Tor
over eRe vanish for the same projectivity reason. Thus ReR is a
stratifying ideal, with the actual multiplication map, and

    R -> R/ReR

is a homological epimorphism.

All incoming maps from the word block to M factor through D0(A).
Indeed, equation(5) in the projective-family note identifies them with
maps P3->T^-4; extend each through the actual first disk. The maps
from words to the other old disks vanish. Consequently, after quotienting
by ReR, there are no maps from the word block to the remaining old block.
The opposite cross maps need not vanish. The quotient is therefore a
triangular algebra with diagonal blocks

    End(A tensor sum_S w),       R0/R0 e R0,

where R0=End(H0).

The same stratifying-ideal proof applies inside R0. Since R0 has finite
global dimension, its homological quotient R0/R0 e R0 does too: Ext
between quotient modules agrees with Ext over R0. The word diagonal
has finite global dimension. Hence R/ReR has finite global dimension.
Together with eRe and the stratifying ideal this proves that R, and
therefore E_S^d=R^op, has finite global dimension.

For completeness, this last elementary gluing step does not require a
new smoothness assertion. The quotient has finite projective dimension
over R, using(3) and the finite global dimension of eRe. Quotient-supported
simples consequently have finite R-projective dimension. For a simple
seen by e, the map Re tensor_(eRe) eS->S is surjective with quotient-
supported kernel; its source has finite projective dimension. This
handles the remaining simples.

## 3. The whole kernel has a homological quotient onto the block

There is an actual ordinary quotient

    E_S^d -> C0=End_Db(A)(T)^op.                  (4)

It removes every disk and every word vertex and sends an actual chain
map of T to its homotopy class. The extra word factorizations introduce
no new quotient relation: maps through words factor through the first
or last old disk, and their two-step M-to-word-to-M compositions are
already zero by the disjoint first-two/last-two staircase supports.

The quotient(4) is homological. First remove D0 by(3). In the resulting
triangular algebra, remove the word block; this is the standard
homological projection onto R0/R0 e R0. Finally remove the remaining
old disks. That last quotient is homological because both R0->C0 and
R0->R0/R0 e R0 are homological: derived restriction along the latter is
fully faithful, and hence computes the same Ext for C0-modules.
Composing these restrictions proves the claim for(4).

The perfect kernel of(4) is thick of the actual disk and word projectives.
This follows from the successive idempotent deletions just used, not
from their number of K0 classes. Its ordinary corner is End(L_S)^op,
the finite-global-dimension algebra in section1.

This gives a concrete three-term categorical diagram: the ordinary
block C0 is the quotient of E_S^d by its complete ordinary kernel; the
module functor induced by H_S^d sends that kernel into ker(b), and its
quotient is the original tilting embedding T into Db(A). It does not
make the entire module functor fully faithful. Higher Ext between its
kernel summands and the staircase still supplies part of the mirror
return.

## 4. Exact ordinary input, size, and complete seed interface

Use generator order M_E,M_F,M_Z, then D_i(P_j), then P_j tensor w.
Let R_i and C_A be as in the projective-family note. In source-row
ordinary Hom coordinates, the new blocks are

    E_(D_i,D_j)=C_A if j=i or j=i-1, and0 otherwise,
    E_(D_i,M)=C_A R_i,
    E_(M,D_i)=R_(i+1)^t C_A,
    E_(K_w,D0)=C_A if w1 is not U, and0 otherwise,
    E_(D3,K_w)=C_A if w is U-free and w4=P, and0 otherwise. (5)

All other disk-word blocks vanish. Retain the previous MM, KK, MK, KM
blocks. For a disk module use the ordinary class column

    [d_i] tensor C_A[:,j].                        (6)

Consequently, with d,h,n_in,n_out as before,

    dim H_S^d=10051+25d,
    dim E_S^d=12758+25h+68n_in+28n_out,
    dim R_S^d=97660+50d+25h+68n_in+28n_out,
    number of simples of R_S^d=258+3|S|.          (7)

For the full80-word set these become

    dim H=42051, dim E=30186, dim R=179088,
    number of simples=498.                       (8)

The ordinary mirror is R_S^d=End_(T(Gamma))(T(Gamma) direct_sum D H_S^d).
Its actual return and every regular seed are the rectangular formulas
of the preceding family notes, now with all15+3|S| generator columns.
In particular the full example has255 bottom seed generators. Nothing
in the homological quotient(4) permits suppressing the12 disk seed
columns or replacing E by C0 in those formulas.

The precise next decision is extinction of W=a S_B^2(Bf) under Q and
of Z=J^R S_B^-1(Bf) under Q^R. A homological ordinary quotient onto C0
does not by itself prove either test finite. The old radical-square-zero
line had Q^2=0 because its scalar Serre return vanished; this cube has
b S_Gamma b^R=S_A[4], so that old argument is not automatically available.

## 5. The injective-coefficient comparison

The same disk attachment with DA tensor sum_S w also has finite-global-
dimension end algebra and the homological quotient(4). Here every map
from the word block to H0 vanishes componentwise by Hom_A(DA,A)=0, so
one can remove that block immediately and then use the old disk quotient.

Its only new ordinary disk-to-word block is D3(A)->I_j tensor w for
U-free w with w4=P. Its source-row matrix is C_A^t, since
Hom_A(P_i,I_j) has dimension C_A[j,i]. The full ordinary end dimension
is27032, the mirror dimension175934, and the module dimension and simple
count agree with(8). These formulas specify a second full changed-loop
comparison; they assert neither nilpotence nor finite regular dimension.

## 6. The precise module-realization defect retained by the quotient

The homological quotient in section3 is an assertion inside Perf(E_S^d).
It does not identify that category, or even its ordinary kernel corner,
with the category of the displayed Gamma-modules. This distinction has
an explicit one-dimensional witness when S is the full word set.

Let P1^A be the first A-projective and take

    X=P1^A tensor (U tensor I tensor I tensor I),
    Y=P1^A tensor d1
      =P1^A tensor (S3 tensor P1 tensor I2 tensor I2).

Both X and Y are summands of the ordinary kernel L_full. The one-factor
resolution 0->S3->I->U->0 gives RHom_H(U,S3)=k[-1]. The other three
auxiliary pairs I->P1,I->I2,I->I2 have scalar Hom and no higher Ext,
and End_A(P1^A)=k. Kunneth therefore gives the exact result

    RHom_Gamma(X,Y)=k[-1].                        (11)

In contrast, the corresponding E_full^d-modules are projective, so their
positive Ext over E_full^d vanish. The module functor

    H_full^d tensor_(E_full^d)^L - : Perf(E_full^d)->Db(Gamma)

is consequently not fully faithful even on the kernel of its homological
quotient onto C0. The same calculation produces degree2 and degree3
witnesses by taking words(U,U,I,I),(U,U,U,I) and targets d2,d3.

Equivalently, the actual map

    E_full^d -> RHom_Gamma(H_full^d,H_full^d)

has a nonzero higher-cohomology cone. Its dual, with the shift dictated
by the evaluation triangle, is the correction

    U=cone(D H_full^d tensor_Gamma^L H_full^d -> D E_full^d)

in the complete forward seed

    S_Gamma H_full^d -> W -> H_full^d tensor_(E_full^d)^L U ->.

The ordinary quotient onto C0 retains no assertion making this correction
zero or killing its future return powers. Equation(11) explains the
missing compatibility without suppressing it. Nonzero U alone is not
an infinite-side proof; the full regular seeds still require their
actual orbit test.

The parent's subsequent exact modular calculation reports permanent
survivors for both tests in the179088-dimensional full projective example,
with rank(Q)=9 and rank(Q^2)=6 modulo101. The [modular certificate and verifier](../../../results/gorenstein-symmetry-counterexample/disk-direct-cube-mirrors.md)
supply that two-infinite-side conclusion. The construction
and homological quotient above do not depend on that calculation.
No further subset search or ordinary attachment is made in this note.

## 7. The complete injective comparison also retains both seeds

The subsequent parent calculation uses all255 bottom projective columns
for the injective-coefficient example as well. Its return factors through
a12-dimensional space modulo101; the first complete seed on each side
has a nonzero stable probe. The projective case has factor dimension9.
The linked manifest proves why these modular certificates imply
permanent rational nonvanishing. Thus the full175934-dimensional
injective comparison also has both regular injective dimensions infinite.
The arithmetic does not change the construction or quotient statements
for arbitrary subsets in sections1–5.
