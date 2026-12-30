# Simultaneous cubic/quartic ceiling equality forces a cyclic core

Date: 2026-07-30T00:23:13+09:00

Agent: codex, with proof development by `next_rank2_theory_2` and an
independent audit by `tensor_ceiling_proof_audit`

Status: proved/agent; the stated `GF(2)` D29/G6 impact is
verified-computationally

## Outcome

Let `X,Y` be finite-dimensional vector spaces over a field, with `dim Y=2`.
Suppose

```text
A <= X tensor Y,                 dim A<=3,
C <= Y tensor X,                 A intersect tau(C)=0,
E <= (A tensor X) intersect (X tensor C),       dim E=2,
F <= (C tensor Y) intersect (Y tensor A),       dim F=2.
```

Put

```text
W0=(E tensor Y) intersect (X tensor F),
W1=(F tensor X) intersect (Y tensor E).
```

If `dim W0=dim W1=2`, then, after extending scalars to an algebraic closure,
there are two-planes `X0<=X` and bases `x0,x1` of `X0` and `y0,y1` of `Y`
such that

```text
E=<x0 y0 x1, x1 y1 x0>,
F=<y0 x1 y1, y1 x0 y0>,
W0=<x0 y0 x1 y1, x1 y1 x0 y0>.
```

The start-one spaces are obtained by one-step cyclic rotation. Thus, over
the original field,

```text
rho(W1)=W0,
rho^2(W0)=W0,
dim(W0 intersect Fix(rho^2))=1.
```

Every later full `(2,2)` child reproduces the same two-state cyclic core.
At the first proper child, Claim 51's complete transition table applies:

```text
one side zero     => next universal pair (0,0);
(1,1)             => next universal total <=1;
(2,1) or (1,2)    => next universal pair <=(1,1);
(2,1)->(1,1)      => following universal pair <=(1,0);
(1,2)->(1,1)      => following universal pair <=(0,1).
```

In particular every proper child forces zero three degrees later; a `(1,1)`
child forces zero two degrees later.

## Proof

Extend scalars to an algebraic closure. Tensor products, intersections,
rotation, and fixed-space dimensions commute with this faithfully flat
extension.

Claim 52's rectangular-child calculation shows that neither `E` nor `F`
can be rectangular: for two-dimensional children, a rectangular
realization gives, up to source reversal,

```text
dim W0=2s,             dim W1<=2-s.
```

This is incompatible with both quartic dimensions being two.

View the projective line `P(W0)` in `P(E tensor Y)=P^3`. Relative to the
Segre quadric it is a ruling, tangent, or secant.

### Rulings

If `W0=E tensor k y`, a first-`X` contraction injective on `E` produces a
two-dimensional rectangle in `F`. Such a contraction exists because the
rank-one operator-space alternative would otherwise make `E` rectangular.
If `W0=k e tensor Y`, any first contraction nonzero on `e` gives the same
contradiction. Thus neither ruling occurs.

### Tangent

Choose tangent coordinates

```text
W0=<e0 y0, e0 y1+e1 y0>.
```

The inclusion in `X tensor F`, together with nonrectangularity, forces

```text
e0=x0 c0,
e1=x0 c1+x1 c0,
F=<c0 y0,c0 y1+c1 y0>,                         (1)
```

with both displayed pairs independent. If `c0` has tensor rank two,
quadratic compatibility puts

```text
x0 tensor Y + R(c0) tensor y0 <= A.
```

The bound `dim A<=3` first forces equality with this three-space and
`x0 in R(c0)`. The second tensor in (1) then puts `x1 tensor Y` in the same
space, contradicting independence of `x0,x1`.

Hence `c0=z tensor u` is pure. If `x0` is proportional to `u`, or `z` to
`y0`, then `tau(c0)` already lies in `A`. Otherwise take `z=y1` and write

```text
c1=y1 tensor u1+y0 tensor v.
```

The four relevant contractions lie in `A`:

```text
a=x0 y1,        b=u y0,
d=u y1+u1 y0,   e=v y0.
```

The first three are independent and span `A`. Their intersection with
`X tensor k y0` is `k b`, so `v=gamma u`. A remaining contraction from
(1), compared in the basis `a,b,d`, gives `u1=s x0+t u`. Therefore

```text
0 != tau(c1)-t tau(c0)=s a+gamma b
     in A intersect tau(C),
```

contradicting transversality. The tangent case is impossible in every
characteristic.

### Secant

Choose

```text
W0=<e0 y0,e1 y1>.
```

The independent final factors and `dim F=2` force

```text
e_i=x_i c_i,        F=<c0 y0,c1 y1>,              (2)
```

with `x0,x1` and `c0,c1` independent. Each `c_i` is pure. Indeed, a
rank-two `c_i` would force

```text
A=x_i tensor Y+R(c_i) tensor y_i,
```

and the two boundary inclusions for the other index would put a nonzero
`tau(c_j)` in `A`.

Write `c_i=z_i tensor u_i`. The two planes

```text
A_E=<x0 z0,x1 z1>,       A_F=<u0 y0,u1 y1>
```

lie in `A`. A first-`Y` contraction nonzero on both `z_i` maps `F`
injectively onto `A_F`; applying it to `W1` and using the other boundary
inclusion gives `A_E<=A_F`. Hence the two planes are equal. Their common
projective line is not a Segre ruling, so its two displayed rank-one pairs
must match. The uncrossed matching puts `tau(c_i)` in `A`; transversality
forces the crossed matching. Substitution in (2) gives the announced cyclic
normal form.

The two evident start-one words span `W1`; rotation maps them onto the two
basis words of `W0`, while half-rotation exchanges those words. This proves
the rotation and fixed-line assertions and descends them to the original
field.

Finally, both outer `X` positions of every later overlap are confined to
`X0`. In the displayed basis, intersecting the four possible one-letter
extensions from each side leaves exactly the two cyclic words of the next
length. Thus a full child reproduces the full core. At the first proper
child the word-matching problem is literally Claim 51's two-state
calculation, proving the transition table.

## Profile consequence and exact impact

For a finite-global-dimension rank-two profile, Claim 45 supplies quadratic
transversality. Orient so that the second arrow direction has dimension two.
If

```text
h2(0)<=3,       h3=(2,2),       h4=(2,2),
```

then the actual cubic and quartic children have dimension two. Claim 52 gives
both universal quartic dimensions at least two and their sum at most four,
so they are exactly `(2,2)`. The theorem applies even when the other arrow
direction has dimension greater than two.

On the exact post-cyclic-defect D29/G6 residual, four profiles meet the
hypotheses:

```text
D29-S043-(4,2)-P211   ... (2,2),(2,2),(2,1),(2,1),(2,0)
D29-S047-(5,2)-P161   ... (2,2),(2,2),(2,1),(2,1),(1,0)
D29-S047-(5,2)-P388   ... (2,2),(2,2),(2,1),(1,1),(1,0)
D29-S051-(6,2)-P233   ... (2,2),(2,2),(1,1),(1,1),(1,0)
```

The transition closes P211, P161, and P233. P388 survives sharply through

```text
(2,1)->(1,1)->(1,0).
```

The exact residual therefore changes from `92` to `89`. The maintained
verification record is
[`rank-two-tensor-ceiling-cyclic-core.md`](../../../results/cartan-determinant-counterexample/rank-two-tensor-ceiling-cyclic-core.md).

## Canonical implications

- Strengthen Claim 51 by adding the arbitrary-`X`, two-dimensional-`Y`
  ceiling-equality normal form and its shifted transition.
- Integrate the constant-time profile certificate into Route 1.
- Set the current exact D29/G6 Route-1 residual to `89`.
