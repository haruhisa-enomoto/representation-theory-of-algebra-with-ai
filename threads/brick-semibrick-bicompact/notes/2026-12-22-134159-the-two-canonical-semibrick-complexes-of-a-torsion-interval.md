# The two canonical semibrick complexes of a torsion interval

Date: 2026-12-22T13:41:59+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be E-finite over any field and take an **arbitrary**
interval J=[a,b] in tors A. Put H=b∩a^⊥ in finite modules.
For each maximal interval I=[u_I,s_I] avoiding functorially
finite classes use one simultaneous infinite brick G_I as
in [Claim 196](2026-12-22-035200-ordinary-join-irreducibles-and-canonical-semibricks-including-infinite-labels.md).
Write F(x) for the set of these intervals through x and
F₀=F(a)∩F(b). The same claim uses

    j(E)=tors{finite quotients of E},     m(E)={}^⊥E∩mod A,

so j(G_I)=u_I and m(G_I)=s_I.

## The relative labels

On both sides take all finite brick types in H. For the
infinite labels take respectively

    Ω₊ : G_I with I meeting J and a∉I,
    Ω₋ : G_I with I meeting J and b∉I,

including the common set of finite brick types in each notation.
Use all semibricks in each list, with the same ordinary Hom
as in the ambient module category.

* E↦a∨j(E) identifies Ω₊ with the ordinary join-irreducibles
  of J. The join of the images of a semibrick gives a
  bijection from semibricks in Ω₊ to J, with the empty join
  equal to a.
* E↦b∩m(E) identifies Ω₋ with the ordinary meet-irreducibles.
  Meet gives the analogous bijection, using b for the empty
  meet.

Both complexes are flag. Their representations are canonical
for refinement among irredundant representations, and refine
every finite representation. The completely irreducible
labels on each side are the finite bricks. If P(x),N(x)
are the degree-zero and shifted simple lists of the small
tilted heart at x, forgetting shifts, the labels for x are

    (P(x)∩H) ∪ {G_I : I∈F(x)∖F(a)}         for joins,
    (N(x)∩H) ∪ {G_I : I∈F(x)∖F(b)}         for meets.             (1)

Thus the two lists of possible vertices agree exactly when
the endpoints are in the same Hasse component. The difference
of the lists gives precisely the two levels in the
[quotient contracting every cover](2026-12-22-045642-the-lattice-quotient-collapsing-every-cover-in-a-torsion-interval.md).
The order between x,y in J means absence of all nonzero
finite-rank maps from the join list of x to the meet list
of y.

## Proof

Use the ambient join at x. A positive simple P with a nonzero
map from a is in a since every such map is epic. In the other
case it belongs to H. An infinite term u_I at x is contained
in a exactly if a∈I, since x⊆s_I. This gives (1) as a
representation. For every finite representation of x by
points of J the ambient refinement gives the corresponding
relative refinement. In particular the terms in (1) are
necessary and incomparable, since deleting one would give
an ambient representation using a and the other j(E),
contradicting the ambient incomparability and refinement.
Every irredundant representation here is finite, by join
breadth in Claim 196.

Conversely take a semibrick of the indicated labels with
relative join x. For a finite member P, a and all j(E)
of the other members have zero Hom to P. The usual positive
simple test applied to these generators and P gives P∈P(x):
every nonzero map to P is epic with kernel in x, by filtering
by the generators and quotients of copies of P. For an
infinite member G_I the other j(E) are contained in s_I by
orthogonality, a⊆s_I since I meets J and u_I⊆s_I as well.
Thus x∈I and a∉I. There are no further relative terms by
ambient refinement of the representation using a and the
chosen j(E). Indeed each additional term would be contained
in a or in one of these j(E), which we have just seen are
ambient terms. This proves bijectivity.

The singleton labels give join-irreducibles. For a finite
binary expression of such a singleton the relative refinement
forces it under one term. No other irreducibles occur by
the finite decomposition. The assertions for meets follow
by duality. The order test follows by comparing a∨j(E)
with b∩m(D), using that j(E)⊆m(D) is equivalent to the
finite-rank condition by Claim 196. Equality of vertex lists
is F(a)=F(b), exactly the Hasse component test of
[Claim 192](2026-12-22-033932-hasse-components-of-all-torsion-classes-and-links-of-infinite-semibricks.md).

## Compact and isolated points

Compactness and cocompactness are now relative to J. One has

    x compact        ⇔    F(x)⊆F(a),
    x cocompact      ⇔    F(x)⊆F(b),
    x isolated       ⇔    F(x)=F₀.                              (2)

The canonical join refines all representations exactly at
the compact points, and dually for meets. Thus compact points
are exactly a∨tors T for semibricks T of finite bricks of H,
without any infinite label. Here and below a semibrick in
finite modules is necessarily finite by E-finiteness.

Indeed finite-brick terms are compact by the finite generation
test on directed unions. Each remaining term a∨u_I is an
increasing join of strictly smaller points a∨p with p<u_I.
Use the exhaustion of u_I by proper finitely generated
classes and binary join-primeness of the test u_I⊆x below
s_I as in [Claim 208](2026-12-22-045642-the-lattice-quotient-collapsing-every-cover-in-a-torsion-interval.md#each-coordinate-preserves-binary-joins-and-meets).
Thus these irreducibles are not completely irreducible. This
replacement for a term in (1) gives a representation not
refined by that canonical one. A compact x, however, has a
finite subjoin in any representation, proving all the stated
compactness assertions and their duals. A compact point has
clopen principal filter by its finite generators over a, and
dually for cocompact points. Isolation conversely implies both
properties by convergence of directed approximations from
either side. Now F₀⊆F(x) proves the last equivalence.

The isolated points are dense. In fact at any x choose a
clopen neighborhood interval [r,t]⊆J with r compact in J,
t cocompact in J. These form a basis by taking finitely many
membership tests, adjoining the positive ones to a and using
the free quotients of negative ones to cut down b. There is
some y between with F(y)=F(r)∩F(t), by
[the common-label argument](2026-12-22-045642-the-lattice-quotient-collapsing-every-cover-in-a-torsion-interval.md#a-point-in-an-interval-with-exactly-the-common-labels).
By (2) that intersection is F₀. Moreover any two isolated
points can be joined by a finite Hasse path of isolated
points in J: their join has the same F₀, and each is joined
to it by a saturated chain, by Claim 192.
