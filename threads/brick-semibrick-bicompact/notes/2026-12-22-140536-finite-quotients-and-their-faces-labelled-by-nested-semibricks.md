# Finite quotients and their faces labelled by nested semibricks

Date: 2026-12-22T14:05:36+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be E-finite over any field. Let q:tors A→Q be any
surjective lattice map to a finite lattice. Let D be the
brick labels retained by q, i.e. those whose covers are not
contracted. Take any J=[a,b] in tors A, and H=b∩a^⊥. The
case J=the whole lattice gives H=mod A. Put J′=q(J).

## The finite model

Use the term face for a nonempty interval [u,v] of Q in
which u is a meet of lower covers of v, allowing the empty
meet v in the principal ideal. This is equivalent here to
the dual condition, so these are the binuclear intervals.
See [Hanson, source lines 220–242 and 259–269](https://arxiv.org/abs/2305.06031v2).
Our face order is **containment**, different from comparing
both endpoints in the same direction.

* D is a finite lower set for forcing, with B smaller than C
  when contracting B entails contracting C. All finite lower
  sets arise, and q is determined up to isomorphism by D.
  Order in Q is exactly inclusion on the membership lists in D.
* J′=[q(a),q(b)]. Its points correspond bijectively to
  semibricks T in D∩H by T↦q(a∨tors T). The lower covers of
  this point **in J′** have labels T, once each. The dual
  statements hold for upper covers.
* The faces contained in J′ correspond to

      S ⊆ T,       T a semibrick in D∩H.                          (1)

  At the point given by T take the meet of the lower covers
  labelled in S. The face with that bottom and the given top
  has exactly those lower covers at its top and exactly those
  upper labels at its bottom. In particular its rank, meaning
  the number of lower covers there, is |S|. The number of
  rank p faces in J′ is

      Σ_{T a semibrick in D∩H} binom(|T|,p).                      (2)

  Requiring the face labels S to contain a specified semibrick
  R gives Σ_{T⊇R} binom(|T∖R|,p−|R|).
* For a real additive weight θ let l_θ,u_θ be the torsion
  classes defined by strict positivity and nonnegativity,
  respectively, on all nonzero quotients. As θ varies, the
  intervals [q(l_θ),q(u_θ)] are exactly the faces. The set S
  for such a face consists of all θ-stable bricks in D. More
  generally, any wide interval projects to a face, using its
  retained simple labels.

The last assertion concerns faces in all of Q. In (1), T
depends on J′ while S is intrinsic to the face. We will see
that rank is dimension for an actual polytope.

## Finite quotients and labels

Use [automatic continuity](2026-12-22-045906-automatic-continuity-of-torsion-lattice-quotients-over-every-field.md)
and the [forcing and lifting theorem](2026-12-22-050922-pair-filtrations-and-forcing-in-every-torsion-interval.md).
The map q is complete. Covers map to covers or equalities.
Every cover of a finite image lifts, and the label from a
lift is unambiguous. This makes D finite. It is a lower
set, so in particular if C∈D is filtered by a semibrick,
all the factors used belong to D. Conversely the classification
of complete congruences in Claim 209 gives the congruence
contracting exactly the complement of any finite lower set.

Membership of B∈D descends as an increasing test. Indeed
j=tors B has a greatest proper subclass j_* and its last
edge has label B. If q(j)≤q(x) but B∉x, then j∩x⊆j_* has
the same image as j, impossible. The dual test B∈x^⊥ is
decreasing.

For clarity the converse direction needs no prior finiteness
of the quotient. If q(x)≰q(y), then [x∩y,x] contains a
retained edge by determination by contracted covers. Its
label B lies in x and is absent from x∩y, hence absent from
y. Thus the tests detect order. This proves finiteness for
the converse construction too.

Restriction to J gives a complete quotient to J′, which is
the indicated interval by meeting and joining lifts with the
endpoints. The labels in J are exactly the bricks of H, by
the interval forcing theorem, so exactly D∩H remain. On J
the same membership tests for D∩H detect order in J′. Indeed
the restriction is detected by covers too, and the previous
argument uses only edges between x∩y and x in J.

## Counting points by their lower labels

For v∈J′ use its least lift x in J. It is compact in J,
since its principal filter is the inverse image of the
principal filter of v and q preserves directed joins. By
[the relative canonical representations](2026-12-22-134159-the-two-canonical-semibrick-complexes-of-a-torsion-interval.md)
it is a∨tors T with T=P(x)∩H, the positive simple list
in the tilted heart restricted to H. Its lower covers in
J are x∩{}^⊥B for B∈T. They all project to lower covers,
by minimality of x. In particular T⊆D. Their images are
distinct since only one misses B by orthogonality. All
lower covers of v occur this way by simultaneous lifting at
a least upper lift (the dual of (1) in the lifting theorem).

Conversely for any semibrick T in D∩H the class a∨tors T is
the least lift of its image, since all its generators are
required by the tests and the lower bound. Its relative
positive list is T. This proves the point assertion.

## The image of a wide interval

Let [c,d] be wide with category V=d∩c^⊥ and simple list U.
Use the isomorphism with tors V by restriction, preserving
brick labels, of [Asai–Pfeifer](https://arxiv.org/abs/1905.01148v2),
source lines 745–759. Set S=U∩D. Every retained label
inside belongs to Filt S by forcing. Thus on tors V the
image depends only on restriction to the Serre subcategory
Y=Filt S, by the test description above. Restriction onto
tors Y is a lattice map. For instance the Y-part of a
filtration by quotients used to compute a join is computed
inside Y, since every factor of an object of Y is in Y.
Surjectivity follows since any torsion class in Y is
torsion in V.

All simple labels of Y survive in this last quotient since
their membership and dual tests descend. In tors Y each
proper element omits some simple B and is contained in
{}^⊥B. These are distinct coatoms since adjoining B to
{}^⊥B gives every simple, and they meet to zero. They
project to distinct coatoms by the simple tests, exhaust
the coatoms, and their meet projects to the bottom. The
dual argument gives exactly S at the bottom too. Edge
labels agree by lifting or the last edges with simple tests.
This proves the claim about wide intervals. It applies to
[l_θ,u_θ], whose category is the category of semistables
with simples the stable objects, by the subobject test.
We take semistability to mean zero total weight and all
subobjects of nonpositive weight.

## Every selection is attained

First work in all of Q. For the top v of a proposed face
write t for its least lift in tors A, so t=tors T for
its lower labels T. Given S⊆T the interval

    [t∩{}^⊥S,t]

is wide with category Filt S. Indeed every nonzero map from
an object of t to a member of S is epic with kernel in t.
This is the positive simple test, also obtained by filtering
by quotients of the generators. Iterating on objects right
orthogonal to the lower endpoint yields precisely Filt S.
By the preceding part, or by taking meets, the image has
exactly the prescribed lower covers at v.

It is even a numerical interval. The compact t is
functorially finite, its small HRS heart is length and its
degree-zero simples are T. Use
[the Serre correspondence](2026-12-22-013133-serre-subcategories-at-a-tilt-and-wide-intervals-through-a-torsion-class.md)
or assign additive size zero to S in this heart and one to
every other simple. Via the alternating K₀ class this gives
a weight nonnegative on t and strictly negative on nonzero
t^⊥, since extensions of S are concentrated in degree zero.
It vanishes on a member of t exactly for objects of Filt S.
The weak quotient test therefore gives t, and the strict
one gives t∩{}^⊥S using the positive simple test. This proves
the realization. Reversing the argument proves the dual
criterion for faces.

A meet of lower covers taken within J′ is the same meet in
the principal ideal in Q. Conversely a face contained in J′
uses only lower covers there. Thus the result restricts to
every J′, yielding (1) and (2).
