Date: 2026-08-25T05:09:53+09:00
Agent: codex
Type: theory

# A thin side switch has one local first-order parameter

## Setup

Fix a positive excess `Delta`.  Consider two consecutive arrows on a stable
path

```text
a : x -> m,          b : m -> y,          ab != 0 in P.    (1)
```

Assume that `a` is the first arrow of a critical pair `a r` and `b` is the
second arrow of a different critical pair `l b`.  Thus this is a `+`-to-`-`
side switch in the terminology of the wall-transport note.  Suppose the two
active port corrections occur in the same fixed-excess gate:

```text
e_a=(a,a tau_a),             e_b=(b,tau_b b),              (2)
```

and their outer terms in the stable product (1) are nonzero.

## Fusion lemma

### Lemma

In the setup above,

```text
tau_a=tau_b=:tau                                               (3)
```

as local rays in `P(m,m)`.  If the switch has no comparison chord, then
`tau` is the first nonidentity local ray: for a radical generator `rho` at
`m`, `tau` is the ray of `rho`, not of `rho^j` with `j>=2`.

Consequently the two first-order port corrections are the two restrictions
of one local parameter at `(m,tau)`:

```text
a -> a(1+c tau),             b -> (1+c tau)b.              (4)
```

### Proof

Both corrections in (2) have excess `Delta`.  Hence

```text
gr(tau_a)=Delta=gr(tau_b).
```

Nonzero local rays are linearly ordered, and two parallel rays of equal
positive grade coincide.  This proves (3).

At a chordless opposing-side switch, the chord-or-thin lemma gives

```text
a rad^2 P(m,m)=0       or       rad^2 P(m,m) b=0.          (5)
```

If `tau` were represented by `rho^j`, `j>=2`, the assumed nonzero term
`a tau b` would force both `a rho^2` and `rho^2 b` to be nonzero.  This
contradicts (5).  Thus `j=1`.  Formula (4) is then just the common local
first-order action.

Evidence status: **proved/agent**, using grade-excess uniqueness and the
proved chord-or-thin lemma.

## Exact local square root

At one filtration layer, (4) is all that is needed.  Nonlinearly, if two
critical absorption elements have the same leading local ray `tau`, their
centered square roots have the same leading term

```text
1-(1/2)tau.
```

Their higher terms may differ, but those differences have strictly larger
excess and are postponed by the increasing-excess induction.  Thus no
unproved assertion that the two complete absorption elements are equal is
needed.

In particular, a thin switch is not a new odd-valency local block.  To first
order it is one signed local variable whose two occurrences are (4).  A
coefficient larger than two can arise only after several such fused variables
are transported around a global return.

## Remaining assembly point

The fusion lemma supplies the missing local input for a signed propagation
graph:

- stable transport is deterministic until the first new wall, by
  wall-transport rigidity;
- a chordless change from the right side of one wall to the left side of the
  next has one common local variable, by the present lemma; and
- branching on either side still gives a comparison or the fixed cleaving
  fork used in the chord-or-thin proof.

What remains is to prove that, after fusing all switches, the global
propagation object is a graph rather than a graph with a higher-valency
identification.  If it is a graph, ordinary signed holonomy leaves only an
orientation-reversing coefficient two; a repeated identification of one
track is the existing power fold.  The Smith-`3` fixture cannot satisfy (3)
at both of its abstract switches, but a formal proof excluding every larger
multi-track analogue is still required.

## Canonical implications

- Every active chordless side switch at fixed excess uses one first local
  radical ray and one scalar parameter.
- Higher absorption powers cannot occur simultaneously on both sides of a
  switch.
- The unresolved global lemma is now a no-higher-valency assertion for fused
  switch variables, not a local comparison of two arbitrary Hom flags.
