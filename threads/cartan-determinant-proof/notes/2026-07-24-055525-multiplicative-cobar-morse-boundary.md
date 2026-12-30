# Multiplicative cobar and algebraic-Morse boundary

Date: 2026-07-24T05:55:25+09:00
Agent: codex

## Outcome

The most direct multiplication-sensitive compression of a finite minimal
cobar model is impossible in the unresolved cyclic-quiver case.

Let

```text
S=k^r,
Gamma=widehat(T)_S(V),
```

where `V` is finite-dimensional and nonpositive, `Gamma` is minimal, and

```text
d(V) subset product_(m>=2) V^(tensor_S m).
```

Write `M` for the augmentation ideal and suppose that

```text
H^0(Gamma)=A
```

is finite-dimensional, with negative cohomology zero.  Then:

1. multiplication and the differential cannot by themselves produce a
   nonlinear operation on the indecomposable core `M/M^2`;
2. if the ordinary quiver of `A` has an oriented cycle, the quotient
   `Gamma^0 -> A` has no unital `S`-algebra section;
3. the repeated-vertex sector is one-way triangular on both the cobar and
   dual bar sides, so eliminating that sector on either side alone produces
   no cut-and-join correction on the squarefree determinant sector; and
4. literal word deconcatenation is not invariant under tangent-to-identity
   formal coordinate changes.

Consequently there is no strict multiplicative finite Morse retract in the
cyclic-support case.  The surviving multiplicative route must instead
construct a homotopy-coherent, one-sided cyclic diagonal.  Its required
vacuum property is exactly the missing determinant orientation, not a
formal consequence of multiplication.

## Augmentation order excludes a finite nonlinear core operation

Minimality and the derivation rule give

```text
d(M^p) subset M^(p+1)              for p>=1.          (1)
```

Consider a connected finite expression assembled from multiplication,
the differential, the unit, the augmentation, tensor symmetries, and
linear combinations.  Feed all nonunit inputs from

```text
Q(Gamma)=M/M^2 ~= V
```

using generator representatives, and project a positive output back to
`Q(Gamma)`.

If an output branch contains either a differential or a multiplication
joining two positive branches, its value lies in `M^2`: the differential
strictly increases `M`-adic order by (1), while multiplication adds positive
orders.  The augmentation kills a positive branch rather than reducing its
order.  Hence the induced operation on `Q(Gamma)` is zero.

Thus a multiplication-sensitive endomorphism of the finite signed
permutation generator object cannot be built from these operations alone.
It needs an operation in the reverse direction, such as a chosen
deconcatenation, a linear dual, or a contraction of the completed word
complex.

There is a related useful injectivity statement.  For every `q<0`,

```text
d:V^q -> Gamma^(q+1)                                  (2)
```

is injective.  Indeed, a closed nonzero generator would define negative
cohomology.  It cannot be a boundary: by (1), every differential of a
negative-degree element has zero word-length-one class, whereas the
generator has a nonzero class in `M/M^2`.  Equation (2) permits individual
Morse pivots on the images of generators, but it supplies no projection of
arbitrary collision words onto those images.

## Cyclic finite quotients have no algebra section

Put

```text
U=V^0,
F=Gamma^0=widehat(T)_S(U).
```

Since there are no positive-degree generators,

```text
A=H^0(Gamma)=F/I,
I=d(Gamma^(-1)) subset F_(>=2),                       (3)
```

where `I` is a closed two-sided ideal.  In particular, `U` is the arrow
bimodule `rad(A)/rad(A)^2`.

More generally, suppose `F=widehat(T)_S(U)`, a closed ideal
`I subset F_(>=2)` has finite-dimensional quotient `A=F/I`, and the support
quiver of `U` has an oriented cycle.  Then the quotient

```text
q:F -> A                                               (4)
```

has no unital `S`-algebra section.

To prove this, choose nonzero composable arrows `u_1,...,u_l` around such a
cycle and put `a_i=q(u_i)`.  If `s:A->F` split (4), then (3) would imply

```text
s(a_i)=u_i + terms of word length at least two.        (5)
```

The cycle product `g=a_1...a_l` belongs to `rad(A)`.  Since `A` is
finite-dimensional, `g^N=0` for some `N`.  But the least-length term of
`s(g^N)` is

```text
(u_1...u_l)^N,
```

which is nonzero in the completed tensor algebra; every other term from
(5) has greater length.  Separatedness of the word filtration therefore
gives `s(g^N) != 0`, contradicting multiplicativity.

It follows that a strict DGA deformation retract

```text
(Gamma,d) <--> (A,0)
```

cannot have a multiplicative inclusion in the cyclic case.  Nor can a
finite algebraic-Morse normal-form space be simultaneously closed under
raw tensor-algebra multiplication and include into `F` as a section of
(4).  If the ordinary quiver is acyclic, the Cartan matrix is already
unitriangular after ordering the vertices, so this obstruction occurs
precisely in the support regime which still requires an orientation
mechanism.

This does not prohibit a linear contraction or a transferred product
`x star y=p(i(x)i(y))`.  It says that such a transfer necessarily carries
nontrivial higher homotopies.

## The repeated-vertex sector is one-way triangular

In the cyclic word object, let `Y` be the squarefree determinant sector and
`R` the span of states in which a vertex repeats.  A cobar differential
replaces one edge by a word with the same endpoints.  It can add vertex
occurrences but cannot remove a repetition, so

```text
d(R) subset R,
D_cobar = [ a  0 ]
          [ c  e ].                                  (6)
```

Even if `(R,e)` has a contraction `h`, the Schur complement on `Y` is only

```text
a-0hc=a.                                              (7)
```

On the dual `A_infinity` bar side, an operation collapses consecutive edges
within one component and preserves the squarefree sector.  The triangular
direction is reversed:

```text
D_bar = [ a  b ]
        [ 0  e ],                                     (8)
```

and its one-sided Schur complement is again `a`.

A genuine component-changing correction must therefore combine both
directions by adding a collision return

```text
rho:R -> Y.                                           (9)
```

A dual cap can provide both directions, but it pairs the determinant with
its transpose and yields its square, erasing the sign.  A useful (9) must
be one-sided and nonsquared.

## Literal word cuts are not coordinate-invariant

There is no natural splitting

```text
J(F)/J(F)^2 -> J(F)                                   (10)
```

for complete free augmented algebras under all augmented automorphisms
whose linear part is the identity.  It suffices to take `F=k<<x>>`.
The substitution

```text
phi(x)=x+x^2
```

is such an automorphism.  If a natural splitting sent the class of `x` to

```text
x+a_2x^2+a_3x^3+...,
```

invariance under `phi` would make its `x^2` coefficient both `a_2+1` and
`a_2`, a contradiction.  Thus a favorable tensor presentation may supply
a word cut, but multiplication does not make that cut intrinsic.  This
does not exclude a noncanonical existence theorem; it excludes treating
literal deconcatenation as coordinate-free DGA data.

## Stress tests and exact remaining burden

- The determinant-negative formal model in Claim 12 has `d=0`, so the
  augmentation-order statement correctly supplies no orientation.  Its
  `H^0` is infinite-dimensional, so the cyclic-section theorem correctly
  does not apply.
- The cyclic Nakayama model and Happel's algebra have finite-dimensional
  `H^0` and oriented cycles, so both prohibit a strict multiplicative
  retract.  Their known determinant-one proofs use additional structure.
- In Happel's squarefree cyclic complex, the missing odd map is a
  presentation-dependent cut from its residual one-cycle class to its
  residual two-cycle class.  Multiplication joins words but does not choose
  the lift and factorization defining that cut.
- Nonminimal contractible pairs have a linear differential on
  `M/M^2`; minimality removes precisely those unary pivots.
- The ADR positive-root model shows that filtration-ordered cancellations
  can pass through both determinant orientations before reaching a positive
  endpoint.

For the finite determinant generator object `Y_V`, the required odd
endomorphism would have to satisfy

```text
kappa^2=0,
H(Y_V,kappa)=k u_V.
```

Its existence forces

```text
det(I-chi(V))=1
```

by Euler--Poincare.  The results above prove that this endomorphism cannot
come from a strict multiplicative Morse retract, a finite expression in
`mu` and `d` on indecomposables, or a one-sided Schur complement of the
repeated-vertex filtration.  The remaining construction is a
homotopy-coherent one-sided cyclic diagonal whose coherence uses the finite
degree-zero cobar hypothesis and whose anomaly at infinity vanishes.  The
vacuum theorem for such a diagonal remains open.

## Canonical implications

- Add Claim 27: strict multiplicative cobar compression is impossible on
  cyclic support.
- Remove strict multiplicative retracts, raw word deconcatenation, and
  one-sided collision-sector Schur complements from the current proof
  opportunities.
- Retain only a homotopy-coherent one-sided cyclic diagonal as the
  multiplication-sensitive finite-core route.
