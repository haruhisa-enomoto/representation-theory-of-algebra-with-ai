# Universal Artin level-two equality by annihilator cores

Date: 2026-08-01T20:31:03+09:00
Agent: Codex
Type: proof

## Statement

Let `A` be an Artin algebra, with no representation-finiteness, field, or
splitness hypothesis.  There is an annihilator-preserving bijection

```text
{quotient-closed two-element supports in ind A}
  <->
{submodule-closed two-element supports in ind A}.
```

Consequently the two level-two cardinalities agree.  For a
representation-finite Artin algebra this is the ordinary finite numerical
equality

```text
|L_Q^2(A)| = |L_S^2(A)|.
```

The proof does not classify the nonsimple member by composition length.  In
particular it includes valued rank-two factors and the Kronecker pair
`{I_1,I_2}` whose nonsimple member has length greater than two.

## The two minimal faithful cores

For an Artin algebra `B`, put

```text
K_Q(B) = ind Fac(DB),
K_S(B) = ind Sub(B).
```

Thus `K_Q(B)` consists of the indecomposable co-torsionless modules, namely
the factor modules of injectives, while `K_S(B)` consists of the
indecomposable torsionless modules.  Both are closed on the indicated side
and faithful.  Moreover every faithful quotient-closed support contains
`K_Q(B)`, and every faithful submodule-closed support contains `K_S(B)`.

Ringel proves a canonical bijection between the indecomposable torsionless
`B`-modules and the indecomposable torsionless `B^op`-modules.  Artin duality
identifies the latter with the indecomposable co-torsionless `B`-modules.
Hence

```text
|K_Q(B)| = |K_S(B)|                                      (1)
```

as cardinalities for every Artin algebra.  No finiteness assumption is needed
for this use of Ringel's Theorem 1 and Corollary 1.  In the torsionless-finite
case, including the representation-finite case, the finite numerical version
is Ringel's Corollary 5.  The exact local source is
`references/items/papers/ringel-torsionless-modules/source/torsionless.txt`,
lines 5--39 and 238--258.

## A faithful closed pair is exactly the core

Let `C` be a faithful quotient-closed support with two indecomposable
isomorphism classes.  The faithful normal form gives

```text
K_Q(B) subseteq C,
```

so `1 <= |K_Q(B)| <= 2` for nonzero `B`.

The value one is impossible.  Indeed, if `K_Q(B)={E}`, then all
indecomposable injectives are isomorphic to `E`.  Since the singleton is
quotient-closed, every simple quotient of `E` is again `E`; hence `E` is
simple.  Thus `B` has one simple module and that simple is injective.  Every
finite-length `B`-module is then semisimple by splitting off a simple
submodule and inducting on length.  There is only one indecomposable
isomorphism class, contradicting `|C|=2`.

Therefore `|K_Q(B)|=2` and necessarily

```text
C = K_Q(B).                                               (2)
```

Dually, every faithful submodule-closed two-element support is exactly
`K_S(B)`.  By (1), either both cores have size two or neither does.

## The annihilator-preserving bijection

Let `C` be a quotient-closed two-element support in `mod A` and put

```text
I = ann_A C,                 B = A/I.
```

Regarded as a support in `mod B`, the set `C` is faithful and
quotient-closed.  Equation (2) gives `C=K_Q(B)`.  By (1), `K_S(B)` also has
size two.  Inflate it along `A -> B` and define

```text
Phi_A(C) = K_S(A/ann_A C).
```

The inflated support is submodule-closed, and its annihilator in `A` is
exactly `I` because `K_S(B)` is faithful.  Starting from a submodule-closed
pair and replacing `K_S(B)` by `K_Q(B)` gives the inverse construction.
Thus `Phi_A` is an annihilator-preserving bijection.

Equivalently, both sides are enumerated by the same ideal set:

```text
L_Q^2(A) <-> {I ideal A : |K_Q(A/I)|=2},
L_S^2(A) <-> {I ideal A : |K_S(A/I)|=2},
```

and Ringel's equality identifies the two conditions term by term.

## Checks and correction of the split classification

- For a split representation-finite algebra with no parallel Ext arrows, the
  ideals in the common parameter set recover the familiar simple pairs and
  length-two arrow pairs, hence `binom(v,2)+m`.
- For the Kronecker algebra, the faithful pair `{I_1,I_2}` has annihilator
  zero and is `K_Q(A)`.  The bijection sends it to the two projectives
  `K_S(A)`.  Codimension-one arrow ideals give the additional one-arrow
  quotient pairs.
- For valued hereditary factors of type `B_2` or `G_2`, the two injectives
  form `K_Q` and the two projectives form `K_S`; no composition-length-two
  classification is required.

The historical note
`2026-07-13-1145-rank2-ladder-symmetry-proof.md` asserted that a module with
only one proper indecomposable quotient must have length two.  The Kronecker
pair refutes that assertion.  The numerical equality claimed there survives
for actual Artin algebras by the annihilator-core proof above, not by its
length-two classification.

## Evidence status

The annihilator-core argument is `proved/agent`.  Its faithful-normal-form
input is `faithful-coefficient:1`, `proved/agent`, and Ringel's torsionless
cardinality input is `faithful-coefficient:3`, `proved/literature`.

## Canonical implications

- Bottom level-two quotient--submodule equality holds for every Artin
  algebra, as an annihilator-preserving cardinal bijection.
- Algebraic closedness and representation-finiteness are unnecessary for
  this equality.  They are used only for the more restrictive formula
  `binom(v,2)+m` and for finiteness of the full level polynomial.
- The manuscript's level-two proof may be replaced by this shorter and
  stronger argument, but no TeX change is made in this checkpoint.
