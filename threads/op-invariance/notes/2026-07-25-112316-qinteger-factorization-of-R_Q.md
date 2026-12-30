Date: 2026-07-25 11:23:16 JST
Agent: claude
Type: conjecture, refuted
Strand: structural

# `R_Q(A;q)` factors into q-integers — REFUTED

Found while looking for a route to OP that does not go through covering theory
or the representation-directed case.  **The conjecture below is false.**  It is
kept in full because it was close enough to have been worth chasing, because the
refutation localizes exactly which structure does and does not survive past the
representation-directed scope, and because the way the evidence misled is a
reusable warning.  The refutation is in the last two sections.

## The observation

For every representation-finite algebra tested,

```text
R_Q(A;q) = prod_{i=1}^{r} [b_i + 1]_q ,        [m]_q = 1 + q + ... + q^{m-1},
```

with

```text
r = |Q_0|  (the number of simples),        sum_i b_i = |ind A|.
```

The factorization of a polynomial into q-integers is unique, so the multiset
`{b_i}` is an invariant of `A`.  Call it the **exponents** of `A`.

For a hereditary algebra of Dynkin type `Delta` this is nothing new: `L_Q(kQ)` is
the weak order on `W(Delta)`, `R_Q` is its Poincaré polynomial `prod [d_i]_q`,
and the `b_i` are the Coxeter exponents — which is why they come out
orientation-independent (`A_3` peak, valley and linear all give `1,2,3`; both
`D_4` orientations give `1,3,3,5`).  The content of the observation is that the
same shape persists

- for non-hereditary quotients (`A_4` linear with `rad^3 = 0` gives `1,2,3,3`),
- and, crucially, for **non-representation-directed** algebras, where `R_Q` is
  provably *not* a Bruhat-interval Poincaré polynomial.

The last point is worth stating precisely, because it rules out the obvious
explanation.  `R_Q(Lambda(n,l);q) = (1 + q + ... + q^l)^n`.  If this were
`sum_{u <= w} q^{N - ell(u)}` for some `w` in some Coxeter group, then `[e,w]`
would have exactly one element of rank `1`, i.e. `w` would have a unique
reduced word of length `> 1` — impossible.  So `Lambda(2,2)` already has no
Bruhat model, and (since `r = |Q_0| = 2`, `|ind| = 4`, and no representation-
directed algebra has two simples and four indecomposables) it has no
representation-directed model either.

## Why this matters for OP

Because the exponents are an invariant,

```text
OP   <==>   exponents(A) = exponents(A^op).
```

Two of the three pieces of data are already visibly op-invariant:
`r = |Q_0|` and `sum_i b_i = |ind A|`.  So the whole conjecture is localized in
the individual exponents.  Identifying `{b_i}` by an op-symmetric formula would
prove OP outright.

Two further consequences.

1. **Palindromicity.**  Each `[m]_q` is palindromic, so `R_Q(A;q)` is, i.e.
   `R_Q(A;q) = q^N R_Q(A;1/q)`.  Confirmed independently on every algebra in the
   census.
2. **In the representation-directed case the observation is exactly rational
   smoothness.**  Claim 124 gives `R_Q(A;q) = sum_{u <= w_A} q^{N - ell(u)}`, so
   the factorization is a statement about the Bruhat interval `[e, w_A]`.  By
   Carrell--Peterson, `[e,w]` is rank-symmetric iff the Schubert variety `X_w` is
   rationally smooth, and for rationally smooth `w` the Poincaré polynomial
   factors as `prod (1 + q + ... + q^{b_i})`.  So, for representation-directed
   `A`, the observation says: **the AR mesh word represents a rationally smooth
   element**.  That is a sharp, self-contained question about mesh words, and it
   is new here.

## Status

**Refuted.**  See "Refutation" below.  The fallback I proposed — that
palindromicity survives — is *also* false, and was already refuted in the
`bh-campaign` thread before this session; see "Prior art" at the end.

## Evidence for the (false) observation, and its scope

`experiments/op-invariance/qinteger_factorization.py`, output
`data/op-invariance/qinteger_factorization.json`.  Engine: the Rust QPA port via
`subcat.qpa_lattice`; field `GF(3)`; algebras are truncated path algebras of
tree and cyclic quivers, whose Hom dimensions do not depend on the field.
`ind A` is enumerated completely (with the one-above stabilization witness) and
`L_Q`, `L_S` are computed with collective generation.

**37 algebras, 16 of them not representation-directed.**  In every one:
the factorization exists, `r = |Q_0|`, `sum b_i = |ind A|`, OP holds, and the
exponents of `A` and `A^op` agree.  No failures.

| algebra | `ind` | `Q_0` | directed | exponents |
| --- | --- | --- | --- | --- |
| `A_n` linear, `rad^l` | | | yes | `min(i,l)` for `i = 1..n` |
| `A_3` peak / valley / linear hereditary | 6 | 3 | yes | `1,2,3` |
| `A_4` zigzag hereditary | 10 | 4 | yes | `1,2,3,4` |
| `D_4` subspace / factorspace | 12 | 4 | yes | `1,3,3,5` |
| `D_4` mixed, `rad^2 = 0` | 8 | 4 | yes | `1,2,2,3` |
| commuting square, `rad^2 = 0` | 10 | 4 | yes | `2,2,3,3` |
| `Lambda(n,l)` | `nl` | `n` | **no** | `l` repeated `n` times |
| 2-cycle + pendant in / out, `rad^2 = 0` | 7 | 3 | **no** | `2,2,3` |
| 3-cycle + pendant in, `rad^2 = 0` | 9 | 4 | **no** | `2,2,2,3` |
| triangle and its opposite, `rad^2 = 0` | 9 | 3 | **no** | `2,3,4` |

A separate census over all connected quivers on up to four vertices with at most
one arrow per ordered pair and `rad^l = 0` for `l = 2,3,4`
(`experiments/op-invariance/refined_op_census.py`) agrees: every profile
factors, every profile is palindromic.

## What the exponents are *not*

Tried and refuted as formulas for `{b_i}`, each on the algebras listed:

- the multiset of top-multiplicities `#{X : top X = S_v}` — matches only when
  every indecomposable has simple top (uniserial cases); fails at `A_3` peak,
  `D_4`, the pendant cycles;
- the multiset of socle-multiplicities — same, dually;
- `tau`-orbit sizes — matches `A_3` linear (`3,2,1`) but not `A_3` peak, where
  the orbits are `2,2,2` and the exponents are `1,2,3`;
- Loewy lengths of the indecomposable projectives — matches the Nakayama cases
  and fails at `A_3` peak;
- Coxeter exponents of the `tau`-orbit graph `Delta` — matches the hereditary
  cases by construction and fails at `A_3` linear with `rad^2 = 0`, where
  `Delta = A_3` but the exponents are `1,2,2`.

Also refuted: the finer statistics that would have made a bijection easy.  In
the census, refining `q^{|C|}` by total dimension `t^{sum dim X}` fails on `A_3`
peak, and refining by the class of `sum_{X in C} [X]` in `K_0` fails almost
everywhere.  So the Q/S coincidence is genuinely a coincidence of the
size-graded counts only, consistent with the recorded absence of any pointwise
or fixed functorial bijection.


## The sharpening that made it testable, and false

The exponents, where they exist, turned out to be the conjugate of the
**length distribution**: with `lambda_k = #{X in ind A : length X = k}`,

```text
R_Q(A;q)  =?=  prod_i [ lambda'_i + 1 ]_q .
```

This matched every algebra above, and it reduces to the classical statement for
hereditary Dynkin algebras, where the length of an indecomposable is the height
of its positive root and the conjugate of the height distribution is the multiset
of Coxeter exponents.

It would also have **proved OP outright**: the `k`-duality `D : mod A -> mod A^op`
is a length-preserving bijection `ind A -> ind A^op`, so `lambda` and therefore
the whole right-hand side are op-invariant, and `R_S(A;q) = R_Q(A^op;q)` would
give `R_Q(A;q) = R_S(A;q)` immediately.

## Refutation

Both the formula and the bare factorization are false.

**Counterexample 1.**  `A = kQ/rad^2` with `Q` on `v0, v1, v2` and arrows
`v0 -> v1`, `v0 -> v2`, `v1 -> v2`, `v2 -> v0`.  Representation-finite: the
separated quiver is `A_4` disjoint `A_2`.  `|ind A| = 10`, with lengths
`1,1,1,2,2,2,2,3,3,4`, so `lambda = (3,4,2,1)` is not even weakly decreasing.

```text
R_Q = R_S = 1, 3, 7, 11, 15, 16, 15, 11, 7, 3, 1        (total 90)
```

Not a product of q-integers: divisible by `[3]_q` and `[5]_q` and by no other
`[m]_q`, and no multiset `{b_i}` has `sum b_i = 10` with `prod (b_i+1) = 90`.
The length-partition formula predicts `1,4,9,15,20,22,20,15,9,4,1`.

Verified three independent ways, which agree exactly: brute-force enumeration of
all `2^10` subsets with `Closure.families()`, the pure-Python Horn closure, and
the Rust `delete-layer-par` profiler.  The indecomposable enumeration is complete
(the count is stable at bounds 4, 5 and 6).

**Counterexample 2.**  `A = kQ/rad^3` with `Q` on `v0, v1, v2` and arrows
`v0 -> v1`, `v0 -> v2`, `v1 -> v0`.  `R_Q = 1,3,6,11,16,20,23,23,20,16,11,6,3,1`,
total `160`, again not a q-integer product.  Found independently, by the census
rather than by hand.

**Why the evidence misled.**  Every algebra in the original 37 and in the earlier
census had at most one arrow per ordered pair *and* few arrows — the hand-picked
family had none with more arrows than vertices, and the census runs that would
have reached them had not finished.  Both counterexamples need `|Q_1| > |Q_0|`,
which is exactly where `lambda` stops being a partition.  The lesson is the
recorded one: a census is evidence only in its stated scope, and "sparse quivers"
was an unstated scope restriction.

## What survives

- **Palindromicity.**  `R_Q(A;q) = q^N R_Q(A;1/q)` in every algebra tested,
  including both counterexamples.  In the representation-directed case this is,
  by Carrell--Peterson, exactly rational smoothness of the AR mesh word `w_A`.
  It is the surviving structural conjecture; it does not by itself give OP,
  since `R_S` is palindromic too.
- **OP itself**, everywhere tested.
- The list of refuted candidate formulas and refuted refinements above, all of
  which remain valid negative information.


## Prior art, which I should have read first

The whole question of the *shape* of `R_Q(A;q)` is the owner-directed remit of
the `bh-campaign` thread, and it had already been mapped there:

- `bh-campaign:18` — palindromy is **false** in general.  The bowtie has 11
  indecomposables, 126 closed sets, and `R = 1,3,7,13,18,22,21,18,12,7,3,1`,
  which is not palindromic; it is minimal non-Peck in the connected monomial
  string class with relation length at most five.
- `bh-campaign:19` — the reversal formula `R_{A^op}(q) = q^n R_A(1/q)` is
  **false**: bowties are self-opposite with non-palindromic `R`.
- `bh-campaign:28` — the true recorded law is *palindromic implies cyclotomic
  product*, with the forward direction proved and the converse verified on 278
  independently harvested palindromic profiles.

A q-integer product is a strictly special cyclotomic product, so what I
conjectured was a strictly stronger — and false — version of a statement already
on record, and my two counterexamples are consistent with `bh-campaign:28`
rather than in tension with it.  Both counterexamples are palindromic, so they
do not touch `bh-campaign:18` either.

**Process correction.**  Structural questions about `L_Q(A)` as a ranked lattice
belong to `bh-campaign` and must start from its claim catalog.  Reading it first
would have cost minutes and saved this entire line.  The second, self-inflicted
error was the evidence bias: every algebra I tested had at most one arrow per
ordered pair and few arrows, and both counterexamples need `|Q_1| > |Q_0|`.

## Next

The exponent route is closed and there is no surviving shape conjecture from
this line.  OP itself held in every case computed here, including both
counterexamples.
