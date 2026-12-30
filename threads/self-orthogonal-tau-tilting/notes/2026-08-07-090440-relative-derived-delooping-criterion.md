Date: 2026-08-07T09:04:40+09:00
Agent: codex
Type: proof

# Relative derived delooping kills the second-Ext obstruction

## Scope

Let `A` be an abelian category and let `E` be a full extension-closed exact
subcategory with enough projectives `omega`.  Assume that every object of
`omega` is self-orthogonal in `A`; because `omega` is additive, this also
gives

```text
Ext_A^q(P,Q)=0                    (P,Q in omega, q>0).
```

Fix `T in omega`.  This note defines the relative version of Guo--Igusa's
derived delooping level and proves that its finiteness for `X in E` forces

```text
Ext_A^2(T,X)=0.
```

The application is the exact category `E=fac(T)` attached to a
self-orthogonal tau-tilting module.  The result strengthens the ordinary
delooping criterion of Chen--Li--Zhang--Zhao, but it does not prove the
universal Self-orthogonal tau-tilting Conjecture: finiteness of the required
relative derived delooping level remains open.

## Relative definitions

Write `Omega=Omega_E` for a relative syzygy.  For `k>=1`, define
`k-dell_E(Y)` to be the least `d>=0` for which there are `Z in E` and a
projective `P in omega` such that

```text
Omega^d(Y) is a direct summand of Omega^(d+k)(Z) + P.
```

Define `ddell_E(X)<infinity` when there are `m>=0`, `n<=m`, and an exact
sequence in `E`

```text
0 -> C_n -> C_(n-1) -> ... -> C_0 -> X -> 0                  (1)
```

such that

```text
(i+1)-dell_E(C_i) <= m-i                 for 0<=i<=n.         (2)
```

These are Guo--Igusa's definitions with ordinary projective syzygies and
module-exact sequences replaced by relative syzygies and conflations in
`E`.  Guo--Igusa's module-category definition is at arXiv:2311.00661v2,
TeX lines 727--747.  Chen--Li--Zhang--Zhao explicitly mention the derived
analogue when introducing exact-category delooping
(arXiv:2501.02466v1, TeX lines 299--313), but only their ordinary-delooping
criterion is used below.

## A k-delooping vanishing range

First observe that

```text
k-dell_E(Y)<infinity
    => Ext_A^r(T,Y)=0 for 1<=r<=k+1.                          (3)
```

Indeed, Chen--Li--Zhang--Zhao's dimension-shift lemma gives, for all
`d>=0` and `r>=1`,

```text
Ext_A^r(T,Y) = Ext_A^(r+d)(T,Omega^d(Y)),                     (4)
```

and also

```text
Ext_A^j(T,Omega^s(Z))=0                 for 1<=j<=s+1.        (5)
```

See arXiv:2501.02466v1, TeX lines 339--378.  If
`d=k-dell_E(Y)`, the direct-summand relation in the definition embeds the
right side of (4) as a direct summand of

```text
Ext_A^(r+d)(T,Omega^(d+k)(Z)+P).
```

This vanishes by (5) and self-orthogonality of the relative projective
`P`, because `r+d<=d+k+1`.  This proves (3).

## Derived-delooping proposition

**Proposition.**  In the setup above, if `ddell_E(X)<infinity`, then

```text
Ext_A^2(T,X)=0.                                               (6)
```

For `n=0`, sequence (1) identifies `X` with `C_0`; (2) and (3), with
`k=1`, give (6).  Suppose `n>=1`.  Split (1) into conflations

```text
0 -> Z_(i+1) -> C_i -> Z_i -> 0              (0<=i<n),        (7)
```

where `Z_0=X` and `Z_n=C_n`.  By (2)--(3),

```text
Ext_A^q(T,C_i)=0                            (1<=q<=i+2).      (8)
```

The long exact Ext sequence of the first conflation in (7), using
`Ext_A^2(T,C_0)=0`, injects

```text
Ext_A^2(T,X) -> Ext_A^3(T,Z_1).
```

Successively, the `i`-th conflation and
`Ext_A^(i+2)(T,C_i)=0` inject this group into the next one.  The composite
is an injection

```text
Ext_A^2(T,X) -> Ext_A^(n+2)(T,C_n).
```

The target is zero by (2)--(3), since `(n+1)-dell_E(C_n)` is finite.
This proves (6).

## Tau-tilting consequence

Let now `A` be an Artin algebra and let `T` be a self-orthogonal
tau-tilting left `A`-module.  Put

```text
R=A/Ann_A(T),             E=fac_A(T).
```

The exact category `E` has projectives `add(T)`, so the proposition applies.
Chen--Li--Zhang--Zhao prove that

```text
Ext_A^2(T,D(R))=0  =>  T is 1-tilting over A
```

(arXiv:2501.02466v1, TeX lines 265--292).  Consequently

```text
ddell_fac(T)(D(R))<infinity  =>  T is 1-tilting over A.       (9)
```

Under the exact Brenner--Butler equivalence

```text
Hom_A(T,-): fac(T) -> sub(DT),
```

condition (9) is equivalently finiteness of the relative derived
delooping level of `DT` in the exact category `sub(DT)`.

## Exact remaining obstruction

The argument does **not** show that this relative derived delooping level is
finite.  The fact that `DT` is a `1`-cotilting module supplies an injective
cogenerator for `sub(DT)`, whereas derived delooping is defined using
projective syzygies.  The cotilting coresolution

```text
0 -> B -> U_0 -> U_1 -> 0,              U_i in add(DT),
```

does not turn into a derived-delooping resolution: the term whose
`1`-delooping must be controlled is again a summand of `DT`.  Nor can an
ambient module-category derived-delooping sequence be transported through
`fac(T) -> sub(DT)` unless all its terms and intermediate kernels lie in
`sub(DT)`.

Thus (9) is a strictly weaker sufficient condition than finite ordinary
relative delooping, but automatic finiteness would require a new theorem.
At present it meets the same finitistic-dimension boundary as the existing
unbounded projective-dimension ladder: Guo--Igusa prove that global finite
derived delooping implies the opposite big finitistic-dimension conjecture,
not that derived delooping is universally finite.

## Canonical implications

- Add the fixed-module criterion
  `ddell_fac(T)(D(A/Ann(T)))<infinity => T is 1-tilting`.
- Record its equivalent relative formulation for `DT` inside `sub(DT)`.
- Do not replace relative derived delooping by ambient `ddell_B(DT)` without
  a transport proof, and do not infer finiteness from `1`-cotiltingness.
