# Nondeep contours have three endpoint forms

Date: 2026-08-25T19:22:24+09:00
Agent: codex
Status: proved/agent (Lean checked)

## Result

Let `A` be a finite-dimensional representation-finite algebra over an
algebraically closed field, let `P=ray(A)`, and let `{p,q}` be a nondeep
essential contour in `P` from `x` to `y`.

Two paths are **properly interlaced** when one can pass between them by a
sequence of replacements of equal nonzero subpaths, with a nonidentity
context on at least one side of each replacement. Thus properly interlaced
paths belong to the same connected component of the path-fibre graph in
claim 20 and do not themselves form an essential contour.

Modulo such interlacements and exchanging `p,q`, at least one of the following
coarse alternatives holds.

1. **Simple side.** One of `p,q` has no proper nontrivial closed subpath. In
   particular it visits no internal vertex twice.
2. **Two-port bridge.** There is a path `g:x→y` representing the generator of
   the full Hom ray, and positive local-power paths `ℓ_x:x→x` and
   `ℓ_y:y→y`, such that

   ```text
   p  ~  ℓ_x g,             q  ~  g ℓ_y,
   ```

   where `~` denotes proper interlacement. Both endpoint powers are genuinely
   positive.
3. **Folded power.** One has `x=y`; for a local radical parameter `ρ` and
   some `n≥1`, both contour sides are properly interlaced with loop paths
   representing the same ray `ρⁿ`.

This is an endpoint normal-form theorem, not the dumbbell/diamond/
penny-farthing classification. In particular, it does not yet show that the
bridge transport is unramified, determine the quiver surrounding a simple
side, or derive the cross-relations of the folded return.

## Checked theorem behind the reduction

The formal exhaustive statement is

```text
CartanDeterminant.SplitBasicIdempotents.
  IsBGRSNonDeepEssentialContour.exists_section27_alignedInput
```

in

```text
formalization/cartan_determinant/CartanDeterminant/RepresentationTheory/
  ScalarPresentation/BGRSSection27Normalization.lean:884-910.
```

Its six constructors are left/right simple, the two orientations of the
two-port bridge, and initial/final endpoint collision. The companion theorem
`exists_section27_reducedInput` at lines 913–940 already proves that either
collision forces `x=y`.

For a bridge, `BGRSDumbbellInterlacementInput.endpointLoops_positive` proves
that both endpoint factors are positive. For a collision at one object, the
full Hom-generator path is the identity path. The two normalized loop paths
have the same nonzero ray because both interlace with the original contour
sides. At least one is a positive local power. The other cannot be the
identity, and distinct powers of the local radical parameter have distinct
rays; hence both represent the same positive power `ρⁿ`. This gives the three
human alternatives above.

## Proof mechanism

The checked proof reconstructs the reduction rather than assuming a contour
classification.

1. An essential contour side has length at least two. A nonsimple side has a
   proper closed subpath.
2. Nondeepness supplies a nonzero radical extension. Transit/cotransit
   transport moves the internal closed subpath to an endpoint through a
   proper interlacement, where the uniserial corner writes it as a positive
   power of a local radical parameter.
3. Representation-finite endpoint valency is at most three. If three
   representatives of the same nondeep ray remained pairwise noninterlaced,
   their boundary arrows would give the explicit three-stable-path
   representation-infinite obstruction. Therefore a third representative
   interlaces one of the two contour sides.
4. Repeating this at the two endpoints aligns every nonsimple side with a
   local power and one full Hom generator. Cancellation then leaves precisely
   the six formal constructors, which collapse to the three symmetric forms
   above.

No dumbbell, diamond, penny-farthing, disjointness, multiplicative-basis, or
standardness theorem is an input.

## Fresh verification

At repository commit
`0270572ba5ed97467bfe99486ab8451ffabe5704`, a scratch wrapper installed the
distributive-Hom structure, ray-product dichotomy, and finite-ray structure
directly from `IsRepresentationFinite k A`, and then invoked the aligned
endpoint theorem for an arbitrary nondeep essential contour. Lean 4.32.0
accepted the wrapper. `#print axioms` reported exactly

```text
[propext, Classical.choice, Quot.sound]
```

both for the wrapper and for `exists_section27_reducedInput`. The complete
dependency graph had already passed the fresh 3,567-job build recorded in the
closed-ray-chain audit of claim 28.

## Campaign consequence

Claims 20 and this theorem now give a clean division of the remaining local
problem.

- Internal self-intersections carry no new primitive coordinate: they migrate
  to endpoint powers inside the same path-fibre component.
- The simple-side and two-port cases contain no repeated local track after
  this migration. Their remaining global obstruction should therefore be an
  ordinary comparison circuit, to be converted into the closed ray chain of
  claim 28.
- Every repeated-track obstruction is already a one-object collision at one
  corner power. Claim 27 compresses any repeated return word to that power;
  the outstanding folded task is exactly to derive its bicycle
  cross-relations.

## Canonical implications

- Admit the three endpoint forms as the exhaustive coarse normal form for a
  nondeep essential contour.
- Remove arbitrary internal path self-intersections from the local
  classification frontier.
- Keep the simple-side/bridge-to-closed-chain and folded-power-to-bicycle
  implications open; neither follows formally from this checkpoint alone.
