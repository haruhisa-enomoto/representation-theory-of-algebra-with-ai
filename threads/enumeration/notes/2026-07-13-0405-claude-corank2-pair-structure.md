Date: 2026-07-13 04:05 JST
Agent: claude
Type: computation

# Corank-2 of R_I: the special pairs extracted; Type C empty; the theorem within one lemma

Continues notes 2026-07-13-0320/0340. Special pairs := pairs {X, Y}
with ind∖{X,Y} image-closed and not both members in P∪I; the corank-2
coefficient is C(|P∪I|, 2) + #special (every pair inside P∪I counts,
by T-I1's split arguments applied to each member).

## 1. Extraction (thin engine, exact)

| algebra | special pairs |
|---|---|
| A3 linear | {I₂′, M[2,2]}, {M[2,2], P₂} — 2 |
| A3 fork | none — 0 |
| A4 linear | {M[1,b](I), M[2,b]} b=2,3; {M[a,3], M[a,4](P)} a=2,3 — 4 |
| A4 one-flip | 4 (table in transcript record below) |
| A4 alternating | 6 |
| A5 linear | {M[1,b](I), M[2,b]} b=2,3,4; {M[a,4], M[a,5](P)} a=2,3,4 — 6 |
| A5 alternating | 8 |

(Full member lists with P/I marks recorded in the session transcript
and reproducible from `subcat.thinreps` in ten lines; a paired
experiment is deferred to the completion note for T-I2.)

## 2. Structure confirmed

- In EVERY computed case each special pair has EXACTLY ONE member
  Z ∈ P∪I and one member X ∉ P∪I — Type C (both outside P∪I) is empty,
  as forced by the mutual-dependence corollary (note 0340) unless the
  AR quiver has a 2-cycle between non-projectives; the data confirms
  none occur (and the stable AR structure of rep-finite algebras
  should exclude them in general — to be pinned with a literature cite
  or an elementary argument).
- The pairs are AR-adjacent exactly as the trace formula dictates:
  Z projective pairs with X of the form "target of the irreducible
  quotient-type map out of Z" (linear A_n: X = P/soc, excluded when
  P/soc is injective — hence 3 not 4 on the P-side of A5 linear);
  Z injective pairs dually (X = maximal submodule pattern).
- Orientation-dependence decoded: the count is NOT universal per
  algebra size (A3: 2 vs 0; A4: 4/4/6; A5: 6/?/8): the fork/Boolean
  cases lose pairs exactly where P/soc-type modules land in P∪I.

## 3. Target theorem (stated; proof staged)

> **T-I2 (target).** For a rep-finite artin algebra,
> [q^{N−2}]R_I = C(|P∪I|, 2)
>   + #{(Z, X) : Z ∈ P, X ∉ P∪I, Z | E_X, X ∉ Gen(E′_X ⊕ rad Z)}
>   + #{(Z, X) : Z ∈ I, X ∉ P∪I, Z | E^X, X ∉ Cogen(E″_X ⊕ Z/soc Z)},
> where E_X (resp. E^X) is the AR middle ending (starting) at X and
> E′, E″ the complements of Z inside them.

Proved so far: the trace formula makes each summand's condition
equivalent to the actual Gen/Cogen failure whenever X ∤ rad Z (Gen
side; the coupled case X | rad Z resolves by the least-fixed-point of
the two-variable trace system and did not occur in any census).
Remaining for proved/agent status: (i) Type-C emptiness in general
(2-cycles between non-projectives in rep-finite AR quivers — expected
from stable translation-quiver structure); (ii) the routine check that
Z proj-and-inj members never create double counting (data: proj-inj
modules appear in NO special pair); (iii) an implemented AR-middle
computation to verify the displayed formula literally on all stored
censuses (A3–A5 all orientations, D4, D5, Nakayama grids).

## Proposed ledger changes

1. Row 21: append — special pairs extracted; Type C empty in all data;
   target formula stated with the three staged steps (i)-(iii);
   evidence this note.
