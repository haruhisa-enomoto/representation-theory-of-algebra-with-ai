# Folded returns normalize simultaneously away from two

Date: 2026-08-25T23:22:08+09:00
Agent: codex
Status: proved/agent

## Proposition 138

Let `A` be a basic finite-dimensional representation-finite algebra over an
algebraically closed field of characteristic different from two.  Start with
the global zero-detecting lift of claim 36.  There is one simultaneous change
of the representatives of the base loops of all completed folded carriers
such that

1. every zero ray path still has ordinary product zero, and every nonzero ray
   path still has nonzero ordinary product; and
2. on every completed fold, the ordinary cycle return is literally the
   square of the changed loop representative.

No cycle arrow has to be changed. Thus the completed-carrier part of the
nondeep normalization problem is globally solved when `2` is invertible.
The result does not prove that every fold is completed and does not normalize
ordinary simple-side or unramified-bridge contours.

## 1. A base loop is bitransit

At a primitive vertex, claim 14 identifies the corner algebra with a
truncated polynomial ring `k[r]/(rᴺ)`.  It is commutative.  For the loop
morphism `r:X→X` and every endomorphism `a` of `X`,

```text
ar=ra.
```

Choosing the same `a` on the other side proves both transit and cotransit.
This property is invariant under changing `r` inside its ray.  Hence every
base-loop arrow of a completed fold is bitransit.

The singular-pair normalization theorem has the following exact stability
consequence: changing only bitransit arrow representatives preserves the
equivalence

```text
ordinary path product is zero  ⇔  ray path product is zero.             (138.1)
```

Indeed, every zero ray path whose value can depend on representatives
contains a singular pair; neither arrow of a singular pair is bitransit. Its
already killed length-two product is therefore untouched. Paths which are
identically zero for every choice of representatives remain zero, and a
nonzero ray path cannot acquire zero ordinary product by the ray-product
dichotomy. This is also the checked
theorem

```text
BGRSRayArrowLift.
  pathMap_eq_zero_iff_rayPathMap_eq_zero_of_changed_only_on_bitransit
```

in `NonDeepContourCorrection.lean`.

## 2. One fold is normalized by changing only its loop

Claims 32 and 35 give, on one completed fold,

```text
r⁴=0,                    ũ=A r²+B r³,                    A≠0, (138.2)
```

where `ũ` is the ordinary cycle return.  Since `k` is algebraically closed,
choose `a≠0` with `a²=A`, and put

```text
r′=a r+c r²,             c=B/(2a).                       (138.3)
```

Then

```text
(r′)²=a²r²+2ac r³=Ar²+Br³=ũ.                            (138.4)
```

The factor `a+cr` is a unit, so `r′` represents the same loop ray.  This is
an exact equality because every omitted term contains `r⁴`.  By Section 1,
the change preserves `(138.1)` globally.

## 3. All folded loop changes commute

Claim 35 says that distinct completed folded carriers have distinct bases and
that the base of one is not a cycle vertex of another. Thus their base loops
are distinct and no carrier cycle contains another carrier's loop. Perform
`(138.3)` independently at every completed folded base. Each formula
`(138.4)` involves only that carrier's loop, so no later adjustment changes
an earlier folded equality. Since the entire changed arrow set consists of
bitransit loops, Section 1 preserves all zero paths after the simultaneous
change. Possible overlap at a vertex internal to both cycles is harmless for
these loop-only adjustments.

This argument needs no disjointness theorem for ordinary contours.  An
ordinary contour may pass through a folded base and its discrepancy may
change, but it remains a nonzero same-ray discrepancy and belongs to the
still-open ordinary correction stage.  What has been proved is that folded
normalization itself and zero-path normalization no longer conflict outside
characteristic two.

## Canonical implications

- Close simultaneous correction of every completed folded return when
  `char(k)≠2`.
- Preserve the global zero-detecting lift throughout those corrections.
- Restrict the remaining characteristic-not-two additive problem to
  nonfolded simple-side and unramified-bridge contours.
