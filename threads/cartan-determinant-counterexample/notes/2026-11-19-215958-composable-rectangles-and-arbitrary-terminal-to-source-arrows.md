# Terminal-to-source arrows on a three-stratum ordinary algebra

Date: 2026-11-19T21:59:58+09:00
Agent: /root/transport
Status: proved/agent, unaudited.

Let C be an arbitrary split finite-dimensional algebra with global dimension d. Work in source-row Cartan convention over a field. Choose disjoint sets of additional source vertices s_i and sink vertices t_j. Take finite right C-modules Y_i, finite left C-modules X_j and spaces W_ij. The first three layers form the upper triangular algebra T with blocks

    s_i → C : Y_i,       C → t_j : X_j,       s_i → t_j : W_ij,

with ordinary compositions given by arbitrary μ_ij:Y_i⊗_C X_j→W_ij. The outside diagonal blocks are the individual ground fields and have zero radical. Now add any number of distinct arrows from arbitrary t_j to arbitrary s_i, forming A, with no other new Peirce blocks. Denote their physical set by Z. Multiplying such an arrow with any radical letter on either side is necessarily zero. A product would have to land in a backwards block from a sink to C, from C to a source, or in the radical between two outside sources or two outside sinks, all of which are zero. Pairs of back arrows are noncomposable.

This is a multi-rectangle enlargement of a known finite base. More explicitly, prior to adding any outside primitive arrows one can take B with the middle algebra C, all W_ij, all Y_i rad C and (rad C)X_j and the outside vertex idempotents. Its multiplication is the one inherited from T, and it is triangular of finite global dimension. The quotient A/B is semisimple as a B-bimodule: it comprises the top rows of the Y_i, the top columns of the X_j, and the various feedback arrows. Its three sets of supports overlap cyclically. Original mixed products into the old radical and products into W can be nonzero, even for nonsimple exterior C-modules on both sides.

## A finite criterion over C

Draw a graph on the physical back arrows. Put an edge a→b when the following test fails for i equal to the head of a and j equal to the tail of b:

    μ_ij is an isomorphism, and Tor_n^C(Y_i,X_j)=0 for 1≤n≤d.

Here an isomorphism tests the degree-zero tensor over C. Then A has finite global dimension exactly when this graph is acyclic. In the finite case det C(A)=det C(C). Thus retaining a common triangular middle and allowing multiple unrelated returns does not produce a first finite negative determinant in this form.

For the proof, T has global dimension at most d+2. In a normalized simple bar there can be at most one entrance into its middle and one exit; the intervening homology is Tor over C. More explicitly the segment from source s_i to sink t_j is

    Bar_C(Y_i,X_j)[2] → W_ij[1]

as a two-part complex; the connecting differential is multiplication on the zeroth ordinary tensor. In particular Tor₁^T(T_{s_i},U_{t_j})=coker μ_ij, Tor₂=ker μ_ij, and Tor_{n+2}=Tor_n^C(Y_i,X_j) for n≥1. T and U in the subscripts denote right and left simples respectively. All other simple pairs have only one such exterior slot or stay within C. This proves the global bound and identifies every graph edge directly from the original modules.

In the normalized A-bar, decompose a word at every back arrow. All faces incident to such an arrow are zero, so the summands indexed by its ordered sequence of back arrows are subcomplexes. On homology each is the tensor of its T-bar segments, shifted once per back arrow. A directed cycle of successful nonzero returns can be repeated arbitrarily, giving unbounded Tor. If the graph is acyclic, a nonzero word uses at most |Z| back arrows, and every segment has homology bounded by d+2. Therefore all simple Tor groups vanish above (|Z|+1)(d+2)+|Z|. This proves the finite test without resolving A.

The Cartan matrix of A is the Cartan of T plus one external incidence per back arrow. The determinant lemma gives det C(A)=det C(T) det(I+H), where H_ab is the Euler characteristic of the segment from the head of a to the tail of b. By the preceding calculation it equals χ_C(Y_i,X_j)−dim W_ij. If the graph is acyclic these Euler entries form a strictly triangular matrix after reordering. Since det C(T)=det C(C), the sign assertion follows.

For a single back arrow and one pair i,j, suppose μ is an isomorphism and the only higher Tor^C(Y,X) is k^h in degree m. The simple pair from s to t has exactly

    dim Tor_{q(m+3)−1}^A(T_s,U_t)=h^q         (q≥1)

with other groups zero. Indeed q nonzero T-segments each contribute m+2, and q−1 back arrows contribute q−1. This is also the single-rectangle criterion of Claim 177 after choosing the larger intermediate T. For several returns the acyclicity calculation is the elementary split case of the multiobject return mechanism of Claim 85. The specific contribution here is that the original composable rectangle enlargement forces this split over T, and its return data and all degree shifts are explicitly computable over C.

## A negative example passing the lower common-ideal obstruction

Take C with arrows a₁,a₂:u→v, b:v→w and c:w→u. Allow only the length-two products ca₁,ca₂. This is the ordered monomial algebra with c<b<a₁<a₂. Its Cartan matrix is [[1,2,0],[0,1,1],[1,2,1]], of determinant one with inverse entry −1 at u. The projective resolution of T_u starts with a₁C⊕a₂C, then two copies of bC, then two copies of cC, which are projective since continuation after c is unrestricted. Thus the only positive Tor from T_u to U_u occurs in degree three and has dimension two. The other simple resolutions also terminate by the strictly decreasing forbidden-arrow criterion; gldim C=3.

Use one source s, one sink t, one back arrow, and let

    Y=T_u ⊕ e_vC,       X=U_u ⊕ Ce_w,       W=Y⊗_C X,       μ=id.

Both exterior modules are nonsimple and have nonzero radical action. The ordinary tensor has dimension two: its nonzero summands are T_u⊗U_u and e_vCe_w=kb. The higher Tor comes only from T_u,U_u and is k² in degree three. Consequently χ_C(Y,X)=0, the determinant of A is 1+0−2=−1, and dim Tor_{6q−1}^A(T_s,U_t)=2^q for all q≥1. The algebra is 20-dimensional, with dim C=9, dim Y=dim X=3, dim W=2 and three further dimensions from the outside idempotents and the return arrow. The extra dimension in each exterior module is used by its nonzero C-action. In particular the ordinary product W is the full tensor and has zero kernel and cokernel.

For the original B above, Q=A/rad B is radical-square-zero with arrows s→u,s→v,u→t,w→t,t→s. It has no reciprocal pair and no loop, hence HH₁(Q)=0: the diagonal normalized C₁ has no two opposite radical letters or diagonal single radical letter. The oriented triangle s→u→t→s survives in HC₂(Q) in characteristic zero. The connecting map from the companion common-ideal note reads its s→t product, the nonzero W component T_u⊗U_u, followed by the back arrow. This mixed pair is not a mixed boundary: the W component is an independent primitive arrow of B, its endpoints are outside C, it annihilates the radical, and a mixed word of length three cannot multiply to this W component without using the two primitive new arrows from s via u to t. With the return arrow as the remaining letter that would be a pure-Q word, excluded from the mixed kernel. Thus both low trace tests admit this example and the higher Tor obstruction is needed. Taking a projective module for Y instead and keeping μ an isomorphism supplies finite examples with genuinely nonzero exterior actions.

Leaving this exact reduction requires, for instance, nonsemisimple outside source or sink strata with radical targets for the products of a back arrow and W. Such slots allow two neighboring T-segments to interact. The acyclic criterion above does not apply to that modification.
