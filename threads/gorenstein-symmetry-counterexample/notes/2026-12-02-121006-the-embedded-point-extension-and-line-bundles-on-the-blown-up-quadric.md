# A normal-point extension and the Cartan obstruction for at most three surface line bundles

Date: 2026-12-02T12:10:06+09:00
Agent: Codex, finite_side; strong-collection obstruction by Codex
Status: proved/agent. Independent audit deferred.

Status: proved/agent. Let D≅P¹×P¹ be a smooth quadric, p∈D, n=[k(p)] in K₀(P³), and let Z have ideal f I_p, where f defines D. The extension 0→k→O_Z→O_D→0 is the nonzero normal extension. Each line bundle L on D admits a line-bundle lift E_L to Z, unique up to isomorphism: the Picard obstruction and ambiguity groups are higher cohomology of the square-zero skyscraper ideal. Write W=Ext²_P(E_L,k) of dimension three. Mark k, T=fib(W⊗E_L→k[2]) for the evaluation of a basis, and a bulk of distinct smooth line labels D_x=O_D(x) or embedded line labels E_x, including E_L. No collection of at most three bulk labels can pass the two reciprocal graded Cartan tests, whether or not its line bundles form a strong sequence. The two-point tests in fact give obstructions for much larger collections as well.

## Computing the normalized proper Cartan

For classes X,Y write H(X,Y) for the alternating sum of Hom(X,Y[i]) over i≤0. Set h_xy=h⁰(D,L_yL_x⁻¹) for bidegrees x,y. The four bulk entries on (D_x,E_x) against (D_y,E_y) are h_xy, max(1,h_xy), h_xy, 1+h_xy, respectively. For the mixed entry D_x→E_y, the subsheaf of E_y annihilated by f is an extension of I_(p/D)L_y by k, split on D. Locally it is the sum of the two-parameter maximal ideal and k in m/(fm); the relevant Ext¹ with punctual target is local. The other mixed entry is restriction from the line bundle on Z. In the last entry use the unit of the tensor product and H¹(k)=0.

The local resolution of R/(fm) comes by attaching R to the shifted Koszul resolution of m, since multiplication by f identifies m with fm. Its Ext dimensions into k are 1,3,3,1. Positive-degree products from the quotient E_x→k into Ext*(k,k) vanish: on first relations the comparison to k has the factor f, and the exterior algebra of k is generated in degree one. Starting at first Ext of E_x the usual exterior multiplication takes V to Λ²V to Λ³V, where V=T_pP³. In the opposite direction, restriction along k→E_x identifies Ext²(E_x,k) with Ext²(k,k), since a smooth divisor bundle has local projective dimension one.

The entries H(k,T),H(T,k),H(T,T) are 2,3,16. A map of the cohomology pair defining T has scalar bottom and a 3×3 matrix over End(E_L) on top. Its scalar matrix is forced to be that same scalar, since the three extension components are independent, and arbitrary matrix entries times the socle endomorphism of E_L are allowed. That endomorphism factors E_L→k→E_L and kills the three components by the preceding products. The nine lower entries Ext¹(E_L,k)^3 give the further square-zero kernel; thus the ordinary derived End has dimension 19, is local, and Hom⁻¹(T,T) has dimension three. For the mixed bulk entries one gets
```
H(D_x,T) = 3 max(1,h_xL),    H(E_x,T) = 5+3h_xL−3·1_(h_xL>0),
H(T,D_x) = 3h_Lx,            H(T,E_x) = 3(1+h_Lx).
```
Indeed the kernel controlling maps from a sheaf X to T is the kernel of W⊗Hom(X,E_L)→Ext²(X,k), along with the bottom Ext¹(X,k) and negative Hom from Hom(X,k). For X=E_x the map has rank three if there is a section of L/L_x nonzero at p and rank zero otherwise; a socle map gives zero. A divisor bundle has zero second Ext into k. All these inputs have amplitude at most one and the four-phase disk-normalized proper block is constant. The J coordinates of E_x are [D_x]+n and those of T are 3[E_L]−n.

## An upper triangular description on the blowup

In the normalized Cartan make the integral row-column basis changes E′_x=E_x−k and T′=T−3E_L, leaving the smooth marks and k unchanged. These are numerical basis changes only. The J classes of D_x and E′_x are the same class [D_x]; the point pair (k,T′) has classes n(1,−1). The resulting proper matrix has shape
```
H = [ A  U ],       H_p = [ 1 −1 ],       U = [ a  b ],
    [ 0 H_p]              [ 0  1 ]
```
where a is one on all smooth labels and zero on embedded labels. The column b vanishes on smooth labels and equals 3·1_(h_xL=0) on E′_x. In A all entries are the ordinary line Hom values h_xy, except D_x→E′_y which is h_xy−1_(h_xy>0). Thus A is upper unitriangular after any order refining nonzero twist differences and putting E′ before D at identical twists. Equivalently A is the ordinary Hom matrix of the line bundles π*L_x and π*L_y(−Exc) on the blowup π of D at p. Its numerical J map on both types is the pushforward to P³ of Rπ*(−⊗O(Exc)). The column a is also the Euler column into O_Exc, since the restrictions to the exceptional P¹ have degrees zero and one.

Put J_b for the bulk columns and write G for the P³ Beilinson matrix. Every entry of JᵗGJ is even: the point pairs trivially with all these torsion classes, and the surface-to-surface Euler value is the difference χ(O_D(c,d))−χ(O_D(c+2,d+2))=−2(c+d+4), where (c,d) is the line difference. Since H is unimodular, P=1−JH⁻¹JᵗG is invertible modulo two (use det(P)=det(H−JᵗGJ)/det(H)). In particular its generalized zero eigenspace over Q is zero. Apply the four-phase test from quadric-primitive.md. The point columns of a full reciprocal match imply both
```
J_b A⁻¹ [a b] = [n 0],
(J_b+n bᵗ) A⁻ᵗ [a b] = [n 0].
```
For example, in the preferred orientation P acts as the identity on n, G⁻¹Gᵗ sends n to −n, and the transformed point comparison reduces to multiplying the final two columns of JH⁻¹ by H_pᵗ. The opposite computation exchanges G,H with their transposes. This gives exactly the two displayed identities.

## The obstruction with at most three bulk labels

If J_b has rank at most two and its image contains n, all bulk labels have equal total bidegree. Indeed their classes modulo n depend affinely on their total bidegree with nonconstant slope and constant nonzero surface multiplicity. Two different total degrees therefore already span rank two modulo n. At equal total degree distinct twists are incomparable. Only matching E′,D pairs of identical bidegree have a nonidentity arrow, from E′ to D. Hence J_b A⁻¹a is the sum of the classes of the unmatched smooth labels: a matched pair cancels and an unmatched embedded label contributes zero. This is either zero or has positive surface multiplicity, never n.

It remains to consider precisely three labels and J_b of rank three, so J_b is injective. There must be a smooth label since a cannot vanish. If there is just one, then v=A⁻¹a and w=A⁻ᵗa are proportional by the two point equations. Their component at the unique smooth index is one, so they are equal. Their upper- and lower-triangular supports intersect only at that index, yielding v=a. This has positive surface multiplicity.

With two smooth labels there is a single embedded label, necessarily E_L, so b=0. Again v=w by injectivity. Write u,r,s for the entries of A at 12,13,23. If these are all zero then v=a is impossible. Otherwise the skew kernel of A−Aᵗ is spanned by (s,−r,u). Thus v is a nonzero scalar multiple of this vector. Zero surface multiplicity gives r=u+s, and A(s,−r,u)=(s,us−r,u) must be proportional to a. Since u,r,s≥0, the embedded label cannot be first or last. In the order D,E′,D one finds u=s=2,r=4. These Hom values force h of the first twist difference to be 3, h of the second to be 2, and h across both to be 4. Thus the first increment is two steps along a ruling, and the second is one step along that same ruling. But v=(1,−2,1) then has nonzero total-degree coefficient along the ruling. Its J image is not a point class. This finishes the obstruction.

## Strong collections of lifted line bundles

Suppose the bulk lines on the blowup form a strong collection, meaning that all their positive mutual Ext groups vanish. Then A in the preceding test is their Euler matrix. Denote by F the map on classes given by twisting by the exceptional curve Exc, pushing to D and then into P³. Put v for the integral linear combination with coefficient column A⁻¹a. Euler pairing with v agrees on each bulk line with Euler pairing into O_Exc. Thus C=[O_Exc]−v is right orthogonal to every bulk class. Since O_Exc(Exc)=O_P¹(−1) has zero derived global sections, the necessary identity F(v)=[k] would give F(C)=−[k].

The kernel of the map K₀(D)→K₀(P³) is generated integrally by δ=[O_D(−1,0)]−[O_D(0,−1)]: using the four ruling classes as a basis, their Hilbert polynomials against the ambient twists give this single primitive relation. Hence [Rπ_*(C(Exc))]=−[k]+mδ for an integer m. Pairing against any embedded mark of bidegree (u,v), the projection formula yields 0=−1+m(v−u), up to changing the sign used for δ. In particular m is nonzero. The difference between π_*C and π_*(C(Exc)) in K-theory is supported at p. Pairing π_*C with smooth bulk lines now shows that all their bidegrees have the same difference. There can be at most two distinct such smooth lines in a strong collection: a diagonal difference of at least two has nonvanishing reverse second cohomology.

For each smooth bidegree x and embedded bidegree y, strength also gives H¹(D,I_(p/D)⊗L_y L_x⁻¹)=0. Evaluation at p by global sections must be onto, so y dominates x componentwise. If no bidegree is shared, all embedded-to-smooth Hom entries vanish. Solving Av=a then uses only the at most two smooth labels. Their distinct total twists give different linear coefficients in the Hilbert polynomials of equal leading term. No combination of one or two such classes can push to the class of a point. If some h is shared, the column difference A(e_(D_h)−e_(E'_h)) equals a: every smooth row subtracts the dimension of sections vanishing at p from the full space of evaluating sections, and each embedded row gives zero. Its F image is zero since the two h classes have identical pushforward. Both cases contradict the point-column identity. Thus within this configuration a strong bulk of any size precludes either finite regular side. This argument allows an arbitrary incomplete strong collection.
