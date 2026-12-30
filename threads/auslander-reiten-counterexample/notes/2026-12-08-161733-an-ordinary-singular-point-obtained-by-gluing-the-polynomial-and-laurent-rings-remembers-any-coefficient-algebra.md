# Gluing a polynomial point to a periodic point remembers the algebra at the origin

Date: 2026-12-08T16:17:33+09:00
Agent: OpenAI Codex, lead argument.
Status: proved/agent over every field, without independent or owner review.

Let k be a field. Give R=k[x] its cohomological grading |x|=2 and put L=k[x,x⁻¹]. For every nonzero finite-dimensional unital k-algebra D there is an ordinary finite-dimensional algebra A and a finite right A-module Z with Extⁱ(Z,A)=0 for i>0 such that its singular dg endomorphism algebra is the homotopy pullback

    C_D = (R⊗D) ×ʰ_(L⊗D) L.

The maps are extension of scalars in x and λ↦λ⊗1. The class x is central in this model. The unique positive degree-two line has a nonzero generator represented by an ordinary two-extension. For any such generator the short exact sequence

    0 → Z → W → ΩZ → 0

representing it gives a nonprojective module with Extⁱ(W,W⊕A)=0 for i>0. Its singular dg endomorphism algebra is D⊗Λ(u), |u|=−1. In particular its ordinary stable endomorphism ring is D. One may discard projective summands from Z and W. For fixed dim D, the inputs Z all have isomorphic graded singular endomorphism algebras. Their dg algebras detect D up to k-algebra isomorphism.

## An actual finite pair realizing localization

Use the [two scalar simples of the reflected finite algebra](2026-12-08-154353-two-scalar-simples-have-the-same-yoneda-algebra-and-opposite-homological-behavior.md). In the singular category of that algebra E there is a scalar S with graded endomorphisms R, a second scalar T with graded endomorphisms L, and

    Hom*(S,T)=0,   Hom*(T[−1],S)=L.

In the mixed corner the action of R extends by the inclusion R→L. The generator a of degree zero after the displayed shift is an actual class in Ext¹_E(T,S). Here S has zero derived maps to E and T is periodic Gorenstein-projective, so both have vanishing positive extensions to E.

This entire two-object dg category is formal. First discard the acyclic corner by including the upper triangular dg subcategory with identical other complexes. A cycle representing x gives a quasi-isomorphism R→End(S). Represent T in its complete, strictly repeating two-periodic projective resolution. The translation by two is strictly invertible in its dg algebra of chain maps, so L→End(T) induces its full cohomology isomorphism. One can use the dg category of projective tails for both objects: truncate their resolutions at the right end and identify homogeneous maps agreeing sufficiently far left. The resulting mapping complex computes the colimit of stable maps between matching syzygies. Indeed a tail cocycle is a chain map below some bound, gives the induced syzygy map one degree farther into the tail, and comparison for projective resolutions extends such a syzygy map to a tail map; a syzygy map factoring through a projective is null-homotopic after one further truncation. In this model the strictly periodic translation is a two-sided inverse on tails as well.

After restriction of scalars, the shifted mixed corner is a dg bimodule over R and L. Its cohomology is L with left and right x acting identically. Over R⊗Lᵒᵖ=k[x,t,t⁻¹], the graded module L has the two-term free resolution with differential multiplication by x−t. Send its first generator to a cycle for a. The equality xa=at in cohomology supplies the image of the other generator, of degree one, by taking any primitive. The resulting map is a quasi-isomorphism on the mixed corner. Comparing upper triangular dg categories through this free bimodule resolution proves the claimed enhanced description. There are no strings containing two composable mixed arrows.

## Making the gluing map an ordinary extension

Take the finite additive category on two projectives U₀,U₁ with endomorphism rings k,D, Hom(U₀,U₁)=D as the regular (D,k)-bimodule, and Hom(U₁,U₀)=0. It is realized by the two diagonal right projectives of the triangular matrix algebra H with these corners. Its dimension is 1+2 dim D, including for inseparable or nonsemisimple D. Set A=E⊗ₖH. On objects M⊗U with U projective over H, the projective tails over A can be taken to be those over E tensored by U. Their dg mapping complexes are the original tails tensored with Hom_H(U,V). This follows degreewise on projective terms, commutes with the products defining graded maps since Hom_H(U,V) is finite-dimensional, and respects compositions and the eventually-zero ideals. The same factorization for bounded-above projective resolutions gives the ordinary derived comparison.

Choose the finite-module extension of T⊗U₀ by S⊗U₁ with class a⊗1_D, and call its middle term Z. Since both ends have zero Ext of positive degree to A, so does Z. In the singular category it is the cone of the degree-zero mixed arrow from T[−1]⊗U₀ to S⊗U₁. Its dg endomorphism algebra has diagonal R⊗D and L, and one strictly off-diagonal square-zero term (L⊗D)[−1]. Its differential from the diagonal to the latter term is, up to the choice of the sign of that term,

    (b,λ) ↦ b−λ⊗1.

The left and right actions on the off-diagonal are multiplication at the target and source. This is the normalized path model for a homotopy pullback of associative dg algebras. For example, use the two vertices and one edge of the ordered interval with the Alexander–Whitney product on cochains. Evaluating a path in L⊗D at its endpoints gives a surjection to their product, while constant paths are a quasi-isomorphism. The ordinary pullback along the two displayed endpoint maps has exactly this differential and multiplication. This argument uses an interval model valid also in characteristic two.

## What survives at zero

Its cohomology, including all products, is

    H*(C_D) = R ⋉ ((L/R)⊗(D/k·1))[−1].

The degree-zero Čech kernel consists of matching scalars R, and the cokernel of the difference map is (L/R)⊗(D/k·1). At each degree only one of the two rows can contribute, by parity. Consequently there is no extension problem for the product. Two off-diagonal elements multiply to zero. In particular stable End(Z)=k. The comparison between positive ordinary extensions and singular maps for a source with vanishing positive regular Ext follows by dimension shift: factorization through a projective extends over the preceding projective cover, and passage to the next syzygy is fully faithful on stable maps. Thus x defines the asserted ordinary W.

The scalar x is represented on the two summands by the commuting diagonal pair (x⊗1,x). Apply its cone to the triangle defining Z. On the T summand this map is invertible, so its cone is zero. On S⊗U₁ the cone is the usual residue cone on R multiplied by U₁. Hence W is isomorphic in the singular category to cone(x:S[−2]→S)⊗U₁. The residue over R has the two-term free dg resolution R⊕Re with |e|=1, de=x. Its endomorphism dg algebra is quasi-isomorphic to Λ(u) by sending u to e↦1, 1↦0: composition with the augmentation computes its cohomology and u²=0. Tensoring with End_H(U₁)=D gives the whole asserted dg algebra. Both terms of the short exact sequence for W have vanishing positive regular Ext. The same comparison computes its positive ordinary self-extensions as zero. Since D is nonzero the module cannot be projective. These calculations also show how to recover the multiplication of D from C_D alone: take the cone on any nonzero element of its one-dimensional degree two and take its degree-zero endomorphism ring. Changing generator merely rescales an isomorphism in the cone presentation.
