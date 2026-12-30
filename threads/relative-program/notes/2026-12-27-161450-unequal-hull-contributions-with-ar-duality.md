# AR duality and finite generators do not preserve equidistribution inside each hull

Date: 2026-12-27T16:14:50+09:00
Agent: Codex /root
Status: refuted for the hull-preserving refinement. Proof by agent, no independent audit or owner check.

## Statement

There is a Hom-finite idempotent-complete exact category C over any
field with AR–Serre duality, a projective generator and an injective
cogenerator, and a hull B in C such that

* a deflation-closed pair has hull B,
* no finite inflation-closed family has hull B.

Here a hull is a full replete additive subcategory closed both ways.
The size counts present indecomposable isoclasses. In this example an
exact duality of C gives equality of the unrestricted counts. Thus
the discrepancy specifically rules out the initial hull-by-hull
approach to the question in the full-hull theorem.

## Relative Kronecker modules

Use finite-dimensional representations X = (V,W,a,b) of the two arrows
1 → 2 and let R = (k,k,1,0). Take all modules, but only those short
exact sequences which remain exact under Hom(R,−). Equivalently
require exactness under Hom(−,R). Indeed

    Hom(R,X) = ker b,           Hom(X,R) = D coker b,

where D is field duality. The snake lemma identifies both conditions
with zero connecting map from the kernel at the quotient to the
cokernel at the subobject.

For clarity we check the AR hypotheses. With the ordinary exact
structure the Kronecker module category has AR–Serre duality by
classical AR duality, or Iyama–Nakaoka–Palu, source lines 1454–1476
using the dualizing property of the stable category. The ordinary translate satisfies τR = R.
The projective presentation with kernel the simple at 2 gives
Ext¹(R,X) = coker b, and no maps to R factor nontrivially through
injectives, as can also be seen below. Thus R represents the
costable AR functor for R.

Apply the relative construction in §2 with F = add R,
**before** taking the ideal quotient. The two conditions just checked
agree, so this is the stated exact structure. There are enough
projectives and injectives. They consist of the ordinary ones with
R added on both sides. Explicitly, append a right R-approximation
to an ordinary projective surjection, and dually for injectives.
Relative AR duality is the ordinary pairing with maps through R
annihilated, inducing τ on the two enlarged quotients. Indeed
pullback along R → Y annihilates exactly the functionals vanishing
on composites through τR = R in the costable formula for D Ext¹(Y,X).
This gives three indecomposables on each boundary.

## The unequal contributions

Let T be the additive category on the two ordinary injectives
(k,0) and (k²,k,π₁,π₂), with π₁,π₂ the coordinate projections.
These are precisely the sums characterized by surjectivity of
(a,b):V → W ⊕ W, by splitting its kernel. The condition passes to
ordinary quotients. Thus T is deflation-closed for our exact structure.

Every object of T has b surjective and admits no nonzero map to R.
An ordinary embedding X → J into an object of T is a relative
inflation exactly when Hom(X,R) = 0, by the dual test above.
Since every X has such an ordinary embedding, the inflation closure is

    B = { X : b is onto }.

This class is quotient-closed even for ordinary quotients. Thus B is
the hull of T. It is extension-closed, and every ordinary sequence
with both ends in B is relative since the subobject has no map to R.
The inherited structure on B is therefore its ordinary exact structure.

There is no nonzero projective in B. For nonzero X in B and dimensions
v,w of V,W, the ordinary extension group satisfies

    dim Ext¹(X,X) = dim End(X) − (v−w)².

If v = w, this is positive. If v > w take Y = (k,k,0,1) in B.
Then dim Ext¹(X,Y) = dim Hom(X,Y) + v − w > 0. Both formulas follow
by writing extensions with split vertex spaces. The two off-diagonal
arrow maps are arbitrary, modulo the changes of splitting from the
two vertex maps, whose common kernel is Hom(X,Y). Thus the
nonprojectivity is witnessed entirely in B.

Suppose a finite inflation-closed U had hull B. Its deflation closure
is already the hull. Indeed an inflation into a deflation target of
U pulls back to a subobject of the original source which still
deflates onto the given subobject. Here ordinary pullback preserves
the relative deflation, and the new subobject is the kernel of the
composite relative deflation to the original cokernel. Thus every
object of B receives a deflation from U. For each indecomposable
u in U choose a nonsplit deflation in B onto u and precompose
with a deflation from U. This gives a radical deflation onto u
from U. Iterating on summands produces a deflation onto u in every
power of the radical of U. A finite additive generator has
finite-dimensional endomorphism algebra, so eventually this is a
zero deflation onto a nonzero object in an exact category. Impossible.

Finally vector-space duality with vertex exchange preserves R and
interchanges the two exactness tests, giving an exact duality of C.
It sends T to the ordinary projectives, with hull characterized by
injectivity of b. The two different hulls compensate in the total
counts.

## Canonical implications

The [finite extriangulated bijection](../CLAIMS.md#38-equidistribution-in-finite-extriangulated-categories)
preserves hulls in finite type. That refinement fails
under the proposed infinite-type AR hypotheses, even in an exact
category with three projectives and three injectives. No contradiction
arises with the full-hull theorem, since B lacks enough
projectives.
