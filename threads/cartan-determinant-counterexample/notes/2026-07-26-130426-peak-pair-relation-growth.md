# Peak-pair relation growth

Date: 2026-07-26T13:04:26+09:00
Agent: codex, with development and independent audits by internal agents
`mixed_ainfinity`, `growth_inequality_audit`, and
`higher_relation_growth`
Status: proved/agent

## Result

Let `A` be split basic of arbitrary rank, with `gldim(A)<=3` and
`det C(A)=-1`.  Choose a left-projective Loewy peak `l` and a distinct
right-projective Loewy peak `r`.  Let `U` be the complementary vertex set
and put

```text
m=-det C(A)[hat l],
n=-det C(A)[hat r],
Delta=det C(A)[U,U],

a=dim Ext_A^1(S_l,S_r)=R(l,r),
h=dim Ext_A^1(S_r,S_l)=R(r,l),
c=dim Ext_A^2(S_l,S_r),
d=dim Ext_A^3(S_l,S_r).
```

Then `m,n>=1` and

```text
h(a-c+d)=mn+Delta.                                 (1)
```

The pair satisfies

```text
hd-Delta>=1.                                       (2)
```

More strongly, put

```text
X=(m-1)(n-1)+ch.
```

The polynomial

```text
F(t)=1+(m+n-2-ah)t^2+X t^4                        (3)
```

satisfies

```text
F(t)>0  for every real 0<t<=1.                    (4)
```

This holds for every ordered peak pair, including unit-minor branches.  It
uses only finite dimensionality of the two-vertex quotient

```text
B=A/A(1-e_l-e_r)A,
```

not finite global dimension of `B`.

When `X>0`, (4) is equivalent to

```text
ah<m+n-2+2sqrt(X),
hd-Delta>(sqrt(X)-1)^2.                            (5)
```

Thus `hd-Delta=1` forces `X<=3`.  When `m,n>=2` and `c=0`, (5) becomes

```text
ah < (sqrt(m-1)+sqrt(n-1))^2.                     (6)
```

If `X=0`, the corresponding bound is

```text
ah<m+n-1.
```

Equality in (2) is rigid: every available `A`-minimal relation on the pair
survives independently in `B`, and the two-step relation matrix of `B` has
determinant one.

For rank three, `U={s}` and `Delta=C(A)_(s,s)>0`.  Equation (1) then
forces `h>0`, while (2) forces `d>0` and

```text
hd>=Delta+1.
```

If both peak minors have absolute value at least three, then `X>=4`, so
(5) strengthens this to `hd>=Delta+2`.

The first two primitive derived quotients from Claim 184 do not imply these
inequalities by their free-tensor shapes alone.  Degree and the Stasheff
identities permit arbitrary endpoint-compatible mixed relation operations.
The new restriction comes from finite dimensionality of their common
two-vertex ordinary quotient.

## The peak-pair Ext shape

Claim 181 and its opposite give the following Betti blocks on the ordered
vertices `(l,r)`:

```text
Ext^1 = [[0,a],       Ext^2 = [[m-1,c],
         [h,0]],                [0,n-1]],

Ext^3 = [[0,d],
         [0,0]].                                      (6)
```

Indeed, the left peak removes its entire column from the third projective
matrix, while the right peak removes its entire row after passing to the
opposite algebra.  The diagonal Euler entries are `m,n`, and the
cross-peak vanishing gives the lower-left entries in (6).

Jacobi's complementary-minor identity gives

```text
det [[m,c-a-d],
     [-h,n]]
 =-Delta.
```

Equivalently, with the signs in (6), this is exactly (1).  The same identity
also follows directly from Desnanot--Jacobi.

## Projecting to the two-vertex algebra

Choose a minimal admissible quiver presentation of `A` and project away
every vertex in `U`.  The ordinary quiver of

```text
B=A/A(1-e_l-e_r)A
```

has the same arrows between `l` and `r`.  Projection preserves endpoints,
and the projected `A`-relations generate the relation ideal of `B`.
Therefore the minimal relation-count matrix of `B` has the form

```text
Z_B=[[x,z],
     [0,y]],

0<=x<=m-1,   0<=y<=n-1,   0<=z<=c.                (7)
```

Let

```text
P_B=I-Ext^1+Z_B
   =[[1+x,z-a],
     [-h,1+y]].
```

Write `p_i=dim_k(Be_i)>0`.  The first two terms of the minimal projective
resolution of each `B`-simple give

```text
P_B p >= (1,1)^T.                                  (8)
```

For example, the projective cover of `rad(Be_i)` has dimension
`sum_j Ext^1_(i,j)p_j`; its kernel has dimension that quantity minus
`p_i-1`, and is a quotient of the degree-two projective with multiplicities
given by `Z_B`.

Equation (8) forces

```text
det P_B>0.                                         (9)
```

If `z-a>=0`, this is immediate.  Otherwise the two rows of (8) trap the
positive ratio `p_r/p_l` strictly between

```text
h/(1+y)  and  (1+x)/(a-z),
```

which is equivalent to (9).

Now put

```text
P=I-Ext^1+Ext^2
 =[[m,c-a],
   [-h,n]].
```

The bounds (7) imply

```text
det P>=det P_B>=1.                                 (10)
```

Using (1),

```text
det P=mn+h(c-a)=hd-Delta.
```

This proves (2).  If equality holds, every inequality in (7) and (10) is
an equality:

```text
x=m-1,   y=n-1,   z=c,   det P_B=1.               (11)
```

## Filtered relation growth

Retain the radical-path valuation of each minimal relation of `B`.  Let
`Z_q` be its endpoint-count matrix in valuation `q>=2`, and let `H_B(t)`
be the finite matrix Hilbert series of the radical filtration.  Shifting
each relation-projective generator by its valuation and using the filtration
induced on its image gives, after evaluating at every `0<t<=1`,

```text
P_B(t)H_B(t)>=I,
P_B(t)=I-Ext^1 t+sum_(q>=2)Z_q t^q.                (12)
```

The inequality in (12) is entrywise after evaluation.  It does not assert a
stronger coefficientwise inequality for arbitrary nonhomogeneous relations.
For a surjective filtration-nondecreasing map `U->V`, every cumulative map

```text
U/F^(q+1)U -> V/F^(q+1)V
```

is surjective.  The identity

```text
H_U(t)=(1-t)sum_(q>=0)dim(U/F^(q+1)U)t^q
```

for `0<t<1`, together with ordinary dimension at `t=1`, therefore bounds
the evaluated Hilbert series of the image by that of the shifted relation
projective.  Applying this to the relation cover proves (12).

The two-vertex quiver is loopless, so its paths alternate vertices.
Diagonal relations have even valuation at least two, while relations from
`l` to `r` have odd valuation at least three.  Consequently (7) gives the
sharper entrywise bound

```text
P_B(t)<=P(t)
 =[[1+(m-1)t^2, -at+ct^3],
   [-ht,            1+(n-1)t^2]].
```

If a positive row vector `v` satisfied `vP(t)<=0`, then the
nonnegative matrix `H_B(t)` and (12) would give

```text
0>=vP_B(t)H_B(t)>=v,
```

a contradiction.  The diagonal entries of `P(t)` are positive.  If its
upper-right entry is nonnegative, its determinant is visibly positive.  If
that entry is negative and the determinant were nonpositive, the elementary
two-by-two ratio test would produce exactly such a positive row `v`.
Therefore

```text
det P(t)>0.
```

Expanding the determinant gives (3)--(4).

If `X>0`, divide (3) by `t^2`.  Since `X` is a positive integer, the
minimum of

```text
t^(-2)+(m+n-2-ah)+X t^2
```

on `(0,1]` occurs at `t^2=1/sqrt(X)`.  This proves the first inequality
in (5).  Substituting (1) gives the second.  If `X=0`, the minimum occurs
at `t=1` and gives `ah<m+n-1`.

For `c=0` and `m,n>=2`, this specializes to

```text
t^(-2)+(m+n-2-ah)+(m-1)(n-1)t^2
```

on `(0,1]` occurs at

```text
t^2=1/sqrt((m-1)(n-1)),
```

and gives (6).

The full polynomial is genuinely stronger than (2).  For example,

```text
(m,n,h,Delta,a,c,d)=(3,3,2,1,4,0,1)
```

satisfies (1) and `hd-Delta=1`, but

```text
F(t)=(1-2t^2)^2
```

vanishes at `t=1/sqrt(2)`.

## The projected third term has a forced Tor defect

Return to rank three, write `U={s}`, `Delta=delta=C(A)_(s,s)`, and put

```text
g=a-c+d,
B=A/Ae_sA.
```

Tensor the minimal `A`-projective resolutions of `S_l,S_r` with the
right `A`-module `B`.  For `i=l,r`,

```text
Tor_0^A(B,S_i)=S_i,   Tor_1^A(B,S_i)=0.            (13)
```

For the second assertion, set `I=Ae_sA`.  Multiplication gives a
surjection

```text
Ae_s tensor_(e_sAe_s) e_sA -> I.
```

After tensoring with `S_i`, the source vanishes because `e_sS_i=0`.
Thus `I tensor_A S_i=0`, and (13) follows from
`0->I->A->B->0`.

The peak support in (6) gives

```text
B tensor_A P_3(r)=0,
B tensor_A P_3(l)=(Be_r)^d.                        (14)
```

Define actual `B`-modules

```text
U_i=Tor_2^A(B,S_i),   V=Tor_3^A(B,S_l).
```

The Euler identities of the two tensor complexes in `G_0(B)` are

```text
m[Be_l]-g[Be_r]=[S_l]+[U_l]-[V],
-h[Be_l]+n[Be_r]=[S_r]+[U_r].                     (15)
```

Eliminating `[Be_r]` and using `gh=mn+delta` gives the exact defect
identity

```text
n([V]-[U_l])
 =n[S_l]+delta[Be_l]+g[S_r]+g[U_r].               (16)
```

The right side has strictly positive composition multiplicity at both
vertices.  Thus the composition vector of `V` strictly dominates that of
`U_l`; no embedding is asserted.  If

```text
p_l=dim_k Be_l,   u_i=dim_k U_i,   v=dim_k V,
```

then

```text
n(v-u_l)=n+delta p_l+g(1+u_r),                    (17)
v-u_l>=2.                                         (18)
```

In particular, the projected terminal map

```text
(Be_r)^d -> B tensor_A P_2(l)
```

is never injective.  Subtracting the entire third projective in a
three-stage Golod--Shafarevich matrix is therefore invalid.  If `Y` is its
actual image, then

```text
dim Y=d dim(Be_r)-v,
m dim(Be_l)+(c-a)dim(Be_r)
 =1+u_l+dim Y.                                    (19)
```

Once the forced kernel is restored, (19) is exactly the earlier two-step
residual.  A stronger third-stage inequality needs an independent upper
bound on `V`, or a lower bound on `Y`, coming from multiplication through
the deleted vertex.

## Periodic singularity remembers magnitude, not sign

Let `H` be any loopless finite-dimensional algebra with nonsingular Cartan
matrix, and suppose

```text
Omega_H^3(S_r) isomorphic to S_r^q.
```

Let `w` be the alternating projective-multiplicity vector in the three
terms before the repeated syzygy.  The exact segment gives

```text
C(H)w=(q+1)e_r,
w_r=1+dim Ext_H^2(S_r,S_r)>0.
```

Cramer's rule yields

```text
det C(H)
 =(q+1)det C(H)[hat r]
   /(1+dim Ext_H^2(S_r,S_r)).                     (20)
```

The singular identity only gives `(q+1)[S_r]=0` in the Cartan cokernel.
Equation (20) shows that its sign is the sign of the complementary
principal minor.  In Claim 186 that minor is negative; in the weighted
radical-square-zero cycle of Claim 188 it is positive.  Thus no
singularity-category argument that sees only the periodic generator can
decide the determinant sign.

## Why the primitive free-tensor quotients do not suffice

On the two-object Ext category, an `A_infinity` operation on only
degree-one inputs lands in degree two.  An operation with one degree-two
input and all remaining inputs in degree one lands in degree three; all
other operations on positive-degree inputs vanish for degree reasons.

One may choose arbitrary endpoint-compatible operations

```text
m_q:(Ext^1)^(tensor q) -> Ext^2,
```

set every operation involving a degree-two input to zero, and leave
`Ext^3` inert.  Every nonunit Stasheff composition then vanishes because an
inner operation lands in degree two and every possible outer operation on
that output was set to zero.  Thus neither the two primitive free-tensor
dgas nor the formal identities alone force (2)--(4).

Their common cobar model has ordinary degree-zero cohomology `B`.  Its
finite dimensionality is precisely the extra input used in (12).

## Canonical implications

- In every rank, a distinct left/right peak pair obeys (2)--(5).  For rank
  three this forces a nonzero terminal cross third Betti number, with (5)
  usually strengthening `ceil((Delta+1)/h)`.
- The endpoint inequality is only the first member of an all-depth,
  field-independent relation-growth obstruction.
- The polynomial screen is profile-free and applies simultaneously to every
  peak pair; it materially strengthens the former terminal-relay constraints
  without advancing a dimension box.
- The common mixed `A_infinity` operations, rather than the two primitive
  free-tensor quotients separately, are the live compatibility data.
