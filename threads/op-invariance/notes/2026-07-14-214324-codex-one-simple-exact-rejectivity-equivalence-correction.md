Date: 2026-07-14T21:43:24+09:00
Agent: codex
Type: correction
Strand: marked-ideal-factors
Campaign: one-simple-factor-separation
Related strands: cotilting-factors, factor-tau-ladders

# One-simple exact closure and intrinsic rejectivity coincide

## Verdict

The one-simple campaign began with the predicted chains

```text
Qamb => Dfl => RR,
Samb => Infl => LR.
```

The second arrows are actually equivalences.  For the canonical exact
structure on

```text
E = (mod A)/[add S]
```

with `S` simple and `A` representation-finite,

```text
Dfl = RR,                 Infl = LR.                            (0.1)
```

Thus the corrected one-simple picture is

```text
Qamb => Dfl = RR,
Samb => Infl = LR.                                             (0.2)
```

Only the ambient-versus-relative gap can survive.  There is no separate
relative-exact-closure-versus-intrinsic-rejectivity gap in this setting.

## 1. Exact-categorical lemma

Let `E` be an exact category and `D` a full additive subcategory closed under
isomorphisms.

### 1.1 Right rejective implies deflation-closed

Assume `D` is right rejective.  For an object `X`, write

```text
epsilon_X : R(X) -> X
```

for its monic right `D`-approximation, where `R(X)` belongs to `D`.  Suppose

```text
d : D_0 ->> X
```

is a deflation with `D_0` in `D`.  The approximation property gives

```text
d = epsilon_X h
```

for some `h:D_0 -> R(X)`.  Since `epsilon_X` is monic, it admits the zero
kernel.  The dual of Quillen's obscure axiom says that if a morphism `g`
admits a kernel and `g f` is a deflation, then `g` is a deflation.  Hence
`epsilon_X` is a deflation.  A monic deflation is an isomorphism, so `X` is
isomorphic to `R(X)` and belongs to `D`.  Therefore `D` is
deflation-closed.

The obscure axiom and its dual are valid in every exact category; a local
source is T. Buehler, *Exact Categories*, arXiv:0811.1480v2,
`references/items/arxiv/0811.1480v2/source/exact.tex` lines 957--1008.
Enomoto uses exactly this cancellation form in
`references/items/arxiv/1610.07589v3/source/1610.07589v3.tex` line 446.

This repairs the earlier faulty obstruction: although a categorical
mono-epi need not be invertible, the rejective counit here is not merely
epic.  The obscure axiom makes it an admissible epic, namely a deflation.

### 1.2 Deflation-closed implies right rejective under `0`-kernels

Assume now that `E` has `0`-kernels and that `D` is contravariantly finite.
Choose a right `D`-approximation

```text
f : D_X -> X.
```

By the definition of `0`-kernels, factor it as

```text
D_X ->> Y -> X,
```

where the first map is a deflation and the second is a categorical
monomorphism.  If `D` is deflation-closed, then `Y` belongs to `D`.  The
monomorphism `Y -> X` is still a right `D`-approximation because every map
from `D` that factors through `f` also factors through `Y -> X`.  Hence `D`
is right rejective.

Iyama's equivalence between monic right approximations and a right adjoint
with monic counit is at
`references/items/papers/iyama-rejective-subcategories/source/CHAIN.tex`
lines 519--525.  Enomoto's definition of `0`-kernels is at
`references/items/arxiv/1610.07589v3/source/1610.07589v3.tex` lines
979--998.

Combining 1.1 and 1.2 gives

```text
deflation-closed = right rejective                             (1.1)
```

for contravariantly finite subcategories of an exact category with
`0`-kernels.

### 1.3 Dual statement

Dually, left rejective always implies inflation-closed.  If `E` has
`0`-cokernels and `D` is covariantly finite, then an inflation-closed `D` is
left rejective: factor a left approximation as an epimorphism followed by an
inflation and retain the intermediate object by inflation closure.  Thus

```text
inflation-closed = left rejective                              (1.2)
```

under the dual hypotheses.

## 2. Application to a one-simple factor

Put `C=add S`.  Because `S` is simple, `C` is closed under both submodules
and quotient modules.  Enomoto's theorem, applied as written to the
submodule-closed side, gives the `C`-conflation exact structure on `E` and
`0`-kernels.  Its omitted dual, applied to the quotient-closed side, gives
`0`-cokernels.  These are not two competing exact structures: a
`C`-conflation is defined to be simultaneously `Hom(C,-)`-exact and
`Hom(-,C)`-exact, so ordinary duality merely interchanges its two defining
conditions.  The relevant source is
`references/items/arxiv/1610.07589v3/source/1610.07589v3.tex` lines
1142--1152, 1196--1269, and 1651--1697.

The factor has finitely many indecomposables because `A` is
representation-finite.  Consequently every full additive subcategory is
both contravariantly and covariantly finite.  Equations (1.1) and (1.2)
therefore prove (0.1).

## 3. The ambient arrows

Let `D` be a full additive subcategory of `E`, and let `B` be its full inverse
image in `mod A`, so `C subset B`.

If `B` is quotient-closed in `mod A`, it is right rejective there by Iyama's
module theorem.  Right rejectivity descends through an ideal quotient, so
`B/[C]=D` is right rejective in `E`.  By (0.1), `D` is deflation-closed.
The two literature inputs are

- `references/items/papers/iyama-rejective-subcategories/source/CHAIN.tex`
  lines 534--538 for quotient closure versus right rejectivity in a module
  category;
- the same source, lines 708--724, for descent through an ideal quotient.

This proves `Qamb => Dfl = RR`.  Duality proves
`Samb => Infl = LR`.

## 4. What remains of the separation problem

The old/new-wall dictionary now gives tests for only two distinct Q-side
families, not three:

```text
Qamb:
  every survivor of E/[D] is seen from the old wall pi(A);

Dfl = RR:
  every survivor of E/[D] is seen from the full projective wall
  pi(A, tau^-S).
```

Consequently the converse fails at `D` exactly when there is an outside
object `X` such that

```text
Hom_(E/[D])(pi A, X) = 0,
Hom_(E/[D])(pi(tau^-S), X) != 0.                               (4.1)
```

This is precisely a new-shell-only witness.  Dually, the only possible
S-side gap is an old-injective failure repaired by `pi(tau S)`.

Immediate sufficient criteria for the ambient converse are:

- if `tau^-S=0`, equivalently `S` is injective, then
  `Qamb = Dfl = RR` for every `D`;
- more generally, for a fixed `D=B/[add S]`, if `tau^-S` belongs to `B`,
  then the new projective shell vanishes in `E/[D]`, so
  `Dfl = RR` implies `Qamb`;
- dually, if `tau S=0` (`S` projective), or if `tau S` belongs to `B`, then
  `Infl = LR` implies `Samb`.

The exact general fixed-`D` converse criterion is the absence of (4.1),
which is marked-AR detectable.  A stronger useful sufficient condition is
that every surviving new-shell map in `E/[D]` be dominated by an old-wall
map: nonzero visibility from `pi(tau^-S)` must force nonzero visibility from
`pi A`.

## 5. Handedness for later general closed factors

For a general killed subcategory `R`, Enomoto's written
submodule-closed theorem supplies `0`-kernels, hence

```text
deflation-closed = right rejective
```

for functorially finite subcategories of that factor.  The quotient-closed
dual supplies `0`-cokernels, hence

```text
inflation-closed = left rejective.
```

One may assert both equalities for the same factor only when both handed
hypotheses hold (as they do for `add S` and, more generally, semisimple
packets), or when the missing higher-kernel property is proved separately.

## Proposed ledger changes

- Correct row 57 and O9: in every one-simple factor, replace
  `Dfl => RR` and `Infl => LR` by the equalities `Dfl=RR` and `Infl=LR`.
- Remove the proposed search for a rejectivity-versus-exact-closure
  counterexample from the one-simple subcampaign.  The only remaining
  converse searches are `Dfl=RR => Qamb` and `Infl=LR => Samb`.
- Record the general lemma: contravariantly finite deflation-closed
  subcategories in an exact category with `0`-kernels are exactly the right
  rejective subcategories; dually for `0`-cokernels.
- Preserve the handedness warning for a general closed killed subcategory.
