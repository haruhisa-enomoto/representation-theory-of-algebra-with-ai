# A Koszul bridge to the preprojective algebra and a finite boundary-module test

Date: 2026-10-10T00:34:59+09:00
Agent: /root/cotilting_construction; assembled by /root
Status: `proved/agent` for the conditional implications below; the required
Koszul and finite-resolution certificates are not asserted to exist.
Not independently audited or owner-checked. This conditional argument does not extend the completed m=3 certificate.

## 1. The38-dimensional algebra and its two gradings

Let A be the fixed ordinary25-dimensional Liu–Shen algebra over Q, with
three vertices, four arrows1→2, five arrows2→3 and seven independent
quadratic relations1→3. The standard path grading makes A Koszul:
the simple projective resolutions have generators in degrees0,1,2,
because every relation is quadratic and there are no paths of length3.
Write Gamma=A! and H=Triv_3(Gamma). Then Gamma has graded dimensions
(3,9,7), and H has total-degree dimensions(3,16,16,3).

Since d=2 is even, the multiplication in this graded3-trivial extension
is the ordinary untwisted trivial-extension multiplication. Its Frobenius
form is evaluation on the identity and is symmetric. Give H the additional
cut grading

    cut(Gamma)=0,   cut(DGamma)=1.

The Frobenius functional has bidegree(total3,cut1). The total-degree1
generators, provided H is generated in that degree, are Gamma_1 and
D(Gamma_2), with cut degrees0 and1 respectively. These gradings must not
be conflated: the Gorenstein parameter needed below is1 in the cut grading,
not3 in the total grading.

Quadraticity alone would not establish Koszulity. No Koszul certificate
for H is supplied here. The conditional theorem below and its finite
certificate requirements are independent of bounded resolution probes.

## 2. A Koszul certificate for H would prove2-representation infinitude

Assume H is Koszul in the total grading and put D=H!. Its bimodule
Koszul resolution has length3, with terms

    D⊗_(Q³) D(H_i) ⊗_(Q³)D,  i=0,1,2,3.

The graded symmetric Frobenius pairing of H identifies the dual of term i
with term3−i, with total shift3 and cut shift1. The standard alternating
sign adjustment for the reversed Koszul differential gives a self-duality
of the resolution. There is no Nakayama twist: H is symmetric, and the
Koszul sign twist is trivial in odd Calabi–Yau dimension3. Consequently

    RHom_(D^e)(D,D^e) ≃ D[−3](1)

in the cut-graded derived category. The same length3 resolution proves
homological smoothness. Thus D is a cut-graded bimodule3-Calabi–Yau
algebra of Gorenstein parameter1.

The cut-zero algebra is A directly: in degree-zero cut, quadratic duality
uses only Gamma and recovers Gamma!=A. The new seven arrows have cut1
and are the returning arrows dual to the original relation space.
Every path with n returning arrows contains at most2n+2 old arrows,
because the old cut-zero algebra has no paths of length3. Therefore
each cut component is finite dimensional. The cut grading is nonnegative,
and Q is perfect.

The preprojective correspondence of Herschend–Iyama–Oppermann now applies:
D_0=A is2-representation infinite and D is its3-preprojective algebra
Pi_3(A), with this cut grading. No separate assertion that a canonical map
Pi_3(A)!→H is surjective is needed for this direct implication. One may
alternatively use Grant–Iyama's canonical-map theorem after verifying its
socle hypothesis, but quadraticity alone is insufficient for either route.

Source scope and locators: Grant–Iyama, *Higher preprojective algebras,
Koszul algebras, and superpotentials*, arXiv:1902.07878v3, local source
`references/items/arxiv/1902.07878v3/source/arxiv-source.tex`, lines
1531–1540 for the graded trivial extension and1561–1570 for the canonical
map theorem. Herschend–Iyama–Oppermann, *n-representation infinite
algebras*, arXiv:1205.1272v1, local source
`references/items/arxiv/1205.1272v1/source/arxiv-source.tex`, lines
1350–1394 for the cut-graded bimodule Calabi–Yau definition and the
preprojective correspondence. The Koszul-complex self-duality above is
the present constructing argument, not a converse attributed to the
canonical-map theorem.

## 3. The remaining T-specific condition is mixed Tor vanishing

Assume henceforth that the preceding Koszul certificate has been obtained,
so Pi=Pi_3(A) and its cut-degree d component represents

    Pi_d ≃ S_A^(−d)A[2d].

Keep T=E⊕F⊕G. The [completed rational computation](../../../results/gorenstein-symmetry-counterexample/liu-shen-higher-serre.md) gives SX=M_X[2]
for X∈{E,F,G}; define the ordinary right A-module X^r=D(M_X). Then

    RHom_A(X,A) ≃ X^r[−2].

For Y∈{E,F,G} and d≥0,

    RHom_A(X,S_A^(−d)Y)
      ≃ (X^r⊗_A^L Pi_d⊗_A^L Y)[−2d−2].

The complex in parentheses lives in nonpositive homological degrees.
Hence its concentration in degree0 is exactly the required purity of
the inverse-Serre entry in cohomological degree2d+2. The known d=0
exception is useful: its negative cohomology is

    H^(−1)=Ext¹_A(X,Y)=0,
    H^(−2)=Hom_A(X,Y),

and Hom_A(X,Y)=Q for X=Y and zero for the other eight pairs.
For d≥1 the goal is to eliminate both negative degrees.

This condition is not implied merely by Pi being Koszul or A being2-RI.
In particular, the general2-RI amplitude argument gives only
S_A^(−d)Y∈D^[2d−2,2d] from the ordinary length2 projective resolution
of Y. It does not place the three particular Y in one cohomological degree.

## 4. A concrete finite graded-module certificate that would suffice

Here is a certificate involving finitely presented graded modules over an
explicit finitely presented graded algebra. It is stronger than a finite
prefix test and does not ask for the infinitely many Serre modules one by
one. Its actual construction remains open.

First certify that the following known induced length2 complexes are
exact outside degree0:

    P(X^r)⊗_A Pi,      Pi⊗_A P(Y),

for the three right modules X^r and the three left modules Y. Here P denotes
their ordinary finite projective resolutions. A finite homogeneous
Gröbner/syzygy certificate proving equality of kernels and images would
suffice. It is important to certify exactness, not merely display the
complex. Put

    R_X=X^r⊗_A Pi,     L_Y=Pi⊗_A Y.

They then have the displayed finite graded projective resolutions, and
the mixed complex from section3 becomes

    R_X⊗_Pi^L L_Y.

Since pd(R_X)≤2, its only possible negative homology is Tor_1 and Tor_2.

For each of the five pairs with X=G or Y=E, form the graded triangular
algebra

         [ Q     R_X       R_X⊗_Pi L_Y ]
    C =  [ 0     Pi             L_Y    ].
         [ 0      0              Q     ]

Multiplication into the upper-right corner is the canonical tensor map.
This is a genuine associative algebra. It has a finite quiver and a finite
homogeneous presentation: use Pi's finite presentation, the finite
presentations of R_X and L_Y, and the two boundary vertices. No extra
outer-corner relations are imposed. Give each boundary generator total
degree1; keep cut degree0 on those generators. The outer corner is the
actual tensor product, rather than being set to zero; setting it to zero
would generally introduce infinitely many independent relations and is
not the construction used here.

Let s,t be the first and last boundary vertices, and S_s,S_t the
corresponding graded simple RIGHT C-modules. Then, for i≥1,

    Ext_C^(i+2)(S_s,S_t) ≃ D Tor_i^Pi(R_X,L_Y)

as graded vector spaces (with dual internal degrees). To prove this,
write B=[[Pi,L_Y],[0,Q]]. The first syzygy of S_s is the B-module
R=(R_X,R_X⊗L_Y,id). The derived induction
R_X⊗_Pi^L e_Pi B has H⁰=R and H^(−i)=Tor_i(R_X,L_Y)⊗S_t.
It has zero derived Hom into S_t by induction–restriction adjunction.
The negative truncation is a direct sum of shifts of S_t, since its
cohomology is supported on the boundary field and S_t is projective
over B. Its truncation triangle gives
Ext_B^(i+1)(R,S_t)=D Tor_i. Dimension shifting from S_s gives the formula.

Consequently the following finite certificate suffices: construct an
explicit exact length-at-most4 resolution of S_s by finitely generated
homogeneous projective C-modules, and verify that its Hom complex into
S_t has degree3 cohomology zero and degree4 cohomology supported entirely
in cut degree0. There are finitely many generators, matrices and graded
components in such a certificate. Exactness can be certified by finite
complete module Gröbner bases and kernel–image comparisons. Minimality is
not required if the finite Hom complex is actually reduced; in a minimal
graded resolution the condition can instead be read directly from the
last-vertex generators in terms3 and4.

This certificate proves Tor_1=0 and that Tor_2 has no positive-cut part.
It therefore proves all required positive-d inverse-Serre purities for
that pair. The cut-zero Tor_2 is already known and is one-dimensional
for X=Y, zero otherwise. The construction does not assert coherence of C
or existence of the finite resolution automatically. Failure of finite
generation or an additional positive-cut boundary generator would be a
precise obstruction to this certificate scheme.

In particular, this is not the assertion that a few bounded Tor or Betti
degrees suffice. It is a finite, exact resolution certificate for the
specific finitely presented boundary simple, with a prescribed terminal
zero and finite rank checks. The six induction certificates and the five
boundary-simple certificates are additional data still to be constructed.

## 5. Positivity of the selected entries follows uniformly from Euler data

Once the five purities are known, their dimensions are automatically
positive for every d≥1. In the ordered T-basis the Euler matrix is

    H_T=[[1,5,31],[0,1,7],[0,0,1]],

and the action of S_A^(−1) is

    M=(H_T^t)^(-1)H_T
     =[[1,5,31],[-5,-24,-148],[4,13,76]].

Thus the Euler matrix of N_d is H_T M^d. Direct arithmetic gives

    M³−53M²+53M−I=0,

whose polynomial factors as (z−1)(z²−52z+1). Every entry f_d therefore
has differences g_d=f_(d+1)−f_d satisfying
g_(d+2)=52g_(d+1)−g_d. For the selected sourceG row and targetE column,
the values at d=0,1,2 are respectively

    rowG: (0,0,1), (4,13,76), (243,696,3976),
    colE: (1,0,0), (100,23,4), (5248,1224,243).

Each has g_1>g_0>0. Induction gives g_(d+1)>g_d>0 and f_d>0 for
d≥1. Therefore the pure row and column have full support. The finite
row/column conservative-return criterion from the completed m=3 note
then proves U_(d+1) and U_(-d) conservative for every d≥1, and excludes
every Lambda_m with m≥2 by actual-adjunction stabilization. This is a
conditional all-m theorem with the explicit unresolved finite certificate
requirements above; it is not yet an all-m exclusion.

## 6. A finite Koszul-filtration certificate

Here is a direct sufficient criterion over the semisimple degree-zero ring
Q³; it does not rely on silently extending a connected-algebra convention.
For each vertex i choose a finite family F_i of homogeneous right ideals
I⊂rad(e_iH), generated in degree1. Include0 and rad(e_iH). For every nonzero
I∈F_i, exhibit J∈F_i and a homogeneous degree1 element x∈e_iHe_j such that
I=J+xH, dim(I/J)_1=1, and

    K={a∈e_jH : xa∈J} ∈F_j.

Then H is Koszul. Indeed there is a graded exact sequence

    0 → (e_jH/K)(−1) → e_iH/J → e_iH/I → 0.

Induct simultaneously on homological degree n, then on dim I_1. The first
and third terms of the relevant Tor segment are concentrated in internal
degree n: Tor_n(e_iH/J,H_0) by the inner induction, and
Tor_(n−1)((e_jH/K)(−1),H_0) by the outer induction. Hence the intervening
Tor_n(e_iH/I,H_0) is concentrated there too. Degree0 starts the outer
induction, and I=0 starts the inner induction. Taking I=rad(e_iH) proves
linearity for every simple. A finite family with exact colon maps is
therefore a complete certificate, even when its dependency graph has cycles.

No closed filtration for this H is asserted. A finite filtration
certificate would prove Koszulity, but the six induction and five
boundary-module certificates in section4 would still be needed to obtain
the stated all-power purity result.

## Canonical implications

The higher-Serre route has an explicit finite certificate interface:
Koszulity of H, six induction resolutions and five boundary-simple
resolutions would close all remaining powers by the proved conditional
argument. None of these missing uniform certificates is replaced by a
bounded Betti calculation. The family remains open for m≥4.
