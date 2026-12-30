# A direct fold entrance forbids a lateral exit

Date: 2026-08-26T06:37:05+09:00
Agent: codex
Status: proved/agent

## Proposition 168

Let `r:b→b` be the base loop of a completed order-two folded carrier in
`P=ray(A)`, and let `x` be a nonbase vertex of that carrier.  Let `z` lie
outside the carrier.  In the three-idempotent corner on `{b,x,z}`, suppose
there is a relative arrow

```text
g:z→b.
```

Then

```text
P(x,z)=0.                                                (168.1)
```

The proof is independent of the characteristic.  It rebuilds the small
direct-arrow lemma needed in the classical isolation argument; that lemma is
not used as an input.

Products are written left-to-right.

## 1. The relative quiver is forced

Choose the two full fold segments

```text
e:b→x,                         l:x→b.
```

Claims 32, 34, and 42 give

```text
el=r²,  le=0,  r³≠0,  r⁴=0,  lr²=r²e=0,  re,lr≠0.       (168.2)
```

Claim 66 gives `gr=0` because `z` is outside the folded support.

Suppose `P(x,z)≠0`.  The radical-square-zero separated graph of the arrows
`r,e,l,g` is the Dynkin tree `D₅`; adding an arrow `b→z` gives affine
`D̃₅`, so no such arrow exists.  Take the first relative arrow by which a
stable path from `x` enters `z`.  It cannot start at `b`, by the preceding
exclusion, and a loop at `z` cannot be a first entrance.  Hence the corner
has a relative arrow

```text
a:x→z.                                                   (168.3)
```

The five arrows `r,e,l,g,a` have separated graph `E₆`.  All six separated
vertices already lie in this connected tree, so any further relative arrow
would add a parallel edge or a cycle and make the radical-square-zero quotient
representation-infinite.  Thus these five arrows are the exact relative
quiver of the corner.

## 2. The branch `ea≠0`

If `ea≠0`, it is the full ray of `P(b,z)`.  Indeed, a full stable relative
path from `b` to `z` cannot start with `r`, since that would make it a proper
source-radical multiple.  It must start with `e`; it cannot return through
`l`, since `el=r²` again makes it lower; and its first entrance into `z` is
the unique arrow `a`.  Continuing after that entrance would make the path a
proper target-radical multiple.  Hence the full path is exactly `ea`.

In the normed basis of claim 59, or the marked semi-normed basis of claim 63,
retain the eleven rays

```text
b,b: 1,r,r²          x,x:1        z,z:1
b,x: e,re             x,b:l        x,z:a
z,b: g                b,z:ea.                              (168.4)
```

This set is factor-closed.  The arrows and the full ray `ea` have only the
displayed factors.  The ray `r²` has only its fold factorizations, by fold
uniqueness.  The two-arrow ray `re` is nondeep because `(re)l=r³≠0`; a
different relative factorization would give a nondeep essential contour
containing `r` once, contrary to claim 64.

The span of all omitted basis rays is therefore a two-sided ideal.  The
marked seam `lre`, when present, is among the omitted rays, and carrier
disjointness prevents another marked seam from landing in `(168.4)`.  After
one scalar rescaling, the quotient has relations

```text
el=r²,
le=lre=lr²=r²e=r³=gr=lr=ag=ge=rea=0.                 (168.5)
```

Call this eleven-dimensional algebra `B₊`.

## 3. The branch `ea=0`

Suppose instead that `ea=0`.  Every morphism `x→b` lies in the ray ideal of
the full arrow `l`; by `(168.2)` its nonzero radical layers are `l` and `lr`.
Since `ag` is a product of two relative arrows, it is either zero or
`c lr`.  But

```text
eag=c elr=c r³,
```

whereas `ea=0` and `r³≠0`.  Thus `c=0` and

```text
ag=0.                                                     (168.6)
```

Now retain

```text
b,b: 1,r,r²          x,x:1        z,z:1
b,x: e,re             x,b:l,lr     x,z:a
z,b: g.                                                    (168.7)
```

This is factor-closed: besides arrows, only `r²,re,lr` need checking, and the
same fold-uniqueness and claim-64 argument applies.  The resulting
eleven-dimensional quotient `B₀` has

```text
el=r²,
le=lre=lr²=r²e=r³=gr=ea=ag=ge=0.                      (168.8)
```

## 4. Two short representation-infinite sources

For `B₊`, take the seven-occurrence bound category

```text
1 --r→ 2 --r→ 4 ←l-- 3 ←e-- 1,
2 --e→ 6,        3 --a→ 7,        5 --g→ 4,

rr=el.
```

Its positive dimension vector on vertices `1,…,7` is

```text
(1,2,2,2,1,1,1).
```

The arrow space has dimension `18`, the one matrix relation contributes at
most `2` equations, and the base-change group has dimension `16`.  Hence the
representation variety has dimension at least `16`, whereas every orbit has
dimension at most `15`.

For `B₀`, take the nine-occurrence category

```text
1 --r→ 2 --r→ 4 ←l-- 3 ←e-- 1,
5 --l→ 2 --e→ 7,       5 --a→ 6,
3 --a→ 8,              9 --g→ 4,

rr=el,                 le=0,                 ea=0.
```

The positive dimension vector

```text
(1,4,3,4,2,1,1,1,2)
```

gives arrow dimension `60`, at most `7` relation equations, base-change
dimension `53`, and orbit dimension at most `52`.  Both occurrence sources
therefore have infinitely many isomorphism classes over every algebraically
closed field.  If either had only finitely many indecomposables, the fixed
dimension vector would admit only finitely many direct-sum multisets, a
contradiction.

The integral checker constructs a two-sided retraction of the Hom-bifunctor
map for each occurrence: it solves respectively `154` and `225` complete
one-arrow naturality equations.  Therefore both functors are cleaving.  The
usual split-unit argument is elementary: every indecomposable source module
is a summand of the restriction of its induced target module, so a
representation-finite target could supply only finitely many source
indecomposables.  Hence `B₊` and `B₀` are representation-infinite.

Both are quotients of the representation-finite idempotent corner, contrary
to the coinduction argument in claim 66.  This proves `(168.1)`.

## Exact certificate

The deterministic command is

```text
uv run python \
  experiments/normalization-form-theory/deep_fold_direct_obstructions.py
```

The expected output and software manifest are in
`results/normalization-form-theory/deep_fold_direct_obstructions.md`.  The
normal-form and Hom-retraction calculations are integral; QPA over `GF(5)`
checks only the two target dimensions.

## Canonical implications

- Admit the direct-arrow half of lateral fold isolation.
- By duality, a relative arrow `b→z` forbids a morphism `z→x`.
- In the remaining no-direct-arrow branch, this dual statement excludes the
  competing exit `b→z` and forces the two lateral arrows needed for the
  minimal obstruction.
