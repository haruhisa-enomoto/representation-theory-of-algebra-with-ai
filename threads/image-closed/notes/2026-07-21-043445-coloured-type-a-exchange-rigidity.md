# Coloured rank rigidity and maximal words in type-A half cancellation

Date: 2026-07-21T04:34:45+09:00
Agent: codex
Type: proof, classification, and certified computation
Strand: EXT-MUT

## 1. Setup and result

Let `Q` be an arbitrary orientation of `A_n`, let `Z` be image-closed, let
`X in sp(Z) union si(Z)`, and put `D=Z-X`.  Write `G=G_X(Z)` for the genuinely
new uncoloured extremes of Claim 64 and `m=|G|`.

If `X` is doubly extreme, Claim 64 gives disjoint q- and s-coloured recruit
sets and orders their supports

```text
J_i=[l_i,r_i],       L_i=r_i-l_i+1,       i=1,...,m
```

with both endpoints strictly increasing.  Write `c_i in {q,s}` for their
colours and

```text
E=#{i:c_i=c_(i+1)}.                                  (1.1)
```

For a one-sided deletion, every genuine recruit has the active-side colour;
put `E=max(m-1,0)`.  Thus `E` measures adjacent equal-colour transitions in
all cases.

**Theorem A (coloured rank bound).**  Over every field and for every
orientation,

```text
n >= 2m+E                         for n>=5,
n >= 2m+E+1                       for n>=6.             (1.2)
```

The first inequality can be an equality in `A_5`: for the orientation `RRLL`,
take

```text
Z=add{[1,2],[2,2],[2,4],[4,4],[4,5]},       X=[2,4].
```

The genuine q-recruits are `[2,2]` and `[4,4]`; the dual orientation is
`LLRR`.
The extra unit in the second inequality is therefore sharp in its range.

**Theorem B (maximum colour words).**  Suppose

```text
m=floor((n-1)/2).
```

For odd `n>=7`, the word `c_1...c_m` is strictly alternating, and both
alternating words occur.  For even `n>=8`, the complete list is

```text
the two alternating words,
the four words with their unique repetition at position 1 or m-1.   (1.3)
```

Equivalently, an even-rank maximum either alternates or has exactly one
terminal doubled letter.  All six words in (1.3) occur over every field.

## 2. Exact span-defect coordinates

This section assumes that `X` is doubly extreme and `m>=2`.  Put

```text
x_i=l_(i+1)-l_i                                      (1<=i<m),
g_i=x_i+x_(i+1)-L_i-1                                (1<=i<m-1),
b=x_1-1,
h=x_(m-1)+L_m-L_(m-1)-1=r_m-r_(m-1)-1.
```

Claim 64 gives `b,g_i,h>=0`: the `g_i` are precisely the slack in
`l_(i+2)>=r_i+2`.  Put

```text
delta=1_(L_1<=2)+1_(L_m<=2),
phi(t)=t+2*1_(t<=2)-3,
p_1=phi(L_1),       p_m=phi(L_m),       p_i=L_i-3 internally.
```

All `p_i` are nonnegative.  With

```text
H=r_m-l_1+1=sum_i x_i+L_m,
```

direct cancellation gives the exact master identity

```text
b+h+sum_i g_i+sum_i p_i = 2(H+delta-2m).             (2.1)
```

Indeed the first three terms on the left are

```text
2 sum_i x_i + L_m - sum_(i<m)L_i - m,
```

whereas `sum p_i=sum L_i+2delta-3m`.  If
`u=n-H-delta>=0`, (2.1) is equivalently

```text
b+h+sum g_i+sum p_i+2u=2(n-2m).                      (2.2)
```

Thus equality and near-equality profiles have an exact finite defect budget,
not merely the two parity lower bounds used in Claim 64.

## 3. The colour charge

Set

```text
y_0=b,       y_i=g_i (1<=i<=m-2),       y_(m-1)=h.
```

If `c_i=c_(i+1)`, Claim 64's separation of same-colour supports gives

```text
x_i>=L_i+1.                                          (3.1)
```

This forces both adjacent `y` variables to be at least one.  On the left,
for `i>1`, write

```text
A=x_(i-1)+L_i-L_(i-1)-1>=0,       B=x_i-L_i-1>=0;
```

then `g_(i-1)=A+B+1`.  At `i=1`,
`b=(x_1-L_1-1)+L_1>=1`.  On the right,
`g_i=(x_i-L_i-1)+x_(i+1)>=1`, or at the last position
`h=(x_(m-1)-L_(m-1)-1)+L_m>=1`.

Partition the repetition positions into maximal consecutive blocks.  An
isolated position receives its two adjacent `y` variables.  If a block has
`r>=2` positions, every shared variable in the block satisfies

```text
g_j>=L_(j+1)+1>=4;
```

the `r-1` shared variables therefore contribute at least
`4(r-1)>=2r`.  The charges of distinct blocks are disjoint.  Hence

```text
sum y_j+sum p_i >= 2E.
```

Together with (2.1), this proves the coloured span inequality

```text
H+delta>=2m+E.                                       (3.2)
```

If equality holds, every repetition block is isolated.  Indeed, a nontrivial
block also forces both outer adjacent `y` variables to be positive, in
addition to its shared variables, so its total contribution is strictly
greater than `2r`.  These enlarged block charges remain disjoint.  Thus all
unused defects vanish, and the two adjacent `y` variables at each repetition
equal one.
In particular all internal lengths are three and endpoint lengths are one or
three.  For an internal repetition the local start increments are
`(1,4,1)`; at the left boundary they are `(2,1)` with `L_1=1`, and the right
boundary is reflected.  Repetition positions in an equality template have
one parity, because between their disjoint neighbourhoods the zero-`g`
recurrence is `x_(j+1)=4-x_j` and the next repetition again requires its
preceding increment to be one.

For `m>=3`, equality in (3.2) is impossible when `E>0`.  At an internal or
right-boundary repetition `i>1`, equality gives

```text
L_(i-1)=L_i=3,                 x_(i-1)=1.             (3.3)
```

The right-boundary calculation also gives (3.3) when `m=3`: equality first
forces `L_m=1`, and the remaining `g+p=1` equation rules out a short
`L_1`.  If the repeated colour is q, the internal q-recruit `J_i` is not an
ambient injective and hence its length-three word is `LR`; its right internal
edge is `R`.  The preceding s-recruit's right submodule cut forces that same
edge to be `L`.  The repeated-s case is dual.  At a repetition in position
one, equality gives `L_1=1,L_2=3,(x_1,x_2)=(2,1)`; the left internal edge of
`J_2` conflicts instead with the left cut of `J_3`.  Therefore

```text
E>0, m>=3  ==>  H+delta>=2m+E+1.                     (3.4)
```

## 4. From the span to all half cancellations

For a doubly extreme deletion with `E=0`, Claim 64 excludes
`n=2m` outside its equioriented `A_4` anomaly.  Equations (3.2)--(3.4) thus
give `n>=2m+E+1` in rank at least six, apart from cases `m<=2` where the rank
hypothesis itself gives the inequality.  For a one-sided deletion, Claim 64
gives `m<=2` and every recruit has one colour, so the right side is at most
six.  This proves Theorem A.  The weaker rank-five statement follows in the
same way, with right side at most five in the one-sided case.

In these ranks `m>=3`, so Claim 64's one-sided bound forces `X` to be doubly
extreme and the ordered colour word is available.  At a maximum in odd rank
`n=2m+1>=7`, (1.2) forces `E=0`; hence the word alternates.  At a maximum in
even rank `n=2m+2`, it gives `E<=1`.

## 5. An internal repetition costs another unit

It remains to locate the possible single repetition at an even-rank maximum.
Assume `m>=3`, `E=1`, and that the repeat position `i` is internal:
`2<=i<=m-2`.  By duality, the four colours around it are

```text
q,s,s,q.                                                (5.1)
```

Since `n=2m+2`, equality holds in (3.4), `u=0`, and the defect sum in (2.1)
is four.  Put

```text
t=x_i-L_i-1>=0,                alpha=r_i-r_(i-1)-1>=0.
```

There are two disjoint interface charges

```text
C_L=g_(i-1)+p_(i-1)+p_i>=2,
C_R=g_i+p_(i+1)+p_(i+2)>=2.                           (5.2)
```

For example, if `C_L=1`, then `g_(i-1)=1` and both length defects vanish.
Writing `g_(i-1)=alpha+t+1` forces `alpha=t=0`; strict endpoint order then
gives two length-three intervals starting one vertex apart.  The first is
q-coloured and its right quotient cut forces the shared edge to be `R`,
while the following internal s-recruit has word `RL` and forces the same
edge to be `L`, a contradiction.  (This argument also covers `i=2`, when
the first recruit need not be internal in `X`.)
The proof of the right inequality is reflected.

The total budget forces equality in (5.2) and makes every other `y` and `p`
zero.  Now

```text
alpha+t+p_(i-1)+p_i=1,
t+(x_(i+1)-1)+p_(i+1)+p_(i+2)=1.                     (5.3)
```

If `t=1`, the first equation recreates the forbidden length-three/start-one
interface, so `t=0`.  In the first equation, `p_i=1` violates strict left
endpoint order.  If `p_(i-1)=1`, the only numerical possibility is lengths
`(4,3)` with start increment two; the second internal edge of the
length-three s-recruit is `L`, whereas the preceding q-recruit's right cut
forces it to be `R`.  Thus only `alpha=1` remains, giving lengths `(3,3)` and
`x_(i-1)=2`.  Dually, the second equation leaves only lengths `(3,3)` and
`x_(i+1)=2`: its `p_(i+1)=1` case violates right order, while its
`p_(i+2)=1` case has lengths `(3,4)`, start increment one, and conflicting
s-internal/q-left-cut orientations.

Consequently the four-window core has lengths `(3,3,3,3)` and increments
`(2,4,2)`.  But every defect outside the core is zero.  In particular
`b=0`, so `x_1=1`; `p_1=0`, so `L_1` is one or three; and the zero-`g`
recurrence gives

```text
x_2=L_1,                 x_(j+1)=4-x_j
```

up to the core.  All these increments are one or three, never the required
`x_(i-1)=2` (for `i=2`, it contradicts `x_1=1` directly).  Therefore an
internal repetition is impossible, proving the necessity in Theorem B.

## 6. Realizing every word in the list

Claim 62's dense family realizes one alternating word in every odd rank, and
duality realizes the other.  Its endpoint extension realizes both in even
rank.

For a terminal repetition, put `n=2m+2` and orient edge `e_j` by

```text
e_j=R for j=1,2 mod 4,              e_j=L for j=0,3 mod 4.  (6.1)
```

Let `X=[2,n]`, put

```text
J_1=[2,2],                     J_i=[2i,2i+2] (2<=i<=m),
D_L={ [2,2], [1,2] },
D_R={J_i,[2i,2i+1],[2i+1,2i+2]:2<=i<=m}
    union { [2i,2i]:3<=i<=m },
D=add(D_L union D_R),          Z=add(D union {X}).           (6.2)
```

On the induced path `[4,n]`, `D_R` is exactly Claim 62's dense family with
parameter `m-1`.  It is image-closed.  The left gadget is image-closed and
its support is separated from the right family by vertex three.  In Claim
49's criterion, a root supported on one side uses closure of that gadget,
whereas every root crossing the gap contains vertex three as a sink and no
object of `D` contains that vertex, so its s-requirement is uncovered.  Thus
`D` is image-closed.

To check `Z`, use Claim 49 and let `Y=[a,b]` be outside.  If `a>=4`, every
requirement covered by `X` is also covered by the dense full interval
`X_R=[4,n]`; closure of `D_R+X_R` applies.  The sole residual candidate
`Y=X_R` still misses an s-requirement: `X_R->X` would require `e_3=R`, while
`e_3=L`, and `D_R` misses that requirement because `X_R` is split injective
in the dense family.  If `a=3`, the q-source at `3` (`b=3`), `4` (`b=4`), or
`5` (`b>=5`) is missed: `X` fails across `e_2=R`, and all right-family
modules containing the displayed source fail across `e_3=L` or `e_4=L`.
If `a=2`, the q-source `2` and s-sink `3` can only be covered using `X`; for
the proper interval `[2,b]`, the two Hom directions require respectively
`e_b=R` and `e_b=L`.  Finally, if `a=1` and `b>2`, the q-source at `1` is
missed because `[1,2]->Y` would require `e_2=L`; the remaining outside simple
`[1,1]` misses its s-side.  Hence `Z` is image-closed.

The q-source at `2` and s-sink at `3` are missed by `D`, so `X` is doubly
extreme in `Z`.  The left gadget has

```text
sp(D_L)={ [2,2],[1,2] },             si(D_L)={ [1,2] },
```

and `X->[2,2]` is epic, making `J_1` a genuine q-recruit.  The other left
object `[1,2]` remains both split projective and split injective in `Z`: its
source at vertex one is not q-covered by `J_1` or `X`, and
`Hom([1,2],X)=0`.

On the right, maps `X->Y` agree with maps `X_R->Y`, while `Y->X` implies
`Y->X_R`.  Claim 62 therefore leaves precisely its dense q-recruits, and at
most its dense s-recruits.  For every odd `i>=3`, the required mono
`J_i->X` exists because `e_(2i-1)=R` and, when `i<m`,
`e_(2i+2)=L`; hence all the dense s-recruits persist.  Thus the genuine
recruits are exactly `J_1,...,J_m`, with word

```text
q,q,s,q,s,... .                                           (6.3)
```

Duality, reflection, and their composite give the other three terminal
words.  This proves sufficiency in Theorem B.

## 7. Independent checks

The exact exhaustive census of all 112,549,745 half cancellations through
`A_6` finds the rank-five same-colour boundary and no failure of (1.2).
Solver-optimal witnesses through `A_10` have exactly the predicted maximum
words.  A direct source/sink-cover checker verifies (6.1)--(6.3) for
`3<=m<=15`; this is a regression check, not a proof dependency.

Reproduction:

```text
bash tools/uv-run python experiments/image-closed/type_a_half_cancellation_terminal_words.py --max-m 15 --compact --output /tmp/type_a_half_cancellation_terminal_words_m3_m15_compact.json
```

The resulting certified rows are preserved in
`data/image-closed/type_a_half_cancellation_terminal_words_m3_m15.json`.
The earlier exhaustive/MILP records are the canonical data already cited by
claims 62 and 64.

## Canonical implications

- Add the coloured rank bound and the complete maximum colour-word
  classification as the next image-closed claim.
- Refine O10: maximum q/s words are solved; support-length and full attainable
  near-equality profile vectors remain open.
- Add the coloured theorem to the cross-thread type-A foundation entry.
