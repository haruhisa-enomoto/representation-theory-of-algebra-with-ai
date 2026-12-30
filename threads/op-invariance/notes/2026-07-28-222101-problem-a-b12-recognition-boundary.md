# Problem A for `B={1,2}`: the 22-state recognition boundary

Date: 2026-07-28T22:21:01+09:00
Agent: Codex
Type: conditional reduction and computational boundary
Strand: universal TQ-OP / Problem A
Status: proved/agent for the conditional duality and finite reduction;
verified-computationally for the bounded recognition evidence; open for the
all-length recognition lemma
Campaign: universal OP resolution

Evidence:

- `experiments/op-invariance/tq_problem_a_b12_recognition_boundary.py`;
- `data/op-invariance/tq_problem_a_b12_recognition_boundary.json`;
- `results/op-invariance/tq_problem_a_b12_recognition_boundary.md`.

## 1. Result and non-result

For the first multi-gap case `B={1,2}`, the exact Problem-A identity is not
proved here.  It is reduced to a concrete finite recognition lemma:

> **Recognition lemma (open).**  The occupancy/door language of the exact
> `B={1,2}` interval ladder is recognized by the 22-state automaton in
> Section 3.

Conditional on this lemma, an exact 20-dimensional `Q(x)`
transpose-duality with the correct Problem-A boundary proves

```text
N_(L,{1,2})(U,s)=N_(L,{1,2})(rho(U),s)
```

for all `L,U,s`.  The duality half is proved symbolically; only recognition
of the defining ladder remains open.

## 2. Pair language and future profiles

Use the three-letter pair alphabet

```text
A = unoccupied                (the door bit is irrelevant),
B = occupied without a door,
C = occupied with a door.
```

A finite word is accepted when every occupied source's exact ladder shadow
meets a `C` position.  Problem A is the weighted accepted-word count after a
fixed door bit is placed at the projective foot and occupancy of that foot is
summed with the other positions.

For a fixed prefix `p` and a tail occupancy `T`, attach `T` after `p` but do
not yet choose tail doors.  For every source whose shadow does not meet a
`C` in `p`, intersect its shadow with the tail and translate the result to
tail coordinates.  Let

```text
Phi_p(T)
```

be the inclusion-minimal antichain of these tail shadows.  It contains
`empty` exactly when no choice of tail doors can ground the prefix.  For a
tail door set `S`, the full word is accepted exactly when `S` hits every
member of `Phi_p(T)`.

Thus an identity

```text
Phi_p(T)=Phi_q(T)       for every finite tail occupancy T            (*)
```

is a right-congruence identity: `p` and `q` have the same acceptance for
every occupancy/door tail.

## 3. The 22 states and the exact open lemma

The canonical prefixes, indexed `0,...,21`, are

```text
empty, B, C, BA, CA, BB, CB, BC, CC, BAA, CAA,
CBA, BAB, BAC, BBB, CBB, BABA, CBBA, CBAB, BACB,
BACBA, CBABB.
```

The transition targets on `A,B,C`, in that order, are

```text
 0:  0  1  2       11:  9 18 13
 1:  3  5  7       12: 16  5  8
 2:  4  6  8       13:  4 19  8
 3:  9 12 13       14: 16 14  8
 4: 10  8  8       15: 17  8  8
 5:  3 14  8       16:  9 14  8
 6: 11 15  8       17:  9  8  8
 7:  4 15  8       18: 17 21  8
 8:  4  8  8       19: 20  8  8
 9:  9  9  9       20:  9 13 13
10:  0  2  2       21: 11  8  8.
```

The accepting states are

```text
0,2,4,7,8,10,13.
```

For a canonical prefix `r_i` and a letter `a`, compare `r_i a` with the
canonical prefix at the displayed target.  When the two words are not
literally equal, this produces 45 prefix rewrites.  The exact recognition
obligation is the following finite package:

```text
Phi_(r_i a)(T)=Phi_(r_target)(T)
```

for every one of the 45 rewrites and every finite tail occupancy `T`.

If these identities hold, start with the empty canonical prefix and scan any
word.  After each letter, replace the current canonical prefix plus that
letter by the target prefix.  Identity `(*)` shows that this replacement
preserves every possible remaining tail.  Induction on the scanned word
then proves recognition by the 22-state automaton.  Hence the 45
future-profile identities are a sufficient finite mathematical target.

## 4. Exact conditional transpose duality

Let `delta(i,A)`, `delta(i,B)`, and `delta(i,C)` be the displayed
transitions.  For a door bit `s in {0,1}`, define a weighted `22 x 22`
matrix by summing the absent and occupied choices:

```text
M_s(i,j)
 = [delta(i,A)=j]
   + x [delta(i,B)=j]       if s=0,

M_s(i,j)
 = [delta(i,A)=j]
   + x [delta(i,C)=j]       if s=1.
```

Fixing door bit `1` at the foot means that the Problem-A series for a door
word `u` is

```text
H(u;x)=e_0 M_1 M_u f,
```

where `f` is the indicator column of the accepting states.

Over `Q(x)`, take the 20 observable columns `M_w f` indexed by

```text
empty, 0, 1, 00, 10, 01, 000, 100, 010, 110,
0000, 1000, 0100, 1100, 0010, 1010, 0110,
00000, 10000, 00100.
```

Call the resulting `22 x 20` matrix `C`.  Its rows

```text
0,4,1,2,5,3,6,7,8,10,11,12,13,15,14,17,18,19,16,20
```

form a minor of determinant

```text
-4 x^48 (x+1).
```

Exact symbolic reduction gives

```text
M_s C = C B_s,       C gamma=f,
lambda=e_0 M_1 C.
```

The canonical Hankel matrix on these observable words is symmetric and
satisfies

```text
B_s^T U = U B_s,
U gamma = lambda^T,
gamma^T U = lambda.
```

The artifact verifies these identities entrywise over `Q(x)` and stores
`B_0,B_1,U,lambda,gamma` explicitly.  The form has rank `19/20` at `x=2`;
nondegeneracy is not needed.  For every word `u`,

```text
H(reverse(u);x)
 = lambda B_(reverse(u)) gamma
 = gamma^T B_u^T U gamma
 = lambda B_u gamma
 = H(u;x).
```

Thus the candidate automaton satisfies the exact coefficientwise Problem-A
identity in every length.  Once the recognition lemma is proved, this
calculation immediately proves Problem A for `B={1,2}`.

## 5. Closed computational evidence

The direct clipped recurrence and the 22-state language agree on the closed
stratum

```text
all occupancy/door words of length at most 13:
89,478,485 words, 0 mismatching occupancy rows.
```

Doubling the recurrence horizon changes no acceptance row in that stratum.
At the stronger future-profile level, all 45 rewrites agree for every tail
occupancy of length at most seven:

```text
11,475 rewrite/tail cells, 0 failures.
```

These are `verified-computationally` bounded statements, not a proof of the
recognition lemma.

## 6. Why finite agreement is not enough

The `B={1,2}` recurrence is genuinely piecewise-linear even on intervals.
The first clip event occurs already at

```text
L=3, D={0,1,2}, source 0:
layer 4 has pre-clip value e_0-e_1.
```

There are also nonterminating interval runs and rapidly growing
coefficients.  Therefore neither the 22-state stabilization nor cap doubling
supplies an a priori finite-state bound.  The remaining proof must establish
the 45 future-profile rewrites, or replace them by a structural boundary
calculus implying those rewrites.

## Canonical implications

- The numerical 20-dimensional interval shadow for `Delta={2,3}` has been
  upgraded to an exact `Q(x)` module with the correct Problem-A boundary.
- Exact Problem A for `B={1,2}` is reduced to 45 explicit all-tail
  future-profile identities.
- The recognition lemma remains open; this note does not enlarge the proved
  `B=empty,{1}` scope of claim 39.
