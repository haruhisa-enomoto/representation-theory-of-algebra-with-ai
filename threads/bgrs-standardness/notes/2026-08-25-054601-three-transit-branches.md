Date: 2026-08-25T05:46:01+09:00
Agent: codex
Type: theory

# Three proper transit branches force an affine fork

## Fixed marked output

Fix a positive excess `Delta` and a marked correction pair

```text
(s,omega),        s,omega:x -> y,        omega<s.
```

Suppose first that the lower ray is right-cyclic:

```text
omega=s rho
```

for a nonidentity local ray `rho` at `y`.  A genuine three-face stable gate
over a factorization `s=uv` has the form

```text
omega=u'v=uv'.                                           (1)
```

Thus it records a position at which the local lowering at `y` can be
transported left through the suffix `v`.  Output gates with comparable
factorizations have already been joined by their binary circuit/comparison
gate; one of the resulting unit pivots removes the comparison.  The only
possible higher output valency therefore comes from pairwise incomparable
transport positions.

There is one harmless exception.  Choose a stable irreducible path `T` for
the first nonidentity local ray at `y`.  If `v` has a nontrivial common
terminal factor with `T`, the comparison gate joins it to the terminal local
Hom flag.  Repeated occurrences there are the power direction, not distinct
proper branches.  Call a suffix a *proper terminal branch* only after every
such common terminal factor, and every common terminal factor with another
branch, has been comparison-contracted.

## Lemma

### Three-branch affine-fork lemma

In a representation-finite ray category there are at most two pairwise
incomparable proper terminal branches for one right-cyclic marked pair
`(s,s rho)`, after all proper comparison gates have been inserted and
unit-contracted.  Dually, there are at most two proper initial branches for a
left-cyclic marked pair `(s,lambda s)`.

### Proof

Assume that three reduced factorizations of `s` have suffixes `v_i`,
`i=1,2,3`, and satisfy (1).  Choose irreducible paths representing the
suffixes and let

```text
delta_i:z_i -> y
```

be their last arrows.

The arrows `delta_i` are pairwise distinct.  Indeed, if `v_i=p_i delta` and
`v_j=p_j delta` had a common last arrow, then

```text
(u_i p_i)delta=s=(u_j p_j)delta.
```

Ray cancellation gives `u_i p_i=u_j p_j`.  This is a proper common upper
bound of the two factorization prefixes, strictly below `s`; its binary
factorization gate is exactly the comparison chord which was assumed to
have been contracted.  The sources `z_i` are also distinct, since a
distributive Hom bimodule has at most one irreducible ray for fixed
endpoints.

Let `eta` be the first nonidentity local ray and write `rho=eta^j`.  Since
`s rho` is nonzero, `s eta` is nonzero.  Let

```text
delta_0:z_0 -> y
```

be the last arrow of the chosen stable path `T` representing `eta`.  The
proper-branch convention and the cancellation argument above make
`delta_0,delta_1,delta_2,delta_3` pairwise distinct.  Consequently the
ordinary quiver contains the four distinct arrows

```text
delta_0, delta_1, delta_2, delta_3
```

ending at `y`.  This is the point at which it matters that a local radical
ray can be composite: the fourth arm is the terminal arrow of its return
path, not an assumed quiver loop.

Take the full subcategory on `y,z_0,z_1,z_2,z_3`, kill all other arrow rays,
and factor out the radical square.  Its separated quiver has the component

```text
                  z_1^+
                    |
          z_2^+ -- y^- -- z_3^+
                    |
                  z_0^+
```

which is the affine tree `tilde D_4`.  The corresponding radical-square-zero
category is representation-infinite.  This can be seen without a list: the
dimension vector with dimension `2` at the central vertex and `1` at its
four leaves has an `8`-dimensional representation space, whereas every
base-change orbit has dimension at most

```text
4+4-1=7.
```

Equivalently, four lines in a two-dimensional space have a cross-ratio
parameter.  The standard separated-quiver construction sends this family
to radical-square-zero representations by putting the `+` and `-` spaces at
the top and socle of the corresponding original vertex; it preserves the
generic indecomposables and their isomorphism classes.  Thus the displayed
quotient is representation-infinite.  A quotient of a representation-finite
category is representation-finite, so this is a contradiction.  The
left-cyclic statement is dual.

Evidence status: **proved/agent**, using ray cancellation, circuit
stabilization, and the displayed direct affine-tree dimension count.

## Poset interpretation

The same argument is Roiter's chainless-poset lemma in the form needed by the
correction complex.  The factorization prefixes lie in `x/P` and have common
upper bound `s`.  If a pair has a join below `s`, that join is the comparison
pivot.  If three pairwise joins are all `s` (Figure 59 in BGRS 8.5), their
terminal arrows are distinct and the local loop at `y` supplies the fourth
arm of `tilde D_4`.  Thus no classification of the surrounding contour is
being used.

## What this removes, and what it does not

The abstract Smith-`3` fixture cannot occur as a raw fixed-output star: each
of its triangular rows uses both columns of one critical wall, whereas the
output face of a stable triangle is a composite ray and is not a critical
arrow.  More generally, a raw output star cannot hide three proper transport
branches; the lemma turns them into the affine fork above.

This does not yet finish the multi-port problem.  Binary branches can be
connected through several distinct critical walls and close into a
nonbranching multi-track circuit.  Such a circuit need not be a path in one
Hom flag, as the odd-branch audit emphasized.  The remaining task is now
narrower:

> After contracting comparison joins and the forbidden three-branch forks,
> prove that a binary fused transport circuit is a signed cycle, a closed
> ray chain, or one repeated power track.

The thin-switch fusion lemma supplies the common first local parameter at
each side change; the present lemma prevents three independent proper
continuations of that parameter on one side.

## Canonical implications

- Proper fixed-output transit valency is at most two in the
  representation-finite case.
- A third proper branch is excluded by one uniform `tilde D_4` quotient,
  not by the non-deep-contour list.
- Factorizations sharing the terminal ray of the local return path are
  deliberately retained as the already isolated power direction.
- The unresolved assembly is a binary multi-wall circuit, rather than an
  arbitrary higher-valency marked complex.
