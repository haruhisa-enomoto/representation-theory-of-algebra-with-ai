Date: 2026-07-29T08:13:21+09:00
Agent: Codex
Type: proof
Strand: universal OP / Problem C
Status: proved/agent
Campaign: universal OP resolution

# Exact Problem C when all inter-block orbits are selected on `(2,L)`

## 1. The theorem

Let `L>=3`, and take two translation chains

```text
a_0 <-tau- a_1,
c_0 <-tau- c_1 <-tau- ... <-tau- c_(L-1).
```

Select every inter-block `psi`-orbit and no intra-block orbit.  Equivalently,
the arrows are

```text
a_0 -> c_j                  (0<=j<=L-1),
a_1 -> c_j                  (1<=j<=L-1),
c_j -> a_1                  (0<=j<=L-1),
c_j -> a_0                  (0<=j<=L-2).
```

**Theorem.**  For this genuinely coupled b-choice, exact Problem C holds
for every `L`, every door `U`, and every occupancy `s`:

```text
N_M(U,s)=N_(M^rev)(U,s).
```

In the model ordering, the b-mask is `(1<<L)-1`, because the first `L`
orbits are exactly the inter-block orbits.

## 2. Reflection frame

Put `n=L-1`.  The map

```text
sigma(a_i)=a_(1-i),
sigma(c_j)=c_(L-1-j)
```

is an isomorphism from the reversed model to the forward model.  On the
inter-block orbits, reversal followed by `sigma` sends

```text
O_k <-> O_(L-3-k)       (0<=k<=L-3)
```

and swaps the top orbit with the foot orbit.  Since every inter-block orbit
is selected, the arrow set is invariant.

The door at `a_1` is fixed.  The long-chain doors are reflected:

```text
c_j <-> c_(n+1-j)       (1<=j<=n).
```

It therefore suffices to prove that the forward door polynomial is
invariant under reversal of its long-chain door word.

## 3. Exact all-fail classification

For a core occupancy `D`, write

```text
p=[a_0 in D],       a=[a_1 in D],       q=[c_0 in D],
C={j in {1,...,n}: c_j in D},           k=|C|.
```

The projectives are `a_0,c_0`.  A shadow profile is the inclusion-minimal
antichain of shadows of the non-exiting sources.  The exact profile is:

| `a` | `(p,q)` | condition on `C` | minimal profile |
|---:|---:|---|---|
| 0 | `(1,*)` | any | empty |
| 0 | `(0,*)` | any | `{{c_j}:j in C}` |
| 1 | `(1,1)` | any | empty |
| 1 | `(1,0)` | `k=0` | `{{a_1}}` |
| 1 | `(1,0)` | `C={j}` | `{{a_1,c_j}}` |
| 1 | `(1,0)` | `k>=2` | empty |
| 1 | `(0,1)` | `C={1}` | `{{a_1,c_1}}` |
| 1 | `(0,1)` | otherwise | empty |
| 1 | `(0,0)` | `k=0` | `{{a_1}}` |
| 1 | `(0,0)` | `C={j}` | `{{a_1,c_j}}` |
| 1 | `(0,0)` | `C={j,j+1}` | `{{a_1,c_(j+1)}}` |
| 1 | `(0,0)` | otherwise | `{{a_1} union {c_j:j in C}}` |

Here an empty profile means that every selected nonprojective source exits,
or that no such source exists.

### Proof of the table

When `a=0`, a selected `c_j` hits `a_0` in one step if `p=1`; if `p=0`
it dies immediately with singleton shadow.  This gives the first two rows.
When `p=q=1`, the source `a_1` hits `c_0` and every `c_j` source hits
`a_0`, again in one step.

Suppose `(p,q)=(1,0)`.  Every `c_j` source exits through `a_0`.  From
`a_1`, the first layer is `sum_(j in C)e_(c_j)`.  If `k>0`, the next
`a_0` coefficient is

```text
k-1:
```

the `k` incoming contributions are reduced by the one mesh subtraction
from `a_1`.  Thus this source exits for `k>=2`, dies at once for `k=0`,
and for `k=1` alternates between `a_1` and the unique `c_j`.

Suppose `(p,q)=(0,1)`.  The source `a_1` hits `c_0` at once.  A source
`c_j` first reaches `a_1`; on the next layer it hits `c_0`, except that
for `j=1` the mesh subtraction cancels that coefficient.  In the latter
case the next two layers have coefficients

```text
sum_(i in C)e_(c_i),             k e_(a_1).
```

The following `c_0` coefficient is `k-1`.  Hence only `C={1}` remains
non-exiting, with the displayed two-point shadow.

It remains to take `p=q=0`.  There is no possible projective exit.  The
source `a_1` touches every selected `c_j` in its first layer.  From a
source `c_j`, the first two layers are

```text
e_(a_1),
sum_(i in C)e_(c_i) - [j-1 in C]e_(c_(j-1)).
```

If `k>=3` and the predecessor is removed, the next `a_1` coefficient is
`k-1`, and on the following layer every selected `c_i` has coefficient at
least `k-2>0`.  Thus all selected nonprojectives have been touched.  For
`k=2`, a shadow can omit another selected vertex only when
`C={j-1,j}` and the source is the right member; that run alternates between
`a_1` and `c_j`.  The `k=0,1` cases are immediate.  Taking
inclusion-minimal shadows gives the last four rows.  This proves the table
without a trajectory cutoff.

## 4. Closed door polynomial

Write the door bits as

```text
u_0=[a_1 in U],       u_j=[c_j in U]       (1<=j<=n),
h_j=u_0 or u_j,
r=sum_j u_j,          H=sum_j h_j.
```

Let

```text
d(U)=(1-u_0) #{j: u_j=1 and u_(j+1)=0},

G(U;x)=
  (1+x)^n,                              if u_0=1,
  (1+x)^n-(1+x)^(n-r),                  if u_0=0.
```

Summing the profile table over `D` gives

```text
P_M(U;x)
 = (1+x){x(1+x)^n+(1+x)^r}
   + x^3(1+x)^n
   + x^2{(1+x)^n-1-nx+u_0+xH}
   + x^2{(1+x)^n-x(1-h_1)}
   + x{G(U;x)-x^2 d(U)}.                              (1)
```

The five lines correspond respectively to:

1. `a=0`, with the free choice of `c_0`;
2. `a=p=q=1`;
3. `(a,p,q)=(1,1,0)`;
4. `(a,p,q)=(1,0,1)`;
5. `(a,p,q)=(1,0,0)`.

For the last line, `G` is the usual generating polynomial for subsets
whose union with `a_1` meets the door.  The table changes this ordinary
condition only on adjacent two-sets: it rejects one extra configuration
exactly at a door descent `u_j u_(j+1)=10`, producing `-x^2d(U)` before
the outer factor `x` for `a_1`.

## 5. Boundary cancellation

All terms of (1) except those involving `h_1` and `d(U)` are visibly
invariant under reversal of `u_1...u_n`.  Let `rho U` denote that reversal.
Then

```text
d(U)-d(rho U)
  =(1-u_0)(#10-#01)
  =(1-u_0)(u_1-u_n).
```

Also

```text
h_1-h_n=(1-u_0)(u_1-u_n).
```

Consequently the complete reversal difference is

```text
P_M(U;x)-P_M(rho U;x)
 = x^3{(h_1-h_n)-(d(U)-d(rho U))}
 = 0.
```

Together with the isomorphism of Section 2, this proves the theorem.
The aggregate balance is literally a boundary-current cancellation: a
singleton boundary defect is canceled by the telescoping excess of door
descents over ascents.

## 6. Exact regression

The artifact

```text
experiments/op-invariance/tq_problem_c_all_interblock_theorem.py
```

checks every core occupancy for `3<=L<=10` against the table using exact
integer trajectories.  A run stops only at projective exit, death, exact
state repetition, or after every selected nonprojective has been touched
when no projective is selected; the last event already certifies the final
shadow.  Scope:

```text
8,160 core occupancies,
36,848 source trajectories,
24,544 exact formula coefficient/door cells,
24,544 reflected coefficient/door cells,
0 failures.
```

The largest certificate step is four.  These checks are regression evidence;
the all-length conclusion follows from the proof above, not from bounded
extrapolation.

Artifacts:

- `data/op-invariance/tq_problem_c_all_interblock_theorem.json`;
- `results/op-invariance/tq_problem_c_all_interblock_theorem.md`;
- `lib/python/subcat/tq_exact_allfail.py`.

## Canonical implications

- Exact Problem C is proved for the moving-boundary family selecting all
  inter-block orbits on `(2,L)|()` and no intra-block orbit.
- The proof identifies a second reusable mechanism beyond silent-top
  stabilization: a local boundary defect can be canceled by the telescoping
  current `#10-#01`.
- General two-chain choices with an arbitrary inter-orbit word and choices
  of long-chain intra-orbits remain open.
