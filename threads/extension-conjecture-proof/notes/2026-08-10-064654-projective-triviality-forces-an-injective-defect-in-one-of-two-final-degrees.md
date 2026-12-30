# Projective triviality forces an injective defect in one of two final degrees

Date: 2026-08-10T06:46:54+09:00
Agent: codex
Type: stable-zero obstruction for the final tail comparison

## Statement

Retain claim 63's bounded right-module dual-numbers setup. Let

```text
bar(F):X_S -> X_I,
X_S=Omega_A^(M+1)(S_p),       X_I=Omega_A^M(I),        (1)
I=pA(1-p)A,
```

be the canonical final-tail map. If `bar(F)` factors through a finite
projective right `A`-module, then

```text
Ext_A^M(S_p,pA)!=0
    or
Ext_A^(M+1)(S_p,A)!=0.                                 (2)
```

Consequently `bar(F)` is nonzero in the ordinary stable module category if

```text
Ext_A^M(S_p,pA)=Ext_A^(M+1)(S_p,A)=0.                  (3)
```

In particular, the map is stably nonzero when `A` is right self-injective.
More generally, (3) holds whenever the relevant right injective dimensions
are below the displayed degrees. The theorem is characteristic-free.

Stable nonvanishing of (1) is not by itself a proof of the Extension
Conjecture; it identifies the remaining final comparison as a genuine
singular morphism rather than a projective artifact.

## Extending the projective factorization

Suppose

```text
bar(F)=b a,
X_S --a--> P --b--> X_I,                               (4)
```

with `P` finite projective. Consider

```text
0 -> X_S -> P_M^S -> Omega_A^M(S_p) -> 0.             (5)
```

The obstruction to extending `a` across `P_M^S` lies in

```text
Ext_A^1(Omega_A^M(S_p),P)
   ~= Ext_A^(M+1)(S_p,P).                              (6)
```

If this group is nonzero, then some indecomposable projective summand of
`P` gives a nonzero summand of `Ext_A^(M+1)(S_p,A)`, proving the second
alternative in (2).

Assume instead that the obstruction vanishes. Choose an extension

```text
tilde(a):P_M^S -> P,       tilde(a)|X_S=a.             (7)
```

## Removing the stable factor without changing the marked unit

View `b` as a map `P->Q_(M-1)^I` with image in
`X_I=ker(d_M^R)`. Replace claim 61's degree-`M` comparison by

```text
F'_M=F_M-b tilde(a).                                   (8)
```

Since `d_M^R b=0`, equation (8) preserves the chain identity with degree
`M-1`. Its restriction to `X_S` is

```text
F'_M|X_S=bar(F)-ba=0.                                  (9)
```

Set `F'_n=0` for `n>=M+1`. Equation (9) makes the chain identity at degree
`M+1` hold, and all higher identities are automatic. Thus `F'` is another
chain comparison lifting the same module map in the finite prefix.

The correction term in (8) lands in

```text
X_I subset Q_(M-1)^I J,                                (10)
```

because `X_I` is the kernel of a minimal projective cover. Therefore it is
zero on projective tops. The full-rank marked unit block of `F_M` from claim
61 is unchanged in `F'_M`.

Claim 63 now applies to `F'`: its literal tail restriction is zero while its
marked comparison block is the same. Hence

```text
Ext_A^M(S_p,pA)!=0,
```

which is the first alternative in (2).

If both groups in (3) vanish, neither alternative can occur, so no
factorization (4) exists. This proves stable nonvanishing.

The left-module version follows by passing to `A^op`.

## Boundary exposed

Claims 62--63 controlled literal disappearance of the final marked unit.
The present argument shows that hiding it inside a projective factorization
also has a cost: a same-degree defect into the marked projective or a
next-degree defect into some projective.

Thus a bounded counterexample whose final comparison is stably zero must
have right injective complexity reaching at least one of the two exact final
degrees. For a right self-injective algebra the canonical comparison is a
genuine nonzero stable morphism between the two complementary tails.

What remains is to convert that stable morphism into another marked
self-return, or to contradict its coexistence with the Tor-orthogonal
induced-tail structure. General stable categories can contain such maps, so
the `x`-stable ancestry remains load-bearing.

## Canonical implications

- Projective triviality of the final tail map forces
  `Ext_A^M(S_p,pA)!=0` or `Ext_A^(M+1)(S_p,A)!=0`.
- Under the complementary injective-dimension vanishings, the final tail
  comparison is stably nonzero.
- In the right self-injective case, projective factorization cannot absorb
  claim 61's marked unit comparison.
