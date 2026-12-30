# The infinite irreducibles and the colimit criterion without extension closure

Date: 2026-12-22T16:20:38+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional **E-finite** algebra over an
arbitrary field k. Let H be any full subcategory of finite
modules closed under isomorphisms and images of its morphisms.
Use the [lattice L(H)](2026-12-22-160208-mutual-hom-perpendiculars-in-image-closed-subcategories.md) of mutual Hom-perpendicular pairs
(T_x,F_x). For a torsion class c of finite modules put

    P(c)={0≠P∈c    : every proper submodule is in c^⊥},
    N(c)={0≠N∈c^⊥  : every proper quotient is in c}.

These are the relative simples, including those that need
not be maximal under epimorphisms and monomorphisms
respectively. For each maximal interval I=[u_I,s_I] of
tors A avoiding functorially finite points set

    U_I=H∩P(u_I),                  V_I=H∩N(s_I).

All sizes of such lists count isomorphism types.

## Irreducibles

The ordinary join-irreducible elements of L(H) that are
not completely join-irreducible are indexed **without
repetition** by the I with U_I infinite. Their values are

    j_H(I)=⋁_{P∈U_I} j_H(P),       F_{j_H(I)}=H∩u_I^⊥.

Dually the additional meet-irreducibles are indexed by the
I with V_I infinite, with values

    m_H(I)=⋀_{N∈V_I} m_H(N),       T_{m_H(I)}=H∩s_I.

The finite labels have their usual meanings in L(H).
For every pair of available labels B,C on the respective
sides one has

    j_H(B)≤m_H(C)     ⇔     j(B)⊆m(C),

where j,m are the ambient irreducibles of Claim 196, taking
the values u_I,s_I at an infinite label. Thus the comparison
is **exactly** the finite-rank Hom test in ordinary modules
on choosing a simultaneous infinite brick per interval.

### Detection on positive labels

We give details for the join assertions. On P(c) order
quotients below their sources. The following estimates hold
for each I, with W_I=s_I∩u_I^⊥.

* Every infinite sublist of P(u_I) generates u_I as a
  torsion class. Each fixed member of P(u_I) is a quotient
  of all sufficiently long members.
* If an infinite sublist is positive also at c with
  u_I⊆c, then c⊆s_I.

Indeed the normalized Hom profiles of long members have
all cluster points in C_I by [Claim 227](2026-12-22-063236-relative-simples-at-both-ends-of-a-wide-coatom.md).
The classes of zero input and zero output there are
exactly s_I and u_I^⊥ by [Claim 225](2026-12-22-062053-orthogonal-products-and-convex-joins-of-profiles-at-infinity.md).
Thus the right perpendicular of any infinite sublist in
finite modules is u_I^⊥. For a fixed target outside u_I^⊥
all sufficiently long members map to it nontrivially, and
for a positive target these maps are epic. Likewise every
fixed source outside s_I maps nontrivially to all sufficiently
long members. This is impossible for a fixed source in c
if they are positive at c. Here E-finiteness gives finiteness
at bounded lengths.

At x set c=tors T_x. The positive labels D_x of Claim 336
are exactly H∩P(c). In one direction a nonzero map from c
to a relative positive must be epic since its nonzero image
receives a nonzero map from T_x, by testing the first
nonzero filtration factor. For the converse H∩c=T_x by
mutual perpendicularity. In P(c) the nonprincipal maximal
directed lower sets are P(c)∩u_I for I containing c, by
[Claim 196](2026-12-22-035200-ordinary-join-irreducibles-and-canonical-semibricks-including-infinite-labels.md).
Their intersections with H are in U_I. Whenever infinite
such an intersection is still directed, by the quotient
estimate above, and has ambient torsion closure u_I.
These infinite intersections are precisely the nonprincipal
maximal directed lower sets of D_x. Indeed the intersections
together with the finite contributions from principal
ideals cover D_x. A directed set in a finite union of lower
sets lies in one of them. Distinct infinite intersections
cannot contain one another by incomparability of the u_I
at c. The remaining principal terms are just the maximal
members of D_x outside these intersections.

Now for any infinite U_I take x=⋁_{P∈U_I} j_H(P). All
members of U_I are positive at x since any nonzero image
in one of them from T_x must receive a nonzero map from
U_I. Every member of D_x receives such a map and is
therefore in U_I. Thus D_x=U_I is directed without a
greatest element. The lower-set quotient proves the stated
irreducibility, and U_I recovers u_I by ambient torsion
closure, hence I by [Claim 192](2026-12-22-033932-hasse-components-of-all-torsion-classes-and-links-of-infinite-semibricks.md).
Conversely each nonprincipal contribution at any x generates
j_H(I) since its right perpendicular is H∩u_I^⊥. The
canonical decomposition of Claim 336 proves exhaustiveness.
The argument for meets follows by duality. Comparison follows
by testing between the families of generators. For the
infinite labels their ambient torsion and torsion-free
closures are u_I and s_I^⊥, respectively.

## The directional test

The following are equivalent.

1. L(H) has an infinite strictly descending chain.
2. V_I is infinite for some I.
3. Some infinite-dimensional module is a filtered colimit
   of individual bricks in H.
4. Some infinite brick is a union along a chain of proper
   monomorphisms of bricks in H.
5. There are |k|^ℵ₀ pairwise Hom-orthogonal countably
   infinite bricks as in 4, all using the same list of
   finite brick types. For every ordered pair, including
   self-pairs, the first pure and ordinary extension
   spaces have dimension |k|^ℵ₀.

For **ascending** chains use U_I and the opposite category
DH. The disjunction of the two cases is precisely that H
has infinitely many brick types. The same statements hold
on every interval with its own image-closed subcategory.

Indeed 1 and 3 are equivalent by [the composite criterion](2026-12-22-161853-descending-chains-nonzero-composites-and-filtered-colimits-of-individual-bricks.md)
since there is no infinite semibrick in H. Condition 1 means
some point is noncocompact, which by canonical decomposition
is equivalent to 2. Conditions 5⇒4⇒3 are immediate.

For 2⇒5 choose a sequence C_i in V_I, growing in dimension
as fast as desired with monomorphisms to the next term.
This is possible by the dual of the preceding estimates.
For each p the ratio hom(C_p,C_q)/dim C_q has positive
lower limit since C_p∉s_I. The common finite left
annihilator of the sequence is precisely s_I. Apply the
[alternating chain construction](2026-12-22-004535-alternating-chains-and-infinite-semibricks-over-arbitrary-fields.md#one-chain-and-two-torsion-pairs)
with t=s_I. Its auxiliary terms interleave a subsequence of
the C_i, so the resulting unions have the required form.
The only chain inputs used there are the negative property,
the indicated lower limits and the common finite annihilator.
In particular the finite left annihilator of each resulting
brick is s_I. Here we do not require the terms of V_I to be
simultaneous throughout I.

More precisely in 3 put r={}^⊥M∩mod A for the colimit M.
One can choose I in 2 **through r**, with infinitely many
members of V_I embedded in M and still negative at r.
Indeed the relative list H∩N(r) is infinite by the proof
of the composite criterion. Apply the ambient partition
into directed lower sets at r on the negative side. This
also shows that the new bricks in 5 can be chosen to
annihilate every finite input annihilated by M.

## Converse for the ambient algebra

Either of the following, required for every image-closed H,
characterizes E-finiteness.

* Every infinite strictly descending chain in L(H) implies
  existence of an infinite-dimensional filtered colimit of
  bricks in H.
* If H has infinitely many brick types then H or DH has an
  infinite brick obtained as such a colimit.

Indeed in E-infinite type take a countably infinite semibrick
S by Claim 9. For H take the zero object and S, or its
additive closure, which is image-closed by the division-ring
and orthogonality conditions. Then L(H) is a power set and
neither side admits an infinite-dimensional filtered colimit
of individual bricks, by the identity lifting test above
or by the fact that a nonzero transition must be invertible.
