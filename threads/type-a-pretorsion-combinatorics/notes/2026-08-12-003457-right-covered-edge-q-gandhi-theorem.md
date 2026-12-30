# The edge q-Gandhi theorem for right-covered terrain graphs

Date: 2026-08-12T00:34:57+09:00
Agent: codex
Type: proof and computation
Strand: QEDGE

## Summary

The ordinary Genocchi count for right-covered terrain-like graphs has a
natural graded strengthening.  If `RCT_r` is the class from Claim 5, then

```text
sum_(G in RCT_r) q^(|E(G)|-(r-1)) = B_(r-1)(1,q),       (1)
```

where `B_n(x,q)` is Han--Zeng's first-kind q-Gandhi polynomial and
`B_0(1,q)=1` is understood for the trivial case `r=1`.  Since Claim 1 gives
`H_(kA_m)(q)=B_(m+1)(1,q)`, this yields, for `r>=3`,

```text
sum_(G in RCT_r) q^(|E(G)|-(r-1))
 = sum_((T,F) in PT(kA_(r-2))) q^|T intersect F|.       (2)
```

The proof comes from a more general rank theorem.  The number of edges of
an arbitrary terrain graph is an explicit statistic of its Froese--Renken
Dumont permutation.  Every accepted swap in the inverse `Gamma` algorithm
lowers that statistic by exactly one.  On the right-covered subfamily, the
rank formula becomes

```text
|E(G)|-(r-1) + ine(theta(G))
 = sum_(i=1)^(2r-2) floor(h_i/2),                       (3)
```

where `theta(G)` is the Han--Zeng permutation of Claim 5 and `h_i` is the
height of its Han--Zeng Dyck path after step `i`.  Han--Zeng's path-fiber
polynomial is palindromic of degree equal to the right side of (3), so
complementing `ine` within each path fiber proves (1).

## 1. A rank statistic on Dumont derangements

Let `sigma` be a Dumont derangement of the second kind on `[2r]`, and write
`p(a)=sigma^(-1)(a)`.  Define

```text
K(sigma)=#{(a,b):a<b, p(a) even, p(b) odd},             (4)

I(sigma)=inv(sigma(1)sigma(3)...sigma(2r-1))
        +inv(sigma(2)sigma(4)...sigma(2r)),             (5)

ell(sigma)=K(sigma)-I(sigma)-binom(r+1,2).              (6)
```

Thus `I` counts inversions separately inside the odd and even position
rows, while `K` counts increasing value pairs directed from an even row to
an odd row.

Froese--Renken's inverse `Gamma` processes the pairs `{u,v}`, `u<v`, from
inner intervals to outer intervals.  At the pair `{u,v}`, put

```text
x=2u,       y=2v-1.                                    (7)
```

It inserts the edge and swaps the values `x,y` precisely when they are in
edge configuration.  The definition and well-definedness of this algorithm
are at Froese--Renken, *Terrain-like Graphs and the Median Genocchi
Numbers*, arXiv:2210.16281v1, TeX lines 265--296 in
`references/items/arxiv/2210.16281v1/source/genocchi.tex`.

### Lemma 1.1 (rank drop)

Suppose that every pair strictly inside `{u,v}` is in non-edge
configuration in `sigma`.  If `x,y` are in edge configuration and

```text
sigma'=(x,y)sigma,
```

then

```text
ell(sigma')=ell(sigma)-1.                              (8)
```

### Proof

Put `p=p(x)` and `s=p(y)`.  Since `x<y`, edge configuration has two cases.

First suppose `p<s` and `p,s` have the same parity.  The value swap does
not change which values occupy each position row, so `K` is unchanged.
In the common row, swapping the increasing pair `x,y` raises the inversion
number by

```text
1+2N,
```

where `N` is the number of values `z` with

```text
x<z<y,       p<p(z)<s,       p(z)=p mod 2.             (9)
```

If `z` is odd, the pair `(x,z)` corresponds to an interval strictly inside
`{u,v}`; (9) would put it in edge configuration.  If `z` is even, the same
argument applies to `(z,y)`.  Both contradict the hypothesis, so `N=0`.
Therefore `I` increases by one and `ell` decreases by one.

Now suppose `p>s` and the parities are opposite.  Necessarily `p` is even
and `s` is odd.  Indeed, the other possibility and the Dumont inequalities
would give

```text
x>p>s>y,
```

contrary to `x<y`.  Before the swap, the pair `(x,y)` contributes one to
`K-I`; after the swap it contributes zero.  Values below `x` or above `y`
have cancelling total contributions through their two pairs with `x,y`.
A direct two-row check shows that an intermediate value `x<z<y` contributes
an additional drop of two exactly in either of the following situations:

```text
p(z) is even and p(z)>p;
p(z) is odd  and p(z)<s.                               (10)
```

Neither can occur.  For odd `z`, either condition in (10) puts the strictly
inner pair `(x,z)` in edge configuration.  For even `z`, it instead puts
the strictly inner pair `(z,y)` in edge configuration.  Hence the pair
`(x,y)` supplies the entire change, namely one.  This proves (8). `square`

### Theorem 1.2 (terrain edge-rank formula)

For every terrain-like graph `G` on `[r]`,

```text
|E(G)|=ell(Pi(G)).                                     (11)
```

### Proof

Run `Gamma` on `sigma=Pi(G)` in any valid order.  Immediately before an
accepted pair is processed, all strictly inner pairs have already been
processed and are in non-edge configuration by Froese--Renken's invariant
(TeX lines 298--333).  Lemma 1.1 says that each accepted swap lowers `ell`
by one.  Their proof that `Gamma` and `Pi` are inverse shows that the
algorithm accepts exactly the edges of `G` and finishes at

```text
pi_0=214365...(2r)(2r-1).
```

The even position row of `pi_0` is `1,3,...,2r-1`, the odd position row is
`2,4,...,2r`, and both have zero inversions.  Consequently

```text
K(pi_0)=binom(r+1,2),       ell(pi_0)=0.
```

Reversing the `|E(G)|` unit drops proves (11). `square`

## 2. Specialization to the right-covered class

Let `G in RCT_r`, put `n=r-1`, and let `theta=theta(G)` be the Genocchi
permutation of order `2n` constructed in Claim 5 by deleting the two forced
entries of `Pi(G)` and shuffling the remaining rows.  The forced entries are

```text
Pi(G)(2)=1,       Pi(G)(2r-1)=2r.                      (12)
```

The row shuffle preserves the order inside each parity row.  The removed
`1` is first in the even row and the removed `2r` is last in the odd row,
so neither contributes a row inversion.  Hence

```text
I(Pi(G))=ine(theta).                                   (13)
```

Here the right side is Han--Zeng's statistic because odd positions of a
Genocchi permutation are excedances and even positions are
non-excedances; see their definition of `ine` at extracted lines 631--657
in
`references/derived/text/han-zeng-q-polynomes-gandhi-denert.txt`.

Let the step labeled by the value `i` be up when `theta^(-1)(i)` is even
and down when it is odd.  Han--Zeng prove that this is a Dyck path; their
definition and height interpretation are at extracted lines 594--625.  If
its successive heights are `h_1,...,h_(2n)`, put

```text
A(delta)=sum_i floor(h_i/2).                           (14)
```

Let `K(theta)` count an up-step value smaller than a down-step value.
Restoring the two forced values in (12) creates exactly `2r-1` additional
pairs counted by `K`, so

```text
K(Pi(G))=K(theta)+2r-1.                                (15)
```

For any balanced up/down word of length `2n`,

```text
sum_i h_i=2K(theta)-n^2.
```

Since `h_i` has the parity of `i`, this gives

```text
A(delta)=K(theta)-binom(n+1,2).                        (16)
```

Substitute (13)--(16) into (11), using `r=n+1`.  The result is

```text
|E(G)|=n+A(delta)-ine(theta),                          (17)
```

which is exactly (3).

## 3. The path-fiber q argument

For a fixed Dyck path `delta`, Han--Zeng's construction gives

```text
W_delta(q)=sum_(theta:psi(theta)=delta) q^ine(theta).  (18)
```

Their Lemma 7, at `x=y=1`, expresses this as a product over the up steps.
An up step ending at height `d` contributes

```text
[j]_q^2               if d=2j-1,
[j]_q [j+1]_q         if d=2j.                        (19)
```

See extracted lines 690--768.  Each factor in (19) is palindromic of
degree `d-1`.  Moreover,

```text
sum_(up steps ending at d) (d-1)=A(delta);             (20)
```

Indeed, match each up step ending at height `d` with its parenthesis-matched
down step, which ends at height `d-1`; their contributions to (14) sum to
`floor(d/2)+floor((d-1)/2)=d-1`.  Thus

```text
q^A(delta) W_delta(q^(-1))=W_delta(q).                 (21)
```

Claim 5 is a bijection between `RCT_r` and all these `theta`.  Equation
(17), followed by (18)--(21), proves the stronger fiberwise identity

```text
sum_(G:psi(theta(G))=delta) q^(|E(G)|-n)
 =W_delta(q)
 =sum_(theta:psi(theta)=delta) q^ine(theta).           (22)
```

Summing over `delta` and applying Han--Zeng Corollary 10 (extracted lines
802--810) gives (1). `square`

The first coefficient rows are

```text
r=2:  1
r=3:  2+q
r=4:  5+7q+4q^2+q^3
r=5:  14+36q+45q^2+35q^3+18q^4+6q^5+q^6.
```

Thus the ordinary Genocchi number at `q=1` is only the ungraded shadow of
the edge distribution.  Combining (1) with Claim 1 proves the
representation-theoretic identity (2).

## 4. Computational audit and literature boundary

The exact verifier checks every terrain graph through `r<=6`.  It verifies
the rank formula, every unit rank drop in the full `Gamma` trace, exact
recovery of the input edge set, the pointwise complement formula (3), and
the stronger path-fiber identity (22).  The files are

- `experiments/type-a-pretorsion-combinatorics/terrain_edge_q_gandhi.py`;
- `data/type-a-pretorsion-combinatorics/terrain_edge_q_gandhi_v1.json`;
- `results/type-a-pretorsion-combinatorics/terrain_edge_q_gandhi_v1.md`.

The `r=6` edge-excess row is

```text
42,165,330,440,433,330,198,93,33,8,1,
```

with total `2073=G_12`.

The local-catalog search first recovered Froese--Renken's ungraded
terrain/Dumont bijection.  Pilaud's later plumbing bijections are explicitly
size-preserving for the full crossing-internally/externally closed graph
classes (arXiv:2512.05001v2, TeX lines 202--217 in
`references/items/arxiv/2512.05001v2/source/MarioLuigi.tex`).  Targeted web
searches for terrain edge distributions, right-covered terrain graphs, and
q-Gandhi refinements found no statement of (1), (3), or (11).  This is a
search report, not a definitive novelty claim.

## Canonical implications

1. Add the terrain edge-rank formula and right-covered q-Gandhi identity as
   a proved/agent durable claim.
2. Record the exact numerical bridge (2) between right-covered terrain
   graphs and equioriented type-A pretorsion theories.
3. Retain signed even-vertex decimation as the next QNEG target; the present
   theorem explains the full positive edge distribution of its support but
   does not prove the fiber cancellation.
