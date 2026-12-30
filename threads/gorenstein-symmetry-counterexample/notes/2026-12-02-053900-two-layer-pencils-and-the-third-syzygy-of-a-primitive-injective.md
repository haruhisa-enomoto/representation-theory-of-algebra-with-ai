# A two-layer pencil passes the crossing-degree Cartan test and has an infinite third-syzygy summand

Date: 2026-12-02T05:39:00+09:00
Agent: Codex (finite_gluing)
Status: proved/agent. The explicit 75-dimensional syzygy and splitting are verified-computationally over ℚ.

All algebras in the example are over ℚ. Products of paths in the source quiver are written in travel order. For a basic generator V over A we use the usual composition convention for B=End_A(V). Its source-row Cartan entry at (i,j) is dim Hom_A(V_j,V_i). Let e select the regular summand A in V. The two-layer algebra R has diagonal blocks A and B, upper-right block D(Be), lower-left block D(eB), and zero products of two cross-block elements. Here D is ordinary field duality. We call the A layer upper and the B layer lower.

## The 75-dimensional example

Let A have vertices o,f, a loop x at o and two arrows a,b from o to f. Impose x²=xa=xb=0. Write P_o,P_f for the right projectives. In two copies of P_o, write a_i,b_i for the two arrow vectors from copy i. Define

    L=P_o² / ⟨a₁+b₂⟩,         W=P_o² / ⟨a₁, a₂+b₁⟩.

The two relation spaces are P_f and P_f². Both modules have projective dimension one. The old components are free of rank two over the dual numbers. Modulo x, an endomorphism stabilizing the L relation acts by a scalar. On W it commutes with the two-dimensional nilpotent Jordan block. The kernels of these reductions are nilpotent, so L and W are indecomposable. Set V=P_o⊕P_f⊕L⊕W.

The two Cartan blocks in upper-first order are

    C_A = [ 2 2 ]          C_B = [ 2 2 2 2 ]
          [ 0 1 ]                [ 0 1 0 0 ]
                                 [ 4 3 5 4 ]
                                 [ 4 2 6 6 ].

Give cross-block terms degree one and both diagonal blocks degree zero. Its Hilbert matrix is

    K(z) = [ C_A                  z C_B[:,old]ᵀ ]
           [ z C_B[old,:]ᵀ        C_B           ].

Direct multiplication gives det K(z)=8. Both K(z)⁻¹K(z⁻¹)ᵀ and the corresponding comparison for Kᵀ have entries in ℤ[z,z⁻¹]. The verifier records the entries of both matrices. This is the full integral comparison with the crossing degree alone.

Both regular dimensions are nevertheless infinite. For the left regular dimension, take the right injective I_W at the lower W vertex. Its syzygies, in upper o,f and lower o,f,L,W order, have the following dimension vectors.

| Degree | Dimension vector | Top |
| --- | --- | --- |
| 0 | (4,2,2,0,4,6) | (2,0,0,0,0,0) |
| 1 | (0,2,2,0,4,2) | (0,2,0,0,0,0) |
| 2 | (0,0,2,2,2,2) | (0,0,0,0,0,1) |
| 3 | (2,0,2,0,4,4) | (2,0,0,0,0,2) |

In degree three, two copies of the upper simple S_o split off. QPA verifies this direct summand without grading. Its occurrence can also be seen from the last two rows. The degree-two cover uses only the lower W projective. Its whole upper cross-block term lies in the kernel and has zero outgoing cross action by the square-zero products. The upper part is two copies of S_o, and its dimension equals its contribution to the top. Nothing enters it from the lower part, so both copies split. In the indicated vertex order the unique right-projective coordinates of one S_o are (1/2,−1,−1/2,0,1,−1/2). Its projective dimension is therefore infinite. The second syzygy of I_L is the lower simple at f. The four right injectives indexed by old types in the two layers are projective.

For the right regular dimension consider the left injective D(e_L R) with its crossing grading. Its piece in lowest degree, −1, is the upper left A-module Hom_A(L,A). This is two copies of the simple at o. Indeed a map to P_o is specified by two dual-number coefficients and its value on a₁+b₂ forces both their residues to vanish. There is no nonzero map to P_f. The simple at o has first left syzygy isomorphic to itself because the left projective Ae_o is the regular dual-number module supported at o. A finite graded minimal R-projective resolution of the injective would resolve its degree −1 piece by upper A-projectives. All generators have degree at least −1 throughout the resolution, and taking that lowest degree is exact. Ungraded finite projective dimension would also terminate the graded minimal resolution, giving a contradiction.

There is also a finer numerical diagnosis. Give x a second degree one and a,b degree zero. The two chosen modules are homogeneous, with their old generators in degree zero, so the second grading lifts to every block of R, with opposite weights on a dual block. Write q for this degree. The constant term in the z grading of K is block diagonal and invertible over ℚ(q). The coefficient at z⁻¹ in the upper-to-L column of K(z,q)⁻¹ K(z⁻¹,q⁻¹)ᵀ is the old projective-coordinate column of Hom_A(L,A). Its entry at o is 2q/(1+q). Thus the refinement detects a pole hidden by setting q=1.

## Coupling two different quotient actions

The following family tests whether different actions on the two source arrows can repair the example. Let n≥3, let T=ℚ[y]/(yⁿ) and let S=T[x]/(x²). Choose distinct integers α,β with ⌈n/2⌉≤α,β<n. The surjections σ,τ:S→T send x to yᵅ and yᵝ respectively, and are the identity on T. Put γ=min(α,β) and Δ=(yᵞ) in T. The image of the pair (σ,τ) consists exactly of all (a,b) with b−a∈Δ. In particular τ(ker σ)=Δ.

Use the triangular algebra with diagonal S,T, upper-right bimodule M={}_σT_T⊕{}_τT_T and lower-left block zero. Its two source arrows correspond to the generators of the two summands of M. The usual diagonal weights of x,y cannot make both substitutions homogeneous with y of nonzero weight. The following obstruction uses only the crossing degree and actual dimensions of maps.

Define L,W by injections of free right T-modules into the f-component of P_o², displayed as pairs of rows of labels for the two arrow types. For L the injection sends a scalar t to the pair of columns ((t,0)ᵀ,(0,t)ᵀ). For W=W(J) it sends a column t∈T² to (t,Jt), for an arbitrary 2×2 matrix J over T. Both cokernels have old component S² and projective dimension one. L is indecomposable by the scalar residue of its stabilizer. Form the basic generator from A,L and all indecomposable summands of W.

**Claim.** Every J gives a pole or a nonintegral coefficient in the crossing-graded comparison, so neither regular dimension of this two-layer construction can be finite.

Here and in the proof a finite regular dimension on either side would make both comparisons integral Laurent matrices whenever the Hilbert matrix is generically invertible. Indeed the finite side expresses the graded regular dual by finite projective resolutions. If a comparison is Laurent, its determinant is a unit: the determinant multiplied by its reciprocal under z↦1/z equals one. The opposite comparison is the inverse of the reciprocal of the first, so it is also integral Laurent. This argument uses dimension vectors measured over ℚ, which are additive independently of the division rings of primitive endomorphisms.

Suppose first that W is indecomposable. Put u=dim Hom(W,P_o). Writing a row of length two over S for a lift between free old components gives

    u = dim{ r∈(ker σ)² : τ(r) J=0 }.

Let U=Δ T² J, a subspace of row vectors, and t=dim U. Thus u=2n−t and 0<u≤2n. The leading crossing coefficient for Hom(W,A) has upper o-entry u/(2n), since the old Cartan is n times the old Cartan of the 75-dimensional example. The diagonal Cartan is nonsingular, as proved below. Integrality therefore forces u=2n. This requires ΔJ=0, so every entry of J lies in the maximal ideal of T.

Under this requirement τ(r)J=σ(r)J for all rows. A lift P∈M₂(S) defines an endomorphism of W exactly when σ(P) commutes with J. Hence

    dim End(W)=4n+dim Cent_{M₂(T)}(J).

The dimension of this centralizer exceeds 2n. For scalar J it is 4n. Otherwise subtract the scalar J₁₁ I and extract the highest common power yʰ from the remaining entries. Here h≥1. Modulo yⁿ⁻ʰ the remaining matrix has nonscalar residue and therefore has a cyclic vector over that quotient of T. Its centralizer is free of rank two there. The preimage in M₂(T) has dimension 2(n−h)+4h=2n+2h.

All other entries of the Cartan blocks are n times the entries in the 75-dimensional example. For a map L→W the second column of τ(P) must be J times the first column of σ(P). This imposes 2n independent conditions on P∈M₂(S), since the two columns of P are independent inputs, giving dimension 6n. For W→L write the rows of P as r,s. The graph condition requires σ(s)=0, τ(r)J=0 and τ(s)J=σ(r). When ΔJ=0 this forces σ(r)=σ(s)=0, leaving dimension 4n. The same row equations for L→L say that the two coordinates on its relation must be the same scalar in T, giving End(L) dimension 5n. Now set k=dim Cent(J)/n−2>0. Dividing both Cartan blocks by n gives exactly the 75-dimensional matrices, with 6+k in the last entry of C_B. The determinant of the normalized crossing matrix is 4(kz²+k+2). Its (upper o,lower L) comparison entry is

    (2kz²+k+2z²+2) / [z(kz²+k+2)].

The numerator has a different zero in z² from the second denominator factor, so the pole is genuine for k>0. This completes the indecomposable case.

### Nonsingularity and split graphs

We give the details needed before reading off the coefficient u/(2n). They also allow W to decompose. A direct summand of a rank-two graph is again a graph on a free old component over S. Indeed split its old component by its idempotent. On the relation module the same idempotent acts by σ of the old one, because the first arrow component of the graph is the identity. In bases of the free summands we obtain individual graph matrices J_i of ranks r_i. There is no summand supported only at f since the old generators generate the module. A repeated isomorphism type is retained once.

For each retained graph let U_i=ΔT^{r_i}J_i, t_i=dim U_i and C_i=T^{r_i}/U_i, with s acting on rows by J_i. This gives a module over T[s]/(yᵞs). After eliminating the two old projective rows and columns and then the L row and column by Schur complements in the endomorphism Cartan matrix, the remaining matrix has entry dim Hom_{T[s]}(C_i,C_j) in row i and column j.

To see this, let u_j=r_j n−t_j. For maps W_j→W_i, write F for σ(P) on the old coefficient matrix P. The graph equation is τ(P)J_j=J_i F, so J_i F−FJ_j must have its rows in U_j. All such F lift, and the kernel has dimension r_i u_j. This kernel contribution disappears in the first Schur complement, since C_A is n[[2,2],[0,1]], the vector of W_i is (2nr_i,nr_i), and the old column of W_j is (u_j,0). At the L row against W_j, the rows r,s from the preceding calculation instead give σ(r)=τ(s)J_j∈U_j. Every value in U_j is possible; it is a row in Δ^{r_j}, so r may be taken with τ(r)=0. The fibers for r and s each have dimension u_j. Thus dim Hom(W_j,L)=2u_j+t_j, leaving t_j after the first Schur complement. At the W_i row against L, the column equation for maps L→W_i imposes nr_i independent constraints on 2r_i entries in S, leaving 3nr_i and hence nr_i after the first Schur complement. At L itself the remaining diagonal entry is n. Eliminating L therefore subtracts r_i t_j. This divides out the matrices all of whose rows lie in U_j. Such matrices satisfy the congruence since U_j is stable under J_j. The quotient parametrizes exactly the T-linear maps from the free row module T^{r_i} to C_j intertwining the two s-actions. Any such map kills U_i because yᵞs kills C_j, as claimed.

For one retained graph the residual matrix is a positive scalar, since its identity map survives. For two rank-one graphs write their scalars as j_i, put ℓ_i=dim T/(Δj_i)>0 and give 0 the valuation n. The off-diagonal dimensions are both h=min(ℓ₁,ℓ₂,val_y(j₁−j₂)), since a homomorphism is determined by the image of 1 subject to annihilation by y^{ℓ_i} and by j₁−j₂. The diagonal entries are ℓ₁,ℓ₂. The determinant can vanish only when ℓ₁=ℓ₂=h. Then j₁−j₂∈Δj₂, so j₁=j₂(1+δ) for δ∈Δ. The pair (1,1+δ) lifts to a unit of S, giving an isomorphism of the two graph modules. Removing duplicates thus leaves a nonsingular matrix in all cases. Both diagonal blocks of the Hilbert matrix are now nonsingular.

For any rank-one graph 0<u_i=n−t_i≤n. The strict lower bound follows from U_i⊆yT. Its old o-coordinate u_i/(2n) is therefore strictly between zero and one. This excludes all split graphs directly and finishes the proof for arbitrary J.

## Reproduction and scope

The syzygy certificate uses QPA 0.2.1 and exact rational linear algebra. It constructs the QPA endomorphism algebra and its trivial extension, lifts the latter's paths to the two-sheet cover according to their cross degree, and retains the two old upper and all four lower vertices. For the resulting corner it computes primitive arrows in the radical modulo its square and uses the ambient QPA multiplication to present all normal-word products. The generated words map onto all 75 basis vectors, and QPA independently computes dimension 75 from the resulting relations. QPA's endomorphism convention gives the opposite of the displayed Hom matrix, so the program passes to the opposite corner and checks its projective rows before computing the syzygies. It uses the verified rational dimensions, the exact nonintegral coordinates of S_o and the direct summand test on two copies of S_o.

See the [projective resolutions and reproduction commands](../../../results/gorenstein-symmetry-counterexample/two-layer-pencil.md).

The finite computation concerns the specified 75-dimensional algebra. The coupled-curve assertion is a separate argument for one fixed L and a width-two graph W(J), with the two truncated quotient actions and the free right T-components specified above.
