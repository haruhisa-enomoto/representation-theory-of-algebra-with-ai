# The exact category and the forest of a signed basis in every rank

Date: 2026-12-12T15:02:07+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Let A be a split basic E-finite algebra over an algebraically closed field.
Use left modules and let U(x) be the two-term presilting of integral
projective class x. Semistability for x means total weight zero and
nonpositive weight on submodules. Use the
[signed bases](2026-12-12-072118-signed-brick-maps-in-generic-presentation-reductions.md)
of Claim 85, starting in any one projective sign orthant. Write G for
the current unimodular matrix, g_i for its columns, X_i=U(g_i), and T_i
for the signed modules with d_i=[T_i] the dual columns. Thus

    dim Hom(X_j,T_i[p]) = δ_ij δ_p0.

The degree zero maps between distinct labels form an incidence order,
with arrows directed as the maps. A comparison at a map f:T_a→T_b
between distinct labels is allowed if its rank under Hom(U(Gm),−)
is min(m_a,m_b) for every nonnegative integral m. On m_a≥m_b the
column b becomes g_a+g_b and T_a becomes the ordinary fibre of f,
and on m_a≤m_b the column a becomes g_a+g_b and T_b becomes the
shifted fibre. Keep both labels in either case.

Here are the conclusions, for arbitrary sequences of allowed comparisons.

1. The objects X of the bounded derived category with Hom(X_i,X[p])=0
   for all i and all nonzero p form exactly the extension closure of
   the T_i. This is an exact category in any heart of a chamber
   interior to the chart. It is closed under images in each such heart.
2. The Hasse diagram is a forest. The fibres of its arrows are distinct
   stable modules at G1, where 1 has all entries one.
3. A comparison at f:T_a→T_b fails precisely if f factors through
   an object filtered by the labels other than a,b. For a Hasse arrow
   to fail there must be another outgoing Hasse arrow at a and another
   incoming Hasse arrow at b. In particular every leaf edge is allowed.
4. This yields a subdivision algorithm in all ranks using just signed
   modules and their morphisms. In ranks at most four one may always
   give priority to comparisons with both signs equal. With this
   priority an infinite branch must meet infinitely many charts on
   which the positives and the unshifted negatives are separately
   semibricks. In all ranks an infinite branch must make infinitely
   many comparisons between opposite signs.

## Orienting the two-dimensional sectors

This first argument needs only the signed basis condition and containment
in a sign orthant. We give the arbitrary-rank version of the
[three-label orientation](2026-12-12-080216-repeated-three-object-chains-with-a-nonzero-outer-shifted-hom.md).
In the argument one can use open extensions at a single gap, avoiding
any assumption on projective dimensions. Write

    w(i,j)=dim Hom(X_j,X_i[1])=hom(M_i,N_j),

where M_i=H⁰X_i and N_i=H⁻¹νX_i, and ν denotes Nakayama. At most one
of w(i,j),w(j,i) is positive. If f:T_a→T_b gives an allowed comparison,
then w(a,b)>0 and there is a triangle

    X_a → U(g_a+g_b) → X_b → X_a[1].                             (1)

First recall two facts from the signed basis calculation. At U(Gm)
the labels are concentrated in degree zero of dimensions m_i.
Every summand's class is in the G-cone, by additivity of these
evaluations and duality of the bases. Thus each X_i is indecomposable.
On the coordinate sector between two columns every decomposition
stays on the sector. By [rational-plane finiteness](2026-12-07-013612-bilateral-mediant-descent-covers-every-rational-plane-in-every-rank.md)
the sector consists of finitely many consecutive two-dimensional
presilting cones, with actual ray objects at the primitive generators.
Indeed use a finite chamber cover and decompositions of the rational
points, then take closures.

Let W_* be the intersection of the two endpoint semistable categories.
The underlying modules of the other n−2 labels belong to W_* and
have independent classes. For every interior weight v on the sector,
W_* is Serre in W_v. For a W_v-subobject of an object of W_*, the two
endpoint weights are both nonpositive with positive combination zero.
Both therefore vanish, and the subobject and quotient are semistable at
both endpoints. On an open two-dimensional face W_v has rank n−2 by
silting reduction, so equals W_* by independence of semibrick classes.
At an intermediate ray W_v has exactly one further simple S_v. The two
endpoint weights have opposite nonzero values on S_v. Indeed if both
values were zero its vector would lie in the span of the n−2 others,
again impossible by independence.

For any two rays x,y in order, a nonzero w(x,y) gives an intermediate
ray v with x[S_v]>0>y[S_v]. Take a map M_x→N_y of least positive
rank and call its image I. Every nonzero map M_x→I is onto, by
minimality. Thus x has nonpositive value on proper submodules of I,
by the [submodule support identity](2026-12-07-013612-bilateral-mediant-descent-covers-every-rational-plane-in-every-rank.md).
Every nonzero submodule has strictly negative y-value, by inclusion
in N_y, and x[I]>0 since I is a nonzero quotient of M_x. So I is
stable at the intermediate slope of weight zero. It must be S_v.

We recall why w(y,x)=0 suffices for the triangle from U(x) to
U(x+y) to U(y). Use the affine space of differentials upper triangular
in the two complexes with these block sizes, allowing both diagonal
blocks to vary in their open orbits. At the block sum, variations of
these differentials together with changes of bases of both terms
span the full tangent space. The only missing block before the changes
is the one from U(x) to U(y)[1], and modulo changes of bases its
space is precisely that zero Hom. Therefore the resulting family
is dense by the surjective differential criterion and meets the
open orbit. An upper triangular member gives the triangle. The common
sign orthant ensures no common projective between the two terms.

Apply this to the neighboring rays v₋,v₊ on either side of a single
intermediate v. They are incompatible since v lies strictly between
them, so at least one direction of w is positive. Only S_v is available
for the preceding minimum-rank test, so exactly one direction is
positive. By unimodularity v₋+v₊ is a positive integer multiple of v.
The triangle therefore has middle term a sum of copies of U(v),
and is directed from the neighbor positive on S_v to the negative one.
This orientation cannot change along the sector. A change at consecutive
intermediate rays would make either their H⁰ modules generate one
another by finite sums or their H⁻¹ν modules cogenerate one another.
This follows by taking H⁰ or H⁻¹ν of the triangles. The modules in each
of the two pairs are nonzero distinct indecomposables by the two-term
correspondences. Indeed an incompatible sector has both signs at every
interior ray, and no cancellation is possible in the original orthant.
Mutual generation would give a surjection from a sum of copies of one
module to itself by radical endomorphisms, impossible by Nakayama.
Duality excludes mutual cogeneration.

The minimum-rank test now proves the directional assertion for the
endpoints. For an allowed comparison the fibre has class d_a−d_b
and is semistable at g_a+g_b. It cannot belong to W_* and its
g_a-value is one. Hence the sum is an intermediate ray, its extra
simple is positive on g_a, and (1) follows. Here positivity on g_a
means positive evaluation by g_a. In particular the orientation
argument also applies when the remaining n−2 labels are not a semibrick.

## Filtrations on the whole chart

Denote the category in part 1 by E. Use L for the torsion class
generated by the positive labels P_i, and F for the torsion-free
class generated by the modules B_j with T_j=B_j[1]. By the
[torsion endpoint formulas](2026-12-12-074147-torsion-endpoints-and-the-hasse-diagram-of-three-signed-bricks.md),
L is defined by nonnegative evaluation of every g_i on every quotient,
and F by nonpositive evaluation on every submodule. We have

    E = F[1] * L,                                                (2)

where the star denotes extensions with the first class as subobjects.

Indeed vanishing off degree zero persists at every U(Gm), by upper
semicontinuity on the presentation space starting at the direct sum of
the X_i with multiplicities m_i. The test object is bounded and the
source has projective terms. A full chamber interior to the chart exists
by rational coverage and a small perturbation. Thus the test object is
in the two-term heart of any such chamber and has ordinary cohomology
only in degrees −1,0. Its ordinary truncation triangle and the two-term
tests give exactly H⁻¹∈F and H⁰∈L, proving (2) in both directions.
In any of these hearts an image has H⁻¹ a submodule of that of the
target and H⁰ a quotient of that of the source. Hence E is image closed.

We prove E=Filt(T_i) by induction. At the original orthant this
follows by ordinary composition series on the two supports. Each old
label is filtered by the new ones by the comparison triangle. For
the child m_a≥m_b only the positive generators can acquire a new
member, the fibre Z of f. Write L',F' for the new classes. The
negative generators are unchanged or lose one, so F'⊆F. It suffices
to filter every quotient Z/Y of Z. Indeed a torsion class generated
by a finite list is filtered by quotients of individual members.
The filtrations then give triangles inside the new category.

We have h_Z(g_i)=δ_ia, with h the submodule maximum, and
g_i[Z]=δ_ia−δ_ib by the fibre rank formula. If Z/Y is outside L,
some further quotient Z/D with D⊇Y has negative g_b-value, since
every other column was retained. Thus g_b[D]=0, as g_b[Z]=−1
and every submodule of Z has g_b-value at most zero. In particular
Hom(X_b,D[1])=0 by the evaluation identity. Every map X_a→D
lifts to U(g_a+g_b) by (1). Its composite into Z is zero since
Hom(U(g_a+g_b),Z)=0. On ordinary module targets Hom(X_a,−)
preserves injections. Thus h_D(g_a)=0, and all the other h_D(g_i)
vanish by inclusion in Z. This puts D and hence Y in F. The
triangle Z→Z/Y→Y[1] now gives the desired filtration. If Z/Y∈L
one simply uses the old filtration. The other child follows by
duality, taking D_k(−)[1] on signed labels and negating the columns.
This proves part 1.

## Factorizations and the length of a path

For any map h in E and any m≥0 integral one has

    rank Hom(U(Gm),h) = min { Gm[D] : h factors through D∈E }.     (3)

For one inequality apply Hom(U(Gm),−) to the factorization. For
the other take a full chamber interior to the chart whose closure
contains Gm. Such a chamber exists by taking a silting completion of
the smallest face at Gm and perturbing into the chart. More explicitly
the union of chambers containing that face need not be assumed locally
finite. For a sufficiently small open neighborhood the tests for
compatibility with its finitely many generators hold strictly on the
nonzero submodules and quotients in the support identities, since
they hold strictly at Gm. Thus all covered points nearby are compatible
with those generators. Take an interior rational point nearby, complete
its presilting together with the generators, and perturb into the full
chamber. The chamber lies inside the chart by the decomposition property
at that perturbation. The zero weight needs no compatibility test.
In this heart the image of h belongs to E by (2), and Hom(U(Gm),−)
is exact since U(Gm) is a sum of summands of its silting generator.
The image realizes equality in (3).

All objects in E have well-defined filtration multiplicities Gᵗ[D].
For h=f between distinct labels, failure of the comparison is equivalent
to rank zero at e_a+e_b by the signed basis calculation. By (3) this
means exactly a factorization through a filtered object avoiding both
labels.

Let f be a Hasse arrow. Its fibre Z is semistable at G1 by the rank
formula. If a nonzero proper submodule Y had weight zero there, it would
have class d_a−d_l for some l distinct from a,b. Indeed the form
m_a−Gm[Y] is nonnegative on the orthant by the formula for h_Z,
and has integral coefficients summing to one. The two excluded indices
would give zero or the whole module. The triangle

    Y → T_a → D → Y[1]

using Y⊂Z gives a factorization of f through D. In the two-positive
case D is a quotient of T_a, hence in L. In the two-negative case
it is the shift of the preimage of Y in the unshifted target, hence
in F[1]. For opposite signs H⁻¹D is a submodule of the unshifted
negative label and H⁰D is a quotient of the positive one. Thus always
D∈E and [D]=d_l. The filtration theorem gives D≅T_l, impossible
for a cover. This proves stability. The fibres for different edges
have distinct classes and hence are distinct simples of W_(G1).
Their classes are independent by the K₀ injection for semibricks.
A cycle of undirected edges would give a signed dependence between
the differences d_a−d_b. This proves part 2.

In fact every directed path from a to b of length j has a fibre
with a unique composition series of length j in W_(G1). The
triangles for consecutive maps give a filtration there by the edge
fibres. For any proper nonzero subobject Y the preceding argument
again gives [Y]=d_a−d_l and a factorization through T_l. Thus l is
intermediate on the unique path. The factors occur without repetition,
so two subobjects of the same class coincide, by taking their sum and
intersection in W_(G1). This proves uniqueness.

For a Hasse arrow failing the comparison choose a factorization
f=vu through D avoiding both labels and having least positive
filtration length. Take a last quotient π:D→T_l in a filtration.
If πu=h f for any h:T_b→T_l, replace π by π−hv. This is still
onto after every Hom(X_i,−). Only i=l matters, and Hom(X_l,T_b)=0.
Therefore its fibre is in E by the long exact sequence. Now u lifts
to that fibre, contradicting minimality since the fibre's
multiplicities are those of D less one copy of T_l. Hence πu is
nonzero and does not factor through b. There is another outgoing
Hasse arrow at a. Using a first subobject ι:T_k→D and replacing
ι by ι−uh if vι=fh gives dually another incoming arrow at b.
This proves part 3. In particular failure requires a path on four
distinct vertices with arrows alternating in direction.

## Choosing the comparisons

As long as there is an arrow, the finite forest has a leaf edge.
It is allowed, so the child again has the signed basis condition.
Without arrows the labels are the whole simple list in an interior
heart, by thick generation and wide closure as in the three-label
calculation. The chart is then a single chamber. This proves the
algorithm, with no need to track the other coefficients of the
matrix problem.

Every step strictly increases the sum of the ℓ¹ lengths of the columns,
since they stay in the original orthant. At a same-sign comparison the
new underlying module has length the positive difference of the two
old lengths, by the signed basis calculation. Thus a tail with only
same-sign comparisons has bounded underlying lengths and therefore
bounded integral matrices G⁻ᵗ, impossible. This proves the all-rank
assertion on opposite signs. The procedure is finite on all orthants
exactly in brick-finite type. Indeed all columns are presilting rays
so a finite fan precludes infinite branches, and a finite terminal
cover by chambers precludes any further full chamber.

Finally suppose there is a cover a→b between two positives and no
same-sign cover is allowed. The other incoming cover d→b given
above is also between positives, and must also fail. Thus a and d
each have a further outgoing cover. Their two targets are distinct
and outside {a,b,d} by the forest property. This requires at least
five vertices. The negative case is dual. An arbitrary same-sign
comparison implies a same-sign cover, as there are no maps from
negative to positive labels. In ranks at most four one may therefore
use only allowed same-sign covers until each sign gives a semibrick.
This takes finitely many steps by the length argument. At the
resulting chart, if nonterminal, select a leaf edge and repeat.
The argument gives no bound on the number of such returns.
