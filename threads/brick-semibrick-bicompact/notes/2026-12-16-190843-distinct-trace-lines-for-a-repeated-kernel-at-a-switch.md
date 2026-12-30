# Distinct trace lines for a repeated kernel at a switch

Date: 2026-12-16T19:08:43+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Consider the [incompatible switch](2026-12-16-155441-a-uniserial-extension-for-every-incompatible-switch.md)
in a rank-three E-finite algebra. Write W=Filt(U,D) at g,
where U is negative and D is its longest orthogonal positive
neighbor. The previous supplier A=A₀ is positive, orthogonal
to D, with g[A]=1. There is a uniserial X=M_c in W, top D
and c≥2 further factors U, with a map X→A nonzero on its
simple W-socle. Write M_j for its quotient of class D+jU.

Suppose that b consecutive advances starting at A on its
positive chain have the same kernel U,

    0 → U → A_(i+1) → A_i → 0                (0≤i<b).

Then the self-extension space of U contains **b+1 distinct
lines**, whose trace lines are also distinct. There is one more
distinct line if c≥3. More precisely the extension X of the
switch continues to a uniserial M_(c+b) with top D. Write δ_j
for the class in Ext¹(U,U) obtained by restricting M_(j+1)→M_j
to the simple socle U of M_j. The lines at the indices

    c−1, c, …, c+b−1

are pairwise distinct and, when defined, the lines with indices
1≤j<c−1 are different from all of them. No linear independence
of the whole list is claimed.

This local statement holds over algebraically closed fields.
Over an algebraic closure of a finite field, take a split basic
model defined over 𝔽_q, including the primitive idempotents.
Then with d=dim Ext¹(U,U) one has

    b + 1 + 𝟙_{c≥3} ≤ (q^d−1)/(q−1).

In particular the bound is uniform for such switches over a fixed
algebra, since d is at most the reduced cocenter dimension. This
controls a repeated kernel starting at the switch. It gives no
bound on the number of switches.

## The local argument

Only the data in the first two paragraphs are needed, with g
nonnegative on t. In fact the conclusion up to the count for c≥3
uses just the corresponding modules, their signs and the W-socle
condition. We use the [unit correspondence](2026-11-28-192401-submodules-of-the-semistable-middle-and-kronecker-families-in-degree-two.md#the-bricks-of-weight-one).
Its argument for the simple parameter works unchanged over
algebraically closed fields. It uses the two completion hearts,
one-dimensional evaluation and the exact sequences there. Finiteness
of the subobject lattice of the middle follows because each
subobject gives a unit brick of bounded length, with inclusions
detected by Hom. Equivalently two distinct subobjects with the
same class would give two orthogonal ordinary bricks of the same
class and sign. The incompatible-switch construction of X uses
these same facts, the equal-class test, and the numerical
semistability and length inequalities, which also work here.

Each A_i is a strict positive g-unit. Its g-value is one and
it has no map to U by the signs, and none to D by induction
using Hom(U,D)=0. A nonzero quotient of zero value would belong
to W and have a simple quotient there. In the larger completion
heart let Y_i be the largest W-subobject of A_i. These are
quotients of the semistable middle W₀ at g. The surjections
above give exact sequences in W

    0 → U → Y_(i+1) → Y_i → 0.

Indeed the original sequences also lie in this heart. The maps on
the complementary simple quotients of A_(i+1),A_i are isomorphisms,
by one-dimensional evaluation.

The map X→A embeds X into Y₀, since the kernel in W misses the
simple socle. Take successive preimages of this subobject to obtain

    M_(c+i) ⊆ Y_i.

Each preimage has just one simple subobject, the new kernel U.
Indeed a second would project to the U-socle of the preceding
member and give a direct sum of two copies of U, impossible in
a quotient of W₀. Every nonzero subobject thus contains the
kernel, so the preimage is uniserial and the notation is
consistent. All M_j are bricks, since every nonzero quotient
has a D-factor while every proper subobject has none.

For j<c+i we have Hom(M_j,A_i)=0. Otherwise its image in Y_i
would have a D-factor. The intersection with M_(c+i) would
still have a D-factor, by disjoint composition supports of
two subobjects modulo their intersection. This disjointness
follows from finiteness of the subobject lattice, since a common
simple factor gives a subquotient consisting of two copies.
The intersection would therefore be the whole M_(c+i), impossible.
Thus A_i and M_j are Hom-orthogonal, using strictness of A_i
for the other direction.

## Separating the lines

Every indicated δ_j is nonzero by uniseriality. By pushout
along U→M_j its trace belongs also to the self-extension trace
space of M_j. For j=c+i, i<b, it belongs to that of A_i as well.
Indeed the extension defining M_(c+i+1) is the pullback of
the one defining A_(i+1) along M_(c+i)→A_i by the diagram in
the larger heart. Restrict to U and push out along the composite
U→M_(c+i)→A_i. In each case the trace equality is ordinary
cyclicity on off-diagonal derivations. The common trace is nonzero
by [trace injectivity](2026-11-27-021616-infinitesimal-traces-and-exchanges-with-one-extra-cocenter-dimension.md).
It cannot lie on any earlier line by the orthogonality just
proved and [simultaneous trace injectivity](2026-12-12-222204-double-derivations-zero-cyclic-contractions-and-extension-of-actions.md#simultaneous-self-extension-traces).

To separate c−1 from the earlier indices use the
[pushout test](2026-12-16-160755-two-trace-directions-or-an-immediate-return-at-a-switch.md)
with the map U→A. This restriction of X→A extends over the
bottom two U-factors of X. It cannot extend over the bottom
two U-factors of any shorter M_(j+1), 1≤j<c−1.
Indeed the pushout of M_(j+1)→M_j is nonzero for j+1<c since
M_(j+1) has no maps to A. Restricting Ext¹(M_j,A) to the socle
is injective, since Ext¹(M_(j−1),A) has dimension at most one
by orthogonality and is generated by the pushout for M_j.
This proves the separation in any characteristic.

Finally apply q-Frobenius to the split model. It preserves the
numerical cut and fixes all the indicated relative simples up
to isomorphism, by the equal-class test and monicity or epicity.
Each M_j is fixed too. A nonzero map to its twist in W must be
onto by the top and filtration counts, and the equal-class test
supplies one. Twisting therefore fixes the trace lines just
constructed, since the quotient series and the socle are unique
and their identifications are unique up to scalars. The trace
space of U is a Frobenius-invariant subspace of the dual of the
ambient algebra, of dimension d. A reduced row echelon basis
is defined over 𝔽_q by uniqueness. The fixed projective lines
are its 𝔽_q-points, giving the claimed bound.
