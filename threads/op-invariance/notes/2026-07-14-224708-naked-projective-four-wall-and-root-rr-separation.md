Date: 2026-07-14T22:47:08+09:00
Agent: codex
Type: synthesis
Strand: marked-ideal-factors
Campaign: naked-projective-envelope
Related strands: factor-tau-ladders, exact-rejectivity, extriangulated-factors

# Naked projective factors have four walls, and intrinsic root visibility can be strictly smaller than RR

## Outcome

Let `P` be an indecomposable projective `A`-module and let

```text
U_P = (mod A, add P-conflations)/[add P]
```

carry its canonical extriangulated structure.  There are not merely an old
and a new projective wall.  Four kinds of boundary data have to be kept
separate:

1. the surviving ambient-old projectives `pi A`;
2. the canonical extriangulated projectives `pi add(A,tau^-P)`;
3. the intrinsic tau-projectives of the additive factor tau-category;
4. among the third wall, the cut-projectives created because an AR middle is
   annihilated by the ideal quotient.

The third wall can strictly contain the second.  More importantly, even when
the second and third walls agree, their positive-part root-visibility test can
be strictly smaller than intrinsic right rejectivity.  Thus the literal
AR-root transplant to a naked one-point factor defines the rooted-factor or
weak-generator property; it does not characterize RR in general.

The hereditary A2 nonsimple-projective deletion is the minimal transparent
four-wall witness.  The inward hereditary A3 endpoint deletion is a
field-independent witness to

```text
intrinsic tau-root visibility  <  intrinsic RR.
```

## 1. Exact intrinsic-versus-extriangulated wall formula

Write the plus AR complex in `mod A` as

```text
tau X -> theta X -> X.
```

The canonical extriangulated wall, already established in the envelope note,
is

```text
P_ET(U_P) = ind pi add(A,tau^-P).
```

Define the additional cut set

```text
Cut+(P) = {
  pi X : X is nonprojective,
         tau X survives the quotient,
         every summand of theta X belongs to add P
}.
```

Then

```text
P_tau(U_P) = P_ET(U_P) union Cut+(P).                 (1.1)
```

The survival condition on `tau X` removes the overlap with the relative shell
`tau X=P`, which is already in `P_ET(U_P)` as `pi(tau^-P)`.

Indeed, Iyama's factor theorem says that the old complex restricts when its
middle has a surviving summand.  If the restricted middle is zero, the factor
complex is exactly

```text
0 -> 0 -> pi X,
```

so `pi X` is intrinsically tau-projective.  If the middle survives but `tau X`
is killed, the restricted complex starts in zero and gives precisely the
relative shell.  These are all possibilities.  The exact primary locator is
Iyama, *Tau-Categories II*, section 1.4(2)--(3),
`references/derived/text/iyama-tau-categories-ii.txt` lines 426--435, with the
proof at lines 442--492.

Dually, if

```text
X -> theta^- X -> tau^- X
```

is the minus complex, the intrinsic tau-injective wall is the canonical
extriangulated injective wall together with

```text
Cut-(P) = {
  pi X : X is noninjective,
         tau^- X survives,
         every summand of theta^- X belongs to add P
}.
```

For projective `P`, the canonical extriangulated injective wall is simply
`ind pi(DA)`: the extra relative injective `P` is killed, and a shell with
`tau^-X=P` cannot occur because `tau P=0`.

This distinction is not terminological.  Iyama--Nakaoka--Palu explicitly warn
that tau-projective and extriangulated-projective walls of the same additive
category can differ; see
`references/items/arxiv/1805.03776v3/source/arxiv-source.tex`
lines 2370--2418.

## 2. Minimal hereditary A2 four-wall witness

Take hereditary A2 with its AR sequence

```text
0 -> S -> P -> T -> 0,
```

where `S` is simple projective, `T` is simple injective, and `P` is the
nonsimple projective-injective.  Kill `add P`.  Since `P` was already
projective-injective, the relative conflations are the ordinary exact
sequences.  The canonical quotient extriangle is

```text
S -> 0 -> T.                                             (2.1)
```

The underlying additive category has two isolated indecomposables `S,T`.
The walls are

```text
old plus              = extriangulated plus = {S},
intrinsic tau plus     = {S,T},        Cut+ = {T},

old minus             = extriangulated minus = {T},
intrinsic tau minus    = {S,T},        Cut- = {S}.
```

The new plus vertex `T` is certified directly by Iyama's factor rule: its AR
middle `P` is killed while `tau T=S` survives, so its factor complex is
`0->0->T`.  The minus statement is dual.

All four additive subcategories of `add(S,T)` are right rejective and left
rejective.  For example, if a missing indecomposable has no Hom from the
chosen subcategory, its zero map from `0` is both a right approximation and a
categorical monomorphism.  Intrinsic plus- and minus-root visibility likewise
accept all four subsets because every surviving vertex is itself on the
intrinsic wall.

On the other hand, (2.1) contains an extriangulated deflation `0->T` and an
extriangulated inflation `S->0`.  Therefore direct enumeration gives

```text
Qamb = Dfl = { {T}, {S,T} },
Samb = Infl = { {S}, {S,T} },
RR = LR = intrinsic plus/minus visibility = all four subsets.       (2.2)
```

Here `0->T` is a categorical monomorphism, which is why it is harmless for
the zero right approximation, but it is not a categorical epimorphism.  Dually
`S->0` is epic but not monic.  Thus there is no contradiction between the RR
calculation and the nonexact extriangle.

The one-vertex analogue is `A=k[x]/(x^2)`: killing the projective-injective
`P=A` leaves `add S` and the extriangle `S->0->S`.  Both intrinsic tau walls
are `{S}`, both extriangulated walls are empty, RR/LR and intrinsic visibility
accept `empty` and `full`, while ambient and extriangulated closure accept only
`full`.  This is minimal by number of surviving indecomposables; hereditary A2
is the minimal witness in which plus and minus cut vertices are visibly
different.

## 3. What data the unmarked factor has forgotten

The unmarked factor AR quiver in (2.1) consists of two isolated vertices and
is symmetric under swapping them.  Its intrinsic tau data puts both vertices
on both tau walls.  It cannot recover any of the following distinctions:

```text
S = genuine extriangulated projective,
T = cut-created tau-projective,
T = genuine extriangulated injective,
S = cut-created tau-injective,
the oriented nonzero extension realized as S -> 0 -> T.
```

For ambient quotient closure, the minimal extra datum is still the marked
old projective wall `pi A`; old-wall root visibility computes `Qamb`.  For the
canonical extriangulated closure one must at least know the extriangulated
wall rather than the larger intrinsic tau wall, and in general one must retain
the extriangulated realization/deflations as well.  Merely marking all
intrinsic tau-projectives cannot distinguish (2.2).

Thus a safe recursive state has at least the following layers:

```text
old ambient plus/minus walls;
canonical extriangulated plus/minus walls;
cut-created intrinsic tau boundary;
canonical extension/deflation/inflation structure when exact closure is used.
```

Nakaoka--Palu's projective-injective quotient construction supplies exactly
that extension structure: the extension bifunctor is unchanged and realizing
sequences are projected.  A convenient primary restatement is
Iyama--Nakaoka--Palu,
`references/items/arxiv/1805.03776v3/source/arxiv-source.tex`
lines 1703--1724.

## 4. Inward A3 separates intrinsic root visibility from RR

Use the stored inward hereditary A3 mesh with projectives `0,1,2`, translates

```text
tau 3=2,  tau 4=1,  tau 5=0,
```

and middles `theta 3=4`, `theta 4=2+0`, `theta 5=4`.  Kill the nonsimple
endpoint projective `0`.  The surviving old plus wall is `{1,2}`, while both
the relative-extriangulated and intrinsic tau plus walls are `{1,2,5}`.  Thus
there is no cut/extriangulated wall discrepancy in this example.

Nevertheless object `3` receives no nonzero map from any of `1,2,5` in the
factor.  Concretely, the only path from `2` toward `3` is the single-middle
mesh composite `2->4->3`, which is zero by the mesh relation; the other two
wall vertices give no surviving path.  Hence the empty subset is not
intrinsically root-visible.

The empty subcategory is always right rejective: `0->X` is a monic right-zero
approximation for every `X`.  Therefore

```text
intrinsic root visibility is strictly smaller than RR.         (4.1)
```

This proof is field-independent.  The complete GF(2) mesh enumeration gives

```text
kill P0:  Qamb-visibility 8, relative visibility 12,
          intrinsic visibility 12, RR 16;
kill P1:  12, 20, 20, 20;
kill P2:  8, 12, 12, 16.
```

For `P0`, the four additional RR subsets are
`empty,{1},{5},{1,5}`; the `P2` row is symmetric.  This is the mandatory
inward-A3 explanation: even the full intrinsic wall does not make the literal
positive-root rule into intrinsic rejectivity.

## 5. Bounded controls and an open implication

The permanent verifier reconstructs the ideal-factor mesh categories over
GF(2), independently matches every Hom dimension with the positive-part
factor ladder, and brute-forces monic right approximations.  It covers all
projective deletions in inward A3, equioriented A3, radical-square-zero A3,
equioriented A4, and mixed A4: 17 cases in total.

In every tested case,

```text
intrinsic root-visible subset  =>  right rejective subset.
```

There is no root-visible/non-RR subset in this battery.  This is only a
bounded computational observation, not a theorem; the general implication is
open.  Strict reverse failures occur already in (4.1), in equioriented A3,
and in several A4 rows.

Artifacts:

```text
experiments/op-invariance/naked_projective_tau_wall_probe.py
data/op-invariance/naked_projective_tau_wall_probe.json
results/op-invariance/naked_projective_tau_wall_probe.md
```

Run:

```text
uv run python experiments/op-invariance/naked_projective_tau_wall_probe.py
```

The full family profiles are computational over GF(2).  The A2 four-wall
calculation and the strict inward-A3 witness (4.1) are structural and do not
depend on that field choice.

## Status and scope

- The factor tau-complex rule and the existence of the canonical
  extriangulated quotient are `proved/literature` at the cited exact source
  locators.
- Formula (1.1), the A2/k[x] wall dictionaries, and the inward-A3 separation
  are `proved/agent`.
- The 17-case family enumeration is `verified-computationally` over GF(2).
- This note does not assert a general equality between relative-projective
  visibility and extriangulated deflation closure.  They agree by direct
  calculation in the A2 and k[x]/(x^2) witnesses; the general extriangulated
  bridge needs its own WIC/deflation-recognition audit.
- The possible implication `intrinsic root visibility => RR` is open beyond
  the stated battery.

## Proposed ledger changes

- Record the four-wall formula
  `P_tau(U_P)=P_ET(U_P) union Cut+(P)` and its dual, with cut vertices created
  by a fully killed AR middle.
- Add hereditary A2 as the minimal certified separation of intrinsic tau
  walls from canonical extriangulated walls and of extriangulated closure from
  RR.
- Add the inward-A3 endpoint deletion as a field-independent certified
  counterexample to `intrinsic root visibility = RR`, even when the intrinsic
  and extriangulated plus walls agree.
- Keep `root visibility => RR?` open; record only its verification in the 17
  listed A3/A4 controls.
