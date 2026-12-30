# Adding one socle arrow and the second extension trace

Date: 2026-11-28T14:51:14+09:00
Agent: Codex
Status: proved/agent

Let A be a basic finite-dimensional complex algebra. Write tᵢ(B) for the multiplicity of Sᵢ in the top of B, and sⱼ(B) for the multiplicity of Sⱼ in its socle. Choose distinct vertices i,j. The bimodule I=Sⱼ⊗D Sᵢ is a one-dimensional arrow from i to j killed on both sides by rad A.

**Theorem.** Every brick-infinite A admits a split extension Λ=A⋉I of dimension dim A+1, with the same simples, which is strictly wild. There is a single choice of i,j and arbitrarily large stable A-bricks B such that, for d=tᵢ(B)sⱼ(B), the full category of Λ-modules whose restriction is a sum of copies of B is equivalent to the finite modules over the free algebra on d generators. These choices have d≥(dim B/dim A)². At a weight stabilizing B, stable objects in this category correspond exactly to simple free-algebra modules. If A is E-finite and brick-infinite, some projective King moduli components of this one Λ contain open affine spaces of these unbounded dimensions.

For a possibly nonsplit extension 0→I→Λ→A→0 let η∈Ext²_A(Sᵢ,Sⱼ) be its relation class. At every inflated brick B there is an exact sequence

    0 → Ext¹_A(B,B) → Ext¹_Λ(B,B)
      → Hom_A(B,Sᵢ) ⊗ Hom_A(Sⱼ,B) → Ext²_A(B,B).

The last map sends f⊗g to g_* f*η. Its image has zero trace in the coend of degree-two extensions. If Λ is E-finite, its rank is at least

    tᵢ(B)sⱼ(B) − (dim HH₀(A) − number of simples) + dim Ext¹_A(B,B).

In particular it is injective when the cocenter has minimal dimension and Λ is E-finite. The bound concerns ordinary self-extensions before passing to the coend.

## A split arrow and stable moduli

For a fixed A-brick B the extra arrow on B⊗V factors from its i-top to its j-socle. Conversely every such map defines an action of Λ; the square of the arrow is zero since i and j differ. Choose a basis of the d-dimensional space of maps from that top to that socle on B. The action then consists of d operators on V. Every A-map between two such underlying modules has the form 1⊗p. It is Λ-linear precisely when p intertwines every operator. Exact sequences on the vector spaces remain exact on modules, and any short exact sequence between these objects whose middle belongs to the category is split on restriction to A. This gives the asserted exact equivalence. It also gives the usual finite right-free representation embedding on the two-generator slice when d≥2.

Let B be stable for a weight θ. All lifts of B⊗V are θ-semistable since every submodule restricts to an A-submodule. Any submodule of weight zero is a subobject of the semisimple object B⊗V in the abelian category of θ-semistable A-modules. It is therefore B⊗V′ for a vector subspace V′. Its invariance under the arrow is precisely the common invariance of V′ under the d operators. This proves the stable-object assertion. In particular the lifts of B itself give an affine d-space of distinct θ-stable modules.

More generally, over the open of the stable Λ-moduli where restriction is A-stable, forgetting the arrow is a vector bundle on each reduced locally closed rank stratum of the stable A-moduli on which tᵢ and sⱼ are constant. On the corresponding locus of framed A-modules the vertex top and socle are vector bundles by constant rank. The bundle of admissible arrows is their Hom bundle. Scalar stabilizers act trivially on it, so it descends along the principal projective base-change-group bundle on the stable locus (equivalently, descend over étale local universal families). Its total space there parametrizes the stable lifts. When the orbit of B is open in the reduced module variety, its moduli point is open and the affine fibre is an open of the stable Λ-moduli. Its closure is then a rational irreducible component of projective semistable moduli. These are assertions on reduced varieties.

There are stable bricks of arbitrarily large dimension in every brick-infinite algebra over ℂ. In E-finite type all bricks are wall bricks and there are only finitely many per vector. In E-infinite type use the [stable preprojective images](2026-11-28-081902-stable-preprojective-images-and-descent-of-kronecker-functors.md), with the weight for stability obtained by subtracting the slope times length. A nonsimple brick cannot have a common simple in top and socle: composing its surjection and inclusion would give a nonzero nonsurjective endomorphism. The projective cover and injective envelope give dim B≤(dim A)maxᵢ tᵢ(B) and dim B≤(dim A)maxⱼ sⱼ(B). Choose maximizers and pass to an unbounded subsequence with the same ordered pair. This proves the lower bound and strict wildness. For E-finite A the brick orbit in its dimension vector is open, by brick-discreteness and the openness of the brick locus, giving the stated affine charts.

## A relation in place of a split arrow

Use the semisimple vertex subalgebra K=⊕ℂeᵥ. Choose a K-bimodule section s:A→Λ preserving the vertex subalgebra and write α(a,b)=s(a)s(b)−s(ab). Associativity gives a normalized relative bar 2-cocycle with values in I. Interpreted on the two indicated simples it represents η in Ext²_A(Sᵢ,Sⱼ). A change of section adds a coboundary. This agrees with the relation class in the [socle-extension lifting sequence](2026-10-25-201027-faithful-bricks-as-socle-extensions.md).

A self-extension of B over Λ has upper right action given by a derivation into Endℂ(B), modulo inner derivations, with the bimodule actions inflated from A. Restricting the derivation to I gives an A-bimodule map I→Endℂ(B), exactly an element L of the tensor space in the theorem. Inner derivations vanish on I. For a fixed L, the derivation equations on s(A) say that the coboundary of its restriction there must equal Lα. The products with I impose precisely bimodule linearity of L. Hence L lifts exactly when the class of Lα in Ext²_A(B,B) vanishes; the zero restriction gives the inflated self-extensions. On a rank-one tensor f⊗g the relative bar cocycle is obtained by composing the cocycle on the simples with f and g. This gives the displayed last map.

For every such tensor the coend relation moves g around the extension. The result factors through fg:Sⱼ→Sᵢ, which vanishes. The same computation in every positive degree shows that classes formed from a top quotient, a positive extension between the endpoint simples and a socle inclusion of a nonsimple brick have zero trace. Taken in all degrees and over all vertex pairs, their span has square zero in the graded Yoneda algebra: the composition between adjacent factors passes from a socle simple to a top quotient of the brick and is zero. [The extension coend](2026-11-28-042323-the-trace-of-extensions-and-the-singularity-category.md).

Since i≠j, a commutator with the target idempotent recovers the entire ideal I. Thus HH₀(Λ)→HH₀(A) is an isomorphism. If Λ is E-finite the [semibrick self-extension bound](2026-11-27-015636-cocenters-of-silting-hearts-and-rank-three-demonet.md) gives dim Ext¹_Λ(B,B)≤dim HH₀(A)−number of simples. Exactness yields the rank estimate.

The split extension constructs stable families over a larger algebra. To use the nonsplit calculation for Démonet one needs control of the trace-zero part of ordinary Ext² at the bricks of the quotient. Degree-one trace injectivity supplies the lower bound on that part, with no upper bound in degree two.
