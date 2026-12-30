# Direct counting and locally finite directed deletion

Date: 2026-08-26T10:42:21+09:00
Agent: Codex (GPT-5.6)

## Result

The directed-deletion spine of the magnitude proof admits two strict
dependency reductions.

1. The exact deletion identity needs no block inverse, Schur complement, or
   inverse Hom matrix for the primitive factor. It follows by directly
   partitioning vertices, arrows, and meshes and using the zero-end boundary
   lemma already needed elsewhere in the directed proof.
2. Directed deletion is intrinsically finite-local. It holds for a locally
   representation-finite directed locally bounded category. Consequently the
   covering average may be taken over local deletion changes themselves; the
   auxiliary finite convex algebras formerly introduced for every summand are
   unnecessary.

Both statements are proved below. They do not alter the theorem or its
evidence status. No paper or formalization file was edited.

## 1. Direct count for a finite directed algebra

Let `A` be basic, representation-finite, and representation-directed over an
algebraically closed field. Fix a primitive idempotent `e`, put `E=S_e` and
`B=A/AeA`, and write

```text
C=ind(B-mod),
H={X in ind(A-mod) : [X:E]>0},
Q=(A-mod)/[B-mod].
```

Let `h=|H|`, let `a_H` be the number of ambient Auslander--Reiten arrows
internal to `H`, let `x` be the number of ambient arrows crossing between
`C` and `H`, and let `p` be the number of tau-projective objects of `Q`.
Let

```text
c=a(B)-#{ambient arrows internal to C}
```

be the gain in arrow multiplicity after deletion, and let `r` be the number
of `B`-meshes not inherited from ambient meshes supported in `C`. Define the
intrinsic factor excess by

```text
epsilon(Q)=2h-a_H-p-1.
```

The thin-peak factor argument proves `epsilon(Q)>=0`, with equality exactly
when `[X:E]=1` for every `X in H`.

If `N=|ind(A-mod)|` and `n=rank(A)`, the mesh counts are `N-n` for `A` and
`(N-h)-(n-1)` for `B`. Hence deletion removes exactly `h-1` meshes. Ambient
arrows split into those internal to `H`, those internal to `C`, and the
crossing arrows. An ambient irreducible between two `B`-modules remains
irreducible in `B-mod`, since the radical spaces agree while
`rad_B^2` is contained in `rad_A^2`. Therefore

```text
sigma(A)-sigma(B)
 =2(h-1)-(a_H+x-c)
 =epsilon(Q)+(p-1+c-x).                                (1)
```

Here `sigma=chi-rank` and `sigma=2 meshes-arrows`.

It remains only to count the crossing meshes. Put `d_X=[X:E]`. The zero-end
boundary lemma says that, in an almost split sequence, multiplicity zero at
one end forces multiplicity at most one at the other.

Consider an arrow `M->Y` with `M in C` and `Y in H`. The module `M` is not
injective: an irreducible morphism out of an injective is epic, whereas a
quotient of a `B`-module cannot acquire `E`. Thus the almost split sequence
starting at `M` exists. For its other end `Z=tau_A^(-1)M`, additivity gives

```text
d_Z=sum_U a(M,U)d_U>0.
```

The zero-end lemma makes `d_Z<=1`, so the sum is exactly one. This mesh has
opposite-side endpoints and contains exactly one crossing-arrow occurrence.
Conversely, a mesh whose left end lies in `C` and right end in `H` has
right-end value one and therefore exactly one crossing middle occurrence.
This is a multiplicity-preserving bijection. The dual argument handles arrows
from `H` into `C`. Consequently

```text
#{ambient meshes with opposite-side endpoints}=x.       (2)
```

The endpoint guards are essential: the first orientation cannot start at an
injective and the second cannot end at a projective.

The internal `H`-meshes are exactly the `h-p` meshes of `Q`. Thus the number
of ambient meshes fully supported in `C`, all of which remain almost split in
the full extension-closed subcategory `B-mod`, is

```text
(N-n)-(h-p)-x.
```

Subtracting this from the total number `(N-h)-(n-1)` of `B`-meshes gives

```text
r=x-(p-1).                                              (3)
```

Substitution in (1) proves directly

```text
sigma(A)-sigma(B)=epsilon(Q)+c-r.                       (4)
```

This proof uses neither a Hom matrix for `Q` nor a Schur complement. In
particular, Iyama's radical-layer reconstruction `H_Q=phi^(-1)` is no longer
a dependency of the deletion identity. The additive unit equations for the
composition function follow directly by applying `Q(P(E),-)` and its dual to
the strict tau-sequences.

## 2. Local directed deletion

Let `Ccal` be a locally bounded category such that `Ccal` is locally
representation-finite and `mod Ccal` has no cycle of nonzero
nonisomorphisms. Fix an object `x` and put `Bcal=Ccal/(x)`. For an
indecomposable module define

```text
rho_Ccal(X)=2-indeg_Ccal(X)  if X is nonprojective,
rho_Ccal(X)=  -indeg_Ccal(X) if X is projective,
```

extend `rho_Bcal` by zero on modules which do not vanish at `x`, and put

```text
Delta_x(Ccal)=sum_X(rho_Ccal(X)-rho_Bcal(X)).
```

This is a finite sum. Indeed, local representation-finiteness makes the set
of indecomposables nonzero at `x` finite. Its two-sided Hom-neighbourhood is
finite, as are the ambient and relative source/sink terms, their adjoint
images, and the indecomposables through which the relevant morphisms factor.

Let `H_x` be the set of indecomposables nonzero at `x`, let
`Q_x=(mod Ccal)/[mod Bcal]`, and define `epsilon(Q_x)`, `c_x`, and `r_x` as
above. Then

```text
Delta_x(Ccal)=epsilon(Q_x)+c_x-r_x,                     (5)
epsilon(Q_x)>=0,                    c_x>=r_x.            (6)
```

For the count in (5), split the crossing arrows as `x_in+x_out`. The ambient
nonprojectives in `H_x` consist of the `h-p` non-tau-projectives of `Q_x`
and the `x_in` right endpoints of crossing meshes. Their density sum is

```text
2(h-p+x_in)-(a_H+x_in)=2h-2p+x_in-a_H.
```

For the surviving vertices, the ambient nonprojectives beyond the inherited
meshes are the `x_out` crossing endpoints, whereas the relative ones are the
`r_x` new mesh endpoints. Their density difference is

```text
2(x_out-r_x)-x_out+c_x=x_out+c_x-2r_x.
```

Adding and using the local form
`r_x=x_in+x_out-(p-1)` of (3) gives (5).

All categorical inputs to (6) are finite-local. The factor `Q_x` has the
finite indecomposable set `H_x`; Iyama's factor theorem therefore supplies
the same finite strict tau-category and minimal incidence realization. The
zero-end proof restricts the one almost split sequence at hand to the finite
support algebra of its middle term. Hoshino minimality and the connecting-map
injection use only the finite Hom-neighbourhood of `H_x`. Thus the audited
thin-peak proof and new-mesh-to-new-arrow injection apply verbatim. Equality
in (5)--(6) forces `dim_k X(x)=1` for every indecomposable module nonzero at
`x`.

The ambient-finiteness hypothesis is not hidden in Iyama's results. In
*Tau-categories II*, Section 1(2) defines co-Artinian by Artinianness of the
factor (`references/derived/text/iyama-tau-categories-II.txt`, lines
124--144). The factor result is categorical, and Theorem 6.1 applies to a
rejective subcategory of a strict tau-category when this factor is Artinian
(lines 1437--1511). Iyama's later summary explicitly records the strict
factor conclusion at
`references/items/arxiv/math0307392v1/source/TAU4new.tex`, lines 1359--1361.
Those are precisely the hypotheses here.

## 3. Simplified covering average

Let `Abar=Atilde/G` be a connected standard representation-finite algebra,
with directed locally representation-finite universal cover `Atilde`, and let
`x` lift a primitive vertex `e`. Choose the finite-index normal subgroup
`Gamma` and representatives `g_1=1,...,g_nu` exactly as in the established
finite-control argument, and put

```text
Ccal_0=Atilde,
Ccal_j=Ccal_(j-1)/(Gamma g_j x).
```

Separation of the finite control neighbourhoods and endpoint scaling give
the sharper form of the covering identity

```text
sigma(Abar)-sigma(Abar/Abar e Abar)
  =(1/nu) sum_(j=1)^nu Delta_(g_j x)(Ccal_(j-1)).        (7)
```

Every `Ccal_(j-1)` is locally representation-finite and directed. Equations
(5)--(6) therefore make every summand of (7) nonnegative. The finite convex
algebras formerly denoted `D_j` or `Lambda_j` are not needed. Residual
finiteness and finite control remain necessary: they ensure that push-down
preserves the local density change and that the two endpoint densities scale
by `nu`.

If the average in (7) is zero, its first summand is zero, and the equality
clause of local directed deletion gives thinness at `x` for every
indecomposable `Atilde`-module. Thus the special choice of a first finite
window containing the whole composition support is also unnecessary.

## Canonical implications

- The exact directed-deletion identity should be maintained by the direct
  count (1)--(4), with the Schur-complement form retained only as an optional
  stronger matrix refinement.
- Representation-directed primitive-deletion monotonicity strengthens to the
  local statement (5)--(6).
- The covering claim strengthens to the local average (7); its finite-window
  average remains a consequence, not a dependency.
- The next simplification target is the remaining directed factor and boundary
  machinery, followed by equality transfer. Formal coverage of any component
  does not remove it from that search.
