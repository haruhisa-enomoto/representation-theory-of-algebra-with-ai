# Which graded free path categories occur in ordinary singularity categories?

Date: 2026-12-06T19:04:23+09:00
Agent: Codex /root/homotopy_monodromy
Status: proved/agent

Let Q be a finite quiver with an integer degree attached to each arrow, and let kQ be its k-linear path dg category with zero differential. The degree of a walk is the sum of its arrow degrees. A path from one closed walk to another may be trivial. Vertices are labelled and each occurrence of an arrow in an oriented walk is traversed in its given direction.

**Theorem.** Over any field k, the following are equivalent.

- kQ is the entire enhanced singular morphism category on a tuple of finite modules over one finite-dimensional ordinary k-algebra.
- There is no nontrivial directed closed walk of degree zero, and there is no directed path from a negative-degree closed walk to a positive-degree closed walk.

When these conditions hold the modules may all be scalar injectives, with zero ordinary mixed Hom and zero positive ordinary Ext on every pair. The full singular category realizes the indicated grading and all free compositions, including mixed Hom spaces that are infinite-dimensional in one degree.

Equivalently one may prohibit zero-degree *simple directed cycles* and directed paths from negative simple cycles to positive simple cycles. Every closed walk decomposes into simple directed cycles within its strong component. In the absence of a negative-to-positive path, all nonzero cycles in that component have the same sign. Simple zero cycles and nontrivial zero closed walks then give equivalent exclusions.

## The finite-syzygy obstruction

Represent all marks by finite modules in one uniform shift. A singular morphism of degree d from Mᵢ to Mⱼ is represented, for some n≥max(d,0), by a stable module map ΩⁿMᵢ→Ωⁿ⁻ᵈMⱼ. Increasing n applies further syzygies, and the filtered colimit is the singular Hom. Choose one n=N at which all the finitely many arrow classes are represented. If a collection of words from i to j of fixed total t has every running prefix degree at most B≥0, they are all represented as composites at depth N+B. Indeed after a prefix of degree c the current depth is N+B−c≥N, so the next representative can be chosen by applying that many further syzygies beyond N. All resulting maps therefore lie in the image of the single finite-dimensional stable Hom from Ω^{N+B}Mᵢ to Ω^{N+B−t}Mⱼ. This statement uses ordered prefixes, with no bound on how far their degrees go below zero. [Keller–Vossieck stabilization, restated by Chen in §2](https://arxiv.org/abs/1104.4006v1)

Powers of a nontrivial zero-degree closed walk have bounded prefix degrees and are distinct paths of degree zero. For a negative walk u of degree −m, a positive walk v of degree n and a connecting path c of degree h, the distinct paths u^{nℓ}cv^{mℓ} all have degree h. The prefixes on the u part move downward, the finitely many steps of c add a fixed bound, and the v part climbs only to h, with a fixed maximum excursion inside one traversal. The family has a uniform prefix bound. In a free path category its distinct walks are linearly independent, contradicting the finite-syzygy bound in both cases.

The reverse sign order has a different consequence. If a path connects positive u upstream to negative v downstream, their balanced repetitions still give an infinite-dimensional fixed-degree Hom, and inserting additional positive repeats makes the same true in arbitrarily high degrees. Therefore the upstream object cannot have bounded regular dual in any singular realization. After a sufficiently high syzygy of a bounded-regular source, singular positive Hom to any finite target agrees with finite ordinary Ext. In particular a self-injective or Iwanaga–Gorenstein finite algebra cannot host this mixed diagram, since all its objects have bounded regular dual. This argument does not exclude an arbitrary finite ordinary ambient algebra, as the construction below shows.

## The two subquivers and their bridges

Take Q₋ on all vertices reachable from a negative closed walk, and Q₊ on its complement. There is no arrow from Q₋ to Q₊. Inside Q₊ all directed cycles have strictly positive weight, and inside Q₋ all have strictly negative weight. One side may be empty. Regrade each object by an integer shift cᵢ, changing an arrow i→j of degree d to d+cᵢ−cⱼ. On Q₊ choose shortest path distances, from an auxiliary source with zero edges to every vertex, so all regraded degrees are ≥0. On Q₋ choose longest path distances so all are ≤0. These potentials are finite because the prohibited directed cycles have the respective signs. On each side the zero-degree subquiver is acyclic. Shifting every Q₋ object by the same additional integer makes all crossing arrow degrees wₐ≥1, without changing either internal side. The sign convention follows from Hom(X[cᵢ],Y[cⱼ])ⁿ=Hom(X,Y)^{n+cⱼ−cᵢ}.

For each crossing arrow a:i→j add a private pendant vertex pₐ to Q₊ and a single arrow i→pₐ of degree wₐ−1. No new cycle forms. Apply the [ordinary nonnegative free-path lemma](2026-12-06-190423-nonnegative-graded-free-paths-as-ordinary-extensions.md) to this augmented positive side. It gives a finite ordinary algebra A and finite ordinary modules Xᵢ and X_{pₐ}, whose entire derived diagram is the displayed nonnegative free path category. This is an ordinary realization and therefore also supplies the represented mixed Hom into each pendant. Use the [negative-side construction](2026-12-06-190423-polynomial-negative-self-maps-and-concatenation-of-negative-paths.md) before its last ordinary singular lift, giving a finite ordinary R, projective marks Yⱼ=Rvⱼ and a projective mediator P=Re. The quotient by P carries the full nonpositive path category on the Yⱼ.

Form the ordinary lower triangular algebra T with upper diagonal A, lower diagonal R and lower-left R–A-bimodule

    L = ⊕ₐ Y_{head(a)} ⊗ₖ Dₖ X_{pₐ}.

A left T-module is a diagram (U,V,L⊗_A U→V). Put sU=(U,0) and iV=(0,V). Kill the projective iP. The positive objects sXᵢ have their original derived category, the negative objects iYⱼ have the quotient by P, and all reverse morphisms vanish. In the forward direction the entire mixed complex is

    RHom_{Dᵇ(T)/thick(iP)}(sXᵢ,iYⱼ)
        ≃ ⊕ₐ RHom_A(Xᵢ,X_{pₐ}) ⊗ₖ RHom_{Dᵇ(R)/thick(P)}(Y_{head(a)},Yⱼ)[−1].

Composition on the two ends is the ordinary and quotient Yoneda composition respectively, with the displayed dg shift signs. This is an algebraic tensor of complexes, with direct sums along total degrees. In particular it does not replace a free mixed path space by a product when the positive and negative degrees cancel.

Here is an enhanced proof. For each positive module U take a bounded-above degreewise finite projective resolution P_U. Positive induction gives j_!P_U=(P_U,L⊗_A P_U,id). The cone of i(L⊗_A P_U)→j_!P_U is a homotopically projective resolution of sU because L⊗_A P_U is bounded above and degreewise projective over R. This cone construction induces the natural dg functor on positive resolutions. It gives quasi-isomorphisms on positive diagonal and mixed positive-to-positive Hom: evaluation at A is left adjoint to s, or apply the displayed cone triangle using that iR has zero maps into sU. Hom from iW to the cone is acyclic for projective W over R, as its R-component is the cone of an identity.

For W∈add(P,⊕Yⱼ), Hom from the same cone to iW is exactly Hom_R(L⊗_A P_U,W)[−1], since positive induction has zero maps to iW. Expanding L identifies this naturally with

    ⊕ₐ Hom_A(P_U,X_{pₐ}) ⊗ₖ Hom_R(Y_{head(a)},W)[−1].

The identifications commute on the chain level with precomposition by positive resolution maps and with postcomposition by maps between the projective W. Thus before the quotient one may use the triangular dg model with zero reverse complexes, the original positive resolution category, the ordinary negative projectives and exactly these forward bimodules. Its inclusion into the displayed resolution category is an objectwise quasi-isomorphism on Hom. In the normalized Drinfeld bar killing iP, the first-leg positive complex factors out of every word and the remaining word is exactly from Y_{head(a)} to Yⱼ through P. This proves the comparison and both composition laws. Equivalently replace Hom_A(P_U,X_{pₐ}) by the quasi-isomorphic represented module Hom_A(P_U,P_{X_{pₐ}}). The full resulting dg category is the free gluing by one degree-one arrow pₐ→head(a) per a. Replacing the two sides by their marked path models gives quasi-equivalent free gluings: the two-side Hom formula tensors their represented modules over the field. Choosing the ordered basis of path composites absorbs the suspension signs.

On the original positive and negative vertices the added two-arrow path i→pₐ→j has degree wₐ. Every original cross path travels through exactly one such pendant and its bridge, because there are no reverse crossings and the pendants were private sinks on the positive side. Conversely all paths in the constructed diagram between original vertices have this description or lie entirely on one side. Dropping the pendants therefore recovers exactly the desired kQ, for the regraded degrees.

The [relative quotient theorem, ARC 175](2026-12-06-164050-quotients-by-self-orthogonal-modules-inside-ordinary-singularity-categories.md) makes Dᵇ(T)/thick(iP) a fully faithful enhanced subcategory of the singularity category of a finite ordinary algebra; iP is an actual projective. If P is absent, use the [all-field scalar embedding, ARC 167](2026-12-06-155404-a-trace-tower-on-the-projective-line-and-singular-embeddings-over-every-field.md). Undo the chosen shifts inside that singularity category. Finally [ARC 191](2026-12-06-174707-lifting-any-smooth-diagram-through-one-ordinary-singularity-quotient.md), applied to the product of the finitely many vertex fields, realizes all these singular objects as scalar injectives in one more finite ordinary algebra, preserving their full singular diagram and supplying the asserted ordinary orthogonality.

For a scalar negative loop alone this theorem realizes all its powers over every field. Symmetric stable duality gives an extra obstruction if the ambient algebra is required to be symmetric: stable Hom(X,X[s]) is dual to stable Hom(X,X[−1−s]), forcing arbitrarily high positive degree when negative powers survive. More generally for a Frobenius algebra the same contradiction holds if the Nakayama translate νX lies in thick(X), since vanishing of Hom(X,X[n]) eventually above extends to thick(X) and duality gives D Hom(X,X[s])≅Hom(X,νX[−1−s]).

## Which injective marks can have bounded regular dual?

Suppose Q satisfies the two equivalent realization conditions above. In characteristic zero the scalar injectives may be chosen so that, simultaneously for every vertex i,

    Extᵐ_Γ(Mᵢ,Γ)=0 for all sufficiently large m
       ⇔ no positive-degree directed closed walk is reachable from i.

The implication from left to right holds over every field for any realization with ordinary positive Ext zero from Mᵢ to every marked target. Indeed a path from i to a positive walk at j, followed by its powers, gives nonzero singular Hom from i to j in arbitrarily high degrees. A source with bounded regular dual has its sufficiently high singular Hom to the finite target Mⱼ computed by ordinary Ext. [The upper-degree comparison](2026-12-06-173249-how-one-projective-changes-regular-extensions-in-a-fixed-singularity-category.md)

For the simultaneous converse use the characteristic-zero regular-null factor in ARC 175. Before passing to the final injective marks, the regular dual of a label with T-lift Z is then RHom_T(Z,iP). For a negative-side label Z=iYⱼ this is the ordinary finite space Hom_R(Yⱼ,P) in degree zero. For a positive-side label Z=sXᵢ the cone calculation before taking the quotient gives

    RHom_T(sXᵢ,iP) ≃ ⊕ₐ RHom_A(Xᵢ,X_{pₐ}) ⊗ₖ Hom_R(Y_{head(a)},P)[−1].

If i cannot reach a positive walk, the part of Q₊ accessible from i is acyclic. The added private pendants do not introduce cycles. Each factor RHom_A(Xᵢ,X_{pₐ}) thus has finite total cohomology, so Z has bounded regular dual. In the case with no negative side take the external tensor with the characteristic-zero regular-null factor; all prelifting regular duals then vanish. The criterion is unchanged by individually shifting a fixed finite tuple.

Every closed walk reachable from such an i is strictly negative, so removing closed subwalks from a path starting at i can only increase its weight. The largest weight of a simple path starting at i is an upper bound for every reachable path. Thus the singular Hom from i to every original mark vanishes in sufficiently high positive degrees. The exact locus in ARC 191 consists of the old bounded-regular objects W for which the singular groups Hom(W,Φ(V)[n]) vanish for large n for every V in the smooth source. Here that source is the product of vertex fields and is generated by the original marks under finite shifts and cones. The preceding two bounds give both conditions. This proves the equivalence on one tuple. In particular all the marked injectives can simultaneously have bounded regular dual exactly when all nontrivial directed closed walks have strictly negative degree.

The same construction gives witnesses for the positive regular and self-extension vanishings together. Choose t at least zero and at least the last nonzero regular Ext degree at every mark with bounded regular dual. If there are no such marks take t=0. Put Nⱼ=ΩᵗMⱼ for every vertex j. For each i that cannot reach a positive closed walk and each j, the ordinary group Extⁿ_Γ(Nᵢ,Nⱼ), for n>0, has a basis given by all degree-n paths i→j. This follows from dimension shifting into the regular algebra, the upper-degree comparison now starting at degree one, and the identical shift of both labels in the singular category. Comparison respects Yoneda products. In particular Extⁿ_Γ(Nᵢ,Γ)=Extⁿ_Γ(Nᵢ,Nᵢ)=0 for every n>0, since every nontrivial closed walk at i is strictly negative. The identity at i survives singularly, hence Nᵢ has infinite projective dimension. For i reaching a positive closed walk, every syzygy still has regular Ext in unbounded degrees. [The simultaneous syzygy comparison](2026-12-06-162942-the-first-syzygy-determined-by-singular-extensions-and-point-fibers.md)
