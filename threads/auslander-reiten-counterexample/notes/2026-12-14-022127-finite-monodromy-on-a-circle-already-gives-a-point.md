# A finite return on a circle already gives a point, with two obstructions

Date: 2026-12-14T02:21:27+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent, no independent or owner check. No computation.

This gives a partial negative answer to [ARC-Q01(1)](../QUESTIONS.md#arc-q01). It concerns the two- and three-block mapping tori of automorphisms in claim 74. It is not a nonexistence theorem for arbitrary circles over finite fields. We prove two independent obstructions. The first rules out these circles over a finite field whenever the starting algebra admits a nonnegative grading with degree-zero part of finite global dimension. Neither the module nor the automorphism needs to respect the grading. The second, over 𝔽₂, rules them out starting from **any symmetric algebra**, even without a grading on the algebra. The intermediate skew group algebra gives a point over the ground field up to a finite separable endomorphism algebra. If needed, tensor descent gives an actual scalar point over the original field.

## The invariant calculation

Use finite-dimensional algebras, finite right modules over a field k. Suppose a semilinear bijection φ of the nonzero right A-module M covers an automorphism σ of A, so that φ(xa)=φ(x)σ(a). Let both have finite order, with a common exponent n. In particular this applies to all such pairs over any algebraic extension of a finite field, by descending the matrices of the pair to a finite field. Write n=hm with m invertible in k and h a power of the characteristic p, using h=1 in characteristic zero.

Write E,I,S for ordinary, finite-support and singular self-maps of M, as in the [three-complex calculation](2026-12-13-234629-a-multiplicative-mayer-vietoris-calculation-for-all-three-hom-complexes.md). The return θ acts by φ⁻¹ f φ on ordinary maps and by the same rule with compatible lifts on resolutions. Assume that M has bounded regular dual. The ordinary circle test is

    (End_A M)^θ=k,               (Ext^i_A(M,M))^θ=0  (i>0).              (1)

The algebraic circle test adds

    (H^i I)^θ=0   (every integer i).                                      (2)

Indeed the [Wang sequence](2026-12-10-072451-the-mapping-torus-takes-the-fibre-of-the-return-map-on-the-whole-comparison-triangle.md) is a fibre sequence for 1−θ and all three cohomologies are degreewise finite. Under (1) the coinvariants of degree-zero maps supply exactly the required line in degree one. Bounded regular dual of the starting module also follows from bounded regular dual of its torus module, by the [height calculation](2026-12-13-234629-why-one-cycle-is-special-in-a-gluing-by-twists.md).

Let B be the skew group algebra on A and a letter t with

    t^m=1,       a t=t σ^h(a),

and regard M as a B-module by x t=φ^h(x). No faithful action is required. For any of the three Hom complexes F the calculation is

    H^i F_B(M) = (H^i F_A(M))^{θ^h}.                                      (3)

To see this, take finite terms of a B-projective resolution and restrict them to A. These give projectives since B is free over A. Multiplication by t gives a semilinear lift. For instance an A-linear cochain is B-linear precisely when fixed by conjugation by this lift. This works on both the product and the direct sum, hence on the quotient by exactness of taking cyclic invariants (average the m powers). It also works on cohomology. The return of this lift is θ^h by functoriality of comparison maps. On a bar resolution over A we can take φ on the module and σ on the letters. In particular θ^n=1. For the regular dual there is an identification of vector spaces

    Ext^j_B(M,B) ≅ Ext^j_A(M,A).

A B-linear map into B gives its coefficient at t⁰. This has inverse sending an A-linear map f to x↦∑_{i=0}^{m−1} f(x t^{-i}) t^i. Right A-linearity follows from a t^{-i}=t^{-i} σ^{-hi}(a) and t-linearity by reindexing. Apply to each term of the B-resolution.

The point of removing the p-part is that ker(1−θ^h)=ker((1−θ)^h). A space with no fixed vectors has no such generalized fixed vectors. Under (1), M is therefore self-orthogonal over B. Under (2) it also has empty interior over B. With both tests its singular cohomology over B is D=End_B(M)≠0 in degree zero alone. A syzygy starting at max(0,sup RHom_B(M,B)) violates ARC, by regular dimension shifting and the finite-support sequence. Thus the finite cyclic construction already contains an ARC counterexample, without the three-sphere contraction. Its algebra B has dimension m dim A. This depends on the order, so it is not a uniform small-dimension estimate.

**Even the ordinary circle test can suffice.** Suppose only (1), M nonprojective and Ext_A^{>0}(M,A)=0. Then M itself violates ARC over B: the regular dual computation and (3) give the two vanishings. Restriction to A preserves projectives. This includes the height assumption on a vertex in the elementary two-circle route, even without testing the degree-one tensor on its torus. More generally, for M of infinite projective dimension over A and bounded regular dual, a sufficiently high syzygy over B violates ARC exactly when (H^i S_A(M))^θ=0 for i>0. This follows from (3) and the syzygy test, since restriction preserves finite projective dimension. Under (1) this singular test amounts precisely to no fixed vectors on H^i I for i≥2 by the long exact sequence.

An additional obstruction, requiring only (1), is

    (Ext_A^{>0}(M,M))^m=0.                                                  (4)

Over an algebraic closure diagonalize θ^h. Each positive factor decomposes into eigenvectors with m-th roots of unity as eigenvalues. In any product of m such eigenvectors the m+1 initial products of eigenvalues (starting at 1) repeat. The intervening nonempty product is invariant and has positive degree, so is zero. This argument does not assume finite generation of Ext.

## The degree-zero algebra and descent

The restriction of θ to D is an algebra automorphism u of order dividing h with fixed algebra k. After extension to an algebraic closure the fixed space is still the scalar line. Every nonzero u-stable subspace has a nonzero fixed vector, by (1−u)^h=0. The radical is stable and contains no nonzero scalar, so D becomes semisimple. Its matrix factors are permuted transitively. The fixed subalgebra identifies with the fixed algebra of the first return to one matrix factor. That return is inner: twisting the unique simple column module gives an isomorphic simple and hence a change of basis. Its centralizer can be just the scalars only on a 1 by 1 factor, since it contains the conjugating matrix, and a scalar matrix centralizes everything. Therefore D becomes a product of copies of the algebraically closed field, permuted in one cycle. Its dimension divides h. This proves that D is a finite étale commutative algebra. In particular for m=n, or if M is already a scalar brick over A, D=k. Even the unipotent case with D larger can occur, as in the example below.

When (1) and (2) hold, over a finite Galois extension K/k splitting D take the image N of one primitive idempotent on M_K. It is an algebraic point over B_K, i.e. bounded regular dual, empty interior, scalar ordinary self-maps in degree zero only. Indeed every positive ordinary group and every interior group on N is a summand of zero. Base change for the ordinary Ext uses the finite module target and finite terms. For I use the tensor of a resolution and its regular dual or the sum of diagonals. Neither argument needs extension of scalars to commute with arbitrary products.

For clarity the scalar point descends after changing the algebra once more. Take the external tensor product of all conjugates of the pair (B_K,N) over K, one conjugate per element of Gal(K/k). The Galois group acts semilinearly by permutation with its action on coefficients. Descend this algebra and module together by ordinary Galois descent for vector spaces. Explicitly for a space V with such an action, K⊗_k V^G → V is injective by normalizing a shortest K-linear relation among k-independent fixed vectors and subtracting every translate. For surjectivity, a K-linear functional killing the span of fixed vectors kills ∑_g g(a v) for all a∈K and v∈V. Independence of the distinct field automorphisms implies it kills v. The independence follows by taking a shortest relation, evaluating on ab and subtracting one conjugate of b times the relation on a. Multiplication and the module action descend by equivariance. The tensor pair over K has the point properties by ordinary Künneth, with the interior identified by tensoring the individual resolutions and duals. The latter interchange is legitimate since all indices in the tensor totalization use direct sums and the separate resolutions are bounded above with finite terms. Faithful flatness now gives the same properties over k. This argument uses no division by the degree of K/k.

For an example where it is wrong to average n powers, start with any scalar algebraic point over k of characteristic p and extend it to the algebra of p copies (one copy at each coordinate of the regular product algebra). Give the module the cyclic permutation of its p components, covering permutation of the algebra. Then (1) and (2) hold. Here m=1, D=k^p and the invariant line is diagonal. The sum of all n=p powers takes the identity to zero.

## No finite return on a module with increasing resolution weights

Suppose M admits an integer grading for some grading of A, and a bounded-above graded finite-projective resolution with least weights tending to +∞ in the left tail. Neither σ nor φ has to preserve it. **Then (1) and (2) cannot hold simultaneously.**

Here is a proof which also works if only θ on the cohomologies in (1) and (2) has uniformly finite order, since D may be defined as (End_A M)^{θ^h}. The [trace identity](2026-12-14-014859-a-lefschetz-identity-for-all-additive-returns-on-graded-resolutions.md) holds for sums of operators f↦b Φ(f) a. It implies that if such a sum induces zero on all interior cohomology and on ordinary cohomology outside degree zero, it has trace zero on End_A M. Indeed each weight-diagonal trace on I vanishes. The two expansions of one rational function then force the same for E in each weight. Only one cohomological degree remains, and there are finitely many weights there.

Now π=(1/m)∑_{i=0}^{m−1} θ^{hi} projects onto the generalized unit eigenspace. It induces zero on I and on positive ordinary Ext. Pick d∈D such that multiplication by d on D has nonzero trace. This exists since the trace functional after scalar extension on a split product is the sum of coordinates. Take the operator dπ, with multiplication on the left. It is a sum of the permitted form, by taking powers of the twisting functor and lifting d to a chain map. Its trace on End_A M equals the nonzero trace on D. This is the contradiction. Using π alone would not work when p divides dim D.

## No finite return even on ungraded modules of a nonnegatively graded algebra

Suppose that over an algebraic closure A admits a nonnegative grading with degree-zero algebra of finite global dimension. **There is no algebraic circle from an automorphism and semilinear map of finite order**, even when neither preserves the grading and M is initially ungraded. This includes all such circles over finite fields starting with a nonnegative grading with finite global dimension in degree zero. Over a perfect field finite global dimension of a finite-dimensional algebra is preserved by algebraic closure: its semisimple quotient is separable, and a finite resolution of that quotient base changes to a resolution of the new semisimple quotient containing all simples.

Work over an algebraic closure. Tests (1) and (2) survive by base change, using bar representatives. We explain why B has a suitable grading and hence cannot contain the module just obtained.

* If σ^h already preserves the grading, give t weight zero. Otherwise use the following standard algebraic group fact only for this step: in a connected linear algebraic group over an algebraically closed field, a semisimple automorphism stabilizes a maximal torus. See Steinberg, Endomorphisms of linear algebraic groups, Theorem 7.5, as stated in [McNinch–Sommers](https://arxiv.org/abs/math/0204275v2), §7, proposition labeled prop:Steinberg-ss (local arXiv source lines 542–555). We apply it to the identity component of the reduced linear algebraic group of automorphisms of A. Conjugation by σ^h is semisimple since this element has order invertible in k. By conjugacy of maximal tori, after conjugating the initial grading its scaling cocharacter lies in a maximal torus normalized by σ^h. All m conjugates of this scaling now commute. Add their degrees on simultaneous weight spaces. The resulting nonnegative grading is σ^h-invariant and its zero part is the common zero part of all the gradings.
* Taking a zero part of a nonnegatively graded algebra R of finite global dimension preserves finite global dimension. For R₀-modules X,Y, inflation through R→R₀ followed by restriction to R₀ is the identity, so Ext_{R₀} embeds in Ext_R in all degrees by Yoneda. Apply this successively to the common zero part, starting with the initial zero algebra. Thus the new grading has finite global dimension at zero. Give t weight zero. The zero part B₀ is the skew group algebra of the new A₀ with order m. Any B₀-module is a summand of its restriction induced back: a section of multiplication sends x to (1/m)∑_i x t^{-i}⊗t^i. This is balanced with the A₀-action by the defining relation and respects t by reindexing. Inducing the A₀-resolution proves finite global dimension.
* By rigidity, M admits a grading over B, or one can work after adjoining a Laurent series variable as below. The minimum weights of its minimal projective resolution tend to +∞ since B₀ has finite global dimension, as proved in the trace note. The integer Euler identity in that note gives zero Euler characteristic for the singular endomorphisms whenever they have finite total dimension. Here they are just D in degree zero. Its positive dimension is a contradiction in the integers.

This argument also proves closure of the indicated class of graded algebras over an algebraically closed field under skew group algebras by **arbitrary cyclic groups of invertible order**, even for actions initially incompatible with the grading.

### The rigidity step by formal scaling

For the classical gradability result see Amiot–Oppermann, [The image of the derived category in the cluster category](https://arxiv.org/abs/1010.1129v1), §4, Corollary 4.5 (source lines 435–496). Compare also the characteristic-zero [Euler derivation argument](2026-12-06-164848-graded-interval-unfolding-internal-weight-laws-and-singularity-euler-obstructions.md) and the [earlier use of gradability](2026-12-06-165933-recurrence-flows-and-filtrations-behind-both-kinds-of-arc-witness.md). Here is an elementary proof of the version needed after a scalar extension. This version works directly over any ground field and avoids loss of finite global dimension over an imperfect field.

For a finite-dimensional graded R and finite right R-module Y with Ext¹_R(Y,Y)=0, set q=1+u. On Y[[u]] replace the action of a homogeneous b by q^{deg b} times its old action. Starting with the identity modulo u, construct a change of basis identifying the actions one coefficient at a time. If the two actions agree modulo u^s, the difference at u^s is a map δ(y,b) satisfying

    δ(y,bc)=δ(y,b)c+δ(yb,c).

Equivalently (x,y)b=(xb+δ(y,b),yb) is a self-extension. A section y↦(f(y),y) gives δ(y,b)=f(yb)−f(y)b, so 1+u^s f intertwines the old action and the new one modulo u^{s+1}, with sign chosen in this order. Undo this change on the new action and repeat. The product converges coefficientwise to an invertible series F with F(yb)=q^{deg b} F(y)b.

Pass to K=k((u)). The element q has infinite multiplicative order in every characteristic. In the primary decomposition of F, multiplication by b of degree j carries the primary space for a root λ to that for q^j λ (or zero). This holds already on irreducible polynomials over K: scale the indeterminate and normalize to a monic polynomial. No nonzero translation j can stabilize such a polynomial, since its finite nonzero root set would be invariant under q^j. Choose origins in the ℤ-orbits of these polynomials and use the integer positions as weights. This grades Y_K. If R₀ had finite global dimension it still does over K. Its semisimple quotient remains semisimple because each finite division algebra over k becomes the division algebra of its Laurent series, as seen by inverting the leading coefficient. Again base change the resolution of the semisimple quotient.

In particular, independently of automorphisms, a nonnegatively graded algebra with R₀ of finite global dimension in **any** characteristic cannot carry a module with Ext¹ zero, bounded dual, and finite singular cohomology of nonzero Euler characteristic. No module grading need be given. This excludes algebraic points and algebraic even-dimensional spheres of positive dimension. For algebraic odd spheres of dimension ≥3 every ungraded additive return fixing the identity as in the [trace note](2026-12-14-014859-a-lefschetz-identity-for-all-additive-returns-on-graded-resolutions.md) fixes the top line as well, by applying that proof after extending scalars for the grading (for a general k-linear functor on projectives extend it by the bimodule Φ(R) on the generator and passage to summands).

## The symmetric obstruction in characteristic two over the prime field

Suppose A is symmetric over k and τ:A→k is a symmetrizing functional. There is a unique central unit z with τ(σ^{-1}a)=τ(za). Indeed the nondegenerate pairing gives z, cyclicity makes it central and nondegeneracy of the other pairing makes multiplication by z invertible. In degree zero the finite-support term is M⊗_A Hom_A(M,A) since A is injective. Pair this with End_A M by

    (x⊗f,g) ↦ τ(f(gx)).

This pairing is perfect by Hom_A(M,A)≅DM and tensor–Hom adjunction. The adjoint of θ on the tensor is

    g ↦ R_z φ g φ⁻¹,           R_z(x)=xz,

because θ acts on tensors by x⊗f ↦ φ⁻¹x⊗σ⁻¹ f φ. Restrict this adjoint to the image C of the center of A in End_A M. It acts by c↦z σ(c) there, with z understood in the image. Under (1), C^σ=k. Over an algebraic closure the same is true by exact base change for kernels. Therefore the permutation of primitive idempotents of this commutative artinian algebra is transitive, since their orbit sums are fixed. On the reduced quotient over that closure, the weighted cyclic permutation c↦z σ(c) has characteristic polynomial

    X^s − δ,          δ = product of all s coordinates of z,

where s is the number of primitive idempotents. In the split presentation the product is independent of order. Over 𝔽₂, Frobenius permutes the coordinates, so δ∈𝔽₂^× and δ=1. The restriction of the adjoint, hence the adjoint itself, has eigenvalue 1. This contradicts (2). The argument uses neither a grading nor a split-algebra hypothesis nor an assumption that End_A M=k. More generally δ=1 obstructs the construction over any field. For example σ preserving the chosen symmetrizing functional has z=1.

These restrictions leave room for a different finite-field construction. The skew group assertion uses a genuine finite cyclic action. It does not treat general noninvertible gluing bimodules, nor is the grading obstruction to these mapping tori an obstruction to every algebraic circle on every graded algebra.
