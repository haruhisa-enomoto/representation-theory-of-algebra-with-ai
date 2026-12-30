# The rank-five `C3+L2` partial-Auslander pattern is impossible

Date: 2026-08-18T18:03:31+09:00

Agent: codex; proof supplied by internal agent `sign_termination`, independently
audited by internal agent `audit_c3_l2` and lead codex

## Status

In the residue-normalized partial-Auslander setting of Claims 77, 81, and 82,
the cap-free exclusion below is proved/agent for split-basic
representation-finite hosts over an arbitrary field, allowing arbitrary
residue division algebras of the omitted indecomposables.  The symbolic
determinant, cofactor, and inverse identities have an exact verifier.  No
coefficient box, full factorization, or host realization is used.

## Valued block and determinant

Order the terminal chain and closed three-cycle by

```text
tau X0 outside,       tau X1=X0,
tau X2=X3,            tau X3=X4,       tau X4=X2.
```

The residue dimensions are constant on each component.  Write their reduced
ratio as `c_chain:c_cycle=h:k`, with `gcd(h,k)=1`, and put `H=hk`.  Valued
translation symmetry and the absence of irreducible endomorphisms give the
complete middle-term matrix

```text
Q=[ 0   0   kx  ky  kz;
    d   0   ky  kz  kx;
   hz  hx    0   a   0;
   hx  hy    0   0   a;
   hy  hz    a   0   0 ],
```

where `a,d,x,y,z` are arbitrary nonnegative integers.  Consequently

```text
R=I+P-Q
 =[ 1   1  -kx  -ky  -kz;
   -d   1  -ky  -kz  -kx;
  -hz -hx    1   -a    1;
  -hx -hy    1    1   -a;
  -hy -hz   -a    1    1 ].                           (1)
```

Set

```text
Q0=x^2+y^2+z^2,
P0=xy+xz+yz,
T=Q0-P0.
```

Exact integral expansion factors the determinant as

```text
det R=UV,
U=H(Q0+aP0)+(a-2)(a+1),
V=HT-(a+1)(d+1).                                      (2)
```

The equation `det R=-1` first forces `a<=2`.  Solving the two unit-factor
possibilities gives, up to rotation of the three-cycle, exactly

```text
(a,d,H;x,y,z)=
(0,0,1;1,1,1),
(0,3,3;1,0,0),
(1,0,1;1,1,0),
(1,1,3;1,0,0),                                        (3)
```

and every case has `(U,V)=(1,-1)`.  The `a=2` unit case is incompatible
with the equation for `V`.  This short Diophantine argument, rather than the
verifier, certifies exhaustiveness and the rotation reduction.

## Inverse-column obstruction

Let `A=R^{-1}=-adj(R)`.  Before specializing, four useful cofactors are

```text
adj(R)_00=-(a+1)U,
adj(R)_10=(a+1)(U+(a-2)V),
adj(R)_01=(a+1)U,
adj(R)_11=-(a+1)U.                                    (4)
```

On every branch in (3), columns zero and one contain respectively the
strictly negative entries

```text
A_10=-(a+1)(3-a),              A_01=-(a+1).
```

The exact inverse tables give a strictly negative entry in each remaining
column:

| branch in (3) | column 2 | column 3 | column 4 |
|---|---|---|---|
| first | `A_12=-k` | `A_13=-k` | `A_14=-k` |
| second | `A_12=-k` | `A_13=-2k` | `A_04=-k` |
| third | `A_02=-k` | `A_13=-3k` | `A_14=-k` |
| fourth | `A_12=-k` | `A_13=-2k` | `A_04=-k` |

Thus no column of `R^{-1}` is entrywise nonnegative.  If `F>=0` is
nilpotent, a topological ordering of its support has a first column `j` with
`Fe_j=0`.  The factorization

```text
RD=I+F,                    D>=0
```

would give `De_j=R^{-1}e_j>=0`, a contradiction.  Hence the `C3+L2`
pattern admits no determinant-negative terminating partial-Auslander
factorization.

## Verification and scope

Run

```text
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  experiments/cartan-determinant-counterexample/verify-rank-five-c3-l2-closure.py
```

The program checks (2), the identities (4), all four exact inverse matrices
under `hk=H`, and a negative entry in every inverse column.  It deliberately
does not replace the human Diophantine exhaustion above.

The argument is structurally useful for a closed cycle plus a short terminal
component: valuation symmetry reduces the determinant to integral norm
factors, and the unit equation becomes finite.  It does not automatically
extend to the remaining multi-terminal patterns, whose unit loci can remain
positive dimensional.

## Canonical implications

- Claim 105's cap-free closed list increases from fourteen to fifteen of the
  thirty restricted-translation patterns at omission rank five.
- The exact rank-five analytic frontier decreases from sixteen to fifteen
  patterns.
