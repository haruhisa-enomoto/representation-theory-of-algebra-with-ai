Date: 2026-07-21T08:57:53+09:00
Agent: codex
Type: proof

# Representation-finite quotient and generation--cogeneration criteria

## Scope

Let `A` be an Artin algebra, let `T` be a self-orthogonal tau-tilting left
`A`-module, put `I=Ann_A(T)` and `R=A/I`.  This note combines the explicit
finitistic-dimension obstructions in claims 1 and 3 with a June 2026
theorem of Xu and Zhang.

## Results

The following quotient criterion holds over an arbitrary Artin algebra:

```text
R=A/Ann_A(T) representation-finite => T is 1-tilting over A.  (1)
```

Consequently the Self-orthogonal tau-tilting Conjecture holds for
representation-finite and minimal representation-infinite Artin algebras.

There is also a module-specific criterion.  Assume that `A` is a
finite-dimensional basic algebra over an algebraically closed field.  Then

```text
fac_A(T) intersect sub_A(T) representation-finite
  => T is 1-tilting over A.                                   (2)
```

In particular, it is enough that either `fac_A(T)` or `sub_A(T)` is of
finite representation type.

## Proof of the quotient criterion

Suppose that `T` is not `1`-tilting.  Claim 1 gives

```text
findim(mod-R)=infinity
```

for finitely generated right `R`-modules.  If `R` is
representation-finite, then its right module category has only finitely
many indecomposable objects.  The finite projective dimensions among them
have a finite maximum, contradicting claim 1.  This proves (1).

If `A` is representation-finite, so is every factor algebra.  If `A` is
minimal representation-infinite and `T` were a counterexample, then
`I!=0`, since a faithful tau-tilting module is `1`-tilting.  Hence `R` is a
proper representation-finite factor algebra, and (1) again applies.

## Literature input for the generation--cogeneration criterion

Mingfei Xu and Xiaojin Zhang, *tau-tilting modules, depth and delooping
level*, arXiv:2606.11684v1 (10 June 2026), work with finite-dimensional
basic algebras over an algebraically closed field and finitely generated
right modules.  Their Theorem 5.3 states that, for a tau-tilting right
`C`-module `U`,

```text
Fac_C(U) intersect Sub_C(U) representation-finite
  => findim(End_C(U)^op)<infinity.
```

The exact conventions and scope are in source TeX lines 64, 82, and 124;
the theorem and proof are at lines 581--585.  Corollary 5.4 at lines
587--590 gives the separate `Fac` and `Sub` conditions.  This exact
literature input has status `proved/literature`.

Apply that theorem to the right `A^op`-module underlying the left
`A`-module `T`.  Put

```text
E=End_A(T),
B=E^op.
```

The paper's conclusion is exactly finiteness of the finitistic dimension
of finitely generated right `B`-modules.  The left-module categories
`fac_A(T)` and `sub_A(T)` become the paper's right-module categories under
this passage to `A^op`.  But claim 3 says that a counterexample forces

```text
findim(mod-B)=infinity.
```

This contradiction proves (2) and its two stated special cases.

## Audit boundary

The quotient criterion (1) is an agent proof from claim 1 and requires no
field hypothesis.  Criterion (2) uses the exact scope of Xu--Zhang
Theorem 5.3; it is not being asserted here for arbitrary Artin base rings.
Neither criterion proves that the relevant quotient or torsion
intersection is representation-finite in the universal case.

## Canonical implications

- Add (1)--(2) to the confirmed classes of the conjecture.
- In the universal problem, a counterexample must have both a
  representation-infinite quotient `A/Ann_A(T)` and, under the field
  hypotheses of (2), a representation-infinite category
  `fac_A(T) intersect sub_A(T)`.
- The recent relative-delooping theorem strengthens the endomorphism-side
  obstruction by providing a checkable categorical finiteness criterion,
  but does not make that criterion automatic.
