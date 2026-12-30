# An oriented second extension reaches the boundary or a same-side first extension

Date: 2026-08-11T07:51:05+09:00
Agent: codex

## Result

Let `(T,F)` be a bicompact torsion pair and take relative simples

```text
C in simp(T),                    B in simp(F)
```

with `Ext^2_A(C,B)!=0`.  Choose their canonical label presentations

```text
0 -> K -> D -> C -> 0,           D in D(T),  K in F,
0 -> B -> U -> Q -> 0,           U in U(T),  Q in T.       (1)
```

For every nonzero `eta in Ext^2_A(C,B)`, at least one of the following
occurs.

1. Its pull-push image in `Ext^2_A(D,U)` is nonzero.
2. There is a relative `T`-simple factor `C'` of `Q` with
   `Ext^1_A(C,C')!=0`.
3. There is a relative `F`-simple factor `B'` of `K` with
   `Ext^1_A(B',U)!=0`.

In particular, the oriented obstruction on every dependency cycle from
claim 47 either reaches a second extension between a canonical lower and
upper label, or exits through a same-side first extension between relative
simples on that finite cycle support and its attached branches.

## Proof

Let

```text
f: Ext^2_A(C,B) -> Ext^2_A(C,U)
```

be induced by `B -> U`, and let

```text
g: Ext^2_A(C,U) -> Ext^2_A(D,U)
```

be induced by `D -> C`.  If `g(f(eta))!=0`, alternative 1 holds.

Suppose first that `f(eta)=0`.  The long exact sequence obtained from the
second row of (1) contains

```text
Ext^1_A(C,Q) -> Ext^2_A(C,B) -> Ext^2_A(C,U).
```

Thus `eta` is the image of a nonzero class in `Ext^1_A(C,Q)`.  Filter `Q`
by relative `T`-simples.  At each last filtration step

```text
0 -> Q_(i-1) -> Q_i -> C_i -> 0
```

the relevant part of the long exact sequence is

```text
Ext^1_A(C,Q_(i-1)) -> Ext^1_A(C,Q_i) -> Ext^1_A(C,C_i).
```

If the current nonzero class has nonzero image on the right, alternative 2
holds.  Otherwise it lifts to a nonzero class one step lower.  Finite
descent through the filtration eventually gives alternative 2.

It remains to suppose that `f(eta)!=0` but `g(f(eta))=0`.  The long exact
sequence obtained from the first row of (1) contains

```text
Ext^1_A(K,U) -> Ext^2_A(C,U) -> Ext^2_A(D,U).
```

Hence `f(eta)` comes from a nonzero class in `Ext^1_A(K,U)`.  Filter `K` by
relative `F`-simples.  For a last filtration step

```text
0 -> K_(i-1) -> K_i -> B_i -> 0,
```

the long exact sequence contains

```text
Ext^1_A(B_i,U) -> Ext^1_A(K_i,U) -> Ext^1_A(K_(i-1),U).
```

If restriction remains nonzero, descend to `K_(i-1)`; if it vanishes, the
current nonzero class lifts from `Ext^1_A(B_i,U)`.  Finite descent gives
alternative 3.  Since every upper label is itself relative `F`-simple, this
is a same-side relative-simple first extension.

## Interpretation

The result explains why vanishing of `Ext^2` merely on the finite canonical
semibrick pair is not by itself enough.  A cycle class may die when pushed
to an upper label or pulled to a lower label; exactness then forces it into
an internal `Ext^1` group of a branched quotient or kernel.  Thus the next
local target is sharper and finite:

```text
canonical Ext^2(D,U)
       versus
same-side Ext^1 between branch factors.                 (2)
```

In the bounded `GF(2)` screen for `k(1⇉2⇉3)/(ab,ad+cb)`, the forced cycle
takes the second route: all canonical `Ext^2(D,U)` vanish, while an unused
torsion branch factor gives a two-dimensional same-side `Ext^1`.  This is a
diagnostic instance, not evidence for a universal multiplicity-two claim.

## Canonical implications

- Every oriented cycle obstruction is visible either on the finite
  canonical boundary in degree two or among same-side relative branch
  factors in degree one.
- If all `Ext^2_A(D,U)` between canonical lower and upper labels vanish and
  both relative-simple exact categories are semisimple, no dependency cycle
  exists.
- In particular, if one relative-simple side is finite, the preceding
  vanishings imply functorial finiteness by claim 13.
