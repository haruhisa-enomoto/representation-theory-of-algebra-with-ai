# Partial-Auslander complements through rank four have positive orientation

Date: 2026-08-18T13:26:38+09:00

Agent: codex; the `L3+L1` and `L2+L2` proofs were supplied by internal
agent `sign_termination`, the other three pattern proofs by internal agent
`counterexample_compiler`, and the two packages were independently
cross-audited by the other agent and by lead codex

## Status

The rank-four closure below is proved/agent.  The valued translation-quiver
identities used to parameterize the blocks are the proved/literature input of
the rank-three theorem and the earlier rank-four pattern classification.
Exact symbolic expansion and bounded searches were used as
audits, not as proof and not as coefficient bounds.

## 1. The theorem and common reductions

Retain the residue-normalized partial-Auslander setting of Claims 77, 81,
82, and 103.  Let `J` be the omitted indecomposables, let `R` be their
principal AR-relation block, let `F` be the omitted-summand transition, and
let `D` be the Cartan matrix of the complementary quotient category.  Thus

```text
R D=I+F,       F>=0 nilpotent,
D>=0,          D_ii>=1.                              (1)
```

If `|J|<=4`, then

```text
det R=det D=1.                                       (2)
```

Indeed, Claim 103 proves (2) through rank three and whenever `R` is a
Z-matrix.  At rank four, the
[`valued pattern classification`](2026-08-18-121704-rank-four-valued-patterns-reduce-to-five-terminal-forests.md)
reduces a possible negative determinant to the five restricted-translation
patterns

```text
L3+L1,       L2+L2,       C2+L1+L1,
L2+C1+L1,   L2+L1+L1.                                (3)
```

Sections 2--6 exclude these without bounding any AR multiplicity or entry of
`F`.  Since `det(I+F)=1`, a negative branch would have

```text
det R=det D=-1.                                      (4)
```

Put `A=R^(-1)`.  Choose a topological order for the support of `F`, with a
nonzero entry in column `j` supported only at earlier vertices.  At its first
vertex `j`,

```text
A e_j=D e_j>=0,             A_jj=D_jj>=1.            (5)
```

Two obstructions recur.  If row `i` of `A` is entrywise nonpositive and its
diagonal entry is negative, then

```text
D_ii=(row_i A)(e_i+F e_i)<=0,
```

contrary to (1).  If an internal AR column is the pure column
`R e_j=e_j+e_(tau j)`, Claim 82 forces
`F e_j=e_(tau j)`, so it cannot be the first zero column.

### Valuation normalization

Let `c_i` be the residue-division-algebra dimensions.  Valued mesh symmetry
has the form

```text
c_j q_(tau j,i)=c_i q_ij,          c_(tau j)=c_j.    (6)
```

Conjugate by `S=diag(sqrt(c_i))`.  The matrices

```text
S R S^(-1),   S D S^(-1),   S F S^(-1)
```

retain (1), determinants, diagonal entries, signs, and nilpotence.  Paired
mesh entries become equal, while positive translation entries stay one.
The displayed parameters below are therefore nonnegative real numbers, with
the indicated integral reduced parameters.  Every product around a closed
valued path is unchanged by conjugation and is a nonnegative integer.  In
particular, all integrality steps below concern either a diagonal entry or
such a closed product.  We conjugate back before invoking an integral
categorical claim.

### Isolated-column deletion

Suppose the first object `X_j` is terminal for the restricted translation
and

```text
R e_j=A e_j=e_j.                                    (7)
```

Then (5) gives `D e_j=e_j`.  In the quotient by `[add N]`, every map from a
remaining omitted object into `X_j` is therefore zero.  After replacing
`N` by `N direct_sum X_j`, any map between remaining omitted objects which
factors through `X_j` already factors through `N`.  Hence the quotient-Hom
matrix on the remaining objects is exactly the principal block `D'`.

After putting `j` first, conjugating back to the integral matrices, and
writing

```text
R=[1 *;0 B],                    D=[1 *;0 D'],
```

the lower-right block of the original identity `RD=I+F` is

```text
B D'=I+F[K,K].                                       (8)
```

The categorical argument above identifies this same `D'` as the quotient-Hom
matrix after enlarging `N`.  Claim 82 therefore identifies the new relative
transition as `F'=F[K,K]`, a nilpotent principal block of the acyclic support
of `F`.  Thus `D'>=0`, `D'_ii>=1`, and `det B=-1`.  This is a genuine
rank-three partial-Auslander problem, not merely a block-matrix analogy, and
Claim 103 excludes it.

## 2. The pattern `L3+L1`

Label the chain by `tau X_0=X_1`, `tau X_1=X_2`; both `X_2` and `X_3`
translate outside the omitted set.  Reducing the ratio of residue weights
gives the complete valued block

```text
R=[ 1   -a   -d    -f  ;
    1    1   -a   -kB  ;
   -a    1    1   -kC  ;
   -hB -hC   -e     1  ],                            (9)
```

where `a,d,e,f,B,C` are nonnegative integers and `h,k>=1` are coprime.
The paired valued entries are `(kB,hB)` and `(kC,hC)`.

Using `A=-adj(R)` under (4), direct cofactor expansion gives the following
exhaustive classification of a column satisfying (5).

| first column | forced possibilities | conclusion |
|---|---|---|
| `0` | `a=0` and `(d,e,f,B,C,h,k)=(0,0,0,1,2,1,1)` | row `1` nonpositive |
|     | `a=1,d=e=B=0,C=1,hk=3`, with `f` free | row `1` nonpositive |
| `1` | `a=0,B=0,C=1,h=k=1,e=2,f=0`, with `d` free | row `2` nonpositive |
|     | `a=1,B=1,C=0,h=k=1,d=2,f=0`, with `e` free | row `2` nonpositive |
| `2` | `a=d=e=0`, `h(BCk+Bf-Cf)=2` | `R e_2=A e_2=e_2` |
| `3` | `a=0,d=2,B=C=f=0`, with `e` free | `R e_3=A e_3=e_3` |
|     | `a=1,B=1,C=f=0,h=k=1,d=2`, with `e` free | row `2` nonpositive |

No case with `a>=2` survives.  Here are the decisive reductions, which also
show that the table has no hidden coefficient cap.

For column `3`,

```text
A_23=-(a+1)(k(B(a-1)+C)+f).                          (10)
```

If `a>=2`, the forced vanishing leaves a nonunit determinant factor.  If
`a=1`, (10), the determinant, and the diagonal inequality force
`C=f=0,d=2,B=h=k=1`, and row `2` is nonpositive.  If `a=0`, the same
conditions reduce, with `g=B-C>=0` and `z=kg-f>=0`, to

```text
(d-1)hk(C^2+Cg+g^2)+z(e+gh)=d-2.                   (11)
```

This forces `C=g=z=0,d=2`, the isolated column in the table.  The
column-`0` calculation is the reflected argument, starting from

```text
A_30=-(a+1)(h(B+C(a-1))+e).                          (12)
```

For column `1`,

```text
A_21=1-a^2-C^2hk-Bfh-a(BC hk+Cfh),                  (13)
```

so `a` is zero or one and its three integral possibilities give exactly the
two listed families.  Their obstructing rows are respectively

```text
[0,0,-1,-1],                 [-1,0,-1,0].            (14)
```

For column `2`, write `z=Ae_2`.  If `d>0`, the cofactor signs give
`C>=B` and `z_0>=z_2`, whereas subtracting rows `1` and `2` of
`Rz=e_2` gives

```text
(a+1)(z_2-z_0)-k(C-B)z_3=1,
```

a contradiction.  Thus `d=0`; the remaining column cofactors successively
force `a=e=0`, and the determinant becomes the displayed equation
`h(BCk+Bf-Cf)=2`.  The column is literally `e_2`.

The two exceptional columns `2` and `3` are terminal and satisfy (7), so the
categorical isolated-column deletion closes them by Claim 103.  Every other
case has the nonpositive-row obstruction.  Hence `L3+L1` is impossible.

## 3. The pattern `L2+L2`

Label the chains by `tau X_0=X_1` and `tau X_2=X_3`.  The complete valued
block is

```text
R=[ 1   -p  -ky   -t ;
    1    1  -kx  -ky ;
   -hx  -u    1   -v ;
   -hy -hx    1    1 ],                              (15)
```

where `p,t,u,v,x,y>=0` and `h,k>=1`; the paired entries are `(kx,hx)` and
`(ky,hy)`.

For first column `0`, two cofactors are

```text
A_10=v+1-hk(x^2-xy+y^2+vxy),
A_30=-h^2kx^3+hkuxy+2hx-hy-u.                       (16)
```

If `x,y>0`, nonnegativity forces `h=k=x=y=1`, when `det R=0`.  If
`x=0<y`, the second cofactor is negative.  If `y=0<x`, (16) forces
`x=1` and `hk<=2`; `hk=1` gives a negative diagonal cofactor, while
`hk=2` and (4) force

```text
p=u=0,       v=2,
row_3(A)=[0,-h,-1,-1].                               (17)
```

The case `x=y=0` again has a negative diagonal.  Thus column `0` always
produces an obstructing row.

For column `1`, reorder indices as `(0,2 | 1,3)` and put

```text
H=[1,-ky;-hx,1],     G=[p,t;u,v],
C=[1,-kx;-hy,1].                                    (18)
```

Writing the reordered nonnegative vector `Ae_1` as `(s,w)`, with the
required diagonal a coordinate of `w`, gives

```text
H s=G w,                   C s+H w=e_1.              (19)
```

Let `delta=det H=1-hkxy`.  If `delta<0`, `H^(-1)` is entrywise negative,
so (19) forces `s=0=Gw`, after which `Hw=e_1` has a negative coordinate.
If `delta=0`, integrality gives `h=k=x=y=1`, hence `C=H`; the common
positive left nullvector of `C` and `H` makes the second equation in (19)
impossible.  Thus `delta>0`, so `xy=0`.

The case `y=0<x` has a negative off-diagonal cofactor; `x=y=0` is
incompatible with the determinant.  Hence `x=0<y`.  The remaining cofactor
signs force `p=u=0`, and the determinant equation is

```text
hkvy^2+hty=v+2.                                      (20)
```

The inverse row

```text
row_3(A)=[-hy,0,1-hky^2,-1]                         (21)
```

is entrywise nonpositive.  Swapping the two chains handles first columns
`2` and `3`.  Therefore `L2+L2` is impossible.

## 4. The pattern `C2+L1+L1`

Order the two-cycle first.  Its normalized block is

```text
R=[ 1  1 -r -h ;
    1  1 -t -k ;
   -t -r  1 -p ;
   -k -h -q  1 ].                                   (22)
```

Put `alpha=r-t`, `beta=h-k`.  Exact expansion gives

```text
det R=alpha^2+beta^2+(p+q)alpha beta-(ht-kr)^2,
A_22=-beta^2,              A_33=-alpha^2.            (23)
```

Thus the first column can only be `0` or `1`, which are symmetric.  For
column `0`,

```text
A_10=1-[t^2+k^2+tk(p+q)+pq].                        (24)
```

The bracketed closed-path quantities are nonnegative integers.  The pure
internal-column rule and (24) force, after swapping the terminal objects,

```text
t=1,       k=0,       pq=0.                          (25)
```

Then

```text
Ae_0=(alpha+beta p,0,alpha+beta p,alpha q)^T,
det R=alpha[alpha+beta(p+q)].                        (26)
```

If `q=0`, the required positive diagonal and determinant make

```text
row_1(A)=[0,alpha,alpha,alpha p]
```

nonpositive with negative diagonal.  If `p=0<q`, (26) makes the determinant
positive.  The case `p=q=0` has square determinant.  This closes the pattern.

## 5. The pattern `L2+C1+L1`

The normalized block is

```text
R=[ 1 -p -u -b ;
    1  1 -u -v ;
   -u -u  2 -w ;
   -v -c -w  1 ].                                   (27)
```

Set

```text
alpha=b-v, beta=c-v, G=2-u^2,
L=uw+2v, M=uv+w,
K=u^2+2uvw+2v^2+w^2, H=2-K.                         (28)
```

The relevant exact identities are

```text
det R=G alpha beta+(p+1)H,
Ae_0=(beta L-H,H,beta M,beta G)^T,
A_32=A_23=-(p+1)M,
A_33=(p+1)(u^2-2),
A_22=-alpha beta+(p+1)(v^2-1).                      (29)
```

For first column `0`, (29) gives `H>=0` and `L>0`.  Since every term in
`K<=2` is an integral closed-path contribution, the only possibilities are

```text
v^2=1,u=w=0;             or
u^2=w^2=1,v=0.                                      (30)
```

The first would give an integral diagonal equal to `1/2`.  In the second,
`alpha beta=-1`; since `beta>0`, row `1` is a negative multiple of
`[0,L,M,G]` and obstructs.

For column `2`, (29) forces `M=0`.  If `u>0`, its row-zero entry is
negative because the determinant makes `2-u^2<0`; if `v>0`, the column is
diagonal with value `1/2`; and if `u=v=0`, its diagonal is negative.  For
column `3`, the same equations force `u>0,v=w=b=0`, then

```text
p=0,       u^2=3,       Ae_3=e_3,
row_2(A)=[0,-u,-1,0].                                (31)
```

For column `1`, write `Ae_1=(x_0,X,x_2,x_3)^T`, `X>=1`.  The equations
`RAe_1=e_1` reduce to

```text
Gx_2=u(p+1)X+(ub+w)x_3,
(1-bv)x_3=(vp+c)X+(uv+w)x_2,
(p+1)X+(b-v)x_3=1.                                  (32)
```

Splitting by the integral closed product `bv` into `bv>1`, `bv=1`, and
`bv=0`, equations (32) give in every branch

```text
Ae_1=e_1,                 p=u=c=0.                  (33)
```

For example, if `bv>1`, the second equation forces `x_3=0` and its
nonnegative right side to vanish.  If `bv=1`, the only residual equality
case has determinant zero.  If `bv=0`, the third equation first gives
`p=0,X=1`; the subcases `v=0` and `v>0` then force the remaining coordinates
to vanish by (32) and the determinant.  Finally, the determinant under (33)
is `2bv+w^2=3`, while

```text
row_3(A)=[-2v,0,-w,-2].                              (34)
```

Thus every possible first column has an obstructing inverse row.

## 6. The pattern `L2+L1+L1`

The normalized block is

```text
R=[ 1 -x -y -z ;
    1  1 -a -b ;
   -a -c  1 -d ;
   -b -e -f  1 ].                                   (35)
```

We prove the exact dichotomy

```text
Ae_j>=0, A_jj>=1
 => an obstructing row of A,
    or j is terminal and R e_j=A e_j=e_j.            (36)
```

For column `0`,

```text
A_10=1-[a^2+b^2+ab(d+f)+df].                        (37)
```

The pure internal-column rule and closed-path integrality force, after
swapping the terminal objects, `a=1,b=0,df=0`.  If `f=0`,

```text
det R=(y-1)(c+de-1),
row_1(A)=[0,y-1,y-1,d(y-1)].                        (38)
```

The required first diagonal makes the second factor positive, so (4) makes
the row obstructing.  The branch `d=0` is identical with

```text
det R=(c-1)(fz+y-1),
row_1(A)=[0,fz+y-1,fz+y-1,0].                       (39)
```

For column `1`, eliminate coordinate `0`.  On coordinates `1,2,3`, the
matrix is

```text
T3=[ 1+x       y-a       z-b     ;
    -(ax+c)    1-ay     -(az+d)  ;
    -(bx+e)   -(by+f)    1-bz    ].                 (40)
```

Put `alpha=1-ay`, `beta=1-bz`, `m=az+d`, `n=by+f`.  If
`Ae_1=(v_0,v_1,v_2,v_3)^T`, then

```text
v_1=-(alpha beta-mn)>=1,
[alpha,-m;-n,beta](v_2,v_3)^T
   =((ax+c),(bx+e))^T v_1.                          (41)
```

Both `v_2,v_3` cannot be positive.  If one diagonal on the left is
nonpositive, its equation forces that diagonal and the corresponding row to
vanish, contradicting the negative determinant.  Otherwise integrality
forces `alpha=beta=1`, and (41) gives `mn<=1`, again contradicting the
negative determinant.  If both coordinates vanish, (40)--(41) give

```text
x=c=e=0,       v_1=1,       R e_1=A e_1=e_1.        (42)
```

If, say, `v_2=0<v_3`, the equations force
`x=c=z=d=0`, `ay>=2`, and `e>0`, while

```text
det R=(ay-1)(be-1).
```

Thus `ay=2,b=0`, and `row_0(A)=[-1,0,-y,0]`.  The other case is symmetric.

For column `2`, eliminating coordinate `0` first gives

```text
(1-ay)v_2=1+(ax+c)v_1+(az+d)v_3,                    (43)
```

so the integral product `ay` is zero.  If `y=0` and `a=0`, the cofactor
signs force `f=0`, whence `R e_2=A e_2=e_2`.  If `y=0<a`, they force
`x=e=f=0`, and

```text
v_1=a(bz-1),       v_2=bz-1,
det R=(ac-1)(bz-1).
```

Hence `bz=2,ac=0`, and `row_0(A)=[-1,0,0,-z]`.

If `y>0`, then `a=0`.  The remaining equations force
`v_3>0,b>z`, then `z=0,b^2=1,f=0`.  With `V=be-1=v_2>=1`,

```text
det R=V(dy-1)=-1,
row_1(A)=[0,dy-1,0,dy-1],                           (44)
```

which obstructs.  Column `3` is symmetric.  This proves (36).

In the isolated alternatives (42) and their terminal analogues, Section 1's
categorical deletion produces a genuine rank-three factorization, which
Claim 103 forbids.  Thus the last pattern is impossible.

## 7. Audits, scope, and consequence

All determinant, cofactor, and displayed inverse identities were expanded
exactly.  Independent bounded audits found no exception to the two symbolic
classifications: through multiplicity five and reduced residue ratios four,
`L3+L1` and `L2+L2` had no missed admissible column; a separate cap-three
screen found that every two-column candidate in the other three patterns
stops exactly as the proof predicts.  These checks are sanity tests only.

This theorem concerns the partial-Auslander compiler.  It does not prove the
Cartan determinant conjecture for arbitrary algebras, nor does it rule out a
compiler complement of rank at least five.  Its exact consequence is:

```text
a terminating determinant-negative partial-Auslander complement
must omit at least five indecomposable modules.                     (45)
```

No representation-finite host or QPA enumeration should be started at
omission rank four; the formal categorical gate is now closed.

## Canonical implications

- Claim 104's five-pattern frontier is closed without a coefficient cap.
- Every terminating partial-Auslander complement of omission rank at most
  four has positive Cartan orientation.
- The first unresolved compiler rank is five; its exact matrix and valued
  translation constraints should precede any host computation.
