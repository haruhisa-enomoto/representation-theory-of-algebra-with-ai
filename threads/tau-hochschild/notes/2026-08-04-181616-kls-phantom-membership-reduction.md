# KLS left `q` return reduces to one phantom-membership test

Date: 2026-08-04T18:16:16+09:00
Agent: codex

## Outcome

For the minimax twist, eventual dimension return of the left `q`-simple is
reduced to a single categorical question:

```text
Is O_X(F-K_X) outside <O_X,D_1,...,D_10,F,2F>?
```

Equivalently, is its right mutation through the full exceptional collection a
nonzero object of the left phantom orthogonal?  If the answer is yes, then the
left `q`-simple has an eventually one-periodic syzygy with nonzero `q`
component in every period, so `A` is of infinite `+` global dimension.  The
membership question itself is not decided here.

This is a proved/agent conditional reduction.  It is substantially smaller
than computing the full endomorphism algebra or continuing large QPA
approximations.

## From the coevaluation to the phantom projection

Let

```text
E = <O_X,D_1,...,D_10,F,2F>,
Q = T_q = O_X(-16H+5 sum E_i) = O_X(F-K_X).
```

The three-map coevaluation and its vector-bundle cokernel are the first right
mutation `R_O(Q)`.  Continuing minimal left approximations by
`D_1,...,D_10,F,2F` computes the total right mutation

```text
Z = R_E(Q) in ^perp E = S_X^{-1}(E^perp).
```

Thus `Z=0` exactly when `Q` belongs to `E`.  If `Z` is nonzero, its fold
`Fold(Z)` is a nonzero Gorenstein-projective `Lambda`-module and satisfies

```text
underline Hom_Lambda(Fold(Z),N_i)=0
```

for all thirteen exceptional folds `N_i`.

The numerical mutation is invisible at the end, as it must be for a phantom.
In `K_0(X)` one has

```text
[Q] = 3[O] - sum_i[D_i] + 12[F] - 4[2F].
```

The successive Euler multiplicities are `3`, then `1` for each `D_i`, then
`12`, then `4`, and the final class is zero.  Hence `K_0`, Hochschild homology,
and other additive invariants cannot decide whether `Z` is zero.

## Why nonzero `Z` forces diagonal return

Dualize.  The orthogonality above becomes

```text
underline Hom_{Lambda^op}(D N_i,D Fold(Z))=0.
```

Write the fold exact sequence as

```text
0 -> D Fold(Z) -> D Q_Z -> D Fold(Z) -> 0,
```

where `Q_Z` is projective over `Lambda`.  Applying
`Hom_{Lambda^op}(D M,-)` is exact at the right end: its stable cokernel is zero
on the projective summands and is zero on every `D N_i` by orthogonality.
Therefore the corresponding `A^op`-module

```text
H_Z = Hom_{Lambda^op}(D M,D Fold(Z))
```

has a one-periodic projective resolution

```text
0 -> H_Z -> projective -> H_Z -> 0.
```

The finite right-mutation tower is precisely the finite initial part of the
left `q`-simple resolution, so `H_Z` is an eventual syzygy of that simple.

It remains to check its `q` component.  If `Z` is represented by a nonzero
minimal bounded complex with underlying projective `Gamma`-module `P`, then

```text
Hom_Lambda(Fold(Z),P_q Lambda) ~= Hom_Gamma(P,P_q Gamma).
```

The isomorphism is explicit: a map from a differential projective `(P,d)` to
the contractible module on `P_q` is determined by an arbitrary Gamma-map
`P->P_q`, with the other component forced by composition with `d`.  In the KLS
quiver there is a surviving path from the source `q` to every vertex, hence
`Hom_Gamma(P_v,P_q)` is nonzero for every indecomposable projective `P_v`.
Since `P` is nonzero, the displayed Hom space is nonzero.  By duality this is
the `q` component of `H_Z`.

Thus `e_q H_Z != 0`, and periodicity gives

```text
e_q Omega_A^n(S_q) != 0
```

for all sufficiently large `n`.  Armenta's syzygy-return criterion then makes
`A` infinite `+`.

## Why the standard early exits do not decide membership

1. **One-periodic singularity is not enough by itself.**  Chen's
   partial-resolution construction does not automatically make the
   endomorphism algebra Iwanaga--Gorenstein; Chen gives non-Gorenstein partial
   resolutions in arXiv:1307.6915v1, TeX lines 179--210 and 223--235.  Without
   a high-degree Ext/singularity comparison for `A`, a periodic singular
   identity cannot simply be read as ordinary diagonal Ext.
2. **SCC reduction does not split the algebra.**  In the exact `GF(41)` loop
   profile, every projective epsilon endomorphism factors nontrivially through
   every exceptional fold except `P_q` through `Fold(2F)`.  Hence every
   projective and every fold have nonzero maps both ways through the connected
   network, so the Gabriel quiver of `A` is strongly connected.  On the other
   hand, ordered projective pairs have zero Peirce components (for example no
   map runs against the source ordering), so Armenta's all-Peirce-nonzero
   criterion does not apply.

## Next move

Decide `Q in E` without additive invariants.  Two concrete routes remain:

1. construct the bounded right-mutation complex through the mutually
   orthogonal `D_i`, then `F`, then `2F`, and test whether its final minimal
   complex is zero;
2. use Krah's height/normal-Hochschild complex.  The identity
   `Q=O(F-K_X)=S_X^{-1}(O(F))[2]` places this exact line bundle on the
   anticanonical/Serre boundary used by the height computation, so that
   computation may detect its nonzero phantom projection directly.

No tau-Han verdict is claimed until this membership test is settled.
