# One strict inequality per mesh characterizes finite Hom realization

Date: 2026-12-16T18:16:49+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. Which numerical inputs come from finite categories?

Use finitely many labels V with a partial translation τ : N → V ∖ I
bijective, N = V ∖ P. Think of P as the projectives and I as the
injectives. Use a finite symmetrizable valued arrow quiver with the
mesh rotation rule, as in [the mesh theorem](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#2-the-data-and-the-recursion).
We need no positivity hypothesis yet. Write m_{xy} for the right
valuation of arrows x → y, so in a mesh ending at y this is the
multiplicity of x in its middle. In normalized coordinates,

    m_{xy} = b_{xy} √(c_y/c_x).

Here the c_x are the vertex sizes, the b_{xy} are the geometric
means of the two valuations and c_y = c_{τy} at nonempty meshes.
Use the same equality at empty meshes for field-linear realization.
The extra generality of unequal sizes there is discussed in §5.

**Finite Hom realization theorem.** The following are equivalent.

1. The given data occur as the AR quiver, including the empty
   translation pairs, of an idempotent complete Hom-finite
   extriangulated category of finite type as in
   [equidistribution](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md).
2. There are strictly positive real numbers w_x satisfying

       Δ_y = w_y + w_{τy} − Σ_x m_{xy} w_x > 0      for every y in N. (1)

3. After killing the vertices P, the ordinary homogeneous mesh
   category has finite-dimensional Hom. One can use **any** species
   with the given data, with any perfect mesh tensors.
4. The same finiteness holds after killing I.
5. For one, equivalently every, compatible assignment of positive
   integer weights to the arrows and pairs, both strict inequalities
   of the graded mesh theorem hold for **all** real parameters s > 0.

The criterion (1) is a single rational linear feasibility problem.
One may require w_x ≥ 1 and Δ_y ≥ 1. Thus the analytic test in the
[abstract matrix theorem](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md) is precisely the condition for
finite Hom realization. Even when the ordinary mesh itself is
infinite dimensional, these data have a realization with the
closures of that theorem. For equal sizes across every pair, the
realization can be taken algebraic over a finite field with the
prescribed residue degrees. Even for a specified species over a
field with separable vertex division rings, arbitrary higher terms
at the meshes are permitted, with additional relations **only from
I to P**. All path spaces below a prescribed length can be protected
from the additional relations.

[Iyama–Nakaoka–Palu](https://arxiv.org/abs/1805.03776v3)
solve the inverse problem for locally finite symmetrizable
translation quivers **without requiring finite Hom**. See
lines 1354–1382, 3437–3442, 4052–4091, 4155–4182.
Their proof adds projective-injectives to a mesh and takes a
quotient. Here we characterize when the Hom-finiteness condition
can be imposed, give a length bound and a direct construction.
If every label is paired, averaging around translation orbits
gives the usual spectral-radius test below two on the arrow
matrix, as in [the finite-parabolic argument](2026-12-15-234006-equidistribution-in-finite-extriangulated-categories.md#3-the-finite-parabolic-condition).
No orbit averaging on open chains is needed.

## 2. A bound for functors with simple top and socle

Use a homogeneous mesh category M, with its vertex division rings
D_x and arrow bimodules V(x,y), as in
[the path presentation](2026-12-16-161242-higher-terms-in-mesh-relations-preserve-every-cohomology-layer.md). For the moment use finite
sums of paths. For any finite-dimensional right module F supported
away from P and nilpotent for the arrows, let l_x, t_x, s_x be its
multiplicities at x, and those of its top and socle. Use dimension
over D_x. Then

    Σ_{y∈N} Δ_y l_y  ≤  Σ_{y∈N} (w_y t_y + w_{τy} s_y).              (2)

Indeed write E_a = ⊕_z F(z) ⊗_{D_z} V(a,z), a right D_a-space.
Its dimension is Σ_z m_{az} l_z. The arrow map E_a → F(a)
has cokernel the top at a. If a is matched to y, precede this
map by

    F(y) ⊗_{D_y} R_a → E_a,

using the quadratic mesh tensor of the rank-one relation space
R_a from a to y. Its kernel has dimension s_y. In fact after
choosing bases in the two slots it tests all the arrows entering
y, by perfection. For an empty mesh the whole space is the
kernel, with the same assertion. The composite is zero. Hence

    l_a − t_a + l_y − s_y ≤ Σ_z m_{az} l_z.

On an unmatched row just omit the two y terms. Multiply by w_a,
sum over a, and use the support off P. This proves (2). Exactness
at E_a is unnecessary.

Now let a nonzero path of length j survive modulo P, from x to y.
Take the right representable at y on the quotient and truncate
above length j. The path is still nonzero by homogeneity in
ordinary length. Divide by a maximal submodule avoiding this
element. The resulting module F is finite length with simple top
at y and simple socle at x. Indeed the given element generates a
simple submodule since it is killed by every arrow, and by
maximality every nonzero submodule contains it. Its arrow
filtration has at least j+1 nonzero layers. Thus

    (j+1) min_{v∈N} Δ_v ≤ w_y + w_{τx}.                               (3)

This proves 2 ⇒ 3 with an explicit bound. For N empty the
quotient is zero. The same function w works in the opposite
quiver since the two middles of a pair have identical
multiplicities. This proves 2 ⇒ 4 as well.

There is a categorical reading of (2) over any Artin base of the
counting theorem. Take a defect F in the original category, so it
vanishes on P. Use the AR sequence at each paired row, with the
images of the radical source and the kernel at the radical sink
computing top and socle. Measure the inequality by base length.
At the unmatched rows just use a minimal source. More explicitly
the summand of a source through z has multiplicity m_{az} c_a/c_z,
and F(z) has base length c_z l_z. Divide by c_a. At an empty
pair the y term is zero after subtracting the socle. This proves
(2) for actual defects. In particular (3) bounds the length of
any surviving product of j radical maps in the stable category,
by using the same cyclic quotient of the representable modulo
the (j+1)-st radical when the product survives there. For a
deeper product first take its actual depth instead. The same
proof works for a nonzero element of a radical layer.

Finally 1 ⇒ 2 by taking w_x to be the base length of C(G,x)
for a basic additive generator G. In each mesh the map on these
Hom groups induced by the sink misses the identity at the end,
and weak exactness at the middle suffices.

## 3. Recovering all the inequalities from a finite mesh

Use a compatible grading. This means the two slots of each
nonempty relation are perfectly paired in complementary positive
weights summing to its pair weight. Parallel arrows may be given
different weights with the valuation and rotation rules imposed
in each weight. Use the normalized graded matrix K(z) as in
[the definition](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#2-the-data-and-the-recursion).
Let H_N(z) be the normalized Hilbert matrix after deleting P.
When 3 holds this is polynomial. Last-arrow presentations give

    H_N(z) K_NN(z) ≥ 1

coefficientwise. The kernel of the last-arrow surjection is
generated by the mesh ending there with arbitrary prefixes,
which need not act faithfully. If the start has been deleted
there is no such relation and if the remaining mesh is empty
the inequality still holds. For normalization use the base
dimensions divided by √(c_x c_y) for paths from x to y.
Equivalently use right multiplicities and conjugate by the
diagonal matrix of √c_x. A relation at an empty pair with
unequal sizes contributes only an extra nonnegative term.

Evaluate at any s > 0. Take the sum of rows of H_N(s) on N,
then extend this vector by sufficiently small positive numbers
on P. Its product with K(s) is strictly positive on N. In
particular at s = 1 this gives (1) by multiplying its coordinates
by √c_x. Thus 3 ⇒ 2 already in ordinary length. The argument for
4 ⇒ 2 is opposite. For each compatible grading one can use the
species of §5 respecting the weights. Part 2 applies to it and
its opposite, giving both inequalities above and 2 ⇒ 5.
Conversely 5 implies (1) by specialization. No simultaneous
choice of the vector at different values of s is required.

For locally finite weights allowing infinitely many arrows from
I to P, discard just those arrows for this equivalence between
(1), the two finite deletion tests, and the inequalities over s.
Neither deletion sees them. There is of course no Hom-finite
realization of infinitely many irreducibles on a finite set
without first removing or truncating that block.

## 4. A finite realization retaining arbitrarily many layers

First take any given finite species over a field k with separable
vertex division rings, compatible invertible bimodules at the
empty pairs and perfect tensors at the other pairs. Complete in
ordinary length. Use any ordinary relations equal to those mesh
tensors plus terms of length at least three at the nonempty
meshes. Denote this complete category by A. Write F for its
filtration by minimum path length. By §2 and
[flatness after projection](2026-12-16-161242-higher-terms-in-mesh-relations-preserve-every-cohomology-layer.md) there is an L such that
in A every path of length L belongs both to the closed ideal
generated by P and to the one generated by I. Indeed the
associated gradings of the two projections are the homogeneous
mesh categories in 3 and 4. These filtrations are separated by
completeness with closed relation ideals. One can take any
integer L with

    (L+1) min Δ_y > 2 max w_x,

or L = 1 when N is empty.

Fix n ≥ 2. Form the quotient of A by the closed ideal generated by

    F^n A(i,p)      for i in I, p in P.                               (4)

It contains F^{2L+n}. Split a path there into its first L arrows,
a middle of length at least n and its last L arrows. Factor the
first piece through I and the last through P, working modulo
arbitrarily high length, then use closedness. The quotient is
therefore finite and agrees with A modulo length n.

This presentation has only extra relations from I to P. One
can use finite generating bimodules after passage to minimal
relations. In fact modulo products of a relation with an arrow,
only a finite quotient matters since the kernel contains
all paths beyond a fixed length. The nonempty mesh tensors
remain minimal since the new quadratic terms are in the other
block. Thus the [two-sided local test](2026-12-16-173000-ordinary-conflations-and-algebraic-structures-from-the-minimal-relations.md#3-what-the-minimal-relations-look-like)
holds. The realization of [that theorem](2026-12-16-173000-ordinary-conflations-and-algebraic-structures-from-the-minimal-relations.md) gives a
k-linear algebraic extriangulated category as required. This
proves 2 ⇒ 1 for the specified species. Starting with a
homogeneous mesh one may also keep any compatible arrow weights
in this ordinary presentation since (4) is homogeneous for them.

The construction also identifies the possible finite ordinary
quotients of such complete meshes carrying the given pairs.
Any open ideal inside F² generated as a closed ideal by bimodules
from I to P works by the same presentation test. Conversely
over k with separable residues every finite input has a
presentation in this form with possibly perturbed mesh tensors,
by [the minimal relation calculation](2026-12-16-173000-ordinary-conflations-and-algebraic-structures-from-the-minimal-relations.md).
If the complete mesh is already finite the omitted ideal can
be zero. See also the [intrinsic tower for a given quotient](2026-12-16-180708-restoring-boundary-maps-by-square-zero-extensions.md).

## 5. Realizing the valuations

For the usual symmetrizer, including equality across empty pairs,
take a prime field k of positive characteristic and inside its
algebraic closure the extensions k_d of degrees d. Take D_x = k_{c_x}.
At any arrow space x → z of base dimension d = m_{xz} c_x
take k_d, with the actions of its two subfields of degrees c_x
and c_z. Make the construction separately in each weight if
needed, using the dimension in that weight. Across a nonempty
mesh start and end the fields are equal. For matching arrow
spaces through z the trace pairing of k_d over k_{c_z}
identifies the second space with the required dual of the first.
The corresponding coevaluation tensor is balanced over the
common endpoint field. This is the finite-field species
construction of the lemma cited in §1. Empty pairs take the
identity identification.

For completeness suppose equality of c across empty pairs is
not required. Here we only ask for linearity and Hom-finiteness
of the **underlying additive category**, as in 1. Use instead

    k = ℚ(t),       k_d = ℚ(t^{1/d})

inside a common field of rational powers, using compatible roots.
The extensions are separable of degree d, and again k_e ⊆ k_d
for e dividing d. Repeat the construction, except at an empty
pair a → y use the ℚ-isomorphism D_a → D_y carrying one indicated
transcendental generator to the other. These identifications
need not be k-linear.

Here is why the algebraic construction still applies. Use the
finite ordinary quotient of §4 over k with the homogeneous
tensors. The only non-k-linear generators to add in the dg
category of [the existence proof](2026-12-16-173000-ordinary-conflations-and-algebraic-structures-from-the-minimal-relations.md#4-one-dg-category-for-the-choices)
are the empty dashed generators, using the indicated invertible
bimodules. Work over ℚ for this dg category. The ordinary
minimal relation lifts were already chosen over k. Thus H⁰ is
unchanged. The first- and last-generator resolutions there
work verbatim since all generators are finite free on either
side over their vertex division rings. In particular the
shifted dual of a chosen simple is the opposite simple even
at an empty pair. The two Serre categories in that proof use
finite **composition length** over H⁰, not finite ℚ-dimension.
Ogawa's exact dg structure and Chen's embedding used there
therefore give the extriangulated category over ℚ. The original
k-action on H⁰ gives the required additive linearity and the
dimensions c_x. This case does not assert k-linearity of the
extension groups.

## Canonical implications

The finite quivers entering the equidistribution theorem have
a numerical characterization (1). For them the integer lift may
use any compatible positive grading. The finite deletion test
explains why only the two uncovered boundaries can leave room
for infinite Hom in the original mesh. The bound (3) uses just
one simple at either end of a finite defect.
