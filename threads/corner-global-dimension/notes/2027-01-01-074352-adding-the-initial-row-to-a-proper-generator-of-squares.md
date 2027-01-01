# Adding the initial row to a proper generator of squares

Date: 2027-01-01T07:43:52+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let F be a finite-dimensional algebra whose monomorphisms of
finite modules have finite representation type. On diagrams
of F-modules over the commutative square write

    A → B
    ↓   ↓
    D → E.

Let V consist of the two classes in the
[square approximation](2027-01-01-070000-a-proper-generator-for-squares-of-modules-and-a-reduction-for-pairs-of-flags.md#the-square-approximation),
written U(H,M) and W(g) respectively. The former has M at A
and M/H elsewhere, the latter has zero at A and the two
monomorphisms L→L⊕N given by (1,0) and (1,g) for g:L→N
monic. Enlarge V by all tests supported on A→B whose arrow
is epic or is 0→T. Then every square admits a proper
resolution of length at most two for this enlarged finite
additive class. The last kernel may be taken in add V.

## The first step

Use Z for the additive class of arrows formed by epimorphisms
and arrows 0→T. It is finite up to sums and summands since
an epimorphism is specified by its kernel inclusion. Every
arrow f:M→N has a proper add Z resolution of length at most
one. Map the epimorphism M→im f to f and include 0→N.
Maps from epimorphisms factor through the first summand by
the image condition, and the kernel is 0→im f.

For a diagram X let tX be the subdiagram on the first row
of the kernels of the two vertical arrows. Maps from tests
on the first row land there. Take the usual right add V
approximation P→X, and supplement it by a right add Z
approximation Z₀→tX on the first row. Write K for the
kernel of the resulting map. We have

    tK = ker(tP ⊕ Z₀ → tX).

All vertical maps from B in the tests V are monic, so
tP is supported at A, in particular lies in add Z.
The displayed kernel thus belongs to add Z. Here we can
also compare two right approximations by taking their
pullback, which splits over each domain. At position B
the inclusion (tK)_B→K_B is split as a map of F-modules:
the composite into (Z₀)_B is the kernel inclusion of the
split epimorphism (Z₀)_B→(tX)_B. The splitting of that
epimorphism follows by testing on the arrow 0→(tX)_B.

## The second step

Put M=K_A and let H be the common kernel of the maps to
K_B and K_D. Use the right add V approximation of K from
the square construction,

    U(H,M) ⊕ W(g) → K,

and add the inclusion tK→K. The kernel of this enlarged
approximation is the kernel of

    U(H,M) ⊕ W(g) → K/tK.

The natural surjection M/H→(K/tK)_A is split. Indeed its
kernel T=(tK)_A/H identifies with the image of
(tK)_A→(tK)_B. This image is a direct summand of (tK)_B
by the form of the class Z. Since (tK)_B→K_B splits as
well, the map M/H→K_B gives the required retraction to T.

The last displayed kernel therefore decomposes as the sum
of U(H,(tK)_A) and the kernel of

    U(0,(K/tK)_A) ⊕ W(g) → K/tK.

This decomposition only uses the splitting of M/H, since
at position A the whole kernel equals (tK)_A and W(g)
vanishes there. The last map is a right add V approximation.
Indeed maps from quotient tests factor through the constant
term since both vertical arrows in K/tK are injective. Maps
from any W(g′) lift first into K since the only nonzero
entry in the initial row of W(g′) is at B, where
K_B→(K/tK)_B splits. They then lift by the approximation
of K and descend by projection to the displayed domain.
The length-one result for V puts the remaining kernel in
add V. This proves the assertion.
