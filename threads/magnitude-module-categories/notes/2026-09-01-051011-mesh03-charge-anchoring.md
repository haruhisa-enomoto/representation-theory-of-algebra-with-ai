# The (0,3) charge-anchoring law and the common-W platform

Date: 2026-09-01T05:10:11+09:00

Agent: Claude (Fable 5)

## Scope and status

A new census law: EVERY lower charge of a type-(0,3) mesh is
anchored — its almost split sequence has exactly one middle
(`alpha(C) = 1`) — including the SIMPLE charges, which Claim 31's
fork does not anchor by itself.  Census
`verified-computationally` over closed strata; the nonsimple half
is `proved` (Claim 31); the simple half is open, with a sharp
contrast: at monochromatic `(3,3)`/`(0,0)` meshes unanchored
simple charges DO occur (they are exactly the boundary leaks), so
the law is specific to the mixed polarity.

## Census (exact scope)

`verify_mesh03_charge_anchoring.py`, GF(2):

```text
stratum                                algebras  (0,3) meshes  charges
hereditary D4,D5,D6,E6,E7,E8                 6       21          63
crowns (D_4,s,3), s = 1,2                    2        6          18
nonstandard (D_{3m},1/3,1), m = 3,4          2        0           0
incidence-4 (all Tits-positive, 9)           9        2           6
incidence-5 (all Tits-positive, 29)         29       10          30
incidence-6 (all Tits-positive, 102)       102      100         300
total                                      150      139         417
```

All 417 charges (117 simple, 300 nonsimple) have `alpha = 1`; none
is projective.  ZERO violations.

## Consequences (proved given the law)

1.  **Common-W factoring.**  At a `(0,3)` mesh every lower charge
    `C` has a one-mesh `0 -> tau C -> W -> C -> 0` (type `(1,0)`:
    monic upper, epic lower `w`), and every quotient map onto `C`
    from a module `!~ C` factors through the single arm `w`.  In a
    sibling situation ALL the order elements `q_i` become
    `q_i = w r_i` with `r_i : X -> W`, and the entire factor-order
    analysis moves into `Hom(X, W)` against the wall
    `J = tau C <= W`; the `B_i` are the preimages `r_i^{-1}(J)`.
2.  **Aut-lifting (proved).**  Along a minimal right almost split
    epi `w : W -> C`, every automorphism `phi` of `C` lifts to an
    automorphism `phi~` of `W` with `w phi~ = phi w`: lift `phi w`
    and `phi^{-1} w` through `w` (almost-splitness), compose, and
    apply right-minimality to see the lifts are units.  So in
    triple-sibling Case II the pencil relation lifts:
    `r_3 = phi~ r_1 + psi~ r_2` modulo `Hom(X, J)`.
3.  **Leak localization (restated).**  Unanchored simple charges
    exist only at monochromatic meshes — the leak anatomy (Law B)
    and this census are two halves of one statement: mixed-polarity
    meshes anchor everything, monochromatic meshes leak at
    isolated radeq columns.

## Open

Prove the simple half: a simple lower charge of a `(0,3)` mesh
cannot have an all-epic multi-middle mesh.  By Claim 31 the failure
mode is precisely: `S` cotorsionless and the quotient `X ->> S`
factoring through an injective.  The `(3,3)` leak configurations
show the failure mode is real for projective-source occurrences
(`P ->> gamma`); the target is to show a `(0,3)` mesh end `X`
(nonprojective, all uppers epic) never admits it.

## Two refuted routes to the simple half (same hour)

Both natural sharpenings FAIL, with exact witnesses
(2026-09-01T05:18 scans over the same strata):

1.  **Projective-target exclusivity (refuted).**  "An irreducible
    mono with simple unanchored (`alpha >= 2`) cokernel has
    projective target" is FALSE: `inc5_30` (arrow into a dim-5
    module, mesh type `(2,2)`) and `inc5_41` (dim-4 target, type
    `(1,1)`) show unanchored simple charges at NON-projective
    2-mesh lower arms.  In the 460 simple-cokernel irreducible
    monos scanned there are 11 unanchored occurrences: 9 at
    radical inclusions into projectives (the leak shape), 2 at
    these 2-mesh arms — whose targets are both INJECTIVE 2-mesh
    ends.
2.  **Boundary-pair route (refuted).**  All 11 unanchored
    occurrence targets are projective or injective, suggesting
    "unanchored simple charges need proj/inj targets" + "(0,3)
    ends are neither".  The second leg is FALSE: 10 of the 140
    `(0,3)` meshes scanned have INJECTIVE ends (all hereditary
    D/E strata and three incidence posets), yet their charges are
    anchored anyway.  Injectivity of the end does not
    discriminate; the THREE-middle structure does.

So the simple half must use the `(0,3)` mesh itself (all-epic
uppers against three monic lowers), not the boundary position of
the target.  The unanchored-occurrence census (11 sites, all at
1- or 2-middle-mesh arms or radical inclusions) sharpens the
target: an unanchored simple charge never labels a THREE-mesh
lower arm — neither at `(0,3)` (this note) nor, per Law B's
sibling anatomy, anywhere else except the single radeq column of
a leak mesh, whose arm is a radical inclusion.

## Corridor probe: branching is immediate, the funnel gives nothing

Appended 2026-09-01T05:25.  Walking the forward one-mesh corridor
from every upper kernel of every `(0,3)` mesh (hereditary D4, D5,
E6, E7, crown s=2, all Tits-positive 5-posets; 72 kernels): the
mesh starting at `K_i` is ALWAYS a one-mesh (the dual anchoring,
as op-symmetry of this note's law predicts), and the NEXT mesh
ALWAYS branches (2 or 3 middles) — every corridor has pre-branch
length exactly one, and no `tau C_l` of the same mesh ever lies on
it (72/72).  Consequently the fourth-pass corridor connection in
the residue-B note (Case II's `dim Hombar(D, tau C) >= 2` "needs a
branching corridor") is satisfied GENERICALLY and obstructs
nothing: the Hom funnel through the single anchor arrow lasts one
step only.  The nonsimple branch of Case II needs a different
lever.  Contrast: the `(L4)` boundary-leak orbits have DEEP thin
corridors (six interior one-meshes in poset-7) — depth-1 anchoring
is a mixed-mesh phenomenon, deep thinness a monochromatic-boundary
one.

## Third refutation: unanchored charges are not singletons

Appended 2026-09-01T05:28.  Conjecture U ("an unanchored simple
mono charge occurs exactly once") is FALSE: across the full
strata set including incidence-6, 17 unanchored simple charges
have order size 2 or 3 (witnesses inc5_30, inc5_41, inc6_75,
inc6_88, inc6_121, inc6_147, inc6_183-185, inc6_190 (two),
inc6_197, inc6_200, inc6_214, inc6_229, inc6_230, inc6_235).
Order-size profile of simple charges: unanchored ones have sizes
1 (21), 2 (13), 3 (4); anchored ones range up to 19.  So the
leak-singleton phenomenon genuinely needs the leak's extremality
hypotheses, and the shortcut "sibling pair implies two
occurrences implies anchored" dies with it.  The (0,3) anchoring
law stands on its own: unanchored multi-occurrence charges exist
and still avoid every (0,3) arm.

## Full (NS) census: the law is the (0,3) slice of (L1)

Appended 2026-09-01T05:36.  Claim 89 names this note's law: it is
exactly arm-charge anchoredness `(NS)` restricted to type-(0,3)
lower arms.  Extending the census to the FULL `(NS)` scope — every
monic lower cokernel and every epic upper kernel of every
three-middle mesh, all types — over the same strata plus
`D4-source` (151 algebras):

```text
side   type   simple  nonsimple      side   type   simple  nonsimple
lower  (0,1)    32       11          upper  (0,0)     0       99
lower  (0,2)    75       79          upper  (0,1)     0      129
lower  (0,3)   117      303          upper  (0,2)    49      182
lower  (1,2)     0       52          upper  (0,3)    93      327
lower  (1,3)    52      197          upper  (1,2)     0       52
lower  (2,3)     0      138          upper  (1,3)    75       91
lower  (3,3)     0      114          upper  (2,3)    32       14
```

All 2,313 arms anchored (`alpha = 1` for lower cokernels, one-mesh
start for upper kernels): ZERO `(NS)` violations, including all
525 simple-charge arms.  This is the first `(NS)` evidence on the
crowns, the nonstandard family, and the complete Tits-positive
incidence 4/5/6 strata.  Structural bonus: simple charges never
appear at lower `(1,2)`/`(2,3)`/`(3,3)` arms or upper
`(0,0)`/`(0,1)`/`(1,2)` arms in scope — the mesh types adjacent to
the monochromatic boundary carry only nonsimple `(NS)`-arm
charges, so `(NS)`'s open simple case concentrates at types
`(0,1)`, `(0,2)`, `(0,3)`, `(1,3)`, `(2,3)`-upper.

Probe: `verify_mesh03_charge_anchoring.py --full-ns`.

PROVED (same morning, Claim 99): the zero cells of the table are
dimension pincers — at `(3,3)` lowers, `(0,0)` uppers, both `(1,2)`
monic lowers and its epic upper, and the index-sharing
`(2,3)`/`(0,1)` slots, a simple charge forces two middles of
dimension one and an isomorphic irreducible arm.  So `(NS)` is a
THEOREM at those arm types, and its open simple case lives only at
lower `(0,1)`, `(0,2)`, `(0,3)`, `(1,3)`, the `(2,3)` non-index
slots, and duals.  Slot-level confirmation (05:41): all 52 simple
`(1,3)`-lower charges sit at the monic-upper index slot and all 49
simple `(0,2)`-upper charges at the epic-lower index slot — zero
off-slot occurrences, exactly as the pincers demand.

## Canonical implications

- Lemma B' gains the common-W platform unconditionally for
  nonsimple charges, conditionally (on the open half) for simple
  ones; combined with the fifth-pass closures, the whole of
  residue (B) now funnels through one-mesh corridors.
- Lemma L's target (`alpha(top) = 1` at multi-radeq meshes) is the
  monochromatic sibling of this law; the two should share a proof
  skeleton once the simple half is understood.
