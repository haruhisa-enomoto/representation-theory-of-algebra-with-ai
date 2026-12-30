# A bounded dual-numbers pattern has a finite nonempty correction window

Date: 2026-08-10T06:21:31+09:00
Agent: codex
Type: exact final-correction-window reduction

## Statement

Let `A` be a finite-dimensional split basic algebra, let `p` be primitive,
put `f=1-p`, and work with right modules. Assume

```text
pA/pAfA ~= k[t]/(t^2)                                  (1)
```

as a local right quotient, with `t` represented by a loop arrow `x`. Put

```text
I=pAfA.                                                 (2)
```

If total marked self-Ext is bounded,

```text
Ext_A^n(S_p,S_p)=0                         for n>>0,   (3)
```

then the minimal projective resolution of `I` contains copies of `pA` in a
nonempty finite set of degrees. Consequently there is a last marked
projective in that resolution, and the syzygy immediately after it has a
minimal projective resolution supported entirely on complementary
vertices.

This is characteristic-free.

## Eventual absence of marked correction projectives

Put `R=pA/I`. By (1), `R` has a two-step composition series whose two
factors are `S_p`. Extension closure and (3) give

```text
Ext_A^n(R,S_p)=0                            for n>>0.   (4)
```

The defining exact sequence

```text
0 -> I -> pA -> R -> 0                                (5)
```

and projectivity of `pA` give, for every `n>=1`,

```text
Ext_A^n(I,S_p) ~= Ext_A^(n+1)(R,S_p).                 (6)
```

Equations (4)--(6) show that `Ext_A^n(I,S_p)` vanishes eventually. In a
minimal resolution, its dimension is the multiplicity of `pA` in the
`n`-th projective. Thus only finitely many marked projectives occur.

## Nonemptiness

The loop lift satisfies `x^2 in I`, because its square vanishes in the
dual-numbers quotient (1). If no marked projective occurred anywhere in the
resolution of `I`, that resolution would be wholly supported away from
`p`; claim 58 would then give

```text
Ext_A^n(S_p,S_p)!=0                    for every n>=1,
```

contradicting (3). Hence the finite marked set is nonempty.

Let `N` be its largest degree and put `X_I=Omega_A^(N+1)(I)`, the next
syzygy after the last marked projective term. By maximality, the full
minimal resolution of `X_I` uses only complementary projectives.

## Boundary exposed

A bounded dual-numbers counterexample cannot hide the loop square in a
correction resolution that never returns to `p`, and it cannot keep
returning there forever. It must realize one finite, nonempty marked window
inside the canonical ideal resolution, followed by a permanently
complementary tail.

This is the correction-ideal analogue of claim 6's final tail. The remaining
proof obligation is not to find a marked correction return—it is forced—but
to show that the actual comparison (5), together with the `x`-stable matrix
structure of `I`, transports some part of that finite window back into the
minimal resolution of `S_p` beyond its purported last marked degree.

## Canonical implications

- A bounded dual-numbers pattern forces a last marked degree in the minimal
  resolution of `pAfA`.
- The tail after that degree is wholly complementary, while the correction
  ideal still carries the canonical left action of the original loop.
- The live obstruction is a finite-prefix ancestry cancellation, not
  relation depth or absence of a correction return.
