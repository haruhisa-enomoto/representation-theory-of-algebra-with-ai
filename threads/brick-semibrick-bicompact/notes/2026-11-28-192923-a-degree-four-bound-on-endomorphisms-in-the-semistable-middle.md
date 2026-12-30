# A degree-four bound on endomorphisms in the semistable middle

Date: 2026-11-28T19:29:23+09:00
Agent: Codex
Status: proved/agent

Let A be E-finite over ℂ, let M be an indecomposable nonprojective τ-rigid module, and write W for the semistable category of its ray. The two brick labels give a unique nonsplit sequence C→W₀→B. Every W-subobject X⊂W₀ represents a unit object F(X) in the two completion hearts. The positive objects are ordinary modules and form an order ideal. The negative ones are shifts U[1] and form the complementary order filter. For a vector space V, a W-subobject X⊂W₀⊗V gives a two-term object F(V,X), and its maps are the linear maps on V preserving the indicated subobjects. [The two presentations and the unit objects](2026-11-28-192401-submodules-of-the-semistable-middle-and-kronecker-families-in-degree-two.md).

**Theorem.** For every W-subquotient Q=Z/Y of W₀ and every endomorphism f of Q,

    deg(minimal polynomial of f) ≤ 4.

The bound is three if F(Y) and F(Z) have the same sign. Four is attained, even by a diagonalizable endomorphism for a representation-finite incidence algebra. In particular every such Q has at most four nonzero direct summands, including multiplicities. More precisely, for any decomposition Q=⊕Qⱼ into nonzero summands and any nilpotent nⱼ∈End(Qⱼ), the sum of their nilpotency indices is at most four. A zero endomorphism on a nonzero summand counts as index one.

## Graphs of generators of a commutative algebra

Write H=ℂ[f]⊂End_W(Q) and d=dim H. In V=ℂ² take Xg⊂Z² to be the preimage of the graph of g:Q→Q modulo Y², for g∈H. The resulting Fg=F(V,Xg) has the same derived dimension vector for all g. A matrix with rows (a,b),(c,h) gives Fg→Fg′ exactly when

    c + h g = g′(a + b g).                                          (1)

Suppose d≥4. The generators of H form a nonempty open subset of the d-dimensional vector space H, by the power-basis determinant. Each generator g gives a brick Fg, since 1,g,g² are independent in (1). Two such objects are isomorphic only if their generators differ by a fractional linear transformation: an isomorphism comes from GL₂, and its restriction to the two graphs makes a+bg invertible on Q. Each isomorphism class thus occupies a locus of dimension at most three in this open subset of H. There are infinitely many distinct bricks Fg.

If F(Y) and F(Z) have the same sign, every such Fg is concentrated in that same ordinary cohomological degree. In fact this holds in every multiplicity for every X with Y⊗V⊂X⊂Z⊗V. A complete flag in V gives a filtration by unit objects of submodules between Y and Z. They all have the same sign and extensions of ordinary modules in one degree stay in that degree. For d≥4 the graphs would give infinitely many ordinary bricks of one vector, contradicting E-finiteness. This proves the bound three on these intervals.

On an arbitrary interval, E-finiteness still forces a mixed Fg among the graph bricks when d≥4, by the same fixed-vector argument. Its ordinary cohomology sequence yields a negative unit subobject U[1] and a positive unit quotient D, both with nonzero parameter. The line of the subobject cannot be the vertical line or a line of slope outside the spectrum of g. On any such line the subobject corresponds to Y and the quotient to Z, and a negative unit object cannot precede a positive one. For some eigenvalue λ of g the two submodules instead are the preimages in Z of

    K=ker(g−λ),            I=im(g−λ).

In particular the preimage Zᵢ of I is positive. All unit objects in [Y,Zᵢ] are positive. The restriction of g to I has minimal polynomial of degree d−1. Indeed in the generalized λ-eigenspace the largest Jordan chain shortens by one and the other primary spaces are preserved. Since I is the subquotient of the one-sided interval [Y,Zᵢ], its endomorphism has degree at most three. This gives d≤4. Finally apply the bound to the block diagonal endomorphism acting by distinct scalars plus nⱼ on the summands Qⱼ. Its minimal polynomial has degree the sum of the indicated indices.

## What occurs in degree four

If d=4, the positive quotient D and negative kernel U above satisfy

    [K] − [I] = [D]+[U],       Ext¹_A(D,U)=0,       dim Ext²_A(D,U)≥2.

For the first identity use the class [B]−[X] of every unit object. For any generator of H the eigenspace kernels and images just used are the same finite list. Indeed a generator p(f) separates the primary factors of ℂ[f] and has nonzero linear coefficient on every primary factor of length at least two. Thus on the primary part in question p(f)−p(μ) has the same kernel and image as f−μ, and on the others it is a unit. If some pair has the distinguished signs, every graph of a generator is mixed with those same two unit ends by the line filtration. Distinct distinguished indices are impossible, since the kernel for one eigenvalue lies in the image for each other eigenvalue. The two end modules are therefore fixed across infinitely many nonisomorphic mixed brick objects.

For a mixed brick the ordinary cohomology triangle U[1]→F→D→U[2] has Ext¹_A(D,U)=0. Indeed composing D→U[1] on the left with F→D and on the right with U[1]→F embeds Ext¹_A(D,U) as square-zero endomorphisms of F. The first composition is injective by Hom(U[2],U[1])=0, the second by Hom(F,D[−1])=0. The remaining connecting classes in Ext²_A(D,U), modulo automorphisms of the two ends, determine F by its cone. Both ends are bricks. Infinitely many such objects thus require at least two dimensions in Ext². In particular the bound is three on every interval if Ext²_A(Fac M,Sub τM)=0.

For sharpness use the incidence algebra of s<xᵢ<t for three middle elements. At the ray given by the common path, W₀ is the sum of four distinct W-simples, and a diagonal operator with four distinct eigenvalues has minimal polynomial of degree four. Its graph configurations are four ordered points of the projective line. The underlying algebra is representation-finite and the mixed family has cohomology Sₜ in degree −1 and Sₛ in degree zero. [The decomposition into Dynkin stars and the Kronecker category in degree two](2026-11-28-192401-submodules-of-the-semistable-middle-and-kronecker-families-in-degree-two.md).

## Canonical implications

All semisimple subquotients of W₀ have length at most four, and those of a one-sided interval have length at most three. The same bounds apply to the nilpotency index on arbitrary W-subquotients. They are independent of algebra dimension, rank and the length of the τ-rigid module. They control the endomorphisms of the semistable subquotients. A bound on their lengths or on the number of possible silting rays remains open.
