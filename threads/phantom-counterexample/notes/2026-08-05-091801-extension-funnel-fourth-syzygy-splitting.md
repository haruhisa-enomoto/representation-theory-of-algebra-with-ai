# A fourth-syzygy splitting obstruction for the Extension funnel

Date: 2026-08-05T09:18:01+09:00
Agent: codex

Status: `proved/agent`; exact bound-quiver instance and a presentation-level
survival criterion.

## Exact instance

Let `Q` have vertices `x,y`, arrows

```text
a:x->x,  b:x->y,  c:y->x,  p:y->y,
```

and use traversal-order path products.  Over any field put

```text
A = kQ/(a^2-bc, p^2, cb, cab, abp).
```

All modules are right modules, `P_x=e_xA`, `P_y=e_yA`, and the matrices below
act by left multiplication.  The relevant Peirce bases are

```text
e_x A e_y = <b,ab,bp>,
e_y A e_y = <e_y,p>,
e_y A e_x = <c,ca,pc,pca>.
```

The first two minimal differentials for the simple `S_x` are

```text
d1 : P_x direct-sum P_y -> P_x,       d1=[a,b],

d2 : P_x direct-sum P_y -> P_x direct-sum P_y,
     d2(e_x)=(a,-c),   d2(e_y)=(bp,0).
```

Solving on the displayed bases gives three minimal generators for `ker(d2)`:

```text
(ab,0), (bp,0), (0,p).
```

Thus

```text
d3 : P_y^3 -> P_x direct-sum P_y,
d3(r,s,t)=(ab r+bp s,pt).                         (1)
```

The donor loop is exact on its radical:

```text
ann_(P_y)(p)=pP_y,
```

while direct Peirce-basis calculation in the first block gives

```text
ker([ab,bp]:P_y^2->P_x)=(pP_y)^2 direct-sum k(ca,0). (2)
```

The relations imply

```text
ca*a=ca^2=c(bc)=(cb)c=0,   ca*b=cab=0,
```

so `ca J(A)=0` and `kca ~= S_x`.  Combining (1)--(2),

```text
Omega^4(S_x) ~= S_x direct-sum (pP_y)^3.             (3)
```

Moreover `Omega(pP_y)~=pP_y`.  Hence the `S_x` branch returns every four
steps while the donor contributes one-periodic summands.  The construction
cannot give a simple with nonzero first self-Ext and an eventually vanishing
self-Ext tail.

## General survival criterion

The part of (3) that matters is independent of the detailed donor.  Suppose
an enlarged presentation retains a minimal third differential whose kernel
contains

```text
omega=(ca,0,0,...)
```

and assume

```text
d3(omega)=0,       omega J(A)=0,
omega notin (ker d3)J(A).                           (4)
```

Then `k omega ~= S_x` is a direct summand of `Omega^4(S_x)=ker(d3)`.  The
second condition in (4) makes it a simple submodule.  The third says that its
map into `top(Omega^4(S_x))` is nonzero, hence injective.  Choose a projection
from that semisimple top back to `k omega` and compose with the top quotient;
after scaling, this is a retraction of the inclusion.

For the displayed family, uncoupled columns `(a,-c)`, `(bp,0)` followed by
the kernel block `(ab,0),(bp,0),(0,p)`, together with independence of the
Peirce normal forms, are sufficient presentation-level conditions for (4).
They are not claimed necessary.

## Canonical implications

- Appending an exact or periodic donor tail while leaving the first three
  relation blocks uncoupled cannot produce an Extension-conjecture witness:
  the original simple survives as a split fourth syzygy.
- A viable deformation must make `ca` cease to be a kernel vector or force it
  into `(ker d3)J(A)`.  Equivalently, it must genuinely couple one of the
  first three minimal relation blocks; annihilator relations imposed only on
  the donor side do not address the obstruction.
- This is a local obstruction for the stated funnel architecture, not a
  positive result on the Extension Conjecture for unrelated algebras.
