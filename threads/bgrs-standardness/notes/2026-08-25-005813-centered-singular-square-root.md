Date: 2026-08-25T00:58:13+09:00
Agent: codex
Type: theory and correction

# Centered square-root normalization of the singular cores

## The absorption element need not be a radical generator

Let

```text
x -alpha-> m -beta-> y
```

be a critical singular pair, represented by elements of a normed
multiplicative basis of `A=kL`.  Its product is nonzero in `L` but its ray
product is zero in `P=vec(A)`.  By the defining exceptional clause in ray
composition,

```text
alpha beta belongs to alpha rad A(m,m) beta.
```

Consequently there is a nilpotent endomorphism
`theta in rad A(m,m)` such that

```text
alpha beta = alpha theta beta != 0.                         (1)
```

This is all that the exact finite-difference argument needs.  In a normed
multiplicative basis one may take `theta` to be a basis power of a radical
generator after deleting terms with zero image and rescaling the generator,
but its exponent need not be one.  Thus the earlier notation
`alpha beta=alpha rho beta` is valid only if `rho` denotes the absorbing
radical element, not necessarily the chosen generator of `rad A(m,m)`.

Either one-sided replacement

```text
alpha -> alpha(1-theta),             or
beta  -> (1-theta)beta
```

annihilates the pair exactly.  This works in every characteristic.

Evidence status: **proved/agent**.

## Centering when two is invertible

Assume `2` is invertible in `k`.  Put `R=A(m,m)` and `J=rad R`.  Since `J` is
nilpotent, the nilpotent unit `1-theta` has a unique square root

```text
u in 1+J,                    u^2=1-theta.                    (2)
```

One may construct it without any factorial denominators.  If a solution has
been obtained modulo `J^n`, its error in `J^n/J^(n+1)` is removed by adding
minus one half of that error; modulo the next layer the derivative of the
square map is multiplication by `2`.  Nilpotence terminates the induction.

Now replace both arrows symmetrically:

```text
alpha -> alpha u,                  beta -> u beta.           (3)
```

Then, exactly and not merely to first order,

```text
(alpha u)(u beta)
     = alpha u^2 beta
     = alpha(1-theta)beta
     = 0.                                                       (4)
```

Thus every critical singular pair has a canonical centered normalization in
characteristic different from two.

Distinct critical pairs have no common arrow.  Hence (3) can be performed
simultaneously: each arrow is modified at most once.  A minimal ray-zero path
which is singular contains its unique critical adjacent pair and is therefore
annihilated by (4).  A minimal ray-zero path which is not singular is zero for
every choice of representatives and remains zero.  We obtain, without any
contour classification, arrow representatives annihilating all minimal
ray-zero paths.

Evidence status: **proved/agent**, conditional only on the isolated-critical-
pair claim recorded in the preceding note.

## Why this is a propagation problem of inner units

The two one-sided normalizations and the centered normalization are

```text
left:       (alpha u^2, beta),
centered:   (alpha u,   u beta),
right:      (alpha,     u^2 beta).                           (5)
```

Let an object-inner gauge at `m` act on `f:a->b` by

```text
f -> g_a^(-1) f g_b,
```

with all object units equal to one except `g_m=u^(-1)`.  On the displayed
two-arrow fragment it carries the left pair to the centered pair and the
centered pair to the right pair.  On every other arrow incident with `m` it
necessarily applies the corresponding inverse unit.

This gives a more intrinsic description of the unresolved propagation.
Moving a singular correction from one side of its middle object to the other
is not an arbitrary arrow operation: it is one step of an object-inner unit
gauge.  The spill along stable paths is precisely the requirement to extend
that partial inner gauge consistently to all incident arrows.  A propagation
tree can be gauged from a root.  Only holonomy after returning around a
noncontractible component can obstruct the extension; a side-reversing
return asks for a square root and therefore naturally produces the
characteristic-two boundary.

The last sentence identifies the correct mechanism but is not yet the global
assembly theorem: it remains to prove that every return in a
representation-finite ray category reduces to an ordinary signed holonomy or
to the already isolated bicycle power fold.

## Fundamental-group precision

If `theta` is represented by a radical path `r`, the extra base-category
relation is

```text
alpha beta = alpha r beta.
```

After adjoining formal inverses it kills the class of `r`.  If
`theta=rho^e`, it kills the class of `rho^e`, not automatically the class of
`rho`.  Thus the earlier informal phrase “the critical relation kills the
middle radical loop” must be read as “it kills the absorbing radical path.”
The exponent is exactly the kind of folded winding data which the positive
gauge must retain.

## Canonical implications

- Replace the generator-level formula `alpha beta=alpha rho beta` by the
  exact absorption formula (1) with arbitrary nilpotent `theta`.
- In characteristic different from two, use the centered square-root
  normalization (3) as the preferred singular-path normalization.
- The remaining proof concerns extension and holonomy of partial object-inner
  units along stable contours; singular-pair overlap is already absent.
