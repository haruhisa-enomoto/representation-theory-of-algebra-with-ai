# The nonbrick corner mediator is an off-diagonal Massey residue

Date: 2026-08-11T11:04:25+09:00
Agent: codex

## Result

Retain the stable-corner notation of claims 50--53.  Thus

```text
0 -> K -> D -> C -> 0,             D,C in T, K in F,
0 -> B -> U -> Q -> 0,             B,U in F, Q in T,
K ->> M >-> Q,
```

and the image factorization gives classes

```text
alpha in Ext^1_A(C,M),             beta in Ext^1_A(M,B),
beta alpha != 0.                                             (1)
```

Assume that `M` is the nonbrick minimum-outside-rank mediator and that the
residual simultaneous-annihilation condition holds:

```text
h alpha=0=beta h              for every h in rad End_A(M).   (2)
```

Write the torsion decomposition of `M` as

```text
0 -> T_M --s--> M --r--> F_M -> 0,                           (3)
```

with class `xi in Ext^1_A(F_M,T_M)`.  Then there is an algebra
isomorphism

```text
End_A(M) = k semidirect-product Hom_A(F_M,T_M),
rad End_A(M) = Hom_A(F_M,T_M),                               (4)
```

where the second summand has zero multiplication and a map
`a:F_M->T_M` corresponds to the endomorphism `s a r` of `M`.
In particular, the radical in claim 53 is not an abstract local
square-zero space: it is exactly the reverse-Hom space across the torsion
decomposition of the mediator.

Put

```text
gamma=r_* alpha in Ext^1_A(C,F_M),
delta=s^* beta  in Ext^1_A(T_M,B).                            (5)
```

If `gamma=0`, then `alpha` comes from a nonzero same-side class in
`Ext^1_A(C,T_M)`.  If `delta=0`, then `beta` comes from a nonzero
same-side class in `Ext^1_A(F_M,B)`.  Outside those already isolated
same-side branches, `gamma` and `delta` are nonzero and satisfy

```text
xi gamma=0,                         delta xi=0,
a_* gamma=0,                        a^* delta=0               (6)
```

for every `a in Hom_A(F_M,T_M)`.  The triple Massey/Toda bracket

```text
<delta,xi,gamma> subset Ext^2_A(C,B)                          (7)
```

is therefore defined, and the chosen lifts `alpha,beta` make the nonzero
class `beta alpha` in (1) one of its representatives, up to the standard
sign convention.  Its indeterminacy is

```text
delta Ext^1_A(C,T_M) + Ext^1_A(F_M,B) gamma.                 (8)
```

Thus the irreducible strict-rank-floor residue is a finite killed-cross-
extension/Massey configuration.  If the radical has dimension at least
two, it is a multidimensional space `Hom(F_M,T_M)` every member of which
kills both cross-extension classes.  If it is one-dimensional, its unique
nonzero direction has the repeated brick image described in claim 54.

The result does **not** assert that the bracket is nonzero modulo the full
indeterminacy (8).  The stable-corner class is nonzero for its canonical
label denominator; those two quotients need not coincide.  Eliminating the
residue therefore requires either killing (8), converting one of its
same-side terms to a pencil, or analyzing the killed reverse-Hom direction.

## Proof of the off-diagonal radical formula

Let `p:K->>M` and `j:M>->Q` be the image factorization.  Fix
`h in rad End_A(M)`.  Since `h alpha=0`, exactness for the lower-label
sequence says that `hp:K->M` extends to a map `x:D->M`.  The image of `x`
is a quotient of the torsion object `D`, hence belongs to `T`; being a
submodule of `M`, it is contained in `T_M`.  Since `p` is epic,

```text
im h subset T_M.                                               (9)
```

Similarly, `beta h=0` says that `jh:M->Q` lifts to a map `y:M->U`.
The restriction of `y` to `T_M` vanishes because `U in F` and
`Hom_A(T,F)=0`.  Since `j` is monic,

```text
h(T_M)=0.                                                       (10)
```

Equations (9)--(10) factor `h` uniquely as `s a r` for a map
`a:F_M->T_M`.  Conversely every such `s a r` is square zero, hence belongs
to the radical of the local algebra `End_A(M)`.  This proves the second
equality in (4), including its square-zero multiplication.  Since `k` is
algebraically closed and `M` is indecomposable,
`End_A(M)/rad End_A(M)=k`; splitting by scalar identities proves the first
equality.

## Proof of the killed extensions and bracket description

The torsion orthogonalities

```text
Hom_A(C,F_M)=0,                       Hom_A(T_M,B)=0             (11)
```

make the maps

```text
s_*:Ext^1_A(C,T_M) -> Ext^1_A(C,M),
r^*:Ext^1_A(F_M,B) -> Ext^1_A(M,B)                            (12)
```

injective.  If either class in (5) vanishes, the long exact sequence of
(3), together with (12), gives the asserted nonzero same-side lift.

For `a:F_M->T_M`, let `h=s a r`.  Functoriality of Ext gives

```text
h_* alpha = s_* a_* gamma,
h^* beta  = r^* a^* delta.                                    (13)
```

Equations (2), (12), and (13) prove the second line of (6).  The first
line is exactly the pair of connecting-map vanishings which says that
`gamma` lifts through `M` to `alpha` and that `delta` extends through `M`
to `beta`.

These are the defining null composites for the threefold bracket (7).
The standard lift description of a Toda bracket says that the chosen lift
`alpha` and extension `beta` produce the representative `beta alpha`.
Changing `alpha` by a class from `Ext^1_A(C,T_M)` or changing `beta` by a
class from `Ext^1_A(F_M,B)` changes the representative by precisely (8).
This proves the remaining assertions.

## Canonical implications

- A simultaneous-annihilation rank-floor mediator has
  `rad End(M)=Hom(F_M,T_M)` for its own torsion decomposition.
- Outside the same-side `Ext^1` alternatives, the stable degree-two class
  is represented by a threefold killed-cross-extension bracket.
- The next local split is a multidimensional killed reverse-Hom pencil
  versus one dual-number direction; an arbitrary square-zero local algebra
  no longer remains.
