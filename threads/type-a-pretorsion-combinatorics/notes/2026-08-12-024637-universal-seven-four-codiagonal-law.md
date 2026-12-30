# Universal seven-four law for Newton codiagonals

Date: 2026-08-12T02:46:37+09:00
Agent: codex
Type: proof
Strand: RANK

## Summary

Let `a_(k,j)` be the stable Newton triangle from Claim 7, and write

```text
a_(k,k-h)=2^k R_h(k).
```

The preceding finite-loss theorem proves that `R_h` is a degree-`h`
polynomial.  This note determines its leading coefficient in every
codiagonal:

### Theorem

For every `h>=0`,

```text
leading(R_h)=(7/4)^h/h!.                            (1)
```

Equivalently,

```text
a_(k,k-h)
 =2^k ((7/4)^h k^h/h!+O_h(k^(h-1))).               (2)
```

The number `7/4` is not inferred from the displayed codiagonal
polynomials.  It splits intrinsically into

```text
7/4 = 1/4 + 3/2:                                   (3)
```

`1/4` is the density of one clean structural loss, while `3/2` is the
combined density of the five possible isolated occurrence losses.  The
top-degree objects are sets of these independent loss atoms.

## 1. The degree filtration

Fix `h`, put `j=k-h`, and use the reduced-history notation of the preceding
two notes.  For a nonempty suffix skeleton

```text
sigma=((s_1,delta_1),...,(s_l,delta_l)),
```

write

```text
g=d-s_l
 =sum_(t<l) delta_t+(delta_l-s_l),                  (4)
r=h-g.                                              (5)
```

Thus `g` is structural loss and `r` is occurrence loss.  The latter is the
number of nonfree occurrences plus the number of free-label repetitions.
Put

```text
u=s_(l-1) if l>=2, and u=0 if l<=1.                 (6)
```

There are `u` prefinal suffix occurrences.  Once their labels are chosen,
the remaining ordinary free labels make a binary prefix/final split.  Thus
the long part contributes at most `2^j` times `j^u`.  Each of the `r`
occurrence losses has at most `O_h(k)` possible exceptional labels or
buffer positions.  The contribution of a fixed bounded skeleton type is
therefore

```text
O_h(2^j k^(u+r)).                                   (7)
```

The prefinal defect bounds `u` sharply:

```text
u=s_(l-1)<=sum_(t<l)delta_t<=g.                     (8)
```

If equality `u=g` holds and `g>0`, then there can be only one prefinal
step: every earlier positive step would make the first inequality strict.
Equality also forces no excess in the final step.  Hence the unique
top-degree skeleton family of structural loss `g>0` is

```text
((g,g),(s,s)),     s>=g.                            (9)
```

For `g=0`, it is the one-step family

```text
((s,s)),           s>=1.                            (10)
```

The empty suffix has no binary split and is exponentially smaller.  Every
other skeleton has `u<g`, so (7) is `O_h(2^j k^(h-1))`.

For a skeleton in (9), all `g` prefinal occurrences must be distinct free
labels and must be disjoint from every other occurrence in order to retain
degree `g`.  Replacing one by a buffer choice, or identifying it with
another occurrence, makes two loss units share one mobile choice and lowers
the degree by one.  The same observation applies to any two occurrence
losses sharing a label or a slot.  Consequently the degree-`h` part consists
exactly of a clean structural block together with `r` mutually isolated
occurrence losses.

## 2. The five occurrence-loss locations

Fix a clean structural set `A subseteq [j]` of size `g`; take `A=empty` for
the one-step family.  Partition the other free labels into

```text
P disjoint_union F=[j]-A,
```

where `P` occurs once in the long prefix and `F` occurs once in the final
suffix step.  Put `x=|P|` and `y=|F|`.  An isolated occurrence loss, away
from `A`, is uniquely one of the following five kinds.

| Kind | Mobile locations to leading order |
|---|---:|
| one unit in an early prefix slot | `x+O_h(1)` |
| one repeated prefix label | `x` |
| one unit in a prefix-buffer slot | `y+O_h(1)` |
| one final transition-buffer choice | `j+O_h(1)` |
| one prefix/final overlap label | `y` |

The total is therefore

```text
2x+2y+j+O_h(1)=3j+O_h(1).                           (11)
```

This leading count can also be seen directly from the exact buffer formulas.
Let `t` be the number of final transition-buffer losses.  In the one-step
case, the number of early-prefix and prefix-buffer slots together is

```text
(p-1)+b_0=k-2,                                      (12)
```

and in the two-step case (9) it is `k-3`; the dependence on `t` cancels.
The final transition buffer has respectively `k-1` and `k-1-g` slots.
Adding the `x` repeated-prefix and `y` overlap locations gives

```text
D_(h,0)=3j+2h-3,
D_(h,g)=3j+2(h-g)-4       for g>0.                  (13)
```

Away from the finitely many boundary splits with empty prefix or empty
positive suffix, `r` isolated losses are therefore chosen in
`binom(D_(h,g),r)` ways.  Boundary splits, multiple use of one slot, higher
free-label multiplicity, a collision involving `A`, and every other
interaction contribute only `O_h(2^j k^(h-1))`: in each case at least two
loss units share one mobile choice.

There are

```text
binom(j,g) 2^(j-g)                                  (14)
```

choices of the clean structural set and the binary split.  Combining
(13)--(14), the histories of structural loss `g` have top term

```text
2^j j^h 3^(h-g)/(2^g g!(h-g)!)
  +O_h(2^j k^(h-1)).                                (15)
```

This also makes the two atomic densities transparent: a clean structural
loss contributes `1/2` relative to the `2^j` Boolean histories, while an
isolated occurrence loss contributes `3`.  Since `j=k-h`, passing from
`2^j` to the normalization `2^k` supplies another factor `1/2` for every
loss.  Their normalized densities are therefore `1/4` and `3/2`.

## 3. Summing the structural loss

Sum (15) over `g=0,...,h`.  Since `j^h=k^h+O_h(k^(h-1))` and
`2^j=2^(k-h)`, the coefficient of `2^k k^h` is

```text
2^(-h) sum_(g=0)^h
  3^(h-g) 2^(-g)/(g!(h-g)!)

 =2^(-h) (3+1/2)^h/h!
 =(7/4)^h/h!.                                       (16)
```

The fixed-codiagonal theorem already says that `a_(k,k-h)/2^k` is a
degree-`h` polynomial.  Hence its asymptotic coefficient in (16) is exactly
its polynomial leading coefficient, proving (1). `square`

## 4. Consequences and audit

With the integral normalization

```text
S_h(k)=4^h h!R_h(k),
```

the leading coefficient is now proved to be `7^h` for every `h`, rather
than only checked in the six displayed rows.

There is also an eventual strict log-concavity statement for the right edge
of the Newton triangle.  For each fixed `h>=1`,

```text
a_(k,k-h)^2
-------------------------------  -> (h+1)/h > 1.   (17)
a_(k,k-h+1) a_(k,k-h-1)
```

Thus every fixed-width right-hand window is strictly log-concave once `k`
is sufficiently large.  This concerns the stable Newton triangle; it does
not by itself prove log-concavity of the original q-Gandhi or pretorsion rank
polynomials.

The exact codiagonal verifier already checks `leading(S_h)=7^h` through
`h<=5`:

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/pretorsion_newton_codiagonals.py --max-h 5
```

That finite check is an audit of the formulas, not an input to the proof.

## Canonical implications

- Strengthen Claim 7 by adding the universal leading coefficient (1) and
  the resulting fixed-width eventual strict log-concavity of its Newton
  right edge.
- The former pattern `leading(S_h)=7^h` is now an all-rank theorem.  Its
  source is the two-density decomposition `7/4=1/4+3/2`.
- The remaining RANK frontier is bulk shape: fixed-loss asymptotics do not
  control Newton coefficients with `h` growing with `k`, nor the original
  rank-polynomial coefficients.
