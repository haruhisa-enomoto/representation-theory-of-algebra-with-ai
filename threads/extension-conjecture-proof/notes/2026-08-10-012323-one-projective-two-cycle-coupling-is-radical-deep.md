# One-projective two-cycle coupling is necessarily radical-deep

Date: 2026-08-10T01:23:23+09:00
Agent: codex
Type: proof and exact finite Morita-context exclusion

## Statement

Let `k` be a field and `d>=2`. Put

```text
B=k[t]/(t^d),                 R=k[a]/(a^(2d)).             (1)
```

Let `Lambda` be the radical-square-zero oriented two-cycle

```text
1 --alpha--> 2 --beta--> 1,
alpha beta=beta alpha=0,
```

and set `Gamma=B tensor_k Lambda`. Denote by `S_1^r` the right simple at
vertex 1 and by `S_2^l` the left simple at vertex 2. Consider

```text
M=B tensor S_1^r,       P=B tensor e_2 Lambda,
U=M direct-sum P,       V=B tensor S_2^l.                 (2)
```

Choose generators `m,p,v` of `M,P,V`, respectively. Suppose that (1)--(2)
are the corners and bridge modules of a Morita context

```text
A_0=[ R  U ; V  Gamma ]
```

whose forward pairing is the injective map

```text
phi:U tensor_Gamma V -> R,
phi(p t^i,v)=a^(d+i)                         (0<=i<d),    (3)
```

and whose induced quotient actions are the regular `B` actions: on
`Tor_1^Gamma(U,V)~=B`, the left and right actions of `a` are both
multiplication by `t`. Let

```text
psi:V tensor_R U -> Gamma                                  (4)
```

be any reverse pairing compatible with the Morita-context identities.
Then there is `s(t) in B` such that

```text
psi(v,m)=d s(t)t^(d-1) beta.                              (5)
```

In particular the induced negative-cohomology multiplication in the
idempotent derived quotient satisfies

```text
H^(-2) tensor_B H^(-2) -> H^(-4),
image subseteq t^(d-1) H^(-4).                            (6)
```

It is never an isomorphism. Hence no Morita context with the fixed
one-projective alternating bridge packet (1)--(3), for any choice of
reverse pairing, has the Pagoda derived quotient `H(Q)=B[eta]`.

For `d=2`, this strictly strengthens the boundary in claim 42. That claim
used `psi=0`; the present result says that every compatible attempt to turn
on the reverse junction is `t`-divisible and therefore still cannot make
the square of the periodic class into a generator.

## The right-module endomorphism calculation

The relevant `Gamma`-Hom spaces are

```text
End_Gamma(M)=B,                 End_Gamma(P)=B,
Hom_Gamma(P,M)=0,
Hom_Gamma(M,P)=B beta.                                  (7)
```

Here the last space sends `m` to `p beta s(t)`. Let `L` be left
multiplication by `a` on the right `Gamma`-module `U`.

Since `Hom_Gamma(P,M)=0`, the projective summand `P` is `L`-stable. Write
`L(p)=p w(t)`. Left `R`-linearity of (3) gives

```text
a^(d+1)=a phi(p,v)=phi(L(p),v)=a^d w(a).
```

Multiplication by `a^d` identifies `B` with the ideal `(a^d)` of `R`, so
`w(t)=t`. The prescribed regular left `B` action on bridge Tor says that
the `M`-component of `L(m)` is `mt`. Equation (7) therefore leaves exactly
one possible correction:

```text
L(p)=pt,
L(m)=mt+p beta s(t)                                      (8)
```

for some `s(t) in B`.

The diagonal action `t` and the off-diagonal correction in (8) commute.
Since `t^d=0`, the binomial calculation has only the terms containing the
correction exactly once:

```text
L^d(m)=d p beta s(t)t^(d-1).                             (9)
```

This is the derivative of the loop-power relation inside the finite
projective correction.

## Associativity forces a nonunit reverse junction

Support at the two complementary vertices gives

```text
psi(v,m)=g(t) beta
```

for a unique `g(t) in B`. Apply the first Morita-context identity to
`p,v,m`. By (3), (8), and (9),

```text
p psi(v,m)=phi(p,v)m=a^d m=L^d(m)
          =d p beta s(t)t^(d-1).
```

The map `B beta -> P`, `g beta |-> p g beta`, is injective. Consequently

```text
g(t)=d s(t)t^(d-1),
```

which proves (5). Notice that the conclusion only becomes stronger when
the characteristic divides `d`.

## The product on bridge Tor

In the normalized relative-bar model, the class

```text
h=[m tensor alpha tensor v]
```

is a regular `B`-generator of

```text
H^(-2)(Q)~=Tor_1^Gamma(M,V)~=B.
```

The square is formed by the reverse Morita junction:

```text
h^2
 = [m tensor alpha tensor psi(v,m) tensor alpha tensor v]
 = d s(t)t^(d-1)
      [m tensor alpha tensor beta tensor alpha tensor v]. (10)
```

The last displayed bar word is a regular `B`-generator of
`Tor_3^Gamma(M,V)~=H^(-4)(Q)`. This is the usual alternating resolution
of the two simples over the radical-square-zero cycle, with the external
`B` factor carried unchanged. Equation (10) proves (6).

In the Pagoda normal form of claim 40, multiplication sends
`eta tensor eta` to the regular generator `eta^2`; equivalently the map
`H^(-2) tensor_B H^(-2) -> H^(-4)` is an isomorphism. Multiplication by
an element of `(t^(d-1))` cannot be an isomorphism of the local regular
module `B`. Thus the fixed finite boundary model cannot be repaired by a
reverse pairing.

## Boundary exposed

Claims 41--43 left open the possibility that the elementary alternating
two-cycle and the forward loop-power factorization might simply be placed
in the same complementary block. The calculation above excludes the
minimal such overlap. With one projective correction, the same parameter
`t` controls both the stable loop action and the projective lift. Taking the
`d`-th power differentiates the relation and forces the reverse junction
into the socle `(t^(d-1))`, whereas Pagoda needs a unit junction.

A surviving finite realization must therefore change at least one of the
following features: it must use a more complicated periodic corner than the
radical-square-zero two-cycle, more than one interacting projective
correction, or a forward ideal more complicated than the regular square-zero
extension `(a^d) subset k[a]/(a^(2d))`. The derivative identity (9) is the
appropriate test for the next stratum.

## Canonical implications

- The one-projective same-block repair of claim 42 cannot realize Pagoda,
  even with an arbitrary compatible reverse pairing.
- Morita associativity forces the reverse junction into the socle of `B`,
  so the first polynomial product already fails.
- Any minimal finite Pagoda realization must use a genuinely more complex
  projective correction or periodic complementary block.
