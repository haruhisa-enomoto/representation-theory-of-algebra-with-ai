# Uniform Problem A theorem for the single-gap diamond band

Date: 2026-07-28T23:35:16+09:00
Agent: Codex
Type: proof and exact symbolic certificate
Strand: universal TQ-OP / Problem A
Status: proved/agent
Campaign: universal OP resolution

## 1. Statement

Let `d>=2`.  Exact Problem A holds for `B={d}` whenever

```text
L<=3d+1.
```

Together with claim 39, which proves `d=1` for every length, this closes the
whole nonbranching range and an arbitrarily long chain of branching strips
for every single gap.

The range `L<=2d+1` is
`2026-07-28-223951-problem-a-nonbranching-single-gap-theorem.md`.  The new
content here is a uniform proof of

```text
L=2d+1+r,             1<=r<=d.
```

The fixed `r=1,2` proofs are recovered from
`2026-07-28-224922-problem-a-first-branching-single-gap-theorem.md` and
`2026-07-28-230201-problem-a-second-branching-strip-theorem.md`; no bound on
`r` is imposed here.

## 2. The diamond chain

Put `q=2d+1` and, for `1<=i<=r`,

```text
l_i=i,             m_i=d+i,             h_i=q+i-1.
```

In the reverse-propagation direction the overlapping part of the
single-gap graph is the chain of diamonds

```text
l_i -> m_i -> {l_(i-1),h_i} -> m_(i-1),
```

where `l_0=0` is the projective foot.  The high side closes through the
nonbranching tail from `h_1` to `l_r`.  When `r=d` this tail is the single
edge `h_1 -> l_r`; when `r<d` its door word has length

```text
2(d-r)+2.
```

Exact mesh subtraction gives the following source conditions.  As before,
`e_v` denotes occupancy and `u_v=[v in U]`.

For `1<=i<=r`,

```text
l_i:
  e_(l_i)=1 and u_(l_i)=0
    => e_(m_i)=1 and
       (u_(m_i)=1 or e_(h_i)u_(h_i)=1).
```

For the branching vertices,

```text
m_1:
  e_(m_1)=1 and u_(m_1)=0
    => e_0=1 or e_(h_1)u_(h_1)=1;

m_i, i>=2:
  e_(m_i)=1 and u_(m_i)=0
    => e_(l_(i-1))u_(l_(i-1))=1
       or e_(h_i)u_(h_i)=1
       or (
          e_(l_(i-1))e_(h_i)e_(m_(i-1))u_(m_(i-1))=1
       ).
```

Finally, for `i>=2`,

```text
h_i:
  e_(h_i)=1 and u_(h_i)=0
    => e_(m_(i-1))=1 and
       (
         u_(m_(i-1))=1
         or e_(l_(i-2))u_(l_(i-2))=1
       ),
```

where `l_0` is interpreted as the occupied-or-absent projective foot with a
virtual door.  The vertex `h_1` belongs to the generic tail condition.

These formulas follow directly from the exact recurrence.  A run from
`m_i` sends one copy down each occupied arm; if both arms are occupied, the
two copies at `m_(i-1)` leave one copy after the mesh subtraction.  The next
layer is cancelled separately along the two arms.  Runs from `l_i` and
`h_(i+1)` have one canonical second-layer contribution cancelled and the
opposite arm survive; their next layer is cancelled.  Thus no source needs
data beyond the displayed radius-two conditions.

## 3. A uniform weighted automaton

Process the diamonds from `i=1` upward.  After cell `i`, all future
conditions are determined by the Boolean state

```text
(
 e_(l_i),u_(l_i),
 e_(m_i),u_(m_i),
 e_(l_(i-1)),u_(l_(i-1)),
 e_(h_1),u_(h_1)
).
```

There are 256 such states, plus one start state.  A door triple

```text
g_i=(u_(l_i),u_(m_i),u_(h_i))
```

is one of eight letters.  Summing the three new occupancies with weight
`x` gives eight `257 x 257` matrices.  At the first cell the start
transition also sums the foot; the weight of `h_1` is left to the tail.

For adjacent generic-tail door bits `a,b`, the open-occupancy edge matrix is

```text
K_(a,b)(e,f)
 =x^e [e=0 or a=1 or (b=f=1)].
```

If `r<d`, the generic tail has length at least four unless it is already
covered by the fixed first strip.  Its matrix pair in the two orientations,
up to one common scalar, depends only on the first two and last two door
bits.  This is the 16-type tail normal form proved in
`2026-07-28-230201-problem-a-second-branching-strip-theorem.md`.
Accordingly there are four finish modes `(p,q)` for the two internal
boundary bits.  The case `r=d` has the separate two-letter
`degenerate` finish.

Reflection sends

```text
(g_1,...,g_r)
  -> (reverse(g_r),...,reverse(g_1))
```

and exchanges finish mode `(p,q)` with `(q,p)`.

## 4. Exact 11-dimensional certificate

The exact artifact

```text
experiments/op-invariance/tq_problem_a_single_gap_diamond_band.py
```

constructs the 257-state automaton directly from the Boolean conditions in
Section 2.  Over `Q(x)`, all five finish columns and their translates lie in
an 11-dimensional observable module.  An explicit `11 x 11` minor has
determinant

```text
-x^24 (x+1) (x^2+x+1)^5,
```

and all eight raw generator actions preserve the selected module exactly.
The artifact records the reduced matrices `B_g`, start row `lambda`, and
finish columns `gamma_a`.

For each of the four modes and the degenerate mode, it then constructs an
exact `11 x 11` simulation matrix `S_a`.  If `a*` is the reflected mode and
`bar(g)=reverse(g)`, the certified identities are

```text
lambda S_a = gamma_(a*)^T,
B_g S_a = S_a B_(bar(g))^T       for all eight g,
S_a lambda^T = gamma_a.
```

The reachable row module has dimension 11, with determinant

```text
x^38 (x+1)^9 (x^2+1)^2 (x^2+x+1)^8.
```

Thus the simulation is checked on the full reduced module, not on sampled
words.  For any word `w=g_1...g_r`,

```text
lambda B_w gamma_a
 =lambda B_(bar(g_r))...B_(bar(g_1)) gamma_(a*).
```

This is exactly the required reflection identity for every diamond-chain
length `r`; the common scalar from the generic tail normal form is the same
in both orientations.  Hence the theorem holds for every `1<=r<=d`.

The artifact also compares the defining ladder counts on every door and
coefficient at the boundary cells `(d,r)=(3,3),(4,4)`: 62,976 coefficient
cells, zero mismatches.  This is an independent sanity check; the
all-`r` conclusion is the exact automaton certificate.

Machine-readable matrices, simulation certificates, software versions, and
the reproduction command are in
`../../../data/op-invariance/tq_problem_a_single_gap_diamond_band.json`.
The short result summary is
`../../../results/op-invariance/tq_problem_a_single_gap_diamond_band.md`.

## Canonical implications

- Claim 41 strengthens to every single gap `B={d}`, `d>=2`, with
  `L<=3d+1`.
- With claim 39 covering `d=1`, the unresolved single-gap range is exactly
  `d>=2` and `L>=3d+2`.
- The first two branching strips were not isolated accidents: they are the
  initial cases of one 11-dimensional diamond-chain reversal duality.
