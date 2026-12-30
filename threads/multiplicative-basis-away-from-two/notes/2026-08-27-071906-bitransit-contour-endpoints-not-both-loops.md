# A bitransit contour cannot have loops at both endpoints

Date: 2026-08-27T07:19:06+09:00
Agent: codex
Status: proved/agent

## Statement

Let a residual contour from Claim 62 have bitransit full value `G:t→x` and
write its two simple sides, after contracting full proper segments in the
four-object relative corner, as

```text
G=ab=cd,

a:t→y,  b:y→x,       c:t→z,  d:z→x.                     (0.1)
```

Assume the first source and target descendants of `G` are nonzero.  In this
four-object full subcategory, the first radical parameters at `t` and `x`
cannot both be arrows of the relative quiver.  In particular they cannot
both remain relative loops after paths through outside objects have been
contracted.

The proof uses only separated graphs and one duplicated-fork `D̃₅`
occurrence.

## 1. The four-object relative corner

The objects `t,y,z,x` are distinct by simplicity and Claim 54.  Each ray in
`(0.1)` is an arrow of the relative quiver on these four objects.  For
example, a factorization of `a` through `z` would give the two contour arms
a common internal object, and a factorization through `x` would make the
first arm nonsimple; endpoint factors cannot lower the full ray `a`.  The
other three cases are identical.

Suppose for contradiction that the source parameter `σ:t→t` and target
parameter `ρ:x→x` are both relative-quiver loops.  In the separated graph
of the full four-object corner, the six
relative arrows

```text
σ, ρ, a,b,c,d                                               (1.1)
```

form two disjoint three-leaf stars: one is centered at `t⁺` and the other
at `x⁻`.

There can be no supplementary relative arrow.  A parallel arrow already
gives a separated two-cycle.  Every other arrow joins the two displayed
stars: a center-to-anything join contains a four-leaf star, while a
leaf-to-leaf join gives the eight-vertex tree obtained by joining two
three-leaf stars at leaves.  The former has null vector `2` at its center
and `1` on four leaves.  In the latter put weight `2` at the two original
centers, weight `2` at the two joined leaves, and weight `1` at the four
remaining leaves; direct substitution gives Tits value zero.  Claims 3,
4, and 12 exclude all these separated occurrences in a
representation-finite corner.

Thus the displayed six arrows are the entire relative quiver.

## 2. The duplicated-fork occurrence

Put

```text
ν=Gρ≠0,                 Q=P/⟨ν⟩.                         (2.1)
```

Claim 23 makes `kQ` standard and representation-finite.  In `Q`, take six
occurrence objects and map

```text
 yᵗ --b→ xᵗ ←d-- zᵗ
             |
             ρ
             ↓
 yᵇ --b→ xᵇ ←d-- zᵇ.                                  (2.2)
```

The length-two paths survive because

```text
ν=a(bρ)=c(dρ),                                          (2.3)
```

and Claim 48 applies.  The arrows themselves are proper divisors as well.

For completeness, the typed coefficient projection in Claim 38 has a short
generator audit.  Naturality across the middle `ρ` is

```text
[bρ](θρ)=[b](θ),              [dρ](θρ)=[d](θ),           (2.4)
```

and follows from Claim 36.  At either fork, a wrong coefficient could only
come from:

```text
b factoring through d,        d factoring through b,
ρ factoring through b or d,
bρ=q b,                        dρ=q' d,
bρ=h d,                        dρ=h' b.                  (2.5)
```

The first line contradicts relative irreducibility.  The second would
require a reverse arrow from `x` to `y` or `z`.  In the third line, the
self cases require loops at `y,z`, and the cross cases require arrows
between `y,z`.  All are absent by Section 1.  Products with endpoint
radicals which do not hit the displayed first coefficient are lower rays
and project to zero.  This exhausts the five source arrows of `(2.2)`, so
Claim 38 gives the Hom-bifunctor retraction.

The underlying tree has two adjacent trivalent vertices and four leaves.
Weights `2` at the centers and `1` at the leaves give

```text
q=2·2²+4·1²-(2·2+4·2·1)=0.                             (2.6)
```

Claim 12 makes its path category representation-infinite, contradicting the
representation-finiteness of `kQ`.  Hence `σ,ρ` cannot both be quiver
loops.

## Canonical implications

- Every residual contour with bitransit common value has an endpoint whose
  first radical parameter factors through another object of the four-object
  relative corner.
- After reversing the argument if necessary, the flexible-row selector may
  work at a target with no quiver loop.
- No full diamond classification or supplementary-arrow census beyond the
  two separated stars is needed for this endpoint choice.
