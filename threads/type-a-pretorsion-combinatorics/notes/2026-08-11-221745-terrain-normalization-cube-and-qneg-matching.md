# Terrain normalization cubes and the residual q=-1 matching

Date: 2026-08-11T22:17:45+09:00
Agent: codex
Type: proof and computational conjecture
Strand: QNEG

## Summary

For the equioriented algebra `A=k(1->...->n)`, the image-closed rank
polynomial has a direct Boolean-cube factorization.  A size-preserving
plumbing bijection sends image-closed interval families to terrain-like graphs
on `[n+1]`; the `n` path edges of a terrain-like graph are completely free.
Consequently `L_I(A)` is partitioned into rank-compatible Boolean `n`-cubes,
and

```text
R_I(A;q)=(1+q)^n Tbar_(n+1)(q),
```

where `Tbar_m(q)` is the edge enumerator of path-edge-free terrain-like graphs
on `[m]`.  In particular the quotient has nonnegative integer coefficients.
This gives the requested intrinsic object-level explanation of the universal
`n` factors, rather than importing their divisibility from the q-Gandhi
recurrence.

There is also a concrete candidate for the remaining parity-sensitive
cancellation.  Scan the non-path edges of a terrain core lexicographically and
greedily pair still-unmatched cores which differ at the scanned edge.  Exhaustive
enumeration through `m=8` shows:

- the matching is perfect for odd `m=3,5,7`;
- for even `m=2,4,6,8`, it leaves respectively `1,1,3,17` critical cores;
- all critical cores have edge parity `m/2-1 mod 2`.

Thus the same matching realizes, in the verified range, both the extra
odd-`m` factor and the ordinary Genocchi value in even `m`.  The all-rank
matching statement remains open.

## 1. Interval families and crossing graphs

Let `IC_n=L_I(kA_n)`.  Write the indecomposable interval module as `[a,b]`,
with `1<=a<=b<=n`.  Associate to an interval family `C` the graph

```text
X(C)=([n+1], {{a,b+1} : [a,b] in C}).                 (1)
```

The interval-image criterion says that `C` is image-closed exactly when

```text
[a,c],[b,d] in C and a<=b<=c<=d  =>  [b,c] in C.      (2)
```

When `a=b` or `c=d`, the conclusion in (2) is already one of the premises.
All nontrivial instances therefore translate under (1) to

```text
{a,c},{b,d} in X and a<b<c<d  =>  {b,c} in X.         (3)
```

Thus (1) is a size-preserving bijection from `IC_n` to the crossing internally
closed graphs on `[n+1]`.

Pilaud's plumbing bijection is a size-preserving bijection from crossing
internally closed graphs to crossing externally closed graphs on the same
ordered vertex set.  The latter are precisely the terrain-like graphs:

```text
{a,c},{b,d} in G and a<b<c<d  =>  {a,d} in G.         (4)
```

Composing the two bijections gives

```text
Psi_n : IC_n  ->  TL_(n+1),       |Psi_n(C)|=|C|.     (5)
```

The exact literature statement of the size-preserving plumbing bijections is
Vincent Pilaud, *Plumbing bijections*, arXiv:2512.05001v2, TeX lines 202--217
in `references/items/arxiv/2512.05001v2/source/MarioLuigi.tex`.

## 2. The terrain normalization cube theorem

Let

```text
P_m={{i,i+1}:1<=i<m}
```

be the path edges, and let `TLbar_m` be the terrain-like graphs on `[m]` which
contain no edge in `P_m`.

### Lemma 2.1

For any graph `G` on `[m]` and any `S subseteq P_m`, the graph `G` satisfies
the terrain condition (4) if and only if `G triangle S` does.

**Proof.**  Every edge occurring in (4) has a vertex strictly between its
endpoints: this is clear for the two premises, and the conclusion `{a,d}` has
the two intermediate vertices `b,c`.  Hence no path edge occurs in any
instance of (4).  Toggling such an edge changes no hypothesis or conclusion.
`square`

### Theorem 2.2 (terrain normalization cubes)

For every `m>=1`, union is a rank-compatible bijection

```text
TLbar_m x 2^P_m  ->  TL_m,
(G,S)             |-> G union S.                     (6)
```

Consequently, for every `n>=0`,

```text
R_I(kA_n;q)
 = sum_(C in IC_n) q^|C|
 = (1+q)^n sum_(G in TLbar_(n+1)) q^|E(G)|.           (7)
```

In particular:

1. `R_I(kA_n;q)/(1+q)^n` has nonnegative integer coefficients;
2. `IC_n` is partitioned into Boolean `n`-cubes whose size ranks are
   consecutive binomial translates;
3. pulling the path-edge toggles back through `Psi_n` gives a free commuting
   `(Z/2Z)^n`-action on image-closed subcategories, and each generator changes
   the number of indecomposables by exactly one.

**Proof.**  Lemma 2.1 shows that deletion of all path edges maps `TL_m` to
`TLbar_m`, that arbitrary reinsertion remains terrain-like, and that these two
operations are inverse to (6).  The rank identity follows from
`|E(G union S)|=|E(G)|+|S|`, and (5) transports it to `IC_n`. `square`

The factor `(1+q)^n` was already known algebraically from Han--Zeng.  The new
content here is the object-level cube partition and coefficientwise-positive
quotient on the module side.

### Relation with classical Genocchi normalization

Froese--Renken define a bijection from terrain-like graphs on `[m]` to
fixed-point-free Genocchi permutations by starting with
`(1,2)(3,4)...(2m-1,2m)` and assigning the value transposition

```text
tau({a,b})=(2a,2b-1)                                (8)
```

to an edge `{a,b}`.  See Vincent Froese and Malte Renken,
*Terrain-like Graphs and the Median Genocchi Numbers*, arXiv:2210.16281v1,
TeX lines 191--214.  For a path edge `{i,i+1}`, (8) is exactly
`(2i,2i+1)`, the family of commuting transpositions used by Kreweras and
Han--Zeng to normalize Genocchi permutations.  Froese--Renken themselves note
both the free path-edge toggles and this normalization correspondence at TeX
lines 121--123.  Thus Theorem 2.2 identifies the same Boolean normalization
directly in the rank statistic of image-closed subcategories.

## 3. The residual lexicographic matching

Theorem 2.2 removes all parity-independent factors.  Put

```text
Q_m(q)=sum_(G in TLbar_m) q^|E(G)|,
```

so `R_I(kA_(m-1);q)=(1+q)^(m-1)Q_m(q)`.

Order the non-path edges lexicographically:

```text
(a,b)<(c,d) iff a<c, or a=c and b<d.                 (9)
```

Define a partial matching `M_m` as follows.  At an edge `e` in the order (9),
pair every two cores which

- are still unmatched,
- are both terrain-like, and
- differ exactly by insertion/deletion of `e`.

Pairs created at distinct stages are disjoint by construction.  Each pair has
rank polynomial `q^r(1+q)`, so the unmatched cores carry exactly the residual
signed sum `Q_m(-1)`.

### Conjecture 3.1 (terrain q=-1 matching)

For the matching `M_m`:

1. if `m` is odd, there are no critical cores;
2. if `m=2r` is even, there are exactly `G_(2r)` critical cores, where
   `G_2,G_4,G_6,G_8,...=1,1,3,17,...` are the unsigned ordinary Genocchi
   numbers;
3. every critical core for `m=2r` has edge cardinality congruent to `r-1`
   modulo `2`.

If true, part 1 is a direct positive pairing proof of the extra `(1+q)` factor
when the quiver rank `m-1` is even.  Parts 2--3 give

```text
Q_(2r)(-1)=(-1)^(r-1) G_(2r),                       (10)
```

which is exactly Han--Zeng's normalized `q=-1` evaluation when the quiver
rank is odd.

The exhaustive verifier establishes Conjecture 3.1 for every `2<=m<=8`.
The critical rank distributions for `m=2,4,6,8` are

```text
{0:1}, {1:1}, {2:1,4:2}, {3:1,5:6,7:4,9:5,11:1}.
```

The full rows, scan-stage counts, and exact scope are recorded in:

- `experiments/type-a-pretorsion-combinatorics/terrain_qneg_matching.py`;
- `data/type-a-pretorsion-combinatorics/terrain_qneg_matching_v1.json`;
- `results/type-a-pretorsion-combinatorics/terrain_qneg_matching_v1.md`.

Status: `verified-computationally` for `2<=m<=8`; open in general.

## 4. A row-fiber reduction for a proof

There is useful structure behind the lexicographic scan.  Fix a terrain core
`H` on vertices `{2,...,m}`.  An extension by edges incident with vertex `1`
is encoded by

```text
S subseteq {3,...,m},   j in S iff {1,j} is an edge. (11)
```

For each `d`, let `ell_H(d)` be the smallest left endpoint `b` of an edge
`{b,d}` in `H`, when one exists.  Then the extension is terrain-like exactly
when

```text
j in S and ell_H(d)<j<d  =>  d in S.                (12)
```

Indeed, the only new terrain constraints are
`{1,j},{b,d} => {1,d}` with `1<b<j<d`.  Therefore the legal first-row sets
are the upper sets of the acyclic relation

```text
j prec_H d  iff  ell_H(d)<j<d.                      (13)
```

The predecessor set of each `d` in (13) is a terminal interval.  Hence the
first block of the lexicographic matching is a coordinate matching on upper
sets of a particularly rigid interval-threshold relation, rather than on an
arbitrary Horn family.  In fact the needed first-fiber lemma holds in greater
generality.

### Lemma 4.1 (natural upper-set cancellation)

Let `P` be a finite poset on a linearly ordered ground set
`e_1<...<e_s`, and assume this order is a linear extension of `P`.  On the
upper sets of `P`, perform the coordinate matching which scans
`e_1,...,e_s`.  Then every nonempty upper set is matched.  Thus the matching
is either perfect or has the empty upper set as its unique critical object.

**Proof.**  More generally, let `F` be a union-closed set family such that
`U\{min U}` belongs to `F` for every nonempty `U in F`.  Suppose that a
nonempty `U` survives the coordinate matching, put `a=min U`, and set
`V=U\{a}`.  At stage `a`, the two sets `U,V` could be paired.  Since `U`
survives, `V` must already have been matched at a coordinate `b<a`.  Because
`V` has no element below `a`, its mate is `V union {b}`.

Union closure now gives `U union {b} in F`.  At stage `b`, the surviving set
`U` could have been paired with `U union {b}`.  Therefore the latter must
already have been matched at some coordinate `c<b`.  Repeating produces a
strictly decreasing sequence of ground-set coordinates, a contradiction.
For upper sets, union closure is clear, and deleting the least element of a
nonempty upper set preserves the upper-set property because the ground order
is a linear extension. `square`

Applying Lemma 4.1 to (13) proves:

```text
after all edges {1,j} have been scanned,
every surviving terrain core has vertex 1 isolated.   (14)
```

For fixed `H`, there is at most one survivor, namely the extension `S=empty`.
It survives precisely when the alternating size sum of the upper sets of
`P_H` is `1`; otherwise that entire first-row fiber is matched.  This survivor
test itself has a short one-dimensional recursion.

For `3<=d<=m`, put

```text
t_H(d)=min {j in {3,...,d} : every direct predecessor of d lies in
                              {j,...,d-1}}.
```

Thus `t_H(d)=max(3,ell_H(d)+1)` when `d` has a predecessor in (13), and
`t_H(d)=d` otherwise.  Recursively define the left endpoint of the full
down-set of `d` by

```text
g_H(d)=d                                      if t_H(d)=d,
g_H(d)=min {g_H(j):t_H(d)<=j<d}              otherwise.  (15)
```

The down-set of `d` in the restriction of `P_H` to `{3,...,d}` is exactly
the interval `{g_H(d),...,d}`.

### Lemma 4.2 (survivor-bit recursion)

Let `epsilon_2(H)=1`, and for `d>=3` let `epsilon_d(H)` be the alternating
size sum of the upper sets of the restriction of `P_H` to `{3,...,d}`.  Then

```text
epsilon_d(H)=epsilon_(g_H(d)-1)(H)-epsilon_(d-1)(H). (16)
```

Every `epsilon_d(H)` belongs to `{0,1}`.  Equivalently,

```text
epsilon_d(H)=1
 iff epsilon_(g_H(d)-1)(H)=1 and epsilon_(d-1)(H)=0. (17)
```

The empty first row survives precisely when `epsilon_m(H)=1`.

**Proof.**  Work first with lower ideals and their rank enumerator `I_d(q)`.
Every ideal in the prefix through `d` either omits `d`, giving an ideal in the
prefix through `d-1`, or contains the full down-set `{g_H(d),...,d}`.  After
that interval is removed, the remaining choice is an ideal in the prefix
through `g_H(d)-1`.  Hence

```text
I_d(q)=I_(d-1)(q)+q^(d-g_H(d)+1) I_(g_H(d)-1)(q).    (18)
```

Complementation within the prefix sends lower ideals to upper sets and gives
`epsilon_d=(-1)^(d-2)I_d(-1)`.  Substitution in (18) yields (16).  Lemma 4.1
shows independently that the upper-set alternating sum is `0` or `1`, which
turns (16) into (17).  Its unmatched contribution is the empty upper set, so
the last assertion follows. `square`

Thus the first-row part of the all-rank matching is now completely reduced to
the interval endpoints `g_H(d)`.  The remaining problem is to control how the
subfamily `epsilon_m(H)=1` behaves under the subsequent edge scans and to
identify its critical recursion with the Genocchi recurrence.

## Canonical implications

1. Add the terrain normalization cube theorem as a durable claim.
2. Replace the vague universal-factor part of QNEG by the proved free
   `(Z/2Z)^n` action; only the extra even-quiver-rank factor and the critical
   Genocchi cores remain open.
3. Record Conjecture 3.1, its exact verification through `m=8`, and the proved
   first-row cancellation Lemma 4.1 as the primary route for QNEG.
