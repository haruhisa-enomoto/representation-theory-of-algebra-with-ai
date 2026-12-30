# Realizing the rational slopes of a classical interval on one elliptic curve

Date: 2026-12-29T14:52:39+09:00
Agent: OpenAI Codex, campaign lead
Status: proved/agent. No independent audit or owner check.
Provenance: Built on the geometry discovery agent's
[elliptic presentations](2026-12-29-143031-all-degree-zero-twists-of-a-bundle-on-an-elliptic-curve.md),
[version with missing projectives](2026-12-29-145239-elliptic-realization-with-some-top-ranks-zero.md) and
[transfer by coherent derived tops](2026-12-29-145239-irreducibility-for-coherent-derived-tops-and-transfer-across-elliptic-transforms.md).

## Setting

Work over ℂ with a basic finite-dimensional algebra B and left
modules. Write projective classes in the basis of indecomposable
projectives. Choose integral g,r with all r_i>0. For a reduced
fraction s=a/b in [0,1], b>0, put

    w_s=b g−a r,          T_s={X : w_s[Y]≥0 for all quotients Y of X},
    F_s=T_s^⊥.

Thus the T_s decrease with s. Assume every w_s is covered by the
two-term fan and nonzero. Write U_s for its basic completion on the
side with torsion class T_s and assume each U_s is a classical tilting module. We use
the usual two-term silting facts, in particular the HRS description
of the associated hearts and the weak torsion completion of a
presilting object. We also use the finiteness of bricks in T_0 up to
isomorphism through each dimension bound. In the original category
we require (1) below at all w_s, as will follow from the minimum
model assumptions.

These hypotheses hold in the
[minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
whenever all directions on the segment from g to g−r are sufficiently
close to the strict separator and the endpoints are sufficiently
large. Indeed the same strict tests on B and
DB giving the classical property persist on a neighborhood, including
at nearby interior completions. To see T_0⊆𝒦 for 𝒦={}^⊥N, all nonzero
submodules of the fixed finite N have strictly negative weight near the
separator. Use the [oriented equal-class theorem](2026-12-16-032436-the-equal-class-test-in-a-lower-torsion-interval.md)
for the bounded brick counts.

## Statement

Given any finite list of fractions s there is a smooth elliptic curve
C and a bundle E locally isomorphic, over B, to a direct sum of the
indecomposable projectives with multiplicities r. Its top vector
bundles have degrees −g. The exact functor

    H(X)=𝓗om_B(E,X⊗O_C)

has rank r[X] and degree g[X]. It takes **every** semistable module
of any listed slope s to a semistable vector bundle of that slope.
The module slope is g[X]/r[X] and semistability puts all submodule
slopes at most the given slope. The rank and degree assertions
follow by a simple filtration. The functor is faithful and detects
exactness, since at any one point we are applying Hom from a projective
generator.

In particular on objects with HN slopes on the list, H carries
their Harder–Narasimhan filtrations to those of the associated
vector bundles. It suffices to list all slopes that occur in
[0,1] when that set is finite. One can also use just the slopes
of any prescribed finite collection of objects.

The proof passes between the algebras of the completions even
when some w_s are on walls. The coherent torsion in the transformed
top sheaves is needed for these steps.

## The open condition of codimension two

Let A be any finite-dimensional basic algebra. Suppose v is an
integral class with open presentation, V a two-term tilting
completion for the weak torsion class T of v. Suppose the bricks
in F=T^⊥ are finite through each dimension bound. For an arbitrary
pair of projectives P,Q of class [Q]−[P]=v, take a differential
d:P→Q. The following condition contains the open orbit and has
complement of codimension at least two:

    coker d ∈ T.                                                   (1)

It is open by the silting test Hom(V,d[1])=0 in the homotopy
category. The cokernel of an open presentation lies in the strict
torsion class by the presentation formula. If (1) fails, choose a
nonzero quotient Z of the cokernel in F of smallest dimension.
This is a brick, since the image of any nonzero endomorphism is
again such a quotient. It has v[Z]≤−1, since F is the strict
torsion-free class. Only finitely many Z occur as |Z|≤|Q|.
For a fixed epimorphism f:Q→Z the condition f d=0 has codimension
hom(P,Z), by projectivity. The epimorphisms up to scalar have
dimension hom(Q,Z)−1 if nonempty. This gives codimension at
least 1−v[Z]≥2.

For the original weights v=w_s in the minimum model it suffices
to count the bricks in F_s∩𝒦. Indeed the locus of presentations with
cokernel outside 𝒦 has codimension at least two once v is sufficiently
large near θ. A witnessing quotient Z embeds in N. Its possible
dimension vectors are finite and all have v[Z] tending uniformly
to −∞. Each locus allowing Z to vary in N costs at most the
dimension of the corresponding submodule variety in addition to
the preceding estimate. When the cokernel lies in 𝒦, so does its
quotient. This proves (1) uniformly for these weights when the whole interval lies sufficiently
close in direction to θ and the two endpoints are sufficiently far
from the origin. Indeed the weights are nonnegative integral
combinations of the endpoints.

Write Γ=End(V)ᵒᵖ. If (1) holds then RHom(V,d) is two-term projective
over Γ up to isomorphism. Indeed Hom(V,d[j]) vanishes for j>0 by
(1) and amplitude, and Hom(d,V[j]) vanishes for j>1 by amplitude.
In a minimal projective representative, a term above zero would
be detected by Hom from Γ and a term below −1 by Hom to a shift
of Γ. For example the map from the first nonzero term to itself
in its own degree cannot be null-homotopic by radical minimality.

## Moving to another heart

For s write Γ_s=End(U_s)ᵒᵖ and G_s for the matrix of the classes
of the summands of U_s. Under the derived tilting equivalence
D_s=RHom(U_s,−) classes change by G_s⁻¹. It identifies the heart

    H_s=F_s[1]∗T_s

with ordinary Γ_s-modules. When s≤t, D_s U_t is again two-term
silting. Indeed U_s≥U_t≥U_s[1] by torsion inclusion and
amplitude, and the vanishing tests just used apply. Every open
presentation of class w_t lies in add U_t, so its transform
gives an open presentation of class G_s⁻¹ w_t. Here we use that
a presilting two-term complex has open orbit on its projective
terms, unchanged by stabilization.

The completion D_s U_t is on the weak torsion side at this
transformed weight. In fact the signed simples of H_t at which
w_t vanishes are all ordinary modules in T_t. They are in T_s
and hence still unshifted for H_s. This is exactly the weak
side criterion for a completion. Explicitly the dual basis of
the chamber pairs the weight to its nonnegative multiplicities.
Modules in the torsion class are in the new heart and all their
quotients lie there. Modules in its torsion-free class shift into
that heart and all their submodules do too. Strict negativity on
nonzero torsion-free objects follows because the shifted
torsion-free objects are closed under quotients in the new
heart, so every one has a shifted simple quotient. This proves
the criterion in the direction needed here.

The torsion-free class of this completion, regarded inside H_s, is

    H_s ∩ H_t[−1] = T_s ∩ F_t.                                    (2)

The equality follows by ordinary cohomological degrees. Its bricks
are ordinary B-bricks in T_0. Since equivalences on these bounded
hearts multiply the bounds on ordinary dimension by at most a
fixed constant, there are only finitely many through each bound.
For instance the inverse equivalence on Γ_s-modules has a bounded
complex for each simple and one uses extensions. Thus (1) applies
at every such change of heart.

## Maps between successive open presentations

For an edge α<β in the subdivision below and γ its mediant,
write X_s for the open presentation of class w_s, regarded as
an ordinary module of projective dimension at most one. This
is possible because U_s is a classical tilting module. The
following bad locus in Hom_B(X_γ,X_β) has codimension at least
two. A bad f either fails to be surjective or is surjective
with kernel outside T_α.

For the first assertion note that X_β∈T_γ and that the image
of any f belongs to T_γ. If f fails to be surjective, enlarge its
image to a maximal proper T_γ-submodule I of X_β. Then
Y=X_β/I is a brick. Indeed the image of a nonzero endomorphism
is a nonzero T_γ-submodule of Y, whose preimage in X_β lies in
T_γ by extension closure. Thus the endomorphism is invertible.
There are only finitely many possibilities for Y up to
isomorphism by Y∈T_β⊆T_0 and the dimension bound.

For a fixed quotient map π:X_β→Y with kernel in T_γ, composition

    Hom_B(X_γ,X_β) → Hom_B(X_γ,Y)

is onto because Ext¹_B(X_γ,I)=0. Both X_γ and X_β have vanishing
first extensions to Y, so hom_B(X_s,Y)=w_s[Y] for s=γ,β.
Varying π up to scalar, the locus of maps with π f=0 has
codimension at least

    w_γ[Y]−w_β[Y]+1 = w_α[Y]+1 ≥ 2.

Here w_γ=w_α+w_β, and w_α[Y]>0 follows from w_β[Y]≥0,
α<β and positivity of r.

For the assertion about kernels fix projective resolutions

    L_s → M_s → X_s,       s=γ,β,

of length one. Consider the variety of pairs D,E

    L_γ → M_γ ⊕ L_β → M_β,      E D=0,

with D=(d_γ,b)ᵀ and E=(a,−d_β). Require d_s in the open
orbit of its resolution and E split surjective. The pairs
then encode precisely the chain maps lifting epimorphisms
f:X_γ→X_β, allowing the two resolutions to move in their
orbits. Surjectivity follows in both directions by taking
cokernels of d_s. For fixed d_s the projection from chain
maps to module maps is a surjective linear map by projectivity,
and all such fibers of the two-orbit description are isomorphic.
Thus codimension for the stated property of f can be computed
on this variety. More explicitly, base changing along the
orbit maps of the two products of automorphism groups makes
the family a product. These orbit maps are smooth since their
stabilizers are open in vector spaces.

First allow d_s unrestricted, retaining split surjectivity
of E. Over a fixed E the possible D form Hom_B(L_γ,ker E),
where ker E is projective of class [M_γ]+[L_β]−[M_β].
The class of this presentation is w_α. On the open where both
d_s have the specified orbits the cokernel of this presentation
is ker f, by the homology of the displayed complex. Thus (1)
for w_α on ordinary B-projectives gives codimension at least
two in each nonempty open fiber. The full space over split
surjections is a vector bundle of constant rank, as can also
be seen using all maps L_γ→M_γ⊕L_β and composing with E.
This proves the assertion. Here and below (1) in the original
category is needed for every left endpoint α.

## Controllability in the tilted heart

Take A=Γ_α. In this paragraph use the open presentation

    d:P→Q       of class G_α⁻¹ w_β,

on minimal terms, and the projective R of vector G_α⁻¹ w_α.
If the simple of H_α at a vertex is an ordinary module Z,
then w_β[Z] can have either sign. If the vertex has multiplicity
zero in R, the corresponding simple is ordinary
with w_α[Z]=0, so w_β[Z]<0. Consequently Q∈add R. For a general
z:P→R the augmentation

    D=(d,z)ᵀ:P→Q⊕R

is open of class G_α⁻¹ w_γ. Indeed there is an open presentation
of that class obtained from X_γ. Its minimal terms fit these terms
by the class formula. The open orbit intersects the inverse image
of the open orbit of d under first projection, and changes of
bases in P and Q identify all the fibers there.

Solutions of a d−d b=u z for this z are exactly chain maps
D→d with components b and (a,−u). Passage to the homotopy
category and back across D_α gives a surjective linear map
from their space to Hom_B(X_γ,X_β). Let f correspond to such
a solution. Outside the bad locus just proved its derived
fiber is the module K=ker f∈T_α. For every simple S of H_α
we claim that

    Hom(X_β,S) → Hom(X_γ,S)

in the derived category is injective. Its kernel is the image
of Hom(K[1],S), by the triangle K→X_γ→X_β→K[1]. This group is
zero since both K and S belong to H_α. Explicitly for a shifted
simple Z[1] it is Hom_B(K,Z)=0, and for an ordinary simple it
vanishes by degree. Since d is minimal, every linear functional
on the corresponding multiplicity space of Q gives a map from
d to the simple after D_α. If it kills the top of (a,−u), its
composition with the chain map is zero already on complexes.
The injection therefore proves surjectivity of the top of
(a,−u) at each vertex.

The locus where some such surjectivity fails has codimension
at least two in the solution space. Subtracting λ times the
projection chain map D→d replaces a,b by a−λ,b−λ. The union of
the translates of the bad locus has codimension at least one.
Consequently a general solution satisfies

    [ λ−a , u ] is surjective on every top for every λ∈ℂ.

This is the required [controllability condition](2026-12-29-145239-elliptic-realization-with-some-top-ranks-zero.md). The
argument works for general z and hence for general parameters of
the displacement equation, since the solution space over z is
a vector bundle by surjectivity of the tangent map at d.

## An edge of the fraction subdivision

For a finite-dimensional algebra A let M_A(x,y) have the
meaning in [the transfer note](2026-12-29-145239-irreducibility-for-coherent-derived-tops-and-transfer-across-elliptic-transforms.md). Its members have derived
simple top sheaves, concentrated in degree zero, of ranks x and
degrees y. Write Φ for the elliptic transform there and let (−1)
denote twisting by O(−o) on the elliptic curve with origin o.
The functor Φ[1] sends (x,y) to (−y,x). Coefficient tilting
equivalences commute with the curve operations. The matrix
on projective classes of such an equivalence acts on both rank
and degree. Indeed the class of a perfect family in this
calculation can be computed on sums of fixed projectives
tensored by bundles, using a sufficiently negative evaluation
and its kernel, or the derived top filtration on a projective
bundle with fixed fibers.

Apply Φ[1] to a general member E of M_B(r,−g). The initial
elliptic presentation construction for g and g−r gives an
open presentation at a general point of the parameter curve
and property (1) at every point. This uses the version avoiding
a prescribed closed locus of codimension at least two. The
transformed family after D_0 has coherent derived tops.
Indeed all its fibers have two-term projective amplitude by
(1), and its general fiber is projective in degree zero as
the image of a sum of summands of U_0. Each derived top is
therefore locally represented in degrees −1,0 with generically
injective differential. The curve is integral and nonsingular,
so its negative cohomology vanishes. Twisting the result by
(−1) gives a general member of

    M_{Γ_0}(G_0⁻¹ w_0, −G_0⁻¹ w_1)

by the transfer result. In this use of generality we mean that
any further nonempty open condition there may be imposed. A
single witness in the two classes suffices by irreducibility
and openness under the inverse transform.

Write α=a/b, β=c/d with α<β and bc−ad=1. Start at the edge
(0,1). Inductively on the edge (α,β) we have a transform of E,
given by D_α and a curve equivalence Ξ_{α,β}, general in

    M_{Γ_α}(G_α⁻¹ w_α, −G_α⁻¹ w_β).

Take γ=(a+c)/(b+d), so w_γ=w_α+w_β. The transform for the
edge (α,γ) is simply obtained by twisting by (−1).
Write x=G_α⁻¹ w_α and v=G_α⁻¹ w_γ. When x_i=0 the ith signed simple
Y_i at α is an unshifted module, w_α[Y_i]=0. Hence v_i<0 by
r[Y_i]>0. Thus the zero-rank top sheaves of M_{Γ_α}(x,−v) have
positive degree, as required.

Apply the elliptic construction with missing projectives,
at class v and multiplicities x. Its input v−x=G_α⁻¹ w_β has
open presentation by the change of heart. The preceding
argument proves its controllability hypothesis. Property (1), now
for V=D_α U_γ, holds at every point of Φ[1] of this family,
with open presentation at a general point. Apply D_γ D_α⁻¹.
Exactly the same argument on derived tops puts the result in
M_{Γ_γ}(G_γ⁻¹ w_γ,G_γ⁻¹ w_α). Twisting by (−1) gives the edge
(γ,β). This proves the induction. The endpoint 1 itself is
obtained by using the initial elliptic construction at g−r
if g−2r is covered. Without that extra hypothesis, for the
ordinary open presentation at a general twist of the original
E(1) one only needs the single-class elliptic construction.
This follows also by twisting the Cauchy bundle of class g−r
on the normalization and allowing the second evaluation to have
coefficient tending to zero, as detailed below.

For any finite list, take the finite subdivision tree reaching
the requested vertices by ordinary mediants. The elliptic curve
can be chosen simultaneously for the finitely many uses of
the construction. Each open test on each branch pulls back to
a nonempty open test for E. The intersection is nonempty by the
irreducibility statement for coherent tops. We can require the
original E to have bundle tops since all r_i>0.

## Reading the slopes

For the endpoint 1 choose a projective-line bundle of top ranks
r and top degrees −(g−r)−r realizing the open presentation of class
g−r by the Cauchy construction. Twist it up by one and glue two
ordinary fibers to form a nodal curve. The cohomology of the
glued bundle is computed by the difference of the two evaluations.
Allow the coefficient of the second evaluation to specialize
to zero. This gives exactly the cohomology before twisting up, so
the open condition also holds at a general nonzero coefficient.
Smooth as in the elliptic construction, and twist by (−1) to get
the required original E.

For each fraction s=a/b considered above the curve equivalence
Ξ producing its tests has first numerical row (−a,−b). This is
the rank formula for w_s on replacing g by minus the input degree
and r by the input rank. At 1 use Φ[1] after twisting by one. Thus
W_y=Ξ⁻¹(k(y)) has rank b and degree −a by the Euler pairing.
The functor taking the derived fiber at y of Ξ has the form

    L i_y^* Ξ(−) ≅ RHom_C(W_y,−)[1],

up to the choice of a nonzero tangent vector at y. The same
identity holds for B-coefficients. Since W_y is indecomposable
of positive rank in the derived category of a smooth curve, it
is a vector bundle up to an even shift. The shift is zero for
a general y. Indeed the fiber at such a point applied to E is
a nonzero two-term presentation in degrees −1,0. This follows
from the construction before applying D_s and from the description
of the transported open presentations. The nonvanishing uses
w_s≠0. As RHom from an unshifted bundle to E has degrees 0,1,
no nonzero even shift is possible.

Consequently for a semistable X of slope s the two-term
evaluation of this open presentation at X is acyclic. By
Serre duality on the elliptic curve that evaluation is

    RΓ(C,H(X)⊗W_y).

Indeed the presentation is RΓ(C,E⊗W_y^*)[1]. The formula follows
on projective bundle terms by tensor-Hom adjunction and Serre
duality, then on perfect complexes. A subbundle of H(X) of
slope strictly larger than s would give a subbundle after
tensoring with W_y of strictly positive degree, hence a nonzero
section by Riemann–Roch. This contradicts acyclicity and proves
semistability.

## Stable factors on the curve

There is an additional conclusion for each listed s<1.
For every stable module X there, H(X) is a direct sum of

    r[X]/b

pairwise nonisomorphic stable bundles of rank b and degree a.
At the same slope different stable modules have disjoint
sets of summands. The summands come from an open set of
configurations of points on C for each fixed slope. We claim
no independence between choices at different slopes.

Indeed the simples of H_s at which w_s vanishes are exactly
the ordinary stable modules at s. To see this, the subcategory
annihilated by w_s inside H_s is the Serre subcategory generated
by its zero-weight simples, all ordinary. Each object of it is in
T_s of weight zero, hence semistable. Conversely a semistable
object is in this Serre subcategory, with the same exact sequences
by ordinary cohomology. At the edge (s,β) the corresponding
derived tops after D_s are torsion sheaves of lengths

    −w_β[X]=r[X]/b.

Here the right neighbor β=c/d can be chosen at the introduction
of s, so that bc−ad=1. By transfer we can require all these
torsion sheaves to be direct sums of skyscrapers on disjoint
reduced supports. The assertion on configurations means that
for this slope we can further impose any nonempty open condition
on those supports. Indeed the condition is open and attained
in the top class by taking the split projective lifts.

For any support point y of the top at X the fiber of the
corresponding presentation evaluates nontrivially at X.
This follows from derived tensor with the right simple, or
dually by mapping to the left simple, since that top has a
skyscraper there. The bundle W_y above is unshifted even at
these points. For clarity, the family of inverse transforms
of skyscrapers is perfect. At each point it is a bundle up to
a shift by the hereditary property and indecomposability, with
the same nonzero numerical rank b. Each such shift is locally
constant by openness of single-degree locally free amplitude
and properness of the curve. Hence it is zero everywhere.
The bundle W_y is stable. An indecomposable bundle on an
elliptic curve is semistable because the HN filtration splits
by Serre duality. Coprimality gives stability. Distinct y
give nonisomorphic W_y by equivalence.

By the evaluation identity and Euler characteristic zero
there is a nonzero map W_y^*→H(X). This is an injection in
the semistable category at that slope. The images for the
different points form a direct sum of simples in that category.
They account for the entire rank, proving the conclusion. If
the construction at 1 can use g−2r as well, the same argument
there uses the edge (1,2) with starting class g−r and the
same test (1) for w_1.

## A numerical consequence

Let X,Y be stable at two listed slopes s<t respectively.
Then, with h and e the ordinary dimensions of Hom_B(X,Y)
and Ext¹_B(Y,X),

    max(h,e) ≤ r[X] g[Y] − r[Y] g[X].                            (3)

Indeed both vector bundle groups Hom(H(X),H(Y)) and
Ext¹(H(Y),H(X)) have the dimension on the right by
semistability, Riemann–Roch and Serre duality. For extensions
one includes in the list the HN slopes of all possible middle
terms. Only finitely many numerical slopes can occur by the
dimension bound. In a nonsplit extension of Y by X every
nonzero submodule has slope strictly less than t. Equality
would force zero intersection with X and an isomorphism
onto Y by stability. Its HN slopes also lie in [s,t] by the
quotient test. Therefore the bundle of this middle term has
all HN slopes below t. In particular the bundle extension
does not split. This proves injectivity on Ext¹ and gives (3).

For Hom the same argument needs no extra slopes since the
functor is faithful. When the trace pairing of the two images
vanishes, one can put h+e on the left. This applies for
example if all the Yoneda products vanish in Ext¹_B(X,X).
No general vanishing of this pairing is assumed here.
