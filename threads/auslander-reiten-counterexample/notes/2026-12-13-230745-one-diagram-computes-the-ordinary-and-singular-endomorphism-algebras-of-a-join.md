# One diagram computes the ordinary and singular endomorphism algebras of a join

Date: 2026-12-13T23:07:45+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent, without independent audit or owner check.

We strengthen [the interval proof for ordinary endomorphisms](2026-12-05-212508-the-derived-endomorphism-algebra-on-the-join-of-two-modules.md), the [external-product formula for singular morphisms](2026-11-28-145615-singular-morphisms-of-tensor-products-and-isolated-self-extensions.md), and [the join formula for singular groups](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md) (Theorem 8.6). The point is to use two nested ideals in a *single* endomorphism algebra. This identifies the comparison map, including its multiplication and a formality property. No bound on regular duals or self-extensions is required.

Use finite right modules over finite-dimensional algebras over a field k. Write E(V) for the dg endomorphisms of a bounded-above finite-type projective resolution, I(V) for the ideal of maps supported on finitely many source degrees and S(V)=E(V)/I(V) for Vogel's singular dg endomorphisms. The quotient ℓ:E→S realizes localization. See Chen–Wang, [Differential graded enhancements of singularity categories](https://doi.org/10.4171/ECR/21/6), §§3–4 (arXiv:2312.12138v1, source lines 443–456 and 570–612). Use cohomological shifts. A bar on a unital complex denotes the cone of the unit k→C. In particular if V is perfect then S̄(V)≃k[1].

For nonzero Vᵢ over Rᵢ form the three-block join with arms W₁=R₁⊗V₂ and W₂=V₁⊗R₂ going to R₁⊗R₂. The module X has V₁,V₂ at the sources, V₁⊗V₂ at the target and the canonical identifications for both structure maps. All undecorated tensors are over k, with direct-sum totalization.

**Theorem.** Write J(U,V) for the homotopy pullback of the two maps U→U⊗V←V inserting units, in unital dg algebras. One has a zigzag of objectwise quasi-isomorphisms of arrows of unital dg algebras

    (E(X)→S(X))  ≃  ( J(E₁,E₂) → J(S₁,S₂) )

where Eᵢ=E(Vᵢ), Sᵢ=S(Vᵢ). In particular in complexes the reduced comparison is

    Ē(X) → S̄(X)   ≃   (ℓ̄₁ ⊗ ℓ̄₂)[−1].

For two nonperfect inputs the whole arrow is formal. Its source and target are modeled by the square-zero extensions of k by the tensor products of the respective reduced graded self-map spaces shifted by [−1]. The map is the identity on k and the shifted tensor of the two reduced maps. Thus X is indecomposable and aperiodic in the singularity category, even for two periodic inputs. If V₁ is perfect then S(X)≃S₂ as dg algebras and ℓ_X factors through k up to quasi-isomorphism. The analogous assertion holds if V₂ is perfect.

**Corollary.** I(X)=0 in D(k) if and only if at least one of the following holds.

* I(V₁)=I(V₂)=0 in D(k).
* One input has ordinary graded self-maps k by the unit, and one input has singular graded self-maps k by the unit. The two inputs selected here may coincide.

In particular, if both ordinary self-map spaces have a nonscalar class, there is no cancellation of a failure of comparison between the factors. This follows by Künneth since a tensor product of two graded linear maps is an isomorphism exactly when both are isomorphisms or both product spaces are zero. The unit comparison is the identity on k, so testing the reduced map suffices.

## Two ideals in the same algebra

Adjoin a new source to each Rᵢ by Aᵢ=[[k,Vᵢ],[0,Rᵢ]]. Its projective Pᵢ=(k,Vᵢ,1) has radical Vᵢ on the old part. Embed a projective resolution of Vᵢ on that part, and take the cone of its augmentation into Pᵢ. This gives a projective resolution Qᵢ of the source simple sᵢ with Pᵢ as its degree-zero term. Set

    Dᵢ=End(Qᵢ),      Kᵢ=Hom(Qᵢ,Pᵢ) ⊆ Fᵢ=Hom_fin(Qᵢ,Qᵢ) ⊆ Dᵢ.

Here Hom denotes a Hom complex. Every homogeneous endomorphism preserves Pᵢ as no map goes from Pᵢ to an old projective. Thus Kᵢ is an ideal, and Dᵢ/Kᵢ is precisely the endomorphism algebra of Qᵢ/Pᵢ. All homogeneous maps of the quotient lift as graded maps by the direct-sum decomposition. This quotient complex is the chosen old resolution shifted by 1. Using the shift isomorphism (the sign (−1)ⁿ in degree n), the map

    Dᵢ/Kᵢ → Dᵢ/Fᵢ

identifies with Eᵢ→Sᵢ. The unit k→Dᵢ is a quasi-isomorphism because Hom(Qᵢ,sᵢ)=k.

Over A₁⊗A₂ use Q=Q₁⊗Q₂ and P=P₁⊗P₂⊂Q. The corner obtained by deleting the double source is precisely the displayed join, and rad P restricted to it is X, by multiplying the four idempotent blocks. All terms of Q/P are old projectives over this corner. Its only cohomology is X in degree −1 by the augmentation sequence. Again there are no maps from P to those projectives. Thus with D=End(Q), K=Hom(Q,P) and F=Hom_fin(Q,Q) the comparison for X is D/K→D/F.

The natural dg algebra map D₁⊗D₂→D is a quasi-isomorphism by augmenting each target to its simple. On K₁⊗K₂→K and F₁⊗F₂→F the corresponding maps are actual isomorphisms of complexes. Indeed the componentwise Hom identity for finite projectives applies at every pair of source and target bidegrees. For F each map has finite support in all four indices, since each total diagonal of Q is finite. For K the target is in degree zero. We obtain a quasi-isomorphic arrow

    (D₁⊗D₂)/(K₁⊗K₂) → (D₁⊗D₂)/(F₁⊗F₂).

## From ordinary pullbacks to the interval

For Hᵢ=Kᵢ or Fᵢ put Uᵢ=Dᵢ/Hᵢ. The corresponding quotient is the ordinary pullback

    U₁⊗D₂ → U₁⊗U₂ ← D₁⊗U₂.

Indeed the kernels of the two projections from D₁⊗D₂ intersect in H₁⊗H₂, and the common target is the quotient by their sum. Both arrows to the common target are surjective.

Use the following explicit path model for a cospan A→C←B. The interval algebra has functions on the two vertices in degree zero, a basis element h in degree one, d(a,b)=(b−a)h, (a,b)h=ah, h(a,b)=bh, h²=0. Call this dg algebra L. Use triples (a,b,p) where p∈C⊗L has endpoints the two given images. Projection onto A⊕B has kernel the edge C[−1], with connecting map difference up to sign. This proves invariance under componentwise quasi-isomorphisms by the long exact sequence. The strict pullback embeds by constant paths. When the difference is surjective in every degree this is a quasi-isomorphism, since the quotient is the cone of the identity on C up to shift. Thus we may replace the above pullbacks by interval models and replace Dᵢ by k using the unit, simultaneously for both cospans. This proves the arrow description.

For any U,V the triangle of complexes for J(U,V) is the homotopy fibre of U⊕V→U⊗V. Taking the cone of its unit gives (Ū⊗V̄)[−1]. Indeed this is the total complex of k→U⊕V→U⊗V with the difference sign, the shifted tensor of the two unit cones. The construction is natural, also for acyclic U or V.

When both units inject on cohomology choose cochain retractions Sᵢ→k and use the composites Eᵢ→Sᵢ→k in the ordinary cospan. For each J(U,V) the constants together with the pure edges labelled by ker(U→k)⊗ker(V→k) form a dg subalgebra. It is a square-zero extension and its inclusion is a quasi-isomorphism. This follows from the difference map, whose kernel on cohomology is the diagonal k and whose cokernel is the tensor of the two reduced spaces. The inclusions commute with localization. Finally every arrow of k-complexes is formal as an arrow. For instance split it as a zero-differential arrow on cohomology up to chain homotopy, by choosing cycle sections. The resulting homotopy-commutative square can be replaced by strict squares: a homotopy between two chain maps a,b:M→N gives a chain map M→N⊗L with endpoints a,b, both endpoint projections quasi-isomorphisms. First compare the arrow on cohomology to its composite with the target cycle section. Use this path construction to compare that composite to the original arrow precomposed with the source section, then compare by the source section. Applying the square-zero extension functor gives the asserted formality of dg algebra arrows. In the singular cohomology algebra the degree-zero ring is local and all homogeneous elements of nonzero degree square to zero, proving the two claims about X.

If S₁ is acyclic then projection to S₂ is a quasi-isomorphism on J(S₁,S₂). The ordinary interval model still retracts up to quasi-isomorphism onto the constants and pure edges described above, using any cochain retractions of the ordinary units. Projection to the second endpoint vanishes on edges, hence the comparison in this model factors through k.

## Canonical implications

Strengthens the singular and comparison assertions in claim 30. The independent ordinary formula in claim 28 and the external-product theorem in claim 29 supply the underlying constructions. No finiteness of singular morphism spaces is used.
