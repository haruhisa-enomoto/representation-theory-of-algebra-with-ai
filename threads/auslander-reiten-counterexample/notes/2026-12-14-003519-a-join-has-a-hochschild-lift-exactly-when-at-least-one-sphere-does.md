# A join has a Hochschild lift exactly when at least one sphere does

Date: 2026-12-14T00:35:19+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check.

This strengthens the [sufficient lifting theorem](2026-12-12-210148-direct-cartesian-mayer-vietoris-proof-for-both-arc-gluing-steps.md) for the standard join. The proof uses the same doubled one-point extension as the [comparison calculation](2026-12-13-230745-one-diagram-computes-the-ordinary-and-singular-endomorphism-algebras-of-a-join.md). The entire positive characteristic image can be computed. Neither boundedness hypothesis nor perfection of any arm is needed. All algebras and right modules are finite-dimensional over a field k.

For V≠0 over R let E(V)=Ext*_R(V,V), C(V)=im(χ_V:HH*(R)→E(V)), with χ the characteristic homomorphism given by tensoring bimodule maps on the left by V in the derived category. Put Q(V)=E(V)/C(V) as a graded vector space. A bar means quotient by k·1. For the standard three-block join T with arms R₁⊗V₂ and V₁⊗R₂ let X=V₁⋆V₂. Over the overlap algebra R₁⊗R₂ its component is V₁⊗V₂.

**Theorem.** Under the connecting isomorphism Ē(V₁)⊗Ē(V₂)→Ē(X) of degree +1,

    C̄(X) = δ( C̄(V₁)⊗Ē(V₂) + Ē(V₁)⊗C̄(V₂) ).

Equivalently the classes missed by evaluation are exactly

    Q(X) ≅ ( Q(V₁)⊗Q(V₂) )[−1].

In particular χ_X is surjective iff some χ_{Vᵢ} is surjective. For two ordinary spheres of positive dimensions (bounded dual and E=k·1⊕k·u in degrees 0 and its dimension), a Hochschild frame means that u is in the image of χ. The join is framed iff at least one input is framed. The same condition on leaves is necessary and sufficient for every iterated binary join. This assertion concerns the given algebras. The characteristic image can change under enlarging an algebra, even when all the ordinary and singular self-maps stay the same.

## A source measures the missing classes

Let

    A=[ k   V ],       s=new source,      e=old idempotent.
      [ 0   R ]

The elementary bimodule presentation is

    0→K→(As⊗sA)⊕(Ae⊗_R eA)→A→0,          K=As⊗V⊗_R eA.

On the first summand of the middle term multiply V into sA. On the other multiply it into Ae, with the opposite sign. At the source-to-old block the sequence simply identifies two copies of V. The two diagonal blocks map identically to those of A. This proves exactness. The presentation is the one-point case of the triangular Hochschild sequence of Happel, Cibils and Michelena–Platzeck (compare Cibils–Marcos–Redondo–Solotar, [Cohomology of split algebras and of trivial extensions](https://arxiv.org/abs/math/0102194v5), §6, source arxiv-source.tex lines 874–884 and 940–964).

Applying derived bimodule Hom into A gives the triangle with terms HH(A), HH(k)⊕HH(R), E(V), read here as complexes. Indeed the K term uses a right R-projective resolution of V. The old diagonal term can be resolved with a bimodule bar resolution of R, since it splits on the left over R and eA is the regular left R-module. Adjunction gives the asserted Hom complexes. The maps from the two diagonal terms to the edge are scalar action and minus χ_V. For the second map the edge inclusion uses multiplication V⊗_R R→V. A lift in the two resolutions just described takes V⊗_R Bar(R) as resolution of V and uses the inclusion V=sAe into Ae. The resulting cochain acts by tensoring on the left with V. The map HH(A)→HH(R) is corner restriction by the counit of the same adjunction. In degree zero scalars are already in C(V). Thus for n≥0 the boundary identifies

    Qⁿ(V) ≅ ker(HH^{n+1}(A)→HH^{n+1}(R)).

Every class of this kernel, viewed as A→A[n+1] in the bimodule derived category, factors through K[1], since the boundary comes from the displayed short exact sequence. In particular the intermediate bimodule has only the new source row.

## Remove the double source

Write Aᵢ for the one-point extensions just used on the two inputs. Put D=A₁⊗A₂ and p=s₁⊗s₂. Then

    D = [ k   X ],     (1−p)D(1−p)=T.
        [ 0   T ]

This is the four-block description of the join. In particular the cokernel for X in degree n+1 identifies with the kernel of HH^{n+2}(D)→HH^{n+2}(T). Each pair of kernel classes for the individual sources in degrees a+1,b+1 gives a tensor in that kernel for a+b=n. Indeed their exterior product factors through (K₁⊗K₂)[2], which has only the p-row and is killed by the exact corner restriction (1−p)(−)(1−p). These tensors are independent across bidegrees by the external Künneth isomorphism for bimodule Ext, proved by tensoring bounded-above finite-type projective resolutions and augmenting the targets. Consequently

    dim Q^{n+1}(X) ≥ ∑_{a+b=n} dim Qᵃ(V₁) dim Qᵇ(V₂).

For the reverse bound, the positive ordinary Ext of X is the shifted tensor of the reduced groups, by the cartesian sequence. Every product of a characteristic class in one factor and any ordinary class in the other gives a characteristic class after the shift. To recall the argument, use the triangular bimodule presentation with one edge term for each arm. On the second arm W₂=V₁⊗R₂ take ξ=x⊗η₂ in its bimodule self-Ext. Apply the bimodule connecting map with edge entries (0,ξ). Tensoring on the left by X induces the full vertex presentation of X. On its edge kernel the class evaluates on the second summand to x⊗χ_{V₂}(η₂) and is zero on the first. The cartesian presentation maps into the full one by identity on X, inclusion of the two source terms and the difference (1,−1) on the common overlap (under the two identifications). By naturality the boundary on the cartesian presentation therefore gives δ(x⊗χ_{V₂}(η₂)) up to a sign. The first arm works the same way. The bimodules Wᵢ are free on the left, as needed for the tensor calculation. This also applies when a or b is zero. Hence C̄(X) contains the indicated subspace. Its quotient in Ē(X) has exactly the dimension on the right in each degree. Both inequalities are equalities, proving the theorem. The isomorphism for Q is the one induced by δ, so no choice of splittings is required.

## Removing a frame without changing the comparison

More generally take a nonzero module U over R as the new projective radical, and set A=[[k,U],[0,R]]. Extend V by zero, writing jV=(0,V). For every n≥0 one has, under the usual induction isomorphism for self-Ext,

    Cⁿ(jV)=χ_V(ker χ_Uⁿ)                     for n>0,
    C⁰(jV)=χ_V({z∈Z(R): χ_U(z) is scalar}).

Indeed in positive degrees the image of restriction HHⁿ(A)→HHⁿ(R) is the kernel of χ_Uⁿ by the one-point triangle. In degree zero take the difference with the new scalar. Evaluating a bimodule map on jV and restricting to the old vertices is evaluation of its restriction on V. This follows directly from jV=V⊗_R eA, since eA is projective as a right A-module and free as a left R-module.

All three Hom complexes of the old modules are unchanged, with composition and both comparisons. Inducing projective resolutions identifies maps in each pair of degrees since j is fully faithful, and commutes with taking sums, products and quotients. The new height is

    h_A(jV)=max(h_R(V), sup Ext*_R(V,U)),

by applying Hom from jV to the two rows. Thus taking U=V destroys all positive characteristic values of V. For an ordinary d-sphere its height changes to max(h,d) and it is still an ordinary sphere. An algebraic sphere remains algebraic.

For example start with the dual numbers and an infinite-order scalar twist as in the [circle test](2026-12-13-231849-the-exact-syzygy-and-the-two-circle-tests-in-the-path-space-construction.md). Adjoin the circle itself as radical at a new source and keep the circle on the old vertices. This gives an unframed algebraic circle of height exactly one. The join of two copies has the same ordinary and singular cohomology and height as with the original two circles, but no class of HH³ on this join evaluates to its degree-three class. With just one circle modified the lift still exists. This illustrates the difference between losing the framing on one side and losing it on both. No assertion is made about other algebras realizing the same module data or the other kind of punctured join in claim 69.

## Canonical implications

The sufficiency result for standard joins admits an exact converse and a degreewise formula for every pair of nonzero modules. The example separates the framing hypothesis from the ordinary and singular Hom calculations.
