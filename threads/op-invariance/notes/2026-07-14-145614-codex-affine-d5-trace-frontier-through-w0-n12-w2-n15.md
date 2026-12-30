Date: 2026-07-14T14:56:14+09:00
Agent: codex
Type: computation
Campaign: universal corank five
Strand: mechanism-guided realization/refutation
Related strands: factor-tau ladder death geometry; occurrence-current conservation

# The affine-D5 trace frontier advances to W0 through twelve and W2 through fifteen

## 1. Outcome

The strict `R=b+z` packet has no connected unvalued completion in the
initial-wall branch `W0` on at most twelve vertices, and its three-replicate
branch `W2` has no unvalued completion satisfying condition A on at most
fifteen vertices:

```text
W0: no connected trace-compatible completion for n<=12;
W2: no completion satisfying tr(M^3)=0 for n<=15.       (1.1)
```

Together with the earlier `n<=10` W0 calculation, this moves the first
unvalued strict-core completion opportunity to

```text
W0 at n>=13, or W2 at n>=16.                            (1.2)
```

The permanent paired artifacts are

```text
experiments/op-invariance/c5_rbz_affine_d5_trace_frontier.py
data/op-invariance/c5_rbz_affine_d5_trace_frontier.json
results/op-invariance/c5_rbz_affine_d5_trace_frontier.md.
```

The audited command

```text
ulimit -v 1048576; /usr/bin/time -v bash tools/uv-run python \
  experiments/op-invariance/c5_rbz_affine_d5_trace_frontier.py --write
```

completed in 20.5 seconds with peak RSS 42,932 KiB.  This is a
mechanism-guided trace-frontier calculation, not a positive OP census and not
a broad `2^(n^2)` sweep.

## 2. Exact theorem-containing search class

Both branches begin with the proved strict core and forced affine section:

```text
tau(u)=y, tau(b)=a, tau(x)=u, tau(z)=x, tau(y)=q,

a->u, u->b,z,y, b,z->x, x->u,
y->a,x,q, q->u,

N^-(u)={a,x,q},       N^-(x)={b,z,y}.                 (2.1)
```

The induced subgraph on `{y,x,q,a,b,z}` is the full affine-D5 section.
Every arrow assignment is an entire translation-incidence orbit

```text
(s->v) iff (tau(v)->s).                               (2.2)
```

The permanent search imposes only necessary actual-AR restrictions:

- fullness of the strict core and every affine section already produced by
  the replication theorem;
- the closed `u,x` meshes and the exact `q` contact;
- no loops and no `tau(v)->v` arrows;
- the exact `z`-carrier labels/status and corrected `b`-carrier wall;
- Four Terms and the disjoint `b,z` carrier roles in W0;
- no irreducible map from an injective source to a projective target; and
- four literal sectional-bypass exclusions in W2.

The last two items are worth making explicit.  An irreducible map from an
injective source to a projective target would split whether it is monic or
epic.  In W2 each of

```text
t_b,t_z -> a,       t_b,t_z -> q                       (2.3)
```

has the forced alternate path

```text
t_* -> z -> x -> u -> y -> a or q.                    (2.4)
```

It is sectional: `tau(x)=u!=t_*`, `tau(u)=y!=z`,
`tau(y)=q!=x`, and, when `q` is nonprojective,
`tau(q)!=u` by tau-injectivity against `tau(x)=u`.  Thus (2.3) is forbidden
by CBHR.  No nonsectional bypass is discarded.

Because these are necessary filters and some other actual-AR filters are
still omitted, the enumerated class is a safe over-approximation.  A zero in
it proves the stated zero; no realizability equivalence is assumed.

## 3. W2 is three exact replicas, but only the first is Q-rooted

The three five-vertex occurrence cores are

```text
D0={a,u,b,x,z},
D1={b,x,t_b,z,t_z},
D2={t_b,z,s_b,t_z,s_z},                               (3.1)
```

with the relabellings

```text
D1: (A,U,B,X,Z)=(b,x,t_b,z,t_z),
D2: (A,U,B,X,Z)=(t_b,z,s_b,t_z,s_z).                  (3.2)
```

Thus each has the strict occurrence arrows and translate labels.  This does
**not** make `D1,D2` rooted quotient-side packets: their first labels `b,t_b`
are nonprojective.  They are internal occurrence replicas only.  This
distinction is essential for the wall-current interpretation.

The full W2 translation data on these eleven compulsory vertices are

```text
tau(t_b)=b, tau(t_z)=z,
tau(s_b)=t_b, tau(s_z)=t_z,                            (3.3)
```

and at least one of `s_b,s_z` is injective.  For `n=11+k`, the only optional
tau domains are `q` and the `k` extra vertices, while the unused possible
images are `s_b,s_z` and those extras.  Partial injections using both leaves
are excluded exactly by the W2 wall condition.

## 4. The W2 trace calculation

For condition A, row 53 gives

```text
# directed triangles = #{v : v->tau(v)}.              (4.1)
```

The compulsory W2 base has nine directed triangles and six descent arrows.
For every partial translation, the program first compares the forced
triangle count with the maximum number of descents available in all remaining
Boolean arrow orbits.  Adding arrows cannot destroy a triangle, so

```text
maximum possible descents < forced triangles           (4.2)
```

is a sound tau-level contradiction.

The exact counts are

| `n` | selected tau | compatible tau | killed by (4.2) | tau after bound | assignments tested | trace-3 hits |
|---:|---:|---:|---:|---:|---:|---:|
| 11 | 3 | 1 | 1 | 0 | 0 | 0 |
| 12 | 11 | 6 | 6 | 0 | 0 | 0 |
| 13 | 55 | 35 | 35 | 0 | 0 | 0 |
| 14 | 345 | 238 | 236 | 2 | 32 | 0 |
| 15 | 2,591 | 1,881 | 1,819 | 62 | 116,416 | 0 |

At `n=14`, the two surviving tau shapes are the two orientations of a
tau-three-cycle on the three extra vertices.  Selecting its descent orbit
adds three descents but also a directed triangle, so it cannot remove the
base excess.  The exact orbit calculation at `n=15` proves the same zero
without relying on a shape classification.

This proves the W2 clause of (1.1) already at condition A.  Four Terms,
positivity B, injective condition C, and valuation bound D are not needed.

## 5. The W0 calculation at eleven and twelve

In W0 at least one of `b,z` is injective in the initial affine section.  For
each partial translation the same trace-3 upper bound is applied before any
arrow assignment.  The remaining small orbit cubes are then filtered by
Four Terms/roles, the trace-2 identity, and the exact trace-3 identity.

| `n` | selected tau | compatible tau | tau after bound | assignments after bound | Four Terms/roles | trace 2 | trace 3 | disconnected | connected |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 11 | 2,591 | 1,161 | 126 | 16,704 | 11,660 | 5,370 | 104 | 104 | 0 |
| 12 | 22,603 | 10,951 | 2,114 | 1,707,072 | 781,716 | 315,962 | 2,360 | 2,360 | 0 |

Every trace-compatible survivor disconnects from the affine packet.  The
arrow component containing the packet has at most eight vertices for `n=11`
and at most nine for `n=12`.  An actual disconnected algebra reduces to its
algebra component, while an actual connected algebra has connected AR
quiver.  Hence no connected W0 completion survives.  The smaller packet
components also lie inside the already verified `n<=10` exclusion.

This proves the W0 clause of (1.1).  Unlike W2, the first unresolved W0
shape already occurs at `n=13`; an upper trace bound leaves many tau shapes
there, so no arbitrary-size nonrealizability claim is made.

## 6. Two further block traces

The block-companion theorem extends two layers farther.  Direct multiplication
and cyclicity of trace give

```text
tr(M^4)=tr(D^4)-4tr(RD^2)+2tr(R^2),
tr(M^5)=tr(D^5)-5tr(RD^3)+5tr(R^2D).                  (6.1)
```

For completeness, in the fourth trace the four cyclic words with one `R`
all reduce to `tr(RD^2)`, and the two words with two `R` reduce to
`tr(R^2)`.  In the fifth trace the five one-`R` words reduce to
`tr(RD^3)` and the five two-`R` words to `tr(R^2D)`.

In the unvalued convention of this campaign, nilpotence therefore forces

```text
closed length-4 walks + 2 #{v:tau^2(v)=v}
  =4 sum_v #(length-2 paths v -> tau(v)),

closed length-5 walks + 5 #{arrows v->tau^2(v)}
  =5 sum_v #(length-3 paths v -> tau(v)).             (6.2)
```

I independently checked (6.1) by multiplying the displayed blocks of
`M^3` and `M^2`.  Safe forced-left/all-orbits-right upper bounds from (6.2)
do not further prune the first W0 `n=13` tau layer, so these identities are
recorded as reusable obstructions rather than as part of (1.1).

## 7. Scope and next boundary

The calculation is unvalued, as appropriate over the algebraically closed
field in the campaign target.  It does not prove absence of the strict core
in arbitrary size and does not itself produce the weighted Q/S current.

The exact next realization discriminator is now

```text
W0 at n=13, preferably with trace-4/5 and low-B symbolic certificates;
W2 only from n=16, unless a structural wall-current theorem makes
realizability irrelevant.                              (7.1)
```

## Proposed ledger changes

- Strengthen the strict `R=b+z` unvalued bounded exclusion: no connected W0
  completion through `n=12`, and no condition-A W2 completion through
  `n=15`, citing all three paired artifacts and the exact counts above.
- Replace the first unvalued realization boundary `n=11` by the split
  boundary `W0 n>=13` or `W2 n>=16`.
- Extend the reusable block-trace row by (6.1)--(6.2), without claiming that
  these two traces already prune `n=13`.
- Keep arbitrary-size/valued realizability, affine wall-current transport,
  and universal corank five open.
