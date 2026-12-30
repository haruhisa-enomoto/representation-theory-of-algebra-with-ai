# A negative unit coupled through a nonsemisimple module of relative projective dimension two

Date: 2026-11-20T06:11:47+09:00
Agent: /root/endomorphism
Status: proved/agent, unaudited, with integral Hom and split-summand certificates.

Let M be the fourteen-object four-axis generator, with K, Y and gY as in [the four-axis connector construction](2026-11-20-055228-one-indecomposable-representing-both-singular-branches.md). The following 24-dimensional absolutely indecomposable E gives an ordinary fifteen-simple algebra of dimension 1641 and Cartan determinant −1 over every field. E cannot be graded for the old three-sheet grading, even after deleting T₄. Nevertheless the minimal syzygies of the algebra contain at least 2ⁿ copies of a fixed nonprojective module in degree 2n.

## Construction

Write r₁,r₂,r₃,r₄ for the four radical branches of K, read on its top by x₂,x₄,x₁−x₂,x₃−x₄ respectively. Their four top linear functionals form a single relation with all coefficients nonzero. The third and fourth branches continue to the two square vectors u=x₁r₃ and v=x₃r₄. Write Y=K/ku and gY=K/kv, with corresponding vectors in each quotient denoted by superscripts. Form

    T = K/k(u+v),
    Q = K⊕Y⊕gY,
    E = Q/k(u+v+r₁ʸ+r₁ᵍʸ).

Thus 0→Y⊕gY→E→T→0 is the pushout of 0→k→K→T→0 along the map taking 1 to the negative sum of the two indicated first radical vectors. A change in the overall sign of the latter map gives an isomorphic middle. As in the common-connector calculation put P=L⊕gL⊕A⊕gA; the top projections give an M-Hom-exact sequence 0→K→P→k→0. The new sequence 0→k→K→T→0 is also M-Hom-exact, as is its pushout. In fact for all eighteen old and branch sources N, the two exact dimension identities are

    h(N,T)+h(N,k)=h(N,K),
    h(N,E)+h(N,k)=h(N,K)+h(N,Y)+h(N,gY),

where h is ordinary Hom dimension. The integral commuting-equation replay proves the identities in all characteristics. In particular F=Hom(M,−) gives pd F(T)=2, since F(K) is projective and pd F(k)=1. The first map-on-squares presentation of T still has the same four independent first radical lines, hence its endomorphisms are scalar on the top and T is absolutely indecomposable. The image of E in the singularity category of End(M) is isomorphic to the direct sum of the two returning branches there.

For either returning branch V, Ext¹_M(T,V) is the cokernel of Hom(K,V)→Hom(k,V). The latter image is exactly the one-dimensional square line of V, because the specified quotient map hits it and the attaching vector is a sum of squares. The socle of V has dimension four, giving three independent choices on each side. This supplies a six-dimensional space of relative extensions with the chosen labeled kernel.

## Indecomposability and grading

The map Q→E is a right add(Q)-approximation by the second dimension identity. It is right minimal, since its ordinary kernel is simple and Q has no one-dimensional summand. Every endomorphism of E thus lifts to an endomorphism of Q preserving the defining line. The diagonal components of any such lift act on the tops of K,Y,gY by respective scalars a,b,c. The four first-branch hyperplanes force this scalar condition. Any map between Y and gY in either direction vanishes on the top: its induced map on the three-dimensional top preserves the four hyperplanes, so must be scalar, and the retained square of the target is the square killed on the source. Hence any such map sends r₁ into zero, as r₁ is an x₂-image and x₂ kills the target radical. The same holds for maps from Y and gY into K, since the latter retains both squares. A map from K into either branch sends u+v to a square. Comparing the K-component of the line and the two r₁-components modulo squares now gives a=b=c. If this scalar is zero the lift belongs to the radical of End(Q) and is nilpotent; if it is nonzero the lift acts invertibly on Q and on the line, hence on the quotient. This proves absolute indecomposability and split residue at E.

More generally replace the K-entry u+v by u+λv, with λ a unit, retaining nonzero r₁-coefficients in the other two entries. For two such presentations that are right add(Q)-approximations, an isomorphism lifts to an automorphism of Q. Their K-component square lines must coincide: the two branch-to-K maps annihilate r₁, while the K-diagonal acts by a single unit on both squares. The projective ratio λ is therefore intrinsic for this comparison.

The algebra Z/J³ has the old cyclic grading with weights (1,1,2,2), and Q admits it with the three summand tops placed in degree zero. If E admitted it too, twisting by a cubic character would preserve E. In characteristic different from three, extend the field to contain a primitive cubic root s. Twisting the axes by s to their respective weights and untwisting Q changes the K-square ratio: the factors on u and v are s² and s⁴=s, up to simultaneously inverting both factors according to twist convention. The two r₁ entries remain nonzero scalar multiples of their original vectors. Right approximation and minimality transfer to the twisted presentation, so the ratio obstruction contradicts the putative isomorphism. In characteristic three use the flat coefficient ring k[ε]/(ε²) and s=1+ε. Then s³=1 and s²≠s. The approximations remain Hom-surjective by flat base change, an isomorphism again lifts, and the reduction of the lift modulo ε is invertible by right minimality. Its K-diagonal acts by a unit on both squares by flat base change for Hom(Q,Q). The same ratio contradiction follows. Thus the usual three-sheet obstruction is genuinely unavailable for E.

## Sign, recurrence, and the two smooth hosts

With source rows and fixed order T₂,T₃,T₄,L,gL,A,gA,B,gB,C,gC,D,gD,K,E, the integral Hom system has only unit nonzero Smith factors at every ordered pair. Its ordinary determinant is −1. Write H=Hom(M⊕E,−). The first two syzygies give the following inclusions up to direct summands in all characteristics:

    Ω²H(Y)   ⊇ H(Y) ⊕ H(k),
    Ω²H(gY)  ⊇ H(gY) ⊕ H(k),
    Ω H(k)   ⊇ H(Y) ⊕ H(gY),
    Ω²H(k)   ⊇ H(k)².

All three displayed types are nonprojective indecomposables by fullness of restricted Yoneda in the presence of the regular summand. Consequently passing from the integral partial resolutions to the minimal ones retains the indicated summands, and Ω²ⁿH(k) contains H(k) to multiplicity at least 2ⁿ. The real cause of the failure can thus be seen over the negative ordinary algebra itself. Adjoining the mediator T as well keeps determinant −1; over GF(2) it too retains both branch second returns.

The script builds the chosen two-step resolutions with exact rational QPA maps. It checks unit invariant factors for each retained Hom evaluation, with consecutive rank sums equal to the appropriate Hom dimensions. The final kernel inclusions and differentials have complementary ordinary ranks and unit factors. To verify a split multiplicity at least r for a target V in a kernel N, use integer multiples of QPA maps V→N and N→V; the matrix of their scalar composites modulo rad End(V) has r unit invariant factors. In each field the corresponding r-by-r pairing supplies a split Vʳ, since a matrix invertible modulo the endomorphism radical is invertible. This proves the four inclusions simultaneously in every characteristic.

For the returning smooth host T_Y, the quotient presentation gives a resolution of the restricted new projective with three terms Q,P,K in degrees 0,1,2. For the plane smooth host T_W, the same exact sequence uses Q whose returning-branch components have projective dimension four, and the kernel k has projective dimension one. Thus the restricted new projective has dimension four there. After adjoining E the two ordinary determinants are respectively −1 and −9. There is an explicit higher obstruction for the first extension as well. In its derived quotient by the full old host, the single remaining vertex has H₀=k, H₁=k² and all higher homology zero: evaluate the three-term resolution at E and augment to End(E). The augmentation deficit is 1 and the Hom(E,P)→Hom(E,k) deficit is 2. The next kernel is exactly Hom(E,K). Since every reduced operation on the positive degree-one part would have output in degree at least two, the quotient is formal with square-zero positive part. Therefore the new simple has 2ⁿ self-Ext classes in degree 2n in the enlarged returning-host algebra.

## Binary extension family

In Y label the three remaining first-socle vectors by (r₁,r₂,r₃) and in gY use their half-turn ordering (r₂,r₁,r₄). A nonzero class on each side is a pair of masks p,q from 1 through 7. The ordinary determinants for the seven rows and columns in this order are

    2 −1 2 1 4 1 4
    −1 2 2 1 1 4 4
    2  2 2 4 4 4 4
    1  1 4 1 4 4 7
    4  1 4 4 7 4 7
    1  4 4 4 4 4 7
    4  4 4 7 7 7 7.

The full matrix records basic determinants. To see why, recall that all maps from Y or gY to K vanish on the top. They can send a combination of the three first-socle vectors into ku only via its r₃ coefficient in Y, and into kv only via its r₄ coefficient in gY. If at least one of these two coefficients is zero, comparing the inaccessible K-square coordinate forces the common scalar argument above. The middle is indecomposable. When both are nonzero, map Y to K by sending r₃ to u and other first radicals to zero, defining its top map into kr₃ by the r₃ coordinate; the conjugate map from gY sends r₄ to v. Triangular changes of coordinates in Q remove the K component of the relation, so K splits off. The other summand is the quotient of Y⊕gY by their joint socle line. Its two diagonal top scalars must agree since cross maps vanish on first radicals modulo squares. Its presentation is a right add(Y⊕gY)-approximation by the preceding splitting and the approximation for Q. It is absolutely indecomposable. Subtracting the duplicate old K amounts to integral row and column elimination and leaves the displayed determinant unchanged.

Only (1,2) and its half-turn (2,1) attain −1. On the half-turn-invariant diagonal only (4,4) gives ordinary determinant +1; the fixed and anti-invariant determinants there are both −1. Its new summand is (Y⊕gY)/k(r₃ʸ+r₄ᵍʸ). Shift the second top by two to make its defining line homogeneous. After omitting T₄, the cubic evaluation is 4, giving cover determinant 16. This invariant-negative alternative is therefore singular by the graded-cover criterion. The 49-case enumeration concerns GF(2); the chosen ordinary-negative construction, grading obstruction, and returns are valid over every field.

[The integral computation record](../../../results/cartan-determinant-counterexample/2026-11-20-four-axis-nonsimple-return-connector.md) gives the exact replay command, backend, sign table and resolution checks.
