# Realizing a whole orbit by one acyclic complex

Date: 2026-12-24T03:19:30+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over any field k. Use left modules.
For a finite module X, write |X| for dimension, D for k-duality,

    d_X(M)=dim Hom_A(X,M),        S d_X=d_{ΩX}

on finite M, with Ω given by projective covers. Use the
[continuous linear formula for S](2026-12-20-171836-syzygy-on-the-profile-cone-and-derived-equivalences.md).
Fix an additive class C of finite modules closed under Ω. Take
K(C) to be the pointwise closed cone of the d_X for X in C, allowing
decomposables. A coherent test here is a finitely presented covariant
k-linear functor on finite modules, evaluated on arbitrary modules by
the same presentation. These include kernels, images and cokernels of
maps given by finite systems of linear equations. Write d[F] for the
corresponding size, characterized by d_X[F]=dim F(X). This is a
finite integral combination of the coordinates of d by
[duality of the coordinates](2026-12-20-145434-translation-on-limits-of-hom-dimensions.md)
and a presentation. Def(C) consists of the arbitrary modules on
which every coherent test vanishing on C still vanishes.

## 1. Two realizations

Take a sequence d_j∈K(C) for all integers j. Then

    S d_j=d_{j+1} for every j

if and only if there is **one** family of minimal projective sequences

    0 → Z_{j+1} → P_j → Z_j → 0                                      (1)

in a single category of A-modules with coefficients in matrix rank
ultraproducts, as specified below, with sizes d_j at Z_j. In the reverse
implication only the sizes at the Z_j are assumed to belong to K(C).
The sequences splice into a minimal acyclic projective complex.

There are also ordinary such sequences, with pure-injective modules
Z_j∈Def(C) and the following property for every j and every coherent F.

    F(Z_j)=0    ⇔    d_j[F]=0.                                        (2)

The ordinary statement retains the zero tests. The sizes themselves
are realized in the first statement. We use the same symbols for the
two versions. In either one the complex stays exact on applying Hom
into a finite M precisely when

    e_{d_j}(M)=0 for all j,         e_{d_X}(M)=dim Ext¹_A(X,M).         (3)

For coefficients use the internal Hom test into M. Taking M=A in (3)
tests total acyclicity in the ordinary version, meaning that Hom
into **every** projective stays exact.

In particular if 0≠d∈K(C) and S d=s d for s>0, there is an ordinary
nonprojective pure-injective L∈Def(C) with

    ΩL ≅ L,          F(L)=0 ⇔ d[F]=0 for all coherent F.                (4)

It is Gorenstein-projective exactly when e_d(A)=0. For rational
s=p/q with positive integers p,q we can even realize the full size
d by a single module Z in the coefficient category with

    (ΩZ)^q ≅ Z^p,                                                       (5)

where exponents denote sums of copies. Conversely this isomorphism
there forces S d=(p/q)d. For s=1 it gives one square-zero differential
on a projective with image equal to kernel in that category.

## 2. The coefficient category

Use the [rank quotient V](2026-12-20-154933-ring-epimorphisms-and-faces-of-matrix-ranks.md)
of families of finite k-spaces of dimension O(n_i), with n_i positive
integers and an ultrafilter on the index set. Maps of rank o(n_i)
are killed, using limits along the ultrafilter. Kernels and cokernels
are computed componentwise. All short exact sequences split. Size is
the faithful additive function lim dim/n_i. An A-module in V is an
object with a unital A-action. Kernels and cokernels inherit actions.
Use as projectives the summands of A⊗_k V' for V'∈V. Indeed these
are projective by adjunction and every object receives such a
surjection. Minimality of P→Z means that the kernel lies in
(rad A)P. This condition gives projective covers, unique as usual.
An endomorphism over Z is the identity modulo the radical and hence
invertible by nilpotence.

Any such module can be represented by a family of actual finite
modules. Lift the action on a basis of A and restrict to the common
kernel of the multiplication errors as in the rank quotient note.
This is an invariant subspace of negligible codimension. Covers of
a corrected family give a cover in V since taking the radical
commutes with passage to V, being the image of a fixed finite sum.
Sizes are the pointwise limits of the d_X/n_i. They are independent
of representatives by the finite tests. For example Hom_A(X,M)
into finite M is dual to DM⊗_A X, using componentwise vector-space
duality in V. It follows at once that the sizes of the kernel of
a cover are obtained by S. This proves necessity in Section 1.
Similarly Ext¹ into M is dual to Tor₁(DM,−), again a finite test.
This proves the first version of (3) by the long exact sequences,
or by evaluating a spliced resolution.

## 3. Putting different times over one denominator

For the forward implication take larger and larger finite windows
[−h,h], finite sets of tests and decreasing positive errors. Include
the mass coordinate d_j(DA) at every position in the window. Approximate
d_{−h} by d_X/n with X in C so that the successive syzygies up through
the window approximate the stated coordinates of d_j with the required
accuracy. This is possible by continuity of each of the finitely many
powers of S. Rational multiples suffice by taking finite sums.

Use the directed set of such requirements with an ultrafilter
containing the tails, and n_i the common denominator for each window.
At fixed j take the term Ω^{j+h}X and its projective cover inside the
window, using zero outside. These have dimensions O_j(n_i) since the
mass errors can be taken ≤1 and covers have a uniform linear bound.
The splicings are exact and minimal at any fixed place on a tail.
They give (1) in V with the asserted sizes.

For (5) one can use just forward windows. Approximate d by d_X/n
with

    d_{Ω^j X}/n ≈ s^j d              (0≤j≤h),

using error at most εs^j at the chosen tests including DA. Use b_j
copies of Ω^j X for 0≤j<h, where b_j=p^{h−j}q^j, and normalize by
h p^h n. Each position contributes 1/h of the desired size to within
ε/h. The interior copies agree in q times the kernel and p times the
module since q b_{j−1}=p b_j. Both unmatched ends are negligible by
the mass estimates as h grows. Matching the other summands gives (5).

## 4. Forgetting the size

For U=(k^{n_i}) the functor Hom_V(U,−) is exact and faithful on V.
Indeed every object is a summand of a finite sum of copies of U.
It carries finite systems of linear equations and their images to
the ordinary ones. It carries projectives with A-action to projectives
since it commutes with tensoring by a fixed finite vector space. It
preserves minimality for the same reason applied to the radical.
Thus it gives ordinary sequences with (2). Apply DD if desired.
Double vector-space duality is exact, commutes with all coherent
tests by finite presentations and preserves projectives and minimality.
A k-dual is pure-injective by tensor-Hom adjunction. This proves
the asserted version with pure-injective cycles.

For arbitrary modules Ext¹(−,M) is the k-dual of Tor₁(DM,−)
by resolving the first variable, so its vanishing has exactly the
given test. A free module is a summand of a product of copies of A,
by splitting the underlying inclusion of vector spaces before
tensoring by finite-dimensional A. Exactness of Hom into A thus
suffices for every projective.

For the orbit d_j=s^j d take the sum over all j of the ordinary
sequences and then DD. This gives (4), since all the zero tests
agree and the two ends are identified by translation of the index.
The module is nonzero and cannot be projective, by minimality.
If e_d(A)≠0 its first Ext into A excludes Gorenstein-projectivity.
If e_d(A)=0, use (3) and periodicity.

## 5. What one can conclude without a size

For any such syzygy-closed C the following are equivalent.

* There is no common finite bound on projective dimensions in C,
  counting an infinite projective dimension as exceeding every bound.
* Def(C) contains a nonzero pure-injective module L with ΩL≅L.

Indeed choose X_n in C with Ω^{2n+1}X_n≠0. Use the window above
centered on ΩⁿX_n, now with an ordinary nonprincipal ultraproduct
of the finite modules and maps, without any size normalization.
Exactness is componentwise on tails. The projective terms are
projective since the summands of finite free modules used at each
index pass to summands of A tensored with a vector space. Minimality
and all coherent zero tests pass as well by finite presentations.
The central cycle is nonzero. Take a sum over the positions and DD
as before. Conversely, if the dimensions are bounded by b, the test
Tor_{b+1}(A/rad A,−) vanishes throughout Def(C). It measures the
top of the corresponding term of a minimal resolution, also in
arbitrary dimensions. This rules out such a period.

In particular take C to be all finite modules of finite projective
dimension. Then infinite little finitistic dimension is equivalent
to this ordinary periodicity in Def(C). A periodic module **with**
nonzero size as in (5) at rate one requires the
[finite-pd growth radius](2026-12-24-010156-the-syzygy-spectrum-of-modules-of-finite-projective-dimension.md)
to be at least one, and this suffices. More generally (5) with
some p,q and nonzero size in K(C) requires and suffices for positive
radius. No implication from an ordinary nonzero periodic module to
positive radius is used here.

For the [336-dimensional algebra](2026-12-24-020716-every-two-sided-orbit-of-finite-pd-profiles-in-dimension-336.md)
over a characteristic-zero field, all the listed orbits therefore
occur on acyclic complexes, with one period in ordinary modules at
each positive eigenvalue. None of the nonzero eigenprofiles has
e_d(A)=0 by the [vanishing theorem](2026-12-24-014005-the-336-dimensional-algebra-has-only-projective-gorenstein-projectives-in-all-dimensions.md).
This distinguishes periodicity even with a normalized size from
a totally acyclic complex.
