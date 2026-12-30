# The outer finite controllers contain Ext-cycles

Date: 2026-08-11T00:44:13+09:00
Agent: codex

## Result

Continue with a minimum-rank weighted-projective-line survivor in the
finitely controlled class, with

```text
U = Susp(G),                 V = Cosusp(C),
G = direct-sum G_t[e_t],    C = direct-sum C_s[d_s],
```

where the displayed decompositions are into indecomposable shifted coherent
sheaves. Put

```text
d = max d_s,                e = min e_t.
```

The finite Ext-quiver on the sheaves `C_s` with `d_s=d` has an oriented
cycle. Dually, the finite Ext-quiver on the `G_t` with `e_t=e` has an
oriented cycle. Loops count as oriented cycles.

Thus the absence of Ext-projectives is visible already in the two outermost
degree slices of any finite preaisle/copreaisle presentation. It is not only
an infinitary property of the whole aisle.

## The top copreaisle slice

Let `S=tau[1]` be the Serre functor. Since `C_s[d]` lies in `V`, the Serre
criterion for Ext-projectives says that

```text
S^(-1)(C_s[d]) = tau^(-1) C_s[d-1]
```

would be Ext-projective in `U` if it belonged to `U`. Claim 25 excludes this.
Apply claim 27 at degree `d-1`. Since there are no controller summands above
degree `d`, nonmembership says

```text
Hom(tau^(-1) C_s, C_{=d}) != 0.
```

Hence for every top-degree vertex `s` there is a top-degree vertex `t` with

```text
Hom(tau^(-1) C_s,C_t) != 0,
Ext^1(C_t,C_s) != 0,
```

where the second inequality is Serre duality. Every vertex of this finite
directed graph therefore has an incoming arrow. Following incoming arrows
produces an oriented cycle.

## The bottom preaisle slice

For `G_t[e]` in `U`, the same Serre criterion says that `S(G_t[e])` cannot
belong to `V`, since otherwise `G_t[e]` would be Ext-projective. Thus

```text
tau G_t[e+1] not in V.
```

Use the dual formula of claim 27 at degree `e+1`. There are no generator
summands below degree `e`, so

```text
Hom(G_{=e},tau G_t) != 0.
```

Equivalently, for every bottom-degree vertex `t` there is a bottom-degree
vertex `s` such that

```text
Ext^1(G_t,G_s) != 0.
```

Every vertex has an outgoing arrow, and finiteness again gives an oriented
cycle.

## Torsion versus vector-bundle cycles

An Ext-cycle cannot mix torsion sheaves and vector bundles. Indeed,

```text
Ext^1(vector bundle, torsion)
  = dual Hom(torsion, tau(vector bundle))
  = 0.
```

Moreover, Ext between torsion sheaves at different points vanishes. Each
outer cycle is consequently either entirely a vector-bundle cycle or a
torsion cycle supported in one tube. In the latter case its thick closure
contains a sphere-like torsion sheaf: otherwise Elagin's classification of
thick subcategories of a tube makes that closure a product of finite
type-A categories, in which an oriented Ext-cycle cannot occur. See
arXiv:2407.01207v3, source lines 879--959.

## Scope

Claim 28 guarantees positive-rank summands in the relevant controller
ranges, but not necessarily in these outermost cyclic slices. The next
dichotomy is therefore exact: exclude a sphere-like torsion cycle at either
outer slice, or use a vector-bundle cycle there to force finite generation
or bigness of the corresponding extreme homology core.

## Canonical implications

- Any finitely controlled minimum survivor has finite cyclic certificates
  in both outer controller slices.
- Each certificate is either a vector-bundle Ext-cycle or is supported in
  one tube and thickly generates a sphere-like torsion sheaf.
- A proof of the weighted-line case may now target these two finite cycles,
  without first proving finite generation of the homology-wide cores.
