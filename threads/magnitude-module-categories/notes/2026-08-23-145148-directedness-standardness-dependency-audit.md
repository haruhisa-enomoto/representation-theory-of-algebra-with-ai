# Directedness and standardness in the repaired magnitude proof

Date: 2026-08-23T14:51:48+09:00
Agent: Codex (GPT-5.6)

## Status

This is a dependency and hypothesis audit of the proved/agent route.  It does
not change Claim 21 or supply a new proof.  Its purpose is to separate four
inputs which earlier notes sometimes compressed together:

1. finite strict tau-category formalism;
2. representation-directedness;
3. standardness used to grade an actual category; and
4. the later standard-form covering reduction for an arbitrary
   representation-finite algebra.

The main correction is that inverse-Hom and mesh-matrix identities do not use
directedness or standardness.  In the current directed proof, local
standardness is load-bearing only when the path-length grading of the mesh
category is transferred to the actual factor category.

## Setup

Let `A` be representation-finite, let `E` be simple with primitive idempotent
`e`, put `B=A/AeA`, and set

```text
Q=(A-mod)/[B-mod],              P=P(E),
F=Q(P,-),                      d_X=[X:E].
```

When the directed deletion lemma is invoked, `A` is additionally
representation-directed.  Write `phi=1-theta+tau` for the mesh operator of
`Q`.

## Exact hypothesis map

| Step | Input actually used | Directedness | Standardness |
|---|---|---:|---:|
| `H_A^(-1)` is the ambient mesh matrix and `chi-rank=2 meshes-arrows` | Minimal projective resolutions of simple functors in a finite module category | no | no |
| `B-mod` is two-sided rejective and `Q` is a finite strict tau-category | Idempotent adjoints and Iyama's rejective-factor theorem; representation-finiteness supplies finiteness | no | no |
| Iyama recurrence and `H_Q=phi^(-1)` | Finite artinian strict tau-category and the Radical Layers Theorem | no | no |
| `d_X=dim F(X)` and `F` is faithful | The trace of `P(E)` and the idempotent factor | no | no |
| Block inversion and the Schur complement | Finite Hom matrices and the actual factor Hom matrix | no | no |
| `P` and `I(E)` are the unique graph source and sink | Radical nilpotence gives nonzero paths; acyclicity rules out an incoming arrow at `P` or outgoing arrow at `I` | yes | no |
| Unit values on the tau-projective and tau-injective boundary | The directed zero-end lemma, the classical schurian boundary, and Iyama's factor-boundary dichotomy | yes | no |
| The projective boundary is an incidence poset | Faithfulness and unit Hom spaces give an incidence category; acyclicity gives antisymmetry | yes | no |
| `Q` has an actual path-length grading | Transfer of the homogeneous mesh grading through `A-mod` being standard, followed by the homogeneous quotient | indirectly, to invoke standardness | yes |
| Every indecomposable of `Q` is pure in one degree | The actual grading plus fullness of Iyama's incidence/`T`-space realization; degree projections then split objects | only through the preceding inputs | yes, through the actual grading |
| Slice trees, `epsilon(Q)=L-(p-1)`, and the equality test | The resulting level function, unit boundary, translation, and the `T`-space chains | no further use | no further use |
| Crossing cancellation in the deletion identity | Schur algebra is general, but the required crossing-arrow/translation bijections use the directed zero-end lemma | yes for the bijections | no |
| Hoshino/`Ext^1` injection `new meshes -> new arrows` | Torsion-radical minimality, the complementary Iyama boundary pair, and one connecting map | no new directed argument, but its boundary inputs above are directed | no |
| Passage to arbitrary representation-finite algebras | Standard form, universal covering, finite-local averaging, and equality descent | not local directedness of the original algebra | a separate standard-form/covering input |

Thus three different statements should not be conflated:

```text
mesh relations are homogeneous
    -> the mesh category and gr Q are graded; this is formal,

A-mod is standard and [B-mod] is homogeneous
    -> the actual quotient Q inherits a grading,

Iyama incidence realization is full
    -> the degree decomposition of F(X) lifts and splits X.
```

The first statement alone gives radical layers, not a level on the original
vertices.

## The Iyama radical-layer interface

Iyama's recurrence is intrinsic to `Q`:

```text
theta_0 X=X,
theta_1 X=theta X,
theta_n X=(theta theta_(n-1)X-tau theta_(n-2)X)_+.
```

For an artinian strict tau-category the difference before taking the positive
part is already nonnegative and

```text
phi(sum_(n>=0) theta_n X)=X.
```

In the present algebraically closed setting,

```text
multiplicity of P in theta_n X
  =dim rad_Q^n(P,X)/rad_Q^(n+1)(P,X),

d_X=sum_(n>=0) multiplicity of P in theta_n X.
```

Consequently, once purity has been proved, the level can and should be defined
intrinsically by

```text
ell(X)=the unique n with P occurring in theta_n X.
```

The multiplicity in that one layer can be `d_X>1`.  The missing conclusion
from the recurrence alone is uniqueness of `n` and the no-skipping rule

```text
X->Y irreducible  implies  ell(Y)=ell(X)+1.
```

Iyama I proves that the associated graded category is again a tau-category,
and Iyama IV reconstructs Hom from the recurrence, but neither result asserts
this purity for the original category.  The current proof obtains it by the
standardness-plus-incidence-realization argument.

## The three appearances of standardness in the older short note

The streamlined note used the word `standardness` at three logical seams.
Only one is essential in the present route.

1. **Inverse Hom matrix.**  `H_A^(-1)` and `H_Q^(-1)` are mesh matrices by
   simple-functor resolutions and Iyama's strict tau recurrence.  Standardness
   and directedness are unnecessary here.
2. **Paths used to find the source and sink.**  In a finite Krull--Schmidt
   category, radical nilpotence and successive factorization through
   irreducibles already turn a nonzero radical morphism into a nonzero path.
   Standardness is unnecessary.  Directedness is still used to exclude a
   return arrow and hence make the endpoints genuine graph source and sink.
3. **Actual grading.**  Here standardness is genuinely load-bearing.  The
   formal mesh grading must be transported to `A-mod` and then through the
   quotient to `Q`; Iyama's associated graded category is not a replacement
   for this transport.

One may plausibly localize Ringel's standardness proof to `Q` itself rather
than invoke standardness of all of `A-mod`.  That would shorten the dependency
cone, but it would still be a standardness argument and has not been separately
audited as the current route.

## Two distinct standard inputs

The local grading input and the global covering input are independent.

- **Local standardness:** a representation-directed module category, or a
  suitable preprojective factor component, is equivalent to its mesh category.
  The directed deletion proof uses this only to grade the actual category.
- **Standard form:** an arbitrary representation-finite algebra is replaced
  by its standard form before the universal-cover and finite-average argument.
  This is part of the reduction from the directed lemma to Claim 21 and would
  remain even if the local grading lemma were proved by another method.

Removing the first would require a new purity/no-skipping proof.  Removing the
second would require a different global reduction.  Neither removal is part of
the presently audited proof.

## Source and proof locators

- Iyama IV, radical-layer recurrence: `TAU4new.tex`, lines 414--419.
- Iyama IV, Hom reconstruction/additive functions: `TAU4new.tex`, lines
  882--896.
- Iyama I, Radical Layers Theorem and associated graded category:
  `references/derived/text/iyama-tau-categories-i.txt`, lines 852--921 and
  971--1018.
- Ringel, standardness of a preprojective component: *Tame Algebras and
  Integral Quadratic Forms*, 2.4(10)--(11), prepared derivative printed
  pp. 79--80.
- The concrete purity argument:
  [`2026-08-23-115324-iyama-incidence-hammock-free-repair.md`](2026-08-23-115324-iyama-incidence-hammock-free-repair.md),
  Section 6.
- The directed unit-boundary and crossing input:
  [`2026-08-23-135659-hammock-free-zero-end-boundary.md`](2026-08-23-135659-hammock-free-zero-end-boundary.md).
- The finite-local global reduction:
  [`2026-08-22-145332-finite-deletion-control-covering-average.md`](2026-08-22-145332-finite-deletion-control-covering-average.md).

## Canonical implications

- Do not cite directedness or standardness for inverse-Hom, mesh-matrix,
  radical-layer, strict-factor, or Schur-complement identities.
- Define the eventual level by Iyama's unique radical layer, but keep the
  standardness-plus-`T`-space purity proof immediately before that definition.
- State explicitly that no currently audited route eliminates all
  standardness-type input.
- Keep local actual-category standardness separate from the later standard
  form and covering argument.
