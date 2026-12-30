Date: 2026-07-13 07:36 JST
Agent: codex
Type: proof

# Two branching fans: a conserved connector flux and the first mixed moment

## 0. Outcome

I tested the two-channel proposal suggested by the Euler fan-flux formula in
`2026-07-13-0718-codex-euler-fan-flux-interpretation.md` on the two compulsory
two-branch geometries.  There are two different conclusions.

1.  For the reciprocal branch-as-arm packet, the complete connector-conditioned
    sum is an explicit `2 x 2` matrix.  Reversal does **not** always transpose
    this matrix.  Its transpose defect is, however, an exact zero-total Euler
    flux

    ```text
    Delta=(B-A)t(1+t) [[1,-(1+t)],[t,0]],
    1^T Delta 1=0.                                           (0.1)
    ```

    This proves aggregate reversal invariance for an infinite three-parameter
    family of reciprocal two-fan packets.  The unique five-vertex
    branch-as-arm control is the balanced case `A=B=0`, in which literal
    matrix transposition does hold.  A chiral six-vertex control has `A!=B`
    and refutes literal transposition, while `(0.1)` still proves equality of
    the total profiles.

2.  For the parallel double fan containing hereditary `D_4`, the Boolean
    fan calculation closes exactly in

    ```text
    1, m, binom(m,2), binom(m,3).                            (0.2)
    ```

    Thus composition produces a new third mixed moment, but no fourth moment
    in this geometry.  The first new coupling is the state

    ```text
    |Y|=3, |Z|=2, |Y cap Z|=2.                              (0.3)
    ```

    Summing it gives `3 binom(m,3)`.  Exact forward and reverse closed forms
    agree for every `m`; at `m=3` they reproduce the hereditary `D_4`
    polynomial.

These are genuine aggregate packet identities, not pointwise state maps.  They
do not yet prove OP for every acyclic TQ with exactly two branching meshes:
the selection-only `2 x 2` transpose mechanism is already too small, and a
general composition theorem must retain the signed boundary flux `(0.1)` (or
an equivalent coboundary channel) in addition to accepted/rejected selection.

Throughout, `D` is the deleted set and

```text
F_Q(t)=sum_(Q-good D) t^|D|,
F_S(t)=sum_(S-good D) t^|D|.
```

Equality of these deleted-set polynomials is equivalent to graded OP after
replacing deleted size by kept size.

## 1. Reciprocal branch-as-arm packets

### 1.1 The exact family

Fix disjoint sets `U,V,C` of sizes `u,v,c`.  Use four further vertices

```text
a_0, a_1, b_1, b_2
```

and put

```text
P={a_0,a_1} union U union V union C,
I={b_1,b_2} union U union V union C,

tau(b_1)=a_0,                 tau(b_2)=a_1.                 (1.1)
```

The two meshes are

```text
pred(b_1)={a_1} union U union C,
pred(b_2)={b_1} union V union C.                            (1.2)
```

Equivalently, the arrows are the two fans

```text
a_0 -> x -> b_1       (x in {a_1} union U union C),
a_1 -> y -> b_2       (y in {b_1} union V union C).         (1.3)
```

Thus `a_1 in pred(b_1)` if and only if `b_1 in pred(b_2)`:
the two exceptional fans share the reciprocal pair `(a_1,b_1)`.  Every
common or exclusive ordinary arm in `U union V union C` is
projective-injective.  Translation incidence is immediate from `(1.2)` and
`(1.3)`.  If

```text
u+c>=1,                       v+c>=1,                       (1.4)
```

both meshes branch and the full set is good on both sides.

This is not the earlier PI-middle class: each exceptional middle contains
the non-PI connector `a_1` or `b_1`.

### 1.2 The two exact Horn clauses

All selected vertices in `P` are already old walls.  Hence a selected `b_1`
is covered exactly when

```text
a_1 is selected, or U is nonempty-selected, or C is nonempty-selected.
                                                               (1.5)
```

For `b_2`, a selected arm in `V union C` hits the wall immediately.  If its
only selected predecessor is `b_1`, the next fan layer is

```text
pred_D(b_1)-a_1,
```

and this hits an old wall exactly when a member of `U` is selected.  Thus

```text
b_2 selected implies
  [V nonempty-selected] or [C nonempty-selected]
  or [b_1 selected and U nonempty-selected].                (1.6)
```

There are no other nonprojective vertices.  Reversal gives the literal dual
clauses

```text
a_1 selected implies
  [b_1 selected] or [V nonempty-selected] or [C nonempty-selected],

a_0 selected implies
  [U nonempty-selected] or [C nonempty-selected]
  or [a_1 selected and V nonempty-selected].                (1.7)
```

This proves the reduction without a linear inverse or a realizability input.

### 1.3 Connector matrices and their conserved defect

Put

```text
r=1+t,
A=r^u-1,                    B=r^v-1,                    C_0=r^c-1.
                                                               (1.8)
```

Thus `A`, for example, is the total weight of a nonempty selected subset of
`U`.  Let rows be indexed by the selection bit of `a_1` and columns by the
selection bit of `b_1`.  After summing the three arm groups and the two outer
vertices, `(1.5)`--`(1.6)` give

```text
(M_Q)00 = r(1+A)[1+r(B+C_0+BC_0)],
(M_Q)01 = t r^2(1+B)(A+C_0+AC_0),
(M_Q)10 = t r(1+A)[1+r(B+C_0+BC_0)],
(M_Q)11 = t^2 r[1+rE],                                      (1.9)

E=A+B+C_0+AB+AC_0+BC_0+ABC_0.
```

The reverse clauses `(1.7)` give

```text
(M_S)00 = r(1+B)[1+r(A+C_0+AC_0)],
(M_S)01 = t r(1+B)[1+r(A+C_0+AC_0)],
(M_S)10 = t r^2(1+A)(B+C_0+BC_0),
(M_S)11 = t^2 r[1+rE].                                     (1.10)
```

Direct subtraction, with no expansion in `u,v,c`, yields

```text
M_Q-M_S^T
  =(B-A)t r [[1,-r],[t,0]].                                (1.11)
```

The right side is generally nonzero.  Nevertheless

```text
1^T(M_Q-M_S^T)1=(B-A)t r(1-r+t)=0                          (1.12)
```

because `r=1+t`.  This is the promised Euler boundary flux: it is visible on
individual connector states, but its total divergence vanishes.  Consequently

> **Reciprocal two-fan theorem.**  Every packet `(1.1)`--`(1.4)` has
> `F_Q(t)=F_S(t)`.

Their common polynomial is

```text
F(t)=r { H[1+r(A+B)]
          +r^3[C_0+AB+AC_0+BC_0+ABC_0] },

H=1+t+t^2.                                                  (1.13)
```

The expression is manifestly symmetric in `A,B`, as reversal requires.

### 1.4 Mandatory five-vertex control and the sharp six-vertex failure

The unique connected acyclic binary five-vertex TQ with nonempty meshes,
two branching meshes, and full Q/S coverage (up to topological labeling) is

```text
arrows:
0->1, 0->2, 1->2, 1->3, 2->3, 2->4, 3->4,

tau(3)=0,                      tau(4)=1,
P={0,1,2},                     I={2,3,4}.                   (1.14)
```

Its fans are

```text
(0,{1,2},3),                   (1,{2,3},4),                 (1.15)
```

so it is `(u,v,c)=(0,0,1)`.  Formula `(1.13)` gives

```text
F(t)=1+3t+6t^2+7t^3+4t^4+t^5.                              (1.16)
```

Here `A=B=0`, so `(1.11)` vanishes and the connector matrices really are
transposes.

Literal transposition is sharply false after adding one PI arm only to the
second fan.  The smallest control is

```text
n=6,                       tau(3)=0, tau(5)=1,

0->1, 1->3, 3->5,
0->2, 2->3, 1->2, 2->5,
1->4, 4->5.                                                    (1.17)
```

It is `(u,v,c)=(0,1,1)`, so `A=0`, `B=t`.  If

```text
K=t^3+3t^2+2t+1,                H=1+t+t^2,
```

the exact connector tables are

```text
M_Q=[[rK,          t^2 r^3],
     [t rK,        t^2 rK]],

M_S=[[r^2 H,       t r^2 H],
     [t^2 r^2(t+2),t^2 rK]].                                (1.18)
```

Thus `M_Q!=M_S^T`; their difference is the nonzero instance of `(1.11)`.
The four entries still sum to zero, and both total polynomials are

```text
1+4t+10t^2+15t^3+13t^4+6t^5+t^6.                          (1.19)
```

This refutes a proof which remembers only a transpose-symmetric selection
matrix.  The signed flux channel in `(1.11)` is load-bearing.

## 2. The parallel double-fan family and hereditary D4

### 2.1 Definition

For `m>=2`, take vertices

```text
p_0, p_1,...,p_m, y_1,...,y_m, b, z_1,...,z_m, i_0
```

with one rail for each `j`:

```text
p_j -> p_0 -> y_j -> b -> z_j -> i_0.                      (2.1)
```

Put

```text
tau(y_j)=p_j,           tau(b)=p_0,
tau(z_j)=y_j,           tau(i_0)=b.                         (2.2)
```

Then

```text
P={p_0,p_1,...,p_m},              I={z_1,...,z_m,i_0},       (2.3)
```

and the only branching meshes are

```text
pred(b)={y_1,...,y_m},             pred(i_0)={z_1,...,z_m}.
                                                               (2.4)
```

This is a finite acyclic exact multiplicity-free marked TQ.  At `m=3`, after
relabeling, `(2.1)`--`(2.4)` are exactly the recorded hereditary source-star
`D_4` AR quiver.

### 2.2 Forward conditions and the new mixed moment

The `p_j` are independent old walls and contribute `r^m`.  If `p_0` is not
selected, every later selected nonprojective vertex fails.  Suppose `p_0` is
selected and write

```text
Y={j:y_j selected},        Z={j:z_j selected},
k=|Y|,                     ell=|Z|,           h=|Y cap Z|.
```

The factor ladders give, successively:

```text
b is eligible                 iff k>=2;

z_j is eligible               iff b is selected and k-1_(j in Y)>=2;

i_0 is eligible               iff ell>=2 and
                                  (ell-1)(k-1)>h.             (2.5)
```

For the last clause, after the first two layers the coefficient reaching the
old wall `p_0` is exactly

```text
(ell-1)(k-1)-h.                                         (2.6)
```

All intermediate coefficients are nonnegative once `ell>=2`, so strict
positivity of `(2.6)` is both necessary and sufficient.

When `k=2`, eligible `Z` lie in the complement of `Y`, and `i_0` is eligible
exactly for `ell>=2`.  When `k>=3`, every `z_j` is eligible.  In that range
`i_0` fails only for

```text
ell=0 or 1,
or (k,ell,h)=(3,2,2).                                     (2.7)
```

The last state is the first genuinely mixed two-fan coupling.  For fixed
three-element `Y` it has three choices of `Z`; after summing `Y`, its
coefficient is `3 binom(m,3)`.  This is why the moment basis grows from the
one-fan second moments to the third moment, but not to a fourth moment here.

### 2.3 Exact forward closed form

Put

```text
M=r^m,        c_2=binom(m,2),        c_3=binom(m,3),

B_2=1+t r^(m-2)+t^2[r^(m-2)-1-(m-2)t],
B  =1+t M+t^2[M-1-mt].                                    (2.8)
```

Summing `(2.5)` by `k` gives

```text
F_Q=
M { 1+t[1+mt+c_2 t^2 B_2
           +(M-1-mt-c_2t^2)B
           -3c_3t^7] }.                                   (2.9)
```

The final term is exactly the mixed exception `(2.7)`; including the outer
selected-root weight, its contribution to `F_Q` is `-3c_3 M t^8`.

### 2.4 Reverse sum and equality

On the reverse side, first choose `Z`.  The old wall `i_0` is free and gives
the outside factor `r`.  If `ell=|Z|`, the exact reverse conditions are

```text
b is eligible             iff ell>=1;
y_j is eligible           iff ell-1_(j in Z)>=1;

p_0 is eligible           iff k>=3,
                          or [k=2 and Z is not a subset of Y];

p_j is eligible after p_0 iff k-1_(j in Y)>=3,
                          or [k-1_(j in Y)=2
                              and Z is not a subset of Y-{j}].              (2.10)
```

These are obtained by the same three positive-part layers as `(2.5)`, now
read from the injective wall.

Define

```text
S_0=mt M/r+(M-1-mt)M,

S_2=c_2t^2(M-r^2)M/r^2,

S_3=c_3t^3[(M-r^3)M+3t^2M/r+t^3M],                        (2.11)

E=M-1-mt-c_2t^2-c_3t^3,
J=mtM/r-mt-2c_2t^2-3c_3t^3,
S_4=M[(M-1)E-tJ].                                         (2.12)
```

Here `S_0` counts the states with `p_0` absent; `S_2,S_3` are the exceptional
`k=2,3` layers of `(2.10)`; and `S_4` sums `k>=4`.  The two binomial identities

```text
sum_(k>=4) binom(m,k)t^k=E,

sum_(k>=4) k binom(m,k)t^k=J                              (2.13)
```

explain why no higher moment survives.  The reverse polynomial is

```text
F_S=r[M+tS_0+t^2(S_2+S_3+S_4)].                           (2.14)
```

Substitute `(2.8)` and `(2.11)`--`(2.12)`, use

```text
c_2=m(m-1)/2,                 c_3=m(m-1)(m-2)/6,
r=1+t,                                                        (2.15)
```

and collect the coefficients of `M^3,M^2,M,1`.  The difference between
`(2.9)` and `(2.14)` is identically zero in each coefficient.  Hence:

> **Parallel double-fan theorem.**  For every `m>=2`, the marked translation
> quiver `(2.1)`--`(2.4)` satisfies `F_Q(t)=F_S(t)`.

This proof uses only the zeroth through third binomial identities in
`(2.13)`.  It is an exact two-fan moment proof, not a bounded enumeration.

### 2.5 Mandatory hereditary D4 control

For `m=3`, formula `(2.9)` gives

```text
F_Q(t)=F_S(t)=
1+4t+9t^2+16t^3+23t^4+28t^5+30t^6
 +28t^7+23t^8+16t^9+9t^10+4t^11+t^12.                    (2.16)
```

The recorded hereditary `D_4` labels are

```text
p_0=0,       {p_j}={1,2,3},       {y_j}={9,10,11},
b=8,         {z_j}={5,6,7},       i_0=4.                  (2.17)
```

Thus `(2.16)` is exactly the audited `192`-state hereditary profile.  More
importantly for the present route, `(2.5)`--`(2.7)` display the two-fan Euler
coupling responsible for it.

## 3. What closes, and what still does not

The one-fan rejected correction uses moments through order two.  In the two
compulsory interactions above:

```text
reciprocal branch-as-arm:   a signed 2 x 2 boundary flux survives,
parallel D4 fan:            one third mixed moment survives.
```

The expected fourth moment does not occur in either control.  This is useful
but is not a universal two-branch theorem.  Equation `(1.18)` proves that the
naive statement

```text
each connector-conditioned accepted matrix is transposed by reversal
```

is false.  The repaired state space must contain a signed flux/coboundary
channel whose boundary is `(1.11)`.  A plausible next composition law is
therefore not `T_op=T^T`, but

```text
T_op=T^T + boundary(flux),                                 (3.1)
```

with the boundary terms telescoping after complete contraction.  The
parallel calculation shows that the first nonlinear multiplication of those
channels is controlled by the mixed state `(2.7)`.

As diagnostics only, I independently enumerated the positive-part ladders for
the reciprocal controls and for the parallel family through `m=5`; they agree
with `(1.13)` and `(2.9)`--`(2.14)` on both sides.  No computation is proof
input, and no permanent computational scope is claimed here.

## Proposed ledger changes

None without owner instruction.  The two displayed packet families and their
aggregate identities are proved/agent.  OP for arbitrary TQs or AR quivers
with two branching meshes, and general OP, remain open.
