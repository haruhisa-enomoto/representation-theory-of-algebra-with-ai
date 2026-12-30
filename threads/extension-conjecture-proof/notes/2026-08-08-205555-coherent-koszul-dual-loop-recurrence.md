# Coherent Koszul duals force all-degree loop recurrence

Date: 2026-08-08T20:55:55+09:00
Agent: codex
Type: proof and exact finiteness boundary

## Statement

Let `A` be a finite-dimensional split basic Koszul algebra over a field,
let `S_p` be the simple at a vertex `p`, and let `E=A^!` be the quadratic
Koszul dual. If `A` has a loop `sigma` at `p`, write

```text
u=sigma^! in p E_1 p
```

for the dual loop. Suppose, in the left-module convention, that every cyclic
graded left ideal

```text
E u^i,                         i>=1,
```

is of graded type `FP_infinity`: it has a graded projective resolution all of
whose terms are finitely generated. Then

```text
u^n != 0 in p E_n p,
Ext_A^n(S_p,S_p) != 0                         for every n>=1.       (1)
```

Consequently the Extension Conjecture holds, in the stronger all-degree
form, for every finite-dimensional Koszul algebra whose Koszul dual is left
graded coherent. It also holds when the dual is right graded coherent, by
passing to the opposite algebra.

This strictly weakens the noetherian hypothesis in Bouhada--Huang--Lin--Liu's
theorem: graded coherence is sufficient, and the local `FP_infinity`
condition on the powers of the one chosen loop is the actual input. This is
a class theorem, not a resolution of the universal Extension Conjecture.

## Finite-type resolutions are the exact trace input

Because `A` is finite-dimensional, choose `t` with `A_n=0` for `n>t`.
Koszul duality gives the graded simple `S_p^!` over `E` a colinear injective
coresolution whose degree-`n` term is

```text
direct_sum_x I_x^! <n> tensor e_x A_n e_p.
```

It therefore vanishes above degree `t`. Let `P^(i)` be a minimal graded
projective resolution of `E u^i`. The `FP_infinity` assumption makes every
term of `P^(i)` finitely generated. For every internal shift `s`, minimality
identifies the multiplicity of `P_p^!<s>` in homological degree `n` with the
corresponding graded Ext group. Computing that Ext group through the displayed
injective coresolution shows

```text
P_p^!<s> is not a summand of P^(i)_n       for n>t.                 (2)
```

After forgetting the grading, `P^(i)` is therefore a `p`-bounded resolution
by finitely generated projectives in the sense of Igusa--Liu--Paquette. This
is the only place where the published proof uses noetherianity: it uses it to
produce precisely these finite-type resolutions.

If `E` is left graded coherent, the cyclic ideal `E u^i` is a finitely
generated graded submodule of the rank-one free module `E`. It is finitely
presented, and coherence applied inductively to the successive kernels gives
a graded resolution by finitely generated projectives. Thus coherence implies
the local hypothesis above.

## Localized trace excludes a nilpotent dual loop

Assume for contradiction that `u^r=0`. Apply the localized
Hattori--Stallings trace to the finite filtration

```text
0=E u^r subset E u^(r-1) subset ... subset E u subset E.          (3)
```

The modules in (3) have `p`-bounded finite-type projective resolutions by
(2). Right multiplication by `u` is a left `E`-module map, sends every term
of (3) into the next one, and hence induces the zero map on every successive
quotient. Additivity of the left-module version of the localized trace
therefore telescopes from its trace on `E` to its trace on zero. Hence

```text
u in [E,E] + E(1-p)E.                                            (4)
```

The degree-one `p`-`p` component of the right side of (4) is zero. Indeed,
`E_0` is the vertex-semisimple algebra. A degree-one commutator has one
degree-zero factor; its `p`-`p` component vanishes because vertex idempotents
commute with a loop. A degree-one element of `pE(1-p)Ep` would have to split
its degree as `0+1` or `1+0`, and orthogonality of the vertex idempotents
kills both possibilities. But `u` is a nonzero degree-one loop, a
contradiction. Thus `u` is not nilpotent.

Since `u^n` belongs to `pE_n p`, every such corner is nonzero. The linear
Koszul resolution of `S_p` has multiplicity

```text
dim_k(p E_n p)=dim_k Ext_A^n(S_p,S_p)
```

at the marked vertex, proving (1).

## Why this does not yet remove coherence

Without the local `FP_infinity` condition, a cyclic ideal `E u^i` can have a
minimal graded resolution with infinitely many generator shifts in a fixed
homological degree. Bounded marked self-Ext still removes the marked
projective above degree `t`, but it does not make the lower resolution terms
finitely generated. Forgetting the grading then produces an infinite-rank
projective, for which the ordinary Hattori--Stallings trace used in (3) is
not defined.

A coefficientwise graded repair does not bypass this: multiplication by the
positive-degree loop contributes the same ungraded degree-one coefficient
from arbitrarily many internal shifts, while weighting those shifts destroys
the cyclic trace identity. Thus the remaining universal Koszul problem is
exactly a coherence/perfect-image problem for the dual loop powers, not a
missing Cartan or Hilbert-series identity.

## Source locators

- Igusa--Liu--Paquette, *A proof of the strong no loop conjecture*,
  arXiv:1103.5361, source lines 251--324 for the localized trace on
  `p`-bounded finite-projective resolutions, lines 336--387 for additivity,
  and lines 396--419 for the nilpotent-power filtration.
- Bouhada--Huang--Lin--Liu, *A representation theoretic perspective of
  Koszul theory*, arXiv:2411.15449v1, source lines 1068--1137 for the Koszul
  dual resolutions and lines 1360--1380 for the published noetherian-dual
  Extension theorem.

## Canonical implications

- In the Koszul-dual trace proof, noetherianity can be replaced by graded
  coherence, or locally by the `FP_infinity` property of the chosen dual
  loop-power ideals.
- Under that hypothesis, one loop forces marked self-Ext in every positive
  degree, not merely infinitely many degrees.
- The exact obstruction to extending this proof to arbitrary Koszul duals is
  infinite generation inside the images of powers of the dual loop.
