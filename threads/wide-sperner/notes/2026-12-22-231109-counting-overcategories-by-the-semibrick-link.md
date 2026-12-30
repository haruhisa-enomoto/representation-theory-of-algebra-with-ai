# Counting overcategories by the semibrick link

Date: 2026-12-22T23:11:09+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check

Let A be a representation-finite finite-dimensional algebra over a field.
Use finite right modules, up to isomorphism. Write S_U for the simple
list of a wide subcategory U, u for its rank and similarly for V, X, Y.
Put

    L_V(U) = #{semibricks in V containing S_U}
           = #{Y ⊆ V with U Serre in Y}.

This includes S_U itself. A wide is Serre in a larger one if and only
if its simple list is a subset of the larger simple list. All intervals
in this note are for ordinary inclusion of wide subcategories.

## An incidence formula

On a cover U < X put a(X,U)=2 if U is Serre in X, and 1 otherwise.
For any U ⊆ V of rank difference d,

    d! L_V(U) = sum over saturated chains from U to V
                     of the product of a on the chain.              (1)

For each j between 0 and d we have

    sum_(U ⊆ X ⊆ V, x=u+j) L_V(X)
          = sum_(S_U ⊆ S_Y, Y ⊆ V) binom(v−y,j).                  (2)

In particular let s be the number of simple types of V occurring in
objects of U, and let b be the number of bricks in V Hom-orthogonal
in both directions to S_U. If d>0,

    #{coatoms of [U,V]} = s−u + b.                                 (3)

There are at least this many atoms of [U,V]. Moreover if S_U is a
maximal semibrick in V, the interval is Boolean of rank d.

### Counting nested faces

Use the following inputs from brick-semibrick-bicompact, all
proved/agent.

* [Claim 318](../../brick-semibrick-bicompact/notes/2026-12-22-140536-finite-quotients-and-their-faces-labelled-by-nested-semibricks.md)
  identifies the faces inside any torsion interval [a,b]. In the
  identity quotient the labels come from b ∩ a^⊥. Faces correspond
  to pairs S ⊆ T of semibricks there. A face with label S is itself
  a wide interval with category Filt S.
* [Claim 319](../../brick-semibrick-bicompact/notes/2026-12-22-140719-one-indecomposable-lattice-polytope-per-brick-for-all-finite-torsion-quotients.md)
  identifies nonempty faces of a polytope in precisely that order,
  with dimensions |S|. For the identity quotient here this is the
  polytope with the complete simplicial g-fan as normal fan. See also
  [the fan inputs](2026-12-22-225335-top-and-socle-supports-as-local-h-vectors.md#inputs).
  In particular it is simple. Every V occurs, by taking S=T=S_V.

Fix a face labelled by S_V. The number of its subfaces labelled by
S_U is L_V(U), by taking all possible T. Nested faces have nested
categories, since [a',b'] ⊆ [a,b] gives b' ∩ (a')^⊥ ⊆ b ∩ a^⊥.
Each u-face of this simple v-polytope lies in exactly binom(d,j) of
its (u+j)-faces. Counting the flags with smallest label S_U gives

    sum_(U ⊆ X ⊆ V, x=u+j) L_V(X) L_X(U) = binom(d,j) L_V(U).       (4)

On covers L equals a. Indeed the only possible enlargement of S_U
is S_V, and that occurs exactly in the Serre case. Iteration proves
(1). When L_V(U)=1, there is just one face with label S_U. Also
L_V(X)=1 for every X between U and V, since a brick orthogonal
to S_X is orthogonal to S_U by extension closure. Every pair of
comparable labels in this interval has nested representatives,
by the subface formula. Thus the interval identifies with the
faces above that one u-face in the v-face, a Boolean lattice.

### Passing to distinct inclusions

In matrices with row V and column U, use zero outside inclusions and
write

    Z_t(V,U)=t^(v−u),    B_t(V,U)=t^(v−u) [S_U ⊆ S_V],
    E_t(V,U)=t^(v−u) L_V(U).

Equation (4) says E_s E_t=E_(s+t). Also B_s B_t=B_(s+t) by the
Boolean choices of an intermediate simple list. By definition
E_t=Z_t B_t, so

    E_1 Z_z = E_(1+z) B_(−z) = Z_(1+z) B_1.

Taking the coefficient of z^j proves (2). In the ambient case
V=mod A of rank n this also computes the h-polynomial of the
subfan of weights making all of U semistable. Indeed the faces
there of dimension n−x correspond to the occurrences counted by
L_V(X) with X ⊇ U, by the exposed-face formula in Claim 319. Its
h-polynomial with dimension parameter n−u is therefore

    sum_(U ⊆ X ⊆ V) L_V(X) t^(n−x) (1−t)^(x−u)
           = sum_(S_U ⊆ S_Y, Y ⊆ V) t^(y−u),

using z=(1−t)/t. This is the ordinary face enumerator by size of
the link of S_U in the semibrick complex, including the empty face.

For j=d−1 the right side of (2) is d+b. On the left every coatom
counts once, plus once more for each Serre coatom. Exactly v−s
Serre coatoms contain U, proving (3). By
[brick-semibrick-bicompact Claim 299](../../brick-semibrick-bicompact/notes/2026-12-22-123830-finite-lattices-of-wide-subcategories-under-a-section-bound.md#covers)
there are b atoms adjoining one orthogonal brick. If s>u the
remaining atoms are the vertices of a polytope of dimension s−u−1,
hence number at least s−u. For s=u no refinement is needed.

## The older Möbius questions

[Brick-semibrick-bicompact Claim 300](../../brick-semibrick-bicompact/notes/2026-12-22-123937-a-recursive-atom-ordering-for-wide-subcategories-and-sincere-semibricks.md)
(proved/agent) gives μ(U,V)=(−1)^d times the number of semibricks
counted by L_V(U) that are sincere in V. It applies here since
representation-finite implies brick-finite. This settles W3 of
wide-sperner Claim 22. For U=0 and V=mod A, each P1 fiber of
Claim 5 has exactly one sincere member, obtained by adjoining **all**
ambient simples outside the support of the core. This also settles
the Möbius/core identity W1.

## Canonical implications

Update Claim 22 and record (1)–(3). For two sources, the common
coatom count is given by (3) at their wide join, or zero if the
join is top. A uniform estimate for unions over arbitrary families
is still missing.
