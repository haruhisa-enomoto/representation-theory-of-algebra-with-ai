# Higher-Loewy singleton capacity and its formal boundary

Date: 2026-07-26T17:20:50+09:00
Agent: codex, with independent development and audit by internal agents
`higher_loewy_singleton_support` and `singleton_m2_matrix`
Status: proved/agent; the final numerical package is explicitly a formal
non-realization

## Setup

Use the singleton peak setting of Claim 209.  Order the vertices `(l,r,s)`
and put

```text
M_L={l},       M_R={r},
N=LL(A)-1>=4,       T=J(A)^N,
t=dim e_rTe_l>0,    h=R(r,l)>0,    d=ht,

m=-det C(A)[hat l]>=2,
n=-det C(A)[hat r]>=2,
W=W_(N-1).
```

Write

```text
z_rs=dim Ext_A^2(S_r,S_s),
z_sl=dim Ext_A^2(S_s,S_l).
```

Claim 201 identifies these old relation blocks in `A` and `B=A/T`.
The peak projective-dimension bounds and complementary-minor formulas give

```text
Z(r,l)=0,       Z(r,r)=n-1,       Z(r,s)=z_rs,
Z(l,l)=m-1,     Z(s,l)=z_sl,                      (1)
```

where `Z=sum_pZ_p` is the total minimal-relation matrix of `B` in the
displayed blocks.

## Penultimate-layer capacity

Claim 209 gives, on the right-peak row,

```text
(Z_pW)(r,-)=0       for p>=3.
```

Thus `ZW=Z_2W` on that row.  The `p=2,q=N-1` term is a nonnegative
summand of the terminal convolution, so its `(r,r)` entry and (1) give

```text
(n-1)W(r,r)+z_rs W(s,r)<=d.                       (2)
```

Oppositely, `WZ=WZ_2` on the left-peak column and

```text
(m-1)W(l,l)+W(l,s)z_sl<=d.                        (3)
```

These replacements by total relation counts are valid only on the stated
peak row and column.  They work because every higher-valuation product with
the penultimate layer vanishes; no such replacement is asserted at lower
layers.

Factor the nonzero top layer through its first and last arrows.  Since
`J^(N+1)=0`, the extreme factors may be reduced modulo `J^2`, and
multiplication is endpointwise onto `e_rJ^Ne_l`.  Looplessness leaves

```text
t<=R(l,r)W(r,r)+R(l,s)W(s,r),                     (4)
t<=W(l,l)R(l,r)+W(l,s)R(s,r).                     (5)
```

Set

```text
a=R(l,r),       b=R(l,s),       c=R(s,r).
```

If both coefficients on the left of (2) exceeded the corresponding
coefficients in `h` times (4), the positive domain in (4) would make
(2) strictly larger than `ht`.  The same argument applies to (3)--(5).
Hence

```text
n-1<=ha    or    z_rs<=hb,                        (6)
m-1<=ha    or    z_sl<=hc.                        (7)
```

The proof divides by no arrow count or radical-layer entry, so (6)--(7)
remain valid when some of them vanish.  In Euler notation,

```text
z_rs=E(r,s)+R(r,s),
z_sl=E(s,l)+R(s,l),       E=C(A)^(-T).             (8)
```

Thus whenever `ha<min(m,n)-1`, both adjacent relation capacities in the
second alternatives are forced.

## A crossed-depth bound from one top word

Choose a nonzero length-`N` arrow word

```text
v_0=l -> v_1 -> ... -> v_N=r.
```

Let `a_0` be its last occurrence of `l` before the endpoint, and let
`b_0>a_0` be its first subsequent occurrence of `r`.  Every letter
strictly between them is `s`, so looplessness gives

```text
b_0-a_0<=2.                                       (9)
```

A proper prefix or suffix of this nonzero top word cannot lie in
`T=J^N`, since multiplication by the complementary nonempty radical
factor would annihilate it.  It therefore survives in `B`, possibly at
a radical valuation larger than its written length.  If

```text
lambda_l=max{q:W_q(-,l)!=0},
lambda_r=max{q:W_q(r,-)!=0},
```

then

```text
lambda_l>=a_0,       lambda_r>=N-b_0,
lambda_l+lambda_r>=N-2.                           (10)
```

Let `p_l,p_r` be the maximum first valuations in the nonempty peak
self-relation blocks.  Claim 209 gives

```text
p_l+lambda_l<=N+1,
p_r+lambda_r<=N+1,
```

and hence

```text
p_l+p_r<=N+4.                                     (11)
```

A sharper one-sided formulation follows by optimizing the loopless
three-letter word.  Put

```text
q_0(N)=2 ceil((N-2)/4).
```

At least one of the crossed depths is at least `q_0(N)`, so on at least
one peak side every self-relation first valuation satisfies

```text
p<=N+1-q_0(N).                                    (12)
```

For example, `q_0=2` for `3<=N<=6`, `q_0=4` for
`7<=N<=10`, and `q_0=6` for `11<=N<=14`.

## Valuation-free screens

On a right-peak row,

```text
Z=E-I+R,       Z_2=R^2-W_2<=Z,
W_2<=H-I-R,       H=H_B(1).
```

Eliminating `Z_2,W_2` gives the cheap exact screen

```text
R^2+2I<=H+E                                    (13)
```

on every right-peak row, and oppositely on every left-peak column.  In
the singleton cross and diagonal entries this includes

```text
R^2(r,l)<=H(r,l)-h,

R^2(r,r)+2<=H(r,r)+n,
R^2(l,l)+2<=H(l,l)+m.                             (14)
```

Claim 209's first moment can also be written without its derivative
matrix.  Set

```text
P=I-R+Z,
A_1=sum_(p=2)^N(p-1)Z_p,
L=H_B'(1).
```

Then

```text
A_1H+PL<=H-I+ND                                  (15)
```

on the right-peak rows and

```text
LP+HA_1<=H-I+ND_op^T                             (16)
```

on the left-peak columns.  The mandatory self-relation contributions
inside `A_1H` are at least `(n-1)H(r,-)` and, oppositely,
`(m-1)H(-,l)`.

## A formal `N=4` boundary package

The preceding conditions genuinely prune but do not close the branch.
The following exact numerical package satisfies the negative Cartan and
peak identities, Claims 189, 205, and 209, including an allowed filtration
defect.  It is not asserted to be an associative algebra.

In the order `(l,r,s)`, take

```text
R =
[[0,1,1],
 [1,0,0],
 [2,1,0]],

W_2 =
[[1,1,0],
 [0,0,1],
 [0,2,0]],

W_3 =
[[0,0,1],
 [0,1,0],
 [0,2,0]],

T_(l,r)=1.
```

Then

```text
H_A=I+R+W_2+W_3+T
 =[[2,3,2],
   [1,2,1],
   [2,5,1]],

det H_A=-1,
det H_A[hat l]=-3,
det H_A[hat r]=-2,

E=H_A^(-1)
 =[[ 3,-7, 1],
   [-1, 2, 0],
   [-1, 4,-1]].
```

One compatible formal pair of higher Betti matrices is

```text
B_2^A =
[[2,0,2],
 [0,1,0],
 [1,5,4]],

B_3^A =
[[0,6,0],
 [0,0,0],
 [0,0,6]],

I-R+B_2^A-B_3^A=E.
```

For `B=A/T`, use

```text
Z_2 =
[[2,0,0],
 [0,1,0],
 [1,0,2]],

Z_3 =
[[0,0,1],
 [0,0,0],
 [0,0,0]],

Z_4 =
[[0,1,1],
 [0,0,0],
 [0,5,2]].
```

The selected `(l,r)` relation occurs once, at valuation four, and

```text
Z_2=R^2-W_2.
```

With

```text
H(x)=I+Rx+W_2x^2+W_3x^3,
P(x)=I-Rx+Z_2x^2+Z_3x^3+Z_4x^4,
```

direct multiplication gives

```text
[P(x)H(x)-I-epsilon_(r,r)x^5]_(r,-)=0,

[H(x)P(x)-I-epsilon_(l,l)x^5]_(-,l)
 =2(x^3-x^4)e_s.
```

Thus the right defect vanishes and the opposite defect is exactly one
allowed downward filtration move.  Both penultimate capacities (2)--(3)
are equalities.  The forced positive Euler surpluses occur in the
uncontrolled blocks

```text
E(l,s)=1,       E(s,r)=4,
```

which explains how the package evades (6)--(7).
The unique right-peak quadratic self-relation and the available
length-three return path also meet Claim 205's terminal capacity.  With

```text
(m,n,h,Delta,
  R(l,r),Ext_A^2(S_l,S_r),Ext_A^3(S_l,S_r))
 =(3,2,1,1,1,0,6),
```

the peak-pair identity in Claim 189 reads `7=mn+Delta`.

## Canonical implications

- In the singleton branch, total old relation counts—not merely individual
  valuation pieces—are bounded by the penultimate radical layer and the
  replication capacity.
- Every candidate satisfies two explicit alternatives between peak-minor
  size and adjacent arrow/relation capacity, and at least one peak
  self-relation block is confined away from the highest valuations.
- These conditions still admit an exact negative formal package.  The next
  obstruction must locate Claim 197's positive surplus in a controlled
  block or impose associative Taylor compatibility beyond the filtered
  row/column identities.
