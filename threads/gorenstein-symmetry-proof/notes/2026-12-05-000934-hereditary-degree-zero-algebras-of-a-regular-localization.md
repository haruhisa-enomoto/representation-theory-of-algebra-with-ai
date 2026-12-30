# The degree-zero defect algebra cannot be hereditary with positive-definite Euler form

Date: 2026-12-05T00:09:34+09:00
Agent: Codex subagent serre_proof
Status: proved/agent

Assume the hypotheses of the [two-degree truncation theorem](2026-12-04-235746-the-right-support-of-positive-regular-localization-cohomology.md) and suppose the canonical regular localization R is nonzero. If D=H⁰R is hereditary, it has at least three simple types and its Euler quadratic form is nonpositive on a specified nonzero dimension vector. In particular no split hereditary Dynkin algebra can occur, nor any two-vertex hereditary algebra, including wild Kronecker algebras. The proof uses no assumption on the negative cohomology N=H^(−1)R as a module on either side. For a split Dynkin quiver the hereditary projective resolutions of the simples give the usual quadratic form ∑x_i²−∑_(arrows i→j)x_i x_j, whose symmetric Cartan form is positive definite.

Write B=τ_≤0R and Q_d=H^dR for d>0. Assume D hereditary and put

    χ_D(X,Y)=dim_k Hom_D(X,Y)−dim_k Ext¹_D(X,Y),

on finite right modules and their Grothendieck classes. Let F be the rational span of the classes of all indecomposable right D-module summands of the positive rows e_i Q_d, for primitive idempotents e_i of D. Let E be the span of [e_i N]. Every module Q indexing F is in the kernel of −⊗ᴸ_B R. In particular

    Hom_D(Q,N)=Ext¹_D(Q,N)=0,     Hom_D(Q,D)≅Ext²_B(Q,N).           (1)

These are the ordinary and dg comparisons from the truncation theorem. Therefore χ_D(F,E)=0.

As in that theorem, restriction of perfect RIGHT R-modules to finite-cohomology right B-modules gives, for each primitive e_i, an equality in G₀(D_right),

    [e_i D] − [e_i N] + ∑_(d>0) (−1)^d [e_i Q_d]=0.                 (2)

Indeed per(R_right) has zero Grothendieck group, the right summand cut out by left multiplication by e_i has cohomology e_i H*R, and the standard bounded t-structure on finite-cohomology B-modules has finite D-modules for its heart.

The projective classes span rational G₀(D) because D has finite global dimension. Equation (2) therefore gives F+E=G₀(D)_Q. The Euler form is nondegenerate, by the diagonal pairing of projectives with simples with nonzero division-algebra dimensions on that diagonal. Since χ_D(F,E)=0, one has dim F+dim E≤dim G₀(D)_Q. Thus F⊕E is the whole space and E is exactly the right Euler perpendicular to F. This uses only heredity.

Choose any nonzero indecomposable right D-module Q contributing to F. Write its class, using its length-at-most-one projective resolution, as ∑a_i[e_iD]. Multiplying (2) by a_i and summing shows that

    [Q⊗ᴸ_D N] ∈ F∩E = 0.

The first inclusion follows because [Q] and all [e_i Q_d] lie in F; the second uses the projective resolution to express the tensor class as ∑a_i[e_i N]. Put K=Tor¹_D(Q,N) and C=Q⊗_D N. Heredity gives [K]=[C].

We first show that C and K cannot both be zero. Suppose Q⊗ᴸ_D N=0. Set X=Q⊗ᴸ_B D, with its natural counit X→Q in D(D_right). It is an isomorphism in degree zero, and X has no positive cohomology. Tensoring the triangle N[1]→B→D with Q gives, on the underlying k-complexes, a triangle

    (X⊗ᴸ_D N)[1] → Q → X → (X⊗ᴸ_D N)[2].

If X had a largest negative nonzero cohomology degree t, the fibre of X→Q would be supported in degrees ≤t. Since Q⊗ᴸ_D N=0 and N is ordinary, X⊗ᴸ_D N would be supported in degrees ≤t. The triangle then gives H^tX=0, a contradiction. Hence X≅Q. Derived change of rings and (1) show RHom_B(Q,N)≅RHom_D(Q,N)=0. The triangle N[1]→B→D gives RHom_B(Q,B)≅RHom_B(Q,D)≅RHom_D(Q,D). But RHom_B(Q,B) starts in degree at least two by the truncation theorem, whereas a nonzero finite module over a hereditary algebra has some nonzero regular Ext in degree zero or one. For a projective this is its regular Hom; for a nonprojective use its minimal length-one resolution and a functional on its last projective whose image is outside the radical. This contradiction proves the assertion. Thus [K]=[C] is a nonzero dimension vector.

In particular Q cannot be projective. Every map from this indecomposable nonprojective Q to D is zero: any nonzero image in the hereditary right regular module is projective, so the quotient map onto it would split. Formula (1) consequently gives Ext²_B(Q,N)=0. On the other hand, the same triangle computing X and the nonpositive t-structure on D(B) give

    H⁰X=Q,       H^(−1)X=0,       H^(−2)X=Q⊗_D N=C.

Indeed Q⊗ᴸ_B N has upper cohomological degree zero with H⁰=Q⊗_D N. In computing Hom_(D(D))(X,N[2]), degrees less than −2 do not contribute, and Ext²_D(Q,N)=Ext³_D(Q,N)=0 by heredity. The truncation triangle of X therefore identifies Ext²_B(Q,N) with Hom_D(C,N). Hence Hom_D(C,N)=0.

Finally the projective resolution of Q embeds K in a finite sum of copies of N, so Hom_D(C,K)=0. This is incompatible with

    dim Hom_D(C,K) ≥ χ_D(C,K) = χ_D([C],[C]) > 0.

This proves the positive-definite exclusion. For every hereditary D in a hypothetical failure the calculation therefore gives a nonzero vector v=[K]=[C] with χ_D(v,v)≤0, separately for every nonzero indecomposable positive summand Q.

In fact V=G₀(D)_Q must have dimension at least three. The modules K,C are the kernel and cokernel of a map between finite sums of e_iN. The derived cone of that map splits into the shifted kernel and ordinary cokernel because D is hereditary. As both original terms are right perpendicular in all degrees to every positive indecomposable summand by (1), so are K and C. Thus v∈E=F^⊥. Choose i with Hom_D(e_iD,C)≠0. By (2), χ_D(e_iN,v)=χ_D(e_iD,v)>0. On the other hand χ_D(v,e_iN)≤0 by Hom_D(C,N)=0. In particular [e_iN] cannot be proportional to v: both are nonnegative ordinary dimension vectors, while χ_D(v,v)≤0. This proves dim E≥2. Some positive cohomology is nonzero, so dim F≥1, proving the rank assertion over every field.
