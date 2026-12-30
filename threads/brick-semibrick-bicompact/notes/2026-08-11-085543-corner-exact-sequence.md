# The oriented second-extension obstruction has an exact corner model

Date: 2026-08-11T08:55:43+09:00
Agent: codex

## Result

Let `(T,F)` be a bicompact torsion pair and fix relative simples and their
canonical label presentations

```text
0 -> K --i--> D -> C -> 0,       D in D(T),  K in F,
0 -> B -> U --q--> Q -> 0,       U in U(T),  Q in T.       (1)
```

Thus `C` is relative `T`-simple, `B` is relative `F`-simple, and the
canonical semibrick-pair condition gives

```text
Ext^1_A(D,U)=0.                                           (2)
```

There is a natural exact sequence

```text
Hom_A(D,Q) direct-sum Hom_A(K,U)
  --rho--> Hom_A(K,Q)
  --delta--> Ext^2_A(C,B)
  --sigma--> Ext^2_A(D,B) direct-sum Ext^2_A(C,U),        (3)
```

where

```text
rho(psi,chi)=psi i + q chi,
sigma(eta)=(i^* eta, q_* eta),
```

up to the harmless sign convention in the first formula.  The map `delta`
takes `phi:K->Q`, pulls back `0->B->U->Q->0` along `phi`, and splices the
resulting extension of `K` by `B` with the first row of (1).

Consequently the stable corner space

```text
Corner(K,Q)
 := Hom_A(K,Q) /
    ( Hom_A(D,Q)i + q Hom_A(K,U) )                       (4)
```

embeds naturally in `Ext^2_A(C,B)`, with image exactly

```text
ker[Ext^2_A(C,B)->Ext^2_A(D,B)]
  intersect
ker[Ext^2_A(C,B)->Ext^2_A(C,U)].                         (5)
```

Thus an oriented cycle class whose two partial boundary images vanish is
not merely known to create same-side first extensions: it is also represented
by an honest map from the lower kernel to the upper quotient, unique modulo
the two evident label factorizations.  If a partial image survives but its
final image in `Ext^2_A(D,U)` vanishes, claim 47 still enters a one-sided
same-side `Ext^1` branch, but (3) does not provide an honest corner
representative for that class.  These mechanisms are not disjoint: a
double-kernel class has the corner representative and can simultaneously
produce same-side `Ext^1` lifts under either ordered propagation.

## Proof of exactness

Apply `Hom_A(-,B)` to the first row of (1).  Its relevant part is

```text
Ext^1_A(D,B) -> Ext^1_A(K,B)
  -> Ext^2_A(C,B) -> Ext^2_A(D,B).                       (6)
```

Apply `Hom_A(K,-)` and `Hom_A(D,-)` to the second row.  This gives

```text
Hom_A(K,U) -> Hom_A(K,Q) -> Ext^1_A(K,B) -> Ext^1_A(K,U),
Hom_A(D,Q) -> Ext^1_A(D,B) -> Ext^1_A(D,U)=0.            (7)
```

The connecting map in the first line of (7), followed by the connecting
map in (6), is `delta`.

Suppose first that `delta(phi)=0`.  The class of `phi` in
`Ext^1_A(K,B)` then comes from a class in `Ext^1_A(D,B)` by (6).  The last
map in the second line of (7) is zero by (2), so this latter class comes
from some `psi:D->Q`.  Naturality shows that the class of
`phi-psi i` in `Ext^1_A(K,B)` is zero.  The first line of (7) therefore
gives `chi:K->U` with `phi-psi i=q chi`.  This proves exactness at
`Hom_A(K,Q)`.

Every class in the image of `delta` is killed by both components of
`sigma`, by the two long exact sequences and naturality.  Conversely, take
`eta` killed by both components.  Vanishing of `i^*eta` and (6) give
`x in Ext^1_A(K,B)` mapping to `eta`.  The push of `x` to
`Ext^1_A(K,U)` maps to `q_*eta=0` under the analogue of (6) with `U` in
place of `B`.  It therefore comes from `Ext^1_A(D,U)`, which is zero by
(2).  Hence `x` is killed in `Ext^1_A(K,U)`, and the first line of (7)
gives `phi:K->Q` whose connecting class is `x`.  Thus
`eta=delta(phi)`, proving exactness at `Ext^2_A(C,B)` and (5).

## Verdier-quotient interpretation

Let

```text
P = thick(D(T) disjoint-union U(T)[1])
```

inside `D^b(mod A)`.  In the Verdier quotient by `P`, the two triangles in
(1) identify

```text
C isomorphic to K[1],             Q isomorphic to B[1].  (8)
```

Under these identifications, the image of
`eta:C->B[2]` is a morphism `K->Q`.  For a double-kernel class
`eta=delta(phi)`, this quotient morphism is represented by the honest map
`phi`, up to sign.  The two summands in the denominator of (4) vanish in
the quotient because they factor through `D` or `U`.

This refines the previous propagation analysis categorically.  The
double-kernel subcase is already visible by an ordinary module map, alongside
any same-side lifts supplied by claim 47.  If a partial image survives, the
quotient identification (8) still exists, but (3) does not supply an honest
module map representing the original class; claim 47 records the obstruction
by a same-side `Ext^1` witness after the next boundary map kills that partial
image.  A general Verdier roof may
represent the quotient morphism, and its image in the quotient may also be
zero.  Thus no nonvanishing in the Verdier quotient is claimed here.  The
point of (8) is only that the stable corner is the first ordinary-morphism
model of the obstruction; the canonical thick subcategory remains the
nonadmissible spanning subcategory of claim 4.

## Consequences for the campaign

The exact sequence gives a finite sufficient test for excluding an oriented
cycle class.  If

```text
Ext^2_A(D,B)=0=Ext^2_A(C,U)
```

and every map `K->Q` is a sum of a map extending across `K->D` and a map
lifting through `U->Q`, then `Ext^2_A(C,B)=0`.  This contradicts the
oriented witness in claim 47.  In particular, the two partial vanishings
hold when `pd_A D<=1` and `id_A U<=1`; the remaining obstruction is then
the explicitly computable quotient (4).

For computation, (4) is cheaper and more transparent than enumerating
Yoneda two-extensions: QPA can compute the three Hom spaces and the two
composition images by ordinary module maps.  Claim 40 says that the images
of globally minimum-rank nonzero maps in `Hom(K,Q)` are bricks.  Hence, if
the minimum-rank locus is not contained in the denominator of (4), the
corner has a brick-image representative.  If that entire locus is contained
in the denominator, the stable obstruction begins only at a higher rank;
minimum rank inside the complement alone does not imply that its image is a
brick.  This rank-floor alternative is the next computational discriminator.

## Canonical implications

- The double-kernel part of every oriented cycle obstruction is exactly a
  stable `K->Q` corner morphism modulo the two canonical label
  factorizations.
- Same-side `Ext^1` escapes and stable corner representatives come from the
  same two label presentations and may coexist; the corner is the sharper
  ordinary-morphism model available in the double-kernel subcase.
- When the two partial `Ext^2` groups vanish, the residual cycle test is a
  finite linear-algebra computation on ordinary Hom spaces.
