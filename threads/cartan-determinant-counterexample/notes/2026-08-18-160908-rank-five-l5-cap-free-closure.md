# The omission-rank-five `L5` pattern has no negative terminating branch

Date: 2026-08-18T16:09:08+09:00

Agent: codex; proof and exact classification by lead codex, independently
audited by internal agents `counterexample_compiler` and `sign_termination`

Status: proved/agent.  There is no multiplicity or transition-coefficient
bound.

## 1. Statement

Work in the residue-normalized partial-Auslander setting of Claims 77, 81,
82, and 105.  Suppose that the five omitted indecomposables form one
restricted-translation chain `L5`.  Then there is no factorization

```text
R D=I+T,       T>=0 nilpotent,
D>=0,          D_ii>=1,
det R=det D=-1.                                      (1)
```

Thus `L5` can be removed from Claim 105's pre-checkpoint nineteen-pattern
exact frontier.

## 2. Exact mesh block

Order the chain so that

```text
tau=(-,0,1,2,3).
```

All five residue dimensions are equal along this single chain.  The valued
mesh equalities are therefore ordinary equalities of nonnegative integer
middle multiplicities.  With `a,b,c,d>=0`, they give exactly

```text
    [ 1   1  -a  -b  -c ]
    [-a   1   1  -a  -b ]
R = [-b  -a   1   1  -a ].                           (2)
    [-c  -b  -a   1   1 ]
    [-d  -c  -b  -a   1 ]
```

Direct expansion gives

```text
det R=-F G,                                           (3)

F=ab+ac+2a-b^2-b+c+1,

G=a^3+a^2b+a^2c-a^2d+a^2-ab^2+2abc+ac+ad-2a
  -b^3+b^2-bc-bd+2b+c^2-c+d-1.
```

Since `F,G` are integers, `det R=-1` is equivalent to

```text
F=G=epsilon,       epsilon in {1,-1}.                 (4)
```

## 3. A finite divisor reduction

Put

```text
K=a^2-a+b-1,       G=G_0-Kd.                         (5)
```

Assume first that `K!=0`.  Equation (4) makes `K` divide `G_0-epsilon`.
Write formally `b=k-a^2+a+1`, and let `f_0,g_0` be the constant terms in
`k` of `F-epsilon` and `G_0-epsilon`.  The actual value `k=K` also makes
`K` divide both `f_0` and `g_0`.  Exact polynomial division gives

```text
(a+1)^2 g_0
  =(f_0+2 epsilon)f_0
   -epsilon(a^2+2a-epsilon+1).                       (6)
```

Consequently

```text
epsilon= 1:   K divides a(a+2),
epsilon=-1:   K divides (a+1)^2+1.                   (7)
```

This small divisor is enough to classify every nonnegative integral
solution of (4).

For `epsilon=1`, equation `F=1` reads

```text
(a+1)c=b(b+1-a)-2a.                                  (8)
```

For `a>=1`, nonnegativity forces `b>=a+1`, hence `K>=a^2`.  If `a>=3`,
then `K>a(a+2)/2`; (7) forces `K=a(a+2)` and hence `b=3a+1`.  Equation
(8) then gives

```text
c=6a+2/(a+1),
```

which is not integral for `a>=3`.  For `a=2`, the possible divisors are
`K=4,8`, and (8) gives respectively `c=2/3,38/3`.  For `a=1`, the two
possibilities `K=1,3` survive.  Treating `a=0`, `K=0`, and the unique
negative `K` case directly gives the complete list

```text
(a,b,c,d)=(0,b,b(b+1),b^3+b^2+b+2),   b>=0, b!=1;
(a,b,c,d)=(0,1,2,d),                    d>=0;
(a,b,c,d)=(1,2,1,0), (1,4,7,10).                    (9)
```

For `epsilon=-1`, equation `F=-1` factors as

```text
(a+1)c=(b+2)(b-a-1).                                (10)
```

Thus `b>=a+1` and `K>=a^2`.  For `a>=3`, (7) and
`K>((a+1)^2+1)/2` force `K=(a+1)^2+1`.  The small cases `a=0,1,2` are
read directly from the divisors of `2,5,10`; two apparent solutions give
`d=-2` and are discarded.  The complete nonnegative list is

```text
(a,b,c,d)=(0,2,4,4);
(a,b,c,d)=(a,3a+3,6a+10,10a+24),      a>=0.         (11)
```

For completeness, `K=0` can only occur at `(a,b)=(0,1)` or `(1,1)`.
The second is incompatible with `F=+-1`; the first gives `G=(c-1)^2`,
and therefore only the `epsilon=1` family in (9).  The only compatible
negative `K` case is `(epsilon,a,b,c,d)=(1,0,0,0,2)`, already in (9).

## 4. Every first inverse column fails

Let `A=R^(-1)`.  Since `det R=-1`, it is computed integrally as
`A=-adj(R)`.  In the negative-sign family (11), the five diagonal entries
of the general family are

```text
-a^2-2a-2,
-16a^2-37a-37,
-36a^2-87a-97,
-16a^2-37a-37,
-a^2-2a-2.                                          (12)
```

They are all negative.  The exceptional point `(0,2,4,4)` likewise has
diagonal `(-1,-7,-17,-7,-1)`.

For the positive-sign family with `a=0,b>=2`, columns `0,1,2,3,4` have,
respectively, the following negative entries:

```text
A_10=-(b-1)(b+2),
A_01=-b^2-b+1,
A_12=-2b^3-4b^2+1,
A_03=-b^2-b+1,
A_14=-b^2-b+1.                                     (13)
```

At `b=0`, every diagonal entry is `-1`.  At the exceptional `b=1`, the
diagonal is `(0,d-1,d-1,d-1,0)`; columns `1,2,3` have the fixed negative
entries `A_01=A_42=A_03=-1`, while columns `0,4` fail the diagonal bound.
At each of the remaining two points in (9), columns `0,1,2,3,4` have a
negative entry in rows `1,0,1,0,1`, respectively.

Hence no column of `A` is entrywise nonnegative with diagonal entry at least
one.  But a nonnegative nilpotent matrix `T` has a zero column.  If column
`j` is zero, (1) gives

```text
D e_j=A e_j,
```

contradicting `D>=0` and `D_jj>=1`.  This proves the statement.

## 5. Verification

The exact symbolic verifier checks (2)--(13), every displayed solution
family, all inverse signs, and an independent bounded sanity screen:

```text
env UV_CACHE_DIR=/tmp/cartan-uv-cache \
  uv run python \
  experiments/cartan-determinant-counterexample/\
verify-rank-five-l5-closure.py
```

It returns

```text
rank-five L5 symbolic verifier: PASS
```

The divisor proof, not the bounded sanity screen, supplies exhaustiveness.
Both independent audits rederived the determinant factorization, divisor
reduction, finite small cases, and inverse-column signs.  They found no
fatal issue.

## Canonical implications

- Add `L5` to Claim 105's cap-free exclusions.
- The exact omission-rank-five analytic frontier loses one pattern; no host
  algebra or full negative factorization is produced.
