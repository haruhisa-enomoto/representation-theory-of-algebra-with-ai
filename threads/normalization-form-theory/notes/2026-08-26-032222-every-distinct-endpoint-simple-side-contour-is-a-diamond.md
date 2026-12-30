# Every distinct-endpoint simple-side contour is a diamond

Date: 2026-08-26T03:22:22+09:00
Agent: codex
Status: proved/agent

## Result

Let `P=ray(A)` for a basic finite-dimensional representation-finite algebra
over an algebraically closed field.  Let `(v,w)` be a nondeep essential
contour with distinct endpoints, and suppose one side is BGRS-simple.  Then
both sides have length two.  Writing

```text
v=ab,             w=gd
```

with interior vertices `y,z`, the full four-object category on
`t,y,z,x` has exactly the quiver and relations

```text
t --a--> y --b--> x,          t --g--> z --d--> x,
x --lambda--> y --kappa--> t,

lambda kappa=0,          ab=gd,          b lambda=kappa a.  (156.1)
```

Thus every distinct-endpoint contour in the simple-side locus is an exact
clean diamond, in arbitrary characteristic.

## Proof

Claim 48 makes the second side simple as well, and claim 41 makes the two
sides internally disjoint.  Choose one interior occurrence on each side and
contract the linear subpaths on the four resulting arms.  Simplicity makes
those four segments the full relative arrows of their Hom spaces: a proper
factorization through another selected object would be a proper
interlacement or a common interior point.  Nondeepness supplies the first
surviving endpoint descendant of the common value.  Hence this relative
four-object corner satisfies the clean-window hypotheses used in claims
49--55, or their opposite-category versions.

Claim 55 therefore gives `(156.1)` in every such cross-section.  In
particular the two reverse arrows are forced full arrows and there are no
supplementary arrows.  Consequently overlapping cross-sections cannot switch
which contour arm carries a return: on an overlap, uniqueness of the full
relative Hom generator identifies the reverse arrows, while a switch would
be a supplementary arrow forbidden by claim 55.

Suppose now that one contour arm had two successive interior vertices.  If
they lie on the directed arm, the two overlapping clean windows produce the
explicit residue `K1` of claim 47; if they lie on the returning arm, they
produce `K2`.  Claim 47 gives an integral Hom retraction from an
eight-occurrence isotropic category into `K1`, and from affine `D~5` into
`K2`.  Both residues are representation-infinite, a contradiction.

Thus neither arm has more than one interior vertex.  Essentiality rules out
an arm of length one, so both have length two.  There is now only one
four-object cross-section, and claim 55 gives its complete quiver and
relations `(156.1)`.

## Scope and comparison

This is the distinct-endpoint simple-side structure theorem corresponding to
the local content of BGRS Theorem 7.5.  No BGRS contour, diamond, or
multiplicative-basis conclusion is imported.  Its inputs were proved in the
campaign:

- endpoint-power exclusion gives the second simple side (claim 48);
- common-cut control gives internal disjointness (claim 41);
- the clean four-object category is reconstructed in claims 49--55; and
- the two possible long-arm overlaps have exact certificates (claim 47).

## Canonical implications

- The simple-side locus no longer contains a local classification gap.
- The remaining nondeep carriers are the completed folded returns, the
  normalized unramified bridge paths, and these exact diamonds.
- The next task is the interaction/disjointness and simultaneous
  normalization of diamonds with those already normalized carriers.
