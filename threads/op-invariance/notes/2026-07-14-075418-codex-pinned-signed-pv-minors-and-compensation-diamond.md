Date: 2026-07-14T07:54:18+09:00
Agent: codex
Type: proof
Campaign: OP / weak-OP full-resolution relaunch
Strand: P1 — decorated String-PV minors

# Pinned signed-PV minors and the two-pivot compensation diamond

## Outcome

There is a precise finite decorated state containing the peak-stem and
valley-costem systems and closed under arbitrary successive restriction and
contraction pivots.  The essential repair is to regard every forbidden family
as a genuine bottom-headed Horn clause and to retain a common partial
assignment on the peak and valley sides.  Forced boundary blocks are derived
by unit propagation; they are not a sufficient standalone decoration.

The smallest missing transition in the tuple proposed in
`2026-07-13-1010-pv-hypergraph-horn-minor-recurrence.md` already occurs in
hereditary `A3`.  Restricting the full string `W` turns

```text
{M12,M23} -> W
```

into `{M12,M23} -> bottom`.  Subsequently contracting `M12` must turn this
into the forbidden singleton `{M23} -> bottom`.  Merely retaining the old
forbidden pair and a forced-boundary list admits an impossible residual state.

For the repaired state there is a genuine, but deliberately non-target-
strength, local compensation law.  If `D_x,C_x` are the normalized deletion
and contraction polynomials at a live variable `x`, then for any two live
variables `x,y`, in either signed Horn system,

```text
D_x - D_y = q(C_y - C_x).                                  (0.1)
```

The identity is the two-pivot conditioning diamond.  Subtracting it on the
peak and valley sides gives a coupled PV defect identity.  It holds for any
two finite signed Horn theories, so it cannot imply String PV or OP; its value
is that it is an exact consistency/local-compensation law inside a genuinely
minor-closed state.

I checked the complete signed substitutions and `(0.1)` on both sides for
every pivot pair in the fixed hereditary `A3`, crossing, and row-24 double-
fork controls.  The same calculation reproduces the corrected `A3` fibers and
exhibits large nonzero peak/valley branch defects which cancel only in the
coupled sum.  No census was run and no OP claim is made.

## 1. Independent verification of the PV input

### 1.1 Peak incidence must be occurrence-aware

Let `E=ind A` for a representation-finite string algebra, and let `W=M(w)`.
For a source isoclass `U` define

```text
I_Q(U,W) = {peak positions p of w hit by some graph map U -> W}.  (1.1)
```

The union over **all** graph-map occurrences is part of the definition.  This
matters when the same string isoclass occurs in more than one position of an
ambient string: selecting `U` permits arbitrary copies of `U` and all maps
from them.  Equivalently one may first keep occurrence-labelled incidences and
then take their union at each source isoclass.  Treating an occurrence itself
as a new ground-set element would be wrong, because `E` consists of module
isoclasses.

The trace criterion gives

```text
W in Fac(add C)  iff  Tr_C(W) -> top(W) is onto.              (1.2)
```

Indeed, surjectivity modulo `rad W` implies `Tr_C(W)=W` by Nakayama.  Graph
maps span the Hom spaces and have coordinate-substring images.  Their images
in `top W` are therefore spans of the peak basis lines in `(1.1)`.  Thus the
right side of `(1.2)` is exactly the condition that the relevant incidence
sets cover every peak of `W`.

To present the condition on arbitrary subsets of `E`, retain the unary image
rules `X -> U` and the minimal families of proper stem isoclasses whose
incidence sets cover all peaks of `W`.  If a set is already quotient-closed,
every graph-map image of a selected source is selected, so these are exactly
the peak-stem cover rules.  This also verifies that arbitrary direct sums are
present: different peaks may be hit by different summands, and multiple copies
of one isoclass may use different graph maps.

### 1.2 Valley incidence is the dual statement

Apply the preceding argument to `D(W)` over `A^op`.  The top basis positions
of `D(W)` are the valley positions of `W`, and graph maps into `D(W)` dualize
to graph maps out of `W`.  Hence a submodule-closed set is governed by the
minimal valley-costem covers, again consolidating all occurrence-labelled maps
at each module isoclass.  This avoids an unsafe informal argument about maps
being merely nonzero on each socle summand: the dual trace spans the actual
coordinate lines.

Consequently the initial peak and valley systems are finite positive Horn
theories on the same ground set `E`.  This independently recovers the precise
content needed from ledger row 17.

### 1.3 Independent Horn-minor recurrence

Write a positive Horn clause as `P -> h`, with `P subset E` and `h in E`.
Fix `z in E`.

For models with `z=0`:

- a clause whose premise contains `z` is inactive;
- a clause whose head is `z` becomes the forbidden clause `P -> bottom`;
- every other clause remains.

For models with `z=1`:

- delete `z` from every premise containing it;
- a clause whose head is `z` is satisfied and disappears;
- every other clause remains.

These statements follow by direct substitution in the Boolean implication,
not by a module-category argument.  Positive unit clauses created in the
second branch force exactly

```text
K = cl({z}) minus {z}.                                      (1.3)
```

After propagating them, the contracted residual polynomial has shift
`q^(1+|K|)`.  In a state already containing forbidden clauses, the forced
block can instead violate one of them, in which case the contraction branch
is zero.  This is the extra possibility which the plain positive-Horn
recurrence does not need but successive minors do.

Thus, before normalization,

```text
R = R[z=0] + q R[z=1, with z's own weight removed],          (1.4)
```

and propagating all positive units in the second term gives the familiar
`q^(1+|K|)` form.  In particular, incoming cover clauses with head `z` and
the outgoing closure `K` are distinct data, exactly as the correction
`2026-07-13-0831-codex-string-pv-claimed-proof-audit.md` requires.

## 2. The minor-closed state

### 2.1 Signed clauses and provenance

A **pinned signed-PV state** is

```text
Sigma = (E, sigma, Phi_P, Phi_V, lambda).                    (2.1)
```

Here:

1. `E` is the original finite set of string-module isoclasses;
2. `sigma` is a common partial assignment `E -> {0,1}` recording the chosen
   pivots on both sides;
3. `Phi_P` and `Phi_V` are finite signed Horn theories on the live variables,
   whose clauses have the form `P -> h` with
   `h in (E minus dom sigma) union {bottom}`;
4. `lambda` retains the ancestral PV provenance of each clause: side, root
   string, root peak/valley positions, and the occurrence-labelled graph-map
   incidences from which its source isoclasses arose.

The provenance does not alter the current evaluation, but it prevents the
geometric channels needed by a later PV-specific identity from being silently
identified.  In particular the four correlated cells of the double fork need
not be collapsed to a scalar overlap label.

For one side `* in {P,V}`, put

```text
Z_*(Sigma;q)
 = q^(number of 1's in sigma)
   sum_{C subset E minus dom sigma, C models Phi_*} q^|C|.   (2.2)
```

It is important that unit-forced live variables may remain as unit clauses in
the paired state.  Peak and valley contraction can force different blocks;
propagating and deleting those blocks separately would destroy the common live
ground set.  Sidewise unit propagation is a derived compression, with its
degree shift recorded, not the canonical paired state.

### 2.2 Minor operation

For a live `z` and `epsilon in {0,1}`, extend `sigma(z)=epsilon` and substitute
that value into every clause by the rules in Section 1.3.  A pre-existing
bottom clause behaves in the same way: it disappears if a premise variable is
set to zero and loses a premise variable set to one.  An empty bottom clause
is the zero state.  Clause provenance is inherited together with the record
that the head or premise occurrence was consumed by this pivot.

> **Proposition 2.1.** Pinned signed-PV states are closed under every finite
> sequence of restriction and contraction pivots.  Assignments at two
> distinct variables commute up to deletion of duplicate/tautological clauses,
> and their graded offsets agree.

**Proof.** Substituting a Boolean value into a signed Horn clause produces a
signed Horn clause, a satisfied clause, or a contradiction; these are all
allowed states.  Repeating the operation stays in the same finite class.
For distinct variables `x,y`, substitution by the partial assignment
`{x=i,y=j}` is independent of the order in which its two entries are applied.
The selected-degree offset is `i+j` in either order.  The same argument applies
simultaneously to `Phi_P` and `Phi_V`, while `lambda` merely records the two
consumed labels.  QED.

This proposition is semantic rather than a claim that every minor is another
module category.  Forbidden clauses are precisely why that stronger claim is
false.

## 3. Smallest obstruction to the bare `(R,F,B)` tuple

For `A=k(1 -> 2 <- 3)`, abbreviate

```text
A=M[1,2],  B=M[2,3],  W=M[1,3].
```

The complete nontrivial peak/quotient rules are

```text
A -> S1,    B -> S3,    W -> S1,    W -> S3,
{A,B} -> W.                                                (3.1)
```

They include the direct-sum forcing at the last clause.  Restricting `W=0`
turns `(3.1)` into

```text
A -> S1,    B -> S3,    {A,B} -> bottom.                    (3.2)
```

Now contract `A=1`.  Exact substitution yields

```text
empty -> S1,             {B} -> bottom.                     (3.3)
```

Thus `S1` is forced and `B` is forbidden.  If the old forbidden pair in
`(3.2)` is merely carried as an inert decoration, rather than substituted as
a bottom clause, the residual state incorrectly allows `B=1`; in the original
system that choice forces the already excluded `W`.

This does not say that no tuple notation `(E,R,F,B)` can be repaired.  It says
that the 10:10 note did not define the transition needed for minor closure.
Equations `(2.1)`--`(2.3)` give the minimal semantic repair.  The common pin
history and occurrence provenance are the additional data needed for paired
PV work rather than merely single-side enumeration.

## 4. A local compensation identity which is not OP-strength

Fix one side of a pinned state and two distinct live variables `x,y`.  Define

```text
Z_ij = sum_{C models Phi, x=i, y=j} q^(|C|-i-j),             (4.1)
```

where an infeasible sector has polynomial zero.  With the pivot's own weight
removed, the four one-pivot fibers are

```text
D_x = Z_00 + q Z_01,       C_x = Z_10 + q Z_11,
D_y = Z_00 + q Z_10,       C_y = Z_01 + q Z_11.             (4.2)
```

Subtracting the two columns of `(4.2)` proves

```text
D_x-D_y = q(Z_01-Z_10) = q(C_y-C_x),                        (4.3)
```

which is `(0.1)`.  This is a genuine compensation: all asymmetry between the
two deletion choices reappears with the opposite sign in the two contraction
choices.  It includes sectors killed by forbidden clauses and sectors whose
minimum degree is raised by forced units.

For the paired PV state, write `delta D_x=D_x^P-D_x^V` and similarly for
`delta C_x`.  Subtracting `(4.3)` on the two sides gives

```text
delta D_x-delta D_y = q(delta C_y-delta C_x).                (4.4)
```

This is the promised coupled local compensation identity.  It is strictly
weaker than String PV: `(4.4)` holds for any two unrelated signed Horn
theories and says nothing that forces the parent defect

```text
Delta = delta D_x + q delta C_x                              (4.5)
```

to vanish.  A PV proof still needs an independent geometric boundary value,
potential, or local rewrite showing that this pivot-independent defect is
zero.  Thus `(4.4)` passes the theorem-strength-lemma firewall.

## 5. Fixed-control tests

### 5.1 Method and scope

I used only the three mandated systems:

```text
A3:          1 -> 2 <- 3;
crossing:    1 -> 0 <- 2, 0 -> 3, 0 -> 4, ad=bc=0;
double fork: 2 -> v -> 3, v -> w, 4 -> w -> 5, bc=fg=0.
```

For each, the existing GF(2) Hom-image oracle generated the direct-sum-safe
trace Horn system and the independent joint-kernel Horn system.  I then:

1. enumerated their exact closed families;
2. substituted every `0/1` assignment at every unordered pivot pair into the
   signed clauses;
3. checked that each substituted model family was exactly the corresponding
   membership sector of the original closed family;
4. checked `(4.3)` coefficientwise on both sides for every pair.

This is a fixed regression battery, not a positive census.  The proof of
Proposition 2.1 and `(4.3)` is the argument above; the calculation only checks
that the implemented PV Horn inputs and grading exercise the intended state.
The exact scopes were:

| control | indecomposables | positive rules `(P,V)` | closed sets `(P,V)` | unordered pairs checked per side |
|---|---:|---:|---:|---:|
| hereditary `A3` | 6 | `(5,5)` | `(24,24)` | 15 |
| crossing | 13 | `(17,17)` | `(504,504)` | 78 |
| row-24 double fork | 19 | `(41,41)` | `(3720,3720)` | 171 |

Thus all `528` sidewise pivot-pair diamonds passed, including all four signed
sectors at each pair.

### 5.2 Corrected hereditary `A3` normalization

At `W=M[1,3]`, with the pivot's own weight removed, the exact fibers are

```text
D_P = 1+3q+5q^2+5q^3+2q^4,
C_P = q^2+3q^3+3q^4+q^5,

D_V = 1+3q+5q^2+6q^3+4q^4+q^5,
C_V = q^3+2q^4+q^5.                                       (5.1)
```

Hence

```text
D_P-D_V = -q^3-2q^4-q^5 = q(C_V-C_P),                      (5.2)
```

and both coupled sums equal

```text
1+3q+5q^2+6q^3+5q^4+3q^5+q^6.                             (5.3)
```

This independently reproduces the correction and rejects the 54-state
polynomial in the invalid 10:10 note.

### 5.3 Crossing and double-fork nonzero branch compensation

To make sure the state was not passing only a symmetric zero-defect test, I
selected a pivot with a large peak/valley branch mismatch in each remaining
control.  Coefficient vectors below start at degree zero.

For the crossing, pivot at the simple on vertex `2` gives

```text
D_P-D_V
 = [0,0,-1,-5,-12,-21,-28,-30,-26,-18,-10,-4,-1]
 = q(C_V-C_P).                                             (5.4)
```

For the double fork, pivot at the length-two string on the edge `v -> 3`
gives

```text
D_P-D_V
 = [0,0,0,-1,-7,-24,-56,-101,-151,-194,-217,-212,
    -181,-135,-87,-47,-20,-6,-1]
 = q(C_V-C_P).                                             (5.5)
```

The full fibers underlying `(5.5)` were

```text
D_P=[1,6,19,43,78,119,156,178,178,156,119,78,43,19,6,1],
C_P=[0,1,6,21,53,106,177,254,319,354,349,306,238,163,97,
     49,20,6,1],
D_V=[1,6,19,44,85,143,212,279,329,350,336,290,224,154,93,
     48,20,6,1],
C_V=[0,1,5,14,29,50,76,103,125,137,137,125,103,76,50,29,
     14,5,1].                                               (5.6)
```

Thus the correlated `K_(2,2)` specimen does not collapse the state to scalar
minor equality: its deletion and contraction defects are both large and
opposite after the grading shift.  The bottom-clause/common-pin state retains
that information exactly.

## 6. What remains open

The closed state and compensation diamond remove a foundational ambiguity,
but they do not prove row 25.  A generic signed Horn state is too broad to
carry a peak/valley equality: arbitrary pairs in this class have nonzero
`Delta` in `(4.5)`.

The next PV-specific step should therefore use the retained provenance, not
discard it.  A sharply finite target is to find a local rewrite or potential
on occurrence-labelled peak/valley clauses for which `(4.4)` is the
coboundary relation.  It must keep, at minimum:

1. the common pin history;
2. bottom clauses created by deleted heads;
3. unit heads/forced blocks created by contracted premises;
4. the complete position incidence of a source isoclass; and
5. the joint four-cell provenance of an inward-stem `K_(2,2)` packet.

Any state forgetting item 2 already fails successive pivots in `A3`; any
scalar state forgetting item 5 is ruled out by the double fork.

## Proposed ledger changes

- Add as `proved/agent` under the String-PV route the definition and minor-
  closure of pinned signed-PV states: signed bottom clauses plus a common
  partial assignment, graded offset, and occurrence-labelled clause
  provenance.
- Record the two-pivot compensation diamond `(4.3)` and its paired defect form
  `(4.4)` as a non-target-strength local identity, not as evidence that String
  PV is proved.
- Record the smallest transition obstruction to the underspecified 10:10
  tuple: after `W=0` and `M12=1` in inward hereditary `A3`, the forbidden pair
  must become the forbidden singleton `{M23}`.
- Keep row 25 and OP open.  The remaining task is a PV-specific zero-defect
  mechanism on the complete provenance state, with the crossing and
  `K_(2,2)` double fork as mandatory controls.
