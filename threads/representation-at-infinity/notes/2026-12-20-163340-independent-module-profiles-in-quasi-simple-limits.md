# Independent module profiles in quasi-simple limits

Date: 2026-12-20T16:33:40+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let Q be a connected finite acyclic wild quiver over an algebraically
closed field k. Write K_l for the limits of indecomposable regular
modules of quasi-length l escaping every finite list, and T for
unnormalized translation on the cone on the convex hull of the
boundary. Write h₋,h₊ for the two endpoints and P_l=1+T+⋯+T^(l−1).
Use [the segment theorem](./2026-12-20-153237-the-segment-of-limits-of-long-regular-modules.md).

**Theorem.** For every nonzero finite-dimensional k-algebra A
there is an affine embedding j of C(A), the closed space of all
finite-module profiles, such that the following is a closed face
of C(kQ) contained entirely in K₁:

    F = { a₋h₋ + a₊h₊ + Σ_{i∈ℤ} b_i Tⁱ j(x_i) :
          x_i∈C(A),  a₋,a₊,b_i≥0,  a₋+a₊+Σ_i b_i m_i=1 }.            (1)

Here m_i is the mass (Tⁱ j(x))(kQ), independent of x.
It is comparable to ρ^|i|. All coefficients and all labels
of nonzero weight are unique. Every finite-index term can be
read by finite linear formulas coordinate by coordinate.
Each translated copy of C(A) after normalization is itself a face.

The intersections K_l∩F are exactly the images of F under
normalized P_l. In the coordinates (1) this is a sum of l
consecutive shifts, with a common final normalization. In
particular the whole segment [h₋,h₊] occurs at **every** fixed
quasi-length, even when one requires dimension tending to infinity.

For a point y let Λ(y)={l≥1:y∈K_l}. Every finite nonempty set
of positive integers closed under divisors occurs as Λ(y) in F.
For each such set there is even an affine copy of C(A) on
which it is constant. Within F these are all possibilities
off the segment. No assertion that the latter classification
holds outside F is needed.

## 1. Labels with a common submodule and quotient

Choose generators x₁,…,x_r of A and put m=r+3. Use the m-arrow
Kronecker quiver with arrows marked 1,x₁,…,x_r,t,z. The map to
Mat₂(A(t)), where A(t)=k(t)⊗A, obtained by the two vertex
idempotents and these entries in the lower-left corner (z↦0)
is a ring epimorphism. Indeed an intertwiner on arbitrary
modules is forced by the identity arrow to be a single map
commuting with A and t. It then commutes with the inverses
of all nonzero polynomials in t as well.

By [ring epimorphisms](./2026-12-20-154933-ring-epimorphisms-and-faces-of-matrix-ranks.md) and
[generic scalar extension](./2026-12-20-155401-generic-scalar-extension-gives-a-face.md) we obtain a closed
face D of C(kK_m) affinely identified with C(A). Its dimension
vector is (1/2,1/2). We need particular approximants that can
be connected to one another.

For any label, finitely many tests and prescribed accuracy,
one can approximate at every sufficiently large common vertex
size n by an indecomposable M of vector (n,n), with both a
subobject and a quotient equal to the fixed module

    B = (k,k; 1,0,…,0).

Here are details. First approximate the label by a finite
A-module X, of dimension s. Use b copies of X with x_i acting
diagonally, t the shift J_b on the copies, and z zero. By the
generic scalar extension formula this approximates the label
of X as b increases. For a prescribed n take b=floor((n−2)/s),
pad the middle space to n−2 by fewer than s arbitrary dimensions
and change t there to a diagonalizable operator with pairwise
distinct nonzero eigenvalues. This costs rank at most 2s:
in a basis it suffices to change the last columns of s Jordan
blocks to make companion matrices with disjoint simple nonzero
spectra and choose fresh eigenvalues on the padding.

Add a first and last one-dimensional summand on which all
operators except the identity are zero prior to the following
change of z. Send the first basis vector by z to the sum
of the middle eigenvectors, and send each middle eigenvector
to the last basis vector. Send the last to zero. This changes
rank by at most two. Any endomorphism is a single matrix by the
identity arrow. Commuting with t makes it diagonal in the middle
and gives an arbitrary two-by-two block at eigenvalue zero.
Commuting with z makes all diagonal entries equal and permits
at most one additional entry from first to last. Hence the
endomorphism algebra is local. The last line and projection
on the first give the promised common module. For fixed X
all changes cost o(n) in normalized Hom calculations by the
arrow equations and the negligible padding. Taking X sufficiently
good first gives the assertion for all large n. In particular
there is always a nonzero morphism between any ordered pair
of these approximants.

## 2. All mixtures are quasi-simple limits

Take [the separated regular embedding](./2026-12-20-163034-regular-embeddings-separated-by-translation.md)
L:rep K_m→rep Q and L_i=τⁱL. Apply it to D to define j.
The change of mass is constant on D by its fixed vector, so
j is affine. All its points are boundary points by §1 and
full faithfulness. On the translates the masses are determined
by the common vector and Φⁱ. The regular size estimates yield
m_i comparable to ρ^|i|. The [closed face theorem](./2026-12-20-163129-a-closed-face-with-independent-data-at-every-translate.md)
now gives (1), uniqueness and extraction. Inverting the full
embedding, the ring epimorphism and the original scalar restriction
uses finite formulas, as in their proofs.

It suffices to realize finite convex combinations of normalized
translates as quasi-simple limits since these combinations are
dense in F. Indeed the endpoints are limits as the indices go
to either infinity. Fix a finite enclosing interval [a,b] of
indices and desired weights on it. Take approximants M_i of §1
at vertex sizes n_i with n_i/N tending to the desired weights
divided by |L_i B| as N grows. Fill any gaps by sizes tending
to infinity but o(N). For any finite requirements on the output
profiles we may do this by first prescribing the corresponding
finite input requirements for each L_i and then taking N
sufficiently large. In particular the output dimension proportions
tend to the weights.

Change n_a by a bounded amount so that

    R(z)=Σ_{i=a}^b n_i z^(i−a)

is divisible by none of 1+⋯+z^(l−1) for l≥2. Only l≤b−a+1
need be considered, and each can forbid at most one value
of the constant coefficient. All needed sizes are available.
Now use [the cuts and gluing construction](./2026-12-20-163223-a-divisibility-test-for-quasi-length.md#3-producing-indecomposables)
with successive layers L_i M_i. By the common quotient and
submodule the adjacent Hom condition holds in the required order.
The resulting indecomposable has polynomial z^a R(z) dimvec L B
and is therefore quasi-simple. At most b−a elementary arrow
entries were added to the direct sum. Its profiles approximate
the prescribed combination, with total dimension arbitrarily
large. This proves F⊂K₁ also for the version requiring growth.

## 3. Reading the set of quasi-lengths

The segment theorem gives K_l by normalized P_l on K₁.
If a normalized sum P_l h lies in F then each summand after
normalization lies there by the face property. In particular
h∈F. Conversely normalized translation preserves F, so P_l
maps F projectively into itself. This proves the intersection
statement, including the version requiring growing dimensions
by the construction in §2. On the two endpoints P_l is diagonal
with strictly positive entries, giving the assertion on the
segment.

More explicitly, set d_i=b_i x_i in the homogeneous cone
on C(A), using 0 at zero weight. These are linear coordinates
since j extends linearly on that cone. Then y∈K_l exactly when

    d_i = u_i + u_{i−1} + ⋯ + u_{i−l+1}         for all i∈ℤ            (2)

for some u_i in that cone. Indeed the endpoint coefficients
can always be divided by the positive eigenvalues of P_l there.
The u_i are bounded in mass by d_i, so the weighted sums converge
and give an unnormalized preimage. Normalization yields a point
of F. This also describes what happens if the labels at different
indices disagree.

Consequently Λ(y) inside F is closed under divisors by the
factorization of P_l into a shorter such polynomial and a sum
of spaced translates. Off the segment Λ(y) is finite by the
uniform estimate for increasing quasi-length. To realize a given
finite nonempty divisor-closed set H, form

    R_H(z) = ∏_{s maximal in H under divisibility} (1+⋯+z^(s−1)).

Use its coefficients for the b_i up to the common mass
normalization and put one label x∈C(A) at every nonzero
coefficient, with no endpoint mass. If l∈H then removing the
factor 1+⋯+z^(l−1) leaves a polynomial with nonnegative integral
coefficients by divisibility, so (2) holds. Conversely (2) forces
the u_i to have finite support, and taking their masses gives
divisibility of R_H by that factor over the reals. For l≥2
evaluate at a primitive complex l-th root of unity: l must divide
some maximal s. This argument concerns the real coefficients
of profiles, regardless of the characteristic of k. The common
normalization is independent of x, and extraction recovers x,
giving the affine copy claimed above.
