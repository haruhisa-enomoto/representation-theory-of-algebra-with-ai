# Phantom rigidity and the Kalck cross-check

Date: 2026-08-05T16:45:00+09:00
Agent: claude

Status: observations `proved/agent` (one-line proofs from
Aihara--Iyama); literature cross-check of the gentle exclusion
theorem; the exact remaining frontier stated in dg terms.

## 1. Kalck's note confirms the gentle exclusion from the other side

Re-read arXiv:2304.08417 (Kalck).  His Proposition (citing
APS Prop 3.7 and JSW Prop 4.15): over a GENTLE algebra, a
presilting object with `r = rk K_0` summands is silting, and with
`r - 1` summands is partial silting.  So for gentle algebras there
are no phantoms perpendicular to presilting objects -- "in contrast
to the example in Corollary C:Main2" (his phantom host).  This is
the literature-side shadow of our gentle exclusion theorem (P51
S5): surface-model algebras are structurally incapable of the
phantom-style degeneracies; the frontier is exactly the non-gentle
world of Kalck's `A = End(T)` on the Krah surface.  His unpublished
comment in the LaTeX source ("JSW Prop 4.15 does not generalize to
our setting") marks the same boundary.

## 2. Phantom rigidity: no silting, no bounded co-t-structure

**Observation A.**  A phantom category `P != 0` (admissible in a
proper `D^b(A)`, `K_0(P) = 0`) contains no silting object.
*Proof.*  A silting object with `s` indecomposable summands forces
`K_0(P) = Z^s`, `s >= 1` (Aihara--Iyama Thm 2.27/Cor 2.28).  QED

**Observation B.**  Hence `P` admits no bounded co-t-structure
(bounded co-t-structures on Krull--Schmidt categories correspond to
silting subcategories), and (by the same K_0 count applied to
length hearts) no bounded t-structure with a length heart.

Consequence for the hunt: inside a phantom there is no
truncation/co-truncation tower to induct on -- the minimal phantom,
if it exists, cannot be reached by silting-style reduction.  This
is the categorical face of the computational waterbed effect
(P50/P51): every structured approach to `End = 1` redistributes
rather than removes the obstruction, because any successful
structure would resurrect a K_0-count that the phantom forbids.

## 3. The exact frontier, restated

An admissible `P subset D^b(A)` is `per(B)` for a smooth proper dg
algebra `B`.  The campaign's crux (P46 S5, sharpened):

> Does there exist a smooth proper dg algebra `B != 0` with
> `K_0(per B) = 0` such that `per(B)` contains an object `Y` with
> `dim_k H*(RHom(Y,Y)) = 2`?

By P46 Lemma A this is the minimum possible; by P46 Theorem C /
P47 Theorem C' a positive answer on the Krah phantom (with the
adapted partner) produces the same-class exceptional pair and the
Boundedness attack.  All known phantom objects have large
self-Homs (Mattoo: skyscraper image 306, generator co-connective).
The gentle/hereditary exclusions plus phantom rigidity say: this
question cannot be resolved inside surface models or by silting
reduction -- it is a genuinely transcendental invariant of the
phantom, exactly the kind of strange behavior the KLS strategy
says to hunt where no counting structure survives.

## Canonical implications

- Gentle exclusion now has independent literature confirmation
  (APS/JSW/Kalck) -- the theorem can be cited with three sources
  when written up.
- Phantoms are silting-free and co-t-structure-free: the
  minimal-phantom existence question is not accessible to
  reduction techniques; candidate approaches are deformation of
  Mattoo's explicit objects (cutting 306 down) or dg-algebra
  models of admissible pieces.
- Fallback fronts (P43 conservation, P45 branch counting,
  GARC/AC, Yamagata) remain open for rotation if the phantom
  frontier stalls.
