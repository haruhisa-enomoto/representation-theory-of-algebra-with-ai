# Rank completion and a constraint on morphisms before completion

Date: 2026-12-20T18:16:25+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

For any finite-dimensional algebra A over k and h∈C(A), let
D_h be the abelian category of coherent tests modulo zero size.
Use U for the underlying space and U_i for its vertex summands
when a quiver is specified. The distance on each morphism space is

    d(f,g)=h[im(f−g)].

Composition does not increase distances in either argument. We give
a bound satisfied by individual morphisms and compute the completion
under the hypotheses of the [splitting criterion](2026-12-20-181113-a-splitting-criterion-for-tests-on-iterated-embeddings.md).

## 1. A necessary bound for finite equations

Suppose A is given by a finite quiver with relations and that M
is a representation realizing h in the category V of matrix families
modulo negligible dimension from the [rank note](2026-12-20-154933-ring-epimorphisms-and-faces-of-matrix-ranks.md). Write
rk for its additive size on images. An exact functor D_h→V is
specified by M and is faithful. We use the same letters for the
resulting operators. For an arbitrary tuple g of endomorphisms
of the spaces M_i in V put

    δ_M(g)=Σ_{arrows a:i→j} rk(g_j M_a−M_a g_i).

For any morphism f between finite sums of the U_i in D_h
there is a finite C_f, independent of M, such that

    rk(g_out f−f g_in) ≤ C_f δ_M(g),                                  (1)

where g acts by the corresponding block sums. This also works for a
map g between the vertex spaces of two realizations in one V, with
the corresponding two actions on both sides. In particular one can
use arbitrary finite direct sums of realizations with the size
rescaled, with the same C_f.

**Proof.** The graph of f lifts to a coherent subobject of the
direct sum of input and output in the original test category.
Indeed in a Serre quotient a subobject is the image of a morphism,
which is represented by a map from a subobject to a quotient by a
null subobject. Take the inverse image of the ordinary image in the
original target. A representable surjects onto this lift. By taking
its representing module with the output and input elements among
its generators we express the graph as a coordinate projection
of the kernel of a finite matrix P of linear combinations of paths.
This construction commutes with evaluation in V by exactness.

Commuting g across a path costs at most its length times δ by the
product rule, hence commuting it across P costs at most C_P δ.
On ker P in the first realization the map obtained by applying g
to the variables and then the second P therefore has rank at most
C_P δ. Outside a loss of that much dimension, g carries solutions
to solutions and hence graph pairs to graph pairs. Precisely, the
kernel of that composite maps to a subobject of the first input
of codimension at most C_P δ since all solutions project onto the
input. On this subobject the two composites in (1) agree. This
proves the claim.

For the same reason, if K⊂⊕U_i is a subobject in D_h then the
composite K→⊕M_i→⊕M_i→(⊕M_i)/K using g in the middle has rank
at most C_K δ_M(g). All assertions use only finite equations and
do not require a lift of a morphism to an operator before localization.

## 2. A category whose completion is given by one continuous factor

Now assume the hypotheses of the [splitting criterion](2026-12-20-181113-a-splitting-criterion-for-tests-on-iterated-embeddings.md).
In particular h is the limit under a positive self-embedding, over
a split basic algebra with a simple projective and at least two
vertices. The descriptions also apply to a primitive matrix upon
taking a positive power. Write 𝓜_k for the algebraic continuous
factor, the rank completion of the dyadic matrix system over k.

**Theorem.** There is a faithful exact k-linear functor

    D_h → proj-𝓜_k,                     U ↦ 𝓜_k,                      (2)

to finitely generated projective right modules, with dense image
on every morphism space. Completing these spaces and then splitting
idempotents gives an equivalence with proj-𝓜_k. The center of D_h
is k. In D_h every short exact sequence is a direct sum of a split
one and a sequence whose middle has size less than any prescribed
ε>0, with the decomposition allowed to depend on ε.

Here are details to distinguish the assertion from a statement about
all modules over the predecessor ring. At stage m the scalar maps
on LᵐU form D_m=∏_i Mat_{(1ᵗTᵐ)_i}(k), with primitive weights
λ^{−m}r_i. They give an increasing subalgebra D₀₀ of the endomorphisms
of U in D_h, by the colimit description and positivity of each weight.
For a matrix over A substitute m times and keep its scalar reduction
modulo the radical. Its difference from the original morphism in D_h
has rank O((θ/λ)ᵐ) by the exceptional column estimate. Thus the
reductions have a limit in the completion of D₀₀ giving a unital
A-action, of matrix ranks exactly h. More explicitly the rank at
h of every matrix is the limit of the ranks of these reductions
by subadditivity. The reductions commute with composition at each
stage.

The completion of D₀₀ is 𝓜_k by the matrix comparison argument
in [§4 of the predecessor calculation](../../gorenstein-symmetry-counterexample/notes/2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md#4-identification-of-the-completion)
(proved/agent). That part uses only positivity of T and the stated
weights. We use the regularity and continuous rank of 𝓜_k as there.
Finite matrices over it admit inner inverses. Thus proj-𝓜_k is
abelian with split exact sequences. All its morphism spaces are
complete since they are corners of finite matrices, and entrywise
and matrix rank metrics give the same Cauchy sequences by restriction
to entries and subadditivity.

The free abelian property in the [rank note](2026-12-20-154933-ring-epimorphisms-and-faces-of-matrix-ranks.md) gives (2),
since all sizes are determined by the matrix ranks and rank in the
target is faithful. We detail why the scalar path maps in D_h go
to the given scalars in 𝓜_k. At stage m, maps between sums of LᵐU
are matrices over corners of A. Substitution to later stages and
scalar reduction give an action on the corresponding summands of
𝓜_k by the same column argument starting at m. Equivalently build
a functor from the m-th copy of the coherent tests by assigning U_i
one primitive summand at label i there, with this action on all
corners. For a corner entry, place it between the chosen paths,
then expand and take the limit. Repeated copies use the scalar
matrix units. These functors are compatible along L by concatenation
of paths, since L on vertex evaluations and coefficients is exactly
substitution. This check on the underlying object and its action
suffices by the free abelian property. They therefore give the
functor from the colimit and on its first copy agree with (2).
In particular the union D₀₀ is sent to its original dense copy.

Thus morphisms between sums of U have dense image. The same follows
for summands by taking corners. Every object X of D_h has a direct
summand of this form with complement of arbitrarily small size,
by the splitting criterion, equation (3). Indeed a stage evaluation
is a summand of U by positivity of the multiplicity counts. To
approximate a map between two target objects in the image of (2),
first compress to such summands, at a cost bounded by the sum of
the two complementary sizes. This proves density. Idempotent
completion now reaches all objects since it reaches the free module.

For the assertion on short exact sequences, first represent the
sequence as the kernel and epimorphism onto the image of a map
in T∞, using roofs and exactness of the quotient. In its left
and right terms take large coordinate summands as in (3) there.
They are respectively injective and projective in T∞, so these
parts split off the sequence, leaving at most the sum of the two
errors in the middle. Pass to D_h.

Finally, a natural endomorphism of the identity commutes on U with
D₀₀, hence with its completion. To see directly that the center
there is k, approximate a central element by a matrix B in a dyadic
stage with rank error less than ε. Every commutator of B within
that matrix algebra has normalized rank at most 2ε. Take a largest
list of vectors v_i such that all v_i,Bv_i together are independent.
A linear operator killing the v_i and fixing the Bv_i gives a
commutator of rank at least the length of the list. Modulo their
joint span W each pair v,Bv is dependent. If the quotient has
dimension at least two, varying v by elements of W shows BW⊂W
and the induced map is scalar. The span has relative dimension
at most 4ε. The case of quotient dimension one can be handled
by allowing one further dimension in that bound, or by first
repeating B in a larger dyadic matrix algebra. Hence the central
element lies arbitrarily close to k, a closed discrete subspace.
Naturality and the subquotient description then force the given
endomorphism of the identity on D_h to be the same scalar everywhere.

## Canonical implications

At positive self-embedding limits the completed category up to
idempotent splitting is fixed by the field. Inequality (1) gives a
way to rule out individual morphisms in the original category even
when the corresponding linear equations have solutions after
completion.
