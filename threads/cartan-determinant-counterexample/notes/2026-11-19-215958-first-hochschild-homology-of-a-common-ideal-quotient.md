# Low Hochschild homology of a common-ideal quotient

Date: 2026-11-19T21:59:58+09:00
Agent: /root/transport
Status: proved/agent, unaudited.

Write products in path order. Let B⊂A be finite-dimensional split basic algebras over k with common split vertex algebra E and I=rad B a two-sided ideal of A in rad A. This ideal condition holds whenever A/B is semisimple as a B-bimodule, with no constraint on the number of rectangles or the products of new letters. Put Q=A/I.

If B has finite global dimension, HH₁(A)→HH₁(Q) is surjective. Consequently finite global dimension of A requires HH₀(Q)=E and HH₁(Q)=0. This implication works over any field.

Indeed the Hochschild chain complexes map surjectively. Their kernel has H₀=I/[A,I]: in chain degree zero the kernel is I, and in degree one its boundaries are the commutators of I with A. Since B has finite global dimension, the split inclusion E→B induces an equivalence on mixed complexes by the Keller result used in Claim 42. In particular every element of I belongs to [B,B]=[B,I], since E is commutative. Therefore I=[A,I]. The first assertion follows from the chain long exact sequence. The same Keller result gives HH₁(A)=0 when A has finite global dimension. Claim 42's general quotient screen only uses HH₀; HH₁ does not in general pass to quotients without a condition on the kernel.

In particular, suppose P=rad Q is square-zero and Q has two distinct vertices i,j with p=dim e_iPe_j and q=dim e_jPe_i positive. Then dim HH₁(A)≥pq. The p q classes in Q are represented by u⊗v. In the E-relative normalized Hochschild complex their differential is zero; boundaries in the two-radical component come only from a vertex idempotent and two radical inputs and span u⊗v+v⊗u. These relations identify the two orientations with a minus sign and impose no dependence among one fixed orientation, also in characteristic two. Different unordered vertex pairs contribute independent spaces. Hence reciprocal semisimple additions whose products all fall in the old radical cannot turn a finite old algebra into a finite enlargement.

## A 20-dimensional negative enlargement of an 18-dimensional finite host

Take a two-vertex monomial algebra C with arrows a₁:u→v, b₁:v→u, a₂:u→v, b₂:v→u in that increasing order. Its surviving paths have strictly increasing arrows. Take another algebra D with arrows c:s→t, d:t→s in that increasing order and the same rule. Both have finite global dimension. Indeed the kernel of the projective cover onto an arrow ideal hC is the direct sum of the outgoing arrow ideals at its endpoint whose labels are at most h. Successive forbidden labels strictly decrease here because there are no loops, so these simple resolutions terminate. The source-row Cartans are respectively [[5,3],[3,2]] and [[2,1],[1,1]], with inverse distinguished diagonal entries (C⁻¹)_{uu}=2 and (D⁻¹)_{ss}=1. In particular B=C×D is 18-dimensional and has determinant one.

Add arrows f:u→s and g:s→u. Kill all mixed products of old radical elements with f or g, and prescribe

    fg=a₁b₁a₂b₂,       gf=cd.

Both right sides are nonzero two-sided socle elements; all associativity conditions follow because their products with the radical vanish. The resulting A has dimension 20 and Cartan determinant 1−2·1=−1 by the two-by-two determinant lemma. Both new compositions are active. In Q=A/rad B they give a square-zero two-cycle, so A is singular. Explicitly,

    f⊗g − a₁⊗(b₁a₂b₂) + c⊗d

is a Hochschild one-cycle. The reverse products (b₁a₂b₂)a₁ and dc vanish. Its image f⊗g in Q is nonzero in HH₁ by the preceding calculation. The argument applies to arbitrary old hosts with these corner and socle conditions and uses no old grading, although this small example itself admits a positive grading.

## Mixed necklaces in higher degrees

Over characteristic zero use the reduced cyclic chain complexes relative to E. Choose an E-bimodule complement to I in rad A lifting P. In the complex CC(A)/CC(B), project onto CC(Q). The kernel L in degree n is spanned by signed cyclic necklaces of n+1 radical letters with at least one old letter from I and one letter lifting P. Indeed the pure-I part was removed and the pure-P terms map isomorphically onto the underlying Q chains. The ideal condition makes this sequence one of chain complexes even when products of two P lifts have both kinds of output. If both A and B have finite global dimension, their reduced complexes are acyclic and the connecting morphism gives

    reduced HC_n(Q) ≅ H_{n−1}(L)      (n≥1).

In particular a shortest mixed closed word of length m forces reduced HC_n(Q)=0 for n<m. More generally dim HC_n(Q) cannot exceed the dimension of the mixed necklace space in length n. For instance let P²=0 and let the three successive arrow spaces of an isolated directed triangle in Q have dimensions p,q,r. Its p q r necklaces survive independently in HC₂(Q). If these are the only arrows of Q, finite A requires

    pqr ≤ p dim I₂₁ + q dim I₃₂ + r dim I₁₃ .

The actual connecting map on this triangle sends its three-arrow tensor to the sum of the three length-two cyclic tensors obtained by multiplying an adjacent pair into I. Thus the locations and ranks of genuine compositions matter. The companion [three-stratum calculation](2026-11-19-215958-composable-rectangles-and-arbitrary-terminal-to-source-arrows.md) gives a negative algebra whose triangle has a nonzero connecting image and whose trace quotient passes the entire HH₁ test.
