Date: 2026-07-14T22:58:49+09:00
Agent: codex
Type: synthesis
Strand: marked-ideal-factors
Campaign: arbitrary-packet-extriangulated-envelope
Related strands: factor-tau-ladders, exact-rejectivity, shell-interaction, op-induction

# Canonical extriangulated packet factors: saturated static dictionary and the next boundary

## 0. Checkpoint

The marked ideal-factor program now has a canonical envelope and a complete
static old/full-wall dictionary for every finite killed packet, without any
closure assumption on that packet.

Let `R` be a finite summand-closed additive subcategory of `mod A`.  Put

```text
E_R = (mod A, R-conflations),
U_R = E_R/[R].
```

Here an `R`-conflation is a short exact sequence exact under both Hom
directions against `R`.  Enomoto's relative construction makes `E_R` exact
and makes `R` projective-injective.  Nakaoka--Palu's quotient construction
therefore makes `U_R` canonically extriangulated.  This requires no
submodule closure, quotient closure, semisimplicity, or projective hypothesis
on `R`.

For a further additive `D subset U_R`, let `B` be its inverse image in
`mod A`.  The four static properties are detected by four marked walls:

```text
ambient quotient closure of B
  iff visibility from the old wall pi A;

extriangulated deflation closure of D
  iff visibility from the full E-projective wall pi(A,tau^-R);

ambient submodule closure of B
  iff covisibility toward the old wall pi DA;

extriangulated inflation closure of D
  iff covisibility toward the full E-injective wall pi(DA,tau R).
```

The Hom nonvanishing in these statements is computable from the marked AR
species by the Radical Layers Theorem in the finite artinian tau setting.
Thus the static extriangulated dictionary is genuinely AR-combinatorial once
the correct wall colors are supplied.

## 1. Relative walls and the lifted visibility theorem

For arbitrary finite `R`, relative AR duality gives

```text
Proj(E_R)=add(A,R,tau^-R),
Inj(E_R)=add(DA,R,tau R).
```

Since the quotient extension bifunctor is unchanged, the walls in `U_R` are

```text
P_E(U_R)=add pi(A,tau^-R),
I_E(U_R)=add pi(DA,tau R).
```

The general visibility bridge is also now proved.  In an extriangulated
category with enough projectives and the deflation half of Condition WIC, a
retract-closed subcategory is deflation-closed if and only if the surviving
extriangulated projectives weakly detect every object of its additive factor.
The proof factors one projective deflation through the subcategory and uses
WIC cancellation.  The dual statement uses injectives and inflations.

For `U_R`, no WIC assumption on the quotient is needed: lift the factorization
to the weakly idempotent-complete exact category `E_R`, adjoin the correction
through `R`, and apply Heller cancellation upstairs.  This proves the full
wall equivalences used above even when `U_R` is genuinely nonexact.

## 2. Universal shell separation

Define the genuine shells

```text
Pnew(R) = {pi(tau^-X): X in ind R is noninjective and tau^-X not in R},
Inew(R) = {pi(tau X):  X in ind R is nonprojective and tau X not in R}.
```

Surviving indecomposables remain indecomposable and distinct in the ideal
quotient: maps through `R` form a proper ideal in each surviving local
endomorphism ring.  Hence the wall decompositions are genuine disjoint
decompositions into the old walls and these shells.

Consequently, as whole families,

```text
Qamb subset Dfl,       with equality iff Pnew(R) is empty,
Samb subset Infl,      with equality iff Inew(R) is empty.
```

If `m=|ind U_R|>=1`, the coatom coefficients are exactly

```text
[q^(m-1)](F_Dfl-F_Qamb) = |Pnew(R)|,
[q^(m-1)](F_Infl-F_Samb) = |Inew(R)|.
```

When `m=0`, the four polynomials are all `1`; no `q^(-1)` coefficient is
asserted.

Put

```text
s = |ind R|,
p = number of killed indecomposable projectives,
i = number of killed indecomposable injectives,
e = number of internal tau pairs in R.
```

The partial-permutation count gives, now with an extriangulated
interpretation for every packet,

```text
|Pnew(R)| = s-i-e,
|Inew(R)| = s-p-e,
|Pnew(R)|-|Inew(R)| = p-i.
```

Both full extriangulated walls have size

```text
number of simples + s-p-i-e.
```

Thus the earlier closed-factor shell/charge theorem was not intrinsically an
exact-factor phenomenon: its static old/full-wall part persists throughout
the canonical extriangulated envelope.  Closedness is needed later, when one
wants to identify extriangulated closure with additive rejectivity.

## 3. Arbitrary projective deletion is completely classified at one step

For an indecomposable projective `P`, write `U_P` for the canonical factor.
Then

```text
P_E(U_P)=add pi(A,tau^-P),
I_E(U_P)=add pi DA.
```

The canonical extriangulated structure is exact if and only if `P` is
simple.  If `P` is nonsimple, choose a simple submodule `L subset P` and a
monic left `add P`-approximation `L -> P^r`.  Its relative conflation projects
to

```text
pi L -> 0 -> pi N
```

with both ends nonzero.  The first map is not monic and the second is not
epic, so the induced structure is nonexact.

The absolute one-simple witness is `k[x]/(x^2)`, whose quotient has the
extriangle `S->0->S`.  Hereditary `A2` is only the minimal hereditary witness
and the smallest displayed witness with distinct plus and minus cuts.  This
corrects the earlier overstatement that `A2` was globally minimal.

The projective specialization of the static dictionary is

```text
Qamb subset Dfl,       equality iff P is injective,
Samb = Infl            for every projective P.
```

If `P` is noninjective, `pi(tau^-P)` is the unique genuine plus shell.  Its
complementary coatom is deflation-closed but has a non-quotient-closed lift,
and the top plus correction is one.

## 4. The intrinsic tau wall is a fourth boundary, not the E-wall

For the plus AR complex

```text
tau X -> theta X -> X,
```

define `Cut+(R)` by the survivors `pi X` for which `tau X` survives but every
summand of `theta X` is killed.  Iyama's factor rule replaces such a complex
by `0->0->pi X`.  Hence

```text
P_tau(U_R) = P_E(U_R) disjoint-union Cut+(R),
```

and dually for tau-injectives.  Therefore the projective-side walls are

```text
old ambient wall subset E-projective wall subset intrinsic tau wall.
```

Visibility from the last wall is the intrinsic rooted-factor or weak-generator
property.  It is not automatically extriangulated closure and is not the
essential-ladder definition of additive right rejectivity.

Two independent small examples certify both separations.

1. In hereditary `A2`, kill the nonsimple projective-injective middle of
   `0->S->P->T->0`.  The quotient extriangle is `S->0->T`.  The E-plus wall is
   `{S}`, while the intrinsic tau-plus wall is `{S,T}`.  Deflation closure has
   two states, but intrinsic root visibility and RR have all four states.
2. In inward hereditary `A3`, kill a nonsimple endpoint projective.  The E and
   intrinsic plus walls agree, but one survivor receives no Hom from that
   wall.  The empty subcategory is nevertheless always right rejective.
   Thus intrinsic root visibility is strictly smaller than RR: 12 versus 16
   subsets in the certified mesh model.  This separation is field-independent.

Across 17 A3/A4 projective-deletion controls over `GF(2)`, every intrinsically
root-visible subset was right rejective, but the possible general implication
`Root_tau+ => RR` remains open pending a proof or counterexample.  The reverse
implication is already false by inward `A3`.

## 5. What iteration is valid

There is an exact cumulative-refinement law.  If `R subset B`, install the
final `B`-conflation exact structure upstairs.  Then

```text
(E_B/[R])/[B/R]  is extriangulated-equivalent to  E_B/[B].
```

Both sides use `Ext^1_(E_B)` and the same projected `B`-conflations.  Thus a
fixed final packet can be removed in any order when every stage retains the
cumulative relative structure induced by that final packet.

This is not a Markov law for the native intermediate `E_R/[R]`.  That native
structure has more extensions, and the next object need not be
projective-injective in it.  A recursive proof must therefore carry the
cumulative relative structure, or equivalent extension/cut data; the naked
factor tau-category and its intrinsic wall are insufficient state.

## 6. Program boundary

The canonical-envelope and static-dictionary parts of the program are now
saturated at arbitrary finite packet scope.  The next noncircular target is
not another exactness example.  It is the additive rejectivity layer:

```text
Does intrinsic tau-root visibility imply right rejectivity in every
realizable naked/packet factor, or what is the minimal counterexample?
```

Iyama's strictness theorem proves that intrinsic root visibility makes the
final factor strict.  The remaining gap is to control the new boundary set
`S+` relative to the old intrinsic plus wall.  The 17 small controls are
positive evidence only.  If this implication fails, the counterexample tells
us the next mark needed; if it holds, it supplies the first genuine bridge
from positive root combinatorics to rejective induction beyond module
categories.

After that discriminator, the next step is to transport the essential-ladder
and cut state through cumulative refinement and compare the plus/minus
profiles.  Full OP and the suspended corank-five campaign remain outside this
program checkpoint.

## Evidence and audit

The package is contained in:

```text
2026-07-14-223434-codex-projective-ideal-factor-extriangulated-envelope.md
2026-07-14-223700-codex-naked-projective-exactness-criterion.md
2026-07-14-224708-naked-projective-four-wall-and-root-rr-separation.md
2026-07-14-224837-codex-extriangulated-projective-root-visibility.md
2026-07-14-224910-codex-naked-projective-static-wall-dictionary.md
2026-07-14-225553-codex-naked-projective-package-adversarial-audit.md
2026-07-14-225633-codex-arbitrary-packet-extriangulated-dictionary.md
2026-07-14-225830-codex-arbitrary-packet-rank-zero-addendum.md
```

The exactness and wall-family verifiers are:

```text
experiments/op-invariance/naked_projective_exactness.py
experiments/op-invariance/naked_projective_tau_wall_probe.py
```

Both pass.  The adversarial audit independently checked the exactness proof,
walls, lifted visibility, shell isoclasses, and A2/A3 separations, and supplied
the minimality and rank-zero corrections incorporated here.

## Proposed ledger changes

- Replace the claim that naked factors lack a canonical structure by the
  arbitrary-packet canonical extriangulated envelope.
- Record the universal old/full-wall visibility dictionary, shell equality
  criteria, top coefficients for `m>=1`, and charge law without closure
  assumptions.
- Record exactness of a naked projective factor exactly for simple `P`, with
  `k[x]/(x^2)` absolute-minimal and hereditary `A2` hereditary-minimal.
- Record the intrinsic tau cut-wall formula and the independent A2/A3
  separations from extriangulated closure and RR.
- Record cumulative-refinement Fubini and forbid native unrefined Markov
  iteration.
- Move O9 to the `Root_tau+ => RR?` discriminator and subsequent
  essential-ladder/cut transport problem.
