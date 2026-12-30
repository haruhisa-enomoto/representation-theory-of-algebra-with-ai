# Cap-free first-column strata in the rank-five `L3+L2` pattern

Date: 2026-08-18T14:46:53+09:00

Agent: codex; symbolic proof supplied by internal agents `sign_termination`
and `l3l2_symbolic`, audited and synthesized by lead codex

## Status

The pure-column deletion, the two cap-free first-column classifications, and
their coordinate Farkas certificates are proved/agent.  They do not close the
whole `L3+L2` pattern.  The residual parameter gates are stated exactly
below.  No coefficient cap or bounded compiler output enters the proof.

## 1. Matrix and certificate

Write the restricted translation as

```text
0 -> 1 -> 2 -> outside,          3 -> 4 -> outside.
```

If the reduced residue-weight ratio of the chains is `h/k`, with coprime
`h,k>=1`, every integral residue-normalized mesh block is

```text
R=[ 1   -a   -d   -kz   -y;
    1    1   -a   -kw  -kz;
   -a    1    1   -kx  -kw;
   -hw  -hx   -e    1   -b;
   -hz  -hw  -hx    1    1 ],                         (1)
```

with all eight letter parameters nonnegative integers.  Assume

```text
det R=-1,                         A=R^(-1)=-adj(R).     (2)
```

A first topological column `j` must have

```text
v=Ae_j>=0,                        v_j>=1.              (3)
```

There is a useful exact coordinate Farkas certificate.  If `v_i=0` but
`A_(i,l)<0`, then no nonnegative coefficient `lambda` can make

```text
Ae_l+lambda v>=0.                                      (4)
```

Indeed `q=A^T e_i` satisfies `R^Tq=e_i>=0`, `q_j=0`, and `q_l<0`; pairing
with `Ru=e_l+lambda e_j`, `u>=0`, gives `u_i=q_l<0`.

The pure terminal conditions are

```text
j=4: w=y=z=b=0,                 x arbitrary;
j=2: a=d=e=x=0.                                     (5)
```

Then `Re_j=Ae_j=e_j`, so Claim 104's categorical isolated-column deletion
closes both branches.

## 2. Every terminal-`L2` first column with `w=x=0` is impossible

Take `j=4`, `w=x=0`.  If `z=0`, the `(2,4)` cofactor is
`(a+1)y`; eligibility forces `y=0`.  Block triangularity and `det R=-1`
then force `b=0`, giving the pure column (5).

Suppose `z>0`.  The decisive cofactors are

```text
adj(R)_(2,4)=(a+1)(kz(a+b-1)+y),
adj(R)_(1,4)=kz-y                  when a=b=0.          (6)
```

Because `A=-adj(R)`, their signs leave exactly

```text
(i) a+b=1, y=0;
(ii) a=b=0, y=kz.                                      (7)
```

Put `T=d+ekz`.  The diagonal condition gives `T>=2`.  In case (ii),

```text
det R=(T-1)(hkz^2-1)>=0.
```

In case (i),

```text
det R=(T-1)(hkz^2-2).
```

Thus determinant `-1` forces

```text
h=k=z=1,                   T=2,                   d+e=2. (8)
```

For `(a,b)=(0,1)`, the inverse is

```text
[ -d   d+2  -d-2  -d-1   1;
   1    -1     2      1   0;
  -1     1    -1     -1   0;
  -1     2    -2     -1   1;
 1-d     d    -d     -d   1 ].                         (9)
```

Its first column is `Ae_4=(1,0,0,1,1)^T`.  Rows one and two vanish there
and contain a negative entry in every prospective second column, so (4)
excludes all four choices.  For `(a,b)=(1,0)`, row two of the inverse is

```text
[-1,0,-1,-1,0],
```

which is entrywise nonpositive and excludes the full factorization.  Hence
the entire `j=4,w=x=0` stratum is closed.

## 3. Every internal-`L2` first column with `a=w=0` is impossible

Take `j=3`, `a=w=0`.  The `(4,3)` cofactor is

```text
adj(R)_(4,3)=d hkxz+d+hk(x^2+xz+z^2)-1.              (10)
```

Eligibility makes (10) nonpositive.  Integrality leaves only:

```text
d=x=z=0;
d=1,x=z=0;
d=0, h=k=1, (x,z)=(1,0) or (0,1).                    (11)
```

The first line makes `Re_3=e_3+e_4`, a pure internal AR column which Claim
82 forbids as the zero first transition column.  The second has
`det R=ey>=0`.  The `(x,z)=(0,1)` branch forces a zero diagonal inverse
entry.  In the last branch,

```text
det R=(e-1)(y-1),
```

so (2)--(3) force `e=0,y=2`, while `b>=0` remains free.  The inverse is

```text
[ -1    2    -2    0    -2;
   1   -1     2    0     2;
  -b    b   1-b    1    -b;
 1-b  b-1   2-b    1   2-b;
  -1    1    -1    0    -1 ].                         (12)
```

Here `Ae_3=(0,0,1,1,0)^T`.  Rows zero, one, and four vanish on this column
and supply the coordinate certificates (4) for each of columns `0,1,2,4`.
Thus the whole positive-dimensional `j=3,a=w=0` family is impossible.

## 4. Exact residual gate

The unresolved first-column cases are exactly

```text
nonpure j=4 with x+w>0;
j=3 with a+w>0;
j=0,1,2 in the L3 component.                           (13)
```

The direct extension of (10) fails.  In general,

```text
adj(R)_(4,3)=C_0
 +d[(a+1)-hk(aw^2+w(x+z)-xz)],                         (14)
```

and the coefficient of `d` has either sign and arbitrarily large magnitude.
The other four cofactor inequalities and `det R=-1` must therefore be used
simultaneously.  Existing bounded cones are consistent with a nonpositive-
row conclusion but are not evidence for it.

## Verification

Run

```bash
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  experiments/cartan-determinant-counterexample/verify-rank-five-l3-l2-strata.py
```

to check every determinant, cofactor, inverse, and matrix identity above in
exact symbolic arithmetic.

## Canonical implications

- Refine Claim 105's `L3+L2` frontier to the three residual gates (13).
- Use simultaneous cofactors or a parameter-dependent Farkas functional;
  single positive-quadratic cofactor bounds cannot finish the family.
