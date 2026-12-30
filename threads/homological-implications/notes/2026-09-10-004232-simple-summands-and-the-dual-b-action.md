# Simple summands and the dual b-action

Date: 2026-09-10T01:04:12+09:00
Agent: /root
Status: proved/agent
Provenance: The counterexample was constructed by /root/fresh_arc_route and independently audited by /root/fresh_gsc_route and /root. The repair was proved by /root; /root/fresh_arc_route audited it and supplied the simultaneous-cycle refinement.

## 1. Algebra, sides and the actual bounded-below complex

Over any field k, let A have basis 1,a,b,c,w0,w1 and products

    ac=ba=w0, bc=ca=w1,

with every other product of radical basis elements zero. Put J=rad A
and W=J^2=span(w0,w1). Thus Jb=0, bJ=W and J^3=0.

Let F be the free LEFT A-module of rank five with basis

    p1,p2,u1,u2,u3.

Define an A-linear map d:F->F by

    d(p1)=a u1+c u2,
    d(p2)=a u2+c u3,
    d(u_i)=b u_i, i=1,2,3.                           (1)

The coefficients are on the left of the target basis; left linearity
means d(x p1)=x a u1+x c u2. In particular every displayed scalar
module map is right multiplication by its indicated coefficient.
All coefficients have radical degree one, so d is minimal and pure
linear. Since ab=cb=b^2=0, equation (1) gives d^2=0.

Take C^n=F for n>=0, C^n=0 for n<0, and every differential d^n=d.
This is an actual bounded-below minimal left-free cochain complex,
with finite terms and period one in its positive tail. Giving the
generators of C^n degree -n makes all its differentials homogeneous
of degree zero for the positive grading on A.

## 2. Exact kernel, image and semisimple cohomology

In the chosen coordinates, d is

    (x1,x2,y1,y2,y3) |->
      (0,0,x1 a+y1 b,x1 c+x2 a+y2 b,x2 c+y3 b).      (2)

Its map on the top of F is injective: the two p-coordinates contribute
independent a/c vectors, and the three u-coordinates contribute
independent b vectors. Thus every cycle is in JF.

Write the first radical layers of x1,x2 as

    x1=alpha a+beta b+gamma c mod W,
    x2=delta a+epsilon b+zeta c mod W.

Their radical image in the three U-coordinates is

    ( beta w0+gamma w1,
      (alpha+epsilon)w0+(beta+zeta)w1,
      delta w0+epsilon w1 ).                         (3)

This is an isomorphism k^6->W^3 over every field: recover beta,gamma
from the first coordinate, delta,epsilon from the last, then alpha
and zeta from the middle. The radical parts of y_i contribute zero
because Jb=0. It follows that

    ker d = W p1 direct_sum W p2
              direct_sum J u1 direct_sum J u2 direct_sum J u3,
    dim ker d = 4+15=19,

    im d = span(a u1+c u2, a u2+c u3, b u1,b u2,b u3)
              direct_sum W^3_(u1,u2,u3),
    dim im d=5+6=11.                                (4)

Consequently every positive cohomology group has dimension eight.
In fact it is semisimple: J kills the W components of the kernel,
and sends each J u_i into the W^3 already contained in the image.
Thus

    H^n(C) = (A/J)^8 and J H^n(C)=0, n>=1.           (5)

In particular b H^n(C)=0 in every positive degree, yet C is nowhere
exact in that tail. The stronger J-annihilation in (5) is useful:
the counterexample does not exploit some other surviving radical action
on the initial cohomology.

With the displayed grading,

    Hilb H^n(C)=4z^(1-n)+4z^(2-n), n>=1.

## 3. The A-dual has a nonzero right b-action in every degree

Put C*=Hom_left-A(C,A), viewed as the corresponding RIGHT A-free
chain complex. A homomorphism F->A is specified by its values
(r1,r2,s1,s2,s3). Precomposition with d gives the actual dual map

    d*(r1,r2,s1,s2,s3)
       = (a s1+c s2, a s2+c s3, b s1,b s2,b s3).     (6)

This uses LEFT multiplication on the values, as required for a right
A-linear map. Its kernel is

    ker d* = A^2_(p1*,p2*) direct_sum (kb+W)^3_(u1*,u2*,u3*).

Indeed b s_i=0 precisely when s_i belongs to kb+W, and the first two
components then vanish automatically. Thus dim ker d*=12+9=21 and
dim im d*=30-21=9. Therefore

    dim H_n(C*)=12, n>=1.                            (7)

The two constant coordinate maps p1*,p2* are cycles. Their right-b
products p1* b,p2* b are not boundaries: in (6), every p-coordinate
of an image belongs to span(a,c,W), which has zero b coefficient.
These two classes are independent. Conversely every other cycle
coordinate lies in J and is killed by right multiplication by b,
as are the radical parts of the two p-coordinates. Hence

    dim(H_n(C*) b)=2, n>=1.                          (8)

This supplies explicit cycles and nonboundary products, not merely
a mismatch of Hilbert dimensions.

## 4. Relation to the pencil description and scope

As a left module over k[b]/b^2, A is free on 1,a,c. On the vector
space of free generators write P=span(p1,p2), U=span(u1,u2,u3).
The matrices of the coefficients in d=a A+b B+c C are

    A:P->U, (x,y)|->(x,y,0),
    C:P->U, (x,y)|->(0,x,y),
    A|U=C|U=0,
    B|P=0, B|U=identity.

Thus AB=CB=CA=AC=0, which satisfies the proposed chain equations.
The map on the radical layer is precisely the invertible Kronecker
block map (3). This explains why restricting to one coefficient zero
does not extend to the full two-pencil situation.

The example refutes BOTH proposed complex-level implications:

    eventual bH^n(C)=0 => eventual exactness of C,
    eventual bH^n(C)=0 => eventual H_n(C*)b=0.

It retains minimality, bounded-below support, finite constant ranks,
pure linear differentials, a compatible grading and actual period one,
over every field. No module over a replicated algebra C_m(A), no
adjacent DA gluing and no full ARC/Tachikawa witness is constructed.
The actual canonical coupling across adjacent blocks remains outside
this counterexample. No computation engine or temporary algebra
implementation is used; all kernels and witnesses are given above.

## The degreewise repair

Keep A,J,W from section 1, and write S=A/J. Let C now be any complex of finite free left A-modules with radical differentials. Fix n with bH^n(C)=0, write Z^n=ker d_n and B^n=im d_(n-1), and let C*=Hom_left-A(C,A). Its degree-n cycles are maps phi:C^n->A with phi d_(n-1)=0. For this algebra, ann(left multiplication by b)=kb direct_sum W=soc(_A A), WJ=0 and dim W=2.

## 5. One surjective dual cycle forces two simple summands

Suppose a cycle phi:C^n->A is surjective. Since A is projective, choose
a left A-linear splitting sigma:A->C^n. Minimality puts d_n(C^n) in
J C^(n+1), so WJ=0 implies sigma(W) is contained in Z^n. Its classes
in H^n(C) are independent: a boundary is annihilated by phi, whereas
phi sigma is the identity.

For every z in Z^n, the hypothesis bH^n(C)=0 gives bz in B^n.
Since phi annihilates B^n,

    b phi(z)=phi(bz)=0.

Thus phi(Z^n) lies in kb direct_sum W, the left socle of A. The induced
map H^n(C)->soc(_A A), followed by the A-linear projection to W,
is a retraction of the embedded sigma(W). Consequently S^2 is an
actual direct summand of H^n(C).

If H^n(C) has no S^2 direct summand, every dual cycle therefore has
proper image, which is contained in J because A is local. Since Jb=0,
every such cycle is killed by right multiplication by b. In particular

    H_n(C*)b=0.                                      (1)

Absence of ANY simple direct summand is a sufficient stronger hypothesis.
The conclusion concerns the cycles themselves before passing to homology.

## 6. The quantitative form

Reduce each dual cycle modulo J on its target. These reductions form
a k-subspace of Hom_k(C^n/J C^n,k). Let its dimension be s. Choose
cycles phi_1,...,phi_s whose reductions are linearly independent.
Their combined map

    Phi:C^n -> A^s

is onto modulo J and hence onto by Nakayama's lemma. It splits because
A^s is projective. The preceding argument applies coordinatewise:
Phi annihilates B^n, sends Z^n into soc(_A A)^s, and retracts a copy
of W^s contained in Z^n. Therefore

    S^(2s) is a direct summand of H^n(C).             (2)

Let mu_S(H^n(C)) denote the multiplicity of S as an actual direct
summand in its Krull--Schmidt decomposition. Then 2s<=mu_S(H^n(C)).
Right multiplication by b on a cycle depends precisely on its target
reduction modulo J, since Jb=0 and b!=0. Its image on the cycle space
therefore has dimension s; passing to homology can only decrease
that dimension. Hence

    2 dim_k(H_n(C*)b) <= 2s <= mu_S(H^n(C)).          (3)

All arguments are degreewise. Thus eventual b-annihilation and eventual
absence of S^2 summands give eventual right-b-annihilation in the dual.
No periodicity, bounded rank, finite coefficient field or purity of
the linear differential is required. Quadratic radical terms are
allowed throughout.

## 7. Exact scope relative to the counterexample

The rank-five period-one complex above has H^n(C)=S^8 and
dim(H_n(C*)b)=2 for every n>=1. It therefore does not satisfy the
new no-simple-summand hypothesis, and it obeys (3). The repair is
consistent with the explicit failure of unconditional transfer.

To use (1) on an actual replicated resolution, the adjacent homology
must be shown to have the indicated absence of simple summands.
That property is not inferred merely from b-annihilation or from
minimality of the complex. No general lifting through all corners,
or full ARC/Tachikawa conclusion, is asserted here.

## Canonical implications

The complex-level counterexample and the repaired transfer are independent results. The all-eventual b-annihilation hypothesis alone fails even for a periodic linear complex. The [all-replicate proof](2026-09-10-010412-all-finite-replicates-and-the-symmetric-twelve-dimensional-host.md) uses the actual adjacent gluing to close the selected host by a stronger argument. No computational evidence is needed for this symbolic note.
