# Second-order exponential law at the Newton edge

Date: 2026-08-12T02:57:47+09:00
Agent: codex
Type: proof and computation
Strand: RANK

## Summary

The universal `7/4` law determines the highest coefficient of every fixed
Newton codiagonal.  The reduced-history filtration also determines the next
coefficient uniformly in the codiagonal depth.

### Theorem

For `h>=1`, let `R_h` be defined by

```text
a_(k,k-h)=2^k R_h(k).
```

Then

```text
R_h(k)=(7/4)^h/h!
       (k^h-h(27h+71)k^(h-1)/98+O_h(k^(h-2))).     (1)
```

Equivalently, for `S_h(k)=4^h h!R_h(k)`,

```text
[k^h]S_h(k)=7^h,
[k^(h-1)]S_h(k)=-7^(h-1)h(27h+71)/14.             (2)
```

In coefficientwise formal-power-series notation, (1) is the second-order
exponential edge law

```text
sum_(h>=0) a_(k,k-h)/(2^k k^h) u^h

 =exp(7u/4)
  (1-(7u/4+27u^2/32)/k+O_coeff(k^(-2))).           (3)
```

The integer `27` is a connected-pair correction.  At mobile-degree deficit
one, the new objects are exactly three near-top skeleton families or one of
four total units of connected pair weight.

## 1. Simple top-degree configurations to one lower order

Fix `h`, put `j=k-h`, and separate histories by structural loss `g` and
occurrence loss `r=h-g`.  The preceding note proved that the degree-`h`
skeletons are

```text
((s,s))                         if g=0,
((g,g),(s,s))                   if g>0.             (4)
```

A top-degree decoration has `g` clean, distinct prefinal free labels and
`r` isolated occurrence losses.  After the structural set is chosen, the
other free labels split between the long prefix and the final suffix.

Away from exponentially negligible boundary splits, the exact number of
isolated occurrence locations is

```text
D_(h,0)=3j+2h-3,
D_(h,g)=3j+2(h-g)-4       for g>0.                  (5)
```

Indeed, the early-prefix and prefix-buffer pools together have size `k-2`
in the one-step case and `k-3` in the two-step case.  Adding the repeated
prefix labels, the final transition buffer, and the prefix/final overlap
labels gives (5).  Thus the simple contribution of structural loss `g` is

```text
2^(j-g) binom(j,g) binom(D_(h,g),h-g),              (6)
```

up to a term smaller than `2^j j^(h-1)`.

Write the sum of (6) as

```text
2^j(c_h j^h+t_h j^(h-1)+O_h(j^(h-2))).             (7)
```

The leading calculation gives

```text
c_h=(7/2)^h/h!.                                     (8)
```

For completeness, expand the two binomial coefficients in (6).  If `g>0`,
the coefficient of `j^(h-1)` relative to its own leading term is

```text
-g(g-1)/2+r(3r-7)/6.                               (9)
```

For `g=0`, it is `h(3h-5)/6`, larger than the value in (9) by `h/3`.
After normalization by (8), the structural-loss weights form the binomial
distribution

```text
G ~ Binomial(h,1/7),       r=h-G.                   (10)
```

Taking the expectation in (9), and adding the `g=0` correction, yields

```text
t_h/c_h=h(35h-91)/98+h(6/7)^h/3.                  (11)
```

## 2. All mobile-degree-one deficits

It remains to count histories of total loss `h` having only `h-1` mobile
choices and not already present in the subleading expansion of (6).

For a suffix of length `l`, put `u=s_(l-1)` when `l>=2` and `u=0` otherwise.
The skeleton deficit is `g-u`.  Solving `g-u=1` in

```text
g=sum_(t<l)delta_t+(delta_l-s_l)                   (12)
```

gives exactly the following near-top families:

```text
((s,s+1)),
((g-1,g-1),(s,s+1)),
((g-1,g),(s,s)),
((1,1),(g-1,g-1),(s,s));                           (13)
```

the last three apply for `g>=2`.  There are no others: with two or more
earlier positive steps, the prefinal sum already exceeds its final state by
at least the number of extra steps.

Let `W_g` be the leading weight of a clean near-top skeleton with structural
loss `g`, relative to `2^j j^(g-1)`.  The one-step family gives `W_1=1`.
For `g>=2`, put `u=g-1`.  The two two-step families each give
`1/(2^u u!)`; the three-step family has one distinguished label in its first
rise and gives `u/(2^u u!)`.  Hence

```text
W_1=1,
W_g=(g+1)/(2^(g-1)(g-1)!)       for g>=2.           (14)
```

The corresponding loss generating series is

```text
W(z)=z[(z/2+2)exp(z/2)-1].                          (15)
```

All remaining losses are isolated occurrence losses, of total density `3`.
The near-top contribution is therefore `W(z)exp(3z)`.

There is one other way to lose exactly one mobile choice: stay in a top
skeleton but join two loss atoms into a connected pair.  The complete list
and its weight is as follows.

| Connected pair | Weight |
|---|---:|
| two units in one early prefix slot | `1/2` |
| two units in one prefix-buffer slot | `1/2` |
| two repetitions of one prefix label | `1/2` |
| a final label occurring twice in the prefix | `1/2` |
| replace one clean prefinal label by a first-step buffer | `1` |
| identify one prefinal label with a prefix label | `1/2` |
| identify one prefinal label with a final label | `1/2` |

The first four have total occurrence--occurrence weight `2`; the last three
have total structural--occurrence weight `2`.  Thus a connected pair has
total weight `4`.  Every other loss remains an isolated structural or
occurrence atom, of combined density `1/2+3=7/2`.  The connected-pair
contribution is consequently

```text
4z^2 exp(7z/2).                                     (16)
```

Equations (13) and the table exhaust mobile deficit one.  A skeleton with
`g-u>=2` or two connected interactions has degree at most `h-2`.  Once the
near-top skeleton components (13), which may contain arbitrarily many
structural losses, have been removed, every decoration component of at least
three losses uses at most its loss minus two mobile choices and is also of
degree at most `h-2`.

Let `n_h` be the coefficient of `2^j j^(h-1)` contributed by all histories
in this section.  From (15)--(16),

```text
sum_(h>=0)n_h z^h
 =(2z+9z^2/2)exp(7z/2)-z exp(3z).                  (17)
```

Dividing its coefficients by (8) gives

```text
n_h/c_h=2h(9h+5)/49-h(6/7)^h/3.                   (18)
```

The nonpolynomial-looking terms in (11) and (18) cancel.  Therefore, if

```text
a_(k,k-h)=2^j(c_h j^h+d_h j^(h-1)+O_h(j^(h-2))),  (19)
```

then

```text
d_h/c_h=71h(h-1)/98.                               (20)
```

## 3. Conversion from active labels to defect

Since `j=k-h`, equations (19)--(20) give

```text
a_(k,k-h)/2^k
 =2^(-h)c_h
  (k^h+(71h(h-1)/98-h^2)k^(h-1)+O_h(k^(h-2)))

 =(7/4)^h/h!
  (k^h-h(27h+71)k^(h-1)/98+O_h(k^(h-2))).         (21)
```

This proves (1)--(2).  Summing the two established coefficients over `h`
gives (3): with `x=7u/4`,

```text
sum_h x^h/h!=exp(x),
sum_h h(27h+71)x^h/(98h!)
 =(x+27x^2/98)exp(x).                               (22)
```

Since `27x^2/98=27u^2/32`, equation (3) follows. `square`

## 4. Exact audit through depth eight

The deterministic verifier computes the exact reversed q-Gandhi recurrence
through defect sixteen, reproduces every previously stored Newton row through
defect twelve, and interpolates `R_h` for `0<=h<=8`.  It verifies both
coefficients in (2) throughout that closed scope.

Exact command:

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/pretorsion_newton_edge_expansion.py --max-h 8
```

Evidence:

- `experiments/type-a-pretorsion-combinatorics/pretorsion_newton_edge_expansion.py`;
- `data/type-a-pretorsion-combinatorics/pretorsion_newton_edge_expansion_v1.json`;
- `results/type-a-pretorsion-combinatorics/pretorsion_newton_edge_expansion_v1.md`.

The computation audits the theorem but is not used to extrapolate it.

## Canonical implications

- Strengthen Claim 7 with the universal subleading coefficient (2) and the
  coefficientwise second-order exponential edge law (3).
- The constants `7` and `27` are now structural: `7` comes from isolated
  loss atoms, while `27` is the net connected-pair/near-skeleton correction.
- The next asymptotic layer would require mobile-deficit-two connected
  clusters.  Bulk shape still requires control uniform in growing `h`, not
  merely further fixed-order expansion.
