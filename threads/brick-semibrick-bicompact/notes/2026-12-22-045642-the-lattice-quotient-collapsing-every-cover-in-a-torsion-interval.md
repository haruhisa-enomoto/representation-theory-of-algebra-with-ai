# The lattice quotient collapsing every cover in a torsion interval

Date: 2026-12-22T04:56:42+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional and E-finite over any field.
Let J=[a,b] be **any interval** of tors A in finite modules.
By a lattice homomorphism we mean preservation of binary
joins and meets. Completeness will be specified separately.

We use the [Hasse components](2026-12-22-033932-hasse-components-of-all-torsion-classes-and-links-of-infinite-semibricks.md) and
[canonical semibricks](2026-12-22-035200-ordinary-join-irreducibles-and-canonical-semibricks-including-infinite-labels.md). Denote by 𝔐 the
maximal intervals I=[u_I,s_I] avoiding functorially finite
classes and put F(x)={I∈𝔐 : x∈I}. Each such I has a chosen
simultaneous infinite brick G_I. The F(x) are finite faces
of the semibrick complex on these infinite bricks. In
particular the intervals through x have incomparable lower
endpoints and incomparable upper endpoints.

## The quotient

Form the following finite poset P(J).

* The lower level has the labels H∈F(a)∖F(b).
* The upper level has the labels I∈F(b)∖F(a).
* Put H<I precisely when H and I do not intersect.

In module terms this relation means there exists a
nonzero finite-rank map G_I→G_H. Indeed
u_H⊆a⊆b⊆s_I, so disjointness is exactly u_I⊈s_H.
Use the finite-rank criterion of Claim 196. The two levels separately are semibricks.
There are at most 2⌊n/3⌋ points in all, by Claim 192,
where n counts ordinary simple types.

The surjection

    q_J : J → Lower(P(J))
    q_J(x) = {H on the lower level : x⊈s_H}
             ∪ {I on the upper level : u_I⊆x}                    (1)

is the quotient by the **least ordinary lattice congruence
contracting every cover in J**. Thus every map to any lattice
which is constant on the two ends of every cover factors
uniquely through (1). For complete congruences contraction of all covers gives
only the one-point quotient here.

### A point in an interval with exactly the common labels

For r≤t write E=F(r)∩F(t). There exists c∈[r,t] with
F(c)=E. Indeed in the common wide interval J_E=⋂_{I∈E} I
use the identification with tors W_E of Claim 192. Its
functorially finite points correspond to F(x)=E. An
interval containing none would be inside a maximal such
interval by [Claim 179](2026-12-22-025235-interpolation-of-torsion-classes-by-functorially-finite-ones.md). The link formula
of Claim 192 would give a further ambient label common to
both endpoints.

Also, if F(x)=F(y)=E and x≤y, they are connected by a
finite saturated chain in [x,y]. If x,y are incomparable
with these faces, x∨y and x∧y again have face E, by
functorial finiteness on both sides in W_E and the
compact and cocompact criteria there.

### Each coordinate preserves binary joins and meets

We use a local primeness property. For any I the test

    u_I⊆x       on [0,s_I]

preserves binary joins and arbitrary nonempty meets. In fact
in the positive label poset of s_I the labels belonging to
u_I form a directed lower set generating u_I. This is
[Claim 196, proof of (1)](2026-12-22-035200-ordinary-join-irreducibles-and-canonical-semibricks-including-infinite-labels.md#proof-by-directed-sets-of-relative-simples).
The positive labels contained in a join are the union of
the corresponding lower sets by [Claim 195](2026-12-22-035109-directed-sets-of-relative-simples-and-ordinary-join-irreducibility.md).
If that union for two classes covers the directed set,
one already covers it. Dually the test x⊈s_H on [u_H,1]
preserves binary meets and arbitrary nonempty joins. This
proves the coordinate assertion. The relations H<I make
q_J(x) a lower set since u_I⊈s_H.

### The fibers

For a lower set D write R for the labels of the lower
level outside D and T for those of the upper level inside D.
Define

    l = a ∨ ⋁_{I∈T} u_I,        h = b ∧ ⋀_{H∈R} s_H,
    E = (F(a)∩F(b)) ∪ R ∪ T.

Then l≤h by the lower-set property and

    F(l)∩F(h)=E.                                                  (2)

One inclusion is immediate since [l,h] stays in every
interval in E. For the other let K contain l and h.
The ordinary canonical join at l includes u_K, and
refines the finite displayed join for l. Hence u_K⊆a
or u_K⊆u_I for I∈T. In the latter case K=I by
incomparability at l. In the former case K contains a.
Dually either K∈R or K contains b. This proves (2).

Take c between l,h with F(c)=E, as above. Then q_J(c)=D,
showing surjectivity. More generally for x in this fiber

    l≤x≤h,       F(l)∩F(x)=E=F(x)∩F(h).                         (3)

Use the same refinement test at l. A label K in F(l)∩F(x)
outside T has to contain a, so it is either common to a,b
or on the lower level and still present at x. The other
equality is dual. Consequently x lies between two points
of the fiber having exactly face E. These points are
connected by a finite saturated chain. All points of
face E in the fiber are connected to one another inside
the fiber by finite paths, using their joins. Thus any
congruence contracting all covers identifies the entire
fiber by order convexity.

Conversely covers do not change F by Claim 192. Hence
they are contracted by q_J. This proves the quotient
assertion. In particular the quotient is a singleton
exactly when the endpoints have the same face, equivalently
when the interval admits a finite saturated chain from
bottom to top.

### Coordinates that cannot be complete

For an upper coordinate I take an increasing sequence of
proper classes p_i with join u_I, for instance the torsion
classes of a cofinal chain of positive labels in the
directed set used above. They are proper since u_I is
not completely join-irreducible and the sequence may be
chosen strictly increasing. Then a∨p_i fails the test
for every i by local primeness, while its join passes.
The lower coordinates fail to preserve arbitrary meets
by duality. In particular none is continuous in the
topology of finite membership tests, where these monotone
sequences converge to their limit.

Every nonconstant binary lattice map from Lower(P(J))
to the two-element chain is evaluation at a point of
P(J). Indeed the least lower set sent to 1 is nonzero
join-prime and hence principal. Every nontrivial quotient
of this finite distributive lattice admits a nonconstant
map to the two-element chain. If a **complete** congruence
contracted all covers and were nontrivial as a quotient,
its quotient map followed by such a two-valued map would
be complete, since the intermediate quotient is finite.
This contradicts the preceding failures.
