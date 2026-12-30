Date: 2026-07-15T07:05:32+09:00
Agent: codex
Type: theory
Campaign: universal-op-algebraically-closed
Strand: auslander-coordinates
Related strands: active-defect-exchange, incidence-reformulations

# Homological-core opposite symmetry and the missing fixed-algebra return

## Purpose

This is an append-only companion to
`2026-07-15-070224-auslander-amplitude-boundary-and-homological-core-obstruction.md`.
It records exactly which natural duality preserves the homological-coordinate
locus, why it does not prove fixed-`A` OP, and the precise interface an HRS or
active-defect exchange would have to satisfy.

## 1. The symmetry that does hold

Keep the notation

```text
I_E = Gamma e_E Gamma,       B_E=Gamma/I_E,
H_coord(Gamma)={E | Gamma -> B_E is homological}.
```

### Proposition 1.1 (opposite stability)

Taking opposites gives a weight-preserving bijection

```text
op : H_coord(Gamma) -> H_coord(Gamma^op),
     I_E |-> I_E^op,        B_E |-> B_E^op.                    (1.1)
```

It exchanges the two amplitude boundaries:

```text
op(partial_r H_coord(Gamma)) = partial_l H_coord(Gamma^op),
op(partial_l H_coord(Gamma)) = partial_r H_coord(Gamma^op).    (1.2)
```

**Proof.**  The opposite of a surjection `Gamma -> B_E` is the coordinate
surjection

```text
Gamma^op -> B_E^op = Gamma^op/I_E^op.
```

Reversing a bar resolution gives

```text
Tor_j^Gamma(B_E,B_E)=0
  iff Tor_j^(Gamma^op)(B_E^op,B_E^op)=0
```

for every `j>0`, proving (1.1).  A right `Gamma`-module structure on `I_E`
becomes a left `Gamma^op`-module structure on `I_E^op`, and conversely, so
one-sided projectivity is exchanged as in (1.2).  Primitive idempotents are
unchanged as a set, hence `|E|` is preserved.  QED

For an algebra `A`, vector-space duality sends the additive generator `G` of
`mod A` to the additive generator `DG` of `mod A^op` and gives

```text
Gamma(A^op) isomorphic to Gamma(A)^op.                          (1.3)
```

Under `E |-> DE`, (1.1)--(1.2) recover the familiar exact duality

```text
R_Q(A;q)=R_S(A^op;q).                                          (1.4)
```

Thus the full homological core is naturally stable under `k`-duality/opposite,
and this operation really does preserve the coordinate locus.

## 2. Why this is not the symmetry OP needs

OP compares `partial_r H_coord(Gamma(A))` and
`partial_l H_coord(Gamma(A))` for the **same** algebra `A`.  Proposition 1.1
instead compares a boundary of `Gamma(A)` with the opposite boundary of
`Gamma(A)^op`, equivalently with the boundary for `A^op`.  It therefore proves
only (1.4), not the fixed-`A` equality.

The exact missing datum is one of the following equivalent kinds of new
structure:

1. a weight-preserving coordinate anti-automorphism of the finite locus
   `H_coord(Gamma)` that exchanges `partial_r` and `partial_l`; or
2. a derived equivalence from `Gamma^op` back to `Gamma` which sends every
   coordinate quotient image `D^b(B_E^op)` to another coordinate quotient
   image `D^b(B_F)`, preserves `|E|=|F|`, and exchanges the two standard-heart
   amplitude-one conditions; or
3. an aggregate signed/incidence identity between the two boundaries that does
   not arise from an objectwise map.

No canonical return of type (1) or (2) is available for an arbitrary
representation-finite `A`.  Merely having a duality of triangulated ambient
categories would not suffice: coordinate quotient images and the standard
hearts are extra structure.

### What the standard derived operations actually do

For a homological coordinate quotient, write

```text
j_E : D^b(mod B_E) -> D^b(mod Gamma)
```

for derived restriction.  It is fully faithful.  Serre functors relate its two
adjoints formally by

```text
j_E^! = S_(B_E) j_E^* S_Gamma^(-1),                            (2.1)
```

but (2.1) does not make their standard-heart amplitudes equal: the Serre
functors are not generally `t`-exact, and the ambient Serre transform need not
send a coordinate quotient image to a coordinate quotient image.

Likewise, the grade dual `RHom_Gamma(-,Gamma)` sends the regular quotient
module `B_E` to a complex over `Gamma^op`, not generally to the regular module
of a coordinate quotient.  The already recorded A2/D4 tests show that fixed
Serre, inverse Serre, grade-dual, Ringel, and Auslander--Bridger transpose
variants fail coordinate preservation; see
`2026-07-14-195113-codex-independent-coordinate-mutation-package-audit.md`,
especially its item 6 under “What is wrong or overclaimed,” and
`2026-07-11-2152-ringel-eta-and-coordinate-transpose-obstructions.md`.

Thus the natural stable operation is exactly `Gamma -> Gamma^op`; the missing
symmetry is a coordinate- and heart-compatible return to the same `Gamma`, or
an aggregate theorem avoiding such a return.

## 3. Exact interface with an HRS/active-defect exchange graph

The common homological core is a plausible ambient locus for the formal
rank-preserving exchange

```text
E'=(E minus {Z}) union {tau L}.
```

For this to become an independent OP mechanism, the first new lemma is not a
generic duality statement.  It is the following concrete preservation test:

```text
Tor_2^Gamma(B_E,B_E)=0
  iff Tor_2^Gamma(B_E',B_E')=0                                 (3.1)
```

for every legal HRS/active-defect edge, with the repository handedness fixed.
If (3.1) holds, the exchange graph lives inside `H_coord`; one must then prove
one of these stronger global conclusions:

- its oriented boundary is exactly `partial_r H - partial_l H` as a signed
  zero-chain;
- its interior vertices admit a weight-preserving acyclic matching leaving
  the two amplitude boundaries as equally many unmatched endpoints; or
- its critical pairs are confluent and its source/sink normal forms exchange
  the right and left boundary conditions.

Weight preservation is already formal, but (3.1), legality, and the stated
boundary/confluence properties are not proved.  The hereditary A3 interior
state from the companion note must be included rather than silently discarded.
The lollipop unique path and crossing confluent diamond are therefore useful
first positive controls; A3 and D4 remain the first obstructions to any claim
that the graph is a statewise duality.

## Proposed ledger changes

- Add the proved opposite stability (1.1)--(1.2): the homological coordinate
  core is natural under `Gamma -> Gamma^op`, and the operation exchanges the
  two amplitude boundaries while preserving coordinate rank.
- State the exact missing symmetry: opposite duality lands at `A^op`; fixed-`A`
  OP needs a coordinate- and standard-heart-compatible return to `Gamma`, or a
  genuinely aggregate signed boundary identity.  Serre/grade/Ringel/transpose
  operations do not furnish such a return on the recorded controls.
- If the active-defect/HRS graph is pursued inside the homological core, make
  the edgewise `Tor_2` preservation test (3.1) the first discriminator, followed
  by a relative boundary or acyclic-matching theorem.  Do not infer either from
  formal rank preservation alone.
