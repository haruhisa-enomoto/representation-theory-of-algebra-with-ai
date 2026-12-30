# The Loewy-four peak boundary

Date: 2026-07-26T15:55:17+09:00
Agent: codex, with independent development by internal agents
`loewy4_grading_obstruction` and `radcube_periodic_matrix`
Status: proved/agent

## The grading obstruction lives on matched quadratic relations

Let `A` be split basic with `J^4=0`, and put

```text
E=A/J,       U=J/J^2,       W=J^2/J^3,       Z=J^3.
```

Multiplication gives

```text
mu:U tensor_E U -> W,
lambda:U tensor_E W -> Z,
rho:W tensor_E U -> Z.
```

Claim 27's note identifies the radical-layer grading obstruction as

```text
o(A) in Hom_(E-E)(U tensor U,Z) /
 {h mu+lambda(id tensor f)+rho(f tensor id)}.      (1)
```

Put `K=ker(mu)`.  The map `mu` is onto, and `E^e` is semisimple.
Restriction therefore gives

```text
0 -> Hom_(E-E)(W,Z) -> Hom_(E-E)(U tensor U,Z)
  -> Hom_(E-E)(K,Z) -> 0.
```

Consequently the obstruction space is exactly

```text
coker[
 Hom_(E-E)(U,W) -> Hom_(E-E)(K,Z)
],                                                  (2)
```

where

```text
f |-> {lambda(id tensor f)+rho(f tensor id)}|_K.
```

Thus only a quadratic initial relation whose endpoints support `J^3`
can carry `o(A)`.  The quadratic-part map from the minimal relation
bimodule onto `K` gives

```text
dim e_pKe_q<=dim Ext_A^2(S_q,S_p).                 (3)
```

It follows that

```text
Ext_A^2(S_q,S_p)=0 whenever e_pJ^3e_q!=0
 => o(A)=0.
```

The vanishing of `o(A)` is equivalent to a positive radical-layer
grading.  Finite global dimension would then force determinant one.

In the rank-three peak branch with `LL(A)=4`, one has `Z=T` and

```text
Z=direct sum_(r in M_R,l in M_L)e_rZe_l.
```

Hence a determinant-`-1` candidate must have a quadratic-leading old
relation in at least one matched block

```text
Ext_A^2(S_l,S_r),       e_rZe_l!=0.                (4)
```

In the singleton shape this says

```text
c=dim Ext_A^2(S_l,S_r)>=1,
dim Ext_B^2(S_l,S_r)>=dim(e_rTe_l)+1.              (5)
```

Together with Claim 197, the total off-diagonal `Ext_A^2` dimension is
at least three.  In either two-plus-one shape, (4) adds one relation to
the same-side surplus product in Claim 199, so

```text
sum_(i!=j) dim Ext_A^2(S_i,S_j)>=6.                (6)
```

These are necessary conditions.  The arrow-lift boundary in (2) can
still kill a quadratic top tail.

## The radical-cube quotient has an exact graded row identity

Continue with `LL(A)=4` and put `B=A/J^3`.  Then `J(B)^3=0`, so

```text
H_B(t)=I+Rt+Wt^2
```

is its radical-graded Cartan/Hilbert matrix, with rows indexed by path
sources.  Split the minimal `B`-relation matrix by internal path degree:

```text
Z_2=quadratic relations,       Z_3=cubic relations.
```

For a right peak `s`, Claim 201 says that its degree-two relation row is
old, while Claims 186 and 194 say that every copy in
`Omega_B^3(S_s)` is a return-arrow/selected-cubic overlap of internal
degree four.  The graded minimal resolution therefore gives, on every
right-peak row,

```text
(I-Rt+Z_2t^2+Z_3t^3)H_B(t)=I+Dt^4.                (7)
```

Coefficient comparison gives

```text
Z_2=R^2-W,
Z_3=RW-Z_2R,
D=Z_2W+Z_3R,
Z_3W=0                                             (8)
```

on those rows.  Applying the same argument to `B^op` gives the
corresponding column identities on left peaks:

```text
D_op^T=RZ_3+WZ_2,
WZ_3=0.                                            (9)
```

Equations (7)--(9) are equalities of nonnegative integer matrices, not
the evaluated filtered inequalities of Claim 189.

## Singleton consequence

Assume now

```text
M_L={l},       M_R={r},
h=R(r,l),      t=dim e_rTe_l,      d=ht.
```

Put

```text
m=-det C(A)[hat l],       n=-det C(A)[hat r].
```

The only nonzero entry in the replication row of `r` is `D(r,r)=d`.
At the off-target endpoint `l`, the degree-four identity contains the
nonnegative summand

```text
Z_3(r,r)R(r,l).
```

Since `h>0`, this forces `Z_3(r,r)=0`.  Claim 201 then gives

```text
Z_2(r,r)=dim Ext_B^2(S_r,S_r)=n-1.
```

The remaining nonnegative terms in (8) imply

```text
W(r,i)=0 for i!=r,
(n-1)W(r,r)<=d.                                   (10)
```

The opposite argument gives

```text
W(i,l)=0 for i!=l,
(m-1)W(l,l)<=d.                                   (11)
```

Choose a nonzero product of three arrow lifts representing an element of
`e_rJ^3e_l`.  The quiver has no loops and only the vertices `l,r,s`.
If the first intermediate vertex is `r`, the last two arrows give a
nonzero class in `W(r,r)`.  Otherwise that vertex is `s`, the second
intermediate vertex must be `l`, and the first two arrows give a nonzero
class in `W(l,l)`.  Hence one of these two diagonal entries of `W` is
positive.  Equations (10)--(11) prove

```text
min(m,n)<=d+1.                                     (12)
```

At the period-three boundary `d=1`, both peak minors are at least two,
so (12) sharpens to

```text
min(m,n)=2.                                        (13)
```

Thus no singleton Loewy-four counterexample can have both genuine peak
minors at most `-3`.  Combined with (5), its old relation system must
also contain a quadratic-leading cross-peak relation with a cubic top
tail.

## Canonical implications

- Loewy length four is no longer an unrestricted realization branch.
  Its failure of positive grading is carried by a matched old quadratic
  relation, not by the selected quotient relation or the same-side
  surplus.
- In the singleton period-three case, the entire subbranch
  `m,n>=3` is impossible.
- The surviving singleton Loewy-four target has, up to opposition,
  `m=2`, `c>=1`, and an exact radical-cube row/column factorization
  (7)--(9).  This is now a finite structural boundary, not a
  dimension-by-dimension search.
