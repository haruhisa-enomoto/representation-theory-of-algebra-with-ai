Date: 2026-09-08T00:07:25+09:00
Agent: Codex
Status: proved/agent

# High-nilpotence returns without primitive weights

## 1. Statement and proof

Let A0=kP be the categorical companion in any characteristic, with
A0(b,b)=k[r]/(r^N) and N>=4. Every factorization of r through
another object passes through its cyclic return corner S_b from
[the cyclic-corner theorem](2026-09-07-202807-primitive-returns-cyclic-corners-and-forest-reduction.md),
Sections 3–5. No primitivity of the integer character c_b is needed.

Indeed endpoint cyclicity writes a contributing homogeneous product
as r^i f t^s g r^j, with f:b->y and g:y->b whole generators
and t the local radical generator at y. If this product is r,
positivity of the categorical grading forces i=j=0: a nonzero
internal return is already a positive power of r. Start therefore
with r=f t^s g.

If s>0, the degree of f g is smaller than that of r, so f g=0.
If g f=0 then r^2=0. Otherwise g f=t^d for d>=1, and
f t^d=(f g)f=0 gives r^2=f t^(2s+d)g=0 again. This is
impossible. Thus s=0 and r=f g. Now g f=t^d!=0 because
r^2!=0, and

```text
r f=f t^d,       r^2 f=f t^(2d)!=0.                  (1)
```

The last nonvanishing follows from (r^2 f)g=r^3!=0.

Suppose d>=2. If H(b,y) is left cyclic, write its nonzero right
action as f t=r^a f for a>=1. Equation (1) equates the nonzero
rays r f and r^(ad)f, forcing ad=1, impossible. Thus this Hom
is right cyclic, its left endpoint acts by the proper power t^d,
and (1) gives right length at least 2d+1. The
[unequal-action theorem](2026-09-07-195534-unequal-endpoint-actions-land-in-the-socle.md),
Section 3, instead forces length d+1. Hence d=1.

We have f g=r, g f=t, r f=f t, and t g=g r. Both cross
Hom spaces are bitransit: one endpoint generates each, and their
nonzero generator actions agree. Moreover r^2 f!=0 and g r^2!=0
follow from r^3!=0, so both lengths are at least three. These
are precisely returns defining membership of y in S_b.

For arbitrary factors with a nonzero r coefficient, expand in the
homogeneous ray basis and choose a contributing pair. The same
argument applies, including to every literal factorization of r.

Retain one vertex with N>=4 from each of any collection of the
disjoint S_b. Its generator cannot factor through another retained
vertex and is not in the square of its own local radical. It is
therefore an ordinary loop in the retained full corner. Section 8
of the cyclic-corner theorem now applies unchanged: an undirected
cycle among the ordinary cross arrows, together with these loops,
would give a cycle in the separated quiver of the radical-square-
zero quotient and an explicit infinite module family. The ordinary
arrows between the retained vertices consequently form a forest.

## 2. Limits and independent audit

The fresh-context auditor `/root/audit_two_object_return` checked
the factorization proof against endpoint cyclicity and the unequal-
action theorem. The forest consequence reuses the established proof
after the new loop criterion. This was a bounded audit, not a fresh
audit of the whole upstream theory.

Factorization containment does not construct an integer weight on
all of P taking value one on r. Other cross-map relations may
still constrain its character. For example, a weak endpoint action
r h=h t^d would impose c_b=d c_y. The unequal-action theorem
permits this on a Hom of length d+1, where r^2 h=0 is compatible
with r^3!=0 in the diagonal ring. This is an unexcluded mechanism,
not a constructed representation-finite example. Global primitivity
does not follow from the present proof.

## Canonical implications

Claim 25's factorization and forest conclusions now apply at local
nilpotence lengths at least four without primitive characters. This
includes the bases of all critical corners in the whole-line
detector. It does not prove universal occurrence of those corners
or complete the characteristic-two basis goal.
