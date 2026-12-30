# Barnard--Hanson's full-rank semibrick-pair conjecture is false

Date: 2026-08-17T20:24:49+09:00
Agent: Codex (GPT-5)

## Status and source

Status: proved/agent; verified computationally over `Q`, `GF(2)`, and `GF(5)`.

Barnard and Hanson, *Pairwise Compatibility for 2-Simple Minded Collections
II: Preprojective Algebras and Semibrick Pairs of Full Rank*,
arXiv:2010.08645v3, formally conjecture at source `final_version.tex`, lines
2408--2415, that for a tau-tilting finite algebra a semibrick pair is
completable if and only if its smallest containing wide subcategory has as many
simple objects as the pair has objects.  Immediately before the formal
conjecture, they state the stronger expected input: every full-rank semibrick
pair over a tau-tilting finite algebra should be a two-term simple-minded
collection.

The example below refutes both statements over every field.  It uses the
paper's right-module and semibrick-pair conventions from source lines
156--185 and 378--384.

## The algebra and the four modules

Let `k` be any field and let

```text
          a       c
      0 ----> 1 ----> 3
      |                   with ac=0=bd.
      | b             d
      +----> 2 ---->
```

More formally,

```text
A = kQ/(ac,bd),
Q = {a:0->1, b:0->2, c:1->3, d:2->3}.
```

All possible paths of length two vanish, so `rad(A)^2=0`.  For an arrow
`i->j`, write `[i->j]` for the right `A`-module having one-dimensional spaces
at `i,j`, the identity on that arrow, and zero elsewhere.  Put

```text
D1=[0->1],   D2=[0->2],
U1=[1->3],   U2=[2->3],
D={D1,D2},   U={U1,U2}.
```

The separated quiver of `A` is

```text
A3 disjoint-union A3 disjoint-union A1 disjoint-union A1:

1^- <- 0^+ -> 2^-       1^+ -> 3^- <- 2^+,
```

with the isolated vertices `0^-` and `3^+`.  The classical separated-quiver
criterion for radical-square-zero algebras therefore shows that `A` is
representation finite, hence tau-tilting finite.  In fact, its ten
indecomposable modules are the four simples, the four arrow modules, the
projective `P0=e0 A`, and the injective `I3`.

## 1. The four objects form a semibrick pair

Each arrow module is a brick over every field.  Direct inspection of the four
one-arrow representations gives

```text
Hom(D1,D2)=0=Hom(D2,D1),
Hom(U1,U2)=0=Hom(U2,U1),
Hom(Di,Uj)=0                    for all i,j.
```

The projective `P0` has dimension vector `(1,1,1,0)` and radical
`S1 direct-sum S2`.  There are exact sequences

```text
0 -> S2 -> P0 -> D1 -> 0,
0 -> S1 -> P0 -> D2 -> 0.
```

Thus `Omega(D1)=S2` and `Omega(D2)=S1`.  For every `i,j`,

```text
Hom(S_(3-i),Uj)=0,
```

because `U1=P1` and `U2=P2` have simple socle `S3`, while their respective
tops do not embed.  Applying `Hom(-,Uj)` to the two projective presentations
therefore gives

```text
Ext^1(Di,Uj)=0                  for all i,j.
```

Consequently `D disjoint-union U[1]` is a semibrick pair, and its four
objects equal `rank(A)`.

## 2. Its smallest containing wide category is all of `mod A`

There is a morphism `f1:U1->D1` which is the identity at vertex `1` and zero
at the other vertices.  It has

```text
kernel(f1)=S3,  image(f1)=S1,  cokernel(f1)=S0.
```

Similarly, the identity at vertex `2` defines `f2:U2->D2` with kernel `S3`,
image `S2`, and cokernel `S0`.  A wide subcategory containing the four arrow
modules is closed under kernels, cokernels, images, and extensions.  It
therefore contains all four simple modules and hence every finite-dimensional
`A`-module.  The smallest containing wide subcategory is `mod A`, which has
four simple objects--exactly the size of the pair.

## 3. The pair is not completable

Barnard--Hanson's torsion-pair description at source lines 500--526 says that
if `D disjoint-union U[1]` is a two-term simple-minded collection, then

```text
Filt(Fac(D)) = left-perp(U).
```

The projective `P0=e0 A` belongs to `left-perp(U)`, since

```text
Hom_A(P0,Uj) = Uj e0 = 0       for j=1,2.
```

On the other hand, every module `M` in `Filt(Fac(D))` satisfies

```text
dim M_0 >= dim M_1 + dim M_2.                 (*)
```

Indeed, the joint arrow map from vertex `0` to vertices `1,2` is an
isomorphism on every direct sum of copies of `D1,D2`.  If `K` is a submodule
of such a sum, its restriction embeds `K_0` into `K_1 direct-sum K_2`.
Subtracting dimensions shows that every quotient satisfies `(*)`, and the
inequality is preserved under extensions.  But `P0` has dimension vector
`(1,1,1,0)`, so it violates `(*)`.  Hence

```text
P0 in left-perp(U) but P0 not in Filt(Fac(D)),
```

and the pair is not a two-term simple-minded collection.

Every two-term simple-minded collection over `A` has `rank(A)=4` objects by
source lines 533--552.  Since the displayed semibrick pair already has four
objects, any completion would have to equal it.  It is therefore not
completable.

## Computational audit

The exact Python-QPA verifier reconstructs the algebra and all ten
indecomposable right modules, checks the Hom and Ext vanishing, enumerates all
42 support-tau-tilting states and their two-term simple-minded collections,
and enumerates all full-rank semibrick pairs.  Over each of `Q`, `GF(2)`, and
`GF(5)` it finds 43 full-rank pairs and exactly one which is not a two-term
simple-minded collection: the pair above.  Within the same QPA engine, AR
knitting separately cross-checks the complete ten-module catalog over `GF(2)`
and `GF(5)`.

Exact command from the repository root:

```text
UV_CACHE_DIR=/tmp/uv-cache-paper-conj uv run python experiments/paper-conjecture-resolutions/verify-barnard-hanson-full-rank-counterexample.py
```

The engine is the repository's `qpa` Python binding, with the QPA Rust port
passing the session preflight at incidental port commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.  Modules are right modules and
paths multiply left-to-right.  The computation is deterministic.

Evidence files:

- [`barnard-hanson-full-rank-counterexample.md`](../../../results/paper-conjecture-resolutions/barnard-hanson-full-rank-counterexample.md)
- [`verifier`](../../../experiments/paper-conjecture-resolutions/verify-barnard-hanson-full-rank-counterexample.py)
- local ignored certificate:
  `data/paper-conjecture-resolutions/barnard-hanson-full-rank-counterexample.json`

## Literature audit

The repository catalog and local arXiv texts were searched for the exact
phrases `full-rank semibrick`, `full rank semibrick`, `smallest wide
subcategory containing`, and `semibrick pair with`.  The exact conjectural
formulation occurs only in arXiv:2010.08645v3; no later local arXiv source was
found which proves or refutes it.  No web fetch was used.

## Canonical implications

- Barnard--Hanson's formal wide-subcategory/completability conjecture is
  false, already for an eight-dimensional representation-finite
  radical-square-zero algebra of rank four.
- Their stronger expected full-rank statement is also false: a full-rank
  semibrick pair over a tau-tilting finite algebra need not be a two-term
  simple-minded collection.
- The paper's positive theorem for pairs of size at most three is sharp in
  cardinality.
