# Ring epimorphisms and faces of matrix ranks

Date: 2026-12-20T15:49:33+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use unital k-algebras, possibly infinite dimensional, and left modules.
Write F(R) for the category of finitely presented additive covariant
functors on finitely presented R-modules with values in abelian groups.
These functors and their maps automatically have k-linear values and
maps by the action of scalar morphisms. Write E_R for the underlying
space functor. For finite-dimensional R this agrees with the earlier
[category of tests](./2026-12-20-152504-full-exact-embeddings-and-the-size-of-endomorphism-rings.md).

We use Freyd's free abelian category theorem. F(R) is abelian and
exact functors out of it are specified up to natural isomorphism
by the object assigned to E_R with its R-action. The R-action
uses left multiplication. This is the one-object preadditive
category case of [Barbieri-Viale and Prest](https://arxiv.org/abs/1604.00153v2),
arxiv-source.tex lines 165–176, 183–211 and 214–225. Concretely an
R-action gives kernels for Hom out of finitely presented modules
using free presentations, followed by cokernels from functor
presentations. The construction respects k-linearity. The size
of each object for an additive size is a finite integral combination
of sizes of matrix kernels. Indeed finitely presented modules
have cokernels and the kernel of a map of representables is
represented by the module cokernel.

## 1. Which sizes are under consideration?

Fix an ultrafilter on an arbitrary index set and positive integers
n_i. Take families of finite k-spaces V_i with dim V_i=O(n_i),
with families of linear maps. Divide out the families of negligible
dimension, meaning lim dim V_i/n_i=0 along the ultrafilter. Call the
resulting category V. It is abelian and every short exact sequence
splits. Explicitly maps are families modulo maps of negligible
rank, kernels and cokernels are computed componentwise, and
denominators with negligible kernel and cokernel are inverted by
componentwise partial inverses. This follows from splitting before
passing to the Serre quotient. The size lim dim V_i/n_i is faithful
and additive.

Write M_k(R) for the sizes on F(R) induced by k-linear exact
functors to any such V, normalized to be one on E_R. Equivalently
take unital k-algebra maps R→End_V(E) with E of size one. This is
a matrix rank ultraproduct description. One can take dim E_i=n_i
after changing the normalizing sequence on a set of full ultrafilter
measure. The topology is pointwise convergence on tests, equivalently
on matrix ranks. For λ∈M_k(R) write D_λ=F(R)/{tests of size zero}.
The functor to V factors faithfully through D_λ. No assumption that
every abstract nonnegative size has this approximation is needed.

For finite-dimensional A over any k,

    M_k(A) = C(A).                                                    (1)

Indeed finite-module limits give the indicated actions by taking
an ultrafilter. In reverse, represent the action on a k-basis
containing 1 by matrices, lift 1 by the identity, and extend
k-linearly to maps f_i:A→End_k(E_i). Intersect the kernels of

    f_i(ab)−f_i(a)f_i(b)

over basis pairs. The resulting spaces have negligible codimension.
On these spaces the identity holds for all pairs by bilinearity,
and they are invariant under every f_i(c) since both sides applied
to f_i(c)v equal f_i(abc)v. This gives genuine finite modules
with unchanged limiting ranks. Compare [Elek](https://arxiv.org/abs/1512.03959v2),
arxiv-source.tex lines 584–675, for the finite-field rank spectrum
and repair argument. Here a finite basis suffices even over infinite k.

## 2. Restricting coefficients

**Theorem.** Suppose A is finite dimensional and

    φ:A→S=Mat_l(R)

is a k-algebra homomorphism such that restriction on all modules
is fully faithful, equivalently a ring epimorphism. There is
a Serre quotient P:F(A)→F(R), given by E_A ↦ E_R^l with action φ.
If M_k(R) is nonempty, it identifies homeomorphically and affinely
with the closed face of C(A) cut out by all tests in ker P. The
formula is

    j(λ)[G] = λ[P G]/l.

Every coordinate on M_k(R) is recovered by a finite linear
combination of coordinates on the face. Restriction induces
D_{j(λ)}≃D_λ. In particular the statement applies to further
ring epimorphisms out of R by composition and passage to matrices.

**Proof of the quotient assertion.** The existence of P follows
from the preceding universal property. Put C=F(A)/ker P. Its induced
functor to F(R) is faithful exact and reflects isomorphisms. We
recover the whole S-action on the image E of E_A in C.

Here is the [finite graph argument](../../brick-semibrick-bicompact/notes/2026-11-27-201049-countable-rank-values-for-epimorphic-finite-module-limits.md#finite-equations-for-an-epimorphic-coefficient).
By the adjunction counit for fully faithful restriction the map
S⊗_A S→S is an isomorphism. For s in S take a free left A-module
mapping onto S with two designated basis vectors mapping to
t₀=1,t₁=s. Then 1⊗e₁−s⊗e₀ is a finite sum Σ_j c_j⊗u_j, with
c_j∈S and u_j relations of this presentation. Write
u_j=Σ_i a_{ji}e_i on the finite list used, with images t_i.
In every left S-module the graph y=sx is exactly the projection
onto coordinates 0,1 of the solutions of

    Σ_i a_{ji}z_i=0 for all j.

Indeed z_i=t_i x gives a solution, and multiplication of the
equations by c_j and summation gives y−sx=0. This uses finitely
many A-linear module equations with auxiliary variables.

Take the same kernel and projected image on E. Its first projection
is an isomorphism after applying the faithful functor to F(R),
as can be checked on all finitely presented R-modules by the graph
description. It is thus invertible already in C. The second projection
now provides the desired map on E. Faithfulness gives the ring
identities and agreement with the A-action. Taking the first diagonal
idempotent gives an object with R-action, and the matrix units
identify its l-fold sum with E, compatibly with φ. This constructs
an exact functor F(R)→C by the free abelian property. Its composite
back into F(R) is the identity by checking E_R and its action.
The other composite is the identity after precomposing with the
quotient F(A)→C, by the same check on E_A. It therefore is the
identity on C by the universal property of the quotient. This
proves the assertion on categories.

**Proof of the face assertion.** Composing a realization of λ
in V with P and rescaling gives a point of C(A) by (1). Conversely
realize a point of C(A) vanishing on ker P in V. Faithfulness of
size there forces the action functor to factor through F(R).
The new E_R has size 1/l. Renormalize to obtain a point of M_k(R).
Thus we obtain exactly the asserted face, a simultaneous zero set
of nonnegative continuous affine functions. Since P is essentially
surjective each coordinate is recovered using one A-test, hence
finitely many Hom coordinates, proving both inverse continuity and
injectivity. Passing to the further quotient by all zero-size tests
proves the last equivalence.

If R has no nonzero finite-dimensional k-module, the face lies in
B(A), the closed convex hull of the boundary. Indeed a positive
mass of a fixed indecomposable splits off that finite point from
any element of C(A), by separating that summand in approximants
and using the almost split multiplicity test. A finite point on
the face would give a nonzero evaluation into finite k-spaces
factoring through F(R), hence a nonzero finite-dimensional R-module.

## 3. A useful coefficient algebra

For m≥0 let

    R_m = k(t) *_k k⟨x₁,…,x_m⟩,

the free product identifying k. Its actions are tuples consisting of
an operator t with all nonzero polynomials invertible and m further
operators without relations, including no commutation requirement
with t. If k is algebraically closed, M_k(R_m) is exactly the
space of limiting normalized ranks of all polynomial matrices on
finite tuples (T,X₁,…,X_m) such that

    dim ker(T−a)/dim T → 0                    for each fixed a∈k.     (2)

Here dim T means the size of the matrix. For actions in V take
component representatives. Conversely (2) makes every nonzero
polynomial invertible in V, so the action extends. The limiting
polynomial ranks determine all ranks. For a rational coefficient
in t introduce variables for the denominators with equations
p(t)z=y for p≠0, using unique solvability in V. Linearize sums
and products with further variables in the same way. This expresses
kernel sizes by polynomial matrix tests. One can equivalently
use an ultrafilter throughout.

This algebra has no nonzero finite-dimensional k-modules. The
next construction uses t to vary a stable factor, while the other
operators occur in extension classes between two such varying
factors.
