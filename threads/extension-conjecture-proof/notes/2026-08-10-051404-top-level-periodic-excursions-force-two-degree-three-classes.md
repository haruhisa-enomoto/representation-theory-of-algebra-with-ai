# Top-level periodic excursions force two degree-three classes

Date: 2026-08-10T05:14:04+09:00
Agent: codex
Type: finite-window propagation theorem

## Statement

Let `A` be a finite-dimensional split basic algebra, let `p` be a primitive
idempotent, and let `S_p` be the corresponding simple right module. Suppose
the marked vertex has a loop arrow `x`, and suppose a rank-one periodic
bridge packet supplies arrows

```text
m:p->i,       u:i->j,       v:j->p                      (1)
```

with

```text
mu=0,       uv=0.                                       (2)
```

Let `q_1,...,q_c:p->j` be arrow-level projective corrections. Write
`q=(q_1,...,q_c)` as a row. Assume the loop square has a top-level forward
factorization

```text
x^2=q lambda v,                                         (3)
```

where `lambda` is a unimodular column over the local quotient parameter
ring, and write the induced loop action on the projective corrections as

```text
xq=qW.                                                  (4)
```

Assume that (2)--(4), interpreted with their full coefficient paths, give
minimal marked relations in the bound-quiver presentation; equivalently,
the relation generators displayed below occur in the second projective of
the minimal resolution. Then

```text
dim_k Ext_A^3(S_p,S_p)>=2.                              (5)
```

This holds over every field and for every projective multiplicity `c`.
Consequently claim 39's minimal bounded vector `(1,1,1,1)` cannot have an
arrow-level loop-square factorization through a rank-one periodic bridge.
Any such Pagoda realization with several projective corrections must push
the square into a radical-deep forward factorization.

## The three second-projective generators

Let `P_1` be the first projective in the minimal right resolution. Denote by
`e_x,e_m,e_q` its generators corresponding to the arrows `x,m,q`. There are
minimal second-projective generators

```text
X,       Z,       T=(T_1,...,T_c)                       (6)
```

whose differential is

```text
d_2(X)=e_x x-e_q lambda v,
d_2(Z)=e_m u,
d_2(T)=e_x q-e_q W.                                    (7)
```

The entries in the last line are the projective-action relations (4).
The top-level hypothesis means that `X` is a genuine marked relation
generator rather than a relation whose entire excursion coefficient is
already radical inside the projective bridge.

## Two independent marked syzygies

Define

```text
sigma_1=Xx-(T lambda)v,
sigma_2=Zv.                                             (8)
```

For the first element, (7) gives

```text
d_2(sigma_1)
 =e_x(x^2-q lambda v)
  +e_q((W lambda)v-lambda(vx)).                         (9)
```

The first term is zero by (3). The second is zero by ordinary
associativity:

```text
(xq)lambda v=x(q lambda v)=x^3
              =(q lambda v)x=q lambda(vx).             (10)
```

Thus `sigma_1 in ker(d_2)`. Likewise

```text
d_2(sigma_2)=e_muv=0                                   (11)
```

by (2).

Both elements are nonzero in the top of `ker(d_2)`. For a minimal
projective cover, the coordinate of any kernel element in a chosen
second-projective summand lies in the radical. If `sigma_1` belonged to
`ker(d_2)rad(A)`, projection to the `X`-summand would put the loop arrow
`x` in `p rad(A)^2p`. If `sigma_2` belonged there, projection to the
`Z`-summand would put the return arrow `v` in `rad(A)^2`. Both contradict
the arrow hypotheses.

Their top classes are linearly independent. A linear relation modulo
`ker(d_2)rad(A)` first projects to the `X`-coordinate and kills the
coefficient of `sigma_1`; projection to the `Z`-coordinate then kills the
coefficient of `sigma_2`. Hence the projective cover of `ker(d_2)` contains
at least two copies of `pA`, proving (5).

The statement for left modules follows by passing to `A^op`.

## Relation to the two-projective normal form

Claim 52 has `c=2`, `lambda=(1,0)^T`, and

```text
W=[[t,r],[0,-t]].
```

Its first projective line is invariant, so (8) specializes to the explicit
classes `Xx-T_1v` and `Zv`. The proof above shows that the doubling is not a
coincidence of that matrix: it is forced by the arrow-level forward square
and the independent first periodic relation.

## Boundary exposed

The first matrix escape from claim 51 survives the Morita identities but
cannot preserve the unique degree-three return of minimal Pagoda. Adding
more arrow-level projective corrections does not help, because the two
syzygies use distinct second-projective coordinates and remain independent.

The remaining multi-projective `d=2` case is therefore radical-deep in an
ambient sense: the vector factoring `x^2` must lie below the arrow-level top
of the projective bridge, or the rank-one periodic relation itself must fail
to appear as the literal quadratic relation `mu=0`. The former is the exact
matrix analogue of claim 45's forward-ideal-depth obstruction.

## Canonical implications

- Every top-level rank-one periodic excursion forces at least two marked
  degree-three classes, independently of the number of projective
  corrections.
- The two classes are the loop-square overlap and the periodic relation
  followed by the return arrow; neither uses reverse-junction multiplication.
- A minimal Pagoda realization with rank-one periodic Tor must be
  radical-deep before degree three.
