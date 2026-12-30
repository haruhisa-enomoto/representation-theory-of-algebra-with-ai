# Idempotent Nakayama and Yamagata dominant-dimension branches

Date: 2026-07-21T06:24:22+09:00
Agent: codex

## Scope and method

This checkpoint resolves the two candidates exposed by productive saturation
Pass G.  The load-bearing readings used the exact local TeX for
arXiv:math/0301347v1, arXiv:1605.09634v3, arXiv:1609.00588v1, and
arXiv:2208.03464v1.  All four were acquired through the repository's canonical
arXiv helper.  No PDF was opened, rendered, or text-extracted for this audit.

The two new branches live at different logical levels.  Idempotent Nakayama
has a fixed-algebra predicate, but its equivalence with ARC/GNC changes the
algebra.  Yamagata's conjecture is inherently a uniform assertion about a
whole family of algebras and has no informative fixed-algebra predicate.

## 1. Idempotent Nakayama conjecture

Buchweitz uses right modules throughout
(arXiv:math/0301347v1, `arxiv-source.tex` 720--728).  For an idempotent `e` of
`C`, put

```text
e' = 1-e,       Cbar = C/CeC,       Cbar' = C/Ce'C.
```

The pair `(C,e)` is a Wedderburn context when `Cbar'=0` and
`grade_C(Cbar)>=2`, where grade is computed on right modules.  The exact
definition and its Auslander-context/Wedderburn-projective descriptions are at
lines 1361--1400.  Define `INC_R(C)` to say that, for every such `e`,

```text
Ext_C^i(Cbar,C)=0 for every i>=0  =>  Cbar=0.
```

Define `INC_L(C)=INC_R(C^op)`.  Buchweitz's definition is at lines
1501--1514.  The alternative trace-ideal formulation `INCp_R`, written `INC'`
in the source, is at lines 1516--1529.

The same-ring implication is immediate and explicitly recorded:

```text
SNC_R(C) => INC_R(C),
SNC_L(C) => INC_L(C).
```

For the source's class of rings finite over a commutative noetherian ring, its
principal proposition is the universal conjecture-class relation

```text
SNC_R_all => INCp_R_all <=> INC_R_all <=> GenGNC_R_all.
```

Here `GenGNC_R(A)` says every finitely generated self-orthogonal right
`A`-generator is projective.  It is formally equivalent, for a fixed `A`, to
`ARC_R(A)`: adjoining `A` turns an ARC test module into a self-orthogonal
generator, while a generator already has `A` in its additive closure.  For
Artin algebras, Buchweitz recalls the Auslander--Reiten equivalence between
the generator formulation and the simple-module GNC formulation.  Thus, on
finite-dimensional algebras,

```text
SNC_all => INC_all <=> ARC_all <=> GNC_all.
```

The exact statements and proof are at lines 1451--1559.  The proof explicitly
passes from `(C,e)` to `eCe` and `e'Ce'`, and in the reverse direction forms
`End_A(M+A)`.  Therefore it does **not** prove either
`INC_R(A)=>ARC_R(A)` or `ARC_R(A)=>INC_R(A)` for one fixed algebra.  The
universal equivalence is an equivalent-strength reformulation of the open
GNC/ARC class, not a resolution.

The source's broader noetherian-algebra scope is stable under the constructions
used in the proof, and those constructions also remain finite-dimensional
over the same field.  Its warning about a Schulz example outside the
finite-over-the-centre class, at lines 1572--1577, does not refute the present
finite-dimensional node.

## 2. Yamagata's uniform dominant-dimension conjecture

Fix a field `K`.  For `n>=1`, let `X_K(n)` be the connected
nonselfinjective finite-dimensional `K`-algebras with exactly `n` simple
modules and put

```text
d_K(n) = sup { domdim(A) | A in X_K(n) }.
YamDom_K : d_K(n)<infinity for every n>=1.
```

Equivalently, one finite-valued function of `n` bounds all those dominant
dimensions.  Marczinzik fixes finite-dimensional algebras over an arbitrary
field and right modules at arXiv:1605.09634v3, `arxiv-source.tex` 150--154 and
220--250, and gives the exact NC/Yamagata formulations at lines 454--464.
ArXiv:1609.00588v1 independently repeats the formulation and calls it stronger
than NC at lines 130--151.  The conservative notation retains `K`: neither
audited source explicitly requires one bound simultaneously over all fields.

The direct family-level implication is

```text
YamDom_K => NC_all,K.
```

It follows by evaluating the common bound at the number of simples. Dominant
dimension is left-right symmetric (arXiv:1609.00588v1,
`arxiv-source.tex` 258), so the source's right-regular formulation matches the
project's left-module NC convention. For a
disconnected algebra, dominant dimension is the minimum of the dominant
dimensions of its connected blocks, so connected bounds suffice.  Composing
with the parameterwise fixed-field form of claim 27 gives `TC1_all,K` and
`TC2_all,K`; its endomorphism-ring constructions preserve `K`. These remain
universal family statements. There is no node `YamDom(A)`: on one algebra, the purported uniform
bound is merely finiteness of its dominant dimension.  Ordinary FDC and
YamDom have the common consequence NC, but the sources prove no implication
between them; pointwise finite finitistic dimensions supply no uniform bound
in `n`.

The general conjecture remains open in the checked forward literature.
ArXiv:2208.03464v1, `arxiv-source.tex` 212--228, still treats it as a
conjecture in 2022.  The later published Hu--Yin version adds a
representation-finite-base Morita known class, but the exact arXiv v1 does not
contain the published proposition, so it is auxiliary rather than
load-bearing here.

Marczinzik proves genuine uniform known classes.  If the minimal faithful
projective-injective corner is Nakayama with `s` simples, then
`domdim(A)<=2s` (arXiv:1605.09634v3, lines 552--603).  Every
nonselfinjective monomial algebra with `n` simples satisfies
`domdim(A)<=2n-2`, and the bound is attained by Nakayama algebras for every
`n>=2` (lines 607--646 and 762--771).  These are known-class results, not
additional conjecture arrows.

If the minimal faithful projective-injective corner is acyclic with `s`
simples, then `domdim(A)<=s` (arXiv:1605.09634v3, lines 482--497). This is a
further known class, not another conjecture edge.

## 3. Source and terminology guards

- Yamagata's original 1996 *Handbook of Algebra* chapter was not found in the
  local catalog or targeted Benson lookup.  The two exact Marczinzik TeX
  formulations suffice for the admitted edge, but the original field
  quantifier remains a preserved source gap.
- Gao--Koenig's 2015 paper uses `SNC'(Lambda;T,M)` for a condition on one
  specified algebra/module tuple.  Its Corollary 3.2 proves instances under
  evaluation-map hypotheses, while specialization of the second module to
  `Lambda` recovers ordinary SNC.  It is not a universal conjecture node and
  adds no graph edge; universally quantifying over every `M` would already
  fail for `M=0`.
- A 2023 MathOverflow question proposes a uniform depth analogue of YamDom.
  No published primary source was found in this audit, so it is not admitted
  as a literature node.
- `YamDom` is not NC, SNC, GNC, or the refuted general finitistic
  dominant-dimension assertion in claim 51.

## Canonical implications

- Add fixed `SNC_R(A)=>INC_R(A)` and its opposite-side version.
- Add universal `INC_all<=>ARC_all<=>GNC_all`, guarded as algebra-changing.
- Add the family-level edge `YamDom_K=>NC_all,K`; hence, through claim 27,
  `YamDom_K=>TC1_all,K` and `YamDom_K=>TC2_all,K`.
- Do not add fixed INC--ARC/GNC arrows, a fixed YamDom node, or an
  FDC--YamDom arrow.
