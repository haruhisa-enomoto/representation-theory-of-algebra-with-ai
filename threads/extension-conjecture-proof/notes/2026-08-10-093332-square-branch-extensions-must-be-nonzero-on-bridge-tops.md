# Square-branch extensions must be nonzero on bridge tops

Date: 2026-08-10T09:33:32+09:00
Agent: codex
Type: semisimple-top strengthening of the universal corner dichotomy

## Statement

Retain Claim 73's square universal-comparison branch. Put

```text
Gamma=fAf,       U=pAf,       V=fAp,
W=U^(mb) direct-sum P,
0 -> X_T --a--> W --pi--> Z^m -> 0,
Y=Omega_A^M(K_E)f.
```

If the universal tail map `gamma:X_T->Y` extends to a map `h:W->Y`, then
at least one marked component

```text
h_i:U->Y
```

induces a nonzero map on semisimple tops. Equivalently,

```text
h(U^(mb)) is not contained in Y rad(Gamma).               (1)
```

In particular no extension has all marked components in the image of the
reverse-pairing map

```text
theta_Y:Y tensor_Gamma V -> Hom_Gamma(U,Y),
```

because every contraction in `im(theta_Y)` has image in
`Y rad(Gamma)`. Thus Claim 66's “outside the contraction span” alternative
can be sharpened in the square branch to a nonzero map on bridge tops.

## Radical reduction of the identity-cancellation equation

Let

```text
W'=U^(mb) direct-sum P',
G=id_(U^(mb)) direct-sum H:W->W',
j:Y->W'.
```

Claim 73 gives, for every extension `h`, a map `t:Z^m->W'` satisfying

```text
jh-G=t pi.                                                (2)
```

Assume contrary to (1) that `h(U^(mb))` lies in
`Y rad(Gamma)`. Since `j(Y rad(Gamma))` lies in
`W' rad(Gamma)`, restriction of (2) to the marked summand and reduction
modulo `W' rad(Gamma)` gives

```text
0 = inclusion_U + bar(t) bar(pi_U).                       (3)
```

Project (3) to the `U^(mb)` summand of `W'`. If
`s:Z^m->U^(mb)` is the corresponding component of `t`, then

```text
(id+s pi_U)(U^(mb)) subset U^(mb) rad(Gamma).             (4)
```

Therefore `s pi_U` induces `-id` on the semisimple top of `U^(mb)`.
Nakayama's lemma makes `s pi_U` an automorphism, so `pi_U` is a split
monomorphism.

## Split cancellation contradicts stable survival

Choose a retraction of `pi_U` and decompose

```text
Z^m=pi_U(U^(mb)) direct-sum Z'.                           (5)
```

An elementary source automorphism removes the first component of
`pi|P`, putting the final sequence into the form

```text
pi=id_(U^(mb)) direct-sum pi':U^(mb) direct-sum P
                              -> U^(mb) direct-sum Z'.    (6)
```

Hence `X_T=ker(pi)` embeds entirely in the projective `Gamma`-module `P`.
For any extension `h`, the equality `gamma=ha` then factors `gamma` through
`P`. This contradicts Claim 65, which proves that the universal tail map is
nonzero even modulo `Gamma`-projective factorizations and bridge
contractions. The assumption (1) is impossible.

Finally, if `y in Y`, `v in V`, and `u in U`, then

```text
vu in fApAf subset f rad(A)^2 f subset rad(Gamma),
```

so `theta_Y(y tensor v)(u)=y(vu)` belongs to `Y rad(Gamma)`. This proves
the last assertion.

## Boundary exposed

The square branch now forces a visible simple-head map across the outgoing
bridge whenever the corner `Ext^1` obstruction vanishes. The remaining
problem is no longer arbitrary failure of reverse-pairing surjectivity: it
is the existence of a map `U->Y` which survives on semisimple tops.

A closing argument must combine this outgoing top witness with the
opposite-side universal comparison or with the actual prefix differentials
to create a marked return. A top witness alone does not determine a return
path through the nonconvex corner.

## Canonical implications

- In the square branch, an extendable universal tail comparison has a
  marked bridge component nonzero on tops.
- Reverse Morita contractions are radical maps and cannot supply that
  component.
- If all marked components were radical, the final `U^(mb)` block would
  cancel and the tail comparison would become corner-projectively trivial.
