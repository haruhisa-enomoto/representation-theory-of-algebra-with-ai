Date: 2026-07-21T08:53:14+09:00
Agent: codex
Type: proof

# Every annihilator layer is left-Hom-invisible and right-derived-visible

## Scope

Let `A` be an Artin algebra, let `T` be a self-orthogonal tau-tilting left
`A`-module, put `I=Ann_A(T)` and `R=A/I`, and assume that `T` is not
`1`-tilting over `A`.  For `m>=1`, write

```text
Q_m=I^m/I^{m+1}.
```

Each `Q_m` is naturally an `R`--`R`-bimodule.  Since `I` is nonzero and
nilpotent, its nonzero powers have nonzero successive quotients.

## Result

For `X=R,T` and every `m>=1`,

```text
Hom_A(I^m,X)=0,
Hom_R(Q_m,X)=0.                                                (1)
```

The first layer has the stronger grade-two property

```text
Hom_R(Q_1,R)=Ext_R^1(Q_1,R)=0,
Hom_R(Q_1,T)=Ext_R^1(Q_1,T)=0.                                (2)
```

On the right side, every nonzero layer satisfies

```text
Q_m tensor_R T=0,
K_m=Tor_1^R(Q_m,T) != 0.                                      (3)
```

Equivalently, its image under the right-side tilting derived equivalence
is concentrated in homological degree one and has nonzero homology `K_m`.
Thus the entire positive part of the associated graded annihilator lies
in the tensor-kernel torsion class, while its left structures admit no
nonzero maps to either `R` or `T`.

## Proof of the left-side vanishing

Claim 1 gives, for `X=R,T`,

```text
Hom_A(I,X)=Ext_A^{>0}(I,X)=0.                                 (4)
```

We first propagate the degree-zero vanishing to every power.  Suppose
`Hom_A(I^m,X)=0`, and let `f:I^{m+1}->X` be `A`-linear.  For each `x in I`,
right multiplication is a left `A`-linear map

```text
rho_x:I^m -> I^{m+1}.
```

Hence `f rho_x=0`.  The images of these maps span
`I^m I=I^{m+1}`, so `f=0`.  Starting with (4) proves the first assertion
of (1) by induction.  The exact sequence

```text
0 -> I^{m+1} -> I^m -> Q_m -> 0
```

then injects `Hom_A(Q_m,X)` into `Hom_A(I^m,X)=0`.

Because `Q_m` is annihilated by `I`, derived restriction-coinduction
adjunction gives

```text
RHom_A(Q_m,X)
  = RHom_R(Q_m,RHom_A(R,X))
  = RHom_R(Q_m,X).                                            (5)
```

Here claim 1 supplies `RHom_A(R,R)=R` and `RHom_A(R,T)=T`.  Degree zero
in (5) proves the second assertion of (1).

For `m=1`, the long exact sequence obtained from

```text
0 -> I^2 -> I -> Q_1 -> 0
```

uses (4) and `Hom_A(I^2,X)=0` to give

```text
Hom_A(Q_1,X)=Ext_A^1(Q_1,X)=0.
```

Using (5) once more proves (2).

## Proof of the right-side statement

Claim 4 gives

```text
Q_1 tensor_R T=0.                                             (6)
```

Multiplication induces a surjection of `R`--`R`-bimodules

```text
Q_m tensor_R Q_1 -> Q_{m+1} -> 0.                            (7)
```

Tensoring (7) on the right with `T` and using associativity shows
inductively from (6) that `Q_m tensor_R T=0` for every `m`.

Since `T` is a classical `1`-tilting left `R`-module, derived tensor with
`T` is conservative and has homology only in degrees zero and one on a
module.  If a nonzero `Q_m` also had `Tor_1^R(Q_m,T)=0`, its entire derived
image would vanish, contradicting conservativity.  This proves (3).

## Boundary

The multiplication argument propagates `Hom` vanishing because maps out
of an ideal power can be tested after all right-multiplication maps into
it.  It does not propagate positive `Ext`: the perpendicular classes are
not known to be closed under the quotients in (7), and an extension class
cannot be tested on the spanning images in the same way.  In particular,
the result gives grade at least two for `Q_1`, but not infinite grade for
any `Q_m`; Strong Nakayama is therefore not yet contradicted outside the
square-zero stratum.

## Canonical implications

- Replace the tentative search for layerwise tensor behavior by the exact
  statement (3): every nonzero associated-graded layer has a nonzero
  degree-one derived image.
- Record (1)--(2) as the left-side compatibility that any counterexample
  must satisfy.
- The remaining nilpotent-layer problem is specifically propagation of
  positive `Ext`, not propagation of `Hom` or tensor vanishing.
