Date: 2026-09-07T22:42:17+09:00
Agent: Codex
Status: proved/agent; the existence of witnesses for all residual components is open

# A two-object penny-farthing detector without external isolation

## 1. A local condition sufficient to detect a residual parameter

Let k be algebraically closed of characteristic two, let A0=kP be
the categorical companion of a basic representation-finite algebra,
and let L be the integer weight dual of P. Fix a residual component
Gamma with primitive character chi=chi_Gamma in L.

Suppose two distinct objects b,x have the following data in the
normed homogeneous basis of A0. The local ring at b is
k[r]/(r^4), with r its primitive radical generator and c_b=chi.
There are whole Hom generators e:b->x and l:x->b satisfying

```text
e l=r^2,             l e=0,             l r e!=0.        (1)
```

These are the two-object data of a critical completed order-two
penny-farthing, but e,l are allowed to be long paths in the
original quiver. No external isolation, disjointness of full cycle
supports, or prior classification of other contours is assumed.

Then the whole-line middle family of the independent-family theorem
has a nonzero Gamma marking. More precisely, on all active objects
y with c_y=m_y chi set z_y=T^m_y, and set other middle parameters
to zero. Its first-order Hochschild class is nonzero, and its
marking function is exactly T in the established F2 normalization.

Consequently, if every residual Gamma has a witness (1), the
independent middle families construct the required normed basis for
every marking, including that of the original algebra, and the
original split nonbasic enlargement follows. Existence of all these
witnesses is not proved here. This is a sufficient localization
target, not a statement already obtained from the mesh calculations.

The point of the detector is its small hypothesis set. The old
external-isolation theorem is not needed for this particular
nonvanishing argument: associativity of the ambient family has
already been supplied by the new general theory.

## 2. The hypotheses determine the entire two-object corner

Write w=l r e. Associativity and (1) give

```text
r^2 e=e(l e)=0,             l r^2=(l e)l=0,
r e!=0,                    l r!=0,
w^2=l r(e l)r e=l r^4 e=0.                            (2)
```

The two nonvanishings follow also from r^3!=0 and e l=r^2.
Let t generate the radical of A0(x,x); it exists since w!=0.
We prove

```text
A0(b,x)=span{e,r e},      e t=0,
A0(x,b)=span{l,l r},      t l=0.                       (3)
```

The whole Hom space A0(b,x) is cyclic under one of its endpoint
rings by the already established endpoint-chain theorem. If it
is generated on the right, its nonzero left action has the form
r e=e t^a with a>=1. Integer weights give chi=a c_x.
Primitivity forces a=1. Then w=l r e=l e t=0, a contradiction.
Thus the left endpoint generates the space. By (2) its dimension
is exactly two. If e t is nonzero, it must equal r e, the only
nonzero radical layer; this again makes w=l e t=0. Hence e t=0.
The dual argument gives the second assertion in (3).

Since w is a nonzero homogeneous endomorphism, w=t^a for some
a>=1. Its character is

```text
a c_x=ell(l)+chi+ell(e)=3 chi.                         (4)
```

Here ell(e)+ell(l)=2 chi follows from the nonzero product e l.
Because chi is primitive in the free lattice L, (4) forces
a to divide 3. Also t w=0 by t l=0, so the nilpotence length
at x is exactly a+1. There are just two possibilities: a=1,
or a=3 with A0(x,x)=k[t]/(t^4) and w=t^3.

The latter is impossible in finite representation type. In that
case the full two-object corner has ordinary loops r,t and
ordinary arrows e,l in opposite directions. Indeed its cross
Hom spaces are exactly (3); their nontrivial radical powers are
the proper rays r e and l r. Its reverse returns at b lie
in span{r^2,r^3}, and those at x lie in span{t^3}. Thus neither
r nor t nor the whole cross generators lie in ordinary radical
square. Its radical-square-zero quotient contains exactly this
two-loop, two-cross-arrow quiver.

For completeness it has an elementary infinite family. At each
of b,x put a one-dimensional top and a one-dimensional socle.
All arrows kill the socles and take tops to socles. Give both
loop maps coefficient one, the e map coefficient one, and the
l map coefficient lambda in k*. Every radical-square relation
holds. Endomorphisms induce the same scalar on all four top and
socle lines because the four arrow coefficients are nonzero.
The remaining endomorphisms take tops to socles and form a
square-zero ideal, so the endomorphism ring is local. Under
isomorphism, the product of the two cross coefficients divided
by the product of the two loop coefficients is invariant and
equals lambda. Thus there are infinitely many nonisomorphic
indecomposables. This contradicts finite type of a quotient of
a full corner of A0. Finite type passes to full corners by
the usual fully faithful idempotent induction and to quotients
by inflation.

It follows that a=1, t=w, and

```text
A0(x,x)=k[w]/(w^2),             c_x=3 chi.              (5)
```

In particular the full corner D=(e_b+e_x)A0(e_b+e_x)
has the following ten-element basis:

```text
1_b,r,r^2,r^3;       1_x,w;       e,r e;       l,l r.   (6)
```

Besides identities and the local powers, its nonzero products of
radical basis elements are exactly

```text
r e,       l r,
e l=r^2,
(r e)l=e(l r)=r^3,
(l r)e=l(r e)=w.                                      (7)
```

The endpoint socles r^3,w annihilate the radical on both sides.
Equations (2)–(5) verify every omitted product is zero. Thus the
entire local algebra is determined, rather than merely a quotient
or a chosen subalgebra with uncontrolled extra endomorphisms.

## 3. The local first-order invariant

Consider positive first-order deformations of D of weight chi,
over k[epsilon]/(epsilon^2), with the split vertex algebra fixed.
Choose lifts of r,e,l, and use their actual products for r^2,
r^3,r e,l r,w=l r e. Their leading values are (6), so they
are a basis. The local filtration forces r^4=r^2 e=l r^2=0,
and forces all other products of (7) unchanged except

```text
e l=r^2+epsilon lambda r^3,
l e=epsilon mu w.                                     (8)
```

To justify exhaustiveness, a weight-chi correction must land in
the next weight layer with the same endpoints. At b the only
additional possibilities before choosing powers are corrections
of r times r into r^3. At the cross Hom spaces the choices
of r e and l r remove the corresponding endpoint corrections.
At x the only positive radical weight is 3 chi. Consequently
l e, whose input weight is 2 chi, can correct to w; products
already of weight 3 chi have no higher local layer. The same
endpoint and weight check makes all omitted products zero.

All pairs (lambda,mu) in (8) define associative first-order
tables with (6). Indeed r^3 and w annihilate the radical; the
only altered products are those of the ordinary cross arrows
e,l. Neither e nor l is a product of two radical elements.
Thus the corrections satisfy the normalized cocycle identity,
and their mutual insertions are zero. Identity factors give the
usual normalization identities.

A weight-chi change in the three generator lifts is

```text
r -> r+epsilon c r^2,
e -> e+epsilon u r e,
l -> l+epsilon v l r.                                 (9)
```

Recompute the product basis after the change. The coordinates
transform as

```text
lambda -> lambda+u+v-2c,
mu     -> mu+u+v.                                     (10)
```

These changes exhaust the equivalences between the normal forms:
any vertex-fixing isomorphism reducing to the identity has exactly
the possibilities (9) on the three generators in weight chi,
and their products determine its action on every other element.
If an ordinary cochain trivializes a weight-chi cocycle, take its
weight-chi component and normalize it at the split vertices first;
the Hochschild differential preserves weights. Thus no nonhomogeneous
or non-vertex-normalized coboundary adds an unaccounted equivalence.

It follows that in characteristic two

```text
HH^2(D)_chi = k,       measured by lambda-mu.           (11)
```

In particular the cocycle nu with its only nonzero value

```text
nu(l,e)=w                                             (12)
```

has nonzero ordinary Hochschild class. This is the elementary
penny-farthing coefficient calculation, obtained on the exact full
corner (6). Its proof did not use external isolation or a
classification of the global algebra. In characteristic different
from two, the same calculation gives zero for this weight,
since the free choice of c removes lambda-mu.

## 4. Restricting the ambient middle family

Take the free polynomial middle family on the entire positive
weight line of chi: z_y=T^m_y at each active y of character
m_y chi, and zero elsewhere. This is an allowed family by
[the independent middle-family theorem](2026-09-07-192501-independent-middle-families-and-a-linear-marking-criterion.md),
Sections 2–4. All active characters on this rational line are
positive integral multiples of chi, since chi is primitive.
No Boolean implication leaves the line, so selecting the whole
line is upward closed. The family is associative over k[T]
and has the prescribed ray basis and associated graded algebra.

Its restriction to the full corner D changes exactly one
product in (7):

```text
l e=T w.                                              (13)
```

Indeed l e=0 but l r e=w!=0, so its first surviving middle
power is one and z_b=T. The multiplication table (6)–(7)
shows that every other zero product with middle b stays zero
after every insertion. For middle x, its only positive power
is w, and the weak actions e w=w l=0 make all additional
insertions zero. The same check includes products involving
local powers and the deeper cross rays. Parameters at other
objects cannot enter a product of two elements of this full
corner: the defining family uses only their middle object.

Therefore the first-order ambient cocycle restricts to (12).
If it were an ordinary Hochschild coboundary in A0, choose a
vertex-normalized primitive. Restriction of its cochains to a
full corner is a cochain map: outputs with the given endpoints
already lie in that corner. Its restriction would trivialize
(12), contradicting (11). Thus the ambient first-order class
is nonzero.

By [positive Hochschild restriction](2026-09-07-190740-positive-hochschild-classes-and-projective-loop-support.md),
Sections 2–3, the ordinary weight-chi space on A0 is the
one-dimensional residual Gamma direction. The linear marking
function of this family is consequently nonzero. In the F2
normalization of the independent-family theorem its coefficient
is one, giving

```text
lambda_Gamma(T)=T.                                    (14)
```

All other residual marking functions vanish on this family by
their independent characters. This proves the detector stated
in Section 1. In fact the argument shows that any witness (1)
with primitive character produces a nonzero positive class of
that weight; the positive Hochschild theorem then identifies
it with a unique residual component.

## 5. Conditional completion and the exact remaining localization

If every residual component has a witness (1) with c_b=chi_Gamma,
apply (14) on each of their separate weight lines. The independent
middle-family theorem combines these choices in a free polynomial
family, with each marking coordinate equal to its own parameter.
Its Boolean fibre at the marking of the original algebra has
a normed ray basis containing identities and adapted to all
ordinary radical powers. The fixed-graded-category classification
identifies that fibre with the original basic algebra, so the
basis transports to it. Rectangular matrix units decorated by
that basis give the corresponding result for the original split
nonbasic block sizes. These are precisely the earlier construction
and classification conclusions, now with their missing nonvanishing
supplied under the stated witness hypothesis.

This proof does not require a complete bijection between old
penny-farthing positions and periodic marks. It requires at least
one detecting witness for each residual component. Nor does it
require choosing arrow representatives on all original contours
or proving external isolation before constructing the ambient
associative family.

Finding every witness remains open. The previous projective-support
theorem only guarantees an object with c_b=chi_Gamma; it does
not give N_b=4, a return e l=r_b^2, or the critical nonzero
product l r_b e. The new detector cannot supply its own missing
localization hypothesis. A local cleaving argument may prove that
such witnesses exhaust the residual classes; the conceptual
normalization route remains available if that reduction would
reintroduce the old global contour classification.

## 6. Dependency audit for this local argument

The old manuscript was used to identify the relations to test:
fold-isolation.tex,
the displayed local relations, and
marked-normal-form.tex,
the change-of-coefficients proposition. No occurrence of such a
diagram in an arbitrary algebra is inherited from those sources.

Sections 2–3 prove the complete two-object table and its invariant
from the explicit hypotheses (1), ordinary endpoint uniseriality,
integer primitivity, and one direct radical-square-zero module family.
Sections 4–5 use the new ambient family, Hochschild comparison,
and binary-form classification. They do not use the old zero-detecting
presentation, contour classification, external-isolation certificate,
diamond/bridge normalization, relative contour exactness, or marked
normal-form theorem. No computation or external literature input
has been added.

## Canonical implications

A primitive-character critical two-object penny-farthing is sufficient
to mark its residual component in the existing explicit multiplicative
family. External isolation is unnecessary for this detection step.
The full basis goal would follow from existence of one such witness
per residual component. That existence remains open, so the result
is a proved local detector and a conditional completion criterion,
not a solution of the full theorem.
