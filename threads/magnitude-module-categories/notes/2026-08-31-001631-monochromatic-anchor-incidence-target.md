# Monochromatic anchor incidence and the false global interval shortcut

Date: 2026-08-31T00:16:31+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Continue the cover-free terminal Hall route of Claims 57--59.  This note
extracts a localized factor-order target from the marked-path extremality
pattern.

The existence of the relevant one-mesh anchors and the conditional reduction
to individual-path colour uniqueness are `proved/agent`.  Anchor incidence is
`verified-computationally` in the stated 749 terminal states and is open in
general.  The broader assertion that every fixed charge has one connected
two-mesh component is refuted in the same exact scope.

## 1. Monochromatic charges have canonical anchors

At a type `33` almost-split sequence, use the notation of Claim 56:

```text
0 -> A -> B_1 direct_sum B_2 direct_sum B_3 -> X -> 0,
U_i=coker(A->B_i),                 V_j=coker(B_j->X).
```

For distinct `i,j`, with `k` the remaining index, Claim 56 gives a nonsplit
exact sequence

```text
0 -> B_k -> V_j -> U_i -> 0.                         (1)
```

Both end terms are nonzero, so every `V_j` is nonsimple.  Claim 31 therefore
implies

```text
alpha(V_j)=1.                                         (2)
```

The unique almost-split sequence ending at `V_j` supplies a canonical
one-mesh monic occurrence with cokernel `V_j`.  Call it the anchor of the
lower occurrence `B_j->X`.

Dually, at type `00`, Claim 56 gives

```text
0 -> L_j -> K_i -> B_k -> 0                           (3)
```

for every opposed upper epi kernel `K_i`.  Hence `K_i` is nonsimple and
`alpha(tau^(-1)K_i)=1`; the unique one-mesh sequence starting at `K_i`
is its canonical epic anchor.

## 2. The localized anchor-incidence lemma

Cut the fixed-cokernel monic strands of Claim 30 at one- and three-middle
meshes and at the boundary.  The exact missing assertion is:

```text
(AI_m) At a type 33 mesh, the two-mesh fixed-cokernel component containing
       each lower monic port also contains its canonical one-mesh anchor.

(AI_e) At a type 00 mesh, the two-mesh fixed-kernel component containing
       each upper epic port also contains its canonical one-mesh anchor.
```

Equivalently, the marked occurrence and its anchor are joined by a chain of
bicartesian two-middle mesh squares carrying the same cokernel or kernel.
This is strictly weaker than connectedness of all occurrences of a fixed
charge.

The two assertions already give the individual-path part of colour
uniqueness.  Indeed, the lower port at a `33` mesh is a critical endpoint of
its fixed-charge segment.  Under `(AI_m)`, the other endpoint of that segment
is the unique one-mesh source of the global monic path.  Thus this `33` is the
first three-mesh on the path.  Two distinct `33` meshes cannot lie on the
same monic path, since the later one would have an earlier three-mesh.
The dual argument using `(AI_e)` excludes two `00` meshes on one epic path.

This proves only uniqueness on each colour path.  Claim 59's same-index
source and finite-orbit hook stitching can still join distinct marked paths
inside one alternating component.

## 3. Exact finite result and global counterpattern

The durable verifier now constructs the graph containing only opposed
two-middle smoothings of one fixed charge and compares every marked endpoint
with its one-mesh anchor.  In all 749 terminal `GF(2)` states,

```text
type 33 lower mono occurrences: 519, all satisfying (AI_m),
type 00 upper epi occurrences:  546, all satisfying (AI_e).
```

The same computation refutes the natural broad shortcut.  Counting a charge
label once in each terminal state gives

```text
mono labels: 11,573 with one component, 1,778 with two, 10 with three;
epi labels:  11,543 with one component, 1,808 with two, 10 with three.
```

Thus Claims 31--32 do not justify silently joining all occurrences of a
fixed charge.  Total factor comparability and the fact that observed
two-mesh smoothings are factor-order covers do not supply the converse that
every adjacent occurrence is such a smoothing.

Evidence and regeneration:

- [`alternating-component-mark-diagnostics.md`](../../../results/magnitude-module-categories/alternating-component-mark-diagnostics.md)
- [`verify_alternating_component_mark_diagnostics.py`](../../../experiments/magnitude-module-categories/verify_alternating_component_mark_diagnostics.py)
- local machine-readable output
  `data/magnitude-module-categories/alternating-component-mark-diagnostics.json`

The computation uses the source-faithful `qpa` Python binding, `GF(2)`, right
modules, left-to-right path composition, uncapped AR knitting, and every
terminal state in the result manifest.  Its finite scope is not a universal
proof.

## 4. Proof frontier

The direct factor-order problem is now local: prove that an incoming
irreducible monomorphism at an all-monic three-middle mesh is extremal on the
anchor component of its nonsimple cokernel, and prove the dual statement.
The standard inputs currently establish only:

1. all fixed-charge quotient maps are totally comparable by factorization;
2. an opposed two-middle smoothing is a cover relation in that order; and
3. the one-mesh occurrence is an extremum.

They do not prove that the marked three-mesh occurrence is in the same cover
chain.  A direct proof could study the quotient map to `V_j` inside the
finite functor category, or the pushout from its extension to the almost-split
sequence ending at `V_j`.  It must derive the required chain of bicartesian
two-middle squares without invoking finite-hammock theory or separating
repeated vertices in a cover.

Liu's degree theorem and Brenner's composition-length propagation still
control each chain once it is obtained.  They do not by themselves identify
which factor-order component contains the marked occurrence.  This is the
precise new obstruction.

## Canonical implications

- Replace the broad fixed-charge interval idea by `(AI_m)` and `(AI_e)`.
- Use `(1)`--`(3)` as the canonical-anchor input at monochromatic meshes.
- Keep hook stitching and degree-one privacy open after individual-path
  uniqueness.
