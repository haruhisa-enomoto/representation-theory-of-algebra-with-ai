# Ordinary congruences of torsion intervals and their complete closures

Date: 2026-12-22T04:57:41+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Throughout A is E-finite over an arbitrary field and
J=[a,b] is an interval of tors A in finite modules. Use
the notation and results of the [quotient contracting all
covers](2026-12-22-045642-the-lattice-quotient-collapsing-every-cover-in-a-torsion-interval.md). Write h_K for the individual
coordinates of q_J, indexed by K in F(a)△F(b). Use Θ for
an ordinary lattice congruence on J.

## Classification

Define Θᶜ by

    x Θᶜ y  iff  Θ contracts every cover in [x∧y,x∨y].

Then Θᶜ is the least complete congruence containing Θ and
the unique complete congruence contracting the same covers.
Moreover

    Θ = Θᶜ ∩ ⋂ {ker h_K : K∈F(a)△F(b), Θ⊆ker h_K}.              (1)

Conversely any intersection of a complete congruence with
kernels of any subset of these coordinates is an ordinary
congruence with that complete closure. There can be
redundancies. In particular the number of ordinary congruences
contracting a given set of covers and no others is at most

    2^{|F(a)△F(b)|} ≤ 2^{2⌊n/3⌋}.

For the **whole lattice tors A every ordinary congruence is
complete and arrow-determined**. This holds also on every
interval with endpoints in the same Hasse component. On an
interval with endpoints in different components there is
always an incomplete congruence of index two.

The theorem uses the following general results of
[Démonet–Iyama–Reading–Reiten–Thomas](https://arxiv.org/abs/1711.01785v4),
hereafter DIRRT. Their source lines 1388–1397 give complete
semidistributivity and bialgebraicity for tors A. Both pass to
intervals. For algebraicity use the joins with the lower
endpoint of compact approximants, and dually for the opposite
property. The contracted arrows of an ordinary congruence
are closed under forcing. For any such set, the displayed
definition of Θᶜ gives an arrow-determined complete congruence
with precisely those arrows contracted, by lines 1025–1030,
1212–1240 and 1277–1294. Arrow-determined means precisely the
displayed interval test. What needs proof is automatic
determination for complete congruences here, and the control
of **ordinary** congruences inside Θᶜ.

## Complete congruences

If a complete congruence contracts every cover in some
subinterval, its restriction there is complete. The last
part of the [cover quotient calculation](2026-12-22-045642-the-lattice-quotient-collapsing-every-cover-in-a-torsion-interval.md)
makes that restriction universal. Thus every complete
congruence on J is arrow-determined. The characterization
and minimality of Θᶜ follow.

## From a subinterval to the two endpoints of J

Suppose r<t in J, all covers of [r,t] are contracted by Θ,
and r,t are distinct modulo Θ. The quotient of [r,t] by
the restriction of Θ is a nontrivial finite distributive
lattice by the cover quotient calculation. Some coordinate
of q_{[r,t]} is therefore constant on the restricted
congruence classes and separates r,t. Indeed compose the
quotient with a nonconstant two-valued lattice map.

Assume first that this coordinate is at I∈F(t)∖F(r),
so it is the test u⊆x with I=[u,s]. We show that

    b⊆s.                                                       (2)

This is the key point. A coordinate from the interior of
a larger interval cannot survive just because it appears
in the smaller interval.

Choose c∈[r,t] with F(c)=F(r)∩F(t). Put d=c∨u. Then
c⊆s, u⊈c and c<d≤t. For every proper p<u we have

    c Θ (c∨p).                                                (3)

Indeed q_{[r,t]} is the same on these two points. The
labels common to r,t persist. For K∈F(t)∖F(r) the test
u_K⊆x is binary join-prime below s_K, and u_K⊈p by
incomparability at t. The labels in F(r)∖F(t) are already
absent at c and cannot reappear higher in the interval.
This proves (3) since Θ contracts all the covers.

Suppose z∈[c,b] and z⊈s. We claim u⊆z. Set v=z∨u.
Every infinite term u_H in the [canonical join](2026-12-22-035200-ordinary-join-irreducibles-and-canonical-semibricks-including-infinite-labels.md)
of v lies in z. In fact it lies in z or u by refinement.
In the latter case u_H⊆u⊆v⊆s_H implies H=I, since
F(u)={I}. This is excluded by z⊈s. The remaining finitely
many terms in that join are compact. Since u is an increasing
union of proper elements, v=z∨p for some p<u. Join (3)
with z and then meet with d to obtain

    z∧d Θ d.

Both sides belong to [r,t]. By the separating coordinate,
u⊆z∧d. This proves the claim.

If (2) fails, the whole interval [c,b] is therefore covered
by x⊆s or u⊆x. The test u⊆x is a lattice map on this
interval. For joins failing the test on both inputs, apply
local primeness below s. It contracts every cover. Indeed
if x⋖y crosses the test then x⊆s and y=x∨u⊆s. Write u as
an increasing union of proper elements p. Each x∨p still
fails the test, so equals x by the cover. This contradicts
their join y. The test must therefore factor through
q_{[c,b]}.

But q_{[c,b]} has equal values on c,d. Every label in F(c)
persists at d since d∈[r,t] and F(c)=F(r)∩F(t).
For K∈F(b)∖F(c), the condition u_K⊆d=c∨u would give
u_K⊆u by local primeness. Then u∈K, so K=I, impossible
since b⊈s. Thus no coordinate changes while the test does.
This contradiction proves (2).

We now have I∈F(b)∖F(a). Its coordinate on J respects Θ
globally. Otherwise take x≤y in J with x Θ y crossing that
coordinate (meet and join any pair separated by the test).
Applying w↦r∨(w∧t) gives a pair in [r,t] still crossing
it, by primeness below s. This contradicts the choice of
the separating coordinate. The lower-level case is dual,
using finite-module duality, which interchanges the two
endpoints of each maximal interval after reversing the
order. This proves that some kernel in (1) separates r,t.
Applying the argument to meets and joins proves (1).

For the converse all h_K contract covers, so the complete
closure is unchanged. For the full lattice both endpoints
are functorially finite, and F(0)=F(1)=∅. This proves the
remaining assertions.

## A consequence for forcing

On tors A, and on each interval with endpoints in the
same component, all ordinary congruences are given by
the forcing ideals of DIRRT. For **any** subinterval [r,t]
of such a lattice, there is a finite list of its edges
which between them force every edge of [r,t] in the larger
lattice. Indeed the ordinary congruence generated by all
the edges of [r,t] identifies r,t. It is the directed union
of the congruences generated by finite sublists, so some
finite sublist suffices. In the forcing-ideal description
finite joins are unions. Forcing is taken in the larger
lattice, an essential qualification when F(r)≠F(t).
