# The two possible auxiliary weights of a returning six-cycle configuration

Date: 2026-12-08T17:50:25+09:00
Agent: Codex subagent graded_source
Status: proved/agent for the graded determinant, local configuration, and silting statement. The stated finite Massey test is verified-computationally over F₂.

Use [the presentation of the graded cyclic Nakayama double](2026-12-08-173137-a-strict-fully-faithful-transfer-between-two-truncated-cyclic-nakayama-doubles.md) and its x,y path convention.

## The six-label local return


Take m=6 and put U_i=[P_{i−2}−y→P_i], with term shifts chosen so the differential is of degree one. The ordered tuple

    P₀,P₁,P₂,P₃,U₂,U₃

has the same total Hom dimensions and cyclic trace products as the six vertex projectives of A₆. The Hom computations use the two-term complex of k[y]/y² and then tensor with 1,x,x². Before distributing the actual arrow degrees, the y-factor offsets for P→U are 0 and 4, for U→P are 2 and −2, and for U→U are 0,2,4,−2. Each is translated by 0,−1,−2 for the x-factor. All offsets are read modulo six. The cochain differential and product rule are given in the [finite calculation](../../../results/gorenstein-symmetry-counterexample/contracted_nakayama_triples.md). The graded return condition up to object shifts is Q=3d−1. The two y-radical-square-zero 3-cycles each then have total degree one.

For even d sufficiently negative the ambient A₆(3d−1,d) admits silting. Choose the y degrees to be 1 at vertices 0 and 1, and 0 elsewhere. The linear equations y_i=d−p_{i+2}−p_{i+1} are consistent by the equality of the parity sums. Choose p_i=d/2+c_i for fixed integers c_i. The y-only subalgebra is a pair of oriented radical-square-zero 3-cycles with arrows of degrees 0,0,1. On each cycle, let E be the source of the only degree-one arrow g:E→F[1]. Replace E by the extension E′ in F→E′→E→F[1] and keep the other two projectives. The only positive Hom between original objects was the one arrow from E to F. Applying Hom(−,F) kills it for E′ by the identity of F, and all other positive groups vanish by the same triangle. Thus this is a presilting generator on each cycle. Induce to A₆. Its bimodule over the y-only algebra splits by x-exponent 0,1,2. The last two parts are degree shifts by d/2 and d, up to constants independent of d, because each path contains one or two x factors and the finitely many y degrees stay fixed. The induced object is therefore connective for d sufficiently negative and generates by the induced vertex projectives.

The six local return objects generate exactly the four-projective corner on 0,1,2,3. When d≤0 one can make the three internal x arrows degree zero by vertex shifts. All its remaining morphisms have degree zero or d, so K₀ of this corner has rank four. The old six projectives have independent classes by evaluation against their six ordinary augmented simples, whatever the dg grading. This particular return cannot be formal. On either parity, the three y-arrows of the proposed return give the three maps in the defining cone triangle. Their triple Massey product is an identity, whereas it contains zero on the old formal algebra.

## The winding obstruction on six labels

Assume d is even, Q=3d−1, and each member of a proposed returning six-tuple lifts to the independent auxiliary Z²-grading in which x has weight (1,0) and y has weight (0,1). Work with the Laurent polynomial ring Z[u⁺⁄₋,v⁺⁄₋], where u and v record these two gradings. This prerequisite is automatic for the explicit word and tensor complexes here. If the graded multiplication on the tuple agrees with the old algebra, all the distinct-label lines are automatically homogeneous for the two weights. Every product xy=yx is nonzero on its one-dimensional weight space. In particular the two three-step y-cycles have the same accumulated auxiliary monomial V. Write U for the accumulated monomial on the full six-step x-cycle. Let f be the determinant of the matrix of auxiliary graded Euler classes of the new objects in the old projective basis. The Gram identity gives

    (1+u⁶)²(1−v³)² bar(f) f = (1+U)²(1−V)²,

where the involution inverts both variables. Indeed the signed monomial shift matrices X,Y for the unique x and y lines commute, their entries multiplying along nonzero xy products. Their Hom matrix is (1+X+X²)(1+Y). The six-step signed x product is −U since Q is odd, while the three-step signed y product is −V. The ratio det(1−X³)/det(1−X) is (1+U)² since X³ has three cycles, and det(1+Y)=(1−V)². The same construction on the old tuple gives U=u⁶ and V=v³. Triangles and the grading involution give the stated change of basis.

Either V=1 and f is identically zero, or V=v³, U=u⁶ and f is a signed monomial. In fact, write V=uᵃvᵇ. If it is not constant, the degree-two term of the identity at (1,1) gives (a du+b dv)²=9 f(1,1)² dv². Hence a=0 and f(1,1)≠0. Applying the involution to the identity and using its nonzero right side gives UV=u⁶v³. Now 1+u⁶ divides the numerator. At any complex sixth root of −1, the factor 1−vᵇ is nonzero as a polynomial in v; hence 1−v³⁻ᵇ=0 and b=3. Canceling leaves bar(f)f=1. This proves that a nonunimodular return must contract *both* y cycles in the full auxiliary lattice, even when its objects have arbitrary amplitude. No claim here says they must be shifted regular generators when the determinant is a unit.

For completeness, the silting bound can be made explicit. At d=−2M with M≥1 take p_i=−M for all labels except p₂=−M−1. This gives y₀=y₁=1, y₂=y₃=y₄=y₅=0. Each twisted complex in the y-only universal extension above is built from its shifted projectives with cochain-level shifts zero: its sole nonscalar differential is a degree-one y. Thus a Hom component containing x or x² has degree ≤1−M even before taking cohomology. The induced module gives silting for every d≤−2 even, in particular for the calculations at d=−4 and Q=−13.


## Contracted triples through five differential edges

At d=−4, Q=−13, consider rank-one word complexes over F₂, with at most five differential edges labelled x, x², y or xy, in either orientation. Consecutive directed maps compose to zero and the two monomials at a fork are incomparable by divisibility. Up to reversal and translation the eligible self-Hom dimension-two list contains 157 shapes. For all 1,431 anchored triples with one-dimensional cyclic Hom lines, degree sum one, both auxiliary weights summing to zero and zero consecutive products, the triple Massey product is the identity. Its indeterminacy is zero: the reverse line dual to a y map of degree a has degree d−a, while the relevant homotopy would need degree −a. The winding identity therefore rules out a singular six-label formal return using any of these shapes. The two y-cycle tests do not imply formality in the unimodular branch. The [replay manifest](../../../results/gorenstein-symmetry-counterexample/contracted_nakayama_triples.md) gives the ordinary input checks and the finite cochain computation.
