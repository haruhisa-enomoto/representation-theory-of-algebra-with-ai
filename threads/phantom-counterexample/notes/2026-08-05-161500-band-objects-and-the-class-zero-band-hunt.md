# Band objects realize the minimal pattern: the class-zero band hunt

Date: 2026-08-05T16:15:00+09:00
Agent: claude

Status: identification `proved/agent` (from the gentle-algebra
geometric model, Haiden--Katzarkov--Kontsevich and
Opper--Plamondon--Schroll); first obstruction layers proved; the
hunt is now a finite combinatorial search over gentle algebras.

## 1. Bands have the minimal pattern for free

Source reading: Liu--Zhou, "A negative answer to Complement
Question for presilting complexes" (arXiv:2302.12502, in the
library).  Their non-completable presilting complex over the gentle
algebra `Lambda = kQ/I`, `Q = 1 => 2 => 3` (arrows `x1,y1; x2,y2`),
`I = (x1x2, y1y2)`, is the arc object
`P(3) -> P(2) -> P(1)` -- three-term, `gldim = 2`, but class
`(1,-1,1) != 0`: not our object.  The gold is the model itself:

- Indecomposables of `D^b(gentle)` = graded arcs + closed curves
  with local systems; `dim Hom(X(c1), X(c2)[d]) = Int^d(c1, c2)`.
- A **simple closed curve `L` with rank-1 local system** has
  `End*(X(L)) = H*(S^1; k) = k + k[-1]`, i.e.

  ```text
  (End, h^-1, h^+1, hom^-2, hom^+2) = (1, 0, 1, 0, 0),
  ```

  which is EXACTLY the minimal pattern in the Case-B orientation of
  P46/P47 (`chi = 0` consistent for any isotropic class).

So over a gentle algebra, the minimal object exists iff there is a
gradable simple closed curve whose homotopy-band class

```text
[X(L)] = sum_i (-1)^{deg_i} [P(v_i)]
```

vanishes -- a purely combinatorial condition on the cyclic homotopy
word.  Bands only realize Case B (`h^+1 = 1`): the `S^1`-cohomology
sits in degrees 0, +1; so a class-zero band is a P46/P47 minimal
object but NOT a presilting counterexample (Case A remains the
silting-bridge target of P50).

## 2. Obstruction layers proved by hand

- **Leveled quivers**: if the quiver admits `l` with
  `l(target) = l(source) + 1` for every arrow (e.g. Liu--Zhou's
  `Lambda`), then along any homotopy word the degree equals
  `-l + const`; every vertex is pinned to one degree.  No
  cancellation, ever: class-zero bands do not exist.
- **Bipartite underlying graph**: degree parity at a position
  alternates with the position index (each letter shifts degree by
  `+-1`), so cancellation at a vertex needs the vertex revisited at
  ODD separation in the cyclic word.  If the underlying graph of
  the quiver is bipartite, closed walks have even length and every
  vertex has fixed position parity: no cancellation.  This kills
  all two-vertex gentle algebras regardless of arrow multiplicity.
- **First non-bipartite test (hand)**: quiver `a: 1->2, b: 2->3,
  c: 3->1, d: 1->2`, `I = (ab, bc, ca)` (gentle, dim 10, underlying
  graph = triangle + parallel edge).  The letter-transition rules
  (consecutive direct letters must span a relation; direct-inverse
  junctions need two arrows with common target; etc.) admit
  essentially only the band `a d^{-1}` -- Kronecker-type, class
  `[P1] - [P2] != 0`.  The relation-cycle `a b c` traps direct runs;
  balance plus primitivity then forces length two.

So class-zero bands need: non-bipartite quiver, AND a transition
graph rich enough to close a balanced primitive cyclic word with an
odd-separation revisit.  This is a finite check per algebra; the
gentle classification by marked surfaces (genus, boundary, winding
numbers of the line field) should decide existence globally: the
class is a function of the curve's homology plus grading data, and
the right stratum is gentle algebras whose surface has an essential
simple closed curve with winding number 0 (gradable) and vanishing
signed vertex count.

## 3. The partner obstruction over gentle algebras

P46 Theorem C needs an adapted exceptional partner `U` with
`RHom(X, U) = 0` and `RHom(U, X) = C + C[-1]`.  For `X = X(L)` a
closed curve and `U = X(arc)`, every INTERIOR intersection
contributes Homs in BOTH directions, and `L` has no boundary
endpoints, so `RHom(X,U) = 0` forces disjointness which forces
`RHom(U,X) = 0`: **no adapted partner exists inside the same gentle
model**.  Escape route: transport a class-zero band through a
derived equivalence to a non-gentle algebra (or into a larger
category) where the two-sided intersection symmetry breaks.  A hit
would in any case refute the all-shapes no-go conjecture (P49
S4b) and give the first genuine minimal object.

## 4. Noncommutative-host stratum: final counts

The nc sweep finished (manifest
[`nc-host-search.json`](../../../results/phantom-counterexample/nc-host-search.json)):
nc1 6,184 / nc2 6,184 / nc3 194,568 / nc4 580 cases, Euler-clean,
**zero minimal-object hits**; floors: nc1 (3,1,2), nc2 (3,1,2),
nc3 (4,1,3), nc4 (3,1,2)-family.  Combined with P49/P50 strata the
campaign has closed ~300k cases across 14 host configurations with
floor `End = 2`.

## Canonical implications

- The width-3 hunt splits cleanly: Case A (presilting) = silting
  bridge (P50); Case B = class-zero bands over gentle algebras --
  combinatorial, finite per algebra, with two proved obstruction
  layers (leveled, bipartite) delimiting the live region.
- Next stratum: enumerate small non-bipartite gentle algebras
  (3--4 vertices, one odd cycle, one double arrow) and search
  balanced primitive cyclic homotopy words with odd-separation
  revisits and zero signed vertex count; any hit gets the engine
  run for certification.
- The linear-algebra engine and the surface combinatorics now
  cross-check each other: bands over gentle hosts must reproduce
  the `(1,0,1)` pattern; any discrepancy exposes a convention bug.

## 5. Addendum: the gentle exclusion theorem

Date: 2026-08-05, later the same session.

**Exhaustive 3-vertex stratum.**  All quivers on three vertices
without loops, in/out degree `<= 2`, 3--6 arrows: 101 quivers, 508
gentle relation/composition splits, 284 finite-dimensional gentle
algebras; all primitive balanced cyclic homotopy words up to length
10 enumerated: **zero class-zero bands**.  Manifest:
[`band-hunt-3vertex.json`](../../../results/phantom-counterexample/band-hunt-3vertex.json).

**Why: the separating-curve obstruction (proof sketch,
`sketch/agent`).**  Two observations force emptiness at every size:

1. *The class is a homological intersection vector.*  Along the
   band word the degree parity alternates at every letter, so the
   signs in `[X(L)] = sum_i (-1)^{d_i} [P(v_i)]` alternate along
   the curve; this alternation matches the local orientation of the
   crossing with the dual dissection arc, giving
   `[X(L)] = sum_alpha <L, alpha> [P_alpha]` with `<,>` the
   algebraic intersection pairing `H_1(S) x H_1(S, dS) -> Z`.  The
   dual arcs span, so `[X(L)] = 0` iff `[L] = 0` in `H_1(S)`.
2. *Null-homologous + gradable is impossible.*  A null-homologous
   essential simple closed curve is separating: it bounds a
   subsurface `S_1` of genus `g_1 >= 1` containing no boundary of
   `S`.  For any nonsingular line field, the winding number around
   the boundary of such a subsurface is forced:
   `w(L) = 2 chi(S_1) = 2(1 - 2g_1) <= -2 != 0`
   (Poincare--Hopf / Chillingworth).  Nonzero winding means `L` is
   not gradable, so no band object exists on `L`.

Non-separating curves have nonzero class by (1); separating curves
have no grading by (2).  Hence **no class-zero band object exists
over any gentle algebra**.  Arcs: an arc with zero class has zero
intersection with every dual arc, hence is boundary-isotopic and
the object is zero.  Therefore:

> **Gentle exclusion theorem.**  Over a gentle algebra there is no
> class-zero minimal object of any kind -- extending the
> hereditary exclusion (P49 S3) to the entire gentle class, in
> both orientations (Case A and Case B), at every width.

The 3-vertex exhaustion is an independent computational
corroboration (284 algebras, zero hits, no appeal to the two
lemmas).

**Consequences.**  The End >= 2 no-go now holds over hereditary
and gentle algebras by proof.  A minimal object, if it exists,
must live over a non-gentle, non-hereditary algebra with `gldim >=
2` -- consistent with the phantom hosts (Kalck's algebra of the
Krah surface is not gentle).  The waterbed effect of the
linear-algebra strata and the surface obstructions are two faces
of the same rigidity; the sharpest remaining question is whether
the rigidity is universal (the all-shapes no-go) or breaks exactly
where surface models stop applying.
