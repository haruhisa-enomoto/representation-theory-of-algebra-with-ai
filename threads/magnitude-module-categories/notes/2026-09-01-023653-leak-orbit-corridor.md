# Boundary-leak orbits are thin tau-corridors

Date: 2026-09-01T02:36:53+09:00

Agent: Claude (Fable 5)

## Scope and status

Exact anatomy of all eight poset-7 boundary-leak arrow-translation
orbits (probe `owned_detail`); `verified-computationally`.  The inc-6
pair matches the arithmetic.  This sharpens `(L4)`'s open conjecture
into a corridor law and identifies the common mechanism behind the
one-mesh anchors of Claim 93.

## The corridor law (observed, 8/8 orbits)

Write the orbit forward under `sigma: (M -> N) |-> (tau N -> M)`, so
it runs from the initial arrow out of an injective (position 0) to
the final monic radical inclusion into the leak projective (position
`2m+1`).  Then:

- positions `(2k+1, 2k+2)` for `k = 0..m-1` are exactly the lower
  and upper arms of a ONE-mesh — the orbit's interior meshes are ALL
  one-meshes, `m = (orbit_len - 2)/2` of them (poset-7: 14 arrows,
  6 one-meshes; inc-6: 8 arrows, 3 one-meshes);
- every interior one-mesh has MONIC upper arm and EPIC lower arm
  (the "peak" shape: the middle is strictly longer than both ends);
- the end meshes (the leak mesh itself, and dually the mesh at the
  injective end) are the only meshes the orbit meets with
  `alpha >= 2`.

  CORRECTED (2026-09-01, Claim 100): this last line is over-broad.
  Mesh symmetry gives `alpha(tau^- X) = out(X) >= 3` at any leak
  mesh with `X` noninjective (leak projective and Law-B siblings
  are noninjective), so the interior RUNG meshes are generically
  three-middled; only the I-orbit meshes (the odd pairs measured
  by `owned_detail`) are thin.  See
  [`2026-09-01-060948-double-radeq-slotfree-exclusion.md`](2026-09-01-060948-double-radeq-slotfree-exclusion.md).

Middle lengths along the corridors rise and fall smoothly (e.g.
5,6,6,8,7,5), consistent with a single thin ray of the AR quiver
connecting `I` to `P` through consecutive `tau`-shifts.

## Consequences

- `(L4)`'s conjecture ("a finite orbit ending in a boundary leak
  owns a one-middle mesh") is the statement that at least one
  interior mesh is a one-mesh; observed: ALL are.  The right target
  is the corridor law itself, an orbit-internal statement: between
  an injective end and a projective end whose end charges are simple
  (both boundary-type), every intermediate mesh of the sigma-orbit
  is a one-mesh.
- The corridor law and Claim 93's Law C are the same phenomenon:
  the one-mesh anchors of multi-radeq tops are corridor meshes.  A
  proof of the corridor law would likely deliver Lemma L's anchor
  meshes too.
- Refuted route (previous commit): these one-meshes are NOT the
  sibling charges' anchors of the leak mesh; ownership is truly
  orbit-internal.

## Identification: the corridor is a complete thin tau-orbit

Decoding the full orbit walk (probe `orbit_walk`, poset-7 leak
orbits) identifies the corridor exactly.  The arrow orbit under
`theta: (M -> N) |-> (tau N -> M)` interleaves TWO tau-orbits: the
orbit of the initial arrow's target `N_0` (the "rungs") and the
orbit of the initial injective `I` itself, which runs

```text
I -> tau I -> tau^2 I -> ... -> tau^m I = P  (the leak projective!)
```

In the terminal category the translate of an object CAN be
projective (it is not a module category), and the leak projective is
precisely the terminal tau-translate of the boundary injective
(observed: `m = 6` in poset-7, lengths e.g. 5,6,6,8,7,5,5; `m = 3`
in inc-6).  The owned one-meshes are the meshes of
`I, tau I, ..., tau^{m-1} I` — the ENTIRE interior of this finite
tau-orbit.  So the corridor law, in Claim 45's vocabulary, says:

**Thin-orbit law.**  The finite tau-orbit carrying a boundary
leak's projective end (equivalently its injective end) contains NO
three-arm mesh — every module on it has `alpha = 1`; the orbit is
block-free.

This places `(L4)` inside the tau-orbit block machinery of Claims
30/45 (4,836 orbits, 622 maximal three-arm blocks, none doubled):
boundary leaks live on the block-FREE orbits, and the leak mesh
itself (`alpha = 3`) sits on the neighboring rung orbit of `N_0`,
not on the thin orbit.

## Partial mechanism only: the D4 picture does not exhaust Law C

Probe `radeq_top_orbit_profile` (Dynkin `D4..D8`, `(3,3)` side): of
130 multi-radeq columns, 115 tops are injective — 79 of them with
`P = tau^m(top)` at even distances 2/4/6 (the D4 mechanism: the top
is the initial injective of the radeq projective's thin orbit), 36
injective but off `P`'s orbit — and 15 tops are NOT injective yet
still anchored.  So "top = initial injective of the thin orbit"
explains most but not all anchors; the robust invariant remains
Law C itself (one-mesh with monic upper).  The thin-orbit law and
Lemma L should be attacked abstractly, not through top-injectivity.

## Proof shape: the out-degree recursion

For any object `Y` of the terminal category,

```text
out(Y) = #{ in-arrows of Y with noninjective source }
       + #{ projectives Z with Y a radical summand of Z },
```

and `alpha(tau^k J) = out(tau^{k+1} J)` (arrows into `X` are arrows
out of `tau X`).  Starting from the projective end:
`alpha(tau^{m-1} J) = out(P) = 1 + #{projectives with P | rad}`
(the `1` is the leak mesh arrow `P -> X`), and inductively, once
`mesh(tau^{k+1} J)` is a one-mesh, `alpha(tau^k J) = [rung middle
noninjective] + #{projectives Z with tau^{k+1} J | rad Z}`.  Hence
the THIN-ORBIT LAW reduces to two side conditions along the orbit:

1. no projective of the terminal category has any `tau^k J`
   (`k >= 1`, including `P` itself) as a radical summand;
2. no rung middle `tau^k N_0` in the interior is injective (if one
   were, condition 1 would be forced to fail there, since every
   nonprojective end has `alpha >= 1`).

Both are statements about how the orbit sits against the projective
radicals — the same data as Claim 93's radical-equality columns.
The earlier transport idea (factor-order comparison along sigma via
Claims 31/87) remains a fallback.

VERIFIED IN SCOPE (probe `radical_hits`): condition 1 holds for all
eight poset-7 leak orbits under BOTH readings of "projective" — the
ambient (incidence-algebra) projectives and the terminal
projectives (modules with no incoming terminal mesh, the correct
family for the recursion): 0 hits in 8/8 either way.  Condition 2
is visible in the orbit walks (no interior module carries the
injective flag).  The remaining mathematics is to DERIVE the two
conditions from the leak hypotheses rather than observe them.

FOUNDATIONAL CLARIFICATION (same night): the corpus states carry
ambient-algebra flags — `is_projective`/`is_injective` are
incidence-algebra-level, while meshes and `tau` are terminal-level
(mod of the DK-reduced algebra).  The apparent
"`tau` of a module is projective" in the orbit walks is an
ambient-projective that is not terminal-projective; no AR axiom is
violated.  Claim 93's radeq columns are ambient-projective middles
with local tops, which is exactly what the exact-sequence platform
uses.

DERIVATION LINK: a violation of condition 1 at `tau^k J` would
create an `alpha = 2` mesh on the `J`-orbit (middles: the rung and
the violating projective `Z`), and `Z` — projective with the orbit
module as radical summand — is a radeq-type column there.  So the
thin-orbit law's failure modes live inside Claim 93's
radical-equality web: one lemma family governs residues `(A)` and
`(L4)` jointly.
