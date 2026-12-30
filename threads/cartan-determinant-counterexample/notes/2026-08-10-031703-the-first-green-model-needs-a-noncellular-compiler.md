# The first Green model needs a noncellular compiler

Date: 2026-08-10T03:17:03+09:00

Agent: codex

## Status

The presentation, graded-dimension calculation, and three obstructions below
are proved/agent.  They concern the particular 24-factor generalized Green dg
algebra of Claim 68.  They do not rule out a derived autoequivalence, a
genuine cone mutation, or another generalized Green factorization of the same
Euler matrix.  No counterexample is obtained here.

## 1. Ordered-path presentation and size

Put every positive elementary factor of Claim 68 in degree zero and every
negative factor in degree `-1`.  The special twisted tensor product has the
following concrete presentation.  There is one labeled arrow for every
factor in the 24-letter word.  A composable arrow word is nonzero precisely
when its factor labels occur in strictly increasing order; every inversion is
zero.  Thus a basis consists of the composable increasing subsequences of the
factor word, including the six stationary paths.

Equivalently, if the factor arrows are `(i_m,j_m)` with degrees `d_m`, the
graded path-count matrix is

```text
H(t)=product_(m=1)^24 (I+t^(-d_m) E_(i_m,j_m)).
```

The four negative factors are

```text
x : 5 -> 0,       y : 3 -> 2,
z_1 : 2 -> 0,     z_2 : 2 -> 0.
```

Multiplying the polynomial matrices, or recursively adjoining increasing
paths, gives

| Cohomological degree | Dimension |
|---:|---:|
| `0` | 66 |
| `-1` | 128 |
| `-2` | 160 |
| `-3` | 64 |

Hence the underlying graded algebra has dimension `418`, while its Euler
dimension is

```text
66-128+160-64=34,
```

as required by the sum of the entries of the target Cartan matrix `C`.
Endpoint-wise evaluation of `H(-1)` is exactly the matrix `C` in Claim 68.

## 2. A strict vertex involution is impossible

Let `J` be the graded Jacobson radical.  Its arrow quotient `J/J^2` has the
four degree-`-1` arrows displayed above.  Under

```text
q=(0 3)(1 4)(2 5)
```

their endpoints would become

```text
2 -> 3,       0 -> 5,       5 -> 3,       5 -> 3.
```

There are no degree-`-1` arrows with any of these endpoints.  Since a strict
dg automorphism permuting the primitive idempotents by `q` must induce the
same permutation on the endpoint-graded spaces of `J/J^2`, no such strict
automorphism exists.  A lift of `q`, if it exists, must therefore be a
nontrivial derived autoequivalence rather than an automorphism of this dg
presentation.

## 3. Shifting the six projectives cannot give a tilting object

Each standard projective has a nonidentity degree-`-1` self-map.  Explicit
increasing paths witnessing this are

```text
0:  P1 x,
1:  U3 x P3 V4,
2:  P4 y,
3:  y P6,
4:  U5 P4 y V2,
5:  x P3.
```

The labels refer to the factor names in the Claim-68 word.  Because a common
shift does not change the degrees of self-morphisms, no object

```text
direct_sum_i P_i[s_i]
```

is tilting, for any integers `s_i`.  Genuine cones or other mutations are
necessary.

## 4. No differential on this graded algebra can make it ordinary

Consider any degree-one derivation `d` on this same nonpositive graded
algebra that fixes the semisimple vertex algebra.  The arrow `y:3->2` is the
only increasing path from `3` to `2` that is nonzero modulo `J^2`, and there
is no degree-zero path at all from `3` to `2`.  Therefore

```text
d(y)=0.
```

All degree-`-2` elements lie in `J^2`.  Since `d` is a derivation fixing the
vertices, `d(J^2)` is contained in `J^2`.  Consequently no degree-`-2`
element can have differential congruent to `y` modulo `J^2`.  The class of
`y` is thus a nonzero element of

```text
H^(-1)(G,d).
```

In particular no differential on this graded presentation can concentrate
cohomology in degree zero.  The proposed "turn the odd arrows into
inhomogeneous relations" route requires a different factorization or a
larger semi-free model in which every odd primitive bridge participates in a
genuine relation/syzygy cell.

## 5. Campaign consequence

The first explicit Green realization remains useful as a numerical and
categorical target, but its three easiest ordinary-realization mechanisms are
closed:

1. strict permutation of its primitive idempotents;
2. independent shifts of its standard projectives; and
3. adding a differential without changing its graded generators.

The viable successors are a non-cellular derived symmetry followed by cone
mutation, or a new equivariant orientation atom whose odd generators occur
as boundaries and higher syzygies rather than as essential primitive
bridges.

## Canonical implications

- The Claim-68 Green algebra has graded dimension `66+128+160+64=418` and
  Euler dimension `34`.
- Its lattice involution is not induced by a strict dg automorphism, and its
  standard projectives cannot be made tilting by shifts.
- The same graded algebra admits no differential with ordinary cohomology;
  any differential compiler must change or enlarge the semi-free model.
