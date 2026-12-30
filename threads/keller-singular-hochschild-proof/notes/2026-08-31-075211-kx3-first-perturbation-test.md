# First perturbation test for `k[x]/(x^3)`

Date: 2026-08-31T07:52:11+09:00
Agent: codex

## Scope and verdict

This note carries out the first chain-level test proposed after the audit of
the twisted canonical-action argument.  Take

```text
Lambda = k[x]/(x^3),    E = k,    J = k a direct-sum k b,
a=x,                    b=x^2,    mu(a,a)=b,
```

with every other product of basis elements of `J` equal to zero.  The test is
bounded: it determines the dg correction to the Chen--Li--Wang two-term
Leavitt bimodule resolution and the effect of that correction on the
bar-to-small projection.  It does not construct the reverse dg contraction.

The outcome is positive but not a proof of claim 4.  The small differential
does require a nonzero correction, so the untwisted resolution cannot simply
be reused.  There is nevertheless an explicit correction compatible with
the universal derivation, and the original projection from the normalized bar
resolution remains a dg map.  Moreover, every higher formal perturbation term
in that projection vanishes for arity reasons.  The remaining issue is the
reverse contraction, or an alternative proof that the small dg bimodule is
dg-projective enough to compute Hochschild cochains.

All identities below are direct calculations in the dg Leavitt algebra and
have status `proved/agent` for this example.

## 1. The dg Leavitt algebra

Write `alpha=a^vee` and `beta=b^vee`.  Their degrees are

```text
|a|=|b|=-1,       |alpha|=|beta|=1.
```

The Leavitt relations are

```text
a alpha=1,   a beta=0,   b alpha=0,   b beta=1,
alpha a+beta b=1.
```

The multiplication `mu(a,a)=b` gives the CKWW differential

```text
partial(alpha)=0,        partial(beta)=alpha^2,
partial(a)=alpha b,      partial(b)=0.
```

Indeed, `partial_+(beta)=alpha tensor alpha`, while
`partial_-(a)=alpha tensor b`; all other values of `partial_+` and
`partial_-` on the chosen basis vanish.  These formulas satisfy the graded
Leibniz rule and preserve the displayed Leavitt relations.

## 2. The correction to the small resolution

Let

```text
u = 1 tensor s1 tensor 1 in P_1,     |u|=-1,
v = 1 tensor 1 tensor 1  in P_0,     |v|=0.
```

The untwisted horizontal differential and universal derivation are

```text
d_h(u)=v-alpha v a-beta v b,
D(a)=-a u,       D(b)=-b u,
D(alpha)=-u alpha,       D(beta)=-u beta.
```

Let `nabla` denote the desired internal differential on `P_1`, extending the
internal differential on the two outer copies of the Leavitt algebra, and put
`t=nabla(u)`.  Requiring the degree `-1` derivation `D` to be a chain map is

```text
nabla D(z) = -D partial(z).
```

On `a,b,alpha,beta`, respectively, this condition reduces to

```text
a t=u alpha b,      b t=0,      t alpha=0,      t beta=alpha u alpha.
```

All four identities are solved by

```text
t = alpha u alpha b.                                      (2.1)
```

This term is nonzero: `a alpha=1` shows `alpha` is nonzero, while
`(alpha b) beta=alpha` shows `alpha b` is nonzero, and over `E=k` the term is
the corresponding nonzero pure tensor in `P_1`.

For example,

```text
nabla(-a u)=-alpha b u+a t
           =-alpha b u+u alpha b
           =-D(alpha b),
```

and

```text
nabla(-u beta)=-t beta+u alpha^2
              =-alpha u alpha+u alpha^2
              =-D(alpha^2).
```

The remaining two generator checks use `b alpha=0`.

This connection term is itself integrable:

```text
nabla^2(u)=-alpha t alpha b=0.
```

It also anticommutes with the horizontal differential.  On the generator,

```text
nabla d_h(u)= alpha v alpha b-alpha^2 v b,
d_h nabla(u)=-alpha v alpha b+alpha^2 v b.
```

Thus `d_P=nabla+d_h` squares to zero.  The underlying graded augmented
two-term sequence is the Chen--Li--Wang exact sequence, since the underlying
graded Leavitt algebra has not changed.  After desuspending `P_1`, the
calculation above says that this is a short exact sequence of complexes.
Consequently its totalization `P -> L_mu` is a quasi-isomorphism.  This last
statement does not imply that `P` is dg-projective.

## 3. The bar projection does not change

Retain the Chen--Li--Wang projection

```text
pi_0(l tensor r)=l v r,
pi_1(l tensor s z tensor r)=l D(z)r,
pi_q=0 for q>1.
```

Compatibility with the external bar differential is unchanged.  Compatibility
with the internal differential is exactly the identity
`nabla D=-D partial` checked above.  Since the internal bar differential
preserves arity, the checks in arities zero and one prove that

```text
pi: Bar_E(L_mu) -> P
```

is a morphism of dg bimodules.

The first homological-perturbation calculation gives the same answer.  The
untwisted inclusion sends

```text
iota_0(u)=-alpha tensor s a-beta tensor s b.
```

If `delta` is the internal bar differential, then

```text
delta iota_0(u)
  =-alpha tensor s(alpha b)-alpha^2 tensor s b,
pi delta iota_0(u)
  =alpha u alpha b=t.
```

Thus the transferred first correction is precisely (2.1).  The
Chen--Li--Wang homotopy is zero on bar arity zero and raises every positive
bar arity by one.  The internal perturbation preserves bar arity, whereas
`pi` kills every arity greater than one.  Hence

```text
pi delta h=0.
```

Term by term, every positive-order correction to the projection in the
formal homological-perturbation series vanishes.  Whenever that series is
defined, its perturbed projection is therefore exactly the original `pi`,
and its transferred small differential has no correction beyond (2.1).

## 4. What remains open

The same arity observation does not make the perturbed inclusion or homotopy
finite.  Their corrections contain alternating occurrences of the internal
differential and `h`; the latter raises arity.  No local nilpotence or
completion argument has been established that makes the resulting infinite
series a map into the direct-sum normalized bar resolution.

Equivalently, the calculation gives a small dg bimodule `P`, a
quasi-isomorphism `P -> L_mu`, and an unchanged dg map
`pi:Bar_E(L_mu)->P`, but it does not yet show that `P` is dg-projective or
that `pi` has a dg homotopy inverse.  That is exactly the additional input
needed to transport the square-zero cochain homotopy and identify the
primitive-twisted linear coefficient with Keller's canonical tensor action.

## Canonical implications

- Claim 4 remains `open`.
- The unchanged-resolution shortcut is false even for `k[x]/(x^3)`: the
  connection term `alpha u alpha b` is necessary.
- The test does not force a change to the graded formula for `F_1^mu`.
  The bar projection representing that formula survives unchanged, and all
  its higher formal perturbation corrections vanish.
- The next proof attempt should focus on the reverse contraction or on
  dg-projectivity of the corrected small bimodule, rather than on modifying
  the linear comparison map.
