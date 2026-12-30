# No single additional coefficient repairs the two-line construction

Date: 2026-12-01T14:44:29+09:00
Agent: Codex
Status: proved/agent, using the stated unconditional PARI/GP computation of two integral cubic equations. Independent audit and owner check are pending.

Retain the base and all four coefficient epimorphisms of the [628-dimensional rational construction](2026-12-01-143539-two-line-quotients-change-the-rank-without-a-cycle.md). For every single additional ordinary coefficient epimorphism of arbitrary dimension over ℚ, both regular injective dimensions are infinite. The numerical classification leaves one possible pair of vectors for a coefficient meeting the source. An Ext group of dimension at least six excludes it, including when the quotient belongs to a different component of the point scheme.

## The forced terminal row and the old matrix

Use the order 1,2,3,s,l and the notation H=Sₛ, L=Sₗ, F=P(1), V=P(1/2), M=P(3), U=(5,4,3), D=(4,3,1) from the linked construction. The old coefficients alone force a nilpotent action on the entire rational Grothendieck group in any finite example. Indeed a common power of G would kill the coefficient kernels and quotients H,L,V,U,D, whose five vectors are independent.

Moreover L must remain the terminal quotient under any number of additions. By [claim 30](../CLAIMS.md), a new terminal quotient would have to be left orthogonal to all four original sources. The Euler equations on its five coordinates have matrix

    [ −2    4  −2   1   1 ]
    [  0    0   0   1   0 ]
    [  1   −3   3   0   0 ]
    [  7  −13   6   0   0 ].

These rows are the Euler matrix times each source column, transposed. The common nullspace is spanned by (−21,−15,−8,0,2). It contains no nonzero ordinary module vector. The other three original rows are nonsplit. Consequently every added Z→K with K≠0 satisfies RHom_B(L,Z)=0, and Kₗ=0 by [claim 33](../CLAIMS.md). For Y the three-vertex restriction of Z, this gives RHom_C(M,Y)=Zₗ in degree zero, as in the [source calculation](2026-12-01-142549-cycles-of-quotient-modules-in-the-regular-resolution.md). In particular ρ(Y)=dim Zₗ for ρ(a,b,c)=a−2b+c. A row with K=0 leaves G unchanged.

Write p=(1,1,1)ᵗ, let e have rows (1,−3,3), (0,1,−3), (0,0,1), and let g be the old three-dimensional block, with rows (−63,141,−82), (−48,107,−62), (−28,64,−38). The full matrix has top blocks (g,b,c) with b=(7,5,3)ᵗ and c=(−4,−3,−2)ᵗ. Its last two rows are zero except for the entry −1 in row l, column s. Put P(t)=det(tI−g)=t³−6t²+27t+2 and A(t)=adj(tI−g). The numerical effect of a row is subtraction of its quotient column times its source Euler row. For an update g−ku on the old block, nilpotence is equivalent to

    uk=6,       u(g−6I)k=−27,       u(g²−6g+27I)k=−2.

These are the three coefficients of P(t)+uA(t)k=t³.

## A source vanishing at l

Suppose Zₗ=0. The old part w of Z has rank zero, so w=(m−h,m,m+h) with m≥|h|, and its Euler row on the old space is u=wᵗe. Denote the old part of K by k, the two sink dimensions of K,Z by v,s, respectively. The full Euler row of Z is then (u,s,0). If w=0 the old block remains invariant and invertible. For w≠0 and v=0 the three equations above apply to k.

If v>0 the same equations apply to an effective column k+v d, where d=(42,38,33)ᵗ, and in addition s=6h−m. Indeed c=gp, b−p=gd, and up=0. The characteristic polynomial of the updated full matrix is

    t²P(t) + t²uA(t)k + vt(sP(t)+uA(t)(b−p)).

This follows by taking the determinant of the rank-one update of the displayed block matrix, using A(t)g=tA(t)−P(t)I. Its linear coefficient forces s=ud=6h−m. Substitution gives t²(P(t)+uA(t)(k+vd)).

For primitive w₀=(m₀−h₀,m₀,m₀+h₀) divide out the common positive factor d₀=gcd(m,h). The three equations at scale one have Cramer denominator

    Δ=164h₀³−63h₀²m₀+12h₀m₀²−m₀³.

Their three numerators, as a column, are an integral matrix times (h₀²,h₀m₀,m₀²)ᵗ. The determinant of this coefficient matrix has absolute value eight. The [exact calculation](../../../results/gorenstein-symmetry-counterexample/single-coefficient-classes.md) gives the matrix and the primitive solutions below. Since the effective column at actual scale is the numerator divided by d₀Δ, integrality implies d₀|Δ| divides eight: multiply by the adjugate of the coefficient matrix and use coprimality. The cubic has no rational root and its denominator is nonzero. The unconditional Thue computations for right sides ±1, ±2, ±4, ±8 give just the two allowed primitive directions (m₀,h₀)=(1,0),(6,1).

Neither permits v>0, because s≥v and 6h−m≤0 for both. With v=0 the first gives k=(−64,−49,−28)/d₀. The second gives k=(7,5,4)/d₀, forcing d₀=1 by integrality. Its first coordinate exceeds the first coordinate five of the source. Neither is an ordinary epimorphism.

## A source meeting l

Now Zₗ≠0. By the [cycle test](2026-12-01-142549-cycles-of-quotient-modules-in-the-regular-resolution.md) the quotient must have Kₛ=0 and RHom_C(V,K)=0. Thus k=(m−h,m,m+h) has rank zero and its entire support is old. Here the unknown in the three equations is the integral row u=([Y]−dim Zₗ·p)ᵗe. Its coordinate sum equals ρ(Y)=dim Zₗ>0.

Interchanging the unknown row and column gives primitive denominator

    Δ=−160h₀³−90h₀²m₀−15h₀m₀²−m₀³.

Again the numerator coefficient determinant has absolute value eight, with nonzero cubic denominator, so the same divisibility applies. The only primitive directions are (1,0) and (3,−1). They give u=(107,−235,134)/d₀ and (5,−2,−4)/d₀ respectively. The second has negative sum. In the first, integrality forces d₀=1. Thus the only possible new row meeting l has

    [K]=(1,1,1,0,0),     dim Zₗ=6,     [Y]=(113,92,77).

The value of dim Zₛ plays no role in this old block calculation.

## One lower bound on Ext across all three components of the plane

We show that dim Ext²_C(Y,K)≥6 for every thin K of vector (1,1,1) whose two triples of arrows are both nonzero. For the horizontal point P(3/2), this group has dimension six and the lower Ext groups vanish, by Serre duality from ν_C M=P(3/2)[2] and RHom_C(M,Y)=ℚ⁶ in degree zero. The three components of the point scheme can be compared through a single division ring as follows.

Let S=ℚ⟨x,y,z⟩/(yx−xy,zx−xz,zy−2yz). It is a skew polynomial domain with a division ring of fractions Q. Take a bounded finite projective resolution of Y over C. The matrices computing Hom from that resolution into a thin module evaluate the homogeneous paths occurring in its differentials. Instead evaluate each arrow at its generator in S, replacing each of the three vertex spaces by Q and using left multiplication on right Q-spaces. The relations hold, giving a complex with the same term dimensions over Q.

For any thin module as above, choose a generator w with nonzero arrows at both layers; the three relations ensure that any generator nonzero at the first layer is also nonzero at the second. Normalize w to one at both steps. To make the same normalization over Q, change basis at level j by wʲ, j=0,1,2. The arrow a at level j becomes w⁻ʲ⁻¹awʲ, a scalar multiple of w⁻¹a. The two ratios w⁻¹a for a≠w generate a skew polynomial algebra in two variables with commutation factor 2 or 1/2. This follows from the three relations and linear independence of the ordered monomials. The normalized thin module evaluates these variables at a character of this algebra: the w-relations determine the second-layer scalars from the first, and the third relation says the product of the two scalar ratios vanishes. This also covers the coordinate points where both are zero.

At any such character the rank of each normalized matrix is at most its rank over Q. For instance, if the two variables are u,v and v evaluates to zero, the rank after evaluation u=t is at most the rank over ℚ(u) at v=0 by ordinary minors. A square submatrix invertible there remains invertible over the skew formal power series field in v over ℚ(u), by lifting the inverse from the constant term. The skew rational division ring embeds in the skew Laurent series field, so this also bounds the rank below over the skew rational division ring and then over Q. Interchanging the two variables proves the assertion for the other axis. The same ranks over Q are obtained in every chart because the normalizations are changes of basis.

The cohomology dimensions over Q are therefore at most the corresponding dimensions at every thin point. The horizontal point P(3/2) forces the degree-zero and degree-one dimensions over Q to vanish. The common Euler characteristic is six, so the degree-two dimension over Q is six. This proves the required lower bound even on the other components.

Finally RHom_C(V,K)=0 ensures our possible quotient has both triples nonzero. If the first or second were zero, K would contain the vertex-one or vertex-three simple as a direct summand, respectively, and its Euler pairing with V would be nonzero on that summand. A thin module with both triples nonzero has projective resolution with terms P₁,P₂²,P₃ in degrees zero, one, two. Indeed the generator at vertex one has two independent degree-one relations. After quotienting by these, every length-two word reduces to a multiple of w² by commuting w across the other letters, so the products of those relations span the five-dimensional kernel at vertex three. There is precisely one relation between the six products. Thus dim Ext²_C(K,K)≤1.

For K≅P(3/2), an old epimorphism Y→K is impossible because Ext²_C(M,Y)=0 would surject onto Ext²_C(M,K)=ℚ. For every other thin K here, Hom(K,P(3/2))=0: a nonzero morphism between two such thin modules is an isomorphism since each is generated at one and has simple socle at three. Hence Ext³_B(L,K)=Ext²_C(M,K)=0. The exact sequence restricting Z away from l now gives a surjection Ext²_B(Z,K)→Ext²_C(Y,K); inflation from the old algebra computes maps to K after restricting away from the sink. Also Ext²_B(K,K)=Ext²_C(K,K). The cokernel of precomposition with the proposed epimorphism has dimension at least five. A copy of K[−3] thus returns in GK, contradicting finite left dimension.

## Canonical implications

All single-row repairs of the 628-dimensional example over the same base fail, without a size cutoff. The obstruction for the only active numerical pair is a uniform Ext lower bound over every component of the quantum plane. Several simultaneous rows or a change in the existing coefficients give different matrix conditions.
