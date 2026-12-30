Date: 2026-07-12 08:50 JST
Agent: codex
Type: proof

# Two-ended hereditary-line profile and the full-`A3` rank obstruction

## Outcome

The jointly refined quotient profile of a hereditary type-`A` line with both
end arrows marked has an exact permutation formula.  The left boundary state
is determined by the first three entries of the ORT permutation, and the right
boundary state by the first three entries of its reverse-complement.  In
particular, the tensor depends only on the two oriented end shapes and the
length of the line; every orientation strictly inside those two shapes is
irrelevant.  This solves the requested `A4/A5` line problem and proves the
general pattern.

However, this 6-by-6 tensor is not sufficient for adjacent-crossing gluing.
Already on all-right `A4`, two rank-eight quotient-closed sets have identical
states on both end arrows but disagree on membership of the long module in the
left `A3` end segment.  The ordinary `q`-degree does not separate them.

Enlarging each end to the **complete 24-state quotient-closed `A3` boundary**
retains that missing bit, but it still does not admit an invertible local
reversal transform.  For the `A4` word `RRL` and its opposite read back from
the other end, `LRR`, the exact full-`A3` boundary matrices have generic ranks

```text
18 and 8,
```

and the same ranks at `q=1`.  Compact row partitions and pivot minors `q^6`
and `q^2` certify the calculation below.  These two words occur literally
among the four central `A4` strings of the adjacent-crossing tree.

Thus a linewise gauge/Yang--Baxter transform does not close, even after the
minimal honest `A3` enlargement.  Any proof for adjacent gentle crossings
must retain several lines jointly and prove a noninvertible square-level
cancellation.  This is a precise route obstruction, not an OP counterexample.

## 1. Two marked end arrows

Let `L(o)` be the hereditary line on vertices `1,...,m`, with orientation word

```text
o=o_1...o_{m-1},
o_i=R if i->i+1, and o_i=L if i<-i+1.
```

Assume `m>=3`.  On an oriented arrow `t->h`, normalize a quotient-closed
`A2` state as

```text
(1_(S_t in C), 1_(S_h in C), 1_(M(t->h) in C)).                 (1.1)
```

The six possible states are

```text
000, 010, 100, 101, 110, 111,                                  (1.2)
```

because selecting the arrow module forces its simple top `S_t`.  For states
`E,F` in (1.2), define the two-ended profile

```text
F^o_(E,F)(q)
 = sum q^|C| over C in L_Q(L(o))
   with left end state E and right end state F.                  (1.3)
```

All closure is under `Fac(add C)`; for hereditary lines this is exactly the
ORT quotient-closed system, so direct sums are included.

Put `N=m+1` and `M=binom(N,2)`.  If `pi in S_N`, write

```text
coinv(pi)=#{i<j : pi_i<pi_j}=M-inv(pi),
rc(pi)_i=N+1-pi_(N+1-i).                                       (1.4)
```

The oriented shape at the left end is

```text
lambda=o_1 o_2.                                                 (1.5)
```

Reading away from the right end reverses the last two edges and reverses
their displayed directions, so the right shape is

```text
rho=bar(o_(m-1)) bar(o_(m-2)),    bar(R)=L, bar(L)=R.            (1.6)
```

## 2. The four end-state functions

Let `sigma` be one of `RR,RL,LR,LL`.  For a permutation
`pi=(a,b,c,...)`, define three bits

```text
d_sigma(pi)=(d_u,d_v,d_x),                                     (2.1)
```

where a bit is one when the ORT grid slot of the end simple `S_u`, inner
simple `S_v`, or end-arrow module `M(x)` is **fired**.  Thus the corresponding
module is absent from the quotient-closed set.  The exact four functions are

```text
sigma=RR:
  d_u = 1_(a=N),
  d_v = 1_(b>pi_j for every j>=3),
  d_x = 1_(a>=N-1);

sigma=RL:
  d_u = 1_(a=N),
  d_v = 1_(b>c),
  d_x = 1_(a>min(b,c));

sigma=LR:
  d_u = 1_(a>b),
  d_v = 1_({a,b}={N-1,N}),
  d_x = 1_(max(a,b)=N);

sigma=LL:
  d_u = 1_(a>b),
  d_v = 1_(c<min(a,b)),
  d_x = 1_(c<max(a,b)).                                        (2.2)
```

Turn these into presence bits `p_i=1-d_i`.  If the marked arrow points
away from the end (`sigma_1=R`), put

```text
epsilon_sigma(pi)=(p_u,p_v,p_x).
```

If it points into the end (`sigma_1=L`), tail and head exchange, so put

```text
epsilon_sigma(pi)=(p_v,p_u,p_x).                               (2.3)
```

In either case `epsilon_sigma(pi)` is one of the six normalized states
(1.2).

### Theorem 1 (exact two-ended permutation formula)

For every oriented hereditary line `L(o)` and every pair of states `E,F`,

```text
F^o_(E,F)(q)
 = sum_(pi in S_N,
        epsilon_lambda(pi)=E,
        epsilon_rho(rc(pi))=F)
       q^coinv(pi).                                             (2.4)
```

Consequently the entire two-ended tensor depends only on

```text
(m,lambda,rho),                                                 (2.5)
```

not on the orientations of edges outside the two marked end shapes.

### Proof

Use the ORT bijection in the sorting-network form.  If `w` is the ORT Weyl
group element and `pi=w^{-1}`, the fired comparator events are its leftmost
support in the periodic sink-first Coxeter word.  An indecomposable belongs
to `C_w` exactly when its grid event is not fired, and

```text
|C_w|=M-length(w)=M-inv(pi)=coinv(pi).                          (2.6)
```

It remains to locate the three end events.  The `RR` case is the autonomous
walker/blocker argument used for the outward-flow table: the final wall event
fires exactly when `a=N`, the preceding wall event exactly when `b` dominates
everything to its right, and the last gate event exactly when `a` is one of
`N,N-1`.

For `RL`, the first relevant scans are `s_2` and then `s_1`.  The first
compares `b,c`, giving `d_v=1_(b>c)`.  After that comparison, position two
contains `min(b,c)`, so the `s_1` event carrying the root of `M(x)` fires
exactly when `a>min(b,c)`.  The end-simple event is the same autonomous final
wall event as in the outward case, hence fires exactly when `a=N`.

For `LL`, the first scans are `s_1,s_2`.  The first gives `d_u=1_(a>b)`.
After it, position two contains `max(a,b)`, so the `s_2` event carrying the
long end root fires exactly when `c<max(a,b)`.  At the next `s_1` scan the
remaining comparison fires exactly when `c<min(a,b)`, giving the inner-simple
bit.

For `LR`, the first `s_1` comparison gives `d_u=1_(a>b)`.  After that scan,
`max(a,b)` is the walker beginning at position two.  The reflected blocker
argument says that it reaches the final marked gate exactly when it is `N`,
and that the next marked event fires exactly when the two walkers which began
at positions one and two are `N-1,N`.  This gives the `LR` line of (2.2).

All other simple reflections commute past these local scans or occur inside
the autonomous journey; hence the four conditions use no interior
orientation.  This also independently recovers the one-ended tables rather
than assuming their profile values.

Diagram reflection sends the right end to the left end and sends `pi` to
`rc(pi)`.  It preserves coinversions.  Therefore (2.2) gives the right state
as `epsilon_rho(rc(pi))`.  Substituting the two state conditions and (2.6)
into the ORT bijection proves (2.4).  QED.

### A finite closed sum for long lines

For `N>=6`, write a permutation as

```text
pi=(A, tau, B),
A=(a_1,a_2,a_3), B=(b_1,b_2,b_3),
U=[1..N] minus (entries of A and B),                              (2.7)
```

where `A,B` are disjoint ordered triples and `tau` orders `U`.  Define

```text
c(A,B)=#{r<s:a_r<a_s}+#{r<s:b_r<b_s}
       +#{(a,u) in A x U:a<u}
       +#{(a,b) in A x B:a<b}
       +#{(u,b) in U x B:u<b}.                                  (2.8)
```

Since `sum_tau q^coinv(tau)=[N-6]!`, formula (2.4) is equivalently

```text
F^o_(E,F)(q)
 = [N-6]!
   sum_(A,B disjoint ordered triples,
        epsilon_lambda(A,...)=E,
        epsilon_rho(N+1-b_3,N+1-b_2,N+1-b_1,...)=F)
       q^c(A,B).                                                 (2.9)
```

The ellipses in (2.9) matter only in the `RR` dominance test and mean the
remaining values in any order; that test is equivalently
`b=max([1..N] minus {a})`, so it is determined by the displayed boundary
data and its complement set.  Thus (2.9) is a finite endpoint formula with
the entire middle permutation summed out.

## 3. `A4` and `A5`

For `A4`, the orientation has three letters.  The pair

```text
(lambda,rho)=(o_1o_2, bar(o_3)bar(o_2))                         (3.1)
```

retains the shared middle edge, and (2.4) evaluates all eight orientations
as sums over `S_5`.  The first and last triples of positions overlap in the
middle position; this is exactly the first repeated-boundary case.

For `A5`, all sixteen pairs of end shapes occur, and (2.9) has `N=6` and no
middle factor.  Thus every entry is an explicit sum over two disjoint ordered
triples exhausting `[1..6]`.

The fixed exact verifier

```text
experiments/gentle-op/two_ended_line_boundary_probe.py
```

checks (2.2)--(2.4) against the actual ORT support on all `8*120=960`
orientation/permutation rows for `A4` and all `16*720=11,520` rows for `A5`.
The paired files are

```text
data/gentle-op/two_ended_line_boundary_probe.json
results/gentle-op/two_ended_line_boundary_probe.md.              (3.2)
```

This bounded check is a regression audit; the proof of Theorem 1 is the
sorting-network argument above.

## 4. The six-state ends lose the repeated `A3` member

Take the all-right hereditary `A4`, and write `[i,j]` for its interval
module.  Consider

```text
C = { [1,1],[1,2],[1,3],[1,4],
      [2,2],
      [3,3],[3,4],
      [4,4] },

C'={ [1,1],[1,2],
      [2,2],[2,3],[2,4],
      [3,3],[3,4],
      [4,4] }.                                                   (4.1)
```

Both are quotient closed.  Indeed, on the all-right line the intervals with
fixed left endpoint form an independent quotient chain, and each row in
(4.1) is a prefix of that chain.  Both sets have rank eight and both end
states are `111`:

```text
C intersect {S_1,S_2,[1,2]}
 = C' intersect {S_1,S_2,[1,2]}
 = {S_1,S_2,[1,2]},

C intersect {S_3,S_4,[3,4]}
 = C' intersect {S_3,S_4,[3,4]}
 = {S_3,S_4,[3,4]}.                                             (4.2)
```

But

```text
[1,3] in C,       [1,3] notin C'.                               (4.3)
```

The module `[1,3]` is precisely the extra member needed to upgrade the left
end from an `A2` restriction to the full `A3` restriction.  Since (4.1) has
the same `q`-degree, no coefficient extraction from the ordinary two-ended
polynomial can recover this bit.  Thus the exact 6-by-6 formula (2.4), while
new and useful, cannot enforce agreement on a repeated `A3` overlap.

## 5. Even the complete `A3` state has a reversal rank mismatch

The minimal honest repair is to keep all of the `A3` restriction.  For an
orientation word `sigma` of length two, let

```text
B_sigma=L_Q(k A_3(sigma)).                                      (5.1)
```

ORT gives `|B_sigma|=4!=24`.  For an `A4` word `o=o_1o_2o_3`, define the
24-by-24 matrix

```text
T_o(U,V)
 = sum q^(1_([1,4] in C))                                      (5.2)
```

over quotient-closed `C` on `A4` whose restriction to vertices `1,2,3` is
`U in B_(o_1o_2)` and whose restriction to vertices `2,3,4` is
`V in B_(o_2o_3)`.  The two `A3` boundaries cover nine of the ten interval
modules; only `[1,4]` is internal, so (5.2) is the complete exact local
kernel.  Multiplying rows and columns by their boundary `q`-weights recovers
the raw rank profile and does not change matrix rank.

Opposite reversal read from the old right endpoint changes the line word
from `o` to `reverse(o)`.  Therefore a linewise invertible reversal mechanism
would in particular have to relate `T_RRL` to `T_LRR` by invertible left and
right changes of basis (transpose is harmless).  This is impossible.

### Theorem 2 (full-`A3` rank obstruction)

Over `Q(q)`, and also after `q=1`,

```text
rank T_RRL = 18,          rank T_LRR = 8.                        (5.3)
```

### Exact row-reduction certificate

Index rows and columns by the ORT permutation in `S_4`, in lexicographic
one-line notation, for the appropriate induced `A3` orientation.

For `T_RRL`, the only nonsingleton identical-row classes are

```text
{2314,2341}, {2413,2431}, {3214,3241},
{3412,3421}, {4213,4231}, {4312,4321}.                           (5.4)
```

Thus there are at most 18 row types.  Taking the first member of every class
and the columns

```text
1234,1324,1423,1432,2134,2341,2413,2431,3124,
3241,3412,3421,4123,4132,4213,4231,4312,4321                    (5.5)
```

gives an 18-by-18 minor of determinant `q^6`.  Hence the rank is exactly 18.

For `T_LRR`, the complete identical-row partition is

```text
{1234,2134},
{1243,2143},
{1324,1342,2314,2341},
{1423,1432,2413,2431},
{3124,3142,3214,3241},
{3412,3421},
{4123,4132,4213,4231},
{4312,4321}.                                                     (5.6)
```

Thus the rank is at most eight.  On the columns

```text
1234,1342,2134,2314,2341,3142,3412,3421                         (5.7)
```

the eight row representatives give a minor of determinant `q^2`, proving
rank eight.  The same row identities remain after `q=1`, while both minors
specialize to determinant one, proving the ungraded assertion in (5.3).

Every entry in this certificate is obtained from the elementary definition
(5.2).  The paired verifier (3.2) reconstructs the 120 `A4` ORT closed sets,
checks all row classes, and recomputes both minors.

The same phenomenon occurs for the reflected pair:

```text
rank T_RLL=18,       rank T_LLR=8,                               (5.8)
```

but the single certified pair (5.3) already rules out an invertible local
transform.

## 6. Adjacent-crossing audit

In the eight-vertex adjacent-crossing tree of
`2026-07-12-0840-codex-adjacent-crossing-repeated-boundary.md`, the four
central maximal strings, with the displayed traversal directions, have words

```text
beg             : RRR,
be f^(-1)       : RRL,
c^(-1) e g      : LRR,
c^(-1) e f^(-1) : LRL.                                         (6.1)
```

Thus the exact `18` versus `8` read-back pair occurs inside the minimal
adjacent-crossing specimen itself.  The four strings meet along full `A3`
rows and columns and all four `A3` boundaries meet again on the common `A2`
of `e`.  The witness (4.1) explains why replacing an `A3` row or column by the
6-state tensor (2.4) loses a bit used by the cross-cell Horn rules.  The rank
obstruction (5.3) then shows that merely restoring this bit by passing to all
24 `A3` states does not produce a linewise reversal gauge.

The exact artifact

```text
data/gentle-op/adjacent_crossing_tree_probe.json
```

still gives equal Q/S profiles for this tree (`99,120` closed sets) and for
its asymmetric leaf extension (`865,440` closed sets).  There is no
contradiction: equality of a contraction of four rank-mismatched kernels does
not require the individual kernels to be gauge-equivalent.  The asymmetric
leaf extends the two `c^(-1)` lines to `A5`; Theorem 1 supplies their exact
two-ended tensors, but (4.1)--(5.3) show why those tensors alone cannot explain
the recorded aggregate `[3]` migration.

## 7. Consequence for the campaign route

Theorem 1 is a genuine closed formula and a useful compression: orientations
strictly between two marked ends can be forgotten.  But the desired adjacent
crossing assembly cannot proceed by contracting each line independently.

The smallest safe local object is the **joint square of four full-`A3`
boundaries with their repeated common `A2` identified**, together with the
unsummed forbidden-cover/forced-boundary channels.  If a Yang--Baxter-type
identity exists, it must act on that square (or a still larger occurrence
state), and it cannot be an invertible tensor gauge on a single line.  The
same statement remains true for weak OP because (5.3) survives at `q=1`.

No OP or weak-OP counterexample was found.

## Proposed ledger changes

- Add a candidate `proved/agent` row for Theorem 1: the exact two-ended
  hereditary-line permutation formula (2.4), including interior-orientation
  independence and the closed disjoint-triple evaluation (2.9).
- Record the all-right `A4` witness (4.1): two end-`A2` states plus total rank
  do not determine the adjoining `A3` long-module bit.
- Add a dead end: even the complete 24-state `A3` boundary admits no
  invertible linewise reversal transform; `T_RRL` and `T_LRR` have ranks 18
  and 8 over `Q(q)` and at `q=1`, with the exact certificates (5.4)--(5.7).
- Refine the adjacent-crossing frontier to a noninvertible four-cell square
  identity retaining the repeated common `A2` and the unsummed Horn channels;
  a single-line Yang--Baxter/gauge route is closed.
