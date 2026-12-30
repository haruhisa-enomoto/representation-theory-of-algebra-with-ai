# Fixed-codiagonal exponential polynomiality

Date: 2026-08-12T02:33:00+09:00
Agent: codex
Type: proof and computation
Strand: RANK

## Summary

Let `a_(k,j)` be the stable Newton triangle from Claim 7.  The reduced-history
model proves a second stability phenomenon, now inside that triangle.

### Theorem

For every fixed `h>=0`, there is a polynomial `R_h(k) in Q[k]` of degree
exactly `h` such that

```text
a_(k,k-h)=2^k R_h(k)       for every k>=h.           (1)
```

Thus every fixed codiagonal of the Newton triangle is a power of two times a
polynomial.  The first six polynomials are determined explicitly.  If

```text
S_h(k)=4^h h! R_h(k),                                (2)
```

then

```text
S_0(k)=1,
S_1(k)=7k-7,
S_2(k)=49k^2-125k+54,
S_3(k)=343k^3-1596k^2+1913k-396,

S_4(k)=2401k^4-17542k^3+39875k^2-28286k+456,

S_5(k)=16807k^5-176645k^4+643475k^3
       -929755k^2+365238k+131760.                    (3)
```

In particular, the formerly computational formulas for codiagonal depths two
and three are now proved in all rank.

## 1. Structural and occurrence loss

Use the reduced-history notation of the preceding note.  A suffix skeleton
has length `l`, total suffix defect `d`, final state `s_l`, and prefix defect
`p=k-d`.  Put

```text
g=d-s_l.                                             (4)
```

The prefix decoration contains exactly `p` defect units.  The suffix subsets
contain exactly

```text
r_1+...+r_l=s_l
```

selected occurrences.  Hence the total number of occurrences which could
carry free labels is

```text
M=p+s_l=k-g.                                         (5)
```

Now take a reduced history on `j=k-h` free labels, all of which are used.  An
occurrence is nonfree if it lies in an early prefix slot or a buffer.  Order
all remaining occurrences first by transfer step and then by their natural
slot order.  For each repeated free label, mark every occurrence after its
first.  Then

```text
#nonfree occurrences + #marked repetitions
  =M-j=h-g.                                          (6)
```

Thus the total loss `h` splits canonically into `g` units of structural loss
and `h-g` units of occurrence loss.

Two immediate bounds are crucial.  Since

```text
g=sum_(t<l) delta_t+(delta_l-s_l),
```

one has

```text
l<=g+1<=h+1,
sum_(t<l) delta_t<=g<=h.                             (7)
```

Consequently, for fixed `h`, the whole suffix before its final step belongs
to a finite set.  Only the prefix size and the final state rise can grow with
`k`.

## 2. A finite-loss template lemma

### Lemma 2.1

Fix `h`.  The histories counted by `a_(k,k-h)` admit a partition into a
finite set of template types, independent of `k`, such that the number of
objects of each type is a finite sum of expressions

```text
sum_(e=0)^(k-h) binom(k-h,e) P(k,e),                 (8)
```

where `P` is a rational polynomial of total degree at most `h`.

### Proof

Fix `g`, the bounded prefinal suffix from (7), and the value
`delta_l-s_l`; these choices form a finite set depending only on `h`.
Canonically mark the `h-g` occurrence losses from (6).  A template records

- the category and relative order of every marked occurrence;
- the at most `g` free occurrences in the bounded prefinal suffix;
- which marked occurrences share a free label; and
- whether each exceptional free occurrence belongs to the long prefix or
  the final suffix step.

There are finitely many such records for fixed `h`.  After the template is
fixed, every unrecorded free label occurs exactly once, either in the long
prefix or in the final suffix step.  Let `e` be the number assigned to the
final step.  Choosing the ordinary labels gives the binomial factor in (8).

It remains to count the exceptional choices.  Each structural or occurrence
loss supplies at most one choice from a set whose size is affine in `k` and
`e`: an early prefix position, a prefix or transition buffer label, or an
exceptional free label.  Fixed-size choices from such sets are polynomials.
The total number of structural and marked units is exactly `h`, so their
product has total degree at most `h`.

Formally, choosing `r` exceptional free labels, of which `s` lie on the
final side, produces a multinomial factor.  After the ordinary binary split
it has the form

```text
binom(k-h,e) (e)_s (k-h-e)_(r-s) / constant,         (9)
```

where `(x)_r` is a falling factorial.  Thus exceptional-label exclusions and
bounded offsets are absorbed into `P(k,e)`.  Early and buffer multiplicities
give the same form, since their lower arguments are bounded by `h`.  This
proves (8) with `deg P<=h`. `square`

### Lemma 2.2 (binomial moments)

If `P(k,e)` has total degree at most `h`, then

```text
sum_(e=0)^j binom(j,e)P(k,e)=2^j Q(k)               (10)
```

for a polynomial `Q` of degree at most `h`, whenever `j=k-h`.

### Proof

Expand the `e`-dependence in falling factorials.  The identity

```text
sum_e binom(j,e)(e)_r=(j)_r 2^(j-r)                 (11)
```

turns a monomial of total degree at most `h` into `2^j` times a polynomial
of degree at most `h`.  Since `2^j=2^(k-h)`, the fixed factor `2^(-h)` can be
absorbed into `Q`. `square`

Lemmas 2.1--2.2 prove that the left side of (1) is `2^k` times a polynomial
of degree at most `h` for every `k>=h`.

## 3. Exact degree

There is a uniform positive subclass of degree `h`.  Take a one-step suffix
with `delta_1=s_1=d`, use no early prefix unit, repetition, or overlap, and
choose exactly `h` labels from its transition buffer.  The buffer has size
`k-1`.  The remaining `k-h` free labels split arbitrarily between the prefix
and final suffix.  Summing over `d` gives exactly

```text
binom(k-1,h) 2^(k-h)                                 (12)
```

reduced histories.

All template counts are nonnegative.  Therefore the polynomial multiplying
`2^k` has growth at least `2^(-h)binom(k-1,h)`, so its degree is at least
`h`.  Lemma 2.2 gives the reverse inequality.  This proves the degree claim
and completes the proof of (1). `square`

## 4. Determining the first six codiagonals

Theorem (1) says that `h+1` exact values determine `R_h`.  The q-Gandhi
recurrence supplies those values at `k=h,...,2h`; rational interpolation
gives (3).  This is a finite exact consequence of the all-rank degree bound,
not extrapolation from a long sequence.

For example,

```text
a_(k,k-2)=2^(k-5)(k-2)(49k-27),                     (13)

a_(k,k-3)
 =2^k(7k-11)(49k^2-151k+36)/384.                    (14)
```

The verifier also compares (3) with every additional stored Newton entry
through `k<=12`.  The exact command is

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/pretorsion_newton_codiagonals.py --max-h 5
```

Evidence files:

- `experiments/type-a-pretorsion-combinatorics/pretorsion_newton_codiagonals.py`;
- `data/type-a-pretorsion-combinatorics/pretorsion_newton_codiagonals_v1.json`;
- `results/type-a-pretorsion-combinatorics/pretorsion_newton_codiagonals_v1.md`.

The normalization in (2) makes the leading coefficient of each displayed
`S_h` equal to `7^h`.  The data support

```text
leading(R_h)=(7/4)^h/h!                              (15)
```

for arbitrary `h`, but the finite-loss proof above establishes only that the
degree is `h`; it does not yet isolate all top-degree templates.  Statement
(15) remains open beyond the displayed codiagonals.

A targeted local and web search found no fixed-codiagonal theorem or the
polynomials (3) for q-Gandhi coefficients.  This is a search report, not an
exhaustive novelty claim.

## Canonical implications

- Strengthen Claim 7 by adding the all-rank fixed-codiagonal theorem (1) and
  the explicit formulas (3).
- Equations (13)--(14), previously finite observations, are now proved for
  every `k` in their natural ranges.
- The next sharp numerical question is the leading-coefficient conjecture
  (15), followed by a more intrinsic terrain interpretation of the loss
  templates.
