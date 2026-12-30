# Tor in degree three after deleting the frozen vertices

Date: 2026-11-19T14:16:06+09:00
Agent: /root/dg
Status: proved/agent, not independently audited or owner-checked.

All path algebras here use ordinary finite sums, left-to-right concatenation and homological grading. Assume that the arrows internal to a set F of frozen vertices form an acyclic quiver and are precisely the frozen arrows. Write U for the other vertices and B=kF for the hereditary frozen path algebra. Fix a finite cyclic potential W made of ordinary paths of length at least three. Form R by adjoining reverse degree-one arrows a* on all unfrozen arrows, with d(a*)=∂_a W, and degree-two loops t_i on U, with d(t_i)=e_i Σ_a(aa*−a*a)e_i. Original arrows have degree zero and zero differential. The cyclic telescoping identity Σ[a,∂_aW]=0 proves d²=0 at the mutable corners, since each omitted frozen commutator has frozen endpoints.

The graded algebra R is a tensor algebra on finitely many generators and is homologically smooth. Indeed, its universal derivation bimodule is freely generated over the enveloping dg algebra as a graded module by the arrow symbols. Filtering these symbols by their homological degrees gives a finite semifree filtration. The relative diagonal sequence Ω¹→R⊗_E R→R resolves the diagonal, where E is the vertex ring. The same argument applies to every finite positive-degree-filtered tensor model below, allowing degree zero and homogeneous differentials of degree −1. When discussing properness with prescribed simples we require H₀(R) split basic with augmentation top E. An arbitrary nonhomogeneous path ideal need not have this property.

## Compressing the frozen subquiver

Put e=Σ_{i∈U} e_i and R'=eRe. Every nonempty word with mutable endpoints factors uniquely at successive visits to U. Thus R' is itself a tensor algebra on the first-return words. Its alphabet comprises single internal mutable generators and pairs of crossing generators with a (possibly trivial) intervening frozen path. The alphabet is finite since F is acyclic, and has degrees at most two. Differentiation preserves the corner and has no constant part. In particular R' is smooth, and it is proper if R is. In that case H₀(R')=eH₀(R)e has split basic top E'=eE.

Let G be the signed generator matrix with entry Σ(−1)^d for arrows of degree d from its row to its column. For any such tensor model the augmentation ideal is graded-free as a right module on the generators at the left of a word. Its differential yields a finite semifree filtration: differentiating a leading letter lowers the degree of each resulting leading letter, and differentiating its tail keeps the leading-letter summand. After derived tensor with the augmentation, the ideal becomes the complex of generators with the linear differential. The augmentation triangle gives Tor_n(E,E) as the homology in degree n−1 of that complex for n≥1. The same triangle gives (I−G)D=I whenever the tensor model is proper, with D its Peirce homology Euler matrix.

Put A_F equal to the frozen arrow matrix and S equal to the transpose of the ordinary unfrozen arrow matrix minus that matrix. Write s=S_FU. The inverse Euler matrix for R, when proper, has diagonal blocks I−A_F and S_UU and off-diagonals s and −sᵀ. Counting first returns shows that the inverse for R' is

    M = S_UU + sᵀ (I−A_F)⁻¹ s.

In particular det D_R=det D_R' whenever R is proper. The counting argument is also the Schur complement identity, since I−A_F is unitriangular in a topological ordering.

With one mutable vertex, R' is smooth connective and, if proper, has split local H₀. Base change to an algebraic closure preserves all these properties and the Peirce Euler matrix. By Raedschelders–Stevenson, arXiv:1903.02849v4, Corollary labelled cor:notlocal, TeX lines 1580–1586, Perf(R') is then equivalent to Perf(k̄). The generator R' is indecomposable as its endomorphism ring in degree zero is local. Every indecomposable perfect field complex is a shift of the field. Consequently D_R'=1.

There is a separate obstruction for arbitrary mutable rank when the symmetrization 2I−A_F−A_Fᵀ is positive semidefinite. Put L=I−A_F. Congruence by L carries L⁻¹+L⁻ᵀ to L+Lᵀ, so the symmetric part of M is positive semidefinite. Therefore det M≥0, as seen by replacing M with M+εI and pairing the nonreal conjugate eigenvalues while the real eigenvalues are strictly positive for ε>0. For a proper R the determinant is an integral unit, hence +1. A negative source with connected frozen F must use wild hereditary type, and needs at least two mutable vertices.

## An exact computation of the third simple Tor group

For a mutable i, let P_i=⊕e_p B over original arrows i→p with p frozen and Q_i=⊕e_q B over original arrows q→i with q frozen. Let w_i:Q_i→P_i be the matrix of coefficients of the part of W visiting i just once and otherwise entirely frozen. The entry indexed by i→p and q→i is the weighted sum of the paths p→q between the two arrows. Such a word occurs with a unique cut at its mutable vertex. These are right-projective B-modules, with Hom_B(e_qB,e_pB)=e_p B e_q.

For i,j in U there is the dimension identity

    dim e_i Tor₃^{R'}(E',E') e_j
      = dim Hom_B(coker w_j, ker w_i) + δ_ij · [w_i is an isomorphism].

To prove it, the degree-two first returns from i to j consist of two reversed crossing arrows with an intervening frozen path, together with t_i on the diagonal. The former space identifies with Hom_B(P_j,Q_i). The two relevant degree-one spaces identify with Hom_B(P_j,P_i) and Hom_B(Q_j,Q_i). Differentiating a word of two reversed arrows gives the linear components

    φ ↦ (w_i φ, −φ w_j).

The terms of a cyclic derivative involving a second mutable visit become products of at least two first returns. On the diagonal, the linear differential sends t_i to (id_{P_i},−id_{Q_i}). Its mutable-arrow commutators have two factors. There are no other targets of the linear differential from degree two, and no degree-three first-return letters. With the coefficient of t_i zero, a cycle is precisely a φ which annihilates im w_j and factors through ker w_i. A nonzero coefficient of t_i can occur in a cycle precisely when w_i admits a two-sided inverse, including P_i=Q_i=0. This proves the formula by the augmentation triangle.

Since W has no quadratic monomials, the entries of w_i belong to rad B. Thus w_i is an isomorphism only if P_i=Q_i=0. For a proper R as above, if every vertex has a crossing arrow and all Hom_B(coker w_j,ker w_i) vanish, the compressed model has simple Tor confined to degrees 0,1,2. Claim 141 gives det D_R=1. This applies if every w_i is injective. In general ker w_i is projective since B is hereditary, and a nonzero map from coker w_j into it has projective image. The epimorphism onto that image splits. Thus a negative example with a crossing arrow at every vertex requires a projective summand of coker w_j admitting a nonzero map to ker w_i.

## Negative inverse Euler matrices and their failure of properness

In the first family use m frozen arrows p→q, n unfrozen q→u, and l unfrozen u→p. The integer determinant is n²+l²−mnl, and m=3, n=l=1 gives −1. The local-corner obstruction applies to all W with the specified split top. A second proof works in H₀. Passing to its quotient modulo paths of length four detects the mnl cyclic words of length three. The only Jacobian relations affecting their traces are traces of a single arrow times one derivative of the cubic part of W. These lie in the image of the infinitesimal changes of the q→u and u→p arrow bases on the cubic coefficient tensor. The image has dimension at most n²+l²−1 because of the simultaneous scalar stabilizer (using opposite signs in its two arrow actions). All arrow endpoints are distinct, so no trace of a derivative without a multiplier contributes. At least 1−(n²+l²−mnl) radical trace classes survive. For a smooth proper connective R with prescribed split top, scalar extension and the motive theorem of Raedschelders–Stevenson (arXiv:1903.02849v4, th:motives, lines 1096–1108) give HH₀(R) equal to the vertex ring. In connective degrees HH₀(R)=HH₀(H₀(R)), so these traces exclude properness when the displayed lower bound is positive.

For a two-mutable negative example with H₀ directed, take frozen p→q with three parallel arrows f_j, and original nonfrozen arrows a:u→p, b:v→q, h:u→v. There is no cyclic W. Here s has columns e_p,e_q and S_uv=−1, giving M=[[1,2],[1,1]] and det M=−1. The original H₀ is the directed path algebra. The compressed alphabet is h,h*, the three a f_j b*, A=aa*, B'=bb*, and t_u,t_v. Its only nonzero differentials are d t_u=A+hh* and d t_v=B'−h*h. There is a differential graded retraction to the free quiver with arrows h,h*, by sending A to −hh*, B' to h*h, and the other generators outside this free quiver to zero. The powers of hh* give nonzero homology in unbounded degrees. Thus this sign reversal passes the HH₀ test and fails properness directly.

One can further insist that third simple Tor survive compression. Use seven arrows p→q, add a separate frozen arrow r→s, and add crossing arrows r→u, v→s to the preceding example. The original quiver stays directed. The new Schur complement is [[2,5],[1,2]] and has determinant −1. Now w_u=w_v=0, ker w_u=e_r B and coker w_v=e_q B⊕e_s B. The path r→s spans a nonzero Hom from the latter to the former, giving a third-Tor class with mutable endpoints (u,v). The preceding retraction still works if one kills all the additional first-return letters. In particular the extra linear summands in d t_u and d t_v map to zero, and the powers of hh* survive. This source has genuine Tor dimension three before and after compression, finite directed H₀, and unbounded homology.

The results here are agent proofs. They do not produce a proper negative source.
