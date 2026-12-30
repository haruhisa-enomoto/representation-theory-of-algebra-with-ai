# A bounded loop forces infinite Rouquier dimension of its thick closure

Date: 2026-08-08T13:37:28+09:00
Agent: codex
Type: proof and categorical no-go theorem

## Statement

Let `A` be a finite-dimensional algebra over an algebraically closed field
`k`, let `S` be an absolutely simple `A`-module, and suppose

```text
Ext_A^1(S,S) != 0,
dim_k Ext_A^*(S,S) < infinity.
```

Then the idempotent-complete triangulated category

```text
C=thick_(D^b(A))(S)
```

has no strong generator. Equivalently, its Rouquier dimension is infinite.
In particular, although `S` is a classical generator of `C`, there is no
uniform bound on the number of cones required to build the objects of `C`
from `S`.

This conclusion applies to every hypothetical counterexample to the
Extension Conjecture. It closes the attempted route through strong
generation, Bondal--Van den Bergh representability, and admissibility: the
first required step is not merely unproved; it is false under the
hypothetical bounded loop.

## Proof

Put

```text
E=RHom_A(S,S).
```

Derived Morita theory identifies `C` with `perf-E` and takes `S` to the free
rank-one `E`-module. The assumed boundedness gives

```text
H^i(E)=Ext_A^i(S,S),
H^i(E)=0 for i<0,
H^0(E)=k,
dim_k H^*(E)<infinity.
```

Thus `E` is a proper, one-sided (coconnective in the convention of
Raedschelders--Stevenson) dg algebra with local degree-zero cohomology, and
`H^1(E)!=0`.

Suppose first that `S` strongly generated `C`. Under the Morita
identification this says that `E` is a regular dg algebra. Efimov--Orlov
recall the exact finiteness theorem needed here: for every regular proper dg
algebra,

```text
D_cf(E)=perf-E,
```

where `D_cf(E)` consists of dg modules perfect over `k` (Russian Math.
Surveys 80 (2025), 723--725, opening paragraph on p. 723). The residue
module `k` is cohomologically finite, hence it would belong to `perf-E`.

The one-sided local amplitude theorem now gives a contradiction.
Raedschelders--Stevenson prove that for a proper dg algebra with `H^0=k`
which is connective or coconnective, perfection of the residue module forces
the dg algebra to have amplitude zero; their proof invokes Jorgensen's
amplitude inequality in the connective case and its dual in the
coconnective case. Consequently `E` would be quasi-isomorphic to `k`
(arXiv:1903.02849v2, TeX lines 712--725; Jorgensen's inequality is
arXiv:math/0601416v1, TeX lines 535--570 and 741--769). This contradicts
`H^1(E)=Ext_A^1(S,S)!=0`.

It follows that `S` is not a strong generator. If `C` had some other strong
generator `G`, then `G` could be built from the classical generator `S` in
finitely many cones, while every object of `C` could be built uniformly from
`G`. Associativity of extension closure would then make `S` a strong
generator as well. This is impossible, so `C` has no strong generator and
has infinite Rouquier dimension.

## Why the apparent admissibility proof fails

The bounded standard `t`-structure on `C` does not supply a uniform cone
bound. Its heart consists of finite modules supported at `S`, but arbitrary
objects of `C` can carry higher Postnikov data not realized by complexes in
the heart's ordinary derived category. Treating

```text
thick_A(S)
```

as `D^b(mod-A/AfA)` would silently discard exactly those higher extensions.

The same issue appears in the unbounded derived quotient. Its bounded-below
truncations are built from the residue, but the whole nonpositive derived
quotient is recovered by a homotopy limit, not by the homotopy colimits under
which a localizing subcategory is automatically closed. This is the
completion gap behind the selfcompactness step in the withdrawn proof
arXiv:1309.0304.

Nor does finite-dimensionality of `A` make the inclusion
`C -> D^b(A)` admissible. Bondal--Van den Bergh representability applies to
finite-type functors. For a simple `T` outside `C`, the restricted functors
can have

```text
Ext_A^n(S,T) != 0
```

or the opposite mixed Ext in infinitely many degrees. Ambient
finite-dimensionality makes each degree finite, but does not make the total
graded Hom finite. The mixed infinite tail isolated in claims 9--16 is
precisely this obstruction.

## Canonical implications

- Every bounded-loop Extension counterexample has a proper local dg
  endomorphism algebra which is nonregular; the residue is the explicit
  cohomologically finite nonperfect module.
- The simple-support category has infinite Rouquier dimension despite its
  bounded finite-length heart.
- Strong generation, abstract saturation, or automatic admissibility cannot
  supply the missing Artinian realization theorem. A continuation must use
  the actual bridge modules and prefix differentials from claims 16--21.
