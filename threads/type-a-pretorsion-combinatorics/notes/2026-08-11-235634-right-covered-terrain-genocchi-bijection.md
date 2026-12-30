# Right-covered terrain graphs and the even-vertex signed-fiber conjecture

Date: 2026-08-11T23:56:34+09:00
Agent: codex
Type: proof and computation
Strand: QNEG

## Summary

Call a graph `H` on `[r]` **right-covered** if every vertex `i<r` has a
neighbor `j>i`.  Right-covered terrain-like graphs give a natural all-rank
model for the unsigned ordinary Genocchi numbers:

```text
#{right-covered terrain-like graphs on [r]} = G_(2r).       (1)
```

The proof is an explicit bijection.  Under the Froese--Renken map `Pi`, a
vertex `i` has no neighbor to its right exactly when
`Pi(H)(2i-1)=2i`.  For a right-covered terrain graph, delete two forced
entries of `Pi(H)` and permute the remaining position rows.  The resulting
permutation is exactly a Han--Zeng Genocchi permutation of order `2r-2`.

This positive class is also the precise support of a stronger computational
phenomenon.  For a path-edge-free terrain graph on `[m]`, retain only the
even vertices and compress `2i` to `i`.  In every fiber of this map through
`m<=8`, the alternating edge sum is zero, except that at `m=2r` a
right-covered fiber has value `(-1)^(r-1)`.  This signed-fiber identity would
give the missing object-level cancellation proof of the normalized `q=-1`
Genocchi evaluation.  It remains open in all rank.

## 1. Two permutation models

Write `TL_r` for the terrain-like graphs on `[r]`.  Froese and Renken define
an interval-containment order on edges and a map

```text
Pi(G)=tau(e_s)...tau(e_1) pi_0,
tau({a,b})=(2a,2b-1),
pi_0=(1,2)(3,4)...(2r-1,2r),                       (2)
```

where the edge transpositions execute from outer intervals to inner
intervals.  They prove that `Pi` restricts to a bijection from `TL_r` to the
Dumont derangements of the second kind.  The definition, ordering, and
bijection are at Froese--Renken, *Terrain-like Graphs and the Median Genocchi
Numbers*, arXiv:2210.16281v1, TeX lines 92--117 and 189--225 in
`references/items/arxiv/2210.16281v1/source/genocchi.tex`.

Han and Zeng call a permutation `theta` of `[2n]` a Genocchi permutation when

```text
theta(2j-1)>2j-1,       theta(2j)<=2j              (3)
```

for every `1<=j<=n`; this class has cardinality `G_(2n+2)`.  See Han--Zeng,
*q-Polynomes de Gandhi et statistique de Denert*, extracted
text lines 144--152 in
`references/derived/text/han-zeng-q-polynomes-gandhi-denert.txt`.

## 2. A one-sided neighbor lemma for the Froese--Renken map

### Lemma 2.1

For every graph `G` on `[r]`, not necessarily terrain-like, and every
`i in [r]`,

```text
Pi(G)(2i-1)=2i  iff  i has no neighbor to its right in G.    (4)
```

### Proof

At position `2i-1`, the base permutation `pi_0` has value `2i`.  The only
edge transpositions involving this value are

```text
tau({i,b})=(2i,2b-1),       b>i.                    (5)
```

Thus the reverse implication in (4) is immediate when there is no such edge.

Suppose that there is at least one.  Follow the value occupying position
`2i-1` as the outer-to-inner transpositions execute.  Its first change uses
an edge `{i,b_1}` and replaces `2i` by `2b_1-1`.  Any later transposition
which changes the value at this position must share the relevant endpoint
with the preceding edge.  The successive edges therefore alternate as

```text
{a_k,b_k}, {a_(k+1),b_k}, {a_(k+1),b_(k+1)}, ... . (6)
```

Two distinct edges sharing their right endpoint are comparable in the
containment order.  Since the second executes later, it is strictly inner,
so `a_(k+1)>a_k`.  Similarly, for two successive edges sharing their left
endpoint, later execution gives `b_(k+1)<b_k`.  Hence every even value which
can occupy the original position after the first swap is `2a` with `a>i`.
The value `2i` can never return.  This proves (4). `square`

This argument is the one-sided refinement of Froese--Renken's observation
that an isolated vertex leaves both entries of its base pair unchanged.  It
uses only their definition (2), not the terrain condition.

## 3. Right-covered terrain graphs are ordinary Genocchi objects

Let `RCT_r` be the right-covered graphs in `TL_r`.

### Theorem 3.1

For every `r>=1`, there is an explicit bijection

```text
RCT_r  ->  G_(r-1),                                      (7)
```

where `G_n` on the right is the Han--Zeng class of Genocchi permutations of
order `2n`.  Consequently `|RCT_r|=G_(2r)`.

### Proof

The case `r=1` uses the empty permutation.  Assume `r>=2`, put `n=r-1`, and
let `sigma=Pi(H)` for `H in RCT_r`.  Since `sigma` is a Dumont derangement,

```text
sigma(2i-1)>2i-1,       sigma(2i)<2i.                (8)
```

Lemma 2.1 and right-covering sharpen the first inequality to

```text
sigma(2i-1)>2i       for i<r.                        (9)
```

Moreover `sigma(2)=1`, while vertex `r` has no right neighbor and hence
`sigma(2r-1)=2r` by Lemma 2.1.

Delete positions `2` and `2r-1`, delete their values `1` and `2r`, and
decrease every remaining value by one.  More explicitly, list the remaining
positions as

```text
p_1=1,
p_k=k+1                 for 2<=k<=2n-1,
p_(2n)=2r,
```

and put `rho(k)=sigma(p_k)-1`.  Conditions (8)--(9) become exactly

```text
rho(1)>1,
rho(2j)>2j+1            for 1<=j<n,
rho(2j+1)<=2j           for 1<=j<n,                 (10)
rho(2n) arbitrary.
```

Now permute the position rows, without changing the values, by

```text
theta(1)=rho(1),
theta(2j-1)=rho(2j-2)   for 2<=j<=n,
theta(2j)=rho(2j+1)     for 1<=j<n,
theta(2n)=rho(2n).                                      (11)
```

Then (10) is precisely the Han--Zeng board (3): odd position `2j-1` has
value greater than `2j-1`, and even position `2j` has value at most `2j`.

Every step is reversible.  Given a Han--Zeng permutation, invert the row
shuffle (11), add one to every value, and insert the forced entries
`sigma(2)=1` and `sigma(2r-1)=2r`.  Conditions (10) show that `sigma` is a
Dumont derangement.  The Froese--Renken bijection supplies a unique terrain
graph `H`, and (9) together with Lemma 2.1 says that `H` is right-covered.
Thus (7) is a bijection.  Han--Zeng's count `|G_n|=G_(2n+2)` gives (1).
`square`

The targeted local-catalog and web searches performed for this note found
Froese--Renken's median-Genocchi model but no statement of this right-covered
ordinary-Genocchi subfamily.  This is a search report, not a definitive
novelty claim.

## 4. Even-vertex decimation

Let `TLbar_m` be the path-edge-free terrain graphs from Claim 4, and put
`r=floor(m/2)`.  Define

```text
delta_m:TLbar_m -> TL_r
```

by taking the induced graph on the one-based even vertices and relabeling
`2i` as `i`.  The map is onto: a terrain graph `H` has the path-edge-free
lift containing only the corresponding even-even edges.

For `H in TL_r`, define the signed fiber

```text
Z_m(H)=sum_(G in delta_m^(-1)(H)) (-1)^|E(G)|.       (12)
```

### Conjecture 4.1 (signed even-vertex decimation)

For every `r>=1` and every `H in TL_r`,

```text
Z_(2r+1)(H)=0,

Z_(2r)(H)=(-1)^(r-1)   if H is right-covered,
            0           otherwise.                  (13)
```

There is a concrete matching refinement.  Within each fixed fiber, scan all
non-even-even nonpath edges lexicographically and greedily pair still-unmatched
terrain cores which differ at the scanned edge.  The conjectural all-rank
statement is that every odd fiber and every non-right-covered even fiber is
perfectly matched, while a right-covered even fiber leaves one critical core
of parity `r-1`.

This matching statement, hence (13), is verified-computationally for every
`2<=m<=8`.  The signed support sizes are

```text
m                         2  3  4  5  6  7   8
# all fibers              1  1  2  2  8  8  56
# nonzero signed fibers   1  0  1  0  3  0  17.      (14)
```

For even `m`, the support is exactly `RCT_(m/2)`, and every nonzero value has
the sign in (13).  The earlier global lexicographic matching, which is allowed
to cross these fibers, also has critical cores projecting bijectively onto
the same right-covered graphs through `m<=8`.  Its critical lifts disagree
with the fiberwise lifts from `m=6` onward.  Thus the right-covered projection,
not a particular choice of lift, is the stable observed structure.

The exact verifier, data, and human-readable result are:

- `experiments/type-a-pretorsion-combinatorics/terrain_even_fibers.py`;
- `data/type-a-pretorsion-combinatorics/terrain_even_fibers_v1.json`;
- `results/type-a-pretorsion-combinatorics/terrain_even_fibers_v1.md`.

## 5. Consequence for the hidden q=-1 number

Claim 4 writes

```text
R_I(kA_(m-1);q)=(1+q)^(m-1) Q_m(q),
Q_m(q)=sum_(G in TLbar_m) q^|E(G)|.                 (15)
```

The proved Han--Zeng evaluation in Claim 2 says

```text
Q_(2r+1)(-1)=0,
Q_(2r)(-1)=(-1)^(r-1) G_(2r).                      (16)
```

Theorem 3.1 gives a new positive interpretation of the magnitude in (16):

```text
Q_(2r)(-1)=(-1)^(r-1) |RCT_r|.                     (17)
```

At present (17) combines two proved theorems; it is not yet an object-level
cancellation proof.  Conjecture 4.1 would prove (17) directly, fiber by fiber,
and would simultaneously explain the extra zero for odd `m`.

## Canonical implications

1. Add the right-covered terrain/Genocchi bijection as a proved/agent durable
   claim.
2. Replace the global-critical-count formulation as the primary QNEG target
   by signed even-vertex decimation (13).  Retain the global matching as
   corroborating finite evidence, not as the intrinsic formulation.
3. Record the exact verification of (13) through `m<=8` and of the permutation
   implementation through all graphs on `r<=5`.
