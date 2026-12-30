# Regular resolutions at a wild three-arrow brick

Date: 2026-12-01T23:43:28+09:00
Agent: Codex, finite_side
Status: proved/agent for the general obstructions; verified-computationally for the seven rational examples. Independent audit and owner check pending.

## The construction

Over Q let R=k·1⊕W⊕k·s, dim W=3, with uv=F(u,v)s for u,v∈W and sW=Ws=s²=0. The Gram matrix F is nonsingular. Extracting the coefficient of s is Frobenius. We tested F=I₃ and the nonsymmetric upper triangular matrix with rows (1,1,0), (0,1,1), (0,0,1). Write k for the unique simple. Every proper indecomposable is killed by s, since any map R→M nonzero on the simple essential socle is a split monomorphism. Its chosen top U and radical V give a three-arrow Kronecker representation U→V. A “brick” below refers to its Kronecker representation. Over R there are also unrestricted maps from its top to its radical.

The 25-dimensional algebra is End_R(R⊕k⊕M), where M has two-dimensional top and radical, and arrow matrices

    I₂,     diag(0,1),     E₁₂+εE₂₁.

Rows act on the right. At ε=0 the Kronecker module is an extension of the thin point (1,0,0) by the thin point (1,1,0). It does not split: the two possible diagonal invariant lines are the coordinate lines and E₁₂ takes the first to the second. Its commutant consists of scalars. Its transpose reverses the extension and cannot be isomorphic to it, as a commuting invertible matrix would have to be diagonal. At ε=1 the commutant still consists of scalars. In both cases the marked module has infinite τ-orbit. For a nonsimple indecomposable in this orbit of dimension (a,b), its syzygy has top/radical dimensions (3a−b,a), because it is the kernel of R^a→M and the whole socle of the free module is its radical. Indecomposability prevents a complementary simple at the socle. The Nakayama twist preserves dimensions; τ=Ω²ν therefore changes the pair to (8a−3b,3a−b). Starting from (2,2) this gives (10,4) and grows strictly forever (a≥b>0 remains invariant).

The two context products really are nonzero. The cogenerator R receives a map M→R with image meeting rad R/rad² R, since otherwise all such maps kill the nonzero radical of M. The three arrow matrices for M are linearly independent, so every nonzero element of W acts nontrivially somewhere on M. It follows that some composition M→R→M is nonzero. In the opposite direction R→M→R realizes a nonzero value of one of the maps M→R.

## The finite and infinite outcomes

For each indicated F, the ε=1 algebra has indecomposable injective projective dimensions (0,3,3) and projective injective dimensions (0,3,3). At ε=0 the injective at the vertex of k has a nonprojective fourth syzygy; its fifth syzygy is isomorphic to its fourth, with dimension vector (16,8,20). This holds for the endomorphism algebra and for its opposite. It proves infinite regular injective dimension on both sides. Thus the move from a brick to a brick with a nonsplit flag changes the finiteness status on each side, even though the flag itself has a preferred direction.

With the same two Gram forms let U have the arrows (1,0),(0,1),(0,0) from k to k² and let V be the thin point (0,0,1). In the ordinary-composition algebra E=End_R(R⊕k⊕U⊕V) the projective dimensions of the right injectives are (0,4,3,3) and the injective dimensions of the right projectives are (0,4,4,4). On the identity Gram form the four points e₁,e₂,e₃,(1,1,1) give both dimensions three. The [computational record](../../../results/gorenstein-symmetry-counterexample/wild-regular-endomorphisms.md) specifies the exact scope, the ordering, and the reconstruction of the periodic syzygy isomorphisms. QPA's converted presentation is the opposite of the ordinary-composition algebra.

## A filter for arbitrary Gram matrix and configurations of orthogonal bricks

Let d=dim W and let M_i be Kronecker bricks with mutually zero Kronecker Hom in distinct directions. Write their top and radical dimensions as the columns a,b. Endow R with degrees 0,1,2 and M_i with top in degree 0 and radical in degree 1. Write H for the matrix of ordinary Kronecker Hom dimensions; here H=I. For the generator R⊕k⊕⊕M_i, use the graded Hom matrix with rows indexed by the source:

    C(x) = [ 1+dx+x²     1        (a+xb)ᵀ   ]
           [    x²        1           xbᵀ    ]
           [ xb+x²a       a         H+xabᵀ   ].

Indeed all degree-one proper-to-proper maps are arbitrary maps from top to radical. The maps to R follow by Frobenius duality of degree two. The simple row and column can be eliminated using their unit diagonal, leaving the block matrix [[1+dx,aᵀ],[xb,H]]. Therefore in the orthogonal case det C=1+(d−aᵀb)x.

If either regular dimension is finite, injective graded Euler classes are Laurent-integral sums of the projective classes on the corresponding side. This requires det C(x⁻¹)/det C(x) to be a Laurent unit, since applying x↦x⁻¹ also gives its inverse. Here the primitive simple modules are homogeneous of degree zero; the degree-zero algebra can have radical but the graded projective covers lift their minimal ordinary covers, as the graded radical is rad E₀⊕E_{>0}. At any common specialization x=±1 with det C=0, the kernels of C and Cᵀ must agree: graded Euler inclusion of their column spaces and equality of their ranks force equality. The two necessary tests are insensitive to switching sides.

Thus with t=aᵀb, first one needs |d−t|≤1. At the nonzero root x=−1 (t=d−1), normalized nullvectors with first coordinate 1 have proper coordinates +b on the right versus −a on the left. They differ in characteristic zero, excluding both sides. At x=1 (t=d+1) their proper coordinates are −b versus −a; this requires a=b entrywise. The k-coordinates in general are x²(bᵀb−1) and aᵀa−1 respectively. Consequently finite regular dimension in this class requires t=d or t=d+1 with all marked bricks square. For d=3, taking the (1,2)-brick together with two thin points in generic position gives t=4 without square dimensions, so both sides are infinite. For example the points (0,0,1),(1,1,1) are mutually orthogonal and have no degree-zero map either way with the chosen (1,2)-brick; the resulting algebra has dimension 44.

For a generator R⊕⊕M_i with t>0 distinct thin points and no simple summand the block matrix instead has determinant 1+dx+(1+(d−2)t)x². This is not reciprocal if d≥3. Thus every such algebra has two infinite regular dimensions, for every nonsingular Gram form. Finally a single transjective proper summand Ωᵃ k can be normalized to k by the stable Ω-equivalence in the relative injective test. In the generator R⊕k, for a preinjective module T with top A and socle B, its cover R^A together with k^B mapping isomorphically onto the socle is a right approximation, with kernel (rad R)^A. For T=τk=Ω²k this is nonzero and applying the same construction to rad R yields (rad R)^d. Hence every single-transjective example also has two infinite sides.
