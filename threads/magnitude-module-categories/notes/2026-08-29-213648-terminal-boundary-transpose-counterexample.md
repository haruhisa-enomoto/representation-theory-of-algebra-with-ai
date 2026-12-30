# Terminal counterexample to boundary-set equality

Date: 2026-08-29T21:36:48+09:00
Agent: Codex (GPT-5.6)

## Scope

Claim 33 leaves two `ell`-element boundary-label sets

```text
B_P={coker(M->P) | M->P irreducible, P indecomposable projective},
B_I={tau^(-1)ker(I->N) | I->N irreducible, I indecomposable injective}.
```

This note first identifies their exact transpose meaning.  It then refutes
`B_P=B_I`, even for a representation-finite complex algebra with no
projective--injective indecomposable.  Consequently the boundary-normalized
capacity route cannot use equality of these two sets.

## 1. The projective boundary is a multiplicity-one almost-projective class

Let `C` be indecomposable and nonprojective, and write its minimal projective
presentation as

```text
0 -> Omega C --i_C--> P(C) -> C -> 0.                 (1)
```

Then

```text
C in B_P
  iff P(C) and Omega C are indecomposable and i_C is irreducible.  (2)
```

Indeed, if `C=coker(M->P)` for a projective-boundary arrow, the proper
submodule `M` lies in `rad P`; hence `P->C` is the projective cover.  Thus
`P=P(C)`, `M=Omega C`, and both terms and the inclusion are indecomposable
and irreducible.  Conversely, the inclusion in `(1)` is an irreducible arrow
ending at the indecomposable projective `P(C)` whenever the three conditions
on the right of `(2)` hold.

Martinez-Villa's Proposition 2 says that a module without projective
summands is almost projective exactly when its projective-cover presentation
has irreducible kernel inclusion.  Therefore `(2)` can also be written

```text
B_P={C | C is indecomposable almost projective,
         P(C) and Omega C are indecomposable}.          (3)
```

The indecomposability conditions in `(3)` are essential.  Thus `B_P` is not
the class of all almost-projective modules.

## 2. The injective boundary is the transpose of the projective boundary

Fix the module-side convention and let `Tr` land over the opposite algebra.
Then for every indecomposable nonprojective `C`,

```text
C in B_I(A) iff Tr C in B_P(A^op).                      (4)
```

Suppose first that `C=tau^(-1)K` for an injective-boundary arrow

```text
0 -> K -> I -> N -> 0.                                  (5)
```

The kernel `K` is essential in the indecomposable injective `I`, so `I` is
the injective envelope of `K`.  Since `K=tau C` and `tau=D Tr`, applying the
standard duality `D` to `(5)` gives

```text
0 -> D N -> D I -> D tau C = Tr C -> 0.                 (6)
```

The last epimorphism is the projective cover, `D N` and `D I` are
indecomposable, and duality preserves irreducibility.  Hence `(6)` is a
projective-boundary presentation of `Tr C` over `A^op`.

Conversely, dualizing a projective-boundary presentation of `Tr C` gives an
irreducible epimorphism starting at an indecomposable injective, with kernel
`D Tr C=tau C`.  Its normalized label is `tau^(-1)tau C=C`.  This proves
`(4)`.

Consequently the proposed equality is exactly

```text
B_P(A)={C | Tr C in B_P(A^op)}.                         (7)
```

In words, it is transpose invariance of the almost-projective modules whose
first minimal presentation has one indecomposable projective and one
indecomposable syzygy.

## 3. A terminal complex counterexample

Let `Pi` be the preprojective algebra of Dynkin type `A4` over `C` and put

```text
B=Pi/soc(Pi).                                            (8)
```

Geiss--Leclerc--Schroer list the 40 indecomposable `Pi`-modules as
`m_1,...,m_40` and display their AR quiver.  Its four projectives are
`m_37,...,m_40`; `Pi` is selfinjective.  Every indecomposable nonprojective
`Pi`-module is annihilated by `soc(Pi)`: if a map from an indecomposable
projective to such a module were nonzero on the project's essential simple
socle, it would be injective and would split because the projective is also
injective.  Hence

```text
ind(B)={m_1,...,m_36}.                                   (9)
```

The four one-point rejection configurations read from the published AR
quiver are

```text
m_11 -> m_37 -> m_16,
m_28 -> m_38 -> m_29,
m_30 -> m_39 -> m_27,
m_17 -> m_40 -> m_12.                                  (10)
```

After the four projective--injectives are deleted, the right-hand modules in
`(10)` are the indecomposable projectives of `B`, and the left-hand modules
are its indecomposable injectives.  The two lists are disjoint, so `B` has no
projective--injective indecomposable.  It is therefore already a terminal
algebra for Claim 30.

There are four arrows ending at projectives.  They are the radical
inclusions, so their cokernels are the four simple modules:

```text
B_P(B)={m_1,m_2,m_3,m_4}.                               (11)
```

Dually, the four arrows starting at injectives have the four simples as
their kernels.  Normalization therefore gives the set of inverse translates
of the simples.  The horizontal translation in the published AR quiver gives

```text
tau^(-1)m_1=m_17,
tau^(-1)m_2=m_30,
tau^(-1)m_3=m_28,
tau^(-1)m_4=m_11.                                      (12)
```

None of the translations in `(12)` is altered by deleting the four
projective nodes.  Consequently

```text
B_I(B)={m_17,m_30,m_28,m_11},
B_P(B) intersection B_I(B)=empty.                      (13)
```

This proves over the algebraically closed field `C` that `(7)` and the
boundary-set equality fail in the terminal category.

For a dimension-vector check, the two sets in `(13)` are respectively

```text
{(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)},
{(0,1,1,1),(1,1,2,1),(1,2,1,1),(1,1,1,0)}.
```

The exact QPA certificate in
[`boundary-transpose-obstruction.md`](../../../results/magnitude-module-categories/boundary-transpose-obstruction.md)
independently reproduces the 36 indecomposables, 60 AR arrows, absence of
projective--injectives, and disjoint boundary sets over seven prime and
extension fields.

## 4. The correct replacement is a pairing by arrow orbits

Although the two label sets need not agree, they are canonically paired.
Let `theta` be arrow translation,

```text
theta(X->Y)=(tau Y->X).
```

Every finite noncyclic `theta`-orbit begins with an arrow starting at an
injective and ends with an arrow ending at a projective.  Conversely every
such boundary arrow is one of these endpoints.  There are therefore exactly
`ell` finite arrow orbits.  For such an orbit `O`, define

```text
b_I(O)=the normalized kernel label at its injective end,
b_P(O)=the cokernel label at its projective end.         (14)
```

Claim 33 says that both endpoint-label maps are injective.  Since each has
domain and image of size `ell`, both are bijections onto `B_I` and `B_P`.
Thus arrow orbits give a canonical bijection

```text
B_I <-> {finite arrow orbits} <-> B_P,                  (15)
```

not an equality of the endpoint modules.

For the algebra `B` above, the four pairs are

```text
(m_17,m_1), (m_30,m_2), (m_28,m_3), (m_11,m_4),        (16)
```

where each ordered pair is `(b_I(O),b_P(O))`.  This is the correct
two-colour boundary datum for the remaining capacity problem.  An all-epi
monochromatic mesh is controlled by mono-cokernel charges and hence by the
projective colour; dually an all-mono mesh is controlled by the injective
colour.  No equality of the two colours should be imposed.

The pairing `(15)` does not itself prove the compensation inequality.  The
next exact target is a signed capacity theorem on the charge orders which
uses the appropriate endpoint colour for each monochromatic type.

## 5. Consequence for the Auslander--Gorenstein route

The revised arXiv:2608.03856v2 characterizes finite-dimensional
Auslander--Gorenstein algebras by the existence of an Auslander--Reiten
bijection between indecomposable injectives and projectives.  For an
Auslander algebra it identifies that bijection with classical AR
translation.  Its endpoint argument proves multiplicity one for the last
nonzero term of the relevant minimal projective resolution.

Those statements permute endpoint projectives and simple labels.  Condition
`(7)` asks whether the *first* differential has indecomposable image and is
an irreducible inclusion.  The counterexample proves that the AR/grade
bijection and terminal rejection cannot force this.  The recent
Auslander-regular literature therefore does not supply the missing boundary
capacity theorem.

## Source locators

- Roberto Martinez-Villa, *Almost projective modules and almost split
  sequences with indecomposable middle term*, Communications in Algebra 8
  (1980), 1123--1150, Proposition 2 on printed pages 1126--1127; local
  page-delimited derivative
  `references/derived/text/martinez-villa-almost-projective-indecomposable-middle.txt`,
  lines 76--155.
- Christof Geiss, Bernard Leclerc, and Jan Schroer, *Semicanonical bases and
  preprojective algebras*, arXiv:math/0402448v2: complex-field convention at
  source lines 706--715; the 40 indecomposables, translation rule, and four
  projectives at lines 2925--2937; the multisegment list and displayed AR
  quiver at lines 4829--4896.  The downloaded source archive identifies
  itself as v2.
- Viktoria Klasz, Markus Kleinau, Rene Marczinzik, and Judith Marquardt,
  *A new characterisation of Auslander-Gorenstein algebras*,
  arXiv:2608.03856v2, source lines 200--225 for the AR/grade bijections and
  the Auslander-algebra specialization, and lines 440--466 for the endpoint
  multiplicity-one argument.

No covering theory enters the reduction, counterexample, or computation.

## Canonical implications

- Retain `(2)`--`(4)` as the exact boundary/transpose reduction.
- Refute `B_P=B_I` even under the terminal, algebraically closed hypotheses.
- Replace boundary-set equality by the canonical two-colour pairing `(15)`.
  The next capacity argument must use `B_P` for mono-cokernel charges and
  `B_I` for normalized epi-kernel charges; Auslander--Gorenstein endpoint
  bijections do not identify these colours.
