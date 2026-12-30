Date: 2026-07-13 14:20 JST
Agent: codex
Type: proof

# The adjacent-crossing joint square: rank-two transpose, exact null relations, and the first asymmetric obstruction

## Outcome

The scalar six-state crossing transfer does not compose across adjacent
crossings, and the full single-line `A3` gauge is already ruled out by the
`18` versus `8` rank mismatch recorded in
`2026-07-12-0850-codex-two-ended-line-profile-and-rank-obstruction.md`.
Keeping the **four cells jointly**, however, produces a new exact identity.

For the minimal adjacent-crossing tree, the four central `A4` systems meet
along four full `A3` row/column boundaries, all of which identify the same
`A2` state on the middle arrow.  After those full states are retained and
only then summed, the exposed square tensor is `18 x 18` but has rank two
over `Q(q)` and at `q=1`.  It has an explicit five-row-type by
three-column-type table.  Its three column types satisfy

```text
q^2 Z + [2] X - [3] Y = 0,                                  (0.1)
```

and total reversal is **exactly transpose** on normalized boundary labels:

```text
J_{A^op}(c,r) = J_A(r,c).                                   (0.2)
```

This is not the already-known cyclic rotation of the isolated `IOOI`
crossing.  Equation (0.2) is obtained only after the repeated `A3/A2`
square has been kept intact.  Contracting the two peripheral `A3` caps gives
the known 27-indecomposable profile with 99,120 closed sets.

The mechanism is sharply bounded.  Extend one `c`-arm by one arrow, giving
the known non-self-opposite 34-indecomposable adjacent-crossing specimen.
The honest exposed square tensors are then `72 x 18`, but their ranks are

```text
rank J_Q = 2,                  rank J_{Q(A^op)} = 3,            (0.3)
```

both over `Q(q)` and after `q=1`.  Hence no invertible square gauge or
transpose identity extends even this one unary step.  The complete exact
cap contractions nevertheless agree coefficientwise (865,440 closed sets).
That last equality is an exact field-independent ORT/string computation in a
fixed scope, not a class theorem.

Paired certificate:

```text
experiments/op-invariance/adjacent_crossing_square_tensor.py
data/op-invariance/adjacent_crossing_square_tensor.json
results/op-invariance/adjacent_crossing_square_tensor.md
```

Command:

```text
bash tools/uv-run python experiments/op-invariance/adjacent_crossing_square_tensor.py
```

## 1. Direct-sum-safe local model

Work with right modules.  Let the minimal tree have arrows and relations

```text
a:1->v, b:2->v, c:v->3, e:v->w,
f:4->w, g:w->5, h:w->6,

ae=bc=eh=fg=0.                                                (1.1)
```

Its eight maximal strings are

```text
ac, a^{-1}b, beg, be f^{-1}, c^{-1}eg, c^{-1}e f^{-1},
fh, g h^{-1}.                                                  (1.2)
```

Every one is a simple relation-free path with no repeated vertex.  Thus the
local quotient-closed system on its interval modules is exactly the ORT
system `L_Q(kA_m)` with the displayed orientation.  Branch arrows outside
the path impose no extra Hom equations: both modules have zero space at the
outside endpoint, so the extra commutative square is `0=0`.

For this fixed clean tree, the maximal-string inverse-limit statement can be
reproved directly.  Suppose local closed sets agree on all common interval
modules and let

```text
direct_sum_i X_i ->> Y                                        (1.3)
```

be an epimorphism.  Expand each component in the graph-map basis.  Every
graph-map image is an interval module `U` which is a quotient of its source
`X_i`; local closure on a maximal extension of `X_i` therefore selects `U`.
The same `U` is an interval in a maximal extension of `Y`, so overlap
agreement selects it there.  The sum of these images is all of `Y`; local
closure under `Fac(add -)` on the target line selects `Y`.  This proves
global quotient closure and explicitly retains quotients of **direct sums**.

The sink-turn instance contains the load-bearing rule

```text
{M_L,M_R} -> W,                                                (1.4)
```

coming from `M_L direct_sum M_R ->> W`.  Thus neither the ORT local systems
nor the square contraction have silently replaced `Fac(add C)` by
single-module quotients.

The underlying graph is a tree, hence there is no band.  Over an
algebraically closed field the interval unions in (1.2) give all 27
indecomposables.  The same argument applies to the one-arm extension below.

## 2. The four exact six-state `A3` kernels

For an oriented arrow `t->h`, order the six quotient-closed `A2` states by

```text
0, H, T, TM, TH, THM,                                         (2.1)
```

where the letters record `S_h,S_t,M(t->h)`.  Remove the five boundary
modules from an `A3` line and weight only the possible long module.  The four
exact kernels are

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
[0 1 0 0   1 1+q].                                            (2.2)
```

Their ranks are `(2,6,3,2)` over `Q(q)` and at `q=1`.  In particular,
`K_RL` versus `K_LR` reiterates why a six-state invertible gauge is
impossible.  The point of the next section is that the **joint square** has a
much smaller quotient even though no individual turn does.

## 3. The repeated `A3/A2` square

Put

```text
A=be,       B=c^{-1}e,       C=eg,       D=e f^{-1}.             (3.1)
```

These have shapes `RR,LR,RR,RL`, respectively, and all contain the same
middle `A2` on `e`.  The four spanning lines have shapes

```text
T_00=beg: RRR,          T_01=be f^{-1}: RRL,
T_10=c^{-1}eg: LRR,     T_11=c^{-1}e f^{-1}: LRL.                (3.2)
```

For an `A4` word `o`, let

```text
T_o(U,V) = sum q^{|C minus (U union V)|},                        (3.3)
```

where `C` runs over quotient-closed sets on that line with its left and
right full `A3` restrictions equal to `U,V`.  The union of the two boundary
`A3` systems contains nine of the ten interval modules, so every entry of
`T_o` is one of `0,1,q,1+q`.

Choose `U_A,U_B,U_C,U_D` agreeing on their common `A2(e)`.  The internal
square weight is

```text
q^{|(U_A union U_B union U_C union U_D) minus E|}
 T_RRR(U_A,U_C) T_RRL(U_A,U_D)
 T_LRR(U_B,U_C) T_LRL(U_B,U_D),                                (3.4)
```

where `E` is the exposed union of the four outside `A2` restrictions on
`b,c,g,f`.  Summing (3.4) defines

```text
J((E_b,E_c),(E_g,E_f)).                                        (3.5)
```

The two states in either pair agree on the relevant central simple.  There
are 18 possible row pairs and 18 possible column pairs.  Formula (3.4), not
a product of two isolated crossing scalars, is the honest repeated-boundary
tensor.

### Grading audit

If `L` and `R` are the two peripheral cap choices, then every global selected
module is counted in exactly one term of

```text
|E|
+ |L minus E| + |R minus E|
+ |(U_A union U_B union U_C union U_D) minus E|
+ sum_{i,j} |C_ij minus (U_i union U_j)|.                        (3.6)
```

Thus the global profile is exactly the boundary contraction

```text
sum_E q^{|E|} Z_left(E_b,E_c) J(E) Z_right(E_g,E_f).             (3.7)
```

No inverse powers or missing overlap correction occur in (3.7).

## 4. Complete rank-two compression

Write

```text
a=[2],       b=[3],       c_2=1+q^2,       d=[5].                (4.1)
```

For a row state let

```text
s=1_{S_v selected},  m_b=1_{M(b) selected},
m_c=1_{M(c) selected}.                                         (4.2)
```

The 18 rows collapse to five types:

```text
R0: (0,0,0),
R1: (0,1,0) or (1,0,0),
R2: (1,0,1),
R3: (1,1,0),
R4: (1,1,1),                                                (4.3)
```

with multiplicities `4,6,4,2,2`.  On the column side the state on `g` is
washed out entirely, and only three conditions on the incoming `f`-arrow
remain:

```text
X: S_4 absent,
Y: M(f) selected,
Z: S_4 selected and M(f) absent.                                (4.4)
```

Each has multiplicity six.  The complete `18 x 18` matrix is reconstructed
from the following `5 x 3` table:

```text
             X                    Y                         Z
R0           1                    1                         1
R1           b                    a c_2                     a b
R2           b c_2                c_2 d                     c_2 b^2
R3           b^2                  a^2 c_2^2                 a b p_3
R4           b^2 c_2              a c_2^2 d                 a c_2 b p_4,

p_3=q^3+q^2+2q+1,
p_4=q^4+q^3+2q^2+2q+1.                                       (4.5)
```

Equation (0.1) follows entrywise from (4.5).  Thus the 18 columns have 15
duplicate relations and the one additional relation (0.1).  On rows there
are 13 duplicate relations.  If a row type has first two entries `(x,y)`,
then, since

```text
a c_2 - b = [4]-[3] = q^3,                                    (4.6)
```

the three remaining row relations are

```text
q^3 R = (a c_2 x - b y) R0 + (y-x) R1                         (4.7)
```

for `R=R2,R3,R4`.  Equations (0.1) and (4.7) give nullity 16 on
both sides.  The minor on rows `R0,R1` and columns `X,Y` has determinant
`q^3`, so the generic rank is exactly two.  At `q=1` the same minor has
determinant one, proving rank two for the weak count as well.

## 5. Total reversal is square transpose

Label every exposed `A2` state by the normalized order (2.1) relative to its
own tail and head.  Recompute (3.4) after reversing all arrows.  The original
row-label set is then the opposite column-label set, and conversely.  The
five-by-three table (4.5) is carried to its transpose.  Hence every one of
the 324 entries satisfies (0.2).

This finite calculation is a proof, not an invocation of aggregate OP:

1. (2.2) exhausts the quotient-closed choices on every `A3` boundary;
2. (3.3) exhausts the zero/one choice of the unique `A4` internal interval;
3. compatibility on the repeated `A2` is imposed before summation;
4. (4.5) is the resulting complete state table.

The exact certificate independently reconstructs the same table from all
1,776 compatible full-boundary quadruples and checks all 324 transpose
entries.

The two peripheral caps are exchanged by total reversal.  Therefore (3.7)
becomes the scalar identity

```text
L^t J R = R^t J^t L.                                           (5.1)
```

This recovers the full minimal adjacent-crossing profile

```text
[1,8,35,113,298,671,1325,2336,3723,5412,7224,8900,10159,
 10773,10632,9774,8369,6667,4930,3371,2119,1214,626,285,
 111,35,8,1].                                                   (5.2)
```

The value of (5.1) is not being advertised as a new class theorem; the new
content is the repeated-boundary square identity (0.2) and its exact
compression.

## 6. One asymmetric step kills the square gauge

Add `i:3->7`, with no new relation.  In (1.2), replace

```text
ac                 by aci,
c^{-1}eg           by i^{-1}c^{-1}eg,
c^{-1}e f^{-1}     by i^{-1}c^{-1}e f^{-1}.                     (6.1)
```

The lower row boundary is now the full `A4` on `i^{-1}c^{-1}e`; the lower
two cells are `A5` systems.  Its exposed outer boundary is the full `A3` on
`i^{-1}c^{-1}`, so the honest square matrix has shape `72 x 18`.

Exact ORT contraction gives

```text
Q side:       9,504 compatible full-boundary quadruples, rank 2;
Q(A^op) side: 9,024 compatible full-boundary quadruples, rank 3. (6.2)
```

Both ranks persist at `q=1`.  Rank is invariant under transpose and under
invertible changes on either boundary, so (6.2) proves (0.3) and kills the
square-gauge/Yang--Baxter extension in precisely this scope.  In particular,
the balanced rank-two wash is not a stable local state for arbitrary arm
lengths.

After the full `aci` and right-hand caps are restored, the two scalar
contractions nevertheless agree exactly.  The common profile is

```text
[1,9,44,157,456,1135,2493,4925,8869,14704,22613,32448,
 43645,55231,65944,74451,79613,80726,77670,70925,61453,
 50484,39269,28864,19991,12995,7886,4435,2288,1067,440,
 155,44,9,1].                                                   (6.3)
```

This agrees with the independent `GF(2)` Hom-image/joint-kernel computation
in `2026-07-12-0840-codex-adjacent-crossing-boundary-memory.md`, but the new
certificate uses only type-`A` ORT systems and the direct-sum-safe clean-tree
inverse limit.  Thus it is independent of the QPA backend and has the stated
algebraically-closed-field scope.  Since the equality in (6.3) is still a
9,000-state exact expansion rather than a human-compressed family identity,
it should remain recorded as an exact finite certificate, not promoted to a
general adjacent-crossing theorem.

## 7. Research consequence

The correct positive lesson is narrower than “enlarge six states to the
whole `A3`.”  The balanced joint square has a genuine two-dimensional
quotient, and total reversal acts there by transpose.  But an asymmetric
unary extension changes the rank before the cap is attached.  Therefore the
next state must either

1. keep the arm cap and square together until the aggregate cancellation,
   or
2. retain the unsummed forbidden-cover/forced-boundary channels which move
   across the rank-`2`/rank-`3` boundary.

The second option is consistent with the signed-port obstruction in
`2026-07-12-0848-codex-signed-leaf-transfer-and-boolean-boundary.md`.  A
fixed finite invertible gauge on the balanced square is now ruled out as a
general mechanism by (6.2).

## Proposed ledger changes

- Refine row 27/frontier 5 with the proved minimal adjacent-crossing
  **joint-square identity**: the honest `18 x 18` repeated-`A3/A2` tensor has
  rank two, the complete table (4.5), null relation (0.1), and exact
  total-reversal transpose (0.2).
- Record the one-arm asymmetric obstruction: the honest `72 x 18` square
  tensors have ranks `2` and `3`, generically and at `q=1`; hence no
  invertible square gauge extends the balanced identity.
- Add the paired exact ORT certificate for the 27- and 34-indecomposable
  specimens.  Keep the asymmetric graded equality at fixed-scope
  computational/certificate status; do not infer an adjacent-crossing class
  theorem.
