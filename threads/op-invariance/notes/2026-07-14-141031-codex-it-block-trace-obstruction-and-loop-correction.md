Date: 2026-07-14T14:10:31+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: mechanism-guided realization/refutation
Related strands: factor-tau ladder death geometry

# Igusa--Todorov block traces, the affine-D5 cycle excess, and the outside-loop correction

## 1. Outcome

For a finite unvalued translation quiver, condition A is equivalent to
nilpotence of the block companion matrix for the Euler recurrence.  Its first
three traces give

```text
tr(M)   = tr(D),
tr(M^2) = tr(D^2)-2 tr(R),
tr(M^3) = tr(D^3)-3 tr(RD).                           (1.1)
```

Consequently, after the first trace removes loops, the second and third traces
say

```text
number of directed 2-cycles = number of tau-fixed vertices,
number of directed 3-cycles = number of arrows v->tau(v).  (1.2)
```

The strict affine-D5 `R=b+z` packet has five forced directed three-cycles but
only four forced arrows `v->tau(v)`.  The resulting tau-level upper/lower-bound
pruning in `experiments/op-invariance/c5_rbz_affine_d5_n10.py` is sound.  This
note audits only that symbolic obstruction and its pruning counts; it does not
certify the later full ten-vertex enumeration.

The audit also finds a record correction.  The statement in
`2026-07-14-123920-codex-rbz-it-abcd-bounded-nonrealizability.md`, Section 3,
that an actual AR completion may have an irreducible loop at an outside vertex
is false.  The no-loop proof in
`2026-07-13-0452-codex-valued-corank4-independent-adversarial-audit.md`,
Section 1, is correct.  Retaining outside loops in the old `n<=8` run was a
safe over-approximation, so its zero-hit conclusion is unchanged.

## 2. Condition A is block nilpotence

Write `D=(d'_{zy})` for the arrow matrix in the Euler recurrence and define

```text
R_(z,y)=1 if z=tau(y), and 0 otherwise.
```

Thus, with matrix multiplication on the right,

```text
chi_i = chi_(i-1) D - chi_(i-2) R.
```

Put `W=diag(n_x)=chi_0`, `chi_(-1)=0`, and

```text
M = [ D   I ] ,       S_i=(chi_i,chi_(i-1)).           (2.1)
    [ -R  0 ]
```

Then

```text
S_i=S_0 M^i,       S_0=(W,0),       S_1=(WD,W).        (2.2)
```

If condition A gives `chi_m=chi_(m+1)=0`, then `S_(m+1)=0`, and every later
`S_i` is zero.  The block matrix

```text
P = [ W   0 ]
    [ WD  W ]
```

is invertible over the rationals because every vertex weight is positive.
Equations (2.2) therefore give

```text
P M^(m+1) = [ S_(m+1) ] = 0,
             [ S_(m+2) ]
```

so `M^(m+1)=0`.  Conversely, nilpotence of `M` makes some consecutive pair
`(chi_i,chi_(i-1))` zero.  Hence condition A is equivalent to nilpotence of
`M`.  In particular every ordinary trace `tr(M^j)` must vanish as an integer.

## 3. The three trace identities

Direct block multiplication gives

```text
M^2 = [ D^2-R    D  ],
      [ -RD     -R  ]

M^3 = [ D^3-DR-RD   D^2-R ],
      [ -RD^2+R^2    -RD  ].                           (3.1)
```

Taking traces and using `tr(DR)=tr(RD)` proves (1.1).

For an unvalued quiver, the entries of `D` are zero or one.  Nilpotence gives
`tr(D)=0`; because every diagonal entry is nonnegative, there are no loops.
Let `C_2` be the number of directed two-cycles counted as unordered vertex
pairs, and let `F` be the number of vertices fixed by tau.  Loop-freeness gives

```text
tr(D^2)=2 C_2,       tr(R)=F,
```

so `tr(M^2)=0` is exactly `C_2=F`.

Let `C_3` count oriented directed three-cycles up to cyclic rotation.  In a
loop-free quiver every closed walk of length three has three distinct vertices,
even when two-cycles are present.  Therefore

```text
tr(D^3)=3 C_3.                                       (3.2)
```

Moreover

```text
tr(RD)=sum_(v in dom tau) D_(v,tau(v)),               (3.3)
```

which is the number `H` of displayed arrows `v->tau(v)`.  Thus
`tr(M^3)=3(C_3-H)`, proving the second identity in (1.2).  The code functions
`trace2_ok` and `trace3_ok` implement exactly these two formulas.

## 4. Five forced cycles versus four forced descents

The required affine-D5/core arrows contain the following five distinct
oriented cycles:

```text
a->u->y->a,
u->b->x->u,
u->z->x->u,
x->u->y->x,
u->y->q->u.                                           (4.1)
```

The fixed translation values are

```text
tau(u)=y, tau(b)=a, tau(x)=u, tau(z)=x, tau(y)=q.
```

Among their five possible descent arrows, exactly four are required:

```text
u->y,       x->u,       z->x,       y->q.             (4.2)
```

The fifth, `b->a`, is forbidden by fullness of the affine section (and by its
proved sectional bypass).  Hence the minimal fixed packet has `C_3=5` and
`H=4`.  Some optional tau values force additional base arrows, cycles, or
descents through translation incidence; the program correctly recomputes the
actual base values for every partial translation rather than assuming (4.1)--
(4.2) are always the complete base counts.

For a fixed partial translation, let `E_0` be the required arrow-orbit union
and let the remaining Boolean equality orbits be `O`.  Every completion `E`
satisfies

```text
C_3(E) >= C_3(E_0),
H(E)   <= H(E_0) + sum_O |O intersect {(v,tau(v))}|.  (4.3)
```

Adding arrows cannot destroy a directed cycle, and selecting every variable
orbit gives the displayed upper bound on descents.  Therefore a partial
translation is impossible whenever the right side of the second inequality is
strictly smaller than the right side of the first.  This is precisely the
test in `trace_bound_data` and `enumerate_candidates`; it can retain too many
maps when later structural restrictions prevent simultaneous descents, but it
cannot delete a condition-A completion.

The independently reproduced classifier counts are

```text
selected W0 partial translations:                  345
statically incompatible:                          206
compatible:                                        139
static Boolean orbit assignments:            2,853,752

eliminated by the trace-three bound:               113
assignments removed with them:               2,435,928
partial translations left:                         26
assignments left:                              417,824
S_3-types left under permutation of v,w,t:           5. (4.4)
```

The partial-injection enumeration, equality-orbit closure, and the arithmetic
in (4.4) were independently checked.  No tau-level overrestriction occurs.

## 5. Correction of the outside-loop statement

For completeness, suppose that an irreducible endomorphism `f:X->X` of an
indecomposable finite-length module existed.  Factor it through its image:

```text
X ->> im(f) >-> X.
```

By irreducibility, the epimorphism is a section or the monomorphism is a
retraction.  In the first case `f` is monic; in the second it is epic.  A monic
or epic endomorphism of a finite-length module is an automorphism, contradicting
irreducibility.  Thus an Artin-algebra AR quiver has no irreducible loop, over
any field and without a representation-finite hypothesis.

This proves that the global loop ban in the ten-vertex classifier is valid.
It also supersedes only the loop-retention sentence in Section 3 of the old
`n<=8` note.  Because that computation searched a larger class by retaining
impossible outside loops and still found no A--D completion, its exclusion
result and counts require no change.  The usual R7 filter is also safe: an
arrow `tau(v)->v` rotates by translation incidence to a loop at `tau(v)`.

## Proposed ledger changes

- Add the block-nilpotence equivalence and trace identities (1.1)--(1.2) as a
  reusable condition-A obstruction for finite unvalued translation quivers.
- Record the forced affine-D5 excess `C_3-H=1` and the sound tau-level pruning
  counts (4.4); do not infer the full ten-vertex exclusion from this note alone.
- Supersede the outside-loop sentence in
  `2026-07-14-123920-codex-rbz-it-abcd-bounded-nonrealizability.md`: actual AR
  quivers have no irreducible loops.  Keep that note's `n<=8` zero-hit result,
  since its loop-retaining search was a safe over-approximation.
