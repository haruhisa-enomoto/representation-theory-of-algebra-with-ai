# Symmetric algebras with infinite 2-cluster tilting over precisely the algebraic extensions

Date: 2027-01-01T02:37:42+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## Result

Fix a prime field kₚ, including ℚ. There exists a finite-dimensional
**symmetric** kₚ-algebra Bₚ such that, for every extension k/kₚ,

    mod(Bₚ ⊗ k) has a 2-cluster tilting subcategory
              ⇔ k is algebraic over kₚ.

Every such subcategory is of infinite type.

Use the canonical algebra A, cyclic group H of order e, elliptic
curve E and constant field k₀ in
[the positive characteristic construction](2027-01-01-020651-infinite-two-cluster-tilting-over-every-algebraic-extension-of-a-finite-field.md#the-answer-over-these-fields).
In characteristic zero take k₀=ℚ, E given by y²=x³−x, H={±1} and
A of type (2,2,2,2) at ∞,0,1,−1. Take the ordinary trivial extension

    Λ=A^⊗5,          B=Λ⋉DΛ,          Bₚ=Res_{k₀/kₚ} B.

This B is symmetric by the pairing with the dual. Composing with
the field trace gives a symmetrizing form for Bₚ by separability.
As in the positive characteristic construction we can work over
an extension k of k₀ with these data. Indeed k₀⊗_{kₚ}k for a
general k/kₚ is a product of fields, with the constructions
possibly conjugated on different factors. Each factor is algebraic
over k₀ exactly when k/kₚ is algebraic. A product of module
categories has a 2-cluster tilting subcategory exactly when each
factor does, by restriction to factors and taking products. Here
and below we use finite right modules.

Our earlier arguments used the algebra Γ of ℤ/e-graded B-modules,
with Λ in degree zero and the dual in degree one. Passing to B
requires additional orthogonality on the graded side. We establish
this by keeping a finite collection of sheaves rigid together
with all its canonical twists. The geometric changes in constructing
this collection are the main point of the proof.

## Passage between the two algebras

Write F for forgetting the grading on a Γ-module and I for the
functor sending a B-module M to the graded module with one copy
of M in each degree, using the action of a homogeneous element
of B to pass to the corresponding copy. The two functors are
exact and adjoint in both orders, as is seen by taking the maps
on each component. Thus they preserve projectives and induce
triangle functors on the stable categories, denoted by the same
letters. For σ the grading shift,

    IF(N) ≅ ⊕_{i mod e} σⁱN,           FI(M) ≅ ⊕_{λ^e=1} M^λ.

Here M^λ denotes the module twisted by multiplying the degree-one
part of B by λ. The second decomposition is diagonalization of
the cyclic shift on the copies of M. The field contains the
characters and e is invertible.

The functor I takes a rigid B-module to a rigid Γ-module, where
rigid means having zero first self-extension. Indeed over an
algebraic closure every rigid module is isomorphic to each of
its twists M^λ. To see this even for arbitrary nonzero λ, in
the variety of module structures on its vector space the orbit
of M is open. The tangent space modulo the infinitesimal changes
of basis injects into Ext¹(M,M) by sending a tangent perturbation
of the action to the extension with this off-diagonal block.
Thus the tangent dimension is at most the orbit dimension,
giving openness since the orbit is locally closed. The same
holds for each twist because twisting is an autoequivalence.
The inverse images of these orbits partition the irreducible
multiplicative group into disjoint opens, so there is only one.
It follows by flat base change that Ext¹(M,M^λ)=0 over k for
all the indicated λ. Now use the decomposition of FI and
adjunction.

Consequently, if k/k₀ is transcendental there is no such
subcategory for B. Indeed, if a 2-cluster tilting subcategory
exists, every B-module has a presentation by two of its objects,
meaning an exact sequence

    0 → U₁ → U₀ → M → 0.

Use a right approximation, which is surjective since projectives
belong to the subcategory. Its kernel lies there by the
perpendicular equality. Taking M=F(N) and applying I, every
object N of the stable category of Γ is then a summand of a cone
of a map between two individually rigid objects. This contradicts
[the curve obstruction](2027-01-01-021710-a-curve-of-positive-genus-obstructs-rigid-presentations-after-adjoining-one-parameter.md#application-to-the-fivefold).

For any k, a finite 2-cluster tilting subcategory for B would
likewise give a **single fixed finite list** of Γ-objects whose
finite sums and summands suffice in those two positions. This
contradicts the [local argument excluding finite type](2027-01-01-015909-an-infinite-two-cluster-tilting-subcategory-in-a-finite-module-category.md#infinitude-and-passage-to-modules).
In detail, in the periodic category of the fivefold used there,
choose a closed point x of the unmarked open on which all
cohomology sheaves of the list are locally free. Localizing
at x, both terms of the presentation split into shifted free
modules by lifting cohomology bases. The residue field l has
a nonzero first self-extension u over the local ring. If l is a
summand of the cone, its projection followed by u kills the
presenting term, since maps from shifted frees to l occur only
in shift zero modulo the period. Thus u factors through the
other term shifted by one. This is impossible because a free
shift receiving a map from l has shift five modulo the period,
whereas a free shift mapping to l[1] has shift one.

Now suppose k/k₀ algebraic. We will use
[the individual criterion](2027-01-01-010703-individual-rigid-presentations-and-cluster-tilting.md)
on the stable category of B, with W_B=[−3] since B is symmetric.
The field is countable, so it suffices to present each object by
a finite W_B-stable rigid subcategory. The subcategory may depend
on the object.

Use the equivalence between the stable category of Γ and the
periodic derived category 𝒯 of X=[E⁵/H⁵], with period m=6e, as
in [the reduction for both weights](2027-01-01-020651-infinite-two-cluster-tilting-over-every-algebraic-extension-of-a-finite-field.md#the-reduction-for-both-possible-weights)
and [its characteristic-zero version](2027-01-01-021652-infinite-two-cluster-tilting-over-every-algebraic-extension-of-the-rationals.md#the-precise-reduction).
In 𝒯 denote tensor by the canonical line ω by τ. We have

    τ^e≅1,      Serre functor S=τ[5],       W=S[−2]=τ[3].

The cyclic group generated by σ corresponds to that generated by
τ[6]. Indeed on the stable side the Nakayama functor is the
grading shift or its inverse by the homogeneous Frobenius pairing
of degree one. To see this, the pairing identifies the graded
dual of B with B shifted by one as a graded bimodule. Equivalently
the dual of the cyclic block algebra Γ identifies with its regular
bimodule with the projective labels cyclically shifted on one
side, by pairing each diagonal entry with an adjacent dual entry.
The Nakayama functor on the stable category is S[1] by stable
Serre duality. This calculation does not require compatibility of
a chosen equivalence with an orbit functor.

Let 𝒢 be the finite group generated by τ and [3] up to natural
isomorphism. It contains σ and W, and [−3] descends to W_B.
Suppose every object in 𝒯 lies in C*C[1] for a finite 𝒢-stable
rigid C. Here C*C[1] consists of cones of maps between objects of
C. For each B-module M use such a presentation of I(M). By
adjunction and IF, add F(C) is rigid and is W_B-stable by
exactness. It presents FI(M), hence also the summand M by
summand closure from the individual criterion. This gives the
required presentations for B.

## Reduction with all canonical twists

We adapt [the reduction to detecting bundle extensions](2027-01-01-015909-an-infinite-two-cluster-tilting-subcategory-in-a-finite-module-category.md#what-to-detect)
to retain 𝒢-stability. The substantive extra condition on a
coherent sheaf R used in that argument is

    Ext¹_X(R,τʲR)=0  for every j.                              (1)

Then the 𝒢-orbit of R is rigid in 𝒯. Indeed the only possible
ordinary Ext degrees in [0,5] congruent to one modulo three are
one and four. The latter groups vanish as well by Serre duality.
We use coherent Ext on X except when explicitly working in the
periodic category.

To explain that this suffices, an object is a summand of a
𝒢-invariant object, by taking the sum of the orbit. Start with
a 𝒢-invariant object U. Use the right approximation triangles
of the individual criterion with finite 𝒢-stable rigid categories.
The cone stays 𝒢-invariant by uniqueness of minimal approximations,
and the dimension of first self-extensions does not increase by
equation (3) of that criterion, since W belongs to 𝒢. A presentation
of the cone by a finite 𝒢-stable rigid category gives such a
presentation of U. Indeed the universal extensions in
[the reduction of an individual tester](2027-01-01-010703-individual-rigid-presentations-and-cluster-tilting.md#reduction-of-an-individual-tester)
are taken by minimal approximations, hence the resulting categories
are still stable under every element of 𝒢. The rigid base case
uses add U itself.

For the first approximations we need a bundle R satisfying (1)
whose sufficiently negative twists supply generators of any
given coherent sheaf. Write L for the pullback of O(1,1,1,1,1)
from the coarse product, and M for the pullback of O(1,1,−1,−1,0).
Take one summand for every character of H⁵, the trivial underlying
line with this character times a power of M. Use distinct powers.
On each summand (1) follows since H¹(E⁵,O) has characters
nontrivial on one factor only, whereas every nonidentity power
of ω is nontrivial on all five. Between distinct summands the
first Ext vanishes upstairs by Künneth, since the difference line
has negative degree in two coordinates in either direction.
This R has all stabilizer characters at each orbit. Thus R⊗L^(−n)
generates by evaluation for n large exactly as in
[the generating bundle argument](2027-01-01-015909-an-infinite-two-cluster-tilting-subcategory-in-a-finite-module-category.md#the-triangulated-category).

We may therefore clear two of the three residues of cohomology
by taking approximations with 𝒢-orbits of shifts of R⊗L^(−n),
and take five further steps to obtain bundles in one residue.
Indeed the entire sources are in one residue on each step, and
the required maps on cohomology lift by Serre vanishing.
The four-ghost argument in the cited reduction is unchanged,
as the object remains W-invariant. If there are still nonzero
first self-extensions, some such extension induces a nonsplit
extension on one cohomology bundle. The same lifting argument
and strict decrease in the reduction now prove presentability
by induction provided we have the following assertion.

Given a nonsplit extension of bundles 0→F₀→F′→F₀→0 and a
finite family of bundles F_i on X, there exist a coherent sheaf
K satisfying (1) and a map F₀→K that does not extend over F′,
with Ext⁴(F_i,K)=0 for all i.

In this assertion and its proof F₀,F′,F_i denote bundles,
unrelated to the forgetful functor F.

## A kernel and divisors at the marks

Use the determinant curve and the zero scheme as constructed in
[positive characteristic](2027-01-01-020651-infinite-two-cluster-tilting-over-every-algebraic-extension-of-a-finite-field.md#the-zero-scheme)
or [characteristic zero](2027-01-01-021652-infinite-two-cluster-tilting-over-every-algebraic-extension-of-the-rationals.md#the-precise-reduction).
These give an n with Ext⁴(F_i,Lⁿ)=0, a finite subscheme Z of X,
and a map f₀:F₀→Lⁿ vanishing on Z which does not extend over F′
while vanishing there. At any geometric zero at most one
coordinate is marked. If none is marked the zero is simple.
Otherwise in local parameters upstairs the ideal is

    (y₁,y₂,y₃,y₄,z^a),        1≤a<e,                          (2)

with y_i from the unmarked coordinates and z from the marked
coordinate. Put Q=Lⁿ|Z.

It suffices to find a finite sum U of coherent sheaves,
closed under τ up to additive closure, with the following properties.

* U⊕Lⁿ satisfies (1).
* Hom(F′,U)=0, Ext⁴(F_i,U)=0 and the local depth of U at Z
  wherever nonzero is at least three.
* For each j, a class in Ext¹(Q,τʲQ) which pulls back to zero
  along every map U→Q is zero.

Indeed form the sequence

    0 → K → R=Lⁿ⊕(U⊗Hom(U,Q)) →ᵖ Q → 0

by restriction and evaluation. We have Ext¹(K,τʲR)=0 by (1)
for R and the local depth vanishing Ext²(Q,τʲR)=0.
Also Hom(R,τʲQ)→Hom(K,τʲQ) is onto by the last condition.
On Lⁿ a map R→τʲQ is given by a map Q→τʲQ after restriction,
since the target is killed by the ideal of Z. Subtract its
composition with p on R. The remaining map from the U-sum lifts
through τʲp by universal evaluation, since add τʲU=add U.
Consequently every map K→τʲQ lifts to τʲR, proving (1) for K.
The map f₀ with other components zero lands in K and cannot
extend over F′ because Hom(F′,U)=0. The sequence gives
Ext⁴(F_i,K)=0 as required.

For the extra tests needed in (2), start the construction of U
with the following sheaves. At each mark in each coordinate take
the structure sheaf of the thickening of the ramification
divisor defined upstairs by z^a=0, for each 1≤a<e. Twist each
entry by a separate sufficiently large power of a coarse line
of multidegree zero on this coordinate, one on two of the others
and minus one on the remaining two. Include all canonical twists
of the resulting sheaves.

Each individual entry satisfies (1). On its support, the possible
ordinary first self-extensions come from H¹ of the structure
sheaf and sections of the normal line. Invariant H¹ vanishes by
the independent actions on the four free elliptic factors, and
the conormal generator z^a has character absent from the quotient
with basis 1,…,z^{a−1}. For j nonzero modulo e both terms vanish
after invariants because τʲ has nontrivial character on every
free factor. Between different thickenings of the same divisor,
separate the powers of the same coarse line. The local Hom and
first Ext sheaves are products of finite-length modules in the
marked coordinate with the difference line on E⁴, by the
two-term divisor resolution. Its H⁰ and H¹ vanish by Künneth
in both directions. Distinct marks in the same coordinate give
disjoint supports.

For interactions with the other divisors below, and for the
vanishings against the fixed bundles, use
[the choice of separate powers](2027-01-01-021652-infinite-two-cluster-tilting-over-every-algebraic-extension-of-the-rationals.md#making-the-extensions-vanish).
We spell out why the new entries cause no change. Each thickening
maps finitely and flatly to E⁴ on omitting its marked coordinate.
On any such divisor, twisting a fixed bundle by large powers of
the indicated coarse line of either sign kills H⁰,H¹,H³,H⁴,
by pushforward and relative Serre vanishing and duality on the
positive and negative pairs. Distinct supports with no common
component have sheaf Hom zero and first Ext a line on the pure
three-dimensional intersection, using the divisor resolution.
With the powers on the thickenings chosen last and sufficiently
large, this line has no sections. Indeed on each component the
projection forgetting the given coordinate is finite. The
generic fiber over the image in the positive pair has positive
dimension and the line being raised to large power is anti-ample
there. Exchange the pairs for negative powers. The argument for
torsion-free sheaves on the integral components applies also to
the whole intersection by the pure-sheaf filtration in the linked
calculation. The other divisors will have no common component
with any thickening. The same calculations suffice after all
canonical twists, which are trivial as lines upstairs.
The vanishings against the fixed bundles include both first
extensions against every τʲLⁿ, Hom from F′ and fourth Ext from
the F_i. The line Lⁿ itself satisfies (1) by the H¹ calculation
on the five factors.

At a marked zero the matching thickening has a map to Q given by
restriction to the local scheme (2) after a coarse trivialization.
The pullback of a class in Ext¹(Q,τʲQ) along this map tests its
entry on z^a. More explicitly, after extension to the algebraic
closure, the Koszul resolution identifies the ordinary group
at the chosen lift with tuples of elements of τʲQ, one per
generator of (2), since the generators kill the target. Take
invariants for the stabilizer. The chain map from the divisor
resolution picks exactly the indicated entry. The calculations
at the other coordinates below use the same description. For a
divisor with equation in the unmarked parameters alone, testing by
its quotient map therefore takes the corresponding linear
combination of the four entries with coefficients from its
differential. Off the marks this is the ordinary five-parameter
calculation.

## Positive characteristic

Use the divisors D, lines J_D and induced sheaves R_D of
[the positive characteristic construction](2027-01-01-020651-infinite-two-cluster-tilting-over-every-algebraic-extension-of-a-finite-field.md#divisors-defined-over-k₀)
with one change in the index sets I on which their equations
depend. At a geometric point of Z choose subsets of the unmarked
coordinates of size

    s=3 if e=2,         s=4 if e=3,

covering all unmarked coordinates. There are always enough.
For each subset take equations giving a basis of derivative
rows on those coordinates.

Here are the size checks in that construction. The solution
of the incidence equation by the Chinese remainder theorem works
on each subset. It only requires selecting one of its coordinate
values generating the ideal of all of them in each local factor
of O/NO. The coefficient choices retain pairwise coprimality,
the prescribed nonzero derivatives and separation of the finitely
many divisors up to H⁵. The nonzero derivative vectors still span
by changing one coordinate at a time. The condition on the
Poincaré parameters for a single changed coordinate, equation
(2) of “Lines on one divisor” there, needs only s≥3. At most two
coefficients can be singular on any one prime torsion group,
so even for s=3 there is an invertible third coefficient when
pairing the two. The further open condition is unchanged for s=4.
For s=3 we have e=2, so after a simultaneous sign every
nonsimultaneous sign pattern changes only one coordinate.
There is no further open condition in this case.

Each R_D satisfies (1). Ordinary rigidity is exactly the cited
calculation. For a nontrivial twist, the stabilizer H_D of the
divisor has one simultaneous scalar on I and independent scalars
on the complement. The twist is nontrivial on at least two
of these groups. For e=2 there are two independent free scalars.
For e=3 there is one free scalar and the simultaneous scalar
enters ω with exponent four up to sign. On the single support,
H¹(O_D) has characters from just one group at a time, by the
equivariant splitting of the addition map on I. The normal line
only has the simultaneous character. Thus both contributions
to first Ext vanish after twisting and taking invariants.
On the intersection with any distinct translate the free
coordinates remain a product of elliptic factors. Before twisting,
the ratio of the two lines and the normal line are pulled back
from the other coordinates with trivial action of the free
scalars on their fibers, since the common coarse powers cancel.
All sections have trivial free-scalar action. The twist excludes
invariants. As in the cited calculation this suffices by induction
from H_D.

Include every R_D and its canonical twists in U along with the
sheaves at the marks. Use the separate powers of the coarse
lines as in that construction and the preceding section. This
gives (1) for U⊕Lⁿ and the fixed-bundle vanishings. The divisor
sheaves have depth four on their supports. They are defined
over k, using the endomorphisms and linearizations over k₀.

To check the remaining tests, each D passes through its requested
lift and its equation involves only unmarked coordinates, so it
contains the full local scheme of Z there. Evaluation to Q from
its line is available as in the positive characteristic
construction. Any point stabilizer acts through the complement
of I and has trivial character on the fiber. One can choose an
invariant generator over the local scheme by averaging and
extend the map over the orbit. The derivative rows on each
subset are invertible, so the tests kill all the corresponding
entries of any class in Ext¹(Q,τʲQ), even in the length two case.
The test for z^a was supplied above. This proves the last
condition, since injectivity after extension of the field suffices
by base change for coherent Ext and evaluation. This completes
the positive characteristic proof.

## Characteristic zero

Use the construction with
[graphs in stages 0 through 8](2027-01-01-021652-infinite-two-cluster-tilting-over-every-algebraic-extension-of-the-rationals.md#a-finite-list-of-graphs)
with precisely its equations, control points and characters.
We explain all additional conditions from the canonical twists.
Here τ²=1. At a point with a given set of marked coordinates,
twisting by τ replaces the set of negative signs of a character
by its complement among those coordinates.

Start with the abelian divisor sheaves of
[the torsion point argument](2027-01-01-021652-infinite-two-cluster-tilting-over-every-algebraic-extension-of-the-rationals.md#starting-sheaves-at-torsion-points)
and the sheaves at the marks, including all canonical twists.
Every abelian divisor uses three factors, so with two free
factors its sheaf satisfies (1) by the same argument for
nontrivial twists as in odd characteristic above. Use all the
powers from the separate-power argument there, inserting the
sheaves at the marks first in the ordering of supports so that
their powers are chosen last.

For the graph lines B_i at any stage, in addition to the
vanishings in that construction we have

    Ext¹(B_i,τB_i)=0.                                         (3)

Indeed the graph involves at most three coordinates, leaving at
least two independent free elliptic factors upstairs. With the
twist τ neither H¹ of the structure sheaf nor sections of the
normal line have invariants, by Künneth on these factors.
This includes the multiplication surface. Between distinct
entries the required first Ext vanishings, also with twists,
follow upstairs from the separate powers exactly as before.

Use Q_i for the sum of control skyscrapers of a graph line B_i
with the assigned fiber characters. We need two character
observations.

1. For a later graph line B and any earlier control sum Q_i
   one has Hom(B,τQ_i)=0. For controls of stage 0 the complement
   of their single negative sign still has a negative active
   coordinate among a,b,c, whereas stages 1 through 6 have
   characters only on d,e. The same holds for the controls of
   stage 1 and of stages 3 through 5, each of which has at
   least one marked active coordinate and its assigned negative
   sign outside the active coordinates. At a stage 2 control
   the only marks are d=1 and e=0, and the complementary
   character is negative at e=0. No later character among
   stages 3 through 6 has this sign. The verticals of stages 7
   and 8 miss all earlier controls by support as in the graph
   construction. In addition Hom(Lⁿ,τQ_i)=0 for every i,
   since each original control has one negative sign and at
   least two marked coordinates.
2. Within a stage, including i=j, one has

       Ext¹(Q_i,τQ_j)=0,            Hom(B_i,τQ_j)=0.           (4)

   At a shared control the original characters agree. Twisting
   changes at least two signs, so neither a scalar nor one
   tangent direction can relate them. This proves the Ext
   assertion and the Hom vanishing there. The only case of
   a control on another graph of its stage without being its
   control is the two versions of a graph in stages 0,7,8,
   by the incidence checks in the linked list. In those cases
   the other version restricts trivially at that control.
   At stages 0 and 8 the opposite one of b,c has value 1,
   and at stage 7 the b,c entries are zero or unmarked and
   the other e-mark differs. The complement of the assigned
   character is nontrivial.

At each stage let U₀ be the already constructed sum, including
all its canonical twists. Adjoin both K_i and τK_i, where

    P_i=U₀⊗Hom(U₀,Q_i),      R_i=B_i⊕P_i,
    K_i=ker(p_i:R_i→Q_i)

as in [the graph induction](2027-01-01-021652-infinite-two-cluster-tilting-over-every-algebraic-extension-of-the-rationals.md#rigidity-by-imposing-values-on-graphs).
All original tests for ordinary first self-extensions of the
control sums remain available. Away from the preceding controls
the original local line summands are still among the summands
of the enlarged sheaves. Thus ordinary first Ext vanishing
against U₀ and between the new K_i follows from that induction.
Its hypotheses on first Ext against later graph lines propagate
also for the new twists. Indeed use local depth at least four
of a later graph line at earlier controls in one direction,
and the vanishing of Hom from that line to both Q_i and τQ_i
in the other, by observation 1 and the original verification.
The same applies to Lⁿ. The vanishings of Hom from F′ and
fourth Ext from each F_i propagate from the individual twisted
lines by left exactness and the vanishing of third Ext from
bundles to finite support.

For completeness, for the new pairs the remaining assertion is
Ext¹(K_i,τK_j)=0. We have Ext¹(R_i,τR_j)=0 by (3), the
separate powers and the inductive hypotheses on U₀. Therefore
Ext¹(K_i,τR_j)=0 by depth, since Ext²(Q_i,τR_j)=0. By (4)
every K_i→τQ_j extends to R_i and is then zero on B_i.
Its component from P_i lifts through τP_j→τQ_j by universal
evaluation since add τU₀=add U₀. Thus Hom(K_i,τR_j)→Hom(K_i,τQ_j)
is onto, as required. This proves the strengthened induction.

The final U consequently meets the first two conditions for
the kernel construction. Its depth at Z is at least four since
all controls have at least two marked coordinates. For each
unmarked coordinate of a point of Z the vertical divisor through
its value supplies the corresponding entry test. Indeed one
of the two original versions has trivial character there, since
at most one coordinate is marked. The necessary local summand
survives as in the linked proof. If a coordinate is marked, the
matching ramification divisor supplies the last entry test.
This proves detection for every τʲ. All constructions descend
by [the same rational data and finite separable restrictions](2027-01-01-021652-infinite-two-cluster-tilting-over-every-algebraic-extension-of-the-rationals.md#descent),
since the extra ramification divisors, powers and canonical
twists are defined over ℚ. This proves the characteristic-zero
assertion and finishes the theorem.
