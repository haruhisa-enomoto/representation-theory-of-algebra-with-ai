# Infinite 2-cluster tilting over rational function fields and their separable algebraic extensions

Date: 2027-01-01T02:43:49+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## Theorem

Let F be an **infinite** rational function field of finite
transcendence degree r over its prime field, including ℚ at r=0.
There is a finite-dimensional split basic self-injective F-algebra
Γ with the following properties.

1. For every separable algebraic extension k/F, mod(Γ⊗k) has a
   2-cluster tilting subcategory. Every such subcategory has
   infinitely many indecomposable isomorphism classes.
2. For every transcendental extension k/F it has no 2-cluster
   tilting subcategory.

Thus the negative answer to [Iyama's question](https://arxiv.org/abs/0803.2841v2)
holds over **every field of characteristic zero and finite
transcendence degree**. In positive characteristic this includes
all finitely generated fields of positive transcendence degree
and their separable closures by choosing a separating transcendence
basis. For algebraic extensions of finite fields see [Claim 107](2027-01-01-020651-infinite-two-cluster-tilting-over-every-algebraic-extension-of-a-finite-field.md).
We make no general assertion about inseparable algebraic extensions.

This proof uses the [individual presentation criterion](2027-01-01-010703-individual-rigid-presentations-and-cluster-tilting.md),
the [fivefold argument](2027-01-01-015909-an-infinite-two-cluster-tilting-subcategory-in-a-finite-module-category.md)
and the [construction by imposing values on graphs](2027-01-01-021652-infinite-two-cluster-tilting-over-every-algebraic-extension-of-the-rationals.md)
of /root/iyama. We mark a transcendence basis and realize field
operations one at a time. Graded local charts allow characteristic
two. For the second assertion we use [the obstruction from a curve](2027-01-01-021710-a-curve-of-positive-genus-obstructs-rigid-presentations-after-adjoining-one-parameter.md).

## The algebra

Write t₁,…,t_r for the independent variables. Put u=t₁ if
r>0, and u=−1 for F=ℚ. On a product P of h projective lines
take four marked points on each factor. The first seven factors
have the same marks 0,1,∞,u. Take one more factor for each
2≤i≤r with marks 0,1,∞,tᵢ. If necessary pad with one more
factor of the first kind to make h odd.

On each factor take the canonical algebra with weights (2,2,2,2)
and those marks. It has four paths of length two with common
source and sink and distinct intermediate vertices. Impose the
linear relations between the four paths given by the linear
relations between forms vanishing at the corresponding marks.
Let Λ be their tensor product over F. Take

    b = h−2,          a = 2b,           m = a(h+1),
    Γ = the a-fold trivial extension of Λ.

Thus mod Γ consists of finite right modules over Λ⋉DΛ graded
modulo a with DΛ in degree one. The diagonal blocks are Λ, the
successive off-diagonal blocks around the cycle are DΛ and
products between off-diagonal blocks vanish. This algebra is
split basic and self-injective by homogeneous Frobenius duality.

## Marked lines in arbitrary characteristic

Let X be the product of the lines taking a square root at each
mark, with coarse map π:X→P. We specify the category to avoid
any requirement on the characteristic. On an affine open of a
line containing one mark with equation w, use ℤ/2-graded modules
over B[z]/(z²−w) with deg z=1, where B is the coarse ring. Away
from the mark use ordinary modules, identified on the overlap
by taking degree zero since z is invertible. Use such charts from
the standard affine coordinates, replacing the coordinate by its
inverse near infinity. For the product use independent gradings
for the marked coordinates. Glue by these identifications.

Coherent and quasi-coherent sheaves, local freeness and tensor
products have their usual meanings on these charts. Each chart
ring is regular of dimension h, being a localization of a
polynomial ring in the unmarked coordinates and the z's. Degree
zero is exact, realizes π_* and takes bundles to bundles since the
chart rings are finite free over their coarse rings. Graded
Hom means the degree-preserving part. At a geometric point each
marked coordinate has a choice of two characters, the two
degrees, including in characteristic two. The invariant tangent
directions are precisely the unmarked coordinates, by the graded
Koszul resolution of the residue field.

Write p for the root divisor at a mark. The line O(p) locally
uses z⁻¹ times the chart ring, so 2p is a coarse point and O(p)
has odd fiber only at that mark. On one factor write c for the
coarse degree-one class. Pushing a divisor line to the coarse
line leaves the coarse twists unchanged and rounds the coefficient
of each p down after division by two. Thus for the bundle

    T₁ = O ⊕ ⨁ₚ O(p) ⊕ O(c)

all positive self-Ext vanishes. Indeed every difference of the
displayed divisor classes pushes to degree at least −1. Its
endomorphism algebra is the indicated canonical algebra, by the
maps along the four chains O→O(p)→O(c) whose composites are
forms vanishing at the four points. Use the external product T
over the factors, so End(T)=Λ. Set

    L = π*O_P(1,…,1),
    ω = external product of O(∑ₚ p − 2c).

Then ω²≅O. On each divisor line J given by an external product,
π_*(J⁻¹⊗ω)=(π_*J)⁻¹⊗ω_P by the rounding formula, compatibly
with multiplication. Here each J and its complementary line
have exponents adding to 1 at a mark before rounding. Serre
duality on P therefore gives the trace pairing with ω[h] on
these lines.

Here are details of the passage to arbitrary sheaves. Locally T
contains all free character shifts up to summands and multiplicity.
The coarse functor π_*Hom(T,−) therefore identifies quasi-coherent
sheaves with modules over the finite algebra sheaf π_*End(T) on P,
by the local projective generator equivalence and gluing. This
also gives enough injectives, and each object is a directed union
of coherent subobjects. For the latter take coherent subsheaves
on P and close under the finite algebra action. High negative
twists T⊗L^{−n} generate every coherent sheaf by Serre generation
on P and the local generator property. The same holds after a
twist by ω. Taking successive kernels gives finite locally free
resolutions by local regularity. Projectivity of a graded module
whose underlying module is projective follows by taking a
degree-zero component of lifts.

Coherent Ext vanishes above h. Indeed the local Ext sheaf of
degree i is supported in codimension at least i, by localizing
on the regular charts and using that the chart maps are finite.
Taking the degree-preserving part on the coarse space preserves
this support bound. The local-to-global calculation therefore
has no total degree above h, by the cohomological dimension bound
for the support on P. One may use locally free resolutions and
finite affine Čech complexes on P. These calculations commute
with filtered colimits in the second variable, so the same
vanishing holds against quasi-coherent targets. As in the fivefold
argument, an object right perpendicular in degree one to every
coherent sheaf is injective, by extending maps one coherent
increment at a time. Applying this to the h-th cokernel shows
global dimension at most h also for quasi-coherent sheaves.

The line summands of T generate the bounded derived category of
coherent sheaves. On each factor they generate all coarse twists
by the projective line sequences, and both character simples at
each mark by O→O(p)→O(2p), hence all twists of T₁. Take external
products. A resolution by sums of negative twists splits off the
given sheaf after h+1 steps by the Ext bound. This proves generation,
extends the duality above by triangles and summands, and gives
Dᵇ(coh X)≅Dᵇ(mod Λ).

## Stable modules and the reduction to bundles

The stable category of Γ over any extension of F is the derived
category of m-periodic complexes on X with coherent cohomology.
We spell out the scope of the [periodic argument](2027-01-01-015909-an-infinite-two-cluster-tilting-subcategory-in-a-finite-module-category.md#identifying-the-stable-category).

* On X the graded injective tower there has h+1 columns 0,…,h
  by the preceding bounds. It gives the spectral sequence with
  E₂ terms ⊕ᵢ Extᵖ(HⁱU,Hⁱ⁺ᑫY) for maps U→Y[p+q], and composites
  of h+1 ghosts vanish. A ghost means a map zero on cohomology.
  T folded modulo m generates, by mapping sums of shifts of
  sufficiently negative twists onto cohomology and using the
  ghost bound on the iterated cones. Thus one can equally use
  the homotopy category of m-periodic complexes in add T as in
  [the descent argument](2027-01-01-021710-a-curve-of-positive-genus-obstructs-rigid-presentations-after-adjoining-one-parameter.md#descent-of-rigid-complexes).
  The Serre functor is (−⊗ω)[h]. The trace pairing on folded
  bundles extends by triangles and summands. Explicitly use the
  periodic Hom of bundle complexes and total affine Čech cochains,
  composition followed by supertrace and Hʰ(ω)→k. This computes
  derived Hom since on each regular chart the finite projective
  complexes compute maps by the syzygy argument, also with the
  gradings. The trace is cyclic on cohomology by the usual sign
  rule, or use the evaluation of the dual bundle complex and the
  trace on maps O→ω[h]. The period is even.
* The integer grading shift on the stable graded trivial extension
  corresponds up to choosing the direction to (−⊗ω)[h+1] by
  [the graded calculation](2027-01-01-004731-rigid-presentations-and-points-on-kummer-surfaces.md#the-graded-passage-and-descent).

  Its a-th power gives shift by m. Thus after compression
  modulo a the image of Λ is a thick generator with graded algebra
  Λ[v,v⁻¹], deg v=m, as for folded T. The intrinsic formality
  argument of [Saito, v2](https://arxiv.org/abs/2011.14096v2),
  arxiv-source.tex 2239–2255 and 2282–2352, applies since Λ has
  bimodule projective dimension at most 2h<m. Indeed Λ has
  global dimension ≤2h by tensoring the simple resolutions of
  the split factors, each of global dimension at most two.
  The simple bimodules are external products by splitting, and
  Ext from Λ into Hom_k(U,V) over the enveloping algebra agrees
  with Ext from U to V by the bar resolution. Thus no perfect
  ground field hypothesis is needed. This gives the equivalence
  on the whole categories.

Put W=(−⊗ω)[b]. We have D Ext¹(U,Y)≅Ext¹(Y,WU) and
W^{2(h+1)}≅1. For a rigid coherent sheaf its whole W-orbit
is rigid. The only integers in [0,h] congruent to 1 modulo b
are 1 and h−1. Modulo the period the corresponding powers of W
have respectively no canonical twist and one canonical twist.
The two Ext groups are dual.

For k/F separable algebraic, k is countable. By the
[individual criterion](2027-01-01-010703-individual-rigid-presentations-and-cluster-tilting.md)
and [the reduction in the fivefold proof](2027-01-01-015909-an-infinite-two-cluster-tilting-subcategory-in-a-finite-module-category.md#what-to-detect)
it suffices to prove the following assertion.

> For any bundle extension 0→B→B′→B→0 with nonzero class η and
> finitely many bundles B_j, some rigid coherent sheaf K admits
> a map f:B→K with f_*η≠0 and Ext^{h−1}(B_j,K)=0 for all j.

Indeed take a W-invariant object. Successive minimal right
approximations by W-orbits of shifts of T⊗L^{−n} for n large
clear b−1 consecutive cohomology residues modulo b in decreasing
order. The generators surject onto all cohomology sheaves in
the chosen residue by the spectral sequence and Serre vanishing.
The cone changes only that residue and the preceding one. Then
h further approximations moving the remaining residue down give
bundles by regularity. These steps preserve W-invariance and do
not increase the dimension of self-Ext¹. Each approximation can
be reversed for rigid presentability by the individual criterion.

If the result is nonrigid some first self-extension induces a
nonsplit extension on a cohomology bundle. Otherwise every such
map is a product of at least b+1 ghosts. As in the cited reduction,
the splitting of the cohomology extensions removes the first
edge class in the injective tower and gives two ghost factors.
The empty cohomological residues give the remaining factors
automatically through column b+1. This would annihilate the
Serre pairing because 2(b+1)>h and W preserves the object.
For a nonsplit cohomology extension the map f in the assertion
lifts to the appropriate shift of K. The only possible outgoing
differential from column zero has length b+1=h−1 and vanishes
by the Ext condition. Its lift detects the original extension
since an extension of the lifted map would give an extension of
f on cohomology. By duality a first self-extension factors
nontrivially through a shift of the W-orbit of K, giving a
strict drop by the individual criterion. Induction proves rigid
presentability for every object as required.

## From a bundle extension to finitely many points

The [determinant construction](2027-01-01-015909-an-infinite-two-cluster-tilting-subcategory-in-a-finite-module-category.md#from-a-deformation-to-a-finite-set-of-conditions)
gives n large, a finite geometrically reduced set Z of coarse
points with at most one marked coordinate each and a map
f₀:B→Lⁿ vanishing there that does not extend to B′ while still
vanishing there. Also Ext^{h−1}(B_j,Lⁿ)=0. We recall the details
of its use in these charts.

Take h−2 successive sufficiently positive coarse hypersurfaces to
cut down to a smooth surface. At each step choose transverse
intersections on all coordinate strata, using values and first
jets on the coarse strata. On the graded charts the same rank
conditions in the unmarked coordinates give smooth sections,
including in characteristic two. Restriction of η stays nonzero
by vanishing of H¹ of the sufficiently negative twists of the
endomorphism bundle on each preceding section of dimension ≥3.
For this vanishing one can use ordinary Serre duality on the
smooth coarse sections applied to the locally free pushforward.
The chart rings after these sections are still finite free over
the coarse charts.

By the tilting equivalence write [B]+[D₁]=[D₂] in K₀, with Dᵢ
sums of the line summands of T. This makes the character blocks
square on each orbit by derived restriction. On the surface a
general map D₂⊗L^{−c}→B⊕D₁ for c large has determinant curve C
smooth, transverse to single marked strata and missing all double
strata, and has line bundle cokernel M on C. Indeed on each
stratum the character blocks and their first tangential derivatives
are arbitrary by Serre generation of the coarse pushforward of
Hom followed by interpolation. A simple rank drop is one condition
and a singular determinant there imposes all the stratum
derivatives as well. Two deficient blocks cost two conditions
on the marked curves. On the unmarked surface corank two costs
four. The counts give the assertion also on the graded charts.

The induced map B|C→M detects η since Ext¹ on the surface
from B to D₂⊗L^{−c} vanishes by the same negative-twist argument.
Write M=Lⁿ|C(−Z) by a general section of Lⁿ|C⊗M⁻¹. At a marked
point with odd character the local invariant section is z
times a series in z², so has a simple forced zero for a general
choice. Elsewhere the high coarse twist gives simple moving
zeros and avoids the other marked points. Here Z on the graded
chart denotes the reduced zero, with z=0 at a forced point.
Lifting the composite B|C→Lⁿ|C to X by Serre vanishing gives
f₀. Any extension vanishing at Z would extend B|C→M, impossible.
These finitely many generic choices work over k by infinitude.
All geometric coordinates of Z are separably algebraic over F.
Indeed the coarse moving zeros are geometrically reduced and the
forced points are transverse intersections on the marked strata,
and k/F is separable algebraic.

Write Q for Lⁿ restricted to Z, with the trivial character at
marks. It suffices to construct a sum U of sheaves satisfying

* U⊕Lⁿ rigid, Hom(B′,U)=0 and Ext^{h−1}(B_j,U)=0 for every j,
* at each point of Z, depth at least three wherever U is nonzero,
  and pullback along all maps U→Q detects Ext¹(Q,Q).

Indeed take K to be the kernel of the evaluation

    Lⁿ ⊕ U⊗ₖ Hom(U,Q) → Q,

using ordinary restriction on the first summand. The
[rigid kernel argument](2027-01-01-021652-infinite-two-cluster-tilting-over-every-algebraic-extension-of-the-rationals.md#the-precise-reduction)
uses only Ext² from Q to this source vanishing, rigidity of the
source, the detection property and surjectivity of the map from
the endomorphisms of the two terms to maps between them. The
last assertion follows from all matrices on the evaluation
multiplicities and independent scalars at the points. Thus K is
rigid. The map with first component f₀ and other components zero
lands in K and cannot extend by Hom(B′,U)=0. The remaining Ext
vanishing follows since h−2>0 and the B_j are bundles.

## Imposing conditions on divisors

Work geometrically until the descent step below. The divisors used
on P are verticals x=v and closures of graphs

    x=y,       z=x+y,       z=xy,        y=f(x),

in distinct coordinates, with f a nonconstant polynomial. For
the two operations use the multi-homogeneous equations of
multidegree (1,1,1), so boundary points in the graph closure are
allowed. Let D denote pullback to X. Each D is a Cartier divisor
by local freeness of the chart rings over the coarse rings. Take
a line on D restricted from a line on X and pushed forward to X,
denoted by R_D. Each use may have its own twist. A control is
a geometric point on D with the fiber character of this line.

We will take enough controls to detect Ext¹(R_D,R_D) by
pushforward to the corresponding sum of skyscrapers Q_D under
fiber evaluation. Indeed this Ext is H⁰(D,O_D(D)). Resolve
R_D by two lines and use H¹(O_D)=0. The latter vanishing
follows from the divisor sequence on P by exact pushforward,
since the negative multidegree has at least one entry −1.
Consequently these normal sections are coarse forms of the
indicated multidegree modulo the defining form. The detecting
map is their evaluation by the same resolution. Thus a vertical
needs one control. A graph y=f(x) of degree l needs 2l+1 distinct
inputs since the restriction of O(l,1) to the graph has degree 2l.

For each of the two operations it suffices to use all triples
of 0,1,∞ on the graph. For multiplication, the points (0,0,0),
(0,∞,0), (0,∞,∞), (∞,0,0), (∞,0,∞), (∞,∞,∞) force the
coefficients of 1,y,yz,x,xz,xyz in any vanishing trilinear form
to be zero. The point (1,1,1) leaves just the defining relation.

For addition use (∞,∞,∞), (∞,∞,0), (∞,0,∞), (0,∞,∞)
to eliminate xyz,xy,xz,yz. Then (0,0,0), (1,0,1), (0,1,1)
leave only the defining equation. These checks use homogeneous
evaluation. In particular they also work in characteristic two.

Conversely a map from such a line to a point of matching
character detects the component of a self-extension of the
point obtained by differentiating the equation on the invariant
tangent space. This follows by lifting the fiber generator and
applying the equation, or from the two-term resolution of R_D.
In particular the marked coordinates contribute no derivatives.

Here are the rules for adjoining a finite stage of such divisors
to the rigid sum U₀ already constructed, initially zero. For each
entry form

    P_D = U₀ ⊗ Hom(U₀,Q_D),
    K_D = ker(R_D ⊕ P_D → Q_D)

using fiber maps and universal evaluation. Adjoin the K_D, retaining
U₀. By [the graph induction](2027-01-01-021652-infinite-two-cluster-tilting-over-every-algebraic-extension-of-the-rationals.md#rigidity-by-imposing-values-on-graphs)
the following conditions suffice in addition to the stated detection
of self-extensions of R_D.

1. Every control has nontrivial character and at least two marked
   coordinates. Different stages have disjoint control sets. A
   later line has no map to any earlier control skyscraper.
2. Within a stage shared points have equal characters. If another
   line in the stage has a map to a control skyscraper, it includes
   that same control.
3. At the controls in this stage, maps from earlier entries detect
   all invariant tangent directions. Off their own and preceding
   controls these entries have available the local summands R_D
   on their divisors, by the kernel sequences.
4. Distinct line entries have first Ext zero in both directions.
   For each R_D also require that it be first Ext-orthogonal to
   Lⁿ in both directions, with Hom(B′,R_D)=0 and
   Ext^{h−1}(B_j,R_D)=0.

To recall why the rules work, Ext¹ between an earlier kernel and
a later line vanishes both ways by 1, 4 and Ext² from an earlier
control to a later line vanishing by depth. At a new control
earlier sheaves have depth at least h−1 wherever nonzero, by 1.
First Ext between U₀ and K_D thus vanishes by depth and evaluation.
For two entries D,E at the new stage, including D=E, the map

    Ext¹(Q_D,Q_E) → Ext¹(P_D,Q_E)

is injective by 2 and 3, since only common controls contribute.
Hence maps K_D→Q_E extend to R_D⊕P_D. On R_D they factor through
Q_D by 2. After subtracting this composition with the evaluation
to Q_D, the remaining maps lift by universal evaluation through P_E.
Thus Ext¹(K_D,K_E) injects into Ext¹(K_D,R_E⊕P_E). This latter
group is a quotient of Ext¹(R_D⊕P_D,R_E⊕P_E) by depth, leaving
only the self term of R_D if D=E. A contributing self term must
push into the image of Ext¹(Q_D,Q_D), and its P_D component is
zero, forcing that image to be zero by injectivity. Detection
on R_D now suffices. The same kernel sequences propagate the
vanishings with Lⁿ, B′ and B_j by 1, 4 and the positive-degree
Ext vanishing from bundles into skyscrapers.

Condition 4 costs no restrictions on the graphs. Choose a fixed
coarse line M having at least three positive and at least three
negative entries. For any fixed bundle on X, twisting by M^v
kills cohomology in degrees 0,1,2,h−2,h−1,h for all large |v|.
Indeed push down to P. For sums of line bundles this follows by
Künneth. Embed an arbitrary bundle into a sum of ample lines
with bundle cokernel, by global generation of its twisted dual,
and repeat for the cokernels to give the low-degree vanishings.
Use duality for high degrees. Resolving each R_D by two lines
now gives 4 by taking successively large powers of M on the
finite list, independently of the induction order. Use a common
power on a single Galois orbit of verticals on one coordinate in
one stage, since different such verticals are disjoint.

## Realizing field operations

Call the first three coordinates the arithmetic coordinates.
Use the next four in cyclic order. For each of the four ordered
successive pairs (d,e) in this cycle we run the following
construction, treating every coordinate other than d,e as a
possible output. All controls for this pair have d=u. In phase i
they have e=αᵢ for

    (α₀,α₁,α₂,α₃)=(0,1,∞,u).

Use on all lines in phase i the character twist

    χᵢ = O(p_{d,u}) ⊗ ⨂_{i≤j≤2} O(p_{e,αⱼ}),

where p_{v,a} denotes the root divisor at a in coordinate v.
The independent coarse twists of condition 4 are understood.
The character at a control is always odd at the d-mark u.
At an earlier phase's controls a later phase's lines lack the
required odd degree at the earlier e-mark. In the other direction
the earlier characters agree with χᵢ at the present controls.

Keep both of the remaining cyclic coordinates different from u
at all controls, even when they are outputs. Unspecified coordinates
are zero unless a range of allowed values is explicitly stated.

### Phase 0. The graphs of the operations

Include the addition and multiplication graphs for any permutation
of the three arithmetic positions, and the equality graphs between
an arithmetic position and any other position outside d,e. Use
one entry per distinct divisor. For controls take **all** tuples
of marked values on each such graph with the indicated d,e and
the two remaining cyclic positions different from u. In particular
the triples and equality inputs 0,1,∞ above are available. There
are no invariant tangent directions, and incidence within this
one stage gives condition 2 automatically.

### Phase 1. Values in F

Any finite list of required elements of F can be generated by
finitely many operations from 0,1,u and the remaining tᵢ.
Include all intermediate values. We will use this for a finite
list determined in phase 2 below. At the first occurrence of each
new unmarked value v, construct the three verticals x=v for the
three arithmetic positions in one stage. Already marked values
need no vertical for tangent testing.

For v=tᵢ with i≥2 take its control with the corresponding extra
coordinate at its mark tᵢ and x=v. The earlier equality graph
tests the x-direction. For all other new v use an addition or
multiplication with the other two coordinates placed at previously
obtained values. Allow solving x+y=z for x and xy=z for x
with y≠0. Thus subtraction and division are included. At the
control the unmarked inputs are tested by their existing verticals,
and the old graph has nonzero derivative in the output direction.
All other coordinates are marked. This detects every invariant
tangent. The requested earlier lines have the matching character.

Each such stage uses the **same** phase-1 character. No control
from an earlier stage of the phase has the newly constructed
value in an arithmetic position, since only the output and
previously known inputs were used. Thus no new line has a map
to an earlier control. For the three new verticals at v their
controls are disjoint, since the other inputs are older values.
This proves all the stage rules for any finite number of operations.

### Phase 2. Polynomials

For each possible output coordinate x take the minimal polynomials
over F of the unmarked x-values required at Z. There are finitely
many. They are separable. For each such polynomial f use the graph

    y=f(x)

with y an arithmetic position different from x. Choose also an
arithmetic position z distinct from both. For each graph choose
2 deg f + 1 distinct a∈F and take controls with

    x=a,         z=a,         y=f(a).

Avoid the marks in all three positions, possible over the infinite
field F. Request the a and f(a) in phase 1. Use one common stage.
Whenever a selected point lies on other graphs of this stage add
it to their controls too. This enforces condition 2 without any
new points. The earlier verticals test y and z, and the equality
x=z tests the remaining x-direction. This holds also at points
added by incidence, since the earlier tests concern the point
alone.

### Phase 3. Roots

For each required unmarked value v in coordinate x take the
vertical x=v, including all its conjugates. At its one control
put all positions outside d,e,x at zero. These controls are
disjoint for distinct verticals and do not lie on one another's
verticals since every v is nonzero. The only invariant tangent
direction is x. The graph y=f(x) for the minimal polynomial of
v tests this direction because y=0 is marked and f′(v)≠0.

### Combining the four pairs

Run one pair after another. For a different pair the first
coordinate d′ in that pair is different from d. Its lines never
have odd degree at the d-mark u, even if d is their second
coordinate, by the choice of χ. The control sets of two pairs
are disjoint. A control has just d among the four cyclic positions
at u, or d and its successor e in phase 3. These subsets distinguish
the four starting positions. This verifies the inter-pair rules.
Every control has at least two marked coordinates so misses Z.

Finally at a point of Z fix any unmarked coordinate x. Of the
four pairs at most two are prohibited by having x as one of their
members. At most one more has its first member at a marked
coordinate of this point. Use any remaining pair. Its final
vertical at the given value of x has character twist O(p_{d,u}),
which is trivial at this point. It is locally available as a
summand and its fiber map tests precisely the x-direction.
Doing this for every unmarked position proves the detection at Z
and finishes the construction of U.

## Descent and the remaining assertions

All choices through phase 2 are over F, given the finite lists of
polynomials and interpolation inputs. Use in phase 3 the sums over
the separable Galois orbits over k. For a vertical defined over a
finite separable extension first take its kernel there with the
previous sum after extension, then restrict scalars. Its geometric
splitting is exactly the sum over that orbit. The control maps use
the actual line fibers, and universal evaluations commute with
extension. These assertions follow also from the graded charts
and the finite Hom calculations. Thus U exists over k. The
vanishings and detection descend by flat base change. This proves
the bundle assertion and hence existence. Adding projectives on
passing from stable modules gives both approximation properties
and the two Ext equalities.

A finite cluster tilting object is impossible. In the periodic
category its cohomology would be locally free on a dense scheme
open away from all marks. At a closed point there, take the
residue sheaf Q. On the regular local ring a nonzero first
self-extension of Q kills all maps from the proposed object
since the latter splits into shifted free modules there. The
approximation triangle would factor the extension through a sum
of shifts of free modules. Only shift h modulo m can receive a
nonzero map from Q, while only shift one can map nontrivially
to Q[1]. This is the [finite-object exclusion](2027-01-01-015909-an-infinite-two-cluster-tilting-subcategory-in-a-finite-module-category.md#infinitude-and-passage-to-modules).

For k/F transcendental use the [curve proof](2027-01-01-021710-a-curve-of-positive-genus-obstructs-rigid-presentations-after-adjoining-one-parameter.md)
with the algebraic closure of F inside an algebraic closure of k
as the constants. Its hypotheses on descent hold by the tilting
calculation and m>h. The proof on the scheme open is unchanged.
For the Mayer–Vietoris and integrality steps on the whole space,
graded affine charts give exactly the finite Hom and restriction
calculations used there. On each chart take degree zero instead
of invariants for a finite group. Affine intersections can be
taken by further localizations on P. In particular the trace on
the generic summand space is still integral over the local coarse
ring at a marked point, since the chart is finite and the Hom
is a finite module. Use the curve with coordinates (t,v,t,…,t)
where v²=t³−t outside characteristic two and v²+v=t³ in
characteristic two. This curve is generically unmarked, has
normalization of genus one, and is separable over the t-line.
The first coordinate can be specialized to any element of k
transcendental over F. The argument excludes even a presentation
by two rigid terms for the resulting closed point sheaf. This
proves nonexistence.

In particular, although one can now take k=ℚ(t), the algebra
over ℚ of Claim 107 is still excluded over this field. The
present construction incorporates t as a mark in the algebra
itself.
