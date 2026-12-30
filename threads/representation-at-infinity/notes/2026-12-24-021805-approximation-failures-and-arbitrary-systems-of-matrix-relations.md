# Approximation failures and arbitrary systems of matrix relations

Date: 2026-12-24T02:18:05+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Take a finitely presented unital associative k-algebra R. It can
be infinite-dimensional. We relate two questions.

* Can one detect a failed approximation of a finite module by
  ordinary Hom dimensions into the approximating subcategory?
* Can matrices of positive size satisfy the relations of R up
  to errors of arbitrarily small **relative rank**?

In the second question (over k itself) the identity is required
to be the identity and the ranks of all relation errors are divided
by the common matrix size. We impose no faithfulness requirement.
Keep also the ranks of all matrices over R in the limit. Precisely,
M_k(R) is the compact space of rank functions obtained from unital
actions in matrix rank ultraproducts, with rank of 1 normalized to
one, as in the [matrix ranks note](2026-12-20-154933-ring-epimorphisms-and-faces-of-matrix-ranks.md).
It is nonempty exactly when the second question has a positive
answer. Indeed take an ultraproduct of the approximate solutions,
or lift the finitely many generator actions and use the defining
relations. We include the possibility R=0 with empty rank space.

## 1. The result

**Theorem.** There are a finite-dimensional connected split basic
self-injective algebra A, a thick subcategory W of its finite left
modules containing projectives, and a brick P of period four
in the stable category C such that the following hold. One can use
48 simples, Loewy length at most six and seven bricks of period
dividing four generating W modulo projectives. These bounds are
independent of R.

1. If R≠0 then both a left and a right W-approximation of P fail.
   Each direction requires countably many maps. For R=0, P∈W.
   In the quotient q:C→C/W the ring End(qP) contains a **split**
   copy of R[y]ᵒᵖ for a central polynomial variable y.
2. Write h_U(X)=dim Hom_A(X,U) and s_U(X)=dim Hom_C(X,U).
   There is a limit h of h_U/|U| for indecomposables U in W
   escaping every finite list, with

       s_h(W')=0 for all W'∈W,                s_h(P)>0,                  (1)

   if and only if M_k(R) is nonempty. Here s_h is obtained from h
   by the same linear formula as for actual modules. Every matrix
   over R gives an arrow between finite sums of qP. If the matrix
   is nonzero, a module representative of this arrow up to a
   denominator requires infinitely many maps for approximation
   along the arrow in either direction. It is detected by a limit
   as in (1) precisely when the matrix has positive rank for
   **some** member of M_k(R).
3. In the closed cone on the h_U for projective-free U∈W there
   is a closed face with a compact base cut out by s_h(P)=1
   affinely homeomorphic to M_k(R), when this space is nonempty.
   Every point on that base satisfies (1) up to rescaling, allowing
   decomposable approximants. Extreme points are obtained with
   escaping indecomposables. There is a continuous affine map back
   to M_k(R) from the larger slice defined just by s_h(P)=1 and
   vanishing on W as in (1). It is the inverse on the indicated base.

For example, take R=k⟨x,y'⟩/(xy'−1). The identity of qP is seen by
some profile in (1), whereas the nonzero idempotent 1−y'x on the
same object is missed by **every** such profile. On the other hand
for the first Weyl algebra in characteristic zero the whole rank
space is a single point and each nonzero matrix over R is seen.
See Section 7.

## 2. From relations to seven maps

By introducing generators for intermediate products, use a presentation
of R with relations of degree at most two, including constants if needed.
One can always eliminate the new generators successively. Use the
three-vertex method of the [Weyl example](../../gorenstein-symmetry-counterexample/notes/2026-12-04-160935-weyl-modules-with-bounded-defect-and-the-missing-injectives.md),
here with paths composed right to left and left modules given by
covariant diagrams. Form Λ on vertices 0,1,2 with arrows

    z_i, x_{a,i} : i→i+1    (i=0,1, one x for each generator a).

Impose x_{a,1} z₀=z₁ x_{a,0} and all the defining relations in
length two. Replace a product ab by x_{a,1} x_{b,0}, a generator
a by z₁ x_{a,0}, and 1 by z₁ z₀. A representation with z₀,z₁
invertible is exactly a representation of R after identifying the
three spaces. This assertion and the next work in any k-linear
additive category.

Let K be the Kronecker path algebra of two arrows α,β from u to v.
Put H=Λ⊗K, with six vertices. An H-representation is two
Λ-representations and two parallel maps between them. Mark the four
copies of the z_i and the three copies of β. Making these seven
arrows invertible gives precisely actions of R[y]. Identify the six
spaces using the marks, which commute in the squares. The remaining
α gives y, commuting with R. The algebra H has a grading by path
length from 0 to 3. Its radical is its strictly positive part, and
all arrows increase the level i+1_{v} by one. It has global dimension
at most three. Indeed the radical of each indecomposable projective
is supported at strictly higher levels.

To keep this directed algebra as a full corner of a self-injective
algebra, put

    B = (H×H) ⋉ (DH ⊕ DH)

with one copy of the dual bimodule in each off-diagonal position,
both products between off-diagonal terms zero. Thus eBe=H at the
first diagonal idempotent e. The sum of evaluations at 1 on the
off-diagonal entries is a Frobenius functional. Each diagonal
entry pairs perfectly with its corresponding off-diagonal entry
and vice versa. Give the dual of H_i degree 4−i. This is a grading
of B with radical the positive degrees and length at most four
in degree. Let C₄ be the cyclic quiver algebra with four vertices,
arrows a→a−1 modulo four, and all paths of length two zero. Put

    A=B⊗C₄.

The sum of arrow coefficients gives a Frobenius functional on C₄
and tensoring the functionals proves self-injectivity. There are
48 vertices, radical supported in degrees 1 through 5 and split
semisimple degree zero. The algebra is connected. Each diagonal
copy of H is connected, the off-diagonal bimodules join the two
copies, and the cyclic arrows join the four resulting layers.
For example the off-diagonal bimodules have nonzero top modulo
both radical actions by nilpotence. The same observation on tops
gives the indicated connections after tensoring.

Finite A-modules are four-periodic complexes of finite B-modules.
Consider the subcategory of the stable category C given by complexes
with terms in add(Be). It is equivalent to K₄(proj H), the homotopy
category of four-periodic complexes of finite projectives over H.
Indeed apply Be⊗_H− on terms. The full corner gives full faithfulness
on graded terms. Disks on B-projectives are the A-projectives up to
sums and summands. Maps through these disks are precisely the
null-homotopic maps between complexes with projective terms. A
homotopy factors through a sum of disks by its formula d'h+hd and
disks are contractible. The shift and cone are the usual ones by
the termwise split sequences, so the subcategory is triangulated.
It is thick. Splitting off disks gives a complex with radical
differentials, by isolating a unit block whenever present. It
has no A-projective summand, and any stable summand is an actual
summand up to projectives by Krull–Schmidt. Its terms stay in
add(Be). We denote this subcategory by D₀.

At a vertex w of H write P_w for B e_w in degree zero with zero
differential, where e_w is in the first copy of H. These are bricks
of period four. In particular put P=P_{(0,u)}. An arrow w→w' of H
defines P_{w'}→P_w. Take the cones of the seven marked maps and let
W be the inverse image in finite modules of their thick closure.
Each cone is a brick, since its two nonzero terms are at different
degrees with scalar endomorphisms and its differential is nonzero.
The cones are periodic and belong to D₀. Thus maps between objects
of D₀ in C/W can be computed in D₀/W, since the middle objects of
fractions and refinements remain in D₀.

## 3. The surviving arrows

The seven maps become invertible in the quotient. The description
in Section 2 applied to the opposite category gives a unital map

    R[y]ᵒᵖ → End_{C/W}(qP).                                             (2)

It is split. On K₄(proj H) evaluate by the contravariant Hom complex
into the diagram Z with the regular left R[y]-module at every
vertex, identity marks and left multiplications for the specified
generators and y. This complex takes values in right R[y]-modules.
It kills the cones and their thick closure up to homotopy, since
evaluation takes every mark to an isomorphism. It sends P to the
rank-one free right module in degree zero. On endomorphisms it
therefore gives a map to R[y]ᵒᵖ splitting (2). This evaluation
requires no finiteness of Z.

When R≠0 each nonzero matrix over R in (2) now gives an arrow with
infinitely many independent composites on **both** sides. Use the
powers of y times identity matrices. For R=0 invertibility of the
marks already forces qP=0 and hence P∈W. For the other case recall
the [counting theorem](2026-12-24-002031-counting-approximations-in-a-verdier-quotient.md) and [finite-rank criterion](2026-12-24-012249-the-number-of-maps-needed-along-a-morphism.md).
Represent the arrow by an ordinary module map f followed by an
inverse denominator. Finite right approximation along f would give
a finite-rank representative in the realization of the quotient.
This forces finite rank on maps **from** each fixed qX, since those
are computed on finite X by the counting theorem. The dual argument
for left approximation forces finite rank on maps **into** each
fixed qX. Isomorphisms at either end do not affect these rank
claims. Taking X a suitable sum of P rules out both possibilities.
A countable family suffices by finite generation of W and the
counting theorem. This proves part 1 and the cardinal assertion
of part 2.

## 4. Which ranks can the profiles see?

The stable value is s_U(X)=h_U(X)−h_U(I_X)+h_U(I_X/X) for a finite
injective hull. This works on limits, and the dimension of the
image of a map between stable representables works as well. For
example it is a coherent test. For a profile with s_h(W)=0, evaluate
stable Hom into approximants in the category V of matrix rank
ultraproducts of the [matrix ranks note](2026-12-20-154933-ring-epimorphisms-and-faces-of-matrix-ranks.md).
Objects are families of vector spaces of dimension O(n_i), maps
are families modulo rank o(n_i), all limits taken along the chosen
ultrafilter. Kernels and cokernels are computed componentwise, and
short exact sequences split. Size is faithful, namely a zero-size
object is zero. Any point of the closed cone at finite mass is
realized this way by using finite direct sums and scaled dimensions.
Indeed one can replace finitely many coefficients by rational
approximations with a common denominator, then take an ultrafilter
on the finite requirements.

The resulting contravariant functor on C is cohomological and vanishes
on W and its shifts. Thus it sends denominators to isomorphisms.
On any arrow of the quotient the size of its image is well defined
by h. Take the image of the stable representable map of a numerator.
For a fixed numerator this is a nonnegative continuous linear test
on the cone. We say that the arrow is detected if the size is positive.

In particular if s_h(P)>0, evaluating (2) on this object in V and
normalizing it to size one gives a member of M_k(R[y]), hence of
M_k(R) upon restriction. Renormalization can use the actual dimension
of its representing spaces, discarding a set outside the ultrafilter.
The ranks on matrices are exactly the detected sizes divided by
s_h(P). This proves necessity in part 2 and gives a continuous
affine map on the normalized slice in part 3. These conclusions
of necessity hold even with approximants outside W.

## 5. A face on which homology determines every test

From now on use the cone on projective-free modules in W. Such
modules come from four-periodic projective H-complexes with
radical differentials by Section 2. In V the same description
is available. We detail the finite operations we need.

Regard a module over a finite-dimensional algebra in V as an
object with the indicated action. The module category is abelian
with kernels and cokernels computed in V. For H the objects
H e_w⊗V_w with V_w in V are projective, since evaluation at w is
exact and all objects in V are projective. Sums over w suffice.
Every module Z admits a functorial projective resolution of length
at most three. For instance take the relative normalized bar
resolution with terms

    H ⊗_D rad(H)^{⊗_D i} ⊗_D Z,           D=⊕_w k e_w.                   (3)

All tensor operations with fixed finite spaces use finite sums
and idempotent images. For exactness the usual contracting homotopy
on the underlying D-spaces inserts 1 before the radical part of
the first factor, with z↦1⊗z on the augmentation. The simplicial
differential multiplies adjacent factors with alternating signs,
including the last action on Z. The tensor powers vanish for i>3
by the levels of H.

In a complex with terms sums of H e_w⊗V_w, reducing modulo rad H
gives a complex of vertex spaces. One can split off all disks seen
there. At each vertex take complements for boundaries inside cycles
and for cycles inside terms. An isomorphism in the reduced differential
lifts to an invertible block on projective summands, by nilpotence
of the radical. Isolate the block by row and column operations.
The adjacent differentials give zero into and out of the isolated
disk by the square condition. Doing this for the finitely many
vertex and degree positions leaves a minimal complex. In particular
the disk multiplicity spaces have sizes given by the ranks of the
reduced differentials. Any homotopy equivalence between minimal
complexes is an isomorphism since it is one on reduction. These
arguments also work in ordinary finite vector spaces.

For a projective complex Q over H one has

    Hom_C(P_w[a], Be⊗_H Q) = H_a(Q)_w,

since the maps and homotopies from the stalk give cycles and
boundaries. Thus for a profile on our cone the homology sizes in V
are the values at the indicated stable tests. Cut out the closed
face where s_h(W)=0 and all s_h(P_w[a]) vanish for a=1,2,3.
In V the associated minimal complex has homology Z only in degree
zero. All seven marks act invertibly on Z, so Z corresponds to an
action of R[y] on one space.

Such a minimal complex is determined up to isomorphism by Z in V.
Indeed fold (3) modulo four and map it to the given complex, inducing
the identity on Z. Lift first to cycles, then successively lift
through boundaries in degrees 0,1,2 using projectivity. The first
boundary lift exists by the augmentation, the others by vanishing
of the two homologies. There is no further condition because the
resolution ends at three. The cone is an acyclic four-periodic
complex of projectives. Every cycle there is a syzygy of order
at least three and hence projective by (3), so the cone contracts.
Minimalization now gives the assertion.

In this argument the ultraproduct complex is obtained by taking
the projective multiplicity spaces of the finite minimal complexes.
All differentials use finitely many coefficient maps over fixed
bases of H, so radicality persists. Applying Be⊗_H− on projective
terms gives the original A-action in V. There is no need for
flatness of Be over H.

If Z=0 the complex is zero, so s_h(P) is positive on every
nonzero profile of this face. Moreover the ordinary mass h(A) is
bounded by a fixed multiple of s_h(P). Indeed (3) bounds the size
of the whole lifted complex by a fixed multiple of the total size
of Z, which is six times s_h(P). Thus the base s_h(P)=1 of this
face is compact. Every ordinary Hom dimension on the base is
determined continuously and affinely by the matrix ranks over R[y].
Compute it first on the lifted folded resolution (3). This is the
kernel size of a fixed system on sums of the one space, with
entries in R[y], by taking a finite presentation of the test.
Then subtract the contributions of the removed disks. Each disk
size is another matrix rank on the same space, to be multiplied
by the ordinary dimension of maps into a single corresponding disk.
This proves that the map to M_k(R[y]) is injective on this base,
including in comparisons of different realizations.

## 6. Realizing the generic ranks inside W

Use [generic scalar extension](2026-12-20-155401-generic-scalar-extension-gives-a-face.md). For λ∈M_k(R) let
λ^gen be its extension to R(t) with t central transcendental. Use
y=t⁻¹ and restrict to R[y]. These ranks form a closed face of
M_k(R[y]). Indeed every nonzero scalar polynomial in y must have
full rank. This is a closed face condition, and on it such
polynomials act invertibly in V. Thus one has precisely the ranks
over R(t), with the higher ranks recovered by clearing scalar
denominators. Inside it the generic extensions are the simultaneous
maxima over the restrictions to R as proved in the cited note.
This too is a closed face condition, by continuity and affinity
of the generic extension.

Take the inverse image of that face in the base of Section 5.
It remains to show that **every** λ has a lift there. Realize λ
in V. First take the Λ-diagram with identity z_i and generator
actions of R. It is represented up to negligible size by genuine
finite Λ-modules Z_i with dimensions O(n_i) and each vertex of
limiting size one. Indeed Λ is finite-dimensional. Lift the action
on a basis by k-linear families preserving 1, intersect the kernels
of the multiplication errors on basis pairs and restrict to the
resulting invariant subspaces of negligible codimension, as in
Section 1 of the matrix ranks note.

Let J_N be the nilpotent shift on k[t]/t^N. Use the finite H-modules

    Z_i ⊗ ( k^N ⇉ k^N ),            α=1,          β=J_N.

Fold their projective resolutions (3) modulo four and apply Be⊗_H−
on terms. The resulting A-modules belong to W. For N=1 the Kronecker
module is resolved by the cone of the map of projectives given by
β. Tensor this two-term resolution with a projective Λ-resolution
of Z_i. Filtering the total by the latter degree builds the result
from the marked β-cones. For general N take the filtration by powers
of t and lift the extensions by projective resolutions termwise
split in the middle. Folding and inducing preserve these cone
constructions. Any two projective resolutions of the finite input
are homotopy equivalent before folding. Thus the assertion applies
to (3). Remove projective summands.

Use normalization n_i N and take the limit first in i and then
as N→∞, or use the corresponding iterated ultrafilter. Sizes of
the approximants are uniformly bounded in this scale by (3).
Their homology in the H description is exactly the displayed
representation in degree zero. Thus the marked z_i become invertible
and β does too, since its kernel and cokernel have relative size
1/N at a vertex in the first limit. This implies vanishing on W
by the triangles for the marked maps and thick generation. In the
limit y=β⁻¹α acts as the inverse of the shift t. The ranks are
λ^gen by the truncated-polynomial formula of the generic extension
note, first on R[t], then on R(t) by invertibility. In particular
s_h(P)=1. This proves the required realization.

The cone over the resulting face is closed since the base is
compact with s_h(P)=1. It is a face of the original projective-free
cone by Section 5 and the face conditions. Restriction of ranks
to R is its asserted affine homeomorphism on the base.

For completeness, whenever one of the matrix tests is positive
on this base it is positive on an extreme point. Maximize that
continuous affine test and take an extreme point of the compact
maximizing face. Existence follows for example by taking a minimal
nonempty closed face using compactness and then separating any two
points by a coordinate. After normalizing by h(A) an extreme ray
of our face is still extreme on the whole mass-one projective-free
base. It belongs to the closure of indecomposable profiles there.
Indeed every normalized finite direct sum is a convex combination
of them. If a neighborhood given by finitely many strict coordinate
inequalities missed all indecomposables, group the summands by a
violated inequality. Pass to cluster points of the finitely many
group weights and barycenters. At least one positive weight would
then have a barycenter different from the proposed extreme point.
Finally no fixed projective-free indecomposable in W can itself
give such a limit because of its stable identity. This proves
the escape condition, finishing parts 2 and 3.

## 7. The category at a point and examples

There is a categorical assertion in addition to the numerical face.
At a profile h in the base constructed from λ, let D_h^st be the
category of coherent tests **vanishing on projectives**, modulo
those of size zero at h. This embeds as a full Serre subcategory
of the category D_h of all tests modulo those of size zero. One
has a k-linear exact equivalence

    D_h^st ≃ D_{λ^gen}.                                                 (4)

The right side uses all coherent tests over R(t) modulo those of
zero size at the generic rank. For the Serre assertion one can
compute subobjects and fractions between tests vanishing on
projectives using only their subquotients, which still vanish on
projectives. For the distinction from all of D_h see the earlier
[criterion for descent](2026-12-20-164156-which-tests-descend-through-an-additive-quotient.md).

To prove (4) let E:H-mod→C be (3) folded and induced. It is fully
faithful. In K₄(proj H) one can replace the target resolution by
the stalk of its module when taking maps out of the source resolution.
Indeed the source is a finite extension of shifted projective stalks
and the map to the target stalk has acyclic cone. Maps to the stalk
are just ordinary module maps by degrees 0 through 3 of the source.
In particular no positive multiple of four occurs in this calculation.

Coherent tests vanishing on projectives are precisely fp(C), the
finitely presented covariant functors on the stable category. The
presentation argument uses the stable representables, as in Section 4
of the [single-module criterion](2026-12-24-012150-one-module-tests-every-failure-of-approximation.md). Restriction along E
is exact and takes these tests to coherent tests on H-mod. Indeed
E before passing to the stable category uses (3), a functorial
finite formula whose terms are finite sums of fixed modules times
vertex spaces. Applying Hom from a fixed X takes a kernel of such
finite formulas. Divide out the image from the injective hull
of X to get stable Hom. These are coherent operations.

Restriction is a Serre quotient. By full faithfulness each ordinary
representable on H-mod is the restriction of a stable representable
at E of its source. Presentations therefore lift. For any subobject
after restriction, cover it by a representable and lift the composite
to the original test by Yoneda at E of that source. Its image lifts
the subobject. Applying the same argument to graphs proves fullness
after dividing by the kernel, and faithfulness follows by exactness.

For stable tests at h the size is precisely the size of this
restriction at the H-action in V of Section 6. Indeed projective
disks contribute zero and the formula (3) works in V, or one can
compute directly on the realizing family. Thus the quotient by
size zero is the one for H at that action. Finally

    H→Mat₆(R(t))

is a ring epimorphism. The diagonal idempotents split off the six
spaces, the invertible marks identify their maps, and commuting
with the remaining arrows is exactly commuting with R and y=t⁻¹,
hence with the scalar denominators as well. Thus restriction is
fully faithful on all modules. Apply the [ring epimorphism theorem](2026-12-20-154933-ring-epimorphisms-and-faces-of-matrix-ranks.md)
to obtain (4).

Here are three outcomes of the construction.

* For R with a specified isomorphism of the free module of rank
  one with that of rank two, as in the [Leavitt example](2026-12-24-005218-a-failure-of-approximation-invisible-to-all-normalized-hom-profiles.md),
  no member of M_k(R) exists. The presented Leavitt algebra there
  is nonzero by the countable vector space representation. The
  failure at P is invisible to all the tests (1).
* For xy'=1 the unilateral shifts on a countable basis with x
  shifting down show 1−y'x≠0. Sending both to 1 gives a rank.
  Yet a split epimorphism of a finite-size space onto itself in
  V has zero kernel by additivity and faithfulness. Thus 1−y'x
  has zero rank at every point.
* Take R=k⟨x,y'⟩/(xy'−y'x−1) in characteristic zero. There are no
  nonzero finite-dimensional representations by the trace, but
  truncated differentiation and multiplication by the variable
  satisfy the relation with an error of rank one, as in the
  weight calculation for the [lowering modules](2026-12-24-010332-the-golden-ratio-and-a-division-ring-for-the-lowering-modules.md).
  Its matrix rank is unique by Jaikin-Zapirain and López-Álvarez,
  [On the space of Sylvester matrix rank functions](https://arxiv.org/abs/2012.15844v1),
  arxiv-source.tex lines 835–839 and 864–883, the proposition
  labelled prop:simple_noet. The ring is a simple noetherian
  domain. The ordered monomials are a basis by their differential
  operator realization (successive commutators detect the highest
  derivative), the associated graded is polynomial, and commutators
  with the two generators reduce any nonzero ideal to a nonzero
  constant. Matrix limits are Sylvester ranks by the finite matrix
  inequalities. Thus every nonzero element has full rank by the
  cited proposition, and every nonzero matrix has positive rank.
  The same proposition applies over k(t), giving D_{λ^gen} equal
  to finite right vector spaces over the Weyl division ring over
  k(t). Indeed the rank is division-ring rank. Evaluation of
  coherent tests there is faithful after quotienting, the
  underlying test has dimension one and is simple, and its
  endomorphisms contain R(t) and inverses of all nonzero elements.
  This gives the full division ring. All tests are subquotients
  of finite sums of the underlying one. This is the same division
  ring and test category as for the original lowering limit.

The first two outcomes separate nonvanishing in the Verdier quotient
from detection by any matrix rank. The third realizes the same
category in a failed approximation problem and in the syzygy dynamics
of a different algebra.
