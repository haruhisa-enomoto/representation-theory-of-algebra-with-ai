Date: 2026-08-18T09:54:47+09:00
Agent: Codex (GPT-5)
Type: proof

# The Koszul-dual bimodule is the universal framed prodeformation

## Result and exact source statement

Work over the characteristic-zero field fixed in the paper's deformation
theory section.  Let `A` be a connective dga, let `S` be a one-dimensional
`A`-module, put `E=REnd_A(S)`, and write

```text
P=B^sharp E,             E!=(BE)^*=lim P.
```

The complete formal conjecture is:

> Let `A` be a connective dga and let `S` be a one-dimensional `A`-module.
> Let `E := REnd_A(S)` be the derived endomorphism dga of `S`. Then the image
> of the deformation `E! in Def_A^fr(S)(E!)` along the map
> `Def_A^fr(S)(E!) -> proDef_A^fr(S)(B^sharp E)` of Remark `prodefob` is the
> universal framed prodeformation of `S` as an `A`-module.

This is Conjecture `ufpdconj` in Matt Booth, *The derived deformation theory
of a point*, [arXiv:2009.01590v2](https://arxiv.org/abs/2009.01590v2), TeX
lines 1783--1786.  It is true at its full stated scope.

Status: `proved/agent`.

## Proof

Choose the framing `S=k`.  The action of `A` on this one-dimensional vector
space is an augmentation `epsilon:A->k`.  The natural Koszul-duality
quasi-isomorphism in Proposition `kdisrend` gives

```text
A! ~= REnd_A(k)=E.                                           (1)
```

Koszul duality preserves quasi-isomorphisms.  We may consequently replace
`E` by `A!`, after which

```text
P=B^sharp(A!),             E! ~= A!!.                        (2)
```

Under (2), the `A-E!`-bimodule in the conjecture is the regular right
`A!!`-module whose left action is the canonical double-Koszul-dual, or
derived double-centralizer, map

```text
eta_A:A -> A!!.                                              (3)
```

We first identify every finite component of its associated prodeformation.
Present `P` by the finite sub-dg coalgebras of `B(A!)`.  Thus a level has the
form

```text
Gamma_C=C^*,        C subset B(A!) finite,
```

and the canonical projection `f_C:P->Gamma_C` has limit map
`q_C:A!!->Gamma_C`.  Base change of the bimodule in (3) to this level is the
regular right `Gamma_C`-module with left action

```text
A --eta_A--> A!! --q_C--> Gamma_C.                           (4)
```

On the other hand, dualising `f_C` gives the inclusion
`C->B(A!)`, hence the restriction

```text
pi_C:C -> A!                                                 (5)
```

of the universal twisting cochain.  The bar/cobar unit--counit triangle
identity says exactly that the Maurer--Cartan element of the action (4) is
(5): the double-dual map `eta_A` is induced by the universal evaluation
twisting cochain, and the quotient `q_C` restricts it from `B(A!)` to `C`.
The paper's finite-level classification `explicitwistfr` therefore gives a
framed isomorphism

```text
(Gamma_C, left action q_C eta_A)
    ~= S_tilde tensor_(pi_C) Gamma_C
     = S tensor^L_(f_C) Gamma_C.                             (6)
```

This triangle identity is natural in inclusions of finite subcoalgebras and
is the identity on the coaugmentation.  Hence the isomorphisms (6) respect
both transition maps and the canonical framings.  This is an equality of the
two diagrams before taking a homotopy limit, not merely an equality of their
individual isomorphism classes.

Now apply the paper's equivalence

```text
proDef_A^fr(S)(P) ~= RMap(P,P).                              (7)
```

Under `RMap(P,P) ~= holim_C RMap(P,Gamma_C)`, the identity of `P` is the
compatible family of canonical projections `{f_C}`.  By (6), the image of
the deformation `E!` is the compatible family of framed twists classified
by precisely these maps.  Its class under (7) is therefore `id_P`, which is
the definition of the universal framed prodeformation.

The paper formally defines the universal element over `tau_(<=0)P`.  Its
preceding truncation equivalence identifies maps from `P` to connective
pro-Artinian targets with maps from `tau_(<=0)P`; thus the argument gives the
identity in the paper's exact connective convention.

## Why this closes the paper's gap

The paper proves

```text
E! ~= holim_C (S tensor^L_(f_C) Gamma_C)
```

as `A-E!`-bimodules, but correctly does not infer from this alone that base
change to each `Gamma_C` recovers the corresponding twist.  The proof above
does not commute base change with that homotopy limit.  It identifies the
finite reductions directly through the bar/cobar triangle identity.

There is a useful earlier partial check in Booth's thesis,
arXiv:1911.09626, TeX lines 1586--1595.  For a noetherian ordinary algebra it
proves the assertion along an Artinian Postnikov tower and records the same
finite-coefficient Cotor calculation for any Artinian quotient.  The
noetherian hypothesis there is used to ensure that the chosen Postnikov
levels are Artinian.  In the present proof the levels are duals of finite
subcoalgebras by definition, so neither noetherianity, perfection,
cohomological local finiteness, nor a Postnikov hypothesis enters.

The framing is load-bearing: the coaugmentation-normalized triangle identity
ensures that (6) is a framed isomorphism, rather than only an isomorphism after
forgetting the framing.  Naturality before the homotopy limit also avoids the
invalid replacement of `pi_0 holim` by a limit of `pi_0` sets.

## Source and audit locators

- Characteristic-zero setting: paper TeX lines 996--1001.
- Natural identification `A! ~= REnd_A(k)`: lines 679--690.
- Framed prorepresentability: lines 1513--1530 and 1735--1744.
- Passage from a complete deformation to a prodeformation: lines 1691--1694.
- Truncation and definition of the universal framed element: lines
  1769--1778.
- Exact conjecture: lines 1783--1786.
- Finite twisting classification: lines 1788--1798.
- The paper's homotopy-limit calculation and universal twisting cochain:
  lines 1801--1817.
- Earlier noetherian/Postnikov calculation and arbitrary-Artinian-quotient
  remark: thesis arXiv:1911.09626, TeX lines 1586--1595.

The local source catalog and local full-text corpus contain no later source
claiming a proof or refutation of the full connective-dga conjecture.

## Canonical implications

- Add Booth's universal framed prodeformation conjecture to the umbrella
  catalog as `proved/agent` at full scope.
- Exclude it from future target selection unless the owner requests an
  independent audit or publication treatment.
