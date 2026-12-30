# Hanson--Igusa's 0-Hall picture-group conjecture

Date: 2026-08-17T19:49:50+09:00
Agent: Codex (GPT-5)

## Status and source

Status: proved/agent.

Hanson and Igusa, *Pairwise Compatibility for 2-Simple Minded Collections*,
arXiv:1904.03166v5, formally conjecture at source
`Pairwise_Compatibility_for_2-Simple_Minded_Collections.tex`, lines
1434--1438, that for every tau-tilting finite algebra `Lambda` the assignment

```text
X_S |-> (1-[S])^(-1)
```

extends from the brick generators of the picture group `G(Lambda)` to a group
homomorphism into the units of the power-series 0-Hall algebra.  This note
proves the conjecture.

The Hall algebra below is exactly the one defined by Hanson--Igusa at source
lines 1368--1380: module isoclasses and Hall polynomials are understood under
their field-identification convention, and multiplication evaluates those
polynomials at `q=0`.  Thus the theorem has the exact scope of their
conjecture; no separate assertion is made here about existence of Hall
polynomials outside the setup of that definition.

The proof uses two standard results with local, versioned arXiv sources.

- For a brick `S`, `Filt(S)` is a wide category having `S` as its unique
  simple object.  This is the one-brick case of Sota Asai, *Semibricks*,
  arXiv:1610.05860v5, source `arxiv-source.tex`, lines 1987--1995.
- If `T -> U` is a cover in the torsion-class lattice and `S` is its brick
  label, then

  ```text
  T intersect U^perp = Filt(S).
  ```

  This is Demonet--Iyama--Reading--Reiten--Thomas, *Lattice theory of torsion
  classes*, arXiv:1711.01785v2, source `arxiv-source.tex`, lines 1405--1413.

## 1. The characteristic series of `Filt(S)`

For any full subcategory `C` containing zero, put

```text
h_C = sum_[M in C] [M].
```

The sum is a valid element of the power-series 0-Hall algebra.  In particular,
it has constant term one and is therefore a unit whenever `C` contains zero.

### Lemma 1

For every brick `S`,

```text
h_Filt(S) = (1-[S])^(-1).
```

#### Proof

Write `W=Filt(S)`.  Since `W` is wide and `S` is its unique simple object,
every nonzero map `E -> S` with `E` in `W` is an epimorphism in `W`, and its
kernel again lies in `W`.  Conversely, every submodule counted in a Hall
number contributing to `[S]*h_W` is such a kernel.

Work over a finite field `F_q` as in the definition of the Hall polynomials.
Let `D=End(S)`, so the finite division ring `D` is a field of cardinality
`q^d`.  If `m=dim_D Hom(E,S)`, the kernels of the nonzero epimorphisms
`E -> S` are parametrized by the nonzero vectors of this `D`-vector space
modulo `D^*`, equivalently by its projective points.  Their number is

```text
(q^(dm)-1)/(q^d-1) = 1+q^d+...+q^(d(m-1)).
```

For nonzero `E` in `W`, one has `m>=1`, so this polynomial has value one at
`q=0`.  If `E` is not in `W`, there is no contribution because `W` is
extension closed.  Hence

```text
[S]*h_W = h_W-1.
```

The dual count uses nonzero monomorphisms `S -> E`, modulo `Aut(S)`, and gives
`h_W*[S]=h_W-1`.  Therefore

```text
(1-[S])*h_W = 1 = h_W*(1-[S]),
```

which proves the lemma.  QED.

## 2. A Hall factorization for a torsion-class cover

### Lemma 2

Let `T -> U` be a cover in `tors(Lambda)`, with brick label `S`.  Then

```text
h_T = h_Filt(S) * h_U.
```

#### Proof

The torsion pair `(U,U^perp)` gives every module `E` a unique exact sequence

```text
0 -> U_E -> E -> F_E -> 0
```

with `U_E` in `U` and `F_E` in `U^perp`.  If `E` lies in `T`, then `F_E`
lies in `T` because `T` is quotient closed, and hence

```text
F_E in T intersect U^perp = Filt(S).
```

Conversely, an extension of an object of `Filt(S)` by an object of `U` lies
in `T`.  Thus, over every finite field, the sum of the Hall numbers which
forms the coefficient of `[E]` in `h_Filt(S)*h_U` is one if `E` lies in `T`
and zero otherwise: the only contributing submodule is the torsion radical
`U_E`.  The same equality therefore holds after evaluating the Hall
polynomials at zero.  QED.

Combining the two lemmas gives the cover identity

```text
h_T = (1-[S])^(-1) * h_U.                 (*)
```

## 3. The conjecture

### Theorem 3

Let `Lambda` be a tau-tilting finite algebra in the Hanson--Igusa 0-Hall
setup.  There is a group homomorphism

```text
phi_Lambda: G(Lambda) -> H(Lambda)^*
```

given on every brick generator by

```text
phi_Lambda(X_S) = (1-[S])^(-1).
```

#### Proof

Use the second equivalent presentation of the picture group at
Hanson--Igusa source lines 1313--1320.  Besides the generators `X_S`, it has
a generator `g_T` for every torsion class, with relations

```text
g_0 = e,
g_T = X_S g_U       for every cover T -S-> U.
```

Define

```text
phi_Lambda(g_T)=h_T,
phi_Lambda(X_S)=(1-[S])^(-1).
```

The zero torsion class has `h_0=1`.  For every cover, relation `(*)` says
exactly that the proposed images satisfy

```text
phi_Lambda(g_T)=phi_Lambda(X_S) phi_Lambda(g_U).
```

All defining relations are preserved, so the assignment is a group
homomorphism.  QED.

Equivalently, along either side of a polygon the successive torsion-pair
factorizations give the same characteristic series.  This explains why no
classification of two-vertex tau-tilting finite algebras is needed: the
polygon relations are consequences of uniqueness of torsion decomposition.

## Literature audit

The repository catalog and local arXiv texts were searched by the exact terms
`power series 0-Hall algebra`, `faithful group functor`, `picture group`, and
the paper title.  The first two locate only the Hanson--Igusa source, while
the other matches do not state a later resolution of this conjecture.  This is
a local-corpus audit, in accordance with the owner's instruction not to use
web fetches for arXiv literature.

## Canonical implications

- Hanson--Igusa's formal 0-Hall picture-group conjecture is proved at its
  stated scope.
- The homomorphism has the stronger transparent formula
  `phi_Lambda(g_T)=h_T` for every torsion class `T`.
- Distinct torsion classes have distinct characteristic series, and
  `phi_Lambda(X_S^(-1))=1-[S]`.  Hence the hypotheses of Hanson--Igusa's
  faithful-functor theorem (source lines 1357--1364) hold for every
  tau-tilting finite algebra in this setup.
- Consequently, whenever such an algebra also has the pairwise 2-simple-minded
  compatibility property, the classifying space of its tau-cluster morphism
  category is a `K(G(Lambda),1)` by source lines 1344--1348.
