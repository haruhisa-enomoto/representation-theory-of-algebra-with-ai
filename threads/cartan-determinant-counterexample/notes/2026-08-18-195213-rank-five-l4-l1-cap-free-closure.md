# The omission-rank-five `L4+L1` pattern is impossible

Date: 2026-08-18T19:52:13+09:00

Agent: codex; proof by internal agent `l4_l1_exact`, independently audited by
codex and internal agent `audit_l4_l1_closure`

## Status

The exclusion below is proved/agent. It is valid over an arbitrary base field
and arbitrary residue division algebras. There is no middle-multiplicity or
transition-coefficient bound.

## 1. Complete valued block

Use the restricted-translation pattern

```text
tau=(-,-,0,2,3)=L4+L1.
```

The four-chain has residue weight `h`, the terminal singleton weight `k`, and
`gcd(h,k)=1`. After positive square-root residue conjugation, order the chain
as `(0,2,3,4)` and the singleton last. The relation matrix has block form

```text
Rbar=[ B   -x ],
     [ -y'  1 ]

B=[ 1   1  -b  -a;
   -b   1   1  -b;
   -a  -b   1   1;
   -c  -a  -b   1],

x=(u,v,w,d)',            y=(r,u,v,w)'.                (1)
```

Here `a,b,c>=0`. The normalized quantities `u,v,w,r,d` are nonnegative;
every product around a valued closed path is an integer. In particular, all
quadratic forms and unit equations used below lie in the valuation lattice.
The conjugation preserves signs, determinants, diagonal entries, nilpotence,
and the topological-column cone.

Exact expansion gives

```text
det B=H K,
H=a+b^2-b-1,
K=a^2-ab+a-bc-2b-c-1.                                (2)
```

## 2. First-column cone

Suppose a chain vertex `t` is first in a topological order of a hypothetical
factorization

```text
R D=I+F,
F>=0 nilpotent,       D>=0,       D_ii>=1,
det R=det D=-1.                                       (3)
```

Write its inverse column in block coordinates as `(p,m)`, where
`p=(alpha,beta,gamma,delta)'>=0`, `m>=0`, and `p_t>=1`. Then

```text
Bp=e_t+xm,                   m=y'p.                   (4)
```

The cone `Bp>=0` is

```text
alpha+beta >= b gamma+a delta,
beta+gamma >= b(alpha+delta),
gamma+delta >= a alpha+b beta,
delta >= c alpha+a beta+b gamma.                      (5)
```

These inequalities give a cap-free reduction:

- `b>=2` forces `p=0`;
- `b=1,a>=2` forces `p=0`, while `b=a=1` leaves only a
  ray in `ker B` and cannot satisfy (4);
- `b=0,a>=2,c>=1` leaves only the ray `p=lambda e_2`;
- `b=0,a=1,c>=2` leaves `p=(0,beta,gamma,beta)'`;
- only `b=1,a=0`, `b=0,a=0`, and `b=0,a>=2,c=0`
  require further equations.

An internal first column has `m>0`. Put `C=adj(B)` and
`Delta=det B`. Block adjugation and `det R=-1` give

```text
m=-(y'C)_t,
Delta p=C e_t+(Cx)m,
y'C x=Delta+1.                                        (6)
```

The valuation-lattice unit equations in (6) make the remaining analysis
finite even though the original multiplicities are unbounded.

## 3. Exact branch exhaustion

### The branch `b=1,a=0`

Here `Delta=2c+3`. Columns `t=0,2` fail directly. For `t=1`, a cofactor
comparison forces `alpha=0` and

```text
(2u-v+w-2d)m=1,
m(2-E)=2u+v+w,
E=2uv+2ud+v^2+2vw+w^2+2wd.                            (7)
```

The nonnegative integer `E` must equal one, leaving
`u=v=d=0,w=1,r=2`. For `t=3`, the positive integral form

```text
Phi=2u^2+uv+3uw+v^2+vw+2w^2<=2                       (8)
```

has only four nonnegative valuation roots. Diagonal and determinant signs
leave `u=v=d=0,w=1,r=2` or `u=1,v=w=d=0,r=1`.

### The branch `b=0,a=1`

The determinant factors as

```text
det R=-(c-1)(u-v+w)^2.                                (9)
```

Thus a negative unit determinant forces `c=2`, `h=k=1`, and
`|u-v+w|=1`. Equations (4) leave exactly

```text
t=1: (u,v,w,d)=(0,0,1,0),
t=2: (u,v,w,d)=(0,1,0,0),                             (10)
```

with arbitrary `r`.

### The branches `b=0,a>=2`

For `c>=1`, the cone ray makes `t=1` impossible and forces at `t=2`

```text
(a,c,r,u,v,w,d)=(2,1,0,0,1,0,0).                     (11)
```

For `c=0`, set

```text
L=v-au-(a^2-1)d-w,
E=r(u+ad)+v^2+wd.
```

The exact equations for `t=1,2,3` respectively give a positive adjugate
column, `mL=1+Delta beta` with `E+beta=1`, and `L>0` together with `m<0`.
For `t=0`, they force `E=v^2=1` and then `m=-a`. Hence this entire unbounded
stratum has no additional first column.

### The branch `a=b=0`

At the terminal chain vertex `t=0`, equations (6) force

```text
a=b=c=r=0,               R e_0=R^(-1)e_0=e_0.        (12)
```

This is a categorical identity deletion.

For `t=1`, the first cofactor is

```text
alpha=1-u^2-vw-d(w-v)>=0.                             (13)
```

If `w<v`, valuation-lattice integrality gives the strict estimate

```text
u^2-d(v-w)
  > u^2-u(v-w)+(v-w)^2
  =hk(U^2-UQ+Q^2)>=1,
```

contradicting (13). Thus `w>=v`; the unit equations leave
`u=1,v=w=d=0,r=2`.

For `t=2`, equation (6) explicitly gives

```text
m=u-v-r-cw>0,                                         (14)
```

so `u>v`. The remaining coordinate equations force
`v^2=1`, then `c=r=w=d=0` and `u=2`.

For `t=3`, the first cofactor gives the positive-definite `A_2` form

```text
T=u^2+v^2+w^2-uv+uw-vw<=1,
2T=(u-v)^2+(v-w)^2+(u+w)^2.                           (15)
```

Its six nonnegative valuation roots are

```text
(0,0,0),(0,0,1),(0,1,0),(0,1,1),(1,0,0),(1,1,0).
```

Five fail a diagonal or another column cofactor. The sole surviving
first-column family is

```text
a=b=u=v=d=0,       h=k=w=1,       r=2,       c>=0.    (16)
```

The independent audit checked all six root substitutions explicitly.

## 4. Final certificates

Every nonidentity family left by the branch analysis, except (16), has an
entrywise nonnegative row in `adj(R)`. Since `det R=-1`, the corresponding
row of `R^(-1)` is entrywise nonpositive. Multiplication by `I+F>=0` then
makes the same row of `D` nonpositive, contradicting `D_ii>=1`.

The exact residual families and certificate rows are:

| `a,b,c,u,v,w,r,d` constraints | adjugate row |
|---|---:|
| `0,1,*,0,0,1,2,0` | 0 |
| `0,1,*,1,0,0,1,0` | 0 |
| `0,0,*,1,0,0,2,0` | 0 |
| `0,0,0,2,1,0,0,0` | 2 |
| `1,0,2,0,0,1,*,0` | 0 |
| `1,0,2,0,1,0,*,0` | 0 |
| `2,0,1,0,1,0,0,0` | 0 |

If the singleton is first, the cap-free block argument similarly forces

```text
u=v=w=d=0,              R e_1=R^(-1)e_1=e_1.         (17)
```

Both identity cases (12) and (17) delete categorically to Claim 104: after
adjoining the isolated object to the generator, the remaining quotient-Hom
block and transition block are the corresponding principal blocks of `D`
and `F`.

Finally, in family (16),

```text
R^(-1)=
[-1    -1    1   -1   0;
 -c-2  -c-1  c+2 -c-2 1;
  2     1   -1    1   0;
 -2    -1    2   -1   0;
 -c    -c    c   -c   1].                            (18)
```

Its only possible first column is column `4`, equal to
`(0,1,0,0,1)'`. Adding any nonnegative multiple of this column changes only
rows `1,4`; every other inverse column retains a negative entry in rows
`0,2,3`. Hence there is no second topological column.

These alternatives exhaust all five possible first vertices, so (3) cannot
hold in the `L4+L1` pattern.

## Verification

The exact symbolic verifier

```text
experiments/cartan-determinant-counterexample/
  verify-rank-five-l4-l1-closure.py
```

checks the block determinant and adjugate identities, both finite root lists,
the residual nonpositive rows, and the exceptional second-column
certificate. The inequalities and valuation-lattice deductions above are the
cap-free proof; the old cap-two and cap-three streams are regression evidence
only.

## Canonical implications

- Add `L4+L1` to Claim 105's cap-free exclusions.
- Sixteen of the thirty omission-rank-five patterns are now impossible;
  fourteen remain an exact analytic frontier, not factorizations or host
  realizations.
