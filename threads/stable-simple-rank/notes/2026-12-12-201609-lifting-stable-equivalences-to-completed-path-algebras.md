# Lifting stable equivalences to two completed path algebras

Date: 2026-12-12T20:16:09+09:00
Agent: Codex /root
Status: proved/agent, without independent or owner review.

Let A and B be finite-dimensional split basic selfinjective algebras over k, without semisimple direct summands. A reduced biadjoint stable equivalence of Morita type, with A–B bimodule M, admits the following presentation.

* R and S are completed path algebras of finite quivers, completed at their arrow ideals. They have closed cofinite ideals I ⊂ rad R and J ⊂ rad S with R/I = A and S/J = B.
* There are bimodules P over R–S and Q over S–R, finitely generated projective on both sides, with associative Morita context pairings inducing isomorphisms

      P ⊗_S Q ≅ I,       Q ⊗_R P ≅ J.

  In particular (pq)p′ = p(qp′) and (qp)q′ = q(pq′). Ordinary algebraic tensor products suffice.
* We have IP = PJ, JQ = QI and P/IP ≅ M. One can prescribe Q/QI to be the second bimodule syzygy of the inverse kernel.

Conversely, any such context with the stated hypotheses on the quotients gives a stable equivalence of A and B by tensoring with P/IP. In particular the unrestricted count problem over an algebraically closed field is equivalent to asking for equality of the vertex counts of these two quivers. This uses the selfinjective reduction and the [realization of stable simple systems](2026-12-05-163727-realizing-simple-minded-systems-by-stable-equivalences-of-morita-type.md). Neither quiver is required to be a minimal presentation. There is no condition on representation type, grading, smoothability or the Cartan determinant.

## Two facts about presentations

Write R for a completed tensor algebra on a finite arrow bimodule V over the split vertex algebra E. For any finite-dimensional left R-module X there is an exact sequence

    0 → R ⊗_E V ⊗_E X → R ⊗_E X → X → 0,
    r ⊗ v ⊗ x ↦ rv ⊗ x − r ⊗ vx.

The action of all sufficiently long paths is zero. To see exactness, identify the domain with the positive path part of the middle term by concatenation. On projecting the differential to this part one gets the identity minus the operation moving the last arrow onto X and discarding the length-zero output. This operation is nilpotent. The degree-zero part maps bijectively to X. This also proves the right module version. In particular a submodule of finite codimension in a finite projective module is finite projective, by comparison of presentations.

If A = R/I as above, I is therefore finite projective on both sides. Tensoring the displayed sequence for X = A with A on the left gives the bimodule sequence

    0 → I/I² → A ⊗_E V ⊗_E A → A ⊗_E A → A → 0.

Here the kernel is Tor₁^R(A,A) as seen from I → R → A. For the ordinary quiver presentation using a lifted basis of rad A/rad² A this gives I/I² ≅ Ω²_{Aᵉ} A. Indeed the multiplication is a projective cover, and the arrow term covers its kernel minimally. Modulo the radical on both sides the kernel generators v⊗1−1⊗v are a basis, as follows also by projecting the first factor to the vertices and the second to rad A/rad² A on the kernel. Adjoining arbitrary arrows mapping to zero appends the corresponding free vertex bimodule summands to I/I². All tensor powers of I over R identify by multiplication with the ordinary powers, using right projectivity to tensor the inclusions into R successively. In particular

    Iʳ/Iʳ⁺¹ ≅ (I/I²)^{⊗_A r}.

The arrow and I-adic topologies agree since some arrow power lies in I.

## Choice of the first presentation

Put N = Hom_A(M,A), so B → N ⊗_A M is the ordinary adjunction unit. We use that this inclusion splits with enveloping-projective complement and that M ⊗_B N is A plus an enveloping-projective. These are the reduced biadjoint hypotheses used in the [Frobenius inclusion construction](2026-12-05-210908-depth-two-frobenius-extensions-realizing-stable-equivalences.md). Equivalently, for an inverse pair the unit is an isomorphism modulo enveloping-projectives by the adjunction triangles for the invertible kernels in the quotient. In a decomposition with one diagonal and projectives, its projection to the diagonal is then invertible. Indeed the ideal of endomorphisms through projectives of a module without projective summands lies in its radical.

Take L = Ω²_{B⊗Aᵒᵖ} N. The kernel sequences split on each side, so L remains projective on both sides. Tensoring a bimodule resolution with M takes projectives to projectives and computes M ⊗_B L as a second syzygy of M ⊗_B N. Thus it is Ω²_{Aᵉ} A plus some enveloping-projectives. Choose the extra arrows above and fix an identification

    W = I/I² = M ⊗_B L.

The entire lifting argument below works for any side-projective L with this property. The map

    α : L → Hom_A(M,W),     α(l)(m) = m ⊗ l,

is the unit tensored with L. It is a split injection with B–A enveloping-projective complement Z. Indeed each external B–B projective tensored with L is external projective on B–A. Enveloping-projectives for any pair of the split Frobenius algebras here are also injective.

## The two lifts

Lift the left A-projective M to a finite left R-projective P, and the right A-projective L to a finite right R-projective T, using the vertex projectives. For now neither carries an action of the second algebra. Put

    D = End_R(P)ᵒᵖ,      D_r = Hom_R(P,IʳP),
    H_r = Hom_R(P,Iʳ)   for r ≥ 1.

Write pd for the action of D and dq for the map p ↦ q(pd) on H_r. The map q ⊗ p ↦ (u ↦ q(u)p) identifies H_r ⊗_R P with D_r. All the filtrations are separated and complete with finite-dimensional successive quotients. We have D/D₁ = End_A(M)ᵒᵖ with its right action map from B.

We seek a linear lift s : B → D of this action and a right R-linear lift j : T → H₁ of α. Arbitrary initial lifts exist by linear algebra and projectivity of T. For every such j, write Q = j(T) and J = Q ⊗_R P ⊂ D₁. In fact j is injective with

    Q ∩ H_r = j(T I^{r−1}),     J ∩ D_r = (Q ∩ H_r) ⊗_R P.

On the (r−1)-st layer its map into H_r/H_{r+1} is α tensored with W^{⊗_A(r−1)}, a split inclusion. This follows by multiplying representatives on the right, using finite projectivity of P and the description of the I-layers. The same argument tensors with P for the second equality. In particular Q and J are closed. The subspace J is a right ideal of D since right multiplication changes only the P factor. Also JQ ⊂ QI, by the pairing formula.

The two requirements are

    s(b)s(c)−s(bc) ∈ J,           s(b)Q ⊂ Q.

We improve the lifts one layer at a time. At step r ≥ 1 assume that the first requirement holds modulo D_r and the second modulo H_{r+1}. At r = 1 these follow from the ordinary B-action and B-linearity of α. The defect spaces for the next corrections are

    D_r / ((J ∩ D_r) + D_{r+1}) ≅ Z ⊗_A W^{⊗_A(r−1)} ⊗_A M,
    H_{r+1} / ((Q ∩ H_{r+1}) + H_{r+2}) ≅ Z ⊗_A W^{⊗_A r}.

They are respectively injective B–B and B–A bimodules, by external projectivity and projectivity on the right of all successive factors. The actions on the layers are through the original actions.

First, s(b)s(c)−s(bc) defines a B-bimodule Hochschild 2-cocycle in the first defect space, using (J+D_r)/(J+D_{r+1}) for this space. Indeed the ordinary associativity identity for the defect passes to the quotient because JD ⊂ J and s(b)J ⊂ J+D_{r+1} by the second inductive assumption. As the coefficient bimodule is injective, its positive Hochschild cohomology vanishes by the bar resolution. Subtract a lift of a correcting 1-cochain in D_r from s. This achieves the first requirement modulo D_{r+1} without changing the second at its current order.

Next consider the right A-module

    (Q + H_{r+1}) / (QI + H_{r+2}).

It is annihilated by I on the right. The corrected s makes it a B–A bimodule. Indeed s(b)QI ⊂ QI + H_{r+2}, the multiplication defects lie in J + D_{r+1}, JQ ⊂ QI and JH_{r+1} ⊂ H_{r+2}. The action of s(1) is the identity since it is idempotent here and differs from 1 by a filtration-raising map. The module is an extension of L by the second defect space, using Q ∩ H_{r+1} ⊂ QI. Split this extension by injectivity. The difference between the resulting section and that supplied by j on T/TI lifts to a right R-linear map T → H_{r+1} by projectivity. Add this correction to j.

For clarity, the resulting j′ has j′(TI) = j(TI) modulo H_{r+2}. Thus stability of the chosen section gives s(b)j′(T) ⊂ j′(T)+H_{r+2}. Changing j also leaves J unchanged modulo D_{r+1}. Both inductive conditions now hold one step further. Taking limits supplies the two requirements, since the images are closed and the lifts stabilize at each finite order.

## The second algebra and the pairings

Set S = s(B)+J ⊂ D. The requirements make S a closed subalgebra with two-sided ideal J and quotient B. It contains 1, since 1−(1−s(1))^a belongs to S for every positive a and converges to 1. The evaluations P ⊗_S Q → I and Q ⊗_R P → J obey both associativity identities by definition. The first is surjective since it gives M ⊗_B L ≅ I/I² after reduction. Explicitly the span of the evaluations is a right ideal, and Nakayama applies to the finite right module I. Thus

    PJ = IP,    JQ = QI,    Jʳ = (Q I^{r−1}) ⊗_R P = J ∩ D_r.

In particular S is complete for the J-adic topology, J ⊂ rad S and the radical topology agrees with this topology. On taking layers we obtain

    Jʳ/Jʳ⁺¹ = L ⊗_A W^{⊗_A(r−1)} ⊗_A M = (L ⊗_A M)^{⊗_B r}.

The multiplication is concatenation under these identifications, by the evaluation formula. The layers of P on the right are M tensored over B with these layers of S, and those of Q on the left are the same layers tensored with L. Consequently P is finite projective over S on the right and Q is finite projective over S on the left. Indeed lift the vertex projectives for M_B and for {}_B L to S by lifting the idempotents through the complete filtration, and map these sums into P and Q by lifting the maps on reduction. The maps are isomorphisms on every associated layer and hence on the complete modules. Now P ⊗_S Q → I is a surjection of finite projective right R-modules inducing an isomorphism modulo I. Its split kernel vanishes by Nakayama.

## Why S is again a completed path algebra

Let U = rad S as a left S-module. It is finitely generated because J = Q ⊗_R P is, and B is finite-dimensional. The module P ⊗_S U embeds into P with finite-dimensional quotient, so it is R-projective by the first presentation fact. Its reduction M ⊗_B (U/JU) is A-projective. Tensoring with N shows that U/JU is B-projective. Also Tor₁^S(B,U) = 0 by dimension shifting from U ⊂ S since J is projective on the right. Lifting a finite projective cover of U/JU to S therefore gives a surjection from a finite projective onto U with kernel K satisfying K = JK. Here no finiteness of K is needed, since K is in a finite projective separated for the J-adic filtration. Thus U is projective.

Lift the split vertices of S/U to a complete set of orthogonal idempotents, and lift a vertex basis of U/U² to arrows. The map from the sum of left vertex projectives given by these arrows onto U is an isomorphism by projectivity and minimality. Iterating gives the path basis of each Uʳ/Uʳ⁺¹. Completeness now gives the asserted isomorphism from the completed path algebra to S.

## Converse and the powers of the two ideals

For any context of the stated kind set A_h = R/Iʰ, B_h = S/Jʰ, P_h = P/IʰP and Q_h = Q/JʰQ for h ≥ 1. Associativity gives IP = PJ and JQ = QI. The reductions are projective on both sides, and the pairings identify the two composite kernels with I/Iʰ⁺¹ and J/Jʰ⁺¹. The h-fold tensor power of the first composite over A_h is Iʰ/I²ʰ, by the tensor description of the powers of I and reduction on both sides. The other power is Jʰ/J²ʰ.

The two presentation sequences at the start, applied to Iʰ and Jʰ, identify these powers with second bimodule syzygies up to projective summands. Tensoring those sequences with a module realizes its second syzygy stably, since the sequences split on the right. Hence the two functors induce equivalences of singularity categories for every h. Indeed the h-th powers of both composites are shifts by −2 there, and an endofunctor with an invertible positive power is invertible. At h = 1 the quotients are selfinjective and one obtains inverse equivalences up to syzygy on ordinary stable categories. This proves the converse. No selfinjectivity of the higher quotients is asserted.

## Canonical implications

The quivers of R and S have the same vertex sets as the simple labels of A and B respectively. A discrepancy over an algebraically closed field exists exactly when a pair of the indicated complete presentations with selfinjective quotients without semisimple factors has unequal vertex counts. The matched tensor powers supply simultaneous singular equivalences of all relation-ideal thickenings. The equality of the vertex counts remains open.
