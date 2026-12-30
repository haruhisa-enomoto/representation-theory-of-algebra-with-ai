# Scope correction for the KMT Coxeter--Bruhat counterexample

Date: 2026-08-11T15:51:06+09:00
Agent: codex
Status: proved/agent for the mathematical audit; source statement checked in
arXiv:2501.09447v2

## Correction

The cyclic Nakayama algebra with Kupisch series `(4,4,5,6,5,5)` in
[`2026-08-11-001621-kmt-bruhat-counterexample.md`](2026-08-11-001621-kmt-bruhat-counterexample.md)
is a valid counterexample to the first open question in
Klász--Marczinzik--Thomas, *Auslander regular algebras and Coxeter matrices*,
arXiv:2501.09447v1, TeX lines 775--819.  It is not a counterexample to the
current question in arXiv:2501.09447v2.

The earlier note incorrectly reported on 2026-08-11 that arXiv still listed
only v1.  Version 2 had been submitted on 2026-07-18.  It corrects the
admissible-order definition at TeX lines 227--228 and, at TeX lines 907--912,
replaces the first question by:

```text
Let A be a 2-Gorenstein acyclic quiver algebra of finite global dimension,
with an admissible ordering of the simples, and suppose U_1=id in a Bruhat
factorization of its Coxeter matrix.  Must A be Auslander regular?
```

Thus v2 adds both `2`-Gorenstein and acyclic-quiver hypotheses.

## Mathematical audit of the v1 witness

The mathematical calculation in the earlier note was rechecked independently
from the uniserial structure and by rerunning its exact QPA verifier over `Q`,
`GF(2)`, and `GF(5)`.

For the oriented six-cycle and the four displayed monomial relations, the
indecomposable right projectives have lengths `(4,4,5,6,5,5)`, so
`dim_k A=29`.  Iterating projective covers of uniserial syzygies gives the
listed simple projective dimensions

```text
(pd S1,...,pd S6) = (5,7,6,1,3,1),
```

and hence `gldim A=7` over every field.  The indecomposable injectives are

```text
I1=M(3,5)=P3,  I2=M(4,5),  I3=M(4,6)=P4,
I4=M(6,5)=P6,  I5=M(2,4)=P2,  I6=M(3,4),
```

with projective dimensions `(0,7,0,0,0,6)`.  The first two terms in the
minimal injective coresolution of the right regular module are

```text
I^0 = I1 + 2 I3 + 2 I4 + I5,
I^1 = I4 + I6.
```

Consequently `I^0` is projective, so the algebra is `1`-Gorenstein in the
paper's convention.  However,

```text
pd I^1 = pd I6 = 6 > 1,
```

so it is not `2`-Gorenstein and therefore is not Auslander regular.  The first
occurrences of the injectives give grades `(0,3,0,0,0,1)`, making
`(S2,S6,S1,S3,S4,S5)` admissible in the non-increasing-grade convention.

The right-projective dimension-vector matrix `W` in the earlier note gives the
paper's Coxeter matrix as `C=-W W^{-T}`.  In that admissible order, direct
multiplication verifies the displayed factorization `C=P U`, with `P` a
permutation matrix and `U` invertible upper triangular.  Thus the v1
counterexample is mathematically sound and field-independent.

## Failure to meet the v2 hypotheses

The witness fails both hypotheses added in v2:

1. its Gabriel quiver is the oriented six-cycle, hence is not acyclic; and
2. `pd I^1=6>1`, hence it is not `2`-Gorenstein.

It therefore supplies no negative answer to the current v2 question.  It
should not be sent to an author as a resolution of that question.  It may be
described only as a counterexample to the superseded v1 formulation.

## Canonical implications

- The earlier computation and claim remain valid only for
  arXiv:2501.09447v1.
- The first question in arXiv:2501.09447v2, TeX lines 907--912, remains open in
  this repository.
- The v2 correction removes the earlier admissible-order ambiguity: source
  lines 227--228 now explicitly impose non-increasing grades.
