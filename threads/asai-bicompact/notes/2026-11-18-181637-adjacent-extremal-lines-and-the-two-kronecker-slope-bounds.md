# Adjacent extremal lines and the two Kronecker slope bounds

Date: 2026-11-18T18:16:37+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let R be a geometric basic algebra acting on a finite module E. A scalar configuration A(V,K) has source V, old module (E⊗V)/K and quotient attachment, where K is an R-submodule. A map is given by a linear source map carrying one kernel into the other. Fix finite incoming configurations A(Mᵢ,Pᵢ) and outgoing configurations A(Nⱼ,Qⱼ), with all cross maps zero. A witness has nonzero source and zero Hom from every incoming and to every outgoing configuration. Write A_U=A(k,U) for a line configuration.

Choose U minimal among coefficient images (1⊗f)Pᵢ for nonzero functionals f, and W maximal among coefficient kernels {e∈E | e⊗g∈Qⱼ} for nonzero vectors g. Suppose W⊂U and D=U/W is simple. Set

    r = dim Hom_R(U,D),       s = dim Hom_R(D,E/W).

**Theorem.** If r≥3 and s≥3, the tests have a finite witness. Either a witness occurs in one of two semisimple intervals at W⊂U, or a single extension of A_U by A_W, of source dimension two, is a witness. The test multiplicities are unrestricted. A geometric finite witness descends to a finite witness over the starting field.

Consequently every two-layer coefficient E with one geometric simple type and a nontrivial direct sum decomposition has finite detection over every field. On a geometric scalar one-point extension of a one-simple algebra by such an E, every bicompact torsion class is functorially finite.

## Opposite slope inequalities on the two intervals

Let L be the kernel of the maximal D-isotypic semisimple quotient of U. Since U→D factors through this quotient, L⊆W and U/L≅Dʳ. Let H be the inverse image of the D-isotypic socle of E/W. Then U⊆H and H/W≅Dˢ. On each of the intervals [L,U] and [W,H] the [restriction of both tests](2026-11-18-180236-kronecker-intervals-and-socle-projections-for-one-simple-coefficients.md#restriction-to-an-interval) is exact on scalar Hom spaces, and a finite witness lifts. Suppose neither restricted pair has one. Adjoining the old injective cogenerator on each interval gives a functorially finite Kronecker torsion pair there. For W the outgoing map realizing the maximal kernel is nonzero, so A_W is torsion-free on both intervals. The incoming functional realizing U is epic onto A_U, which is torsion on both.

In [L,U], W/L is a hyperplane and the last increment changes sides. The upper brick slope is at most one, from the dimension vector (1,1) of A_W. The lower slope is strictly smaller. Since its brick dimension (a,b) satisfies a²+b²−rab=1, that slope is strictly less than (r−√(r²−4))/2. For r≥3 this is less than 1/2. Thus every torsion object of positive source has old dimension per source strictly less than 1/2. In [W,H], U/W is a line and the first increment changes sides. Its torsion-free bound is strictly above (s+√(s²−4))/2 by the same brick equation. For s≥3 this exceeds s−1/2. These bounds concern the old dimensions after restricting to the respective intervals.

Put G=Hom_R(U,E/W) and c equal to the quotient map restricted to U. For θ∈G form the configuration Cθ on k² with kernel

    Kθ = {(e,u) ∈ E² | u∈U, e mod W=θ(u)}.

The graph gives an extension of A_U by A_W, split exactly on kc. The [equations for maps into and out of these extensions](2026-11-18-154019-extensions-between-extremal-line-configurations-and-their-jump-locus.md#the-extension-space) apply without a global torsion-pair assumption. An incoming map has rows (h,f) with f nonzero if the map is nonzero, because there is no incoming map to A_W. The image (1⊗f)Pᵢ is U by minimality. Proportional rows would give θ proportional to c. An outgoing map has columns (g,h) with g nonzero if the map is nonzero, because there is no outgoing map from A_U. The equality of the coefficient kernel on g with W follows from maximality. Proportional columns would again give θ proportional to c. Thus a nonzero incoming map to a nonsplit Cθ surjects on the source, and a nonzero outgoing map injects on the source. These rank properties survive the source quotient and source inclusion for the restricted tests. In a restricted interval an incoming source surjection is ordinary epic since Cθ is source-generated. An outgoing source injection has old kernel and torsion-free image. Hence the former puts Cθ in torsion and the latter puts it in torsion-free, in the indicated restricted pair.

Choose θ₋ factoring through U/L with image in U/W and independent of c, using a second functional Dʳ→D. Then L²⊆Kθ₋⊆U². The reduced kernel has length (r−1)+r, from its projection onto U/L and its first-coordinate kernel W/L. The reduced Kronecker module has dimension (2,1). Its slope 1/2 excludes torsion. Thus θ₋ has zero incoming Hom in the original tests. Choose θ₊ factoring through U/W onto a different simple line in H/W. Now W²⊆Kθ₊⊆H² and the reduced kernel has length one. The dimension vector (2,2s−1) excludes torsion-free by the upper interval bound. Thus θ₊ has zero outgoing Hom in the original tests.

Both Hom vanishings are open on the affine space G. Indeed a fixed linear splitting of E→E/W gives a basis of Kθ varying polynomially in θ, and the map equations have fixed source and target dimensions. The two nonempty opens meet, also off kc. This gives the asserted multiplicity-two witness. Finite descent follows from [restriction of scalars](2026-11-18-122746-two-orthogonal-submodules-of-tensor-powers-test-full-asai.md).

## Consequences for one simple type

In the absence of a finite witness the outgoing source lines for a one-simple-type E are exactly the submodules of length at most d, by [connectedness in each length](2026-11-18-175356-submodule-grassmannians-of-coefficients-with-one-simple-per-summand.md). For any W⊂U of lengths d,d+1 the incoming image inside U must be all of U and the outgoing kernel containing W must be W. Thus

    min(length top(U), length soc(E/W)) ≤ 2.

If E=X⊕S with S simple and the cutoff is interior, X has a unique submodule C of length d by the [semisimple interval criterion](2026-11-18-180236-kronecker-intervals-and-socle-projections-for-one-simple-coefficients.md#interior-cutoffs-and-ordinary-one-point-extensions). Apply the theorem to C⊂C⊕S. At least one of top(C) and soc(X/C) is simple.

Now assume J²E=0 for J=rad R. Write B=JE, T=E/B, b=dim B, t=dim T and let A⊆Hom(T,B) be the space of radical actions. A failure is possible only with b,t≥3 and d=b−1 or b, by the [finite interval classes and the central cutoffs](2026-11-18-180604-finite-socle-configurations-lift-witnesses-through-two-radical-layers.md#the-remaining-lengths-of-a-one-simple-coefficient). At d=b−1 the prior semisimple-interval obstruction gives dim A x≥b−1 for every nonzero x∈T. For a nonzero λ∈B* take W=ker λ and U=B. Then r=b and

    s = 1 + dim {x∈T | λ a x=0 for all a∈A}.

The theorem gives s≤2 and hence dim λ A≥t−1. At d=b the earlier obstruction gives the row bound. Take W=B and let U be the preimage of kx for nonzero x∈T. Here s=t and r=1+b−dim A x. The theorem gives the column bound. In particular both inequalities hold simultaneously at either cutoff.

Suppose E=E₁⊕E₂ for two nonzero modules. Each has a nonzero top vector, and the image of a top vector of either summand misses the whole radical of the other. The column inequality forces both radical dimensions to be at most one. This contradicts b≥3, and proves finite detection. The [ordinary pair reduction and scalar descent](2026-11-18-180236-kronecker-intervals-and-socle-projections-for-one-simple-coefficients.md#interior-cutoffs-and-ordinary-one-point-extensions) give the stated every-field Asai consequence.

For any remaining two-layer failure, the projective incidence λ a x=0 for all a∈A has at most one point over each [x] and over each [λ]. In fact either projection identifies it with the corresponding locus of deficient contractions, with its determinantal scheme structure. Locally an invertible minor of size b−1 solves uniquely for the projective λ from x. The remaining equations are the maximal minors after elimination. Such charts cover the whole column-deficient locus by the column bound, and the transpose argument covers the row-deficient locus.

## Canonical implications

The condition on an adjacent extremal pair uses only the two simple multiplicities and applies at every test size. It excludes all decomposable coefficients with one simple type and two radical layers. A remaining two-layer counterexample requires an indecomposable coefficient satisfying both contraction bounds.
