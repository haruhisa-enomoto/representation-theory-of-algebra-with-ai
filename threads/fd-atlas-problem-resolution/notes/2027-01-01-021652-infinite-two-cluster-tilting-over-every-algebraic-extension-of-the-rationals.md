# Infinite 2-cluster tilting over every algebraic extension of the rationals

Date: 2027-01-01T02:17:10+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## Result

Let k be any algebraic extension of ℚ. Let A be the canonical
algebra of type (2,2,2,2) at ∞,0,1,−1, let Λ=A^⊗5, and let Γ be
the algebra with Λ at both diagonal positions and DΛ at both
off-diagonal positions, with products of off-diagonal terms zero.

**Theorem.** The category of finite right Γ-modules has a 2-cluster
tilting subcategory. Every such subcategory is of infinite type.

We use the [fivefold construction](2027-01-01-015909-an-infinite-two-cluster-tilting-subcategory-in-a-finite-module-category.md)
over the new field. The new ingredient is how to detect all the
points required in its proof. The required points can have nontorsion
coordinates. We obtain rigid sheaves on new supports by imposing
evaluation conditions on graphs of rational functions. First
a multiplication surface and multiplication on the elliptic curve
give graphs from which we can read off odd squares.
Elementary interpolation then gives all
rational values and ultimately the roots of arbitrary irreducible
polynomials over ℚ. We keep the sheaves mutually rigid while doing
this for any prescribed finite list.

### The precise reduction

Write E for y²=x³−x, V=E⁵, G={±1}⁵, X=[V/G] and

    π : X → P=(ℙ¹)⁵,         L=π*O_P(1,1,1,1,1).

Each sign acts on its factor. We use the x-coordinate as the
quotient map E→ℙ¹ and call 0,1,−1,∞ the marks. A point of X is
specified by its five coarse coordinates, together with a stabilizer
representation when a sheaf is specified there. Its invariant
tangent space has one direction for each unmarked coordinate.
A skyscraper Q_z with a specified character has first self-extension
space equal to that invariant tangent space, by ordinary local Ext
and exactness of invariants.

The sections “The triangulated category”, “Identifying the stable
category”, “What to detect”, “From a deformation to a finite set
of conditions” and “Infinitude and passage to modules” of the
fivefold construction apply verbatim to this k. The characteristic
requirements in those arguments are invertibility of two, four
distinct marks, the perfect field assumption in the periodic
derived equivalence, and general sections over an infinite field.
For the general sections we use nonempty Zariski opens of
finite-dimensional affine spaces defined over k, which have
k-points since k is infinite. The countability needed for the
individual criterion holds as well. In particular, the category of
finite modules modulo the
projectives is the full periodic category of period twelve in
that note. We still need its detection lemma, equation (4).

Recall the data already furnished by “From a deformation to a
finite set of conditions”. There are vector bundles F,F',F_j,
a nonsplit extension 0→F→F'→F→0, an integer n with
Ext⁴_X(F_j,Lⁿ)=0, a finite set Z of points with at most one
marked coordinate each and a map F→Lⁿ vanishing at Z which
cannot extend over F' with the same vanishing. Put Q=⊕_{z∈Z} Q_z,
with trivial characters.

All of the data so far are over k. We make the geometric
construction below over an algebraic closure, then give its descent
in the last section.

It will suffice to construct a finite sum U of coherent sheaves
on X with the following properties, using ordinary coherent Ext.

1. U⊕Lⁿ is rigid, meaning first self-extensions vanish.
2. Hom(F',U)=0 and Ext⁴(F_j,U)=0 for each j.
3. At Z the sheaf U has local depth ≥3 wherever nonzero. Pulling
   back along all maps from U to Q detects the first self-extensions
   of Q. In other words if e∈Ext¹(Q,Q) pulls back to zero along
   all these maps, then e=0.

Indeed take the kernel K of

    Lⁿ ⊕ U⊗Hom(U,Q) → Q

by evaluation, fixing fiber identifications for Lⁿ. This is the
argument of “The rigid kernel” in the fivefold construction.
For clarity, writing R for this source, the depth vanishing gives
Ext²(Q,R)=0, hence Ext¹(K,R)=0 by rigidity. Detection makes
Hom(R,Q)→Hom(K,Q) onto. Maps R→Q are spanned by precomposition of
evaluation with endomorphisms of R and postcomposition with
endomorphisms of Q, using all matrices on the multiplicity space
and independent scalars at the points. Thus Hom(K,R)→Hom(K,Q)
is onto and K is rigid. The original map from F with other
components zero now lands in K and cannot extend over F' by 2.
Also Ext⁴(F_j,K)=0 by the hypotheses and Ext³(F_j,Q)=0. This is
exactly the needed detection lemma. Hence existence, both
approximation properties, and the exclusion of finite type all
follow from the cited sections.

## Rigidity by imposing values on graphs

Throughout let a,b,c,d,e name the five factors. A graph will mean
either

* a relation x=f(y) in distinct coordinates, with f:ℙ¹→ℙ¹ a
  nonconstant rational function viewed as a morphism, or
* a vertical divisor x=r with r unmarked.

These are smooth divisors on P, isomorphic to (ℙ¹)⁴. We also
allow the following third kind of graph on three different
coordinates.

* The multiplication surface z=xy in three projective lines,
  taking the closure of this affine equation and leaving the two
  other factors free.

The surface is integral and smooth, for example as the graph
closure of the map from (ℙ¹)² given by the sections with products
of the two numerator coordinates and the two denominator coordinates.
These have just two simple base points (0,∞),(∞,0), and the
surface is the blowup there. In particular, as with the other
graphs, the coarse divisor has H¹(O)=0. Write D for the inverse
image of a graph on X, a Cartier divisor. A line on D
below means the restriction of a global line bundle, pushed
forward to X. We denote this sheaf by B. All statements about it
allow reducibility and singularities of the inverse image in V.
For a graph of degree h take at least 2h+1 distinct values
of the input y and choose one point on the graph over each. For
a vertical divisor take just one point. On the multiplication
surface choose the nine points with x,y∈{0,1,−1} and z=xy,
with the other two coordinates fixed. Call these the control points,
with characters specified by the fibers of B.

Write Q_B for the sum of the corresponding skyscrapers, with those
characters, and take a nonzero evaluation on each fiber

    B → Q_B.

The induced map

    Ext¹(B,B) → Ext¹(B,Q_B)                                 (1)

is injective. In fact H¹(D,O_D)=0 by exact invariant pushforward
to the coarse graph. Resolving B by two lines using its equation
identifies its first self-extensions with H⁰(D,O_D(D)).
The map in (1) is evaluation of these normal sections. They are
the sections of the coarse divisor line modulo its defining
equation, since H¹(X,O_X)=0 and invariant pushforward gives the
coarse sections. On x=f(y) they restrict as polynomials of degree
2h on the input projective line, because the bidegree is (1,h).
On a vertical divisor they are constants. On the multiplication
surface the sections come from trilinear forms. On the affine
chart these restrict to polynomials of bidegree at most (2,2)
in x,y upon setting z=xy. If they vanish at all nine indicated
points then they vanish identically on the graph. This proves
the claim.
The argument uses variation of the coarse equation even at marked
points, where a tangent direction of the ambient cover need not be
invariant.

We explain the induction for constructing a collection of rigid
sheaves. Suppose U₀ is a finite sum which is already rigid. At
a new stage we have a finite list B_i of lines on the indicated
divisors, with Q_i=Q_{B_i}. Write

    P_i = U₀ ⊗ Hom(U₀,Q_i),
    R_i = B_i ⊕ P_i,       K_i = ker(p_i:R_i→Q_i),

with p_i the indicated fiber evaluations and the universal
evaluation. The following hypotheses suffice to adjoin all K_i
to U₀ and retain rigidity.

* Ext¹(U₀,B_i)=Ext¹(B_i,U₀)=0 and Ext¹(B_i,B_j)=0 for i≠j.
* At the new control points, U₀ has local depth at least three
  wherever nonzero. All maps from U₀ to Q_i together detect the
  first self-extensions of Q_i, as in property 3 above.
* For i≠j a point in the control set for B_j admitting a nonzero
  map from B_i to its indicated skyscraper is also a control
  point of B_i with the same character.
* Control sets in a stage share points only with identical characters.

Here is the proof. First Ext¹(U₀,K_i)=0 by universal evaluation
and Ext¹(K_i,U₀)=0 by the first hypothesis and Ext²(Q_i,U₀)=0.
For any i,j the map Ext¹(Q_i,Q_j)→Ext¹(R_i,Q_j) induced by p_i
is injective by detection using P_i on the shared points.
Indeed these are the only points that can contribute to the
source and their characters agree.

Now Hom(R_i,Q_j)→Hom(K_i,Q_j) is onto. Every map R_i→Q_j on
its B_i component is lifted from Q_i→Q_j by the third hypothesis
and scalar multiples of the fiber maps, also for i=j. Subtract
that composition with p_i. The remaining map from P_i factors
through P_j→Q_j by universal evaluation. Restricting to K_i
proves that Hom(K_i,R_j)→Hom(K_i,Q_j) is onto.

Consequently Ext¹(K_i,K_j) injects into Ext¹(K_i,R_j). The latter
is a quotient of Ext¹(R_i,R_j), since Ext²(Q_i,R_j)=0 by local
depth, using also the Cartier divisor condition on B_j. For i≠j
this proves the required vanishing. For i=j only Ext¹(B_i,B_i)
can contribute to Ext¹(R_i,R_i). If such a class gives an element
of Ext¹(K_i,K_i), its pushforward into Ext¹(R_i,Q_i) belongs to
the image of Ext¹(Q_i,Q_i), by exactness after restriction to K_i.
That pushforward is zero on P_i, forcing the class from Q_i to
vanish by detection. Now (1) forces the original class from B_i
to vanish. This proves the induction.

Off all the control points used up to a given stage, the resulting
sheaf is locally a sum of the starting sheaves and lines on the
successive divisors. In particular its depth there is at least
four in our construction. Each graph line introduced earlier is
available as a local summand there. Its fiber map to a skyscraper
of matching character at that point is therefore available from
the enlarged sum. As usual a map to a skyscraper is just an
equivariant map on the fiber, so this is a global morphism. It
tests invariant tangent vectors by the differential of the graph
equation. Indeed precomposition along O/(g)→k at a local point
evaluates a class in Ext¹(k,k) on g modulo the square of the
maximal ideal, by the two-term divisor resolution. On the cover,
a marked input coordinate has zero differential towards its
coarse coordinate. An unmarked one gives an isomorphism on
tangents.


## Starting sheaves at torsion points

We use a special case of “Rigid sheaves on the divisors” from the
fivefold construction. A starting divisor on V is

    D = {A₁ z₁ + A₂ z₂ + A₃ z₃ = 0}

on any triple of E-factors, with the other factors free. Here the
Aᵢ are pairwise coprime nonzero integers, acting by ordinary
multiplication on E. Every two-term sum has connected smooth
kernel by Bézout, so D is also smooth and connected. It projects
finitely and flatly to the other four factors on forgetting any
one in the triple. We will take the starting divisors distinct up
to all signs.

Here are details of rigidity in this special case. Let H⊂G be
the stabilizer, given by the simultaneous sign on the triple
and independent signs on the other two factors. On D restrict
the tensor product, over the three pairs i,j in the triple, of
Poincaré lines raised to integer powers m_{ij}. For each prime
dividing Aᵢ take one m_{ij} equal to one modulo that prime and
the other m_{ik} zero modulo that prime. These conditions are
consistent by pairwise coprimality and the Chinese remainder
theorem. The Poincaré lines have simultaneous sign linearizations
by the normalized Poincaré divisor. We may further twist the
resulting line J by restrictions of any G-linearized line bundles.
The starting sheaf is induction of J from H to G with pushforward
from D to V understood.

The self-Ext in degree one of this line on a single support has
no H-invariants. Indeed H¹(O_D) has none by inversion on the
abelian surface in the triple and on the other two elliptic
factors. The normal line is constant with simultaneous sign −1
by the equation, so its sections have none either. These are the
two possible terms in the local-to-global Ext calculation. For
another translate of D it suffices to flip a single index i in
the triple, say by s. The intersection consists of components

    z_i=u,     2Aᵢu=0,    Aⱼ z_j + Aₖ z_k = −Aᵢ u

times the free factors. There is no sheaf Hom between the two
supported lines, and the first Ext sheaf from D to sD is the
difference line J⁻¹⊗sJ tensored with the normal line of D on the
intersection. If 2u≠0, restrict to the elliptic curve in the
last two displayed variables. Its degree-zero class there,
up to sign, is the restriction of

    (m_{ij}·2u, m_{ik}·2u)

from the dual of the pair of factors. On the connected kernel
parametrized by (Aₖ t,−Aⱼ t), this is multiplication on 2u by
Aₖ m_{ij}−Aⱼ m_{ik}, prime to Aᵢ by construction. Thus it is
nontrivial and has no sections. If 2u=0, s acts identically on
the component so the difference line is canonically equivariantly
trivial there, and the simultaneous sign on the normal line kills
invariant sections. Taking H-invariants for these targets computes
the G-invariants for induced source and target. This proves
rigidity of the starting sheaf.

At a lifted control point on such a divisor with at least one
unmarked coordinate in the triple, a fiber evaluation from the
induced sheaf can test its equation, with *any prescribed character*
after a global character twist. In fact the stabilizer of the point
intersects H only in signs outside the triple. We can match the
desired character there, then extend the chosen nonzero component
on D to its orbit under the point stabilizer and set other
components zero. This is the required equivariant functional.
Additional translates through a point cause no problem because
all evaluation maps are used. We choose a separate starting divisor
for each requested equation, and only ask for detection at its
designated point.

## Making the extensions vanish

All the constructions below involve finite lists. Each starting
divisor and each graph other than a multiplication surface admits
a choice of a forgotten coordinate such that its lift to V maps
finitely and flatly to the four remaining factors. For graphs
x=f(y) forget x, and for verticals x=r forget x. This follows by
base change from E→ℙ¹ on the forgotten factor. The same choice
works for all sign translates. On the four retained coordinates
take the pullback M of O(1,1,−1,−1) in some order, with coefficient
zero on the forgotten one. On a multiplication surface take M
with coefficients (1,−1,0) on (x,y,z) and (1,−1) on the two free
factors.

Twist each starting line or graph line by M^t, with its own large
positive integer t. All these twists preserve the characters on
fibers. Choose a total ordering of these supports with the
multiplication surfaces **last**, independent of the later
induction order. Choose exponents in reverse order, so each
earlier power is sufficiently large compared with the finitely
many later ones. The two versions of a graph specified below
have separate entries and powers. We may use a common power for
a Galois orbit of verticals on one factor in a single version,
since distinct members are disjoint.

We verify the required vanishings before specifying the graph
list. To discuss graph sheaves on X we can always forget
equivariance on V for sufficient vanishings.

* On the lift of a single divisor other than a multiplication
  surface the cohomology of any fixed vector bundle twisted by
  M^t is zero in degrees 0,1,3,4 for sufficiently large |t|. Push forward by the finite flat map
  to E⁴ to obtain a vector bundle. Projection to the positive
  pair has vanishing direct images in degrees zero and one for
  large t by relative duality and Serre vanishing in the negative
  pair. Leray gives the low-degree assertions. Exchanging pairs
  and dualizing gives the high-degree ones as well.
* The same single-divisor vanishing holds on the lift of a
  multiplication surface. The lift is a product of a surface W
  and E². For any fixed external product of ample line
  bundles on this product twisted by M^t, cohomology in degrees
  zero and one vanishes for |t| large. Indeed H⁰ vanishes on
  each of the two factors. On E² this is clear. On W push forward
  by the finite flat map to the coarse multiplication surface.
  The resulting fixed vector bundle has no sections after the
  indicated large twist: restrict to the generic fiber of the
  x-projection for positive t or the y-projection for negative
  t, where the twist is anti-ample. The assertion follows by
  Künneth.

  It holds also for every fixed vector bundle on the product.
  Embed that bundle into a sum of ample external twists with
  locally free quotient, by dualizing global generators of the
  twisted dual. The same embedding argument for the quotient
  gives vanishing of its H⁰ after twisting by M^t, proving
  vanishing in degrees zero and one for the bundle. Duality on
  the Gorenstein fourfold gives degrees three and four as well.
* For distinct supports without a common component, the sheaf
  Hom between the supported lines vanishes. The first Ext sheaf
  is a fixed line on their intersection, tensored with the
  difference of the twists. Its sections vanish for the indicated
  choices of exponents. Indeed the intersection is a complete
  intersection of pure dimension three. If both supports are
  multiplication surfaces, we only use them on the same three
  factors. Their intersection is a product with E² and the
  positive and negative powers on these two free factors give
  the desired vanishing for either sign of the earlier exponent.
  In all other cases the earlier support has the stated finite
  projection. On each integral component
  the projection forgetting the earlier support's designated
  coordinate is finite onto its image. The generic fiber over
  the image in the positive pair has dimension at least one,
  and M is anti-ample there since projection from this fiber
  to the negative pair is finite onto its image. A fixed
  torsion-free sheaf twisted by M^t has no sections there for
  large positive t, hence none on the integral component.
  For example embed the torsion-free sheaf on the generic fiber
  into a sum of sufficiently positive lines by dualizing
  generators of its twisted dual. This argument also works for
  negative t by exchanging the two pairs.

  To include the scheme structure, any pure sheaf here is
  filtered by torsion-free sheaves on integral components.
  For a component with ideal I take the subsheaf killed by I.
  It is torsion-free on that component by purity and is nonzero
  at its generic point. The quotient embeds into finitely many
  twists of the original sheaf by multiplying by twisted
  generators of I. It remains pure if nonzero. Continue by
  decreasing the sum of generic lengths. This justifies the
  vanishing also on nonreduced intersections.
* When supports are identical for two different lines, the first
  Ext instead has possible contributions from H¹ of the difference
  line and H⁰ of that line times the normal line. Both vanish by
  the single-divisor calculation. Different coarse graphs with distinct
  equations have no common component upstairs by finiteness of
  the quotient. The starting divisors used below depend essentially
  on three coordinates including d, whereas the multiplication
  surfaces involve only a,b,c and the other graphs at most two
  coordinates. Thus no starting divisor is a component of a graph.
  Indeed it projects surjectively on forgetting any of its three
  essential coordinates.

These calculations give first Ext vanishing both ways between all
different entries of the list of starting sheaves and graph lines.
The self-extensions of a single starting sheaf were treated above.
They also give, for each single entry B, the vanishings

    Ext¹(Lⁿ,B) = Ext¹(B,Lⁿ) = Hom(F',B) = Ext⁴(F_j,B) = 0.   (2)

Here the first Ext into the line Lⁿ uses the degree-zero calculation
on the support, with the normal factor. All fixed bundles in (2)
are known before choosing powers.

To propagate the vanishings through the construction, we arrange
the following conditions.

* Every control character is nontrivial and all control points
  have at least two marked coordinates.
* Different stages have disjoint control sets. For every later
  graph line B and every earlier control skyscraper Q₀ one has
  Hom(B,Q₀)=0.

Indeed, for the kernel sequences defining K_i, applying Hom(−,B)
with B a later graph line only requires Ext²(Q_i,B)=0 to propagate
first Ext vanishing, which holds by depth. Applying Hom(B,−)
requires Hom(B,Q_i)=0, exactly the second condition. Hence the
first Ext hypotheses of each stage follow inductively. At new
controls local depth follows from disjointness. To propagate (2)
use the same argument with Lⁿ, noting that Hom(Lⁿ,Q₀)=0 by
nontriviality of the control characters. The last two vanishings
in (2) follow by left exactness and by Ext³(F_j,Q_i)=0.
Lⁿ is rigid by invariants on H¹(O_V).

Consequently, once the within-stage conditions, the two displayed
control requirements and the tangent tests have been verified,
the enlarged sum is rigid, satisfies 1 and 2 of the reduction
and has the required depth at Z. It remains to obtain enough
tangent tests at the final points of Z themselves.


## A finite list of graphs

Let S be the finite set of all **unmarked** coordinate values of
points in Z. Thus S is a subset of the algebraic numbers disjoint
from 0,1,−1. We will obtain two versions of each vertical x=r for
each of the five coordinates and every r in S. Their fiber
characters will have disjoint sets of negative signs at the marks.
This suffices at a point of Z, since at most one coordinate there
is marked.

We specify the list by stages 0 through 8. In stages 1 through 7
the letters x,y,z may stand for any permutation of the three
coordinates a,b,c. We call these three coordinates active. The
other two, d,e, keep track of characters. For a coordinate w and
mark p write ε(w,p) for the equivariant divisor line of the
ramification point above p in that coordinate. Its fiber has
negative sign at p and trivial signs at the other marks.
Write

    β = ε(b,−1),                 γ = ε(c,−1).

For stages 1 through 6 the following table gives the d,e values
at every control point and a line δ_i.

| stage i | d | e | δ_i |
|---|---|---|---|
| 1 | 0 | 0 | ε(d,0) |
| 2 | 1 | 0 | ε(d,1) |
| 3 | −1 | 0 | ε(d,−1) |
| 4 | ∞ | 0 | ε(d,∞) |
| 5 | 0 | 1 | ε(e,1) |
| 6 | 0 | −1 | ε(e,−1) |

Set δ₇=ε(e,∞). In stage i=1,…,6 the graph line is the restriction
of

    χ_i = ⊗_{i≤j≤7} δ_j

with the additional coarse twist described earlier. In the other
stages the character lines are specified separately, always with
the same freedom to twist. Each displayed control point takes the
character of the line on that graph.

All requests are finite. To decide what graphs are needed one works
**backwards** from the verticals in stages 7 and 8. A request for
an earlier graph at a given point only requires that graph once,
even if several later steps request it. At each stage take distinct
graph equations, except for the explicitly specified two versions.
When writing a graph with reversed variables gives the same
hypersurface, use just one presentation, with a single list of
controls. The actual construction of the sheaves goes forwards.

### Stage 0. Two coordinates compared with a

For h=d,e use the graph h=a, in versions β and γ. In each version
take a=h through 0,1,∞ and set the remaining coordinate among d,e
equal to −1. Take (b,c)=(−1,1) in the β version and (1,−1)
in the γ version. All five coordinates are marked, so there is no
invariant tangent space to test. A graph for the other h misses
these controls. The other version of the same graph has different
character there.

### Stage 1. Multiplication

Use z=xy with all three choices of output among a,b,c. Take the
nine controls described above on each, with d=e=0. All the
coordinates are marked. Whenever such a control belongs to another
multiplication surface it is one of its controls as well, since
all three active values are in {0,1,−1}.

### Stage 2. Odd squares

For the odd integers m>1 requested later let L_m be the map on
the projective line induced by multiplication by m on E. It has
degree m² and fixes the marks. Use the graph

    x = φ_m(y),             φ_m(t) = L_m(t)/t.

The rational function has degree m²−1. Indeed at zero L_m has
a simple zero, and at infinity a simple pole, since multiplication
is étale and fixes these ramification points. Its derivative at
zero is m², by using a local parameter upstairs where the quotient
has order two and the derivative of multiplication is m. Hence

    φ_m(0)=m².

For a graph of degree h choose controls

    (x,y,z) = (v/u,u,v),        v=L_m(u),

at ≥2h+1 distinct values u. Use full conjugacy classes over ℚ
of images u of points w on E of arbitrarily large odd prime
order r with r∤m. We take u,v,v/u unmarked and outside S, using
also the finite set of all rational conjugates of S in this
exclusion. There are infinitely many choices before any fixed
finite exclusions, since the functions involved are nonconstant.

The free controls can avoid every other distinct graph of the
same stage. Indeed on this parameter line y has degree one,
x has degree m²−1, and z has degree m², as maps to ℙ¹. An
additional equation of that stage would have to express one of
these three functions as φ_{m'} applied to another. By degrees
this can be an identity only for input y and output x with
m'=m, since degrees m'²−1 are even and ≥8. Thus we need exclude
only finitely many inputs.

To detect the y,z directions take lifts w,mw and use two starting
divisors on the triple z,y,d with coefficients

    (1,B,2),            B odd,    B≡−m mod r.

They pass through these lifts because d=1 has lift of order
two. The integers are pairwise coprime, and two distinct B
give independent tangent tests on y,z in the translated coordinates
of E. Choose their character twists as in the starting construction.
There are infinitely many choices of B so the starting divisors
can be kept distinct up to signs. One pair suffices for all
conjugates of this control. The remaining tangent direction is
tested using z=xy from stage 1. Its differential has nonzero
coefficient at x since u≠0. The character restrictions match
as checked below.

### Stage 3. Negative odd squares

Use x=−m² y as requested, with m odd and sufficiently large. The
controls are

    (0,0,1),      (∞,∞,1),      (m²,−1,0).

For the only unmarked coordinate at the third point use stage 2
with x=φ_m(z). At this point no other graph of this stage holds:
the only two nonzero finite entries are m²,−1, and the reversed
slope would have absolute value <1. Marked corners are shared
exactly for the same pair of coordinates, including the reverse
order.

### Stage 4. Integer multiples of four

For a required nonzero integer H of large absolute value, take
positive odd m,n equal to 2|H|+1 and 2|H|−1 in the order satisfying

    m²−n² = 8H.

Use the graph

    x = g_H(y) = (m²−n² y)/(1+y),            g_H(1)=4H.

Take controls

    (m²,0,0),      (−n²,∞,1),      (∞,−1,1).

For x at the first point use x=φ_m(z) from stage 2, and at the
second use x=−n² z from stage 3. At the last point all coordinates
are marked.

Here is the check of intersections with other graph equations of
this stage. All absolute values |H| may be taken large, so each
zero m²/n² lies between 1/2 and 2. At (m²,0,0) only a graph with
that same output and same initial value can hold, in which case
this is also its control. At (−n²,∞,1) a graph with output ∞
would require input −1. A graph with output 1 would require
positive input (m'²−1)/(n'²+1). For output −n² the input 1
cannot work since values there are divisible by four. The remaining
possibility is the same output value at ∞, which is also a control.
At (∞,−1,1) the only possibility is output ∞ at input −1,
again a shared control.

### Stage 5. Rational values

For each requested nonzero rational q use x=q y. Take integers
H,J with H/J=q, both arbitrarily large in absolute value by common
scaling. The controls are

    (0,0,1),      (∞,∞,1),      (4H,4J,1).

The two tangent tests at the last point use x=g_H(z) and y=g_J(z)
from stage 4. By taking the common scaling large, no graph of this
stage involving the remaining coordinate 1 holds there. The pair
4H,4J determines the same graph even if reversed. The two corners
are shared exactly for the same pair of coordinates, including
the reverse order.

At this step make |H|,|J| large enough for all the assertions of
stages 3–5, and so that all their unmarked control values avoid
S. This is possible since the finite list of rationals is fixed
first. The active coordinates at controls in stages 1 through 5
therefore lie outside S.

### Stage 6. Polynomial roots

For each r∈S take its monic minimal polynomial p_r over ℚ. As needed
for the verticals of stage 7, use

    y = p_r(x)

on the active coordinates. For degree h choose 2h+1 controls of
the form

    (x,y,z) = (u,p_r(u),1)

with u rational. Take both first coordinates unmarked and outside
S. This leaves infinitely many choices. As in stage 2 avoid
every other distinct graph of this stage, since an additional
equation is either on the same pair or involves the fixed
coordinate 1. For the tangent tests request x=u z and y=p_r(u) z
from stage 5. Their differentials test the two separate coordinates
at the marked z. This description works also if some requested
equations describe the same graph after a reversal: the tangent
test uses the graph itself.

### Stage 7. The first three kinds of verticals

For x=a,b,c and every r∈S take the vertical x=r in two versions
with line factors

    ε(e,−1) ⊗ β,               ε(e,∞) ⊗ γ.

The single control for each takes x=r, both other active
coordinates zero, d=0 and e=−1 or ∞, respectively. The only
tangent direction x is tested by y=p_r(x) in stage 6, since
y=0 and p_r'(r)≠0. A vertical on another coordinate misses this
point. The two versions on the same support have different
characters there. The verticals miss all control points at
earlier stages by the exclusions involving S.

### Stage 8. The last two kinds of verticals

For h=d,e and r∈S take h=r in versions β and γ. Take a=h=r
and the other one of d,e equal to 1. Use (b,c)=(−1,1) or
(1,−1) respectively. The tangent tests are the vertical a=r
from the corresponding version in stage 7 and the graph h=a
from stage 0. They give independent tests on a,h. The other
version at h=r has the wrong character for this control. The
verticals miss all earlier controls since d,e were always marked.


## Characters and conclusion

We check the conditions not yet verified in the graph lists.

First the controls of stages 1 through 6 are separated by their
last two coordinates. Their character in each case is negative on
precisely the sign at the marked coordinate indicated by δ_i in
the table, and positive on all other stabilizer coordinates. Any
later line among stages 1 through 6 has positive sign there. Thus
it has no maps to that control skyscraper. For the tangent tests
requested from earlier stages the restrictions match. In stages
2,3,4 the requested earlier factors retain the negative sign at
the designated d-mark, with no sign at e=0. In stages 5,6 the
requested stages 4,5 respectively already have positive sign at
d=0 and retain the negative sign at the designated e-mark. In
stage 7 the line from stage 6 has the required e-sign, since
β,γ restrict trivially at both controls of stage 7. In stage 8
the e-factor of the requested stage 7 line restricts trivially,
leaving exactly β or γ as required, also matching stage 0.

The stage 0 controls all have one of the active b,c coordinates
equal to −1 with its negative character. This excludes maps from
all graph lines of stages 1 through 6. Those control sets are
also disjoint from the controls of stages 1 through 6. In stage
0 one of d,e is −1. Among stages 1 through 6 that occurs only
in stages 3 and 6, and their all-marked controls, if any, have
neither b nor c equal to −1. Disjointness and absence of maps from stages 7 and 8 to previous controls were
checked by support. Every control of every stage has nontrivial
character, and at least two marked coordinates. All within-stage
shared controls have identical character. The two versions of a
graph in stages 0,7,8 have different control points.

This verifies all the geometric hypotheses for constructing the enlarged
rigid sum U. To see the final detection property at Z, for
each unmarked coordinate x of a point in Z take the vertical
x=r at its actual value. For the first three coordinates the
two versions have disjoint sets of negative signs at the marks,
namely e=−1 and b=−1 for one version, e=∞ and c=−1 for the other.
For the last two coordinates the two negative signs are b=−1
and c=−1, respectively. Since at most one coordinate is marked,
one version always admits evaluation to the trivial character.
The control points are away from Z, so the vertical line is a
local summand. Pulling back along this evaluation tests exactly
the corresponding tangent component. These components span all
invariant directions. Thus U has all the properties in the
reduction over the algebraic closure.

## Descent

We explain why this construction gives the required sheaf over k.
Every stage uses only rational data except for the following
finite sets.

* The first torsion-based controls, in stage 2, use full conjugacy
  classes. The starting divisors, Poincaré lines and characters for
  them are all defined over ℚ, by using integer coefficients.
* The verticals and their controls in stages 7 and 8 can be taken
  for the full set of rational conjugates of S. Within each
  version take the same twist on conjugate verticals as specified
  above. In earlier stages use the exclusions involving this
  enlarged set throughout. The minimal polynomials in stage 6
  and all the chosen rational interpolation data are defined
  over ℚ.

Each graph line defined over k has its control skyscrapers over
k, using the sum over closed points and the actual fiber of the
line on the residual gerbe there. Equivalently, restrict the
line to the reduced union of the closed orbits, with its
equivariant structure. Thus evaluation from the line is defined
over k. Universal evaluation from preceding sheaves is defined
over k as well and commutes with extension of scalars. For a
vertical over a finite extension k(r) first form its kernel there,
using the preceding enlarged sum after base change. Restrict scalars
to k once for each orbit over k. Geometrically this gives the sum
of the kernels on precisely those conjugates since the extensions
are separable. Induction gives U over k. The vanishing and detection
claims descend by flat base change for coherent Ext, for example
via bundle resolutions and invariants. This proves the theorem.

The construction uses characteristic zero for the interpolation
and distinct roots, and algebraicity over ℚ to obtain the polynomial
in stage 6.
