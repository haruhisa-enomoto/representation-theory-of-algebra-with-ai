Date: 2026-09-07T22:54:48+09:00
Agent: Codex
Status: proved/agent; localization of every residual class remains open

# Higher returns force an order-two corner

## 1. A stronger local reduction

Let A0=kP be the categorical companion of a representation-finite
algebra. Its rays have the established normed homogeneous basis.
Composition is left to right. Let b,x be distinct objects, let r
generate the radical of A0(b,b)=k[r]/(r^N), and suppose its character
chi=c_b is primitive in the integer ray-weight dual. Suppose whole
Hom generators e:b->x and l:x->b satisfy

```text
e l!=0,             l e=0,             l r e!=0.        (1)
```

Then necessarily

```text
e l=r^2,             N is 3 or 4,
A0(b,x)=span{e,r e},  A0(x,b)=span{l,l r},
A0(x,x)=span{1_x,w},  w=l r e,  w^2=0,  c_x=3 chi.    (2)
```

The weak endpoint actions e w and w l vanish. The full two-object
corner is exactly the ten-dimensional table in the
[two-object detector](2026-09-07-224217-a-two-object-penny-farthing-detector.md),
Section 2, when N=4, and its quotient by r^3 when N=3.
In characteristic two its ordinary weight-chi Hochschild space has
dimension N-3. The whole-line middle-insertion family restricts to
l e=T w; this has nonzero first-order class exactly when N=4.

Thus the earlier detector needs no separate order-two assumption:
it suffices to find (1) with the return e l not annihilated by r.
Its proof uses one explicit six-vertex corner in a finite grading
cover. No classification of other contours or external-isolation
theorem is required.

## 2. Determine the endpoint actions before bounding the return

Write e l=r^a. The exponent is positive because the objects are
distinct. If a=1, then r e=e(l e)=0, contrary to (1).
Hence a>=2. Associativity gives

```text
r^a e=0,              l r^a=0.                        (3)
```

Both r e and l r are nonzero. If the whole space A0(b,x) were
generated at x, its nonzero left action would have the form
r e=e t^h, where t is the primitive endomorphism generator at x
and h>=1. Weights give chi=h c_x. Primitivity forces h=1,
so l r e=l e t=0, a contradiction. Thus A0(b,x) is left cyclic.
The dual argument makes A0(x,b) right cyclic. Consequently

```text
A0(b,x)=span{e,r e,...,r^(m-1)e},
A0(x,b)=span{l,l r,...,l r^(n-1)},
2<=m,n<=a.                                           (4)
```

Put w=l r e=t^d, d>=1. The nonzero return e l implies

```text
d c_x=(a+1) chi.                                     (5)
```

We first show d=1. If d>=2, the full two-object corner has
ordinary loops r,t and ordinary opposite cross arrows e,l.
For r, every return through x belongs to the span of the powers
r^a,r^(a+1),..., so it cannot remove the primitive loop from
the ordinary quiver. For t, every reverse return is l r^i e
with i>=1, since l e=0. If such a return is t^j, (5) and
integer weights give

```text
j=d(a+i)/(a+1)>=d>=2.
```

Thus no reverse return removes t from the ordinary quiver.
The whole cross generators survive modulo radical square because
every product with a radical endpoint element is in a proper
layer of their cyclic Hom spaces. These observations identify
the radical-square-zero quotient with the two-loop, two-cross-arrow
quiver used in the detector, Section 2. Its explicit family with
one top and one socle at each vertex has invariant cross/loop
coefficient ratio lambda, and has local endomorphism rings. This
contradicts finite type of the full corner and its quotient.

Therefore d=1 and c_x=(a+1)chi. Equations (4) show e t=0:
a nonzero such product would be r^(a+1)e by its weight, beyond
the annihilator bound m<=a. Similarly t l=0. Since t=l r e,
we get t^2=l r(e t)=0. Hence

```text
A0(x,x)=k[t]/(t^2),       t=w,       c_x=(a+1)chi.      (6)
```

All reverse products l r^i e for i>=2 vanish by their weights.
The remaining products in the corner are now determined by
the local powers, (4), and e l=r^a.

## 3. Six objects exclude every a>=3 at once

Use the positive categorical grading g. Set q=g(r)>0 and
E=g(e); then g(l)=a q-E and g(t)=(a+1)q. Pass to a finite
cyclic grading cover of sufficiently large modulus. It is
representation-finite by the explicit fibre-sum argument in
[the finite-cover lemma](2026-09-07-195534-unequal-endpoint-actions-land-in-the-socle.md),
Section 2. Choose the modulus larger than the sum of the
largest homogeneous degree and the range of all sheet positions
below. This prevents any unwanted wraparound in their Hom spaces.

Suppose a>=3. Consider the following six lifted objects:

```text
B_i=(b,i q), i=0,1,2,3,
X_plus=(x,E+q),
X_minus=(x,E+(2-a)q).
```

They are distinct. Their full corner has ordinary arrows

```text
B_0 --r--> B_1 --r--> B_2 --r--> B_3,
B_1 --e--> X_plus,          X_minus --l--> B_2.
```

Every path in this quiver
is nonzero: the longest top path is r^3, nonzero since r^a!=0
and a>=3; the two additional length-two paths are r e and l r,
nonzero by (1). There are no two distinct paths with the same
endpoints.

We verify that this is the entire full corner, not a selected
diagram with unexamined extra maps. Between the B_i, the only
maps are the appropriate powers r^(j-i) for j>=i. A map B_i
to X_plus would have to be r^(1-i)e, so exists only for i=0,1.
A map X_minus to B_i would have to be l r^(i-2), so exists
only for i=2,3. The nonzero maps in these ranges are exactly
the displayed arrows and their path products.

Maps B_i to X_minus would require a power r^(2-a-i)e,
which has negative exponent for a>=3. Maps X_plus to B_i
would require l r^(i-a-1), also of negative exponent for
i<=3. Finally the sheet difference from X_minus to X_plus
is (a-1)q, whereas the only nonidentity endomorphism degree
at x is (a+1)q by (6); the opposite sheet difference is
negative. There are therefore no maps between the two X
objects, or any extra endomorphisms. This proves that the
corner is the path algebra of the displayed six-vertex tree.

For completeness it has an explicit infinite family of bricks.
Put k^2 at B_1 and B_2, put k at the four leaves, and make
the central r map the identity. The two incoming leaf maps
are the columns

```text
B_0 -> B_1: (1,0)^tr,        X_minus -> B_2: (0,1)^tr.
```

The two outgoing leaf maps are the rows

```text
B_2 -> B_3: (1,1),           B_1 -> X_plus: (1,lambda),
lambda in k minus {0,1}.
```

The common central endomorphism must preserve the two coordinate
lines, so is diagonal. Compatibility with the row (1,1) makes
its two diagonal entries equal. Every leaf endomorphism is then
the same scalar. Thus the endomorphism ring is k. An isomorphism
between the lambda and lambda' representations likewise has
scalar central map, by the first three labelled leaf maps;
the fourth row then forces lambda=lambda'. This is an infinite
family of nonisomorphic indecomposables, contradicting finite type.

This argument excludes all a>=3 without a finite list of
factorization alternatives. Hence a=2.

## 4. The two surviving corners and their correction spaces

Now (4) forces m=n=2. Multiplying r^2 e=0 by l gives
r^4=0, whereas e l=r^2!=0. Thus N=3 or N=4, and (2)
follows with no further cases.

For N=4 the detector, Sections 3–4, proves that the only
first-order coefficients after choosing actual products are

```text
e l=r^2+epsilon lambda r^3,
l e=epsilon mu w.
```

The generator changes give
(lambda,mu)->(lambda+u+v-2c,mu+u+v). In characteristic two
lambda-mu identifies the ordinary weight-chi Hochschild space
with k. The middle family has lambda=0, mu=T.

For N=3, the same generator-and-weight argument has no r^3
output. Its only possible remaining coefficient is
l e=epsilon mu w. The change e->e+epsilon u r e changes
mu to mu+u while leaving e l=r^2 unchanged, because
(r e)l=r^3=0. It removes every coefficient, so the ordinary
weight-chi Hochschild space is zero. More strongly the exact
polynomial table l e=T w is trivialized by e'=e-T r e:
l e'=0 and e' l=r^2, and the triangular basis change is
invertible over k[T]. Thus a deep return of this form is
not itself a detector.

The distinction is exactly whether r(e l)=r^3 is nonzero.
Under that extra condition, (1) implies all hypotheses of
the earlier detector. If its character is chi_Gamma, the
whole-line family marks Gamma; conversely its nonzero positive
class identifies a unique residual component by the positive
Hochschild comparison.

## 5. What has and has not been localized

The old fold-order argument suggested the six-vertex shape.
Here the full-corner computation replaces its split-Hom checks:
integer primitivity first determines the complete two-object
Hom structure, and separated grading sheets remove all unwanted
maps. We have not imported the old mildness induction, essential
contour reduction, finite diagram certificate, or simultaneous
normalization theorem.

For basis existence it now suffices to locate, for each residual
character, whole maps e,l satisfying (1) whose nonzero return
is not annihilated by r. One need not independently establish
order two, local nilpotence length four, or external isolation.
The existing support theorem gives neither the return nor its
nonannihilation. Universal occurrence is still open.

## Canonical implications

The local detector now has a weaker sufficient hypothesis:
any primitive-character configuration (1) with r e l!=0
automatically has its required critical order-two corner.
The same configuration with r e l=0 has trivial local
weight-chi deformation space. This proves a uniform local
reduction, not existence of a detector for every residual class.
