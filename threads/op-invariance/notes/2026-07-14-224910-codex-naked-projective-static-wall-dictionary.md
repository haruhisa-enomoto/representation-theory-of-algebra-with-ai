Date: 2026-07-14T22:49:10+09:00
Agent: codex
Type: proof
Strand: marked-ideal-factors
Campaign: naked-projective-envelope
Related strands: extriangulated-factors, factor-tau-ladders, exact-rejectivity

# Static old/extriangulated/intrinsic wall dictionary for a naked projective factor

## 0. Outcome

Let `A` be a representation-finite artin algebra, let `P` be an
indecomposable projective, and put

```text
E_P = (mod A, add P-conflations),
U_P = E_P/[add P].
```

Give `U_P` its canonical induced extriangulated structure.  For a full
additive subcategory `D` of `U_P`, let

```text
B = {X in mod A : pi X belongs to D} = add(P, lifts of D).
```

Define `Qamb,Samb,Dfl,Infl` by ambient quotient closure of `B`, ambient
submodule closure of `B`, extriangulated deflation closure of `D`, and
extriangulated inflation closure of `D`, respectively.

There are old and full extriangulated walls

```text
O+ = add pi A,                  E+ = Proj_E(U_P)=add pi(A,tau^-P),
O- = add pi DA,                E- = Inj_E(U_P) =add pi DA.
```

For a marked wall `W`, write `Vis_W(D)` for the condition that every
indecomposable `X` outside `D` receives a nonzero morphism from `W` in
`U_P/[D]`.  Write `CoVis_W(D)` for the dual condition, with a nonzero
morphism from `X` to `W`.  Then the complete static dictionary is

```text
Qamb(D)  iff Vis_O+(D),          Dfl(D) iff Vis_E+(D),
Samb(D)  iff CoVis_O-(D),        Infl(D) iff CoVis_E-(D).       (0.1)
```

Consequently

```text
Qamb subset Dfl,                 Samb = Infl.                  (0.2)
```

The plus inclusion is an equality for the whole family exactly when `P` is
injective.  If `P` is noninjective, its unique genuine shell

```text
Q = pi(tau^-P)
```

survives, and the coatom omitting `Q` is deflation-closed but not ambient
quotient-closed.  Thus, if `m=|ind U_P|`,

```text
[q^(m-1)](F_Dfl-F_Qamb) = 1  if P is noninjective, and 0 otherwise,
F_Infl = F_Samb.                                               (0.3)
```

The intrinsic tau-projective wall can be larger than `E+`, because killing
`P` can erase a whole AR middle.  Hence the literal unmarked intrinsic-root
test defines a third, generally weaker property.  It is neither the
extriangulated closure test nor the intrinsic rejectivity test.

## 1. Lifted visibility lemma for projective-injective ideal factors

The key point is a quotient lemma which avoids assuming that the induced
extriangulated category itself satisfies WIC.

> **Lemma.** Let `E` be a weakly idempotent-complete exact category with
> enough projectives and injectives, let `I` be an additive subcategory of
> projective-injective objects, and give `U=E/[I]` its induced
> extriangulated structure.  For an additive `D subset U`, let `B` be its
> inverse image in `E`.  Then
>
> ```text
> D is extriangulated-deflation-closed
> iff every outsider is visible from Proj_E(U) in U/[D].        (1.1)
>
> D is extriangulated-inflation-closed
> iff every outsider is covisible toward Inj_E(U) in U/[D].    (1.2)
> ```

The induced extension bifunctor is unchanged, so

```text
Proj_E(U)=add pi Proj(E),       Inj_E(U)=add pi Inj(E).
```

Suppose first that a deflation `D_0 -> X`, with `D_0 in D` and `X` outside
`D`, exists in `U`.  Every map from an extriangulated projective to `X`
lifts through this deflation.  Hence all such maps vanish in `U/[D]`, so
visibility fails.

Conversely suppose `X` is invisible.  Choose in `E` a deflation

```text
p: Q ->> X,       Q projective.
```

Its image factors through `D` in the quotient.  Thus there are `B_0 in B`
and maps `a:Q->B_0`, `f:B_0->X` for which `p-fa` factors through an object
`I_0 in I`.  After adjoining that factorization one obtains an actual
factorization in `E`

```text
p: Q -> B_0+I_0 --f'--> X.
```

Since `E` is weakly idempotent complete and the composite is a deflation,
Heller cancellation (the weakly split obscure axiom) makes `f'` a
deflation.  Its image in `U` is therefore an extriangulated deflation from
an object of `D` to the outsider `X`.  This proves (1.1); (1.2) is dual.

The exact cancellation input is Buehler, *Exact Categories*,
`references/items/arxiv/0811.1480v2/source/exact.tex` lines 2161--2176.
The projective-injective quotient construction and unchanged extension
bifunctor are Nakaoka--Palu Proposition 3.30,
`references/items/arxiv/1605.05607v3/source/arxiv-source.tex` lines
2419--2436.

This proof uses WIC upstairs in `E`, not in the generally nonexact quotient
`U`.  For a bare extriangulated category with enough projectives but no such
exact lift, the same converse requires WIC, or an equivalent recognition
theorem saying that a factor of a deflation is again a deflation.

## 2. Applying the lemma to `E_P`

Because `P` is ordinarily projective, an `add P`-conflation is precisely a
short exact sequence which is exact under `Hom(-,P)`.  Relative AR duality
gives

```text
Proj(E_P)=add(A,tau^-P),        Inj(E_P)=add(DA,P).
```

The underlying additive category is `mod A`, hence is idempotent complete,
and the relative exact structure has enough projectives and injectives.
After killing `P`, the lifted visibility lemma gives the second column of
(0.1).  The relative wall calculation is the general functorially-finite
argument recorded in Enomoto,
`references/items/arxiv/1610.07589v3/source/1610.07589v3.tex` lines
1258--1263; no submodule-closure hypothesis enters that calculation.

The ambient old-wall statements are direct module-generator identities.
For an outsider `X`,

```text
(U_P/[D])(pi A,pi X)
  = (mod A/[B])(A,X)
  = X/tr_B(X).                                                (2.1)
```

This is nonzero for every outsider exactly when no outsider is generated by
`B`, equivalently when `B` is quotient-closed under quotients of finite
direct sums.  Dually,

```text
(mod A/[B])(X,DA)=0
```

exactly when `X` embeds into a finite direct sum of objects of `B`.  One
direction extends maps along such an embedding using injectivity of `DA`.
For the other, take an embedding `X -> (DA)^n`; if every component factors
through `B`, their direct sum gives an embedding of `X` into an object of
`B`.  This proves the old-minus statement in (0.1).

Since `tau P=0` and `pi P=0`, one has `E-=O-`, proving `Samb=Infl` for every
indecomposable projective `P`.  Since `E+` is obtained from `O+` by adjoining
at most `pi(tau^-P)`, (0.2) follows.

## 3. Genuine shell and the canonical coatom

If `P` is injective, `tau^-P` is undefined and `E+=O+`; (0.1) gives
`Qamb=Dfl`.

Suppose `P` is noninjective and put `Q=tau^-P`.  Then `Q` is nonprojective,
is not isomorphic to `P`, and its image is a nonzero indecomposable not
isomorphic to any surviving old projective.  Thus `pi Q` is a genuine
one-vertex shell.  Let

```text
D_Q = add{pi X : X indecomposable and X is neither P nor Q}.
```

This coatom is deflation-closed.  Indeed, a deflation from an object of
`D_Q` to the extriangulated projective `pi Q` would split, making `pi Q` a
summand of the source, contrary to Krull--Schmidt.

Its ambient lift omits only `Q`.  The ordinary projective cover of the
nonprojective module `Q` has source in that lift and quotient `Q`; hence the
lift is not quotient-closed.  This proves strictness and the equality
criterion in (0.3).

More generally, a coatom of `U_P` is deflation-closed exactly when its
missing vertex is extriangulated-projective: the converse uses a deflation
from an extriangulated projective to any nonprojective missing vertex.
Ambient quotient-closed coatoms correspond exactly to missing surviving old
projectives.  Their difference is therefore the single genuine shell, which
proves the coefficient statement in (0.3).

## 4. The intrinsic cut wall and the three nested root tests

Write the old plus AR complex ending at `X` as

```text
tau X -> theta X -> X.
```

Iyama's ideal-factor theorem restricts the AR species to the surviving
vertices.  If `theta X` has a surviving summand and `tau X` survives, the
translation remains.  Otherwise the factor translation is zero.  Define

```text
Cut+(P) = {
  pi X : X is nonprojective,
         tau X survives,
         every indecomposable summand of theta X lies in add P
}.
```

Then

```text
P_tau(U_P) = P_E(U_P) disjoint-union Cut+(P).                  (4.1)
```

The `tau X=P` case is already the relative shell
`X=tau^-P`, so the survival condition makes the union disjoint.  Dually,

```text
I_tau(U_P) = I_E(U_P) disjoint-union Cut-(P),                  (4.2)
```

where `Cut-(P)` consists of survivors whose old minus middle is completely
killed while `tau^-X` survives.  Since `P` is projective, there is no
translation-created minus shell; `I_E(U_P)=add pi DA`.

The exact source is Iyama, *Tau-Categories II*, section 1.4(2)--(3),
`references/derived/text/iyama-tau-categories-ii.txt` lines 426--436.
Formulae (4.1)--(4.2) independently reprove the four-wall formula recorded
in `2026-07-14-224708-naked-projective-four-wall-and-root-rr-separation.md`.

Let `Root_tau+` and `Root_tau-` denote visibility from the intrinsic tau
walls.  The wall inclusions and (0.1) give

```text
Qamb subset Dfl subset Root_tau+,
Samb = Infl subset Root_tau-.                                 (4.3)
```

The last inclusions can be strict.  In hereditary `A2`, kill the nonsimple
projective-injective middle `P` of

```text
0 -> S -> P -> T -> 0.
```

The quotient extriangle is `S->0->T`, the extriangulated walls are
`P_E={S}` and `I_E={T}`, while both intrinsic tau walls are `{S,T}` because
the killed middle creates the cuts `T` and `S`.  Hence

```text
Qamb=Dfl={{T},{S,T}},        Samb=Infl={{S},{S,T}},
Root_tau+=Root_tau-=RR=LR=all four additive subcategories.    (4.4)
```

The certificate and verifier are
`data/op-invariance/naked_projective_tau_wall_probe.json` and
`experiments/op-invariance/naked_projective_tau_wall_probe.py`.

The equality with `RR/LR` in (4.4) is special.  Intrinsic root visibility is
only the weak-generator property for `U_P/[D]`; intrinsic right rejectivity
is Iyama's projective-dimension/essential-ladder property.  The inward-`A3`
example in the cited four-wall note has `P_E=P_tau` but

```text
Root_tau+ proper-subset RR.
```

Thus cut-projectives are one source of over-acceptance relative to
extriangulated closure, but removing the cut discrepancy still does not turn
the positive root recurrence into the rejectivity recurrence.

## 5. What is and is not combinatorial

The four Hom-nonvanishing conditions in (0.1) are categorical statements.
For a finite artinian tau-category, Iyama's Radical Layers Theorem converts
them into the positive-part ladder recurrence on the marked AR species of
the successive factor.  Therefore the static families are AR-combinatorial
once the following wall colors are retained:

```text
old ambient wall O,
canonical extriangulated wall E,
additional intrinsic cut wall Cut.
```

An unmarked AR quiver supplies only the intrinsic tau wall and cannot recover
the old or extriangulated colors.  Over an algebraically closed field the
division-ring labels simplify, but arrow multiplicities and the hypotheses
of the radical-layer/reconstruction theorem remain part of the statement.

There are two distinct places where extra hypotheses enter:

1. the generic implication from projective visibility to deflation closure
   in an arbitrary extriangulated category needs WIC or deflation
   recognition; for `U_P` it is proved by lifting to the WIC exact category
   `E_P`;
2. replacing Hom nonvanishing by a calculation from the AR quiver uses the
   finite artinian tau-category Radical Layers Theorem (and valued/species
   data outside the split algebraically closed case).

No WIC hypothesis on `U_P` and no equality between extriangulated and
intrinsic tau projectives is being assumed.

## Status

- The projective-injective ideal-factor construction, unchanged extension
  bifunctor, relative walls, Heller cancellation, and factor-tau restriction
  are source-checked literature inputs.
- The lifted visibility lemma, dictionary (0.1)--(0.3), and shell/coatom
  assembly are `proved/agent`.
- The cut-wall formula is independently reproved here from Iyama's exact
  factor rule.
- The hereditary `A2` and inward-`A3` separations are certified in
  `2026-07-14-224708-naked-projective-four-wall-and-root-rr-separation.md`
  and its paired artifacts.

## Proposed ledger changes

- Add the lifted projective/injective visibility lemma for canonical
  projective-injective ideal factors; note explicitly that WIC is needed
  upstairs, not assumed in the quotient.
- Record the exact naked-projective static dictionary
  `Qamb subset Dfl`, with equality iff `P` is injective, and
  `Samb=Infl` for every projective `P`.
- Record the unique plus-shell coatom and top correction coefficient.
- Replace any single ``full AR wall'' language by the three nested marked
  walls `old subset extriangulated subset intrinsic tau`, with the final
  difference equal to the killed-middle cut set.
