# Determinant-unit filtrations: strict distinctions and cancellation cones

Date: 2026-10-24T07:15:08+09:00
Agent: /root/field_reductions
Recorded by: /root; constructing provenance retained.

Constructing agent: /root/field_reductions
Status: proved/agent except the identified literature input; no independent
audit or owner check. All new examples and calculations work over every field.

Use split basic finite-dimensional algebras and positive multiplicative
filtrations F with F^0 A=A and F^1 A=J(A). Write B=gr_F A and
D_F(t)=det C_B(t). Right modules and traversal-order paths are used for
the explicit presentations. Transposing Cartan matrices changes none of
the conclusions.

Three properties must be distinguished:

    G: some F has gr_F A of finite global dimension;
    U: some F has D_F(t)=1;
    E: det C(A)=1.

One always has G => U => E. On unrestricted split basic algebras both
implications are strict, even over an arbitrary field. Sections 1 and 3
give explicit constructions. **This does not establish strictness of
G => U on sources A of finite global dimension.** The finite-source
examples constructed here have stronger rigidity: every determinant-unit
filtration found in their complete cancellation cones has a finite-global-
dimension fibre. A separate construction by /root gives an eleven-dimensional
finite-global-dimension source with a singular determinant-unit fibre;
see [the source and its cancellation cone](2026-10-24-071508-singular-determinant-unit-fibres-and-a-cofactor-obstruction.md).
This distinguishes certificates for a fixed filtration, not the two
existence properties on finite-global-dimension sources.

## 1. A five-dimensional singular determinant-unit algebra

Let B be the radical-square-zero algebra on

    a:1->2,   b:2->1,   z:1->1,

with all products of arrows zero. Give a,b degree one and z degree two.
Then

    C_B(t) = [[1+t^2, t], [t, 1]],
    det C_B(t)=1,
    C_B(t)^(-1) = [[1,-t],[-t,1+t^2]].               (1)

The algebra has dimension five. It has infinite global dimension:
Omega(S_1) contains S_1 as a direct summand, from the loop z, and the
same is true in every later syzygy. This proves U without finite global
dimension. It also disproves G for this B. Indeed finite global dimension
of an associated graded algebra for a finite positive filtration implies
finite global dimension of its source, by lifting finite graded simple
resolutions and taking their strict kernels.

There is an explicit explanation for the polynomial inverse in (1),
which is useful beyond its determinant calculation. For a radical-square-
zero algebra, the terms of the minimal simple resolutions are indexed by
walks in the ordinary quiver. The internal degree of a term is the sum of
its arrow weights and its homological degree is the walk length. At vertex
1 there are two complete excursions:

    z, of length one and weight two;
    ab, of length two and weight two.

Decompose a walk into a possible initial b, excursions at vertex 1, and
a possible terminal a. If an excursion occurs, replace the first excursion
z by ab, or ab by z. This is a weight-preserving involution that reverses
homological parity and preserves both endpoints. The only unpaired walks
are the two empty walks, a, b, and ba. Their alternating generating
functions are exactly the four entries in (1).

Thus polynomial invertibility can result from an explicit pairing of
infinitely many nonzero resolution terms. It does not require their
homological disappearance. No characteristic-zero argument is involved.

The same mechanism gives a small constructive class. Take a quiver made
of oriented cycles sharing exactly one common vertex, with otherwise
disjoint interiors and no additional arrows, and impose J^2=0. Distinct
cycles cannot occur in a disjoint cycle cover. Hence

    det C_B(t)=1+sum_cycles (-1)^(length-1) t^(cycle weight).

The determinant is one exactly when the total-weight multisets of odd
and even cycles agree. If their numbers agree, assign a common positive
total weight L at least as large as every cycle length: give all but one
arrow of each cycle weight one and the remaining arrow the positive
residual weight. This constructs a determinant-unit grading. Pair the
cycles of opposite parity and equal weight to obtain the same first-
excursion involution on walks. Unless there are no cycles, these algebras
have infinite global dimension.

## 2. Exact recognition by signed cycle-cover matching

Fix primitive idempotents and a Peirce basis of J(A). Give its elements
positive integral weights w_b. The resulting vector-space filtration is
multiplicative exactly when every nonzero structure coefficient in

    b c = sum_d lambda_(b,c,d) d

satisfies

    w_d >= w_b+w_c.                                (2)

Expand the determinant of the weighted Cartan matrix. Apart from its
constant identity term, every term is a decorated directed cycle cover
on a nonempty subset of the vertices: an edge is labelled by a chosen
radical basis element in its Peirce block. Loops are allowed, and the
sign of a cycle of length l is (-1)^(l-1). Let P and N be the finite
multisets of positive and negative nonconstant terms. A term's exponent
is the sum of its edge weights.

Then the following is an exact, finite criterion:

    D_F(t)=1 iff there is a bijection P->N preserving total weight.  (3)

Equality of the polynomials says that the two finite multisets have the
same multiplicity at every exponent, which is precisely (3). Therefore,
for a fixed Peirce basis, all determinant-unit filtrations form a finite
union of rational polyhedral cones: impose positivity, (2), and the linear
equalities attached to a chosen matching in (3). A rational point can be
scaled to integral weights.

This is more than matching the number of positive and negative terms.
That numerical equality only says D_F(1)=1. The weight equalities must
simultaneously satisfy the actual multiplication inequalities (2). The
next two sections exhibit both a support obstruction and exact
finite-source cones. The criterion does not prove that any of these
cones is nonempty for every finite-global-dimension source.

## 3. An even-cycle support obstruction, with determinant-one endpoint

Suppose the radical Peirce-support digraph has a directed cycle but
every simple directed cycle has even length. For every positive Peirce
weighting, its Cartan determinant is nonconstant.

Indeed choose a directed cycle of least total weight. Each single cycle
contributes with negative sign. A collection of two or more disjoint
cycles has strictly larger weight than each of its constituent cycles,
since all weights are positive. Thus the least positive exponent in the
determinant expansion has a strictly negative coefficient. No polynomial
cancellation can remove it. The same proof allows parallel basis edges.

For an explicit strongly connected endpoint-one example, take vertices
L1,L2,R1,R2, arrows Li->Ri, and arrows Ri->Lj with multiplicity matrix

    M = [[3,1],[1,2]],

and impose J^2=0. There are nine arrows, so the algebra has dimension
thirteen. In the vertex ordering (L1,L2,R1,R2), its Cartan matrix, up to
the harmless transpose convention, is

    C = [[I_2,I_2],[M,I_2]],
    det C = det(I_2-M)=1.                            (4)

The quiver is strongly connected and bipartite, so every directed cycle
has even length. Any finite positive filtration of this algebra admits
a basis adapted separately to its Peirce blocks; since J^2=0 there are
no further multiplication restrictions. Its support remains bipartite.
The preceding argument excludes every determinant-unit filtration.

Thus E does not imply U even with strong connectivity. The source is
singular, as any radical-square-zero algebra with a directed cycle is.
It supplies no obstruction to the desired existence theorem on finite-
global-dimension sources. Root independently supplied a smaller
cofactor-derivative witness; that separate construction is not used here.

## 4. The smallest finite-source deformation is cancellation-rigid

Let A be the path algebra on a:1->2 and b:2->1 with relation ba=0.
Its basis is

    e1,e2,a,b,u=ab.

For right projectives, rad P1=aA is isomorphic to P2 and rad P2=bA is
S1. Thus pd S1=1, pd S2=2, and gldim A=2.

Every radical Peirce block is one-dimensional. Hence every positive
multiplicative filtration is described by positive weights
alpha=w_a, beta=w_b, rho=w_u with

    rho>=alpha+beta.

Its determinant is

    D_F(t)=1+t^rho-t^(alpha+beta).

Consequently D_F(t)=1 precisely when rho=alpha+beta. In that case the
only nonzero radical product survives, and the fibre is A with its
weighted grading, of global dimension two. If rho>alpha+beta, the fibre
is the radical-square-zero five-dimensional algebra from Section 1,
but with loop weight strictly greater than the total weight of its two
opposite arrows. Its determinant is then nonconstant.

This explains why the singular example in Section 1 does not, by itself,
give a singular unit fibre of a finite-global-dimension source. The
weight equality needed for its Euler cancellation is exactly what stops
the relevant source product from disappearing.

## 5. A nine-dimensional finite-source deformation of the literature example

Use arrows

    a:1->2,  d:2->1,  b:2->3,  c:3->2

and relations

    ab=0,  cd=0,  cb=0,  da=bc.                     (5)

The resulting algebra A has basis

    e1,e2,e3,a,d,b,c,u=ad,v=da=bc.

Every product of three arrows vanishes: for example ada=abc=0 and
dad=bcd=0. The projectives have bases

    P1: e1,a,u;   P2: e2,d,b,v;   P3: e3,c.

The source global dimension is exactly four, with the following actual
kernel maps. Put U=aA. Its projective cover P2->U sends e2 to a; its
kernel is bA, which is isomorphic to P3 by e3->b and c->v. Thus pd U=1
and pd S1=2. The cover

    P1 direct_sum P3 -> rad P2

sends (e1,0) to d and (0,e3) to b. Its kernel has basis (a,-c),(u,0),
and is isomorphic to U: multiplication by d sends the first basis
element to the second, and multiplication by b kills it. Thus
pd(rad P2)=2 and pd S2=3. Finally rad P3=cA=S2, giving pd S3=4.
All covers are minimal, so these are exact projective dimensions.

Again every radical Peirce block is one-dimensional. Put

    x=w_a+w_d,  y=w_b+w_c,  rho=w_u,  sigma=w_v.

The complete multiplicativity conditions on radical products are

    rho>=x,   sigma>=x,   sigma>=y.                  (6)

The weighted Cartan determinant is

    D_F(t)=(1+t^rho)(1+t^sigma-t^y)-t^x,
    D_F'(1)=(rho-x)+2(sigma-y).                     (7)

Both terms on the right of (7) are nonnegative by (6). Therefore

    D_F(t)=1 iff rho=x and sigma=y, necessarily y>=x.  (8)

The reverse implication follows directly by substitution, so the first
derivative test is complete in this example. It measures two actual
multiplication defects: the failure of ad to have additive weight and
twice the failure of bc to have additive weight.

If y=x, every product in (5) survives and the fibre is the weighted
algebra A itself. If y>x, the product da disappears, while ad and bc
survive. The fibre is then the monomial algebra with nonzero length-two
paths ad and bc and all other length-two products zero. This fibre also
has global dimension four. Indeed U=aB still has projective-cover kernel
bB=P3, while

    rad P2=S1 direct_sum P3,  rad P3=S2.

Hence the same simple projective dimensions are 2,3,4. Thus (8) classifies
all determinant-unit filtrations of this source, not just a selected
path-weight subfamily, and every such fibre has finite global dimension.

If instead bc is killed while da survives, the fibre is the familiar
Bergh--Madsen monomial example, with nonzero length-two paths ad and da.
This requires sigma=x>y. The standardly graded Bergh--Madsen example
has determinant one, but the grading actually induced by this degeneration
does not: in (7), sigma-y>0. There is no legitimate transfer from its
standard grading to the grading of this filtered degeneration.

## 6. The supplied cyclic eight-dimensional source

For the supplied Happel source of global dimension three, with traversal
relations a1 b=0=b a2, the path basis of the radical is

    a1,a2,b,u=a2 b,v=b a1,z=a2 b a1.

This paragraph concerns filtrations diagonal in that fixed path basis;
the three-dimensional off-diagonal Peirce block also admits other flags.
Put x=w_(a2)+w_b and y=w_(a1)+w_b. Multiplicativity gives

    w_u>=x,  w_v>=y,
    w_z+w_b>=max(w_u+y,x+w_v).

Polynomial determinant one is equivalent to the multiset equality

    {w_u,w_v,w_u+w_v}={x,y,w_z+w_b}.                 (9)

The largest term on the right must be w_z+w_b, so equality of largest
terms gives w_z+w_b=w_u+w_v. Removing them leaves
{w_u,w_v}={x,y}. The displayed inequalities then imply w_u=x,w_v=y.
Consequently w_z=w_(a2)+w_b+w_(a1). Every nonzero radical product has
additive weight and survives. Thus in this path-basis cone polynomial
determinant one again forces a finite-global-dimension fibre.

The source presentation and global dimension here are imported from
/root's supplied Happel data, recorded in Claim 90's note. The cancellation
cone calculation is new; the source result is not independently rechecked.

## 7. What the weaker route still requires

Bergh--Madsen's formal inverse formula expresses C_B(t)^(-1) by the
alternating internally graded Ext dimensions. If, at each fixed pair of
simples and internal degree, all nonzero Ext groups occur in the same
homological parity, a polynomial inverse forces only finitely many
nonzero internal degrees. Positivity bounds homological degree by internal
degree in a minimal resolution, so B then has finite global dimension.
This proves the familiar Koszul implication, and more generally the same
implication under this parity-purity condition, over every field. The
five-dimensional example escapes precisely through opposite-parity
excursions of the same weight.

For a finite-global-dimension source, a genuinely weaker successful
construction must accomplish both of the following:

1. produce a multiplication-compatible cycle-cover matching, such as (3),
   without forcing every needed resolution map to remain exact after grading;
2. permit opposite-parity internal-degree cancellation in the target's
   infinite resolution while the source's finite resolutions remain valid
   before taking associated gradeds.

Sections 4--6 show that the most direct small deformations do not achieve
this separation. The separate [eleven-dimensional source](2026-10-24-071508-singular-determinant-unit-fibres-and-a-cofactor-obstruction.md)
constructed by /root achieves this separation for one filtration. It also
has a good path grading, so it does not distinguish the two existence
properties on finite-global-dimension sources. The unrestricted strict
implications in Sections 1 and 3 alone do not establish that distinction.

## 8. Literature and provenance

The local catalog was checked before source lookup. The primary source
used is P. A. Bergh and D. Madsen, *Hochschild homology and global
dimension*, arXiv:0803.3550v1, local TeX

    references/items/arxiv/0803.3550v1/source/arxiv-source.tex.

Lines 455--479 give the formal Ext inverse and polynomial-inverse
criterion. Lines 485--495 give the singular standardly graded
three-vertex example. Lines 499--529 contain the Koszul argument. The
published paper is Bull. London Math. Soc. 41 (2009), 473--482,
DOI 10.1112/blms/bdp018. The source's characteristic-zero restrictions
concern Hochschild-homology implications; the explicit algebras, projective
resolutions, determinant identities and parity argument above work over
every field.

Claims 3 and 5 were read as existing boundaries: finite source global
dimension can already cancel nonconstant cyclic-Euler signals, and the
radical-layer determinant need not be one. They are not independently
audited here and are not used in the separate eleven-dimensional singular-unit source
construction linked above.

Sections 1--7 contain the constructing agent's proofs, with the stated
source imports. No QPA computation or data output was used for these results.

## Canonical implications

Claim 96 records the distinction between graded determinant cancellation
and homological termination. The finite signed-cover matching criterion
is used in Claim 97; universal existence for finite-global-dimension
sources remains open.

## Attribution addendum (2026-10-24T07:34:46+09:00)

The underlying five-dimensional square-zero algebra in Section 1 already
appears in Burgess--Fuller--Voss--Zimmermann-Huisgen, *The Cartan matrix as
an indicator of finite global dimension for Artinian rings* (1985),
Example 8, printed p.162. The weighted unit grading and explicit walk
involution remain the constructing arguments recorded here. See the
[primary-source locator and scope](2026-10-24-073446-source-rees-torsion-controls-determinant-derivatives.md).
