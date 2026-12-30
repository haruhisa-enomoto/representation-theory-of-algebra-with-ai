Date: 2026-07-16T11:30:23+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: auslander-coordinates
Related strands: long-pivots

# Termination and confluence targets for the v4 normal form

## Monotonicity candidate

Each legal exchange of the v4 design replaces a piece `T` of the ambient
two-term object by the cocone of an approximation by the remaining
summands.  When `T` is indecomposable and the approximation is minimal,
this is a mutation of the two-term (pre)silting object, and mutations move
strictly monotonely in the silting order (`T >= T'` iff
`Hom(T, T'[1]) = 0`; equivalently the order of the corresponding
functorially finite torsion classes over `Gamma`).  Composite pieces give
compositions of same-direction mutations, still strictly monotone.  Hence
the candidate termination lemma:

> **Lemma T (target).**  Every legal exchange strictly increases the
> silting order within a finite reachable region, so the v4 rewriting
> terminates.

The finiteness of the reachable region needs an argument (Auslander
algebras need not be tau-tilting finite in general), but a dimension cap
along the walk suffices for the campaign controls, and rep-finiteness of
`A` may bound the reachable region of these particular walks.

## Confluence as lattice closure

Rather than critical-pair analysis, the uniqueness of the terminal object
has a lattice-theoretic reformulation.  Over a tau-tilting finite algebra
the functorially finite torsion classes form a complete lattice
(Demonet--Iyama--Reading--Reiten--Thomas), order-isomorphic to two-term
silting.  If the acceptance region (objects with no bad piece: vanishing
`H^(-1)` data and the claim-76 conditions) is closed under the relevant
join/meet, then the terminal normal form of the `E`-object is simply the
extremal element of the region on the correct side of the start, and
uniqueness (= confluence) follows from lattice closure instead of local
diamond checks:

> **Lemma C (target).**  The acceptance region is join-closed (in the
> direction of the exchanges) inside the reachable interval; the terminal
> normal form is the join, hence unique.

Both lemmas are computably falsifiable on the controls once the
complex-level machinery lands: enumerate the reachable region for one
`E`-object of inward A3 or lollipop, compute the silting order on it, and
test monotonicity of the implemented exchanges and join-closure of the
acceptance region.  A failure of either is a precise new obstruction; if
both hold on the controls, the general statements become the campaign's
central theorems to prove, with (Lemma C) replacing the historically
intractable confluence obligations of the USO route.

## Proposed ledger changes

- None yet (theory targets only; falsification experiments pending the
  complex-level machinery).
