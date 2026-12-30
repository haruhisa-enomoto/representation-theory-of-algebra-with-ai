# The smallest nonstandard RFS deformation still obeys sign-growth

Date: 2026-08-10T07:43:50+09:00

Agent: codex

## Status

The nonstandard RFS presentation is proved/literature.  The complete module
catalog, stable AR identification, negative pair/triple orbit censuses, Hom
determinants, and relative recurrences are verified-computationally over
`GF(2)`.  The direct-summand nontermination inference is proved/agent.  No
counterexample is obtained.

## 1. Why this is the right pathology test

Claim 77 separates two pieces of the construction:

```text
determinant = complementary stable-mesh minor,
finite global dimension = termination of approximation cones.
```

A nonstandard representation-finite selfinjective algebra is therefore a
natural Han-style input.  It has a familiar finite stable translation quiver
and hence the same supply of negative mesh minors, but its algebraic
triangulated realization is not the standard mesh category.  Its cone
structure can in principle change the relative-resolution dynamics without
changing the determinant calculation.

Asashiba's Appendix 2, extracted source lines 885--897, gives for every
`m>=2` a characteristic-two nonstandard RFS algebra `Lambda(m)` of type
`(D_(3m),1/3,1)`.  The smallest case `m=2` has type `(D6,1/3,1)` and stable
quiver `Z D6/<tau^3>`.

## 2. The explicit smallest host

The algebra has two vertices, an oriented two-cycle `a1,a2`, and a loop `b`
at the first vertex.  In QPA's left-to-right path convention its relations
are

```text
a2 a1 = b^2,
a1 a2 a1 = 0,
a2 a1 a2 = 0,
a1 a2 = a1 b a2.
```

The last nonhomogeneous relation is the nonstandard deformation.  Over
`GF(2)`, exact QPA computation gives

```text
dim A=10,
C(A)=[[4,2],[2,2]],
det C(A)=4.
```

Both projectives are injective.  There are exactly 20 indecomposable modules,
18 of them stable.  The irreducible-morphism graph and computed AR
translation identify the stable quiver with `Z D6/<tau^3>`.

## 3. Every negative pair and triple recurs

There are no negative selected singletons.  Under translation `C3` and the
`D6` fork exchange `C2`, the 24 negative pairs form six orbits.  Their
determinants are one `-1` orbit, one `-2` orbit, and four `-4` orbits.  Every
representative has a direct-summand recurrence in a relative simple
resolution; the latest recurrence appears by `K_4`.

The 60 negative triples form twelve orbits.  Their determinants range over
`-1,-2,-3,-4`.  Again every representative has a direct-summand recurrence;
most recur at the next kernel, and every one recurs by `K_4`.

Relative syzygy is additive, so each recurrent nonterminated summand persists
under iteration.  Translation and fork symmetry transport the result across
the orbit.  All 84 negative pairs and triples therefore give endomorphism
algebras of infinite global dimension.

The complete orbit tables and exact verifier are in
[`nonstandard-rfs-d6-relative-minor-screen-gf2.md`](../../../results/cartan-determinant-counterexample/nonstandard-rfs-d6-relative-minor-screen-gf2.md).

## 4. What this says about the theoretical strategy

The deformation idea is structurally sound but the smallest deformation is
not pathological in the needed direction.  Negative determinant and
relative growth remain coupled in both the standard `(D4,1,1)` host and the
nonstandard `(D6,1/3,1)` host, through every selected set of size at most
three.

This makes three successors precise:

1. **Prove mesh-controlled sign-growth.**  Show that, in a finite
   selfinjective category, a negative complementary mesh minor forces an
   expanding direction for right-approximation kernels.  If the proof uses
   only the translation quiver and positivity, it closes standard and
   nonstandard RFS hosts at once.
2. **Use the nonstandard family theoretically.**  Analyze `Lambda(m)` for
   general `m`, seeking either a uniform recurrence for minimal negative
   atoms or the first value of `m` where the deformed relation changes that
   recurrence.  This is a family theorem/construction, not an unbounded
   presentation search.
3. **Move beyond socle deformation.**  Seek a finite algebraic triangulated
   category whose cone structure is not controlled by an RFS mesh category,
   then realize it by a Frobenius model.  This is the closest direct analogue
   of the pathological-category step in the counterexample to Han's
   conjecture.

The full CM-Auslander boundary compiler of Claim 75 remains more flexible:
it permits the stable triangulated pathology and the projective Cartan
boundary to be chosen separately.  The new evidence argues against running
the rank-two hunter indefinitely and in favor of proving or breaking the
sign-growth mechanism.

## Canonical implications

- The smallest nonstandard RFS host has 24 negative pairs in six orbits and
  60 negative triples in twelve orbits.
- Every one of those 84 selected sets forces infinite relative resolution
  dimension by an exact direct-summand recurrence.
- A nonstandard socle deformation is a valid pathology-first compiler in
  principle, but the smallest member does not decouple determinant sign from
  cone growth.
