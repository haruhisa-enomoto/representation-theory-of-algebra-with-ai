# Reduced defect histories and the first Newton edge

Date: 2026-08-12T02:23:08+09:00
Agent: codex
Type: proof and computation
Strand: RANK

## Summary

The stable Newton coefficients from Claim 7 have an explicit positive object
model.  A q-Gandhi defect history has a zero-state prefix and a bounded
positive-state suffix.  At stable rank `n=k-1+L`, all rank dependence occurs
through one common `L`-element free label set.  Delete the unused free labels
and standardize those which remain.  The resulting finite objects are called
reduced `k`-defect histories.

If `R_(k,j)` is the set of reduced histories on `[j]` in which every label is
used, then

```text
a_(k,j)=|R_(k,j)|,                                   (1)
```

and inflation is the object-level decomposition

```text
c_(k-1+L,k)=sum_(j=0)^k |R_(k,j)| binom(L,j).        (2)
```

Thus Newton positivity is not only an algebraic closure property.  It comes
from choosing which stable-rank labels are actually active.

The two rightmost coefficients admit particularly simple formulas:

```text
a_(k,k)=2^k,
a_(k,k-1)=7(k-1)2^(k-2)       for k>=2.              (3)
```

The first identity has a direct Boolean model; the second follows from a
complete one-loss classification.

## 1. Defect skeletons

Use the reversed q-Gandhi state recurrence from the previous note.  Fix total
defect `k`.  A positive-state suffix skeleton is either empty or a sequence

```text
sigma=((s_1,delta_1),...,(s_l,delta_l))              (4)
```

such that

```text
0<s_1<=...<=s_l,
delta_t>=s_t,
d=sum_t delta_t<=k.                                  (5)
```

Put

```text
p=k-d,
b_0=d-l,
r_t=s_t-s_(t-1),       s_0=0,
b_t=k-1-l+t-delta_t+r_t.                             (6)
```

The integers `b_0,b_1,...,b_l` are nonnegative.  This is immediate for
`b_0`.  For `b_t`, all other suffix increments are at least one, so

```text
delta_t<=d-l+1<=k-l+1,
b_t>=t-2+r_t>=0;
```

when `t=1`, use `r_1=s_1>=1`.

Here `p` is the prefix defect, `b_0` is the number of bounded prefix-buffer
slots, `r_t` is the state rise at suffix step `t`, and `b_t` is the number of
bounded buffer labels in its binomial choice.

## 2. Reduced histories

Let `F` be a finite linearly ordered free label set.  A reduced history of
defect `k` on `F` consists of a skeleton (4) and the following decorations.

### Prefix decoration

If `p=0`, there is one empty prefix decoration.  If `p>0`, choose

```text
(e_1,...,e_(p-1)),       0<=e_i<=i,                 (7)
```

with `e_1+...+e_(p-1)<=p`, and then a weak composition of

```text
p-(e_1+...+e_(p-1))                              (8)
```

over the labelled slots in `F disjoint_union B_0`, where `B_0` is a fixed
buffer set of size `b_0`.

### Suffix decoration

For each `1<=t<=l`, let `B_t` be a fixed buffer set of size `b_t`, and choose

```text
S_t subseteq F disjoint_union B_t,
|S_t|=r_t.                                            (9)
```

The support of the reduced history is the union of the free labels which
receive positive weight in (8) and the sets `S_t intersect F`.  Define
`R_k(F)` to contain the histories whose support is all of `F`; put
`R_(k,j)=R_k([j])`.

This is a finite positive class depending only on `k` and `j`.

## 3. Inflation theorem

### Theorem 3.1

For every `k>=1`, `L>=0`, and `n=k-1+L`, the decorated q-Gandhi histories of
rank `n` and q-defect `k` decompose as

```text
disjoint_union_(j=0)^k (binom([L],j) x R_(k,j)).     (10)
```

Consequently (1)--(2) hold.

### Proof

Fix a suffix skeleton.  The zero-state prefix has length `n-l`.  Since
`p=k-d`,

```text
n-l=p-1+(L+d-l)=p-1+(L+b_0).                        (11)
```

The first `p-1` zero-state increments give (7).  Every later increment is at
an index at least `p`, so its upper bound is irrelevant to the remaining
total defect, which is at most `p`.  These last `L+b_0` increments are
therefore exactly the weak composition (8), after identifying their slots
with `[L] disjoint_union B_0`.

At suffix step `t`, the transition multiplicity is

```text
binom(n-l+t-delta_t+r_t,r_t)
 =binom(L+b_t,r_t),                                  (12)
```

which is exactly the subset choice (9) with `F=[L]`.

Take the union `U subseteq [L]` of the free labels actually used in all these
decorations.  Delete the other labels and replace `U`, in increasing order,
by `[|U|]`.  This gives an element of `R_(k,|U|)`.  Conversely, choose
`U subseteq [L]`, inflate the standardized labels of a reduced history along
the increasing bijection `[|U|]->U`, and leave every other free label unused.
The two operations are inverse.  Grouping by `j=|U|` proves (10), hence
(1)--(2). `square`

By Claim 1, these decorated histories are the exact alive-row transfer
objects underlying type-A pretorsion theories.  The theorem does not yet
identify an intrinsic deletion operation directly on a pair `(T,F)` or on
its terrain graph; that is the remaining representational refinement.

## 4. The Boolean top coefficient

Take `|F|=k`.  A history has only `k` units of total defect, so using every
free label forces every unit to occupy a distinct free label.  No early or
buffer slot can be used, no free label can repeat, and different suffix
choices cannot overlap.

The skeleton is then either empty, or it has one step with

```text
delta_1=s_1=d,
1<=d<=k.                                              (13)
```

For the empty skeleton, all `k` labels occur once in the prefix.  Associate
the empty subset of `[k]`.  For (13), the suffix subset has size `d`, the
prefix uses its complement, and the history is determined by the suffix
subset.  Hence all subsets of `[k]` occur exactly once, proving the first
formula in (3) by a direct bijection.

## 5. The first Newton subdiagonal

Put `m=k-1=|F|`.  For a skeleton define its structural loss

```text
g=d-s_l,                                              (14)
```

with `g=0` for the empty skeleton.  The maximum possible number of used free
labels is

```text
p+s_l=k-g.                                           (15)
```

Thus a history using all `m=k-1` labels has `g=0` with exactly one lost
occurrence, or `g=1` with no further loss.  In particular, only suffixes of
length at most two can occur.  The complete count is as follows.

| Source of the single loss | Number of histories |
|---|---:|
| Empty suffix: one early unit or one repeated prefix label | `2m` |
| One-step `g=0`: early, repeated, or prefix-buffer loss | `sum_(d=1)^m binom(m,d)(2m-d-1)` |
| One-step `g=0`: one transition-buffer choice | `m 2^m` |
| One-step `g=0`: one prefix/suffix overlap | `m 2^(m-1)` |
| Structural `g=1`: one-step or two-step suffix | `(2^m-1)+m2^(m-1)` |

For the second row, fix the one-step size `d`.  The prefix has
`p=m+1-d`.  After choosing the `d` suffix labels, the loss has respectively
`p-1`, `p-1`, or `d-1` choices, giving
`2(p-1)+(d-1)=2m-d-1`.  The next two rows choose the unique transition
buffer or overlap label.  For `g=1`, the only skeletons are

```text
(s_1,delta_1)=(d-1,d),

or

((s_1,delta_1),(s_2,delta_2))=((1,1),(d-1,d-1)),    (16)
```

for `2<=d<=m+1`; they contribute `binom(m,d-1)` and
`(d-1)binom(m,d-1)`, respectively.

Using

```text
sum_(d=1)^m binom(m,d)(2m-d-1)
 =(2m-1)(2^m-1)-m2^(m-1),                          (17)
```

the five rows sum to

```text
7m2^(m-1)=7(k-1)2^(k-2),                            (18)
```

which proves the second formula in (3). `square`

## 6. Computational audit and next codiagonals

The verifier enumerates all suffix skeletons and counts their surjective
reduced decorations.  It reproduces every Newton row through `k<=12` and
checks both formulas (3).  The exact command is

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/pretorsion_reduced_defect_histories.py --max-k 12
```

Evidence files:

- `experiments/type-a-pretorsion-combinatorics/pretorsion_reduced_defect_histories.py`;
- `data/type-a-pretorsion-combinatorics/pretorsion_reduced_defect_histories_v1.json`;
- `results/type-a-pretorsion-combinatorics/pretorsion_reduced_defect_histories_v1.md`.

The next two codiagonals satisfy, throughout the stored scope `k<=12`,

```text
32 a_(k,k-2)=2^k(k-2)(49k-27),                      (19)

384 a_(k,k-3)
 =2^k(7k-11)(49k^2-151k+36).                        (20)
```

Equations (19)--(20) are `verified-computationally` only in that scope.
They suggest the all-rank statement

```text
a_(k,k-h)=2^k R_h(k),                               (21)
```

where, for fixed `h`, `R_h` is a degree-`h` polynomial with leading
coefficient `(7/4)^h/h!`.  This is open.  The reduced-history model makes
(21) plausible: fixed `h` permits only bounded structural loss and bounded
collisions away from the Boolean top histories, but a complete finite-type
argument has not yet been written.

A targeted local and web search found no occurrence of the reduced-history
triangle, formula (18), or conjecture (21).  This is not an exhaustive
novelty claim.

## Canonical implications

- Strengthen Claim 7 by identifying `a_(k,j)` with the positive finite class
  `R_(k,j)` and by adding the first Newton subdiagonal formula (18).
- Newton positivity now has an object-level insertion/deletion explanation
  inside the exact q-Gandhi transfer.  The remaining challenge is to see the
  same active-label set directly in pretorsion or terrain objects.
- Add the fixed-codiagonal polynomiality conjecture (21) as the next focused
  RANK discriminator; (19)--(20) are finite evidence, not theorems.
