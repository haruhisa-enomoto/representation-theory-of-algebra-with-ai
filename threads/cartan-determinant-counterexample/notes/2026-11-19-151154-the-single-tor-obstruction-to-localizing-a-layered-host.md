# A finite ordinary host for simultaneous localization of projectives

Date: 2026-11-19T15:11:54+09:00
Agent: /root/endomorphism
Status: proved/agent, not independently audited or owner-checked.

All claims hold over any field. Matrix entries count e_u A e_v, and right modules and path multiplication in traversal order are used throughout.

## The tensor of the relative differential modules

Let A be a finite-dimensional split basic algebra with split vertex algebra E. Fix l≥2 unital subalgebras B₀,...,B_{l−1} containing the same E, with B_i/rad B_i=E. Assume that the B_i have finite global dimension and A is projective on both sides over each B_i. Build the ordinary upper triangular matrix algebra H with diagonal B_i and every strict upper entry A, using multiplication in A. Its global dimension is finite by induction on the number of diagonal blocks: in a triangular ring with finite-global-dimension diagonals, the simples in the upper row have finite projective resolutions by induction of diagonal projectives and resolution of the finite bottom-row kernels. This last argument does not require A to be flat.

The inclusion H→M_l(A) makes all connecting copies of 1 into isomorphisms of projectives, with the matrix-unit reverse maps as their inverses. Up to matrix Morita equivalence its two-sided derived tensor with itself has a single possible positive homology group:

    Tor_p^H(constant A,constant A) = 0       for 0<p≠l−1,
    Tor_{l−1}^H(constant A,constant A)
       = K₀⊗_A ... ⊗_A K_{l−1},              K_i=ker(A⊗_{B_i}A→A).

The degree-zero tensor is A under multiplication. The constants are the right and left A-valued row and column modules, respectively. The full matrix multiplication map M_l(A)⊗_H M_l(A)→M_l(A) is therefore an isomorphism, even if the positive group survives. With at least three layers the localization at the identity arrows actually presents M_l(A) up to Morita equivalence: after identifying the layers, commuting with the identity copies identifies the various labels for every a∈A, and composing two strict upper arrows imposes ab. With more layers all neighboring two-step intervals give the same identifications. For two layers arbitrary products need not be imposed by these arrows alone; the Tor statement uses the displayed ring map.

For the proof use the bar resolution relative to ∏B_i. Its normalized terms for a pair of constant modules are indexed by increasing sequences i₀<...<i_p. Each summand is the ordered tensor

    A⊗_{B_{i₀}}A⊗_{B_{i₁}} ... ⊗_{B_{i_p}} A.

The differential is the alternating sum deleting one cut by multiplication. This computes derived Tor: the standard relative bar resolves the right constant, and all its induced right H-terms are projective. Each preceding balanced tensor is right projective over the next B_i, by iterating that tensoring a direct summand of a right free module with A is a direct summand of copies of A. Augment by multiplication to A. With the final A in degree zero and all bar degrees shifted by one this is the ordinary tensor over A of the l two-term complexes [A⊗_{B_i}A→A] in degrees 1,0. Each has homology K_i in degree one only. Its terms and K_i are projective over A on both sides (multiplication splits separately on both sides). Therefore the augmentation complex has only the displayed tensor homology in degree l. This proves the assertion.

In particular the ring map is homological exactly when this ordered tensor is zero. In that case restriction to H is fully faithful on derived categories: derived induction followed on a restricted module by its counit is an isomorphism by the multiplication quasi-isomorphism and associativity. Thus every A-module has projective dimension at most gldim H. For arithmetic let C=[A], C_i=[B_i], and put N_i=C C_i^{-1}−I. These are nonnegative integer matrices: e_u A as right B_i module contains an e_u B_i projective summand on the element e_u, extended to a projective decomposition by a basis of the other simple tops (the e_u coordinate survives the top since rad B_i⊂rad A). Hence e_u(A/B_i) is right projective of multiplicities (N_i)_{uv}. Moreover K_i is isomorphic to (A/B_i)⊗_{B_i} A as a right A-module on each old left idempotent slice. This follows by splitting multiplication by the e_u⊗− section and quotienting the source by the subspace e_u B_i⊗_{B_i} A. Its right multiplicity matrix is N_i, so the precise obstruction is

    N₀ N₁ ... N_{l−1}≠0,    with Peirce matrix of top Tor (N₀...N_{l−1}) C.

## A two-layer barrier from explicit cones

For l=2 suppose B₀∩B₁=E. A zero top Tor group implies that the directed graph of the E-bimodule W=A/(B₀+B₁) is acyclic. In particular a finite-global-dimension sign change obtained by this homological ring map is impossible when B₀ and B₁ have determinant +1. This statement puts no restriction on the lengths of the ordinary relations in A or on the global dimensions of B₀ and B₁.

Let P_{iv} be the right H-projective at layer i, vertex v. Multiplication by the v-component of the connecting identity embeds P_{1v} into P_{0v}. Its cokernel T_v has entries (e_v B₀,e_v(A/B₁)). Write T for their sum. By the resulting length-one resolution, its endomorphism algebra has vertex blocks from B₀∩B₁=E; its Ext¹ has blocks W, up to taking the opposite convention. Explicitly Hom(T_v,T_w) and Ext¹(T_v,T_w) are the kernel and cokernel of e_w B₀ e_v→e_w(A/B₁)e_v. All higher groups vanish. The strictly unital minimal endomorphism model is E⊕W in cohomological degree one with zero reduced products, since any sequence of n≥2 degree-one inputs would have output degree two.

Write F for derived extension to M₂(A), identified with A-modules, and G for its restriction (constant modules). Suppose the ordered tensor vanishes. The cone of the unit P_{0v}→GF(P_{0v}) is the module (e_v A/e_v B₀,0) in degree zero. Its right B₀-projective summands e_w B₀ have e_w A=e_w B₁: indeed N₀(v,w)>0 and N₀N₁=0 force row w of N₁ to vanish. For these summands (e_wB₀,0)=T_w, so the cone lies in thick(T). The identity connecting P_{1v} to P_{0v} is an isomorphism after F and its cone is T_v. Thus the unit cone belongs to thick(T) on all generators P_{iv}, and hence on all perfect X by exactness and direct summands. RHom_H(T,GZ)=0 for any derived A-module Z, as the two layers of a constant complex are joined by the identity. Therefore for perfect X, RHom_H(T,X) is perfect over the endomorphism dg algebra: it is the Hom of T into the shifted unit cone. Take X to be the simple at (0,v); H has finite global dimension, and the length-one resolution of T gives RHom(T,X) concentrated in degree zero at v. As a module over the minimal algebra E⊕W[degree one], this is the augmentation simple. Indeed after transfer to its one-degree underlying homology, any action with n≥1 radical inputs has output degree one, impossible. All the augmentation simples are perfect. Their reduced bar has zero differential and vector-space components the tensor powers of W over E, with the bar suspensions included. Thus only finitely many such powers can be nonzero, proving acyclicity.

For the determinant, substitution of N₀N₁=0 gives

    C₀+C₁−C=C₀ C^{-1} C₁.

Here C is invertible since the homological epimorphism already proves finite global dimension. The left side is I−[W] by the intersection assumption. The acyclic graph makes its determinant one, so det C=det C₀ det C₁. In particular a negative target of two known determinant-one layers must either have a genuine top Tor obstruction or have nonsemisimple intersection.

## Variable layers over a truncated path algebra

Let A=kQ/J^d, d≥2, and take B_i to be generated by E and the arrows in a spanning subquiver Q_i. Assume finite global dimension of every B_i and projectivity of A just as a right module over each B_i. Every arrow on any oriented cycle of Q is omitted from every Q_i. In particular N₀...N_{l−1}≠0 at every height if Q has a cycle (the matrix proof also applies to the top Tor since the K_i are right projective).

Indeed e_u A decomposes on the right over B_i into pB_i, where p is the empty path at u or a path whose last arrow is omitted. This follows by the unique maximal retained suffix of a path. If a given cycle contains both omitted and retained arrows, take a missing arrow followed by a retained arrow on the cycle, and precede the former along the cycle to obtain a path p of length d−1. Then pB_i is a simple with a retained outgoing arrow, hence nonprojective. This contradicts right projectivity. If the cycle is wholly retained, B_i is itself a truncated path algebra containing that whole cycle and has infinite global dimension. For completeness, the kernel of the projective cover of a length-r path ideal is the sum of ideals for all paths of length d−r starting at its endpoint: this follows immediately on the path basis. Following the cycle alternately with lengths 1 and d−1 gives nonzero syzygies in every degree. Thus the cycle must be wholly omitted. Each of its arrows then produces a projective summand pB_i≅e_v B_i at its head v in the restriction (the path ideal summand is projective by assumption; its top is S_v). Hence its entry in every N_i is positive, and any length-l segment of the repeated cycle witnesses the product. In the special case all B_i=E, the same argument for arbitrary A gives the exact criterion J^{⊗_E l}=0: N_i=[rad A].

## An actual negative ring-epimorphism target

Let S have a radical-square-zero two-cycle, one arrow 0→1 and two arrows 1→0. Let D=k(0→1,0→2), and D₀,D₁ the subquivers retaining only the first or second arrow. Set A=S⊗D, B_i=E_S⊗D_i. Their intersection is E; A is projective on each side over both B_i. Indeed D decomposes into D_i and the omitted arrow, projective on both sides over D_i because its source is initial and its target isolated. Thus the two ordinary diagonal layers are genuinely different hereditary algebras. The 41-dimensional 12-vertex triangular host H has global dimension at most two. For a direct proof of the bound, induction from the first diagonal is exact because A is left B₀-projective. Its image of a projective is projective; the kernel term and the independent last-layer part of any module have projective dimension at most one as B₁-modules.

The ring-epimorphism target is Morita equivalent to the rank-six, 25-dimensional A with det C_A=(det C_S)^3=-1. Put L=C_S=[[1,1],[2,1]]. Then N₀=L⊗(I+E₀₂)−I and N₁=L⊗(I+E₀₁)−I, where E_ij is the 3-by-3 matrix unit. Thus

    N₀N₁ = [[2,2,2,0,1,1],[0,2,0,0,0,0],[0,0,2,0,0,0],
             [0,2,2,2,2,2],[0,0,0,0,2,0],[0,0,0,0,0,2]].

Multiplying by C_A=L⊗(I+E₀₁+E₀₂) gives total dimension 84 for the single possible positive Tor of a row and column. Its degree is one. For example, inserting a third layer equal to E ensures that the identity-arrow localization actually presents M₃(A). Its obstruction then lies in degree two and is nonzero by the same multiplicity matrices, since the off-diagonal entries of L−I exist in both directions. The negative target remains singular (also directly by the S factor). These are failures of the stably-flat repair and do not rule out other ways a nonhomological image might have finite global dimension.
