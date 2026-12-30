# External-Hom τ-Hochschild intervals in rank two

Date: 2026-07-24T09:22:41+09:00
Agent: codex; proof attack supplied by internal agent
`tau_general_coefficients`, independently audited and corrected by
`audit_tau_mixed_coefficients` and lead codex

Status: proved/agent for the new deductions; proved/literature for the
quoted τ-Hochschild formulas; verified-computationally for the exact finite
tables

## Result

Let `A` be split basic and finite dimensional over the campaign field, let
`d=gldim A`, and use

```text
C_(y,x)=dim e_y A e_x,
B_i(y,x)=dim Ext_A^i(S_x,S_y).
```

Write `X_r` for the matrix of composition vectors of the left syzygies
`Omega^r S_x`, and `Z_s^T` for the matrix of composition vectors of the
cosyzygies `Sigma^s S_y`.  Thus

```text
C B_i=X_i+X_(i+1),
B_i C=Z_i+Z_(i+1).
```

External-Hom coefficient bimodules give new necessary rank intervals.
They strictly exclude the old Claim 12 table, but exact determinant-negative
formal tables still survive in both rank-two branches.  Consequently this
coefficient package is stronger than all previously recorded rank
inequalities without orienting the Cartan determinant.

## The universal cokernel interval

For finite-dimensional left modules `M,N`, give

```text
[M,N]=Hom_k(M,N)
```

the bimodule structure `(a f b)(m)=a f(bm)`.  Tensor-Hom adjunction applied
to Happel's projective bimodule resolution gives

```text
HH^i(A,[M,N]) = Ext_A^i(M,N).                        (1)
```

The point requiring care is that τ-Hochschild cohomology is not merely a
vector space of nonnegative dimension.  If

```text
A_n(L)=Hom_(A^e)(P_n,L),
Q_n(L)=coker(delta_n:A_(n-1)(L)->A_n(L)),
h_n(L)=HH^n(A,L),
```

and the same letters denote dimensions, then

```text
Q_n=A_n-Q_(n-1)+h_(n-1),
A_n-Q_n=Q_(n-1)-h_(n-1)=rank(delta_n).
```

Moreover `HH^n(A,L)` is a subquotient of the τ-cokernel in the same
cochain degree.  Hence every actual coefficient satisfies

```text
0 <= h_n <= Q_n <= A_n.                              (2)
```

The upper bound in (2) was omitted in the first scratch report.  Its
independent audit materially changed the conclusion about Claim 12.

## One-sided syzygy and cosyzygy families

Put `B_j=0` for `j>d`.  For `r>=1`, define

```text
Q^L_(0,r)=X_r,
Q^L_(n,r)=B_n X_r-Q^L_(n-1,r)+B_(r+n-1),

Q^R_(0,r)=Z_r,
Q^R_(n,r)=Z_r B_n-Q^R_(n-1,r)+B_(r+n-1).
```

Equation (1), dimension shifting, and (2) give the complete entrywise
intervals

```text
B_(r+n) <= Q^L_(n,r) <= B_n X_r,
B_(r+n) <= Q^R_(n,r) <= Z_r B_n                    (3)
```

for `0<=n<=d`, together with

```text
Q^L_(d,r)=Q^R_(d,r)=0.
```

For `n>=1`, the entries of these matrices are respectively

```text
dim HH_tau^n(A,Hom_k(Omega^r S_x,S_y)),
dim HH_tau^n(A,Hom_k(S_x,Sigma^r S_y)).
```

At `r=1`, the recurrences reduce to the old opposite-side syzygy
recurrences.  For higher `r`, (3) is genuinely stronger.

## Mixed syzygy--cosyzygy family

For `r,s>=1`, set

```text
L_(x,y)^(r,s)=Hom_k(Omega^r S_x,Sigma^s S_y),
A_n^(r,s)=Z_s B_n X_r.
```

For `i>=1`,

```text
HH^i(A,L_(x,y)^(r,s))
 =Ext_A^(r+s+i)(S_x,S_y).
```

Starting from `Q_d^(r,s)=0`, the CLMS recurrence determines

```text
Q_(n-1)^(r,s)
 =A_n^(r,s)+B_(r+s+n-1)-Q_n^(r,s)       (2<=n<=d),

H_(r,s)=Q_1^(r,s)-A_1^(r,s)+A_0^(r,s).
```

Equivalently, the ordinary Hom matrix is

```text
H_(r,s)
 =Z_s C^(-1)X_r
  +sum_(i>=1)(-1)^(i+1)B_(r+s+i).
```

The complete necessary intervals are

```text
0 <= H_(r,s) <= A_0^(r,s),
B_(r+s+n) <= Q_n^(r,s) <= A_n^(r,s)     (1<=n<=d).
                                                               (4)
```

These formulas use actual coefficient bimodules, while their forced
dimensions depend only on the displayed rank data.

## Exact correction to Claim 12

Claim 12's table has

```text
C=[[2,3],[3,4]],

B_0=I,
B_1=[[0,2],[2,0]],
B_2=[[5,1],[1,3]],
B_3=[[6,0],[0,5]],
B_4=[[0,4],[4,0]],
B_5=[[4,0],[0,1]].
```

Its one-sided `Q` matrices are nonnegative, but six independent entries
violate the upper cokernel bounds in (3).  For example,

```text
Q^L_(2,2)=[[26,2],[14,13]],
B_2 X_2 =[[30,8],[20,10]].
```

The lower-right entry would require a cokernel of dimension `13` inside a
cochain term of dimension `10`.  The exact verifier checks all six
one-sided defects and the equivalent six lower-endpoint failures.

The mixed family also excludes the table:

```text
H_(2,2)=[[4,10],[10,-3]],
Q_1^(2,2)=[[54,30],[30,-1]],

H_(2,3)=[[30,-2],[10,14]],
H_(3,2)=[[30,10],[-2,14]].
```

There are mixed upper-bound defects as well, including

```text
Q_2^(1,2)(2,1)=40>A_2^(1,2)(2,1)=38.
```

Thus Claim 12 remains a valid countermodel to its explicitly listed older
constraints and to bare Stasheff identities, but it is not the rank table
of an actual algebra satisfying the complete τ-Hochschild coefficient
intervals.  Its earlier description as leaving only completed-cobar
finiteness unexploited is superseded.

## Exact formal survivors

The exclusion is table-specific.  The following symmetric table passes
all old constraints and every interval (3)--(4):

```text
C=[[2,3],[3,4]],       det C=-1,

B_0=I,
B_1=[[0,3],[3,0]],
B_2=[[4,3],[3,6]],
B_3=[[9,0],[0,9]],
B_4=[[0,3],[3,0]].
```

The following nonsymmetric table does likewise:

```text
C=[[2,3],[5,7]],       det C=-1,

B_0=I,
B_1=[[0,3],[5,0]],
B_2=[[14,2],[2,1]],
B_3=[[14,0],[0,4]],
B_4=[[0,4],[8,0]],
B_5=[[8,0],[0,0]].
```

Both satisfy the terminating left/right syzygy recurrences,
`B_i<=X_i,Z_i`, the no-loop shape, and the quadratic-necklace inequality.
The first lies in the symmetric split-isotropic branch.  The second lies
in the nonsymmetric negative-hyperbolic branch and would have
`chi HH^*=6` if realized.

These are numerical countermodels only.  They construct no algebra,
syzygy or cosyzygy modules, common `A^e`-linear differential, or
coefficient actions.  Compatibility among the coefficient functors and
the shared bimodule differential remains available to a proof.

## Scope of the no-go

The same interval correction adds no condition for the controlled
telescoping classes: Hom coefficients with projective source or injective
target, coinduced cohomological and dual induced homological coefficients,
regular/dual-regular coefficients, semisimple layers, induced projective
bimodules, and the audited dual bimodule syzygies.  Their cokernel ranks
are entries, pairings, or traces of the already nonnegative `X_i,Z_i`.

This does not cover arbitrary radical ideals, arbitrary external-Hom
coefficients with uncontrolled Ext, `A^e` in the cohomological variance,
Serre-tensor coefficients, or natural compatibility between different
coefficient functors.

## Evidence and reproduction

The source is Cibils--Lanzilotta--Marcos--Solotar,
*Happel's question, Han's conjecture and τ-Hochschild (co)homology*,
arXiv:2509.05135v2.  The load-bearing local TeX locators are:

- assumptions: line 234;
- definitions and duality: lines 280--335;
- cokernel/kernel realization: lines 388--465;
- Happel terms and simple Ext components: lines 482--617;
- finite-global-dimension endpoint vanishing: lines 627--641;
- arbitrary-coefficient dimension formulas: lines 701--799.

The exact verifier is

```text
experiments/cartan-determinant-proof/
verify-tau-general-coefficient-boundary.py
```

Run from the repository root:

```text
uv run python \
  experiments/cartan-determinant-proof/\
  verify-tau-general-coefficient-boundary.py

uv run ruff check \
  experiments/cartan-determinant-proof/\
  verify-tau-general-coefficient-boundary.py

uv run ruff format --check \
  experiments/cartan-determinant-proof/\
  verify-tau-general-coefficient-boundary.py
```

The recorded run used Python 3.12.11 and Ruff 0.15.22.  It uses exact
standard-library integer arithmetic.  It checks every displayed identity,
the complete old package, every lower and upper interval for both
survivors, all Claim 12 defects stated above, and an independent table
showing that the one-sided family is stronger than the old package.

## Canonical implications

- Claim 12 is corrected: its explicit old-constraint and bare
  `A_infinity` statements remain true, but its rank table is now excluded
  one-sidedly and mixedly.
- General external-Hom coefficients are no longer an unaudited rank-two
  opportunity.  The controlled syzygy/cosyzygy families leave formal
  survivors in both determinant-negative branches.
- A surviving coefficient proof must exploit common differentials,
  multiplication, extension classes, or natural compatibility not encoded
  by independent dimension intervals.
