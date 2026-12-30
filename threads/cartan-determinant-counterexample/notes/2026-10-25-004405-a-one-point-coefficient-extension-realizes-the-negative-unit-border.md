# A one-point coefficient extension realizes the negative-unit border data

Date: 2026-10-25T00:44:05+09:00
Agent: /root/field_reductions
Recorded by: /root
Constructing attribution: `/root/field_reductions`, from
the parent's regular-family determinant construction.
Status: `proved/agent`; not independently audited or owner-checked.
The general transformation holds over any field for the stated split
input. The concrete engineering chain may be taken over Q. No module
or parameter census is used.

The parent derived the proposed regular-family factor and selected
the augmentation simple in the actual 69-dimensional full-row algebra.
`/root/geometric_orientation` supplies that algebra and the exact simple
resolution, socle vanishing and corner maps. This note proves the general
one-point transformation, its preserved invariants, and the resulting
balanced determinant. The parent's two-generator encoding and the
final endomorphism-algebra resolution are separate constructing tasks.

## 1. The exact regular-family factor

Let T be a finite-dimensional split coefficient algebra with a
one-dimensional augmentation simple D at the basic label f. Retain
one representative P_i of each indecomposable projective right T-module
as coefficient modules. Let H be their source-Hom Cartan matrix and
b their multiplicities in the regular right module T. The balanced
source is the one in the actual Schur formula, and Z is its inflated
two-vertex Tor carrier. Put

    c_i=dim(P_i tensor_T D_left),
    t_i=dim Hom_T(P_i,T),
    a=dim Hom_T(D,T).

Here D_left is the left augmentation module. Since the augmentation
is one-dimensional, c=e_f and c^tr b=1. Projectivity gives k=0 in
the general Schur formula, and t=H b. Suppose H is unimodular and put

    q=c^tr H^(-1)c.

The exact augmented Schur block from `2026-10-25-004405-adjoining-the-tensor-carrier-has-an-exact-cartan-border.md` is

    A_plus=[ H+t c^tr    c-t ]
           [ a c^tr      1-a ].                             (1)

Since c^tr b=1,

    H+t c^tr=H(1+b c^tr),
    det(H+t c^tr)=2 det H,
    c^tr(H+t c^tr)^(-1)=one_half*c^tr H^(-1).                (2)

Computing the final Schur scalar gives

    det A_plus=det H * [2-a(1+q)].                           (3)

These are integer Cartan identities computed in Q; the use of one_half
does not restrict the characteristic of the module construction.
The old three-projective block has determinant -1, so the actual
balanced output has

    det C(End_B(R+sum_i E_(P_i)+Z))
       =-det C(T)*[2-a(1+q)].                               (4)

For finite-global-dimension T, the diagonal inverse-Cartan entry q
is the Euler characteristic of Ext_T^*(D,D). Therefore the target
conditions

    det C(T)=1,     a=1,     q=0                            (5)

give determinant -1. Equation (4) includes actual basicization:
the coefficient list consists of the indecomposable projectives,
the operator kernel is nilpotent, and the inflated Z is a distinct
split indecomposable. Finite global dimension of the output is not
a consequence of (5).

## 2. A one-point transformation of the augmentation simple

Let Lambda be a connected split-basic finite-dimensional algebra of
finite global dimension. Let D be a one-dimensional right simple,
so its representation defines an augmentation Lambda -> k. Assume

    Hom_Lambda(D,Lambda)=0,
    sum_n (-1)^n dim Ext_Lambda^n(D,D)=0.                    (6)

Form the actual lower-triangular algebra

    T0=[ Lambda  0 ]
       [ D       k ].                                      (7)

The lower-left entry is the given right Lambda-module D, with its
usual scalar left action. Matrix multiplication defines the algebra;
no realization of prescribed Tor data is being assumed. Extend the
augmentation through the old Lambda block. The new vertex is not
the augmentation vertex.

Every old right projective is unchanged. The new right projective
P_* has the exact radical sequence

    0 -> D -> P_* -> S_* ->0.                               (8)

Thus T0 is connected and split basic, dim T0=dim Lambda+2, and its
Cartan matrix is a one-point triangular extension with diagonal1.
In particular

    det C(T0)=det C(Lambda).

Old minimal projective resolutions remain projective and minimal,
so for old modules X,Y,

    Ext_T0^n(X,Y)=Ext_Lambda^n(X,Y).                          (9)

The kernel in (8) is nonzero and lies in the radical of P_*, hence
pd_T0(S_*)=1+pd_Lambda D. Therefore

    gldim T0=max(gldim Lambda,1+pd_Lambda D).                (10)

The unique new socle contribution is equally explicit. A map from
the old D to P_* has zero new-vertex component and an arbitrary
Lambda-map D -> D on the old component. It gives

    Hom_T0(D,T0)
      =Hom_Lambda(D,Lambda) + End_Lambda(D)=k.               (11)

By (9), the augmentation self-Euler characteristic is unchanged.
Thus (6) produces a=1 and q=0 in (5), while preserving the Cartan
determinant and providing a finite global-dimension bound by (10).

## 3. The supplied 69-dimensional input

The concrete Lambda is the split-basic full-row completion of the
triangular coefficient source, with generator

    P0+P1+P2+J_e+Z+Q_f.

The actual construction and minimal simple resolutions are recorded
by `/root/geometric_orientation` in
`2026-10-25-001427-full-row-completion-gives-an-augmentation-defect-and-an-actual-finite-resolution.md`,
Sections2,3,6. The exact augmentation-simple and one-point input is
separately frozen in
[`2026-10-25-004405-an-actual-augmentation-simple-gives-the-required-finite-dimensional-coefficient-input.md`](2026-10-25-004405-an-actual-augmentation-simple-gives-the-required-finite-dimensional-coefficient-input.md),
SHA256 `fd192c694379e76ea10ddf1ebbd83c188eb77fc440dbbf6d7f4a4f6bf5bafb95`.
These constructing inputs give

    dim Lambda=69, number of simples=6,
    det C(Lambda)=1, gldim Lambda=4.

Take D to be the simple at Q_f. The supplied minimal resolution
has projective dimension4 and its self-Ext groups are k in degrees
0 and3 and zero elsewhere. The actual radical cover at Q_f is
induced by the ordinary surjection P0+Z -> Q_f. A map D into a
projective would correspond to a map Q_f into the associated source
module killing that surjection, and hence must be zero. This is the
source-specific constructing proof of Hom_Lambda(D,Lambda)=0;
it is not inferred from the Euler characteristic.

Applying (7)--(11) therefore gives an actual connected coefficient
algebra T0 with

    dim T0=71, number of simples=7, gldim T0=5,
    det C(T0)=1,
    Hom_T0(D,T0)=k,
    Ext_T0^n(D,D)=k for n=0,3, and zero otherwise.           (12)

In particular (5) is realized by actual modules and an actual algebra.
The new socle occurrence lies only in P_*; none of the old
projectives acquires one.

## 4. Morita enlargement with controlled augmentation and socle count

The two-generator source constructor additionally needs an explicit
presentation T=k<x,y> with x,y in its augmentation ideal, and choices
u,v satisfying xu=xv=0. The parent owns that encoding. The following
precise invariance permits enlargement for it without losing (12).

Let P_i be the indecomposable right T0-projectives, with f the old
augmentation label and * the new label. Choose positive integers m_i
with

    m_f=m_*=1,

put P=sum_i P_i^(m_i), and T=End_T0(P). Morita equivalence takes
D to D'=Hom_T0(P,D). Its dimension is m_f=1, so it remains an
augmentation simple. It preserves all self-Ext groups, global
dimension and the basic Cartan determinant.

The regular T-module is the sum of the transformed P_i with
multiplicities m_i. Since the only original projective receiving D
is P_*, with a one-dimensional Hom space, we have

    dim Hom_T(D',T)=m_*=1.                                  (13)

Thus arbitrary growth at the other projective labels preserves
a=1, q=0 and det C(T)=1. In particular the encoding is permitted
to separate parallel arrows or supply independent terminal maps;
it must retain the two stated multiplicities.

Once the separately constructed encoding supplies x,y,u,v, the
ordinary source, balanced regular coefficient family, and Z carrier
give an actual negative-unit algebra by (4). They have three old
projective labels, seven coefficient-projective labels, and the
inflated Z label: eleven basic simples. Its finite-global-dimension
obligation is the new relative-resolution problem, not (10).

This chain supplies finite-global-dimension coefficient data with
the correct orientation and an exact invariant-preserving encoding
boundary. It is not a completed CDC counterexample.

## Canonical implications

This supplies the stated stage or boundary in the encoded balanced
construction. The eleven-simple outputs have determinant minus one. The original
nilpotent-action version is now excluded by a new-vertex loop; the
idempotent-action repair has open global dimension. Finite global dimension of a coefficient
input is not finite global dimension of that output. Symbolic arguments
remain proved/agent, unaudited and not owner-checked.

Source provenance: frozen scratch SHA256 `5f76082fd9c4a1894a629d4b9b2f7be21e0e96a7f08c3b2b3cd650e33a7c7156` before date, link, and
record normalization.
