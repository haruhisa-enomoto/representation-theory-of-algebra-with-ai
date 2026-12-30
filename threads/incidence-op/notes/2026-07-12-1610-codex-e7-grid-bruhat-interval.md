Date: 2026-07-12 16:10 JST
Agent: codex
Type: computation

# The 47-root asymmetric grid deletion has the exact E7 Bruhat profile

## Outcome

The hard seven-point specimen from
`2026-07-12-1605-codex-asymmetric-e8-grid-deletion.md` has the complete
aggregate Coxeter signature predicted by the live trace-sorting route.

Its incidence Tits lattice has determinant two and exactly 126 roots.  A
certified positive system makes the 47 nonnegative Tits roots into a biclosed
inversion set.  Exact left-descent peeling produces the reduced `E7` word

```text
w = 34565723465723465172346517234651723465723465726.         (0.1)
```

Subword-property enumeration of the full principal interval gives

```text
|[e,w]| = 1,059,840                                        (0.2)
```

and, coefficientwise,

```text
R_Q(A;q) = sum_(u<=w) q^(47-length(u)).                     (0.3)
```

Thus the reverse quotient profile is exactly the Coxeter-length histogram of
`[e,w]`.  This is a new aggregate certificate at 47 indecomposables and over
one million states, not a reuse of the smaller incidence battery.

It is not yet a statewise identification of quotient-deletion sets with
sorted supports.  In particular, (0.3) does not prove the trace--sorting
circuit lemma for this algebra, and still less for the full incidence class.
No OP or weak-OP counterexample is obtained.

## 1. Certified root enumeration

In the vertex order

```text
(0,0),(0,1),(0,3),(1,0),(1,1),(1,2),(1,3),
```

the symmetric Gram matrix `G`, normalized by `q(x)=x^T G x/2`, is

```text
[ 2 -1  0 -1  1  0  0 ]
[-1  2 -1  0 -1  0  1 ]
[ 0 -1  2  0  0  0 -1 ]
[-1  0  0  2 -1  0  0 ]
[ 1 -1  0 -1  2 -1  0 ]
[ 0  0  0  0 -1  2 -1 ]
[ 0  1 -1  0  0 -1  2 ].                                  (1.1)
```

Its determinant is two.  The diagonal entries of `2G^{-1}` are

```text
3,7,3,4,7,4,3.                                             (1.2)
```

For a root `x`, Cauchy--Schwarz in the `G` metric gives

```text
x_i^2 <= (x^T G x)(G^{-1})_ii = 2(G^{-1})_ii.              (1.3)
```

Hence (1.2) gives the finite coordinate box

```text
|x_i| <= 1,2,1,2,2,2,1.                                   (1.4)
```

Exhausting (1.4) gives exactly 126 norm-two roots.  The functional

```text
h(x)=x_1+3x_2+9x_3+27x_4+81x_5+243x_6+729x_7              (1.5)
```

is nonzero on all of them and defines 63 positive roots.  The seven
indecomposable positive roots form a simple system whose Gram matrix is an
`E7` Cartan matrix.  Exactly 47 roots have nonnegative coordinates in the
incidence basis (1.1), agreeing with the finite-type dimension-vector
theorem and the independent QPA module count.

Both this 47-root set and its complement inside the 63 positive roots are
closed under root addition whenever the sum is a root.  Thus it is biclosed.
The verifier does not infer inversion-set existence from biclosure alone: it
successively removes a simple left descent, reconstructs all 47 inversion
roots from the resulting word (0.1), and checks that they are exactly the
nonnegative Tits roots.

## 2. Exact interval histogram

The Coxeter-length histogram in increasing degree is

```text
[1,7,27,77,182,378,713,1247,2051,3205,4794,6902,9604,12956,
 16984,21673,26958,32717,38769,44879,50770,56140,60685,64126,
 66234,66851,65907,63430,59546,54471,48495,41957,35214,28610,
 22446,16955,12287,8506,5596,3476,2022,1090,537,237,91,29,7,1]. (2.1)
```

The verifier represents a Weyl element by the signed positive-root indices
of its seven simple-root images.  It enumerates all products of subwords of
(0.1), deduplicates exact Weyl elements, updates their Coxeter lengths from
the sign of `w(alpha_i)`, and obtains (0.2)--(2.1).  The JSON records the
state count after every prefix of the word.  Comparing (2.1) to the
independently generated profile source gives (0.3) coefficientwise.

## 3. Durable certificate

The paired artifacts are

```text
experiments/incidence-op/e7_grid_bruhat_interval_certificate.py
data/incidence-op/e7_grid_bruhat_interval_certificate.json
results/incidence-op/e7_grid_bruhat_interval_certificate.md
```

Run at repository root with

```text
bash tools/uv-run python \
  experiments/incidence-op/e7_grid_bruhat_interval_certificate.py
```

The script reads
`data/incidence-op/asymmetric_e8_grid_deletion_certificate.json` and stores
its SHA-256 digest.  Root arithmetic, coordinate bounds, reflections, Weyl
deduplication, Coxeter lengths, and profile comparison are exact integers.

## Interpretation

The earlier first-contact cases could conceivably have matched small Bruhat
intervals accidentally.  This specimen has 47 roots, a chiral incidence
presentation, a non-palindromic profile, and more than one million states;
nevertheless, its profile is exactly a principal `E7` interval.  This is
strong evidence that the AIRT/trace-sorting mechanism is seeing the correct
full-class structure.

The result also sharpens the residual theorem: the missing step is not the
existence of an inversion set or even the aggregate interval polynomial in
the tested examples.  It is the categorical proof that Hall trace circuits
and sorting circuits coincide for every representation-finite incidence
heart.

## Proposed ledger changes

- Add `verified-computationally/exact Coxeter arithmetic` for this fixed
  seven-point specimen: its 47 nonnegative Tits roots are `Inv(w)` for (0.1),
  and the 1,059,840-element principal `E7` interval has reverse quotient
  profile exactly.
- Record the certified root box (1.4), 126-root exhaustion, biclosure, and
  explicit inversion sequence reconstruction; do not call profile matching
  a statewise sorting theorem.
- Keep the trace--sorting circuit lemma and Incidence OP open.
