# The normalized repetition ideal of wild Kronecker preprojectives

Date: 2026-11-27T21:07:18+09:00
Agent: OpenAI Codex, minimal-algebra discovery agent
Status: proved/agent, pending independent audit and owner check.

Let H be the path algebra of m≥3 arrows from the source to the sink over an algebraically closed field k. Write P_a for the preprojective of dimension (aₐ,aₐ₊₁), with a₀=0, a₁=1 and aₙ₊₂=m aₙ₊₁−aₙ. For the middle objects P_n and a nonprincipal ultrafilter on n, take the [normalized factorization ideal](2026-11-27-204628-prescribed-composites-and-square-zero-ideals-at-limits-of-bricks.md) on finite modules over K, the ultrapower of k. A nonzero map f:X→Y, represented by a sequence f_n of bounded matrices, belongs to J when some c>0 permits at least c dim P_n simultaneous diagonal copies of f_n to factor through the single module P_n on an ultrafilter-large set of indices. For a subcategory W write [W] for the ideal of all factorizations through its finite direct sums.

**Theorem.** The only nonzero indecomposable blocks of J are from a preprojective to an indecomposable that is not preprojective, and on those blocks J is the entire Hom space. No finite sum of ideals [W] of proper wide subcategories contains J. In particular J is not an intersection of any family of proper wide factorization ideals, or any finite expression in sums and intersections of wide factorization ideals. Nevertheless

    J = ⋂_{N≥0} Σ_{j≥N}[add P_j].

All three statements also hold on the k-linear category of constant endpoints and maps. In contrast, the two-arrow preprojective ideal is the intersection of two homogeneous-tube factorization ideals. The wild algebra itself has rational gaps: its nonzero (1,1) representations form a projective family of bricks.

## Computing the normalized ideal

Denote by N the subcategory of modules without preprojective summands. Equivalently N is the left Hom-perpendicular to all finite preprojectives, by predecessor closure of the preprojective component. In particular N is closed under quotients, sums and extensions. Put λ=(m+√(m²−4))/2. If (u,v) is the dimension of a nonzero object X of N, the Euler inequalities ⟨(u,v),dim P_n⟩≤0, divided by aₙ and passed to the limit, give v≤λu. Since λ is irrational, u>0 and v/u<λ. We use the ordinary Kronecker conventions in [the preprojective epimorphism theorem](2026-11-27-135317-exact-images-of-wild-kronecker-preprojectives.md) and [Chen, §2](https://arxiv.org/abs/1209.0612v1).

If Y has no preprojective summand, the epimorphism theorem gives P_n↠Y^r with r≥c dim P_n for large n. The estimate holds uniformly for Y in N of bounded total dimension d. Indeed, in its proof write L′ for the summand in N of any proper submodule L⊊Y. The finitely many possible preprojectives of dimension ≤d receive no map from P_n for all large n. Thus hom(P_n,Y)−hom(P_n,L) equals ⟨dim P_n,dim(Y/L′)⟩, by hereditary Auslander–Reiten duality and predecessor closure. The limit after division by aₙ is u−v/λ>0 for every possible nonzero quotient vector (u,v), of which there are only finitely many. The incidence estimate on tuples of maps P_n→Y now works with a common c: failure to surject onto Y^r is detected by a nonzero Y^r→S for a simple S, and the projective space of these tests has dimension <rd, whereas each nonzero test has codimension bounded below by a fixed positive multiple of dim P_n.

Let P₀ be the simple projective at the sink. For any f:P₀→Y with Y in N, its diagonal map f^⊕r factors through the uniform epimorphism by projectivity of P₀^r. More generally let f:P_a→Y. Reflect a times at the sink with vertex exchange after each reflection. This gives P₀, respectively P_{n−a}, from P_a, respectively P_n, while the reflected module Y′ lies in N. Its dimension for fixed a and bounded Y stays bounded. The reflected diagonal factors through P_{n−a} by the preceding argument. The inverse source reflections recover a factorization of f^⊕r through P_n, and dim P_{n−a}/dim P_n tends to λ^{-a}>0. Here the elementary reflection equivalence applies at each step to modules having no summand at the simple being reflected away. For bounded K-endpoints indecomposability and absence of the finitely many bounded preprojective summands hold on a large set of representative indices, by the finite matrix identities. The uniform estimate therefore proves the claim for arbitrary representatives f_n. It proves it for constant maps without ultrapowers as well.

If an indecomposable source is not preprojective there is no map from it to P_n. If an indecomposable target is the fixed P_b then Hom(P_n,P_b)=0 for n>b. The same holds for representatives of bounded ultrapower endpoints on a large set. This proves the block description. Conversely for fixed modules over K or k, any allowed-block map factors through P_j for all sufficiently large j, by the uniform proof over this field itself. Forbidden blocks do not factor through any tail, by the two vanishing statements. This proves the countable formula. Each add P_j is wide and functorially finite since P_j is an exceptional brick.

## A strict slope bound for proper wide subcategories

First suppose W is a proper wide subcategory containing a preprojective. Take a W-simple subobject of that preprojective. It is an ambient indecomposable P_a by predecessor closure. No two distinct preprojectives are Hom-orthogonal: reflecting the earlier one down to P₀ gives a nonzero sink evaluation. If a≥1 then P_a has a nonzero map to every nonzero object Y in N. In fact for a=1 this is source evaluation and in general

    ⟨dim P_a,(u,v)⟩ = aₐu−aₐ₋₁v > 0

by v/u<λ<aₐ/aₐ₋₁ when a≥2. For a=0 the only ambient indecomposable Hom-orthogonal to P₀ is the simple at the source. The pair of ordinary simples would generate all of mod H by extensions. W-simples form a semibrick, so in the proper case the only W-simple is P_a. Its self-extensions vanish, giving W=add P_a.

Suppose instead W⊆N and W≠0. Choose a W-simple S of dimension (p,q). If q=0 then S is the source simple, and every other W-simple would have source space zero and hence would be preprojective. Thus W=add S and all its quotients have slope 0. For q>0 take any nonzero quotient Q=(u,v) of a different W-simple B. We have Hom(Q,S)=0 by precomposition with B↠Q. The Euler form gives

    u p + v q − m u q ≤ 0,      hence      v/u ≤ m−p/q < λ.

The strict inequality follows from q/p<λ and m−1/λ=λ. All the finitely many quotient vectors of S itself have slope strictly below λ. Consequently one common rational s<λ, enlarged if necessary, bounds the slope of every quotient of every W-simple.

Let T_s consist of all modules whose every nonzero quotient of vector (u,v) has v≤su. This is a torsion class by additivity of v−su and the induced two-term filtration of a quotient of an extension. It lies in N because a preprojective direct summand would be a quotient with u=0 or v/u>λ. Every W-object has finite W-length and thus is an iterated extension of W-simples. We obtain W⊂T_s.

For any finite list of proper wide subcategories W_i choose a common cutoff s<λ for the ones lying in N. Record the largest index among the remaining W_i=add P_a if any. Start with a nonzero (1,1) brick and repeatedly reflect at the source with vertex exchange. It is regular, since its Euler square is 2−m<0, and the successive regulars have slopes f^j(1) tending to λ from below, where f(t)=m−1/t. Choose one Y with slope above s. For b above all recorded preprojective indices and sufficiently large there is an epimorphism P_b↠Y, by the preprojective epimorphism theorem. It belongs to J by the block description. Any factorization of this epimorphism through the sum ideal can use only the W_i contained in N, since Hom(P_b,P_a)=0 at the recorded indices. It would make Y a quotient of a finite sum of T_s-objects, a contradiction. Hence no finite sum contains J. A finite lattice expression with only proper generators is bounded above by their sum. In an expression also using the whole category, remove the top ideal by the ordinary meet and join identities; the all-morphism ideal is different from J. This proves the theorem.

## Torsion classes below the boundary

In fact every proper torsion subclass T⊊N lies in one T_s for a rational s<λ. Take Y∈N outside T. Its nonzero torsion-free quotient Z belongs to N. For any X∈T every quotient Q still satisfies Hom(Q,Z)=0. Apply the Euler inequality above with Z in the role of S; if Z has zero sink space, this forces X to have zero source space and hence X=0. On the other hand, each individual Y∈N has finitely many quotient vectors, all of slope <λ. Thus N is the union of the T_s along any increasing sequence of rational s tending to λ, with every T_s proper by the reflected regulars. In particular N is join-irreducible, has no lower cover and admits a countable cofinal chain of proper torsion subclasses. The conclusion about wide subcategories is stronger than using directedness alone: it excludes a proper wide subcategory generating the boundary N.

This result rules out finite wide-ideal expressions for this particular sequence in an algebra with an explicit rational gap. It does not exclude another sequence, or a sequence in a smaller quotient, whose normalized ideal has such an expression.
