# Last-vertex ancestor forests and sparse right-covered lifts

Date: 2026-08-12T01:01:25+09:00
Agent: codex
Type: proof and computation
Strand: QNEG

## Summary

The last-vertex extension of a terrain core has an exact forest model.  If
`G` is a path-edge-free terrain graph on `[n]`, the legal neighbor sets of a
new vertex `n+1` are the lower ideals of a rooted forest determined only by
the rightmost neighbors in `G`.  The ideal polynomial of each rooted tree
satisfies

```text
J_T(q)=1+q product_(C child of the root) J_C(q).        (1)
```

At `q=-1`, this is a genuine two-state recursion: every tree and forest has
alternating ideal sum `0` or `1`.  A boundary-conditioned version handles
the step in which the new vertex is even, its even neighbors are prescribed
by the projected graph, and its odd neighbors remain alternating.

This does not yet close the even-vertex signed-fiber conjecture: the forest
depends on the full lift, not only its even projection, and even the
unconditioned `0/1` state does not determine the next boundary response.
The note records explicit smallest witnesses to both losses of information.

There is nevertheless a canonical positive object in every predicted
nonzero fiber.  Every right-covered terrain graph `H` on `[r]` has a sparse
path-edge-free terrain lift `L(H)` on `[2r]` with even projection `H` and

```text
|E(L(H))|=2|E(H)|-(r-1).                               (2)
```

Its parity is therefore `r-1`, exactly the sign required of a critical lift.
Together with Claim 6, these canonical lifts themselves have first-kind
q-Gandhi half-excess enumerator.

## 1. The ancestor forest

Let `G` be a terrain graph on `[n]`.  For `a<n`, put

```text
R_G(a)=max({c>a:{a,c} in E(G)} union {a}).              (3)
```

On `[n-1]`, define

```text
a <_G b   iff   a<b<R_G(a).                            (4)
```

### Lemma 1.1

The relation (4) is a strict partial order whose Hasse diagram is a rooted
forest.  More precisely, the unique possible parent of `b` is

```text
p_G(b)=max {a<b:R_G(a)>b},                             (5)
```

when this set is nonempty.

### Proof

Only transitivity needs proof.  Suppose `a<_G b<_G c`.  The edges
`{a,R_G(a)}` and `{b,R_G(b)}` exist.  If `R_G(a)<=c`, then

```text
a<b<R_G(a)<R_G(b),
```

so the terrain property forces `{a,R_G(b)}`, contrary to the maximality of
`R_G(a)`.  Thus `R_G(a)>c`, and `a<_G c`.

Now let `a<_G b` and let `p=p_G(b)` with `a<p`.  Since
`R_G(a)>b>p`, one has `a<_G p`.  Hence every predecessor of `b` lies below
the single maximal predecessor (5), proving the forest assertion. `square`

### Theorem 1.2 (last-vertex transfer)

Assume `G` is path-edge-free, and let `S subseteq [n-1]`.  Add the edges
`{a,n+1}` for `a in S`, while continuing to omit the path edge `{n,n+1}`.
The resulting graph is terrain-like if and only if `S` is a lower ideal of
the forest (4).

### Proof

The only new terrain constraints have the form

```text
{a,c},{b,n+1} => {a,n+1},       a<b<c<n+1.             (6)
```

For fixed `a,b`, some such `c` exists exactly when `b<R_G(a)`, or
`a<_G b`.  Thus (6) says exactly that membership of `b` in `S` forces every
forest predecessor of `b` into `S`. `square`

## 2. The two-state recursion

For a rooted tree `T`, an ideal either is empty or contains the root and has
an independently chosen ideal in every child subtree.  This proves (1).
For a forest, multiply the root-tree polynomials.  Put

```text
epsilon(T)=J_T(-1).
```

Then

```text
epsilon(T)=1-product_C epsilon(C),                     (7)
```

and induction gives `epsilon(T) in {0,1}`.  A forest has epsilon equal to
the product of its root-tree bits.  Thus one new unprescribed row has a
complete all-rank `0/1` cancellation rule.

There is also an exact boundary-conditioned recursion.  Some vertices of the
forest may be forced absent or present, while all remaining vertices have
weight `-1`.  For the subtree rooted at `v`, let `A_v` be the contribution
with `v` absent and `B_v` the contribution with `v` present.  Then

```text
A_v = 1 if the subtree contains no forced-present vertex, and 0 otherwise;

B_v = 0                                      if v is forced absent,
      w_v product_C (A_C+B_C)                otherwise,             (8)
```

where `w_v=1` for a forced-present vertex and `w_v=-1` for an unprescribed
vertex.  The forest contribution is `product_root(A_root+B_root)`.

For adding an even vertex in the decimation problem, the one-based even
vertices are prescribed by its new incident edges in the projected terrain
graph, while the one-based odd vertices are the `w=-1` variables.  Hence
(8) is the exact last-row transfer required by QNEG.

### Why the transfer does not yet close

The forest is not determined by the even projection.  Already on `[3]`, the
empty core and the single-edge core `{{1,3}}` have the same projection but
unconditioned extension factors `0` and `1`, respectively.

Nor is the unconditioned bit enough for the next, boundary-conditioned row.
On `[5]`, the empty core and `{{1,4}}` both have empty even projection and
unconditioned factor `0`.  Prescribe the membership of the even candidates
`2,4` in the order

```text
empty, {2}, {4}, {2,4}.
```

Their boundary response vectors are, respectively,

```text
(0,0,0,0)       and       (1,0,1,0).                  (9)
```

Thus a scalar two-state transfer on projected graphs cannot prove the full
fiber theorem.  A successful induction must retain the boundary response
function (8), or find a cancellation which bypasses it.

## 3. Sparse canonical lifts

Let `H` be a right-covered terrain graph on `[r]`.  For each `i<r`, list its
right neighbors as

```text
N_i={j_1<...<j_k}.
```

Define `L(H)` on `[2r]` by the edges

```text
{2i,2j}       for every {i,j} in E(H),
{2i,2j_t-1}   for every 2<=t<=k.                      (10)
```

Thus each edge of `H` is retained between even vertices, and every right
neighbor except the nearest contributes one additional mixed edge.

### Theorem 3.1

The graph `L(H)` is path-edge-free and terrain-like, its even projection is
`H`, and it satisfies (2).  In particular,

```text
|E(L(H))| congruent r-1 (mod 2).                       (11)
```

### Proof

Path edges cannot occur: the even-even edges have even length, and a mixed
edge attached to a nonnearest neighbor has right endpoint at least three
positions after its left endpoint.  The projection assertion is immediate.

Every edge in `L(H)` has even left endpoint.  Consider two crossing premise
edges with left endpoints `2i<2k` and with right endpoints belonging to the
blocks of vertices `j` and `l`, respectively.  Then `i<k<j<=l`.
If `j=l`, the two right endpoints must be `2j-1,2j`, and the required outer
edge is the even-even edge `{2i,2j}`.  If `j<l`, the corresponding edges
`{i,j},{k,l}` of `H` force `{i,l}` in `H`.  When the second right endpoint is
`2l`, this again gives the required even-even edge.  When it is `2l-1`, the
neighbor `l` is not nearest to `i`, because `j<l` is already a right neighbor;
hence (10) contains the required mixed edge.  This proves the terrain
property.

Finally, right-covering gives `sum_i(|N_i|-1)=|E(H)|-(r-1)`.  Formula (10)
therefore gives

```text
|E(L(H))|=|E(H)|+sum_i(|N_i|-1)=2|E(H)|-(r-1),
```

proving (2) and (11). `square`

Claim 6 now gives the positive refinement

```text
sum_(H in RCT_r) q^((|E(L(H))|-(r-1))/2)
 =sum_(H in RCT_r) q^(|E(H)|-(r-1))
 =B_(r-1)(1,q).                                       (12)
```

Thus the hidden q-Gandhi polynomial already enumerates a canonical family of
objects inside the conjecturally critical even fibers.  What remains open is
an all-rank matching or cancellation which collapses each entire fiber onto
this family (or onto another same-parity representative).

## 4. Computational audit

The verifier checks the forest/ideal equivalence and recurrence (1) for every
path-edge-free terrain graph through `n<=8`.  It checks (8) for every fixed
boundary assignment through `n<=7`.  It also checks Theorem 3.1 for every
right-covered terrain graph through `r<=7`, including all `38227` graphs in
the last rank.  The exact files are

- `experiments/type-a-pretorsion-combinatorics/terrain_forest_transfer.py`;
- `data/type-a-pretorsion-combinatorics/terrain_forest_transfer_v1.json`;
- `results/type-a-pretorsion-combinatorics/terrain_forest_transfer_v1.md`.

## Canonical implications

1. Add the sparse lift refinement (12) to Claim 6.
2. Update QNEG's live route from a speculative scalar two-state transfer to
   the proved ancestor-forest boundary recursion (8).
3. Record (9) as the exact obstruction: the unconditioned forest bit loses
   information required by the next even boundary.
