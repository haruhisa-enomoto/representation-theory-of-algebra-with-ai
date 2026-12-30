# Union-relative diamond arrows and the stronger D03 conclusion

Date: 2026-09-07T11:33:03+09:00
Agent: Codex
Status: proved/agent; not yet Lean checked

## Result and scope

This repairs the [D03--D04 occurrence handoff](2026-09-07-111039-d03-d04-union-relative-arrow-handoff.md)
for Proposition 7.1(3). The repair has two parts.

1. If two actual diamonds share a displayed ray, all their displayed rays
   remain relative arrows in the full subcategory on the union of their
   objects. This supplies the two-window `FiniteSeparatedOccurrence.RelativeData`
   needed by D03, including its ordinary-algebra interpretation.
2. D03 then gives a stronger conclusion than the printed private-pair
   statement: distinct actual diamonds share **no displayed ray**. All four
   opposite-pair rows surviving the uncoloured graph test identify a nondeep
   contour arrow with a deep return. Consequently D04 is not needed for
   Proposition 7.1(3).

Here an *actual diamond* means a diamond obtained from the residual nondeep
essential contours after the repaired Proposition 7.1(1)--(2), with the
endpoint and fullness data from Proposition 6.4 retained. It does not mean
an arbitrary instance of the weaker six-relative-arrow `BoundedDiamond`
record. In particular, its four forward arrows are ordinary arrows of the
ambient ray quiver. The two returns are not assumed ordinary.

The proof is in the existing zero-detecting, representation-finite ambient
algebra setting. It uses no characteristic restriction, multiplicative-basis
theorem, or literature disjointness theorem. It does not assert relativity
for unions of arbitrary, non-arrow-sharing diamonds.

## 1. Exact data and notation

Products are read from left to right. Write one diamond as

```text
a:t→y,  b:y→x,  g:t→z,  d:z→x,  λ:x→y,  κ:y→t,

ab=gd=G,       bλ=κa=q,       λκ=0,
σ=aκ,         ρ=λb,          ω=σG=Gρ≠0.
```

The four objects are distinct. The exact D01 table gives

```text
End_P(t)={0,1,σ},   End_P(y)={0,1,q},
End_P(x)={0,1,ρ},   End_P(z)={0,1}.
```

Thus the three displayed nonidentity endorays are the intrinsic first
radical rays of their corners. When two windows share an object, these
parameters agree at that object. They are square-zero.

For reference, the nonzero rays in each Hom-space are as follows; a dash
means there is no nonzero ray.

| Source / target | t | y | z | x |
| --- | --- | --- | --- | --- |
| t | `1,σ` | `a,σa` | `g,σg` | `G,σG` |
| y | `κ` | `1,q` | `κg` | `b,bρ` |
| z | — | `dλ` | `1` | `d,dρ` |
| x | — | `λ` | — | `1,ρ` |

In particular,

```text
σa=aq=Gλ≠0,       qb=bρ≠0,
σg≠0,             dρ≠0,
P(x,t)=P(x,z)=P(z,t)=0.
```

The four forward rays `a,b,g,d` are nondeep. The returns `λ,κ` are deep:
their endpoint radicals annihilate them, and each return Hom-space has
exactly one nonzero ray, hence is one-dimensional in the ambient algebra.

Proposition 7.1(2) says that the two original ordinary-quiver paths have
length two. Their four factors `a,b,g,d` are therefore globally irreducible,
not merely relative in the four-object window. This is the extra datum used
below. No inference from mere path simplicity to irreducibility is made.

We use [nonzero ray-context cancellation](2026-08-27-041202-ray-context-cancellation.md):
`rs=rs'≠0` implies `s=s'`, and likewise on the right. The exact table and
first-parameter assertions are the retained outputs of the
[six-candidate repair](2026-09-06-154549-six-candidate-diamond-exclusion-repair.md)
and the [path-to-window repair](2026-09-07-000530-long-arm-path-to-window-repair.md).

## 2. Reduction of the arrow-sharing cases

Give two windows subscripts 1 and 2. A shared return also gives a shared
ordinary arrow in the reverse direction. Indeed, if `r:u→v` is that return
and `c₁,c₂:v→u` are its ordinary partners, then

```text
rc₁=τ_u=rc₂≠0,
```

where `τ_u` is the first radical endoray at `u`. Cancellation gives
`c₁=c₂`.

A forward arrow cannot equal a return, because the former is nondeep and
the latter deep. Also the plain object `z` of one window can equal only
the plain object of the other: its corner has no nonidentity nonzero ray,
whereas the other three corners do. Consequently, a common ordinary arrow
has one of the six forms

```text
a₁=a₂,  a₁=b₂,  b₁=a₂,  b₁=b₂,  g₁=g₂,  d₁=d₂.
```

Duality exchanges `t,x`, `a,b`, `g,d`, `κ,λ`, and `σ,ρ`, and preserves
the form of the diamond. It suffices to treat `a₁=a₂`, `g₁=g₂`, and
`a₁=b₂`.

## 3. Pairwise union relativity

Let `T` be the union of the two four-object sets. The four forward arrows
of either window are already globally irreducible. A return is already
relative through every object of its own window. It remains to exclude
factorization of a return through an object `w` belonging only to the
other window.

All equations in this section are equations of nonzero rays. In a proposed
factorization `f=ph` through such a `w`, both factors are nonidentity.
Additional identifications between the two windows only remove objects
from the lists of possible new `w` below.

### 3.1 The case `a₁=a₂=a`

Here `t₁=t₂=t` and `y₁=y₂=y`. Both `aκ₁` and `aκ₂` are the first
radical ray at `t`, so cancellation gives `κ₁=κ₂`. This shared return is
relative through all objects of either window by the existing four-object
relativity assertions.

Suppose `λ₁=ph` factors through a new object of window 2. Such an object
is either `x₂` or `z₂`.

If `w=x₂`, the exact table gives `h=λ₂`. Since the first radical ray at
the shared `y` is intrinsic,

```text
b₁pλ₂=b₁λ₁=q_y=b₂λ₂≠0.
```

Cancellation gives `b₁p=b₂`. This factors the ordinary arrow `b₂`
through `x₁≠x₂`, a contradiction.

If `w=z₂`, the table gives `h=d₂λ₂`. The same argument gives

```text
b₁pd₂λ₂=b₂λ₂≠0,     hence b₁pd₂=b₂,
```

again contradicting ordinary irreducibility of `b₂`. Interchanging the
windows treats `λ₂`. Thus all twelve displayed occurrences are relative
in `T` in this case.

### 3.2 The case `g₁=g₂=g`

Here `t₁=t₂=t`, `z₁=z₂=z`, and the two source parameters are the same
ray `σ`.

First suppose `κ₁=ph` through a new object of window 2. If `w=x₂`, then
`h∈P(x₂,t)=0`. If `w=y₂`, the table gives `h=κ₂`, and

```text
a₁pκ₂=a₁κ₁=σ=a₂κ₂≠0.
```

Thus `a₁p=a₂`, contradicting ordinary irreducibility of `a₂`.

Now suppose `λ₁=ph` through a new `w`. Multiplication by `G₁` gives

```text
(G₁p)h=G₁λ₁=σa₁≠0.                         (3.1)
```

If `w=y₂`, the nonzero ray `G₁p` is either `a₂` or `σa₂`.
The first alternative factors the ordinary arrow `a₂` through `x₁`.
In the second, (3.1) and cancellation of `σ` give

```text
σa₂h=σa₁≠0,     hence a₂h=a₁,
```

which factors the ordinary arrow `a₁` through the new object `y₂`.

If `w=x₂`, the ray `G₁p` is either `G₂` or `σG₂`. In the first
alternative, use the shared lower arrow:

```text
gd₁p=G₁p=G₂=gd₂≠0,
```

so `d₁p=d₂`, contrary to ordinary irreducibility of `d₂`. In the second
alternative, (3.1) gives

```text
σG₂h=σa₁≠0,     hence G₂h=a₁,
```

contrary to ordinary irreducibility of `a₁`.

Interchanging the windows proves the assertions for both returns of
window 2. This proves union relativity in the shared-`g` case.

### 3.3 The case `a₁=b₂`

Here `t₁=y₂` and `y₁=x₂`. Equality of the first radical ray at
`t₁=y₂` gives

```text
a₁κ₁=b₂λ₂≠0,     hence κ₁=λ₂.
```

The shared return is relative through either window. The only unshared
returns to check are `λ₁` and `κ₂`.

If `λ₁=ph` through a new object `w` of window 2, then
`w∈{t₂,z₂}`. But

```text
0≠b₁λ₁=(b₁p)h,
```

where `b₁p∈P(x₂,w)=0` by the table of window 2. This is impossible.

If `κ₂=ph` through a new object `w` of window 1, then
`w∈{z₁,x₁}`. Now

```text
0≠κ₂a₂=p(ha₂),
```

where `ha₂∈P(w,t₁)=0` by the table of window 1. This too is impossible.

Together with the dual cases, this exhausts all possible shared arrows.
Every displayed ray is therefore relative in the two-window union.

## 4. Actual linear relative arrows and the D03 occurrence

The previous section is not an identification of arbitrary linear
factorizations with ray products. The following argument supplies the
ordinary-algebra step explicitly.

Fix the already available zero-detecting ordinary-arrow presentation.
For each nonzero ray choose a stable ordinary path representing it. The
values of these paths give a ray-transversal basis of each ambient
Hom-space. A product of two such basis elements is the value of their
concatenated ordinary path. By zero detection it is zero if the ray path
is zero; otherwise it represents the nonzero product ray.

Consider a return `r:u→v` and a new object `w` of the other window.
The space `A(u,v)` is one-dimensional. If a product

```text
A(u,w) · A(w,v)
```

were nonzero, expansion in the path-value bases would give a nonzero
product of two basis elements. Its ray would necessarily be `r`, producing
exactly a ray factorization of `r` through `w`, excluded in Section 3.
Therefore this entire product space is zero. At the objects of its own
window, the return already has the retained relative-arrow property;
equivalently the same argument applies to radical products there, with
endpoint radicals annihilating the one-dimensional return Hom-space.

For a forward ordinary arrow, a representative is outside the square of
the ambient radical and hence outside the square of the radical in any
full subcategory containing its endpoints. Thus it too is an actual linear
relative arrow in `T`. This argument requires only zero detection and the
ray-transversal basis theorem, not a normed multiplicative basis or
proportionality of all nondeep contours.

We can now construct the requested D03 occurrence without changing its
interface:

- label each actual object of `T` once;
- take the deduplicated union of the displayed ordered edges;
- assign to each role its actual object, injectively;
- assign to each edge one representative of its displayed ray, with the
  union-relative property just proved.

There is at most one full ray on a given ordered pair of endpoints, by
endpoint uniseriality. Every relative arrow is full, so duplicate ordered
edges in this construction have the same ray. The representative is chosen
once after deduplication. The edge list is nonempty and has no duplicates.
These are precisely the fields of `FiniteSeparatedOccurrence.RelativeData`.
The existing contravariant plus/minus convention for projective objects is
unchanged.

This also supplies the induced-quiver agreement used in the role census,
rather than assuming it separately: a displayed arrow with both endpoints
in the other window is relative in the union, hence in that window. Its
exact relative quiver says it is one of its six displayed arrows. Apply
the same reasoning in the other direction.

The existing relative-arrow coefficient projection, linear independence,
and Hom-bifunctor naturality theorem therefore apply to the actual union.
All eleven rejected D03 graphs now give the required ambient
representation-infinite contradiction.

## 5. The seven D03 rows imply arrow-disjointness

The exhaustive D03 certificate leaves the identity row, two common-endpoint
rows, and four opposite-pair rows. Its mathematical evidence is the existing
public finite checker
(`pair_embeddings` and `overlap_census`) and the
[recorded overlap census](../../../results/multiplicative-basis-away-from-two/diamond-certificates-2026-08-27.md).
The explicit names of the same seven rows are also exposed in the compiled
`D03D04Certificate.lean`. No new census or graph computation is needed here.

### 5.1 Identity and common endpoints

The identity row gives equal ray-level windows: each of the six relative
arrows on the fixed ordered objects is the unique full ray of its Hom-space.
Thus it is not an overlap of distinct diamonds.

In the reversed common-endpoint row, the second forward composite is the
first zero reverse composite `λ₁κ₁`, contradicting its nonvanishing.
Equivalently, the exact return Hom-space already identifies a nondeep
forward arrow with a deep return.

In the direct common-endpoint row, `t,y,x` and the upper arrows agree,
while `z₁≠z₂`. The lower paths satisfy

```text
g₁d₁=G=g₂d₂.
```

They form a nondeep essential contour. Indeed, a proper interlacement of
one of these length-two ordinary paths must retain its first or last
ordinary arrow; cancellation would then replace the other ordinary arrow
by a longer path, which is impossible. Thus two distinct such paths are
not interlaced. Their four factors are full, and `G` retains its original
nondeep bitransit data.

Apply Proposition 6.4 to this contour, retaining those hypotheses. Whichever
lower arm becomes its returning arm, a nonzero ray `x→zᵢ` is produced.
But `P(x,zᵢ)=0` in the exact original window with lower object `zᵢ`.
This is the already supplied
common-endpoint exclusion,
now with its actual hypotheses explicitly retained. It does not use a
three-window occurrence.

### 5.2 All four opposite-pair rows are impossible

Write the first window's roles as `(t,y,z,x)`. In the table below, `T`,
`Z`, and `X` denote fresh objects, not additional identifications.

| D03 row | Second roles `(t₂,y₂,z₂,x₂)` | Forced ray equality |
| --- | --- | --- |
| `oppositePairEmbedding₁` | `(y,t,Z,X)` | `a₂=κ₁` |
| `oppositePairEmbedding₂` | `(x,y,Z,X)` | `a₂=λ₁` |
| `oppositePairEmbedding₃` | `(T,y,Z,t)` | `b₂=κ₁` |
| `oppositePairEmbedding₄` | `(T,x,Z,y)` | `b₂=λ₁` |

The table can also be checked directly against the human census, without
using a Lean theorem as proof evidence. Each listed identification preserves
the induced quiver, shares exactly the indicated opposite pair, and has two
separated components of type `E₆`: each is a trivalent tree with arm lengths
`1,2,2`. These are four distinct non-common-endpoint Dynkin rows. The existing
census certifies that there are exactly four, so the table exhausts them.

Each equality follows directly from the one-ray return Hom-space in
window 1. Its left side is nondeep, whereas its right side is deep. Depth
depends only on the actual endpoint corners and is independent of the
chosen window. Every row is therefore impossible.

It follows that any two actual diamonds sharing a displayed ray are equal.
In particular, every distinct diamond has both of its opposite pairs
private among the diamonds. Every component formed by shared displayed
arrows consists of a single diamond.

This proves the printed Proposition 7.1(3), and more. It makes its D04
application unnecessary. It does **not** claim to construct a relative
source on an arbitrary three-window union; no connected three-diamond
collection reaches that step. The 210-row D04 calculation remains valid
finite evidence, but is not a dependency of this repaired proof.

## 6. Formalization handoff and dependency order

The order is

```text
Prop. 6.4 retained endpoint/fullness data + repaired Prop. 7.1(1)--(2)
  → exact actual windows with four ordinary forward arrows
  → Section 3 pairwise union relativity
  → Section 4 linear RelativeData and induced-quiver agreement
  → the compiled D03 rejection and seven-row classification
  → common-endpoint exclusions + the four depth mismatches
  → no shared displayed ray between distinct actual diamonds
  → private-pair extraction and no three-diamond component.
```

For an honest Lean input, enrich the collection member interface with the
actual ordinary-forward-arrow witnesses, exact D01 Hom and corner data,
and the full nondeep contour/Proposition 6.4 data. Do not claim these are
fields of bare `BoundedDiamondWindow` already. The three cases in Section 3
and their duals are finite ray arguments; Section 4 gives the additional
linear factorization argument needed when the target is the primitive
projective category of `A`, rather than the ray category itself.

After constructing the pair `RelativeData`, reuse the existing D03 role
normalization, graph rejection, and identity-case equality. The four named
opposite-pair rows need only their displayed one-ray-slot equality and the
deep/nondeep contradiction. The direct common-endpoint branch retains its
fresh Proposition 6.4 application, as required by the existing formal
endpoint. No D04 occurrence theorem is required for the repaired overlap
claim.

No Lean or manuscript file was changed for this repair. Its status is a
supplied human proof, not a completed formal check.

## Canonical implications

- The union-occurrence mathematical handoff is repaired at `proved/agent`
  level, with the two-window relative source explicitly constructed.
- Actual diamonds are arrow-disjoint in the six-displayed-ray sense. This
  strengthens the private-pair conclusion without invoking a specialized
  disjointness theorem.
- The formalization can check this supplied route using D03 alone; the
  three-window D04 source need not be instantiated.
- The revision of frozen `body.tex:4911–4946` must include the pairwise
  relativity proof and the four depth exclusions, and remove D04 from this
  dependency chain. The phrase “six ordinary arrows” must be replaced by
  “six displayed relative arrows, with four ordinary contour arrows.”
