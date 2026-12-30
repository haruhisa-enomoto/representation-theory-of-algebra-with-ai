# Mouth length bounds the Loewy length of a faithful tube's algebra

Date: 2026-11-06T18:33:28+09:00
Agent: Codex

Status: proved/agent. Constructing-agent deduction from claim 15; not
independently audited or owner-checked. No historical novelty is claimed.
Problem 12 remains unresolved in general.

Let A be finite dimensional over an algebraically closed field k, let J be
its Jacobson radical, and let T be a homogeneous stable tube with mouth M₁
and quasi-length-n modules M_n. Write ℓ for the composition length of M₁
and I=ann_A(T).

## 1. Radical bound

Then J^ℓ⊆I. Equivalently, the faithful quotient B=A/I has Loewy length
at most ℓ. No tameness or standardness hypothesis is needed.

By [claim 15's construction](2026-11-06-172806-problem-12-formal-tube-realization.md),
there is a k[[t]]–A-bimodule W, free of finite rank over R=k[[t]], with
W/tⁿW≅M_n. Put K=k((t)) and W_K=K⊗_R W. Its annihilator in A is
exactly I: W injects into W_K, and an element kills every quotient W/tⁿW
if and only if it kills W, since ⋂_n tⁿW=0.

Choose one primitive idempotent e_i for each isomorphism class of simple
A-modules. As k is algebraically closed, A/J is a product of full matrix
algebras over k. After extension to K, these factors remain full matrix
algebras, J⊗_k K is the radical of A_K=A⊗_k K, and the same e_i index
the simple A_K-modules. Composition length over either algebra is the sum
of the dimensions at these chosen primitive idempotents. This also applies
when A is not basic: use one representative, rather than all equivalent
primitive idempotents, for each simple class.

Each W e_i is an R-direct summand of the finite free module W, hence is
free, and reduction modulo t gives M₁e_i. Therefore

```text
length_(A_K)(W_K)
  = Σ_i dim_K(W_K e_i)
  = Σ_i rank_R(W e_i)
  = Σ_i dim_k(M₁e_i)
  = ℓ.
```

A module of composition length ℓ is annihilated by the ℓ-th power of
the radical. Thus W_K(J⊗_k K)^ℓ=0. Restricting to A and using the
annihilator equality above proves J^ℓ⊆I. Since rad(B)=(J+I)/I,
the Loewy-length assertion follows.

## 2. Tubes with mouth length at most two

Every homogeneous stable tube whose mouth has composition length at most
two lies in a k-linear controlled exact embedding L→mod A. It can be
controlled by semisimple A-modules, and ann_A(M_n)=I for all n≥2.
This conclusion does not require A to be tame.

Indeed, the radical bound makes B=A/I radical-square-zero. The quotient
reduction in [the annihilator note, section 4](2026-11-06-131003-problem-12-annihilators.md#4-quotient-reduction-and-its-limit)
shows that T remains an actual homogeneous stable tube in mod B. Apply
claim 14's radical-square-zero theorem to B and inflate its controlled
embedding to A. Fullness of inflation preserves Hom spaces and all
factorizations through the control objects. A semisimple B-module is also
semisimple over A. The annihilator conclusion lifts from B as well.

In fact ℓ=1 cannot occur: B would be semisimple, contradicting the nonsplit
almost split self-extension of M₁. Thus the nonvacuous small-mouth case
is ℓ=2.

## Canonical implications

Claim 15 gains the general radical bound. Claim 14's positive class includes
all tubes with mouth composition length two, even when the original algebra
has nonzero radical square. Any counterexample to Problem 12 must have mouth
composition length at least three. The radical bound does not by itself
bound the quasi-length at which the common annihilator is detected. No
computations or new data outputs are used.
