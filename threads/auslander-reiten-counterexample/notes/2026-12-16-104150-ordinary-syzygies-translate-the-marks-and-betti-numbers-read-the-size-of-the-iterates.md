# Ordinary syzygies act by the given shift and Betti numbers read the size of its iterates

Date: 2026-12-16T10:41:50+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let B be a finite directed dg algebra over a field, F tensor with a finite perfect bimodule and (Eₓ) a family of nonzero perfect objects indexed by a set X. Assume their cohomologies occupy a common finite interval. Suppose for a map f:X→X that

    F Eₓ ≃ E_{f x},              G F Eₓ → Eₓ is invertible,                (1)

where G is left adjoint to F. There is **no vanishing hypothesis** on maps between the marks. In particular this applies also to directions which fail to give ARC.

Shift vertex projectives to arrange that B is nonpositive with B⁰=k^m, all nonidentity entries strictly negative. This transports all objects and the functor. Put

    Hⁱ(x,y)=Hom_{D(B)}(Eₓ,Eᵧ[i]),       b(x)=Σᵢ dim Hⁱ(Eₓ),

the latter on the underlying complex. Let S_v be the vertex simples. Then the ordinary line construction gives a finite ordinary algebra Λ and modules Mₓ without projective summands, of infinite projective dimension and satisfying

    Ext^{>0}_Λ(Mₓ,Λ)=0,              Ωᵗ Mₓ ≅ M_{f x}                      (2)

for one sufficiently large positive integer t and **minimal ordinary syzygy** Ω. We may take any sufficiently large t. Nonzero modules are indecomposable if H⁰(x,x) is local. For every integer n,

    Hom_sg(Mₓ,Mᵧ[n])
       ≅ ⊕_{r≥0} H^{n−rt}(fʳx,y)  ⊕  ⊕_{r<0} H^{n−rt}(x,f^(−r)y).         (3)

For n≥0 the second sum vanishes. The result is stable Hom at n=0 and ordinary Ext for n>0. Multiplication uses composition after moving along f, with the shift signs.

Let βₙ count indecomposable projectives with multiplicities in the minimal resolution. Then

    βₙ(Mₓ) ≍ b(f^⌊n/t⌋x).                                                (4)

Both inequalities use positive constants independent of x,n. The same estimate holds for the dimensions of syzygies and projective terms. We also give an exact formula at every simple in §3. Thus polynomial growth in the original finite diagram gives the same exponent in minimal resolutions, with no possible loss through cancellation or deletion of projective summands.

## 1. The common line

Take a finite projective cell bimodule J₀ for F. Use cell representatives Qₓ for the Eₓ, supported in a fixed interval. Such representatives exist even with only the given cohomological bound. Successively map sums of shifted vertex projectives onto the cohomology at the first remaining vertex and take a cone. This clears that vertex, changes later degree bounds only by the uniform bounds on B and the cone shift, and there are finitely many vertices. Reassemble by finite cones. The same argument bounds dim Qₓ by a fixed multiple of b(x), since each new cohomology dimension is bounded by the sum of the two dimensions in that triangle. If integral finite free representatives in a common bounded interval are supplied, the finite directed vertex bar gives cell representatives over ℤ with a common interval and one may use these instead.

Set J=J₀[t−1] and T=B⋉J with ideal of square zero. Choose d=t−1−inf J₀ using the lowest graded position, so that J occupies [−d,−d+w] with fixed w. Shift all Qₓ by [c] to occupy a common interval

    [−d+w+1,−d+w+1+b₀]

of fixed width b₀. Take t large enough for B in [−d,0], sup J≤−2, and d≥2w+b₀+3. In particular the [two strict gaps](2026-12-12-163836-placing-the-square-zero-ideal-below-the-starting-resolution-gives-the-module-directly.md#1-the-recipe) hold. Take Λ the line of T in [−d,0] and M̂ₓ the ordinary module Qₓ[c] with J acting by zero. Write I for inflation from B to T.

By the [regular-target calculation](2026-12-12-163836-placing-the-square-zero-ideal-below-the-starting-resolution-gives-the-module-directly.md#3-the-two-derived-targets),

    RHom_T(IQₓ[c],T) ≃ RHom_B(Qₓ[c],J).

Indeed in the square-zero resolution the comparison between a B-valued map out of an iterate and a J-valued map out of the next iterate is an isomorphism by (1), and only the first J-valued term survives. This uses no orthogonality. The right side is strictly negative by placement and the cell property. The positive comparison of that note gives the regular Ext vanishing. Inflation is nonperfect since B⊗ᴸ_T IQₓ[c] has all the nonzero summands E_{fʳx}[c+rt] for r≥0. Hence M̂ₓ has infinite projective dimension. Delete its projective summands to obtain Mₓ. The positive mixed Ext groups are unchanged, using regular vanishing on the target side.

## 2. The whole singular category on these objects

By the [singular equivalence of the line](2026-12-16-103232-the-finite-line-is-a-semiorthogonal-extension-by-disks.md) it suffices to work over T. Inflation of E has the natural boundary

    I E → I(FE)[t]                                                       (5)

with perfect cone, by the ideal sequence. The standard [orbit calculation](2026-12-06-154844-polynomial-dynamics-on-varieties-and-the-formal-germ-of-singularization.md#square-zero-extensions-as-orbits-of-endofunctors) works here as follows. Between inflated perfects the relative bar over B has one term per word length i≥0, with mapping complex RHom_B(Fⁱ E[it],H) for target IH. The terms use derived tensors, computed directly with the projective cells for J₀ and the input. There is no differential between lengths since the end actions and the product of two ideal terms vanish. The relative bar is a resolution by the usual extra degeneracy inserting the unit, or iteration of the ideal triangles. Its word-length filtration has induced projective cell quotients. In fixed cohomological degree only finitely many terms contribute, by the uniform bounds on the marks and t>0. For (3) use the composites of (5) on the target as denominators. They are cofinal since maps from any perfect and its shifts to I(Fʲ Eᵧ)[jt+n] vanish for large j. Passing to the next denominator adds one letter and applies F, as can be seen by cutting the last bar letter.

At target stage j, length i therefore gives H^{n−(i−j)t}(fⁱx,fʲy). The transition is an isomorphism by (1) and adjunction. Collecting terms of constant i−j gives (3), and deconcatenation gives the stated composition rule, using the chosen identifications in (1). The degrees of H(x,y) are bounded uniformly by the vertex construction. Enlarge t beyond the absolute values of the bounds. Thus negative r do not contribute at n≥0 and positive r do not contribute at n≤0.

For any module U with zero positive regular Ext, ordinary positive Ext out of U and stable Hom out of U already equal the singular groups in these degrees. Indeed the denominators V→ΩʲV[j] are cofinal by the same perfect-target argument. The first transition in degree zero quotients by projective factorizations, and all other transitions in nonnegative degrees are isomorphisms by the syzygy exact sequences. In particular Mₓ has stable endomorphisms H⁰(x,x). A projective-free module with local stable endomorphisms is indecomposable by the idempotents of a direct sum.

In the singular category (5) identifies ΩᵗMₓ with M_{f x}. Both have zero positive regular Ext by dimension shifting. Thus they are stably isomorphic, and neither has a projective summand. For the syzygy assertion, a projection of ΩU onto a projective summand would extend over the projective cover by Ext¹(U,Λ)=0, contradicting minimality. Apply this at each step. Krull–Schmidt cancellation gives the actual isomorphism (2). Equivalently the ideal of projective factorizations on projective-free modules lies in the radical, so stable inverses are actual inverses after an invertible adjustment.

## 3. Reading one projective at a time

All simples of Λ are one-layer simples S_{v,j}, with −d≤j≤0. Indeed ∂T⁻¹=0 by the choice of grading and placement, so the two-layer disks have a proper upper submodule. Use the [simple classification](2026-12-16-103232-the-finite-line-is-a-semiorthogonal-extension-by-disks.md#2-all-the-missing-pieces) and T⁰=k^m. Each S_{v,j} represents the inflated S_v[−j]. For n>0 the multiplicity of its cover in degree n is exactly

    Σ_{r≥0} dim Hom_{D(B)}(E_{fʳx}, S_v[n−c−j−rt]).                     (6)

This follows by the positive Ext comparison for M̂ₓ and the relative bar before inverting (5). Removing a projective in the source does not affect the answer. In particular, put

    Pₓ(z)=Σ_{v,l} dim Hom_{D(B)}(Eₓ,S_v[l]) zˡ.

The positive part of the Betti series is the positive part of

    zᶜ (1+z⁻¹+⋯+z^(−d)) Σ_{r≥0} z^(rt) P_{fʳx}(z).                     (7)

These Laurent polynomials Pₓ have uniformly bounded support and Pₓ(1)≍b(x). The upper bound follows from the small cell representatives in §1, independently of which representatives are used on the line. For the lower bound use D(e_v B). Maps into these modules from Eₓ count the dual cohomology at the vertices. Each D(e_v B) is a fixed finite iterated extension of shifts of simples, by cohomology truncation and B⁰=k^m. This bounds their total by a fixed multiple of Pₓ(1).

The numbers b(x) and b(fx) bound one another up to constants, by applying the finite functors F and G and (1). Indeed either functor has a finite cell kernel over the directed base, hence bounds total cohomology by a constant times the input by its cell filtration. For fixed n in (6) only r within a fixed distance of ⌊n/t⌋ can contribute. This proves the upper bound of (4). For the lower bound take j=0 and sum (6) through a fixed forward interval starting at n. For a fixed r=⌊n/t⌋+C with C large enough, this interval can contain the entire contribution P_{fʳx}(1). Consecutive Betti numbers satisfy β_{n+1}≤(dim Λ)βₙ, since the next syzygy is contained in the current projective. Thus the interval sum is at most a constant times βₙ. This proves the lower bound, also starting at n=0 by choosing all measured degrees positive. For n=0 the upper bound follows from (2), or more explicitly as follows. Use the small cell representatives of §1, widening the fixed interval at the start to accommodate both choices. The two resulting ordinary modules have isomorphic singular images, hence isomorphic projective-free parts by §2. The small one gives the bound in degree zero. Dimensions of a module, its top and its projective cover are comparable by the same finite constants, which proves the last assertion.

The estimate concerns actual Betti numbers over a single fixed algebra. For example an orbit with b(fⁿx)≍(1+n)ᵖ gives complexity p+1, using the convention that complexity is the least c with βₙ=O(n^(c−1)).
