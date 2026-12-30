# Standardness and normed multiplicative bases away from two

Date: 2026-08-26T03:43:32+09:00
Agent: codex
Status: proved/agent

## Theorem

Let `A` be a basic connected finite-dimensional representation-finite
algebra over an algebraically closed field `k`, and let `P=ray(A)`.  If

```text
char(k)!=2,
```

then `A` has a normed multiplicative basis and

```text
A is isomorphic to kP.                                  (159.1)
```

In particular `A` is standard.

No BGRS multiplicative-basis, standardness, contour-classification, diamond,
or disjointness conclusion is used as a black box.  The proof assembles the
independently reconstructed singular-path theorem, endpoint-form reduction,
fold and bridge theory, the new diamond theorem, and scalar-holonomy
vanishing.

## 1. Start with one zero-detecting lift

Claim 36 gives one choice `L0` of ordinary representatives of all quiver
arrows such that

```text
L0(u)=0             exactly when             u=0 in P.   (159.2)
```

For the same lift, both sides of every deep contour are scalar multiples:
zero detection puts their values in the one-dimensional two-sided endpoint
socle.

## 2. Correct all diamonds

Claim 56 identifies every distinct-endpoint simple-side carrier as the exact
clean diamond.  Claim 58 changes one private bitransit arrow per diamond by
an endpoint unit and makes all diamond comparisons scalar simultaneously.
The changed arrows are pairwise distinct correction variables, and the
bitransit-only correction theorem preserves `(159.2)`.  Call the resulting
lift `L1`.

Since `L1` is still zero-detecting, the one-dimensional-socle proof for deep
contours applies to it again; deep scalarity has not been lost.

## 3. Correct folds and bridges after the diamonds

Apply claim 45 to `L1`.  In characteristic different from two it changes
only primitive quiver-loop representatives and simultaneously makes

- every order-two folded return the literal square of its adjusted base
  loop; and
- every unramified bridge equality literal along its directed bridge path.

These loop changes preserve zero detection.  They also cannot disturb a
diamond: claim 55 says that none of the four vertices of a full diamond
carries a quiver loop, whereas every loop changed by claim 45 is a fold base
or a bridge endpoint.  Thus all diamond comparisons remain scalar.  Denote
the resulting lift by `L2`.

## 4. The carrier list exhausts all nondeep contours

Claim 29 reduces each nondeep essential contour, modulo proper contextual
interlacement and orientation, to one of three endpoint forms.

1. If one side is simple, claims 48 and 56 give an exact diamond, handled in
   Section 2.
2. A genuine two-endpoint bridge is unramified by claims 30--31, has the
   loop-arrow-loop support of claim 43, and belongs to a bridge path handled
   by claims 44--45.
3. The equal-endpoint power form is an order-two fold by claims 31--32, has
   the completed support of claim 42, and is handled by claim 45.

This endpoint reduction is stated modulo proper interlacement rather than as
a literal equality of the original paths.  That causes no gap.  Induct on
the total length of the contextual replacement: a proper whisker leaves a
strictly shorter inner contour, whose two ordinary values are already scalar
by induction.  Composing with the unchanged outer whiskers transports that
scalar equality.  The base cases are exactly the three carriers above.
Therefore every nondeep essential contour is scalar for `L2`.

Together with `(159.2)` and deep scalarity, `L2` is a semi-normed
presentation with base category `P`.

## 5. Remove the remaining scalars

The nonzero structure constants of a semi-normed presentation define a
`k^*`-valued contour function on `P`.  Claim 37 proves, by the independently
specialized Roiter residue induction, that every such contour function is an
arrow coboundary.  Rescale the arrow representatives by that coboundary.
Every zero product stays zero and every nonzero product becomes the selected
basis representative with coefficient one.

The representatives of all nonzero rays therefore form a normed
multiplicative basis.  Sending the canonical ray basis of `kP` to these
representatives is the isomorphism `(159.1)`.

## Characteristic-two boundary

Sections 1, 2, and the bridge part of Section 3 are
characteristic-independent.  The only unavailable step in characteristic
two is replacing every critical folded return by an ordinary square.  Claims
32 and 38 identify the intrinsic cubic mark there, and claim 42 identifies
its complete penny-farthing support.  Thus this theorem does not hide a
characteristic-two assumption elsewhere: the remaining campaign target is
the simultaneous marked-form correction and the corresponding base category
`P_Y`.

## Canonical implications

- Aim I, existence of a normed multiplicative basis, is complete when
  `char(k)!=2`.
- Aim II, standardness, is complete when `char(k)!=2`.
- The arbitrary-characteristic campaign is not complete: the intrinsic
  characteristic-two marked penny-farthing form and its global simultaneous
  correction remain.
