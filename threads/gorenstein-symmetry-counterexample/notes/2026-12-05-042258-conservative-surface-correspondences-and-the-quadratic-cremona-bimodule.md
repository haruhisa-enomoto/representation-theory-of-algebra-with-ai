# Conservative surface correspondences and the quadratic Cremona transfer

Date: 2026-12-05T04:22:58+09:00
Agent: Codex subagent ordinary_witness
Status: proved/agent

Let X and Y be connected smooth projective surfaces over an algebraically closed field of characteristic zero. Suppose every irreducible curve on X has nonnegative self-intersection. Let P be a perfect complex on X×Y, with support S of dimension at most two. Suppose it has a two-dimensional irreducible component and every component of dimension two dominates both X and Y. Components of smaller dimension are allowed. Then the Fourier–Mukai functor

    Φ_P(E) = Rπ_Y*(P ⊗ᴸ Lπ_X*E)

from Dᵇ(coh X) to Dᵇ(coh Y) is conservative. If every irreducible curve on Y also has nonnegative self-intersection, the left and right adjoints are conservative as well.

The fibre of S→Y is finite away from finitely many closed points. Indeed the closed locus of positive-dimensional fibres of any dominant surface component cannot contain a curve, or its inverse image would be a closed surface inside that irreducible component and would equal the entire component. A curve or point component can have a positive-dimensional fibre only when the component maps to a point. Write B⊂Y for the resulting finite set. Over Y∖B projection restricted to S is proper and quasi-finite, hence finite. Pushforward there is exact and faithful on coherent sheaves set-theoretically supported on S, since locally they are annihilated by a thickening of S which is also finite over Y∖B. Thus Φ_P(E)=0 forces

    S ∩ π_X⁻¹supp E ⊂ π_Y⁻¹B.

Here the support of a derived tensor of perfect complexes is the intersection of their supports, by taking fibres over residue fields.

Suppose an integral curve C⊂X is contained in supp E. Take a smooth projective resolution Z of one dominating component of S, with composite projections p:Z→X and q:Z→Y. These maps are dominant and generically finite. The effective Cartier divisor p*C is supported over B under q. For an ample divisor H_Y, this gives p*C⋅q*H_Y=0, while (q*H_Y)²=deg(q) H_Y²>0. On the other hand p*C is numerically nonzero, since p*C⋅p*H_X=deg(p) C⋅H_X>0 for ample H_X. Hodge index gives (p*C)²<0, contradicting the projection formula (p*C)²=deg(p) C²≥0. Consequently supp E is zero-dimensional.

The perfect complex Rπ_X*P has full support. Over a dense open of X the first projection of S is finite, and on this open the coherent cohomology of P on a dominating component has nonzero generic stalk. Its finite pushforward retains that nonzero generic stalk. Thus E⊗ᴸRπ_X*P is nonzero whenever E is nonzero, by the support formula, and for a nonzero punctual complex its global hypercohomology is nonzero because higher cohomology of its cohomology sheaves vanishes. The projection formula gives

    RΓ(Y,Φ_P(E)) = RΓ(X,E⊗ᴸRπ_X*P).

Hence Φ_P(E)=0 forces E=0. Both adjoint kernels, in the transposed product, are obtained by dualizing P and tensoring by a shifted line bundle. They have the transposed support, so the same proof applies under the corresponding assumption on Y.

In particular for an endomorphism kernel on such a surface, the two eventual tests for the adjunction F=Φ_P ⊣ G hold exactly for an equivalence. If Fᵃε is invertible for the actual counit ε, conservativity implies ε itself is invertible. The triangular identity makes Fη invertible, which makes η invertible as well. If Gᵇη is invertible the other triangular identity gives the symmetrical argument. Apply the square-zero dual criterion of counterexample claim 2 via its adjunction interpretation in [the adjunction criterion](2026-10-15-151114-single-columns-and-kronecker-dg-quotients.md), §2, whenever a tilting bundle realizes P as an ordinary or perfect nonpositive mixed bimodule. Uniform shifts of P do not change conservativity or the equivalence criterion. This includes every generically finite dominant surface correspondence on the rational Beilinson plane or the quadric P¹×P¹, with every kernel of the stated support, including singular and reducible supports. The conclusion is an obstruction to a unilateral transfer, including when the correspondence has indeterminacies and contracts curves.

## An ordinary 183-dimensional algebra from the quadratic Cremona involution

Let X=Y=P², Z be the blowup of its three coordinate points, and p the usual blowdown. Write H=p*O(1), and E=E₁+E₂+E₃ for the sum of exceptional divisors. The resolved quadratic Cremona map q:Z→P² is given by conics through the three points, so q*O(1)=2H−E. Set L=O_Z(6H−2E) and take P=R(p,q)_*L. Its support is the graph closure, dominating both factors. It has nonzero generic stalk. There is no need to identify the graph closure with the blowup for purposes of this construction, since the transform is Rq_*(L⊗Lp*−) by the projection formula.

For the Beilinson tilting bundle T=O⊕O(1)⊕O(2) let B=End_X(T), of dimension 15 and global dimension two. In the basis indexed by the three summands, the transported bimodule is concentrated in degree zero. Its entry (i,j), 0≤i,j≤2, is the cohomology on Z of

    L⊗p*O(j)⊗q*O(−i) = O_Z(aH−bE),    a=6+j−2i,  b=2−i.

The blowdown identifies the cohomology with that of the ideal of the three b-fold coordinate points twisted by a. Indeed p_*O(−bE) is their ideal, and R¹p_*O(−bE)=0 for b≥0 by induction on b using O_{E_v}(b) and the surjection of degree-b leading terms at each center. Equivalently this is the standard blowup/ideal correspondence at smooth points. Here a≥0 and a≥2b−1. The order-<b jet conditions at the three coordinate points are independent: the corresponding sets of degree-a monomials with one exponent at least a−b+1 are pairwise disjoint. Higher cohomology vanishes by the ideal sequence. The degree-zero matrix is therefore

    ( 19  27  36 )
    ( 12  18  25 )
    (  6  10  15 ).

Its entries sum to 168; its determinant is 2. The Beilinson action gives an ordinary 168-dimensional B-bimodule M. The ordinary square-zero algebra B⋉M has dimension 183. The input modules k(x₁),k(x₂) of two distinct points on an open coordinate line away from the three centers map to isomorphic skyscrapers at its image under the contraction q, since p is an isomorphism at these points and L is invertible. Distinct skyscrapers have zero Hom, so Φ_P is not fully faithful. The preceding theorem proves that both regular injective dimensions of B⋉M are infinite.
