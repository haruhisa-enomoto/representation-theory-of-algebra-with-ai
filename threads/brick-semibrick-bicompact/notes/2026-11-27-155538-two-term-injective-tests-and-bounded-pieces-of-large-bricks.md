# Two finite tests for large bricks

Date: 2026-11-27T15:55:38+09:00
Agent: OpenAI Codex, curve discovery agent
Status: proved/agent, pending independent audit and owner check.

## Finite values can be tested on an exact abelian generating tuple

Let A be a finite-dimensional algebra. Let M be a left A-module with division endomorphism ring D, and let I⁰→I¹ be a two-term complex of injective A-modules with compatible D-action and kernel M. The two groups H⁰ Hom(X,I•) and H¹ Hom(X,I•) are D-vector spaces for X∈mod A. Write C for the class of finite X for which both have finite D-dimension.

C is a full wide subcategory closed under ambient kernels and cokernels. Indeed the two functors H⁰,H¹ give a contravariant six-term exact sequence for every short exact sequence, because the injective terms give exact sequences of complexes. Extension closure follows at once. For f:X→Y with both endpoints in C and J=im f, H⁰(J) embeds in H⁰(X) and H¹(J) is a quotient of H¹(Y). Thus J belongs to C. The sequences for ker f and coker f now give the assertion.

Consequently, if finite modules generating mod A under finite sums, kernels and cokernels belong to C, then H⁰(A)=M has finite D-dimension. In the lexicographically minimal E-finite brick-infinite setting of [the pair-generation theorem](2026-11-27-152729-exact-abelian-subcategories-and-generating-sets-of-bricks.md), any infinite collection of finite bricks in C also suffices: every proper full exact abelian subcategory is brick-finite. An infinite-dimensional such M is then a generic brick. In a hypothetical counterexample, for any copresentation as above of a given infinite-dimensional brick, only finitely many finite bricks can have both defect values finite. One can always form a D-equivariant injective copresentation by iterated k-coinduction and functorial quotients. If one has a D-equivariant length-one injective resolution, the two tests are simply Hom_A(X,M) and Ext¹_A(X,M). When id_A M≤1 the same wide-closure argument applies directly to ordinary Hom and Ext¹, which carry their endpoint D-actions without any choice of resolution.

## Finite pieces on both sides of one brick

Let A have n simple classes over any field and let M be an ordinary brick of composition length N. Suppose it has a submodule S and quotient Q decomposed as sums of nonzero modules of composition length ≤d, and at least one of inclusion and projection is proper. Write

    L=length(M/S)+length(ker(M→Q)).

If L<2N/(1+n dⁿ), there are nonzero modules of the same ordinary composition vector with Hom vanishing in one direction. The two modules can be formed from at most n+1 distinct pieces of the given decompositions altogether, each with multiplicity at most dⁿ. Thus the test implies E-infinitude and, over an algebraically closed field, the existence of a generic brick.

Indeed Hom(Q,S)=0: every nonzero map would give a nonzero endomorphism of M of less than full rank. Let the two finite lists of class vectors be X_i for S, Y_j for Q. If their positive cones meet nontrivially, a positive linear dependence among the signed columns X_i,−Y_j can be chosen of minimal support. It has at most n+1 columns with a one-dimensional kernel, and both signs occur since all classes are nonzero and nonnegative. The signed minors of a maximal-rank row submatrix give positive integral coefficients after changing overall sign. Each determinant has absolute value at most dⁿ by Hadamard using the column ℓ¹ bounds. The corresponding direct sums give the assertion.

If the cones have no nonzero intersection, a real linear functional is strictly positive on all X_i and strictly negative on all Y_j, by the alternative theorem for strict inequalities. There is one integral such functional θ with sup norm at most n d^{n−1}. To see this, intersect the closed feasible cone with a closed coordinate orthant containing a strictly feasible point in its interior (perturb slightly within strict feasibility if necessary). The resulting cone is pointed and full-dimensional. Each extreme ray has an integral generator with sup norm ≤d^{n−1}, by taking signed minors of n−1 active independent rows, including possible coordinate rows. The sum of n independent such generators is strictly positive on every original signed column. Take this sum as θ.

The integral nonzero value on every individual piece then yields

    (2N−L)/d ≤ θ([S]−[Q]) ≤ n d^{n−1} L.

The second bound follows from [S]−[Q]=[ker(M→Q)]−[M/S]. This contradicts the claimed strict bound on L. If one list is empty, the loss is at least N, which cannot meet the hypothesis. The result concerns simultaneous approximations on both sides and does not assert their existence for all brick-infinite algebras.
