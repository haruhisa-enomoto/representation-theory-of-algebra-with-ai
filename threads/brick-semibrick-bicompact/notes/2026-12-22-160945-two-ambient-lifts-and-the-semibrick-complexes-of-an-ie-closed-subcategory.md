# Two ambient lifts and the semibrick complexes of an IE-closed subcategory

Date: 2026-12-22T16:09:45+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Take two arbitrary torsion classes a,b in finite modules
over a finite-dimensional algebra A over a field. Let

    H=b∩a^⊥.

These are exactly the IE-closed subcategories by
[Enomoto–Sakai](https://arxiv.org/abs/2208.13937v1).
Use the [lattice L(H) of mutual Hom-perpendicular pairs](2026-12-22-160208-mutual-hom-perpendiculars-in-image-closed-subcategories.md)
inside H. No comparability between a and b is needed.
Write z=(T_z,F_z) for an element. A point is called isolated
for the topology testing membership in both sides of the pair.

## The two lifts

Over any such algebra L(H) is the lattice of solutions

    x=a∨y,                  y=b∩x                               (1)

in tors A, ordered by either coordinate. At z its **upper**
lift x_z and **lower** lift y_z are given by

    x_z=a∨tors T_z,         y_z=b∩{}^⊥F_z.
    T_z=H∩x_z=H∩y_z,       F_z=H∩x_z^⊥=H∩y_z^⊥.                 (2)

The upper lift preserves arbitrary joins in [a,a∨b], the
lower lift preserves arbitrary meets in [a∩b,b]. All the
orders here are inclusion. In an interval [v,w] of L(H)
one replaces a,b by x_v,y_w. The lifts are unchanged.

Indeed define the two lifts by the first line of (2).
Then y_z contains T_z, and it is contained in x_z since
any object in b outside x_z has a nonzero quotient in
b∩x_z^⊥⊆F_z. Also x_z⊆{}^⊥F_z, proving (1). The second
line follows by mutual perpendicularity. Conversely for
a solution put T=H∩x=H∩y, F=H∩x^⊥=H∩y^⊥, the latter
equality by x=a∨y. These are mutual. For M∈H outside x
again take the free quotient. For M∈H outside y^⊥ a
nonzero map from y has image in T. Now y⊆a∨tors T by
taking the free quotient by the a-radical of each member
of y, so x is recovered. This proves the identification.
The join and meet assertions follow by the Galois connection
a∨(−) left adjoint to b∩(−), or by (2). In an interval
the smaller category T_w∩F_v is y_w∩x_v^⊥. The same
solution works since x_v⊆x_z and y_z⊆y_w.

Suppose for the rest of the note that A is **E-finite**.
Both descriptions give homeomorphisms onto their images.
Indeed the solutions form a compact space since the lattice
operations are continuous in tors A by the bounded-length
quotients. Restriction to H is continuous and bijective.

## Two semibrick complexes

Write 𝔐 for the maximal intervals I=[u_I,s_I] in tors A
avoiding all functorially finite points. Put F(c)={I:c∈I}.
Use the ambient lists P(c),N(c) of simple objects of the
small tilted heart in degrees zero and minus one, forgetting
shifts. Use one simultaneous infinite brick G_I for each I
as in [Claim 196](2026-12-22-035200-ordinary-join-irreducibles-and-canonical-semibricks-including-infinite-labels.md).
The ambient maps j,m on finite bricks are tors B,{}^⊥B,
and on G_I they have values u_I,s_I.

On each side take all finite bricks in H. Add G_I according
to the following rule, with the first two tests common.

    a⊆s_I,   u_I⊆b,    and    a∉I for joins,  b∉I for meets.      (3)

Thus the signs are exactly those in the
[simultaneous membership test](2026-12-22-142114-a-compactness-and-brauer-thrall-theorem-for-arbitrary-families-of-ie-closed-subcategories.md). Within the
resulting lists take all semibricks, with **ordinary** Hom
in Mod A. On the join side map each label E to the point
with upper lift a∨j(E). On the meet side use lower lift
b∩m(E). These are all the ordinary irreducibles on the
respective sides, without repetition. The finite ones are
the completely irreducible labels. Joining or meeting the
images of the members of a semibrick gives bijections
onto L(H) with inverses

    Σ₊(z)=(P(x_z)∩H) ∪ {G_I : I∈F(x_z)∖F(a)},
    Σ₋(z)=(N(y_z)∩H) ∪ {G_I : I∈F(y_z)∖F(b)}.                   (4)

These are canonical representations among irredundant ones
and refine every finite representation. The order v≤w is
equivalent to the vanishing of all finite-rank maps from
Σ₊(v) to Σ₋(w).

To prove this, note first that a∨j(E) is an upper lift since
j(E)⊆b, and dually for meets. The ambient canonical join
of x=x_z refines x=a∨y_z. Thus every term outside a is
under y_z⊆b. For a finite term P outside a this also
forces P∈a^⊥ since any nonzero map from x to P is epic.
For an infinite term G_I this gives exactly the required
test (3), since x∈I. Dropping terms already under a and
adjoining a therefore gives (4). As the upper lift preserves
joins, ambient refinement proves relative refinement, and
deletion of any displayed term contradicts ambient refinement
and incomparability. Finite join breadth follows from the
ambient bound on the upper lifts. In particular an irredundant
join has at most rank A terms.

Conversely given a semibrick of the prescribed join labels
take x=a∨⋁ j(E). For each finite member P all generators
except P have zero Hom to P. Thus P∈P(x) by the generator
test in [Claim 313](2026-12-22-134159-the-two-canonical-semibrick-complexes-of-a-torsion-interval.md). For an infinite member
G_I all generators lie in s_I by orthogonality and (3),
so x∈I. Refinement by the ambient canonical join at x
leaves no room for any other terms outside a. This proves
the bijection. A singleton is irreducible by refinement,
and every irreducible must have a singleton representation.
For completeness a∨u_I on this list is also the increasing
join of upper lifts a∨p with p finitely generated inside
u_I. All are strictly smaller, by binary primeness of the
test u_I⊆c below s_I in [Claim 208](2026-12-22-045642-the-lattice-quotient-collapsing-every-cover-in-a-torsion-interval.md).
Thus precisely the finite labels are completely irreducible.
Duality gives the other side. For the order comparison
j(E)⊆x_w is equivalent to j(E)⊆y_w since j(E)⊆b,
so one can test against the ambient meet factors of y_w
in (4) using the finite-rank criterion of Claim 196.

## Directional Brauer–Thrall test

In particular L(H) has an infinite strictly **descending**
chain exactly when some G_I occurs on the meet list (3),
equivalently when the closure of H under filtered colimits
has an infinite brick. For **ascending** chains use the
join list and the opposite category DH. One has the full
conclusions including the embeddings of free algebra modules
from [Claim 324](2026-12-22-142114-a-compactness-and-brauer-thrall-theorem-for-arbitrary-families-of-ie-closed-subcategories.md), on the indicated side.

Indeed a point is compact iff it has no infinite join term,
by the increasing approximation above, refinement and
compactness of the finite generators. Dually for cocompactness.
Every element is compact iff there is no infinite increasing
chain, by taking successive finite partial joins as long as
a prescribed join has not been attained. Apply (3) and
Claim 324. This works in **every** interval using its own
category.

## Simultaneous membership and isolated points

For I satisfying the first two tests in (3), x_z∈I iff
y_z∈I by (1). Define

    E(z)={I satisfying (3) on at least one side : x_z∈I}.

This is the union of the two lists of infinite terms at z,
with the G's identified with their indices. A point z is
isolated iff E(z) is empty. Indeed compactness gives a
clopen upper set by finite generation, and dually for the
lower set. Isolation implies both properties by convergence
of directed approximations from either side.

Every [v,w] contains z with E(z)=E(v)∩E(w). Choose c in
[x_v,x_w] with F(c)=F(x_v)∩F(x_w) by Claim 208 and
put x_z=a∨(b∩c). For each I with a⊆s_I and u_I⊆b one has

    c∈I    ⇔    x_z∈I.

Only the reverse direction needs checking. We have u_I⊆c
and b∩c⊆s_I. By the dual local primeness from Claim 208,
either c⊆s_I or b⊆s_I. In the latter case c⊆a∨b⊆s_I
as well. This proves the assertion. Consequently isolated
points are dense. A basic neighborhood from a length
quotient is an interval with compact bottom and cocompact
top, so no I can be common to both E lists there.

The maximal intervals missing isolated points are thus the
maximal members under inclusion among

    {z : x_z∈I},                I as in (3) on either side.

They have endpoints with upper lift a∨u_I at the bottom
and lower lift b∩s_I at the top. Also E is constant on
every Hasse component. Indeed if I∈E(v)∖E(w), v≤w,
then x_v∈I and y_w⊈s_I, with u_I⊆y_w. Thus the smaller
category in this interval has infinitely many brick types
by (3) for its meet side. The opposite change uses the join
side. In particular neither change can occur at a cover.
