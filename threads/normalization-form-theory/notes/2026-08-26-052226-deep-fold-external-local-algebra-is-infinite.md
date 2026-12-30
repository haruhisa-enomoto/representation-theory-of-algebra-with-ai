# The deep fold external local algebra is representation-infinite

Date: 2026-08-26T05:22:26+09:00
Agent: codex
Status: proved/agent

## Proposition 165

Write path products from left to right.  Over any algebraically closed field
`k`, let `Λ` be the three-object algebra given by the arrow list

```text
r:b→b,             e:b→x,             l:x→b,             d:z→x,
```

and the relations are

```text
le=0,              lre=0,             lr²=0,
r²e=0,             r³=0,              dlr²=0,
el=r².                                                   (165.1)
```

Then `dimₖΛ=12`, and `Λ` is representation-infinite in every characteristic.

This is the local algebra forced by one attempted external entrance into a
fold after the corner radicals and the cubic fold socle have been removed.
The present proposition is only the local obstruction theorem.  The ambient
ray-category reduction to `(165.1)` is the next separate step.

## 1. The complete normal basis

The rewrite `el→r²`, together with the six zero words in `(165.1)`, is
terminating.  Its complete nonzero irreducible words are

```text
Λ(b,b):  1,r,r²                  Λ(x,x): 1
Λ(z,z):  1                       Λ(z,x): d
Λ(z,b):  dl,dlr                  Λ(x,b): l,lr
Λ(b,x):  e,re.                                          (165.2)
```

All critical overlaps reduce to zero on both sides; the exact normalizer in
the certificate verifies completeness.  Thus `(165.2)` is a basis and
`dimₖΛ=12` over every field.

## 2. A sparse integral module

There is a right `Λ`-module `M` with dimension vector

```text
(dim M_b,dim M_x,dim M_z)=(14,11,5).                    (165.3)
```

Its four action matrices have respectively `14,8,10,5` nonzero entries, all
equal to `±1`.  They are recorded explicitly in

```text
experiments/normalization-form-theory/deep_fold_external_obstruction.py.
```

Direct integral matrix multiplication verifies all relations `(165.1)`.
Thus reduction of the same matrices defines `M` over every field, including
characteristic two.

## 3. The endomorphism ring is local in every characteristic

An endomorphism is a triple of matrices of sizes `14,11,5` commuting with
the four arrow actions.  This gives an integral homogeneous system with

```text
483 equations and 342 unknowns.                         (165.4)
```

The certificate performs two complementary exact reductions.

First, it finds a `54`-element integral nullspace basis with coefficients in
`{0,±1}`.  Every basis vector has a private coordinate equal to `1`, so these
vectors remain linearly independent after reduction modulo every prime.

Second, integer elimination splits off `288` pivots, every pivot equal to
`±1`, and leaves the zero matrix.  These are unimodular row and column
operations, so `(165.4)` has rank `288` over every field.  Its kernel always
has dimension `342−288=54`; hence the reduced integral vectors are the full
endomorphism basis in every characteristic.

Inspection of this complete basis gives two facts:

1. all `30` diagonal entries of an endomorphism are one common scalar `a`;
2. the `95` possible off-diagonal positions form an acyclic directed graph.

A topological order makes every endomorphism triangular.  Therefore

```text
φ-a·1_M
```

is strictly triangular and nilpotent.  The map

```text
EndΛ(M)→k,                         φ↦a
```

is an algebra epimorphism whose kernel is a nilpotent ideal.  Thus
`EndΛ(M)` is local and `M` is indecomposable over every field.

## 4. The finite-type numerical criterion

For a basic algebra over an algebraically closed field, module length equals
vector-space dimension.  Bongartz's finite-type missing-length criterion
says that a representation-finite finite-dimensional algebra has no
indecomposable of length

```text
max(2 dimₖΛ,30).
```

The exact source is K. Bongartz, *Indecomposables live in all smaller
lengths*, arXiv:0904.4609v2: the finite-type criterion is stated at TeX lines
76--83, and the refinement of its missing length to
`max(2 dim A,30)` is stated at lines 1963--1965.  This general numerical
criterion is independent of the BGRS normalization and form theorems.

Here

```text
max(2 dimₖΛ,30)=max(24,30)=30=dimₖM.
```

The indecomposable `M` therefore contradicts representation-finiteness and
proves Proposition 165.

## Exact verification

The deterministic command

```text
uv run python \
  experiments/normalization-form-theory/deep_fold_external_obstruction.py
```

was run under Python `3.12.11` and SymPy `1.14.0`.  It uses exact integer and
rational arithmetic only.  The full manifest and expected output are in

```text
results/normalization-form-theory/deep_fold_external_obstruction.md.
```

## Canonical implications

- Admit the characteristic-free representation-infinite local algebra
  `(165.1)` as a reusable external-fold obstruction.
- Replace the nine-object Figure-51-style cleavage calculation by one sparse
  module and a uniform triangular-commutant certificate once the ambient
  three-object quotient has been derived.
- Do not yet claim the full penny-farthing isolation lemma: the remaining
  obligation is the human reduction from an arbitrary external product
  `P(z,b)r≠0` to `(165.1)`.
