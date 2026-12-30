# Irreducibility over a function field forces splitting on all powers

Date: 2026-12-29T12:06:20+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here is a general source of objects whose sums have no new quotients.
An individual simple object in an exact category need not have this
property, [even for a power](2026-12-27-165731-closed-singletons-and-simple-objects.md).
We use an ordinary vector space filtration. An arrow between two
eigenvalues will mean that keeping the first forces keeping the second
in every kernel. Transitivity makes this implication reversible.

Let k be algebraically closed, A a finite-dimensional k-algebra,
and D a full additive summand-closed subcategory of finite A-modules.
On D suppose the underlying vector space has a functorial flag

    0 = N₀ ⊆ N₁ ⊆ ⋯ ⊆ Nₗ = N,         Nⱼ/Nⱼ₋₁ ≅ E(N)             (1)

of fixed length l>0, with all identifications natural and z a natural
endomorphism of E. The flag need only consist of vector subspaces.
In particular E detects isomorphisms. Surjections in D act surjectively
on E by the last layer, hence strictly on the flag by induction.

Consider a family N(x) in D parametrized by an irreducible variety.
Assume that in bases on a nonempty open, the action of A, flag,
identifications and z are rational in x.

**Theorem.** Suppose the characteristic polynomial of z on E(N(x))
is irreducible and separable of degree m>0 over the function field.
Then there is a nonempty open with the following properties.

* At each point N(x) decomposes into indecomposables with disjoint
  spectra. All their E-dimensions are the same divisor of m, constant
  on the open.
* Take any points there with pairwise disjoint spectra. **Every
  surjection to a member of D from any finite sum of these objects
  splits**, with arbitrary repetitions. The same holds on taking
  individual summands.

For prime m either the general member is indecomposable or it splits
into m objects of E-dimension one. The transitivity is used over
the function field. Over k we will use distinct eigenvalues.

## Separating the eigenspaces

Work first over a splitting field of the generic polynomial. Choose
a splitting of the flag over the function field. The underlying space
becomes l copies of E. Write R for the tuple of action matrices for
a basis of A. In layer coordinates the level of entry (i,j) is i−j.
A strictly flag-lowering matrix has negative levels. In products
levels add. For a subset B of eigenvalues take its spectral subspace
on every layer. Subscripts R_CB refer to the resulting blocks, with
source B.

Begin with the partition into single eigenvalues. Starting at level
l−1 and going down to 1−l, we keep the blocks for different parts
zero in every level strictly higher than the current level h.
At level h draw an arrow B→C for distinct parts if there is **no**
strictly flag-lowering map u from the B block to the C block satisfying

    R_CB + R_CC u − u R_BB = 0                 in levels ≥ h.        (2)

Use the same u for all matrices. The Galois group is transitive on
the parts by irreducibility, and preserves this graph. A finite
transitive directed graph has no arrows between its strongly
connected components. Indeed the directed acyclic graph of the
components is transitive and has a source.

Merge each strongly connected component. We can kill all entries
between the new parts through level h. Assemble solutions of (2) for
the old pairs in distinct new parts and put zero elsewhere, obtaining
a strictly flag-lowering matrix u. Conjugate R by 1+u, writing this as
(1+u)⁻¹ R (1+u). Indeed

    R(1+u) − (1+u) diag(R_BB)

has levels at most h, and between distinct new parts only levels
strictly below h, by (2). Left multiplication by (1+u)⁻¹ preserves
these bounds. The assembled solution can always be chosen over the
function field. The conditions on the assembled matrix are
Galois-invariant affine linear equations. Equivalently use the trace
of a solution multiplied by a splitting-field scalar of trace one.
This keeps all subsequent graphs equivariant. After the last step
the final blocks are A-module summands.

All these steps hold on one nonempty open over k. There are finitely
many matrices, eigenprojections and linear systems. Keep eigenvalues
distinct, all denominators nonzero and the ranks of systems and
augmented systems unchanged, using the nonzero minors over the
splitting field. For example invert denominators and norms of the
required nonzero elements on a finite cover given by a primitive
element of the separable splitting field, shrinking the base first
to make its polynomial monic with distinct roots. Every remaining
k-point lifts since k is algebraically closed. This preserves the
resulting graphs and changes of basis. In particular the final parts
have equal cardinality.

## Why arrows give inclusions

Now take a sum of the specified points, with multiplicity spaces
Dₓ, and a surjection π as in the theorem. The kernel inherits a
flag whose layer at every step is K=ker E(π). Since K is z-invariant
and spectra are disjoint between points and simple within each point,

    K = ⊕ E_λ ⊗ K_λ,                   K_λ ⊆ Dₓ,

where E_λ is the corresponding eigenline. We show that K_λ is
constant on each part throughout the algorithm.

This holds at the start. At level h call the common spaces K_B.
Choose a projection onto each K_B in Dₓ. On every layer of the B
block take that projection on multiplicities, giving a projection P
on the whole sum. It commutes with R in levels > h, where R now
denotes the action on the sum. The actual kernel of π is a graph over
im P. Indeed projection onto im P induces isomorphisms on the layers
of the kernel. Its graph map v=(1−P)vP is strictly flag-lowering.
Invariance under the action gives

    (1−P−v) R (P+v) = 0,
    (1−P) R P + R v − v R = 0                in levels ≥ h.

For the second line commute P past R in terms containing v. The
errors have levels < h and Pv=v(1−P)=v²=0.

If K_B is not contained in K_C at the same point, choose a∈K_B and
a functional killing K_C and taking value one on a. Evaluate the CB
block of the second line on a and apply that functional. All blocks
of R between different parts disappear in products with v in the
specified levels. The resulting equation is exactly (2), using this
contraction of v as u. Thus an arrow forces K_B ⊆ K_C, as claimed.
Going around paths forces equality on each merged part. The argument
allows v to mix different points.

At the end choose complements to the common K_B in the multiplicity
spaces, separately on each final block. Their sum with the corresponding
module blocks is an A-module summand since the action is now block
diagonal. The restriction of π to this summand induces isomorphisms
on all layers, hence is an isomorphism. This proves splitting.
Projections to the final blocks act on E as the corresponding spectral
projections by (1). A further proper summand of any such block would
contradict constancy of K_λ applied to its complementary projection.
Thus these blocks are indecomposable. Adding split complements proves
the assertion for individual summands.

## Application

The [pencil and one flag](2026-12-29-120620-a-thick-hereditary-subcategory-with-no-rigid-objects.md) put the module problem for the
equidistribution theorem in precisely this situation. This proof uses
no bound on the multiplicities, extension of scalars on infinite
modules or lifting of semisimple algebras.
