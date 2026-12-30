# An irrational leading coefficient for the Betti numbers of an ARC witness over every field

Date: 2026-12-16T14:25:27+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let k be any field and let d>1 be a squarefree integer. There is a finite-dimensional **symmetric** k-algebra and an indecomposable nonprojective module M with

    Ext^{>0}(M,M)=0,         β_N(M) = λ N⁵ + O(N⁴),         ℚ(λ)=ℚ(√d).

Here β_N counts indecomposable projectives with multiplicities in the minimal resolution. In particular its ordinary Betti series has the unit circle as a natural boundary. We can also take a nonsymmetric realization with singular self-maps k in degrees 0 and −1 only and with zero positive regular Ext. There are versions of growth exponent 2+3r for which the leading coefficient has degree 2ʳ over ℚ.

We use the idea of the irrational volume examples of Cutkosky, specifically the two line bundles on a product of elliptic curves as in [Ein–Lazarsfeld–Mustaţă–Nakamaye–Popa](https://arxiv.org/abs/math/0505054v1), local TeX `references/items/arxiv/math-0505054v1/source/Asympt.Invars.eprint.tex` lines 529–599. To make this work here we need a directed presentation and an exceptional line at every step. The key trick is that the required classes all come from one **rational surface**. We descend along a diagonal cyclic action and compute the leading coefficients by a generic-rank comparison. This also avoids any condition on the Picard number or characteristic.

## 1. A rational image of a product of elliptic curves

Set m=3 if char k≠3, and m=4 if char k=3. Use the elliptic curves with origin O at infinity and degree-m functions ρ

    m=3          y²+y=x³,       ρ=y,
    m=4          y²=x³−x,       ρ=x².

These are smooth also in the stated small characteristics. The pole divisor of ρ is mO and its generic fibres are the orbits of μ_m, acting by (x,y)↦(ζx,y) in the first case and (x,y)↦(ζ²x,ζy) in the second. The action fixes the origin and respects the group law. Consider the surface W which is the reduced image in (ℙ¹)³ of

    E×E → (ℙ¹)³,           (P,Q) ↦ (ρ(P),ρ(Q),ρ(P+Q)).

This map to W is finite of degree m. Finiteness follows already from the first two coordinates. Over an algebraic closure the generic ambiguity in those two coordinates is a pair of deck transformations σ,τ. If σP+τQ=υ(P+Q) generically then σ=τ=υ, by varying each point separately. The first two coordinates are generically separable, so counting the diagonal orbit gives the asserted degree.

The surface W is rational over the prime field. The functions t=x₁/x₂ and w=y₁/y₂ are invariant under the diagonal action. They generate its invariant field. Indeed for m=3,

    y₂=(t³−w)/(w²−t³),       y₁=w y₂,         x₁=t x₂,

leaving at most the three choices for x₂. For m=4,

    x₂²=(w²−t)/(w²−t³),      x₁=t x₂,         y₁=w y₂,

leaving at most the four choices for x₂,y₂. This proves the assertion by the same degree count. The computation can be done over the prime field with μ_m as group scheme, or descended from the algebraic closure since W is geometrically integral and both ratios are defined over the prime field.

Choose a smooth projective surface Z obtained by blowing up ℙ¹×ℙ¹ at closed points, with a birational morphism Z→W. Indeed resolve the three rational pencils given by the displayed parametrization, over the prime field before scalar extension. For a pencil after removing all fixed divisors the intersection number of its two generators is nonnegative. Blowing up a base point and removing the common exceptional multiplicity drops the number by its square times the point degree. Repeating terminates, and a resolved pencil stays resolved under further blowups. The resulting map factors through W by density. All centres split into separable closed points after base change, since we started over a perfect field.

## 2. A line on a rational threefold

Write H₁,H₂,H₃ for the three coordinate line bundles on W, additively and also for their pullbacks. Choose any integer h>√d and put

    A=H₁+d H₂,                B=A+h(H₃−H₁−H₂).

Form Y=ℙ_W(A⊕B), X=ℙ_Z(A⊕B) and X′=ℙ_{E×E}(A⊕B), using the convention that O(n) has pushforward Symⁿ for n≥0. Denote the tautological line on all three by L. There are induced maps

    X → Y ← X′

which are birational and finite of degree m respectively. We first compute on X′.

Let A₁,A₂,A₃ on E×E be O_E(O) pulled back by the two projections and addition. For a symmetric integral matrix M with diagonal entries a,c and off-diagonal entry b use

    D(M) = a A₁ + c A₂ + b(A₃−A₁−A₂).

Then χ(D(M))=ac−b². In fact the three elliptic divisors have self-intersection zero and pairwise intersection one. Adding any one changes χ by the degree on it, by the divisor sequence and genus one. This gives the formula starting at χ(O)=0, also for negative coefficients. Under restriction to the elliptic parameter P↦(uP,vP) the degree is a u²+2buv+c v². Also D((u,v)ᵗ(u,v)) is the pullback of O_E(O) under (P,Q)↦uP+vQ. For example the identity of line bundles for the last assertion follows by the parallelogram identity. The divisors of equality and equality up to inverse sum to the pullback of the diagonal under the two degree-two x-coordinate maps, giving A₊+A₋=2A₁+2A₂ for addition and subtraction. Pulling this back under pairs of group maps gives the second-difference recursion in u and v, with the stated initial values at 0 and 1. This works in characteristic two as well, where x is generically separable on our curve.

For a positive definite M the line D(M) is ample. Write a positive multiple of M as a sum of positive integral multiples of two independent rank-one matrices of the preceding form, by rational diagonalization. The resulting line is pulled back from an ample exterior product by a finite isogeny. Its higher cohomology vanishes, as does that of D(M) itself. Indeed pull back D(M) by multiplication by a large integer l prime to the characteristic. The result is l²D(M) by the above formula and has no higher cohomology by Serre vanishing. The trace splits pullback on cohomology. When det M<0, neither sign has sections, since a negative direction for each sign can be taken integral and translates of the corresponding elliptic image cover the surface. Thus only H¹ can survive by duality and the trivial canonical line. We have used just the sign of the form, even for supersingular E.

For n>0 the summands of Symⁿ(A⊕B) on E×E are D(M_{n,i}) for

    M_{n,i}=m ( n    h i )          0≤i≤n.
              ( h i  d n )

Their determinants are m²(d n²−h² i²), all nonzero. Hence the leading coefficients for h⁰(X′,Lⁿ), h¹(X′,Lⁿ) are m² times, respectively,

    I₀ = ∫₀¹ max(d−h²u²,0) du = 2d√d/(3h),
    I₁ = ∫₀¹ max(h²u²−d,0) du = I₀−d+h²/3,

multiplying n³, with error O(n²) by the Riemann sums. Other cohomology vanishes.

## 3. Generic ranks suffice

We give the elementary comparison used in passing to X. For a fixed coherent sheaf F on a projective scheme and any fixed line L we have hⁱ(F⊗Lⁿ)=O(n^s) for all i, where s is the support dimension. After extending to an infinite field write L as the difference of two very ample classes and choose sections regular on F. To compare nL with zero take n steps in the first class and then n negative steps in the second. At each step the change is bounded by the total cohomology on one fixed section of smaller support dimension. Inductively the bound there is O((n+1)^{s−1}) uniformly for the pairs of powers involved. More explicitly prove the same assertion for twists by any pair of the two very ample classes with both exponents bounded in absolute value by n. Use the same sections on a fixed sheaf at each step, repeating the argument on the two fixed quotient sheaves. In dimension zero the assertion is immediate. Base change of dimensions gives the claim over k.

Consequently on an integral projective threefold, for a coherent F of generic rank e,

    hⁱ(F⊗Lⁿ)=e hⁱ(Lⁿ)+O(n²).

Use a generically invertible map into F from e copies of a fixed sufficiently negative ample twist, with kernel and cokernel supported in dimension at most two. Compare the twist itself with the structure sheaf in the same way. This also treats a derived direct image with higher cohomology sheaves of smaller support, by the spectral sequence. Apply to the two maps to Y and the structure sheaves of X,X′. We obtain

    hⁱ(X,Lⁿ) = m I_i n³ + O(n²)     (i=0,1),           O(n²) otherwise.       (1)

The same conclusion holds with any fixed line twist on X. A fixed perfect complex supported on a proper closed subset contributes only O(n²) in each degree. In particular the irrational volume calculation now takes place on a smooth rational threefold with a full directed collection.

## 4. The leading coefficient of the resolution

Use [the projective bundle and blowup formulas of Khan](https://arxiv.org/abs/1810.12858v3), local `references/items/arxiv/1810.12858v3/source/docs/intro.tex` lines 63–90, in the same way as [for a rational surface](2026-12-16-140408-elliptic-divisibility-sequences-in-the-self-extensions-of-one-finite-module.md#5-finiteness-and-transfer-to-an-ordinary-algebra). On X they give a full directed collection with **eight line bundles** and the remaining terms supported on proper closed subsets. Indeed start with four on ℙ¹×ℙ¹, add one exceptional sheaf for each closed point, and take two copies after the projective bundle. The closed-point terms have endomorphism fields finite separable over k. Strict generators with these actions are available by using the pushforward from the corresponding exceptional divisor and then derived pullbacks, with the scalar action retained. The finite model construction at the cited link works over the semisimple coefficient pairs by projective replacement. In particular the vertex evaluations of a line Lⁿ are the maps from these generators into it.

Use the [measurement formula](2026-12-16-142407-cohomology-of-a-geometric-orbit-in-an-arc-resolution.md#1-the-measurement) with the one-square marks tensored with the lines Lⁿ, moving by twist by L on X. The line is exceptional since pullback of O through the blowups and bundle preserves its derived sections. All cohomological amplitudes are bounded independently of n by the fixed perfect generators and dimension of X. The square has size 9(n+1)² with vertex dimensions polynomial in each degree. On X each of the eight line vertices contributes (1) and all the other vertices are lower order. In the notation of that formula

    b_n = 72m (I₀+I₁) n⁵ + O(n⁴),
    λ   = (144m/t⁵) (4d√d/(3h) − d + h²/3).                              (2)

All claims now follow for the ordinary and symmetric algebras. To see nonrationality, multiply the series by (1−z)⁶ and take z→1 from below. The limit is 5!λ. A rational series with rational coefficients would give a rational limit. Even rationality over ℂ here would imply rationality over ℚ, by the finite-dimensional rational linear system for a recurrence. The radius is one, so the [Pólya–Carlson theorem as stated in Bell–Miles–Ward](https://arxiv.org/abs/1307.2369v1), local `references/items/arxiv/1307.2369v1/source/arxiv-source.tex` lines 112–115, proves the natural-boundary assertion. In particular the series satisfies no nontrivial linear differential equation over ℂ(z), since such an equation admits continuation away from finitely many points.

Finally tensor the same one-square marks with r separate such geometric orbits for distinct prime d_i, choosing h_i²>3d_i. On the geometric tensor product the directed presentations can use field factors of the new semisimple vertex rings. The top term comes only from the original eight line vertices in each factor, all split. The leading coefficient becomes

    (18/t^{2+3r}) ∏ᵢ 8m (4d_i√d_i/(3h_i) − d_i + h_i²/3).

Every nontrivial conjugation strictly decreases its absolute value by the choice of h_i. Hence its degree over ℚ is 2ʳ. The integral examples of the original ARC construction supply the same square in all characteristics. This geometric use of it is fieldwise, with the indicated change of elliptic curve in characteristic three.
