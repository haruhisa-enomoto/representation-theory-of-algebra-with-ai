# The omission-rank-five `L3+L2` pattern has no negative terminating branch

Date: 2026-08-18T16:09:28+09:00

Agent: codex; cap-free case proofs by internal agent `sign_termination`,
with contributions by lead codex and independent audits by internal agent
`counterexample_compiler`

## Status

The exclusion below is proved/agent.  It is valid over an arbitrary base
field and arbitrary residue division algebras.  No middle-multiplicity cap,
transition-coefficient cap, or bounded compiler output enters the proof.

## 1. Exact valued block and first-column criterion

Order the restricted translation as

```text
0 -> 1 -> 2 -> outside,          3 -> 4 -> outside.
```

Let the reduced residue-weight ratio of the two chains be `h/k`, with
coprime positive integers `h,k), and put `H=hk).  The complete
residue-normalized mesh block is

```text
R=[ 1   -a   -d   -kz   -y;
    1    1   -a   -kw  -kz;
   -a    1    1   -kx  -kw;
   -hw  -hx   -e    1   -b;
   -hz  -hw  -hx    1    1 ],                         (1)
```

where all eight letter parameters are nonnegative integers.

Suppose a negative terminating factorization existed:

```text
RD=I+F,       F>=0 nilpotent,
D>=0,         D_ii>=1,              det R=det D=-1.   (2)
```

A nonnegative nilpotent matrix has acyclic support and hence a zero column
in a topological order.  If that first vertex is `j), then, with
`A=R^(-1)=-adj(R)),

```text
v=Ae_j>=0,                         v_j>=1,             (3)
Rv=e_j.                                                   (4)
```

The five possible values of `j` are disjoint and exhaustive.  The proof
below closes each one.

There is one reusable second-column certificate.  If `v_i=0) but
`A_(i,l)<0), no nonnegative multiple of `v` can repair column `l):
for `q=A^T e_i),

```text
R^Tq=e_i>=0,       q_j=0,       q_l<0.
```

Pairing with `Ru=e_l+lambda e_j), `u>=0), would give
`u_i=q_l<0).  Thus an eligible first column with enough zero coordinates
can exclude every possible second column.

## 2. Terminal identity columns delete to rank four

The pure terminal cases are exactly

```text
j=4: w=y=z=b=0,                  x arbitrary;
j=2: a=d=e=x=0.                                      (5)
```

In either case `Re_j=Ae_j=e_j).  Then `De_j=e_j), so all quotient maps
from a remaining omitted object to `X_j` vanish.  After adjoining `X_j`
to the generator, maps among the remaining objects which factor through
`X_j` already factor through the old generator.  The lower-right block
therefore remains the quotient-Hom matrix `D'`, and the lower-right block
of (2) is

```text
B D'=I+F[K,K].
```

The principal block `F[K,K]` is nilpotent.  Claim 104 excludes the
resulting four-object negative branch.

## 3. The two `L2` first vertices

The previously recorded exact strata close `j=4,w=x=0` and
`j=3,a=w=0`.  The remaining terminal-`L2` cases split as follows.

For `j=4,w=0`, the row equations and first-column cofactors split by
`z=0) or `z>0) and by `a=0) or `a>0).  They leave only
determinant-`+1` unit families, a singular family, a global nonpositive
inverse row, or the pure deletion in Section 2.

For `j=4,w>0`, if `a>0) the first three row equations force the unit
products used in (1), after which the remaining branches have determinant
`+1` or a nonpositive inverse row.  If `a=0,x>0), substituting row
three into row one gives

```text
(1-Hw^2)v_0+(1-Hwx)v_1
 =1+kw e v_2+k(wb+z)v_4,                              (6)
```

whose signs force the remaining unit stratum and then a contradiction.  If
`a=0,x=0,z>0), the analogous `w,z` identity forces
`H=w=z=1) and the residual determinant is `+1).  Finally, at
`a=x=z=0) the diagonal cofactor is positive, contradicting (3).

For `j=3), the old `a=w=0` stratum and a pure internal column are
already closed.  If `w=0<a), the row-four cofactor and determinant unit
equation leave only explicit matrices with a nonpositive inverse row.  If
`w>0), the row equations first force `z=0), then `x>0).  The
simultaneous row-two cofactor separates `a>=1) from `a=0); the former
has a nonpositive inverse row and the latter forces
`h=k=w=x=1), where the diagonal condition fails.  Hence neither
`L2` vertex can be first.

## 4. The three `L3` first vertices

### Vertex `j=0`

The first three equations in `Rv=e_0` force `a in {0,1}) and
`wz=0).  For `a=1), the branches `w>0), `w=x=0), and
`w=0<x` reduce respectively to a nonpositive inverse row,
determinant `2(b+1)>0), or the unit cases
`Hx^2 in {1,2,3}); these are singular, have determinant `+1), or
again have a nonpositive row.  For `a=0,w>0), a simultaneous row
identity closes `x>0), while `x=0) reduces to a determinant-`+1`
family.  For `a=w=0), the `x=0) branch has
`det R=1-e) and the sole negative unit has a coordinate Farkas
certificate excluding every second column.  The `x>0) branch reduces to

```text
det R=-(x+1)(e+x^2-x-1),                              (7)
```

which cannot be `-1).

### Vertex `j=1`

Again the first three row equations force `a in {0,1}).  If
`a=1,w>0), they force

```text
h=k=w=1,        x=z=0,        v=(1,1,0,1,0)^T,         (8)
```

and

```text
det R=-bd+b+ey+e+y+1.                                 (9)
```

Under `det R=-1), the zero coordinates of (8) give a negative coordinate
in each possible second inverse column.  If `a=1,w=0<x), the only
negative determinant case has the global inverse row
`[-1,0,-1,0,-1]).  If `a=1,w=x=0), determinant `-1) forces
`h=k=z=1,d+e=2), and row two of the inverse is
`[-1,0,-1,-1,0]).

If `a=0,w>0), identity (6) first forces `x=0); a second exact row
combination forces `z=0), after which

```text
adj(R)_(1,1)=b+dHw^2+ekw+hwy+1>0,                    (10)
```

contradicting (3).  If `a=w=0), the row identities first force `z=0).
The remaining cofactors give the unique determinant-negative possibility

```text
Hx^2=2,             b=2,             d=e=0,            (11)
```

whose inverse has the nonpositive row
`[0,0,-hx,-1,-1]).

### Vertex `j=2`

The row equations again give `a in {0,1}).  Every `a=1) branch has
determinant `+1) or positive determinant.  At `a=0,w,x>0), a strict
row identity is impossible.  At `a=0,w>0,x=0), the decisive cofactor is

```text
adj(R)_(4,2)
 =h d(Hw^3-2w+z)+e[H(w^2-wz+z^2)-1].                 (12)
```

Its sign leaves only three unit-product strata; they are singular, have
determinant different from `-1), or violate another first-column
cofactor.  At `a=w=0), the row-four cofactor and determinant equation
leave only determinant `+1) or the pure terminal deletion of Section 2.

Thus all three `L3` vertices are excluded.

## 5. The cap-free theorem

Sections 2--4 exhaust `j=0,1,2,3,4).  Therefore:

> In the residue-normalized partial-Auslander setting of Claims 77, 81, and
> 82, the omission-rank-five restricted-translation pattern `L3+L2`
> admits no factorization (2) with determinant `-1).

The proof uses only exact valued mesh identities, integer unit
factorizations, inverse-row signs, coordinate Farkas certificates, and
categorical isolated-column deletion.  It is cap-free.

## Verification and audits

The earlier `j=3,j=4` strata are checked by

```text
experiments/cartan-determinant-counterexample/
  verify-rank-five-l3-l2-strata.py.
```

The complete five-column partition is checked by the six exact symbolic
programs under

```text
experiments/cartan-determinant-counterexample/rank-five-l3-l2/
```

named `verify-j0-complete.py`, `verify-j1-complete.py`,
`verify-j2-complete.py`, `verify-j3-complete.py`,
`verify-j4-w0.py`, and `verify-j4-wpositive.py`.
All seven programs pass.  Internal agent `counterexample_compiler`
independently rechecked the load-bearing `j=0,j=1,j=2` branch partitions,
cofactor signs, pure-column deletion, and second-column Farkas certificates;
no fatal issue was found.

## Canonical implications

- Add `L3+L2` to Claim 105's cap-free exclusions.
- Together with the independent `L5` theorem, thirteen of the thirty
  omission-rank-five patterns are now impossible; seventeen remain an exact
  analytic frontier, not realizations.
