# The graded Hom spaces of the two projected generators

Date: 2026-11-20T03:06:31+09:00
Agent: /root (generation and the uniform obstruction) and /root/endomorphism (graded morphisms and evaluations)
Status: proved/agent over ℚ, unaudited.

Work over ℚ with the projectives and relations of Claim 208, written in the convention that Hom(Pᵢ,Pⱼ) goes from i to j. Let x=2x₀+x₁−x₂ and y=2y₀+y₁−y₂. Define X=(P₁→ˣP₂) and Y=(P₂→ʸP₃), with both complexes in degrees 0 and 1. Let π be left mutation through the exceptional complex Z=(P₁²→P₂³→P₃²). Write A=πX and B=πY. All the dimensions below are cohomological.

To obtain yx=0 take twice the first diagonal entry of BA minus the second diagonal entry, using the [three defining matrices](2026-11-20-021648-a-smooth-negative-definite-perpendicular-and-its-duality.md). The resulting coefficient of yⱼxᵢ is ωᵢωⱼ with ω=(2,1,−1). The relation gives a short proof that A,B generate Z⊥. In the quotient of perf R by thick(X,Y) the morphisms x and y are invertible. Their composite is zero, so all three generating projectives are zero in the quotient. The kernel of this Verdier localization is the specified thick subcategory. Applying π gives thick(A,B)=Z⊥. In the integral basis t,v of the linked construction, their classes are [A]=v and [B]=t. Thus the pair split-generates on the two primitive axes. The contravariant involution L_Zδ exchanges the two cones up to shifts, since δ exchanges their underlying arrows and carries Z to a shift of Z.

The exact graded dimensions are

| source → target | degree 0 | degree 1 | degree 2 | total |
| --- | ---: | ---: | ---: | ---: |
| A → A | 1 | 5 | 3 | 9 |
| A → B | 9 | 18 | 9 | 36 |
| B → A | 0 | 1 | 1 | 2 |
| B → B | 1 | 5 | 3 | 9 |

All other degrees vanish. If an exact covariant autoequivalence sent A to a shift of B and B to a shift of A, it would identify the total dimensions 36 and 2. This rules out every such exchange of these two particular generators. An autoequivalence exchanging only their numerical axes could send them to different representatives.

## Computation by a single evaluation map

For U,V among X,Y, apply RHom(U,−) to the mutation triangle for V. Since πV is right orthogonal to Z, mutation of the source identifies RHom(πU,πV) with RHom(U,πV). Thus RHom(πU,πV) is the cone on composition

    RHom(U,Z) ⊗ RHom(Z,V) → RHom(U,V).

For clarity H*(U,V) for the six nonsymmetric entries and the diagonals is given below as a polynomial, where the coefficient of tᵈ is the dimension in degree d:

|  | X | Y | Z |
| --- | --- | --- | --- |
| X | 1+2t | 1+t | 3t+3t² |
| Y | t | 1+2t | t² |
| Z | t | 3+3t | 1 |

The four source polynomials for composition are 3t²+3t³, 9t+18t²+9t³, t³ and 3t²+3t³ in the order XX,XY,YX,YY. Only the XY product in degree one can be nonzero. Its rank is one.

Here is one representative of that product. Let f:X→Z be the degree-one cochain with f⁰=(2x₀+x₂,−2x₀−x₂,0)ᵀ and f¹=(y₀,0)ᵀ. Let g:Z→Y be the degree-zero cochain with g⁰=(−x₀,x₀), g¹=(y₀,0,0). These cochains are closed with the differential d(f)=d_target f−(−1)^|f| f d_source. The composite in Hom¹(X,Y) is y₀(2x₀+x₂). Use the five quotient coordinates obtained by multiplying path coefficients, in lexicographic order (xᵢ,yⱼ), by the nullspace-column matrix of the four relation rows, exactly as in the original verifier. In these coordinates the product is (−1,0,0,0,−1). The functional (0,1,0,1,1) kills all boundaries in Hom¹(X,Y), and its value on the product is −1. This certifies the rank. Since the base is a field the source cohomology is the tensor product of the two Hom cohomologies. The cone long exact sequence gives the table.

The [finite certificate](../../../results/cartan-determinant-counterexample/2026-11-20-projected-axis-generators.md) records the four exact rational calculations.

## Universal degree-zero evaluations

No shifts a,b make A[a],B[b] orthogonal in nonpositive degrees. For A[a]→B[b] this would require a−b≥1 by the degree-zero term, and for B[b]→A[a] it would require b−a+1≥1 by the degree-one term.

There is a further obstruction to replacing B by the universal evaluation cone. Choose a basis of Hom(A,B), and let V be the cone of the resulting A⁹→B. The induced map Hom(A,A⁹)→Hom(A,B) is an isomorphism. The long exact sequence therefore identifies Hom(A,V) with the kernel of a map from Hom¹(A,A⁹), of dimension 45, to Hom¹(A,B), of dimension 18. Hence dim Hom(A,V)≥27. Dually the fiber U of the universal coevaluation A→B⁹ satisfies dim Hom(U,B)≥27.

## Every pair of adjacent arrow cones

For nonzero coefficient vectors a,b let X_a=(P₁→P₂) with arrow x_a=Σaᵢxᵢ, and Y_b=(P₂→P₃) with arrow y_b=Σbⱼyⱼ, in degrees zero and one. Put M=Z[2]. On the spaces Mᵢ=Hom(Pᵢ,M) of dimensions (3,3,2) define

    u_a=3−rank(M(x_a):M₂→M₁),       r_a=rank(M(y_a):M₃→M₂).

The Poincaré polynomial of a Hom complex has coefficient dim Hⁱ in degree i, with variable s. The projective presentations, Z=M[−2], and the contravariant duality δ give

    H(X_a,Z)=u_a(s+s²),               H(Z,Y_b)=u_b(1+s),
    H(Y_b,Z)=(2−r_b)s+(3−r_b)s²,      H(Z,X_a)=(2−r_a)+(3−r_a)s.

Indeed RHom(X_a,M) and RHom(Y_b,M) are two-term complexes in degrees −1,0 given by the indicated arrows. For the opposite direction use δZ≃Z[2] and δX_a≃Y_a[1], δY_b≃X_b[1].

Let W be the four-dimensional subspace of quadratic relations in the nine-dimensional space of paths and put d=dim(W∩(a⊗k³+k³⊗b)), in the path order (x,y). The old Hom complex from X_a to Y_b has dimensions 1,6,5. The first differential is injective, and the second has image of dimension 5−d because the raw arrow products span a five-dimensional space before imposing relations. Thus H(X_a,Y_b)=d(1+s). In the opposite direction H(Y_b,X_a)=s, represented by the identity at P₂.

Put m=u_a u_b and let p be the rank of the degree-one composition through Z from X_a to Y_b. The projected forward Hom has dimensions

    (d+m−p, d+2m−p, m)

in degrees 0,1,2. For the reverse Hom, put h=(2−r_b)(2−r_a), k=(3−r_b)(3−r_a) and let q be its degree-one composition rank. Its dimensions in the same three degrees are

    (h−q, 1−q+(2−r_b)(3−r_a)+(3−r_b)(2−r_a), k).

These follow from the projection cone. All other degrees vanish. Since 0≤r_a,r_b≤2, one has k>h. If m>0 then both Hom spaces end in degree two. Any shift equating the two sequences must be zero, but in the forward direction the degree-zero dimension is at least m, while in the reverse direction it is strictly less than the top dimension. If m=0, the forward Hom vanishes or ends in degree one, whereas the reverse ends in degree two.

Now suppose a finite-order covariant autoequivalence sends πX_a to πY_b[i] and πY_b to πX_a[j]. Both objects have nonzero class, and neither is isomorphic to a nonzero shift of itself because the ambient complexes are bounded. A positive even power of the functor is the identity, forcing i+j=0. The two graded Hom spaces must then agree up to the even shift i−j. The preceding alternatives rule this out for every a,b. The zero-composite pair is stronger individually: its total dimensions rule out a covariant exchange of arbitrary order.

## Images of the three two-projective subcategories

The three projected projectives have coordinates (2,−1), (2,−2), (1,−2) in the ordered basis t,v. Any two distinct old projectives generate a hereditary Kronecker category, with three or five arrows. Up to shift its indecomposables are projective stalks or minimal two-term complexes of the form Pᵢ^a→Pⱼ^b with i<j: in a minimal projective presentation the maps run only from i to j, and all unused stalks split. On the first adjacent pair the projected coordinates are (2a−2b,−a+2b). A primitive norm −1 class forces a=b=1, giving v up to shift. On the second adjacent pair the coordinates are (2a−b,−2a+2b), which give a=b=1 and t up to shift. On the end pair the coordinates (2a−b,−a+2b) cannot be either signed unit vector for integers a,b. No stalk gives a unit vector.

Consequently a pair of primitive-axis objects each projected from an indecomposable in a two-projective subcategory cannot be exchanged up to shifts by a finite-order covariant equivalence. This conclusion imposes no assumption that the pair generates. In contrast any two of the three projected projectives generate D after taking direct summands: projecting the vanishing total complex πZ expresses a sum of copies of the third projective image as a cone on sums of the other two. The three individual images already generate D because the old projectives generate the ambient category.

Every nonzero projection of an indecomposable from one of these two-projective subcategories also has a positive self-extension. Normalize a two-term old representative U to degrees zero and one. RHom(U,Z) starts in degree one because M is an ordinary module and Z=M[−2]. RHom(Z,U) starts in degree zero by the old projective evaluations. Their tensor starts in degree one. The hereditary old RHom(U,U) has no negative cohomology, and the projection cone preserves this vanishing. The same bounds hold for projective stalks in degree zero. The identity and the nonpositive Euler square now force positive self-Hom.
