# The v2 tilting wall and two singular Boundedness near misses

Date: 2026-08-05T09:19:23+09:00
Agent: codex

Status: the finite algebra/module statements `verified-computationally` over
`GF(2)`; the perfect-summand wall `proved/agent` from the presilting rank
bound.

## A general wall

If a basic self-orthogonal module over an `n`-simple algebra has finite
projective dimension, its stalk complex is a basic presilting object in
`K^b(proj A)` and therefore has at most `n` indecomposable summands.  Hence
every Boundedness-conjecture witness must contain an infinite-projective-
dimension summand.

In particular, suppose an `n`-summand self-orthogonal baseline already has
finite projective dimension.  A same-rank completion cannot simply add a
distinct projective-injective module while preserving perfectness: the
projective-injective is automatically Ext-orthogonal to the baseline in both
directions, and the resulting `(n+1)`-summand perfect presilting object is
impossible.  A viable completion must deliberately cross the singular wall.

## The v2 transport pair is tilting

Over `GF(2)`, let

```text
A = kQ/(aa,dcdc,dc-dac),
a:1->1, c:1->2, d:2->1,
```

with traversal-order products and right modules.  The two v2 modules have
dimension vectors

```text
M1: [2,0],  a=[[0,1],[0,0]], c=d=0,
M2: [6,2].
```

For `M2`, the arrow matrices have rows

```text
a: 010000,000000,000100,000000,000001,000000,
c: 00,10,01,01,00,00,
d: 001000,000010.
```

QPA gives `dim(A)=20`, indecomposable projective dimension vectors
`[10,4],[4,2]`, and

```text
Omega(M1)=P2^2,   Omega(M2)=P2,
pd(M1)=pd(M2)=id(M1)=id(M2)=1,
Ext_A^1(M_i,M_j)=0 for all i,j.
```

Thus `T=M1 direct-sum M2` is a classical tilting module, not an unexplained
infinite-pd rigid pair.  Its endomorphism algebra has dimension 10.  This
closes every rank-preserving completion that keeps both modules perfect.

## A one-socle stretch reaches the wall and fails in degree three

Replace the relation `dcdc=0` by retaining it as a radical-annihilated socle
class:

```text
B = kQ/(aa,dc-dac,cdcdc,dcdcd).
```

Then `dim(B)=21`; the indecomposable projectives have dimension vectors
`[10,4],[4,3]`, and the second is injective.  The same matrices still define
inflated modules `M1,M2`.  If `N` is the `[4,2]` module, then

```text
Omega(M1)=N^2,   Omega(M2)=N,   Omega(N)=S2,
Ext_B^1(N,N)=0,  Ext_B^2(N,N)=1.
```

The exact self/cross profiles of the pair in degrees `1,...,4` are

```text
M1 -> M1: 0,0,4,4       M1 -> M2: 0,0,2,2
M2 -> M1: 0,0,2,2       M2 -> M2: 0,0,1,1.
```

Therefore `P2 direct-sum M1 direct-sum M2` is a rank-two, three-summand
candidate that passes every Ext test through degree two, but it is not
self-orthogonal: the first failure is exactly degree three.  The stretch
achieves the necessary loss of perfectness and the projective-injective gate,
but the same new socle class creates the higher return.

## A balanced rank-three gendo host fails in degree two

Let `E=End_A(T)` and `Lambda=T(E)` be its trivial extension.  QPA gives
`dim(E)=10`, `dim(Lambda)=20`, with `Lambda` symmetric.  Form

```text
Gamma = End_Lambda(Lambda direct-sum S1).
```

This is a 23-dimensional three-simple algebra.  Its indecomposable
projectives have dimension vectors

```text
[4,4,1], [4,8,0], [1,0,1]
```

and projective-injective flags `[true,true,false]`.  Put
`Y=tau^(-1)S3`.  Then `Y` has dimension vector `[3,4,0]`,
`Omega(Y)=P3`, and `pd(Y)=1`; consequently

```text
P1 direct-sum P2 direct-sum Y
```

is the natural three-summand tilting baseline.  A fourth compatible summand
must again cross the singular wall.

Let `X=tau S3`.  The space `Ext^1(X,Y)` has dimension three.  Two
indecomposable middle summands in its complete `GF(2)` universal-extension
subspace lattice pass every degree-one test with `Y`:

```text
dimvec(Z1)=[5,6,0],    Ext^(1,2)(Z1,Z1)=(0,3),
                         Ext^(1,2)(Z1,Y)=(0,2);

dimvec(Z2)=[7,10,0],  Ext^(1,2)(Z2,Z2)=(0,7),
                         Ext^(1,2)(Z2,Y)=(0,4).
```

In both cases `Ext^i(Y,Z_j)=0` for `1<=i<=5`.  Thus the balanced host has the
ideal rank accounting--two projective-injectives plus two nonprojective
letters--but both natural fourth letters fail already in degree two.

## Reproduction

The maintained verifier reconstructs all three hosts and asserts the displayed
syzygies, tilting tests, projective-injective flags, extension modules, and Ext
profiles:

- [`verify_boundedness_completion_near_misses.py`](../../../experiments/phantom-counterexample/verify_boundedness_completion_near_misses.py)
- [`boundedness-completion-near-misses.json`](../../../results/phantom-counterexample/boundedness-completion-near-misses.json)

Command:

```text
UV_CACHE_DIR=/tmp/homological-uv-cache uv run python \
  experiments/phantom-counterexample/verify_boundedness_completion_near_misses.py
```

Engine: `qpa-rust 0.1.0` through its Python binding; Python 3.12.11;
`GF(2)`; right modules; traversal-order products.

## Canonical implications

- The v2 pair is a tilting baseline.  Reusing it for a Boundedness witness
  requires a completion that makes at least one new or transported letter
  genuinely singular; homological embeddings preserving finite projective
  dimension cannot work.
- The one-socle stretch is a useful degree-three near miss.  A deformation
  must retain its projective-injective while cancelling the `S2` return in
  `Omega^2(N)`.
- The rank-three gendo host improves the failure to degree two and isolates a
  sharper target: alter the universal-extension relation so that the new
  middle term is singular and degree-two orthogonal without disturbing the
  two projective-injectives.
- These are exact construction boundaries, not a refutation of Enomoto's
  Boundedness Conjecture.
