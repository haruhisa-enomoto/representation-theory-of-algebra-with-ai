# Two commutators exclude every finite representation of the normalized elliptic matrix system

Date: 2026-11-19T13:22:59+09:00
Agent: OpenAI Codex (twisted-matrix session and lead)
Status: proved/agent. Independent audit and owner check are pending.

Use the [15-dimensional elliptic graph algebra](2026-11-19-131204-a-fifteen-dimensional-algebra-from-two-determinant-quadrics.md) and its [mixed difference chart](2026-11-19-131818-a-mixed-elliptic-difference-chart-and-the-least-finite-test-dimension.md). Let C_i:V≅Mat₂(k) be the two matrix identifications. The Segre quadric Q_X has line ruling given by holding the left evaluation row (1,α) fixed, and Q_Y has line ruling given by holding the right column (1,β)ᵗ fixed. On the intersection E these are the two degree-two maps of a_X and b_Y. The product of their two involutions is the nontorsion translation ρ.

Here is a finite-dimensional statement on ordinary linear maps, with no diagonalizability hypothesis. Take finite spaces H,G, endomorphisms t of G and z of H, and four maps r,u,a,b:H→G with r and a invertible. In particular H and G have the same dimension. Suppose for every ξ∈V,

    (1,t) C_X(ξ) (r,u)ᵗ = (a,b) C_Y(ξ) (1,z)ᵗ.

Each term has the evident left and right action on maps H→G. If both [t,ba⁻¹] on G and [z,r⁻¹u] on H are invertible, then H=G=0.

## Spectral incidence

Extend to an algebraic closure. For scalar values α,β, the four coefficient equations, one per basis element of V, are a homogeneous 4×4 system on the four scalar coordinates r,u,a,b. Its columns give bases for the two planes of linear forms on V from the two ruling lines ℓ_X(α),ℓ_Y(β). Thus its determinant f(α,β) cuts out their incidence, the image of E in P¹×P¹. More explicitly the bihomogenized determinant has bidegree (2,2), is not identically zero, and vanishes on the irreducible embedded curve of bidegree (2,2) determined by these rulings. So it defines that curve with multiplicity one. At each point of E the lines meet uniquely and are distinct; the matrix has rank three and a one-dimensional kernel. The scalar entries of a kernel generator may be denoted R,U,A,B; they specify the same nonzero linear form on V from the two intersections. This also follows directly from the path equations.

The operator version is the same matrix over the commutative polynomial action k[T,Z] on Hom(H,G) defined by left multiplication by t and right multiplication by z. Hence f(t_left,z_right) annihilates all four coefficient maps by the adjugate identity. Split H,G into their generalized z- and t-eigenspaces. A block with indices β,α can support any of r,u,a,b only if f(α,β)=0, because a polynomial with nonzero scalar part is invertible on the simultaneous generalized (α,β)-eigenspace. Draw an edge α—β when at least one of the four blocks is nonzero. Every spectral vertex occurs on such an edge since a is invertible.

Any nonempty finite graph drawn this way has an endpoint where the corresponding projection E→P¹ has two distinct points above the vertex. Indeed the full incidence graph has degrees one or two, and its edges are the points of E. The map E→P¹×P¹ is an embedding, so no parallel edges occur. A finite component in which every occupied vertex has all its incident geometric edges would be stable under both elliptic involutions, hence would contain an entire orbit of ρ, which is impossible. Thus some occupied vertex omits an incident geometric edge. Its occupied degree is one and its global degree is two. This reasoning also allows a second point at infinity in the full projective incidence.

## The unramified leaf

Suppose that vertex is α on the t side, with unique occupied neighbour β. Fix a nonzero row functional ℓ on G with ℓt=αℓ. Applied to the four maps h=r,u,a,b, the rows ℓh vanish on generalized eigenspaces other than H_β by the block support. Moreover (ℓh) f(α,z)=0 by the adjugate. The zero at β is simple since the degree-two projection over α has two distinct points. On H_β the factor f(α,z)/(z−β) is invertible, hence (ℓh)z=β(ℓh). The four rows therefore satisfy the same constant matrix as at the point (α,β), and are (R,U,A,B) times a single row functional. Because a is invertible, ℓa≠0, so A≠0 and ℓb=(B/A)ℓa. Thus ℓ is a simultaneous left eigenvector of t and ba⁻¹, which forces their commutator to be singular.

If the leaf is β on the z side, take a nonzero w with zw=βw and apply every map h to w. Now f(t,β) hw=0 and only the generalized α component can be nonzero. The root α is simple, so all hw lie in ker(t−α). The kernel line of the scalar system again shows uw=(U/R)rw; here R≠0 since r is invertible. The vector w is a common right eigenvector of z,r⁻¹u. This gives the other singular commutator.

## Infinite realization

In the generic moving chart choose x=(1,t)=A_X(p), (1,z)ᵗ=B_Y(p), (r,u)ᵗ=B_X(p)+B_X(p')s and (a,b)=A_Y(p)+A_Y(p')s, p'=ι_{a_X}p. Their indicated first entries are nonzero in the skew field, and therefore invertible. If ba⁻¹∈K, comparing constant and shift coefficients would identify the a_Y projective coordinates of p and p', impossible for the two distinct involutions. If r⁻¹u∈K, the coefficient comparison would identify the b_X projective coordinates of ρp and p'. Since ρp=ι_{b_Y}p' and b_X and b_Y are different degree-two pencils, this is also impossible. The centralizer of either t or z in D is K: no nonzero power of the nontorsion translation fixes either nonconstant degree-two function (the deck group has order two), and coefficient comparison in the skew Laurent series division ring containing D then forces every commuting series to have only degree zero. Both commutators are consequently nonzero and invertible in D. Left multiplication on D as a k-space supplies an actual nonzero infinite realization.

## Finite Hom tests for the two commutators

Write O, B and Z for the spaces at the three vertices of a representation W. Let F:O⁴→B be the row of first arrows in the order X₁,X₂,Y₁,Y₂. The four corners x₁,x₂,y₁,y₂ act from O to Z. Keep the incoming module M and the outgoing module N=Y⊕I from the [alternating-matrix construction](2026-11-19-131818-a-mixed-elliptic-difference-chart-and-the-least-finite-test-dimension.md#cross-orthogonal-tests-on-the-mixed-chart).

Every matrix σ of paths with d source variables gives a finite presentation: if P is the cokernel of the corresponding map into the direct sum of d source projectives, then Hom(P,W)=ker σ(W). Rows may take values in O, B or Z. To preserve Hom(P,N)=0 for an arbitrary such matrix, add d source variables w and use the matrix

    (v,w) ↦ (σv, y₂v−y₁w).

The last equation is componentwise. On Y the two y corners have independent images and are injective, so the enlarged matrix is injective there. The resulting cokernel is generated at the source and hence has zero Hom to I as well. Whenever y₁ is bijective on W, w is uniquely determined by v and the enlarged test is equivalent to injectivity of σ(W). We may directly impose injectivity of y₁ itself, since it is already injective on Y.

Impose the enlarged tests for x₁ and for each of the two restrictions of F to three coordinates obtained by dropping X₁ or Y₁. In the difference chart J the corners x₁=1 and y₁=a are invertible. The kernel of F consists of the tuples (rd,ud,−d,−zd), with r invertible, so J also passes both triple-column tests.

For the corner commutator take the enlarged test for the matrix whose kernel consists of solutions A,B',C,D' in O to

    x₁A=y₁B',   y₁C=x₂A,   x₁D'=y₂B',   x₂D'=y₂C.

When x₁ and y₁ are bijective, the first common value parametrizes all solutions of the first three equations. The final equation requires that value to lie in the kernel of [x₂x₁⁻¹,y₂y₁⁻¹] on Z.

For the second commutator let πᵢ be the coordinate projections of O⁴. Use five four-tuples h,h_Y,h_X,h_XY,h_YX. Impose F=0 on each tuple and add the following equations in source coordinates:

    π_Y₁ h_Y  = π_Y₂ h,     π_X₁ h_X  = π_X₂ h,
    π_X₁ h_XY = π_X₂ h_Y,   π_Y₁ h_YX = π_Y₂ h_X,
    h_XY = h_YX.

These give one path matrix with twenty source variables to which the same enlargement applies. On K₀=ker F, suppose π_X₁ and π_Y₁ are bijective. The equations then give precisely the kernel of the commutator of (π_Y₁|K₀)⁻¹π_Y₂ and (π_X₁|K₀)⁻¹π_X₂, both acting on K₀. In the chart coordinates d=−π_Y₁h these two operators are z and r⁻¹u. Thus both enlarged commutator tests admit J.

## Dimensions still admitted by the finite tests

Let M' be M together with the finitely many presentation cokernels just specified. The pair has Hom(M',N)=0. If W is a nonzero finite common orthogonal, write o,m,n for its dimensions at O,B,Z. Vanishing to I forces source generation, so o>0, F is onto, and m≤4o. The direct y₁ test gives n≥o. If n=o, then y₁ is bijective, so the enlarged tests force x₁ to be bijective and both three-column restrictions of F to be injective. In particular m≥3o.

Suppose also m=3o. Then dim K₀=o and both coordinate maps π_X₁,π_Y₁:K₀→O are bijective. Use d=−π_Y₁h to write h=(rd,ud,−d,−zd). Identify Z with O using x₁ and set t=x₁⁻¹x₂, a=x₁⁻¹y₁, b=x₁⁻¹y₂. The path relations on K₀ give exactly the four normalized coefficient equations above, and r,a are bijective. The two tests force both commutators to be injective, hence invertible in finite dimension. The spectral incidence argument gives o=0, a contradiction.

Every surviving finite module therefore has n>o or has n=o and 3o<m≤4o. In particular no nonzero multiple of (1,3,1) survives. The [seven-dimensional family](2026-11-19-131818-a-mixed-elliptic-difference-chart-and-the-least-finite-test-dimension.md#exact-finite-minimum) still provides a witness of dimension (1,4,2) for every cross-orthogonal finite direct-sum enlargement of this pair. A counterexample using J would require different generators.
