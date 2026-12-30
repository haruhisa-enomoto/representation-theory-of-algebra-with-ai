# A degree-six primitive two-theta Genocchi stratum

Date: 2026-08-13T19:26:50+09:00
Agent: codex
Type: bijection, exact polynomial, and computation
Strand: QNEG

## Summary

The first genuinely genus-two composition mechanism has a finite positive
grammar.  Let `u_r` be the number of one-cycle terrain theta cores on `[r]`:

```text
u_4=4,  u_5=17,  u_r=2r^2-6r-2       (r>=6).
```

For a theta core `H`, a root `p`, and a gap `g`, define below when `(p,g)`
is a **visible insertion slot**.  Let `W_r` count all visible slots over all
`r`-vertex one-cycle theta cores.  Then

```text
W_4=40,  W_5=220,
W_r=4r^3-4r^2-40r+36                  (r>=6).        (1)
```

Let `V_n` count primitive genus-two terrain cores on `[n]` whose two cyclic
blocks are one-cycle theta blocks and which have no bridge blocks.  There is
a direct insertion bijection proving

```text
V_n=sum_(r=4)^(n-3) W_r u_(n+1-r).                  (2)
```

Consequently

```text
V_7,V_8,...=
160,1560,7164,22140,54420,115660,222188,396012,
665940,...,
```

and, for every `n>=10`,

```text
V_n={2/15}(n^6-5n^5-90n^4+585n^3+119n^2
           -2650n-4350).                            (3)
```

Equations (1)--(3) are `proved/agent`.  They show that genus two is not an
unstructured explosion: its two-theta sector is a positive convolution of
the genus-one theta skeleton with a cubic visible-slot refinement.

## 1. The genus-two block dichotomy

Let `G` be the terrain preimage of a genus-two D-cycle.  Claim 32 gives block
additivity of

```text
delta(B)={|E(B)|-|V(B)|+cyc(Pi(B))}/2.
```

Every cyclic block has positive defect and the defects sum to two.  The
block-splice formula also gives

```text
cyc(Pi(G))=sum_B cyc(Pi(B))-(number of blocks-1).    (4)
```

Bridge blocks have one permutation cycle and disappear from (4).  Therefore
the cyclic blocks of a genus-two D-cycle have exactly one of the following
forms:

```text
one block:  defect 2, permutation cycles 1, cycle rank 4;
two blocks: defect 1 each, permutation cycles 1 each,
            cycle rank 2 each.                       (5)
```

The rank-two blocks in the second line are the one-cycle theta blocks of
Claim 32.  In particular, the complementary three-cycle theta cores cannot
occur in a D-cycle: bridges preserve their three cycles.  Formula (5) leaves
one new rank-four block sector and the compositional two-theta sector studied
here.

## 2. Visible slots

Let `H` be an ordered one-cycle theta core on `[r]`.  Fix a vertex `p` and a
gap `g` between `g` and `g+1`.  Imagine inserting new vertices into that gap
and joining them to `p` as part of a second theta block.

If `p<=g`, call `(p,g)` visible when every edge `(a,b)` of `H` satisfies

```text
not (a<p<b<=g),
and if p<a<=g<b, then (p,b) is an edge of H.          (6)
```

For `p>g`, use the reflected conditions

```text
not (g<a<p<b),
and if a<=g<b<p, then (a,p) is an edge of H.          (7)
```

### Crossing lemma

Insert any one-cycle theta core `K` into gap `g`, identifying its leftmost
vertex with `p` when `p<=g`, or its rightmost vertex with `p` when `p>g`.
Then the union is terrain if and only if `(p,g)` is visible.

Indeed, every edge of `K` not incident with `p` lies wholly inside the open
gap and cannot cross an edge of `H`.  Suppose `p<=g` and let `(p,y)` be an
edge of `K`.  An edge `(a,b)` of `H` crosses it in exactly two ways.  If
`a<p<b<y`, terrain closure would require the cross-block edge `(a,y)`, so
this pattern is forbidden.  If `p<a<y<b`, terrain closure requires `(p,b)`,
which already lies in `H` exactly under the second condition in (6).  All
inserted vertices occupy the same gap, so the inequalities are independent
of the choice of `y`.  This proves (6); reflection proves (7).  Crossings
internal to either block are already completed.

## 3. The insertion bijection

Consider a primitive bridge-free genus-two terrain graph with two theta
blocks.  The outer edge belongs to a unique block `H`; call the other block
`K`, and let `p` be their articulation.

Delete `p`.  Both `H-p` and `K-p` are connected because theta blocks are
two-connected.  The connected-component noncrossing theorem of Claim 27
shows that the vertices of `K-p` occupy a single gap in the support of `H`,
unless they lie on both sides of `p` inside the gap created by deleting `p`.
The latter possibility is impossible: connectivity of `K-p` supplies an
edge straddling `p`, while an edge of `H` incident with `p` on either
available side crosses it and forces a cross-block edge.  Thus `p` is an
extreme vertex of `K` in its inherited order.

Consequently the graph determines uniquely:

```text
the outer theta core H,
the articulation p,
the host gap g,
the inner theta core K.                              (8)
```

The crossing lemma says precisely that `(p,g)` is visible.  Conversely, any
data (8) with a visible slot produces two blocks sharing only `p`, contains
the ambient outer edge, and is terrain.  Block additivity makes its
Froese--Renken image a genus-two D-cycle.  These constructions are inverse,
proving (2).

If the graph is not primitive, its unique pair separator lies between the
two theta blocks.  Thus the nonprimitive bridge-free count is independently

```text
sum_(r=4)^(n-3) u_r u_(n+1-r),                       (9)
```

the ordered interval-gluing convolution from Claim 38.

## 4. Exact evaluation of the visible slots

Substitute Claim 32's complete theta path templates into (6)--(7).  For
`r>=6`, the finite check is the following table.  Each multiset lists the
visible-slot counts of the individual cores in one parameter instance;
reflections are included in the number of instances.

| theta category | instances | slots per core | contribution |
|---|---:|---|---:|
| both boundary | `1` | `2r+4,2r+6` | `4r+10` |
| interior, middle `1` | `r-4` | `2r+2,2r+4` | `(r-4)(4r+6)` |
| interior, middle `>=2` | `binom(r-4,2)` | `2r+2,2r+4,2r+4,2r+6` | `(r-4)(r-5)(4r+8)` |
| one boundary, middle `0` | `2` | `2r+2,2r+5` | `8r+14` |
| one boundary, middle `1` | `2` | `2r+2,2r+2,2r+3,2r+4` | `16r+22` |
| long, exterior `1` | `2` | `2r+2,2r+4` | `8r+12` |
| long, exterior `2` | `2` | `2r+2,2r+2,2r+3,2r+4` | `16r+22` |
| long, exterior `>=3` | `2(r-6)` | `2r+2,2r+2,2r+3,2r+4,2r+4` | `2(r-6)(10r+15)` |

For example, an interior middle-one branch pair has the two path triples in
Claim 32.  Conditions (6)--(7) exclude all but `2r+2` slots in one orientation
and `2r+4` in the other; the result is independent of the branch position.
The other rows follow by the same endpoint scan of their displayed two,
four, or five path triples.  Since Claim 32 proves that these are all theta
cores, the table is exhaustive, not an interpolation.

Summing its last column gives the stable formula in (1).  The four- and
five-vertex lists give `W_4=40` and `W_5=220` directly.

## 5. Generating functions and the degree-six law

Put

```text
U(z)=sum_(r>=4)u_r z^(r-1),
W(z)=sum_(r>=4)W_r z^(r-1).
```

The quadratic and cubic formulas give

```text
U(z)=z^3(4+5z-5z^2-z^3+z^4)/(1-z)^3,

W(z)=4z^3(10+15z-31z^2+7z^3+9z^4-4z^5)/(1-z)^4.
```

The insertion bijection is the positive product

```text
sum_(n>=7)V_n z^(n-1)=U(z)W(z).                     (10)
```

Expanding (10), or summing (2) with the two small boundary corrections,
gives (3) for every `n>=10`.

## 6. Verification and novelty boundary

The maintained verifier checks every visible slot category through `r=14`.
Independently, it constructs all terrain unions of two theta blocks sharing
an articulation through `n=9`, and checks objectwise that their primitive
subset equals the visible-insertion image.  It checks (3) through `n=17`.

The command and artifacts are

```text
bash tools/uv-run python \
  experiments/type-a-pretorsion-combinatorics/terrain_two_theta_cores.py \
  --theta-through 14 --pair-through 9 \
  --output-json \
  data/type-a-pretorsion-combinatorics/terrain_two_theta_cores_v1.json
```

A search of the local Genocchi catalog, the Froese--Renken and Deb--Sokal
sources, and exact initial terms found no previous Hurwitz-genus-two
two-theta refinement, visible-slot sequence, or polynomial (3).  This is a
targeted novelty screen, not a definitive priority assertion.

## Canonical implications

- Record (5) as the genus-two block dichotomy.
- Record the visible-slot insertion bijection and formulas (1)--(3).
- The remaining primitive genus-two problem is now sharply isolated: one
  one-cycle two-connected block of cycle rank four, with terrain-tree bridge
  decorations.
