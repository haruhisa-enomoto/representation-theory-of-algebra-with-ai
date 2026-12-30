# Localization of the equality obstruction under one rejection

Date: 2026-08-30T19:02:31+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Let `A` be a representation-finite bound path algebra over an algebraically
closed field, let `U` be a nonsimple indecomposable projective--injective, and
put

```text
S=soc(U),             B=A/S,
R=rad(U),             P=U/S.
```

This note localizes exactly how the special-biserial condition can fail to
lift from `B` to `A`.  The reduction is `proved/agent` and uses only the
Drozd--Kirichenko rejection description and the projective-radical form of a
biserial algebra.  It uses no covering theory.

It does not exclude the final local obstruction.  The remaining equality
lemma is that a particular projective middle occurrence in `B` cannot use up
the projective exemption when `B` is representation-finite special biserial
and arises from this rejection.

## 1. The exact change in the Auslander--Reiten quiver

The Drozd--Kirichenko lemma gives the following complete comparison.

1. The indecomposable `B`-modules are the indecomposable `A`-modules other
   than `U`.
2. The only arrows removed are

   ```text
   R -> U -> P.
   ```

3. The only almost-split sequence removed is

   ```text
   0 -> R -> U direct_sum X -> P -> 0,                 (1)
   X=R/S.
   ```

   Every almost-split sequence over `B` is the same sequence over `A`.
4. Among projectives, `U` disappears and `P` becomes projective over `B`;
   every other indecomposable keeps its projective status.

The dual statement makes `R` injective over `B`, but it is not needed below.
Since `P` is the new indecomposable projective,

```text
rad_B(P)=R/S=X.                                        (2)
```

All statements count indecomposable summand occurrences with multiplicity.

## 2. Exact beta comparison

For a surviving almost-split sequence `epsilon` over `B`, let

```text
b(epsilon) = number of its nonprojective B-middle occurrences,
m_P(epsilon) = multiplicity of P in its middle term.
```

Let `nu_A(X)` be the number of nonprojective `A`-summand occurrences in
`X`.  By Section 1, a surviving middle occurrence changes its projective
status precisely when it is `P`.  The removed sequence `(1)` has the
projective summand `U`, so its nonprojective-middle count is `nu_A(X)`.
Therefore

```text
beta(A)=max(
  nu_A(X),
  max_(epsilon an almost-split sequence of B)
      (b(epsilon)+m_P(epsilon))
),                                                        (3)

beta(B)=max_epsilon b(epsilon).                            (4)
```

This is an equality, not only an estimate.  It lists the removed sequence
and every surviving sequence, and these exhaust the almost-split sequences
of `A`.

## 3. Consequence when the quotient is special biserial

Assume now that `B` is special biserial.  Since `B` is representation-finite,
it is biserial: the radical of every indecomposable projective is the sum of
at most two uniserial branches, with zero or simple intersection.  Such a sum
has at most two indecomposable direct summands.  Equation `(2)` consequently
gives

```text
nu_A(X) <= number of indecomposable summands of X <=2.     (5)
```

Also `b(epsilon)<=2` for every `epsilon`, by the
Skowronski--Waschbusch characterization `beta(B)<=2`.
Combining `(3)`--`(5)` proves the exact one-step criterion

```text
A is special biserial
  if and only if
b(epsilon)+m_P(epsilon)<=2
for every almost-split sequence epsilon of B.              (6)
```

Thus the removed Drozd--Kirichenko mesh can never hide the equality
obstruction once the quotient is special biserial: its nonprojective part is
already bounded by the two branches of `rad_B(P)`.  The only possible hidden
obstruction is a **surviving** mesh in which the new projective `P` occurs as
a middle summand and where forgetting its projectivity raises the
nonprojective count above two.

In the usual multiplicity-one case, `(6)` has the particularly transparent
form

```text
the sole bad configuration is a B-mesh with middle term
P direct_sum Y_1 direct_sum Y_2,
where Y_1 and Y_2 are nonprojective.                         (7)
```

Formula `(6)`, rather than `(7)`, is the load-bearing statement; it also
covers repeated middle summands and valuations.

## 4. Remaining cover-free equality lemma

Iterated rejection preserves magnitude and rank.  If the terminal inequality
is strict whenever a three-middle mesh remains, terminal equality gives a
string algebra, hence a special-biserial algebra.  To lift equality back
through the rejection chain, it is now enough to exclude `(6)` at each
inverse step.

This is much smaller than an unrestricted beta-comparison theorem.  One need
only analyze the almost-split sequences of a representation-finite
special-biserial algebra which contain the distinguished projective
`P=U/S` in the middle.  The full projective radical is already controlled by
`(5)`.  A likely direct route is the Butler--Ringel hook/cohook description:
show that a mesh through this new projective has at most one other
nonprojective middle occurrence, unless its two biserial branches have a
common continuation; the latter should create a band and contradict
representation-finiteness.  That last implication is not proved here.

## Source locators

- Børve--Horiatakis--Kalck, *Magnitude of module categories*,
  arXiv:2607.07555v1, `magnitude.tex` lines 526--578: the four-part
  Drozd--Kirichenko comparison and preservation of magnitude and rank.
- Auslander--Reiten--Smalø, *Representation Theory of Artin Algebras*,
  Proposition V.5.5, printed pages 169--170; local derivative
  `references/derived/text/auslander-reiten-smalo-middle-term-v.ocr.txt`,
  PDF pages 179--180: the explicit sequence
  `0->rad U->U direct_sum rad U/soc U->U/soc U->0`.
- Børve--Horiatakis--Kalck, `magnitude.tex` lines 755--783: the
  Skowronski--Waschbusch criterion and the biserial projective-radical
  description used in `(5)`--`(6)`.

## Canonical implications

- Add the exact beta comparison `(3)` and the one-step equality criterion
  `(6)` as Claim 58.
- Replace the vague warning that rejection can hide a four-middle mesh by the
  precise surviving-projective-middle obstruction `(6)`.
- Keep exclusion of that local obstruction open; do not infer it merely from
  preservation of magnitude.
