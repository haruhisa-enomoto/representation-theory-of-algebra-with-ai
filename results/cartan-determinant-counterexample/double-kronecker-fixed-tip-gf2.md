# Computation: a determinant-negative double-Kronecker fixed-tip variety

Date: 2026-07-23T02:05:47+09:00
Agent: codex
Status: verified-computationally

## Question and scope

Let `Q` have `a,b:v0->v1` and `c,d:v1->v0`.  Over `GF(2)`, use QPA's
default length-left-lexicographic path order with `a<b<c<d`, and fix the tips

```text
ac, cb, da, db, bcad.
```

On the admissible bound-quiver locus, the reduced coefficient box is

```text
ac,
cb + u ca,
da + v ca,
db + w ca,
bcad + p ad + q bc + r bd,
```

with `u,v,w,p,q,r` in `GF(2)`.  The computation exhausts all 64 coefficient
assignments and checks the completely reduced Gröbner basis and its nontips
in QPA.

This is one exact fixed-tip variety over `GF(2)`.  It does not cover other
tip sets, coefficient fields, or stationary-path coefficients outside the
admissible bound-quiver locus.

## Conventions and encoding

Path products are read left to right and QPA computes right modules.  Hand
reduction of the critical overlaps gives four coefficients

```text
p+ru, q+rv, pv+rw, qu+rw.
```

They vanish exactly when

```text
p=ru, q=rv, r(w+uv)=0.
```

The program independently checks, for every coefficient assignment, that
these equations are equivalent to QPA returning exactly the five prescribed
tips and the twelve nontips

```text
v0,v1,a,b,c,d,ad,bc,bd,ca,bca,cad.
```

For each point of the variety it decomposes `Omega^2(S0)` and tests the
simple summand by QPA isomorphism.

## Implementation

- Program:
  [`double-kronecker-fixed-tip-gf2-python-qpa.py`](../../experiments/cartan-determinant-counterexample/double-kronecker-fixed-tip-gf2-python-qpa.py)
- Backend and version: `qpa-rust` Python binding `0.1.0`
- Field and module side: `GF(2)`, right modules
- Exact command:

```text
uv run python experiments/cartan-determinant-counterexample/double-kronecker-fixed-tip-gf2-python-qpa.py --output data/cartan-determinant-counterexample/double-kronecker-fixed-tip-gf2.json
```

- Nondeterminism: none

## Output

- Machine-readable artifact:
  `double-kronecker-fixed-tip-gf2.json`
- The program is the verifier.  Its assertions check the overlap equations,
  tips, nontips, dimension, Cartan matrix, and recurrence certificate at every
  point.

## Result

The equations cut out exactly 12 of the 64 coefficient assignments.  Four
points are genuinely inhomogeneous because their quartic relation has a
nonzero quadratic tail.  Every point has dimension 12 and Cartan matrix

```text
[[4,3],
 [3,2]],
```

whose determinant is `-1`.  At every point,

```text
Omega^2(S0) = S0 direct-sum M
```

with dimension vectors `(3,1)=(1,0)+(2,1)`.  The isomorphism test finds the
`S0` summand with multiplicity one.  Hence `pd(S0)=infinity` and all 12
algebras have infinite global dimension.  No case is unresolved, and this
fixed-tip variety contains no counterexample.

## Canonical implications

The Green--Hille--Schroll fixed-tip route does reach genuinely
inhomogeneous determinant-negative algebras in dimension 12, but this first
cell preserves a uniform second-syzygy obstruction.  Subsequent cells should
be selected to break that recurrence rather than merely to preserve the
negative Cartan matrix.
