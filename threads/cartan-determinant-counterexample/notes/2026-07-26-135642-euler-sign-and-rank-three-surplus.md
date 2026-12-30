# Euler sign and the rank-three two-way surplus

Date: 2026-07-26T13:59:32+09:00
Agent: codex, with independent development and audits by internal agents
`repair_sign_identity` and `terminal_contraction_geometry`
Status: proved/agent

## Result

Let `A` be a split basic finite-dimensional algebra of finite global
dimension and put

```text
E=C(A)^(-T)
  =(sum_q (-1)^q dim Ext_A^q(S_i,S_j))_(i,j).
```

If

```text
E_(i,j)<=0  for every i!=j,
```

then

```text
det C(A)=1.                                        (1)
```

Thus every Cartan-determinant counterexample has a positive off-diagonal
Euler pairing.  When `gldim(A)<=3`, some ordered pair satisfies the strict
even-Ext surplus

```text
dim Ext_A^2(S_i,S_j)
 >=dim Ext_A^1(S_i,S_j)
   +dim Ext_A^3(S_i,S_j)+1.                       (2)
```

In the genuine rank-three peak branch of Claims 181 and 189, this is much
more rigid.  Order the vertices `(l,r,s)`, where `l` is a left peak, `r`
is a right peak, and `s` is the third vertex.  There is a positive Euler
entry from the peak pair to `s` and another positive Euler entry from `s`
back to the peak pair:

```text
max(E_(l,s),E_(r,s))>0,
max(E_(s,l),E_(s,r))>0.                            (3)
```

Consequently a rank-three determinant-`-1` candidate needs strict
degree-two Ext surplus in both directions across the cut

```text
{l,r} | {s}.
```

The peak pair itself cannot supply the surplus: its two Euler entries are
strictly negative by Claim 189.  Therefore the third vertex is not merely a
connector in the ordinary quiver; it must carry a two-way excess of
minimal relations over odd Ext.

There are stronger exact identities.  Put

```text
m=-det C(A)[hat l],
n=-det C(A)[hat r],
Delta=C(A)_(s,s),

g=dim Ext_A^1(S_l,S_r)
  -dim Ext_A^2(S_l,S_r)
  +dim Ext_A^3(S_l,S_r),
h=dim Ext_A^1(S_r,S_l).
```

Claims 181 and 189 give

```text
m,n,h,g,Delta>0,   hg=mn+Delta.
```

Define

```text
P=[[n,g],
   [h,m]],

u=[E_(l,s),E_(r,s)]^T,
v^T=[E_(s,l),E_(s,r)],

x=P u=[C_(s,l),C_(s,r)]^T,
y^T=v^T P=[C_(l,s),C_(r,s)].
```

Then every entry of `x` and `y` is strictly positive and

```text
x y^T=P+Delta C(A)^T[{l,r},{l,r}],                (4)

1=Delta E_(s,s)+v^T x
 =Delta E_(s,s)+y^T u.                            (5)
```

Equation (4) supplies four exact factorizations:

```text
C_(s,l)C_(l,s)=n+Delta C_(l,l),
C_(s,l)C_(r,s)=g+Delta C_(r,l),
C_(s,r)C_(l,s)=h+Delta C_(l,r),
C_(s,r)C_(r,s)=m+Delta C_(r,r).                  (6)
```

These identities are dimension-free and field-independent.  They are
strictly stronger than the assertion that a surplus exists, but they do
not force all four Euler entries involving `s` to be positive; an integral
inverse-positive matrix example shows that each two-vector may have mixed
signs.

## The inverse-positive `Z`-matrix argument

The Euler matrix is integral and satisfies

```text
E^(-1)=C(A)^T>=0.
```

Finite global dimension makes both `E` and `C(A)` integral inverses, so

```text
det C(A) in {1,-1}.
```

Assume every off-diagonal entry of `E` is nonpositive.  Choose a real
number

```text
q>max(0,E_(1,1),...,E_(n,n))
```

and put `N=qI-E`.  Then `N>=0`.  Let `rho` be its spectral radius and
take a nonzero Perron vector `z>=0` with `Nz=rho z`.

If `rho>q`, then

```text
Ez=(q-rho)z<=0,
z=E^(-1)Ez<=0,
```

contradicting `z>=0`, `z!=0`.  Equality `rho=q` would make `E`
singular.  Hence `q>rho`.

Now `E=qI-N`.  Every real eigenvalue `lambda` of `N` contributes a positive
factor `q-lambda` to the determinant; each nonreal conjugate pair
contributes `|q-lambda|^2>0`.  Therefore `det E>0`.  Unimodularity then
gives (1).  This is the elementary inverse-positive characterization of a
nonsingular `M`-matrix.

For global dimension at most three and distinct vertices,

```text
E_(i,j)
 =-dim Ext_A^1(S_i,S_j)
   +dim Ext_A^2(S_i,S_j)
   -dim Ext_A^3(S_i,S_j).
```

The negation of the `Z`-matrix condition is exactly (2).

## Rank-three block inversion

In the order `(l,r,s)`, write

```text
E=[[M,u],
   [v^T,e]],

M=[[m,-g],
   [-h,n]].
```

The peak identity gives

```text
det M=mn-gh=-Delta,
M^(-1)=-(1/Delta)P.
```

Since `det E=det C(A)=-1`, the Schur complement of `M` is

```text
e-v^T M^(-1)u=1/Delta.
```

Substitution in the block-inverse formula yields

```text
E^(-1)
 =[[ (x y^T-P)/Delta, x],
   [ y^T,                 Delta]].
```

Comparing this with `E^(-1)=C(A)^T` proves the formulas defining `x,y`,
the factorization (4), and the scalar identity (5).

The right side of (4) is entrywise strictly positive because `P` is
strictly positive and the Cartan matrix is nonnegative.  Hence all entries
of `x` and `y` are positive.  Since `P` has positive coefficients,

```text
P u>0,   v^T P>0
```

force at least one positive component of `u` and at least one positive
component of `v`.  This is (3), and the global-dimension-three Euler
formula turns it into the two instances of (2).

Explicitly, the weighted surplus identities are

```text
n E_(l,s)+g E_(r,s)=C_(s,l)>0,
h E_(l,s)+m E_(r,s)=C_(s,r)>0,

n E_(s,l)+h E_(s,r)=C_(l,s)>0,
g E_(s,l)+m E_(s,r)=C_(r,s)>0.                   (7)
```

## Top-socle repair preserves the determinant sign

In rank three, one of the two disjoint peak sets is a singleton.  Suppose
first that `M_R={r}` and write the top-socle Cartan update as

```text
C(B)=C(A)-e_r tau^T,
q=sum_(l in M_L)tau_l R(r,l).
```

The cross-peak Euler zero gives

```text
(C(A)^(-1))_(l,r)=E_(r,l)=-R(r,l).
```

The matrix determinant lemma therefore gives

```text
det C(B)=(q+1)det C(A).                            (8)
```

If instead the left-peak set is a singleton, the opposite-algebra
calculation gives the same formula.  Thus removing or restoring the top
socle changes the determinant magnitude by the positive replication factor
but never changes its sign.

There is a further singleton identity.  Put

```text
b_A=dim Ext_A^2(S_r,S_r),
b_B=dim Ext_B^2(S_r,S_r).
```

The right-peak cofactor formula, Claim 191's period-three determinant
formula, the unchanged complementary minor, and (8) give

```text
b_B=b_A.                                          (9)
```

Hence neither the endpoint relation capacity nor the self-relation count
can supply a hidden sign reversal.  The sign already belongs to the
negative peak-deletion minor.

## Sharpness

The matrix consequences do not imply that both entries of `u` or both
entries of `v` are positive.  For example,

```text
E=[[ 2,-1,-3],
   [-5, 2, 8],
   [-7, 7, 8]]
```

has

```text
det E=-1,

E^(-1)
 =[[40,13,2],
   [16, 5,1],
   [21, 7,1]]>0.
```

Here

```text
m=n=2,   g=1,   h=5,   Delta=1,
u=(-3,8)^T,   v=(-7,7)^T.
```

Thus each direction can have one negative Euler entry even though the
weighted combinations in (7) are positive.  This is a matrix-level
countermodel, not a claim that the displayed matrices are realized by a
finite-dimensional algebra.

There is also a stronger formal boundary.  The parameter package

```text
(m,n,h,Delta,a,c,d)=(2,2,1,1,3,0,2)
```

satisfies equality in Claim 189:

```text
hd-Delta=1,   X=1.
```

The following nonnegative Cartan matrix and Betti-count matrices satisfy
all Euler identities and peak support zeros:

```text
C=[[1,2,1],
   [1,4,2],
   [3,3,1]],

B_1=[[0,3,0],
     [1,0,3],
     [1,1,0]],

B_2=[[1,0,9],
     [0,1,0],
     [1,2,0]],

B_3=[[0,2,0],
     [0,0,0],
     [0,0,3]],

I-B_1+B_2-B_3
 =[[ 2,-5, 9],
   [-1, 2,-3],
   [ 0, 1,-2]]
 =C^(-T).
```

At the formal endpoint level one may also take

```text
t=rho=1,
Ext_B^1(S_r,S_l)=k,
Ext_B^2(S_l,S_r)=k,
Ext_B^3(S_r,S_r)=k,
```

with both the relation-to-socle map and the restricted Yoneda product equal
to the identity.  The top update still has determinants `-1` and `-2`.

This is deliberately **not** asserted to be an algebra: no module maps,
multiplication, or associativity realization is supplied.  It proves the
logical limitation that Claim 189 equality, `h=1`, `c=0`, tight relation
capacity, one-dimensional top socle, and a perfect local repair product do
not imply positive sign at the level of abstract Betti and endpoint data.
Any successful exclusion must use compatibility with actual multiplication
or Loewy geometry.

## Canonical implications

- A determinant-`-1` candidate cannot have an Euler matrix of
  `Z`-matrix sign.  Every construction must deliberately create a strict
  off-diagonal degree-two Ext surplus.
- In rank three the surplus is forced on both sides of the third-vertex
  cut, while the direct peak-to-peak pair remains Euler-negative.
- Equations (4)--(7) give exact arithmetic filters for theoretical
  constructions and finite candidates; the mere existence of a cyclic
  quiver is far too weak.
- Top-socle repair preserves the negative sign; there is no sign change to
  detect in the extension step.
- The mandatory two-way relation surplus and the restricted Yoneda
  isomorphism remain the right data, but their abstract numerical
  coexistence is possible.  The next obstruction must connect them through
  actual multiplication, higher products, or Loewy geometry.
