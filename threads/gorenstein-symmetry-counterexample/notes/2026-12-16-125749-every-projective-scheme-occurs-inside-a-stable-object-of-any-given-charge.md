# Every projective scheme occurs inside a stable object of any given charge

Date: 2026-12-16T12:57:49+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Keep a single [coherent heart 𝓗](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md) and its [stability
condition](2026-12-16-111239-a-pseudo-anosov-serre-functor-and-harder-narasimhan-filtrations.md) from the five-level example over a field k.
Write x=(p,b) for the numerical class, where on A-mod the coordinates
are the dimension at the source and the total dimension away from
it. Write ρ(x)=(1−1/λ)p+b and w(x)=(1−λ)p+b, so that Z=w+iρ.
The twist Φ acts by g on these coordinates, scaling ρ by λ>1 and
w by 1/λ. The heart is the union of the stages Φ^{−l}(A-mod), l≥0.
Let Gr_y(X) denote subobjects of X of numerical class y. Its scheme
structure is defined in §1 by stabilization.

**Theorem.**

1. For any X∈𝓗 and any numerical class y, Gr_y(X) is a projective
   k-scheme. In going up a stage the old subobject schemes are open
   and closed subschemes of the new ones. For fixed X,y all the
   schemes and transition maps stabilize after finitely many stages.
   The same assertions hold for finite flags with specified classes.
2. Fix **any** x∈ℤ² with ρ(x)>0. For **every** projective k-scheme
   W of finite type there exists an absolutely stable X of class x
   and a class y such that

       Gr_y(X) ≃ W

   as schemes, including nilpotents. The class y can be chosen with
   arbitrarily small positive rank and strictly smaller phase than X.
   All geometric subobjects in this Grassmannian are semistable.
   Only the numerical class x is fixed. The full K₀-class of X and
   the class y are allowed to vary.

In particular the highly constrained [stability component](2026-12-16-121804-stable-objects-at-every-charge-and-the-full-connected-component.md)
coexists with arbitrary singularities of projective schemes of
subobjects, even at fixed central charge of a stable ambient object.

## 1. Stabilization as schemes

If X is at the initial stage, take at stage l the disjoint union of
the ordinary quiver Grassmannians in F^l X having numerical class g^l y.
Here and throughout we take the closed subschemes of the products of
Grassmannians given by the arrow conditions on universal subbundles,
with the indicated dimension vectors. Only finitely many vectors are
possible at any stage. For X initially at stage j use the same rule
from j on with its stage-j representative. Families of subobjects
are represented at a finite stage, locally on the base, with
identification on passage to later stages. The argument below gives
one projective scheme representing these families. In particular its
field-valued points are precisely the subobjects in the corresponding
base-changed heart, since every single monomorphism occurs at a
finite stage.

Each transition is a closed immersion. Indeed the underlying spaces
of FY are direct sums of copies of the vertex spaces of Y, on maps
as well as on objects. The map on products of Grassmannians repeats
the chosen subspaces and takes direct sums. Its image is cut out
by preservation by the block projections, the specified ranks on
the blocks and equality of corresponding subspaces. The ranks are
open and closed conditions after preservation, and every vertex
is represented. Restrict to the closed arrow conditions in the source.
Different source vectors have different target vectors by unimodularity.

It is also an open immersion. We give the deformation argument.
After extension to an algebraic closure, the essential image of F
on finite modules is closed under extensions. Indeed it is fully
faithful on the heart and induces isomorphisms on Ext¹ by full
faithfulness on the enhancement. These facts hold over every extension
field by the same construction. Take a local Artin algebra D over
the algebraic closure with that residue field. A D-family in FX
reducing to an image submodule has underlying module in im F,
by the filtration by powers of the maximal ideal and freeness at
each vertex. The successive quotients are sums of the special fibre.
Full faithfulness lifts the D-action and the inclusion into X⊗D,
with all identities. The lift is an inclusion by exactness and
faithfulness. Its vertex spaces and those of its quotient are
D-free, being direct summands of the corresponding free spaces
after applying F. It reduces to the given source point and gives
the required D-family uniquely. Thus the closed immersion induces
isomorphisms of completed local rings at every geometric closed
point in its image. Faithful flatness of completion and finite
type give openness, which descends to k.

For fixed X,y the [phase estimate](2026-12-16-111239-a-pseudo-anosov-serre-functor-and-harder-narasimhan-filtrations.md#2-bounded-phases-occur-at-a-finite-stage)
bounds the first stage of every geometric subobject. Explicitly for
X at stage zero, first occurrence at l>0 implies

    w(y) ≥ −(λ−1) dim X_p + λ^l/2.                                  (1)

Thus the open and closed immersions are eventually surjective on
geometric points and hence are isomorphisms of schemes. This proves
the projectivity and the assertion on families. The same proof
works for flags, lifting the inclusion maps by full faithfulness
and taking the largest bound for their members. One can also impose
the incidence relations at a common finite stage.

## 2. Invariant subspaces as a source of projective schemes

We recall the construction to specify the scheme structure over any
field. Compare [Reineke](https://arxiv.org/abs/1204.5730v1), local
arxiv-source.tex lines 54–73, and [Hille](https://arxiv.org/abs/1505.06008v1),
local hilbgrassbeilinson.tex lines 658–675 and 831–874. The starting
idea is to recover a point and its successive Veronese images from
one-dimensional subrepresentations.

There exist a finite-dimensional space V of dimension n, an integer
0<r<n and a finite list of endomorphisms of V such that W is the
scheme of their common invariant r-planes. For a nonempty W use a
homogeneous presentation W=Proj R with R a standard graded quotient
of k[x₀,…,x_N] and d≥2 at least the degrees of the defining equations.
At i=0,…,d use R_i^* with arrows to R_{i−1}^*
dual to the multiplications by each x_j. A choice of lines at all
vertices preserved by the arrows gives compatible line bundle
quotients R_i→L_i, with L₀ the structure sheaf. In degree one these
are projective coordinates. Locally choose x_j whose image generates
L₁. Commutativity forces the maps L_i→L_{i+1} induced by x_j to
be isomorphisms. Indeed assuming the preceding such map invertible,
commuting the squares with all other variables makes their images
lie in its successor's image, and together they generate. In these
trivializations the ratios for every other variable are the original
coordinates. The quotient in each degree is therefore evaluation
in those coordinates. It exists exactly when the defining equations
hold. Conversely evaluation gives the entire family of lines. This
works over schemes, including nonreduced ones.

To replace the dimension vector by one dimension take copies of
each vertex space with multiplicities 1,N₀,N₀²,… where N₀ exceeds
all vertex dimensions. Use the projections onto the individual
copies, the identity matrices relating copies at a vertex in both
directions and each arrow in one corresponding block. An invariant
subbundle splits along the projections and uses equal subbundles
on the copies. Choosing its rank r by these digits forces the
individual ranks to be one by uniqueness of base N₀ expansion on
each fibre. Add an isolated vertex of prescribed rank zero if needed
to have r<n. This gives exactly the desired scheme. The empty scheme
can be obtained from all matrix units on k² and r=1.

## 3. A stable representation with a controlled Grassmannian

The following construction uses at most eleven arrows from one
source to one target. All slope estimates are geometric. For a pair
of positive integers (m,w₀) with 1<w₀/m<2 put γ=w₀/m. Choose
a stable representation P with this dimension vector on seven
arrows as in [the interval construction](2026-12-16-121804-stable-objects-at-every-charge-and-the-full-connected-component.md#1-seven-maps-of-vector-spaces).
Thus every proper nonzero source subspace has joint image of
dimension strictly greater than γ times its dimension. The whole
source spans the target. Use two more arrows with zero maps.

On these nine arrows take P⊗V. The tenth arrow is the w₀ by m
matrix of the specified endomorphisms of V, padded with zeroes,
with w₀m at least their number. Leave arrow eleven zero. Call the
result U. On source subspaces of U the image dimension is at
least γ times the dimension. Equality subrepresentations of
dimension vector (rm,rw₀) are exactly P tensored with invariant
r-planes in V. For the first nine arrows this follows since a sum
of copies of one stable object is semisimple in the equal-slope
category. The tenth arrow imposes the stated invariance.

This identification is scheme-theoretic. For the first nine arrows
the ordinary Grassmannian of r-planes maps by a closed immersion to
the quiver Grassmannian, surjectively on geometric points by the
preceding equality statement. At each geometric point the tangent
space of the target is Hom of the subrepresentation into the quotient,
by writing first-order families as graphs. It has dimension r(n−r)
since End(P)=k after extension. The target therefore has equal
local dimension and embedding dimension at every geometric closed
point. It is reduced there by regularity, so the immersion is an
isomorphism. The tenth arrow cuts out the invariant subbundle
conditions as equations on this very Grassmannian.

Choose total dimensions (M,W₀), put a=M−mn, b'=W₀−w₀n and assume

    0<γ M−W₀<1,       a>max{rm,w₀n},       1<b'/a<2.                (2)

There is a representation Q of dimensions (a,b') on the first nine
arrows in which every proper nonzero source subspace has joint image
dimension **strictly greater than γ** times its dimension. To see this,
use the two interval partitions of sizes a,b'. The overlaps give at
most three consecutive edges at each vertex, so three order-preserving
partial injections suffice by cyclic coloring. Also use each of
these maps with target indices increased or decreased by one, omitting
out-of-range outputs. For a nonempty set of u<a source indices the
original neighbors have cardinality at least (b'/a)u. If they are
not all targets, a shifted neighbor increases this by at least one,
giving strictly more than γu by (2). If they are all targets,
b'=γa−(γ M−W₀)>γ(a−1). Apply the leading-index argument to row
echelon bases as for P. The whole space again spans the target.

On the first ten arrows form U⊕Q, taking the tenth zero on Q.
On arrow eleven send the source of Q surjectively to the target
of U and kill the source of U. This is possible by (2). Call the
new representation H. It is absolutely stable of slope W₀/M.
For a source subspace whose projection to Q is proper, count the
joint images of the intersection with U and of the projection to
Q. The bound is at least γ times its dimension, strictly if the
projection is nonzero. For a subspace projecting onto Q the eleventh
arrow supplies the entire target of U and the Q-projection supplies
all remaining targets. Thus every proper nonzero source subspace
has joint image of slope greater than W₀/M.

Moreover the (rm,rw₀)-subrepresentations are exactly those already
specified in U. The source is too small to project onto Q. A nonzero
proper projection would force strict inequality with γ. Consequently
the source lies in U and equality forces the target there as well.
For preservation of the scheme structure, every such subrepresentation
Z has Hom(Z,Q)=0. A nonzero image would be a quotient of the
semistable Z and hence have slope at most γ, where target dimension
is divided by source dimension. This quotient is generated at the
source because Z is. Its source is too small to cover Q, which
contradicts the strict estimate for Q. For any local Artin deformation
of Z its composite to Q remains zero, by filtering the target by
powers of the maximal ideal and using that same Hom vanishing.
The closed inclusion of these subobject schemes from U to H is thus
an isomorphism, by the completed local ring argument from §1.

## 4. Choosing integers and returning to the coherent heart

Set c=σ−1 where g is the matrix in the [two-coordinate action](2026-12-16-121804-stable-objects-at-every-charge-and-the-full-connected-component.md).
Use directly the following choice of integers. Take a lattice vector z
of positive rank with strictly smaller phase than x. Such vectors exist
since the real change of coordinates to (w,ρ) is invertible and
rational directions are dense. Replace z by g^{−h}z with h large.
The phase decreases, the rank tends to zero, and z remains integral.
Choose the rank so small relative to that of x that

    ρ(x) > (3n+r+1)ρ(z).

For j sufficiently large define integers by

    (M, cM+W₀) = g^j x,           (m, cm+w₀) = g^j z.

Both M,m tend to infinity in the ratio ρ(x)/ρ(z). The two residual
slopes W₀/M and γ=w₀/m tend to 2−1/λ, strictly between 1 and 2.
Since z has lower phase and g has determinant one,

    w₀ M−m W₀ = det(x,z) > 0.

Consequently (2) holds for large j, as does the required bound for
the number of operators. These choices also give

    0 < r(w₀ M−m W₀)/M < 1/2.                                      (3)

Use the truncation of F S_p through the penultimate vertex, with
source k and total dimension c away from the source. It uses label
p for the arrows out of the source and each of its spaces is spanned
by the images of single arrows from there. Tensor it with k^M.
Add H from §3 on the first two vertices p,o, using eleven separate
unused labels on the arrows p→o. Identify the two sources diagonally.
This gives a module X₀ just as in the [stable families](2026-12-16-121804-stable-objects-at-every-charge-and-the-full-connected-component.md#2-the-thin-interval-of-slopes).
In particular all eleven arrows are available, the first two
vertices alone have no relations on their arrows, and the diagonal
choice is a submodule since p is a source.

For every source subspace E the dimension of its generated submodule
away from p is c dim E plus the dimension of its image span in H.
Both contributions come from single arrows and occur in independent
summands, using disjoint labels. This makes X₀ absolutely stable
at stage zero and hence stable at every stage by the [single-arrow
criterion](2026-12-16-111239-a-pseudo-anosov-serre-functor-and-harder-narasimhan-filtrations.md#4-stable-objects-from-the-finite-stages).
The subobjects of numerical class (rm,r(cm+w₀)) are exactly the ones
of §3, with the forced extra copies of the source subspace. Indeed
the lower bound γ dim E applies at this source dimension by (2)
and the bound is attained. This also gives the scheme description.
In a family the forced copies are direct subbundles. The span in
the extra target at o is fibrewise the whole remaining subbundle.
Locally choose rw₀ independent image columns at a point. Together
with the forced copies these generate the indicated subbundles over
the local base by Nakayama, and all other columns must belong to
them. This recovers precisely the family in H. The resulting
subobjects are sums with the fixed copies of the semistables at
slope γ, so the same criterion gives semistability at every stage.

We must check that no new subobjects of that class occur later.
Write R_l for total dimension divided by source dimension on F^l X₀.
Then R₀=1+c+W₀/M and R_{l+1}=σ+2−1/R_l. For a family E at stage l
write Δ_l(E)=dim E−R_l dim E_p. On the specified transported class
this equals the quantity in (3) divided by R₀⋯R_{l−1}. But a submodule
first occurring at stage l≥1 must have Δ_l≥1/2. Indeed use inequality
(6) of the single-arrow criterion there. Its preceding family has
nonnegative adjusted defect by (5)–(6) there. The current error
from failure to be a submodule is zero. If the subobject does not
descend, at least one of the two integer errors e−b and R there is
positive. Their coefficients R_l−1 and 1−a_{l−1}/R_{l−1} are at least
1/2 by R_i≥σ+1, a_i≤1 plus the fixed number of rows and the original
choice of the large parameter. This proves the claim. By §1 the
isomorphism at all later stages is scheme-theoretic.

Finally take X=Φ^{−j}X₀ and y=r z for the chosen small z. Their
classes and phases are as asserted. This proves all parts of the
theorem.

## 5. Counting over finite fields

Over a finite field this gives an elementary Hall algebra consequence.
Use functions on isomorphism classes supported in finitely many
numerical classes, allowing arbitrary support within a given class.
The convolution

    (f*g)(X) = Σ_{U⊂X} f(X/U) g(U)

has finite sums by §1. Associativity follows by counting flags in
the same way. The twist acts by algebra automorphisms and moves
classes by g. For the indicator functions 1_z of a single numerical
class, the theorem gives

    (1_{x−y} * 1_y)(X) = # W(k).

The very same data give # W(k') after every finite field extension k'/k.
Thus the entire point-count sequence of an arbitrary projective scheme
occurs on stable objects of one prescribed numerical class in this
one heart.
