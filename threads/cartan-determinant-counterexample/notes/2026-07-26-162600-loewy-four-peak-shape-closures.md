# Loewy-four peak-shape closures

Date: 2026-07-26T16:26:00+09:00
Agent: codex, with independent proofs and audit by internal agents
`singleton_m2_matrix`, `singleton_m2_realization`, and
`two_plus_one_loewy4`
Status: proved/agent

## Statement

Let `A` be split basic with exactly three simple modules and

```text
gldim(A)<=3,       det C(A)=-1,       J(A)^4=0!=J(A)^3.
```

Assume that `A` lies in the strongly connected genuine-peak branch of
Claims 181 and 186: the nonempty left- and right-projective Loewy-maximum
sets `M_L,M_R` are disjoint and every peak complementary minor is at most
`-2`.  Then no such algebra exists.  Equivalently, every counterexample
in this genuine rank-three peak branch has Loewy length at least five.

Throughout, matrices use the source-by-target convention.  Thus
`R(i,j)` counts arrows `i->j`, while the Peirce block `e_jJ^q e_i`
consists of paths from `i` to `j`.

## The singleton shape at arbitrary replication

Let

```text
M_R={r},       M_L={l},       s=the third vertex,
h=R(r,l)>0,       t=dim(e_rJ^3e_l)>0.
```

Put

```text
m=-det C(A)[hat l],       n=-det C(A)[hat r].
```

Both `m,n` are at least two.  No assumption is made on the replication
factor `ht`.

Order the vertices `(r,l,s)` and write

```text
R=[[0,h,a],
   [b,0,c],
   [p,e,0]].
```

For `B=A/J^3`, write `W=J(B)^2` in the radical-graded Cartan matrix.
The row and opposite-column consequences of Claim 206 give

```text
W=[[rho,0,0],
   [x,lambda,y],
   [z,0,w]].                                        (1)
```

Let `Z_2,Z_3` be the quadratic and cubic minimal-relation matrices of
`B`.  Arrow multiplication onto `J(B)^2` and the exact right-peak
resolution give

```text
Z_2=R^2-W,
Z_3=RW-Z_2R,
D=Z_2W+Z_3R                                       (2)
```

on the complete row `r`, with

```text
D(r,-)=(ht,0,0),
Z_3(r,r)=0,
Z_2(r,r)=n-1.                                      (3)
```

The opposite left-peak identity gives, on the complete column `l`,

```text
Z_3=WR-RZ_2,
D_op^T=RZ_3+WZ_2,
D_op^T(-,l)=(0,ht,0)^T,
Z_3(l,l)=0,
Z_2(l,l)=m-1.                                     (4)
```

All entries are nonnegative integers.  The diagonal degree-two
coefficients are

```text
rho=hb+ap-(n-1),
lambda=hb+ce-(m-1).                               (5)
```

Both cubic identities give

```text
kappa=hb-(m+n-2),
Z_3(r,l)=h kappa,
```

so `kappa>=0`.  Put

```text
theta=Z_3(r,s),       phi=Z_3(s,l).
```

The off-target entries of the two degree-four identities are

```text
e(a lambda+theta)=0,
ae y+h c(w+kappa)=0,
a(phi+e rho)=0,
ae z+p h(w+kappa)=0.                              (6)
```

First suppose `c=p=0`.  Strong connectivity forces `a,e>0`.  The first
and third equations in (6) then give `lambda=rho=0`.  Equations (5)
give

```text
m-1=n-1=hb,
kappa=-hb<0,
```

which is impossible.  Hence `c+p>0`.  The second and fourth equations
in (6) now force

```text
w=kappa=0.                                         (7)
```

Substituting (7) into (5) gives

```text
rho=m-1+ap>0,       lambda=n-1+ce>0.
```

The first and third equations in (6) therefore force `ae=0`.

Finally, the two diagonal cubic equations are

```text
h x+a z=hcp,
h x+e y=hcp.                                      (8)
```

Thus `az=ey`.  If `a>0`, then `e=z=0`; if `e>0`, then
`a=y=0`; and if both vanish, (8) is already scalar.  In every case,

```text
az=ey=0,       x=cp.
```

The top layer is supported from `l` to `r`, so it contributes to neither
principal submatrix obtained by deleting `l` or `r`.  Since `w=0`, their
source-by-target transposes have determinants

```text
det C(A)[hat l]
 =det [[1+rho,a],[p+z,1]]
 =1+(m-1+ap)-ap-az
 =m,

det C(A)[hat r]
 =det [[1+lambda,c+y],[e,1]]
 =1+(n-1+ce)-ce-ey
 =n.
```

Their definitions require the same determinants to be `-m` and `-n`.
This is a contradiction.

There is also an endpoint cross-check.  The forced equality `x=cp`
gives

```text
dim e_r ker[(J/J^2) tensor (J/J^2)->J^2/J^3] e_l
 =Z_2(l,r)
 =cp-x
 =0.                                               (9)
```

This is the unique endpoint supporting `e_rJ^3e_l`.  Claim 206's exact
grading-obstruction cokernel therefore vanishes.  The algebra admits a
positive radical-layer grading, so finite global dimension forces
determinant one, giving a second contradiction.

## The two-plus-one shapes

By opposition it suffices to take

```text
M_R={r,s},       M_L={l}.
```

For `B=A/J^3`, Claim 206 gives on both right-peak rows

```text
Z_2=R^2-W,
Z_3=RW-Z_2R,
D=Z_2W+Z_3R.                                     (10)
```

Claim 186 identifies

```text
D(i,j)=R(i,l) dim(e_jJ^3e_l)   for i,j in {r,s},
D(i,l)=0,
R(r,l),R(s,l)>0.                                 (11)
```

Claim 181 gives

```text
(I-R-C(A)^(-T))(i,l)=0       for i=r,s.
```

A right-peak simple has left projective dimension at most two, so

```text
Ext_A^2(S_i,S_l)=0.
```

Claim 201 removes selected relations only in the opposite endpoint
blocks `Ext_B^2(S_l,S_j)`.  Therefore

```text
Z_2(i,l)=Z_3(i,l)=0       for i=r,s.              (12)
```

Take the `(i,l)` entry of the degree-four identity:

```text
0=D(i,l)
 =sum_j Z_2(i,j)W(j,l)+sum_j Z_3(i,j)R(j,l).      (13)
```

All summands are nonnegative.  Equations (11)--(12) force

```text
Z_3(i,-)=0       for i=r,s.                       (14)
```

Claim 199 gives strict same-side Euler surplus in both directions.
The right-peak projective-dimension bound, (14), and the genuine
diagonal peak minors imply

```text
Z_2(r,r),Z_2(r,s),Z_2(s,r),Z_2(s,s)>0.            (15)
```

Equations (13)--(15) now give

```text
W(r,l)=W(s,l)=0.
```

Using (10) and (12),

```text
0=R^2(r,l)=R(r,s)R(s,l),
0=R^2(s,l)=R(s,r)R(r,l),
```

so (11) forces

```text
R(r,s)=R(s,r)=0.                                  (16)
```

On the other hand, the positive entries in (15) give

```text
0<Z_2(r,s)<=R^2(r,s)=R(r,l)R(l,s),
0<Z_2(s,r)<=R^2(s,r)=R(s,l)R(l,r).
```

Thus `R(l,r),R(l,s)>0`.  The ordinary quiver is exactly a bidirected
star between `{l}` and `{r,s}`, hence bipartite.  Claim 19 says that a
counterexample on a bipartite quiver has Loewy length at least five,
contrary to the hypothesis.  Opposition excludes the other
two-plus-one shape.

## Canonical implications

- Every singleton Loewy-four branch is empty, independently of its
  replication factor.
- Both two-plus-one Loewy-four branches are empty over every field.
- Hence the genuine rank-three negative-peak branch has Loewy length at
  least five.
