# A single returning coefficient contracts a bounded scalar brick only on a sphere

Date: 2026-12-16T16:27:29+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check.

The sphere hypothesis in the ordinary path construction can be recovered from its success. There is a converse even for coefficients which do not define equivalences, and with no eigenvector condition in Hochschild cohomology. The key is to lift maps of the canonical fibre. If a quantum integer vanishes, a new generator is forced in the algebra of that fibre. We show that then the original self-extensions have to be unbounded.

## 1. Statement

Use finite right modules over a finite-dimensional algebra A over a field k. Fix

    t≥1,        d=t+1,        η∈HHᵈ(A,M),        S=−⊗ᴸ_A M

for a finite bimodule M. Take the ordinary finite stage L→A of [the lifting theorem](2026-12-16-161808-lifting-through-an-ordinary-finite-stage-for-a-hochschild-class.md) with K=M[t−1], or any of the stages there with the same marked bar model and support condition. Write I for inflation, Q=−⊗ᴸ_L A, G=QI. Suppose

    End_A(X)=k,             S(X)≃X,             N=I X.

Use the chosen identification for characteristic values and the action on self-extensions. We allow infinite projective dimension on both sides of M.

**Theorem.** If Ext*_A(X,X) is bounded above, the following are equivalent.

* N is exceptional, meaning Extⁱ_L(N,N)=0 for all i>0.
* Ext*_A(X,X)=k·1⊕k·c with c=η_X nonzero in degree d, and for S(c)=λc one has

      [j]_q = 1+q+⋯+q^{j−1} ≠ 0    for all j≥1,        q=(−1)^t λ.

Thus even an arbitrary bimodule returning this one mark cannot contract a different bounded self-extension algebra in a single such stage. The coefficient λ may be zero. The theorem concerns self-extensions. The regular target of ARC still needs its own argument.

Here are assertions **without** assuming boundedness. If N is exceptional then the first positive self-extension of X is in degree d, a line spanned by η_X. If the quantum integers at the resulting q have no zero, the sphere conclusion still holds. Otherwise let h be the first zero. The next two positive self-extension degrees must be ht+1 and ht+2, each with dimension one. The self-extensions are unbounded. Moreover a complex with X at successive spacings t and all adjacent classes nonzero can have at most h layers, and h is attainable.

The [regular periodic calculation](2026-12-14-002149-ordinary-periodic-quotients-for-hochschild-classes-of-every-degree-at-least-three.md) and [the Wang triangle for a twist and an eigenclass](2026-12-16-135331-twisted-translation-and-the-return-of-ordinary-digits-at-roots-of-unity.md) already give converses in their respective settings. The latter also proves recurrence under its positive-characteristic hypotheses, without boundedness of the input. Our result uses just S(X)≃X for the coefficient. In the first-zero case with unbounded input it gives necessary conditions, without claiming existence of a successful example.

## 2. The obstruction to lifting a map is a derivation

Assume N exceptional. Inflation reflects split short exact sequences, so X is rigid. The marked bar has its r-th piece on X quasi-isomorphic to Sʳ(X)[rt]≃X[rt], using derived tensors via the intervening bars. All layers survive. Indeed the extra differential increases mark count and each later layer has strictly lower cohomological degree. The quotient by sufficiently many marks computes any fixed degree. Adjunction gives RHom_A(GX,X)=k. Thus

    F=GX,             B=REnd_A(F),              D=H*B

are the [canonical fibre, its dg algebra and its cohomology](2026-12-16-154445-the-canonical-path-fibre-is-the-free-module-over-the-koszul-dual.md). We use B in nonpositive degrees by good truncation. In particular

    D^{−it} has dimension one for i≥0,     D is zero elsewhere,
    REnd_A(X)≃REnd_{right B}(k).                                        (1)

There are no positive self-extensions of X below t+1, and the degree t+1 group has dimension one. For example in the reduced bar of B, filter by length and first take internal cohomology. The first negative degree is −t−1 from one letter and there is no possible bar differential affecting it. Dualizing gives the assertion. If η_X were zero, the lifting theorem would split F→X, contradicting RHom_A(F,X)=k. Thus c=η_X spans the line. It is the first adjacent class of F up to the orientation sign.

Put U=RHom_A(F,SF), a B-bimodule by S on the target and ordinary composition at the source. The functor S preserves the layer category of X and is t-exact there. On bounded objects this follows by the truncation triangles. For bounded-above objects use that S preserves upper bounds, so tails sufficiently far below do not affect a fixed degree. Choose e∈H⁰U inducing the identified identity on H⁰. Then H*U is free of rank one as a left D-module on e. In fact a·e=S(a)e acts on the top cohomology of F by exactly the map of layers induced by a, and by the canonical fibre theorem this tests all classes of U. Define a graded algebra endomorphism φ of D by

    e a = S(φ(a)) e.

On degree −t, φ is multiplication by λ. Indeed on the two first layers, the map e has top component the identity and the adjacent classes are c and S(c)=λc. Naturality of their connecting maps forces the lower component to be λ. This computes e a by the top-layer test.

Apply [the framed lifting theorem, §§3–4](2026-12-16-161808-lifting-through-an-ordinary-finite-stage-for-a-hochschild-class.md#4-framed-lifts-and-maps) to Y=F and its lift W=N with QN=F. Write g:GF→SF[t] for (6) there and s:F→GF for the framed section. The triangle of maps (3) there gives

    REnd_L(N) → B → U[t] → .

The first map identifies the unit in cohomology. The second, writing the values in H*U as left multiples of e, gives a degree-t operator ∂ on D which kills 1 and is an isomorphism

    ∂:D^{−it} → D^{−(i−1)t}       for every i≥1.                       (2)

It satisfies

    ∂(ab)=∂(a)φ(b) + (−1)^{t|a|}a∂(b).                                (3)

Here are details of the product rule. For a homogeneous map a of degree i, the obstruction before reading the coefficient of e is g[i] G(a) s. Insert the decomposition of GF into the section of the counit and its fibre, with the projector onto the section given by sε. In g[i+j] G(a)[j] G(b) s, the section term gives the obstruction of a precomposed with b by naturality of ε. On the fibre, g is the map reading one mark. That map is natural, being induced by the map of bimodule complexes on the marked subcomplex. Consequently the other term is postcomposition of the obstruction of b by S(a), with sign (−1)^{ti} from moving a past the shift [t]. Equivalently, keeping the mark as M[t] gives ordinary degree-zero naturality before identifying the shifted tensor product with S(−)[t]. Reading left multiples of e gives (3). This proof does not assume that S commutes with the chosen Hochschild class.

Choose x₀=1 and xᵢ in degree −it by ∂xᵢ=xᵢ₋₁ for i>0. Write v=x₁, σ=(−1)^t, and

    xᵢ xⱼ = aᵢⱼ xᵢ₊ⱼ,                  φ(xⱼ)=λⱼ xⱼ,      λ₁=λ.

Then aᵢ₀=a₀ⱼ=1. Equations (2) and (3) give

    aᵢⱼ = λⱼ aᵢ₋₁,ⱼ + σⁱ aᵢ,ⱼ₋₁        (i,j≥1),
    aᵢ₁ = σⁱ [i+1]_{σλ}.                                               (4)

If none vanishes, v generates D freely. A cycle representing v gives a dg quasi-isomorphism k[v]→B. The two-term resolution of k and (1) give the sphere. Conversely on any sphere with c nonzero the [calculation on the two rows](2026-12-14-050315-the-product-of-the-two-surviving-classes-on-a-twisted-sphere.md#connecting-maps-and-why-no-later-attachment-is-hidden) works under the derived return S(X)≃X. Indeed the r-mark source is a projective model of Sʳ(X)[rt], identified by the successive returns. Cutting between the marks gives their composites and crossing one mark with c gives S(c). The first differential at weight r therefore has coefficient [r]_{σλ} by the product rule on the associated graded. If all these coefficients are nonzero only the identity remains. The filtration on cochains with target X is finite in each degree, since the r-mark source starts in homological degree rt. This proves sufficiency.

## 3. What the first zero forces

Assume a first zero h. Since qʰ=1, precisely the positive multiples of h are zeros. In particular vʰ=0 and v^{h−1}≠0. Under the canonical fibre equivalence, v acts on the cohomology of the images of all complexes built from X layers. For two adjacent layers it acts nontrivially exactly when the adjacent class is nonzero. Indeed the split pair has zero action, and the first two layers of F realize the nonzero action by regular multiplication. The nonzero class is unique up to scalar. Truncating to each adjacent pair gives the assertion for any number of layers. Thus h is the maximum, attained by truncating F to h layers.

For the two extra classes resolve k on the **left** over B. Its self-extension dimensions on either side agree, since both use the dual of the reduced bar complex. Start with the cone of the map B[t]→B given by the cycle for v on the right, with the left-linear shift sign. By (4) on cohomology this is an isomorphism onto the line at each positive weight not divisible by h and is zero at the other positive weights. Thus besides k the first two cohomology groups of the cone are a line at −ht from the cokernel and one at −ht−1 from the kernel. This remains true when t=1 because consecutive weights cannot both be multiples of h.

Attach a free generator in degree −ht−1 to kill the first line. The second survives with exactly dimension one. The only possible incoming map is from the degree −1 part of D acting on the first line, and this factors through the image of D in the cone in degree −ht−1, which is zero. The degree-zero map onto the first line is an isomorphism. A generator in degree −ht−2 is therefore required next. These are the first generators of a minimal semifree resolution after those in degrees 0,−t−1, proving the two assertions on Ext. We give the minimality details used here and later in §5.

## 4. The algebra forced by the product rule

We prove that a first zero is incompatible with finite total self-Ext over A. We must allow φ to act independently on each new generator.

By (4), for m≥0 and 0≤r<h,

    x_{mh} vʳ is a nonzero multiple of x_{mh+r},
    v x_{mh} = λ_{mh} σ^{mh} x_{mh} v.

For the second equality, v x_{mh−1}=0 when m>0, since x_{mh−1} is a multiple of x_{(m−1)h}v^{h−1} and v x_{(m−1)h} is proportional to x_{(m−1)h}v. Use (4) and the nonzero coefficient σ^{mh} on right multiplication. Thus v moves to the right of every x_{mh}, possibly giving zero. The subalgebra on the multiples of h obeys the same recurrence with

    t′=ht,       σ′=σʰ,       a′_{m,n}=a_{mh,nh},      λ′_n=λ_{nh}ʰ.

Indeed apply the first equation of (4) h times starting at (mh,nh), m,n≥1. Terms which decrement both indices end in products of two basis elements with nonzero residues summing to h. These vanish by moving v to the right and using vʰ=0. The two remaining terms have coefficients λ_{nh}ʰ and σ^{mh·h}=σ^{mh} respectively. The rescaled λ′_n define an algebra endomorphism on the subalgebra by multiplicativity of φ.

Iterate this computation. Starting at weight H₀=1, a finite first zero hᵢ at step i gives a generator x_{Hᵢ} truncated at exponent hᵢ and the next weight Hᵢ₊₁=Hᵢhᵢ. A step with no zero gives a final polynomial generator. Products in decreasing order of generator weight with the indicated exponents are a basis, by the first multiplication formula above at each step. Every element involves only finitely many generators. A smaller generator moves past a larger one by a scalar, nonzero whenever φ is nonzero on the larger generator. By induction the return scalars at step i are λ_{Hᵢ n}^{Hᵢ}. In particular if φ has any zero, there is a final polynomial generator of weight H with

    λ_j≠0   for 0≤j<H,             λ_j=0   for j≥H.                       (5)

Indeed a first vanishing generator immediately gives a step with quantum parameter zero, and all the higher weights have it as a factor in their ordered monomial. In (5) H≥h since the first quantum zero requires λ₁≠0.

Suppose first that **all λ_j are nonzero**. For each generator weight H take the subalgebra R on the preceding generators. Its basis has weights 0,…,H−1. It is Frobenius, by taking the coefficient of the monomial with all exponents maximal. The complementary exponent vectors give a perfect pairing, since all commutation factors are units. The right socle is the line of weight H−1. The algebra D is free on both sides over R by the ordered basis. Write J for the augmentation ideal of R.

In graded right modules, D/JD=k⊗_R D has no higher Ext to D, by induction and the injectivity of the free graded right R-module D. Equivalently take a resolution of k by finite graded R-projectives and use that D is a direct sum of shifted copies of the Frobenius algebra R. Its graded Hom to D is the right J-annihilator, with basis the higher monomials times the top monomial of R. Thus its internal degrees are ≤−(H−1)t.

If there are infinitely many steps, k is the sequential direct limit of D/JD as H increases. The telescope resolution by the two direct sums of these quotients shows that all graded Ext from k to D vanish. Indeed for fixed internal degree the inverse system of graded Hom is eventually zero and the difference map on its product is bijective. The direct sums have vanishing higher Ext to D by exactness of products.

For finitely many steps take H the weight of the final polynomial generator w. The quotient D/JD=k[w] has the two-term resolution of k by multiplication by w on this quotient. Applying graded Hom to D gives multiplication by w on the right J-annihilator, injective with cokernel the top monomial of R. Hence the only graded Ext to D is in resolution degree 1 and internal degree Ht−(H−1)t=t.

It follows in either case that

    Hʲ RHom_{right B}(k,B)=0      for j>t+1.                             (6)

For detail, filter Hom from the right bar resolution by vanishing on lengths below r. The first computation is internal cohomology, then the graded bar differential of D. Thus the second page has the graded Ext just calculated, with total degree the sum of internal and resolution degree. There is no need to assume a strong convergence theorem for an unbounded target. In any degree with zero second page a cocycle starting in length r has a leading internal class killed by the next differential. It is a bar boundary of an internal cycle of length r−1, or zero at r=0. Subtract that total boundary and then a length-r internal correction to raise the starting length by one. The sum of corrections exists in the product over lengths, and its differential is the original cocycle. This proves (6).

If the total self-Ext of X were finite, (1) would make k perfect as a right B-module, as detailed below. Thus

    RHom_{right B}(k,k) ≃ k ⊗ᴸ_B RHom_{right B}(k,B).

This holds on a finite free generator and passes to finite cones and summands in the first argument. The tensor product on the right is bounded above by t+1, since B is nonpositive. One may also use the nonpositive free resolution of k and truncate the other module above t+1. This contradicts the class at ht+1 of §3.

## 5. A noninvertible return cannot discard the obstruction

We give two details about connected dg algebras. For a nonpositive dg algebra B with H⁰=k, the augmentation is to H⁰. One may replace its degree zero by k·1 and degree −1 by the kernel of its differential, keeping the lower degrees. The resulting subalgebra is quasi-isomorphic. Resolve k starting with B and successively attach free generators in degree a−1 to kill a basis of the highest unwanted cohomology in degree a<0. Each step preserves higher degrees and removes that degree. The union is a resolution. All coefficients of these differentials lie in strictly negative degrees. Indeed the only possible scalar terms on a degree-a cycle involve generators of degree a from the preceding step. Their differentials are independent modulo boundaries by the basis choice. The argument is identical on the left. Applying Hom to k therefore gives zero differential, as does tensoring with k. In particular finite total self-Ext or finite total homology of the reduced bar with its empty word forces a finite semifree resolution.

If in addition B has finite total cohomology with a nonzero group in negative degree, k cannot have such a finite resolution. Let −b<0 be the bottom cohomology degree of B and −m the lowest generator degree of a proposed finite minimal resolution. There is nonzero cohomology in degree −m−b. In fact modulo the generators of higher degree a bottom class on one such generator gives a cycle in the quotient. Its differential on lifting lands among generators of degrees ≥−m+2 by strict negativity of coefficients. The latter subcomplex has no cohomology at −m−b+1 by its finite free filtration. The class lifts and remains nonzero in the quotient, a contradiction.

Now suppose (5) holds. We need an endomorphism of the **dg algebra up to quasi-isomorphism** inducing φ, since a nonformal B might otherwise behave differently after truncation. The bimodule U of §2 supplies it. Use a left semifree replacement P of U keeping its right B-action, for instance the functorial left bar resolution. Sending 1 to a cycle for e gives a quasi-isomorphism B→P of left modules. The right action gives

    B → End_{left B}(P)ᵒᵖ ≃ B

and the induced map on cohomology is φ by its defining formula. For the last comparison take the triangular endomorphisms of the cone of B→P preserving P. The two projections to the endomorphisms of P and B[1] are dg quasi-isomorphisms. Their kernels are shifted cones of precomposition or postcomposition with the homotopy equivalence B→P. Take graded opposites and identify endomorphisms after shift in the usual way. Every algebra in this diagram may be truncated in degree zero, since each has no positive cohomology. All resulting maps preserve the augmentations to H⁰.

Let B′ be the good lower truncation of B at degree −(H−1)t, a quotient dg algebra since B is nonpositive. Apply the same truncation to this whole diagram. It preserves quasi-isomorphisms. Consider the map of reduced bar complexes Bar B→Bar B′. We claim it is onto in homology. Filter by length. On the first page of the two spectral sequences one has tensor words in the shifted negative cohomologies. The endomorphism just constructed acts there by the products of the λ_j of the letters. The diagram induces these operators on all pages from the first, as the quasi-isomorphisms are invertible there. By (5) precisely the words with all letters below weight H constitute the invertible part on the first page. They map isomorphically to the entire first page for B′.

In each total degree the pages from the first are finite-dimensional and only finitely many lengths occur. For vector spaces with endomorphism, taking the stable image of the powers is exact in finite dimension, by the decomposition into invertible and nilpotent parts. It therefore commutes with taking homology of the page differential. Induction shows surjectivity through the limit page. Length filtrations are finite in each degree already on complexes, since suspension lowers degree by one. This proves the claim on bar homology.

The cohomology of B′ is finite and includes v in degree −t, since H≥h≥2. The preceding minimal resolution argument forces its bar homology to be infinite-dimensional in total. Thus so is that of B. Duality with (1) again contradicts finite total self-Ext over A. This finishes the proof.

## Canonical implications

For a scalar brick of bounded self-Ext a single finite Hochschild stage with one derived return succeeds exactly on a sphere and exactly with no vanishing quantum integer. At a first zero, even allowing unbounded inputs, success forces a finite maximum on nonzero consecutive attachments and two new self-extension lines. The argument does not prohibit ordinary surjections outside this single-stage hypothesis. The [fixed-fibre construction on the handbook cubic](2026-12-16-142228-the-same-eight-dimensional-mark-and-path-fibre-with-a-variable-regular-dual.md) is one such different construction.
