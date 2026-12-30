# A periodic surface algebra defeats the arbitrary-torus weight lemma

Date: 2026-09-08T21:49:43+09:00
Agent: /root/phantom_presilting; graded-resolution and source audit by /root
Status: proved/agent, using the exact graded enhancement of the cited periodic bimodule resolution

## Exact scope

Let k be an algebraically closed field, including k = an algebraic closure
of F_2(t). There is a finite-dimensional basic k-algebra A with three
simples such that its minimal S-relative A-infinity Ext algebra
E = Ext_A^*(S,S), S = A/rad A, has all the following properties:

1. It is nonnegative and locally finite, E^0 = S, and its completed
   bar dual is quasi-isomorphic to the ordinary finite-dimensional A
   (up to the conventional opposite).
2. A strict rational action of the torus G_m preserves every higher
   multiplication.
3. There is a torus-invariant degree-four central periodicity class eta.
   Its multiplication gives E^n ≅ E^(n+4) for n ≥ 1; eta is invertible
   in Tate Ext.
4. The TOTAL torus weight support of E is {-1,0,1}. The dimensions in
   degrees 0,1,2,3 are 3,6,6,3 and repeat with period four.
5. The action on the arrow space, equivalently on E^1 with opposite
   weights, is not a vertex-difference grading. Nonidentity generic
   torus elements act by noninner algebra automorphisms.

Thus these hypotheses, including genuine graded dimension periodicity
and finite ordinary dual, do not force inner arrow weights. This is NOT
a counterexample to Periodicity: A itself is bimodule periodic. It is also
NOT a counterexample to the stronger proposed lemma retaining
tau = Ad(eta). In this example Ad(eta) = id, whereas the displayed torus
acts nontrivially on E^1. The syzygy-conjugation condition is indispensable.

## Presentation and grading

Use right modules and traversal-order path products. The quiver has arrows

```text
a,a' : 1 -> 2
b,b' : 2 -> 3
c,c' : 3 -> 1.
```

Let bar exchange the two parallel arrows, and put

```text
f = (a b c)(a' b' c'),
g = bar o f = (a b' c a' b c').
```

This is a triangulation quiver. Set the single g-orbit multiplicity m = 1
and parameter c_orbit = 1. For an arrow alpha let

```text
L_alpha = alpha g(alpha) ... g^4(alpha),
B_alpha = alpha g(alpha) ... g^5(alpha).
```

Define A as the weighted triangulation algebra with relations, for every
arrow alpha,

```text
alpha f(alpha) = L_(bar alpha),
alpha f(alpha) g(f(alpha)) = 0.
```

This is exactly the original 2017 definition; no use of extra relations
from the later general/virtual-arrow version is required. The g-orbit
length is six, so the source hypothesis m_alpha n_alpha ≥ 3 holds.
The quiver has three vertices and hence is not a tetrahedral quiver
(the latter has six). The source's Section 7 therefore applies.
Its dimension formula gives dim A = 6^2 = 36 and dim e_i A = 12.

Give the arrows integer weights

```text
w(a)=1, w(b)=-1, w(c)=0,
w(a')=w(b')=w(c')=0.
```

Both f-triangles have total weight zero, and the single g-cycle also has
total weight zero. The last arrow missing from L_(bar alpha) is
g^(-1)(bar alpha)=f^2(alpha). Consequently

```text
w(L_(bar alpha)) = -w(f^2(alpha))
                = w(alpha)+w(f(alpha)).
```

Every defining relation is homogeneous. Hence lambda(alpha) =
lambda^(w(alpha)) alpha defines a rational G_m-action by automorphisms.
All socle paths B_alpha have weight zero.

The parallel arrows a,a' have different weights. A vertex-difference
grading assigns equal weights to parallel arrows, so this grading is not
one. Equivalently, for a torus element lambda ≠ 1, its action on the
two-dimensional arrow space 1 -> 2 has eigenvalues lambda and 1. An
inner automorphism fixing primitive vertices acts there by one scalar:
its image modulo the radical is a diagonal unit and its radical part
acts trivially on rad A/(rad A)^2. Thus the displayed automorphism is
not inner. In the current field take lambda = t, of infinite order.

## The actual bimodule period is homogeneous of weight zero

This is an enhancement of the cited ungraded proof, checked against its
explicit maps. Use internal grading independent of cohomological degree.

The source's first four projective bimodules P_0,P_1,P_2,P_3 have generators
indexed by vertices, arrows, relations mu_alpha, and vertices, respectively.
Assign the generator degrees

```text
P_0 at vertex i:       0,
P_1 at arrow alpha:    w(alpha),
P_2 at mu_alpha:       w(alpha)+w(f(alpha)),
P_3 at vertex i:       0.
```

The multiplication P_0 -> A and the universal arrow map P_1 -> P_0
are homogeneous of degree zero. So is P_2 -> P_1: it is the universal
path derivative of the homogeneous relation mu_alpha. The map
P_3 -> P_2 sends the generator at i to a sum with terms

```text
[mu_alpha] f^2(alpha),
[mu_(bar alpha)] f^2(bar alpha),
-alpha [mu_(f(alpha))],
-bar alpha [mu_(f(bar alpha))].
```

Each term has total degree zero because its f-triangle has weight zero.
Thus the first four terms are a homogeneous projective bimodule
resolution with every differential of internal degree zero.

The source's symmetrizing functional is supported on the socle paths
B_alpha. It has internal degree zero. Choose a homogeneous path basis
B of A, as in the source. Its dual basis for the symmetric pairing
is homogeneous and satisfies w(b*) = -w(b): the degree-zero pairing
only pairs A_w with A_(-w).

The source's isomorphism

```text
theta : A -> ker(P_3 -> P_2) = Omega^4_(A^e) A
```

is given on a primitive vertex by the relevant Casimir sum
theta(e_i) = sum_(b in B_i) b tensor b*. Every summand has internal
degree zero, since the P_3 generators have degree zero. Therefore
theta is a homogeneous isomorphism of degree zero. The cited proof
establishes its bimodule linearity, injectivity and exact image; the
grading check introduces no new exactness assumption.

Splice with theta to obtain a four-periodic homogeneous bimodule
resolution with zero grading shift. It defines a degree-four,
internal-degree-zero Hochschild periodicity class. Its action on Ext
is the class eta claimed above, and is central in the graded sense.
Degree four is even, so no sign remains; in characteristic two signs
also disappear. Tensoring the exact bimodule resolution with S gives
the simple projective resolutions, with the same internal shifts.

## Ext weights and the finite ordinary dual

Applying Hom_A(-,S) to the homogeneous minimal resolution gives Ext
weights opposite to its projective generator degrees. In degrees 0–3:

```text
E^0: three vertex classes, all weight 0;
E^1: six arrow-dual classes with weights -w(alpha);
E^2: six relation-dual classes with weights
     -w(alpha)-w(f(alpha)) = w(f^2(alpha));
E^3: three vertex classes, all weight 0.
```

Hence the total support in one period is exactly {-1,0,1}. The homogeneous
four-periodicity repeats those weights without shift. It also repeats
the dimensions (3,6,6,3). Thus this is genuine Ext-periodicity, not merely
an Ore-localization or a bounded-growth surrogate.

The G_m-action fixes S and acts rationally on the relative bar cochain
DG algebra computing RHom_A(S,S). Each cohomological degree is finite
dimensional. Since a torus is linearly reductive over any field, choose
the contraction to Ext by splitting cycles and boundaries weightwise.
Homotopy transfer then gives a strictly unital S-relative minimal
A-infinity model in which the G_m-action is strict and every operation
preserves total weight. The usual bar duality for finite-dimensional
augmented algebras with nilpotent augmentation ideal identifies the
completed Koszul dual with A, up to the chosen opposite convention.
In particular it is ordinary, finite-dimensional, and has no negative
cohomology. Claim 4's higher-product generation conclusion therefore
also holds for this example.

## Source audit and provenance

Karin Erdmann and Andrzej Skowroński, *Weighted Surface Algebras*,
arXiv:1703.02346v3 (28 October 2017), later Journal of Algebra 505
(2018), 490–558, DOI 10.1016/j.jalgebra.2018.02.033.

Versioned source fetched with

```text
uv run python tools/fetch_arxiv.py 1703.02346v3 --source-only
```

Local source:
`references/items/arxiv/1703.02346v3/source/arxiv-source.tex`.

Checked exact locators:

- 2794–2888: triangulation permutations, weight hypotheses, and the
  two families of defining relations.
- 3098–3122: projective basis and projective dimensions.
- 3203–3259: finite dimension, symmetry, and the socle-supported form.
- 5020–5065: Section 7 hypotheses and the four-step simple resolution.
- 5368–5433: P_0,P_1,P_2 and their explicit maps.
- 5459–5499: P_3, its map, and exactness at P_2.
- 5570–5741: the period-four theorem, Casimir map theta, and proof that
  it identifies A with the fourth bimodule syzygy.

The source proves the ungraded algebra and resolution statements.
The integer grading, homogeneity of theta, exact finite weight support,
and noninner torus action are the deductions made here. This diagnostic
does not require any paper by an excluded author, any representation-type
claim beyond finite dimensionality, or a computational experiment.

## Precise surviving dependency

Any general proof now has to retain that the torus action comes from a
power of the actual bimodule-syzygy twist and hence from conjugation by
its corresponding normal class eta. Replacing that condition by a
strict torus action preserving eta loses information even for a
36-dimensional algebra with a homogeneous period-four bimodule
resolution. No conclusion about torsion of actual syzygy monodromy
is proved or refuted by this example.

## Canonical implications

Even genuine periodicity, finite ordinary dual and finite total Ext
weights do not make an arbitrary compatible torus inner. The current
attack must retain that the torus action is induced by conjugation by
the specific normal periodicity class. The displayed example violates
that additional condition and does not refute the target conjecture.
Publication novelty is unchecked.
