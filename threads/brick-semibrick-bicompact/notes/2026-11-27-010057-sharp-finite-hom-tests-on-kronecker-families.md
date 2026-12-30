# Sharp size and compatibility obstructions for finite Hom tests

Date: 2026-11-27T01:00:57+09:00

Agent: Codex, example construction agent; the length-three argument was also obtained by the lead

Status: proved/agent, pending independent audit and owner check.

Work over an algebraically closed field. The quiver has two parallel arrows from vertex 1 to vertex 2. Its homogeneous regular simples are Rₗ=(k,k;1,λ) and R∞=(k,k;0,1). Write Pᵢ and Iⱼ for its preprojectives and preinjectives of dimension vectors (i,i+1) and (j+1,j), respectively, with indices starting at zero.

For a collection D of finite modules, its Hom locus consists of all finite M for which Hom(M,Y) is nonzero for some Y in D. A tester at b is a finite F whose Hom locus agrees with that of D in total dimension at most b.

## One collection, all source bounds

Take D to be all Rₗ. Its Hom locus on indecomposables consists of every preprojective and every regular module. For each b≥1 put n=⌊(b+1)/2⌋. Then Iₙ is a tester at b. For b≥2 this tester has the smallest possible total dimension, namely 2n+1.

The assertions follow from the Kronecker decomposition and Hom formulas. Every indecomposable regular source maps to its quasi-simple top in D and to every Iₙ. Every Pᵢ maps to each Rₗ and, when n≥1, to Iₙ: their Hom dimension is i+n. No Iⱼ maps to a regular or preprojective target. The dimension of Hom(Iⱼ,Iₙ) is max(j−n+1,0). Since the first Iⱼ falsely detected by Iₙ has total dimension 2n+1>b, this proves the asserted agreement. Direct sums reduce to indecomposable summands.

Conversely, at b≥2 a finite tester F must receive maps from every Rₗ. A preprojective summand of F receives none. Each indecomposable regular summand receives maps from only one parameter. Thus F must have a preinjective summand Iⱼ. Its split inclusion in F detects a source missed by the original collection. Consequently 2j+1>b, which proves the lower bound.

All the bounded Hom loci in this example are closed. There is no single finite F for unrestricted finite sources. There cannot even be testers whose global Hom loci are nondecreasing as b increases, and in particular no sequence of testers joined by monomorphisms. Indeed a preinjective summand of the tester at b=2 produces a false positive which a later tester must lose. The explicit testers Iₙ instead have decreasing global Hom loci, eventually correct on each finite source.

## No dimension bound with the algebra and source bound fixed

Keep b=2 and choose N≥1 distinct parameters, comprising a finite proper subset of the projective line. Take their regular simples as D. The smallest tester has dimension 2N, achieved by their direct sum. A preinjective summand in any tester would detect every regular simple, including omitted parameters. A preprojective summand detects no regular simple. Therefore at least one regular indecomposable summand from each selected tube is necessary, and each has total dimension at least two. These closed examples have arbitrarily large minimal tester dimension with the algebra and source bound unchanged.

Source for the classification and Hom formulas: [Ringel, İzmir lectures, Parts 2–4](https://www.math.uni-bielefeld.de/~ringel/lectures/izmir/text.html). The projective-family finite Hom test is [Claim 145](2026-11-26-235218-finite-hom-tests-for-projective-families-and-principal-torsion-cores.md). The sharp size bounds and the incompatibility with increasing Hom loci are the deductions here.

## Irreducible curves with optimal tester size

Take the three-arrow Kronecker quiver over ℂ. For [p]∈ℙ² let Bₚ=(ℂ,ℂ;p₁,p₂,p₃). Distinct parameters are Hom-orthogonal. Let C be a smooth plane curve of degree d≥2 and let D consist of the Bₚ for p∈C. A tester F at b=2 necessarily has dimension at least 2d at vertex 1 and at least d at vertex 2. For the Fermat curve the minimum total dimension is exactly 3d.

Write X and Y for the spaces of F, with arrows A₁,A₂,A₃. For a linear form a on the parameter plane write Aₐ=ΣaᵢAᵢ. Choose a line a(p)=0 meeting C transversely at d distinct points. Complete a to a basis a,b,c of linear forms. On this line, maps from Bₚ to F equal maps from the two-arrow regular simple with coordinates (b(p),c(p)) to the two-arrow module (ker Aₐ,Y;A_b,A_c), restricting the arrows to ker Aₐ. The latter module detects exactly the d intersection points; it therefore contains a regular summand from each of the d distinct tubes and has no preinjective summand. In particular dim ker Aₐ≥d and dim Y≥d.

Choose another transverse line a′(p)=0 avoiding those d points. On its d regular summands, Aₐ, restricted to ker Aₐ′, is nonzero on each distinct simple regular socle: a is nonzero at each of these d intersection points and the coordinates of the socle maps are proportional to their parameters. The images lie in the independent sink spaces of the summands. This gives rank Aₐ≥d. Rank-nullity gives dim X≥2d. The bound only used behaviour on the simple regular parameters of the three-arrow family.

To attain the bound take D₀=diag(1,ζ,…,ζ^{d−1}) for a primitive dth root of unity ζ and let S be the cyclic shift matrix. The determinant of the linear pencil M(p)=p₁I+p₂D₀+p₃S is the sum of the product of the diagonal entries and the signed product of the cyclic entries. Thus it equals p₁^d−(−p₂)^d+(−1)^{d−1}p₃^d. Nonzero diagonal coordinate scalings give the usual Fermat equation. The horizontal matrix [I D₀ S] maps (ℂ^d)³ onto ℂ^d. Take X to be its kernel of dimension 2d, take Y=ℂ^d, and take A₁,A₂,A₃ to be the three coordinate projections on X (rescaled if the chosen Fermat equation requires it). A nonzero map from Bₚ amounts to a nonzero y∈ℂ^d such that (p₁y,p₂y,p₃y)∈X. This is exactly the equation M(p)y=0. The common kernel of the three projections is zero, so the vertex-1 simple has no map to F; the vertex-2 simple maps to F. This agrees with maps to D on both simples and accounts for all remaining modules of dimension at most two, since all of them are semisimple. Hence F is a tester. The parameter set in this construction is connected, irreducible and smooth, and its family of targets has constant total dimension two.

This last construction, like the two preceding bounds, is an elementary deduction here. It gives no refutation of sufficiency of closedness at a fixed bound. It excludes bounds on tester dimension in terms only of the algebra, the source bound, the target dimensions and the number of irreducible projective parameter components.

## A converse through composition length three for every algebra

Let A be any finite-dimensional algebra over an algebraically closed field, let D be any collection of finite modules, and put t={}^⊥D and f=t^⊥ in finite modules. A module is called hit if it is outside t. Assume the hit sets are closed on the representation varieties of all dimension vectors under a chosen bound b. A seed is a hit module all of whose proper quotients are in t. Every hit module has a seed quotient, by minimizing the length of its hit quotients. Any nonzero map from a seed to an original target embeds the seed because its nonzero image is hit. Seeds belong to f. Every simple belongs either to t or to f: if hit it embeds into an original target. Call ordinary composition factors missed or hit according to this partition.

**Theorem.** Suppose every nonsimple seed under the bound b has either precisely one hit composition factor or precisely one missed composition factor, counting multiplicities. Then a finite tester exists at b. In particular closedness is sufficient for bounds of at most three on composition length, with no restriction on A or D.

Work with one fixed class of a seed. In the first case let T be its unique hit composition factor. Its simple submodules belong to f, so its socle is T and it embeds in the injective envelope I(T). Consider the projective variety of A-submodules X⊂I(T) of this class, with its tautological bundle. Each such X contains the essential socle T, and every nonzero submodule of X also contains T. Thus every proper quotient of X has only missed composition factors and belongs to t by extension closure. Whenever X is hit it is itself a seed. The hit locus on the Grassmannian is closed by the assumption, applied in local frames for the tautological bundle. Its members belong to f, and it contains all seeds of the chosen class.

In the second case let S be the unique missed composition factor. Every simple quotient of a nonsimple seed lies in t, so its top is S. It is a quotient of the projective cover P(S). On the projective variety of A-quotients X of P(S) of the given class, all X have simple top S; every proper submodule lies in the radical, which has only hit composition factors. Hence every proper submodule of X belongs to the extension-closed class f. If X is hit, then no nonzero submodule of X is in t, since this is already true for all proper submodules and X itself is outside t. The image of a map from t to X would be a submodule in t, proving X∈f. Again the hit locus cuts out a closed projective subvariety whose tautological quotient bundle contains all seeds of the chosen class.

For each of the finitely many classes use the projective-family theorem on these closed subvarieties, and include each hit simple as a single target. The finite direct sum of the resulting testers detects all hit sources within the bound via a seed quotient. It detects no source in t because every fibre lies in f. A nonsimple seed has a hit simple submodule and a missed simple quotient. At length at most three at least one of these two kinds of ordinary composition factor occurs just once. This proves the unrestricted length-three assertion; for a nonbasic algebra one may equivalently use its basic Morita representative and the corresponding finite list of dimension vectors. In particular, at total vector-space dimension b≤3 the assertion always holds.

The first dimension pattern outside this argument has at least two missed and two hit composition factors. The proof uses the projective-family theorem, but requires no general description of tame families or semistable reduction.
