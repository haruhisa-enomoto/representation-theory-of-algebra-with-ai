Date: 2026-07-13 15:33 JST
Agent: codex
Type: proof

# Independent audit: the serial double fork is a two-channel leaf-rotation skein

## 0. Verdict

Let `A_r` be the split gentle algebra, over an algebraically closed field,
with arrows

```text
2 -> v -> 3 -> x_1 -> ... -> x_r,
     v -> w,
4 -> w -> 5,
```

and relations

```text
(2 -> v -> 3)=0,                 (4 -> w -> 5)=0.       (0.1)
```

Here `r>=0`; for `r=0` the first displayed arm ends at `3`.  I independently
audited the proposed formula and the opposite-side bookkeeping.  The result is

```text
R_Q(A_r;q)=R_Q(A_r^op;q)
 =[r+5]!_q ([6]_q[r+5]_q+q^4)
 =[r+5]!_q ([5]_q[r+6]_q+q^4[r+1]_q).                  (0.2)
```

Thus this is an unbounded graded-OP family.  Its number of indecomposables is

```text
N_r=(r^2+11r+38)/2,                                      (0.3)
```

the degree of `(0.2)`.  At `q=1` the number of quotient-closed
subcategories is

```text
(r+5)!(6r+31).                                           (0.4)
```

The proof is not an extrapolation from the checks at `r<=3`.  Its structural
identity is the leaf-rotation skein

```text
q R_Q(A_r;q)=P_4(r;q)-P_3(r;q),                          (0.5)
```

where `P_e(r;q)` is the proved two-walk profile with an `e`-vertex overlap
and exterior arm lengths `1,r+1`.  Hence

```text
P_3(r;q)=[5]_q[r+5]!_q,
P_4(r;q)=[6]_q[r+6]!_q.                                 (0.6)
```

The load-bearing point is an **open boundary-tensor identity**.  It must not
be replaced by the false assertion that smoothing works after conditioning
on the two full `A_3` row states.

## 1. The direct-sum-safe four-line model

The four maximal strings are

```text
W_00=2-v-w-5,                     W_01=2-v-w-4,
W_10=x_r-...-x_1-3-v-w-5,        W_11=x_r-...-x_1-3-v-w-4.   (1.1)
```

Their orientation words, in the displayed path orders, are

```text
RRR, RRL, L^(r+1)RR, L^(r+1)RL.                           (1.2)
```

Every indecomposable is an interval on at least one of these lines.  A
compatible tuple of quotient-closed type-A line states gives an actual
quotient-closed subcategory of `mod A_r`, including quotients of arbitrary
direct sums.  Indeed, expand a map from a direct sum of string intervals in
the graph-map basis.  Each component image is an interval quotient on a
maximal source line and is therefore selected there.  Overlap compatibility
selects the same image on a maximal target line.  If the sum of the images is
the target, quotient closure on that target line selects the target.  Thus the
four-line inverse limit is the genuine `Fac(add -)` closure system.

This also gives `(0.3)`: inclusion-exclusion on the four interval families
gives

```text
N_r=5+(r+4)(r+7)/2=(r^2+11r+38)/2.                       (1.3)
```

## 2. The finite local operator

Expose the two outside `A_2` states at each fork and retain the common
central `A_2` state on `v->w` until the four cells have been contracted.
On the short right fork, the 18 compatible boundary pairs collapse to three
column channels:

```text
X: S_4 absent,
Y: M(4->w) selected,
Z: S_4 selected but M(4->w) absent.                       (2.1)
```

For every exposed state on the other side, the exact four-cell operator
satisfies

```text
q^2 J_Z+[2]_q J_X-[3]_q J_Y=0.                           (2.2)
```

Closing the short fork by its ordinary grading vector gives channel weights

```text
[3]!_q (1,q^2,q)                                         (2.3)
```

on `(X,Y,Z)`.  These are identities of boundary operators, not only identities
after total contraction.

For completeness, I recomputed the finite table from the four six-state
type-A kernels.  Put

```text
a=[2]_q,       b=[3]_q,       c=1+q^2,       d=[5]_q.
```

The 18 opposite-side boundary states have five types, of multiplicities
`4,6,4,2,2`, and the complete three-channel table is

```text
             X             Y                 Z
R0           1             1                 1
R1           b             ac                ab
R2           bc            cd                cb^2
R3           b^2           a^2c^2            ab p_3
R4           b^2c          ac^2d             acb p_4,     (2.4)

p_3=q^3+q^2+2q+1,
p_4=q^4+q^3+2q^2+2q+1.
```

Equation `(2.2)` follows in each row.  This independently reproduces the
rank-two local quotient without assuming the desired profile.

## 3. The two smoothing channels

There are two exact open resolutions of `(2.4)`.

### 3.1 The deletion channel

In channel `X`, quotient closure and the absence of `S_4` exclude every
interval using the leaf `4`: each such interval has `S_4` as a quotient.
What remains is precisely the two-walk system on the two lines ending in
`5`; their common overlap is `v-w-5`, of size three.  The six duplicate
short-boundary states have total weight `[3]!_q`.  Consequently, as an open
tensor on the other fork,

```text
[3]!_q J_X=T_3.                                           (3.1)
```

### 3.2 The leaf-rotation channel

Replace the short zero fork by a common two-vertex continuation

```text
v -> w -> 5 -> u.                                         (3.2)
```

Thus the two opposite-side rows are extended by the common suffix `(5,u)`;
they now meet in the four-vertex overlap `(v,w,5,u)`.  Let the resulting
open two-walk tensor be `T_4`.

The finite boundary calculation gives, entrywise on all 18 compatible
outside `A_2` pairs,

```text
[4]!_q J_Y=T_4.                                           (3.3)
```

This is the exact effective-height-five statement.  It is stronger than the
equality of its total moments.  Dividing the five `T_4` entry classes by
`[4]!_q` gives respectively

```text
1, ac, cd, a^2c^2, ac^2d,                                (3.4)
```

which is exactly the `Y` column of `(2.4)`, with multiplicities
`4,6,4,2,2`.  I also reran the direct ORT construction after one and two
serial extensions: `(3.3)` held on all `72` and `360` exposed boundary
states.  Those bounded runs are controls; the unbounded step is the operator
composition below.

### 3.3 Why arbitrary serial prefixes compose

The distinction between exposed and full row states matters.  If one fixes
the two full `A_3` row states before summing the one-vertex extensions hidden
inside the square, `(3.3)` is false.  The correct local object is the
boundary operator `(2.4)`, indexed by the six quotient-closed states of each
exposed `A_2`.

In the ORT conditional-sorting model these six states are the six relative
orders of the three boundary wires.  The four six-state kernels compute the
complete local sorting tile for every incoming boundary order; hence
`(2.2)`, `(3.1)`, and `(3.3)` are identities of the weighted local operators,
not identities at one chosen carrier.

Adjoining a serial vertex outside the exposed boundary inserts one new
pseudoline into the same type-A sorting network.  Its crossings with all old
pseudolines are exactly the new interval roots.  In particular, crossings
with wires on the far side of the exposed `A_2` are the new **spanning
intervals**; they are included in the insertion operator and have not been
discarded as though the line were a categorical fiber product of two shorter
lines.  Conditional-comparator composition is associative.  Precomposing
the two equal local operators with this full insertion operator therefore
preserves `(3.1)` and `(3.3)`.  Repeating the insertion proves the identities
for every `r`.

Equivalently, this is the terminal parabolic insertion argument: delete the
new exterior wire, retain its complete crossing train, and standardize the
old wires.  The local identity holds for every carrier presented to the
train, so all commutations and the possible three-wire braid tiles act on
both sides in the same way.  No generic pointwise equality of the two full
row restrictions is asserted.

This argument also permits arbitrary orientations strictly internal to the
added serial prefix, while holding its attachment arrow at the original fork
fixed.  Formula `(0.2)` only needs the equioriented instance displayed in
Section 0.

## 4. The skein and the closed formula

Let `X_r,Y_r,Z_r` denote the three channel moments after contracting the
possibly extended opposite boundary.  Equations `(2.2)--(2.3)` give

```text
R_Q(A_r;q)=[3]!_q(X_r+q^2Y_r+qZ_r).
```

Multiplying by `q` and using `(2.2)`, together with
`q-[2]=-1` and `q^3+[3]=[4]`, gives

```text
qR_Q(A_r;q)
 =[3]!_q([4]_qY_r-X_r)
 =P_4(r;q)-P_3(r;q).                                      (4.1)
```

The arbitrary-overlap two-walk theorem applies to both resolutions and gives
`(0.6)`.  Hence

```text
qR_Q(A_r;q)=[6]_q[r+6]!_q-[5]_q[r+5]!_q.                 (4.2)
```

Using

```text
([6]_q[r+6]_q-[5]_q)/q=[6]_q[r+5]_q+q^4                (4.3)
```

proves the first expression in `(0.2)`.  The elementary identity

```text
[6][r+5]+q^4=[5][r+6]+q^4[r+1]                          (4.4)
```

gives the second.

## 5. Literal opposite and four arm positions

At `r=0`, normalize each exposed `A_2` state relative to its own arrow tail
and head.  The independently proved minimal-square identity is

```text
J_(A_0^op)(column,row)=J_(A_0)(row,column).               (5.1)
```

Thus total reversal transposes the complete open operator `(2.4)`.  It also
transposes `(2.2)`, `(3.1)`, and `(3.3)`.  Under the explicit base
isomorphism `A_0^op isomorphic to A_0`, the serial extension of the outgoing
`v`-arm becomes the serial extension of the incoming arm at the other fork.
It is therefore attached on the transposed boundary.  The transpose of the
same deletion/smoothing identities gives the same `P_3,P_4` and hence the
same scalar `(4.2)`.  This proves the literal opposite equality in `(0.2)`;
it does not look for a false null relation in the unrearranged rank-three
opposite tensor.

The same argument is position-covariant.  If one of the two arms at the
first fork is lengthened, use `(3.1)--(3.3)` at the unextended second fork;
if one of the two arms at the second fork is lengthened, use the transposed
identities at the first.  Therefore the formula holds for an equioriented
serial extension of **any one of the four exterior arms**, with the two core
zero relations and central arrow fixed.  This is exactly the scope needed
for the literal opposite of the family in Section 0.  I do not infer a
multi-arm theorem: simultaneous extensions at both forks would require a
separate composability audit.

## 6. Computational controls and status

The exact ORT contraction gives `(0.2)` for `0<=r<=3`; the direct and literal
opposite compatible-tuple counts differ once `r>0`, but the profiles agree.
For `r=2`, extending any one of the four exterior arms gives the same
32-indecomposable profile and total `216720`.  These checks support the
boundary bookkeeping but are not used to interpolate the theorem.

The proof uses ORT for hereditary type-A line systems, so its stated field
scope is algebraically closed.  The graph-map argument in Section 1 supplies
the direct-sum closure audit.  The only pre-existing class input is the
proved arbitrary-overlap two-walk formula used in `(0.6)`; the square skein
itself is the independent finite operator calculation `(2.2)--(3.3)`.

## Proposed ledger changes

None without owner instruction.  If later recorded, add the serial
double-fork family `(0.1)--(0.2)` as `proved/agent`, including literal
opposite and the four one-arm positions.  Cite the two-channel open-tensor
identities `(3.1)--(3.3)` and keep simultaneous multi-arm extensions open.
