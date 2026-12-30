# Zero tail comparison forces a final extension into the marked projective

Date: 2026-08-10T06:41:42+09:00
Agent: codex
Type: injective obstruction to split radical termination

## Statement

Retain claim 62's bounded right-module dual-numbers setup. If the canonical
tail map

```text
Omega_A^(M+1)(S_p) -> Omega_A^M(I),
I=pA(1-p)A,                                             (1)
```

is zero, then

```text
Ext_A^M(S_p,pA)!=0.                                    (2)
```

Consequently the map (1) is nonzero whenever

```text
id_(mod-A)(pA)<M.                                      (3)
```

In particular, ordinary vanishing is impossible when the marked projective
`pA` is injective. This is characteristic-free.

The result does not yet exclude projective triviality of (1), and nonzero
ordinary maps between the complementary tails can still become zero after
stabilization.

## The extension obstruction

Let

```text
P_M^S=(pA)^b direct-sum C
```

be claim 62's diagonalized decomposition. If (1) is zero, claim 62 supplies
a split monomorphism

```text
u=d_M^S|(pA)^b:(pA)^b -> Omega_A^M(S_p)               (4)
```

with retraction

```text
h:Omega_A^M(S_p)->(pA)^b,       hu=I_b.               (5)
```

Consider the defining syzygy sequence

```text
0 -> Omega_A^M(S_p) -> P_(M-1)^S
  -> Omega_A^(M-1)(S_p) -> 0.                          (6)
```

Suppose

```text
Ext_A^1(Omega_A^(M-1)(S_p),(pA)^b)=0.                 (7)
```

Applying `Hom_A(-,(pA)^b)` to (6) says that the retraction `h` extends to a
map

```text
H:P_(M-1)^S -> (pA)^b.                                (8)
```

Equations (5) and (8) give `Hu=I_b`. Hence `u((pA)^b)` is a projective
direct summand of `P_(M-1)^S`.

But minimality puts the entire image of `d_M^S`, and therefore the image of
`u`, inside

```text
P_(M-1)^S J=rad(P_(M-1)^S).                           (9)
```

A nonzero projective direct summand of a finite projective module cannot be
contained in its radical: after decomposing the ambient projective, that
summand contributes a nonzero simple top. Thus (7) is impossible, and

```text
Ext_A^1(Omega_A^(M-1)(S_p),(pA)^b)!=0.                (10)
```

Since the target is a direct sum of `b>0` identical modules, (10) implies

```text
Ext_A^1(Omega_A^(M-1)(S_p),pA)!=0.
```

Dimension shifting identifies the last group with
`Ext_A^M(S_p,pA)`, proving (2).

The left-module version follows after passing to `A^op`.

## Boundary exposed

Literal loss of the final marked unit is not free: it creates a nonzero
last-degree extension from the marked simple into its own projective cover.
Thus the same degree `M` is simultaneously the final self-return and an
injective defect of `pA`.

This links the Extension route to one-sided self-injective-dimension
questions. It closes ordinary vanishing for self-injective algebras and for
any marked projective whose injective dimension is smaller than the final
self-Ext degree. In the unrestricted case, (2) can hold and is not itself a
contradiction.

## Canonical implications

- Zero restriction of claim 61's unit comparison forces
  `Ext_A^M(S_p,pA)!=0`.
- If `pA` is injective, the canonical final-tail map is necessarily
  nonzero.
- Any bounded dual-numbers counterexample with a literally zero tail map
  must have an injective defect at exactly its final marked degree.
