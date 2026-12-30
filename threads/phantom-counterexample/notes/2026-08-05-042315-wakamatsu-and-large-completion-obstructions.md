# Wakamatsu and large-completion obstructions for the Krah object

Date: 2026-08-05T04:23:15+09:00
Agent: codex

## Status and conclusion

The deductions below are `proved/agent`.  Krah's noncompletable presilting
object does not presently give a Wakamatsu-tilting, Proj=Inj, maximal
self-orthogonal, or weak maximal self-orthogonal counterexample.  The failure
is structural rather than a missing calculation: the object has a nonzero
negative self-Hom, while a module in any transported heart has none.  Its
large silting completion is necessarily noncompact and retains the same
negative self-Hom.  Passing to an ordinary degree-zero endomorphism algebra
removes precisely this derived information and with it the phantom
obstruction.

This closes the direct Wakamatsu interpretation of the Krah--Kalck example.
It does not prove any of the named conjectures in general.

## 1. The relevant module conjectures

For an artin algebra `Lambda`, Enomoto uses the following notions:

```text
T Wakamatsu tilting:
  T is self-orthogonal and Lambda belongs to X_T;

T projectively Wakamatsu tilting:
  T is an Ext-progenerator of T^perp.
```

The exact definitions and their equivalence properties are in
arXiv:2301.13498v2, source lines 436--443 and 476--523.  WTC is stated at
source lines 935--939; the other named conjectures considered here occur at
source lines 993--1010:

```text
WTC:    Wakamatsu tilting + finite projective dimension => tilting;
PIC:    Wakamatsu tilting => |T|=|Lambda|;
MSOC:   Wakamatsu tilting => maximal self-orthogonal;
wMSOC:  projectively Wakamatsu tilting => maximal self-orthogonal.
```

The exact-category version of PIC asks for equality between the number of
indecomposable summands of an Ext-progenerator and an Ext-injective
cogenerator in an extension-closed, summand-closed subcategory of a module
category; see lines 1021--1031.  WTC also has the exact-category
Gorenstein-symmetry formulation at lines 935--959.

## 2. Negative self-Hom prevents every stalk-module realization

Let `P` be Krah's 13-summand presilting object.  With

```text
F=-19H+6 sum_(i=1)^10 E_i,
```

the intersection calculation gives `F^2=1`, `F.K_X=-3`, and hence
`chi(O(F))=3`.  Since `H` is nef and `H.F=-19`, one has
`H^0(O(F))=0`, so `H^2(O(F))` is nonzero.  The summands `O` and
`O(F)[4]` therefore give

```text
Hom(P,P[-2]) contains Hom(O,O(F)[2])=H^2(O(F)) != 0.     (1)
```

If an object belongs to the heart of a t-structure, all of its negative
self-Homs vanish.  In particular every stalk module has this property, and a
triangle equivalence preserves it.  Equation (1) therefore proves that `P`
cannot be transported to a self-orthogonal module--or even to any module in a
transported heart.  This is the missing distinction between Krah's
presilting Rank-Question example and the module conjectures above.

The same applies to every object `P direct-sum V`: it contains (1) as a
direct summand of its self-Hom.  Adding a complement cannot repair the
failure.

## 3. Fishing supplies only a noncompact large completion

Angeleri Huegel--Pauksztello--Vitoria prove that a classic presilting object
over a coherent ring admits a large complement in the unbounded derived
category, with the complement lying in bounded complexes of possibly
infinitely generated projectives; see *Fishing for complements*,
arXiv:2402.13356v2, source lines 639--721.  Applied to `P`, this produces

```text
L=P direct-sum V
```

which is large silting.  It cannot be compact: by the compact/large
comparison at source lines 551--553, a compact `L` would be a classic silting
object and `V` would be the forbidden classic complement of `P`.

Thus this theorem does not turn Krah's example into a finite-dimensional
module-theoretic counterexample.  The object `L` is noncompact, still has the
negative self-Hom (1), and its endomorphism ring need not be an artin algebra.
A coproduct-preserving derived equivalence also preserves compact objects, so
`L` cannot become a finite-projective-dimension finitely generated module,
as WTC would require.

The co-t-structure does not supply a substitute module category.  Its
coheart is additive and is rarely abelian (source lines 367--374).  The
identification of the associated bounded heart with
`mod End(M)` used in the compact theory assumes a **classic compact** silting
object (source lines 997--1008), precisely the hypothesis missing for `L`.

## 4. Taking degree-zero endomorphisms discards the obstruction

Put

```text
B=RHom(P,P).
```

Presilting says `H^n(B)=0` for `n>0`, whereas (1) gives
`H^(-2)(B)!=0`.  Hence `B` is a genuinely nonpositive dg algebra, not the
ordinary algebra

```text
Gamma=H^0(B)=End(P).
```

The ordinary algebra `Gamma` is directed: the exceptional ordering makes its
diagonal blocks copies of the field and permits morphisms in only one
direction.  It therefore has finite global dimension and 13 simple modules.
The regular module over `Gamma` has the expected 13 summands and satisfies the
named module conjectures; it remembers no phantom complement obstruction.
Replacing `B` by `H^0(B)` is consequently not a realization theorem--it
throws away the negative class (1), which is exactly what prevents `P` from
being a stalk module.

This also closes wMSOC over this particular ordinary target.  Since `Gamma`
has finite global dimension, every finitely generated `Gamma`-module has
finite projective dimension.  Enomoto's Proposition at source lines 517--523
then says that every projectively Wakamatsu tilting module is tilting, hence
maximal self-orthogonal by the usual Bongartz-completion argument.  A failure
of noncompletability in `per(B)` cannot survive passage to `mod Gamma`.

PIC and MSOC require additional data which the phantom does not provide:
respectively a Wakamatsu module with the wrong summand count, or a Wakamatsu
module admitting a genuinely new self-orthogonal summand.  The equality
`|P|=13` supplies neither.  Likewise, the exact-category PIC formulation
would require a new finite extension-closed subcategory of a module category
with both an Ext-progenerator and an Ext-injective cogenerator.  A silting
coheart alone is only additive and does not meet those hypotheses.

## Canonical implications

- Do not infer a Wakamatsu counterexample from a noncompletable presilting
  object; first require vanishing of negative as well as positive self-Homs.
- The large-complement theorem changes compactness and does not produce a
  finitely generated finite-projective-dimension module.
- Any renewed Wakamatsu/PIC/MSOC route must construct an actual finite module
  category or extension-closed exact subcategory retaining phantom data; the
  ordinary algebra `H^0 RHom(P,P)` does not retain it.
