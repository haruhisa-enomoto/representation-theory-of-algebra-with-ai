# Every residual contour value is bitransit

Date: 2026-08-27T07:33:04+09:00
Agent: codex
Status: proved/agent

## Statement

Every residual contour from Claim 62 has bitransit full common ray.

More precisely, orient at a target with first surviving descendant and write
the four-object relative corner as

```text
G=ab=cd:t→x.                                             (0.1)
```

Claims 64--66 supply, after interchanging the arms, a relative return

```text
ρ=λb,                   q=bλ,                             (0.2)
```

where `b` is bitransit and `ρ,q` are the first effective parameters at
`x,y`.  One affine `D̃₅` then forces `G` to be source-controlled as well.
In fact the prefix `a` in `(0.1)` is also bitransit.

The crossed-return branch need not be excluded: it has the same transport
consequence as the ordinary second return.

## 1. The five-entry tree

Pass to the quotient by

```text
ν=Gρ≠0.
```

Use the six occurrence objects

```text
             t --a→ yᶜ --b→ xᵒ
                    ↑
                    λ
                    |
             yᵇ--b→xᶜ←d--zᵇ.                           (1.1)
```

All source paths survive.  Besides the arrows, the nontrivial paths are

```text
G=ab,       ρ=λb,       q=bλ,       dλ,
qb=bρ,      dλb=dρ,                                      (1.2)
```

and they are proper divisors of `ν` through

```text
ν=Gρ=a(qb)=c(dλb)=a q b=c(dλ)b.                         (1.3)
```

Claim 48 gives the quotient guard.

Claim 46 reduces the full typed table to five possible wrong-branch
factorizations.  At the lower fork, `b` and `d` cannot factor through one
another.  At the upper fork, the relative arrow `a` cannot factor through
either maximal path entering along `λ`.  The two remaining possibilities
are exactly

```text
q=bλ=κa                 for some κ:y→t,                  (1.4)

dλ=ma                   for some m:z→t.                  (1.5)
```

If neither held, Claims 38 and 46 would give a Hom-bifunctor retraction onto
the tree `(1.1)`.  Its two centers have weight `2` and its four leaves
weight `1`, so its Tits value is zero.  Claims 12 and 23 contradict the
representation-finiteness of the quotient.  Hence `(1.4)` or `(1.5)`
holds.

## 2. Either branch transports the first source layer

In case `(1.4)`, put `s=aκ:t→t`.  Then

```text
sG=aκab=a q b=abρ=Gρ.                                   (2.1)
```

In case `(1.5)`, put `s=cm:t→t`.  Then

```text
sG=cmab=cdλb=Gρ.                                        (2.2)
```

In either case a nonzero source endoray sends `G` to its first target
descendant.  Write `s=σᵐ`, where `σ` is the first source parameter.  Since
the target controls `G`, write `σG=Gρᵖ` at the first nonzero source action.
Equations `(2.1)`--`(2.2)` give `mp=1`.  Thus `m=p=1`, so the source
action hits the first effective layer and is onto.  The source controls
`G`.

Therefore a target-only residual contour is impossible.  Applying the dual
argument to a source-only contour excludes that case too.  Every residual
common ray `G` is bitransit.

Finally, in both `(2.1)` and `(2.2)` we have `sG=Gρ=a q b`.
Using `G=ab` and cancelling the common nonzero suffix `b` gives

```text
s a=a q.                                                 (2.3)
```

The preceding valuation argument has made `s` the first source parameter,
while `q` is the first target parameter for `a`.  Equation `(2.3)` makes
their two nonzero radical images equal.  Claim 1 says at least one endpoint
map is onto; its radical image therefore generates the effective corner, and
the equal image makes the other map onto as well.  Thus `a` is bitransit.

## Canonical implications

- All ordinary residual contours may be oriented at either endpoint; there
  are no fixed one-way contour rows.
- Every row has one complete relative arm `a,b` across which units transport
  isomorphically.
- The enormous classical crossed-return exclusion is unnecessary for
  multiplicative-basis normalization: both return branches give the same
  bitransit conclusion.
- The remaining global step is the incidence of these bitransit arms, not
  local contour classification.
