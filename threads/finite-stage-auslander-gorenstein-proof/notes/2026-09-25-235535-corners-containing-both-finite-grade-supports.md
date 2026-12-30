# Corners containing both finite-grade supports

Date: 2026-09-25T23:55:35+09:00
Agent: codex
Status: proved/agent; the full Auslander--Gorenstein conjecture remains open
Scope: finite-dimensional algebras over an arbitrary field

## Statement

Use finite LEFT modules in this note. Let A be basic and satisfy the full
Auslander condition. Fix primitive orthogonal idempotents and put

```text
T=D(eA) = sum of the finite-pd indecomposable left injectives,
f       = sum of the labels i with id_A(Ae_i)<infinity,
d       = pd_A T.
```

Thus e labels the finite-grade left simples and f the finite-grade right
simples. Write e<=g when every primitive label in e occurs in g, and let
e union f denote the sum of the labels appearing in either support.

For every such idempotent g satisfying

```text
e union f <= g <= 1,
```

the corner B=gAg satisfies the full Auslander condition. Its finite-grade
supports are exactly e and f, viewed as idempotents of B, and its finite
parameter is still d. More precisely, for every retained primitive e_i,

```text
id_B(Be_i)=id_A(Ae_i),                                  (1)
grade_B S_i=grade_A S_i,
grade_(Bop) S_i^right=grade_(Aop) S_i^right,              (2)
```

including infinite values. The simple modules in (2) are identified by
their primitive labels; restriction gives the same simple vector spaces
and division-ring actions. For i in e one also has

```text
pd_B D(e_iB)=pd_A D(e_iA).                              (3)
```

In particular, if e differs from f, then

```text
B=(e union f)A(e union f)
```

is again a full-Auslander-condition algebra with both self-injective
dimensions infinite and the same unequal supports. If e union f is
proper, B has fewer simple types and smaller k-dimension than A.

This is a descent for the unequal-support case. It does not assert the
Auslander condition for eAe alone when e and f differ.

## The resolution facts used

The established finite-core argument gives the following facts over A:

1. Every injective term of a finite-pd module belongs to add(T). For a
   projective module P, its degree-q injective term has projective
   dimension at most q.
2. Every projective term of a finite-id module belongs to add(Af).
   In particular, the minimal projective resolution of every summand
   of T uses only add(Af), and its degree-q term has injective
   dimension at most q.
3. T belongs to thick(Af), and Af belongs to thick(T). The two sets
   of primitive labels have equal cardinality.

For the first two assertions, one uses the injective-resolution
estimate for finite-pd modules and its dual on the opposite side.
For the third, the actual finite projective resolution of T proves
one inclusion, and the actual finite injective resolution of Af proves
the other. The support count comes from the resulting tilting
equivalence of the two finite corners.

The primary proof records are
[the finite-injective-generator note](../../homological-implications/notes/2026-09-09-192536-finite-injective-generators-and-projective-summand-cuts.md)
and [the finite-core note](../../homological-implications/notes/2026-09-10-152237-the-finite-homological-core-and-its-two-regular-duals.md).
The descent proof below uses these facts but does not assume the
unproved equality e=f.

## Restriction of the relevant minimal resolutions

The functor g(-):A-mod->B-mod is exact. For every i retained by g,

```text
g(Ae_i)=Be_i,
gD(e_iA)=D(e_iAg)=D(e_iB).                              (4)
```

Thus restriction preserves projectives with labels in g and injectives
with labels in g. It need not preserve other projectives or injectives.

It also preserves minimality on the indicated terms. For projectives,
the equality rad(B)=g rad(A) g shows that a radical matrix between
projectives with labels in g remains radical after restriction. All
these indecomposable projectives stay nonzero.

For an injective I whose labels lie in g, one has

```text
soc_B(gI)=g(soc_A I).                                  (5)
```

Indeed this can be checked on I=D(e_iA), where both sides are the
simple socle of D(e_iB). A minimal injective-resolution differential
annihilates the socle of its source. Equation (5) preserves this
property, so restriction of a minimal resolution through such
injectives is again minimal. No nonzero term disappears.

Since every term in a projective resolution of T belongs to add(Af),
and f<=g, restriction gives a minimal B-projective resolution of gT.
This proves (3), term by term for every T-summand, and in particular

```text
pd_B(gT)=d.                                            (6)
```

For every retained primitive e_i, the A-projective Ae_i has a minimal
injective coresolution through add(T). Because e<=g, (4)--(5) restrict
it to a minimal B-injective coresolution of Be_i, with exactly the
same nonzero degrees. This proves (1), even when the resolution is
infinite.

## The corner satisfies the full Auslander condition

Apply the preceding restriction to the minimal injective coresolution
of Ag, regarded as a left A-module. Its degree-q term J^q belongs to
add(T), and

```text
pd_A J^q<=q.
```

Every term of the minimal projective resolution of J^q belongs to
add(Af), because J^q is injective. Restriction preserves this minimal
projective resolution by f<=g, so

```text
pd_B(gJ^q)=pd_A J^q<=q.                                (7)
```

Meanwhile gJ^q is the degree-q term of the minimal injective
coresolution of gAg=B. Hence (7) proves the full left Auslander
condition for B. Its standard left--right symmetry supplies the
right condition as well. No assumption on finite self-injective
dimension was used.

## Both supports are retained exactly

Equation (1) immediately identifies the finite-id projective support
of B with f, since f<=g.

For the injective support, all terms of the restricted regular
coresolution lie in add(gT), so only e-labels can occur. Every e-label
does occur already in the minimal A-injective coresolution of Af.
Here is an occurrence proof that does not infer this merely by counting.

If the injective with socle S_i were absent from that coresolution,
then Hom_A(S_i,-) would vanish on every term, and therefore

```text
Hom_(D^b(A))(S_i,Af[r])=0 for every integer r.
```

Since T lies in thick(Af), the same vanishing would hold with T in
place of Af. For i in e it contradicts Hom_A(S_i,T)!=0. Thus every
T-type occurs in the coresolution of Af. Restriction preserves all
of them. Since Bf is a summand of the regular B-module, every type
in gT occurs in the minimal regular B-injective coresolution.

For a full-Auslander-condition algebra, the occurring injective types
are exactly the finite-pd injectives. Consequently the left support
of B is exactly e. Its finite parameter is (6).

Finally the full Auslander condition identifies the grade of a simple
with the projective dimension of its injective envelope. This gives
the left equality in (2) from (3) for labels in e and from infinite
projective dimension for the other retained labels. Duality identifies
the projective dimension of the right injective D(Be_i) with
id_B(Be_i). Equation (1) therefore gives the right equality in (2).

## The remaining case after descent

Suppose e differs from f. Their equal cardinalities make both proper
subsets of e union f. With g=e union f, B has at least one left
projective of infinite injective dimension, by (1), and at least one
left injective of infinite projective dimension, by its exact
injective support. Thus

```text
id(_B B)=infinity=id(B_B).
```

Deleting every label outside the two supports therefore preserves a
hypothetical unequal-support obstruction. It does not preserve every
possible obstruction: when e=f, the corner eAe is already
Auslander--Gorenstein by the existing corner theorem, while the
original algebra still has the unresolved generator problem.

Consequently, to prove the full conjecture, it suffices to handle
both of these remaining classes:

- the matched class e=f;
- the unequal-support class with e union f=1.

Any other unequal-support case reduces to the second class by this
actual corner construction. Equivalently, an unequal-support
counterexample minimal in the number of simple types must have
e union f=1. This does not show that either remaining class is empty.

At infinite dominant dimension, the remaining unequal-support case
already includes the endomorphism construction from a hypothetical
Tachikawa-I algebra. The
[existing diagonal-corner audit](../../homological-implications/notes/2026-09-10-214031-diagonal-gorenstein-projectivity-and-the-canonical-corner-gap.md),
sections 4--5, records why making the two supports agree there requires
an additional self-injectivity argument. The descent has not supplied
that argument.

## Audit and canonical implications

The proof explicitly checks minimality, nonvanishing of retained
terms, occurrence of every finite-pd injective, and both module sides.
It does not assume that general corner restriction preserves
projective dimension. In particular, it gives no finite-pd assertion
for gY when Y is an arbitrary finite-pd A-module whose projective
resolution uses deleted vertices.

Claim 4 records this descent and its exact support preservation. The
ledger can now focus the unequal-support route on e union f=1. The
proof is agent evidence, not owner-checked, and no publication novelty
is claimed. No algebra computation or data output was used.
