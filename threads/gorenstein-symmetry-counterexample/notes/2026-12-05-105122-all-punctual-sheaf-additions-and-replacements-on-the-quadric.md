# Punctual sheaf additions and replacements on the four-periodic quadric

Date: 2026-12-05T10:51:22+09:00
Agent: Codex subagent repair_injective
Status: proved/agent, with the specified rational matrix identities verified-computationally

In the rational split-quadric construction with free orbit at p and p,σ⁻¹p on the quadric, adjoin the fold of T[s] for any integer s and any indecomposable finite-length coherent sheaf T supported at p. Both ordinary regular injective dimensions are infinite. Both are also infinite if T[s] replaces K. This holds for every length, annihilator and tangent cone of T.

The old 23 labels are the sixteen Beilinson disks, four ruling lines on D, k=k_p, K and k[2], where k[1]→K→W⊗k→k[2] and W=Λ²V for V=T_pP³. The original algebra has exactly one right injective of infinite projective dimension. The period matrix uses the same normalization as in the six-shift calculation. [Original injective dimensions](2026-12-02-114740-relative-perfection-and-the-twenty-two-finite-injectives-on-the-quadric.md) · [The folded cycle construction](2026-12-02-113527-the-four-ruling-bundles-and-the-point-on-a-split-quadric.md) · [Six shifts](2026-12-02-114902-every-single-point-or-fibre-shift-on-the-quadric.md)

## Local dimensions and Yoneda products

Put h=length T, g=dim Hom(T,k), t=dim Hom(k,T), b_i=dim Ext^i(T,k), e=dim End(T). Let r_i be the rank of the Yoneda map W⊗Ext^i(T,k)→Ext^(i+2)(T,k), and put u=b₁−r₀, v=b₁−g, j=t−r₁. Both g and t are positive, j≥0, and v>0. For the last inequality the first differential in a minimal resolution over the three-dimensional regular local domain has rank g over the fraction field. If b₁=g it is injective, contradicting pd T=3, as also seen from b₃=t by local duality. In particular b₀=g, b₃=t and g−b₁+b₂−t=0.

For finite sequences of Ext dimensions use the partial alternating sum through degree d, giving the term in degree d positive sign. Write A(d) for T→k and P(d) for T→K. The nonzero possible entries are

    d        −1      0       1        2
    A(d)      0      g       v        t
    P(d)      g      2g+u    3v+j     3t.

The triangle for K gives dim Hom^n(T,K)=b_(n+1)+3b_n−r_(n−1)−r_n; this proves the second row. The opposite cutoffs are A(2−d), P(2−d), by degree-three Serre duality and zero Euler characteristic.

When a translated Cartier divisor is relevant, let c=length(T/fT) for its local equation f. Include c=0 when the divisor misses p. The two nonzero Ext spaces from a line on the divisor to T both have dimension c, in degrees 0 and 1. In the reverse direction they occur in degrees 2 and 3. For s≡0 modulo 4 the only partial divisor cutoff is D→T on sheet −s/4, involving σ^(s/4)D at p. For s≡2 it is T→D on sheet (s+2)/4, involving σ^((s+2)/4)D at p. Odd s has none.

Two inequalities used in phases 0 and 2 are H=h−g+u>0, and u>0 whenever c=g, for nonsimple indecomposable T. Indeed let U=T/mT and L=mT/m²T with l=dim L>0. The kernel Q of V⊗U*→Ext¹(T,k) identifies with L* via the transpose of the multiplication (m/m²)⊗U→L, by the exact sequence for T→U. Consequently b₁≥3g−l and r₀≤3g−dim(VQ), with VQ the space of exterior products. Thus H≥h−g−l+dim VQ>0. Here h−g≥l and some wedge of an element of the nonzero Q is nonzero. When c=g one has fT=mT; projection Q→U* to the coefficient of the basis element dual to f is injective because multiplication by f maps U onto L. Wedging Q with the two other basis elements gives two independent copies in W⊗U*, as seen by projecting to the two wedge coordinates containing the f-dual. This makes u≥l>0. Moreover e>gt: maps from top to socle embed in End(T), and the identity is outside their image.

## The five border coefficients

Let B(z) be the old normalized 23-by-23 return Cartan and let C(z) add the one new row and column. Write B*=B(1/z)^T, E=B⁻¹B*, F=B*B⁻¹. Both E,F are regular at 1. Encode the new column as X(z)x and the new row as yᵀY(z), where the five slots on either side encode its virtual point class, four equal surface entries, and the old k,K,k[2] entries. The first disk layer of X's virtual column consists of ones; the last disk layer of Y's virtual row consists of −z's. All the other slots are coordinate inclusions into the specified proper labels. Explicitly, with m=(−1)^s h,

    x=(m,C_d,A(2−s),P(2−s),A(4−s))ᵀ,
    y=(m,R_d,A(−s), P(−s), A(2−s))ᵀ.

Here C_d=c z^(−s/4) if s≡0 mod 4 and is zero otherwise; R_d=c z^((s+2)/4) if s≡2 mod 4 and is zero otherwise. The border diagonal is e. Distinct sheets of the punctual labels have disjoint support.

Write the entries of x at z=1 as (m,C,A,B₁,S), and those of y as (m,R,a,b,d). The five-coordinate identities have the following form. [Exact coefficient calculations](../../../results/gorenstein-symmetry-counterexample/all-punctual-sheaves.md)

    Y B⁻¹X = diag(0₂, P₀),    P₀ = [ 7  −2  −3
                                     −3   1   1
                                      0   0   1 ].

Thus the Schur complement Δ of B in C is e−gt in phases 0 and 2, e−gj in phase 1, and e elsewhere. It is positive for a nonsimple T. A simple T in phase 0 or 2 duplicates a label and recovers the known original result by Morita equivalence. In other phases j=0 for the simple when needed.

Put α=B⁻¹Xx, β=yᵀY B⁻¹, γ=(Xx)(1/z)ᵀ−yᵀY E, and η=(yᵀY)(1/z)ᵀ−F Xx. Then γ,η are regular at 1, and α,β have at most simple poles there. Their first coordinates have residues

    Res₁ α₀ = m−C−3A+B₁,          Res₁ β₀ = −m+R+3a−b.

At z=1, four coordinates each of γ and η are, in 0-based numbering,

    index      γ                               η
    16         C−R−4a+b+d                      R−C−2A+B₁−S
    20         A−d                             a+2A−B₁
    21         B₁−a−2d                         b+7A−3B₁−S
    22         S+3a−b−d                        d−A.

The script reconstructs E,F with Laurent powers −2 through 2, and the two universal border transforms with powers −1 through 1 of z−1. It then verifies the defining matrix multiplications and the pairing at seven distinct rational values. These certify exact identities, since after clearing the declared denominators the degrees are at most five. Arbitrary sheet exponents on C_d or R_d act only by multiplying a universal column or row by a Laurent monomial.

The top-left blocks of C⁻¹C* and C*C⁻¹ are E−αγ/Δ and F−ηβ/Δ respectively. A nonzero indicated residue times a nonzero opposing coordinate proves a pole:

    s                residue                    opposing coordinate at 1
    −2               Res α₀=h                   γ₂₁=−t
    −1               Res α₀=−h                  γ₂₁=−v
     0               Res β₀=−H                  (η₁₆,η₂₀,η₂₁)=(t−c,g−t,2g−2t+u)
     1               Res α₀=j−h                 γ₁₆=g+v
     2               Res α₀=H                   (γ₁₆,γ₂₁,γ₂₂)=(g−c,u,t−g)
     3               Res β₀=h                   η₂₀=−g
     4               Res β₀=−h                  η₂₁=−g.

For phase 1, j≤t<h for a nonsimple T, and j=0 for k. In phases 0 and 2, vanishing of the whole triple would force c=g=t and u=0, contrary to the local inequalities. For s outside [−2,4] all proper punctual entries vanish. If s≡0 mod 4 and c>0, Res β₀=−h and η₁₆=−c. If s≡2 mod 4 and c>0, Res α₀=h and γ₁₆=−c. A pole at 1 for one orientation implies a pole for the other: the reciprocal transpose interchanges the two inverses, and det(C⁻¹C*) has valuation zero there since z↦1/z preserves that valuation. Either finite ordinary regular dimension would yield the corresponding Laurent-polynomial comparison by homogeneous minimal covers. This excludes all cases just listed.

## Infinite resolutions in the remaining phases

It remains to treat s outside [−2,4] with s odd, or with s even and c=0. Move T rigidly by a translation of affine three-space in an affine chart centered at p, with its three displacement parameters algebraically independent at the generic point. All partial punctual cutoffs with the old marks vanish even at p, by the table. All partial surface cutoffs vanish in these cases. The self-Ext dimensions are unchanged by translation. Nonzero sheets contributing partial comparisons to the generators, including the translates of the new point itself, are disjoint near the zero displacement because p has free orbit. Thus the strict folded Hom dimensions are constant on a neighborhood containing the old mark and the generic position. Choose relative algebraic Beilinson lifts of constant terms, for example by applying the directed bar resolution to the modules given by the old tilting lines. The varying object has no higher cohomology against these lines, and its spaces of sections are vector bundles of constant rank. The ordinary endomorphism algebra and the injectives for the new idempotent are then finite locally free with base change by the strict Hom cycle argument in the [flat deformation calculation](2026-12-02-113527-varying-the-projective-return-preserves-infinite-primitive-dimension.md). Any contractible disks in the chosen lifts may be omitted up to duplicating existing disk summands.

At the generic point the moving support r has free orbit disjoint from all translates of D and of p. This follows from dominance of the three-parameter translation and the properness of the fixed loci of all nontrivial powers of σ (its orbit at p is free). Work over the pure transcendental parameter field. End(T) stays local: its residue division algebra remains a domain after adjoining central independent indeterminates and inverting scalar polynomials, hence a division algebra by finite-dimensionality. At r only the marked T in its own phase appears. Its translate that tests the ordinary primitive is T[2] up to common shift and a line twist trivial on the finite support.

The right End(T)-module Ext²(T,T) is nonzero. In characteristic zero one affine coordinate's infinitesimal translation changes its multiplication matrix X to X+εI. Splitting the associated first-order extension would force a commutator [X,B]=I, contradicted by the trace. This gives nonzero Ext¹(T,T), and three-dimensional duality gives nonzero Ext²(T,T). Choose minimal generators f₁,…,f_a of this right End(T)-module. The local first proper cover is T^a→T[2], with these components. Every map T→fib(T^a→T[2]) projects onto a tuple in the kernel of End(T)^a→Ext²(T,T). By minimality, all its entries lie in the endomorphism radical J. On H⁰ the source maps therefore lie in (JT)^a, properly contained in T^a by Nakayama. The next fibre has nonzero positive cohomology at r. Each later proper cover has local source concentrated in degree zero, so that positive group advances one degree in every successive fibre. The same argument applies to the dual mark RHom(T,O)[3], again an indecomposable finite-length sheaf. Thus both injectives on the moving idempotent have infinite projective dimension generically. Openness of each bounded projective dimension locus for a vector bundle module over a varying finite locally free algebra forces both infinities at the original p. This completes all integer shifts.

## Removing K and inserting the shifted sheaf in its place

The same two infinities hold if K is deleted first and T[s] replaces it. In this variant every shift is excluded by the ordinary algebra's return-graded Cartan. The argument does not use smoothing.

Delete row and column 21 in the old Cartan B and the K slot in X,Y. In the reduced numbering index 21 now denotes k[2]. Keep the notation x=(m,C,A,S), y=(m,R,a,d) at 1, where a=A(−s), d=A(2−s) and S=A(4−s) in the cutoff table. The Schur complement is e−gt for s=0,2 and e otherwise. This follows from the verified reduced pairing whose lower two-by-two block is [[1,−1],[0,1]] and whose other entries vanish. The diagonal is nonzero for nonsimple T. For a duplicated simple in phase 0 or 2 remove the duplicate and use the nonzero old comparison residue below.

The old E=B⁻¹B* has residues 1 and −1 at entries (0,16) and (0,21). The first coordinate of B⁻¹Xx has residue m−C−S. The row γ=(Xx)(1/z)ᵀ−yᵀY E is regular at 1 (Y(1) kills the residue of E), with γ₁₆=C−R−2a+d and γ₂₁=S+a−d there. These identities are the replacement identities in the [coefficient certificate](../../../results/gorenstein-symmetry-counterexample/all-punctual-sheaves.md). If E−αγ/Δ is regular in both entries then m−C−S is nonzero and

    C−R = a−S,             −Δ = (m−C−S)(S+a−d).

When s=−2 the first equation says −c=t, and when s=−1 it says 0=v. For s=3 it says 0=−v and for s=4 it says c=−g. All are impossible. For s=1 the second equation becomes −e=hv, another contradiction. If s lies outside [−2,4] then S=a=d=0 and the second equation reads −e=0. In phase zero, the first equation forces c=g. The second one then forces e−gt=(h−g)(t−g)>0, whereas soc T⊂ker f gives t≤c=g. In phase two the first equation forces c=t, and the second forces e−gt=(h−t)(g−t)>0, whereas T/fT surjects onto the top, so g≤c=t. Thus a pole persists in all shifts. As before, it obstructs finite ordinary regular dimensions on both sides.
