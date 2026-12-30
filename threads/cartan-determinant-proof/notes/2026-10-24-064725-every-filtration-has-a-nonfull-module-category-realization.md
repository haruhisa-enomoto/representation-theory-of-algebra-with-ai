# Exact non-full realization of a filtration and its homological limits

Date: 2026-10-24T06:47:25+09:00
Agent: /root/field_reductions (construction); /root (promotion)
Status: proved/agent; no independent audit or owner check.

All constructions below work over every field. The module realization is
stated for a split basic algebra. We use right modules in this note, so that
End_A(A_A)=A. Passing to opposite algebras gives the left-module convention.

The new positive result is an exact realization theorem: **every finite
multiplicative filtration with first term rad A occurs as the intrinsic
radical filtration on the original-projective corner of a finite non-full
category of actual A-modules**. All maps between the actual projective
objects are retained. An explicit calculation also determines when its
ungraded and radical-graded endomorphism hosts have finite global dimension.

There is a separate negative result. In the cyclic example of Claim 90,
even a non-full exact category retaining the specified cover and one
additional map between projectives must contain infinitely many Jordan
modules. Fullness is not needed for that particular pushout tower.

## 1. A matrix category realizing an arbitrary filtration

Let E be a finite-dimensional algebra and let

    E=F^0 E,   F^1 E=J(E),   F^(m+1) E=0,
    F^r E F^s E subset F^(r+s) E

be a decreasing filtration by two-sided ideals, with F^m E nonzero. For
nonsemisimple E one has m>=1. Put F^r E=E for r<0. Construct a matrix
algebra R=R_F with layers 0,...,m-1 by prescribing the block of maps from
layer a to layer b to be

    H_ba = E                   if b<=a,
           F^(b-a+1) E         if b>a.                 (1)

Composition is ordinary multiplication in E. These spaces are closed under
composition. Indeed an upward move of length t costs filtration degree
t+1; composing two upward moves only increases the required degree, and
an intervening downward move weakens the upward requirement. Multiplication
by E preserves every F^r E. This checks all three possible relative orders
of the source, intermediate, and target layers.

Let e_a be the identity of layer a and let e=e_0. Then eRe=E. The radical N
of R consists of J(E) on the diagonal and all the spaces (1) off the
diagonal. To see this, this prescription defines an ideal with quotient
(E/J(E))^m. Each factor in an N-path from layer a to layer b belongs to a
filtration term of index at least 1+b-a: for a downward step the asserted
lower bound is nonpositive and the factor lies in F^0; for a diagonal step
it lies in F^1; and for an upward step this is (1). Consequently a path of
r factors from layer a to layer b lies in

    F^(r+b-a) E.                                      (2)

Thus N^(2m)=0, since r+b-a>=m+1 for r=2m. The prescribed ideal is therefore
exactly rad R.

Formula (2) gives e N^r e subset F^r E. Conversely, for 1<=r<=m and
f in F^r E, factor f as the map from layer 0 to layer r-1 labelled f,
followed by r-1 downward identity maps. Each factor is radical. For r=1
use the radical map f at layer 0 itself. Hence

    e (rad R)^r e = F^r E  for every r>=0,
    e gr_rad(R) e = gr_F(E).                          (3)

This is an exact statement about the intrinsic radical, not an inherited
degree filtration on a category of filtered modules.

If E is split basic with n simple modules, the diagonal primitive
idempotents at the m layers give precisely mn pairwise nonisomorphic
indecomposable projectives of R. Their endomorphism rings are local, and
between distinct layers every possible composite around a round trip
belongs to J(E). The additive category they generate is idempotent
complete: finite-dimensional algebras are semiperfect, and all primitive
idempotents have been included. Thus “finite category” here means finitely
many indecomposable isomorphism classes, with arbitrary finite direct sums
allowed. The semisimple case has the trivial realization R=E.

## 2. Realization by actual modules, with full actual-projective part

Now let A be split basic, let P_i=e_i A, and identify End_A(P)=A for
P=direct_sum_i P_i. The formal construction in Section 1 can already be
represented using tagged copies of P_i, but that interpretation would not
retain all ambient maps between all underlying projective objects. The
following decoration removes that defect.

If A is not semisimple, choose a nonprojective simple A-module T. Use the
actual modules

    X_(0,i)=P_i,
    X_(a,i)=P_i direct_sum T  for 1<=a<=m-1.           (4)

Different occurrences have distinct labelled underlying vector spaces.
The semisimple quotient functor on add(P) sends P_i to a one-dimensional
vector space at vertex i and a map f:P_i->P_j to its scalar residue when
i=j, and to zero when i!=j. Compose it with the additive functor sending
each of these one-dimensional objects to T. Denote the resulting map on
the T-components by sigma(f). In particular sigma(f)=0 for f in J(A).

Represent a selected helper-to-helper map f in (1) by

    f direct_sum sigma(f).

Represent a map from layer 0 to a positive layer by (f,0), and a map from a
positive layer to layer 0 by (f,0) as a row map. Between layer-0 objects use
the original map f. These are A-linear maps. They respect composition:
the only apparent extra case is a path between helpers through layer 0;
its upward factor belongs to J(A), so sigma of the composite is zero,
exactly as required. The same observation handles a path with only one
endpoint at layer 0. The representation is faithful on every Hom space
because the P_i component is f itself.

Consequently the finite additive category C_F of the modules (4) and these
selected morphisms has endomorphism algebra precisely R_F. Each helper is
indecomposable internally because its selected endomorphism ring is
End_A(P_i), although its underlying A-module is decomposable. Internal
idempotents split using the primitive list of Section 1; this adds no new
indecomposable isomorphism classes. All actual A-projective objects of
C_F are sums of the layer-0 objects: every helper contains the nonprojective
direct summand T. The restriction of C_F to those actual projective objects
is full.

Thus (3) is realized inside actual modules while retaining the entire
original projective category. Its size is mn indecomposable objects, each
of dimension at most max_i dim P_i+dim T.

This category is not closed under all ambient direct-summand maps. For
example, the projection onto the P_i summand of a helper need not be an
internal endomorphism; it is not the graph of sigma. Adding these ambient
maps changes the category and destroys the argument. Internal idempotent
completeness must not be confused with ambient summand fullness.

The construction also does not retain full Hom_A(P,X) for a helper X.
Maps from layer 0 into X_(a,i) have first component in F^(a+1) and zero
T-component. In particular no ordinary projective cover of such a helper
is present. This is how the construction avoids the universal-cover
obstructions below.

## 3. A homological lemma with explicit kernel maps

We use the following elementary algebra lemma to compute both hosts. Let
U be finite-dimensional, let p be an idempotent, put D=pUp and V=U/UpU,
and suppose

    pU is a finite free left D-module,
    Up tensor_D pU -> UpU is an isomorphism.            (5)

Then UpU is projective as a left U-module. The quotient V has left
U-projective dimension at most one. Moreover U->V is a homological
epimorphism: tensoring the projective presentation
0->UpU->U->V->0 with V kills UpU, giving

    V tensor_U^L V ~= V.

Derived tensor--restriction adjunction therefore gives
Ext_V^r(X,Y)=Ext_U^r(X,Y) for V-modules X,Y. Restriction p(-) also sends
U-projectives to D-projectives by (5). These two facts show that finite
global dimension of U implies finite global dimension of both D and V.

For completeness the reverse implication has a direct resolution proof.
Every V-module has U-projective dimension at most c=gldim V+1. For an
arbitrary U-module X, choose a D-projective cover L->pX and form its
adjoint map

    Up tensor_D L -> X.

Its source is U-projective. Its cokernel Q is a V-module and its kernel Y
satisfies pY=Omega_D(pX), because p(-) is exact. Induction on pd_D(pX)
proves pd_U X<=c+pd_D(pX)+1. In the base case pX is projective, take
L=pX; then both Y and Q are V-modules. Thus

    gldim U<infinity iff gldim D,gldim V<infinity,
    gldim U<=gldim D+gldim V+2                       (6)

when the dimensions on the right are finite. The argument proves the
needed homological ideal rather than assuming a recollement by a quotient.

## 4. The ungraded host test

Assume m>=2 and put D=E/F^2 E. Then

    gldim R_F<infinity
       iff gldim E<infinity and gldim D<infinity.      (7)

Here is the complete elimination calculation. At layer 0, e_0 R is a
free left E-module with m copies. Multiplication
R e_0 tensor_E e_0 R -> R e_0 R is injective: in each matrix block it is
the usual identification H_b0 tensor_E E=H_b0. Hence (5) holds.

After killing layers 0,...,s-1, for 1<=s<=m-1, the surviving algebra U_s
has blocks, for a,b>=s,

    (U_s)_ba = H_ba / F^(b-s+2) E.                    (8)

Indeed the ideal through the killed layers in this block is the sum of
F^(b-j+1) E for 0<=j<s, whose largest term is F^(b-s+2) E.
The boundary corner at layer s is D. Its row consists of m-s copies of D.
Its column consists of D at the boundary and, for b>s,

    F^(b-s+1) E / F^(b-s+2) E.                       (9)

Multiplication of this column with the free D-row is again injective
block by block. Its image is the ideal through layer s, and its quotient
is U_(s+1). Applying (6) repeatedly proves (7). The strata are E once and
D repeated m-1 times. When finite, one explicit bound is

    gldim R_F <= gldim E + (m-1)(gldim D+2).           (10)

Finite source global dimension alone does not imply finite host global
dimension. For example, take the eight-dimensional Happel algebra supplied
in Claim 90 and take F^r=J^r. Its finite global dimension three is an
imported source fact. Its radical-square-zero quotient E/J^2 still has
the directed cycle 1->2->1, so successive syzygies of simples contain
nonzero simples alternating around that cycle forever. Therefore (7)
makes this particular host singular.

## 5. The radical-graded host test and initial ideals

In this section assume E is split basic, as in the actual-module
application. Let H=gr_rad R_F and B=gr_F E. The parallel exact result is

    gldim H<infinity
       iff gldim B<infinity and gldim D<infinity.      (11)

We give the initial-ideal calculation, since it is essential here. The
radical powers on the row ending at layer 0 are exactly

    e_0 N^r e_a = F^max(0,r-a) E.                    (12)

The upper inclusion is (2). For the reverse inclusion, descend from a to
0 through identities, and then use the factorization in Section 1. If
r<=a, a descending chain already puts the entire E into N^r. Thus e_0 H
is a direct sum of degree-shifted copies of the free left B-module B,
with the copy at layer a starting in degree a.

For b>0 the column starting at 0 satisfies

    e_b N^r e_0 = F^max(b+1,b+r) E.                  (13)

Again (2) gives the upper bound. For f in F^(b+r), go from 0 to layer
b+r-1 using f and then descend to b; this has r factors. The r=0 case
is the prescribed Hom space and the r=1 case is its radical membership.
Terms beyond the final layer are zero, so the same formula covers them.

Every element f of (R e_0 R)_ba has filtration degree v>=b+1 when b>0.
Its exact radical depth as a map from a to b is v+a-b: the potential
bound (2) is sharp by first descending from a to 0 and then using (13).
For b=0 the same assertion is (12). It follows block by block that

    in_N(R e_0 R)=H e_0 H,
    H e_0 tensor_B e_0 H -> H e_0 H is injective.     (14)

In particular H/H e_0 H=gr_rad U_1. This identifies the quotient with
its actual radical grading, since quotient radical powers are the images
of radical powers upstairs. Formula (14) supplies both the initial-ideal
equality and the multiplication assertion, not merely dimension equality.

The later boundary eliminations also commute with radical grading. Here
are the exact degrees that verify this. In U_s, the boundary row entry
from a to s is D: its semisimple quotient has radical degree a-s, and
its radical J(E)/F^2 E has degree a-s+1. The upper bounds follow from
(2); descending identities, followed when necessary by one radical map
at layer s, attain them. Each column entry (9), for b>s, is concentrated
in radical degree one. Indeed its representatives have F-degree exactly
b-s+1; (2) bounds their radical depth by one, and the map itself is
radical. Products through the boundary have their maximal possible
degree a-s+1, and are therefore nonzero on the associated graded exactly
when the original product is nonzero in (9). Multiplication by the
radical of D kills (9), as F^1 F^r subset F^(r+1).

These statements show at every later step that the initial ideal is the
ideal generated by the same boundary idempotent, its multiplication map
is injective, and its boundary row is graded-free over gr_rad D. Since
J(E)^2 subset F^2 E, D has radical square zero; in the split basic case
gr_rad D is isomorphic to D. Thus the strata of H are B followed by m-1
copies of D. Applying Section 3 proves (11), and also gives

    gldim H <= gldim B + (m-1)(gldim D+2)             (15)

when finite. For m=1 the assertions reduce to R=E and H=B.

This determines the limitation of the realization theorem. Stretch any
filtration by replacing it with F'^r=F^ceil(r/2). Then F'^1=F'^2=J(E),
so E/F'^2 is semisimple. If E has finite global dimension, the new
ungraded host always has finite global dimension by (7). But the graded
host has finite global dimension exactly when gr_F E does: stretching
only doubles the nonzero degrees of that algebra. In particular the
supplied singular filtration from Claim 73 stays singular after this
construction. An ungraded finite-global-dimension host is therefore not
the missing homological comparison.

## 6. What projective evaluations and cover universality force

Let C be a k-linear category faithfully represented by actual A-modules,
with the full category add(P) on the original projectives. If C contains
an ordinary projective cover q_Y:Q_Y->Y for every object in a chosen list,
then it automatically contains every ambient map P'->Y for projective
P'. Such a map lifts through q_Y, and the lift between projectives is
already present. Thus retaining the covers forces full projective
evaluation on the list; it cannot be separately weakened there.

Suppose in addition that q_X:Q_X->X is a categorical cokernel in C of a
map d:K->Q_X which it annihilates. Whenever projective evaluation at Y
is full, every ambient map f:X->Y lies in C. Indeed f q_X is a C-map,
annihilates d, and hence factors through q_X by the categorical cokernel
property. The resulting C-map is f because q_X is an ambient epimorphism.

Therefore retaining all cover cokernel properties on a finite list
generating C forces C to be full. In particular, if the objects are the
source simple-syzygy probes and projectives, and every retained cover is
a categorical cokernel of the preceding source differential, there is
no non-full escape. With extra helper objects this conclusion applies
only where the required covers and projective evaluations are retained.

## 7. The cyclic pushout obstruction does not require fullness

Use the supplied right-module Happel source of Claim 90:

    1 --a1,a2--> 2 --b--> 1,
    a1 b=0=b a2,

and its supplied cover

    0 -> P2 --i--> P1 --pi--> M -> 0,
    i(e2)=a2,  pi(e1)=b,  M=bA.                     (16)

Define one further map between projectives

    alpha:P2->P1,   alpha(e2)=a1.

Let C be any additive category faithfully represented by actual
A-modules, with a Quillen exact structure sent to ordinary short exact
sequences. It need not be full. Suppose (16) is a conflation and alpha
is a C-map. Then C has infinitely many indecomposable objects.

The reason is a recursively generated tower of allowed pushout maps,
without appeal to full Hom spaces. Put N_1=M and

    h_1=pi alpha:P2->N_1.

Given h_l, the exact-category pushout axiom for (16) gives a conflation

    0 -> N_l -> N_(l+1) -> M -> 0

and a C-map u_l:P1->N_(l+1). Define

    h_(l+1)=u_l alpha.                              (17)

All maps in this recurrence are therefore forced internally.

The underlying pushout is the ordinary module pushout: the ambient
universal property gives a map from (P1 direct_sum N_l)/im(i,-h_l) to
the internal middle term, identity on both end terms of its short exact
sequence, hence an isomorphism. No full embedding is needed for this
short-five-lemma argument.

Inductively, N_l is the module R_l with k^l at each vertex and

    a1=I,  a2=J_l,  b=0,
    J_l(v_j)=v_(j+1),  J_l(v_l)=0,

and h_l sends e2 to the first basis vector at vertex 2. In the next
pushout, a2 is identified with that first old vector and a2b,a2ba1
are killed. The new source vector e1 and the new target vector a1 give
the first position of the longer Jordan chain. Formula (17) sends e2
to that new first target vector, establishing the induction with the
correct distinguished map. Finally End_A(R_l)=k[J_l] is local, so the
R_l are indecomposable and their different dimensions distinguish them.

Thus Claim 90's specific obstruction persists for non-full exact
categories as soon as the projective maps and this one cover are kept.
It does not exclude the non-exact construction of Sections 1--2.

## 8. Provenance and scope

Sections 1--7 are constructing arguments of /root/field_reductions.
They have not been independently audited. No computation or data output
is used.

The discussion of retaining filtered witnesses in
`notes/2026-10-24-042301-filtered-projective-lifts-and-the-rees-obstruction.md`,
Section 7, is the earlier boundary: the degree filtration preserves the
old corner, whereas intrinsic radical grading needs a new comparison.
Equation (3) supplies an actual intrinsic-radical realization of every
given filtration and (14) supplies a particular exact initial-ideal
comparison. It does not claim that source resolutions automatically
remain strict or that a good filtration has been found universally.

The Happel algebra, its finite global dimension, and the source cover
(16) are imported from /root's supplied source data, as recorded in
`notes/2026-10-24-062655-one-retained-cover-forces-infinite-exact-enlargements.md`,
Section 2. The new point in Section 7 is the internally generated
recurrence h_(l+1)=u_l alpha, which removes fullness from that obstruction.
The singular source filtration used only to illustrate the final scope
of Section 5 is the supplied Claim 73 result; no re-audit is performed.

What remains open is the universal existence of F with gr_F A of finite
global dimension. Non-full category realizability is no additional
obstruction once F is supplied. Keeping ordinary-cover exactness, on the
other hand, can still force infinite closure. These are separate facts;
neither proves CDC in a field-wide class.

More precisely, existence of a finite non-full module category with a
good original-projective radical-graded corner is equivalent to existence
of a good finite multiplicative filtration. The forward direction takes
F^r A=e(rad R)^r e; its first term is J(eRe)=J(A), and its associated
graded is the corner in question. The converse is Sections 1--2. This
equivalence includes an explicit realization with at most mn internal
indecomposables. It is not an existence theorem for the good filtration
itself, nor a construction generated only by source resolution maps.

## Canonical implications

Claim 93 records the exact non-full realization and both host criteria.
Claim 90 now also records the internally generated cyclic pushout tower,
which requires neither fullness nor arbitrary ambient pushout maps.
Non-full categorical realization of a supplied filtration is settled;
existence of a good filtration and a universal exactness comparison remain
open. The equivalence in Section 8 is not a resolution of either problem.
