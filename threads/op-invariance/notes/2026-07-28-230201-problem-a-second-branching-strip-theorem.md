# Problem A on the second branching single-gap strip

Date: 2026-07-28T23:02:01+09:00
Agent: Codex
Type: proof and exact symbolic certificate
Strand: universal TQ-OP / Problem A
Status: proved/agent
Campaign: universal OP resolution

## 1. Statement

For every `d>=2`, exact Problem A holds at

```text
L=2d+3,             B={d}.
```

Together with claim 39 and
`2026-07-28-224922-problem-a-first-branching-single-gap-theorem.md`, this
proves every single-gap cell with `d=1` or

```text
d>=2 and L<=2d+3.
```

The proof is an exact two-diamond boundary calculation over `Z[x]`; the
arbitrarily long part of the chain is compressed by a proved 16-type generic
tail normal form.

## 2. Two diamonds and the generic tail

Put

```text
q=2d+1,
l_i=i,             m_i=d+i,             h_i=q+i-1.
```

For `L=q+2`, the reverse-propagation graph contains two consecutive
diamonds:

```text
l_2 -> m_2 -> {l_1,h_2} -> m_1 -> {0,h_1}.
```

The high branch closes through the generic tail

```text
h_1 -> d -> 2d -> d-1 -> 2d-1 -> ... -> 2 -> l_2.
```

For `d=2` this tail is the single edge `h_1 -> l_2`; for `d>=3` its
door word has length `2(d-1)>=4`.

Exact mesh subtraction gives the following complete non-generic source
conditions.  Write `e_v` for occupancy and `u_v=[v in U]`.

```text
l_2:
  e_(l_2)=1 and u_(l_2)=0
    => e_(m_2)=1 and
       (u_(m_2)=1 or (e_(h_2)=1 and u_(h_2)=1));

m_2:
  e_(m_2)=1 and u_(m_2)=0
    => (e_(h_2)u_(h_2)=1)
       or (e_(l_1)u_(l_1)=1)
       or (e_(h_2)e_(l_1)e_(m_1)u_(m_1)=1);

h_2:
  e_(h_2)=1 and u_(h_2)=0
    => e_(m_1)=1 and (u_(m_1)=1 or e_0=1);

l_1:
  e_(l_1)=1 and u_(l_1)=0
    => e_(m_1)=1 and
       (u_(m_1)=1 or (e_(h_1)=1 and u_(h_1)=1));

m_1:
  e_(m_1)=1 and u_(m_1)=0
    => e_0=1 or (e_(h_1)=1 and u_(h_1)=1).
```

All tail sources satisfy the generic one-step rule

```text
e_v=1 and u_v=0  =>  e_(succ v)=1 and u_(succ v)=1.
```

For example, a run from `m_2` has the two first-layer arms `l_1,h_2`;
when both are occupied their two contributions at `m_1` leave one copy
after the mesh subtraction.  The following layer is cancelled arm by arm.
A run from `l_2` reaches `h_2` at layer two after the `l_1` contribution is
cancelled; the dual run from `h_2` reaches the foot at layer two after the
`h_1` contribution is cancelled.  These observations give exactly the five
displayed conditions and show that no later layer matters.

## 3. Generic-tail boundary matrices

For adjacent door bits `a,b` define the generic edge matrix, indexed by the
occupancies `e,f` of the two cells, by

```text
K_(a,b)(e,f)
  =x^e [e=0 or a=1 or (b=f=1)].
```

Thus, for a tail door word `w=w_0...w_(n-1)`,

```text
R(w)=K_(w_0,w_1) ... K_(w_(n-2),w_(n-1))
```

is its exact occupancy sum with both endpoint occupancies left open.  The
four edge matrices are

```text
K_00 = [[1,1],[0,0]],
K_01 = [[1,1],[0,x]],
K_10 = K_11 = [[1,1],[x,x]].
```

The same disjoint `01`-block factorization used in claim 41 proves the
following tail normal form.  When `n>=4`, put

```text
b(w)=(w_0,w_1,w_(n-2),w_(n-1)).
```

There is a scalar `c(w) in Q(x)` such that

```text
R(w)=c(w)R(b(w)),
R(reverse(w))=c(w)R(reverse(b(w))).             (Tail)
```

Indeed, after the endpoint occupancies are fixed, every interior cyclic
`01` is a disjoint `1+x+x^2` block, every remaining interior door is a
`1+x` cell, and every remaining zero is forced empty.  Removing the
interior therefore changes all four boundary entries by one common scalar.
Reversal changes internal `01` to `10`; the binary transition identity
`#01-#10=last-first` shows that the scalar relative to the four-bit boundary
word is the same on the two orientations.  This proves `(Tail)`.

Consequently the pair `(R(w),R(reverse(w)))`, up to a common scalar, is one
of exactly 16 pairs indexed by the first two and last two door bits.

## 4. Exact boundary-tensor identity

Let

```text
S_u(e_(l_2),e_(h_1))
```

be the weighted sum over occupancies of

```text
l_2,m_2,h_2,l_1,m_1,0
```

subject to the five exact source conditions in Section 2.  The weight of
`h_1` and its generic source condition are assigned to `R`, so the full door
polynomial is the contraction

```text
H_U(x)
 =sum_(e_(h_1),e_(l_2))
    R(w)(e_(h_1),e_(l_2))
    S_u(e_(l_2),e_(h_1)).                       (1)
```

Reflection reverses the six local door bits:

```text
(l_2,m_2,h_2,l_1,m_1,h_1)
  <-> (h_1,m_1,l_1,h_2,m_2,l_2),
```

swaps the two open occupancies, and replaces `R(w)` by
`R(reverse(w))`.

The exact artifact

```text
experiments/op-invariance/tq_problem_a_second_branching_strip.py
```

constructs `S_u` directly from the five Boolean conditions over `Z[x]`.  It
then checks the reflected equality of `(1)` for:

- all 16 four-bit tail types;
- all 16 assignments of the four non-endpoint local door bits;
- all four two-bit tails in the degenerate `d=2` case.

These are respectively 256 and 64 exact polynomial identities, all zero.
By `(Tail)`, the 256 identities cover every tail length `n>=4`, not a bounded
sample.  This proves the theorem for every `d>=2`.

For an independent sanity check, the same artifact compares the theorem
with the defining ladder engine for every door and coefficient at
`d=2,3,4,5`, totaling 72,704 coefficient cells, with zero mismatches.  This
finite regression is not used for the all-`d` conclusion.

Machine-readable matrices, software versions, and the exact reproduction
command are in
`../../../data/op-invariance/tq_problem_a_second_branching_strip.json`; the
short result summary is
`../../../results/op-invariance/tq_problem_a_second_branching_strip.md`.

## Canonical implications

- Claim 41 strengthens from `L<=2d+2` to `L<=2d+3` for every `d>=2`.
- With claim 39 covering `d=1`, the unresolved single-gap range is now
  exactly `d>=2` and `L>=2d+4`.
- The second branch is controlled by a finite two-diamond tensor and a
  16-type exact tail boundary, giving a reusable template for the higher
  branching strips.
