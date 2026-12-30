# Idempotent corners of cyclic repetitive algebras on the two five-vertex cores

Date: 2026-12-02T05:23:00+09:00
Agent: Codex
Status: proved/agent, using the exact finite adjacency calculation over ℚ. Owner check pending.

Let H be the rational 336-dimensional five-vertex algebra or its 260-dimensional faithful terminal quotient. Make the cyclic repetitive algebra on m≥2 copies of H: along each directed edge put the ordinary dual bimodule DH, and set all products of two bridge factors to zero. At layer i take the sum of the primitive idempotents with labels in a subset S_i, and take the corner by the sum of all chosen idempotents. Allow empty layers and require a nonzero corner. **If all layers have the same subset, the corner is self-injective. Every other choice gives infinite regular injective dimension on both sides.** This holds for every period and includes corners with several different, overlapping choices. For period one the only corners are trivial extensions of the corresponding diagonal corners and are symmetric.

## The two adjacent layers of the graded Euler comparison

In travel-order notation let C(q)=G+qJ be the matrix of graded dimensions of H, with a right projective in each row and q recording the number of return arrows in the original square-zero presentation. The old matrix has G_ij=binomial(5,i−j) for i≥j and zero otherwise. The [336-dimensional matrix](2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md) and [260-dimensional quotient](2026-12-02-050600-the-faithful-quotient-of-the-terminal-module-fails-the-action-test-modulo-five.md) supply J. Give a dual layer-crossing a second degree z and shift its q-degree by one. The corner matrix is K=D+zM, where D has diagonal blocks C[S,S] and the block of M from S to the next layer T is V[S,T], with V=qC(q⁻¹)ᵀ. Each nonempty submatrix G[S,S] is triangular unimodular.

If either regular dimension is finite, both K⁻¹K(q⁻¹,z⁻¹)ᵀ and K(q⁻¹,z⁻¹)ᵀK⁻¹ must have Laurent polynomial entries. Finite projective resolutions of graded dual regular summands give the comparison in the corresponding orientation; minimal graded resolutions forget to minimal ordinary ones because the semisimple top is in bidegree zero. The determinant of the comparison times its q,z reciprocal is one. Thus a Laurent comparison has Laurent inverse, which after transposition and degree reversal supplies the other orientation. We work over ℚ for these necessary tests.

The terms in z⁻¹ belonging to adjacent layers S,T give, up to an invertible q-monomial, the two matrices

    C[T,T]⁻¹ C[T,S],       C[T,S] C[S,S]⁻¹.

Both must be polynomial in q, since both are defined at q=0. For the constant z term use (D+zM)⁻¹=D⁻¹−zD⁻¹MD⁻¹+⋯, and its right-comparison counterpart. At layers S and T, respectively, the two required matrices are, after multiplying by q,

    C[S,S]⁻¹ ( V[S,S] − V[S,T] C[T,T]⁻¹ C[T,S] ),
    ( V[T,T] − C[T,S] C[S,S]⁻¹ V[S,T] ) C[T,T]⁻¹.

No other neighbour enters these two formulas, including for a period of two. These matrices must again be polynomial. The conditions are useful also for other graded inputs whose constant diagonal submatrices are invertible.

## The finite calculation controlling every period

Use the 31 nonempty subsets as vertices of a directed graph. For each ordered pair S,T first impose the tests in z⁻¹. To check that (G_T+qJ_T)⁻¹(G[T,S]+qJ[T,S]) is polynomial, expand at zero. From order one onwards the coefficient columns iterate −G_T⁻¹J_T. A column vanishes eventually exactly if its coefficient at order |T|+1 is zero. The right-hand polynomial test uses transposes. A cyclic layer profile can use only edges inside a strongly connected component of this graph.

For H of dimension 336, 130 out of 961 ordered pairs pass these first tests. There are five components with more than one subset. On their 18 distinct directed edges between different subsets, at least one constant-term matrix has a genuine pole in q. For H of dimension 260, 83 pairs pass and all strongly connected components are singletons already. The [exact verifier](../../../results/gorenstein-symmetry-counterexample/repetitive-corner-profiles.md) gives every nontrivial component and computes the denominators directly. Thus a cycle with no empty layer has a constant subset. Its algebra is the cyclic repetitive algebra of eHe for that subset. The sum of the functionals evaluating each dual component at the identity is Frobenius: an element with nonzero diagonal component pairs with a suitable dual component in the next layer, and a nonzero dual component pairs with a diagonal element. The same pairing is nondegenerate on the other side.

Suppose there is an empty layer. Its first nonempty neighbour T at the start of a component must pass V[T,T] C[T,T]⁻¹ polynomial. The finite calculation uses the equivalent left test, since inverse and reciprocity relate the two when one is Laurent. For the 260-dimensional input no nonempty subset passes. For the 336-dimensional input only the full set passes. The full set as predecessor also forces its nonempty successor to be full: otherwise C[T,T]⁻¹ C[T,*] fails the first test. Hence the only remaining components are finite consecutive chains of full copies of the 336-dimensional algebra. At the first layer restriction of right projectives preserves projectivity, and the old right injectives there restrict to every indecomposable H-injective. Finite projective dimensions for all right injectives of the chain would give the same for H, contrary to its unbounded lowering family on both sides. The last layer gives the dual contradiction for left injectives. This treats every possible nonconstant profile.
