# Frobenius-stable thin-leaf star representations

Constructing author: `/root/homological_candidates`, 2026-09-27.
Status: proved/agent proper-class result; no independent audit or owner
checking. No literature novelty claim. Deng--Du's general conjecture is
not resolved.

## Target and purpose

The target is the pre-existing pool entry 158, Deng--Du's final conjecture
in arXiv:math/0307256v1, TeX2690--2694. Its exact author-revision comparison
is recorded in `deng-du-author-revision.md`: the August2004 author manuscript
retains it as Conjecture10.5, PDF page28. This note is a bounded new
construction addressing the proposed small-field counterexample mechanism,
not a new conjecture allocation.

Fix q, let k be the algebraic closure of F_q, and let Q be an inward star
with center c and m leaves. Let sigma fix c and arbitrarily permute the
leaves (and their arrows). Put dimension d at c and dimension1 at every
leaf. Set F=sigma composed with coefficient q-Frobenius.

## Theorem

For every m>=d+1 there is an F-stable representation of this dimension
vector whose endomorphism algebra is k. For d=1 the same conclusion holds
for every m>=1. Consequently Deng--Du's minimal-period assertion holds for
every positive root with thin leaves on such a star, for every q and every
permutation of the leaves. It also holds for the outward star by duality.

Indeed the dimension vector is sigma-invariant, so F-stability gives the
required period1. For d>=2 the Tits form is

    d^2 + m - dm = 1 + (d-1)(d+1-m).

A positive root has Tits value at most1, so its thin-leaf parameters lie
in the stated range. We prove the stronger endomorphism assertion directly.

## Configurations and Frobenius structures

A representation is a list of nonzero column vectors v_j in a d-dimensional
space V, one for each leaf; the leaf maps send 1 to v_j. An endomorphism
consists of T in End(V) and scalars lambda_j such that

    T v_j = lambda_j v_j.

We construct a Frobenius structure on V and the leaves compatible with
their permutation. This is equivalent to F-stability in Deng--Du's sense.
A finite-dimensional k-space with q-semilinear Frobenius has a basis of
fixed vectors over F_q; this is the elementary Frobenius-vector-space
descent used in their Section2. It permits a fixed nonzero vector whenever
we add further leaves below.

If v_1,...,v_d are a basis and v_(d+1) has every basis coefficient nonzero,
the endomorphism equations force all lambda_j, and T, to be one common
scalar. Additional nonzero leaf vectors preserve this property.

## A long orbit

Suppose a leaf orbit has length r>=d+1. Choose theta of degree r over F_q
and, at the successive leaves of this orbit, use

    v_j = (1, theta^(q^j), theta^(2q^j), ..., theta^((d-1)q^j)),
    0 <= j < r.

Every d columns are independent, by the Vandermonde determinant. Thus any
d+1 columns give the scalar-endomorphism property just described. Ordinary
coefficient Frobenius on V sends v_j to v_(j+1), including the cyclic last
step. At every other leaf orbit, put the same fixed nonzero vector at all
its leaves. This proves the theorem whenever a long orbit is present.

## Equivariant Gale duality

Suppose we have a scalar-endomorphism configuration of s leaves in an
a-dimensional Frobenius space W. Let L=k^s, with its basis permuted by
sigma and coefficient Frobenius, and let

    f:L -> W

send the coordinate vectors to the configuration columns. The columns
span W: otherwise the complementary central space would supply a non-scalar
endomorphism. Thus f is surjective. Write K=ker f, an F-stable space of
dimension s-a. Dualizing its inclusion gives a surjection

    g:L* -> K*.

The restrictions to K of the s coordinate functionals are nonzero. If the
j-th restriction vanished, every relation among the original columns
would have j-th coefficient zero. Then the j-th column would not lie in
the span of the other columns, and projection onto it along their span
would be a nontrivial idempotent endomorphism of the configuration.

These nonzero restrictions therefore give a configuration of the same
s leaves in dimension s-a. The induced Frobenius on L* permutes its dual
coordinate basis by the same sigma, and K* carries the dual Frobenius;
the new configuration is compatible with these structures.

Its endomorphisms are still scalars. Let D=diag(lambda_j) be its leaf
endomorphism and U its central endomorphism, so Ug=gD. It follows that D
preserves ker g=im(f*). Hence there is T* on W* satisfying Df*=f*T*.
Dualizing gives Tf=fD. The original configuration has only scalar
endomorphisms, so D and T are scalars; since g is surjective, U is the
same scalar. This proves the required Gale-duality statement without
invoking a classification or an independent computation.

## The exceptional pair of equal cycles

For d>=3 there are at least two distinct Frobenius orbits of degree d
in the affine line over F_q. Here is an elementary bound. For d=3 the
number of elements of exact degree3 is q^3-q>=6. For d>=4 the union of
proper subfields has size at most sum_(i=1)^floor(d/2) q^i, which is at
most q^(d-1). Thus the number of exact-degree-d elements is at least
q^d-q^(d-1)>=2^(d-1)>=2d. Division by the orbit size d gives at least
two orbits.

Choose theta and eta in two such distinct orbits. For two leaf cycles
of length d, put on them the two sets of Vandermonde columns above,
using theta and eta respectively in dimension d. All 2d parameters
are distinct. Every d columns are independent, and d+1 of them force
scalar endomorphisms. Frobenius permutes each prescribed cycle.

For d=2 and two2-cycles, put a conjugate nonrational pair of projective
lines on the first cycle and repeat a rational line on both leaves of
the second cycle. These are three distinct lines in k^2. Any endomorphism
preserving all three is scalar. This works over every F_q, including F_2.

## Induction for an arbitrary permutation

Induct on d. The case d=1 uses v_j=1 at every leaf. Assume d>=2 and the
result in all smaller central dimensions. The long-orbit construction
handles any orbit of length at least d+1. Otherwise every orbit has
length at most d.

Choose an inclusion-minimal union of leaf orbits whose total size s is
at least d+1. Removing any chosen orbit leaves at most d leaves. Since
each orbit has at most d leaves, s<=2d.

If s<2d, put a=s-d, so 1<=a<d. The induction hypothesis supplies an
F-stable scalar-endomorphism configuration of these s leaves in
dimension a, since s>=a+1. Equivariant Gale duality changes its central
dimension to s-a=d. This gives the desired configuration on the chosen
orbits.

If s=2d, minimality forces every chosen orbit to have length at least d;
each has length at most d. There are therefore exactly two chosen
d-cycles. The exceptional construction above applies.

Finally add the unchosen leaf orbits by repeating one fixed nonzero
central vector on each orbit. Scalar endomorphisms persist. This completes
the induction and the theorem.

## Remaining boundary

The complete thin-leaf star mechanism is now excluded as a source of a
counterexample, in arbitrary central dimension and over every finite field.
This is stronger than excluding only center dimension2 or one transitive
leaf orbit. It remains a proper subclass of the recorded conjecture.

For a leaf space of dimension a>1, its image is an a-dimensional subspace.
An endomorphism need only preserve that entire subspace, not the individual
lines in a chosen basis. Grouping a thin-leaf construction therefore enlarges
the endomorphism algebra and does not prove indecomposability. Longer arms
introduce flags and the same issue. No counterexample or full construction
was obtained for these mixed-subspace/flag cases. Finite-field scarcity of
individual subspaces is insufficient by itself; any successful mechanism
must force every *joint* Frobenius-compatible configuration to decompose.

No QPA or other module computation was used. No new source fetch,
citation-provider job, data output, canonical edit, or manuscript edit
was made in this bounded pass.
