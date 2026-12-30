# Endpoint coordinates for the legal automorphism gauge

Date: 2026-08-27T02:02:45+09:00
Agent: codex
Status: proved/agent

## Result

Let `B=kP` be a basic representation-finite standard algebra, with its
standard ray basis.  Choose a radical parameter `r_x` at every nonsemisimple
primitive corner, and for each ordered pair `x≠y` with `B(x,y)≠0` choose:

```text
g_xy = the generator of the full Hom chain B(x,y),
p_xy = one endpoint which controls g_xy.                    (0.1)
```

Every object-fixing ray-preserving automorphism of `B` is uniquely determined
by:

1. one truncated power-series automorphism at each corner; and
2. one unit at the selected port `p_xy` of each `g_xy`.

These endpoint coordinates define an invertible ray-triangular linear map.
They define an algebra automorphism exactly when they satisfy the finite
ordinary multiplication table of `B`.  Hence the legal gauge `G_P` of Claim
16 is an explicitly cut-out subgroup of a product of truncated power-series
and truncated unit groups.

Its tangent equations are the ordinary Leibniz equations.  The pathwise Fox
terms of Claim 11 occur as entries of those equations, but the equations
retain all relation constraints.  A port repeated `q` times contributes the
integer `q`; distinct transported ports contribute ordinary nonzero gains.

## 1. Corner coordinates

Claim 1 gives

```text
B(x,x)≅k[r_x]/(r_x^N_x).                                  (1.1)
```

A ray-preserving automorphism fixes `e_x` and sends the first radical ray to
itself.  Its restriction to `(1.1)` is therefore exactly

```text
r_x ↦ a_x,1 r_x+a_x,2 r_x²+⋯+a_x,N_x−1 r_x^(N_x−1),
a_x,1∈k×.                                                  (1.2)
```

Conversely, every substitution `(1.2)` is an automorphism of the truncated
corner and preserves each of its nonzero power rays.  Truncated
power-series inversion gives its inverse.

## 2. One port coordinate determines a Hom chain

Fix `g=g_xy`.  Suppose, for definiteness, that the target `y` is the chosen
port.  Claim 1 and the port construction give

```text
B(x,y)=gB(y,y),                                            (2.1)
```

with an effective quotient of the corner `(1.1)`.  Up to the annihilator,
the standard ray basis of this Hom space is

```text
g, gr_y, gr_y², … .                                        (2.2)
```

If `ψ` preserves the ray of `g`, then uniquely modulo the annihilator

```text
ψ(g)=g u_xy(r_y),              u_xy(0)∈k×.                 (2.3)
```

Multiplicativity forces

```text
ψ(gr_y^j)=ψ(g)ψ(r_y)^j.                                   (2.4)
```

Thus the corner series `(1.2)` and the single port unit `(2.3)` determine
the image of every ray in `B(x,y)`.  If the source port is selected, the
dual formulas use `u_xy(r_x)g` and powers on the left.

This proves uniqueness of the endpoint data attached to a given
ray-preserving automorphism.

## 3. The finite multiplication equations

Conversely, choose all corner series `(1.2)` and port units `(2.3)`, and
define a linear map `ψ` on the standard ray basis by `(2.4)` and its left
counterpart.  On every Hom chain the matrix is triangular with nonzero
diagonal, so `ψ` is an object-fixing linear automorphism and preserves every
ray.

It belongs to `G_P` exactly when

```text
ψ(b_s b_t)=ψ(b_s)ψ(b_t)                                   (3.1)
```

for all composable standard basis rays.  This is a finite set of polynomial
equations in the truncated coefficients.  It may be reduced to any chosen
finite algebra-generating set—for example the corner parameters and the
selected full Hom generators—but keeping the complete multiplication table
is already exact and finite.

Consequently

```text
G_P ⊂ ∏_x Aut(k[r_x]/r_x^N_x)
       × ∏_(x≠y, B(x,y)≠0) Units(effective port_xy)         (3.2)
```

is precisely the subgroup defined by `(3.1)`.  No path ideal is held fixed
by assumption; all multiplication relations are present in `(3.1)`.

## 4. Tangent system and occurrence coefficients

Linearize at the identity.  The corner and port coordinates become

```text
δ(r_x)=Σ_(i≥1)c_x,i r_x^i,
δ(g_xy)=g_xy Σ_(j≥0)d_xy,j r_y^j                         (4.1)
```

at a target port, with the dual formula at a source port.  Linearizing
`(3.1)` gives

```text
δ(b_s b_t)=δ(b_s)b_t+b_sδ(b_t),                           (4.2)
```

the derivation equations of Claim 16.  Conversely, every endpoint-coordinate
solution of `(4.2)` is a ray-preserving derivation, because the coordinates
already span the tangent space of every ray flag.

Expanding `(4.2)` through a product word gives the usual occurrence sum.  If
one coordinate occurs at distinct transported ports, its terms have the
corresponding nonzero endpoint gains.  If the same corner coordinate occurs
`q` times in a literal power, the `q` equal terms add:

```text
δ(r^q)=Σ_(i=0)^(q−1) r^iδ(r)r^(q−1−i).                    (4.3)
```

For `δ(r)=c r^(d+1)`, commutativity of the corner gives

```text
δ(r^q)=q c r^(q+d).                                       (4.4)
```

Thus the coefficient two at a square is intrinsic to the legal derivation
system.  Unlike the withdrawn free Fox matrix, `(4.2)` simultaneously
imposes every equality and zero product of `B`.

## Limits of the result

Equations `(3.1)` and `(4.2)` give the complete exact group and tangent
interfaces.  This note does not assert that every tangent derivation
integrates in positive characteristic, nor that the orbit criterion of Claim
16 is always solvable.  The remaining campaign theorem must exploit finite
type to reduce the actual group action to integrable port trees and
order-two corner changes.

## Canonical implications

- Legal quotient-basis changes have finite endpoint coordinates.
- Relation preservation is exactly the multiplication system `(3.1)`, with
  tangent system `(4.2)`.
- Port transport and repeated-power coefficients can now be used inside the
  correct gauge rather than in an unconstrained path-substitution space.
