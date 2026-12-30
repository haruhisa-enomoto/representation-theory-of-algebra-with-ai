# Dimension-24 exclusion at global dimension at most three

Date: 2026-07-24T14:18:43+09:00
Agent: codex, with independent audits by `dim21_arithmetic_pilot` and
`dim21_independent_math`
Status: proved/agent, with exact frontier and profile arithmetic verified
computationally

## Outcome

There is no split basic finite-dimensional algebra over any field with two
simple modules, dimension `24`, Cartan determinant `-1`, and global
dimension at most three. Equivalently, every such algebra has

```text
gldim(A)>3.
```

This does not assert infinite global dimension.

## Complete Cartan and arrow frontier

For a repository Cartan matrix

```text
C=[[a,b],[c,d]],       a+b+c+d=24,       ad-bc=-1,
```

the six positive labeled solutions form three orbits under opposition and
simultaneous vertex interchange:

```text
[[1,4],[4,15]],       [[2,5],[5,12]],       [[5,6],[6,7]].
```

Claim 14 gives no arrow pair for the first representative. The second has
the four pairs

```text
(3,3), (3,4), (4,3), (4,4),
```

but its coarse required and available off-diagonal second Betti bounds are
respectively

```text
(8,8)>(1,1),  (8,9)>(1,3),
(9,8)>(3,1),  (9,9)>(3,3).
```

It is therefore excluded without profile enumeration.

For the remaining symmetric matrix

```text
C=[[5,6],[6,7]],       C^(-T)=[[-7,6],[6,-5]],
```

Claim 14 leaves the sixteen ordered pairs in `{2,3,4,5}^2`. The coarse
Betti screen removes exactly those with an entry two. Opposition normalizes
the nine survivors to

```text
(3,3), (4,3), (5,3), (4,4), (5,4), (5,5).       (1)
```

## Exact radical-layer profiles

For (1), the two positive even-layer budgets are `(4,6)`, the
off-diagonal budgets are `(6,6)`, and the higher odd-layer budgets are
`(6-m,6-n)`. If a degree-nine layer were nonzero, splitting repeatedly
after two arrows would force positive layers in degrees `3,5,7,9` at the
same source. That would consume at least four higher odd dimensions,
whereas each budget is at most three. Hence `J^9=0`.

The maintained layer enumerator gives:

| Direct arrows | Necessary profiles | Sharp cap in the list |
|---|---:|---:|
| `(3,3)` | `161` | `J^9=0` |
| `(4,3)` | `81` | `J^8=0` |
| `(5,3)` | `23` | `J^6=0` |
| `(4,4)` | `51` | `J^7=0` |
| `(5,4)` | `22` | `J^6=0` |
| `(5,5)` | `14` | `J^5=0` |
| **Total** | **`352`** | |

These are necessary oriented Peirce-layer profiles, not isomorphism
classes and not assertions of realizability.

## Euler and relation capacities

Use left simples, and let `B_r(i,j)` be the multiplicity of `P_j` in
degree `r` of the minimal resolution of `S_i`. If `gldim(A)<=3`, the
Euler identity and the displayed inverse transpose require

```text
B2_01>=m+6,       B2_10>=n+6.                    (2)
```

Write `H_(e,i)` for the source-`i` degree-`e` quotient-dual radical layer
and `h_(e,i)=dim H_(e,i)`. Initial-degree filtration gives the
endpoint-preserving surjection from graded minimal relations onto the
associated graded of actual minimal relations, so filtered tails cannot
increase `B_2`.

For an odd degree `e+1`, first/last deletion puts the raw intersection
`K_(e+1,i)` inside the two relevant tensor products, with graded minimal
relation count

```text
rho_(e+1,i)=dim K_(e+1,i)-h_(e+1,i).
```

The overlap-product lemma sharpens its upper bound to

```text
dim K_(e+1,i)
 <= min(q_i min(h_(e,0),h_(e,1)),
        h_(e,0)h_(e,1)),                         (3)
```

where `(q_0,q_1)=(m,n)`.

The ordinary graded deletion capacities exclude `84` profiles, and (3)
excludes another `170`. It remains to rule out `98` purely numerical
non-exclusions.

## Cubic lower bounds and contraction ranks

Put

```text
U=(arrows 0->1)*,       dim U=m,
V=(arrows 1->0)*,       dim V=n,
E=H_(2,0)<=U tensor V,  dim E=a,
F=H_(2,1)<=V tensor U,  dim F=f.
```

The raw cubic intersections are

```text
K_0=(E tensor U) intersect (U tensor F),
K_1=(F tensor V) intersect (V tensor E).         (4)
```

For source `i`, let `L_i` be the sum of all degree-five-and-higher
relation capacities retained after (3), and let `R_i` be the required
quantity from (2). A hypothetical `gldim<=3` realization must then satisfy

```text
dim K_i >= kappa_i:=R_i-L_i+h_(3,i).             (5)
```

There is a useful general quotient-map inequality. If
`alpha in U*` contracts `E` to an `r`-dimensional subspace of `V`, the map

```text
D_0:E tensor U -> U tensor ((V tensor U)/F)
```

has kernel `K_0` and rank at most `am-kappa_0`. Contracting its first
factor by `alpha` gives the image of
`c_alpha(E) tensor U` modulo `F`, of dimension at least `rm-f`. Therefore

```text
rm-f <= am-kappa_0.                              (6)
```

Applying the same argument to

```text
D_1:V tensor E -> ((V tensor U)/F) tensor V
```

gives, for every right contraction of rank `s`,

```text
sn-f <= an-kappa_1.                              (7)
```

The exact residual arithmetic is especially simple:

| `a=dim E` | Profiles | Cubic lower bounds | Consequence of (6)--(7) |
|---:|---:|---|---|
| `2` | `40` | `kappa_0=kappa_1=2f` | both contraction spaces have upper rank one |
| `3` | `43` | each `kappa_i>=f+6` | both contraction spaces have upper rank one |
| `4` | `15` | `kappa_0=kappa_1=12>2f` | both contraction spaces have upper rank two |

Here `m,n<=5`, so the stated strict rank bounds follow immediately.

## The two-sided contraction obstruction

If both contraction spaces of `E` have upper rank one, the elementary
rank-one matrix-space dichotomy says that each has either a common image
line or a common kernel hyperplane. Their common kernels are zero because
`E` embeds in `U tensor V`. Thus `E` has both a fixed left factor and a
fixed right factor, so it lies in a one-dimensional pure-tensor line. This
contradicts `a>=2`.

It remains to handle `a=4`. The following lemma is the only bounded-rank
input.

**Two-sided upper-rank-two lemma.** If `E<=U tensor V` has dimension four
and every left and right contraction of `E` has rank at most two, then

```text
E=A tensor B
```

for two-dimensional subspaces `A<=U` and `B<=V`.

To prove it over an arbitrary field, first extend `E,F,U,V` to an
algebraic closure. Tensor intersection is the kernel of a difference map,
so flat base change preserves both intersections in (4) and their
dimensions. Reapply (6)--(7) over the extension for every new covector;
this is not an unsupported assertion that upper rank is invariant under
field extension.

Consider the left-contraction space as a subspace of `Hom(E,V)`, and
restrict its target to the span of all images. It is reduced: its common
kernel is zero and its target is its essential range. The classification
of upper-rank-one spaces already puts the essential range in a line if
the upper rank is at most one. Otherwise the upper rank is two. The
classification of reduced upper-rank-two matrix spaces says that, when
source and target both have dimension greater than two, it is either
contained in the compression space `R(1,1)` or is primitive. The
primitive case is the `3 by 3` alternating matrix space, impossible
because the operator source `E` has dimension four. In the `R(1,1)` case,
a hyperplane
`H<=E` is sent by every left contraction into one fixed line `kv<=V`.
Thus

```text
H<=U tensor kv.
```

A right contraction nonzero on `v` is injective on this
three-dimensional hyperplane, contradicting its upper rank two.
Consequently the essential right support of `E` has dimension at most
two. The symmetric argument bounds its essential left support by two.
Since `dim E=4`, both supports have dimension two and `E` is their full
tensor product. This proves the lemma.

The bounded-rank classification and reduction were checked against:

- M. D. Atkinson, *Primitive spaces of matrices of bounded rank. II*,
  J. Austral. Math. Soc. Ser. A **34** (1983), 306--315, especially the
  field-size convention and Theorem B; Benson derivative
  `atkinson-primitive-spaces-bounded-rank-ii.txt`.
- C. de Seguins Pazzis, *Primitive spaces of matrices with upper rank two
  over the field with two elements*, arXiv:1405.1575v3, definitions and
  the rank-two reduction at source lines
  `157--191`
  and
  `204--235`.

Apply the lemma to the final fifteen profiles. From (4),

```text
K_0
 =A tensor (F intersect (B tensor U)),
dim K_0<=2f<12,
```

contradicting (5). Hence all `98` residual profiles are impossible.

The program applies the stronger rank-one test first; three of the
`a=4` profiles already fail there. Its exclusive final partition is

```text
 84 graded deletion-capacity exclusions,
170 overlap-product-capacity exclusions,
 86 two-sided rank-one exclusions,
 12 two-sided upper-rank-two compression exclusions.
```

## Exact computation record

The exact command was

```text
uv run python experiments/cartan-determinant-counterexample/rank-two-dimension24-gldim3-profile-filter.py > data/cartan-determinant-counterexample/rank-two-dimension24-gldim3-profile-filter.json
```

The run used Python `3.12.11`, the maintained Cartan-frontier,
radical-layer, and Betti-capacity libraries, and no QPA backend. The
machine artifact records all six labeled Cartan matrices, three symmetry
orbits, every Claim-14 arrow pair, all `352` profiles, their exact
capacity data, and the final contraction certificate. Both independent
audits reproduced the `98`-profile contraction partition and found no
survivor.

Evidence:

- `rank-two-dimension24-gldim3-profile-filter.json`
- [`rank-two-dimension24-gldim3-profile-filter.py`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension24-gldim3-profile-filter.py)
- [`rank-two-dimension24-gldim3-profile-filter.md`](../../../results/cartan-determinant-counterexample/rank-two-dimension24-gldim3-profile-filter.md)
- [`layers.py`](../../../lib/cartan_rank_two/layers.py)
- [`betti.py`](../../../lib/cartan_rank_two/betti.py)

## Canonical implications

- Close the complete split-basic rank-two dimension-24 frontier at
  `gldim<=3` over every field.
- Reuse the cubic-lower-bound contraction inequalities before invoking
  profile-specific product saturation in later dimensions.
- Add the two-sided upper-rank-two lemma to the durable rank-two toolkit;
  it is a field-independent structural consequence after the explicit
  base-change-and-rederivation step above.
