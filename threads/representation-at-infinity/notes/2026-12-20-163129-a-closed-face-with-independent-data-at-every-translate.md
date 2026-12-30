# A closed face with independent data at every translate

Date: 2026-12-20T16:31:29+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let Q be a finite connected acyclic wild quiver over an algebraically
closed field. Use the [spaces C and the size notation](./2026-12-20-152504-full-exact-embeddings-and-the-size-of-endomorphism-rings.md).
Let A be finite-dimensional and L:mod A→rep Q a fully faithful
exact functor into the regulars such that

    Hom(τⁿ LX,LY)=0       for n>0 and all X,Y.                         (1)

These exist by the [regular embedding theorem](./2026-12-20-163034-regular-embeddings-separated-by-translation.md).
Each L_i=τⁱ L for i∈ℤ is again fully faithful exact by derived
translation. Write D_i for the corresponding closed face in C(kQ)
from the full embedding theorem.

**Theorem.** The closed convex hull of all D_i is a closed face of
C(kQ). Each element in it is uniquely a sum

    a₋ h₋ + a₊ h₊ + Σ_{i∈ℤ} a_i y_i,      y_i∈D_i,                     (2)

where all coefficients are nonnegative with sum one. Ignore labels
of weight zero. Each term a_i y_i at a finite index can be
extracted by a fixed module-valued functor with coherent underlying
space. In particular it is continuous in homogeneous coordinates.
The result remains true with arbitrary nonempty closed subfaces
of the D_i replacing D_i.

## 1. Extraction

Write P=A for a projective generator and I=D_k(A_A) for an injective
cogenerator. Define functorial submodules of Z by

    U_i(Z) = tr_{L_i P} Z,          K_i(Z) = ⋂_{f:Z→L_i I} ker f.

Let V_i=Z/K_i and E_i be the image of U_i→V_i. These have coherent
underlying spaces, by evaluation from sums of Hom and into sums
of dual Hom as in [the window construction](./2026-12-20-160823-finite-windows-and-maps-between-regular-components.md).
Hom from a fixed module into any of these module-valued functors
is coherent by the kernel description, hence all coherent tests
can be precomposed with them.

On Z=L_j X, the submodule U_i is zero if j<i, by (1).
The quotient V_i is zero if j>i. At j=i we have U_i=Z
and K_i=0 by exactness, generation and cogeneration. Thus E_i
is the identity at i and zero at all other indices. It has
negligible size on the endpoints h₋,h₊: U_i has zero size
at h₋ by regularity of L_i P, and V_i at h₊ by the opposite
vanishing. Indeed test on the two ends of a regular orbit by
the [uniform Hom estimate](./2026-12-20-145636-north-south-dynamics-for-wild-quivers.md).

For a nonnegative homogeneous size f coming from the cone on C(kQ),
define f_i[G]=f[G∘E_i]. This too is in the cone, since on a
finite Z this is evaluation on E_i(Z) with the original denominator.
Precomposition and passage to limits preserve the assertion.
In particular on a sum (2) the result is a_i y_i. This proves
uniqueness of the finite terms and hence of the remaining
endpoint terms since h₋ and h₊ are linearly independent.

## 2. Compactness of the description

The D_i tend uniformly to the corresponding endpoints as i→±∞.
Indeed the dimension vectors for i=0 are in the normalized
cone on the images of the finitely many simple A-modules.
On this compact set α and β are bounded below by positive
constants. The spectral estimate and the two regular Hom bounds
give uniform convergence after translating and normalizing,
first for actual modules and then for their limits. Equivalently
use the endpoint estimates in [the moving tests note](./2026-12-20-153552-moving-hom-tests-and-endomorphism-density-on-the-segment.md).

Thus (2) describes the whole closed convex hull, also for any
choice of nonempty closed subfaces. For instance place the
coefficients on the compact space ℤ∪{−∞,+∞} with its two ends.
Pass to weak limits of the probability measures and take cluster
labels simultaneously by compactness. On a fixed coordinate
the contributions off a large finite interval are uniformly
approximated by the corresponding endpoint values, proving
the formula. Conversely finite sums and the endpoints suffice
to approximate any such sum.

## 3. Positivity after extracting finitely many terms

Let m be a sum (2), and write m=f+g for two sizes from the cone
on C(kQ). Then f_i+g_i=a_i y_i. In particular each nonzero
f_i or g_i normalizes into the prescribed face at i.
We claim that for every finite H⊂ℤ,

    f − Σ_{i∈H} f_i    and    g − Σ_{i∈H} g_i

are nonnegative on every coherent test. This requires some care
since coherent tests need not preserve injections or surjections
of quiver modules.

For a coherent test G put

    B_i = im(G∘U_i → G),            C_i = ker(G → G∘V_i),
    A_i = im(G∘U_i → G∘V_i).

The map defining A_i factors through G∘E_i. Its two factors
are isomorphisms on the i-th family. Elsewhere the intermediate
object is zero, or of zero size at the endpoints, since the
size of a coherent test is bounded by a constant times underlying
dimension. It follows that A_i and G∘E_i have the same size
for m and also for f,g by domination, since the kernel and
cokernel defects in passing to that subquotient have size
zero for m. More explicitly the image in G∘E_i has quotient
of size zero and maps onto A_i with kernel of size zero.

For j>i the composite B_j→G→G∘V_i has image of size zero
at m. Indeed on a family indexed by l<j the first object
vanishes and on l≥j the last one vanishes. At h₋ the first
has zero size and at h₊ the last does. In the quotient by
the zero tests at m we therefore have B_j⊂C_i. Filter G there
by sums of the B_i for i∈H starting with the largest index.
The successive factor when B_i is added maps onto A_i by
projection to G∘V_i. Since both f and g descend to this
quotient, the claim follows.

## 4. The residual size

Let H increase to all indices. The two remaining sizes are
nonnegative and additive, and sum to a₋h₋+a₊h₊. Each therefore
vanishes on the common null category of the endpoints. By the
[category of arrows](./2026-12-20-153410-the-category-on-the-open-segment-is-a-category-of-arrows.md#5-the-face-and-the-action),
each is a nonnegative linear combination of the endpoints.
Together with the extracted terms this proves that each
nonzero summand of m normalizes into the prescribed closed hull.
This is the face assertion.

In particular, if the subfaces are translates of one fixed
subface, the construction is translation invariant. Unnormalized
translation shifts the component indices by one, acting by the
corresponding linear transport on each homogeneous term.
For profiles in the cone on the boundary this is precisely T
from the translation theorem. On actual regular modules the
same transport is given by L_i X ↦ L_{i+1} X.
