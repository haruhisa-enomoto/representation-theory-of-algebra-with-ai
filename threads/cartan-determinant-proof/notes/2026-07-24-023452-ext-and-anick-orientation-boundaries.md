# Ext interpolation and associated-monomial orientation boundaries

Date: 2026-07-24T02:34:52+09:00
Agent: codex, incorporating bounded attacks by internal agents
`ext_nonvanishing_attack` and `anick_overlap_orientation`

## Status

The Cartan determinant conjecture is not proved here.  This note records two
exact positive results and two exact failures which materially narrow the
remaining proof problem over an algebraically closed field of characteristic
zero.

For a split-basic finite-dimensional algebra `A`, let `S_1,...,S_n` be the
left simples, let `P_i` be their projective covers, and put

```text
B_d(i,j) = multiplicity of P_i in degree d of a minimal resolution of S_j,
P_A(u)   = sum_(d>=0) (-u)^d B_d.
```

Thus `B_0=I`, and at finite global dimension

```text
P_A(1)=C(A)^(-1)
```

up to the fixed global transpose convention.  The still-open interpolation
target is

```text
det P_A(u)>0 for 0<=u<=1.
```

It would imply the conjecture at `u=1`.

## 1. Exact syzygy interpolation identity

Let `X_d` be the matrix whose `j`-th column is the composition-multiplicity
vector of `Omega^d(S_j)`.  The short exact sequences

```text
0 -> Omega^(d+1)(S_j) -> direct_sum_i P_i^(B_d(i,j))
  -> Omega^d(S_j) -> 0
```

give

```text
C B_d=X_d+X_(d+1),       X_0=I.
```

Summing with weights `(-u)^d` yields the exact polynomial identity

```text
C P_A(u)
 = I+(1-u) sum_(d>=1) (-u)^(d-1) X_d.                 (1.1)
```

The analogous right-module identity holds on the other side.  Formula (1.1)
explains why endpoint inversion is automatic, but its alternating tail has no
entrywise sign.

## 2. The quadratic coefficient is nonnegative

### Proposition

If `A` has finite global dimension, then

```text
[u^2] det P_A(u)
 = tr(B_2)-(1/2)tr(B_1^2)
 = sum_i B_2(i,i)-sum_(i<j)B_1(i,j)B_1(j,i)
 >=0.                                                  (2.1)
```

### Proof

The no-loop theorem gives `B_1(i,i)=0`.  Expanding the determinant at the
identity therefore gives the two equalities in (2.1).

Write `A=kQ/I`, let `m` be the arrow ideal, put `E=kQ_0`, and set

```text
V=m/m^2.
```

The length-two necklace space is

```text
N_2 =
 (direct_sum_i e_i(V tensor_E V)e_i) /
 <xy-yx : x,y are arrows in opposite directions>.
```

There are no loops, so choosing one arrow in each direction between an
unordered pair of vertices gives a basis of necklaces:

```text
dim N_2=sum_(i<j)B_1(i,j)B_1(j,i).                    (2.2)
```

Keller's Hochschild-homology theorem gives

```text
HH_0(A)=A/[A,A]=k^n
```

at finite global dimension.  Hence every proper quiver cycle, in particular
every length-two cycle, lies in `[A,A]` after passage to `A`.

Choose an endpoint-homogeneous minimal relation space

```text
R ~= I/(mI+Im).
```

Taking quadratic initial parts and then cyclic coinvariants gives a
surjection

```text
direct_sum_i e_i R e_i -> N_2.                         (2.3)
```

Indeed, lift an expression of a length-two cycle as a sum of commutators
from `A` to `kQ`, reduce modulo `m^3`, and pass to the cyclic quotient.
Quadratic parts of commutators vanish there.  What remains lies in `I`
modulo `m^3`; since `mI+Im` has length at least three, it is the quadratic
part of a minimal relation.  Relations with distinct endpoints have zero
image in `N_2`.

The standard relation/second-Ext correspondence gives

```text
dim e_i R e_i=dim Ext_A^2(S_i,S_i)=B_2(i,i).
```

Taking dimensions in (2.3) and using (2.2) proves (2.1).

The literature inputs are Happel--Zacharia,
`references/items/arxiv/1209.2093v1/source/Happel-Zacharia-global.tex`:
the no-loop statement is at lines 153--160 and 498--507, and Keller's
Hochschild theorem and its proper-cycle consequence are at lines 450--456
and 484--493.

## 3. Two simples and global dimension at most two

### Theorem

If `A` is split basic, has two simple modules, and `gldim(A)<=2`, then

```text
det P_A(u)=1
```

identically.

### Proof

Write

```text
B_1=[[0,a],[b,0]],       B_2=[[r,x],[y,s]]
```

with nonnegative integral entries.  Zacharia's global-dimension-two theorem
gives `det C(A)=1`; the hereditary case gives the same conclusion when the
global dimension is at most one.  Since `C=P_A(1)^(-1)` is entrywise
nonnegative, put

```text
alpha=a-x>=0,       beta=b-y>=0.
```

The determinant equation and the inverse are

```text
alpha beta=r+s+rs,                                      (3.1)
C=[[1+s,alpha],[beta,1+r]]
```

up to transpose.  Hence

```text
dim A=2+r+s+alpha+beta.                                 (3.2)
```

The loopless two-vertex quiver has `a+b` arrows and `2ab` composable
length-two paths, all returning to their starting vertices.  Only the
`r+s` diagonal minimal relations can have nonzero quadratic initial part.
Therefore

```text
dim A>=2+a+b+2ab-r-s.                                   (3.3)
```

Substituting `a=alpha+x`, `b=beta+y` into (3.2)--(3.3) gives

```text
2(r+s)>=x+y+2(alpha+x)(beta+y)
       >=2 alpha beta=2(r+s+rs).
```

Thus `rs=0`; equality then forces `x=y=0`.  Equation (3.1) reduces to
`ab=r+s`, and

```text
det P_A(u)
 =det [[1+ru^2,-au],[-bu,1+su^2]]
 =1+(r+s-ab)u^2+rsu^4
 =1.
```

Zacharia's theorem is at
`references/derived/text/zacharia-cartan-gldim-two.txt`, lines 88--115.

## 4. Strong coefficientwise interpolation is false

The more ambitious ansatz

```text
det P_A(u)=1+(1-u)Q_A(u),
Q_A(u) coefficientwise nonnegative,
```

is false for a connected finite-global-dimension algebra over `Q`.

Let `N=kQ/I`, where

```text
Q: 0 -> 1 -> 2 -> 3 -> 4 -> 0,
I=(path 0->1->2->3, path 2->3->4->0).
```

This is the cyclic Nakayama algebra with Kupisch series `(3,4,3,5,4)`;
put `A=N^op` for the left-module convention.  The projective indices in the
five minimal simple resolutions are

```text
[0,1,3,0], [1,2], [2,3,0], [3,4], [4,0].
```

Thus `dim A=19`, the simple projective dimensions are `(3,1,2,1,1)`, and

```text
P_A(u)=
[[1-u^3, 0,   u^2, 0,  -u],
 [-u,    1,   0,   0,   0],
 [0,    -u,   1,   0,   0],
 [u^2,   0,  -u,   1,   0],
 [0,     0,   0,  -u,   1]].
```

Exact expansion gives

```text
det P_A(u)=1-u^3+2u^4-u^5
          =1-u^3(1-u)^2,

(det P_A(u)-1)/(1-u)=-u^3+u^4.                         (4.1)
```

The coefficientwise claim fails, while the determinant itself stays
strictly positive:

```text
det P_A(u)>=1-108/3125=3017/3125
```

on `[0,1]`.

This was checked independently from the displayed resolutions by exact
rational QPA computation.  A separate exact `GF(2)` reconnaissance found no
open-unit root among 2,103 finite-global-dimension labeled cases in the
Happel, generalized-Green, Dynkin-Auslander, ADR, and one filtered/PBW
families.  That bounded search is supporting evidence only; it is not a
claim of zero-freeness beyond its explicit finite scope.

## 5. Lower Gröbner terms can kill an Anick cycle

The proposed reduction from a determinant-negative associated monomial
algebra to an unavoidable periodic syzygy in every fixed-tip deformation
cannot use ordinary overlap-cycle persistence: that persistence is false
over every field.

Use left-to-right path multiplication.  Let

```text
a,b:0->1,       c,d:1->0
```

and put

```text
A=kQ/(ac,ad,cb+da,ca+cb+db).
```

For length-left-lex order with `a<b<c<d`, the reduced Gröbner basis is

```text
ac, ad, da+cb, db+ca+cb, cbc, cbd,
```

with tips

```text
ac, ad, da, db, cbc, cbd.
```

All critical overlaps reduce to zero; the only new remainders produced by
the quadratic tips are `cbc` and `cbd`, and their remaining overlaps reduce
using the displayed six elements.  The associated monomial algebra is

```text
A_mon=kQ/(ac,ad,da,db,cbc,cbd).
```

Both algebras have normal basis

```text
e0,e1,a,b,c,d,bc,bd,ca,cb,bca,bcb
```

and common Cartan matrix in the right-projective convention,

```text
C=[[3,2],[4,3]],       det C=1.
```

The thread's left-projective convention gives the transpose
`[[3,4],[2,3]]`.  For the explicit right-module calculation below, write
`P_i=e_iA` and `S_i^r=P_i/rad(P_i)`.  The normal basis gives

```text
rad P0=aA direct-sum bA ~= S1^r direct-sum P1.
```

For `rad P1`, define

```text
phi:P0^2 -> rad P1,       phi(x,y)=cx+dy,
```

and let `psi:P1^2->P0^2` send the two projective generators to

```text
(b,a),       (a+b,b).
```

The relations give `phi psi=0`.  On the normal basis
`e1,c,d,ca,cb` in each copy of `P1`, the ten images under `psi` are

```text
(b,a), (bc,0), (bd,0), (bca,0), (bcb,0),
(a+b,b), (bc,bc), (bd,bd), (bca,bca), (bcb,bcb).
```

They are linearly independent over every field.  Since `phi` is onto and

```text
dim ker(phi)=2 dim(P0)-dim(rad P1)=10,
```

the sequence

```text
0 -> P1^2 -> P0^2 -> P1 -> S1^r -> 0
```

is exact.  Hence `pd(S1^r)=2`, while the displayed decomposition of
`rad P0` gives `pd(S0^r)=3`.  Thus `gldim A=3`.

For `A_mon`, however,

```text
rad P1=cA_mon direct-sum dA_mon,       dA_mon ~= S0^r,
```

so

```text
S0^r | Omega^2_(A_mon)(S0^r).
```

The tips `ad` and `da` form the overlap two-cycle

```text
ad -> da -> ad.
```

The lower tails in `A` glue the monomial `S0^r` summand into the other kernel
and turn the infinite order resolution into a nonminimal one whose tail
cancels.

Green--Hille--Schroll prove that `A` and `A_mon` have the same normal basis,
Cartan matrix, and order-resolution Betti numbers, while only the monomial
order resolution is necessarily minimal.  See
`references/items/arxiv/1707.07877v2/source/arxiv-source.tex`, lines
716--745, 1289--1295, and 1383--1412.

A second exact warning is the radical-square-zero algebra on

```text
x:0->1,       y,z:1->0.
```

In the same right-projective convention it has

```text
C=[[1,2],[1,1]],       det C=-1,
Omega(S0^r)=S1^r,      Omega(S1^r)=(S0^r)^2.
```

The thread's left-projective Cartan matrix is its transpose.
Its overlap graph is bipartite, so every ordinary overlap cycle has even
length.  Negative Cartan determinant therefore does not mean an odd-length
Anick cycle.

## 6. Consequences

The surviving Ext route is genuine interval nonvanishing, not
coefficientwise positivity of a partial Euler quotient.  The first
nontrivial coefficient has an algebra-specific cyclic-necklace orientation,
but that orientation does not extend coefficientwise.

The surviving Gröbner route must control all unit cancellations in the
nonminimal order resolution by a new sign-sensitive invariant.  The
existence or ordinary length parity of a monomial overlap cycle does not do
so.  Since every split-basic algebra has an associated monomial algebra with
the same Cartan matrix, the blanket assertion

```text
det C(A_mon)=-1 => gldim A=infinity
```

for every fixed-tip deformation is already equivalent to the split-basic
Cartan determinant conjecture.

## Canonical implications

- The quadratic coefficient of `det P_A(u)` is nonnegative, and the
  two-simple global-dimension-at-most-two interpolation determinant is
  identically one.
- Coefficientwise nonnegativity of
  `(det P_A(u)-1)/(1-u)` is refuted by a connected cyclic Nakayama algebra.
- Ordinary associated-monomial overlap cycles need not survive lower
  Gröbner terms, even over an arbitrary field.
