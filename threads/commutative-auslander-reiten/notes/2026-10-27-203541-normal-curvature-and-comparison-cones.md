# Normal curvature, an aperiodic resolution and its residual comparison maps

Date: 2026-10-27T20:35:41+09:00
Agent: /root/dg_realization; normal-curvature family proposed by /root.
The normal-curvature algebra and resonance were proposed by `/root`.
Status of the new arguments: `proved/agent`, not independently audited
or owner-checked. No native computation was used.

The new construction preserves a genuinely nonrepeating syzygy parameter
orbit. Its symmetric abelianization is a type-two commutative ring whose
minimal Cohen ideal has Burch index zero. The corrected free resolution
has precisely k^2 as its positive base-change homology in every degree.
There are explicit comparisons that cancel either of these two classes.
Combining the simplest two comparisons cancels both, but the entire
square is already exact over the source and yields the zero derived
object. More generally, a single comparison cone between arbitrary
finite sums of the constructed inputs can have bounded base change
only when that cone is perfect over the source. This is the precise
scope of the comparison theorem. A separate [complete-cover argument](2026-10-27-203541-codimension-one-fibers-and-cleaving-covers.md)
proves ARC for every final ring in this construction; an ARC realization
must therefore also change the target ring.

## 1. A PBW normal-curvature algebra

Fix k=Q, or any characteristic-zero field, a scalar lambda of infinite
multiplicative order, and integers n>m>=2. Put L=lambda^m and

    A=k<x,y,z>/
      (x^2,y^2,z^n,
       zx-lambda xz, zy-lambda^(-1)yz,
       xy+lambda^(-m)yx-z^m).                       (1)

Thus the quantum parameter q in xy-qyx=z^m is q=-lambda^(-m).
Equivalently yx=L(z^m-xy). The ordered monomials

    x^epsilon y^delta z^j,
    epsilon,delta in {0,1}, 0<=j<n,                  (2)

form a basis, so dim A=4n. Use the rewrites putting x before y before z.
The two nontrivial square overlaps vanish:

    (yx)x=L z^m x-L xyx=0,
    y(yx)=L y z^m-L yxy=0,

because xyx=L xz^m, yxy=yz^m, and z^m x=L xz^m.
For the zyx overlap, z commutes with xy, so both orders of reduction
give L(z^(m+1)-xyz). The overlaps with z^n give zero on both sides;
the remaining square overlaps are immediate. This proves the basis
assertion by confluent rewriting. Adding a scalar rho before z^m in
the last relation gives the same basis over k[rho]; thus normal
curvature also has a flat scalar deformation through zero curvature.

The algebra is local. Its right socle is k*xy z^(n-1): annihilation by
z first forces the top z-layer of (2), and multiplication by x and y
then kills all its coefficients except that of xy z^(n-1). The same
calculation works on the left. The coefficient functional of that
monomial is Frobenius: every nonzero one-sided ideal contains the
corresponding one-dimensional socle, so its associative pairing has
zero kernel. Consequently A is Frobenius.

Write Ahat=A semidirect DA. This symmetric algebra has dimension 8n
and is free of rank two on either A-side. It provides the ordinary
intermediate for the symmetric-extension step below.

## 2. Explicit complete matrices with an infinite parameter orbit

Choose c in k^times and 1<=r<m, put s=m-r, and for every integer i set

    c_i=c lambda^(m(i-1)),
    d_i=c_i lambda^(s-r),
    ell_a=y-a x,
    D_i(r,c)=[ ell_(c_i)       z^r                 ]
             [ c_(i+1) z^s   -lambda^r ell_(d_i)  ].          (3)

Free left modules are written as rows, with maps given by right
multiplication. Thus D_i:P_i->P_(i-1), and consecutive composition
is right multiplication by D_(i+1)D_i.

The identities

    ell_a ell_b=-b L z^m+(bL-a)xy,
    z^j ell_a=lambda^(-j) ell_(a lambda^(2j)) z^j             (4)

prove D_(i+1)D_i=0 for every integer i. For example the upper-left
entry is -c_(i+1)z^m+c_(i+1)z^(r+s)=0. In the upper-right entry use
c_(i+1)=d_i lambda^(2r); in the lower-left use
d_(i+1)=c_i lambda^(2s). The lower-right entry cancels because
lambda^(2r)d_(i+1)=c_(i+2).

The doubly infinite complex (3) is exact. Filter A by the two-sided
ideals (z^j). On each associated graded layer the off-diagonal entries
vanish, since r,s>=1. The remaining two maps are linear maps on

    E=A/(z)=k<x,y>/(x^2,y^2,yx+Lxy).

Right multiplication by any ell_a, a!=0, has rank two on E, and
successive parameters have ratio L, giving exact consecutive diagonal
maps. Normal commutation with z^j merely rescales these maps and their
parameters, and does not change this rank or recurrence. The filtration
has finite length n, so leading-term lifting proves exactness of (3)
in every degree. Frobenius duality makes the complex totally acyclic.

Induce (3) to Ahat, and denote its degree-zero cokernel by W(r,c).
This is a complete minimal Ahat-free resolution with rank two in every
degree. The module has length 8n, half the length of Ahat^2. It has
no free summand, since even one such summand would already have that
entire length, whereas its top has dimension two.

These modules have aperiodic syzygies. Reduction modulo (DA,z) gives

    W(r,c)/(DA,z)W(r,c)
       = E/E ell_c direct_sum E/E ell_(c lambda^(s-r)).       (5)

The two-dimensional cyclic E-modules E/E ell_a are indecomposable,
and are isomorphic exactly when their nonzero parameters a agree:
on their one-dimensional top-to-radical maps, the ratio of the y and
x actions is a. Their multiset of parameters therefore determines the
direct sum in (5). If two syzygies were isomorphic, the finite multiset
{c_i,d_i} would equal {c_j,d_j}. Infinite order of lambda makes a
nonzero exponent translation of this two-element multiset impossible.
Thus no two syzygies repeat, including after symmetric induction.

This aperiodicity does not assert source self-orthogonality. A direct
parameter deformation showing nonrigidity is given in Section 7.

## 3. The symmetric abelianization

Put kappa=L/(1+L), which is defined and nonzero. Infinite order of
lambda gives lambda!=1 and 1+L!=0. Therefore commutative abelianization
of A forces xz=yz=0 and gives

    B=A^ab
     =k[x,y,z]/(x^2,y^2,xz,yz,xy-kappa z^m).          (6)

The relation z^(m+1)=0 follows from (6). Thus n>m no longer affects
this quotient. Its basis is 1,z,...,z^m,x,y, its length is m+3,
and its socle is k z^m. It is a stretched Gorenstein ring.

We next compute the dual summand surviving abelianization of Ahat.
Use the already established formula

    (A semidirect DA)^ab = (A/J) semidirect D W,
    W=Z(A) intersect ann_left J intersect ann_right J,

where J is the commutator ideal. In the present case

    W=span{xy z^j : n-m<=j<n},                       (7)

and x,y act by zero on W while z acts as the length-m Jordan block.
Here is a direct computation, including the normal rather than central
curvature terms. Commuting with z first forces the x and y coefficients
of a central element into the top z-layer. Commuting with y and x
then kills those two coefficients, since the resulting scalar factors
include lambda^(n+m-1)+1, which is nonzero. A central element thus has
the form a(z)+d(z)xy. Its coefficient equations are

    a_j=0 for 1<=j<m,
    d_(j-m)=(lambda^(-j)-1)a_j for m<=j<n,

with d_j for j>=n-m unrestricted. If it also annihilates xz and yz,
then all a_j vanish except possibly a_(n-1). Multiplication by the
remaining commutator (1+L)xy-Lz^m forces

    (L+lambda^(-(n-1)))a_(n-1)=0.

This scalar is nonzero. Hence a=0 and only the d_j with j>=n-m
survive, proving (7). Centrality means annihilation on one side
already implies annihilation on both sides.

Since D W is again K_m=k[z]/z^m as a B-module, the final ring is

    R=B semidirect K_m
     =k[x,y,z,t]/
       (x^2,y^2,xz,yz,t^2,tx,ty,xy-kappa z^m).       (8)

Its additional relations z^(m+1)=tz^m=0 are consequences of those
displayed. A basis is

    1,z,...,z^m,x,y,t,tz,...,tz^(m-1).

Thus dim R=2m+3, its embedding dimension is four, and its socle is
span(z^m,tz^(m-1)), of dimension two. Its radical layers are
(1,4,2,...,2), with m-1 copies of 2. The ring does not depend on n.

The minimal Cohen ideal I in k[[x,y,z,t]] has Burch index zero. Indeed
(I:q)/I is spanned by the two displayed socle lifts, and each generator
of q times either lift lies in qI. For example, if F=xy-kappa z^m,

    z^(m+1)=kappa^(-1)(y(xz)-zF),
    tz^m=kappa^(-1)(y(xt)-tF),
    xz^m=kappa^(-1)(y x^2-xF).

The analogous formulas treat yz^m. The products of tz^(m-1) with
x,y,t are z^(m-1) times xt,yt,t^2, and m>=2 makes those coefficients
belong to q. Therefore q(I:q)=qI. The Burch witness that excluded the
previous central-curvature truncations does not extend to this ring.

The ring R is non-Gorenstein. Thus the Gorenstein hypotheses in the
stretched/almost-stretched and Gorenstein connected-sum ARC theorems
cannot be omitted to apply them here. A targeted primary-source check
found Anjan Gupta's Theorem II in *A criterion for modules over
Gorenstein local rings to have rational Poincare series*, Pacific J.
Math. 305 (2020), which explicitly assumes Artinian Gorenstein:
https://msp.org/pjm/2020/305-1/pjm-v305-n1-p06-s.pdf.
That theorem applies to B, not to R on the evidence checked here.
For m=2 the radical-cube-zero theorem covers R directly. For every m,
the [independent-factor cover](2026-10-27-203541-codimension-one-fibers-and-cleaving-covers.md) proves ARC for R without a
Gorenstein or Burch hypothesis.

More precisely, the parent agent identifies the following socle gluing:

    R = ( k[x,y]/(x^2,y^2)
          fiber_product_k
          k[z,t]/(z^(m+1),t^2,tz^m) ) / (xy-kappa z^m).       (8a)

The second factor has type two, with socle z^m,tz^(m-1); it is not
Gorenstein. The presentation and the length 2m+3 verify (8a) directly.
A further targeted search for non-Gorenstein connected-sum results
found no theorem with checked hypotheses covering this case. The
primary paper of Vraciu, *Totally reflexive modules over connected
sums with m^3=0*, arXiv:1905.02032, has a radical-cube-zero hypothesis
in its stated scope; the present m>=3 case has nonzero third radical
power. This source check is deliberately not a claim that no applicable
theorem exists.

## 4. The corrected base change leaves exactly two simple modules

Base change the complete matrices (3) along Ahat -> R. On the ideal
tK_m they reduce to

    [0               z^r]
    [c_(i+1) z^s     0  ],

which is exact because r+s=m. It remains to compute on B in (6).
The image of D_i over B is spanned by its two rows and by

    (z^(s+1),0),...,(z^m,0),
    (0,z^(r+1)),...,(0,z^m).

The two rows are independent modulo the other displayed vectors,
because each has a nonzero x,y component in a different coordinate.
Thus rank D_i=m+2 on B^2, whose dimension is 2m+6. Its homology has
dimension two in every degree. Explicit cycle representatives are

    h_(1,i)=(x,-kappa c_(i+1)^(-1) z^r),
    h_(2,i)=(lambda^r kappa z^s,x).                  (9)

They are cycles by (6). Modulo boundaries, they are independent and
span: the two rows of D_(i+1) eliminate the y coefficient in each
coordinate, and the higher z powers are the other displayed boundaries.
Each generator x,y,z kills their homology classes. For example z times
h_(1,i) has only a z^(r+1) term, and y times it has only a z^m term;
both are boundaries. The exact tK_m complex then gives

    Tor_i^Ahat(R,W(r,c))=k^2 for every i>=1.           (10)

The same representatives (9) work over R, and t also kills their
classes: its products lie in the exact ideal complex. All ranks and
cycle assertions follow from these formulas in every degree, not
from finite testing.

## 5. Explicit comparisons cancel either residual direction

The resolution indices include P_0, so a comparison consists of
matrices F_i for i>=0 satisfying

    D_i(r,c) F_(i-1) = F_i D_i(r',c').                (11)

For nonnegative integers u,v with r'=r+v-u between 1 and m-1, set

    c'=c lambda^(-2u),
    F_i=lambda^(ui) diag(z^u,lambda^u z^v).          (12)

Formula (4) verifies (11) directly. In particular:

* Increasing r by v>0, with c unchanged, uses F_i=diag(1,z^v).
  On (10) this preserves the h_1 class and kills h_2.
* Decreasing r by u>0, and replacing c by c lambda^(-2u), uses
  F_i=lambda^(ui)diag(z^u,lambda^u). It kills h_1 and sends h_2 to
  lambda^(u(i+1)) times the target h_2 class.

These are genuine source comparison maps. Thus the two residual Tor
classes are individually accessible; the failure below does not come
from an absence of nonzero maps on them.

For 2<=r<=m-2, take u=v=1. There is a commuting square of resolutions
with vertices

    (r,c), (r+1,c), (r-1,c lambda^(-2)), (r,c lambda^(-2)),

and edge matrices F_+=diag(1,z) and
F_-=lambda^i diag(z,lambda). Its horizontal three-term complex is

    0 -> P(r,c)
      --(F_+,F_-)--> P(r+1,c) direct_sum P(r-1,c lambda^(-2))
      --(F_-,-F_+)--> P(r,c lambda^(-2)) -> 0.        (13)

It cancels both residual Tor classes in every positive degree.
However, (13) is already split exact on each degree's source free
modules. On the first coordinate it is the two-element Koszul complex
on 1 and lambda^i z; on the second it is the same complex on z and
lambda^(i+1). Each pair contains a unit. Hence the totalization is
acyclic even before abelianization. Equivalently, passage to ordinary
cokernels gives an actual short exact sequence of source modules.
The completed square therefore supplies no nonzero ordinary output
with improved self-Ext.

## 6. Every single comparison cone in this class has a perfectness barrier

The preceding failure has a size-independent version. Let U and V be
arbitrary finite direct sums of modules W(r,c) for the fixed Ahat and
R, with any admissible r,c, and optionally projective summands. For
every ordinary Ahat-map f:U->V and every i>=1, a projective comparison
matrix F_i acts on the homology (10) by precisely its residue matrix
modulo rad Ahat. Consequently there are isomorphisms, natural on this
additive category,

    Tor_i^Ahat(R,U) = Tor_i^Ahat(k,U),   i>=1,         (14)

where both sides are viewed as k-vector spaces and R acts on the left
side through its residue field. Equation (14) is not the map induced
by R->k, and is not asserted as an isomorphism of derived functors
on arbitrary complexes.

To prove naturality, use (9) as the two bases on each summand.
Their x coefficients are respectively (1,0) and (0,1), and their
remaining coefficients are powers of z. Multiplication by a radical
entry of F_i cannot create a linear x or y coefficient in R. A
constant entry acts on those x coordinates by that same scalar.
There are no y coordinates in these representatives. The target
boundary rows eliminate y and all higher z terms, so the resulting
homology matrix is exactly F_i modulo the radical. This also covers
entries from the dual ideal of Ahat, whose quotient images have zero
constant term. Minimality of the source resolutions identifies the
same residue matrix with the map on Tor_i^Ahat(k,-).

Suppose the derived R-base change of Cone(f) has bounded homology.
The long exact sequence and (14) imply that the high maps induced by
f on Tor_i^Ahat(k,-) are isomorphisms as well. Hence Cone(f) has
bounded k-Tor. A bounded finite-module complex over a finite local
algebra with bounded residue-field Tor is perfect, by its minimal
projective resolution. Therefore

    R tensor_Ahat^L Cone(f) is perfect over R.        (15)

In particular, if that derived image is an ordinary module, it is
free: a finite module of finite projective dimension over a commutative
Artinian local ring is free. Thus no single comparison cone between
any finite number of the current inputs can both cancel the high Tor
and produce a nonperfect ordinary module. This includes all block
sizes in this additive class. It does not identify higher coherence
operations on iterated cones with their residue-field analogues.

## 7. Source and ordinary truncation are both nonrigid

The c-parameter varies in k^times while the rings Ahat and R stay fixed.
The source modules W(r,c) form a flat family: the finite z-filtration
proof gives constant free bases over k[c,c^(-1)] at each associated
graded layer. The ordinary truncations

    X(r,c)=R tensor_Ahat W(r,c)=coker D_1 over R

also form a flat family. The image on B has the independent basis
described in Section 4, and on tK_m has rank m with an explicit
monomial basis; these statements hold over k[c,c^(-1)] as well.
Thus dim X(r,c)=2m+4 and its top has dimension two.

The tangent varying c is nonzero in first self-Ext for both families.
Reduce a hypothetical splitting of this tangent extension modulo
(DA,z) for the source, or modulo (z,t) for the ordinary output. The
reduced family is flat and consists of the two cyclic two-layer
modules with parameters c and c lambda^(s-r). On their common
two-dimensional top and radical, the x-action is the identity and
the y-action is diag(c,c lambda^(s-r)). A first-order change of
bases preserving x changes the latter matrix by a commutator, whose
trace is zero. Varying c has trace derivative
1+lambda^(s-r), which is nonzero in characteristic zero and with
lambda of infinite order. Hence the reduced tangent cannot split.
Neither can the original tangent extension. Therefore

    Ext_Ahat^1(W(r,c),W(r,c)) != 0,
    Ext_R^1(X(r,c),X(r,c)) != 0.                     (16)

For the reduced source algebra E, its noncommutative products act by
zero on these two-layer modules, so this trace argument has exactly
the same interpretation as for the commutative radical-square-zero
quotient. No regular-target Ext vanishing for X is claimed.

## 8. What has changed, and the remaining interface

Normal curvature removes the earlier forced periodicity: the explicit
complete source resolution has a nonconstant infinite syzygy orbit,
and both quantum and curvature coefficients enter its matrices. Its
commutative target is neither Gorenstein nor Burch in the displayed
minimal Cohen presentation. The [complete-cover proof](2026-10-27-203541-codimension-one-fibers-and-cleaving-covers.md) excludes the target for every m
and every field, despite its non-Gorenstein and non-Burch presentation.

The obstruction is now more specific than an uncontrolled infinite
Tor tail. It is the two simple modules (10), whose comparison action
is explicitly (14). The elementary nonzero comparisons (12) cancel
either one; completing their square gives a source-exact sequence;
and a single cone that removes the full tail is necessarily perfect.
A comparison argument beyond the single-cone theorem would require
higher coherence data not represented by (14). Such a theorem is not
claimed here. For the ARC campaign the target ring must change as well,
since the separate complete-cover argument excludes all its modules.

The original large witness has not been transported. In particular,
aperiodicity of this controlled source input is not a substitute for
self-orthogonality: (16) explicitly refutes rigidity for both the
source and its ordinary commutative truncation. This note records
an exact multistage construction and a discriminating transfer
boundary, not a resolution of commutative ARC.


## Canonical implications

Normal curvature preserves an aperiodic complete resolution and permits
explicit analysis of its two simple residual Tor classes. The comparison
identity gives a size-independent obstruction for a single cone. The
constructed source and ordinary truncation are nonrigid, and the whole
commutative target family satisfies ARC by the linked complete cover.
These are reusable transfer formulas, not an ARC witness.
