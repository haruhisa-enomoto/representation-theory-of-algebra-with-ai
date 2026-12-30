Date: 2026-07-21T09:59:37+09:00
Agent: codex
Type: proof

# Square-zero counterexamples self-replicate their Strong-Nakayama witness

## Setup

Let `A` be an Artin algebra, let `T` be a self-orthogonal tau-tilting
left `A`-module, put

```text
I=Ann_A(T),       R=A/I,
```

and assume `I^2=0`.  Then `I` is an `R`--`R`-bimodule and `T` is a
classical `1`-tilting left `R`-module.  Suppose that `T` is not
`1`-tilting over `A`.

Claim 5 gives

```text
RHom_R(I,R)=RHom_R(I,T)=0,
I tensor_R T=0,
K=Tor_1^R(I,T)!=0.                                           (1)
```

Here `K` inherits a left `R`-module structure from the left action on
`I`.

## Self-replication

The new module `K` satisfies the same complete left perpendicularity:

```text
RHom_R(K,R)=RHom_R(K,T)=0.                                  (2)
```

More precisely, there are exact sequences of left `R`-modules

```text
0 -> K  -> I_1 -> I_0 -> 0,       I_0,I_1 in add(_R I),       (3)
0 -> K_0 -> K_1 -> I   -> 0,       K_0,K_1 in add(_R K).      (4)
```

Thus the original annihilator witness and its nonzero tilting-derived
image generate mutually linked exact configurations inside the same
left Ext-perpendicular classes.  This does not by itself iterate to an
`R`--`R`-bimodule construction: `K` naturally has a right action by the
tilting endomorphism algebra, not a second right `R`-action.

## Proof

Choose a projective resolution of the left `R`-module `T`,

```text
0 -> P_1 -> P_0 -> T -> 0.
```

Tensoring on the left by the right `R`-module `I` and using
`I tensor_R T=0` yields

```text
0 -> K -> I tensor_R P_1 -> I tensor_R P_0 -> 0.              (5)
```

For a finitely generated projective `P`, the left module
`I tensor_R P` is a direct summand of a finite direct sum of copies of
`_R I`.  Hence (5) is (3).  Apply `Hom_R(-,X)` to (3), where
`X=R` or `X=T`.  Claim 5 says that all the groups
`Ext_R^q(I_j,X)`, including degree zero, vanish.  The long exact Ext
sequence therefore gives (2).

For the converse exact configuration, use the tilting coresolution

```text
0 -> R -> T_0 -> T_1 -> 0,       T_0,T_1 in add(_R T).
```

Because `pd_R(T_1)<=1`, tensoring by `I` gives

```text
0 -> Tor_1^R(I,T_0) -> Tor_1^R(I,T_1) -> I -> 0.              (6)
```

Both ordinary tensor terms involving `T_0,T_1` vanish by (1), and the
possible degree-two term vanishes by the projective-dimension bound.
Additivity of `Tor_1^R(I,-)` identifies the first two terms of (6) as
objects of `add(_R K)`, proving (4).

## Semi-Gorenstein consequences

Both `I` and `K` are nonzero semi-Gorenstein-projective left `R`-modules:
their positive Ext into `R` vanishes.  Neither is torsionless.  Indeed, a
nonzero embedding into a finitely generated projective module has a
nonzero component into `R`, contradicting `Hom_R(I,R)=0` or
`Hom_R(K,R)=0`.

Consequently `R` is not left weakly Gorenstein.  Moreover, `R` has
infinitely many isomorphism classes of indecomposable modules which are
both torsionless and semi-Gorenstein-projective.  This follows from
Ringel--Zhang, *Gorenstein-projective and semi-Gorenstein-projective
modules*, arXiv:1808.01809v2: their definitions and left weakly
Gorenstein characterization are at TeX lines 79--96 and 119--142, and
Theorem 1.3 at lines 144--149 says that finiteness of the indicated
indecomposable classes forces the algebra to be left weakly Gorenstein.

Equivalently, in the square-zero stratum either of the following
conditions forces `T` to be `1`-tilting over `A`:

```text
R is left weakly Gorenstein;
R has only finitely many indecomposable torsionless
  semi-Gorenstein-projective left modules.                         (7)
```

In particular, torsionless-finiteness of `R` is sufficient.

## Boundary

The exact configurations (3)--(4) sharpen the square-zero obstruction,
but they do not presently force a contradiction.  They are the two
ordinary-module shadows of the tilting equivalence on the right side of
`I`; the missing extra right `R`-action on `K` prevents simply repeating
the square-zero bimodule argument.  For a higher nilpotent annihilator,
the first layer has only degree-zero and degree-one perpendicularity, so
the semi-Gorenstein conclusion still does not descend formally from `I`.

## Canonical implications

- Add the mutually linked exact configurations (3)--(4) to the
  square-zero obstruction.
- Record that a square-zero counterexample forces the faithful quotient
  to be non-left-weakly-Gorenstein and of infinite torsionless
  semi-Gorenstein-projective type.
- Add left weak Gorensteinness and finite torsionless
  semi-Gorenstein-projective type of the quotient as sufficient
  conditions in the square-zero stratum.
