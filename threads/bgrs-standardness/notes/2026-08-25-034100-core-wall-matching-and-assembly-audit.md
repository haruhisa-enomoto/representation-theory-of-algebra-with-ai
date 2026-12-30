Date: 2026-08-25T03:41:00+09:00
Agent: codex
Type: theory and audit

# Core wall matching and correction of the assembly claim

## Audit result

The directed-development note claimed that the extremal
Mayer--Vietoris presentation of a directed marked component makes the whole
relative wall map signed-graphic.  The cited theorem does not by itself prove
that assertion.  Bretscher--Gabriel, Theorem 2.6, proves that `H_1` is free and
that convex inclusions induce pure subgroups.  A family of elements in a free
abelian group need not generate a pure subgroup: for example the two rows

```text
(1,0), (1,3)
```

have cokernel `Z/3`.  Thus freeness and purity of the *stable* homology do not
control the simultaneous Smith form of the wall evaluations.  The extra
marked-ray geometry may still exclude this example, but that exclusion was
not supplied by the Mayer--Vietoris argument.

Accordingly, the global lift-or-fold assertion is reopened.  The exact
remaining issue is not stable `H^2`, which is already settled, but the way
the core wall matchings glue the stable marked-cover components.

Evidence status for the previous full assembly claim: **open**.

## Only the core zero rows are needed

There is a useful exact simplification which was not used in the earlier
relative-period formulation.  Write the Hochschild differential with the
sign convention

```text
(dh)(a,b) = a h(b) - h(ab) + h(a)b.
```

Its formal identity on a composable triple is

```text
a(dh)(b,c) - (dh)(ab,c) + (dh)(a,bc) - (dh)(a,b)c = 0.    (1)
```

Let `alpha beta=0` be a critical arrow pair.  Assume that `h` solves the
stable equations `dh=c` and that the first defect `c` vanishes on every
ray-zero product, as it does after the centered normalization.  For stable
whiskers `p,q`, identity (1) first gives

```text
(dh)(p alpha,beta)
  = p(dh)(alpha,beta) - (dh)(p,alpha) beta.                (2)
```

Applying the cocycle identity to `c` on `(p,alpha,beta)` and using its zero
values shows

```text
c(p,alpha) beta=0.                                        (3)
```

Hence `(dh)(alpha,beta)=0` implies
`(dh)(p alpha,beta)=0`.  Applying (1) to
`(p alpha,beta,q)` gives

```text
(dh)(p alpha,beta q)
 = (dh)(p alpha,beta)q - (p alpha)(dh)(beta,q),            (4)
```

and the cocycle identity for `c` similarly gives
`(p alpha)c(beta,q)=0`.  Therefore

```text
(dh)(p alpha,beta q)=0.                                   (5)
```

Every ray-zero binary product whose ordinary product was nonzero before the
centered normalization is a stable left/right whiskering of its unique
critical pair.  Products which were already ordinary zero contribute no
coefficient.  Equations (2)--(5) prove:

> Modulo the stable equations, the full family of zero-product equations is
> equivalent to the equations on the isolated critical arrow pairs.

This is an identity in the integral gate complex, not merely a consequence
after tensoring with a field.  It applies separately at every grade excess.

Evidence status: **proved/agent**, using the isolated-critical-pair theorem
and the displayed Hochschild identities.

## The core wall matrix is a matching

Fix an excess `Delta` and a critical pair `alpha beta=0`.  In the coefficient
of a lower output ray `omega`, its core row has at most the two faces

```text
h(alpha)=alpha'  with alpha' beta=omega,
h(beta)=beta'    with alpha beta'=omega.                   (6)
```

For fixed `Delta`, each face in (6) is unique.  Indeed `alpha'` has the
prescribed grade `gr(alpha)+Delta`, and parallel rays of equal grade are
equal; the same holds on the right.  Moreover a fixed column
`h(alpha)=alpha'` determines its sole possible wall output `alpha' beta`.
Distinct critical pairs share no arrow.  Consequently:

> At each excess, the core wall submatrix has row degree at most two and
> column degree at most one.

Thus it is a disjoint matching of signed links and half-edges.  Every
half-edge is a unit pivot.  Every two-ended edge is also a unit pivot before
stable elimination: it identifies its two marked correction columns with a
sign.  A coefficient larger than one can arise only after these matching
identifications are transported through the stable marked components and
return to an already encountered column.

This locates the assembly problem more sharply than the affine period
lattice did.  One should pivot the core matching first and then analyze the
space obtained by gluing stable marked-cover components along the matched
ports.  A tree of such gluings has no new degree-two obstruction by the
Mayer--Vietoris sequence.  The still-open assertion is:

> A support-minimal cyclic gluing either has a comparison chord or a
> cleaving closed-chain/affine source, or returns to one marked column and is
> the terminal power fold.

The terminal fold and its exact root calculation are already proved.  What
is not yet proved is the exclusion of a cyclic gluing through several
distinct ports.  This is precisely the former multi-track problem, now with
the additional matching property made explicit.

Evidence status for the matching statement: **proved/agent**.  Evidence
status for the final cyclic-gluing assertion: **open**.

## Local-source audits

The three diagrams used for critical singular paths were checked against the
source images of BGRS, Section 4.3--4.5, journal pp. 244--245
(`references/derived/pages/bgrs-sections4-5-figures/`).  Figures 14, 15, and
16 are respectively the two-trivalent-vertex tree, the seven-arrow
one-relation source, and the double star recorded in the critical-pair note.
Their direct representation-variety dimension counts are correct, and this
local proof does not use the non-deep-contour structure theorem or its
disjointness theorem.

The representation-infinite part of the composite-return subdivision also
has a clean formal proof.  If an arrow `x->y` of the seven-vertex source is
replaced by a path

```text
x -> z_1 -> ... -> z_r -> y,
```

there is a fully faithful exact embedding of the old representation category
into the new one: put the space at every `z_i` equal to the space at `y`, put
the original arrow matrix on `x->z_1`, and put identities on the remaining
new arrows.  A morphism on the inserted vertices is forced to be its
component at `y`, so endomorphism rings, and hence indecomposability, are
preserved.  Repeating this for both occurrences of a composite return proves
that the subdivided source remains representation-infinite.

What must still be checked in an application is that its functor into the
ray-category residue is cleaving.  Terminality excludes a wrong-arm
factorization only when the corresponding comparison gate has actually been
inserted.  This check belongs to the open cyclic-gluing lemma and must not be
silently inferred from subdivision alone.

## Older-literature check

The targeted Benson search did not reveal a theorem which supplies the open
gluing step.  Martínez-Villa--de la Peña prove exactness of their integral
chain complex when the universal cover has no oriented cycles
(`references/derived/text/martinez-villa-pena-multiplicative-basis.txt`,
lines 116--138 and 386--395); this is the already known standard/acyclic
boundary and does not preserve the critical zero rows in the cyclic case.
Riedtmann's survey gives the short final normalization only after invoking
the singular-path and non-deep-contour structure theorem
(`references/derived/text/riedtmann-algebres-representation-fini.txt`,
lines 540--581).

Bongartz's later *On mild contours in ray categories*, arXiv:1201.1434v2,
does give a shorter and list-independent proof of the local contour
trichotomy, but it still uses that trichotomy and a separate disjointness
theorem as the crucial local input; see the source TeX, lines 35--37 and
192--231.  It is useful corroboration that the local BGRS analysis can be
compressed, but using it as the global bridge would violate the campaign's
explicit exclusion.

## Canonical implications

- Retain the isolated-critical-pair theorem and the higher-bicycle dimension
  count.
- Replace the claimed directed lift-or-fold theorem by the proved core-wall
  matching reduction plus the open cyclic-gluing lemma.
- Do not cite Bretscher--Gabriel purity as a proof of simultaneous wall
  primitivity.
- In the next attack, pivot minimal critical rows before stable-cover
  elimination; all whiskered zero rows are redundant by (1)--(5).
