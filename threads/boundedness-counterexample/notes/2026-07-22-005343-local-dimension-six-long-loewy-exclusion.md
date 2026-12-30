# Split-local dimension-six algebras of Loewy length at least four

Date: 2026-07-22T00:53:43+09:00
Agent: codex

## Presentation exhaustion

Let `A` be a split local six-dimensional algebra over `GF(2)`, let `J` be its
radical, and suppose `J^3` is nonzero.  Put `e=dim J/J^2`.  The case `e=1` is
uniserial and representation-finite, hence already protected by Enomoto's
positive theorem.  Dimension forces `e<=3`; for `e>=4`, the layers
`A/J`, `J/J^2`, `J^2/J^3`, and `J^3/J^4` would already have total dimension
at least seven.

For `e=2` and Loewy length four, the apparent layer vector `(1,2,1,2)` is
impossible.  Indeed, writing `V=J/J^2`, `W=J^2/J^3`, and `Z=J^3`, with
`dim W=1`, multiplication gives a nonzero bilinear form
`B:V x V -> W` and maps `L:V x W -> Z`, `R:W x V -> Z`.  Associativity says

```text
B(a,b) R(c) = L(a) B(b,c).
```

Choosing arguments on which `B` is nonzero shows that each of `L(V)` and
`R(V)` has dimension at most one and, when both are nonzero, they span the
same line.  Since `J^3=L(V)+R(V)`, it cannot have dimension two.  The only
Loewy-length-four vector is therefore `(1,2,2,1)`.  If the Loewy length is
five, dimension forces `(1,2,1,1,1)`.

For `e=3`, dimension forces `(1,3,1,1)`.  If
`V=J/J^2` and the last two layers are identified with `GF(2)`, associativity
forces the leading multiplication form and the two next-layer maps to be

```text
B=lambda tensor lambda,    L=R=lambda
```

for a nonzero `lambda` in `V*`.  Choose `x` with `lambda(x)=1` and a basis
`y,z` of `ker(lambda)`.

These observations give finite normalized lists which need only be
surjective, not irredundant:

1. For `(1,2,2,1)`, choose the two-dimensional quadratic relation plane
   `R` in the four-dimensional space on `xx,xy,yx,yy` (35 choices).  Choose
   a cubic hyperplane containing the consequences `VR+RV`; there are 63
   resulting `(R,H)` pairs.  A filtered deformation is a map from the
   two-dimensional relation plane to the one-dimensional socle, giving four
   tail masks.  Total: `63*4=252` presentations.
2. For `(1,3,1,1)`, normalize the leading chain to
   `x^2,x^3`, kill the socle tails in `xy,xz` by changing the lifts of
   `y,z`, and allow independent `x^3` tails in
   `yx,zx,yy,yz,zy,zz`.  Total: `2^6=64` presentations.
3. For `(1,2,1,1,1)`, normalize the leading chain
   `x,x^2,x^3,x^4`.  Each of `xy,yx,y^2` may carry an `x^3` and an `x^4`
   tail.  Of the 64 raw masks, exactly 16 give dimension six; every algebra
   in this layer class has one of these normalized presentations.

Thus the 332 machine rows cover every nonuniserial split-local dimension-six
algebra of Loewy length at least four over `GF(2)`.

## QPA result

The complete searches found:

```text
(1,2,2,1), graded masks:     63 presentations, 2,232 indecomposables <=5
(1,2,2,1), nonzero tails:   189 presentations, 6,414 indecomposables <=5
(1,3,1,1):                   64 presentations, 8,842 indecomposables <=4
(1,2,1,1,1):                 16 presentations,   396 indecomposables <=5
total:                       332 presentations, 17,884 occurrences
```

There is no nonzero self-orthogonal indecomposable in this scope and no
unresolved syzygy closure.  Because a local boundedness witness needs at least
two non-isomorphic self-orthogonal summands, this excludes a witness through
summand dimension four for the whole list and through dimension five in
embedding dimension two.

A separate exact test considered the regular module `P=A_A` and the
indecomposable injective `I=D({}_A A)`, both of dimension six and therefore
outside the arbitrary-module enumeration.  Among the same 332 rows, 104 are
self-injective, 216 have nonzero `Ext^1_A(I,P)`, and the remaining 12 have
`dim Ext^2_A(I,P)=4`.  Hence `P+I` is never a basic self-orthogonal pair.

The commands, software, conventions, and machine artifacts are recorded in
[the result summary](../../../results/boundedness-counterexample/local-dimension6-long-loewy.md).

## Canonical implications

- The smallest split-local search frontier now moves past algebra dimension
  six: the radical-cube-zero layer vectors were covered by claims 4 and 8,
  while this computation covers all longer Loewy vectors at dimension six in
  the stated module bounds.
- Enlarging these same local presentations by one module dimension has low
  expected value: not one nonprojective self-orthogonal indecomposable appears
  at the current boundary.  A future local attack should use a structural
  all-degree construction or start in dimension at least seven.
