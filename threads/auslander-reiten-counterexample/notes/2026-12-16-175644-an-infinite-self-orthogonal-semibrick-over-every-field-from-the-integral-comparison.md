# An infinite self-orthogonal semibrick over every field from the integral comparison

Date: 2026-12-16T17:56:44+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

There is a finite free ℤ-algebra A with a sequence of finite free left representations M_i, i≥0, with the following properties after base change to **any** nonzero commutative ring k.

    RHom_A(M_i,M_j) ≃ k if i=j,        0 if i≠j.                          (1)

Each has a line at the same specified idempotent. Each has infinite projective dimension, and over fields each has infinite injective dimension as well. In particular over a field the M_i are an infinite semibrick with every positive extension between any two members zero. This part uses the ordinary commutator diagram alone as input from ARC.

One can impose in addition either of the following conditions, changing the algebra but preserving (1), the underlying ranks and the specified line.

* All the M_i have infinite grade, including vanishing of ordinary maps to the regular module.
* The algebra is symmetric, all maps between the M_i survive modulo projectives, and each M_i is nonprojective.

These last two forms use the [independent scalar ARC result](2026-12-12-101932-two-polynomial-extension-rings-give-a-type-ii-witness-over-every-field.md). Thus the semibrick can consist entirely of ARC witnesses over one symmetric algebra even in characteristic two. The enhanced stable maps on it over a field are just one exterior algebra on a **negative** degree-one generator per label, with no maps between different labels. This strengthens the ordinary Hom assertion in [the earlier all-field tensor transfer](2026-12-08-144924-quiver-representations-and-tilting-complexes-as-modules-over-one-symmetric-algebra.md), which gave positive vanishing.

An infinite family satisfying (1) in characteristic zero was obtained from sl₂ in [Enomoto questions, claim 19](../../enomoto-questions/notes/2026-10-11-164622-eno004-nonsplit-third-ext-cancellation.md). The method below has a different characteristic behavior. One sum which could give a coefficient j instead has exactly one nonzero term, for every j.

## The construction and proof

Take the diagram B, modules H_i, bimodule F and class η of [the five-sphere calculation](2026-12-16-175419-a-circle-a-three-sphere-and-two-ways-of-reading-a-five-sphere.md), using [the fixed three-sphere parameter](2026-12-16-175250-a-fixed-three-sphere-parameter-acting-on-all-the-comparison-squares.md). B is a finite free directed dg algebra supported in nonpositive degrees. The class is B→F[3] with F nonpositive. All the H_i are ordinary H⁰B-modules with the specified line. Let A be the [finite ordinary algebra of this class](2026-12-16-175530-a-finite-integral-stage-for-a-bimodule-class-on-a-directed-dg-algebra.md) and M_i the corresponding inflations.

For unequal labels all terms of the spectral sequence there vanish. For equal labels, column zero has k in degrees 0 and 5. Each column j≥1 has k in degrees

    2j+2,      2j+5.

The differential from the lower entry in column j to the upper one in column j−1 is an isomorphism, exactly [the last insertion calculation](2026-12-16-175419-a-circle-a-three-sphere-and-two-ways-of-reading-a-five-sphere.md#4-the-coefficient-and-all-its-insertions). Only the identity remains. This gives (1). The dg category on the M_i itself is formal, since inclusion of the identity lines gives a quasi-isomorphism on all maps. For infinitely many objects choose one projective resolution for each.

Here is the mechanism in more detail. With the free comparison loop, different weights are already orthogonal but a circle survives at each label. Relative to a second copy of the weight the dual of the mapping complex of that circle has a test in degree −1. The generator acts on this test by a unit. A triangular gluing uses this action to cancel the degree-one class, while also putting a copy of a three-sphere two degrees higher. This leaves a five-sphere. The operation associated with a point on the three-sphere takes a cochain there and returns the constant diagram on its value. It preserves the mark, sends the top class to zero and admits a degree-three comparison with the identity which evaluates to that top class. Passing through the two adjoints in the gluing lets this degree-three operation hit the degree-five class. In every higher column all but one insertion have to pass through the point. Those terms vanish. The construction includes no division by a weight and no infinite-order field unit.

To see that no projective dimension can be finite over a field, the class [M_i] in the ordinary Grothendieck group is polynomial in i with rational coefficients after tensoring the group with ℚ. Indeed the modules are supported on H⁰B, which is split directed. Their dimensions there are the vertex dimensions of the two entries Z_i,Y_i of the gluing. The original gate uses a line and i states. All dimensions are sums or products of 1 and i, with fixed parameter dimensions. The map of Grothendieck groups by inflation preserves this polynomial law. If M_b had finite projective dimension, Euler pairing with it on the left would be a linear functional on that group, equal to 1 at i=b and zero at every other i by (1). This is impossible for a polynomial. Pairing on the right excludes finite injective dimension. These are statements about integer dimension vectors, regardless of the characteristic. The same infinite-projective-dimension assertion over arbitrary nonzero k follows by reduction to a residue field. A finite projective resolution would remain exact since the module is k-free and the projectives are projective over k.

## Making the entire family ARC witnesses

Take the tensor product with the opposite of Δ from the scalar result, using its augmentation on the added factor. Tensoring resolutions preserves the derived maps and gives zero derived regular dual for each module. Over ℤ this can be computed by free relative-to-ℤ bar resolutions. Their terms are finite free and bounded above. The regular cochains of the scalar are acyclic and split over ℤ, and its endomorphism cochains retract up to homotopy onto the unit. These identities persist after base change. Thus one finite free integral algebra suffices for the infinite-grade assertion.

For the symmetric version inflate further to the trivial extension by the integral linear dual. This is also derived induction. Indeed the discarded summand is the tensor with the dual of the regular bimodule, which is dual to the regular cochains on the first tensor product, and is contractible over ℤ as an underlying complex. Use again base change for any k. Adjunction preserves all derived maps. Maps to the symmetric regular module land in its dual ideal since projection to the old regular module gives zero. Maps out to the inflations kill that ideal. This proves nonprojectivity and the assertion on stable maps. Positive regular Ext vanishes by the symmetric trace and base freeness. Over fields [the cyclic completion formula](2026-12-08-104133-cyclic-completion-of-singular-morphisms-under-symmetric-induction.md) applied to the infinite-grade marks gives the stated dg description on every finite subfamily, or simultaneously by the same objectwise construction. Over a general nonzero base the infinite projective dimension again follows by a field fibre.

In particular the symmetric example has finite sums of mutually orthogonal ARC bricks of every size with **semisimple ordinary endomorphism algebra**. For the sum of a finite set of labels over a field, the action map to the product of the full matrix rings on the summands is a homological ring epimorphism. Indeed restriction from the product is fully faithful on finite modules and preserves all their extensions by (1). Applying this to its regular module and the dual of its regular module on the other side and dualizing gives the derived multiplication isomorphism.
