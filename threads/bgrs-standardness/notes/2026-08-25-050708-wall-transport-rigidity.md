Date: 2026-08-25T05:07:08+09:00
Agent: codex
Type: theory

# A surviving critical correction cannot jump contour branches

## Stable paths evaluate identically in the base category

Let `A=kL` come from a normed multiplicative basis and let `P=vec(A)`.  If
`p` is a stable irreducible path with ray product `s` in `P`, then its product
in the base category `L` is the unique basis morphism indexed by `s`.
Indeed the product in `L` is nonzero, and by definition its ray is the product
of the arrow rays in `P`; the morphism sets of `L` and `P` are identified.
Consequently, if `(p,q)` is a stable contour, then

```text
product_L(p)=product_L(q).                                 (1)
```

This elementary fact is stronger than proportionality and is the point of
using a *normed* multiplicative base.

## Wall-transport rigidity lemma

### Lemma

Let `lambda alpha` be a critical pair, written so that `alpha` is its second
arrow.  Write

```text
p=alpha p_1
```

and let `q` be a stable path with the same ray product as `p`.  Assume that
the singular lower product survives the whole right context:

```text
product_L(lambda p) != 0.                                  (2)
```

Then `q` begins with the same arrow `alpha`.

The dual statement holds at the terminal arrow: if `alpha lambda` is a
critical pair, `p=p_1 alpha`, and `product_L(p lambda)!=0`, every stable path
equipollent to `p` ends in `alpha`.

### Proof

By (1), equation (2) gives

```text
product_L(lambda q)=product_L(lambda p)!=0.                (3)
```

In the ray category, however,

```text
lambda * ray(p)=0,
```

because `p` begins with the ray-zero pair `lambda alpha`.
The same ray is represented by `q`, so `lambda q` is a singular path: its
base product (3) is nonzero and its ray product is zero.

The stable path `q` contains no critical adjacent pair internally.  Hence the
unique critical pair in the singular path `lambda q` must consist of
`lambda` and the first arrow of `q`.  It shares the arrow `lambda` with the
critical pair `lambda alpha`.  The disjointness theorem for critical pairs
therefore makes the two pairs equal, and the first arrow of `q` is `alpha`.
The terminal assertion is dual.

Evidence status: **proved/agent**, using only the already proved isolation of
critical pairs and the normed multiplicative-base input.

## Interpretation in the correction complex

An occurrence of the port correction on the initial arrow `alpha` in the Fox
derivative of `p` exists precisely when its lower product survives through
the suffix `p_1`.  The lemma therefore says:

> A live port occurrence cannot cross from one branch of a stable contour to
> a branch with a different initial arrow.

The only ways for propagation to leave its current branch are now explicit.

1. The lower correction becomes zero before reaching the end of the branch.
   At the first zero cut, the corresponding base path is singular and its
   unique critical adjacent pair supplies a new core wall port.
2. The alternative contour branch has the same initial arrow.  Ray
   cancellation removes that common arrow and shortens the contour; circuit
   stabilization records this as a unit comparison.

Thus the formerly vague passage through a contour is deterministic until a
new critical wall is met.  Repeating the argument decomposes every
multi-port return into maximal stable segments separated at their first zero
cuts.  It does **not** yet show that the resulting sequence has only one wall
or is a power; it supplies the missing local reason that each segment really
is stable transport.

## Boundary orientation of a fully ported contour

Suppose an essential stable contour carries live port occurrences on all its
boundary arrows.  On either branch, the first arrow cannot be the second
arrow of its critical pair: its critical predecessor would satisfy the
hypothesis of the lemma and force the other contour branch to have the same
first arrow, contradicting essentiality after cancellation.  Dually, the
last arrow cannot be the first arrow of its critical pair.

With the sign convention

```text
+  = first arrow of a critical pair (mate after),
-  = second arrow of a critical pair (mate before),
```

every essential fully ported branch therefore begins with `+` and ends with
`-`.  It contains at least one change of transit side.  The chord-or-thin
lemma applies at the first such change.  In particular, the residual
multi-port problem is concentrated at thin side switches; it no longer
includes arbitrary transport through a stable contour.

Evidence status: **proved/agent** for the boundary-sign assertion.  Turning a
cycle of thin switches into an orientation fold, a cleaving source, or a
single power return remains open.

## Canonical implications

- Stable transport between successive wall ports is now justified by the
  unique-critical-pair theorem, rather than assumed.
- Any attempted branch jump either cancels a common contour prefix/suffix or
  stops at a newly identified critical port.
- The global target can be formulated as assembly of thin `+`-to-`-`
  switches; this is narrower than arbitrary cyclic gluing and is compatible
  with the terminal power lemma.
