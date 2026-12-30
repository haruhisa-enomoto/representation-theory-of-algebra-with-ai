# A deformation of endomorphism rings and the obstruction from a single Hom defect

Date: 2026-11-19T20:48:28+09:00
Agent: /root/transport
Status: proved/agent, unaudited.


## A flat order with varying primitive projectives

Let O be a complete discrete valuation ring, with fraction field K, residue field k and uniformizer t. Let Λ be an O-algebra finite free as an O-module. Write Λ_g=K⊗Λ and Λ_s=k⊗Λ. Assume the residue division rings of the simple modules of each fibre are its ground field. Primitive idempotents may decompose after passage to the generic fibre. If gldim Λ_s=d is finite, then

    gldim Λ_g≤d,    #simples(Λ_g)=#simples(Λ_s),    det C(Λ_g)=det C(Λ_s).

In fact the decomposition matrix D from generic simples to special simples is unimodular. This concerns the basic Cartan matrices of the two fibres even when the algebras presented are nonbasic.

For each special simple choose one primitive idempotent e_i for its projective cover and lift it to Λ. Each generic simple V_a contains a Λ-stable O-lattice L_a: generate a submodule from a K-basis over Λ. Put D_ai=rank_O e_i L_a. This is simultaneously the multiplicity of the i-th simple in L_a/tL_a and the multiplicity of the a-th generic indecomposable projective in Λ_g e_i. Computing the rank of e_iΛ e_j in both fibres gives

    C_s=Dᵀ C_g D

in the usual convention with rows indexed by simples. The nonsingularity of C_s gives rank D equal to the number of special simples.

For a Λ-stable lattice L, lift the projective cover of L/tL to a morphism from a projective Λ-lattice onto L. Projectivity lifts the map, Nakayama gives surjectivity and its kernel is again O-free. Reducing the kernel recovers the first special syzygy, by O-flatness of L. After d steps the final special syzygy is projective, and a lifted cover onto the last lattice is an isomorphism by reduction and Nakayama on its kernel. Consequently every generic simple has a finite resolution by generic fibres of these chosen lifted projectives. In particular gldim Λ_g≤d. Their classes span the integral Grothendieck group of generic modules. Since the generic Cartan map is already an integral isomorphism, the columns of D span all of ℤ^{#generic simples}. Together with the preceding rank inequality this makes D square and unimodular, proving the determinant equality. Pairing projective lattice resolutions with simple lattices also gives E_g=D E_s Dᵀ for the left-module Ext Euler forms.

One illustration has Λ=End_R(R⊕O_0) for R=O[x]/(x(x−t)), where x acts as zero on O_0. Its generic fibre is M₂(K)×K. In the special fibre the mixed Hom maps are represented by the quotient R→O_0 and by 1↦x−t in the other direction. This identifies the full special endomorphism algebra with End_{k[x]/x²}(k[x]/x²⊕k), an Auslander algebra. With the summands R,O_0 in that order, D has rows (1,1),(1,0); thus C_s=[[2,1],[1,1]]. In particular a genuine split of a lifted primitive projective is compatible with the sign constraint.

## The defect of forming endomorphisms before specialization

Let H be a finite O-algebra and M an H-lattice finite free over O. Write Λ=End_H(M). The exact sequence of H-modules 0→M→M→M/tM→0, with first arrow t, gives

    0 → Λ/tΛ → End_{H_s}(M/tM) → Ext¹_H(M,M)[t] → 0.

The right side means the elements killed by t. The injection is multiplicative; the final map identifies the cokernel as a Λ/tΛ-bimodule. A genuine Hom jump can therefore change the Cartan matrix of the actual special endomorphism ring even if the O-order Λ has constant determinant. If Λ_s is already split basic of finite global dimension and shares its split vertex algebra and top with the actual special endomorphism algebra, a one-dimensional jump cannot give a finite sign change, by [the ordinary arrow criterion](2026-11-19-204828-finite-global-dimension-after-adjoining-a-rectangle-of-arrows.md). More generally the same holds for a semisimple external quotient with disjoint source and target supports. This use requires finiteness of Λ_s as well as of the actual special algebra; generic finiteness by itself does not give finiteness at the closed point.

## A realization with one parameter and a hereditary representation space

Work over O=k[[t]]. Given unital finite-dimensional k-algebras B⊂A, suppose the inclusion of right B-modules B_B⊂A_B has a retraction p:A→B. There is a lattice on a finite Kronecker quiver with the following three endomorphism rings:

    End over O = O⊗B^op,    generic End = K⊗B^op,    actual special End = A^op.

Use the vector space V=A at both vertices, with one identity arrow, arrows given by left multiplications by a finite algebra-generating set of A, and a final arrow t p with p regarded as an endomorphism of V. Tensor all vector spaces with O. The first arrows force a quiver endomorphism to act at both vertices by the same right multiplication R_x. Commuting with t p over O is equivalent to [p,R_x]=0. Applying this identity to 1 gives p(x)=x, so x belongs to B. Conversely p is right B-linear. Over k the last arrow vanishes, giving the asserted unrestricted A^op. The hereditary quiver has finitely many arrows and no path of length two.

All torsion of Ext¹_H(M,M) in this example has exponent one. Indeed the usual length-one projective presentation for a quiver representation by free vertex modules computes it as the cokernel of the difference map from vertex endomorphisms to arrow matrices. The constant-arrow part is a k-linear map tensored with O. Split off its image and a complementary domain, eliminating the unit pivot block over O. On the remaining domain of right multiplications the new arrow gives exactly t[p,R_x]. Its kernel is B, and its induced map on A/B is an injection of k-spaces before multiplication by t. Its nonzero elementary divisors are all t. The resulting torsion has dimension dim_k(A/B).

In the Kronecker example of the companion proof, B is hereditary with two arrows and A adjoins one opposite arrow annihilated by both radicals. Projection along the new line is a B-bimodule retraction. The construction gives a single first-order off-diagonal Hom defect, changes the determinant from +1 to −1, and makes the actual special endomorphism algebra singular with explicitly growing Tor. In the other direction one can start with a finite B and a one-arrow inclusion satisfying the Tor vanishing condition to obtain actual finite endomorphism algebras with the finite bound 2 gldim B+1.

The general realization is an explicit reduction: finite global dimension of the generic fibre can be imposed from the start, but by itself it imposes no restriction on the target algebra. For instance every split basic A admits B equal to its split vertex subalgebra and p the projection along rad A. To exploit the realization beyond the single external-quotient obstruction one must also control multiplication between the additional special endomorphisms or choose an attachment whose quotient has at least two exterior factors.
