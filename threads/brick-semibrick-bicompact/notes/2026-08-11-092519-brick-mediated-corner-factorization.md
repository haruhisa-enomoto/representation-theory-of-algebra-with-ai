# A minimum-rank stable corner is a brick-mediated Yoneda product

Date: 2026-08-11T09:25:19+09:00
Agent: codex

## Result

Retain the canonical presentations from claim 50,

```text
0 -> K --i--> D -> C -> 0,       0 -> B -> U --q--> Q -> 0,       (1)
```

and write

```text
Corner(K,Q)=Hom_A(K,Q)/(Hom_A(D,Q)i+q Hom_A(K,U)).                (2)
```

Let `phi:K->Q` represent a nonzero class in (2), and factor it through its
image as

```text
K --p->> M --j>-> Q,             M=im(phi).                       (3)
```

Push the first extension in (1) out along `p` and pull the second extension
back along `j`.  Denote the resulting classes by

```text
alpha_phi in Ext^1_A(C,M),       beta_phi in Ext^1_A(M,B).        (4)
```

Then both classes are nonzero and the corner class is the nonzero Yoneda
product

```text
delta(phi)=beta_phi alpha_phi in Ext^2_A(C,B).                    (5)
```

In particular, if `phi` has minimum positive rank among all maps `K->Q`,
then claim 40 makes `M` a brick.  Every nonzero stable corner whose coset
meets the global minimum-rank locus therefore factors nontrivially through a
brick in two consecutive first-extension degrees.

There is a useful torsion-pair trichotomy for this brick image.

- If `M` belongs to `T`, filtration of `M` by relative `T`-simples gives a
  relative `T`-simple `C'` with `Ext^1_A(C,C')!=0`.
- If `M` belongs to `F`, filtration of `M` by relative `F`-simples gives a
  relative `F`-simple `B'` with `Ext^1_A(B',B)!=0`.
- If `M` belongs to neither half, its torsion decomposition
  `0->tM->M->fM->0` is nonsplit and has two nonzero proper terms.  Thus the
  corner descends to a strictly smaller mixed brick carrying a nontrivial
  cross-boundary decomposition.

Consequently the only stable-corner case not yet reduced to a brick-mediated
first-extension path or to a smaller mixed brick is the strict rank-floor
case: every globally minimum-rank nonzero map `K->Q` lies in the denominator
of (2).

## Proof

Let `d in Ext^1_A(C,K)` and `u in Ext^1_A(Q,B)` be the classes of the two
rows of (1).  By definition, the connecting map of claim 50 sends `phi` to

```text
delta(phi)=phi^*(u) d.                                             (6)
```

With `phi=jp`, functoriality and the interchange law for pushout and
pullback give

```text
phi^*(u) d=p^*j^*(u) d=j^*(u) p_*(d)=beta_phi alpha_phi.           (7)
```

Claim 50 identifies (2) injectively with its image under `delta`.  Hence
`delta(phi)!=0`.  Equation (7) then forces both factors in (4) to be
nonzero, proving (5).  The minimum-rank assertion is exactly claim 40.

Suppose now that `M` belongs to `T`.  Choose a finite filtration of `M` by
relative `T`-simples.  At a last step

```text
0 -> M_(r-1) -> M_r -> C_r -> 0
```

the long exact sequence contains

```text
Ext^1_A(C,M_(r-1)) -> Ext^1_A(C,M_r) -> Ext^1_A(C,C_r).
```

Starting with `alpha_phi!=0`, either its image on the right is nonzero or it
lifts one step down.  Finite descent produces a factor `C'` with the first
asserted same-side extension.  Applying the contravariant long exact
sequence to a relative-`F` filtration of `M` and starting with
`beta_phi!=0` proves the dual assertion when `M` belongs to `F`.

Finally suppose that `M` lies in neither half.  Its torsion decomposition has
nonzero torsion submodule `tM` and nonzero torsion-free quotient `fM`, both
of smaller dimension.  If it split, the projection onto either summand would
give a nontrivial idempotent of the brick `M`, which is impossible.  This
proves the trichotomy.

## The fixed-mediator tensor map

For any module `N`, set

```text
L_N=Hom_A(K,N)/Hom_A(D,N)i,
R_N=Hom_A(N,Q)/q Hom_A(N,U).                               (8)
```

Composition induces a bilinear map, naturally balanced over `End_A(N)`,

```text
R_N tensor_(End_A(N)) L_N -> Corner(K,Q),
                                   [j] tensor [p] |-> [jp].       (9)
```

Indeed, changing `p` by a map extending across `i` changes `jp` by the first
denominator in (2), while changing `j` by a map lifting through `q` changes
`jp` by the second.  The two connecting maps identify `L_N` with a subspace
of `Ext^1_A(C,N)` and `R_N` with a subspace of `Ext^1_A(N,B)`, and under
these identifications (9), followed by `delta`, is the Yoneda product.

The balancing relation is `[jh] tensor [p]=[j] tensor [hp]`.  This tensor
description separates two possible sources of a corner family:
variation of quotient maps `K->N` and variation of embeddings `N->Q`.  If
one fixed brick mediator accounts for a corner subspace of dimension at
least two while one of the two factors in (8) is one-dimensional, the other
factor has dimension at least two.  When that larger factor is a same-side
extension space between Hom-orthogonal bricks, claim 38 gives an infinite
semibrick.

## QPA diagnostic

The bounded `GF(2)` target

```text
A=GF(2)(1 ⇉ 2 ⇉ 3)/(ab,ad+cb)
```

contains both behaviors.  For the oriented pair `C_0,B_6`, the unique map
`K_6->Q_3` lies in the first denominator, so the corner is zero and the
class survives in `Ext^2(D_10,B_6)` before reaching the aligned pencil of
claim 49.  For `C_0,B_2`, QPA instead gives

```text
dim Hom(K_6,Q_12)=2,       denominator rank=1,       dim Corner=1.
```

All three nonzero maps over `GF(2)` have global minimum rank one, and two of
them survive the denominator.  Thus the corner is represented by a brick
image; here that image is the relative `T`-simple `C_1`, and the same-side
space has `dim Ext^1(C_0,C_1)=2`, recovering the already known extension
pencil.  This is a bounded diagnostic, not evidence for a universal
minimum-rank-survival assertion.

The exact command was

```text
env PYTHONDONTWRITEBYTECODE=1 \
  QPA_DERIVE_UPPER=1 QPA_ANALYZE_CYCLES=1 QPA_PRINT_EXT2=1 \
  QPA_PRINT_CORNERS=1 QPA_ONLY_FORCED_CYCLES=1 \
  QPA_PRINT_CANDIDATES=1 \
  uv run python \
  .research-scratch/brick-semibrick-bicompact/2026-08-10-minimal-pair/search_canonical_pairs.py \
  5 3 3 2 2 6,1
```

It used right modules in QPA's row-vector convention, the Python `qpa`
package 0.1.0 backed by the source-faithful Rust port at commit
`d4ffd70968eda61600923d304a46320b48b1d6dd`, and the relation-basis convention
`6=ad+cb`, `1=ab`.

## Canonical implications

- A stable corner with a globally minimum-rank representative is not an
  opaque degree-two obstruction: it is a nonzero Yoneda product through a
  brick.
- If that brick lies in one torsion half, the corner forces a same-side
  first extension between relative-simple factors; otherwise it supplies a
  strictly smaller mixed brick with nonsplit torsion decomposition.
- The unresolved corner residue is the strict rank-floor case in which the
  entire global minimum-rank locus is absorbed by the canonical
  factorization denominator.
