# Middle-summand state sum and the boundary Hom obstruction

Date: 2026-08-31T02:48:04+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Continue Claims 56--63 in the terminal representation-finite category.  This
note coordinates the local matchings so that every middle summand of every
three-mesh has exactly one role.  Summing the resulting short exact sequences
gives a global identity in `K_0(A)`.  This is `proved/agent` and cover-free.

The note also tests the strongest natural interpretation of the remaining
finite-orbit boundary hook.  Ordinary stitches give nonzero stable morphisms
between normalized endpoint labels, but boundary pairs need not admit any
morphism in either direction.  The explicit obstruction is
`verified-computationally` over `GF(2)` and transfers to the corresponding
representation-directed incidence algebra over an algebraically closed field.

## 1. Separating the complementary middle indices

At a three-middle almost-split sequence, retain the notation

```text
0 -> A -> B_1 direct_sum B_2 direct_sum B_3 -> X -> 0,
P={upper monic indices},             Q={lower monic indices}.
```

Every opposed upper/lower pair with indices `i!=j` has a complementary third
index `k`.  Choose the monic matching, epic matching, and, at a
nonmonochromatic mesh, the ordinary unmatched mono--epi pair so that all of
their complementary third indices are distinct.  Then exactly `d-1` indices
are unused, where `d=q-p`.  Call their summands the **reserve summands**.

Up to a simultaneous permutation of `{1,2,3}`, the choices are as follows.
An entry `ij` means upper index `i`, lower index `j`; its token is the
remaining summand.

```text
type   monic pairs   epic pairs    ordinary pair   reserve summands
00     -             12,23,31      -               -
01     -             12,23         31              -
02     -             13            21              B_1
03     -             -             12              B_1,B_2
12     31            23            12              -
13     12            -             31              B_1
23     13,21         -             32              -
33     12,23,31      -             -               -
```

For type `12`, Claim 62's exactness refinement has been used: `P={3}` and
`Q={1,2}`.  The table proves the assertion for all realizable configurations,
because any other configuration is obtained by permuting the indices.  It
partitions the three middle summands at every mesh into

1. a monic or epic matched-passage token;
2. the ordinary mixed-bridge token, at a nonmonochromatic mesh; or
3. one of the `d-1` reserve tokens.

Thus the number of reserve summands is exactly the local magnitude reserve,
not merely an abstract unmatched-port count.

## 2. The exact state sum

Every chosen same-colour passage has the short exact sequence of Claim 56.
For a monic path, moving from its one-mesh source to its endpoint increases
the cokernel class by the sum of its passage tokens.  For an epic path, the
kernel class increases by the sum of its passage tokens.  Hence, after
summing over all paths,

```text
[boundary endpoint charges]
 + [unmatched nonmonochromatic endpoint charges]
 = [one-mesh source charges] + [matched-passage tokens].                 (1)
```

At each nonmonochromatic mesh, split the unmatched endpoints into the one
ordinary mono--epi pair and the extra endpoints.  Claim 63's bridge gives

```text
[ordinary upper epic kernel]+[ordinary lower monic cokernel]
  =[ordinary third middle summand].                                    (2)
```

At a one-mesh source ending at `Y`, its two source charges are `tau Y` and
`Y`, and its almost-split sequence gives

```text
[tau Y]+[Y]=[the one middle summand].                                  (3)
```

Let `partial` be the multiset of actual kernel and cokernel charges at the
injective and projective boundaries.  Let `E`, `O`, `R`, `S`, and `T` be,
respectively, the multisets of extra unmatched endpoint charges, ordinary
third summands, reserve summands, one-mesh middle summands, and all
three-mesh middle summands.  Applying `(2)`--`(3)` to `(1)` and using the
partition from Section 1 gives the exact identity

```text
sum_[C in partial] [C] + sum_[C in E] [C]
 + 2 sum_[B in O] [B] + sum_[B in R] [B]
 = sum_[B in S] [B] + sum_[B in T] [B]                 in K_0(A).       (4)
```

The multiplicities are literal.  In particular,

```text
|partial|=2ell,       |E|=2R,       |R|=R,
|S|=E_1,              |T|=3E_3,
R=sum_(X nonmonochromatic)(q_X-p_X-1).
```

Identity `(4)` is a cover-free algebraic realization of the entire
alternating network.  It does not by itself prove the unweighted inequality:
the function which assigns `1` to every indecomposable is not additive on
`K_0`.  A successful use of `(4)` must exploit the exact filtrations or a
module-order property, not merely apply composition length.

## 3. Ordinary connectors have a stable direction

For an ordinary connector, write Claim 63's bridge as

```text
0 -> K -> B -> V -> 0.
```

Its nonsplit class is nonzero in `Ext^1(V,K)`.  Auslander--Reiten duality
therefore gives a nonzero stable morphism

```text
tau^(-1)K -> V.                                                        (5)
```

At a one-mesh source the normalized epic label and monic label are both the
mesh endpoint `Y`.  Thus all nonboundary connectors admit an intrinsic
normalized relation: equality at a source and `(5)` at an ordinary stitch.

## 4. Finite-orbit boundary hooks do not have a stable direction

The analogous assertion for the finite arrow-orbit pairing of Claim 36 is
false.  Let `A` be the incidence algebra of the poset with Hasse arrows

```text
0->1, 0->2, 0->5, 1->4, 2->4, 3->4.                                  (6)
```

The focused exact diagnostic over `GF(2)` finds two finite arrow orbits whose
normalized injective-end and projective-end labels are, in opposite orders,

```text
L=(0,0,0,1,0,0),                V=(1,1,1,0,1,0).                       (7)
```

Both `Hom(L,V)` and `Hom(V,L)` are zero.  This is also immediate from the
disjoint supports in `(7)`.  The verifier checks that the AR quiver is
directed.  Kasjan--Kosakowska's integral-specialization theorem preserves
its dimension-labelled AR quiver and boundary irreducibles over an
algebraically closed field, while the disjoint-support Hom vanishing remains
literal.  Hence neither direction of `(5)` can be imposed on boundary pairs
in the campaign's field scope.

There is also no unoriented extension replacement.  Take the hereditary
Dynkin `D5` path algebra

```text
0->1->4<-2,                  3->4.                                  (8)
```

Two finite arrow orbits pair `S_2` and `S_3` in opposite orders.  The two
simples have zero Hom and zero `Ext^1` in both directions.  Since `(8)` is
hereditary, their higher Ext groups vanish as well.  Thus the paired boundary
labels can be completely derived-orthogonal: the full arrow-orbit interval,
not a relation between its endpoint labels, is the irreducible boundary datum.

Exact verifier and manifest:

- [`verify_boundary_pair_hom_obstruction.py`](../../../experiments/magnitude-module-categories/verify_boundary_pair_hom_obstruction.py)
- [`boundary-pair-hom-obstruction.md`](../../../results/magnitude-module-categories/boundary-pair-hom-obstruction.md)
- local output
  `data/magnitude-module-categories/boundary-pair-hom-obstruction.json`

The exact command is

```text
uv run python \
  experiments/magnitude-module-categories/verify_boundary_pair_hom_obstruction.py \
  --output data/magnitude-module-categories/boundary-pair-hom-obstruction.json
```

The computation uses the `qpa` Python binding 0.1.0, right modules, `GF(2)`,
left-to-right path composition, and uncapped knitting.

Source locator: Stanislaw Kasjan and Justyna Kosakowska, *On Lie algebras
associated with representation directed algebras*, arXiv:0902.3348v1,
`arxiv-source.tex` lines 750--779 and 783--856.

## 5. Revised frontier

The local exact network is now complete: matched passages, ordinary
connectors, sources, and reserve tokens all have explicit short exact
sequences and the state sum `(4)`.  The remaining nonlocal datum is exactly
the finite-orbit boundary permutation.  It cannot be replaced by equality,
factor order, Hom orientation, stable-Hom orientation, or even an unoriented
extension relation.

Two further local shortcuts also fail in the exact incidence corpus: a
one-mesh source can have both colour paths end at boundaries, and it can have
both end at ordinary connectors.  Therefore boundary edges cannot be paired
off source by source.  The next viable target is a boundary-permutation-aware
exact-network argument: extract from a deficient Hall tree an impossible
pre-sectional/no-hook configuration after retaining the full finite-orbit
intervals and their permutation.  Discarding those intervals loses the only
datum not already controlled by Claims 56--64.

## Canonical implications

- Add the complementary-third-index partition and state sum `(4)` as
  Claim 64.
- Record the field-independent boundary zero-Hom and hereditary
  derived-orthogonality obstructions as Claim 65.
- Keep the Hall theorem open.  Ordinary and source connectors are now
  homologically controlled; the finite-orbit boundary permutation is the
  exact residual obstruction.
