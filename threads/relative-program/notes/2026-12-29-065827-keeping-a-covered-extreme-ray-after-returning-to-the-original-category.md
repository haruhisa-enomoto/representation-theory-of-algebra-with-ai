# Keeping a covered extreme ray after returning to the original category

Date: 2026-12-29T06:58:27+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use the AR setting
over a local commutative Artinian base. Let T be finite Q-closed,
Z=Q(0), Z′=S(0), r=|Z|=|Z′| and

    A=T/[Z],        W=D C(p₀,−)|T

for a projective p₀ deflating onto a generator of T. View A as
a category of projectives and use its basic algebra. In the
two-term category D for W write π for the first term of the
minimal lift, as in [the lattice argument](2026-12-29-063227-bounding-the-grothendieck-group-when-finitely-many-first-terms-occur.md).
In particular π is used on objects only.

Use [the chain at a covered extreme ray](2026-12-29-065827-a-chain-after-restriction-at-a-covered-extreme-ray-over-a-local-base.md)
with P in D, obtained by lifting from the residue algebra. Thus
P is an indecomposable presilting complex on an extreme ray of
the submodule inequalities for the central socle of W, with the
inequalities taken over the residue algebra.

**Theorem.** The family add(Z′,πP) is S-closed, with πP one
indecomposable. If πP lies outside Z′, this family extends in
H(T) to an S-closed family of every finite size from r+1 up to
the size of H(T). The same extension conclusion starts at r
when πP belongs to Z′.

## 1. Setting up the chain in C

Use the notation ρ,D₀,D₁,O_j,X_j,R_j of the chain. Set

    U_j = S_C(π O_j),             B_j = H_C(π O_j) = Q_C(U_j).

These are increasing subcategories of H(T), since π takes values
there. We use the inclusion

    π H_D(F) ⊆ H_C(π F, Z′)                                           (1)

of [the lattice argument, §3](2026-12-29-063227-bounding-the-grothendieck-group-when-finitely-many-first-terms-occur.md#3-relating-the-two-hulls).
In particular, whenever ρG is in the family at step j, the
chain gives πG in B_j. At step zero, U₀=add(Z′,πP) and πP
is indecomposable, by the
[minimal lift and subobject argument](2026-12-27-190605-two-choices-beyond-the-objects-forced-by-zero.md#1-lifting-a-family-from-the-homotopy-category)
applied to the splitting list consisting of P. That part of the
argument uses just splitting on sums of P. For example, take an
indecomposable summand of πP on which its inflation into the
middle of the presentation is nonzero. Composition gives a
noncontractible first factor in D, hence P itself by splitting.
The summand already contains πP, proving the assertion.

For every finite n up to the size of H(T) some B_j has at least
n types. In the infinite-chain case, otherwise the increasing
union of the B_j has only finitely many types. By (1) the
inverse image in D of the union downstairs then has only
finitely many first-term types, contradicting the
[Grothendieck group bound](2026-12-29-063227-bounding-the-grothendieck-group-when-finitely-many-first-terms-occur.md)
and the last assertion of the chain. In the finite-chain case
the terminal O_j has hull D. The π images and Z′ generate H(T)
as a hull. Indeed for a surviving t in T the presentation of its
projective shift has the form

    π(t[1]) → t → z,          z in Z.

The first arrow is itself a deflation since ambient projectives
have no maps to z. Lift a projective deflation onto t and use
cancellation. Thus the terminal B_j contains T by (1).

If n is reached already in B₀, use
[filling within the hull](2026-12-29-063227-filling-sizes-and-returning-through-a-finite-subcategory.md#1-filling-an-interval).
Otherwise take the first step j reaching n. Write

    U=U_{j−1},    B=B_{j−1},    O=O_{j−1},    R=R_j.

Thus U and B are finite. Choose an indecomposable summand K of
πR outside B. All the remaining summands belong to B. To see
this use the split decomposition πR=K ⊕ K' and §1 of the lattice
argument. We get a triangle G→R→G' in D with first terms K
and K' up to summands from Z′. Since K is outside B, ρG must
contain X_j, by (1) and S-closure of the family at j in D₀.
In any inflation between sums of this family, the map on X_j
multiplicities is injective modulo the radical. Otherwise there
would be a radical inflation from X_j into the family. Iterating
on its X_j components would put X_j in the preceding S-closed
family by nilpotence. Hence ρG→X_j has an invertible
component. After splitting it off, the remaining source inflates
into zero and therefore vanishes by sincerity of the test in D₀.
Thus ρG→X_j is an isomorphism, ρG'=0 and K' belongs to B.

In particular H_C(B,K)=B_j. We prove the deletion condition of
[the enlargement theorem](2026-12-29-065827-enlarging-a-finite-hull-by-deleting-components-of-inflations.md) for K over U. This suffices
since the resulting size-n family retains B and hence πP and Z′.

## 2. Comparing the maps before and after deleting components

Take an arbitrary inflation V→K^s ⊕ U₁, U₁ in U. Using the chosen
summand inclusions and an inflation U₁→πO' with O' in O, obtain

    u:V → L = πR^s ⊕ πO'.

Write F=R^s ⊕ O'. Choose the sum of its minimal presentations

    L ─i→ a ─d→ b,

with a in T having no Z summand. Complete iu to V→a→c,
writing g:a→c for the deflation. It may be chosen by composition
so that d=h g, with the cone of u first for h. Both c,b are in
T by Q-closure. All maps a→Z factor through g since they factor
through d. We use bars for maps in T/[Z], and write G for the
two-term complex of the map g there. The triangle of composable
maps gives an inflation

    α:G→F

with negative component the identity on the image of a. The
deflation test of [claim 117](2026-12-27-175655-removing-the-objects-forced-by-zero-from-the-obstruction.md)
puts all these complexes in D. Thus G belongs to D₁ by
S-closure, and ρG is a sum in the family at step j.

Choose the left minimal approximation from the chain,

    G ─l→ F_G → P' → G[1],          F_G in O_j, P' in add P.

It induces an isomorphism under ρ. Write F_G=R^t ⊕ O'' with
O'' in O. Factor α through l. Its map to the R^s summand has
full column rank on the R multiplicity space of F_G, by applying
ρ and using the X_j argument above. Indeed the residue division
ring of R maps into that of X_j since nonunits in the local
Artinian endomorphism ring are nilpotent, and all the other
summands reduce to zero or older types. Select t of the s rows
independent on that space. Retain just these copies of R together
with O', and append to α the component of l into O''. The result

    β:G→F' = R^t ⊕ O' ⊕ O''

is l followed by a split monomorphism. In particular β is an
inflation in D and ρβ is a section with complementary summand
a sum from the preceding family.

The new component G→O'' is represented by a chain map. It can
be realized by a map w:V→πO'' with the corresponding square on
negative terms **in C**. Indeed lift its two components in T,
using the chosen presentation of O''. The discrepancy of the
square factors through Z, hence through g. Correct the positive
component by this factorization, through Z, and complete the square
of deflations to a morphism of conflations. This proves the
assertion without requiring a functor π on maps.

Let u':V→πF' be the actual projection of u to the retained
summands with w appended, and write πF'→a'→b' for its target's
chosen presentation. The negative component of β has a lift
v:a→a' for which

    v i u = i' u',                 i':πF'→a'.

This holds by construction for the new component and by ordinary
projection for the others. Since β is an inflation between
two-term complexes, the column (v,g) reduces to a split monomorphism
in T/[Z]. This is exactly cancellation of the term in degree
−2 in the mapping cone. The column is split monic in C as well,
since a has no Z summand and the omitted ideal on a is radical.
Consequently i'u' is an inflation, by composing (v,g) with iu
and cancelling the zero component. Hence u' is an inflation.

## 3. The actual cone

It is important that the cone of this **particular** u' belongs
to B. Maps of complexes can have more than one completion on
first terms. We check the cone without identifying such maps.

By composition for u' followed by i' obtain

    V → a' ─g'→ c',            d'=h' g': a' → b',

where the cone N of u' is first for h'. Use the equality
v i u = i' u' to complete (1_V,v) to a map from the conflation
of g to that of g'. It induces an isomorphism of reduced complexes

    G → G',             G' the complex of the reduction of g'.

Indeed a left inverse of (v,g) has first component v' with
v'i'u'=iu. Use this to make a reverse map. The composites have
negative component equal to the identity modulo maps through
the respective differential, by weak exactness. Subtract a
homotopy to arrange the identity there. Such an endomorphism
is invertible in D. Indeed a chain map with zero negative
component gives a radical map between the two-term objects.
This is still seen on minimal representatives by projecting
and including along the contractible summands. Each nonzero
indecomposable has a nonzero negative term by sincerity. Thus
no component between indecomposables can be invertible, since
an isomorphism of radical complexes in the homotopy category is
a chain isomorphism. Apply this criterion to the differences
from the identity.

Now compose G→G' with the inflation G'→F' from g',h'. The
resulting map has the same negative component as β. This equality
persists after ρ, which is termwise. The difference after ρ
therefore belongs to the categorical radical in D₀ by the same
criterion and sincerity there. It follows that the actual map
after ρ is split monic with the same complement up to isomorphism,
by reduction on multiplicity spaces and Krull–Schmidt. Thus the
restriction of the complex of h' belongs to the preceding family.

By (1), π of the reduced complex of h' belongs to B. This also
puts N in B even if h' has redundant components or does not yet
take care of all maps to Z. In detail append to h' a left
Z-approximation of its source. This is still a deflation by the
projective test. The Z summands of its source now split off as
identities, and by the minimal lift description the first term
is a sum of π of the reduced complex and members of Z′. It
deflates onto N. Indeed composing with projection onto b'
gives a conflation from that first term to N with last term
in Z, so its first map is a deflation by the same projective
argument as in §1. This proves N in B.

Finally the map to πF' just considered factors as

    V → K^t ⊕ U₁ ⊕ πO'' → πR^t ⊕ πO' ⊕ πO''.

The second map is an inflation. Thus the first is an inflation
by cancellation, and its cone inflates into N by composition.
It belongs to B. This is exactly the deletion condition since
πO'' belongs to B. The enlargement theorem now proves the claim.
