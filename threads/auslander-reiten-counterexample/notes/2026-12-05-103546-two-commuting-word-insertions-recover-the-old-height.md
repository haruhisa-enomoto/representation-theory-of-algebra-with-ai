# Two commuting word insertions recover the previous height

Date: 2026-12-05T10:35:46+09:00
Agent: OpenAI Codex, injective-module assignment.
Status: proved/agent.

Fix an alphabet of size m≥2 over any field. The module of height n is the vector space on the words of lengths 0 through n. Write o,t for its projections to the empty word and to all words of length n. For each letter i let l_i and r_i prepend and append i when the result has length at most n, and act as zero on words of length n. Write l_i*,r_i* for the partial inverse deleting that letter when it occurs at its designated end, zero otherwise. Here a star is a formal separate generator; no form is presumed on a module.

Let A denote the following finite algebra presentation. The idempotents o,t commute; put p=1−t. Both families b=l,r satisfy b_i=(1−o)b_i p, b_i*=p b_i*(1−o), b_i*b_j=δ_ij p, and Σ_i b_i b_i*=1−o. Require [l_i,r_j]=[l_i*,r_j*]=0. At the root l_i o=r_i o and o l_i*=o r_i*. The preceding word spaces are modules. These relations are symmetric under the formal dual anti-involution exchanging each letter with its star.

## The penultimate subspace

On every module and for each a the relations give

    l_i* t l_j = δ_ij(p−r_a* p r_a).

Indeed insert t=1−r_a*r_a and commute both creation and deletion pairs. By symmetry the same operator u occurs as the i-independent l_i* t l_i and the j-independent r_j* t r_j. As t preserves o and 1−o, the decomposition by the l-ranges on 1−o gives t l_i=l_i u and l_i*t=u l_i*. The same holds with r. Thus u is an idempotent in p. The operators at right and left produce the same penultimate subspace without imposing separate second-level relations.

It is necessary to check that o commutes with u. On pV the equality locus of all l_i v=r_i v is exactly opV. In fact write v=ov+Σ_j l_j l_j*v. Given j, choose i≠j. In the equality for i the component in the l_j range gives l_j r_i l_j*v=0, because the part r_i ov=l_i ov belongs to the l_i range. We have u l_j*v=l_j*t v=0, so r_i l_j*v belongs to pV since t r_i=r_i u. Both l_j and r_i are injective on pV, whence l_j*v=0. This proves the equality locus assertion. For v∈oV, l_i u v=t l_i v=t r_i v=r_i u v. Hence uo=ouo. Applying the formal anti-involution gives ou=ouo as well.

## Extension and deletion

Define G(V)=pV with new o′=po, t′=u, and all letter maps compressed by p on the two sides. Its defining relations follow directly. For example (p l_i* p)(p l_j p)=δ_ij(p−u). The sum of the compressed range projections is p−po. The creation commutations persist since the uncompressed leftmost creation kills t; for deletions use the corresponding range property. Root equality and its dual restrict because o and u commute and t l_i=l_i u=t r_i on oV.

Define F(V)=V⊕(tV)^m. Its o′ is the old o on V, and its t′ is the whole new summand. The upper-left blocks of all operators are their old matrices. The new bottom-left blocks of l_i are the column inserting t in row i. For the new bottom-left block of r_j use row-i coefficient

    W_ij = t r_j l_i* t + δ_ij ot.

All other creation blocks are zero. The deletion blocks are the formal transposes with starred old coefficients. The m×m matrix W is invertible with its displayed starred transpose: in W*W, summing over i on t(1−o) gives δ_jk by r_j*r_k=δ_jk p and Σ l_i l_i*=1−o. The t insertions can be dropped at the internal stages since r_j l_i* carries t(1−o) into t(1−o), using t r_j=r_j u and u l_i*=l_i*t. The computation for WW* is symmetric, and on ot the matrix is the identity. This proves both partial decomposition relations for the new right letters; on the mixed old/new target blocks, the old right creation kills t and the adjoint right deletion has range in p, while W has both ends in t. For the commuting creations, the bottom block of r_j′ l_i′ on an old input has kth entry W_kj t l_i=δ_ki t r_j, the same as l_i′ r_j′. The top blocks commute already. The deletion verification is dual. At the old root away from t the two root actions agree by hypothesis, and at ot the δ_ij term of W supplies their common inclusion and projection. All constructions are finite sums, fixed idempotent images and matrix blocks, hence exact on arbitrary modules.

Applying G after F recovers V with its old operators and t. In the other order the l_i identify the new t1 copies with the summands of t(1−o)V, so FG(V) is naturally (1−ot)V. For the new right terminal maps, use the identity

    l_i* r_j = p r_j l_i* + δ_ij p o,

obtained by composing on the right with o and with the l_k l_k* and summing. This gives exactly the suffix matrix W after compression of the old pV. The adjoint equation checks deletions. The component ot is an isolated central idempotent: all four letter families kill it on either side. The additive equivalence from all A-modules to the (1−ot)-block has G as both adjoints, extended by zero on ot. The same conclusions hold on derived module categories of the ordinary A.

The height-zero word module is the simple projective supported on the central k summand ot. The forward functor sends each finite-height module to the next. Thus they are all projective simples of the ordinary A, mutually orthogonal in all degrees and scalar on the diagonal. In particular A is not homologically smooth, by the finite mod-characteristic rank of the Euler pairing for a perfect diagonal. This example concerns an ordinary finite **presentation**, not a finite-dimensional A. The ordinary Morita kernel on each side is finitely generated projective: its regular images are finite since the exact forward and backward operations all preserve coproducts, and both sides have the other as adjoint.

## A finite derived chart and its excess

There is a convenient finite dg model with this H⁰ but possible negative cohomology. Split the four colors ot, o(1−t), (1−o)(1−t), (1−o)t, leaving ot isolated. Write R,I,E for the latter three. The one-sided decomposition Θ_l:(R⊕I)^m→I⊕E is an inverted finite matrix. The root equalities in both orientations allow the second decomposition to be specified as Θ_r=Θ_l diag(1_R^m,V), where V is one freely given invertible matrix on I^m. This description is equivalent already in ordinary modules including the specified inverses. Adjoin the commutation relators [l_i,r_j] only on the possible domain R⊕I and target I⊕E, and the two-sided dual relators on their possible domains I⊕E and targets R⊕I, by degree −1 free cells. On height modules the matrix inversions are homological localizations of the free quiver chart, and their mapping computations can be done before localization. The relative diagonal resolution shows the derived Hom of two marks is supported in degrees 0,1,2. Degree zero and one agree with Hom and Ext¹ in modules over H⁰, since these are objects of the heart of the standard connective t-structure. Thus all degree-one groups vanish, and degree zero is scalar on the diagonal, zero off it.

For n≥1 let i_n=Σ_(1≤j<n) m^j, e_n=m^n, p_n=1+i_n, v_n=i_n+e_n=m p_n. The degree-two dimensions are χ_nm−δ_nm, with

    χ_nm=1+(1−m²)i_n i_m+e_n e_m−m p_n v_m +m² p_n v_m +m² v_n p_m.

Here the two last terms count all creation and deletion commuting-square cells. Thus the finite dg realization by these relators introduces substantial positive-degree cochains. No propagation of the ordinary F,G or sign cancellation on this dg chart has been proved in this record.

## A version with unimodular terminal multiplicities

The ordinary construction also works for a connected finite directed multigraph Q with at least two entering and two leaving edges at every vertex. Write V_ab for the space of words (paths) from a to b. At V_aa there is a split empty-root copy of the same W, with maps i_a:W→V_aa, c_a:V_aa→W. The other V_ab have empty root zero. Denote these projections by o_ab. Each V_ab has a top t_ab commuting with o_ab; the restriction of t_aa to i_a W is the same idempotent η of W at every a. For an edge i:c→a, left insertion maps V_ab to V_cb. For j:b→d, right insertion maps V_ab to V_ad. They vanish on the appropriate top. On each V_cb the left range decomposition of 1−o_cb consists of all prefixes i out of c, with initial spaces (1−t_ab)V_ab. On V_ad the right decomposition consists of all suffixes into d. Impose both the creation and deletion squares where defined. The common root conditions are l_i i_a=r_i i_c for i:c→a and the transposed conditions. All of these are finite algebraic relations, with colors realizable as a finite product of matrix vertices.

The same calculation with a suffix k leaving b shows that l_i* t_cb l_i is the idempotent u_ab independent of the choice of prefix i entering a and of suffix k leaving b, and equals r_k* t_ad r_k. Distinct prefix blocks with a fixed starting vertex have zero off-diagonal; similarly for distinct suffixes with a fixed end. To prove that u_aa preserves the root and the new root-top cutoff is common, start with a family v_c∈(1−t_cc)V_cc satisfying l_i v_a=r_i v_c for every i:c→a. For each possible first edge j out of c, choose i≠j also out of c. Decomposing the equality into the left j-range gives l_j r_i l_j* v_c=0, except for the old root contribution: r_i o_cc v_c is in the left i-range by root compatibility. The same two injectivity steps as above give l_j*v_c=0. Thus every v_c comes from its root. The root coefficients agree across each edge since both expressions for its root insertion have kernel just ηW on root inputs. As v_c is in the complement of t, its root coefficient lies in (1−η)W; connectivity gives one common coefficient. Apply this result to v_c=u_cc i_c w and use the formal dual. This proves the root and cutoff conditions on G. The dual argument uses the at least two edges entering each vertex.

The new top at V_cb under F is the direct sum of t_ab V_ab over all edges i:c→a. The block of a right insertion j:b→d from the old top of V_cb to the new ith component is r_j l_i* on its nonroot portion, with the source and target top projections as above. Its root portion is zero except for i=j; there it is i_a η c_c. The two partial-unitary identities follow by summing over the available prefixes or suffixes; on the root portion they simply identify the two copies of the list of edges from c to d. The square and inverse checks are blockwise the same computations as for one vertex, with this common root identification. Hence GF=id, and FG removes the common ηW isolated at length zero. The standard module at height n on all words of lengths at most n is reached from the single W=k height-zero mark and is a projective simple.

For Q with adjacency matrix C=[[2,1],[1,1]] these hypotheses hold. The matrix of top multiplicities for the nth mark is C^n, and that of history multiplicities is 1+C+⋯+C^n. C has determinant 1, so update of the tops by left multiplication by C and the addition of the next top to the histories is an integral unimodular linear recurrence on these finite arrays. The usual nonunit reciprocal-eigenvalue obstruction for equal ternary branching does not apply to this example. The ordinary algebra still fails smoothness by the same projective-simple Euler argument.
