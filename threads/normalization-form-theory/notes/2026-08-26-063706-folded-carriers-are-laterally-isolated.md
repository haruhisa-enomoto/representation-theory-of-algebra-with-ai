# Folded carriers are laterally isolated

Date: 2026-08-26T06:37:06+09:00
Agent: codex
Status: proved/agent

## Proposition 169

Let `r:b→b` be the base loop of a completed order-two folded carrier in the
ray category `P` of a basic finite-dimensional representation-finite algebra.
Let `x` be a nonbase vertex of the carrier and let `z` lie outside it.  Then

```text
P(z,b)≠0                 implies                 P(x,z)=0. (169.1)
```

Together with claim 66 this is the full incoming isolation law

```text
P(z,b)r=0=P(x,z).                                      (169.2)
```

The dual outgoing law follows in `Aᵒᵖ`.

## 1. Reduction to two opposite lateral arrows

Use the fold segments `e:b→x` and `l:x→b` from claim 66.  If the
three-idempotent corner has a relative arrow `g:z→b`, Proposition 168 already
gives `(169.1)`.  We may therefore assume that there is no such arrow.

Let `h` be the full ray of `P(z,b)`.  The last-entrance argument of claim 66
does not require `hr≠0` once the absence of a direct arrow is assumed.  A
stable relative path for `h` cannot revisit `z` or `b` by fullness, and it
cannot revisit `x` because `rad C(x,x)l=0`.  Its last arrow is consequently
`l`, and the preceding part is one relative arrow

```text
d:z→x,                         h=dl.                    (169.3)
```

Claim 66 gives

```text
dlr=0.                                                    (169.4)
```

Assume for contradiction that `P(x,z)≠0`.  A relative arrow `b→z` is
impossible by the dual of Proposition 168, applied to the arrow `d:z→x`.
The first entrance of a stable path from `x` into `z` must therefore be a
relative arrow

```text
a:x→z.                                                   (169.5)
```

The separated graph of `r,e,l,d,a` is the path `A₆`.  It contains all six
separated vertices, so any further relative arrow creates a cycle or a
parallel edge.  Thus `(169.3)` and `(169.5)`, together with the fold arrows,
are the exact relative quiver of the corner.

## 2. A factor-closed twelve-ray quotient

In the normed basis of claim 59 or the marked semi-normed basis of claim 63,
retain

```text
C(b,b): 1,r,r²             C(x,x):1          C(z,z):1
C(b,x): e,re               C(x,b):l,lr
C(z,x): d                  C(z,b):dl         C(x,z):a.  (169.6)
```

These twelve rays are factor-closed.  The five relative arrows have no
proper factors.  The full ray `dl` has only the displayed relative factors
`d,l`, because the exact `A₆` relative quiver supplies no competing entrance
into `b`.  Fold uniqueness protects `r²`.  Finally `re` and `lr` are
nondeep, since

```text
(re)l=e(lr)=r³≠0;
```

a different relative factorization would give a nondeep essential contour
containing `r` once, contrary to claim 64.

The complement of `(169.6)` is therefore a two-sided ideal.  In
characteristic two the marked seam `lre` is omitted, and disjointness of
folded carriers prevents any other marked multiplication from landing in
the retained set.  After rescaling `e`, the quotient is the algebra
`B_lat` with

```text
el=r²,
le=lre=lr²=r²e=r³=dlr=ad=da=ea=0.                    (169.7)
```

Its normal basis is exactly `(169.6)`, so `dim B_lat=12`.

## 3. The nine-occurrence obstruction

Map the following bound category to `B_lat`:

```text
                     1 --e→ 4 ←d-- 5
                     |       |
                     r       l
                     ↓       ↓
             6 --l→  2 --r→ 3
             |       |
             a       e
             ↓       ↓
             7       8 ←d-- 9

el=rr from 1 to 3,                  le=0 from 6 to 8. (169.8)
```

The source has `22` Hom-basis paths.  On vertices `1,…,9`, take the positive
dimension vector

```text
(3,5,3,4,2,2,1,2,1).                                  (169.9)
```

The nine arrow matrices have total dimension `86`.  The commutativity and
zero relations impose at most `3·3+2·2=13` scalar equations.  Hence the
representation variety has dimension at least `73`, equal to the dimension
of the base-change group.  Common scalar automorphisms stabilize every
representation, so every orbit has dimension at most `72`.  Thus the source
has infinitely many isomorphism classes over every algebraically closed
field and is representation-infinite.

The integral certificate solves all `237` left and right one-arrow
naturality equations and constructs a retraction of

```text
Hom(source) → Hom(B_lat)(F−,F−).
```

The occurrence functor is therefore cleaving.  The split-unit transfer used
in Proposition 168 makes `B_lat` representation-infinite.  But `B_lat` is a
quotient of an idempotent corner of `A`, which is representation-finite by
the coinduction proof in claim 66.  This contradiction proves `(169.1)`.

## Exact certificate

Run

```text
uv run python \
  experiments/normalization-form-theory/deep_fold_lateral_minimal_obstruction.py
```

The expected output and software manifest are in
`results/normalization-form-theory/deep_fold_lateral_minimal_obstruction.md`.
The calculation is integral except for the non-load-bearing `GF(5)` QPA
dimension sanity check.

## Canonical implications

- Admit the full lateral isolation law `(169.2)` and its dual.
- The larger fourteen-dimensional obstruction of claim 67 remains correct,
  but the ambient reduction needs only the smaller twelve-dimensional
  factor-closed quotient `(169.7)`.
- A deep contour meeting a folded loop can now be confined entirely to the
  folded support; this is the final local input for proving that the loop is
  not an essential arrow.
