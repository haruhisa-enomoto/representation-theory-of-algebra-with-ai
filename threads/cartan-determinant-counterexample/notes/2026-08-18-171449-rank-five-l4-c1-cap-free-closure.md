# The omission-rank-five `L4+C1` pattern has no negative terminating branch

Date: 2026-08-18T17:14:49+09:00

Agent: codex; proof by internal agent `counterexample_compiler`, independently
audited by lead codex and internal agent `l4c1_audit`

## Status

The exclusion below is proved/agent. It is valid over an arbitrary base field
and arbitrary residue division algebras. No middle-multiplicity cap,
transition-coefficient cap, or host census enters the proof.

## 1. The complete valued block

Label the terminal chain by

```text
tau X0=X1,   tau X1=X2,   tau X2=X3,
tau X3 outside the omitted set,
```

and let `X4` be fixed by the restricted translation. The four chain vertices
have the same residue weight. Write `x,y` for the two original integral
cross-component multiplicities and `p,q` for the two component weights, so
valued mesh balance gives `qy=px`. Positive diagonal conjugation makes both
cross-component entries equal to

```text
s=sqrt(xy),                 T=s^2=xy in Z_{>=0}.
```

It preserves nonnegativity, nilpotence, zero columns, diagonal entries,
determinants, and the identity `RD=I+F`. The normalized mesh block is therefore

```text
R=[ 1  -c  -b  -a  -s;
    1   1  -c  -b  -s;
   -c   1   1  -c  -s;
   -b  -c   1   1  -s;
   -s  -s  -s  -s   2 ],                            (1)
```

where `a,b,c` and `T` are nonnegative integers. Thus (1) covers every actual
valued block in this pattern, not only the unvalued case.

## 2. Determinant factorization

Exact expansion gives

```text
det R=U V,                                             (2)

U=a(c+1)-b^2+bc-b+2c+1,
V=(b-3c-2)T-2b-2c^2+2c+2.                            (3)
```

Both factors are integers. If `T=0`, then `V` is even, so `det R` cannot be
`-1`. Every determinant-negative unit branch consequently has

```text
s>0,                  {U,V}={1,-1}.                  (4)
```

## 3. Every possible first column is obstructed

Put `J=adj(R)`. Under `det R=-1`, one has `R^{-1}=-J`. If vertex `j` is first
in a topological ordering of the support of the nonnegative nilpotent matrix
`F`, then

```text
D e_j=R^{-1}e_j>=0.
```

Thus every entry of column `j` of `J` would have to be nonpositive. The
following exact cofactors suffice:

```text
J_00= (c+1)V,                 J_30=-(c+1)V;

J_31= (b+1)V,                 J_41= s(c+1)U;

J_32=-(b+1)V,                 J_42=-s(b-c)U;

J_33= (c+1)V,                 J_43= s(c+1)U;

J_04= s(c+1)U,                J_14=-s(b-c)U.          (5)
```

For `j=0`, the two displayed entries have opposite nonzero signs. For `j=1`
or `j=3`, nonpositivity of the first displayed entry forces `V=-1` and
`U=1`, making the second positive. For `j=2`, it forces `V=1`, `U=-1`, and
then `b<=c`; but

```text
U=a(c+1)+b(c-b)+(2c-b)+1>=1,                        (6)
```

a contradiction. The same argument for `j=4`, with the two factors reversed,
again forces `U=-1` and `b<=c`, contradicting (6).

A nonnegative nilpotent matrix has acyclic support and hence has such a first
zero column. No column is possible, so there is no factorization

```text
RD=I+F,       F>=0 nilpotent,       D>=0,       D_ii>=1,
det R=det D=-1.
```

This is a cap-free zero-column obstruction.

## Verification

The exact symbolic verifier

```text
experiments/cartan-determinant-counterexample/
  verify-rank-five-l4-c1-closure.py
```

checks (2), every cofactor in (5), and the sign certificates. Its additional
box `0<=a,b,c,T<=30` is only a finite sanity check of the symbolic proof.

## Canonical implications

- Add `L4+C1` to Claim 105's cap-free exclusions.
- Fourteen of the thirty omission-rank-five patterns are now impossible;
  sixteen remain an exact analytic frontier, not realizations.
