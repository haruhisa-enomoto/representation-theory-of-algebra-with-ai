Date: 2026-07-12 08:20 JST
Agent: codex
Type: proof

# Complete six-state `A3` tensors and a restricted-message obstruction

## Outcome

The four clean `A3` quotient-side boundary tensors can be written explicitly
on the six quotient-closed states of an oriented arrow.  This independently
recovers the sink/source rank obstruction in
`2026-07-12-0810-codex-maximal-string-boundary-transfer.md` and strengthens
it in the direction suggested there:

- the scalar sink tensor has rank `6`, while its reversed source tensor has
  rank `3`, so no invertible gauge or nondegenerate bilinear form relates
  them;
- the natural attempt to evade this by restricting to messages actually
  generated from free boundaries also fails.  The smallest transfer-stable
  incoming-arm message space is all of `Q(q)^6`, whereas the corresponding
  outgoing-arm space has dimension `3`.  This remains `6` versus `3` at
  `q=1`.

For the four-maximal-string crossing, the exact opposite contraction is a
two-step cyclic rotation of the original contraction.  This explains the
matching profile directly at the tensor level, but it is only the known
self-opposite symmetry of that specimen; it supplies no local gauge that can
survive the `A3` fork.

## 1. States and the four exact tensors

Work over `K=Q(q)`.  For an oriented arrow `t -> h`, order its six
quotient-closed states as

```text
0, H, T, TM, TH, THM,                                           (1.1)
```

where the letters record membership of `S_h,S_t,M(t->h)`.  Thus the six
bit triples `(S_t,S_h,M)` are

```text
(0,0,0), (0,1,0), (1,0,0), (1,0,1), (1,1,0), (1,1,1).
```

Let a line have vertices `L-C-R`, and write its orientation word as two
letters in `{L,R}`; for example, `RL` is the sink turn
`L -> C <- R`.  If `i,j` are the states on the left and right arrows, put

```text
F_o(i,j) = sum_C q^|C|,                                         (1.2)
```

where the sum is over quotient-closed subsets of the six indecomposable
intervals of that `A3` whose two restrictions are `i,j`.  This is the raw
boundary fiber tensor requested by inverse-limit gluing.

Let `c(i,j)` be the common membership bit of `S_C`; an incompatible pair has
tensor entry zero.  Remove the five boundary modules and retain only the
choice of the long interval by defining

```text
K_o(i,j) = q^(-|i|-|j|+c(i,j)) F_o(i,j).                         (1.3)
```

Thus (1.3) constructs the raw tensor from the following four small matrices.
In the state order (1.1), they are

```text
K_RR =
[1   1   0   0   0   0]
[0   0   1   1   1   1]
[1   1   0   0   0   0]
[1+q 1+q 0   0   0   0]
[0   0   1   1   1   1]
[0   0   1+q 1+q 1+q 1+q],

K_RL =
[1 0 1   1   0   0]
[0 1 0   0   1   1]
[1 0 1+q 1+q 0   0]
[1 0 1+q q   0   0]
[0 1 0   0   1+q 1+q]
[0 1 0   0   1+q q],

K_LR =
[1 1 0 0   0 0]
[1 1 0 0   0 0]
[0 0 1 1   1 1]
[0 0 1 1+q 1 1+q]
[0 0 1 1   1 1]
[0 0 1 1+q 1 1+q],

K_LL =
[1 0 1 1+q 0 0]
[1 0 1 1+q 0 0]
[0 1 0 0   1 1+q]
[0 1 0 0   1 1+q]
[0 1 0 0   1 1+q]
[0 1 0 0   1 1+q].                                               (1.4)
```

These tables follow without ORT.  Besides the two arrow rules `M -> S_t`,
the complete rules involving the long interval `W` are:

```text
RR: W forces S_L,M_L;             W is not otherwise forced;
RL: W forces S_L,S_R;             {M_L,M_R} forces W;
LR: W forces S_C,M_L,M_R;         W is not otherwise forced;
LL: W forces S_R,M_R;             W is not otherwise forced.     (1.5)
```

For `RL`, the nonunary rule in (1.5) is exactly the epimorphism
`M_L direct_sum M_R -> W`; hence direct-sum generation has not been lost.
Every boundary pair fixes the other five membership bits, and (1.5) leaves
zero, one, or both choices of `W`, giving (1.4).  This also proves that the
list is exhaustive.

For the submodule tensor of a shape `o`, duality gives the quotient tensor of
the arrow-reversed shape `bar(o)`, with each reversed arrow again labelled by
its new tail and head.  Hence the opposite pairs are

```text
RR <-> LL,             RL <-> LR.                                (1.6)
```

Reading a reversed line from the other endpoint transposes the corresponding
matrix; none of the rank conclusions below depends on that bookkeeping
choice.

## 2. No invertible scalar gauge or bilinear form

Direct row reduction of (1.4) gives

```text
(rank K_RR, rank K_RL, rank K_LR, rank K_LL) = (2,6,3,2),
det K_RL = q^2.                                                   (2.1)
```

For example, the rows of `K_LR` occur in three proportional pairs and it has
a nonzero `3 x 3` minor; hence its rank is exactly three.  The raw tensors
`F_o` differ from `K_o` by invertible diagonal row and column weights:

```text
F_(XY)(i,j) = q^(|i|-c_X(i)) K_(XY)(i,j) q^|j|,                  (2.2)
```

where `X,Y` are the physical types of the two arms, defined below.  Thus the
same ranks hold for `F_o` and after inserting the overlap metric.

Any two-sided invertible gauge, similarity, congruence, or identification by
a nondegenerate bilinear form preserves matrix rank, as does transpose.
The `6` versus `3` fork in (2.1) therefore rules out all such scalar
six-state reversal mechanisms over `Q(q)`, including `q`-dependent ones.

## 3. The natural restricted message spaces also have unequal dimensions

Call an arm type `I` if its arrow points from its outer vertex into `C`, and
`O` if it points out from `C`.  A local thread between a left arm `X` and a
right arm `Y` has shape

```text
II -> RL,     IO -> RR,     OI -> LL,     OO -> LR.               (3.1)
```

Let `c_X(i)` be the central-simple bit in state `i`: it is the head bit for
`I` and the tail bit for `O`.  Put

```text
W_X = diag_i q^(|i|-c_X(i)),        A_XY = W_X K_XY.              (3.2)
```

The exponent in `W_X` counts the noncentral modules on an overlap.  Thus
`A_XY` is precisely the transfer obtained from the raw fiber tensor after
contracting the next overlap with `diag(q^(-|i|))`; this is not an arbitrary
normalization.

A free terminal overlap contributes the message

```text
b_X = W_X (1,1,1,1,1,1)^T.                                     (3.3)
```

Let `M_X` be the smallest `K`-linear message space containing `b_X` and
satisfying

```text
A_XY M_Y subset M_X       for X,Y in {I,O}.                      (3.4)
```

There is an exact closed form:

```text
M_I = K^6,

M_O = {x : x_H   = q x_0,
           x_TH  = q x_T,
           x_THM = q x_TM}.                                     (3.5)
```

Here is a short row-reduction certificate.  The paired rows of both
`A_OI` and `A_OO` satisfy the three equations in (3.5), and `b_O` does too,
so `M_O` is contained in the displayed three-dimensional space.  The three
messages represented by the arm words

```text
O, OO, OIO
```

(a word `X_0...X_r` means
`A_(X_0 X_1)...A_(X_(r-1) X_r)b_(X_r)`) have a minor on rows
`0,T,TM` equal to

```text
-q^4 (q+1)^3 (q^3+q^2+1),                                      (3.6)
```

so they span that space.  On the incoming side, the six messages

```text
I, II, IO, III, IIO, IIIO
```

have determinant, up to sign,

```text
q^20 (q+1)^3 (q^2+q+1)^2,                                      (3.7)
```

so `M_I=K^6`.  Equations (3.6)--(3.7) are nonzero also at `q=1`.
Consequently

```text
dim M_I = 6,       dim M_O = 3                                 (3.8)
```

both graded-generically and for the weak count.  Since global arrow reversal
interchanges `I` and `O`, no invertible reversal transform exists even on
these canonical cap-generated message spaces.

This does not rule out an enlarged deletion/contraction channel or a
nonlinear construction.  It does rule out the most direct claim that the
six-state scalar transfer merely has an unnecessarily large ambient space
whose naturally reachable part becomes gauge-equivalent.

## 4. The crossing identity is a cyclic rotation, not a gauge

For a cyclic arm word `X_1...X_r`, let `P_X^s` project onto states whose
central bit is `s`.  Exact inverse-limit gluing and the overlap cardinality
correction give

```text
Z(X_1...X_r)
 = sum_(s=0,1) q^s tr(
     P_(X_1)^s A_(X_1 X_2) A_(X_2 X_3) ... A_(X_r X_1)).         (4.1)
```

The factor `q^s` counts the common central simple once.  The local tensors
preserve the central bit, so

```text
P_X^s A_XY = A_XY P_Y^s.                                       (4.2)
```

For the crossing

```text
a:1->0, b:2->0, c:0->3, d:0->4,       ad=bc=0,
```

the cyclic arm word is `IOOI`, and (4.1) uses

```text
A_IO A_OO A_OI A_II.                                           (4.3)
```

Reversing every arrow gives the word `OIIO` and the product

```text
A_OI A_II A_IO A_OO,                                           (4.4)
```

which is exactly the two-step cyclic rotation of (4.3).  Equations
(4.2) and cyclicity of trace move the sector projector with the rotation,
proving equality of the two contractions separately in each central sector.

Expanding either side gives

```text
(q+1)^2 (q^2+1) (q^2+q+1) (q^3+q+1)
        (q^4+2q^3+2q^2+q+1)

= [1,5,14,30,51,71,83,82,69,49,29,14,5,1].                    (4.5)
```

Thus the exact tensor calculation recovers the known profile and its
opposite equality.  But `OIIO` is a half-rotation of `IOOI`: this is the
known self-opposite symmetry of the crossing, just as the standard bowtie
controls are self-opposite after arrow relabelling.  Neither specimen tests
a local gauge beyond the obstruction already exposed by `RL <-> LR`.

## 5. Consequence for the campaign route

The safe full-overlap state from
`2026-07-12-0810-codex-maximal-string-boundary-transfer.md` is genuinely
six-dimensional at an incoming interface: its naturally generated messages
already span all six coordinates.  Opposite reversal collapses the analogous
outgoing messages to a three-dimensional row-pair space, so restriction does
not repair the rank mismatch.

Any viable transfer proof must therefore keep the forbidden-cover deletion
and forced-boundary contraction channels separate, or enlarge the local
state so that reversal acts before those channels are summed.  The equality
of their total contraction for every gentle network remains the
target-strength gap.

## Proposed ledger changes

- Add the complete four-shape tensor table (1.4), independently confirming
  the `A3` rank obstruction of
  `2026-07-12-0810-codex-maximal-string-boundary-transfer.md`.
- Add a dead end: the canonical cap-generated restricted message spaces have
  dimensions `6` on incoming arms and `3` on outgoing arms, including at
  `q=1`; hence scalar six-state reversal is not rescued by restricting to
  naturally reachable messages.
- Record that the four-thread crossing contraction is carried to its
  opposite by a two-step cyclic rotation.  This is an exact tensor identity
  for the specimen, but only its self-opposite symmetry, not a general
  reversal gauge.
