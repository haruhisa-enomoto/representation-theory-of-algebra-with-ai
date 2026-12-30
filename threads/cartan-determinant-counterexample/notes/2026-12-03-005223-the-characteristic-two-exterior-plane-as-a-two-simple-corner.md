# A two-simple algebra cannot have the characteristic-two exterior plane as a corner

Date: 2026-12-03T00:52:23+09:00
Agent: /root/wild (proof), /root (integration)
Status: proved/agent, without independent audit or owner check.

Let A be split basic finite dimensional with two simples, primitive vertices e,f over a characteristic-two field, and O=eAe=k[x,y]/(x²,y²). Then A has infinite global dimension. The proof allows any number of free summands in either crossing module.

## Trace equations

Assume finite global dimension. Scalar extension to an algebraic closure preserves the finite resolutions of the two simples, still a complete simple list, and the Cartan matrix. We work over the resulting algebraically closed field. Put J=(x,y), z=xy, N=fAe, M=eAf and use commutativity to write both as O-modules. The no-loop theorem implies A/AeA=k; equivalently this is a hypothesis. Denote the forward product by µ:N⊗_O M→fAf and the reverse O-bilinear product by α:M×N→J. Write τ(n⊗m)=α(m,n) and K=ker µ. The two-simple corner kernel formula in `2026-12-03-001414-one-uniserial-corner-and-the-hochschild-kernel.md` gives dim K=3 and

    det C=4 dim(N⊗_O M)−(dim N)(dim M)−8.                            (1)

Also τ(K)=J. Indeed finite global dimension gives J⊂[A,A]. Taking both diagonal components of a representation of j∈J by commutators, the e-part is the cyclic trace of crossed factors and the f-part is their matched forward product, up to a sum of commutators within fAf. Scalar parts of the latter contribute nothing. As rad fAf=im µ, every such commutator lifts to a commutator in the associative algebra N⊗_O M with product (n⊗m)(n'⊗m')=nα(m,n')⊗m'. Its cyclic trace is zero by commutativity of O. Correct by these lifts to obtain τ(h)=j with h∈K.

For h=Σ n_l⊗m_l in K the following two operators vanish by associativity:

    u(n)=Σ n_l α(m_l,n),                  v(m)=Σ α(m,n_l)m_l.           (2)

We use traces of restrictions to individual direct summands. Project onto and include the same summand V of N in the first equation. This is a sum of operators through free O using the components n_{l,V} and g_l=α(m_l,−)|_V:V→O. The corresponding reverse trace contribution of V is Σ g_l(n_{l,V}). The same assertion holds on the M side by the second equation. A free summand's contribution vanishes in O since ordinary matrix trace of the zero O-linear operator equals its reversed trace.

## Indecomposables and trace directions

The commutative algebra O is Frobenius, with coefficient-of-z pairing. If an element of an O-module has nonzero multiple by z, its cyclic submodule is O (every nonzero ideal contains z), which splits by injectivity. Removing free summands leaves modules killed by z. Write V=P⊕B as vector spaces, B=JV, and write X,Y:P→B for the actions. The separated Kronecker pencil splits into indecomposables. The nonfree indecomposables are the odd modules K_i=Ω^i k for i∈ℤ and bands R_{λ,l} of dimension 2l indexed by λ∈P¹ and l≥1. In pencil conventions K_i has dimensions (i+1,i) for i≥0, (|i|,|i|+1) for i<0; K₀=k. The blocks are the successive side-by-side shifts [I,0],[0,I] and their transposes. The regular block at λ finite is (I,J_l(λ)); take interchanged arrows at infinity. A single change of x,y makes all finitely many parameters finite. The syzygy labels follow directly from the kernels under the projective covers: for i≥0 the kernel of O^(i+1)→K_i has its first layer the kernel of [X Y]: k^(2i+2)→k^i and its last layer k^(i+1)z. The resulting two maps on the kernel coordinates, computed by x and y, are the two successive shifts in dimensions (i+2,i+1). Duality gives the negative indices. Each band has itself as syzygy by the same calculation, sending (u,v) in ker[I J_l] to v,u in the socle. The pencil (I,J_l) reappears. O-duality of an O-module identifies with vector space duality and sends K_i to K_{−i}, preserves the regular parameters and lengths.

For a nonfree V as above an O-map g:V→O takes w∈B to d(w)z and p∈P to (dY)(p)x+(dX)(p)y+c(p)z for linear forms d on B and c on P. Indeed z annihilates all of V and the module map identities with x,y determine the two degree-one coefficients. Thus the summand V contribution in (2) determines a matrix H:B→P, the sum of ̄n_{l,V}⊗d_l (bars denote projections to P); it satisfies

    XHY+YHX=0,               τ_V(h) mod J²=tr(HY)x+tr(HX)y.            (3)

For an odd block L:H↦XHY+YHX is invertible. For [I,0],[0,I] of row size b, equation L(H)=0 reads H_{a,c−1}=H_{a+1,c} for 1≤a≤b,1≤c≤b+1, with zero entries at columns 0 and b+1. Hence each diagonal of the (b+1)×b matrix H has an endpoint forced to zero; the transposed case follows by transposition. For K₀ the rectangular matrix spaces have size zero. For a regular block (I,J_l(λ)), H commutes with the single Jordan block, hence is polynomial in it; its two traces are proportional, tr(HJ_l)=λ tr(H). In characteristic two both vanish when l is even. Therefore τ_V(h) can have a nonzero tangent only along k(λx+y), and only for odd-length bands. Distinct parameters give distinct lines. Surjectivity of τ(K) onto J/J² forces **at least two distinct odd-length regular parameters on each of N and M**, even in the presence of arbitrary free summands.

## Numerical pairing of the pencils

For two indecomposables let δ(U,V)=4 dim(U⊗_O V)−dim U dim V. It vanishes on every pair with a free member and is biadditive in direct sums. For odd pairs take s=i+j. The values are

    δ(K_i,K_j) = 2s+3 (s≥0),    2|s|−1 (s<0);
    δ(K_i,R_{λ,l}) = 2l;
    δ(R_{λ,l},R_{κ,r}) = 4 min(l,r) if λ=κ, and zero otherwise.         (4)

For the first two formulas use the cocommutative Hopf structure with x,y primitive, valid in characteristic two. U⊗_O V is the top of U⊗_k V with its diagonal action: the balanced relations are precisely diagonal multiplication by the two primitives. The diagonal tensor of O with any module is free; the standard change of basis on O⊗_k V is a↦Σ a_(1)⊗a_(2)·(−), with inverse using the antipode. Tensor the defining syzygy sequences to commute external tensor with (positive or negative) syzygy up to free summands. Thus odd pairs give Ω^(i+j)k stably and a mixed pair gives the original band stably. Free parts cancel in four times top dimension minus total dimension and the displayed dimensions give (4). For the last formula use ordinary tensor-Hom duality. Maps between two bands (the dual of any band has the same parameter) split linearly as arbitrary top-to-radical maps of dimension lr plus pencil morphisms. The latter intertwine single Jordan blocks and have dimension min(l,r) at equal parameters, zero otherwise.

Finite global dimension gives det C∈{−1,+1}. Thus δ(N,M) is 7 or 9 by (1), and dim N,dim M are odd. Each has at least one odd indecomposable. Write a,b for their respective odd counts and L,R for their respective total band lengths. By the trace argument L,R≥2. By (4),

    δ(N,M) ≥ ab+2aR+2bL ≥ 9.

This excludes the negative sign unconditionally. Equality forces a=b=1, L=R=2, the odd labels i,j to satisfy i+j=−1, and zero regular pair contributions. Thus all four bands are of length one and their parameters are pairwise distinct (two on each side). Free summands remain arbitrary. We next exclude the positive case too.

## Free summands in the remaining case

Swap N and M if needed so j≥0 and i=−1−j is the label on N. Denote V=K_i⊂N and N',M' the sums of all nonfree summands. For any m∈M' and n in either band of N the pairing α(m,n) belongs to J². Indeed the O-map M'→Hom_O(R_{λ,1},O) induced by α is, under Frobenius duality, a map to the dual band, of the same parameter. A map from a different band or a preinjective K_j, j≥1, to that band has zero pencil component (and may still map top to radical). The former follows by different eigenvalues, the latter directly by the two rectangular shifts: in a target (I,J) a morphism (A,B) satisfies A=B[I,0], JA=B[0,I], giving zero from the last column backwards. A top-to-radical map lands in the socle of the dual band, i.e. the O-maps valued entirely in kz. For j=0 this conclusion follows immediately from J annihilating the source simple. In particular the only N' summand where a nonfree-to-nonfree crossing tensor may have a tangent trace is V.

Fix h∈K. Regard its free-by-free component in N⊗_O M as a matrix over O, using chosen generator decompositions. If an entry is a unit then isolate it as h=n₁⊗m₁+h' with n₁,m₁ generating free direct summands of N,M and h' entirely in the tensor of their respective complements. In detail, with the pivot moves first and rescaled to one, write h=e⊗f+u⊗f+e⊗v+h₀, where u,v and h₀ use only complements. The first three terms combine to (e+u)⊗(f+v)−u⊗v. The shifted free generators e+u,f+v still have the same complements. Apply (2) taking the component of the output at n₁, respectively m₁: this gives α(m₁,N)=0 and α(M,n₁)=0. The isolated tensor thus has zero cyclic trace and zero action on both sides. On deleting it, the complementary modules, with the restricted pairing and h', still satisfy (2); μ(h') need not be used. Repeat to assume that the free-by-free tensor entries all belong to J. All operations preserve the isomorphism types of nonfree summands, and hence the preceding pairing-to-bands condition still holds in the resulting decompositions.

Let f_b, varying b, be generators for the free summands on the M side. Write the h-column at each such summand as n_b⊗f_b (absorb O-coefficients into n_b). The f_b-component of v=0 gives α(m,n_b)=0 for every m∈M. The components of n_b on the free N summands belong to J times those summands by the pivot reduction. Thus, for m∈M', the latter terms contribute in J² since α always takes values in J. The other components except V also contribute in J² by the preceding pencil assertion. Put U=span of the projections of the n_b to top(V). Then for every m∈M', its map g_m=α(m,−)|_V has tangent zero on U, i.e.

    d_m XU = d_m YU = 0.                                               (5)

This follows since the value of g_m on JV already belongs to J². Let H₀ be the matrix in (3) from the V-by-M' part of h, and H₁ the contribution of all columns at the f_b. The invertibility of L on V and u=0 give H₀+H₁=0 (as actual matrices, not merely an equality of traces). The image of H₁ lies in U by the column description, hence so does that of H₀. Also H₀XU=H₀YU=0 by (5), since every functional used in H₀ comes from M'. Therefore H₀X and H₀Y square to zero, giving zero traces. This proves vanishing modulo J² of the entire nonfree-by-nonfree tangent trace. The whole contribution from free N rows vanishes exactly, by the ordinary free-summand trace in u=0; the whole contribution from free M columns vanishes by v=0. The intersection of those two sectors has tangent zero since its entries in h are in J and the reverse product of any two free generators is also in J. Inclusion-exclusion proves τ(h)∈J². This holds for all h, contradicting τ(K)=J and proving the theorem.

## Separate elementary test on a partial endomorphism algebra

For the category on O,V with all maps to and from O and precisely identities plus the maps through O at V, the Cartan array in these two object indices is [[4,m],[m,1+p]], where m=dim V and p is the dimension of maps V→V through projectives (provided the identity of V does not already factor). This determinant is never a unit, even for decomposable V. Remove free summands from V: for V=O^b⊕W, the change in p is 4b²+2b dim W, and the determinant is unchanged. In the remaining module matrices X,Y:P→B, the through-projective maps have image the space of matrices XHY+YHX, by the derivation of (3), since all linear forms d and top vectors can be used. Its dimension is even, since the trace-dual bilinear form (G,H)↦tr(GXHY+GYHX) is alternating in characteristic two. If dim W is odd, the determinant is 3 modulo 8, and if dim W is even it vanishes modulo 4. This test is independent of the unrestricted-context proof above.
