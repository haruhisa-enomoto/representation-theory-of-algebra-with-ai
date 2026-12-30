# Problem A for `B={1}`: exact run calculus and transpose duality

Date: 2026-07-28T21:41:07+09:00
Agent: Codex
Type: proof
Strand: universal TQ-OP / Problem A
Status: proved/agent
Campaign: universal OP resolution

Evidence:

- `experiments/op-invariance/tq_problem_a_gap1_exact.py`;
- `data/op-invariance/tq_problem_a_gap1_exact.json`;
- `results/op-invariance/tq_problem_a_gap1_exact.md`.

## 1. The theorem

Use the notation of Problem A in `OPEN-PROBLEMS-EXACT.md`.  For every
`L>=3`, every door `U subseteq {1,...,L-1}`, and every size `s`,

```text
N_(L,{1})(U,s)=N_(L,{1})(rho(U),s),       rho(j)=L-j.
```

Thus Problem A is proved for the first nonempty gap set `B={1}`, with the
exact uncapped ladder and in every coefficient.  The empty gap set is also
trivial:

```text
N_(L,empty)(U,s)=binom(|U|+1,s).
```

The theorem does not cover gap sets which contain `1` together with other
gaps.

## 2. Exact interval wave

For `B={1}`, reverse ladder propagation has the two moves

```text
i -> i+1,       i -> i-2.
```

First suppose the occupied set is one interval `[p,q]`.  Before clipping,
the free-line recurrence has characteristic polynomial

```text
lambda^2-(X+X^(-2))lambda+X^(-1)
  =(lambda-X)(lambda-X^(-2)).
```

The exact interval layers from a source `z` are consequently the
coefficient-one progression

```text
V_r = sum e_t
```

over the positions

```text
t == z+r (mod 3),       lo_r <= t <= hi_r,
```

where `lo` starts at `z`, moves by `-2` until its first encounter with the
bottom wall, and then moves by `+1`; dually, `hi` starts at `z`, moves by
`+1` until its first encounter with the top wall, and then moves by `-2`.
The wave dies when `lo_r>hi_r`.

This formula follows by induction on `r`.  Away from a wall, the two
successor progressions overlap once and the mesh subtraction removes
exactly the duplicate.  At a bottom or top encounter, the same subtraction
removes the unique overflow term and changes the relevant endpoint's
direction.  These are the four cases according as neither, one, or both
endpoints have bounced.  Every coefficient remains `0` or `1`, so the
positive-part operation never changes a positive coefficient.

The union of the layers is therefore:

```text
z=q:   {q,q-2,q-4,...} down to p or p+1;

z<q:   every position in (p,q], and also p iff z-p is even.
```

In particular, every single-interval run terminates after linearly many
layers.

## 3. Clean feeds across holes

Write an arbitrary occupancy `D` as its ordered maximal runs.  A gap of
width at least two blocks both ladder moves.  Across a width-one hole, if a
run begins at `p`, the only cross-run move is

```text
p -> p-2,
```

landing at the preceding run's top.  This crossing is clean: its mesh
shadow would land at `p-1`, which is the missing vertex.  The upward return
branch from `p-2` also lands at `p-1`.  Hence the transmitted packet evolves
inside the part to the left exactly as the packet started at `p-2`, without
returning to the new run.

Induction on the ordered runs gives the **feed rule**: a width-one hole
before `[p,q]` supplies an artificial entry at `p` exactly when the
preceding run's top is grounded.  Wider holes supply no entry.  Since
deletability requires the preceding top to be grounded anyway, a
left-to-right recognition of deletable occupancies may mark every
width-one predecessor hole as a feed.

Let `E` be the real entries of `[p,q]`, namely its occupied positions in
`U`, together with the projective foot `0` when `p=0`.  The interval-wave
description gives the following necessary and sufficient run conditions:

1. the top is covered: `E` contains a position of the same parity as `q`,
   or a feed is present and `p` has the same parity as `q`;
2. if `p<q`, then `E` contains a position strictly above `p`.

For a singleton, only the first condition remains.  The foot is a genuine
entry, so a first run beginning at `0` is handled by the same rules.  The
interval-wave lemma and the clean-feed induction prove that these local
tests are equivalent to the defining exact all-fail condition for every
source.

## 4. The finite run automaton

Scan the nonprojective positions from `1` to `L-1`.  A hole state records
whether the current hole has width one or at least two.  A run state records
six bits:

```text
E       a real entry strictly above the bottom has occurred;
pe,po   real-entry parity equal/unequal to the bottom;
feed    the preceding hole has width one;
parity  current top parity relative to the bottom;
long    the run has length at least two.
```

At a run end the two conditions of Section 3 are checked.  This gives 38
states.  Before position `0` the machine is put in the wide-hole state.
There are two initial branches: the foot is absent with weight `1`, or it
is occupied and is a real entry with weight `x`.  At a nonprojective
position with door bit `u`, absence has weight `1` and occupancy has weight
`x`; a final absent position closes the last run.

If `u=(u_1,...,u_(L-1))` is the door word, the resulting value is exactly

```text
H(u;x)=sum_s N_(L,{1})(U,s) x^s
      =alpha A_(u_1)...A_(u_(L-1)) beta,
```

with `A_0,A_1` over `Z[x]`.  This equality is a consequence of the proved
run calculus, not of the finite verification below.

## 5. Exact eight-dimensional certificate

Over `Q(x)`, take the eight observable columns `A_w beta` indexed by

```text
empty, 0, 1, 00, 10, 000, 100, 010.
```

Call the resulting `38 x 8` matrix `C`.  Its rows

```text
0,1,2,5,6,25,24,7
```

form a minor of determinant `x^15`.  Direct exact reduction gives

```text
A_a C = C B_a       (a=0,1),
C gamma = beta,
lambda = alpha C,
```

where `B_0,B_1` are `8 x 8` matrices over `Z[x]` and
`gamma=(1,0,...,0)^T`.  Thus

```text
H(u;x)=lambda B_u gamma
```

for every word, not merely up to an extraction horizon.

The simultaneous intertwiner space

```text
{U : B_a^T U = U B_a for a=0,1}
```

is one-dimensional over `Q(x)`.  Its normalization at the boundary is a
symmetric polynomial matrix satisfying

```text
B_a^T U = U B_a,
U gamma = lambda^T,
gamma^T U = lambda,
det U = x^31 (x-1)(x+1)^3.
```

All matrices are stored explicitly in the JSON certificate.  The artifact
constructs them from the 38-state automaton and verifies every displayed
identity by exact symbolic arithmetic.

For a word `u`, the intertwining relation gives

```text
B_u^T U = U B_(reverse(u)).
```

Therefore

```text
H(reverse(u);x)
 = lambda B_(reverse(u)) gamma
 = gamma^T B_u^T U gamma
 = lambda B_u gamma
 = H(u;x).
```

The equality is obtained in `Q(x)`, but both sides lie in `Z[x]`; hence it
is a polynomial identity and holds coefficient by coefficient, including
the specializations where `U` is singular.  Reversing the door word is
exactly `U -> rho(U)`, proving the theorem.

## 6. Independent finite sanity check

The artifact also compares the run automaton with the defining ladder
recurrence for every pair `(D,U)` and every `3<=L<=9`:

```text
174,752 cells, 0 mismatches.
```

The exact symbolic certificate and the proof above establish the unbounded
theorem; this finite check is only a regression test for the translation
between the recurrence and the run-state implementation.

## Canonical implications

- Problem A is closed exactly for `B=empty` and `B={1}` for all lengths.
- The previously finite-field eight-dimensional interval evidence for
  `Delta={2}` is upgraded, in the chain boundary sector, to an exact
  characteristic-zero transpose-duality proof.
- The general Problem A remains open for arbitrary gap sets; in particular,
  this theorem does not combine with additional gap classes.
