Date: 2026-07-14T22:34:34+09:00
Agent: codex
Type: synthesis
Strand: marked-ideal-factors
Campaign: naked-projective-envelope
Related strands: exact-rejectivity, extriangulated-factors, factor-tau-ladders

# Arbitrary projective ideal factors are canonically extriangulated; exactness is the simple case

## Result

Let `E` be an exact category and `C` a full additive subcategory, closed under
isomorphisms.  Give `E` the `C`-conflation exact structure: the conflations are
the old conflations which stay exact under both `Hom(C,-)` and `Hom(-,C)`.
Then:

1. this is an exact structure `E_C`;
2. every object of `C` is projective-injective in `E_C`;
3. the ideal factor `E_C/[C]` therefore has a canonical induced
   extriangulated structure;
4. its extension bifunctor is literally

   ```text
   Ebar(pi Z,pi X) = Ext^1_(E_C)(Z,X),
   ```

   and a realization is obtained by projecting a `C`-conflation.

No submodule/quotient closure and no functorial-finiteness hypothesis is
needed for this construction.  Thus the candidate weak envelope in the naked
projective mandate exists in substantially greater generality than required.

Now let `A` be an artin algebra and `P` an indecomposable projective module.
Put

```text
E_P = (mod A, add P-conflations),
U_P = E_P/[add P].
```

The induced structure on `U_P` is exact if and only if `P` is simple.  Here
"exact" always means that the induced extriangles are the conflations; the
underlying additive category of course always admits its split exact
structure.

The relative and quotient walls are

```text
Proj(E_P) = add(A, tau^- P),       Inj(E_P) = add(DA, P),
Proj(U_P) = add pi(A, tau^- P),    Inj(U_P) = add pi(DA).
```

Thus an arbitrary projective deletion has one canonical new projective shell
`pi(tau^- P)` and no new injective shell: `tau P=0`, while the extra relative
injective `P` itself is killed.

## Primary-source audit

### The relative exact structure

Enomoto, *Classifying exact categories via Wakamatsu tilting*, Appendix B,
defines `(C,-)`, `(-,C)`, and `C`-conflations and proves that each class gives
an exact structure for every exact category and additive `C`:

```text
references/items/arxiv/1610.07589v3/source/1610.07589v3.tex
lines 1645--1663 and 1664--1697.
```

The definitions immediately make `C` projective and injective for the
intersection structure: surjectivity of the two Hom maps is exactly the
lifting condition on the two sides.

### The canonical extriangulated quotient

Nakaoka--Palu, *Mutation via Hovey twin cotorsion pairs and model structures
in extriangulated categories*, Proposition 3.30, proves that if
`I` is any full additive subcategory of projective-injective objects in an
extriangulated category, then the ideal quotient by `I` inherits an
extriangulated structure.  Their construction explicitly keeps the extension
groups and projects the realizing sequences:

```text
references/items/arxiv/1605.05607v3/source/arxiv-source.tex
lines 2419--2436 (statement and construction).
```

There is no approximation or closure hypothesis.  Applying this with
`I=C` in `E_C` proves the general construction above.  This quotient need not
be triangulated: only the selected subcategory `C` is killed, and `E_C` need
not be Frobenius.

Nakaoka--Palu Proposition 3.24 characterizes projectives by vanishing of the
extension bifunctor:

```text
references/items/arxiv/1605.05607v3/source/arxiv-source.tex
lines 2179--2191.
```

Since the quotient extension bifunctor is unchanged, an object `pi X` is
projective (respectively injective) in the quotient exactly when `X` is
projective (respectively injective) in the relative exact category.  In
particular, the ideal factor creates no additional projectives or injectives.

### Exactness criterion

Demonet--Iyama, *Lifting preprojective algebras to orders and categorifying
partial flag varieties*, Theorem 3.6, gives the exact necessary-and-sufficient
criterion.  For an exact category and a killed subcategory Ext-orthogonal on
both sides, the projected conflations form an exact structure precisely when
every projected inflation is a categorical monomorphism and every projected
deflation is a categorical epimorphism:

```text
references/items/arxiv/1503.02362/source/order8a.tex
lines 789--803 (hypotheses and theorem), 805--833 (proof).
```

In the current application Ext-orthogonality holds because `add P` is
projective-injective in `E_P`.  Enomoto records the same criterion in Appendix
B, including preservation of enough projectives:

```text
references/items/arxiv/1610.07589v3/source/1610.07589v3.tex
lines 1699--1710.
```

It also agrees with Nakaoka--Palu Corollary 3.18: an extriangulated category
whose inflations are monic and deflations epic is exact:

```text
references/items/arxiv/1605.05607v3/source/arxiv-source.tex
lines 1964--1969.
```

Enomoto's module-category theorem supplies important sufficient conditions:
submodule-closed `C`, or dually quotient-closed `C`, makes this induced
structure exact.  The statement and dual pointer are at

```text
references/items/arxiv/1610.07589v3/source/1610.07589v3.tex
lines 1142--1153; the quotient exactness proof starts at lines 1196--1205.
```

## Wall calculation for arbitrary projective `P`

Because `P` is ordinarily projective, the `(add P,-)` condition is automatic
on every short exact sequence.  Hence the `add P`-conflations are exactly the
`(-,add P)`-exact short exact sequences.  Auslander--Reiten duality identifies
this with the relative structure detected on the other side by `tau^- P`.
Consequently the relative projectives are `add(A,tau^- P)`.  The relative
injectives are `add(DA,P)`: ordinary injectives remain injective and the
definition makes `P` injective; combining an ordinary injective envelope with
a left `add P`-approximation gives enough such injectives, and splitting that
conflation gives the converse.

The general formula and the AR exactness identity are stated in Enomoto at

```text
references/items/arxiv/1610.07589v3/source/1610.07589v3.tex
lines 1258--1263,
```

where the surrounding theorem assumes submodule closure.  The two ingredients
used in these lines do not use that closure: `add P` is functorially finite,
and the AR exactness identity applies to every short exact sequence.  The
preceding approximation/splitting argument therefore proves the displayed
walls for arbitrary `P`, not just for a closed `add P`.

Projecting these walls and using the unchanged extension bifunctor gives the
walls of `U_P`.  Since `tau P=0` and `pi P=0`, the injective formula reduces to
`add pi(DA)`.

## Proof that the induced quotient is exact exactly when `P` is simple

### Simple `P`

If `P` is simple, `add P` is closed under both submodules and quotients and is
functorially finite.  Enomoto's theorem (or its dual) therefore makes the
projected `add P`-conflations an exact structure on `U_P`.

### Nonsimple `P`

Suppose `P` is not simple.  Choose a nonzero proper submodule `L` of `P`.
There is a finite left `add P`-approximation

```text
a0: L -> P^m.
```

Indeed, choose finitely many generators of `Hom_A(L,P)` over `End_A(P)`.
Adjoin the inclusion `L -> P` as one further component.  This gives a monic
left approximation

```text
a: L -> P^(m+1).
```

Let `C=coker(a)`.  The short exact sequence

```text
0 -> L --a--> P^(m+1) -> C -> 0
```

is an `add P`-conflation.  The `Hom(P,-)` condition follows from ordinary
projectivity of `P`, and the `Hom(-,P)` condition is precisely the left
approximation property of `a`.

After quotienting, this produces an extriangle whose inflation is

```text
pi L -> 0.
```

But `pi L` is nonzero.  If it were zero, `id_L` would factor through an object
of `add P`; hence `L` would be a direct summand of a finite sum of copies of
`P`, so `L` would belong to `add P`.  This is impossible because `P` is
indecomposable and `0 < length(L) < length(P)`.

Therefore `pi L -> 0` is not a categorical monomorphism.  The
Demonet--Iyama/Nakaoka--Palu criterion shows that the induced extriangulated
structure is not exact.  This is a universal failure certificate, not merely
an `A2` or `A3` example.

## Consequences for the active program

1. The naked one-point factor does have a canonical weak-exact structure.
   The missing ingredient in the current ledger is extriangulated, not an
   absence of structure.
2. The closed-factor exact theory is exactly the simple-projective part of
   the one-point projective campaign.  Every nonsimple indecomposable
   projective gives a canonical but genuinely nonexact factor.
3. The canonical full projective wall for the next AR-combinatorial test is
   `pi(A,tau^-P)`, while `pi A` remains the separately marked ambient old
   wall.  The inward-`A3` obstruction should now be interpreted inside this
   extriangulated factor with the old wall retained.
4. Intrinsic deflation closure in this factor must mean closure under
   extriangulated deflations.  These maps are not categorical epimorphisms in
   general; the displayed nonsimple certificate proves the dual mono/epi
   pathology already at one conflation.

## Proposed ledger changes

- Correct the naked-factor boundary and opportunity O9: every
  `(mod A,add P-conflations)/[add P]` is canonically extriangulated by
  Nakaoka--Palu Proposition 3.30 (`proved/literature`).
- Record the unchanged extension bifunctor and the walls
  `Proj=add pi(A,tau^-P)`, `Inj=add pi(DA)` (`proved/agent`, with the cited
  relative-homological ingredients).
- Record that the induced quotient structure is exact if and only if the
  indecomposable projective `P` is simple (`proved/agent`); use the monic left
  approximation above as the universal nonsimple failure certificate.
- Replace construction of a weak envelope by the remaining live problem:
  determine what the AR full-wall test detects for extriangulated deflations,
  compare it with intrinsic rejectivity, and transport the marked old wall
  through iteration.
