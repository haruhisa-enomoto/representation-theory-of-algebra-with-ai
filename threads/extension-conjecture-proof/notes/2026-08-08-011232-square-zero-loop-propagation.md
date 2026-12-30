# Square-zero loop propagation

Date: 2026-08-08T01:12:32+09:00
Agent: codex

## Statement

Let `A` be a finite-dimensional split basic algebra, let `p` be a primitive
idempotent, and let `S=pA/pJ` be the corresponding simple right module. Suppose
there is an element

```text
x in pJp,       x notin pJ^2p,       x^2=0.
```

Then

```text
Ext_A^n(S,S) != 0             for every n>=1.             (1)
```

Thus the Extension Conjecture holds at every loop which has a square-zero
representative in the ambient algebra. The statement is side-independent by
passing to `A^op`.

## Proof

Take the minimal right-projective resolution

```text
... -> P_n --d_n--> P_(n-1) -> ... -> P_0 -> S -> 0
```

and write `Omega^(n+1)S=ker(d_n)`. Since the class of `x` is a nonzero loop
in `pJp/pJ^2p`, the projective cover of `Omega S=pJ` has a summand `pA`.
Choose its generator `u_1` so that

```text
d_1(u_1)=x.
```

We prove inductively that `P_n` has a distinguished summand `u_n A~=pA`
such that

```text
d_n(u_n)=c_(n-1),             c_(n-1)=u_(n-1)x,
```

and that `c_n=u_nx` gives a nonzero copy of `S` in the top of
`Omega^(n+1)S`.

First, `d_n(c_n)=u_(n-1)x^2=0`, so `c_n` lies in `ker(d_n)`. It is nonzero
because the `u_n`-summand is a copy of `pA` and `x!=0`.

It remains to show

```text
c_n notin ker(d_n) J.                                      (2)
```

Let `pi_n:P_n->u_nA` be the coordinate projection. For every
`z in ker(d_n)`, one has

```text
pi_n(z) in pJ.
```

Indeed, if the `u_n`-coordinate of `z` had a nonzero scalar part, then the
equality `d_n(z)=0`, reduced modulo `Omega^n(S)J`, would give a nontrivial
linear relation involving the top class of `d_n(u_n)=c_(n-1)`. The images
of the chosen generators of the projective cover `P_n->Omega^n(S)` form a
basis of that top, so this is impossible.

If (2) failed, write `c_n=sum_i z_i a_i` with `z_i in ker(d_n)` and
`a_i in J`. Applying `pi_n` would give

```text
x=pi_n(c_n)=sum_i pi_n(z_i)a_i in pJ^2,
```

contrary to the choice of `x`. Hence (2) holds. Its class is supported at
`p`, so the projective cover of `Omega^(n+1)S` has another `pA` summand.
Choosing its generator to map to `c_n` completes the induction.

Therefore `pA` occurs in every positive term of the minimal resolution.
For a split basic algebra its multiplicity in `P_n` is
`dim_k Ext_A^n(S,S)`, proving (1).

## Derived-quotient interpretation

Put `f=1-p` and `Q=A /^L AfA`. The element `x` remains a strict
square-zero degree-zero cycle in `Q`, while its image in
`H^0(Q)=A/AfA` is a nonzero cotangent-space class. The distinguished
summands above are the ordinary-resolution form of the infinite minimal
semifree string

```text
... --x--> Q --x--> Q --x--> Q.
```

The abstract perfect-residue model recorded in the earlier derived-quotient
note cannot admit such a strict square-zero representative; its essential
higher Massey operation is exactly what terminates this string.

## Boundary exposed

In a hypothetical counterexample, no nonzero loop direction can have a
square-zero representative in `pJp`. In particular, if the local vertex
quotient is `k[z]/(z^2)`, every lift `x` of `z` must satisfy

```text
0 != x^2 in pAfAp,
```

so the first vanishing of the loop already factors through the deleted
vertices. This is the precise first nilpotence-index-drop obstruction. It
explains why strict nilpotence by itself is insufficient: the difficult case
is where the loop is null only after an excursion through the complementary
idempotent.

## Canonical implications

- A square-zero ambient representative forces self-extensions in every
  positive degree, without Koszul, monomial, noetherian, or characteristic
  assumptions.
- Any Extension counterexample must realize every loop's first local
  nilpotence relation through the other vertices rather than strictly at the
  marked corner.
