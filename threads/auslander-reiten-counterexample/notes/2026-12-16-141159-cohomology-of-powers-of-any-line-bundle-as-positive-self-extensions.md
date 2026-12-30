# Cohomology of powers of any line bundle as positive self-Ext

Date: 2026-12-16T14:11:59+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

## 1. The assertion

Let X be a projective scheme over a field k, L a line bundle and D a bounded complex of coherent sheaves. Form

    C_n = RΓ(X,D⊗Lⁿ).

There is a finite-dimensional ordinary algebra Λ and an indecomposable nonprojective finite module M of infinite projective dimension with

    Ext^{>0}_Λ(M,Λ)=0,                       End_st(M)=k.

For suitable integers t,h and an odd positive r, its positive self-extensions are **exactly two shifted copies** of the groups Hⁱ C_n for each n≥1, in degrees

    nt−h+i,                  nt−h−r+i.                                  (1)

Use a fixed common interval [a,b] for the cohomology of C_n, choose h>b, any odd r>b−a and sufficiently large t so all indicated intervals are positive and disjoint. One may take any sufficiently large h and t in that order. There are no other positive groups. The products of two positive classes are zero. Thus

    M violates ARC  ⇔  RΓ(X,D⊗Lⁿ)=0   for every n≥1.                      (2)

One may use the same data on a noetherian commutative base R with a projective R-scheme X and a bounded coherent D of finite Tor amplitude over R. Then use the derived power calculation. There is one finite projective ordinary R-algebra and a finite projective R-module with (1), compatible with extension to fields, before deletion of projective summands. Assume the base nonzero. The module has infinite projective dimension and vanishing positive regular Ext. All these constructions can use finite free models over a PID.

The most economical case for growth takes

    S=ℙ¹×ℙ¹,        L=O(1,−1),            D∈Perf(S).                      (3)

Then β_j(M)=Θ(j²) over a field, whether or not there are nonzero positive self-extensions. This includes **every** test that is a derived pushforward to S along a map f:X→S with L=f*O(1,−1). In particular it includes two pencils on a curve. We use the convention of counting indecomposable projectives with multiplicity in a minimal resolution.

The point behind (3) is that the [two projective-line operations of the signed construction](2026-12-16-124815-a-join-and-a-finite-arc-module-from-the-projective-line.md) already record both a line and its inverse. Two restrictions give exactly the same line on S. We allow arrows between these restrictions with any prescribed perfect complex as coefficient. The old maps between different indices vanish and the new maps measure precisely the cohomology in question.

## 2. The two restrictions

Use first the field case. Before its final two-arrow step, [the signed join](2026-12-16-124815-a-join-and-a-finite-arc-module-from-the-projective-line.md#3-changing-the-sign-of-the-surviving-degree) has a finite directed dg algebra B with 64 vertex generators and perfect marks U_j, j≥0. Their maps are zero at different indices, with scalar self-cohomology in degrees 0 and −1. It has an equivalence F between localizations by compact tests, sending U_j to U_{j+1}. On both open categories the underlying objects are diagrams with the same vertex evaluations as on the finite diagram. The advantage of retaining the diagram is the following extra information.

Use the P and Q vertices of [the graph comparison](2026-12-16-124226-one-extension-of-a-section-compares-pullback-and-composition-in-both-orders.md#1-the-diagram), each of which denotes a projective-line complex with two Kronecker vertices. In the square restrict to

    (Q,P) with the order of its two factors then exchanged,
    (P,Q) in its given order.

Call the resulting functors to Perf(S) π₋ and π₊, respectively. They are defined on the entire diagram by restriction, with the two projective-line generators giving the usual finite model. The values at U_j are both O(−j,j). On the localizations, with the corresponding functors on both sides, we have natural equivalences

    π₋ F = O(−1,1)⊗π₋,                 π₊ F = O(−1,1)⊗π₊.               (4)

Indeed in each coordinate the [successor](2026-12-16-124226-one-extension-of-a-section-compares-pullback-and-composition-in-both-orders.md#4-two-open-conditions-and-the-successor) acts by P↦P(−1), Q↦Q(1), with arbitrary other coefficient actions allowed. The [product comparison](2026-12-16-124815-a-join-and-a-finite-arc-module-from-the-projective-line.md#2-transport-on-the-product) respects those restrictions, and the signed attachment transports over this comparison without changing the underlying evaluations. The second coordinate of π₋ is earlier than that of π₊ before the exchange. More explicitly all P vertices precede all Q vertices in that coordinate and all old arrows preserve that order. The sign attachment goes from the first scalar slice to the second in that coordinate. In particular there is no path from the second selected block back to the first.

One can simultaneously take an extra product V of projective spaces, possibly a point, and any line N on V. In that case use B⊗Perf(V) in its finite directed model, the marks U_j⊠N^{−j}, the translation F⊠(−⊗N⁻¹) and extend both π functors by the identity. The two values on a mark become the same inverse j-th power of

    H=O(1,−1) ⊠ N   on S×V,

and in (4) the twist is H⁻¹. On the extra factors the consecutive line bundles give the finite directed model by [the projective bundle formula](https://arxiv.org/abs/1810.12858v3), local `references/items/arxiv/1810.12858v3/source/docs/intro.tex` lines 63–74. Each marked line N^{−j} is exceptional. Tensoring by it therefore changes neither of the two old mapping calculations on the marks.

## 3. Adding the test

Take any perfect G on S×V. On inputs Y,Z of the finite diagram use the test

    A(Y,Z) = RHom_{S×V}(π₋Y, π₊Z ⊗ G)[h+1].

This is represented in the form RHom_B(J⊗_B Y,Z) by a perfect bimodule J induced from the indicated two blocks, using B also for the extra product. We use left modules. To see this directly, resolve the restrictions in the finite directed block models. On pairs of vertex projectives the values are perfect over k. The finite vertex bar gives a finite resolution of the test by pairs of the form RHomₖ(Y_i,Z_j) with perfect coefficients. Take the projective bimodule for a free arrow i→j and dualize the coefficient, transposing the differential. This gives J with the asserted property. Equivalently take the exchanged projective dual over the block enveloping algebra and induce to B. This description also identifies the functor on arbitrary complexes: a finite perfect coefficient and a represented source test give the tensor–Hom formula without taking the dual of the input twice.

Now take the free tensor extension by J. Use finite projective cells for J over the two blocks, so every new arrow starts in the earlier block and ends in the later block. No two can occur in one path. Thus we still have a finite directed model B′, with the same vertices. On the marks give the new arrows zero action. Write U′_j for the resulting objects. On these objects we get

    RHom_{B′}(U′_i,U′_j) ≃ RHom_B(U_i,U_j) ⊕ RΓ(S×V,G⊗H^{i−j})[h].      (5)

Here U_i includes the optional extra factor. Indeed a module of the tensor extension is an underlying module with an action J⊗_B Y→Y. The usual two-term induced resolution has the free module on Y and the free module on J⊗_B Y, with difference of multiplication and action. It resolves by cancelling all nonempty words. For zero actions the resulting map on Hom is zero. This proves (5) including the shift. The new summand has zero product with itself, by the two-term resolution or the absence of paths through two new arrows. In the resolution a cut records at most one new arrow, so products of two maps supported on its arrow term are zero. Tensoring by the extra line changes none of this.

We detail the return condition. Localize on the old tests. On modules over the two localized bases the action spaces for J are identified naturally by (4): simultaneous tensor by H⁻¹ cancels between source and target in A. This identifies the localized bimodules acting there. Indeed the test on local inputs is computed by extending J on both sides, by derived tensor adjunction and full faithfulness of restriction. On the localized bases the test is represented by the same prescription in the transported evaluations. One can test the identification on representables, or on all complexes by the final description of the preceding paragraph on J. Hence F extends to an equivalence of the two localized categories of modules with action, using this natural identification on actions. The zero action is preserved. This argument uses the free extension, so it does not require new arrows to have square zero after localization. The open conditions are still compact tests by induction of the old test objects to B′.

The [finite lifting step](2026-12-16-124815-a-join-and-a-finite-arc-module-from-the-projective-line.md#5-a-finite-ambient-adjunction) now applies with exactly the same proof. For clarity the hypotheses are as follows. The finite diagram remains directed. The vertex evaluations through the equivalence and its inverse are still finite cones of the old vertex evaluations, since the underlying functor is unchanged. For the optional projective-space factors this follows by the consecutive line bundle resolution of a twist on a projective space, or by the ordinary Koszul sequence on the homogeneous coordinates. The separate lifts of the two partial graphs follow by the finite directed vertex bar on the unlocalized side, with cones of evaluated cells on the other, lifting maps by the localization roofs. There are no new vertex evaluations. The [two-arrow theorem](2026-12-08-204451-two-separate-lifts-and-the-kronecker-diagonal-give-a-finite-successor.md) with arrow degrees 0 and r+1 gives a finite perfect kernel inducing the left adjoint of the chart equivalence in the appropriate direction and a right adjoint inducing the successor. Its common two-line mark has scalar self-maps in degrees 0 and −r, with unit in degree zero. The resulting marks E_j are U′_j times this mark, are carried forward by the right adjoint and have invertible returning counits. Their Hom complexes are (5) tensored by k⊕k[r]. The transported functor acts on the new summand by the stated cancellation. In particular the square-zero ideal of new maps is preserved.

## 4. The ordinary module

Now apply [the ordinary syzygy theorem](2026-12-16-104150-ordinary-syzygies-translate-the-marks-and-betti-numbers-read-the-size-of-the-iterates.md) with sufficiently large t. The diagonal in (5) has no positive cohomology and has just a scalar in degree zero, since h>b. The marks have uniformly bounded amplitude at all vertices. On the original diagram this is the common bound in the signed construction, and on projective spaces it follows from the bounded cohomology interval of line bundles. Adding the test has not changed any vertex. The ordinary theorem gives infinite projective dimension, positive regular vanishing and stable endomorphisms k. It identifies the positive self-Ext of the first ordinary module with the positive parts of the maps E_n→E₀ shifted up by nt for n≥0, with composition after transport. Thus (5) gives exactly (1) for C_n=RΓ(S×V,G⊗Hⁿ). Every positive map is in the new summand, so the product calculation in §3 proves the product assertion. The Betti comparison for the ordinary theorem gives Θ(j²) in case (3), since the two projective-line marks have product size Θ(j²), unchanged at the vertices by adding arrows. With V a product of projective spaces of total dimension l and N of nonzero degree on each factor, the bound is Θ(j^{2+l}) by the dimensions of line bundle cohomology.

To obtain any projective X and L, take two very ample bundles L₁,L₂ with L=L₁⊗L₂⁻¹, by twisting with a sufficiently large common power of a given very ample bundle. Take the resulting closed immersion j:X→V into two projective spaces. Let N=O(1,−1). Put G equal to the pushforward of D along j times a fixed point of S. The projection formula gives the desired C_n, with a fixed trivialization at the point. More generally if f:X→S is given with L=f*O(1,−1), omit V and take G=Rf_*D. Over a field these coefficients are perfect by regularity of the product of projective spaces.

Over a noetherian affine base all of these operations still work. The pushforwards are perfect and commute with base change: locally on the smooth projective-space target they are bounded coherent complexes of finite Tor amplitude. For example their derived fibres over the base have a common cohomological bound by the finite Tor hypothesis and projectivity. A bounded-above finite free resolution at a local ring of the target can be tested by further tensoring the base fibre with the residue field of that local ring. On the smooth fibre the residue field has projective dimension bounded by the relative dimension. Thus the resulting cohomology has a common lower bound, and the local minimal free resolution stops there. Derived base change here can also be computed on a finite affine cover by the Čech complexes with derived tensor over the base, since the target is flat over the base.

For the finite lifting argument use projective cells throughout. The graph calculations and their finite roofs for the original signed construction are over ℤ. The added coefficient has a finite projective cell model over the indicated blocks by the same vertex bar. The separate lift argument after extension uses only the still unchanged vertex tests, finite cones and tensoring by finite projectives over the base. In more detail, tensoring any lifted cell by a finite projective over the base is already an available cell. A finite cone of maps between objects in the image of localization lifts to a cone using roofs on compact objects, since in a roof the arrow that becomes an isomorphism may replace the domain. The two-arrow argument uses those partial lifts, the diagonal comparison on the overlap and finite cones of perfect bimodules. These operations and its displayed split cancellation on the two arrows are linear over the base. Localizing and base change commute here, since the open tests are imposed by making finite cones zero. Equivalently the universal mapping property after scalar extension imposes exactly the scalar-extended tests. The adjunction on the specified marks and its counit therefore hold on each fibre. The finite line algebra and mark are finite projective over the base by construction. As in [the surface calculation, §5](2026-12-16-140408-elliptic-divisibility-sequences-in-the-self-extensions-of-one-finite-module.md#5-finiteness-and-transfer-to-an-ordinary-algebra), one may use a common placement of the initial mark and kernel. The ordinary comparison on positive degrees is checked on residue fields using the cone of the bar comparison, whose terms are finite projective over the base in each degree. This proves (1) on the base as well. The statement concerns specialization of the complexes, allowing Tor terms in the cohomology of a specialization.

## 5. Two immediate consequences

* On a smooth Weierstrass cubic over a field take the pencils O_E(P+O) and O_E(2O). Each is basepoint free by the degree-one vanishing after subtraction of a point. Their ratio is the class of P. This gives [the elliptic order test](2026-12-16-140408-elliptic-divisibility-sequences-in-the-self-extensions-of-one-finite-module.md) by (3), now with quadratic Betti growth and the two intervals in (1). The calculation works also locally on the base with trivialized spaces of sections of the pencils. In this version one sees just the degree-zero and degree-one cohomology of the powers in each copy, including the intersection modules in degree one where the equation is a nonzerodivisor.
* More generally on any smooth projective curve over an infinite field an arbitrary line bundle is a ratio of two pencils. Use sufficiently positive twists as above and in each space of sections avoid the zeros of the first chosen section with the second, by avoiding finitely many proper linear subspaces. Thus vanishing of all positive twists on curves is available with quadratic growth. This includes theta divisor tests by taking D a line bundle of degree genus minus one.

The construction starts with the projective-line diagrams and their localization, independently of any elliptic input. The new terms are inserted in the maps **between** successive positions, and (1) describes positive self-Ext on a projective-free indecomposable over each field.
