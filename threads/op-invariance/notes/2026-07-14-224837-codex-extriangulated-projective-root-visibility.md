Date: 2026-07-14T22:48:37+09:00
Agent: codex
Type: proof
Strand: marked-ideal-factors
Campaign: naked-projective-envelope
Related strands: factor-tau-ladders, exact-rejectivity, extriangulated-factors

# Extriangulated projective-root visibility is exactly deflation closure

## Result

Let `(C,E,s)` be an extriangulated category with enough `E`-projectives, and
assume the deflation half of Condition `(WIC)`:

```text
if b a is an E-deflation, then b is an E-deflation.             (WIC-)
```

Let `R` be a full additive subcategory closed under retracts, and write
`pi:C -> C/[R]` for the additive ideal quotient.  No extriangulated structure
on `C/[R]` is being assumed here.  Then the following are equivalent.

```text
(Dfl)  If R0 -> X is an E-deflation and R0 is in R, then X is in R.

(PV)   For every X not in R, there are an E-projective P and a map P -> X
       whose image in C/[R] is nonzero.
```

Equivalently, the surviving images of the `E`-projectives weakly generate the
additive factor:

```text
Hom_(C/[R])(pi Proj_E(C), pi X)=0  implies  pi X=0.              (1)
```

Thus the proposed bridge is true.  Its minimal structural hypotheses are
one-sided: enough projectives and `(WIC-)`.  Hom-finiteness, finitely many
indecomposables, functorial finiteness of `R`, and a projective generator are
not needed for the categorical equivalence.  Those finiteness assumptions
are relevant only when `(PV)` is to be read from finite AR combinatorics.

If the underlying additive category is weakly idempotent complete, then the
full Condition `(WIC)` holds.  In particular idempotent completeness is more
than enough.  Under weak idempotent completeness, "closed under retracts" can
be replaced by the usual "summand-closed": if `pi X=0`, then `X` is a retract
of an object of `R`, hence a direct summand of it.

The dual statement also holds.  With enough `E`-injectives and the inflation
half of `(WIC)`, closure under `E`-inflations is equivalent to weak
codetection by the surviving `E`-injectives:

```text
Hom_(C/[R])(pi X, pi Inj_E(C))=0  implies  pi X=0.
```

## Proof

Suppose first that `R` is not deflation-closed.  Choose an `E`-deflation

```text
d:R0 -> X,                    R0 in R, X not in R.
```

For every `E`-projective `P` and every map `u:P -> X`, projectivity lifts `u`
through `d`.  Hence `u=dv` for some `v:P -> R0`, so every such `u` factors
through `R`.  Therefore `pi u=0` for every projective `P`, and `(PV)` fails.

Conversely, suppose `(PV)` fails at `X not in R`.  Enough projectives gives an
`E`-triangle

```text
K -> P --p-> X,               P E-projective,
```

so `p` is an `E`-deflation.  Since `pi p=0`, the map `p` factors through an
object of `R`; additivity absorbs a finite sum of factorizations:

```text
P --a-> R0 --b-> X,           R0 in R,    p=b a.
```

Now `(WIC-)` applied to the deflation `p=b a` says that `b:R0 -> X` is itself
an `E`-deflation.  Hence `R` is not deflation-closed.  This proves the
equivalence.  The dual proof starts from an inflation `X -> I` into an
injective and uses the inflation half of `(WIC)`.

The proof also identifies the exact load-bearing point.  Without `(WIC-)`,
factorization of a projective deflation through `R` need not make the right
factor a deflation.

## Canonical naked-projective factor

Let `P` be an indecomposable projective `A`-module, let `E_P` be `mod A` with
the `add P`-conflations, and let

```text
U_P=E_P/[add P]
```

have its canonical induced extriangulated structure.  The companion envelope
calculation gives

```text
Proj_E(U_P)=add pi(A,tau^-P),       Inj_E(U_P)=add pi(DA).       (2)
```

Consequently, whenever `U_P` is weakly idempotent complete, the theorem says
that the marked full wall `pi(A,tau^-P)` detects exactly extriangulated
deflation closure in every further additive factor `U_P/[D]`.

For this canonical quotient the same conclusion does not actually require a
separate `(WIC)` hypothesis on `U_P`.  It can be lifted to the exact category
`E_P`, as follows.  If projective visibility fails at `X`, choose a relative
projective deflation `q:Q -> X` in `E_P`.  In `U_P/[D]`, the map `pi q`
factors through an object `pi B` of `D`.  Lifting this equality says

```text
q = b a + h e = [b h] [a;e],
```

where `B` lifts an object of `D` and the correction factors through some
`P0 in add P`.  Thus the relative deflation `q` factors in `E_P` through

```text
B + P0 --[b h]-> X.
```

The strong obscure axiom in the weakly idempotent complete exact category
`E_P` makes `[b h]` a relative deflation.  After projection it becomes an
extriangulated deflation from an object of `D` onto `pi X`.  The converse is
the usual projective lifting argument inside `U_P`.  Hence, for every naked
projective factor,

```text
full E-projective-wall visibility = extriangulated deflation closure.       (3)
```

The old wall `pi A` remains separate: by the module generator/trace identity,
its visibility detects ambient quotient-closed lifts containing `P`.  Thus
the naked factor retains the same two-wall form as the closed-factor
dictionary:

```text
old wall pi A                    -> ambient quotient closure,
full E-wall pi(A,tau^-P)         -> extriangulated deflation closure.
```

## Separation from additive right rejectivity

Equation (3) does not identify deflation closure with intrinsic additive
right rejectivity.  Right rejectivity asks for monic right approximations and
depends only on the additive category; deflation closure depends on the
chosen extriangulated structure.  The exact-category implication
`RR => Dfl` used earlier relies on a deflation being an admissible epic.  An
extriangulated deflation can instead be a nonisomorphic categorical monic, so
that argument breaks.

The minimal naked-projective witness is hereditary `A2`.  Let the unique
almost-split short exact sequence be

```text
0 -> S -> P -> T -> 0,
```

where `P` is the nonsimple indecomposable projective-injective.  Killing `P`
in the `add P`-relative structure gives

```text
S -> 0 -> T,
Proj_E(U_P)=add S,              Inj_E(U_P)=add T.
```

The underlying additive factor is semisimple on the two isolated objects
`S,T`.  Hence every one of its four additive subcategories is right and left
rejective.  But `0 -> T` is an extriangulated deflation, so the
deflation-closed family is only

```text
add T,       add(S,T).
```

Exactly these two subcategories pass visibility from the marked `E`-wall
`{S}`.  Dually, the inflation-closed family is `add S` and the full category.

The intrinsic tau plus/minus walls in this factor are both `{S,T}`, not the
extriangulated walls `{S}` and `{T}`.  Therefore the same rooted Hom test run
from the intrinsic tau wall accepts all four subcategories and agrees here
with additive rejectivity, while the marked extriangulated wall accepts only
the two exact-closure states.  This is the smallest explicit proof that the
wall mark is structural data, not cosmetic notation.

The hand calculation is independently stored in the naked-factor wall
certificate:

```text
data/op-invariance/naked_projective_tau_wall_probe.json
experiments/op-invariance/naked_projective_tau_wall_probe.py
results/op-invariance/naked_projective_tau_wall_probe.md
```

The same certificate also shows that intrinsic tau-root visibility and right
rejectivity separate again in inward `A3`; their agreement in this `A2`
zero-middle factor is not a general theorem.

## AR-combinatorial interpretation

In a finite Hom-finite tau-category, the radical-layer theorem recovers the
nonvanishing of `Hom(Q,X)` from the AR ladder.  Combining it with the theorem
above gives the precise answer to the program question:

```text
AR Hom combinatorics + a marked E-projective wall
    characterizes extriangulated deflation closure.
```

Using the intrinsic tau-projective wall instead characterizes a different
root-visibility property.  It may agree with right rejectivity in a small
factor, but it need not do so, and it need not agree with extriangulated
deflation closure.  Thus an unmarked AR quiver is insufficient for the naked
factor dictionary even though all required Hom-vanishing tests are
combinatorial once the correct wall is supplied.

## Primary-source audit

- Nakaoka--Palu define extriangulated projectives by the lifting property and
  enough projectives by projective deflations onto every object in
  `references/items/arxiv/1605.05607v3/source/arxiv-source.tex`, lines
  2179--2230.
- Their Condition `(WIC)`, including exactly `(WIC-)`, is at the same source,
  lines 3098--3105.
- Klapproth, *n-Extension closed subcategories of n-exangulated categories*,
  proves that an extriangulated category satisfies Condition `(WIC)` if and
  only if its underlying additive category is weakly idempotent complete in
  `references/items/arxiv/2209.01128v3/source/arxiv-source.tex`, lines
  783--807.  This source-check justifies replacing `(WIC)` by weak idempotent
  completeness, and hence by idempotent completeness, in the stated finite
  setting.

The visibility/deflation equivalence and its naked-factor lift are
`proved/agent`; the equivalence between `(WIC)` and weak idempotent
completeness is `proved/literature`.

## Proposed ledger changes

- Add the universal extriangulated bridge: under enough projectives and the
  deflation half of `(WIC)`, marked projective-root visibility in `C/[R]` is
  equivalent to extriangulated deflation closure; record the dual injective
  statement.
- Strengthen the naked-projective envelope: the full wall
  `pi(A,tau^-P)` detects extriangulated deflation closure even when the
  canonical quotient is nonexact, by lifting the argument to `E_P`.
- Record hereditary `A2` as the minimal four-family separation:
  extriangulated wall visibility/deflation closure has two states, whereas
  intrinsic tau-wall visibility and additive right rejectivity have four.
- Preserve old ambient walls, extriangulated projective/injective walls, and
  intrinsic tau projective/injective walls as distinct marked data.
