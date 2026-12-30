# Synchronized substitutions and simultaneous vanishing

Date: 2026-12-24T17:13:09+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

An invertibility test on one scalar detects a hypersurface.
We need a different test to detect the **simultaneous**
vanishing of several scalars, at one and the same time.
It is important that a zero today in one calculation and
a zero tomorrow in another need not count. We give a
tensor operation that keeps time common to all the factors.

## 1. One index of summation

Use algebras Γ_i over a field, with bimodules I_i, for
1≤i≤d. Use one square-zero extension

    Γ=⊗ Γ_i,                I=⊠ I_i,                G=Γ⋉I.

Here ⊠ denotes external tensor product over the field.
Inflate a right and a left module Y=⊠ Y_i, M=⊠ M_i from Γ.
In cohomological degrees there is a decomposition

    Y ⊗ᴸ_G M ≃ ⊕_{n≥0} ( ⊠_i (Y_i ⊗ᴸ_{Γ_i} I_i^{⊗ᴸ n} ⊗ᴸ_{Γ_i} M_i) )[n].   (1)

Indeed in the ordinary two-sided bar resolution separate
a word by its number n of occurrences of I, expanding
G=Γ⊕I. The differential preserves the number since
products of two such letters are zero and neither end
sees their action. Each part is the iterated two-sided
bar complex with n copies of I separated by strings of Γ,
also permitting the two outer strings. Counting these n
slots gives the shift, with the total differential signs
obtained by placing each I in degree −1. It computes the
iterated derived tensor over Γ by the bar resolutions.
Tensor products of projective resolutions on the factors
then give (1). One can use bimodule projective resolutions
for the I_i. All totalizations have only finite sums in
each degree. In particular there is just one n even when
there are many factors.

## 2. A factor computing a polynomial

Take the [two vertices and the bimodule I_i](../../representation-at-infinity/notes/2026-12-24-122544-every-polynomial-substitution-in-one-syzygy-with-two-simples-and-radical-cube-zero.md#2-the-algebra)
for a polynomial substitution σ on a tuple of matrices.
Drop the subscript i for this paragraph. Thus Γ has
arrows z,x₁,…,x_a:0→1 and the new tuple acts on TV=V^b.
For a tuple on V let M(V) have V at both vertices, z
the identity, x_j the indicated operator X_j. With arrows
acting on left modules we have

    I ⊗ᴸ_Γ M(V) ≃ M(TV).

In fact M(V) has the projective presentation

    Γ e₁⊗V^a → Γ e₀⊗V,               columns x_j⊗1−z⊗X_j.

The first map is injective by its x_j components and
the cokernel is the stated diagram. After tensor by I,
at vertex 1 its columns on the word w are

    c_{t,w x_j} v − c_{t,w} X_j v.

They are independent with complement the empty-word
vectors, by reducing the last letter. At 0 the cokernel
has basis labels d_t with coefficients V. The z action
identifies these two spaces and reducing each other
arrow to empty words gives exactly the prescribed σ_j
by the formula for x_j d_t. This proves the assertion.

To read an output letter x_o take Y₁=k, Y₀=k^a. On
right modules the arrows go from 1 to 0. Use the j-th
unit column for x_j when j≠o, zero for x_o and the
o-th unit column for z. In the displayed presentation
all but the o-th variable cancel, so

    Y ⊗ᴸ_Γ M(V) ≃ [V ──X_o──→ V]

in degrees −1,0 up to sign. For several factors the
n-th term of (1) is therefore the tensor product of
these two-term complexes on the tuples at time n,
shifted by n. For scalar outputs on nonzero spaces
it is acyclic exactly when at least one output is
nonzero. This is the ordinary Koszul complex on the
output tuple with a multiplicity.

## 3. Uniform tests on a parameter space

Let t be a finite tuple of parameters. For each of
finitely many indices h take an enumerable list of
d-tuples of integer polynomials in t. A tuple is
called zero at a specialization when every entry
there is zero. There exist a finite free ℤ[t]-algebra
H, an injective source simple N on field fibres, and
one right module Y(h) per list, all free of finite
rank over the base, such that on every field fibre

    Y(h) ⊗ᴸ_H N = 0   ⇔   no tuple in list h is zero.

Otherwise its cohomology is unbounded below. Here is
the construction including the growth needed later.

Use d copies of [the integral matrix computation](2026-12-24-161032-one-multiplication-table-for-selection-in-all-characteristics.md#4-one-tape-over-ℤ).
They run the very same program, retaining the parameters
as scalar registers. It computes all entries of a print
by ordinary sums and products of the registers. In more
detail one may expand each polynomial into signed words
in the parameters, forming each word in an accumulator
and adding it with sign. A separate work register for
each output suffices. The control and stopping time
for a print are independent of the values. Update all
outputs in one step. Use all ones during preparation
and at time zero. Repeat every print arbitrarily late
and set the outputs for all inactive lists to ones.
Take factor i to read entry i of the current tuple
for list h, using the corresponding Y_i(h). The
control acts identically for all factors in all
characteristics. The output operators are scalars times
the identity on the entire current spaces.

Use G of §1 with M the tensor product of the starting
diagrams of §2. Adjoin a source * with radical of its
projective equal to M, inflated from Γ. This gives H.
Take Y(h) from §1 extended by zero at the source.
Then the tensor in the statement is (1) shifted
once more since Y(h) kills the source projective.
The degree-zero time was harmless. Every simultaneous
zero gives nonzero homology and occurs repeatedly.
All diagonal blocks and arrow spaces have fixed free
bases. The parameters occur in the starting actions
only, including their tensor products.

## 4. The isolation and selection properties

We record why H works in [isolation](../../representation-at-infinity/notes/2026-12-24-134025-isolating-one-injective-simple-and-every-term-of-its-resolution.md#1-construction-and-result).
The old vertices are the cube {0,1}^d with arrows
forward in its order and diagonal square-zero radicals
of dimensions at least b=∏ b_i, using b_i for the
individual growth factors. We may increase these by
fixed repetitions. Each diagonal of I is a tensor
product of the corresponding diagonal spaces of I_i.
The minimum old vertex v=(0,…,0) has right projective
radical a direct sum of b copies of its simple and
dim e_v M positive copies of the source simple:
I kills M and there are no earlier old vertices.
These are exactly [the required diagonal conditions](../../representation-at-infinity/notes/2026-12-24-132039-one-nonzero-tensor-tests-all-finite-projective-dimensions.md#1-statement)
and the extra condition at the second vertex of H.

For the simple at v on the right, (1) gives Tor with
M of dimension

    b^n dim e_v M                                           in degree n,

since e_v Γ is already simple projective over Γ and
reads the tuple space. Thus N has infinite pd and the
Betti lower bound required in [the prescription
theorem](../../representation-at-infinity/notes/2026-12-24-144126-prescribing-the-category-of-modules-of-infinite-grade.md#2-the-triangular-algebra)
holds with base b after the source and isolation steps.
Indeed the resolving tensor product contains the term
using degree zero at the other factor, and induction
to the sink preserves old tops.

Use now [integral selection](2026-12-24-161032-one-multiplication-table-for-selection-in-all-characteristics.md#5-the-tests-in-both-constructions)
with this H, taking b as large as required. Write K'
for the fixed integral input with marked idempotent p'
and simple S', and K for its isolation using H. The
quotient of H by its nilpotent arrow and loop ideal
is still the split vertex table. Thus all the generating
lattice arguments there apply also to ℤ[t]. In detail
one uses the fixed lattices on K', the vertex modules
of H, their external products and inflation from the
two diagonal blocks at each triangular step. The
radical quotient of K is separable on every field
fibre, by the same prime-field argument at K' together
with split H and the scalar sink.

Let C=∏ C_h be a finite free algebra over ℤ[t] with
a finite free right module generating the bounded
derived category on every field fibre. In addition
to the basic selection rows on K⊗C and any fixed
vertex exclusions, put in the right module

    p'K' ⊠ Y(h) ⊠ C_h

for each h, inflated from the old part. On the marked
S⊠X with S induced from S'⊠N its derived tensor is

    (Y(h) ⊗ᴸ_H N) ⊗ₖ X_h

over the field k of the fibre, with X_h the component
of X there. Indeed the old resolution induces and
p'K' reads one copy of k. This tensor vanishes when
the test passes or X_h=0. In every other case it is
unbounded by §3. Thus selection discards the whole
h-th component exactly at the simultaneous zeros of
its list. The surviving category, ordinary and symmetric
conclusions are those of [selection](../../representation-at-infinity/notes/2026-12-24-152915-selecting-the-category-of-exceptions-by-an-enumerable-list-of-maps.md#1-statements).
All added modules are free over the parameter ring.
This last version permits different lists for different
components while keeping a single algebra throughout.
