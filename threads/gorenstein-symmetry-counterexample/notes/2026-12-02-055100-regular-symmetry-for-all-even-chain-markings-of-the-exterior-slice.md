# Finite Gorenstein symmetry for arbitrary markings in the even chain family

Date: 2026-12-02T05:51:00+09:00
Agent: Codex (finite_side)
Status: proved/agent. Independent proof review and owner check pending.

Use the length-nine rational exterior cover R of the [three-layer slice construction](2026-12-02-052300-isolated-infinite-injectives-at-an-exterior-beilinson-slice.md). Its vertices are (i,w)∈Z/9×Z/2, with arrows x,y,z of grades (1,0),(1,1),(−2,1), respectively, exterior anticommutation, and all squares zero. Let D denote the covered exterior subalgebra on y,z and write b=yz. A point U_i on parity zero is the quotient of the projective at (i,0) by x. The marked chain M_i^h has h D-free blocks U_i,U_(i+2),…,U_(i+2h−2), with x carrying each block generator onto the b-socle of the next. The last generator maps to zero. In particular M_i^1=U_i and M_i^2 is the translated almost-split middle term.

**Theorem.** For any nonempty finite list of these chains, of any lengths h, set G=R⊕(sum of the listed chains). The ordinary algebra E=End_R(G) satisfies Gorenstein symmetry. Either regular dimension can be infinite. If H is the largest marked length, all minimal relative syzygies arising in the right-injective tests have nonprojective indecomposable chain summands of length at most 4H+8. The same bound holds after dualizing. This is a uniform bound on iterated kernels, not on the number of steps to termination.

## Chain coordinates and ordinary syzygies

Divide the even vertex label i by 2 modulo nine, so the ordinary syzygy shift on the starting label is ε=5. Let [a,b₀] denote the uniserial chain with successive free generators at a,a+1,…,b₀ in these coordinates, with the positions reduced modulo nine. Its physical starting label is 2a. Intervals differing by a simultaneous translation by nine give the same ordinary module. Write F_A for the ordinary linear map taking successive generators to the next and the last to zero. On module A, right multiplication by x on these generators is F_A times the exterior element b. On other vectors this action obeys the exterior signs. Each chain is thin as an interval on the integer line, even when vertices repeat on the circle.

The projective cover P_B of a chain B has a lift p_j for each D-generator of B. As D-basis it has p_j and q_j=p_j x. A D-basis of ΩB is q'_j=q_j−p_(j+1)b, omitting the second term at the end, since q_j maps to the b-multiple of the next target generator. Multiplication by x takes q'_j to −q'_(j+1)b. Rescaling alternate blocks shows Ω[a,b₀]=[a+ε,b₀+ε]. Thus τ=Ω² also preserves the length. Here τ=Ω² since the covered algebra R is symmetric.

## The maps in a right approximation

On the D-generators of any two chains A,B, an R-map has matrix φ+bψ: even parity leaves no monomials other than 1,b in D. The scalar term φ is a map of the nilpotent linear representations F_A,F_B; ψ is unrestricted subject to its cyclic degree. A projective factorization factors through the cover P_B→B. Its scalar matrix is zero and its b-matrix belongs exactly to the space F_B k+k F_A with the appropriate shifts on k. To see this, lift a source generator to a sum of p_j,q_j with even D-coefficients. The constant p_j coefficient must vanish by comparing the q_j constant terms after multiplication by x. The b-coefficient of p_j is the constant q_j coefficient applied to the next source generator. Applying the cover adds F_B times the constant q_j coefficients to these p_j terms. Conversely any k gives such a lift. This description is valid for arbitrary column multiplicities; the final q_j b terms map to zero.

Fix a nonmarked target B=[a,b₀] of length h and one marked source A=[s,t] of length m≤H. Use all translates of [s,t] by nine as needed.

- A basis of scalar maps consists of the interval maps beginning at a position s in the target and following its chain through b₀. The inequalities are a≤s≤b₀≤t. Their images are suffixes. This follows by choosing the image of the source generator in ker F_B^m and following its iterates.
- Modulo projectives a basis of the b-maps can be chosen supported solely on the final source generator, with its image b times the target generator at j. The conditions are a≤j≤b₀, j−a<m, and j≡t+ε modulo nine. Indeed the relations F_B k+k F_A move every component successively to the last source block, where the remaining ambiguity is im F_B^m. Thus j lies among the first m target blocks. A representative with target j can be unrolled by imposing t=j+ε−1, since 2ε≡1 modulo nine.

Use a separate source copy for each scalar basis vector and for each b-basis vector, and add the projective cover of B. This gives a surjective right add(G)-approximation, since it covers the stable Hom from every proper mark and projectives lift. Nonminimal copies can later be deleted. In what follows a projective direct summand of the kernel can be discarded.

## Reduction of the kernel

Here is the explicit linear reduction used in both length estimates. Sum the scalar maps into φ:A_top→B and the b-maps into ψ:A_cross→B; the two source sums are disjoint. On D-free generators the kernel of the full approximation has the domain blocks and the shifted projective-cover kernel blocks q'_j. Represent a domain generator u by (u,−lift f(u)). In these coordinates the constant term of its x-matrix is the map −φ from the domain blocks to the shifted target. The b-term acts by F on domain blocks, by −F_B on the shifted target, and by −ψ from the cross blocks to the shifted target. These formulas follow by multiplying by x; φ F_A=F_B φ cancels the p_j b terms. Changing the sign of the interval maps has no effect on lengths.

A nonzero scalar pivot and its image split off a projective R-pair. More explicitly the constant matrix d₀ has square zero. Choose a basis splitting im d₀ off ker d₀. Each complementary vector and its x-image span a D-free projective pair. Quotienting by these pairs leaves a b-matrix on ker d₀/im d₀ induced by the original b-term, since b²=0 and the b-term anticommutes with d₀. This proves that the reduced linear representation of the kernel consists of

    ker φ  ⊕  (A_cross with a link ψ into (coker φ) shifted by ε).

The ker φ part carries its restricted F and has nilpotence index at most H. In the second part the shifted coker φ is a subrepresentation and the quotient is A_cross. Consequently the nilpotence index of that part is at most h+H. Because each link has a definite starting and ending cyclic grade, choosing homogeneous bases in the kernels of powers gives a decomposition into ordinary intervals. In particular all new lengths are at most h+H for every h. In this argument relative syzygies from a nonminimal approximation contain the minimal relative syzygy as a direct summand, with the redundant add(G)-terms. A bound for the constructed kernel therefore applies to the minimal one.

## One long interval and its two endpoints

Let the periodic set of marked intervals consist of all integer translates by nine of every chosen interval. Define an integer map

    F(x)=min{s:[s,t] is marked and s≤x≤t}−1  if any interval covers x,
    F(x)=x                                      otherwise.

This F is nondecreasing and satisfies F(x+9)=F(x)+9. To check monotonicity, the intervals covering x+1 either already covered x or start at x+1.

Suppose h>3H. Then all marked intervals covering b₀ start inside the target, and the largest suffix removed by φ starts at F(b₀)+1. If no mark covers b₀ this also gives the correct unchanged endpoint. Thus the shifted coker φ is the interval C=[a+ε,F(b₀)+ε] and has length at least h−H>2H. None of the permitted j in a cross map is removed by truncating this distant suffix.

In the linear representation of the kernel, each cross interval has its last vector linked to the vector of C at t+1=j+ε. The possible source intervals are exactly the marked intervals [s,t] covering a+ε−1. Indeed j=t−ε+1, so j≥a is equivalent to t≥a+ε−1 and j<a+m is equivalent to s≤a+ε−1. These inequalities also put j inside the surviving prefix. Distinct admissible integer lifts are represented separately.

The resulting linear representation can be read on the integer line. Its base interval C is supplemented by intervals entering it at a position among its first H vectors; the entering interval has length at most H. Exactly one indecomposable interval reaches the far right end of C. Its starting position is the least starting position of the attached intervals, or the original start of C if none is attached. To prove this, sufficiently far to the right there is a unique basis vector in each position and the arrows are isomorphisms between those one-dimensional spaces. A vector at the earliest start follows the arrows nontrivially to this tail. Interval decomposition of this finite linear chain therefore identifies the one tail summand and its starting position. The other summands live in the prefix window [a+ε−H,a+ε+H−1], of length 2H. This linear decomposition remains a direct sum decomposition on reducing its position labels modulo nine. Together with ker φ, this proves that the only possible summand of length greater than 2H has endpoints

    a'=F(a−1+ε)+1,       b₀'=F(b₀)+ε.

If the displayed summand has length at most 2H, all summands have this bound.

Let δ(x)=F(x)+ε. Along any consecutive series of long successors, both b₀ and a−1+ε iterate by the same monotone map δ. Since δ commutes with translation by nine, if r≤l+9k then δⁿ(r)≤δⁿ(l)+9k for every n≥0. The successor length at any such step is therefore at most its initial length plus eight, by taking k=ceil((h−ε)/9). A step from an interval of length at most 3H gives only intervals of length at most 4H by the general h+H bound. A jump off the distinguished long summand gives length at most 2H. The starting τ-mark length is at most H. Restarting the bound after each such short step proves the uniform 4H+8 estimate on every branch.

The opposite algebra R^op is identified with R by reversing paths and negating vertex labels. Duality sends an even chain to an even chain of the same length: the D-dual of each free block is another free block, and the transposed linking matrix reverses the block order. Nonzero scalar signs may be absorbed by rescaling that chain. The same length bound thus applies to the dual list.

## Why a length bound implies regular symmetry here

We use the following elementary module-theoretic fact. Suppose that id(A_A)=d is finite and the indecomposable summands of all syzygies of a finite right injective I range over finitely many types. Then pd I≤d. Here is a proof, included because a finite ordinary Ω-orbit over the host would not by itself establish symmetry.

If Ext¹_A(T,A)=0, Ω induces a bijection on stable map spaces from T to any Y. To prove surjectivity extend a map ΩT→ΩY, followed by the inclusion into the projective cover of Y, across the projective cover of T. The extension exists by Ext¹_A(T,A)=0 and induces a map T→Y. For injectivity, if the restriction of a chosen lift factors through a projective P, the corresponding map ΩT→P extends across the cover of T. Subtract that lifted factorization; the remaining lift vanishes on ΩT and the original T→Y factors through a projective. Also the minimal syzygy ΩT cannot have a nonzero projective summand: Ext¹_A(T,P)=0 would extend the projection onto that summand across the cover, splitting off a redundant source summand.

Take the finite set of indecomposable nonprojective summands occurring in ΩⁿI with n≥d. Each such T has Ext¹(T,A)=0, by the bound on the right injective dimension of A. Stable full faithfulness implies ΩT is indecomposable and nonprojective: its stable endomorphism ring is still nonzero local, and it has no projective direct summand. The same full faithfulness shows Ω is injective on this finite set of ordinary isomorphism classes and therefore permutes it. If ΩᵈI were nonzero in the stable category, its stable identity would give a nonzero stable map Ω^(r+d)I→ΩᵈI for arbitrarily large positive multiples r of the period of that permutation. Taking r>d and using stable full faithfulness d times gives a nonzero stable map ΩʳI→I. Every such map factors through the projective module containing ΩʳI, because I is injective. This contradiction proves pd I≤d.

Apply the fact to E. The old right injectives indexed by projective R-summands are E-projective, and each proper marked injective has second E-syzygy Hom_R(G,τM), up to projectives. Subsequent E-syzygies are obtained by applying Hom_R(G,−) to the minimal right add(G)-approximation kernels. By the bound just proved these lie in the additive closure of projectives and at most 9(4H+8) different nonprojective chain modules. Thus the right E-injectives have finite syzygy type. Applying the same argument to the opposite E gives finite syzygy type for its right injectives too. If one regular dimension is finite, the fact applied in the appropriate orientation forces the other to be finite. This proves the theorem without assuming that finite numbers of types alone make any particular relative resolution terminate.

## Other circumferences

The same exclusion holds for the covers with physical cyclic length L=3m, including even L, still with auxiliary parity zero for all free generators. One can keep the physical integer label instead of dividing by two. Each interval [a,b₀] then runs through a,a+2,…,b₀; its length is (b₀−a)/2+1. Include all integer translates by L of all marked intervals. On each parity lattice put F(x)=min{s: a marked arithmetic interval starting at s contains x}−2, or x if no interval contains x. This F is order-preserving on each parity lattice and commutes with translation by the even period P=2L. It satisfies x−2H≤F(x)≤x. Set δ(x)=F(x)+1, switching the parity lattices.

For long intervals the same scalar-image proof gives right endpoint F(b₀)+1. A cross class from last source position t to a target socle in block j satisfies t=j−1 physically. In the shifted target its link reaches j+1=t+2. The possible cross intervals are now exactly the ones on the opposite parity lattice covering a−1. The new start is F(a−1)+2. Hence, in physical labels, r=b₀ and l=a−1 both iterate by δ. They have opposite parity, so compare r with δ(l) on its own parity lattice. For k=ceil((r−δ(l))/P), monotonicity on each parity and periodicity give

    δⁿ(r)≤δⁿ⁺¹(l)+kP≤δⁿ(l)+1+kP.

The initial choice of k and δ(l)≥l−2H+1 bound the new physical separation by r−l+2H+P. Thus the new length during a long run is at most its initial length plus H+L. The same short-target estimate h+H and prefix estimate 2H apply. A bound valid for every circumference is 5H+L. For L=9 the sharper 4H+8 bound above suffices. The symmetry argument is unchanged.
