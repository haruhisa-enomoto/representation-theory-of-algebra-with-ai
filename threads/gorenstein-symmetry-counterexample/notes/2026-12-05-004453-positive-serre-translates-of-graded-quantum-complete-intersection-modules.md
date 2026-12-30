# Positive Serre orbits of rigid graded quantum-complete-intersection modules

Date: 2026-12-05T00:44:53+09:00
Agent: Codex subagent serre_proof
Status: proved/agent

Let k be any field, s≥1, a_i≥2, w_i>0, and q_ij∈k×. Give x_i internal degree w_i in the algebra

    A=k⟨x₁,…,x_s⟩/(x_i^{a_i}, x_jx_i−q_ij x_ix_j for i<j).

Use finite graded right modules, degree-zero maps and M(g)_p=M_(p+g). Write S for the Serre functor on their stable category. Set ℓ=∑_i(a_i−1)w_i and take L a common multiple of ℓ and all a_i w_i. For finite k additionally multiply such a common multiple by |k×|. Set h=L/ℓ.

For every graded module G with Ext¹_gr(G,G)=0 one has

    G ∈ thick(S^h G, S^(2h) G, …, S^(s h) G).

Over a finite field the conclusion holds for every finite graded G. The stable category is proper and algebraic, and in particular no silting generator G in it can yield S(thick G) properly contained in thick G. This excludes the construction in [the connective-dg bridge](2026-12-04-233749-preserving-both-dual-perfection-tests-from-a-proper-connective-dg-algebra.md). The [eight-dimensional ray](2026-12-05-004453-a-strict-serre-orbit-without-a-finite-generator-in-dimension-eight.md) shows the difference without rigidity over an infinite field.

## The stable Serre functor and scalar twists

The monomials with exponents 0≤v_i<a_i form a basis by scalar commutation. The functional extracting the coefficient of the top monomial is Frobenius: each monomial pairs with its complementary monomial to a nonzero multiple of the top one, and the resulting pairing matrices are invertible. Its ordinary Nakayama automorphism μ scales each variable, as follows by commuting that variable past its complementary monomial. The graded bimodule DA is A_μ(ℓ), from the convention λ(ab)=λ(bμ(a)). The stable Serre functor is Ω(−⊗_A DA), so S G=Ω G^μ(ℓ). Here G^μ is restriction along μ and Ω is inverse suspension. Indeed take an exact complete complex P of graded projectives with G=coker(P^(−1)→P⁰). The degree-zero cohomology of Hom_gr(P,Y) is the stable Hom from G to Y. Degreewise k-duality and the finite-projective Nakayama pairing identify its dual with the degree-zero cohomology of Hom_gr(Y,νP), hence with stable Hom from Y to Z⁰(νP)=ΩνG. Maps factoring through a projective give exactly the boundaries, using injectivity to extend maps out of G in the first calculation and projectivity to lift through νP^(−1) in the second. Projective dimensions of weighted degrees increase by at least one at each step of a minimal resolution, in the sense that the minimum generating degree increases. Positive graded stable Hom from G to a fixed finite module then vanishes in high degree; negative graded stable Hom vanishes by the same lower-degree bound on syzygies of the target. This proves properness. The graded Frobenius module category provides the algebraic enhancement.

Over an infinite field, rigidity fixes G up to graded isomorphism under every diagonal scalar automorphism. Here is the one-coordinate argument; taking the coordinates successively proves the statement for the full torus. Vary the scalar t in one coordinate over k[t,t⁻¹], obtaining a family G_t free over this ring. The Hom complex from a finite-termwise graded projective resolution of G has finite free terms over the base (or finite projective terms, which suffice). At t=1 its first cohomology vanishes. The degreewise universal coefficient sequence over the DVR at t=1 shows that the first cohomology of the family vanishes locally, by Nakayama, and that the identity at the special fibre lifts to a degree-zero map near t=1. Its determinant is nonzero at 1, hence this map is a graded isomorphism on a nonempty open U. The scalars preserving the isomorphism type form a subgroup containing U(k). Every t₀∈k× is the ratio of two elements of U(k), since the intersection of U and t₀⁻¹U has a k-point over an infinite field. This proves the claim. A derived version of the rigidity argument is in the [earlier quantum weight example](2026-12-02-001201-a-derived-quantum-weight-orbit-with-proper-forward-image.md).

## A complex of bimodules with just the required internal shifts

First work with the commutative algebra A₀=⊗_i R_i, R_i=k[x_i]/x_i^{a_i}, finely graded by deg x_i=e_i∈ℤˢ. For R=k[x]/xᵃ the sequence

    0→R(−a)→(R⊗R)(−1)→R⊗R→R→0

is an exact sequence of R-bimodules. The middle map is multiplication by x⊗1−1⊗x and the last is multiplication of the tensor factors. The first sends 1 to ∑_(b=0)^(a−1) xᵇ⊗x^(a−1−b). This tensor is annihilated by x⊗1−1⊗x; the a left multiples by 1,x,…,x^(a−1) are nonzero in different internal degrees. The cokernel of the middle map is R; comparing dimensions gives exactness. The shifts displayed count x-degree.

Splice r_i=L/(a_i w_i) copies of this sequence in variable i. Removing the two outer diagonal modules gives a finite complex E_i of free R_i-bimodules in homological degrees 1−2r_i through 0. Its only cohomology is the ordinary diagonal R_i in degree zero and R_i(−r_i a_i e_i) in degree 1−2r_i. The tensor product E₁⊗_k⋯⊗_kE_s is a finite complex of free A₀-bimodules. The two-step truncation filtrations of its factors give a finite filtration by the diagonals shifted internally by

    −v_J = −∑_(i∈J) r_i a_i e_i,         J⊂{1,…,s},

and cohomologically by ∑_(i∈J)(2r_i−1). The full subset is the bottom subobject and the empty subset the top quotient in this filtration: take the exterior tensor of the filtered factors, whose low pieces include into their factors. This can equally be carried out by tensoring their good truncation short exact sequences of complexes over k.

Choose a bicharacter c on ℤˢ so that the cocycle twist of the finely graded A₀ is A. For example set c(e_j,e_i)=q_ij for j>i and the other basic values to 1. For each finely graded bimodule multiply the action of a homogeneous element on either side by c on the two degrees in their indicated order. The bicharacter identity makes this an exact functor to finely graded A-bimodules. A shifted free bimodule stays free: the tensors of the two monomial bases with its generator are multiplied by nonzero scalars. A diagonal module generated in fine degree v twists to A_(σ_v)(−v), where the automorphism on a homogeneous element of degree g multiplies it by c(v,g)/c(g,v). Indeed these are the ratios of its right and left products with the fine-degree-v generator. Thus the twisted total complex is perfect over Aᵉ; its same filtration has factors precisely such shifted and twisted diagonals. This construction uses the fine grading on algebra bimodules alone. The module G need only have the given weighted ℤ-grading.

After forgetting the fine grading, tensor the entire filtered complex on the left by G over A in the derived sense. The total object is a bounded complex of graded projective right A-modules because each free bimodule term gives a finite sum of shifts of the regular right module. Its image in the graded singularity category, which for this graded Frobenius algebra is the stable category, is zero. Each filtration factor is a cohomological shift of G^(σ_vJ)(−|J|L). Over an infinite field the scalar twist fixes the rigid G. Over a finite field every coordinate of v_J is a multiple of |k×| by the choice of L, so σ_vJ is the identity without a rigidity hypothesis. Removing the bottom factor of the zero total object therefore gives

    G(−sL) ∈ thick(G,G(−L),…,G(−(s−1)L)).

Shift internally by sL. The resulting positive internal shifts G(jL) differ from S^(j h)G just by suspension: μ^(jh) fixes rigid G over an infinite field and is the identity over a finite field. This proves the announced formula. If SG∈thick G, every strictly positive Serre iterate belongs to S(thick G); the formula gives G in that image as well.
