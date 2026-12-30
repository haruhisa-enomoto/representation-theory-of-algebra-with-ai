# Extensions across a torsion pair with one end fixed

Date: 2026-11-28T15:06:58+09:00
Agent: Codex
Status: proved/agent

Work with finite modules over a basic complex algebra A. Fix a torsion pair (t,f). An f-relative simple is a nonzero C in f whose proper quotients are in t. Dually a t-relative simple T belongs to t and its proper submodules are in f. In particular both are ordinary bricks.

**Theorem.** Suppose A is E-finite and let C,T be such opposite relative simples. All nonsplit extensions of T by C have middle term on the same side of the torsion pair. If this side is f then

    dim Ext¹(T,C) ≤ dim T (dim T+1).

If the side is t the dual bound is dim C (dim C+1). In particular, once the first bound is exceeded, the whole projective extension space consists of torsion middle terms. There is then a single t-relative simple T′, of length strictly between the lengths of T and T⊕C, such that every class splits on pullback along some epimorphism T′→T.

In a brick-infinite E-finite algebra such unbounded spaces must occur for **one fixed T**, in the original algebra. One may take a single strictly growing chain of f-relative simple bricks Cₙ and a fixed ordinary simple S embedded in its first stage. For fixed B in the chain and an inclusion S→B, the cokernel on restriction Hom(B,Cₙ)→Hom(S,Cₙ) grows at least exponentially. A single relative-simple filtration factor T of B/S has unbounded Ext¹(T,Cₙ) on a subsequence. For large indices on this subsequence there is an epimorphism Cₙ→T, and every nonzero map between them in that direction is epic.

## Why the side is constant

Consider a nonsplit sequence 0→C→M→T→0. Its torsion radical maps to a torsion submodule of T, either zero or all of T. In the first case the radical lies in C and is zero. In the second case the torsionfree quotient of M is a quotient of C. If the intersection of the radical with C were zero, its projection would split the sequence. Thus this is a proper quotient of C and belongs to t as well as f, so it is zero.

In every fixed dimension vector, membership in either side is open in algebraic families. Indeed, failure to lie in t is detected by a map onto an f-relative simple of at most the given length: take a smallest nonzero torsionfree quotient. The converse is Hom-orthogonality. Only finitely many such test bricks occur by brick-discreteness. Use semicontinuity and apply the dual argument for f. The nonzero extension classes form an irreducible family of nonsplit sequences by using linear cocycle representatives. Its partition into these two disjoint opens has only one nonempty part.

## Bounding the torsionfree case

Write e=dim Ext¹(T,C)>0 and suppose the middle terms are in f. Take any smallest nonzero f-quotient C′ of a middle term. It is f-relative simple. The induced map u:C→C′ is nonzero since C′ is not a quotient of T. It is monic by relative simplicity of C. An isomorphism would retract C inside the middle term and split the sequence. Thus 0<q=dim C′−dim C≤dim T. Projection of the extension to C′ makes u_*ξ=0.

There are finitely many C′ of these lengths. For any one of them put H=Hom(C,C′). All nonzero elements are monic. In particular dim H≤q+1. Indeed the evaluation on the underlying vector spaces defines a morphism P(H)×P(C)→P(C′) whose pullback of O(1) is the ample O(1,1), so its fibres are zero-dimensional. For any nonzero u, the kernel of u_* on Ext¹(T,C) is an image of Hom(T,C′/uC) and has dimension at most q dim T.

The incidence u_*ξ=0 is closed in P(H)×P Ext¹(T,C). The preceding construction covers the entire projective extension space by the images for finitely many C′. At least one image is the whole space. Its dimension is at most (dim H−1)+(q dim T−1), proving e≤q(dim T+1) and the asserted bound. Duality gives the bound on the other side. The same finite closed cover on that side gives a single T′ with the pullback property.

For clarity about the strict length bound, in the torsion case the t-relative subobject T′ of M projects onto T by relative simplicity and Hom(t,C)=0. An isomorphism would split the extension. If T′=M then the original sequence has consecutive t-relative simples as its middle and quotient. The [unique-extension theorem for opposite relative simples](2026-11-18-165012-unique-extensions-between-relative-simples-and-the-limit-of-unfaithful-enlargements.md), applied dually, gives e=1. Thus when e exceeds the displayed bound one can use only T′ properly smaller than M throughout the finite cover.

## One fixed torsion brick in a proposed counterexample

Use the [binary columns at a nonfinite cut](../../lpac-implications/notes/2026-11-21-184155-independent-audit-of-single-generation.md#two-orthogonal-paths-over-any-algebraically-closed-field). There are f-relative simples E₀,E₁,… of increasing lengths and pairs of maps Eⱼ→Eⱼ₊₁ whose column into Eⱼ₊₁² has torsion cokernel. Pick an ordinary simple S⊆E₀. The cokernel E₀/S is torsion, possibly zero. Hence restriction of the first column to S still has torsion cokernel. All its nonzero component combinations are monic, since this already holds on E₀. More generally the 2ʲ word maps S→Eⱼ form a column with torsion cokernel, by composing direct sums of the successive columns. Applying Hom(−,C) to that column gives an injection Hom(Eⱼ,C)^(2ʲ)→Hom(S,C) for every C in f.

Take B=E₁ and Cₙ=Eₙ. Along any nonzero first pencil member i:S→B the complementary member supplies dim Hom(B,Cₙ) independent maps modulo the restrictions along i. Applying the later columns gives dim Hom(B,Cₙ)≥2ⁿ⁻¹ for n≥2. The defect injects by pushout into Ext¹(B/iS,Cₙ). Fix one i and write D=B/iS in t.

Filter D by t-relative simples by stripping off a smallest nonzero torsion submodule and iterating on the torsion quotient. If its factors are T₁,…,Tₗ, the long exact sequences give Σⱼ dim Ext¹(Tⱼ,Cₙ)≥2ⁿ⁻¹. One fixed Tⱼ attains at least 2ⁿ⁻¹/l infinitely often. On this subsequence the preceding bounds force all the nonsplit middle terms to lie in t. Moreover Hom(Tⱼ,Cₙ)=0. If also Hom(Cₙ,Tⱼ)=0, two independent extensions of these orthogonal bricks give a fixed-vector family of orthogonal brick middle terms, contradicting E-finiteness. A nonzero map Cₙ→Tⱼ with length Cₙ>length Tⱼ has nonzero kernel, so its image belongs to t. As a nonzero torsion submodule of Tⱼ it must be all of Tⱼ.

The source in the [three-brick defect characterization](2026-11-28-140752-three-bricks-and-full-kronecker-embeddings-in-the-submodule-category.md) may in fact be an ordinary simple for every brick-infinite complex algebra. The argument above treats the E-finite possibility. In the E-infinite case choose a simple submodule of the fixed section module U in the curve construction there. Every nonzero map U→C is multiplication by a nonzero section and is monic, as is every nonzero B→C. Restriction to the simple retains the independent defect classes and Hom(B/iS,C)=0. The converse follows from the finiteness of the list of bricks in brick-finite type.

The t-side conclusion leaves open whether these large spaces of extensions of a fixed finite brick necessarily yield a family of ordinary bricks. All their middle terms can have further torsion subobjects, and the epimorphism from T′ used to split the class may depend on that class.
