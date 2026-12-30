# A splitting criterion for tests on iterated embeddings

Date: 2026-12-20T18:11:13+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a split basic finite-dimensional k-algebra with n≥2 vertices.
Write S_i for its simples and U_i for the test X↦e_i X. Suppose **one**
vertex t has A e_t=k e_t. Let F be a k-linear fully faithful exact
endofunctor of mod A. Assume the multiplicity matrix

    T_{ij} = dim U_i(F S_j)

is strictly positive. A primitive matrix works too, by taking a power.
Use finite left modules. Let λ be the Perron root, r the right Perron
vector of sum one and ρ the left vector with ρr=1. Put U=⊕ U_i.
For the motivating example take the auxiliary directed algebra in the
[Gorenstein symmetry construction](../../gorenstein-symmetry-counterexample/notes/2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md)
(claim 278 there, proved/agent). We use its argument with columns.
Neither preservation of first extensions nor directedness beyond the
one simple projective is required here.

Write B=F(A) for the abelian category of coherent covariant tests
on mod A in the [embedding theorem](2026-12-20-152504-full-exact-embeddings-and-the-size-of-endomorphism-rings.md), and L H=H∘F.
Consider two scales of observation,

    T∞ = B / {H : LᵐH=0 for some m},
    D  = B / {H : h[H]=0},

where h is the common limiting profile of the FᵐX for X≠0. Thus
in the first quotient a test disappears when it vanishes on a
whole image of Fᵐ. In the second it suffices to be sublinear there.

**Theorem.** The limit exists uniformly in the initial module for
each test. It is an extreme point of C(A) on the indecomposable
boundary. At this point

    h[H]>0  ⇔  some LᵐH in B has a summand U_i.                       (1)

In T∞ the zero-size objects form the unique maximal proper Serre
subcategory. Both T∞ and D have a unique nonnegative additive size
normalized at U. D has no nonzero proper Serre subcategory and no
indecomposable objects. More precisely:

* For objects X,Y in T∞ or D with h[X]<h[Y], X is a subquotient
  of Y. If X comes from a sum of vertex evaluations at some stage,
  X is a direct summand of Y.
* Every nonzero map in D has, up to isomorphisms, a nonzero identity
  on a vertex evaluation at a finite stage as a direct summand.
  The same holds in T∞ for a map with positive-size image.

Here a sum of vertex evaluations at stage m means a sum of L^{−m}U_i
in the indicated quotient. The inverse exists by §1. The precise
criterion (1) is in the original finite-algebra category.

## 1. The two quotients

L is an exact localization. Indeed F has a left adjoint G, GF≃1,
and precomposition with G is a section. The unit induces
H→H∘F∘G with kernel and cokernel killed by L. See the proof of the
[embedding theorem](2026-12-20-152504-full-exact-embeddings-and-the-size-of-endomorphism-rings.md). Thus T∞ is equivalently the filtered
colimit of copies of B with transition L. Concretely all stages map
to the colimit, and every finite diagram, including its commutativity
relations, descends to some common stage. Morphisms are represented
by maps at a common stage, with equality tested after further
transition. This description is abelian by taking kernels and
cokernels there, since L is exact. The initial-stage functor kills
exactly the displayed subcategory and gives the Serre quotient:
each Lᵐ is a localization, so an exact functor killing the union
of the kernels factors compatibly through each stage. The shift L
becomes invertible, with inverse going to the next copy. In particular
every object still comes from the initial stage.

U_i is both projective and injective in B. It is represented by A e_i
and is the dual of Hom(−,D_k(e_i A)), with D_k the vector space
dual. At the next stage it becomes ⊕_j U_j^{T_{ij}}, by the right
projective tensor description of F. Thus the stage evaluations
remain projective and injective in T∞ by descent of finite diagrams.
Every object of B is a subquotient of some U^d by free presentations.
Consequently the assertion holds also in T∞ and D.

## 2. Bounding a subobject by two direct summands

Call a sum of U_i with chosen multiplicity spaces a coordinate object.
By a scalar map we mean one induced by linear maps of those spaces,
separately at each label. Call the total dimension of the spaces
the width. Scalar subspaces give split subobjects. Matrices between
coordinate objects can also have entries in e_j A e_i by Yoneda.

Choose θ strictly between λ and the maximum of 1, the spectral radius
after deleting t and the absolute values of the other eigenvalues
of T, with θ<λ. Such a choice exists by positivity.

If K⊂U^d is any coherent subobject then in LᵐU^d one can choose
scalar subspaces

    K_m⁻ ⊂ LᵐK ⊂ K_m⁺,          width(K_m⁺/K_m⁻)=O_K(θᵐ).          (2)

To see this, write K as a coordinate projection of a kernel of one
matrix. Indeed a representable surjects onto K and the composite
to U^d is given by the values on a tuple of elements in its representing
module. Include these elements among the generators used in a free
presentation. Projection preserves the bound on the gap, so consider
just a kernel.

Choose bases for the multiplicities in F. The substituted matrix
D_m at stage m has columns indexed by paths i₀←⋯←i_m of length m
with T_{ij} choices for i←j and the original column index. A column
whose path visits t has only scalar entries. At that visit every
entry on that column belongs to e_j A e_t. All further substitutions
of a scalar column just repeat it. There are O(θᵐ) other columns
by the power bound for the deleted matrix.

Keep the good columns and set the others to zero to get a scalar
matrix P. For the lower subspace take ker P on the good columns
alone. For the upper one take P⁻¹W, where W contains the image of
the discarded columns of D_m and has width O(θᵐ). Such a scalar
space W is obtained by expanding each discarded column in a fixed
basis of A respecting all corners, then taking the span of its
coefficient vectors at the target labels. Each column costs at most
dim A. These two subspaces contain the kernel between them and the
gap is bounded by the discarded width plus the width of W. This
proves (2).

Apply (2) to H=K/J for J⊂K⊂U^d. We can enlarge K_m⁺ by J_m⁺
at cost O(θᵐ) since J_m⁻⊂K_m⁺. Inside K_m⁻ take a scalar complement
P_m to K_m⁻∩J_m⁺. Its inclusion into LᵐH is split by a scalar
projection killing J_m⁺. Moreover

    LᵐH ≃ P_m ⊕ R_m,     R_m a subquotient of a coordinate object
                          of width O_H(θᵐ).                           (3)

Indeed project along P_m, then divide in the complementary ambient
space by J_m⁻. Its remaining width is bounded by the sum of the
two gaps. This argument works for the object presented by any finite
system of linear equations with auxiliary variables and a quotient.

## 3. The size and splitting

Let a_m be the column with entries dim H(Fᵐ S_i). Equation (3) gives

    dim H(Fᵐ X) = a_mᵗ dimvec X + O_H(θᵐ |X|),
    a_{m+1}     = Tᵗ a_m + O_H(θᵐ).

Indeed the formulas are exact for P_m, and the other term is bounded
by the width times |X|. Hence λ^{−m}rᵗa_m has a limit b_H with
error O_H((θ/λ)ᵐ). On the complement ker rᵗ iteration of the
recurrence gives O_H(θᵐ), by summing the geometric bound for
powers there with base strictly less than θ. Thus

    dim H(Fᵐ X) = λᵐ b_H ρ(dimvec X) + O_H(θᵐ |X|).                (4)

Taking H=U gives b_U=1. Positivity of ρ proves uniform convergence
after division by |Fᵐ X|. In particular h[H]=b_H and h[LH]=λh[H].
The sequence Fᵐ S_t consists of indecomposables of unbounded size.
The nested faces j_Fᵐ C(A) intersect exactly in h by uniform
convergence, so h is extreme. L preserves the null subcategory in
both directions, and the above section and unit give its inverse in D.

Every normalized additive size on T∞ assigns λ^{−m}r_i to a stage m
copy of U_i. Indeed its vectors of values satisfy w_m=T w_{m+1}
and late positive powers converge projectively uniformly on the
nonnegative cone to the Perron ray. The error in (3) therefore
has size O_H((θ/λ)ᵐ) at stage m. This proves uniqueness on T∞,
hence on D. If h[H]>0 then P_m is nonzero for large m, and any
one vertex summand at any stage has positive size. This proves (1).

For h[X]<h[Y], compare the ambient coordinate object for X in (3)
(the direct sum of P_m and the small ambient for R_m) with the
summand P_m for Y. For large m their sizes are strictly ordered.
The difference of their multiplicity columns pairs positively with
r, so a high power of Tᵗ makes the difference entrywise positive.
This gives a split inclusion of the first coordinate object into
the second and proves both comparison statements. The comparison
passes to D by choosing representatives.

In particular any positive object generates U as a Serre subcategory
by taking sufficiently many copies. Each nonzero object of D has
a nonzero vertex summand, which splits into at least two nonzero
summands at the next stage. This proves the categorical assertions
on objects. It also gives summands of arbitrarily small positive size.

Finally represent a map in D up to isomorphisms of source and target
by a map in T∞, using the subobject and quotient form of morphisms
in a Serre quotient. If the image has positive size, split off a
vertex summand of the image at some stage. Lift its inclusion across
the epimorphism to the image by projectivity in T∞. Extend its
projection across the image inclusion by injectivity. These two
maps exhibit an identity summand of the original map, which remains
nonzero in D. This step makes no assumption that the evaluations
remain projective or injective in D.

## Canonical implications

Passing from the iterated images to their common normalized point
leaves a category in which every nonzero object generates the whole
category as a Serre subcategory and every object splits repeatedly.
The result concerns the small category of coherent tests. It does
not identify that category with the quotient of all modules by
zero dimension.
