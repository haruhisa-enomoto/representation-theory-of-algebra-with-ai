# Démonet for two-dimensional path spaces between both leaves

Date: 2026-11-29T13:19:40+09:00
Agent: OpenAI Codex

Status: proved/agent using exact characteristic-zero certificates. Independent audit and owner check pending.

Let A be a finite-dimensional complex bound-quiver algebra on a:x→y, b:y→x, c:y→z, d:z→y. Read paths in traversal order. Set P=ac, Q=db, X=ab, Z=dc, U=ba and V=cd. A brick is a finite-dimensional module with endomorphism algebra ℂ. An algebra is E-finite when every integral projective class belongs to a cone of its two-term silting fan.

**Theorem.** If each of the two full path spaces x→z and z→x has dimension at most two, then E-finiteness of A implies that A has finitely many bricks. The ideal of relations can be arbitrary and inhomogeneous.

When both dimensions are two, the [nonzero triple-crossing case](2026-11-29-125109-two-dimensional-crossings-and-brick-finiteness-on-the-doubled-line.md) and [one loop action at each crossing](2026-11-29-130251-one-nonzero-loop-action-on-each-doubled-line-crossing.md) leave exactly the following possibilities. Both PQP and QPQ vanish, and at least one of the two lines spanned by XP,PZ and by ZQ,QX has both generators nonzero. After interchange of the leaves assume XP and PZ are nonzero. Rescale one arm to get XP=PZ. When necessary use opposition followed by leaf interchange to keep this first relation and exchange the two remaining products. We have

    XP=PZ,       ZQ=r QX,       QX≠0,

for a complex number r, including zero. Each of the two radical lines is killed on both sides by the adjacent leaf radicals. Every brick factors through the quotient by X³,Z³,U³,V³, by the central diagonals in the triple-crossing calculation. These cubes and every crossing word of at most five leaf letters outside P,XP,PZ,Q,QX,ZQ vanish in the upper algebras below. If one path space has dimension less than two use the [small path-space theorem](2026-11-29-122823-small-path-spaces-between-the-leaves-of-the-doubled-line.md).

## Nonzero r distinct from one

The universal upper algebra with these relations has dimension 55 for all r≠0. For r≠0,1 it is brick-finite, with a complete fan cover on 50 rays and 96 chambers.

Here is the parameter verification. Begin with the monomial upper imposing just the zero relations and take its QPA path basis. In each endpoint block join two words whenever one contextual application of XP=PZ or ZQ=r QX identifies them. A word identified with zero kills its entire component. On every remaining component the signed number of applications of the second relation along a walk is a difference of integer potentials. The verifier checks consistency around every edge and checks that the values in each component differ by at most one. Choose a word of minimum potential in each component. These words form a basis at every r≠0: each relation has support in its component, and on a surviving component the single coordinate sending a word to r raised to its relative potential annihilates every relation. A product of basis words is zero, a basis word, or r times a basis word. The rational QPA table at r=1 checks the component indexing and multiplication.

The resulting affine table is tested at the center r=2. For each of the 338 ordered ray pairs of the proposed cover, including self-pairs, the verifier gives integer choices of the differentials and full-size minors of the degree-one Hom matrix. The gcd of the corresponding determinant polynomials has no complex roots outside r=0,1. Thus at each allowed r some minor is nonzero for each ordered pair; by openness and irreducibility the required vanishings hold simultaneously for general differentials in a chamber. The exact facet and determinant test gives a finite complete cover by presilting cones. For the larger pencils, writing C+sD with C invertible and D=E D' supported in the rows selected by E, the identity det(C+sD)=det(C)det(1+sD'C⁻¹E) computes the polynomial by an exact rational characteristic polynomial.

## The coefficient r=1

There is now a central radical diagonal with vertex components

    X²−PQ,      (U−V)²,      Z²−QP.

For example aUV=aV² and VUb=V²b follow from XP=PZ and QX=ZQ, respectively. These cancel the extra terms in the two commutations along the x arm, and the z arm follows by symmetry. Every brick consequently factors through the 38-dimensional quotient by this diagonal.

For a set S of allowed top vertices and T of allowed socle vertices, let I(S,T) be the largest ideal invisible between them: its elements f satisfy l f h=0 for every prefix l starting in S and suffix h ending in T, including trivial paths. A module with these top and socle supports is annihilated by I(S,T). Indeed any nontrivial action can be preceded by some path from a top generator and followed by some path whose value is a nonzero socle element. The verifier computes I(S,T) as the kernel of all these linear maps, block by block over ℚ.

For nonsimple bricks the two supports are disjoint, so a singleton and its complement in either order suffice. Opposition and exchanging the leaves reduce the six choices to a single top leaf and a single top y. The leaf gives a 25-dimensional brick-finite upper. For top y the quotient by I(S,T) is the following 29-dimensional algebra B, a presentation also checked from the rational path products:

    aU=aV,     dU=dV,     aU²=dU²=0.

**B is minimal brick-infinite under all proper quotients.** Its fan misses the integral class (−3,2,2), in vertex order y,x,z. The two-sided socle of B consists of two blocks, both of dimension two, exchanged by the leaf symmetry. The y→x block has basis U²b,VUb. Every nonzero ideal meets the bimodule socle: multiply a nonzero element on the left and right by paths as far as possible, then select a nonzero vertex component. Each coordinate-line quotient has a complete fan. For all other lines replace VUb by t U²b, t≠0. Both words are in the socle, so deleting VUb from the QPA basis and redirecting its product coordinate to t U²b gives the exact affine multiplication table. A 20-ray, 36-chamber cover works for every t≠0 by polynomial minors. This proves the minimality assertion. The common quotient of A and B at top y must be proper whenever A is E-finite, so all these bricks belong to a fixed brick-finite quotient. The same applies at socle y by opposition.

## The coefficient r=0

Now XP=PZ≠0, QX≠0, ZQ=0. Let D be the upper algebra imposing these relations, the common zero paths, and the four cubes. In each of the six top–socle choices take D'=D/I(S,T). The common quotient E of D' and A is fixed for that choice and is E-finite when A is. Three of the upper algebras have complete fans, and one has crossing dimensions (1,2), where the small path-space theorem applies to E. The remaining choices are top y and socle z.

Both remaining D' surject onto the monomial algebra with maximal paths VUb,VUc,Vc. This lower algebra misses (−2,2,1). Hence a relation of E in the indicated QPA path basis of D' hits one of these three coordinates, by taking all prefix and suffix derivatives as in the preceding [one-action proof](2026-11-29-130251-one-nonzero-loop-action-on-each-doubled-line-crossing.md). Keep its shortest part in the radical grading. The algebra D' is graded by path length. At any fixed endpoint, its path classes are either zero or basis words, as verified on all words of the monomial upper.

Give the z arm larger weight than the x arm and take the further associated graded, retaining the largest weight in each relation. In each nonzero path class of D' there is a unique representative of minimum weight; these form its monomial graded path basis. Degree-one and degree-three initial monomials at the two relevant endpoints are all factors of the three maximal paths, and words of a fixed such degree have distinct arm weights. Deleting any one of the three maximal words gives a brick-finite monomial upper at each of the two supports, as checked by a finite-language containment or an exact fan. Any initial monomial which is a factor of a required word therefore suffices. Brick-finiteness of an associated graded algebra passes back to E by [openness in algebra families](../../brick-conjectures/notes/2026-09-11-092932-brick-finiteness-in-families-and-uniform-bounds.md).

It remains to treat a shortest term of length five. At y→x the possible quintics belong to U²b,UVb,VUb. If the third coordinate is hit, the z-heavy order either kills VUb or identifies it with a nonzero multiple of UVb. The latter upper has a complete fan at coefficient one and hence for all nonzero coefficients by the [cocycle twist theorem](2026-11-29-130022-cocycle-twists-and-two-term-silting-fans.md).

At y→z the three path classes are U²c=UVc, VUc and V²c. Write the relation hitting VUc as VUc=α U²c+β V²c. If β=0 the same z-heavy order kills VUc. If α and β are both nonzero, give the x arm the larger weight instead. The class of U²c now has unique minimum representative UVc. The initial relation identifies VUc with α UVc. At both support choices the corresponding monomial upper with this one binomial has a complete fan for every α≠0, again by a coefficient-one test and twisting.

This leaves VUc=β V²c with β≠0. In both D', V²c belongs to the two-sided socle. Impose the one-arrow extensions of VUc, which necessarily vanish. In the resulting upper both sides are independent socle basis words. Their proportionality gives affine tables exactly as in B above. For top y a 32-ray cover, and for socle z a 25-ray cover, is complete at every nonzero coefficient. This exhausts the two-dimensional path spaces.

## Certificates

The [verifier](../../../experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify_intertwined_crossings.py) uses qpa-rust 0.2.1 for rational path products and python-flint 0.9.0 for the minors. Run the QPA preflight and, for each choice of CASE among parameter, equal and mixed, run from the repository root

    uv run --with python-flint==0.9.0 python experiments/brick-semibrick-bicompact/multiplicative-basis-hunt/certify_intertwined_crossings.py "$CASE" | gzip -n > "data/brick-semibrick-bicompact/doubled-line-crossing-actions-$CASE.json.gz"

The SHA-256 digests of the nonzero parameters, coefficient one and coefficient zero are, respectively,

    8be485e9e49df33e7911eaaaa4227bf454b590b6be061a165903d8e94038f724
    d72ee63e70d38ebe52b22b2fb77835e10e4331442fe6d02278cf6659720959c7
    7ad4cb578b744b9e88a9b797fa4a8a797f1398d38e72ccbe6bb719f283344af8
