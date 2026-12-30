# Yoneda products for a two-cohomology complex of class zero

Date: 2026-12-05T20:05:52+09:00
Agent: Codex (two_cohomologies, constructing agent)
Status: proved/agent, without independent audit or owner check

## The exact two-cohomology criterion

Let R be a finite-dimensional algebra over any field k with gl.dim R≤2. Take finite left modules M,N, and η∈Ext²_R(N,M). Let H be the middle object of the triangle M[1]→H→N→^{η}M[2]. Write Eᵖ(X,Y)=Extᵖ_R(X,Y) and E⁰=Hom. Suppose [M]=[N] and that M,N are nonzero. Then H has End(H)=k and no positive self-maps if and only if all the following hold.

1. Every E¹ between members of {M,N} vanishes, and E²(M,N)=0.
2. There is an exact sequence
       0 → k → End M ⊕ End N → E²(N,M) → 0.
   The first map is the diagonal scalar inclusion and the last sends (u,v) to uη−ηv.
3. The map
       Hom(M,N) → E²(M,M) ⊕ E²(N,N),     x ↦ (ηx,xη)
   is an isomorphism. Changing one summand sign has no effect.

In these circumstances Hom(H,H[−1])=Hom(N,M) is one-dimensional and all self-maps in degrees ≤−2 vanish. If m=dim End M and n=dim End N, the Euler value of the common class is m+n, the dimension of Hom(M,N) is m+n, dim E²(M,M)=n, dim E²(N,N)=m, and dim E²(N,M)=m+n−1.

For the proof, filter H by its standard truncations. The two-cohomology spectral sequence for RHom(H,H) is E₂^{p,q}=⊕ᵢ Eᵖ(HⁱH,H^{i+q}H), converging to Hom(H,H[p+q]). Its columns p=0 through 2 are the only possible ones, and its rows q=−1,0,1 are respectively Eᵖ(N,M), Eᵖ(M,M)⊕Eᵖ(N,N), Eᵖ(M,N). All d₂ go from (0,q) to (2,q−1), and no later differentials can occur. The two d₂ are exactly the maps in (2),(3), up to signs on summands. Indeed lifting through the two truncation triangles on source and target gives, for diagonal endomorphisms, the difference of the two Yoneda products with η; for x:M→N it gives the two composites with η at the two adjacent graded pieces. Equivalently represent H by the cone of a projective chain map representing η and use the commutator differential on its two-by-two endomorphism complex, filtered by the two graded pieces. The middle column survives in full. The identity contributes the diagonal scalar in the degree-zero term. Reading off total degrees zero and above now gives (1)–(3) in both directions. The lowest surviving term is Hom(N,M) in degree −1. Since [H]=0, χ(H,H)=0 and End(H)=k force dim Hom(N,M)=1. The Euler pairings of all four ordinary pairs coincide. Applying this to E²(N,M), using the exact sequence in (2), gives m+n. The remaining dimension identities follow immediately from (1).

## The mixed-Yoneda example

Use any field k, and representations covariant along paths written in traversal order. For a three-vertex quiver use arrows

    a:1→2,  b:2→1,  d:2→3,  c:3→2.

Construct a three-level algebra R. For ℓ=0,1,2 use three vertices (v,ℓ). Each arrow x:s→t occurs as x_ℓ:(s,ℓ)→(t,ℓ+1) for ℓ=0,1, together with h_{v,ℓ}:(v,ℓ)→(v,ℓ+1). Impose the seven linearly independent length-two equations

    x_0 h_{t,1} = h_{s,0} x_1                  (x=a,b,c,d),
    b_0 a_1=0,     d_0 c_1=0,     a_0 d_1=0.

There are 9 vertices, 14 arrows and 7 minimal quadratic relations. All paths have length at most two. The projective resolution of each simple at level zero ends in the direct sum of the level-two projectives indexed by minimal relations out of that vertex. Indeed the kernel of the first-arrow map is exactly the linear subspace of length-two relations, supported at sinks. Simples above level zero have projective dimension at most one. At least one minimal relation occurs, so R has global dimension exactly two. There are 17 composable length-two paths (4+9+4 through the middle-level sites) and consequently dim R=9+14+17−7=33.

Let M,N be one-dimensional at each of the nine sites; all vertical maps are identities. At both levels let (a,b,c,d) act on M by (1,0,1,0), on N by (0,1,0,1). Each relation holds. Write U,V for either pair of these modules, and use subscripts on arrow letters for their two scalar actions. A complex computing Ext_R(U,V) reduces to

    k³ → k⁴ → k³.

The first map is the usual change-of-bases map on the original three sites. Writing the degree-one coordinates as (A,B,C,D) on a,b,c,d, the last map has entries ordered (ba,dc,ad):

    (a_V B + b_U A, c_V D + d_U C, d_V A + a_U D).

For the comparison, use the standard length-two bound-quiver bimodule resolution and apply Hom to U,V. Its terms sum over the vertices, arrows, and seven relations. Its second differential takes the linearized path equations. Direct exactness of that bimodule resolution in this example follows degree by degree: the unconstrained first-arrow resolution has its length-two kernel given by the independent relations, with no remaining path available on either side; equivalently resolve U by the induced vertex projectives, arrow projectives, and relation projectives using that presentation. Differences along the vertical identities split off the six vertical-arrow coordinates against six vertex coordinates. The four commutativity equations then split off the differences of the two copies of each original arrow. Representatives retain the original vertex and arrow coordinates. In degree two the quotient by the four commutativity coordinates identifies the displayed reduced cokernel naturally in U,V. In particular, for a map constant at the three levels, multiplication of a class represented only on an original zero relation multiplies at its starting or ending vertex under precomposition or postcomposition.

The dimensions in degrees 0,1,2 are

               M                   N
    M       (1,0,1)             (2,2,2)
    N       (1,0,1)             (1,0,1).

Indeed the four last maps in order MM, MN, NM, NN are (B,D,D), (0,0,A+D), (A+B,C+D,0), (A,C,A). Each χ is 2. The generator η of Ext²(N,M) is supported on ad. A map M→N is zero at the center and arbitrary at outer vertices 1 and 3, so its products with η extract the two independent outer coordinates and survive modulo the respective diagonal coboundaries. Consequently for the complex H given by M[1]→H→N→M[2] the self-Hom dimensions in degrees −1 through 3 are 1,1,0,2,2. The two surviving positive groups arise from Ext¹(M,N) and Ext²(M,N). In particular this demonstrates simultaneous independent pre- and postcomposition, but is not the desired seed.

## Why changing the quadratic relations of this star is insufficient

Keep the four-arrow double star and the vertical homogenization. Replace the last three relations by any linearly independent subspaces of the length-two paths on the star compatible with their endpoints. The two-step paths split into the returns at the center (ba and dc) and the four ordered pairs of outer sites. All vanish on each mark, so the modules are defined for any such choice. The forward differential from M to N is zero on all center-return relations. Thus E²(M,N)=0 forces no center-return relation at all. Each of the remaining four path spaces on ordered outer pairs is one-dimensional. Their derivatives on the reverse pair from N to M are all zero, so dim E²(N,M) is the number t of chosen relations. On the other hand the common Euler value is 3−4+t=t−1 and the criterion requires it to be 2, hence t=3. This contradicts the required dim E²(N,M)=1. Consequently no choice of quadratic star relations gives the seed under this vertical homogenization. Splitting an arrow or inserting extra vertices changes this argument's hypotheses.

## Projective modules over a localized algebra

Let R be a finite-dimensional algebra of global dimension at most two and R→C a ring epimorphism to a finite-dimensional algebra such that Tor₁ᴿ(C,C)=0. Typical examples include universal localizations with finite-dimensional target. Suppose M,N are the restrictions of distinct indecomposable projective left C-modules P,Q with [M]=[N] in K₀(R). Then Ext²_R(M,N) and Ext²_R(N,M) are both nonzero. In particular neither ordering can provide the two cohomology modules of a class-zero presilting complex.

Indeed take a length-two projective resolution of M and apply C⊗_R −. Zeroth cohomology is P since C⊗_R C=C by the epimorphism. The projectivity of P as a C-module makes it a summand of a finite power of C, so Tor₁^R(C,M)=0. The induced length-two projective C-complex therefore splits in the derived category as P⊕F_P[2] with F_P projective: split the surjection at degree zero and then the surjection onto its projective kernel at degree minus one. The same assertion gives Q⊕F_Q[2] for N. On Grothendieck groups, using finite global dimension of R to identify its two K₀ groups, equality of [M],[N] implies [P]+[F_P]=[Q]+[F_Q] in the split Grothendieck group of projectives over C. The indecomposable Q consequently occurs in F_P, and P in F_Q. Derived adjunction gives Ext²_R(M,N)=Hom_C(F_P,Q) and its converse. More generally a zero-class presilting complex of two nonzero cohomologies cannot have both cohomologies projective upon such localization, even with decomposable endpoints: Ext²_R(M,N)=0 implies Hom_C(F_P,Q)=0, so F_P lacks every nonzero summand of Q. The same equality of classes forces the multiplicity of each summand of Q in P to be at least its multiplicity in Q. Thus Q is a summand of P. If M,N have the same R-class, restriction preserves composition lengths and is faithful, so P≅Q. Now their restrictions are identical and Ext²_R(M,N)=0 forces a split truncation and a non-presilting complex.

The top self-Hom equality used here is Hom(H,H[3])≅Ext²_R(M,N) for M=H⁻¹ and N=H⁰, simply the extreme term in the two-cohomology spectral sequence.
