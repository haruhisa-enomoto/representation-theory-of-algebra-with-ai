# A rational genus-one Genocchi-series conjecture

Date: 2026-08-13T16:22:44+09:00
Agent: codex
Type: structural reduction, conjecture, and exact computation
Strand: QNEG

## Summary

Let

```text
J_n(t)=sum_(D-cycles sigma on [2n])
          t^{(ell(sigma)-n+1)/2},
A_1(x)=sum_(n>=1)[t]J_n(t)x^(n-1).
```

Claim 31 identifies the exponent as a Hurwitz genus, and the crossing theorem
in the companion note identifies it intrinsically as

```text
{1-cpeak+ucross+lcross}/2.
```

Write `B=B(x)` for the outer-edge terrain-tree series, so that

```text
B=x/(1-2B),                 T=1/(1-B).                (1)
```

The exact data suggest the following compact formula.

### Conjecture

Put

```text
Q(B)=4-3B+5B^2+2B^3-B^5-B^6.
```

Then

```text
A_1(x)
 =B^3 Q(B)/{(1-B)^3(1-2B)^3(1-4B)}.                 (2)
```

Equivalently, if `C(x)` counts genus-one outer pieces whose ambient outer
edge lies in the theta core, then

```text
C(x)=B^3 Q(B)/{(1-B)(1-2B)^4}.                       (3)
```

The structural reductions relating `A_1` to `C` are `proved/agent` below.
The rational evaluation (3), and hence (2), is `open`; it is
`verified-computationally` in the complete range `4<=n<=11`.

The first genus-one coefficients are

```text
4, 73, 902, 9459, 90860, 827756, 7285652, 62628698.
```

Formula (2) predicts the next value `529371962`.

## 1. The genus-one outer-piece reduction

The maximum-neighbor decomposition of Claim 29 applies to every connected
terrain graph.  Let `O(x)` count genus-one connected outer pieces, with size
equal to vertices minus one.  Genus is additive over the one-point gluings
in this decomposition.  A genus-one connected graph therefore has a unique
genus-one outer piece, with an arbitrary sequence of tree outer pieces on
each side.  Hence

```text
A_1=T^2 O.                                             (4)
```

Split `O` according to the status of its ambient outer edge.  Claim 32 says
that a genus-one graph has one theta block and only bridges outside it.
Thus the outer edge either lies in the theta block, contributing `C`, or is
a bridge.

Delete an outer bridge.  Color every remaining vertex by the endpoint
component containing it, and split the binary word into maximal runs as in
Claim 29's outer-tree decomposition.  Block additivity implies that exactly
one run has genus one and all other runs are nonempty terrain trees.  If
`U=T-1`, choosing the color of the distinguished run and placing arbitrary
alternating tree runs before and after it gives

```text
bridge contribution=2x A_1/(1-U)^2.                  (5)
```

The construction is reversible: glue the run trees at their color endpoint
and restore the outer bridge.  Thus (5) has no overcounting.

Using (1) and (4), equation `O=C+bridge contribution` becomes

```text
O=C+{2B^2/x}O,
O=C(1-2B)/(1-4B).                                    (6)
```

Consequently

```text
A_1={C(1-2B)}/{(1-B)^2(1-4B)}.                       (7)
```

Equations (4)--(7) prove that the entire genus-one problem has only one new
state beyond the terrain-tree grammar: the theta-outer series `C`.  Formula
(2) is algebraically equivalent to (3).

## 2. A positive reduced form

Although the numerator `Q` has two negative coefficients, (3) is equivalent
to

```text
(1-2B)^4 C(x(B))/B^3
 =4+B+6B^2+8B^3+8B^4+7B^5+6B^6/(1-B).               (8)
```

Thus the conjecture predicts the reduced theta-scheme row

```text
4,1,6,8,8,7,6,6,6,... .                              (9)
```

The factor `B^3` represents the three mandatory branch-to-branch
connectors of a theta core.  The exponent four on `(1-2B)^(-1)` is consistent
with peeling independent left/right-coloured outer-tree sequences from the
four exposed sides of the two branch vertices.  Claim 32's finite path
templates then leave a one-parameter reduced central scheme.  This gives a
concrete prospective proof of (8), but the uniqueness and the eventual six
surviving schemes have not yet been proved.  They are therefore motivation,
not evidence for an all-rank status upgrade.

The complete computation through `n=11` certifies the first eight entries

```text
4,1,6,8,8,7,6,6
```

of (9).  In particular, the assertion that the tail remains six is still a
genuine prediction.  An earlier shorter rational guess agreed through
`n=9` and failed by six at `n=10`; retaining `n=10,11` in the present closed
scope is a deliberate guard against that first false fit.

## 3. Exact canonical theta growth

Every genus-one terrain preimage has a unique one-cycle theta `2`-core by
Claim 32.  Repeatedly delete the smallest-labelled off-core leaf.  Deleting
such a bridge preserves both the terrain property and the standardized theta
core.  The resulting deletion history is canonical.

The verifier reverses these histories.  Starting from every theta path
template in Claim 32, it inserts a new leaf in every order gap and at every
possible parent, checks every crossing involving the new bridge, and retains
the insertion precisely when the new leaf is the canonical one.  Therefore
each graph is produced exactly once.  The output records the complete split
by total size, core size, and the eight branch-position categories.

The exact totals are

| `n` | `[t]J_n(t)` | `C_n` |
|---:|---:|---:|
| 4 | 4 | 4 |
| 5 | 73 | 57 |
| 6 | 902 | 582 |
| 7 | 9459 | 5220 |
| 8 | 90860 | 43896 |
| 9 | 827756 | 356071 |
| 10 | 7285652 | 2826830 |
| 11 | 62628698 | 22143354 |

Here `C_n=[x^(n-1)]C(x)`.  Formal-series arithmetic in the same executable
expands (2)--(3) and asserts agreement with every complete row.

The command is

```text
rustc -O \
  experiments/type-a-pretorsion-combinatorics/terrain_genus_one_series.rs \
  -o /tmp/terrain_genus_one_series

/tmp/terrain_genus_one_series \
  --through 11 \
  --output-json \
  data/type-a-pretorsion-combinatorics/terrain_genus_one_series_v1.json
```

The exact scope and core-stratum data are summarized in
`results/type-a-pretorsion-combinatorics/terrain_genus_one_series_v1.md`.

## 4. Paper-facing significance and next proof targets

This conjecture is not detached enumeration.  Claim 3 identifies terrain
graphs as the Boolean-cube quotient of image-closed subcategories of the
equioriented type-A algebra.  Claims 4 and 31 then identify its D-cycle slice
with the first-kind Genocchi family and the tree term with the generalized
Catalan genus-zero layer.  Formula (2) says that the first correction to this
planar term may already be rational in the same marked-Dyck tree coordinate
`B`.

There are two structurally different proof routes:

1. complete the four-slot theta reduction suggested by (8), using the
   explicit ordered path templates of Claim 32;
2. use the crossing formula to enumerate one-cycle D-permutations satisfying
   `ucross+lcross=cpeak+1`, possibly by refining the Laguerre-digraph
   continued-fraction construction only at this first crossing excess.

Either proof would turn Claims 32--34 from the first three decoration layers
into shadows of one closed all-decoration theorem.  A counterexample to (2)
would also be informative: it would locate the first additional theta state
not visible in the four-slot reduction.

## Canonical implications

- Record the all-rank structural reduction (4)--(7).
- Record (2)--(3) as an open rational genus-one conjecture, verified exactly
  through `n=11`.
- Replace fixed-decoration extension as the main opportunity by proving or
  refuting the full reduced theta-scheme formula (8).
