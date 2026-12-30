# Torsion-only outer controllers equal the full heart endpoints

Date: 2026-08-11T00:57:36+09:00
Agent: codex

## Result

Continue with the bounded heart `B` and finite controllers of claims 28--30.
Since the ambient category is hereditary, every object splits into its
standard homology objects. Define the full standard-homology endpoints

```text
l = min {i | some nonzero sheaf E has E[i] in B},
c = max {i | some nonzero sheaf E has E[i] in B}.
```

These are finite because the t-structure is bounded. If

```text
d = max d_s for C = direct-sum C_s[d_s],
e = min e_t for G = direct-sum G_t[e_t],
```

then

```text
C_{=d} torsion-only  ==>  d = c,
G_{=e} torsion-only  ==>  e = l.
```

Thus the two torsion-only alternatives left by claim 30 cannot sit beyond
the actual heart. They are pinned exactly to its top and bottom
standard-homology strata.

## Controller degrees lie inside the heart amplitude

For any bounded t-structure, an object of its coaisle has a finite
t-Postnikov filtration whose factors are nonpositive shifts of heart
objects. Every standard homology degree of such an object is therefore at
most `c`. Since each `C_s[d_s]` is a direct summand of an object in the
coaisle,

```text
d_s <= c for every s, and hence d <= c.                 (1)
```

Dually, an object of the aisle has a finite filtration by nonnegative shifts
of heart objects. Consequently

```text
e_t >= l for every t, and hence e >= l.                 (2)
```

This uses only boundedness and hereditary splitting, not bicompactness.

## The reverse top inequality

Assume `C_{=d}` is torsion-only. Claim 28 supplies a positive-rank
copreaisle summand in degree at least `a+1`, where `a` is the lowest
vector-bundle shift in the heart. Hence `d>=a+1`, and

```text
H_{d-1}(U) = {E | Hom(E,C_{=d})=0}
```

contains a vector bundle and is twist-invariant. Its wide closure is big.

If `d<=c-1`, choose any nonzero sheaf `F` with `F[c]` in the heart. Were the
wide closure all of `coh X`, the narrow-sequence inclusion into `H_d(U)` and
monotonicity would put `F[c-1]` in `U`. But `F[c]` lies in `V`, so
`F[c-1]` also lies in `V[-1]`; its identity contradicts t-structure
orthogonality. The wide closure is therefore proper. Being big, its thick
closure is admissible, contrary to claim 26. Thus `d>=c`, which together
with (1) gives `d=c`.

## The reverse bottom inequality

Assume `G_{=e}` is torsion-only. Claim 28 gives `e<=b-1`, where `b` is the
highest vector-bundle shift. Therefore

```text
H_{e+1}(V) = {E | Hom(G_{=e},E)=0}
```

contains a vector bundle and has big twist-invariant wide closure.

If `e>=l+1`, choose a nonzero sheaf `E` with `E[l]` in the heart. Equality
of that wide closure with `coh X`, followed by the dual narrow-sequence
inclusion and monotonicity, would give `H_{l+1}(V)=coh X`. Then `E[l]` lies
in both `U` and `V[-1]`, again contradicting the identity map. The core is
proper and big, contrary to claim 26. Hence `e<=l`; together with (2), this
gives `e=l`.

## Scope

The result does not yet peel the endpoint torsion strata. A sphere-like
torsion cycle is generally nonadmissible in the global weighted-line
category, so compatibility with a tube recollement cannot be assumed. The
next step must use the endpoint heart structure itself: either show that a
finite two-sided simple boundary makes the endpoint torsion cycle
exceptional, or transfer its sphere-like object into a vector-containing
homology core and force bigness.

## Canonical implications

- Torsion-only controller cycles occur exactly at the full standard-homology
  endpoints of the heart, not merely outside its vector-bundle window.
- Every residual endpoint torsion cycle is a genuine heart-boundary
  phenomenon and cannot be dismissed as redundant controller data beyond
  the heart amplitude.
- The remaining weighted-line attack can focus on the two endpoint heart
  strata and the adjacent positive-rank controllers from claim 28.
