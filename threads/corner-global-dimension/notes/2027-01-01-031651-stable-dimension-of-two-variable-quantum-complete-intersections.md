# Stable dimension of two-variable quantum complete intersections

Date: 2027-01-01T03:16:51+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Over any field k, for m,n≥2 and any c∈kˣ let

    A=k⟨x,y⟩/(xᵐ,yⁿ,yx−c xy).

Write s for the Rouquier dimension of the stable category of
finite modules. Then

    s = Odim A = 1   when 1/m+1/n > 1/2,
    s = Odim A = 2   when 1/m+1/n ≤ 1/2,
    c.gldim A = gen.dim A = rep.dim A = s+2.

The formula includes c of infinite order. The lower bound for the
stable category will work even over countable fields.

More generally for every twist A in the
[product of chains theorem](2027-01-01-031506-products-of-chains-give-extra-oppermann-parameters-on-complete-intersections.md), including the
commutative algebra, with grid B and r variables,

    dim(stable mod A) ≥ r−1 + Odim B.                                 (1)

## Two small grids

By the preceding theorem, Odim A≥1, and it is at least two if
the product of chains [m−1]×[n−1] has Odim at least one.
Assume m≤n, interchanging the generators and inverting c if needed.
When 1/m+1/n≤1/2 the grid contains a 3×3 or 2×5 rectangle.
We exhibit the needed families explicitly.

In the 3×3 case take the idempotent corner on (1,2),(2,1) and
(2,3),(3,2). It is the complete bipartite quiver with two
sources and two sinks, all arrows going from sources to sinks.
Take dimension one at all vertices and put 1 on three arrows
and a variable t on the fourth. For the 2×5 case use a morphism
between diagrams on the increasing chain of length five,

    [2,5] ⊕ [3,4]  →  [1,4] ⊕ [2,3],

where [a,b] has value k on its interval, zero elsewhere, and
identity transitions inside. Each pair on the same side has zero
Hom both ways. Each of the four forward Hom spaces has dimension
one, by the criterion [a,b]→[c,d] nonzero iff c≤a≤d≤b. Again
use three entries 1 and one entry t relative to the standard
interval maps.

The extension given by varying t by ε is nonsplit at every
geometric point in either example. A splitting would express
the derivative as an infinitesimal change of bases on the two
sides, diagonal in each case. The three fixed entries force all
four infinitesimal scalars equal, contradicting derivative 1 on
the remaining entry. Thus Odim≥1 over the original field by
[diagonal detection](../../auslander-questions/notes/2027-01-01-022852-detecting-oppermann-lattices-on-the-diagonal.md).
Use also the corner inequality there to pass to the full grid.

## A uniform ghost argument

Consider the family in the proof of the product of chains theorem
on the nonempty affine open where it agrees with its polynomial
model L. Let d=r−1+Odim B. The model is a d-dimensional Oppermann
lattice. On shrinking the open we may assume that all graded
components of the two cokernels in the periodic factorization are
free over the base. There are only finitely many components since
the modules factor through the truncated polynomial ring. The
two-sided periodic complex of free modules modulo all powers
stays exact on all finite-length specializations in this open.
Indeed it is exact by cancellation of x₁^{m₁}, and its two
cokernels are free over the base.

After applying the character twist, shifted graded free modules
remain ungraded free. Concretely the ordered monomials acting on
a single generator give the old basis multiplied by nonzero scalars.
Thus the two-sided exact complex still realizes all syzygies and
cosyzygies, up to projectives, also naturally on short exact
sequences of parameters. We may represent every shift of L in
the stable category by one of just two families with an internal
degree shift by a multiple of γ before twisting. Such an internal
shift only changes the twisted actions by rescaling each generator
by a power of χᵢ(γ). No periodicity of these scalars is required.

Fix a finite A-module T. For each shift j, ordinary Hom from T
to the indicated representative Lⱼ is a matrix kernel in chosen
bases, using the equations for the generators of A. The sizes
and the degrees of these matrices after clearing denominators
are bounded independently of j, since only the scalar factors
change. All their coefficients lie in one field F⊆k finitely
generated over the prime field, obtained using the entries of T,
the two families, the twist and the equations defining our open.
For each j take a nonzero minor of generic rank, using 1 for rank
zero. These minors and the open conditions are nonzero polynomials
of bounded degree over F.

There is a tuple over some finite separable extension E/k at which
**all** those polynomials are nonzero. In fact suppose D bounds
the degree in each variable. Substitute successive powers
b, b^{D+1}, …, b^{(D+1)^{d−1}}. By distinct base-(D+1) exponents
it suffices that b has degree greater than (D+1)ᵈ over F. In
positive characteristic take b generating a sufficiently large
finite field over the prime field. In characteristic zero use a
generator of a sufficiently large cyclotomic field. The subfield
of F algebraic over the prime field is finite over it, by finite
generation, so such degrees are unbounded. Both choices are
separable over k and E=k(b) works.

At this tuple the Hom equation matrices have constant rank in
the local ring, since one maximal minor is a unit and all larger
ones vanish identically. They reduce there by invertible operations
to identity and zero blocks. Thus ordinary Hom from T_E is exact
on each shifted family applied to short exact sequences of
finite-length parameters at the tuple. In particular the connecting
morphism in the stable category of each such sequence on L is a
T_E-ghost. It induces zero on Hom out of every shift of T_E, by
the surjectivity just proved, which passes to stable Hom.

By [rectangular thickening](../../auslander-questions/notes/2027-01-01-022852-detecting-oppermann-lattices-on-the-diagonal.md#uniform-rectangular-thickenings)
at that tuple over E there is a product of d parameter extensions
nonzero on L. In the stable category of a Frobenius algebra this
is a nonzero composite of d ghosts, since positive Ext is stable
Hom into the corresponding shift. The ghost lemma excludes
generation in d layers by T_E. Indeed one ghost kills maps from
a summand of a sum of shifts, and induction over triangles gives
the corresponding assertion for d ghosts on d layers.

If T had generated the stable category over k in d layers, scalar
extension would give that generation over E. Restrict any finite
module to k and extend back, using the separability splitting to
recover it as a summand. The functors preserve projectives and
induce exact functors of stable categories. This proves (1), since
T was arbitrary.

## Finishing the formula

The stable category is the singularity category here, and the
[corner bounds](2026-12-05-000334-syzygy-resolutions-and-dimension-bounds.md)
give s≤c.gldim A−2. Also Odim A≤c.gldim A−2. The
[short flag theorem](2027-01-01-031047-one-fewer-flag-position-gives-the-complete-two-variable-formula.md) gives rep.dim A≤3 in
the first range. The general upper bound is four by Bergh–Oppermann
as cited in the product of chains theorem. Comparing these upper
bounds with (1) and the two small grids proves all assertions.

The ordinary extension dimension also equals s in these two-variable
examples. It bounds s from above since short exact sequences give
triangles. In the other direction a generator-cogenerator attaining
rep.dim A gives additive resolutions of length at most rep.dim A−2.
Replacing the successive kernels by cosyzygies gives generation in
the same number of extensions, using the generator and its first
rep.dim A−2 cosyzygies together with the injectives. More explicitly
a short exact sequence 0→U→V→W→0 gives an extension of Ω⁻¹U by V
with W as summand by pushing out along U→I(U), and applying
cosyzygies to a short exact sequence preserves exactness up to
adding injectives by the horseshoe construction.
