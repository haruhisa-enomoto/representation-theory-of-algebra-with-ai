# Why one movable block gives splitting for arbitrarily many blocks

Date: 2026-12-31T18:10:35+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

This replaces the [two-parameter proof using the characteristic polynomial](2026-12-31-174917-two-scalar-parameters-suffice-to-make-all-powers-split.md).
There is no operator, prime size or irreducibility condition.
All blocks move together in two scalar parameters. In particular
we need no separate argument distinguishing the blocks in order
to prove splitting.

## The statement

Use a finite-dimensional algebra A over an algebraically closed
field k, fixed finite right modules H,U and finite left projectives
P,Q. Allow left modules M with a projective presentation d on which
H ⊗ d is invertible. Allow arbitrary direct sums of finite projectives
as terms, and put E = U ⊗ −. Assume E detects isomorphisms of allowed
modules, also over K=k(s,t), using the scalar extensions of A,H,U.

For some positive r prime to the characteristic take a nonempty
open set of maps

    d : Pʳ → Qʳ

giving allowed modules N(d) = coker d by these presentations,
with dim E(N(d)) = r.

**Theorem.** For every positive q prime to the characteristic,
for a dense set of q-tuples d₁,…,d_q of these maps,
every surjection from any mixed finite sum of the N(dᵢ) to an
allowed module splits. We show how to meet any additional
nonempty open condition on the q-tuple.

## Why we use two scalars

Put m=rq and take a primitive m-th root ζ of unity. Index the m
copies by j modulo m, grouping residues modulo q into blocks.
On the copy space put

    L eⱼ = eⱼ₊₁,        D eⱼ = ζʲ eⱼ.

Thus DL = ζ LD. The two simultaneous changes of basis commute
on presentations, and both preserve the space of block diagonal
presentations. A given block diagonal presentation d₀ has
a unique expression

    d₀ = Σ dᵢⱼ ⊗ LⁱDʲ,             0 ≤ i,j < m,  q divides i.

Indeed Fourier expansion on each allowed diagonal gives the
coefficients in Hom(P,Q). Replace each coefficient by sⁱ tʲ dᵢⱼ,
giving d(s,t) with d(1,1)=d₀. Substitution s ↦ ζs conjugates
by D and t ↦ ζ⁻¹t conjugates by L. Thus the moving cokernel N
over K has two semilinear transformations, given by these
substitutions followed by D⁻¹,L⁻¹ respectively. They have m-th
power one and commute up to a primitive m-th root of unity.
They act the same way on E(N), which has dimension m.

**There is no nonzero proper subspace of E(N) preserved by both.**
Otherwise on its determinant line a basis vector transforms by
two coefficients a,b in K*. Each coefficient has product one
over its m successive translates. Its lowest Laurent term, first
in t and then in s, therefore has both exponents zero, since
translation preserves the exponents. Hence translation preserves
the leading coefficient as well. Comparing leading coefficients
in the commutator gives one. But on this line the commutator
is a primitive m-th root raised to the dimension of the subspace.

## Splitting by adding the translated surjections

Given a surjection from a sum of copies of N onto an allowed
module over K, take its direct sum with all its translates under
the m² substitutions. The target remains allowed. Identify the
translated sources with sums of N by the transformations just
described. The kernel on E of the new surjection is invariant
under the two transformations on E(N) together with translation
of the copy labels. Indeed they transport each original kernel
to the next one, and the scalar discrepancies do not change
subspaces.

In each orbit of m² copies choose a basis of the multiplicity
space fixed by the semilinear translations. Explicitly, for
every monomial w=sⁱtʲ with 0 ≤ i,j < m take the vector with
entry g(w) at label g. These vectors are invariant and form a
basis by the two Fourier matrices. In this basis the kernel on
E is a subobject of a sum of copies of the same simple object,
where maps are linear and respect the two transformations.

Consequently some coordinate subsum maps isomorphically onto
the quotient on E. Indeed take a maximal independent collection
of nonzero coordinate images. Every remaining image is zero
or simple, and therefore contained in their sum. Since the
change of basis acts also on the source modules and E detects
isomorphisms, the corresponding subsum maps isomorphically onto
the whole target. The translated direct sum splits, so its
original surjection splits as well. This works for arbitrary
multiplicities.

## Specialization for all multiplicities at once

Shrink the torus to a principal open with coordinate ring R on
which the moving cokernel N has a fixed basis and the blocks
satisfy the prescribed open conditions. We may choose d₀ where
each cokernel has its least dimension in the given open, so
the rank is constant on a neighbourhood of (1,1).

If splitting fails on a dense set of points x, at each such point
remove a maximal direct summand killed by a nonsplit surjection.
This gives a surjection

    πₓ : Cₓ → Mₓ

from a summand Cₓ of some power Nₓ^{lₓ} to an allowed module.
Here Nₓ is the sum of the specialized blocks. The kernel is
nonzero and contains no nonzero direct summand of Cₓ.

Take products over x and then localize to K, using evaluation
for the R-action. This exact operation gives a surjection
π:C → M with nonzero kernel. Indeed choose a nonzero vector at
each point. No nonzero element of R annihilates this tuple by
density. The target remains allowed by applying the operation
to its presentations, since there are only finitely many types
of finite indecomposable projectives and tensoring by H commutes
with products. The source is a summand of N ⊗_K B where

    B = K ⊗_R ∏ₓ k^{lₓ},

by the fixed basis for N. Thus π splits by the preceding result,
extending by zero on a complement.

Here is a direct contradiction using Fitting's lemma. Take
0 ≠ v in the kernel. Its image in N ⊗ B belongs to N ⊗ B₀
for a finite-dimensional subspace B₀. The inclusion of B₀
with a chosen basis can be taken from tuples of vectors at the
points by clearing denominators. It has a retraction given by
tuples of linear forms after localization. Indeed these forms
separate vectors, since for a surviving tuple one may at every
point select a nonzero coordinate whenever present. Thus the
forms restrict to the entire dual on B₀.

Write h = dim B₀. Map Nʰ to N ⊗ B using that basis, project
to C, then by splitting onto ker π. Return to Nʰ using the
inclusion into N ⊗ B and the retraction. The composite fixes
the nonzero vector representing v. But this endomorphism is
obtained by product and localization from endomorphisms of
Nₓʰ factoring as

    Nₓʰ → ker πₓ ⊆ Cₓ → Nₓʰ.

For the first arrow use that maps from Nʰ into ker π commute
with the operation by finitely many linear equations in the
fixed basis. For the last use the stated tuples of linear forms.
Clear denominators in both arrows. Every such composite at x
is nilpotent. Otherwise its invertible Fitting summand would
embed as a nonzero direct summand of Cₓ inside the kernel. The
nilpotence bound h dim Nₓ is independent of x, giving the same
nilpotence after localization, a contradiction.

## Application without a natural operator

Use the notation of [§§4–7 of the simultaneous inversion criterion](2026-12-31-180027-when-one-map-between-projectives-suffices-for-infinitely-many-modules.md).
Take there the finite list in Jₐ generating A together with U.
Include also objects spanning the hyperplane a=0 and a single
middle term of the pencil. Complete the list to H of class b[S].
Thus E detects isomorphisms by the argument with cones in §7
there. Only this single middle term is needed for detecting
isomorphisms.

Take any sufficiently large r prime to the characteristic.
The hypotheses above hold on the open set of maps from
the pair of projectives for a repeated r times, passing H
and the injectivity test on W. We can insist that the q blocks
have no common indecomposable summand pairwise. In fact to each
block attach the set of points of the projective line where the
test on the corresponding middle term fails. It is the zero set
of a nonzero homogeneous determinant of degree r, by the connecting
map in §4 there. Its coefficients are regular in local bases of
the kernel and cokernel of the fixed end tests. Disjointness of
these sets is open by the resultant. It is attainable by choosing
one block at a time avoiding the earlier finite sets. One r works
independently of all choices. The elementary maximum-rank bound
depends only on the sizes of the individual tests, which are
bounded, and a finite intersection of nonempty opens in the
space of maps is nonempty.

The presentations are minimal by disjointness of projectives
and sincerity of W. Each nonzero indecomposable summand gives
a summand presentation with index on the same line, by the
hyperplane condition. Its index is a positive multiple of a
since it has no other projective types available on either side.
It therefore has a nonempty failure set by the same determinant,
contained in that of its block. This proves the assertion on
common summands.

Take one indecomposable per block, increasing q to an integer
prime to the characteristic when necessary. Any quotient of
sums satisfying the W test is allowed as in §7 there, so splits.
Thus for the application we use the pencil only to tell apart
ordinary modules, with no need for its endomorphism on E.

## Canonical implications

For arbitrary finite-dimensional algebras this gives simultaneous
splitting in all multiplicities on dense sets of block tuples.
For each family constructed at points with the least cokernel
dimensions, one open of the torus suffices.
There is no heredity assumption. The choice of the pair P,Q
in the application still uses the earlier argument on indices.
