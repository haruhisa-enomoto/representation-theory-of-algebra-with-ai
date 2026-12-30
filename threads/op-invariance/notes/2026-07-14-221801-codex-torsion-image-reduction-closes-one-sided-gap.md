Date: 2026-07-14T22:18:01+09:00
Agent: codex
Type: proof
Strand: marked-ideal-factors
Campaign: one-sided-factor-gap
Related strands: cotilting-factors, factor-tau-ladders, exact-rejectivity

# Torsion image reduction closes the one-sided exact/rejective gap

## 0. Outcome

There is no `Dfl/RR` separation in the one-sided closed-factor class from the
subcampaign mandate.  The missing `0`-kernel factorization is replaced by a
different mechanism: reduce a nonmonic minimal approximation by the image of
a morphism in a torsion-class realization.

More precisely, let `A` be representation-finite and let `R` be a
quotient-closed additive subcategory of `mod A`.  Give

```text
E_R=(mod A)/[R]
```

its canonical `R`-conflation exact structure.  Then, for every full additive
subcategory `D` of `E_R`,

```text
D is deflation-closed  iff  D is right rejective.            (0.1)
```

The dual statement holds for a submodule-closed killed `R`:

```text
D is inflation-closed  iff  D is left rejective.             (0.2)
```

In fact the result is stronger.  In the representation-finite setting,
either one of the two one-sided closure hypotheses on `R` gives both
equalities

```text
Dfl=RR,                 Infl=LR.                              (0.3)
```

The previously known `0`-kernel or `0`-cokernel argument gives one equality;
the torsion or torsionfree realization gives the other.

## 1. Torsion image-reduction lemma

Let `T` be a full extension-closed and quotient-closed subcategory of
`mod Gamma`, equipped with the inherited exact structure.  Let `D` be a
contravariantly finite full additive subcategory of `T`.

Then

```text
D is deflation-closed in T  iff  D is right rejective in T.   (1.1)
```

The implication from right rejective to deflation-closed holds in every
exact category by the obscure-axiom argument already recorded in
`2026-07-14-214324-codex-one-simple-exact-rejectivity-equivalence-correction.md`.
It remains to prove the converse.

Fix `X` in `T` and choose a right minimal right `D`-approximation

```text
f:D_0 -> X.
```

Suppose that `f` is not a categorical monomorphism in `T`.  There are an
object `Z` of `T` and a nonzero morphism

```text
g:Z -> D_0,                 with f g=0.
```

Take its ordinary module image `K=im g`.  Since `T` is quotient-closed,
both

```text
K,              D_1=D_0/K
```

belong to `T`: the first is a quotient of `Z`, and the second is a quotient
of `D_0`.  Consequently the ordinary short exact sequence

```text
0 -> K -> D_0 --q-> D_1 -> 0
```

is a conflation in the inherited exact structure.  Deflation closure and
`D_0 in D` imply `D_1 in D`.

Because `K` is contained in the kernel of `f`, write `f=hq`.  Since `D_1`
belongs to `D` and `f` is a right `D`-approximation, write `h=fs` for some
`s:D_1->D_0`.  Hence

```text
f=f s q.
```

Right minimality makes the endomorphism `sq` of `D_0` invertible.  But then

```text
(sq)^(-1)s : D_1 -> D_0
```

is a left inverse of `q`.  Thus the module epimorphism `q` is also split
monic, forcing `K=0`, contrary to `g` being nonzero.  Therefore every
minimal right approximation is monic.  Iyama's approximation criterion then
makes `D` right rejective.  This proves (1.1).

Notice what happened: an arbitrary nonadmissible epimorphism was never
declared a deflation.  Nonmonicity itself supplied a nonzero image `K` whose
quotient closure made both ends of the reduction sequence lie in `T`; that
particular quotient map was therefore admissible.

## 2. Dual torsionfree lemma

Let `F` be a full extension-closed and submodule-closed subcategory of a
module category, with its inherited exact structure.  If `D` is covariantly
finite, then

```text
D is inflation-closed in F  iff  D is left rejective in F.    (2.1)
```

For the nontrivial implication, take a left minimal left approximation
`f:X->D_0`.  If it is not epic, choose a nonzero `g:D_0->Z` with `gf=0`.
Put `K=ker g`.  Both `K` and `D_0/K=im g` lie in `F`, since they are
submodules of `D_0` and `Z`, respectively.  Thus `K->D_0` is an inflation.
Inflation closure gives `K in D`.  Factoring `f` through `K` and then using
the left approximation property produces

```text
f=i s f,
```

where `i:K->D_0`.  Left minimality makes `is` invertible, forcing `i` to be
split epic and hence an isomorphism, contrary to `g` being nonzero.  So the
left approximation is epic.  The reverse implication is the dual obscure-
axiom argument.

## 3. Application to one-sided ideal factors

Assume first that `R` is quotient-closed.  Since `A` is representation-
finite, `R` is functorially finite and the projective/injective walls of the
factor are of finite type.  The dual of Enomoto's factor theorem realizes
`E_R`, by an exact equivalence, as a torsion class in a module category.
Transporting (1.1) through this exact equivalence gives

```text
Dfl=RR.
```

The same dual factor theorem gives `0`-cokernels, so the existing
factorization argument gives

```text
Infl=LR.
```

Now assume instead that `R` is submodule-closed.  Enomoto's theorem as
written realizes `E_R` exactly as a `1`-cotilting torsionfree class, so (2.1)
gives `Infl=LR`.  Its `0`-kernels give `Dfl=RR`.  This proves (0.3).

The realization step can also be seen without relying on the phrase
"dual result."  Apply the written theorem to `D R` in `mod A^op`.  It gives
`E_R^op` as a torsionfree class.  Taking ordinary module duals turns the
opposite of that torsionfree class into an extension- and quotient-closed
torsion class, with the inherited exact structure.

The weakest natural hypothesis used on the new side is therefore not
`0`-kernels: it is an exact fully faithful realization whose image is closed
under quotient objects in an abelian length category.  The dual statement
uses a subobject-closed realization.

## 4. Small control and the apparent pathology

The hereditary `A_2` sequence

```text
0 -> S -> P -> T -> 0
```

shows why an immediate counterexample guess fails.  The torsion class
`add(P,T)` omits the kernel `S`, so the module epimorphism `P->T` is not an
admissible deflation in its inherited exact structure.  Nevertheless, it is
a categorical monomorphism inside `add(P,T)`: no object of the torsion class
maps nontrivially into the missing simple kernel.  It is the monic right
`add P`-approximation of `T`.  Thus `add P` is both deflation-closed and
right rejective, exactly as the lemma predicts.

In a larger example, if a nonadmissible quotient map did fail monicity, its
witness would have a nonzero image `K` inside the kernel.  Quotient closure
would make `K` an object of the torsion class, and the proof in Section 1
would turn that witness into an admissible domain reduction.  Minimality
rules it out.  Hence there is no additional marked-AR obstruction to store.

## 5. Marked-AR consequence

For a quotient-closed killed `R`, the right-side combinatorial test does not
split into two families despite the absence of `0`-kernels:

```text
full-projective-wall visibility
  = relative deflation closure
  = intrinsic right rejectivity.                             (5.1)
```

The same untruncated essential-ladder criterion and the full-wall visibility
criterion therefore accept the same subsets on these realizable factors.
The equality is not a formal equality for arbitrary exact categories; the
torsion-class image-reduction lemma is the extra realizability input.  A
split exact structure on an arbitrary additive category remains an immediate
source of abstract `Dfl` without `RR` and is outside this realization class.

## 6. Source audit and status

- Enomoto, *Classifying exact categories via Wakamatsu tilting*, Theorem 5.1,
  gives the exact torsionfree realization and finite-type hypothesis at
  `references/items/arxiv/1610.07589v3/source/1610.07589v3.tex` lines
  1142--1152; line 1152 explicitly states the omitted quotient-closed dual.
  The Morita realization step is at lines 1260--1269, and the relative
  exact structures are at lines 1651--1710.
- Iyama's equivalence between monic right approximations and right adjoints
  with monic counit is at
  `references/items/arxiv/math-0311281v1/source/CHAIN.tex` lines 519--525.
- The universal `RR=>Dfl` obscure-axiom input was already source-checked
  against Buehler, arXiv:0811.1480v2, lines 957--1008 of the local TeX.

No explicit statement of the torsion image-reduction lemma (1.1) was found
in the focused local source search.  The realization inputs are
`proved/literature`; (1.1), (2.1), and their assembly into (0.3) are
`proved/agent`.

## Proposed ledger changes

- Close the one-sided gap subcampaign positively: for a representation-
  finite quotient-closed killed `R`, `Dfl=RR` even without `0`-kernels; dually
  for submodule-closed `R`, `Infl=LR` even without `0`-cokernels.
- Strengthen the handedness row: either one-sided closed-factor hypothesis
  gives both `Dfl=RR` and `Infl=LR`, using one higher-kernel factorization and
  one torsion/torsionfree image-reduction argument.
- Record the general torsion and torsionfree lemmas (1.1)--(2.1), with
  contravariant/covariant finiteness respectively.
- Replace the proposed marked obstruction search by (5.1): on this realizable
  class the full-wall and essential-ladder tests accept the same subsets, so
  there is no extra one-sided gap state.
