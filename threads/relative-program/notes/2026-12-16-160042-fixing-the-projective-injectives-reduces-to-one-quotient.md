# Fixing the projective-injectives reduces the problem to one quotient

Date: 2026-12-16T16:00:42+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. The formula

Let C have the assumptions of [finite equidistribution](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md).
Write P,I for the projectives and injectives, J = P ∩ I and

    D = C/[J]

with its extriangulated quotient structure. We use the same
letters for sets of indecomposable labels and additive closures.
Here J denotes the common boundary, not a radical.

Prescribe **exactly** the labels of J present in a subcategory.
Write A for the present ones and R = J ∖ A for the omitted ones.
In D take

    U_R = {u not in J : Irr_C(p,u) ≠ 0 for some p in R}.

Give D the relative structure E_{U_R}, keeping precisely the
extriangles whose deflation lifts all maps out of U_R. Call the
result D_R. Its projectives are the old projectives of D and U_R.
Its injectives are the old injectives and the non-J predecessors
of the omitted p by **arrows** u → p. Equivalently the added
injectives are τ_D u for the nonprojectives u in U_R. This is
[relative AR translation](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md#4-the-smaller-category) and mesh
rotation.

**Theorem.** For every set X of the remaining labels,

    Q_C(A ∪ X) = A ∪ Q_{D_R}(X),
    S_C(A ∪ X) = A ∪ S_{D_R}(X),
    H_C(A ∪ X) = A ∪ H_{D_R}(X).                                    (1)

On Q-closed inputs the **actual bijection** splits the same way:

    Φ_C(A ∪ X) = A ∪ Φ_{D_R}(X).                                    (2)

In particular, put a separate variable t_p on each member of J
and use q for every other label. With Z denoting the counting
polynomial on either side,

    Z_C(q; t) = Σ_{R⊆J} (∏_{p in J∖R} t_p) Z_{D_R}(q).              (3)

The input on the right is one additive category, with the
extriangulated structure varying by a union of specified sets
of AR ends. Arrows **between** members of J play no role.
Neither do the positive multiplicities of the arrows in the
definition of U_R, beyond whether they vanish.

## 2. Including a common boundary

For A ⊆ J the quotient C/[A] takes Q-closed sets containing
A bijectively to Q-closed sets in the quotient, and likewise on
the S-side, by [the boundary construction](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md#6-two-consequences).
The factorization tests also give compatibility of Q and S
on arbitrary sets containing A. Thus hulls correspond.

To check the recursion, for a hull B containing A its image
is the quotient B/[A] as an extriangulated category with the
middle-term convention. Indeed extensions between the remaining
endpoints are unchanged by the quotient and membership of a
middle term in B is detected after quotienting, since B contains
A. One can discard A-summands of endpoints by splitting. Hence
the two boundaries lose just A and the AR translation on paired
labels is unchanged. The smaller costable category of the recursion
is the same on either side: after quotienting by all the
injectives the additive category is the same, and the additional
lifting condition on deflations from the surviving injectives
can be checked modulo [A]. Any error through A lifts by projectivity.
For the AR labels one can also directly use unchanged extension
groups and right and left almost splitness on the remaining
labels. Applying the recursion gives (2) for this preliminary
quotient.

The arrows on surviving labels are unchanged, since passages
through deleted objects lie in radical squared. Thus from now on
we can assume A empty and R = J.

## 3. Omitting the common boundary

The full subcategory B on the labels outside J is a hull. Indeed
a deflation onto an object of J splits and an inflation from
one splits as well. Let F : B → D be the full additive projection.

**Comparison of extensions.** For endpoints outside J an ambient
extriangle a → M → x has middle outside J (meaning no summand
in J) exactly when its image belongs to the relative structure
E_{U_J}. Thus F : B → D_J identifies all extension groups, with
their realizations. It can still have a nonzero kernel on maps.

First, every u in U_J is projective in B. Otherwise factor an
irreducible p → u, p in J, by lifting along a nonsplit deflation
in B onto u. Both factors are radical in C, impossible.
Consequently an extriangle in B maps to a relative one.

Conversely, the lifting condition in D gives the actual lifting
condition in C for maps from U_J to x. Indeed maps to M in D
lift as maps in C and the remaining error through J lifts by
projectivity. The same lifting holds for all projectives of C.
Suppose p in J is a summand of M with inclusion l. The composite
p → M → x is radical and factors through the source at p.
Every summand of the source target is in J or in U_J. By the
lifting just proved this composite therefore has a lift l′
to M factoring through the radical source. Now l−l′ factors
through a by the weak kernel property. This too is radical
since a has no summand p. This contradicts the section l.
The proof includes the case of a zero source.

Thus the quotient preserves the full extension data in exactly
the asserted sense. We use here the closed relative subfunctor
and the quotient by projective-injectives as in
[Iyama–Nakaoka–Palu](https://arxiv.org/abs/1805.03776v3),
lines 1668–1725.

For endpoints in B the realized middle terms in B and in D_J
have identical labels with multiplicities. The projection is
bijective on the remaining indecomposable labels, since its
kernel is radical. Deflation targets and inflation sources
are therefore identical, proving (1), including hulls. The
same comparison of extensions holds after restricting to any
common hull B′, since belonging to the smaller hull is a
condition on the middle. In particular projectives, injectives
and translation labels there agree. For translation, almost
split extension classes are detected by annihilation under
radical maps out of the first or into the last term. The
projection is full and preserves and reflects radicals.

## 4. Why the bijection itself agrees

Let B′ be as above. On its labels the projection has kernel
the maps through J in C. This kernel is contained in **both**
ideals of maps through the two boundaries of B′. In fact a map
x → p → y with p in J has its second map lifting along an
ambient deflation P′ → y from a projective of B′. It has its
first map extending along x → I′ into an injective of B′.
Both facts use that the extriangles of the hull are ambient
extriangles. Thus F induces additive equivalences on both the
stable and costable categories of B′.

The relative structure making the injectives of B′ projective
as well is specified by vanishing of pullbacks, a condition
unchanged by the full projection and identification of extensions.
Hence the smaller category in the recursion is equivalent as an
extriangulated category on the two sides. The matched boundary
labels and translation are identical. This proves (2), with
the empty-boundary terminal case immediate. The preliminary
quotient of §2 and then (2) give (3).

## 5. For Frobenius categories the one quotient is triangulated

Assume P = I = J. Write D for the stable triangulated category
and U = U_R. In (1) one uses precisely the following two tests
on X ⊆ ind D, for every y outside X:

    D/[X](U,y) ≠ 0         on the Q side,
    D/[X](y,τ_D U) ≠ 0     on the S side.                              (4)

Here nonvanishing is for at least one object on the given boundary.
Indeed the relative projectives and injectives of D_R are U
and τ_D U. This formulation works intrinsically in **any** finite
triangulated category D and with **any** choice of U, by the
relative construction. It preserves the common hull for these
two tests, which need not be a triangulated subcategory.

The largest triangulated subcategory T of C identifies under
stable projection with

    thick_D(U_J)^⊥.                                                    (5)

Indeed no nonzero object of J is forced by zero. On objects
without such summands the comparison of §3 detects the entire
zero-middle extriangle. In D_J the permissible zero-middle
extriangles are Ωx → 0 → x with D(U_J,x) = 0. Iterating gives
the orthogonality to all shifts, which is the assertion on
labels by [the sign-change theorem](2026-12-16-153921-the-reversible-roots-and-the-largest-triangulated-subcategory.md).
The projection is fully faithful there, since maps through J
vanish. For two such endpoints every D-extension satisfies the
relative condition, so the comparison identifies the triangles.

In the ordinary module case over a representation-finite
selfinjective Artin algebra, a nonsimple projective p contributes
the unique label p/soc p to U_J, and its translate is rad p.
Indeed the socle quotient is the minimal source and the radical
inclusion is the minimal sink, by injectivity and projectivity.
A simple projective contributes nothing. In particular the
stable category together with these marked labels reconstructs
the two closure systems, their bijection and the entire marked
counting polynomial by (1)–(4).

## Canonical implications

Each choice of the projective-injectives reduces to the same
quotient with a relative structure determined by the omitted
labels. This preserves the matching at every stratum. In the
Frobenius case the stable triangulated category suffices with
the outgoing neighbours marked, and (5) identifies precisely
where the original category is already triangulated.
